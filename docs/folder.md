# The folder

How your spaces look as files: the layout of your ohm folder, what a block's file says, and what happens when you add, rename or delete files.

<a id="layout"></a>

## The layout

```
ohm.mira/
  card.json                 your card (from ohm; read only)
  collections/              your spaces
    Reading/                a space
      _collection.md        the space's colour and description
      Light at dusk.md      a block
      Light at dusk.jpg     its picture, beside it
    Recipes/
      Miso soup.md
    A thought.md            a block in no space
  .ohm/state.json           what was last in step; leave it alone
```

- Every space is a folder directly inside `collections/`. A space inside another space is still its own folder here, beside the others.
- A block in no space sits at the top of `collections/`.
- A block in several spaces has one file, in one of its spaces' folders. Its other spaces are listed in the file.
- File names come from a block's title, or its first words, or the linked page's title. Two blocks with the same name become `Name` and `Name 2`.

<a id="block-file"></a>

## A block's file

A block's file is Markdown with a few lines of details at the top (front matter, which Obsidian and most editors understand), then its words:

```
---
id: 3m2abcdxyz22k
kind: link
title: The slow web
url: https://example.com/slow-web
channels: [Ideas]
created: 2026-12-01T09:30:00.000Z
updated: 2026-12-02T18:04:12.000Z
---

A note to myself about why this matters.
```

| | |
| --- | --- |
| `id` | Which block this is. Leave it as it is. |
| `kind` | post, image, video, article or link. |
| `title` | The block's title, if it has one. |
| `url` | A link's address. |
| `description` | An article's description. |
| `channels` | The block's other spaces, besides the folder it is in. |
| `media`, `alt` | Its pictures or video, beside the file, and their descriptions. |
| `created`, `updated` | When it was made and last changed. |

<a id="new"></a>

## Making things from files

- **A new `.md` file** in a space's folder becomes a new block in that space. A file with a `url:` line becomes a link. Text over 1,000 characters, text with headings, or a file with a `title:` line becomes an article. Anything else becomes a post.
- **A picture or video** dropped into a space's folder on its own becomes a picture or video block.
- **A new folder** inside `collections/` becomes a new space.
- **Renaming a folder** renames the space.

<a id="changing"></a>

## Changing and deleting

- Edit a block's file to change its words or details. Moving it to another space's folder moves it.
- Deleting a block's file deletes the block. Deleting a space's folder deletes the space. (See [when lots of files disappear](https://docs.ohmmmm.com/sync.md#guard).)
- `card.json` is written by ohm. Change your card in ohm instead.
- Leave `.ohm/state.json` alone: it is how the folder knows what was last in step.

<a id="export"></a>

## Bigger than one folder

The zip from **Download everything** is laid out the same way, so an export and a synced folder can be read with the same tools. See [Export and delete](https://docs.ohmmmm.com/export.md).

---
ohm is new and changes often. These docs describe ohm as it runs today at app.ohmmmm.com. Anything not built yet is marked Planned.
All pages: https://docs.ohmmmm.com/llms.txt
