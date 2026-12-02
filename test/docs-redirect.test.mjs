import assert from 'node:assert/strict';
import test from 'node:test';
import worker from '../docs/redirect-worker.mjs';

test('docs.ohmmmm.com sends every address to the docs on ohmmmm.com', async () => {
  for (const [from, to] of [
    ['https://docs.ohmmmm.com/', 'https://ohmmmm.com/docs'],
    ['http://docs.ohmmmm.com/quick-start?ref=shared', 'https://ohmmmm.com/docs/start'],
    ['https://docs.ohmmmm.com/mcp', 'https://ohmmmm.com/docs/mcp'],
    ['https://docs.ohmmmm.com/mcp.md', 'https://ohmmmm.com/docs/mcp'],
    ['https://docs.ohmmmm.com/connect-ai', 'https://ohmmmm.com/docs/ai/connect'],
    ['https://docs.ohmmmm.com/agent-guide.html', 'https://ohmmmm.com/docs/mcp'],
    ['https://docs.ohmmmm.com/cortex', 'https://ohmmmm.com/docs/ai'],
    ['https://docs.ohmmmm.com/sign-in/', 'https://ohmmmm.com/docs/sign-in'],
    ['https://docs.ohmmmm.com/llms.txt', 'https://ohmmmm.com/llms.txt'],
    ['https://docs.ohmmmm.com/nothing-here', 'https://ohmmmm.com/docs'],
  ]) {
    const response = await worker.fetch(new Request(from));
    assert.equal(response.status, 301, from);
    assert.equal(response.headers.get('location'), to, from);
  }
});

test('every page docs.ohmmmm.com sends somewhere is a page of the docs on ohmmmm.com', async () => {
  const { readFile, access } = await import('node:fs/promises');
  const source = await readFile(new URL('../docs/redirect-worker.mjs', import.meta.url), 'utf8');
  const targets = new Set([...source.matchAll(/"(\/docs\/[\w/-]+)"/g)].map(match => match[1]));
  targets.add('/docs');
  for (const target of targets) await access(new URL(`../home/public${target}.html`, import.meta.url));
});

test('the MCP page lists every AI tool ohm offers, and no others', async () => {
  const { readFile } = await import('node:fs/promises');
  const { existsSync } = await import('node:fs');
  const { fileURLToPath } = await import('node:url');
  const production = process.env.OHM_PRODUCTION_DIR ?? fileURLToPath(new URL('../../ohm-production', import.meta.url));
  const file = `${production}/packages/domain/src/ai.ts`;
  if (!existsSync(file)) return; // ohm-production is private: skipped without a checkout beside this one
  const tools = [...(await readFile(file, 'utf8')).matchAll(/^\s*name: '(\w+)', title: '/gm)].map(match => match[1]).sort();
  assert.ok(tools.length >= 10);
  const page = await readFile(new URL('../home/public/docs/mcp.html', import.meta.url), 'utf8');
  const section = page.slice(page.indexOf('id="tools"'), page.indexOf('id="oauth"'));
  const listed = [...section.matchAll(/<th scope="row"><code>(\w+)<\/code><\/th>/g)].map(match => match[1]).sort();
  assert.deepEqual(listed, tools);
});
