# Graph Report - NarutoMythosCollection  (2026-12-02)

## Corpus Check
- 98 files · ~57,513 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 25 file(s) not represented in the graph (top: .csv 15, (none) 3, .css 3)

## Summary
- 716 nodes · 1490 edges · 55 communities (36 shown, 19 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 5 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3594eb80`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- App.tsx
- SetPage.tsx
- download_ed1_images.py
- App
- MotionEngine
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
- demoRepo.ts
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
- CardViewer.tsx
- types.ts
- set/CardList.tsx
- generate_cards_csv_v2.py
- cards.ts
- supabase.ts

## God Nodes (most connected - your core abstractions)
1. `SetPage()` - 37 edges
2. `compilerOptions` - 16 edges
3. `compilerOptions` - 16 edges
4. `Collection` - 16 edges
5. `CollectionPage()` - 16 edges
6. `formatEur()` - 15 edges
7. `Repo` - 15 edges
8. `CardView` - 15 edges
9. `HomePage()` - 15 edges
10. `compilerOptions` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Props` --references--> `CardView`  [EXTRACTED]
  web/src/pages/set/ExportMenu.tsx → web/src/lib/types.ts
- `AuthProvider()` --calls--> `isDemo()`  [EXTRACTED]
  web/src/auth/AuthProvider.tsx → web/src/lib/repo.ts
- `AuthProvider()` --calls--> `supabase()`  [EXTRACTED]
  web/src/auth/AuthProvider.tsx → web/src/lib/supabase.ts
- `Store` --references--> `CardStatus`  [EXTRACTED]
  web/src/demo/demoRepo.ts → web/src/lib/types.ts
- `CardList()` --calls--> `formatEur()`  [EXTRACTED]
  web/src/pages/set/CardList.tsx → web/src/lib/cards.ts

## Import Cycles
- None detected.

## Communities (55 total, 19 thin omitted)

### Community 0 - "App.tsx"
Cohesion: 0.08
Nodes (43): App(), CollectionRoute(), PrivateRoute(), AppHeader(), AuthContext, AuthContextType, AuthProvider(), useAuth() (+35 more)

### Community 1 - "SetPage.tsx"
Cohesion: 0.19
Nodes (23): buildViews(), groupCards(), priceSource(), sortGroups(), versionIndex(), fileBaseName(), qk, useCollections() (+15 more)

### Community 2 - "download_ed1_images.py"
Cohesion: 0.22
Nodes (14): b64decode_text(), download_entries(), _extract_image_urls_from_html(), fetch_html(), fetch_json(), _file_name_from_url(), _infer_card_id_from_name(), load_cards_from_page() (+6 more)

### Community 3 - "App"
Cohesion: 0.16
Nodes (5): App, build_command(), main(), resolve_defaults(), run_self_test()

### Community 5 - "generate_pokemon_buio_pesto_csv.py"
Cohesion: 0.17
Nodes (12): deterministic_card_uuid(), is_ex_card(), main(), parse_cards_from_pdf(), rarity_for(), rarity_rank_for(), set_variant_for(), type_for() (+4 more)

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
Cohesion: 0.29
Nodes (9): deterministic_card_uuid(), is_ex_card(), main(), parse_cards_from_pdf(), rarity_for(), rarity_rank_for(), set_variant_for(), type_for() (+1 more)

### Community 11 - "dependencies"
Cohesion: 0.18
Nodes (11): react-scripts, dependencies, autoprefixer@^10.5.0, fast-glob@^3.3.3, react-router-dom@^7.14.2, react-scripts@5.0.1, @types/react@^19.2.14, autoprefixer (+3 more)

### Community 12 - "web/package.json"
Cohesion: 0.05
Nodes (50): @radix-ui/react-dropdown-menu, sonner, @tailwindcss/vite, @tanstack/react-query, @tanstack/react-virtual, vaul, vite, @vitejs/plugin-react (+42 more)

### Community 13 - "csv"
Cohesion: 0.30
Nodes (5): load_image_map(), main(), update_cards_csv(), write_sql(), main()

### Community 14 - "manifest.json"
Cohesion: 0.25
Nodes (7): background_color, display, icons, name, short_name, start_url, theme_color

### Community 15 - "compilerOptions"
Cohesion: 0.29
Nodes (6): compilerOptions, allowSyntheticDefaultImports, composite, module, moduleResolution, include

### Community 16 - "CollectionPage.tsx"
Cohesion: 0.08
Nodes (59): motion, react-router, App(), CollectionPage, HomePage, LEGACY_PRESETS, LegacyRedirect(), LoginPage (+51 more)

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
Cohesion: 0.33
Nodes (12): pad(), download(), exportCsv(), exportExcel(), exportNumericList(), HEADERS, numericList(), row() (+4 more)

### Community 22 - "demoRepo.ts"
Cohesion: 0.09
Nodes (17): demoRepo, Fixture, load(), Row, Store, isDemo(), Repo, check() (+9 more)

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
Cohesion: 0.36
Nodes (7): fetch_cards_payload(), flatten_cards(), main(), normalize_card_id(), parse_args(), to_csv_rows(), versions_for_rarity()

### Community 48 - "run_incremental_official_flow.py"
Cohesion: 0.25
Nodes (14): build_name(), detect_delimiter(), download_new_images(), expand_version_rows(), fetch_cards_payload(), main(), matches_scope(), normalize_id() (+6 more)

### Community 49 - "CardViewer.tsx"
Cohesion: 0.28
Nodes (15): cardNumber(), isFoil(), marketSearchUrl(), rarityLabel(), CardTile, BigCard(), CardViewer(), DesktopViewer() (+7 more)

### Community 50 - "types.ts"
Cohesion: 0.30
Nodes (12): CardGroup, CardView, Collection, CollectionTheme, Props, Props, COMPACT, Props (+4 more)

### Community 51 - "set/CardList.tsx"
Cohesion: 0.24
Nodes (8): CardList(), Checkbox(), collator, compare, Sort, sortCards(), SortHeader(), SortKey

### Community 53 - "cards.ts"
Cohesion: 0.33
Nodes (5): eur, eurShort, matchesQuery(), norm(), SortKey

### Community 54 - "supabase.ts"
Cohesion: 0.47
Nodes (4): SUPABASE_KEY, SUPABASE_URL, supabase(), userId()

## Knowledge Gaps
- **2 isolated node(s):** `react-app`, `react-app/jest`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 234 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@testing-library/react` connect `@testing-library/react` to `App.tsx`, `temp-cra-app/package.json`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **What connects `react-app`, `react-app/jest` to the rest of the system?**
  _2 weakly-connected nodes found - possible missing edges._
- **Should `App.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.07650273224043716 - nodes in this community are weakly interconnected._
- **Why does `react-router` connect `CollectionPage.tsx` to `SetPage.tsx`, `web/package.json`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.07254623044096728 - nodes in this community are weakly interconnected._
- **Why does `dependencies` connect `dependencies` to `web-vitals`, `@testing-library/jest-dom`, `@testing-library/dom`, `@testing-library/react`, `@testing-library/user-event`, `postcss@^8.5.13`, `react-dom@^19.2.5`, `@supabase/supabase-js@^2.105.1`, `tailwindcss@^3.4.17`, `@types/node@^16.18.126`, `@types/react-dom@^19.2.3`, `temp-cra-app/package.json`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `compilerOptions` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._