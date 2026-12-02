-- Setup tabella carte Pokemon: Fiamme Spettrali
-- 1) Esegui questo file nel SQL Editor di Supabase
-- 2) Importa poi il CSV Base/cards_pokemon_fiamme_spettrali.csv nella tabella cards_pokemon_fs

create extension if not exists pgcrypto;

create table if not exists public.cards_pokemon_fs (
  uuid uuid primary key default gen_random_uuid(),
  card_id uuid not null unique,
  id integer not null,
  name text not null,
  image_url text,
  "set" text,
  set_variant text not null default 'Set standard',
  rarity text not null,
  rarity_rank smallint not null,
  type text,
  version text,
  source text,
  created_at timestamptz not null default now(),
  constraint cards_pokemon_fs_set_variant_chk
    check (set_variant in ('Set standard', 'Set standard olografico')),
  constraint cards_pokemon_fs_rarity_chk
    check (rarity in ('Comune', 'Rara illustrazione speciale', 'Rara iper Mega')),
  constraint cards_pokemon_fs_rarity_rank_chk
    check (rarity_rank in (3, 9, 10))
);

create unique index if not exists cards_pokemon_fs_unique_variant
  on public.cards_pokemon_fs (id, name, coalesce("set", ''), coalesce(set_variant, ''), coalesce(version, ''));

create index if not exists cards_pokemon_fs_card_id_idx
  on public.cards_pokemon_fs (card_id);

alter table public.cards_pokemon_fs enable row level security;

drop policy if exists "Authenticated users can read cards_pokemon_fs" on public.cards_pokemon_fs;
create policy "Authenticated users can read cards_pokemon_fs"
on public.cards_pokemon_fs
for select
to authenticated
using (true);

