// docs.ohmmmm.com, since 2026-12-02: ohm's docs live on ohmmmm.com/docs. Every address here
// moves there for good; the pages about AI and agents land on their new homes. The old docs'
// source stays in this folder (build.py) as history; it is no longer served.
const TO = "https://ohmmmm.com";
const MOVED = new Map([
  ["/mcp", "/docs/ai/connect"],
  ["/agent-guide", "/docs/ai/connect"],
  ["/agent", "/docs/ai"],
  ["/api", "/docs/ai"],
  ["/sign-in", "/support"],
  ["/export", "/support"],
]);

export default {
  async fetch(request) {
    const path = new URL(request.url).pathname.replace(/(\.html|\.md|\/)$/, "") || "/";
    return Response.redirect(TO + (MOVED.get(path) ?? "/docs"), 301);
  },
};
