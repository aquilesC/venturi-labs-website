# venturi-labs.eu

Pelican + Tailwind source for https://www.venturi-labs.eu. Deployed as a Cloudflare Worker with static assets (`wrangler.jsonc`) by Workers Builds on push to `main`.

```bash
uv venv && uv pip install -r requirements.txt && npm install
.venv/bin/pelican -lr                      # local dev server
.venv/bin/python scripts/check_site.py     # validate + production build
npm run build:css                          # after CSS/Tailwind changes (commit main.css)
```

Full architecture, content model and agent rules: [AGENTS.md](AGENTS.md).
