import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDS_CSV = ROOT / 'Base' / 'cards_pokemon_fiamme_spettrali.csv'
IMAGE_MAP_CSV = ROOT / 'Base' / 'pokemon_fiamme_spettrali_image_urls.csv'
SQL_OUTPUT = ROOT / 'Base' / 'sql' / 'update_cards_pokemon_fs_image_urls.sql'


def main() -> None:
    if not IMAGE_MAP_CSV.exists():
        raise FileNotFoundError(
            f'Manca il file {IMAGE_MAP_CSV}. Crea un CSV con colonne: id,image_url'
        )

    with IMAGE_MAP_CSV.open(encoding='utf-8') as image_file:
        image_reader = csv.DictReader(image_file)
        image_map = {int(row['id']): row['image_url'].strip() for row in image_reader if row.get('id') and row.get('image_url')}

    with CARDS_CSV.open(encoding='utf-8') as cards_file:
        cards_reader = csv.DictReader(cards_file)
        rows = list(cards_reader)
        fieldnames = cards_reader.fieldnames or []

    updated = 0
    for row in rows:
        card_id = int(row['id'])
        new_url = image_map.get(card_id)
        if new_url and row.get('image_url') != new_url:
            row['image_url'] = new_url
            updated += 1

    with CARDS_CSV.open('w', newline='', encoding='utf-8') as cards_file:
        writer = csv.DictWriter(cards_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    with SQL_OUTPUT.open('w', encoding='utf-8') as sql_file:
        sql_file.write('-- Update automatico URL immagini Pokemon Fiamme Spettrali\n')
        for card_id, image_url in sorted(image_map.items()):
            escaped = image_url.replace("'", "''")
            sql_file.write(
                f"update public.cards_pokemon_fs set image_url = '{escaped}' where id = {card_id};\n"
            )

    print(f'Aggiornate {updated} righe in {CARDS_CSV}')
    print(f'SQL generato: {SQL_OUTPUT}')


if __name__ == '__main__':
    main()

