# Graph Report - NarutoMythosCollection  (2026-11-03)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 342 nodes · 596 edges · 30 communities (24 shown, 6 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b9e65daa`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- App.tsx
- csv
- download_ed1_images.py
- App
- re
- generate_pokemon_buio_pesto_csv.py
- package.json
- compilerOptions
- compilerOptions
- CardList.tsx
- temp-cra-app/package.json
- dependencies
- devDependencies
- optimize_folder_size.py
- manifest.json
- compilerOptions
- web-vitals
- scripts
- vercel.json
- scripts
- autoprefixer
- tailwindcss
- @types/react-dom
- typescript
- temp-cra-app/vercel.json

## God Nodes (most connected - your core abstractions)
1. `compilerOptions` - 16 edges
2. `compilerOptions` - 16 edges
3. `App` - 12 edges
4. `App()` - 11 edges
5. `useAuth()` - 10 edges
6. `main()` - 10 edges
7. `CardList()` - 10 edges
8. `main()` - 9 edges
9. `main()` - 8 edges
10. `main()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `fast-glob@^3.3.3` --declares--> `fast-glob`  [EXTRACTED]
  temp-cra-app/package.json → package.json
- `@types/react@^19.2.14` --declares--> `@types/react`  [EXTRACTED]
  temp-cra-app/package.json → package.json
- `autoprefixer@^10.5.0` --declares--> `autoprefixer`  [EXTRACTED]
  temp-cra-app/package.json → package.json
- `tailwindcss@^3.4.17` --declares--> `tailwindcss`  [EXTRACTED]
  temp-cra-app/package.json → package.json
- `@types/react-dom@^19.2.3` --declares--> `@types/react-dom`  [EXTRACTED]
  temp-cra-app/package.json → package.json

## Import Cycles
- None detected.

## Communities (30 total, 6 thin omitted)

### Community 0 - "App.tsx"
Cohesion: 0.12
Nodes (26): App(), CollectionRoute(), PrivateRoute(), AppHeader(), AuthContext, AuthContextType, AuthProvider(), useAuth() (+18 more)

### Community 1 - "csv"
Cohesion: 0.14
Nodes (19): load_image_map(), main(), update_cards_csv(), write_sql(), main(), build_name(), detect_delimiter(), download_new_images() (+11 more)

### Community 2 - "download_ed1_images.py"
Cohesion: 0.13
Nodes (16): b64decode_text(), download_entries(), _extract_image_urls_from_html(), fetch_html(), fetch_json(), _file_name_from_url(), _infer_card_id_from_name(), load_cards_from_page() (+8 more)

### Community 3 - "App"
Cohesion: 0.15
Nodes (5): App, build_command(), main(), resolve_defaults(), run_self_test()

### Community 4 - "re"
Cohesion: 0.18
Nodes (16): fetch_cards_payload(), flatten_cards(), main(), normalize_card_id(), parse_args(), to_csv_rows(), versions_for_rarity(), card_id_from_url() (+8 more)

### Community 5 - "generate_pokemon_buio_pesto_csv.py"
Cohesion: 0.18
Nodes (14): deterministic_card_uuid(), main(), parse_cards_from_pdf(), rarity_for(), rarity_rank_for(), set_variant_for(), type_for(), deterministic_card_uuid() (+6 more)

### Community 6 - "package.json"
Cohesion: 0.13
Nodes (19): dependencies, lucide-react@^0.292.0, postcss-load-config@^6.0.1, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^6.30.3, @supabase/supabase-js@^2.39.5, react (+11 more)

### Community 7 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+10 more)

### Community 8 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+9 more)

### Community 9 - "CardList.tsx"
Cohesion: 0.18
Nodes (15): CardList(), dbRarity(), EditionPreset, editionPresetLabel(), isPokemonPreset(), normalizeRarity(), parseEditionPreset(), POKEMON_FS_RARITY_ALIASES (+7 more)

### Community 10 - "temp-cra-app/package.json"
Cohesion: 0.13
Nodes (14): react-app, react-app/jest, react-scripts, @types/jest, browserslist, development, production, react-scripts@5.0.1 (+6 more)

### Community 11 - "dependencies"
Cohesion: 0.14
Nodes (14): @testing-library/dom, @testing-library/react, @testing-library/user-event, @types/node, dependencies, postcss@^8.5.13, react@^19.2.5, @testing-library/dom@^10.4.1 (+6 more)

### Community 12 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, fast-glob@^3.3.3, postcss@^8.5.13, @types/react@^18.3.28, @types/react-router-dom@^5.3.3, fast-glob, postcss, @types/react (+3 more)

### Community 13 - "optimize_folder_size.py"
Cohesion: 0.42
Nodes (5): folder_size_bytes(), iter_images(), main(), optimize_until_limit(), recompress_webp()

### Community 14 - "manifest.json"
Cohesion: 0.25
Nodes (7): background_color, display, icons, name, short_name, start_url, theme_color

### Community 15 - "compilerOptions"
Cohesion: 0.29
Nodes (6): compilerOptions, allowSyntheticDefaultImports, composite, module, moduleResolution, include

### Community 16 - "web-vitals"
Cohesion: 0.50
Nodes (3): web-vitals, web-vitals@^2.1.4, reportWebVitals()

### Community 17 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, eject, start, test

### Community 18 - "vercel.json"
Cohesion: 0.40
Nodes (4): buildCommand, installCommand, outputDirectory, rewrites

### Community 19 - "scripts"
Cohesion: 0.50
Nodes (4): scripts, build, dev, preview

### Community 20 - "autoprefixer"
Cohesion: 0.67
Nodes (3): autoprefixer@^10.4.16, autoprefixer, autoprefixer@^10.5.0

### Community 21 - "tailwindcss"
Cohesion: 0.67
Nodes (3): tailwindcss@^3.4.3, tailwindcss, tailwindcss@^3.4.17

### Community 22 - "@types/react-dom"
Cohesion: 0.67
Nodes (3): @types/react-dom@^18.3.7, @types/react-dom, @types/react-dom@^19.2.3

### Community 23 - "typescript"
Cohesion: 0.67
Nodes (3): typescript@^5.4.5, typescript, typescript@^4.9.5

## Knowledge Gaps
- **2 isolated node(s):** `react-app`, `react-app/jest`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 113 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@testing-library/react` connect `dependencies` to `App.tsx`, `temp-cra-app/package.json`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **What connects `react-app`, `react-app/jest` to the rest of the system?**
  _2 weakly-connected nodes found - possible missing edges._
- **Should `App.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.11614401858304298 - nodes in this community are weakly interconnected._
- **Why does `dependencies` connect `dependencies` to `package.json`, `temp-cra-app/package.json`, `devDependencies`, `web-vitals`, `autoprefixer`, `tailwindcss`, `@types/react-dom`, `typescript`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Should `csv` be split into smaller, more focused modules?**
  _Cohesion score 0.1354679802955665 - nodes in this community are weakly interconnected._
- **Should `download_ed1_images.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1282051282051282 - nodes in this community are weakly interconnected._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.13157894736842105 - nodes in this community are weakly interconnected._