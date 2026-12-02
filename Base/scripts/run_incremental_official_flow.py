import argparse
import csv
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

API_URL = "https://cards.narutotcgmythos.com/api/cards"
REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json",
}

SCOPE_CHOICES = ["all", "promo", "set1_ed1", "set1_ed2", "set2_ed1"]
VERSION_VALUES = ["Normale", "Full Art", "holo"]
MULTI_VERSION_RARITIES = {"C", "UC"}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Flusso incrementale ufficiale: scarica solo nuove immagini e genera CSV nuove righe."
    )
    parser.add_argument("--lang", default="en", help="Lingua preferita (default: en, usa all per nessun filtro)")
    parser.add_argument(
        "--scope",
        default="all",
        choices=SCOPE_CHOICES,
        help="Filtro ufficiale: all|promo|set1_ed1|set1_ed2|set2_ed1 (default: all)",
    )
    parser.add_argument("--existing-csv", default="", help="CSV baseline gia presente su Supabase (default: Base/cards_v2.csv se esiste)")
    parser.add_argument("--images-dir", default="", help="Cartella immagini locale (default: Base/images/official_gallery)")
    parser.add_argument("--output-csv", default="", help="CSV output con sole nuove righe")
    parser.add_argument("--manifest-new", default="", help="Manifest output con sole nuove immagini")
    parser.add_argument("--limit", type=int, default=0, help="Limita il numero di nuove carte processate")
    parser.add_argument("--dry-run", action="store_true", help="Non scarica file, genera solo anteprima CSV/manifest")
    return parser.parse_args()


def detect_delimiter(header_line: str) -> str:
    return ";" if header_line.count(";") > header_line.count(",") else ","


def read_existing_image_file_names(csv_path: Path) -> set[str]:
    if not csv_path.exists():
        return set()

    with csv_path.open("r", encoding="utf-8", errors="ignore") as fin:
        first_line = fin.readline()
        if not first_line:
            return set()
        delimiter = detect_delimiter(first_line)
        fin.seek(0)
        reader = csv.DictReader(fin, delimiter=delimiter)
        names = set()
        for row in reader:
            image_url = (row.get("image_url") or "").strip()
            if image_url:
                names.add(Path(urllib.parse.urlparse(image_url).path).name)
        return names


def fetch_cards_payload() -> list[dict]:
    request = urllib.request.Request(API_URL, headers=REQUEST_HEADERS)
    with urllib.request.urlopen(request, timeout=45) as response:
        raw = response.read().decode("utf-8", errors="ignore")
    payload = json.loads(raw)

    cards = []
    if isinstance(payload, list):
        for item in payload:
            if isinstance(item, dict) and isinstance(item.get("Cards"), list):
                cards.extend(item["Cards"])
    elif isinstance(payload, dict) and isinstance(payload.get("Cards"), list):
        cards = payload["Cards"]
    return cards


def normalize_id(raw_id: str) -> str:
    value = (raw_id or "").strip()
    if "/" in value:
        value = value.split("/", 1)[0]
    match = re.search(r"\d+", value)
    return match.group(0) if match else ""


def build_name(card: dict) -> str:
    title = (card.get("Title") or "").strip()
    version = (card.get("Version") or "").strip()
    return title if not version else f"{title} - {version}"


def normalize_text(value: str) -> str:
    return " ".join((value or "").strip().lower().split())


def matches_scope(card: dict, scope: str) -> bool:
    if scope == "all":
        return True

    set_name = normalize_text(card.get("Set") or "")
    edition = normalize_text(card.get("Edition") or "")
    rarity = normalize_text(card.get("Rarity") or "")
    title = normalize_text(card.get("Title") or "")
    sku = normalize_text(card.get("SKU") or "")

    if scope == "promo":
        return rarity == "pop" or "promo" in title or "promo" in set_name or "promo" in sku
    if scope == "set1_ed1":
        return "set 1" in set_name and "1st" in edition
    if scope == "set1_ed2":
        return "set 1" in set_name and "2nd" in edition
    if scope == "set2_ed1":
        return "set 2" in set_name and "1st" in edition
    return True


def to_row(card: dict) -> dict:
    return {
        "id": normalize_id(card.get("ID") or ""),
        "name": (card.get("Title") or "").strip(),
        "image_url": (card.get("Image") or "").strip(),
        "set": (card.get("Set") or "").strip(),
        "rarity": (card.get("Rarity") or "").strip(),
        "type": (card.get("CardType") or "").strip(),
        # Manteniamo la versione ufficiale API per distinguere varianti con stesso id/rarity.
        "version": (card.get("Version") or "").strip(),
        "edition": (card.get("Edition") or "").strip(),
        "variant": (card.get("Variant") or "").strip(),
        "uid": str(card.get("Uid") or "").strip(),
    }


def versions_for_rarity(rarity: str, card_type: str, card_name: str) -> list[str | None]:
    rarity_key = (rarity or "").strip().upper()
    if rarity_key in MULTI_VERSION_RARITIES:
        return VERSION_VALUES
    return [None]


def expand_version_rows(base_row: dict) -> list[dict]:
    rows = []
    for version in versions_for_rarity(base_row.get("rarity", ""), base_row.get("type", ""), base_row.get("name", "")):
        row = dict(base_row)
        if version is not None:
            row["version"] = version
        rows.append(row)
    return rows


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fout:
        writer = csv.DictWriter(fout, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def download_new_images(rows: list[dict], images_dir: Path, dry_run: bool) -> tuple[int, int]:
    images_dir.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    already_present = 0
    seen_file_names = set()

    for row in rows:
        image_url = row["image_url"]
        file_name = Path(urllib.parse.urlparse(image_url).path).name
        if not file_name:
            continue
        if file_name in seen_file_names:
            continue
        seen_file_names.add(file_name)

        out_path = images_dir / file_name
        if out_path.exists():
            already_present += 1
            continue

        if dry_run:
            downloaded += 1
            continue

        try:
            request = urllib.request.Request(image_url, headers=REQUEST_HEADERS)
            with urllib.request.urlopen(request, timeout=45) as response:
                data = response.read()
            out_path.write_bytes(data)
            downloaded += 1
        except Exception as exc:
            print(f"skip {image_url} -> {exc}")

    return downloaded, already_present


def main() -> int:
    args = parse_args()
    repo_base = Path(__file__).resolve().parents[2]

    default_existing = repo_base / "Base" / "cards_v2.csv"
    existing_csv = Path(args.existing_csv) if args.existing_csv else default_existing
    images_dir = Path(args.images_dir) if args.images_dir else (repo_base / "Base" / "images" / "official_gallery")
    output_csv = Path(args.output_csv) if args.output_csv else (repo_base / "Base" / "cards_official_new_only.csv")
    manifest_new = Path(args.manifest_new) if args.manifest_new else (images_dir / "manifest_new.csv")

    existing_image_names = read_existing_image_file_names(existing_csv)
    local_image_names = {p.name for p in images_dir.glob("*") if p.is_file() and p.name.lower() != "manifest.csv" and p.name.lower() != "manifest_new.csv"}

    cards = fetch_cards_payload()
    seen_skus = set()
    new_rows = []

    for card in cards:
        langs = card.get("Langs") if isinstance(card.get("Langs"), list) else []
        if args.lang != "all" and langs and args.lang not in langs:
            continue
        if not matches_scope(card, args.scope):
            continue

        image_url = (card.get("Image") or "").strip()
        sku = (card.get("SKU") or "").strip()
        if not image_url or not sku or sku in seen_skus:
            continue

        seen_skus.add(sku)
        image_name = Path(urllib.parse.urlparse(image_url).path).name

        if image_name in existing_image_names:
            continue

        base_row = to_row(card)
        base_row["display_name"] = build_name(card)
        base_row["file_name"] = image_name
        base_row["needs_download"] = "yes" if image_name not in local_image_names else "no"
        new_rows.extend(expand_version_rows(base_row))

    if args.limit > 0:
        new_rows = new_rows[: args.limit]

    out_fieldnames = [
        "id",
        "name",
        "image_url",
        "set",
        "rarity",
        "type",
        "version",
    ]
    write_csv(output_csv, new_rows, out_fieldnames)

    manifest_rows = [
        {
            "id": row["id"],
            "name": row["name"],
            "image_url": row["image_url"],
            "set": row["set"],
            "rarity": row["rarity"],
            "type": row["type"],
            "version": row["version"],
        }
        for row in new_rows
    ]
    manifest_fieldnames = ["id", "name", "image_url", "set", "rarity", "type", "version"]
    write_csv(manifest_new, manifest_rows, manifest_fieldnames)

    to_download_rows = [r for r in new_rows if r["needs_download"] == "yes"]
    downloaded_count, already_present_count = download_new_images(to_download_rows, images_dir, args.dry_run)

    print(f"CSV nuove righe: {output_csv}")
    print(f"Manifest nuove immagini: {manifest_new}")
    print(f"Filtro scope usato: {args.scope}")
    print(f"Carte nuove trovate: {len(new_rows)}")
    print(f"Immagini da scaricare ora: {len(to_download_rows)}")
    if args.dry_run:
        print(f"Dry-run: download simulati={downloaded_count}, gia presenti={already_present_count}")
    else:
        print(f"Download completati={downloaded_count}, gia presenti={already_present_count}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

