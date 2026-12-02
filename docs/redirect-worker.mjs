// docs.ohmmmm.com, since 2026-12-02: ohm's docs live on ohmmmm.com/docs (home/scripts/docs.py).
// Every address here moves there for good, each page to its nearest page now: the docs that were
// here briefly on 2026-12-02 by the same names, and the earlier docs to the page that replaced them.
// The old docs' source stays in this folder (build.py) as history; it is no longer served.
const TO = "https://ohmmmm.com";
const SAME = ["sign-in", "card", "spaces-and-blocks", "board", "find", "sync", "folder", "ai", "privacy", "export",
  "architecture", "mcp", "api", "data-model", "limits", "words", "coming"];
const MOVED = new Map([
  ...SAME.map(page => [`/${page}`, `/docs/${page}`]),
  ["/quick-start", "/docs/start"],
  ["/connect-ai", "/docs/ai/connect"],
  ["/ai-in-browser", "/docs/ai/browser"],
  // The earlier docs.
  ["/workspace", "/docs/board"],
  ["/blocks-and-channels", "/docs/spaces-and-blocks"],
  ["/posts", "/docs/spaces-and-blocks"],
  ["/labels", "/docs/spaces-and-blocks"],
  ["/connections", "/docs/board"],
  ["/graph", "/docs/board"],
  ["/files", "/docs/folder"],
  ["/roots-and-index", "/docs/folder"],
  ["/visibility", "/docs/privacy"],
  ["/publish", "/docs/privacy"],
  ["/friends", "/docs/coming"],
  ["/cortex", "/docs/ai"],
  ["/history", "/docs/ai"],
  ["/agent", "/docs/ai"],
  ["/finding-people", "/docs/coming"],
  ["/agent-guide", "/docs/mcp"],
  ["/identity", "/docs/card"],
  ["/protocols", "/docs/data-model"],
  ["/where-things-live", "/docs/architecture"],
]);

export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.pathname === "/llms.txt" || url.pathname === "/llms-full.txt") return Response.redirect(TO + url.pathname, 301);
    const path = url.pathname.replace(/(\.html|\.md|\/)$/, "") || "/";
    return Response.redirect(TO + (MOVED.get(path) ?? "/docs"), 301);
  },
};
