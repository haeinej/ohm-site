import assert from 'node:assert/strict';
import test from 'node:test';
import worker from '../docs/redirect-worker.mjs';

test('docs.ohmmmm.com sends every address to the docs on ohmmmm.com', async () => {
  for (const [from, to] of [
    ['https://docs.ohmmmm.com/', 'https://ohmmmm.com/docs'],
    ['http://docs.ohmmmm.com/quick-start?ref=shared', 'https://ohmmmm.com/docs'],
    ['https://docs.ohmmmm.com/mcp', 'https://ohmmmm.com/docs/ai/connect'],
    ['https://docs.ohmmmm.com/mcp.md', 'https://ohmmmm.com/docs/ai/connect'],
    ['https://docs.ohmmmm.com/agent-guide.html', 'https://ohmmmm.com/docs/ai/connect'],
    ['https://docs.ohmmmm.com/sign-in/', 'https://ohmmmm.com/support'],
  ]) {
    const response = await worker.fetch(new Request(from));
    assert.equal(response.status, 301, from);
    assert.equal(response.headers.get('location'), to, from);
  }
});
