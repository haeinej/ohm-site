# Data and records

What ohm stores, how it names things, and the record formats used by export and kept ready for public pages and AT Protocol later.

<a id="principles"></a>

## Principles

- **One account, its own rows.** Every row an account owns carries its account id.
- **Ids are TIDs:** 13 characters, sortable by time, as AT Protocol record keys are.
- **Files are named by content:** a CID (CIDv1, raw, SHA-256), the same one an AT Protocol server would give the same bytes. Each file is kept once, at `<account>/<cid>` in R2.
- **Times** are ISO 8601 in UTC.
- **Typed records** for everything a person keeps, so export, later public pages, and a later move to AT Protocol all start from the same shape.

<a id="tables"></a>

## What's stored

| Table | What it holds |
| --- | --- |
| `auth_*` | People, sessions, linked Google and Apple accounts, codes, passkeys, device codes, and AI apps' OAuth clients, tokens and consents. |
| `card` | The card: colour, photo, picture, onboarding step, default space. |
| `handle` | Handles in use, and given-up ones held for 30 days. |
| `channel` | Spaces: title, description, colour, order. |
| `channel_in` | Which spaces sit inside which. |
| `block` | Posts, pictures, videos, articles and links; who added each (`added_by`). |
| `block_channel` | Which spaces a block is in. |
| `block_media` | A block's pictures and video, in order. |
| `blob` | Every stored file once: CID, type, size. |
| `link_preview` | What a linked page says about itself, shared by every block pointing at it. |
| `canvas_card`, `canvas_arrow` | Where things sit on each board; notes; arrows. |
| `block_fts` | Full-text search over blocks and their link previews (SQLite FTS5). |
| `change_log` | What changed, in order, for folder sync. Written by triggers. |
| `ai_access`, `ai_access_space`, `ai_request`, `ai_activity` | Each AI connection's choices, its waiting requests, and what it did. |
| `email_delivery` | Sign-in mail sent, by a keyed hash of the address, to cap sends. |

<a id="records"></a>

## Records

| Record | Key | What it is |
| --- | --- | --- |
| `com.ohmmmm.card` | `self` | The card: `handle`, `color`, `photo`, `image`. |
| `com.ohmmmm.channel` | TID | A space: `title`, `description`, `color`, `position`. |
| `com.ohmmmm.block` | TID | A block: `title`, `channels`, `content`, `createdAt`, `updatedAt`. |

A block's `content` is an open union, one member per kind. Where they overlap, the members follow Bluesky's own shapes, so a bridge is mostly a rename:

| Kind | Member | Follows |
| --- | --- | --- |
| post | `#post`: `text`, `media` | `app.bsky.feed.post` |
| image | `#image`: `images`, `caption` | `app.bsky.embed.images` |
| video | `#video`: `video`, `poster`, `alt`, `aspectRatio`, `durationMs`, `caption` | `app.bsky.embed.video` |
| article | `#article`: `body` (Markdown), `description`, `coverImage` | `site.standard.document` |
| link | `#link`: `url`, `preview`, `embed`, `note` | `app.bsky.embed.external` |

Files appear as ordinary blobs: `{ "$type": "blob", "ref": { "$link": "<cid>" }, "mimeType": "...", "size": 0 }`.

<a id="addresses"></a>

## Addresses

Records are addressed `ohm://<account>/<collection>/<key>`, the shape of `at://`. A block names its spaces this way. Moving to AT Protocol swaps only the first part, the account id for a DID.

<a id="standard-site"></a>

## Public pages, later

**Planned:** when public pages arrive, a person's card maps onto a `site.standard.publication` at `https://ohmmmm.com/@handle`, and each public block onto a `site.standard.document`, with the full block kept in its `content`. Visibility isn't part of a record: it decides where the record lives.

<a id="export"></a>

## Export format

`GET /api/export` returns a zip: `ohm.json` (format `ohm-export-v2`: the account and how it signs in), `card.json` (the card record), `profile/` (the card's pictures), and `collections/`, laid out exactly as a synced folder. See [The folder](https://docs.ohmmmm.com/folder.md).

---
ohm is new and changes often. These docs describe ohm as it runs today at app.ohmmmm.com. Anything not built yet is marked Planned.
All pages: https://docs.ohmmmm.com/llms.txt
