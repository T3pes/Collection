-- Bootstrap pulito Pokemon Fiamme Spettrali (non tocca tabelle Naruto)
-- Esegui questo script una sola volta su DB vuoto lato Pokemon.

create extension if not exists pgcrypto;

-- Drop in ordine dipendenze
DROP TABLE IF EXISTS public.user_cards_pokemon_fs;
DROP TABLE IF EXISTS public.cards_pokemon_fs;

create table public.cards_pokemon_fs (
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

create unique index cards_pokemon_fs_unique_variant
  on public.cards_pokemon_fs (id, name, coalesce("set", ''), coalesce(set_variant, ''), coalesce(version, ''));

create index cards_pokemon_fs_card_id_idx
  on public.cards_pokemon_fs (card_id);

alter table public.cards_pokemon_fs enable row level security;

create policy "Authenticated users can read cards_pokemon_fs"
on public.cards_pokemon_fs
for select
to authenticated
using (true);

create table public.user_cards_pokemon_fs (
  user_id uuid not null references auth.users(id) on delete cascade,
  card_uuid uuid not null references public.cards_pokemon_fs(card_id) on delete cascade,
  card_id uuid,
  version text,
  created_at timestamptz not null default now(),
  primary key (user_id, card_uuid)
);

create unique index user_cards_pokemon_fs_user_card_uidx
  on public.user_cards_pokemon_fs(user_id, card_uuid);

alter table public.user_cards_pokemon_fs enable row level security;

create policy "Users can read their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for select
to authenticated
using (auth.uid() = user_id);

create policy "Users can insert their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for insert
to authenticated
with check (auth.uid() = user_id);

create policy "Users can update their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for update
to authenticated
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

create policy "Users can delete their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for delete
to authenticated
using (auth.uid() = user_id);

