# Graph Report - NarutoMythosCollection  (2026-11-26)

## Corpus Check
- 97 files · ~56,386 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: .csv 15, (none) 3, .css 3)

## Summary
- 694 nodes · 1423 edges · 49 communities (32 shown, 17 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6ab8c22c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- App.tsx
- build-demo-fixture.py
- download_ed1_images.py
- App
- motion.tsx
- generate_pokemon_buio_pesto_csv.py
- package.json
- compilerOptions
- compilerOptions
- re
- generate_pokemon_fiamme_spettrali_csv.py
- dependencies
- web/package.json
- csv
- manifest.json
- compilerOptions
- CollectionPage.tsx
- scripts
- vercel.json
- sync-catalog.mjs
- compilerOptions
- export.ts
- cards.ts
- index.ts
- temp-cra-app/vercel.json
- optimize_folder_size.py
- temp-cra-app/package.json
- web/vercel.json
- web-vitals
- extends
- @testing-library/jest-dom
- browserslist
- @testing-library/dom
- @testing-library/react
- @testing-library/user-event
- postcss@^8.5.13
- react-dom@^19.2.5
- @supabase/supabase-js@^2.105.1
- tailwindcss@^3.4.17
- @types/node@^16.18.126
- @types/react-dom@^19.2.3
- vite-env.d.ts
- export_official_cards_csv.py
- run_incremental_official_flow.py

## God Nodes (most connected - your core abstractions)
1. `SetPage()` - 36 edges
2. `compilerOptions` - 16 edges
3. `compilerOptions` - 16 edges
4. `formatEur()` - 15 edges
5. `CollectionPage()` - 15 edges
6. `Repo` - 15 edges
7. `compilerOptions` - 15 edges
8. `Collection` - 14 edges
9. `getRepo()` - 14 edges
10. `HomePage()` - 14 edges

## Surprising Connections (you probably didn't know these)
- `Props` --references--> `CardView`  [EXTRACTED]
  web/src/pages/set/ExportMenu.tsx → web/src/lib/types.ts
- `CardList()` --calls--> `formatEur()`  [EXTRACTED]
  web/src/pages/set/CardList.tsx → web/src/lib/cards.ts
- `CardTile` --calls--> `formatEur()`  [EXTRACTED]
  web/src/pages/set/CardTile.tsx → web/src/lib/cards.ts
- `VariantRow()` --calls--> `formatEur()`  [EXTRACTED]
  web/src/pages/set/CardViewer.tsx → web/src/lib/cards.ts
- `row()` --calls--> `pad()`  [EXTRACTED]
  web/src/lib/export.ts → web/src/lib/cards.ts

## Import Cycles
- None detected.

## Communities (49 total, 17 thin omitted)

### Community 0 - "App.tsx"
Cohesion: 0.08
Nodes (43): App(), CollectionRoute(), PrivateRoute(), AppHeader(), AuthContext, AuthContextType, AuthProvider(), useAuth() (+35 more)

### Community 1 - "build-demo-fixture.py"
Cohesion: 0.33
Nodes (3): add(), rank(), read()

### Community 2 - "download_ed1_images.py"
Cohesion: 0.15
Nodes (16): b64decode_text(), download_entries(), _extract_image_urls_from_html(), fetch_html(), fetch_json(), _file_name_from_url(), _infer_card_id_from_name(), load_cards_from_page() (+8 more)

### Community 3 - "App"
Cohesion: 0.16
Nodes (5): App, build_command(), main(), resolve_defaults(), run_self_test()

### Community 4 - "motion.tsx"
Cohesion: 0.08
Nodes (21): AuthContext, AuthProvider(), AuthState, AuthUser, DEMO_USER, message(), SUPABASE_KEY, SUPABASE_URL (+13 more)

### Community 5 - "generate_pokemon_buio_pesto_csv.py"
Cohesion: 0.29
Nodes (9): deterministic_card_uuid(), is_ex_card(), main(), parse_cards_from_pdf(), rarity_for(), rarity_rank_for(), set_variant_for(), type_for() (+1 more)

### Community 6 - "package.json"
Cohesion: 0.07
Nodes (37): dependencies, lucide-react@^0.292.0, postcss-load-config@^6.0.1, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^6.30.3, @supabase/supabase-js@^2.39.5, devDependencies (+29 more)

### Community 7 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+10 more)

### Community 8 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+9 more)

### Community 9 - "re"
Cohesion: 0.31
Nodes (9): card_id_from_url(), extract_attr(), extract_front_cards(), fetch_html(), main(), parse_args(), parse_srcset(), write_manifest_csv() (+1 more)

### Community 10 - "generate_pokemon_fiamme_spettrali_csv.py"
Cohesion: 0.30
Nodes (9): deterministic_card_uuid(), is_ex_card(), main(), parse_cards_from_pdf(), rarity_for(), rarity_rank_for(), set_variant_for(), type_for() (+1 more)

### Community 11 - "dependencies"
Cohesion: 0.18
Nodes (11): react-scripts, dependencies, autoprefixer@^10.5.0, fast-glob@^3.3.3, react-router-dom@^7.14.2, react-scripts@5.0.1, @types/react@^19.2.14, autoprefixer (+3 more)

### Community 12 - "web/package.json"
Cohesion: 0.06
Nodes (41): @tailwindcss/vite, @tanstack/react-query, vite, @vitejs/plugin-react, dependencies, lucide-react@^1.79.0, react@^19.3.1, react-dom@^19.3.1 (+33 more)

### Community 13 - "csv"
Cohesion: 0.22
Nodes (5): load_image_map(), main(), update_cards_csv(), write_sql(), main()

### Community 14 - "manifest.json"
Cohesion: 0.25
Nodes (7): background_color, display, icons, name, short_name, start_url, theme_color

### Community 15 - "compilerOptions"
Cohesion: 0.29
Nodes (6): compilerOptions, allowSyntheticDefaultImports, composite, module, moduleResolution, include

### Community 16 - "CollectionPage.tsx"
Cohesion: 0.10
Nodes (63): react-router, App(), CollectionPage, HomePage, LEGACY_PRESETS, LegacyRedirect(), LoginPage, SetPage (+55 more)

### Community 17 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, eject, start, test

### Community 18 - "vercel.json"
Cohesion: 0.29
Nodes (6): buildCommand, headers, installCommand, outputDirectory, rewrites, $schema

### Community 19 - "sync-catalog.mjs"
Cohesion: 0.07
Nodes (30): api(), cache, cacheFile, cards, dry, headers, here, median() (+22 more)

### Community 20 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 21 - "export.ts"
Cohesion: 0.39
Nodes (10): download(), exportCsv(), exportExcel(), exportNumericList(), HEADERS, numericList(), row(), statusLabel() (+2 more)

### Community 22 - "cards.ts"
Cohesion: 0.06
Nodes (51): demoRepo, Fixture, load(), Row, Store, cardNumber(), eur, eurShort (+43 more)

### Community 23 - "index.ts"
Cohesion: 0.14
Nodes (6): Cardmarket, CardPatch, CardRow, cors, Detail, Json

### Community 30 - "optimize_folder_size.py"
Cohesion: 0.42
Nodes (5): folder_size_bytes(), iter_images(), main(), optimize_until_limit(), recompress_webp()

### Community 31 - "temp-cra-app/package.json"
Cohesion: 0.20
Nodes (9): @types/jest, react@^19.2.5, @types/jest@^27.5.2, typescript@^4.9.5, react, typescript, name, private (+1 more)

### Community 32 - "web/vercel.json"
Cohesion: 0.25
Nodes (7): buildCommand, framework, headers, installCommand, outputDirectory, rewrites, $schema

### Community 33 - "web-vitals"
Cohesion: 0.50
Nodes (3): web-vitals, web-vitals@^2.1.4, reportWebVitals()

### Community 34 - "extends"
Cohesion: 0.50
Nodes (4): react-app, react-app/jest, eslintConfig, extends

### Community 36 - "browserslist"
Cohesion: 0.67
Nodes (3): browserslist, development, production

### Community 47 - "export_official_cards_csv.py"
Cohesion: 0.46
Nodes (7): fetch_cards_payload(), flatten_cards(), main(), normalize_card_id(), parse_args(), to_csv_rows(), versions_for_rarity()

### Community 48 - "run_incremental_official_flow.py"
Cohesion: 0.21
Nodes (14): build_name(), detect_delimiter(), download_new_images(), expand_version_rows(), fetch_cards_payload(), main(), matches_scope(), normalize_id() (+6 more)

## Knowledge Gaps
- **2 isolated node(s):** `react-app`, `react-app/jest`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 233 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@testing-library/react` connect `@testing-library/react` to `App.tsx`, `temp-cra-app/package.json`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **What connects `react-app`, `react-app/jest` to the rest of the system?**
  _2 weakly-connected nodes found - possible missing edges._
- **Should `App.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.07650273224043716 - nodes in this community are weakly interconnected._
- **Why does `react-router` connect `CollectionPage.tsx` to `web/package.json`, `motion.tsx`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Should `motion.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.08108108108108109 - nodes in this community are weakly interconnected._
- **Why does `dependencies` connect `dependencies` to `web-vitals`, `@testing-library/jest-dom`, `@testing-library/dom`, `@testing-library/react`, `@testing-library/user-event`, `postcss@^8.5.13`, `react-dom@^19.2.5`, `@supabase/supabase-js@^2.105.1`, `tailwindcss@^3.4.17`, `@types/node@^16.18.126`, `@types/react-dom@^19.2.3`, `temp-cra-app/package.json`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.07254623044096728 - nodes in this community are weakly interconnected._