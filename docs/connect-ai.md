# Add ohm to your AI app

Every AI app connects to the same address, https://app.ohmmmm.com/mcp. Add it, sign in to ohm, choose what the app may do, and press Allow.

<a id="address"></a>

## The address

```
https://app.ohmmmm.com/mcp
```

This is ohm's MCP server. MCP is the common way AI apps connect to tools. Adding the address opens ohm's sign-in; you sign in, choose what the app may do (see [What you choose](https://docs.ohmmmm.com/ai.md#permissions)), and press **Allow**.

<a id="claude"></a>

## Claude

On claude.ai, the desktop app or the phone:

1. Open **Customize** → **Connectors** → **Add** → **Add custom connector**.
2. Name it `ohm` and paste the address. Leave the sign-in settings as Claude fills them.
3. Press **Add**, then **Connect**. ohm opens: sign in, choose, **Allow**.
4. In a chat, ask "what did I keep about…?" or "keep this link in my Reading space".

Free plans allow one custom connector. On Team and Enterprise, an owner adds it for the organization, and each member presses **Connect**.

<a id="claude-code"></a>

## Claude Code

The ohm plugin adds the server and five skills that teach the agent when to look in ohm, how to keep things, and how to write up work:

```
/plugin marketplace add haeinej/ohm-plugin
/plugin install ohm@ohm
```

The first time the agent uses ohm, your browser opens ohm's sign-in. To reconnect later: `/mcp` → ohm → Authenticate. Without the plugin, add only the server:

```
claude mcp add --transport http ohm https://app.ohmmmm.com/mcp
```

<a id="codex"></a>

## Codex

```
codex plugin marketplace add haeinej/ohm-plugin
codex plugin add ohm@ohm
```

Or type `/plugins` in Codex and pick **ohm**. Reconnect with `codex mcp login ohm`. The Codex IDE extension doesn't take plugins yet; there, run `codex mcp add ohm --url https://app.ohmmmm.com/mcp`.

<a id="chatgpt"></a>

## ChatGPT

On chatgpt.com:

1. Open **Plugins** → **+** → **Add custom MCP server**.
2. Paste the address, choose **OAuth**, accept ChatGPT's notice, and press **Create**.
3. ohm opens: sign in, choose, **Allow**.
4. In a chat, call it with **@ohm**.

ChatGPT allows this on the web only. Business, Enterprise and Edu can read and add. **Pro can only read** through plugins, so ohm's add and organize tools don't work there.

<a id="gemini"></a>

## Gemini

- **Gemini CLI:** run `gemini mcp add --transport http ohm https://app.ohmmmm.com/mcp`, then sign in when your browser opens.
- **The Gemini app:** can't add ohm yet. Google reviews each app first.
- **Gemini in Chrome:** see [AI in your browser](https://docs.ohmmmm.com/ai-in-browser.md).

<a id="other"></a>

## Other apps

Cursor, VS Code and other MCP apps on your computer work the same way: add the address and sign in. ohm lists them as "<name> (on your computer)".

ohm signs in only Claude, ChatGPT, Gemini, and apps running on your own computer. A web app ohm doesn't know can't connect yet.

<a id="manage"></a>

## Change or disconnect

Settings → **AI apps** lists every app you let in, what it may do, and when it was last used. **Change** its choices, or **Disconnect** it to end its access at once.

---
ohm is new and changes often. These docs describe ohm as it runs today at app.ohmmmm.com. Anything not built yet is marked Planned.
All pages: https://docs.ohmmmm.com/llms.txt
