import assert from 'node:assert/strict';
import { readFile, readdir } from 'node:fs/promises';
import { test } from 'node:test';
import MarkdownIt from 'markdown-it';
import { parse } from 'parse5';
import { existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';

// The AI tools are defined in ohm-production (packages/domain/src/ai.ts): a checkout beside this one
// (../ohm-production), or the folder OHM_PRODUCTION_DIR names. Without it, this one test is skipped.
const production = (process.env.OHM_PRODUCTION_DIR ?? fileURLToPath(new URL('../../ohm-production', import.meta.url))).replace(/^~(?=\/)/, homedir());
const toolsFile = `${production}/packages/domain/src/ai.ts`;

test('the MCP page lists every AI tool ohm offers, and no others', { skip: !existsSync(toolsFile) && `needs an ohm-production checkout at ${production}, or OHM_PRODUCTION_DIR` }, async () => {
  const source = await readFile(toolsFile, 'utf8');
  const tools = [...source.matchAll(/^\s*name: '(\w+)', title: '/gm)].map(match => match[1]).sort();
  assert.ok(tools.length >= 10, 'read the tool definitions');
  const mcp = await readFile(new URL('../docs/mcp.md', import.meta.url), 'utf8');
  const listed = [...mcp.matchAll(/^\| `(\w+)` \|/gm)].map(match => match[1]).sort();
  assert.deepEqual(listed, tools);
});

test('every page of the earlier docs is redirected to a page that exists', async () => {
  const redirects = await readFile(new URL('../docs/_redirects', import.meta.url), 'utf8');
  for (const line of redirects.split('\n').filter(line => line && !line.startsWith('#'))) {
    const [from, to, status] = line.split(/\s+/);
    assert.equal(status, '301', line);
    assert.ok(!existsSync(fileURLToPath(new URL(`../docs${from}${from.endsWith('.md') ? '' : '.html'}`, import.meta.url))), `${from} is a page again; drop its redirect`);
    assert.ok(existsSync(fileURLToPath(new URL(`../docs${to}${to.endsWith('.md') ? '' : '.html'}`, import.meta.url))), `${to} does not exist`);
  }
});

test('public docs use unique IDs and every in-page link has one target', async () => {
  const directory = new URL('../docs/', import.meta.url);
  for (const file of (await readdir(directory)).filter(name => name.endsWith('.html'))) {
    const html = await readFile(new URL(file, directory), 'utf8');
    assert.doesNotMatch(html, /<header class="site-header"/, `${file} must not restore the removed top header`);
    const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map(match => match[1]);
    assert.equal(new Set(ids).size, ids.length, `${file} has duplicate IDs that can misdirect navigation`);
    for (const [, anchor] of html.matchAll(/href="#([^"]+)"/g)) {
      assert.ok(ids.includes(anchor), `${file} links to missing #${anchor}`);
    }
  }
});

test('public docs preserve the published Architecture index bookmark', async () => {
  const index = await readFile(new URL('../docs/index.html', import.meta.url), 'utf8');
  assert.match(index, /\sid="architecture"/, 'existing links to /#architecture must keep a target');
});

test('Markdown and LLM outbound fragments resolve to explicit anchors in the Markdown copies', async () => {
  const directory = new URL('../docs/', import.meta.url);
  const files = (await readdir(directory)).filter(name => name.endsWith('.md') || name.startsWith('llms'));
  const markdown = new MarkdownIt({ html: true });
  const pages = new Map();
  const nodes = node => [node, ...(node.childNodes ?? []).flatMap(nodes)];
  for (const file of files) {
    const all = nodes(parse(markdown.render(await readFile(new URL(file, directory), 'utf8'))));
    const attr = (node, name) => node.attrs?.find(attribute => attribute.name === name)?.value;
    pages.set(file, {
      ids: new Set(all.map(node => attr(node, 'id')).filter(Boolean)),
      links: all.filter(node => node.tagName === 'a').map(node => attr(node, 'href')).filter(Boolean),
    });
  }
  let checked = 0;
  for (const [file, page] of pages) {
    for (const href of page.links) {
      const target = new URL(href, `https://docs.ohmmmm.com/${file}`);
      if (target.origin !== 'https://docs.ohmmmm.com' || !target.pathname.endsWith('.md')) continue;
      const destination = pages.get(target.pathname.slice(1));
      assert.ok(destination, `${file}: missing Markdown page ${href}`);
      if (target.hash) {
        checked++;
        assert.ok(destination.ids.has(decodeURIComponent(target.hash.slice(1))), `${file}: missing Markdown fragment ${href}`);
      }
    }
  }
  assert.ok(checked > 0, 'check fragments, not only page names');
});
