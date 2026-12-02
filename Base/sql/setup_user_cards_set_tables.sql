-- Esegui nel SQL Editor di Supabase.
-- Abilita RLS e policy per le tabelle possedute dei nuovi set.

-- user_cards (set1_ed1)
alter table if exists public.user_cards enable row level security;

delete from public.user_cards a
using public.user_cards b
where a.ctid < b.ctid
  and a.user_id = b.user_id
  and a.card_uuid = b.card_uuid;

create unique index if not exists user_cards_user_card_uidx
on public.user_cards(user_id, card_uuid);

drop policy if exists "Users can read their own user_cards" on public.user_cards;
create policy "Users can read their own user_cards"
on public.user_cards
for select
to authenticated
using (auth.uid() = user_id);

drop policy if exists "Users can insert their own user_cards" on public.user_cards;
create policy "Users can insert their own user_cards"
on public.user_cards
for insert
to authenticated
with check (auth.uid() = user_id);

drop policy if exists "Users can update their own user_cards" on public.user_cards;
create policy "Users can update their own user_cards"
on public.user_cards
for update
to authenticated
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

drop policy if exists "Users can delete their own user_cards" on public.user_cards;
create policy "Users can delete their own user_cards"
on public.user_cards
for delete
to authenticated
using (auth.uid() = user_id);

-- user_cards_2ed
alter table if exists public.user_cards_2ed enable row level security;

delete from public.user_cards_2ed a
using public.user_cards_2ed b
where a.ctid < b.ctid
  and a.user_id = b.user_id
  and a.card_uuid = b.card_uuid;

create unique index if not exists user_cards_2ed_user_card_uidx
on public.user_cards_2ed(user_id, card_uuid);

drop policy if exists "Users can read their own user_cards_2ed" on public.user_cards_2ed;
create policy "Users can read their own user_cards_2ed"
on public.user_cards_2ed
for select
to authenticated
using (auth.uid() = user_id);

drop policy if exists "Users can insert their own user_cards_2ed" on public.user_cards_2ed;
create policy "Users can insert their own user_cards_2ed"
on public.user_cards_2ed
for insert
to authenticated
with check (auth.uid() = user_id);

drop policy if exists "Users can update their own user_cards_2ed" on public.user_cards_2ed;
create policy "Users can update their own user_cards_2ed"
on public.user_cards_2ed
for update
to authenticated
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

drop policy if exists "Users can delete their own user_cards_2ed" on public.user_cards_2ed;
create policy "Users can delete their own user_cards_2ed"
on public.user_cards_2ed
for delete
to authenticated
using (auth.uid() = user_id);

-- user_cards_shiren
alter table if exists public.user_cards_shiren enable row level security;

-- Normalizza i vincoli: evita PK/unique su card_uuid da solo (causa conflitti tra utenti diversi).
alter table if exists public.user_cards_shiren
  drop constraint if exists user_cards_shiren_pkey;

alter table if exists public.user_cards_shiren
  drop constraint if exists user_cards_shiren_card_uuid_key;

drop index if exists public.user_cards_shiren_card_uuid_idx;
drop index if exists public.user_cards_shiren_card_uuid_key;

delete from public.user_cards_shiren a
using public.user_cards_shiren b
where a.ctid < b.ctid
  and a.user_id = b.user_id
  and a.card_uuid = b.card_uuid;

alter table if exists public.user_cards_shiren
  alter column user_id set not null,
  alter column card_uuid set not null;

alter table if exists public.user_cards_shiren
  add constraint user_cards_shiren_pkey primary key (user_id, card_uuid);

create unique index if not exists user_cards_shiren_user_card_uidx
on public.user_cards_shiren(user_id, card_uuid);

drop policy if exists "Users can read their own user_cards_shiren" on public.user_cards_shiren;
create policy "Users can read their own user_cards_shiren"
on public.user_cards_shiren
for select
to authenticated
using (auth.uid() = user_id);

drop policy if exists "Users can insert their own user_cards_shiren" on public.user_cards_shiren;
create policy "Users can insert their own user_cards_shiren"
on public.user_cards_shiren
for insert
to authenticated
with check (auth.uid() = user_id);

drop policy if exists "Users can update their own user_cards_shiren" on public.user_cards_shiren;
create policy "Users can update their own user_cards_shiren"
on public.user_cards_shiren
for update
to authenticated
using (auth.uid() = user_id)
with check (auth.uid() = user_id);

drop policy if exists "Users can delete their own user_cards_shiren" on public.user_cards_shiren;
create policy "Users can delete their own user_cards_shiren"
on public.user_cards_shiren
for delete
to authenticated
using (auth.uid() = user_id);

