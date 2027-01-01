# airhand-site: agent instructions

Landing page for AirHand, an iPhone and Android app that controls Mitsubishi Heavy air conditioners over local Wi-Fi. Independent; not affiliated with Mitsubishi Heavy Industries or Smart M-Air.
Served by GitHub Pages at https://robfraser1111.github.io/airhand-site/ (no custom domain yet, so no CNAME). Plain static HTML: `index.html` with inline CSS, `assets/`, no JS framework and no build step.

## Commands
- Preview: `python3 -m http.server 4173` → http://localhost:4173
- **All checks: `python3 scripts/check.py`** (every local link and asset in the HTML resolves). External links are checked by lychee (`lychee.toml`) in `.github/workflows/link-check.yml`; if lychee is installed locally: `lychee --config lychee.toml --root-dir "$PWD" .`.
- Social image: `python3 tools/make_og_image.py` rebuilds `assets/og-image.jpg`.

## Content rules
- The privacy policy lives in the robfraser1111.github.io repo (https://robfraser1111.github.io/airhand/privacy.html). Link to it; don't copy it here.
- Store links, prices and feature claims must match the live store listings and the app. When an app release adds features, update this page (copy, screenshots, images) as part of that release.
- Contact links use **robfraserdesign@gmail.com**, never GitHub repo or issue links.
- Location is suburb-level only (Ringwood East, VIC 3135); never a street address.
- Keep images in `assets/` optimised (WebP for screenshots) and give every image meaningful `alt` text.

## House rules
- Every change keeps `scripts/check.py` passing.
- User-visible changes stay unmerged until Fraze reviews them. Never merge on your own.
- No secrets. Branch + PR; never push to `main`. CI runs only on Fraze's self-hosted Mac mini runner because the Actions budget is $0: keep the author gate in `.github/workflows/`, and never use GitHub-hosted runners or `pull_request_target`.

## Check before done (required)
Follow `.agents/skills/check-before-done`. In short:
1. Run `python3 scripts/check.py`. It must pass.
2. Run ONE command that reproduces the exact change: open the page with `python3 -m http.server 4173` and attach a screenshot, or `curl -s localhost:4173/ | grep <text>`.
3. Read the full diff (`git diff origin/main...HEAD`) and remove stray edits.
4. Paste the output of 1-2 and a one-line diff summary in your final message or PR body.
If a step can't run, say which and why. Never claim it passed.
Before any merge, follow `.agents/skills/pre-merge-pr-check`.

## Skills (`.agents/skills/`)
- `check-before-done`, `pre-merge-pr-check`: shared house skills.

## Cursor Cloud specific instructions
- No dependencies to install. `.cursor/environment.json` starts `python3 -m http.server 4173` for previews.
