# MCP server

ohm's MCP server at https://app.ohmmmm.com/mcp gives AI apps ten small tools over Streamable HTTP, signed in with OAuth. The same tools are offered to AI in the browser through WebMCP.

<a id="endpoint"></a>

## Endpoint

| | |
| --- | --- |
| Address | `https://app.ohmmmm.com/mcp` |
| Transport | Streamable HTTP, stateless, JSON responses. `POST` only. |
| Protocol versions | 2026-07-28, 2025-11-25, 2025-06-18, 2025-03-26 |
| Methods | `initialize`, `ping`, `tools/list`, `tools/call` |
| Auth | OAuth 2.1 bearer token, made for this server only |

<a id="tools"></a>

## Tools

`tools/list` shows only the tools the connection may use. Each carries a `title` and hints: `readOnlyHint` on the read tools, `destructiveHint: false` on all (nothing here destroys), and `openWorldHint` on `add_block` only, which fetches the link it is given.

| Tool | What it does | Needs |
| --- | --- | --- |
| `find` | Search blocks by their words. | See |
| `list_spaces` | The person's spaces: title, description, how many blocks. | See |
| `list_blocks` | A space's blocks, or the newest of all, a page at a time. | See |
| `read_block` | One block in full: words, link preview, spaces, dates, who added it. | See |
| `add_block` | A new private block: a post, an article (Markdown) or a link, optionally into spaces. | Add |
| `edit_own_block` | Change the words of a block this connection added. Others are refused. | Add |
| `put_in_space` | Put a block into a space, or take it out (the block stays). | Organize |
| `create_space` | A new space with a title, description and colour. | Organize |
| `place_on_board` | Put a block or space on Home's board or a space's board, at a free spot. | Organize |
| `ask_first` | Ask to delete a block or space, or to make a block public. Changes nothing until the person approves. | Ask first |

- Every block in a result carries `addedBy`: `"you"`, or the AI.
- Read tools are marked as returning untrusted content. Link titles and descriptions are labelled as page text.
- With "only these spaces", anything outside them is "not found", never "forbidden".
- A refused call is the tool's own answer (`isError: true`), in words the AI can pass on.

<a id="oauth"></a>

## Signing in

Diagram: how an AI app signs in.
1. AI app → ohm /mcp: tools/list
2. ohm /mcp → AI app: 401: where to sign in (response)
3. AI app → ohm sign-in: Register, then authorize
4. ohm sign-in → You: Let it into your ohm?
5. You: Sign in, Allow
6. ohm sign-in → AI app: Code (response)
7. AI app → ohm sign-in: Exchange code for token
8. ohm sign-in → AI app: Token (response)
9. AI app → ohm /mcp: tools/call with the token
10. ohm /mcp → AI app: Result (response)

- **Discovery:** `/mcp` without a token answers `401` with `WWW-Authenticate: Bearer resource_metadata="https://app.ohmmmm.com/.well-known/oauth-protected-resource/mcp"` (RFC 9728). That names the issuer `https://app.ohmmmm.com/api/auth`, whose metadata is at `/.well-known/oauth-authorization-server/api/auth` (RFC 8414).
- **Registration:** dynamic client registration (RFC 7591), public clients, no secret.
- **Authorization:** PKCE with S256, and the `resource` parameter (RFC 8707), which must be `https://app.ohmmmm.com/mcp`. Scope `ohm`.
- **Return addresses:** only Claude's, ChatGPT's and Google's known callback addresses, and loopback on any port (for apps on the person's computer). Others are refused. The return address is what names the app on the consent screen and in Settings.
- **Consent** needs a sign-in from the last ten minutes.

<a id="tokens"></a>

## Tokens

- Opaque, stored only as SHA-256 hashes. Access tokens last one hour; refresh tokens last 30 days and rotate on use.
- `/mcp` accepts only these tokens: never a session cookie or a computer's sync token. And nothing under `/api` accepts them.
- Each call checks the token is live, made for `/mcp`, scoped `ohm`, from an app that still exists; then reads the person's current choices for that app.
- Disconnecting an app in Settings revokes its tokens, consent and choices at once.

<a id="limits"></a>

## Rate limits

60 calls a minute per app and person. Token and revoke requests are limited per app, not per address, since an app's users all come from its servers.

<a id="webmcp"></a>

## WebMCP

In the browser, ohm's page registers the same tools with `document.modelContext.registerTool`, only those allowed and only while someone is signed in with **AI in your browser** on. Each call goes to `POST /api/ai/tools/<name>` with the session cookie, from ohm's own origin, and the server checks the browser connection's choices again. See [AI in your browser](https://docs.ohmmmm.com/ai-in-browser.md).

<a id="plugin"></a>

## The plugin

The ohm plugin for Claude Code and Codex is this server plus five skills: `ohm`, `find-in-ohm`, `keep-in-ohm`, `document-work` and `organize-ohm`. Source: [haeinej/ohm-plugin](https://github.com/haeinej/ohm-plugin). Install steps: [Add ohm to your AI app](https://docs.ohmmmm.com/connect-ai.md#claude-code).

---
ohm is new and changes often. These docs describe ohm as it runs today at app.ohmmmm.com. Anything not built yet is marked Planned.
All pages: https://docs.ohmmmm.com/llms.txt
