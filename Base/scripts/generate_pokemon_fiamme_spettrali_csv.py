import csv
import re
import uuid
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
PDF_PATH = ROOT / 'Base' / 'Fiamme_Spettrali_Card_List_IT.pdf'
OUTPUT_PATH = ROOT / 'Base' / 'cards_pokemon_fiamme_spettrali.csv'
SET_NAME = 'Pokemon: Fiamme Spettrali'
PLACEHOLDER_IMAGE_URL = 'https://ekfwchaoknmsfpqocwsg.supabase.co/storage/v1/object/public/loghi/Pokemon-01.png'

# Rarita supportate nel DB (allineate alla legenda PDF)
RARITY_COMMON = 'Comune'
RARITY_SPECIAL_ILLUSTRATION = 'Rara illustrazione speciale'
RARITY_MEGA_HYPER = 'Rara iper Mega'
VERSION_NORMAL = 'Normale'
VERSION_REVERSE = 'Reverse'
REVERSE_MAX_ID = 94

# Icona quadratino della legenda PDF
SET_STANDARD = 'Set standard'
SET_STANDARD_HOLO = 'Set standard olografico'


def parse_cards_from_pdf(pdf_path: Path) -> list[tuple[int, str]]:
    reader = PdfReader(str(pdf_path))
    text = '\n'.join((page.extract_text() or '') for page in reader.pages)
    cards: list[tuple[int, str]] = []

    for line in text.splitlines():
        match = re.match(r'^(\d{3})\s+.*?\s+(.+?)\s*$', line.strip())
        if not match:
            continue
        card_id = int(match.group(1))
        name = match.group(2).strip()
        cards.append((card_id, name))

    return cards


def rarity_for(card_id: int, name: str) -> str:
    if name.upper().startswith('MEGA '):
        return RARITY_MEGA_HYPER
    if card_id >= 108:
        return RARITY_SPECIAL_ILLUSTRATION
    return RARITY_COMMON


def rarity_rank_for(rarity: str) -> int:
    # Ordine legenda PDF:
    # Comune=3, ... , Rara illustrazione speciale=9, Rara iper Mega=10
    if rarity == RARITY_COMMON:
        return 3
    if rarity == RARITY_SPECIAL_ILLUSTRATION:
        return 9
    if rarity == RARITY_MEGA_HYPER:
        return 10
    raise ValueError(f'Rarita non supportata: {rarity}')


def set_variant_for(card_id: int) -> str:
    # Nel PDF le carte 095-107 sono duplicate in versione olografica del set standard.
    if 95 <= card_id <= 107:
        return SET_STANDARD_HOLO
    return SET_STANDARD


def type_for(name: str) -> str:
    upper_name = name.upper()
    if 'ENERGIA' in upper_name:
        return 'Energia'
    trainer_names = {
        'GABBIA DI LOTTA',
        'FIAMMA OSSIDRICA',
        'LUCINDA',
        'VALLE DISORIENTANTE',
        'MANGIAFUOCO',
        'MOSSA DI MIRTON',
        'GELATO GIGANTE',
        'ELMO PUNK',
        'AMULETO MAGICO',
        'DISTINTIVO MERAVIGLIOSO',
        'SCAMBIO',
    }
    if upper_name in trainer_names:
        return 'Allenatore'
    return 'Pokemon'


def is_ex_card(name: str) -> bool:
    normalized = re.sub(r'\s+', ' ', name.upper()).strip()
    return '-EX' in normalized or normalized.endswith(' EX')


def versions_for_card(card_id: int, rarity: str, name: str) -> list[str]:
    if rarity != RARITY_COMMON:
        return [VERSION_NORMAL]
    if card_id > REVERSE_MAX_ID:
        return [VERSION_NORMAL]
    if is_ex_card(name):
        return [VERSION_NORMAL]
    if rarity == RARITY_COMMON:
        return [VERSION_NORMAL, VERSION_REVERSE]
    return [VERSION_NORMAL]


def deterministic_card_uuid(card_id: int, name: str, version: str) -> str:
    key = f'pokemon-fs-{card_id:03d}-{name.lower()}-{version.lower()}'
    return str(uuid.uuid5(uuid.NAMESPACE_URL, key))


def main() -> None:
    cards = parse_cards_from_pdf(PDF_PATH)
    if len(cards) != 130:
        raise RuntimeError(f'Attese 130 carte, trovate {len(cards)}. Controlla il PDF.')

    rows = []
    for card_id, name in cards:
        rarity = rarity_for(card_id, name)
        for version in versions_for_card(card_id, rarity, name):
            rows.append(
                {
                    'id': card_id,
                    'name': name,
                    'image_url': PLACEHOLDER_IMAGE_URL,
                    'set': SET_NAME,
                    'set_variant': set_variant_for(card_id),
                    'rarity': rarity,
                    'rarity_rank': rarity_rank_for(rarity),
                    'type': type_for(name),
                    'version': version,
                    'card_id': deterministic_card_uuid(card_id, name, version),
                    'source': 'pdf_fiamme_spettrali_it',
                }
            )

    with OUTPUT_PATH.open('w', newline='', encoding='utf-8') as output_file:
        writer = csv.DictWriter(
            output_file,
            fieldnames=['id', 'name', 'image_url', 'set', 'set_variant', 'rarity', 'rarity_rank', 'type', 'version', 'card_id', 'source'],
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f'CSV generato: {OUTPUT_PATH}')
    print(f'Carte esportate: {len(rows)}')


if __name__ == '__main__':
    main()
