// A page shared from ohm at ohmmmm.com/<handle>/<space>/<page>-<token> (src/worker.js sharedFile): the site's own pages
// first; then passed on from ohm when it is open to anyone, and the visitor sent to ohm's sign-in when it isn't (or when
// ohm has no such link: it answers both the same, apps/api collections/page-link.ts servePageLink).
import assert from 'node:assert/strict';
import test from 'node:test';
import worker from '../src/worker.js';

const site = 'https://ohmmmm.com';
const TOKEN = 'k3m9x2pq7a';
const PATH = `/haein/mood-board/counter-app-${TOKEN}`;
// What ohm fences every shared page with (apps/api collections/page.ts serveArtifact).
const CSP = "sandbox allow-scripts allow-forms allow-modals allow-popups allow-popups-to-escape-sandbox; frame-ancestors 'none'; base-uri https: http:; form-action 'none'";

test('a shared page is passed on from ohm, or the visitor is sent to sign in there', async () => {
  const asked = [];
  let answer = () => new Response('<h1>shared</h1>', { status: 200, headers: { 'Content-Type': 'text/html', 'Content-Security-Policy': CSP, 'Set-Cookie': 'x=1' } });
  const assets = { fetch: async request => (new URL(request.url).pathname === '/docs/start' ? new Response('docs') : new Response('not here', { status: 404 })) };
  const env = { APP: { fetch: async request => { asked.push(request); return answer(); } }, ASSETS: assets };

  const open = await worker.fetch(new Request(site + PATH, { headers: { Cookie: 'site=1', 'CF-Connecting-IP': '192.0.2.7' } }), env);
  assert.equal(open.status, 200);
  assert.equal(await open.text(), '<h1>shared</h1>');
  assert.equal(open.headers.get('content-security-policy'), CSP);
  assert.equal(open.headers.get('set-cookie'), null);
  assert.equal(asked[0].url, `https://app.ohmmmm.com/file/${TOKEN}`);
  assert.equal(asked[0].headers.get('cookie'), null);
  assert.equal(asked[0].headers.get('cf-connecting-ip'), '192.0.2.7');

  // No space, or a name that changed since: the token finds it.
  asked.length = 0;
  await worker.fetch(new Request(`${site}/haein/${TOKEN}`), env);
  await worker.fetch(new Request(`${site}/haein/old/old-name-${TOKEN}`), env);
  assert.equal(asked.length, 2);

  // Only you or Friends: to ohm's sign-in, at the same page.
  answer = () => new Response(null, { status: 302, headers: { Location: `/?file=${TOKEN}` } });
  const guarded = await worker.fetch(new Request(site + PATH), env);
  assert.equal(guarded.status, 302);
  assert.equal(guarded.headers.get('location'), `https://app.ohmmmm.com/file/${TOKEN}`);

  // ohm's own app (its fallback when a link fails), or ohm out of reach: the site's 404, never ohm's app on this site.
  answer = () => new Response('<div id="root"></div>', { status: 200, headers: { 'Content-Type': 'text/html' } });
  assert.equal((await worker.fetch(new Request(site + PATH), env)).status, 404);
  answer = () => new Response(null, { status: 404 });
  assert.equal((await worker.fetch(new Request(site + PATH), env)).status, 404);
  answer = () => { throw new Error('unreachable'); };
  assert.equal((await worker.fetch(new Request(site + PATH), env)).status, 404);

  // The site's own pages, and paths that aren't links, never reach ohm; www goes to the apex first.
  asked.length = 0;
  assert.equal(await (await worker.fetch(new Request(`${site}/docs/start`), env)).text(), 'docs');
  await worker.fetch(new Request(`${site}/haein/mood-board/everything`), env);
  await worker.fetch(new Request(`${site}/blog/where-is-your-home-address-on-the-internet`), env);
  assert.equal(asked.length, 0);
  assert.equal((await worker.fetch(new Request(`https://www.ohmmmm.com${PATH}`), env)).status, 308);
});
