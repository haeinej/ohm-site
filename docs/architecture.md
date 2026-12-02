# How ohm is built

ohm runs as one Cloudflare Worker at app.ohmmmm.com, with D1 for data, R2 for files, and a Durable Object that joins your pages to the ohm app on your Mac.

<a id="picture"></a>

## The picture

Diagram: the parts of ohm and what passes between them.
- Where you are: the browser (the web app, and WebMCP tools for an AI in the browser), AI apps (Claude, ChatGPT, Codex and others), and the ohm app on your Mac with its folder.
- At Cloudflare: one Worker, "ohm", at app.ohmmmm.com, serving the web app's files, /api, /api/auth and /mcp.
- Browser → Worker: requests with the session cookie.
- AI apps → Worker: requests to /mcp with an OAuth token.
- ohm app → Worker: it connects out; nothing on the computer listens.
- Worker → D1 (data and search), R2 (files), the Runner Durable Object (joins your pages and your Mac), and Email (sign-in codes).

<a id="one-origin"></a>

## One address

One Worker, named `ohm`, serves everything at `app.ohmmmm.com`: the web app's files, the API under `/api`, sign-in under `/api/auth`, and the MCP server at `/mcp`. Being one site keeps sign-in simple: one cookie, no cross-site requests.

<a id="parts"></a>

## The parts

| Part | What it does |
| --- | --- |
| Web app | React and Vite, served as static files. Onboarding, Home and its boards, spaces, blocks, Find and Settings. |
| API | Plain JSON under `/api`. See [HTTP API](https://docs.ohmmmm.com/api.md). |
| D1 | Cloudflare's SQLite database: accounts, cards, spaces, blocks, boards, search, the change log, AI permissions. See [Data and records](https://docs.ohmmmm.com/data-model.md). |
| R2 | Files: photos, card pictures, block pictures and video, link preview pictures. Each file is kept once, named by its content hash. |
| Runner | A Durable Object per account that joins the person's open pages to the ohm app on their Mac. It stores nothing. |
| Rate limiter | Limits requests per person, per app and per address. |
| Email | Cloudflare Email Service sends sign-in codes from ohmmmm.com. |

<a id="auth"></a>

## Sign-in

Sign-in is [Better Auth](https://www.better-auth.com) on D1, its tables prefixed `auth_`: email codes, Google, Apple, passkeys on the web, and device codes for computers. A computer signed in with a device code calls the API with its session as a bearer token. AI apps sign in with OAuth and get tokens that only `/mcp` accepts (see [MCP server](https://docs.ohmmmm.com/mcp.md)).

Changes to sign-in, exports, account deletion and AI consent need a sign-in from the last ten minutes.

<a id="requests"></a>

## Every request

- The session decides the account. Every row an account owns carries its account id, and every query filters by it.
- A request that uses the cookie must come from ohm's own site.
- Every body is checked against the same schemas the apps use (zod, in a shared package).
- Anything not found, or owned by someone else, is simply "not found".

<a id="sync"></a>

## Sync to your desktop

The folder sync reads the change feed (`GET /api/sync/changes?since=`), a numbered log of what changed, kept by database triggers. It pulls first, then pushes the folder's own changes through the ordinary API.

On a Mac, the ohm app carries the sync engine. It connects out to the account's Runner over a WebSocket; the person's open ohm pages connect to the same Runner. Pages may send two messages, `sync` and `reveal`, and nothing else reaches the computer.

Diagram: how a page reaches the ohm app on your Mac.
1. ohm app → Runner: Connect out (WebSocket)
2. Your ohm page → Runner: Connect (WebSocket)
3. Your ohm page → Runner: sync
4. Runner → ohm app: sync
5. ohm app: Pull, then push
6. ohm app → Runner: Done (response)
7. Runner → Your ohm page: Done (response)

<a id="records"></a>

## Records

Rows are turned into typed records (`com.ohmmmm.card`, `com.ohmmmm.channel`, `com.ohmmmm.block`) for export, and mapped onto standard.site for public pages later. They are shaped so a later move to AT Protocol is a translation, not a redesign. See [Data and records](https://docs.ohmmmm.com/data-model.md).

<a id="not"></a>

## Not part of ohm today

ohm doesn't run AT Protocol accounts or a Personal Data Server, and there is no end-to-end encryption or public page yet. The earlier version of ohm did some of these; it has been retired.

---
ohm is new and changes often. These docs describe ohm as it runs today at app.ohmmmm.com. Anything not built yet is marked Planned.
All pages: https://docs.ohmmmm.com/llms.txt
