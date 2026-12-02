-- Setup tabella possedute utente per Pokemon: Buio Pesto
-- Mantiene lo stesso pattern RLS delle altre tabelle user_cards.

create table if not exists public.user_cards_pokemon_bp (
  user_id uuid not null references auth.users(id) on delete cascade,
  card_uuid uuid not null references public.cards_pokemon_bp(card_id) on delete cascade,
  card_id uuid,
  version text,
  created_at timestamptz not null default now(),
  primary key (user_id, card_uuid)
);

create unique index if not exists user_cards_pokemon_bp_user_card_uidx
  on public.user_cards_pokemon_bp(user_id, card_uuid);

alter table public.user_cards_pokemon_bp enable row level security;

drop policy if exists "Users can read their own user_cards_pokemon_bp" on public.user_cards_pokemon_bp;
create policy "Users can read their own user_cards_pokemon_bp"
on public.user_cards_pokemon_bp
for select
to authenticated
using (auth.uid() = user_id);

drop policy if exists "Users can insert their own user_cards_pokemon_bp" on public.user_cards_pokemon_bp;
create policy "Users can insert their own user_cards_pokemon_bp"
on public.user_cards_pokemon_bp
for insert
to authenticated
with check (auth.uid() = user_id);

drop policy if exists "Users can update their own user_cards_pokemon_bp" on public.user_cards_pokemon_bp;
create policy "Users can update their own user_cards_pokemon_bp"
on public.user_cards_pokemon_bp
for update
to authenticated
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

drop policy if exists "Users can delete their own user_cards_pokemon_bp" on public.user_cards_pokemon_bp;
create policy "Users can delete their own user_cards_pokemon_bp"
on public.user_cards_pokemon_bp
for delete
to authenticated
using (auth.uid() = user_id);

