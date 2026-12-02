import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

// The AI tools are defined in ohm-production (packages/domain/src/ai.ts), which is private: a checkout
// beside this one (../ohm-production), or the folder OHM_PRODUCTION_DIR names. Skipped without one.
const production = process.env.OHM_PRODUCTION_DIR ?? fileURLToPath(new URL('../../../ohm-production', import.meta.url));
const toolsFile = `${production}/packages/domain/src/ai.ts`;

test('the MCP page lists every AI tool ohm offers, and no others', { skip: !existsSync(toolsFile) && `needs an ohm-production checkout at ${production}` }, async () => {
  const tools = [...(await readFile(toolsFile, 'utf8')).matchAll(/^\s*name: '(\w+)', title: '/gm)].map(match => match[1]).sort();
  assert.ok(tools.length >= 10, 'read the tool definitions');
  const page = await readFile(new URL('../public/docs/mcp.html', import.meta.url), 'utf8');
  const section = page.slice(page.indexOf('id="tools"'), page.indexOf('id="oauth"'));
  const listed = [...section.matchAll(/<th scope="row"><code>(\w+)<\/code><\/th>/g)].map(match => match[1]).sort();
  assert.deepEqual(listed, tools);
});

test('the docs pages are as docs.py writes them', async () => {
  const { execFileSync } = await import('node:child_process');
  const before = await readFile(new URL('../public/docs/start.html', import.meta.url), 'utf8');
  execFileSync('python3', [fileURLToPath(new URL('../scripts/docs.py', import.meta.url))]);
  assert.equal(await readFile(new URL('../public/docs/start.html', import.meta.url), 'utf8'), before, 'run npm run home:docs and commit');
});
