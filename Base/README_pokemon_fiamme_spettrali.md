# Pokemon TCG - Fiamme Spettrali

Questa integrazione aggiunge un nuovo TCG separato da Naruto, senza modificare i set Naruto esistenti.

## File generati

- `Base/cards_pokemon_fiamme_spettrali.csv`
- `Base/sql/setup_cards_pokemon_fs.sql`
- `Base/sql/setup_user_cards_pokemon_fs.sql`
- `Base/sql/bootstrap_pokemon_fs_clean.sql`
- `Base/scripts/generate_pokemon_fiamme_spettrali_csv.py`
- `Base/scripts/apply_pokemon_fs_image_urls.py`
- `Base/scripts/extract_pokemon_fs_image_urls.py`
- `Base/pokemon_fiamme_spettrali_image_urls.csv`

## Setup Supabase

Opzione consigliata (DB pulito):

1. Esegui `Base/sql/bootstrap_pokemon_fs_clean.sql`
2. Importa `Base/cards_pokemon_fiamme_spettrali.csv` dentro `cards_pokemon_fs`

Opzione alternativa (senza reset):

1. Esegui `Base/sql/setup_cards_pokemon_fs.sql`
2. Esegui `Base/sql/setup_user_cards_pokemon_fs.sql`
3. Importa `Base/cards_pokemon_fiamme_spettrali.csv` dentro `cards_pokemon_fs`

## Rarita usate nel CSV (pulite)

- `Comune` (rank 3)
- `Rara illustrazione speciale` (rank 9)
- `Rara iper Mega` (rank 10)

Campi principali del CSV:

- `set_variant` = `Set standard` / `Set standard olografico`
- `rarity_rank` = intero ordinabile lato DB
- `version` = `Reverse` solo per carte `Comune` fino alla numerazione base del set (Fiamme Spettrali: 1-94), escludendo le `EX`; tutte le altre restano `Normale`

## Note immagini

- Il sito gallery ufficiale e' protetto da anti-bot, quindi il CSV usa al momento un placeholder locale: `/images/pokemon-logo.png`.
- Quando hai l'elenco URL immagine definitivo, aggiorna la colonna `image_url` in `cards_pokemon_fs`.

Per aggiornare in blocco URL reali:

1. Estrai i link immagini dalla galleria Pokemon:

```powershell
python "C:\Users\flavi\IdeaProjects\NarutoMythosCollection\Base\scripts\extract_pokemon_fs_image_urls.py" --html-file "C:\PERCORSO\phantasmal-flames.html"
```

Lo script produce:

- `Base/pokemon_fiamme_spettrali_image_urls.csv` (colonne `id,image_url`)
- `Base/pokemon_fiamme_spettrali_images_manifest.csv` (include anche `image_url_2x`)

2. Applica i link al CSV/set SQL:

```powershell
python "C:\Users\flavi\IdeaProjects\NarutoMythosCollection\Base\scripts\apply_pokemon_fs_image_urls.py"
```

Questo aggiorna il CSV principale e genera `Base/sql/update_cards_pokemon_fs_image_urls.sql`.

## Rigenerare il CSV

```powershell
python "C:\Users\flavi\IdeaProjects\NarutoMythosCollection\Base\scripts\generate_pokemon_fiamme_spettrali_csv.py"
```
