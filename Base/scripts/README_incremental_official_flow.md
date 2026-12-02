# Flusso Incrementale Ufficiale

Questo flusso genera solo file nuovi in locale, senza modificare dati esistenti su Supabase.

## Script

- `run_incremental_official_flow.py`

## Mini GUI (consigliata)

Per evitare errori nei parametri puoi usare la GUI:

```powershell
Push-Location "C:\Users\flavi\IdeaProjects\NarutoMythosCollection"
python "Base/scripts/run_incremental_official_flow_gui.py"
Pop-Location
```

La GUI permette di:
- scegliere file/cartelle con pulsante `Sfoglia...`
- impostare `lang`, `selezione ufficiale`, `limit`, `dry-run`
- vedere il log completo in tempo reale

## Test rapido GUI senza aprire finestra

```powershell
Push-Location "C:\Users\flavi\IdeaProjects\NarutoMythosCollection"
python "Base/scripts/run_incremental_official_flow_gui.py" --self-test
Pop-Location
```

## Cosa fa

1. Legge le carte dall'API ufficiale (`cards.narutotcgmythos.com`).
2. Confronta le immagini con un CSV baseline locale (default: `Base/cards_v2.csv`).
3. Seleziona solo carte non presenti nel baseline.
4. Scarica solo le immagini mancanti in `Base/images/official_gallery`.
5. Genera:
   - `Base/cards_official_new_only.csv` (solo nuove righe da aggiungere)
   - `Base/images/official_gallery/manifest_new.csv` (solo nuove immagini)

## Uso rapido

```powershell
Push-Location "C:\Users\flavi\IdeaProjects\NarutoMythosCollection"
python "Base/scripts/run_incremental_official_flow.py" --dry-run
python "Base/scripts/run_incremental_official_flow.py"
Pop-Location
```

## Opzioni utili

- `--existing-csv` percorso CSV baseline (stato attuale su Supabase esportato in locale)
- `--lang en|it|all` filtro lingua API
- `--scope all|promo|set1_ed1|set1_ed2|set2_ed1` filtro carte ufficiali
- `--images-dir` cartella immagini target
- `--output-csv` file output nuove righe
- `--manifest-new` file manifest nuove immagini
- `--limit` limita nuove carte processate
- `--dry-run` non scarica file, solo simulazione

## Selezione ufficiale (GUI)

- `Tutte le carte` -> `all`
- `Promo` -> `promo`
- `Set 1 - prima edizione` -> `set1_ed1`
- `Set 1 - seconda edizione` -> `set1_ed2`
- `Set 2 - prima edizione` -> `set2_ed1`

