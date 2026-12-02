# ohm-site

The public websites of ohm, one folder to a site. Each is edited and deployed from here.

| Folder | Address | Worker | Run | Deploy |
| --- | --- | --- | --- | --- |
| `home/` | https://ohmmmm.com, and `www` | `ohm-web` | `npm run home:dev` | `npm run home:check`, then `npm run home:deploy` |

- `home/` is a Worker (`src/worker.js`) in front of static pages (`public/`), with a database of the people who joined the plan (`schema.sql`, `npm run home:joiners`). Its map is [home/README.md](home/README.md).
- ohm's docs are `/docs` in `home/`, written by `home/scripts/docs.py` (`npm run home:docs`). docs.ohmmmm.com was retired on 2 December 2026; its old source is in git history.
- After a deploy of `home/`, `npm run home:seo` crawls the live site and checks it.
- The app at `app.ohmmmm.com` is not here. It is haeinej/ohm-production.

The commands serve only on loopback; no private launcher file, Cloudflare login or deployment is needed to run them.

Search and sharing: [human guide](home/docs/seo.md) · [agent reference](agents/public-sites-seo.md). `npm run sites:seo` crawls ohmmmm.com and design.ohmmmm.com.

## Work on this repository

```sh
npm ci
npm test
```

One docs test checks that the MCP page lists every AI tool in `packages/domain/src/ai.ts` of an ohm-production checkout beside this one (`../ohm-production`, or the folder `OHM_PRODUCTION_DIR` names); without it, that test is skipped. The other tests need nothing else.

Deploying needs a Cloudflare login for the account in each `wrangler.jsonc`.

## Where this came from

These folders were `public/` in haeinej/ohm-vault, now [haeinej/ohmmmm](https://github.com/haeinej/ohmmmm) (before that, ohm-content-layer), until 19 November 2026, and their history came with them. `home/` came into that repository from the app repository (haeinej/ohm, `website/`) on 13 November 2026.
