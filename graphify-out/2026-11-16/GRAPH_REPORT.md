# Graph Report - NarutoMythosCollection  (2026-11-16)

## Corpus Check
- 53 files · ~28,573 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 22 file(s) not represented in the graph (top: .csv 14, (none) 3, .css 2)

## Summary
- 357 nodes · 610 edges · 36 communities (20 shown, 16 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f5c580a0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- App.tsx
- csv
- download_ed1_images.py
- App
- csv
- generate_pokemon_buio_pesto_csv.py
- package.json
- compilerOptions
- compilerOptions
- CardList.tsx
- temp-cra-app/package.json
- dependencies
- fast-glob@^3.3.3
- optimize_folder_size.py
- manifest.json
- compilerOptions
- web-vitals
- scripts
- vercel.json
- extends
- @testing-library/jest-dom
- tailwindcss@^3.4.17
- @types/react-dom@^19.2.3
- browserslist
- temp-cra-app/vercel.json
- @testing-library/dom
- @testing-library/react
- @testing-library/user-event
- @types/jest
- react-router-dom@^7.14.2
- @supabase/supabase-js@^2.105.1

## God Nodes (most connected - your core abstractions)
1. `compilerOptions` - 16 edges
2. `compilerOptions` - 16 edges
3. `App` - 12 edges
4. `App()` - 11 edges
5. `main()` - 10 edges
6. `useAuth()` - 10 edges
7. `CardList()` - 10 edges
8. `main()` - 9 edges
9. `main()` - 9 edges
10. `main()` - 9 edges

## Surprising Connections (you probably didn't know these)
- `App()` --calls--> `CardList()`  [EXTRACTED]
  temp-cra-app/src/App.tsx → temp-cra-app/src/pages/CardList.tsx
- `CardList()` --calls--> `useAuth()`  [EXTRACTED]
  temp-cra-app/src/pages/CardList.tsx → temp-cra-app/src/auth/AuthContext.tsx
- `PrivateRoute()` --calls--> `useAuth()`  [EXTRACTED]
  temp-cra-app/src/App.tsx → temp-cra-app/src/auth/AuthContext.tsx
- `CollectionRoute()` --calls--> `useAuth()`  [EXTRACTED]
  temp-cra-app/src/App.tsx → temp-cra-app/src/auth/AuthContext.tsx
- `CollectionRoute()` --calls--> `useCollection()`  [EXTRACTED]
  temp-cra-app/src/App.tsx → temp-cra-app/src/CollectionContext.tsx

## Import Cycles
- None detected.

## Communities (36 total, 16 thin omitted)

### Community 0 - "App.tsx"
Cohesion: 0.12
Nodes (26): App(), CollectionRoute(), PrivateRoute(), AppHeader(), AuthContext, AuthContextType, AuthProvider(), useAuth() (+18 more)

### Community 1 - "csv"
Cohesion: 0.21
Nodes (14): build_name(), detect_delimiter(), download_new_images(), expand_version_rows(), fetch_cards_payload(), main(), matches_scope(), normalize_id() (+6 more)

### Community 2 - "download_ed1_images.py"
Cohesion: 0.12
Nodes (23): b64decode_text(), download_entries(), _extract_image_urls_from_html(), fetch_html(), fetch_json(), _file_name_from_url(), _infer_card_id_from_name(), load_cards_from_page() (+15 more)

### Community 3 - "App"
Cohesion: 0.16
Nodes (5): App, build_command(), main(), resolve_defaults(), run_self_test()

### Community 4 - "csv"
Cohesion: 0.13
Nodes (14): load_image_map(), main(), update_cards_csv(), write_sql(), main(), card_id_from_url(), extract_attr(), extract_front_cards() (+6 more)

### Community 5 - "generate_pokemon_buio_pesto_csv.py"
Cohesion: 0.15
Nodes (18): deterministic_card_uuid(), is_ex_card(), main(), parse_cards_from_pdf(), rarity_for(), rarity_rank_for(), set_variant_for(), type_for() (+10 more)

### Community 6 - "package.json"
Cohesion: 0.07
Nodes (37): dependencies, lucide-react@^0.292.0, postcss-load-config@^6.0.1, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^6.30.3, @supabase/supabase-js@^2.39.5, devDependencies (+29 more)

### Community 7 - "compilerOptions"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+10 more)

### Community 8 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, allowJs, allowSyntheticDefaultImports, esModuleInterop, forceConsistentCasingInFileNames, isolatedModules, jsx, lib (+9 more)

### Community 9 - "CardList.tsx"
Cohesion: 0.18
Nodes (16): CardList(), dbRarity(), EditionPreset, editionPresetLabel(), isPokemonPreset(), normalizeRarity(), parseEditionPreset(), POKEMON_FS_RARITY_ALIASES (+8 more)

### Community 10 - "temp-cra-app/package.json"
Cohesion: 0.20
Nodes (9): @types/node, react@^19.2.5, @types/node@^16.18.126, typescript@^4.9.5, react, typescript, name, private (+1 more)

### Community 11 - "dependencies"
Cohesion: 0.18
Nodes (11): react-scripts, dependencies, autoprefixer@^10.5.0, postcss@^8.5.13, react-dom@^19.2.5, react-scripts@5.0.1, @types/react@^19.2.14, autoprefixer (+3 more)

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

### Community 19 - "extends"
Cohesion: 0.50
Nodes (4): react-app, react-app/jest, eslintConfig, extends

### Community 23 - "browserslist"
Cohesion: 0.67
Nodes (3): browserslist, development, production

## Knowledge Gaps
- **2 isolated node(s):** `react-app`, `react-app/jest`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 113 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@testing-library/react` connect `@testing-library/react` to `App.tsx`, `temp-cra-app/package.json`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **What connects `react-app`, `react-app/jest` to the rest of the system?**
  _2 weakly-connected nodes found - possible missing edges._
- **Should `App.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.11614401858304298 - nodes in this community are weakly interconnected._
- **Why does `dependencies` connect `dependencies` to `@testing-library/user-event`, `@types/jest`, `react-router-dom@^7.14.2`, `@supabase/supabase-js@^2.105.1`, `temp-cra-app/package.json`, `fast-glob@^3.3.3`, `web-vitals`, `@testing-library/jest-dom`, `tailwindcss@^3.4.17`, `@types/react-dom@^19.2.3`, `@testing-library/dom`, `@testing-library/react`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `download_ed1_images.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12299465240641712 - nodes in this community are weakly interconnected._
- **Should `csv` be split into smaller, more focused modules?**
  _Cohesion score 0.1339031339031339 - nodes in this community are weakly interconnected._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.07254623044096728 - nodes in this community are weakly interconnected._