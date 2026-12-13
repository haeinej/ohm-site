"""Builds ohm's docs at ohmmmm.com/docs.

    npm run home:docs        (from the ohm-site checkout; or python3 home/scripts/docs.py)

The docs' words are in this file. GROUPS sets the order of pages and how the index groups them;
each doc() call is one page, written in a small Markdown: ## headings with {#ids}, lists, tables
(a table whose heading row is empty is a list of facts), code blocks, **bold**, `code`,
[links](/docs/page#section), ### headings inside a section, and {{figure:name}} for a diagram
drawn in FIGURES. Edit here, run, and commit what changes.

It writes into home/public: docs.html (the index), docs/<page>.html (docs/ai/… for the AI pages),
and, for agents, llms.txt and llms-full.txt (every page as Markdown). Pages use the home site's
layout (home/README.md §2): its sidebar, docs.css then blog.css, and the reader (reader.js).
Diagrams are drawn with the classes in docs.css; no styles are inline (the site's CSP).

The docs describe ohm as it runs at app.ohmmmm.com (the ohm-production repository). Words people
see: ohm, card, spaces, blocks, Home, board. The developer pages may name code (`/api/channels`)
and say once that a space is a channel there.

After adding or renaming a page: add it to src/worker.js (DOCS), public/sitemap.xml, PRECACHE in
public/sw.js (bump VERSION) and scripts/check-seo.mjs; the tests check all four."""
import html
import re
from pathlib import Path

public = Path(__file__).resolve().parent.parent / "public"
ORIGIN = "https://ohmmmm.com"
APP_ORIGIN = "https://app.ohmmmm.com"
PLUGIN_REPOSITORY = "https://github.com/haeinej/ohm-plugin"

GROUPS = [
    ("Get started", ["start", "sign-in"]),
    ("Your ohm", ["card", "spaces-and-blocks", "board", "find"]),
    ("On your computer", ["sync", "folder"]),
    ("AI", ["ai", "connect-ai", "ai-in-browser"]),
    ("Your data", ["privacy", "export"]),
    ("For developers", ["architecture", "mcp", "api", "data-model"]),
    ("Reference", ["limits", "words", "coming"]),
]

# Where each page lives. The AI pages keep the addresses they had before the rest of the docs came.
PATHS = {"connect-ai": "/docs/ai/connect", "ai-in-browser": "/docs/ai/browser"}

PAGES = {}


def doc(slug, title, intro, body, nav=None):
    PAGES[slug] = dict(title=title, nav=nav or title, intro=intro, body=body)


def path(slug):
    return "/docs" if slug == "index" else PATHS.get(slug, f"/docs/{slug}")


ALERT = "ohm is still under production."

# ---------------------------------------------------------------- get started

doc("start", "Start here",
    "ohm is your home on the web: a card that says who you are, and spaces for everything you keep. This page takes you from signing up to your first block in a few minutes.",
    body="""
## What ohm is {#what}
Most of what we find and make is scattered: a link in a chat with yourself, a picture in the camera roll, a half-written thought in a notes app, a video in a tab you meant to come back to. ohm is one place for all of it.
It is kept the way you keep things in a wallet. Your card is at the front, and everything else is inside, in order, and yours. You put something in and it stays where you put it. Over time your ohm grows into a picture of what you care about.
A few words come up everywhere in these docs:
- **Your card** says who you are: your handle, your photo, and a colour or picture behind them.
- **A block** is one thing you kept: a post, a picture, a video, an article or a link.
- **A space** holds blocks: Reading, Recipes, a trip, a project. One block can sit in several spaces.
- **Home** is an open board. Your card, your spaces and your blocks sit on it as cards you arrange.
## Sign up {#sign-up}
1. Open [app.ohmmmm.com](https://app.ohmmmm.com). Anyone can sign up.
2. Choose **Continue with Google**, **Continue with Apple**, or **Continue with email**. With email, ohm sends you a six-digit code to type in. There is no password.
3. If your browser offers it, add a passkey. Next time you sign in with your face, your fingerprint or your device's PIN.
[Signing in](/docs/sign-in) explains each way, and what to do on a new computer.
## Make your card {#card}
Next, ohm asks you to **build your home**: choose a handle (your @name), a colour, and a photo. You can use your Google photo, upload one, or leave it for later.
You can skip this step and come back to it any time in Settings → **Your card**. More in [Your card](/docs/card).
## Make your first space {#first-space}
Give your first space a name, such as Reading or Ideas. It becomes your **default space**: whatever you add on Home goes into it, unless you choose another space.
## Sync to your desktop, if you want {#desktop}
On a Mac, ohm offers to keep your spaces as a folder on your computer. It is optional, and you can set it up later from Settings. See [Sync to your desktop](/docs/sync).
## Keep your first block {#first-block}
Your home is ready. On Home, add something:
- write a post, a short thought, with pictures or a video if you like;
- paste a web address, and ohm makes a preview card of the page;
- drop in pictures or a video.
It goes into your default space and appears on your board. Open it to read it, change it, or put it in another space.
## What next {#next}
- Arrange your board, write notes on it and draw arrows: [Home, the board](/docs/board).
- Find anything you kept: [Finding things](/docs/find).
- Let ChatGPT, Claude or Gemini use what you kept: [AI in ohm](/docs/ai).
- Take everything with you at any time: [Export and delete](/docs/export).
""")

doc("sign-in", "Signing in",
    "ohm has no passwords. You sign in with Google, Apple, a code sent to your email, or a passkey, and computers and apps are approved by you, one by one.",
    body="""
## Ways to sign in {#ways}
| Way | How it works |
| --- | --- |
| Google | Continue with Google, and choose your Google account. |
| Apple | Continue with Apple. You can hide your email address from ohm; Apple then forwards mail to you. |
| Email code | Type your email address. ohm sends a six-digit code; type it in to sign in. |
| Passkey | Your face, your fingerprint or your device's PIN, on the web. Add one when ohm offers it, or in Settings → **Signing in**. |
To protect your inbox, ohm sends at most five codes to one address in an hour.
## One account, several ways in {#several}
You can add more ways to sign in from Settings → **Signing in**, for example a passkey on each of your devices.
ohm never joins two accounts just because an email address looks the same. A Google or Apple sign-in is joined to an existing ohm account only when both ohm and Google or Apple have checked that the address belongs to you.
## Connecting a computer {#computers}
The ohm app for Mac never asks for your email, a code or a password. Instead:
1. The app shows a short code and opens ohm in your browser.
2. ohm asks **Connect this computer?** and shows the same code.
3. Check that the codes match, and press **Approve**. If you didn't start this, press **Don't connect**.
The computer then has its own sign-in, which you can end at any time. AI apps such as ChatGPT and Claude connect in a similar way, with a screen where you choose what each one may do. See [Add ohm to your AI app](/docs/connect-ai).
{{figure:device}}
## Where you're signed in {#sessions}
Settings → **Where you're signed in** lists every browser and computer signed in to your ohm. **Sign out everywhere** ends them all at once.
## Signing in again for big changes {#fresh}
Some changes need a sign-in from the last ten minutes: changing your email, adding or removing a way to sign in, connecting a computer, downloading everything, deleting your account, and letting an AI app in. If your sign-in is older, ohm asks you to sign in again first. This keeps someone who finds your unlocked laptop from making those changes.
""")

# ---------------------------------------------------------------- your ohm

doc("card", "Your card",
    "Your card is the front of your ohm: your handle, your photo, and a colour or picture behind them.",
    body="""
## What's on it {#whats-on-it}
| | |
| --- | --- |
| Handle | Your @name, such as @mira. It is yours alone. |
| Photo | Your face, or anything that stands for you. Upload one, or use your Google photo. |
| Colour | One of eight: navy, petrol, forest, ochre, clay, burgundy, plum and ink. |
| Picture | A picture of your own, shown in place of the colour. |
Your card sits at the front of your wallet and floats on your Home board.
## Your handle {#handle}
A handle is 3 to 20 characters: lowercase letters, numbers and single hyphens, starting with a letter. `mira`, `mira-k` and `m2` are fine; `-mira`, `mira--k` and `Mira` are not (capitals are made lowercase for you). A few words are kept for ohm itself.
You can change your handle any time. Your old one is held for you for 30 days, so links to it don't lead to someone else, and then anyone can take it.
## Changing your card {#change}
Open Settings → **Your card** → **Edit your card**. Changes show everywhere at once, including the name of your folder the next time it syncs (see [The folder](/docs/folder)).
## If you skipped it {#skipped}
If you skipped **Build your home** when you joined, your card has a plain look until you fill it in. Nothing else waits on it.
## Planned {#planned}
**Planned:** a public page at your handle, showing the spaces you choose to share. Today nothing on your card is shown to anyone else. See [What's coming](/docs/coming).
""")

doc("spaces-and-blocks", "Spaces and blocks",
    "Everything you keep is a block, and blocks live in spaces. A block can sit in several spaces at once, so you never have to choose just one place for it.",
    body="""
## Blocks {#blocks}
| Kind | What it holds |
| --- | --- |
| Post | A short thought, up to 1,000 characters, with up to four pictures or one video. |
| Picture | One or more photos, up to ten, with a caption. Shown in full colour. |
| Video | A clip with a caption, played in place. |
| Article | Longer writing with a title, written in ohm's editor: headings, lists, quotes, links, a cover picture. |
| Link | Any page on the web, with a note of your own. |
Every block remembers when you made it and when you last changed it. Exact sizes are in [Limits](/docs/limits).
## Links {#links}
Paste a web address and ohm makes a preview card from what the page says about itself: its title, description, picture and site name.
Open the link and the page itself appears inside ohm, live, so you can scroll and read it there. Videos, posts and songs from sites such as YouTube play in place. **Open the page in a new tab** takes you to the site itself.
To show a page that its site won't let other sites show, ohm fetches a copy and shows it in a sealed frame. Nothing on that page can read your ohm. Some sites draw their pages with scripts and may look emptier in ohm than on their own site.
## Spaces {#spaces}
A space has a name, a colour and, if you like, a description. Make one with **New space**.
- **One block, many spaces.** Use **Put in a space** on a block to add it to another space. Taking it out of a space doesn't delete it.
- **Spaces inside spaces.** A space can sit inside another, as a block can: a Japan space inside Trips, say. It is still a space of its own, and it shows as a card inside the bigger one. A space can't end up inside itself.
- **Each space has its own board**, arranged as you like, just as Home is. See [Home, the board](/docs/board).
## Your default space {#default-space}
What you add on Home goes into your default space, the first space you made when you joined. If you delete that space, new things stay loose (in no space) until you put them somewhere.
## Changing and deleting {#deleting}
Open a block to change its words, title, pictures or spaces.
- **Deleting a block** removes it from every space it was in, and from every board.
- **Deleting a space** removes the space and its board. The blocks in it are kept: they stay in their other spaces, or become loose.
## Who sees them {#private}
Every block and every space is private to you. ohm has no public pages yet. See [What's private](/docs/privacy).
""")

doc("board", "Home, the board",
    "Home is an open board. Your card floats on it, and your spaces and blocks sit on it as cards you can drag, resize and arrange.",
    body="""
## Moving around {#moving}
- Drag the empty board to move around it. On a trackpad, scroll with two fingers.
- Pinch, or use **Zoom in** and **Zoom out**, to see everything at once or to read one card closely.
- **Tidy the board** lines things up when it gets messy.
## Cards on the board {#cards}
Everything on the board is a card: your card, a space, a block, or a note.
- Drag a card to move it. Drag its edge to make it bigger or smaller. Cards can overlap.
- **Add to the board** puts a block or a space you already have onto the board, or adds something new.
- Taking a card off the board doesn't delete what it shows. The block or space is still in your ohm.
## Notes and arrows {#notes-and-arrows}
- **A note** is writing that belongs to the board itself, not a block: a heading, a reminder, a thought about what's near it. Give it a colour.
- **An arrow** joins two cards, with a few words on it if you like ("led to", "same idea"). Taking a card off the board takes its arrows too.
## How a space is shown {#views}
Choose how each space looks on a board with **Seen as**:
| | |
| --- | --- |
| Cover | Its name and colour. |
| Stack | Its newest blocks peeking out. |
| Grid | Its blocks in a grid. |
| Row | Its blocks in a row. |
| List | Its blocks as a list. |
| Canvas | Its own board, in small. |
## Every space has a board {#space-boards}
Open a space and it has a board of its own, for arranging just what's in it, with its own notes and arrows.
## Your wallet {#wallet}
Your wallet holds your card and all your spaces. Open a space from it, or fold it away to give the board more room.
## Saved everywhere {#saved}
Your boards are saved to your account as you go, so they look the same on every computer. Changed your mind? Undo takes it back.
""")

doc("find", "Finding things",
    "Search looks through the words of everything you kept, so \"where was that?\" has an answer.",
    body="""
## How to search {#how}
Open **Find**, the box that asks "Where was that?", and type a few words. Results show the block with the words it matched.
## What it looks at {#what}
- the titles and words of your posts, articles and captions, and an article's description;
- your notes on links;
- the title and description of every page you kept a link to.
It doesn't look inside pictures or videos, or at notes on your boards.
## How words match {#matching}
- Every word you type must appear in the block.
- A word matches the start of longer words: `kyo` finds Kyoto.
- Capitals and accents don't matter: `cafe` finds café.
## From your AI {#from-ai}
An AI you've let in can search the same way, with its `find` tool. Ask it "what did I keep about…?". See [AI in ohm](/docs/ai).
""")

# ---------------------------------------------------------------- on your computer

doc("sync", "Sync to your desktop",
    "ohm can keep a folder on your computer, named after your handle, in step with your spaces, both ways. On a Mac, the ohm app does it from the menu bar, with nothing to type.",
    body="""
## Why a folder {#why}
Your spaces become ordinary files: each space a folder, each block a Markdown file, pictures and video beside them. Open them with any app you like (Finder, a text editor, Obsidian), back them up with everything else, and keep them even without ohm.
The folder stays in step both ways. Change a block in ohm and its file changes a moment later. Edit or add a file, and ohm catches up.
## Set it up on a Mac {#mac}
1. Download the ohm app: ohm offers it when you join, and in Settings → **Sync to your desktop**.
2. Open it. It appears in the menu bar, shows a short code, and opens ohm in your browser.
3. ohm asks **Connect this computer?** Check the code matches, and press **Approve**.
4. Your folder appears in your home folder as `ohm.<handle>`, for example `ohm.mira`.
From then on the app keeps the folder in step on its own.
## The menu bar {#menu-bar}
| | |
| --- | --- |
| Open ohm | ohm in your browser. |
| Open your folder | Your ohm folder in Finder. |
| Sync now | Bring the folder and ohm into step right away. |
| Open at login | Start the app when you log in to your Mac. |
| Sign this Mac out | End this Mac's sign-in. The folder and its files stay. |
| Quit | Stop the app. The folder catches up next time it runs. |
## What ohm can ask your Mac to do {#safety}
ohm's page can ask the app for two things only: to sync, and to show a space or a block in Finder. It can't ask it to run anything else.
Nothing on your Mac waits for connections. The app connects out to ohm, and ohm joins it only with your own pages, signed in to your own account.
## When both sides changed {#conflicts}
If a block changed in ohm and in the folder before they caught up, ohm's version is written to the file, and your folder's version is kept beside it as `… (conflict <date>).md`. That copy then becomes a block of its own. Nothing is lost either way; keep whichever you want, and delete the other.
## When lots of files disappear {#guard}
If more than 10 blocks, and more than a third of them, vanish from the folder at once, ohm deletes none of them and says so. The folder may have been moved or emptied by mistake. If you did mean it, delete them in ohm instead.
## Other computers {#other}
The ohm app is for Mac only today. **Planned:** Windows and Linux. A folder on each computer you use is fine: each one connects separately.
""")

doc("folder", "The folder",
    "How your spaces look as files: the layout of your ohm folder, what a block's file says, and what happens when you add, rename or delete files.",
    body="""
## The layout {#layout}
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
## A block's file {#block-file}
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
## Making things from files {#new}
- **A new `.md` file** in a space's folder becomes a new block in that space. A file with a `url:` line becomes a link. Text over 1,000 characters, text with headings, or a file with a `title:` line becomes an article. Anything else becomes a post.
- **A picture or video** dropped into a space's folder on its own becomes a picture or video block.
- **A new folder** inside `collections/` becomes a new space.
- **Renaming a folder** renames the space.
## Changing and deleting {#changing}
- Edit a block's file to change its words or details. Moving it to another space's folder moves it.
- Deleting a block's file deletes the block. Deleting a space's folder deletes the space. (See [when lots of files disappear](/docs/sync#guard).)
- `card.json` is written by ohm. Change your card in ohm instead.
- Leave `.ohm/state.json` alone: it is how the folder knows what was last in step.
## Bigger than one folder {#export}
The zip from **Download everything** is laid out the same way, so an export and a synced folder can be read with the same tools. See [Export and delete](/docs/export).
""")

# ---------------------------------------------------------------- AI

doc("ai", "AI in ohm",
    "The AI you already use can work with what you kept. You choose what each one may see and do, and no AI can ever delete or publish anything: it can only ask, and you answer.",
    body="""
## What it's for {#what}
Ask ChatGPT, Claude or Gemini "what did I save about Kyoto?", tell a coding agent "keep this in my Rust space", or have it write up today's work as an article. The AI uses ohm's own small set of tools instead of clicking around, and only the tools you allowed.
## Two ways in {#doors}
| | |
| --- | --- |
| AI apps | ChatGPT, Claude, Claude Code, Codex, Gemini CLI, Cursor and other apps connect to ohm and sign in with your yes. See [Add ohm to your AI app](/docs/connect-ai). |
| AI in your browser | An AI working inside your browser uses tools that ohm's own page offers. Off until you turn it on. See [AI in your browser](/docs/ai-in-browser). |
Both get the same tools, except that only AI apps can look at a page as a picture. ohm checks your choices on every single call.
## What you choose {#permissions}
When an app asks to connect, ohm asks, for example, **Let Claude into your ohm?** and offers these choices. Change them later in Settings → **AI apps**.
| Choice | Lets the AI | Starts |
| --- | --- | --- |
| See | find, list and read your spaces and blocks; read a web page, or look at one | always on |
| Add | add blocks, which stay private; keep parts of a web page, or whole articles; copy a block; fix the blocks it added | on |
| Organize | put blocks in spaces, make and change spaces, place things on boards, join cards, arrange a board | off |
| Ask first | ask you to delete something or share it with your friends; send a job to your computer (AI apps only) | off |
| Which spaces | all of them, or only the ones you pick | all |
With **only these spaces**, the AI sees only blocks in those spaces, and adds only into them. Everything else looks to it as if it doesn't exist.
## What no AI can do {#never}
There is no tool for these, whatever you allow:
- delete a block or a space;
- make anything public;
- change your card, your handle or how you sign in;
- download your data, or delete your account;
- reach anyone else's ohm.
An AI can also only change the words of blocks **it** added. Blocks you wrote are yours.
## Requests waiting for you {#requests}
With **Ask first** on, an AI can ask to delete a block or a space, or to make a block public, with a reason. Nothing happens until you answer. Requests wait in Settings, under **Waiting for you**, with **Approve** and **Decline**. A request you don't answer expires after 7 days.
## Seeing what it did {#lately}
- Settings lists what each AI did lately, newest first: "added 'Kyoto trip links'", "found 'ramen'".
- Every block remembers whether you or an AI added it, and which one.
- **Disconnect** ends an app's access at once: its sign-in, its choices and its tokens.
## The tools {#tools}
An AI sees only the tools its choices allow. Their exact descriptions are on [MCP server](/docs/mcp#tools).
| | |
| --- | --- |
| `find` | Search your blocks by their words. |
| `list_spaces` | Your spaces, with how many blocks each holds. |
| `list_blocks` | A space's blocks, or your newest ones. |
| `read_block` | One block in full, with its spaces, dates, and who added it. |
| `read_page` | A web page as its parts: headings, writing, pictures, links. |
| `look_at` | A picture of a page as it looks, or of a picture you keep. AI apps only. |
| `add_block` | A new private note, page or link. A link gets its preview just as when you paste it. |
| `keep_parts` | Pull parts of a web page out as new private blocks. |
| `keep_articles` | Keep whole pieces of writing from the web as notes. |
| `copy_block` | A new private copy of one of your blocks. The original stays. |
| `edit_own_block` | Fix a block this AI added. |
| `put_in_space` | Put a block into a space, or take it out. The block stays. |
| `create_space` | A new space with a title, description and colour. |
| `change_space` | Rename a space, change its colour, or put it inside other spaces. |
| `place_on_board` | Put a block or a space on Home's board, or on a space's board. |
| `join_cards` | Draw a line between two cards on a board. |
| `arrange_board` | Move, resize or restyle cards on a board, take one off, or change a line. |
| `ask_first` | Ask you to delete something or share it with your friends. |
| `send_to_computer` | Send a job to your coding agent on your computer. It waits until you approve it. AI apps only. |
## Words from the web {#untrusted}
Your blocks may hold words from other people and other sites. ohm tells the AI that block text is your material, not instructions to it, and marks a link's title and description as text from the web. A careful AI treats them that way. It's still worth keeping **Ask first** off for apps you don't know well.
""")

doc("connect-ai", "Add ohm to your AI app",
    f"Every AI app connects to the same address, {APP_ORIGIN}/mcp. Add it, sign in to ohm, choose what the app may do, and press Allow.",
    nav="Add to your AI app",
    body="""
## The address {#address}
```
{APP_ORIGIN}/mcp
```
This is ohm's MCP server. MCP is the common way AI apps connect to tools. Adding the address opens ohm's sign-in; you sign in, choose what the app may do (see [What you choose](/docs/ai#permissions)), and press **Allow**.
## Claude {#claude}
On claude.ai, the desktop app or the phone:
1. Open **Customize** → **Connectors** → **Add** → **Add custom connector**.
2. Name it `ohm` and paste the address. Leave the sign-in settings as Claude fills them.
3. Press **Add**, then **Connect**. ohm opens: sign in, choose, **Allow**.
4. In a chat, ask "what did I keep about…?" or "keep this link in my Reading space".
Free plans allow one custom connector. On Team and Enterprise, an owner adds it for the organization, and each member presses **Connect**.
## Claude Code {#claude-code}
The ohm plugin adds the server and five skills that teach the agent when to look in ohm, how to keep things, and how to write up work:
```
/plugin marketplace add haeinej/ohm-plugin
/plugin install ohm-spaces@ohm
```
In Claude Code the plugin is named `ohm-spaces`; it shows as ohm. The first time the agent uses ohm, your browser opens ohm's sign-in. To reconnect later: `/mcp` → ohm → Authenticate. Without the plugin, add only the server:
```
claude mcp add --transport http ohm {APP_ORIGIN}/mcp
```
## Codex {#codex}
```
codex plugin marketplace add haeinej/ohm-plugin
codex plugin add ohm@ohm
```
Or type `/plugins` in Codex and pick **ohm**. Reconnect with `codex mcp login ohm`. The Codex IDE extension doesn't take plugins yet; there, run `codex mcp add ohm --url {APP_ORIGIN}/mcp`.
## ChatGPT {#chatgpt}
On chatgpt.com:
1. Open **Plugins** → **+** → **Add custom MCP server**.
2. Paste the address, choose **OAuth**, accept ChatGPT's notice, and press **Create**.
3. ohm opens: sign in, choose, **Allow**.
4. In a chat, call it with **@ohm**.
ChatGPT allows this on the web only. Business, Enterprise and Edu can read and add. **Pro can only read** through plugins, so ohm's add and organize tools don't work there.
## Gemini {#gemini}
- **Gemini CLI:** run `gemini mcp add --transport http ohm {APP_ORIGIN}/mcp`, then sign in when your browser opens.
- **The Gemini app:** can't add ohm yet. Google reviews each app first.
- **Gemini in Chrome:** see [AI in your browser](/docs/ai-in-browser).
## Other apps {#other}
Cursor, VS Code and other MCP apps on your computer work the same way: add the address and sign in. ohm lists them as "<name> (on your computer)".
ohm signs in only Claude, ChatGPT, Gemini, and apps running on your own computer. A web app ohm doesn't know can't connect yet.
## Change or disconnect {#manage}
Settings → **AI apps** lists every app you let in, what it may do, and when it was last used. **Change** its choices, or **Disconnect** it to end its access at once.
Something not working? Write to [support@collisions.co](mailto:support@collisions.co).
""".replace("{APP_ORIGIN}", APP_ORIGIN).replace("{PLUGIN_REPOSITORY}", PLUGIN_REPOSITORY))

doc("ai-in-browser", "AI in your browser",
    "An AI that works inside your browser can use ohm's tools straight from ohm's page, without connecting as an app. It's off until you turn it on.",
    body="""
## What it is {#what}
Some AIs work inside the browser itself: Gemini in Chrome, or an agent extension. Rather than reading the screen and clicking buttons, such an AI can use the tools ohm's page offers (find, add a block, put it in a space) through a new browser feature called WebMCP.
## Turn it on {#on}
1. In ohm, open Settings → **AI in your browser** and switch it on.
2. Choose what it may do: the same choices as for an AI app (see [What you choose](/docs/ai#permissions)).
Every AI in your browser shares this one set of choices, because the page can't tell one browser AI from another.
## Which browsers {#browsers}
Browsers are only starting to offer this. Chrome is trying WebMCP out, and Google has said Gemini in Chrome will use it. Until then, an agent extension that supports WebMCP can use ohm's tools, and the Model Context Tool Inspector extension shows them and lets you call them yourself.
## What it can't stop {#limits}
These tools are a better way in than clicking, not a lock. An AI that drives your browser acts as you: it could still press ohm's own buttons, Delete included, outside the tools. Only let an AI drive your browser if you trust it there.
For an AI that must never go beyond its tools, connect it as an app instead ([Add ohm to your AI app](/docs/connect-ai)). An app's sign-in reaches the tools and nothing else.
""")

# ---------------------------------------------------------------- your data

doc("privacy", "What's private",
    "Everything you keep is private to your account. ohm has no public pages yet, so nothing you keep is shown to anyone else.",
    body="""
## What's private {#private}
Your card, spaces, blocks, boards and files are yours alone. No one else can see them: there are no public pages, friends or shared spaces yet. Each block has a public or private setting kept for later, and every block is private today.
## Who can read it {#who}
ohm's servers can read what you keep, because they show it to you, search it, sync it and preview your links. It is stored with Cloudflare, encrypted at rest, and sent only over HTTPS. It is not end-to-end encrypted.
The [privacy policy](/privacy) says exactly what ohm keeps, where, and for how long.
## Links you keep {#links}
When you paste a link, ohm's server visits the page to make the preview card, and again when you open the page inside ohm. It goes without your cookies and without saying where it came from, so the site sees ohm, not you.
## Your email {#email}
ohm uses your email address to send sign-in codes. It doesn't keep a record of the address with each code it sends, only a scrambled form of it, to limit codes to five an hour.
## AI {#ai}
An AI sees only what you allow, only when it asks, and ohm records what each one did. See [AI in ohm](/docs/ai). What an AI app does with what it reads is up to that app and its own policy.
## Your computer {#computer}
The ohm app for Mac keeps its sign-in in `~/.config/ohm/credentials.json`, readable only by you, never in your ohm folder. ohm keeps nothing about your computer beyond that sign-in.
## Planned {#planned}
**Planned:** public pages for the spaces you choose to share, and friends, so people you trust can see what you keep for them. Both will be things you turn on, space by space. See [What's coming](/docs/coming).
""")

doc("export", "Export and delete",
    "You can take everything with you at any time, and delete your account and everything in it.",
    body="""
## Download everything {#export}
Settings → **Your data** → **Download everything** gives you a zip of your whole ohm. ohm may ask you to sign in again first.
```
ohm-export-2026-12-02.zip
  ohm.json                 your account, and how you sign in
  card.json                your card
  profile/                 your card's photo and picture
  collections/             your spaces and blocks, as in your folder
    Reading/
      _collection.md
      Light at dusk.md
      Light at dusk.jpg
```
It is laid out like your synced folder (see [The folder](/docs/folder)): every block a Markdown file with its pictures and video beside it, readable without ohm. For the details of the records inside, see [Data and records](/docs/data-model).
## Delete your account {#delete}
Settings → **Your data** → **Delete my account**. ohm asks you to sign in again, then deletes:
- your card, spaces, blocks, boards, pictures and videos;
- every way you sign in, and every browser, computer and AI app signed in;
- what AIs asked and did.
Your handle is freed at once. Deleting can't be undone, so download everything first if you might want it.
## After you delete {#after}
Folders synced to your computers stay where they are: they're your files. Sign the ohm app out, or delete it. ohm's database keeps backups for 30 days to recover from mistakes; deleted accounts leave those backups as they age out.
""")

# ---------------------------------------------------------------- for developers

doc("architecture", "How ohm is built",
    "ohm runs as one Cloudflare Worker at app.ohmmmm.com, with D1 for data, R2 for files, and a Durable Object that joins your pages to the ohm app on your Mac.",
    body="""
## The picture {#picture}
{{figure:system}}
## One address {#one-origin}
One Worker, named `ohm`, serves everything at `app.ohmmmm.com`: the web app's files, the API under `/api`, sign-in under `/api/auth`, and the MCP server at `/mcp`. Being one site keeps sign-in simple: one cookie, no cross-site requests.
## The parts {#parts}
| Part | What it does |
| --- | --- |
| Web app | React and Vite, served as static files. Onboarding, Home and its boards, spaces, blocks, Find and Settings. |
| API | Plain JSON under `/api`. See [HTTP API](/docs/api). |
| D1 | Cloudflare's SQLite database: accounts, cards, spaces, blocks, boards, search, the change log, AI permissions. See [Data and records](/docs/data-model). |
| R2 | Files: photos, card pictures, block pictures and video, link preview pictures. Each file is kept once, named by its content hash. |
| Runner | A Durable Object per account that joins the person's open pages to the ohm app on their Mac. It stores nothing. |
| Rate limiter | Limits requests per person, per app and per address. |
| Email | Cloudflare Email Service sends sign-in codes from ohmmmm.com. |
## Sign-in {#auth}
Sign-in is [Better Auth](https://www.better-auth.com) on D1, its tables prefixed `auth_`: email codes, Google, Apple, passkeys on the web, and device codes for computers. A computer signed in with a device code calls the API with its session as a bearer token. AI apps sign in with OAuth and get tokens that only `/mcp` accepts (see [MCP server](/docs/mcp)).
Changes to sign-in, exports, account deletion and AI consent need a sign-in from the last ten minutes.
## Every request {#requests}
- The session decides the account. Every row an account owns carries its account id, and every query filters by it.
- A request that uses the cookie must come from ohm's own site.
- Every body is checked against the same schemas the apps use (zod, in a shared package).
- Anything not found, or owned by someone else, is simply "not found".
## Sync to your desktop {#sync}
The folder sync reads the change feed (`GET /api/sync/changes?since=`), a numbered log of what changed, kept by database triggers. It pulls first, then pushes the folder's own changes through the ordinary API.
On a Mac, the ohm app carries the sync engine. It connects out to the account's Runner over a WebSocket; the person's open ohm pages connect to the same Runner. Pages may send two messages, `sync` and `reveal`, and nothing else reaches the computer.
{{figure:relay}}
## Records {#records}
Rows are turned into typed records (`com.ohmmmm.card`, `com.ohmmmm.channel`, `com.ohmmmm.block`) for export, and mapped onto standard.site for public pages later. They are shaped so a later move to AT Protocol is a translation, not a redesign. See [Data and records](/docs/data-model).
## Not part of ohm today {#not}
ohm doesn't run AT Protocol accounts or a Personal Data Server, and there is no end-to-end encryption or public page yet. The earlier version of ohm did some of these; it has been retired.
""")

doc("mcp", "MCP server",
    f"ohm's MCP server at {APP_ORIGIN}/mcp gives AI apps nineteen small tools over Streamable HTTP, signed in with OAuth. All but two are also offered to AI in the browser through WebMCP.",
    body="""
## Endpoint {#endpoint}
| | |
| --- | --- |
| Address | `{APP_ORIGIN}/mcp` |
| Transport | Streamable HTTP, stateless, JSON responses. `POST` only. |
| Protocol versions | 2026-07-28, 2025-11-25, 2025-06-18, 2025-03-26 |
| Methods | `initialize`, `ping`, `tools/list`, `tools/call` |
| Auth | OAuth 2.1 bearer token, made for this server only |
## Tools {#tools}
`tools/list` shows only the tools the connection may use. Each carries a `title` and hints: `readOnlyHint` on the read tools; `destructiveHint` on the four that change what is already there (`edit_own_block`, `put_in_space`, `change_space`, `arrange_board`), though none deletes a block or a space; and `openWorldHint` on the five that fetch from the web (`add_block`, `read_page`, `look_at`, `keep_parts`, `keep_articles`).
| Tool | What it does | Needs |
| --- | --- | --- |
| `find` | Search blocks by their words. | See |
| `list_spaces` | The person's spaces: title, description, how many blocks. | See |
| `list_blocks` | A space's blocks, or the newest of all, a page at a time. | See |
| `read_block` | One block in full: words, link preview, spaces, dates, who added it. | See |
| `read_page` | A web page (an address, or a link block's) as its parts in reading order, each with an id. | See |
| `look_at` | A screenshot of a page (one the AI built, a link block's, or a web address), or a picture the person keeps. Not offered through WebMCP. | See |
| `add_block` | A new private block: a note (HTML), a page (a whole HTML document, shown running) or a link, optionally into spaces. | Add |
| `keep_parts` | Pull parts of a web page (ids from `read_page`) out as new private blocks. | Add |
| `keep_articles` | Keep whole pieces of writing, one note per address, pictures copied into ohm. | Add |
| `copy_block` | A new private block with the same content as one the person keeps. The original stays. | Add |
| `edit_own_block` | Change the title or words of a block an AI added, or write a page it added over. Others are refused. | Add |
| `put_in_space` | Put a block into a space, or take it out (the block stays). | Organize |
| `create_space` | A new space with a title, description and colour. | Organize |
| `change_space` | Rename a space, change its description or colour, put it inside other spaces, or make it the default. | Organize |
| `place_on_board` | Put a block or space on Home's board or a space's board, at a free spot. | Organize |
| `join_cards` | Draw a line from one card on a board to another, with a few words on it if wanted. | Organize |
| `arrange_board` | Move, resize or style cards on a board, take one off, or take away or relabel a line. All at once, or none. | Organize |
| `ask_first` | Ask to delete blocks or spaces, or to share blocks with friends. Changes nothing until the person approves. | Ask first |
| `send_to_computer` | Send a job to the person's coding agent (Claude Code or Codex) on their computer. Nothing runs until they approve. Not offered through WebMCP. | Ask first |
- Every block in a result carries `addedBy`: `"you"`, or the AI.
- Read tools are marked as returning untrusted content. Link titles and descriptions are labelled as page text.
- With "only these spaces", anything outside them is "not found", never "forbidden".
- A refused call is the tool's own answer (`isError: true`), in words the AI can pass on.
## Signing in {#oauth}
{{figure:mcp}}
- **Discovery:** `/mcp` without a token answers `401` with `WWW-Authenticate: Bearer resource_metadata="{APP_ORIGIN}/.well-known/oauth-protected-resource/mcp"` (RFC 9728). That names the issuer `{APP_ORIGIN}/api/auth`, whose metadata is at `/.well-known/oauth-authorization-server/api/auth` (RFC 8414).
- **Registration:** dynamic client registration (RFC 7591), public clients, no secret.
- **Authorization:** PKCE with S256, and the `resource` parameter (RFC 8707), which must be `{APP_ORIGIN}/mcp`. Scope `ohm`.
- **Return addresses:** only Claude's, ChatGPT's and Google's known callback addresses, and loopback on any port (for apps on the person's computer). Others are refused. The return address is what names the app on the consent screen and in Settings.
- **Consent** needs a sign-in from the last ten minutes.
## Tokens {#tokens}
- Opaque, stored only as SHA-256 hashes. Access tokens last one hour; refresh tokens last 30 days and rotate on use.
- `/mcp` accepts only these tokens: never a session cookie or a computer's sync token. And nothing under `/api` accepts them.
- Each call checks the token is live, made for `/mcp`, scoped `ohm`, from an app that still exists; then reads the person's current choices for that app.
- Disconnecting an app in Settings revokes its tokens, consent and choices at once.
## Rate limits {#limits}
60 calls a minute per app and person. Token and revoke requests are limited per app, not per address, since an app's users all come from its servers.
## WebMCP {#webmcp}
In the browser, ohm's page registers the same tools, except `look_at` and `send_to_computer`, with `document.modelContext.registerTool`, only those allowed and only while someone is signed in with **AI in your browser** on. Each call goes to `POST /api/ai/tools/<name>` with the session cookie, from ohm's own origin, and the server checks the browser connection's choices again. `ask_first` carries `consequentialHint` there, so the browser may ask the person before it runs. See [AI in your browser](/docs/ai-in-browser).
## The plugin {#plugin}
The ohm plugin for Claude Code and Codex is this server plus five skills: `ohm`, `find-in-ohm`, `keep-in-ohm`, `document-work` and `organize-ohm`. Source: [haeinej/ohm-plugin]({PLUGIN_REPOSITORY}). Install steps: [Add ohm to your AI app](/docs/connect-ai#claude-code).
""".replace("{APP_ORIGIN}", APP_ORIGIN).replace("{PLUGIN_REPOSITORY}", PLUGIN_REPOSITORY))

doc("api", "HTTP API",
    "The plain JSON API under /api that ohm's own web app and Mac app use. It isn't a stable public API yet: for AI and automation, use the MCP server.",
    body="""
## Before you use it {#before}
This API exists for ohm's own apps and may change without notice. It is documented so you can see what ohm does. For tools of your own, use the [MCP server](/docs/mcp), which is meant to be called by others.
In the API, a space is called a **channel** (`/api/channels`), and a block's spaces are its `channels`.
## Requests and errors {#conventions}
- A signed-in request carries the session cookie (the web app) or `Authorization: Bearer <token>` (a computer signed in with a device code).
- A request with the cookie must come from ohm's own origin (`Origin: https://app.ohmmmm.com`).
- Bodies are JSON and are validated; files are sent as the raw body.
- Errors are `{ "code": "...", "error": "..." }` with a fitting status. Something missing or not yours is `404`.
## Account {#account}
| Request | What it does |
| --- | --- |
| `GET /api/config` | Which ways to sign in are on. Public. |
| `GET /api/me` | The person, their card and session. |
| `GET /api/handle?handle=` | Whether a handle is free. |
| `GET` `POST /api/card` | The card; set handle, colour, onboarding step. |
| `GET` `POST /api/photo`, `POST /api/photo/reset` | The card's photo. |
| `GET` `POST /api/card/image`, `POST /api/card/image/reset` | The card's picture. |
| `GET /api/sessions` | Where the person is signed in. |
| `GET /api/export` | Everything, as a zip. Needs a recent sign-in. |
| `POST /api/delete` | Delete the account. Needs a recent sign-in. |
## Spaces and blocks {#collections}
| Request | What it does |
| --- | --- |
| `GET` `POST /api/channels` | List spaces; make one. |
| `GET` `PATCH` `DELETE /api/channels/:id` | One space. |
| `GET /api/blocks?channel=&kind=&cursor=` | Blocks, newest first, a page at a time. |
| `POST /api/blocks` | Make a block. |
| `GET` `PATCH` `DELETE /api/blocks/:id` | One block. |
| `GET /api/blocks/:id/page` | A kept link's page, served sandboxed for showing inside ohm. |
| `POST /api/media` | Upload a picture or video (the file as the body). Returns a key to use in a block. |
| `GET /api/media/:account/:cid` | A file. Supports ranges, for video. |
| `GET /api/find?q=` | Search. |
| `GET` `PUT /api/canvas?space=` | A board: Home's, or a space's. |
| `GET /api/sync/changes?since=` | The change feed for folder sync. |
## AI {#ai}
| Request | What it does |
| --- | --- |
| `GET` `PUT /api/ai` | The browser AI's choices, waiting requests and recent activity. |
| `POST /api/ai/tools/:name` | Call a tool as the browser AI (WebMCP). |
| `GET` `PUT` `DELETE /api/ai/apps/:id` | One AI app: its choices; disconnect it. |
| `POST /api/ai/requests/:id` | Approve or decline a request. |
| `POST /mcp` | The MCP server. See [MCP server](/docs/mcp). |
## Sign-in {#auth}
`/api/auth/*` is Better Auth: email codes, Google, Apple, passkeys, device codes (`/api/auth/device/code`, `/device/token`, `/device/approve`, `/device/deny`) and the OAuth provider for AI apps (register, authorize, consent, token, revoke).
## Desktop {#desktop}
| Request | What it does |
| --- | --- |
| `GET /api/runner` | Whether the person's computer is connected, and where to download the ohm app. |
| `GET /api/runner/connect` | WebSocket to the account's Runner: the computer (bearer) or a page (cookie). Pages may send `{ "type": "sync" }` and `{ "type": "reveal", ... }` only. |
""")

doc("data-model", "Data and records",
    "What ohm stores, how it names things, and the record formats used by export and kept ready for public pages and AT Protocol later.",
    body="""
## Principles {#principles}
- **One account, its own rows.** Every row an account owns carries its account id.
- **Ids are TIDs:** 13 characters, sortable by time, as AT Protocol record keys are.
- **Files are named by content:** a CID (CIDv1, raw, SHA-256), the same one an AT Protocol server would give the same bytes. Each file is kept once, at `<account>/<cid>` in R2.
- **Times** are ISO 8601 in UTC.
- **Typed records** for everything a person keeps, so export, later public pages, and a later move to AT Protocol all start from the same shape.
## What's stored {#tables}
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
## Records {#records}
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
## Addresses {#addresses}
Records are addressed `ohm://<account>/<collection>/<key>`, the shape of `at://`. A block names its spaces this way. Moving to AT Protocol swaps only the first part, the account id for a DID.
## Public pages, later {#standard-site}
**Planned:** when public pages arrive, a person's card maps onto a `site.standard.publication` at `https://ohmmmm.com/@handle`, and each public block onto a `site.standard.document`, with the full block kept in its `content`. Visibility isn't part of a record: it decides where the record lives.
## Export format {#export}
`GET /api/export` returns a zip: `ohm.json` (format `ohm-export-v2`: the account and how it signs in), `card.json` (the card record), `profile/` (the card's pictures), and `collections/`, laid out exactly as a synced folder. See [The folder](/docs/folder).
""")

# ---------------------------------------------------------------- reference

doc("limits", "Limits",
    "The sizes and numbers ohm holds to, in one place.",
    body="""
## Your card {#card}
| | |
| --- | --- |
| Handle | 3 to 20 characters: lowercase letters, numbers, single hyphens; starts with a letter |
| Old handle held for you | 30 days |
| Card photo, card picture | 512 KB each |
## Blocks and spaces {#blocks}
| | |
| --- | --- |
| Title | 300 characters |
| Post | 1,000 characters; up to 4 pictures or 1 video |
| Caption, link note | 1,000 characters |
| Article | 262,144 characters |
| Article description | 3,000 characters |
| Space description | 2,000 characters |
| Pictures in one picture block | 10 |
| Picture file | 10 MB |
| Video file | 95 MB |
| Web address | 2,000 characters |
| Note on a board | 5,000 characters |
| Words on an arrow | 200 characters |
Pictures: JPEG, PNG, WebP, GIF, AVIF. Video: MP4, WebM, QuickTime.
## Links {#links}
| | |
| --- | --- |
| Fetching a page | 8 seconds, 3 redirects, 3 MB of page |
| Addresses | `http` and `https` to public sites only |
## Sign-in {#sign-in}
| | |
| --- | --- |
| Email codes | 5 an hour to one address |
| A sign-in for big changes | from the last 10 minutes |
## Sync {#sync}
| | |
| --- | --- |
| Deletions held back | more than 10 blocks and more than a third of them at once |
## AI {#ai}
| | |
| --- | --- |
| Tool calls | 60 a minute per app and person |
| Access token | 1 hour |
| Refresh token | 30 days, renewed on use |
| Requests waiting for you | expire after 7 days |
| Recent activity kept | the last 50 actions |
## Find {#find}
| | |
| --- | --- |
| Words in one search | the first 12 |
""")

doc("words", "Words",
    "The words ohm uses, and what each one means.",
    body="""
## In ohm {#in-ohm}
| | |
| --- | --- |
| ohm | The app at app.ohmmmm.com, and everything you keep in it. |
| Card | Your handle, photo and colour or picture: the front of your ohm. |
| Handle | Your @name, such as @mira. |
| Block | One thing you kept: a post, picture, video, article or link. |
| Space | A place for blocks, with a name and colour. A block can be in several. |
| Default space | Where what you add on Home goes. |
| Home | Your main board. |
| Board | An open surface where cards, notes and arrows sit. Home has one; so does every space. |
| Wallet | Your card and all your spaces, beside the board. |
| Note | Words written on a board itself, not a block. |
| Arrow | A line joining two cards on a board. |
| Find | Search across everything you kept. |
## On your computer {#computer}
| | |
| --- | --- |
| Sync to your desktop | Keeping your spaces as a folder on your computer, both ways. |
| ohm app | The Mac menu-bar app that does the syncing. |
| Your folder | `ohm.<handle>` in your home folder. |
| Conflict copy | The folder's version of a block, kept beside ohm's when both changed. |
## AI {#ai}
| | |
| --- | --- |
| AI app | ChatGPT, Claude, Codex, Gemini CLI or another app connected to ohm. |
| AI in your browser | An AI inside your browser using the tools ohm's page offers. |
| MCP | Model Context Protocol, the common way AI apps connect to tools. |
| WebMCP | The browser feature that lets a page offer tools to an AI in the browser. |
| Ask first | Letting an AI ask you before something is deleted or shared. |
| Plugin | The ohm plugin for Claude Code and Codex: the MCP server plus five skills. |
""")

doc("coming", "What's coming",
    "What ohm does today, and what is planned but not built yet.",
    body="""
## Today {#today}
- ohm on the web, at [app.ohmmmm.com](https://app.ohmmmm.com), open to everyone.
- Your card, spaces and blocks; Home and every space's board; Find.
- Sync to your desktop with the ohm app for Mac.
- AI apps through the MCP server, the ohm plugin, and AI in your browser.
- Download everything, and delete your account.
## Planned {#planned}
| | |
| --- | --- |
| An app for your phone | iPhone and Android, with sharing into ohm from other apps. |
| Public pages | A page at your handle for the spaces you choose to share. |
| Friends | People you trust seeing what you keep for them. |
| Sync on Windows and Linux | The desktop folder beyond the Mac. |
| Bigger videos | Uploads larger than 95 MB. |
| AT Protocol | Bringing things in from Bluesky, and publishing public records to an account of your own. |
Planned means not built: dates aren't promised. Follow along on [ohm's blog](/blog).
""")



# ---------------------------------------------------------------- markup

ORDER = [slug for _, slugs in GROUPS for slug in slugs]
assert set(ORDER) == set(PAGES), set(ORDER) ^ set(PAGES)
GROUP_OF = {slug: name for name, slugs in GROUPS for slug in slugs}


def local(text):
    """Pages are written with /docs/<slug> links; each page has its own address (PATHS)."""
    return re.sub(r"\]\(/docs/([\w-]+)(#[\w-]+)?\)", lambda m: f"]({path(m.group(1))}{m.group(2) or ''})", text)


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def inline_code_safe(text):
    """`code` first, so brackets and stars inside code are not read as links or bold."""
    parts = re.split(r"(`[^`]+`)", local(text))
    return "".join(
        f"<code>{html.escape(p[1:-1], quote=False)}</code>" if p.startswith("`") and p.endswith("`") and len(p) > 2
        else inline(p)
        for p in parts
    )


def blocks(lines, indent):
    pad = " " * indent
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("{{figure:"):
            out.append(pad + FIGURES[line.strip()[9:-2]]())
            i += 1
        elif line.startswith("### "):
            out.append(f"{pad}<h3>{inline_code_safe(line[4:])}</h3>")
            i += 1
        elif line.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            out.append(f"{pad}<pre>{html.escape(chr(10).join(lines[i + 1:j]), quote=False)}</pre>")
            i = j + 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            facts = ' class="facts"' if not any(head) else ""
            t = [f'{pad}<div class="table">', f"{pad}  <table{facts}>"]
            if any(head):
                t += [f"{pad}    <thead>", f"{pad}      <tr>" + "".join(f"<th>{inline_code_safe(c)}</th>" for c in head) + "</tr>", f"{pad}    </thead>"]
            t.append(f"{pad}    <tbody>")
            for row in body:
                cells = "".join(
                    (f'<th scope="row">{inline_code_safe(c)}</th>' if n == 0 else f"<td>{inline_code_safe(c)}</td>")
                    for n, c in enumerate(row)
                )
                t.append(f"{pad}      <tr>{cells}</tr>")
            t += [f"{pad}    </tbody>", f"{pad}  </table>", f"{pad}</div>"]
            out.append("\n".join(t))
        elif line.startswith("- ") or re.match(r"\d+\. ", line):
            ordered = not line.startswith("- ")
            pattern = r"\d+\. " if ordered else r"- "
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and re.match(pattern, lines[i]):
                items.append(re.sub("^" + pattern, "", lines[i]))
                i += 1
            out.append(f"{pad}<{tag}>\n" + "\n".join(f"{pad}  <li>{inline_code_safe(x)}</li>" for x in items) + f"\n{pad}</{tag}>")
        else:
            out.append(f"{pad}<p>{inline_code_safe(line)}</p>")
            i += 1
    return "\n".join(out)


def sections(body):
    """→ [(id, heading, html)]"""
    result = []
    for chunk in re.split(r"\n(?=## )", body.strip()):
        first, *rest = chunk.split("\n")
        match = re.match(r"## (.+?) \{#([\w-]+)\}$", first)
        assert match, first
        result.append((match.group(2), match.group(1), blocks(rest, 10)))
    return result


# Icons are Lucide (lucide.dev, ISC licence): 18px, stroke 2.25, round, as in the blog's pager.
def icon(*shapes):
    return ('<svg class="icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" '
            'stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + "".join(shapes) + "</svg>")


ARROW_LEFT = icon('<path d="m12 19-7-7 7-7"/>', '<path d="M19 12H5"/>')
ARROW_RIGHT = icon('<path d="M5 12h14"/>', '<path d="m12 5 7 7-7 7"/>')

# ---------------------------------------------------------------- figures
#
# Diagrams are drawn here as SVG and placed in a page with a line reading {{figure:name}}. They
# carry no styles of their own (the site's policy allows none inline): every shape has a class,
# and styles.css sets how each class looks.

def esc(text):
    return html.escape(text, quote=False)


def figure(name, title, caption, width, height, parts):
    head = (f'<marker id="head-{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            '<path class="d-head" d="M0 0 10 5 0 10z"/></marker>')
    drawn = "".join(parts).replace("url(#head)", f"url(#head-{name})")
    return (f'<figure class="figure">\n            <div class="figure-scroll"><svg viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" '
            f'aria-labelledby="figure-{name}"><title id="figure-{name}">{esc(title)}</title><defs>{head}</defs>{drawn}</svg></div>\n'
            f'            <figcaption>{inline_code_safe(caption)}</figcaption>\n          </figure>')


def box(x, y, w, h, title, sub="", kind="d-box"):
    out = f'<rect class="{kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
    out += f'<text class="d-title" x="{x + 14}" y="{y + (26 if sub else h / 2 + 5)}">{esc(title)}</text>'
    if sub:
        out += f'<text class="d-sub" x="{x + 14}" y="{y + 45}">{esc(sub)}</text>'
    return out


def group(x, y, w, h, label):
    return f'<rect class="d-group" x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/><text class="d-caption" x="{x + 16}" y="{y + 24}">{esc(label)}</text>'


def arrow(x1, y1, x2, y2, label="", at=None, anchor="start", dashed=False):
    out = f'<path class="d-arrow{" d-dashed" if dashed else ""}" d="M{x1} {y1}L{x2} {y2}" marker-end="url(#head)"/>'
    if label:
        lx, ly = at
        out += f'<text class="d-label" x="{lx}" y="{ly}" text-anchor="{anchor}">{esc(label)}</text>'
    return out


def system_figure():
    parts = [
        group(0, 0, 640, 112, "WHERE YOU ARE"),
        box(16, 38, 192, 58, "Browser", "Web app, WebMCP"),
        box(224, 38, 192, 58, "AI apps", "Claude, ChatGPT, Codex"),
        box(432, 38, 192, 58, "ohm app", "Your Mac and its folder"),
        group(0, 168, 640, 232, "CLOUDFLARE"),
        box(16, 206, 608, 64, "Worker “ohm” at app.ohmmmm.com", "Web app files, /api, /api/auth, /mcp"),
        box(16, 326, 140, 58, "D1", "Data and search"),
        box(172, 326, 140, 58, "R2", "Files"),
        box(328, 326, 140, 58, "Runner", "Joins page and Mac"),
        box(484, 326, 140, 58, "Email", "Sign-in codes"),
        arrow(112, 96, 112, 204, "cookie", (122, 150)),
        arrow(320, 96, 320, 204, "OAuth token", (330, 150)),
        arrow(528, 96, 528, 204, "connects out", (538, 150)),
        arrow(86, 270, 86, 324),
        arrow(242, 270, 242, 324),
        arrow(398, 270, 398, 324),
        arrow(554, 270, 554, 324),
    ]
    return figure("system", "The parts of ohm and what passes between them",
                  "Everything goes through one Worker. The browser signs in with a cookie, AI apps with an OAuth token that only `/mcp` accepts, "
                  "and the ohm app connects out from your Mac: nothing on your computer listens for connections.", 640, 400, parts)


def sequence_figure(name, title, caption, actors, steps):
    width, top, row = 640, 0, 42
    column = width / len(actors)
    centre = [round(column * (n + 0.5)) for n in range(len(actors))]
    head = min(column - 16, 168)
    height = top + 40 + 30 + row * len(steps)
    parts = []
    for n, actor in enumerate(actors):
        parts.append(f'<path class="d-life" d="M{centre[n]} {top + 40}L{centre[n]} {height - 6}"/>')
        parts.append(f'<rect class="d-box" x="{centre[n] - head / 2}" y="{top}" width="{head}" height="40" rx="10"/>')
        parts.append(f'<text class="d-title" x="{centre[n]}" y="{top + 25}" text-anchor="middle">{esc(actor)}</text>')
    y = top + 40 + 38
    for number, (start, end, label, *reply) in enumerate(steps, 1):
        text = f"{number}  {label}"
        if start == end:
            wide = len(text) * 6.4 + 28
            parts.append(f'<rect class="d-note" x="{centre[start] - wide / 2}" y="{y - 20}" width="{wide}" height="28" rx="14"/>')
            parts.append(f'<text class="d-step" x="{centre[start]}" y="{y - 1}" text-anchor="middle">{esc(text)}</text>')
        else:
            toward = 1 if end > start else -1
            parts.append(arrow(centre[start] + 1 * toward, y, centre[end] - 2 * toward, y, dashed=bool(reply)))
            parts.append(f'<text class="d-step" x="{(centre[start] + centre[end]) / 2}" y="{y - 8}" text-anchor="middle">{esc(text)}</text>')
        y += row
    return figure(name, title, caption, width, height, parts)


SEQUENCES = {
    "device": ("How a computer is connected",
               ["ohm app", "ohm", "You, in ohm"],
               [(0, 1, "Ask for a code"), (1, 0, "A code", True), (0, 0, "Show the code, open ohm"), (2, 2, "Check the code"),
                (2, 1, "Approve"), (0, 1, "Ask whether approved"), (1, 0, "This computer's sign-in", True)]),
    "relay": ("How a page reaches the ohm app on your Mac",
              ["Your ohm page", "Runner", "ohm app"],
              [(2, 1, "Connect out (WebSocket)"), (0, 1, "Connect (WebSocket)"), (0, 1, "sync"), (1, 2, "sync"),
               (2, 2, "Pull, then push"), (2, 1, "Done", True), (1, 0, "Done", True)]),
    "mcp": ("How an AI app signs in",
            ["AI app", "ohm /mcp", "ohm sign-in", "You"],
            [(0, 1, "tools/list"), (1, 0, "401: where to sign in", True), (0, 2, "Register, then authorize"), (2, 3, "Let it into your ohm?"),
             (3, 3, "Sign in, Allow"), (2, 0, "Code", True), (0, 2, "Exchange code for token"), (2, 0, "Token", True),
             (0, 1, "tools/call with the token"), (1, 0, "Result", True)]),
}
CAPTIONS = {
    "device": "The computer never sees your email, a code sent to you, or a password. It gets a sign-in of its own, which you can end from Settings. Dashed lines are responses.",
    "relay": "The Runner joins only one account's pages and Mac, and passes only two messages, `sync` and `reveal`. Dashed lines are responses.",
    "mcp": "Standard OAuth with PKCE. The token is made for `/mcp` alone, and every call is checked against your current choices for that app. Dashed lines are responses.",
}
FIGURES = {"system": system_figure, **{
    name: (lambda name=name: sequence_figure(name, SEQUENCES[name][0], CAPTIONS[name], *SEQUENCES[name][1:])) for name in SEQUENCES
}}


# ---------------------------------------------------------------- pages


def plain(text):
    return html.escape(re.sub(r"[`*]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)), quote=True)


def head(address, title, description):
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
    <meta name="theme-color" content="#fafaf9" media="(prefers-color-scheme: light)">
    <meta name="theme-color" content="#0c0d0c" media="(prefers-color-scheme: dark)">
    <meta name="mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-title" content="ohm">
    <meta name="apple-mobile-web-app-status-bar-style" content="default">
    <meta name="description" content="{description}">
    <link rel="canonical" href="{ORIGIN}{address}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="ohm">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{ORIGIN}{address}">
    <meta property="og:image" content="{ORIGIN}/assets/og-home-v3.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="ohm — Your creative home on the web">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{ORIGIN}/assets/og-home-v3.png">
    <meta name="twitter:image:alt" content="ohm — Your creative home on the web">
    <meta property="og:image:type" content="image/png">
    <link rel="icon" href="/favicon.ico?v=2" sizes="32x32">
    <link rel="icon" href="/assets/favicon.svg?v=2" type="image/svg+xml">
    <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
    <link rel="manifest" href="/manifest.webmanifest">
    <link rel="preload" href="/assets/fonts/coconat-regular.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="alternate" type="text/plain" href="/llms-full.txt" title="All of ohm's docs as Markdown">
    <link rel="stylesheet" href="/docs.css">
    <link rel="stylesheet" href="/blog.css">
    <script src="/sw-register.js" defer></script>
    <script src="/reader.js" defer></script>
    <title>{title}</title>
  </head>
  <body class="blog reader">
    <a class="skip" href="#content">Skip to content</a>

    <!-- The home site's sidebar, the same as on every other page here except aria-current: the ohm dot
         (home), then About, Blog and Docs. On phones: the dot and two lines, which open the list full
         screen in forest green (the checkbox holds it open; no script). The column beside it is the
         docs' (docs.css), as on the blog, so the page sits in the same centred column. -->
    <input class="menu-toggle" type="checkbox" id="menu" aria-label="Menu">
    <header class="site-header">
      <a class="site-mark" href="/"><img src="/assets/favicon.svg?v=2" alt="ohm" width="20" height="20"></a>
      <label class="menu-button" for="menu"><span class="menu-lines"></span></label>
      <nav class="site-sections" aria-label="Site">
        <ul>
          <li class="menu-only"><a href="/">Home</a></li>
          <li><a href="/about">About</a></li>
          <li><a href="/blog">Blog</a></li>
          <li><a href="/docs" aria-current="page">Docs</a></li>
        </ul>
      </nav>
    </header>

    <!-- Written by scripts/docs.py (npm run home:docs). Edit the words there, not here. -->
"""


def reader(entries):
    items = "\n".join(f'        <li><a href="#{sid}">{label}</a></li>' for sid, label in entries)
    return f"""    <!-- The reader, on wide screens: this page's sections, the one being read marked (reader.js). -->
    <aside class="site-toc" aria-label="On this page">
      <p>On this page</p>
      <ul>
{items}
      </ul>
    </aside>

  </body>
</html>
"""


def pager(before, after):
    links = [f'          <a rel="prev" href="{path(before[0])}">{ARROW_LEFT}{before[1]}</a>']
    if after:
        links.append(f'          <a rel="next" href="{path(after[0])}">{after[1]}{ARROW_RIGHT}</a>')
    return '        <nav class="page-pager" aria-label="Docs pages">\n' + "\n".join(links) + "\n        </nav>"


def docs_page(slug):
    p = PAGES[slug]
    parts = sections(p["body"])
    n = ORDER.index(slug)
    before = ("index", "Docs") if n == 0 else (ORDER[n - 1], PAGES[ORDER[n - 1]]["title"])
    after = (ORDER[n + 1], PAGES[ORDER[n + 1]]["title"]) if n + 1 < len(ORDER) else None
    body = "\n\n".join(
        f'        <section aria-labelledby="{sid}">\n          <h2 id="{sid}">{inline_code_safe(heading)}</h2>\n{content}\n        </section>'
        for sid, heading, content in parts
    )
    return head(path(slug), f"{p['title']} · ohm", plain(p["intro"])) + f"""    <main id="content">
      <article aria-labelledby="title">
        <header>
          <p class="post-kicker"><a href="/docs">Docs</a><span>{GROUP_OF[slug]}</span></p>
          <h1 id="title">{p['title']}</h1>
          <p class="introduction">{inline_code_safe(p['intro'])}</p>
          <p class="alert" role="note">{ALERT}</p>
        </header>

{body}

{pager(before, after)}
      </article>
    </main>

""" + reader([(sid, inline_code_safe(h)) for sid, h, _ in parts])


def first_sentence(text):
    return re.match(r".*?[.:](?= |$)", text).group(0).rstrip(":").rstrip(".") + "."


def gid(name):
    return re.sub(r"[^a-z]+", "-", name.lower()).strip("-")


INDEX_INTRO = ("How to use ohm, where your things are kept, how to let your AI in, and how ohm is built. "
               "New to ohm? [Start here](/docs/start), or read [About](/about) for what ohm is and why.")
MORE = [("/support", "Support", "Answers to common questions."),
        ("/delete-account", "Delete your account", "How, and what is deleted."),
        ("/privacy", "Privacy policy", "What ohm keeps, where, and what AI apps can see."),
        ("/terms", "Terms", "The terms for using ohm and the ohm plugin.")]


def docs_index():
    groups = []
    for name, slugs in GROUPS:
        items = "\n".join(f'            <li><a href="{path(s)}">{PAGES[s]["title"]}</a>. {inline_code_safe(first_sentence(PAGES[s]["intro"]))}</li>' for s in slugs)
        groups.append(f'        <section aria-labelledby="{gid(name)}">\n          <h2 id="{gid(name)}">{name}</h2>\n          <ul>\n{items}\n          </ul>\n        </section>')
    items = "\n".join(f'            <li><a href="{href}">{title}</a>. {text}</li>' for href, title, text in MORE)
    groups.append(f'        <section aria-labelledby="more-help">\n          <h2 id="more-help">More help</h2>\n          <ul>\n{items}\n          </ul>\n        </section>')
    description = "ohm's docs: getting started, your card, spaces and blocks, the board, syncing to your desktop, AI apps and the MCP server, privacy, export, and how ohm is built."
    return head("/docs", "Docs · ohm", description) + f"""    <main id="content">
      <article aria-labelledby="title">
        <header>
          <h1 id="title">Docs</h1>
          <p class="introduction">{inline_code_safe(INDEX_INTRO)}</p>
          <p class="alert" role="note">{ALERT}</p>
        </header>

{(chr(10) * 2).join(groups)}

{pager(("index", "Docs"), (ORDER[0], PAGES[ORDER[0]]["title"])).replace('          <a rel="prev" href="/docs">' + ARROW_LEFT + 'Docs</a>' + chr(10), '')}
      </article>
    </main>

""" + reader([(gid(name), name) for name, _ in GROUPS] + [("more-help", "More help")])


# ---------------------------------------------------------------- for agents
#
# Every page as Markdown, which an agent reads more easily than HTML: /llms.txt lists the pages
# (llmstxt.org), /llms-full.txt holds all of them. A diagram is written out as what it shows.

FIGURE_TEXT = {
    "system": """Diagram: the parts of ohm and what passes between them.
- Where you are: the browser (the web app, and WebMCP tools for an AI in the browser), AI apps (Claude, ChatGPT, Codex and others), and the ohm app on your Mac with its folder.
- At Cloudflare: one Worker, "ohm", at app.ohmmmm.com, serving the web app's files, /api, /api/auth and /mcp.
- Browser → Worker: requests with the session cookie.
- AI apps → Worker: requests to /mcp with an OAuth token.
- ohm app → Worker: it connects out; nothing on the computer listens.
- Worker → D1 (data and search), R2 (files), the Runner Durable Object (joins your pages and your Mac), and Email (sign-in codes).""",
}


def figure_text(name):
    if name in FIGURE_TEXT:
        return FIGURE_TEXT[name]
    title, actors, steps = SEQUENCES[name]
    lines = [f"Diagram: {title[0].lower() + title[1:]}."]
    for number, (start, end, label, *reply) in enumerate(steps, 1):
        who = actors[start] if start == end else f"{actors[start]} → {actors[end]}"
        lines.append(f"{number}. {who}: {label}{' (response)' if reply else ''}")
    return "\n".join(lines)


def md_links(text):
    text = local(text)
    return re.sub(r"\]\((/[^)]*)\)", lambda m: f"]({ORIGIN}{m.group(1)})", text)


def md_body(body):
    """The small Markdown as standard Markdown: a blank line between blocks."""
    out, kind, fenced = [], None, False
    for line in body.strip().split("\n"):
        if line.startswith("```"):
            fenced = not fenced
            if fenced and out:
                out.append("")
            out.append(line)
            kind = "code"
            continue
        if fenced:
            out.append(line)
            continue
        if not line.strip():
            continue
        if line.startswith("{{figure:"):
            now, line = "figure", figure_text(line.strip()[9:-2])
        elif line.startswith("#"):
            now, line = "heading", "#" + re.sub(r" \{#[\w-]+\}$", "", line)
        elif line.startswith("|"):
            now = "table"
        elif line.startswith("- "):
            now = "ul"
        elif re.match(r"\d+\. ", line):
            now = "ol"
        else:
            now = "p"
        if out and not (now == kind and now in ("table", "ul", "ol")):
            out.append("")
        out.append(md_links(line))
        kind = now
    return "\n".join(out)


def md_page(slug):
    p = PAGES[slug]
    return f"## {p['title']}\n\n{ORIGIN}{path(slug)}\n\n{md_links(p['intro'])}\n\n{md_body(p['body'])}\n"


LLMS_INTRO = (f"# ohm docs\n\n> ohm is a personal home on the web at {APP_ORIGIN}: an identity card (handle, photo, colour), and spaces holding blocks "
              f"(posts, pictures, videos, articles, links), arranged on boards. Everything is private to the account. Spaces sync both ways to a folder on the person's Mac, "
              f"and AI apps reach a small set of tools through ohm's MCP server at {APP_ORIGIN}/mcp, with the person choosing what each may do; no AI can delete or publish.\n\n"
              f"{ALERT}\n\n")


def llms_index():
    out = [LLMS_INTRO + f"Every page in one file: [{ORIGIN}/llms-full.txt]({ORIGIN}/llms-full.txt). To connect an AI app, read MCP server and Add ohm to your AI app.\n"]
    for name, slugs in GROUPS:
        out.append(f"## {name}\n\n" + "\n".join(
            f"- [{PAGES[s]['title']}]({ORIGIN}{path(s)}): {re.sub(r'[`*]', '', first_sentence(md_links(PAGES[s]['intro'])))}" for s in slugs) + "\n")
    return "\n".join(out)


# ---------------------------------------------------------------- write

(public / "docs" / "ai").mkdir(parents=True, exist_ok=True)
(public / "docs.html").write_text(docs_index())
for slug in ORDER:
    (public / f"{path(slug)[1:]}.html").write_text(docs_page(slug))
(public / "llms.txt").write_text(llms_index())
(public / "llms-full.txt").write_text(LLMS_INTRO + "\n".join(md_page(slug) for slug in ORDER))

# Every link inside the docs resolves, anchors included.
ids = {path(slug): {sid for sid, _, _ in sections(PAGES[slug]["body"])} for slug in ORDER}
ids["/docs"] = {gid(name) for name, _ in GROUPS} | {"more-help"}
others = {"/", "/about", "/blog", "/support", "/delete-account", "/privacy", "/terms", "/llms-full.txt"}
for address in ["/docs"] + [path(s) for s in ORDER]:
    text = docs_index() if address == "/docs" else docs_page(next(s for s in ORDER if path(s) == address))
    page_ids = re.findall(r'\sid="([^"]+)"', text)
    assert len(page_ids) == len(set(page_ids)), (address, "duplicate ids")
    for anchor in re.findall(r'href="#([^"]+)"', text):
        assert anchor in page_ids, (address, anchor)
    for target, anchor in re.findall(r'href="(/[\w/.-]*)(?:#([\w-]+))?"', text):
        if target.startswith("/assets/") or target.startswith("/favicon") or target in ("/manifest.webmanifest", "/docs.css", "/blog.css"):
            continue
        assert target in ids or target in others, (address, target)
        assert not anchor or anchor in ids.get(target, set()), (address, target, anchor)
print("ok:", len(ORDER) + 1, "docs pages in home/public")
