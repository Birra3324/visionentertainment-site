# Vision Entertainment — Corporate Website

Static corporate website for **Vision Entertainment LLC** (`visionentertainment.et`), founded by Birra Gemedi.

## Pages (11 required + 404)
- `index.html` — Home
- `about.html` — About
- `ai-automation.html` — AI Automation & Agents
- `software-development.html` — Software Development & API Integration
- `video-film-production.html` — Video & Film Production
- `music-video-production.html` — Music Video Production
- `portfolio.html` — Portfolio
- `case-studies.html` — Case Studies
- `vision-music.html` — Vision Music
- `contact.html` — Contact (idempotent webhook support via `data-endpoint` + `mailto:` fallback)
- `privacy.html` — Privacy Policy
- `404.html` — Not Found

## Custom Domain Cutover & Rollback
- While `visionentertainment.et` DNS delegation at `ns1/ns2.telecom.net.et` is pending Cloudflare nameserver cutover, `ops/CNAME.production` is kept out of the web root so the GitHub Pages staging URL (`https://birra3324.github.io/visionentertainment-site/`) remains reachable over HTTPS for QA without redirecting to an unresolved domain.
- **Cutover (after DNS resolves + Antigravity QA GO):** `cp ops/CNAME.production CNAME && git add CNAME && git commit -m "Enable custom domain www.visionentertainment.et" && git push` and enable **Enforce HTTPS** in GitHub Pages settings.
- **Rollback:** `git revert HEAD && git push` (or remove custom domain in GitHub Pages settings).
