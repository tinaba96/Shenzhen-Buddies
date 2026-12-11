-- Guest reviews. The open review page (/review) lets a tourist post without
-- an account, so a review no longer needs a reviewer: a guest review has no
-- reviewer_id and carries its own name and, optionally, a photo path in the
-- avatars bucket. The one-per-pair unique constraint does not apply to guests,
-- since Postgres treats NULL reviewer_ids as distinct.
--
-- Run by hand in the Supabase SQL editor, like 0017–0021, BEFORE deploying
-- the code that reads guest_name — until then guide profiles show no reviews.

alter table public.reviews alter column reviewer_id drop not null;

alter table public.reviews
  add column if not exists guest_name text
    check (guest_name is null or length(guest_name) between 1 and 60);
alter table public.reviews
  add column if not exists guest_avatar_path text;

-- Every review has an author: an account or a guest name.
alter table public.reviews drop constraint if exists reviews_has_author;
alter table public.reviews add constraint reviews_has_author
  check (reviewer_id is not null or guest_name is not null);
