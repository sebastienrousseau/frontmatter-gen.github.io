<!-- SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Frontmatter Gen Website Runbook

Domain: frontmatter-gen.com · Repository: sebastienrousseau/frontmatter-gen.github.io · Worker: frontmatter-gen
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md` for this site. Output directory: `public`
(built by `make build`, not committed). Security contact:
<https://github.com/sebastienrousseau/frontmatter-gen.github.io/security/advisories/new>.
Policy: <https://github.com/sebastienrousseau/frontmatter-gen.github.io/security/policy>.
Retired paths: none.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `frontmatter-gen` is now `frontmatter-gen-site` and `frontmatter-gen-preview` is now
  `frontmatter-gen-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route frontmatter-gen.com/*
  (`wrangler.jsonc`: `frontmatter-gen-preview` on workers.dev,
  `env.production` `frontmatter-gen` with zone_name frontmatter-gen.com).
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08, preview: `/no-such-page` 404, `/404` 404,
  `/getting-started` 307 to `/getting-started/`).
- [x] Deploy workflow: preview on pull requests, production from main
  (`deploy-cloudflare.yml`: dry run on pull requests, preview on `feat/**`
  pushes, production on `main`; the preview deployed from `feat/v0.0.3`
  on 2026-12-08).
- [x] Deploy token created by the owner and stored as a secret
  (CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID: the 2026-12-08 preview
  deploy used them; values never seen).
- [x] GitHub Pages kept as fallback until one release has shipped. Not
  applicable: the migration brief retires Pages once the Worker serves
  the live domain; the Pages deploy job left `ci.yml` in 0.0.3.

## 2. Cloudflare zone

- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone script
  (2026-12-08: `dig +dnssec frontmatter-gen.com @1.1.1.1` has no `ad` flag).
- [x] Apex and www proxied; verification records DNS-only (2026-12-08:
  both resolve to Cloudflare 104.21.16.94 and 172.67.167.50; the Google
  verification is a TXT record).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08: `v=spf1 -all`,
  `p=reject`, MX `0 .`, `*._domainkey` `v=DKIM1; p=`).
- [x] CAA (2026-12-08: issue and issuewild for letsencrypt.org, pki.goog,
  digicert.com, ssl.com, comodoca.com).
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script for the SSL mode (2026-12-08: TLS 1.1
  refused, TLS 1.3 200, `http://frontmatter-gen.com/` 301 to https).
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner (header present 2026-12-08:
  `max-age=31536000; includeSubDomains; preload`; list submission not checked).
- [x] Redirect 1: retired paths (none), ordered first. Not applicable: no
  retired paths.
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08: `http://www.frontmatter-gen.com/getting-started/?q=1`
  301 to `https://www.frontmatter-gen.com/...`, two hops).
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (the Worker answers 307).
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers 307).
- [ ] Security headers rule, CSP covering every third-party host. Pending:
  owner (2026-12-08: nosniff, Referrer-Policy, Permissions-Policy and
  X-Frame-Options DENY are set at the edge; no CSP header, the pages carry
  a CSP meta tag: images from cloudcdn.pro, form to formspree.io).
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner.
- [ ] Rate limit, log read after one week. Pending: owner.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner.
- [ ] security.txt: Contact, Policy, Expires. Pending: owner zone script
  (the site publishes the RFC 9116 file at both paths, Expires
  2027-12-01; the live domain answers with Cloudflare's managed
  security.txt instead, Contact a personal mailto address).

## 3. Build

- [x] ssg at the latest release, pinned in mise (`mise.toml`
  `"cargo:ssg" = "0.0.77"`; CI installs the v0.0.77 musl archive and checks
  its SHA-256 `4e2633b0...a55452` against the release asset).
- [x] Post-build script idempotent; drops unpublished outputs
  (2026-12-08: `post-build.py` and `prune-output.py` run twice, tree hash
  unchanged; nested sitemap/rss/robots/manifest copies, news sitemap,
  CNAME, `.meta/`, `.ssg-cache/`, `.ssg-plugin-cache.json`, `/404/` dropped).
- [x] No development host in the output (`check-seo.py`: 0 problems;
  `grep 127.0.0.1|localhost public/` finds nothing).

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/
  (`check-seo.py public`: 0 problems; `/x/index.html` links replaced).
- [x] Titles <= 60, descriptions 110 to 160, unique (2026-12-08, all 20
  pages after `fix(seo)`).
- [x] One h1 per page (ci.yml structure check; ssg audit wcag OK).
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (404, offline and thanks are `noindex, follow`; the sitemap lists 17 URLs).
- [x] JSON-LD valid (`ssg audit`: jsonld OK).
- [x] llms.txt (`/llms.txt` and `/llms-full.txt`, canonical URLs).
- [x] Every external link 200; forms post to real endpoints (2026-12-08:
  12 external links, all 200; the contact form posts to Formspree).
- [x] Image alt, width and height; social cards (`ssg audit`: images OK;
  og:image and twitter:image on every page, from cloudcdn.pro).

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones removed.
  Pending: owner (a google-site-verification TXT record exists).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner.
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release

- [ ] feat/v0.0.3 pull request, preview checked, merged by the owner.
  Preview checked 2026-12-08; the PR is opened and merged by
  `finish-release.sh` (GitHub CLI unavailable on 2026-12-08).

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending: the
  production deploy and the owner zone script.

## Log

- 2026-12-08: preview `frontmatter-gen-preview.team-rousseau-account.workers.dev`
  deployed from `feat/v0.0.3`: `/` 200, `/no-such-page` 404, `/404` 404,
  17 of 17 sitemap URLs 200, `/CNAME`, `/favicon.ico`,
  `/.ssg-plugin-cache.json` and `/_headers` 404; 48 files compared with the
  local build, identical but `sbom.cdx.json` (its timestamp).
- 2026-12-08: docs.frontmatter-gen.com answers 301 from `/` to
  `/frontmatter_gen/index.html` (200); doc.frontmatter-gen.com answers 301
  to `https://docs.frontmatter-gen.com` keeping path and query.
