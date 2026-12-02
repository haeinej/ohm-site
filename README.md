# ohm-site

The public websites of ohm, one folder to a site. Each is edited and deployed from here.

| Folder | Address | Worker | Run | Deploy |
| --- | --- | --- | --- | --- |
| `home/` | https://ohmmmm.com, and `www` | `ohm-web` | `npm run home:dev` | `npm run home:check`, then `npm run home:deploy` |
| `docs/` | https://docs.ohmmmm.com | `ohm-docs` | `npm run docs:dev` (port 8791) | `npm run docs:build`, then `npm run docs:deploy` |

- `home/` is a Worker (`src/worker.js`) in front of static pages (`public/`), with a database of the people who joined the plan (`schema.sql`, `npm run home:joiners`). Its map is [home/README.md](home/README.md).
- `docs/` is authored in `docs/build.py`, which generates its HTML, Markdown and LLM copies.
- After a deploy of `home/`, `npm run home:seo` crawls the live site and checks it.
- The app at `app.ohmmmm.com` is not here. It is haeinej/ohm-production.

The commands serve only on loopback; no private launcher file, Cloudflare login or deployment is needed to run them. Build the docs before previewing an authored change. The docs build does not touch the live home.

Search and sharing: [human guide](home/docs/seo.md) · [agent reference](agents/public-sites-seo.md). `npm run sites:seo` crawls both live sites.

## Work on this repository

```sh
npm ci
npm test
```

**The docs describe ohm as it runs at app.ohmmmm.com** (the private haeinej/ohm-production repository). All their words are in `docs/build.py`. One test checks that the MCP page lists every AI tool in `packages/domain/src/ai.ts` of an ohm-production checkout beside this one (`../ohm-production`, or the folder `OHM_PRODUCTION_DIR` names); without it, that test is skipped. Pages that were removed are redirected by `docs/_redirects`.

Deploying needs a Cloudflare login for the account in each `wrangler.jsonc`.

## Where this came from

These folders were `public/` in haeinej/ohm-vault, now [haeinej/ohmmmm](https://github.com/haeinej/ohmmmm) (before that, ohm-content-layer), until 19 November 2026, and their history came with them. `home/` came into that repository from the app repository (haeinej/ohm, `website/`) on 13 November 2026.
