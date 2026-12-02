-- Esegui questo script nel SQL Editor di Supabase.
-- Crea una lista "in attesa di arrivo" persistente per utente.

create table if not exists public.pending_cards (
  user_id uuid not null references auth.users(id) on delete cascade,
  card_uuid text not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  primary key (user_id, card_uuid)
);

alter table public.pending_cards enable row level security;

drop policy if exists "Users can read their own pending cards" on public.pending_cards;
create policy "Users can read their own pending cards"
on public.pending_cards
for select
to authenticated
using (auth.uid() = user_id);

drop policy if exists "Users can insert their own pending cards" on public.pending_cards;
create policy "Users can insert their own pending cards"
on public.pending_cards
for insert
to authenticated
with check (auth.uid() = user_id);

drop policy if exists "Users can delete their own pending cards" on public.pending_cards;
create policy "Users can delete their own pending cards"
on public.pending_cards
for delete
to authenticated
using (auth.uid() = user_id);

create or replace function public.set_updated_at()
returns trigger
language plpgsql
as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

drop trigger if exists set_pending_cards_updated_at on public.pending_cards;
create trigger set_pending_cards_updated_at
before update on public.pending_cards
for each row
execute function public.set_updated_at();

