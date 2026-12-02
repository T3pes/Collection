-- Setup tabella possedute utente per Pokemon: Fiamme Spettrali
-- Mantiene lo stesso pattern RLS delle tabelle Naruto, senza modificarle.

create table if not exists public.user_cards_pokemon_fs (
  user_id uuid not null references auth.users(id) on delete cascade,
  card_uuid uuid not null references public.cards_pokemon_fs(card_id) on delete cascade,
  card_id uuid,
  version text,
  created_at timestamptz not null default now(),
  primary key (user_id, card_uuid)
);

create unique index if not exists user_cards_pokemon_fs_user_card_uidx
  on public.user_cards_pokemon_fs(user_id, card_uuid);

alter table public.user_cards_pokemon_fs enable row level security;

drop policy if exists "Users can read their own user_cards_pokemon_fs" on public.user_cards_pokemon_fs;
create policy "Users can read their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for select
to authenticated
using (auth.uid() = user_id);

drop policy if exists "Users can insert their own user_cards_pokemon_fs" on public.user_cards_pokemon_fs;
create policy "Users can insert their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for insert
to authenticated
with check (auth.uid() = user_id);

drop policy if exists "Users can update their own user_cards_pokemon_fs" on public.user_cards_pokemon_fs;
create policy "Users can update their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for update
to authenticated
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

drop policy if exists "Users can delete their own user_cards_pokemon_fs" on public.user_cards_pokemon_fs;
create policy "Users can delete their own user_cards_pokemon_fs"
on public.user_cards_pokemon_fs
for delete
to authenticated
using (auth.uid() = user_id);

