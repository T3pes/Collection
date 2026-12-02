import argparse
import csv
import json
import re
import urllib.request
from pathlib import Path

API_URL = "https://cards.narutotcgmythos.com/api/cards"
VERSION_VALUES = ["Normale", "Full Art", "holo"]
MULTI_VERSION_RARITIES = {"C", "UC"}
REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json",
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Esporta carte ufficiali Naruto Mythos in un nuovo CSV locale"
    )
    parser.add_argument(
        "--output",
        default="",
        help="Percorso file CSV output (default: Base/cards_official_gallery.csv)",
    )
    parser.add_argument(
        "--lang",
        default="en",
        help="Lingua preferita (default: en). Usa 'all' per non filtrare.",
    )
    return parser.parse_args()


def fetch_cards_payload(url: str):
    req = urllib.request.Request(url, headers=REQUEST_HEADERS)
    with urllib.request.urlopen(req, timeout=45) as response:
        raw = response.read().decode("utf-8", errors="ignore")
    return json.loads(raw)


def normalize_card_id(raw_id: str) -> str:
    value = (raw_id or "").strip()
    if "/" in value:
        value = value.split("/", 1)[0]
    match = re.search(r"\d+", value)
    return match.group(0) if match else ""


def flatten_cards(payload):
    cards = []
    if isinstance(payload, list):
        for item in payload:
            if isinstance(item, dict) and isinstance(item.get("Cards"), list):
                cards.extend(item["Cards"])
    elif isinstance(payload, dict) and isinstance(payload.get("Cards"), list):
        cards = payload["Cards"]
    return cards


def versions_for_rarity(rarity: str, card_type: str, card_name: str):
    rarity_key = (rarity or "").strip().upper()
    if rarity_key in MULTI_VERSION_RARITIES:
        return VERSION_VALUES
    return [None]


def to_csv_rows(cards, lang_filter: str):
    rows = []
    for card in cards:
        langs = card.get("Langs") if isinstance(card.get("Langs"), list) else []
        if lang_filter != "all" and langs and lang_filter not in langs:
            continue

        title = (card.get("Title") or "").strip()
        base_row = {
            "id": normalize_card_id(card.get("ID") or ""),
            "name": title,
            "image_url": (card.get("Image") or "").strip(),
            "set": (card.get("Set") or "").strip(),
            "rarity": (card.get("Rarity") or "").strip(),
            "type": (card.get("CardType") or "").strip(),
        }

        if base_row["image_url"]:
            for version in versions_for_rarity(base_row["rarity"], base_row["type"], base_row["name"]):
                row = dict(base_row)
                row["version"] = version
                rows.append(row)

    return rows


def main() -> int:
    args = parse_args()
    repo_base = Path(__file__).resolve().parents[2]

    output_path = Path(args.output) if args.output else repo_base / "Base" / "cards_official_gallery.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    payload = fetch_cards_payload(API_URL)
    cards = flatten_cards(payload)
    rows = to_csv_rows(cards, args.lang)

    fieldnames = [
        "id",
        "name",
        "image_url",
        "set",
        "rarity",
        "type",
        "version",
    ]

    with output_path.open("w", newline="", encoding="utf-8") as fout:
        writer = csv.DictWriter(fout, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"CSV creato: {output_path}")
    print(f"Carte esportate: {len(rows)}")
    return 0 if rows else 1


if __name__ == "__main__":
    raise SystemExit(main())

