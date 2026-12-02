import argparse
import csv
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PAGE_URL = 'https://tcg.pokemon.com/it-it/galleries/phantasmal-flames/'
DEFAULT_MAPPING_CSV = ROOT / 'Base' / 'pokemon_fiamme_spettrali_image_urls.csv'
DEFAULT_MANIFEST_CSV = ROOT / 'Base' / 'pokemon_fiamme_spettrali_images_manifest.csv'

REQUEST_HEADERS = {
    'User-Agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/126.0.0.0 Safari/537.36'
    )
}


def fetch_html(url: str) -> str:
    request = urllib.request.Request(url, headers=REQUEST_HEADERS)
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode('utf-8', errors='ignore')


def extract_attr(tag_html: str, attr_name: str) -> str:
    match = re.search(rf'{attr_name}\s*=\s*["\']([^"\']+)["\']', tag_html, flags=re.IGNORECASE)
    return match.group(1).strip() if match else ''


def parse_srcset(srcset: str) -> tuple[str, str]:
    if not srcset:
        return '', ''
    one_x = ''
    two_x = ''
    for part in srcset.split(','):
        chunk = part.strip()
        if not chunk:
            continue
        bits = chunk.split()
        url = bits[0].strip()
        density = bits[1].strip().lower() if len(bits) > 1 else ''
        if density == '1x' and not one_x:
            one_x = url
        elif density == '2x' and not two_x:
            two_x = url
        elif not one_x:
            one_x = url
    return one_x, two_x


def card_id_from_url(url: str) -> int | None:
    # Esempio: .../8BXG_IT_4.png oppure .../8BXG_IT_4-2x.png
    match = re.search(r'_(\d+)(?:-2x)?\.(?:png|jpe?g|webp)$', url, flags=re.IGNORECASE)
    return int(match.group(1)) if match else None


def extract_front_cards(html: str) -> list[dict[str, str]]:
    div_pattern = re.compile(
        r'<div[^>]*class=["\'][^"\']*\bcard__img\b[^"\']*\bcard__img--front\b[^"\']*["\'][^>]*>\s*<img\b([^>]*)>',
        flags=re.IGNORECASE | re.DOTALL,
    )

    by_id: dict[int, dict[str, str]] = {}

    for match in div_pattern.finditer(html):
        img_tag_attrs = match.group(1)
        src = extract_attr(img_tag_attrs, 'src')
        srcset = extract_attr(img_tag_attrs, 'srcset')
        srcset_1x, srcset_2x = parse_srcset(srcset)
        image_url = src or srcset_1x
        if not image_url:
            continue

        card_id = card_id_from_url(image_url) or card_id_from_url(srcset_1x) or card_id_from_url(srcset_2x)
        if card_id is None:
            continue

        row = {
            'id': str(card_id),
            'image_url': image_url,
            'image_url_2x': srcset_2x,
            'file_name': Path(image_url.split('?', 1)[0]).name,
        }
        by_id[card_id] = row

    return [by_id[k] for k in sorted(by_id.keys())]


def write_mapping_csv(rows: list[dict[str, str]], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open('w', newline='', encoding='utf-8') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=['id', 'image_url'])
        writer.writeheader()
        for row in rows:
            writer.writerow({'id': row['id'], 'image_url': row['image_url']})


def write_manifest_csv(rows: list[dict[str, str]], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open('w', newline='', encoding='utf-8') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=['id', 'image_url', 'image_url_2x', 'file_name'])
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description='Estrae URL immagini carte Pokemon Fiamme Spettrali dai blocchi card__img card__img--front'
    )
    parser.add_argument('--page-url', default=DEFAULT_PAGE_URL, help='URL galleria Pokemon da leggere')
    parser.add_argument('--html-file', default='', help='File HTML locale (consigliato se il sito blocca bot)')
    parser.add_argument('--mapping-csv', default=str(DEFAULT_MAPPING_CSV), help='Output CSV id,image_url')
    parser.add_argument('--manifest-csv', default=str(DEFAULT_MANIFEST_CSV), help='Output CSV completo con srcset 2x')
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.html_file:
        html = Path(args.html_file).read_text(encoding='utf-8', errors='ignore')
        source = args.html_file
    else:
        try:
            html = fetch_html(args.page_url)
            source = args.page_url
        except Exception as exc:
            raise RuntimeError(
                'Download pagina fallito. Salva l\'HTML completo dal browser e rilancia con --html-file. '
                f'Dettaglio: {exc}'
            ) from exc

    rows = extract_front_cards(html)
    if not rows:
        raise RuntimeError(
            'Nessuna immagine trovata con classe card__img card__img--front. '
            'Controlla che l\'HTML includa il markup completo delle carte.'
        )

    mapping_path = Path(args.mapping_csv)
    manifest_path = Path(args.manifest_csv)
    write_mapping_csv(rows, mapping_path)
    write_manifest_csv(rows, manifest_path)

    print(f'Sorgente: {source}')
    print(f'Carte estratte: {len(rows)}')
    print(f'Mapping CSV: {mapping_path}')
    print(f'Manifest CSV: {manifest_path}')


if __name__ == '__main__':
    main()

