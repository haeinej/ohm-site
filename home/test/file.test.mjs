// A page shared from ohm at ohmmmm.com/file/<token> (src/worker.js sharedFile): passed on from ohm when it is open to
// anyone, else the visitor is sent to the same link at app.ohmmmm.com, where ohm's sign-in is.
import assert from 'node:assert/strict';
import test from 'node:test';
import worker from '../src/worker.js';

const site = 'https://ohmmmm.com';
const TOKEN = 'abcdefghijklmnopqrstuvwx';

test('a shared page is passed on from ohm, or the visitor is sent to sign in there', async () => {
  const asked = [];
  let answer = () => new Response('<h1>shared</h1>', { status: 200, headers: { 'Content-Type': 'text/html', 'Content-Security-Policy': 'sandbox allow-scripts', 'Set-Cookie': 'x=1' } });
  const env = { APP: { fetch: async request => { asked.push(request); return answer(); } }, ASSETS: { fetch: async () => new Response('asset') } };

  const open = await worker.fetch(new Request(`${site}/file/${TOKEN}`, { headers: { Cookie: 'site=1', 'CF-Connecting-IP': '192.0.2.7' } }), env);
  assert.equal(open.status, 200);
  assert.equal(await open.text(), '<h1>shared</h1>');
  assert.equal(open.headers.get('content-security-policy'), 'sandbox allow-scripts');
  assert.equal(open.headers.get('set-cookie'), null);
  assert.equal(asked[0].url, `https://app.ohmmmm.com/file/${TOKEN}`);
  assert.equal(asked[0].headers.get('cookie'), null);
  assert.equal(asked[0].headers.get('cf-connecting-ip'), '192.0.2.7');

  answer = () => new Response(null, { status: 302, headers: { Location: `/?file=${TOKEN}` } });
  const guarded = await worker.fetch(new Request(`${site}/file/${TOKEN}`), env);
  assert.equal(guarded.status, 302);
  assert.equal(guarded.headers.get('location'), `https://app.ohmmmm.com/file/${TOKEN}`);

  // www goes to the apex first; anything that isn't a token is the site's own.
  const www = await worker.fetch(new Request(`https://www.ohmmmm.com/file/${TOKEN}`), env);
  assert.equal(www.status, 308);
  asked.length = 0;
  await worker.fetch(new Request(`${site}/file/short`), env);
  assert.equal(asked.length, 0);
});
