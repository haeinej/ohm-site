# HTTP API

The plain JSON API under /api that ohm's own web app and Mac app use. It isn't a stable public API yet: for AI and automation, use the MCP server.

<a id="before"></a>

## Before you use it

This API exists for ohm's own apps and may change without notice. It is documented so you can see what ohm does. For tools of your own, use the [MCP server](https://docs.ohmmmm.com/mcp.md), which is meant to be called by others.

In the API, a space is called a **channel** (`/api/channels`), and a block's spaces are its `channels`.

<a id="conventions"></a>

## Requests and errors

- A signed-in request carries the session cookie (the web app) or `Authorization: Bearer <token>` (a computer signed in with a device code).
- A request with the cookie must come from ohm's own origin (`Origin: https://app.ohmmmm.com`).
- Bodies are JSON and are validated; files are sent as the raw body.
- Errors are `{ "code": "...", "error": "..." }` with a fitting status. Something missing or not yours is `404`.

<a id="account"></a>

## Account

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

<a id="collections"></a>

## Spaces and blocks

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

<a id="ai"></a>

## AI

| Request | What it does |
| --- | --- |
| `GET` `PUT /api/ai` | The browser AI's choices, waiting requests and recent activity. |
| `POST /api/ai/tools/:name` | Call a tool as the browser AI (WebMCP). |
| `GET` `PUT` `DELETE /api/ai/apps/:id` | One AI app: its choices; disconnect it. |
| `POST /api/ai/requests/:id` | Approve or decline a request. |
| `POST /mcp` | The MCP server. See [MCP server](https://docs.ohmmmm.com/mcp.md). |

<a id="auth"></a>

## Sign-in

`/api/auth/*` is Better Auth: email codes, Google, Apple, passkeys, device codes (`/api/auth/device/code`, `/device/token`, `/device/approve`, `/device/deny`) and the OAuth provider for AI apps (register, authorize, consent, token, revoke).

<a id="desktop"></a>

## Desktop

| Request | What it does |
| --- | --- |
| `GET /api/runner` | Whether the person's computer is connected, and where to download the ohm app. |
| `GET /api/runner/connect` | WebSocket to the account's Runner: the computer (bearer) or a page (cookie). Pages may send `{ "type": "sync" }` and `{ "type": "reveal", ... }` only. |

---
ohm is new and changes often. These docs describe ohm as it runs today at app.ohmmmm.com. Anything not built yet is marked Planned.
All pages: https://docs.ohmmmm.com/llms.txt
