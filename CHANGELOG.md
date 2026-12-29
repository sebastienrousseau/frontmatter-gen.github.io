# Changelog

All notable changes to this website are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `frontmatter-gen` is now `frontmatter-gen-site` and
  `frontmatter-gen-preview` is now `frontmatter-gen-site-preview`. The route and the site are
  unchanged.

## [0.0.3] - Unreleased

### Changed

- Bumped the `python-test` dependency group in `requirements/` (`hypothesis` 6.170.15, then 6.170.28).
- Bumped the `github-actions` group: `actions/setup-node` 7.2.0, `github/codeql-action` 915412f, `ossf/scorecard-action` 2.6.0.
- Moved hosting from GitHub Pages to Cloudflare Workers static assets (`wrangler.jsonc`): preview Worker `frontmatter-gen-preview` on workers.dev, production Worker `frontmatter-gen` on `frontmatter-gen.com/*`, deployed by `deploy-cloudflare.yml`; `/404` and missing pages return status 404.
- Built with `ssg` 0.0.77, pinned in `mise.toml` and installed in CI from its checksummed release archive.
- `make build` writes `public/` only (no longer committed, no longer mirrored to `docs/`), prunes what the host must not serve and fails on `ssg audit` or `scripts/check-seo.py` findings.
- `_layouts/` now come from the anonymous Metadata theme (`themes/metadata`) in ssg-themes.github.io (`make theme-sync`, CI "Layouts match the theme"). The site's name, logo, icons, navigation, footer links, copyright holder, CSP origins and software facts moved from the layouts into each page's front matter.
- Release signing principals and the security contact use `sebastienrousseau@users.noreply.github.com`.
- Icons come from cloudcdn.pro; the CSP no longer allows `cdn.jsdelivr.net` or any `https:` image host other than cloudcdn.pro.
- Python scripts pass `ruff` (lint, format, cyclomatic complexity 10), enforced in CI.

### Fixed

- Internal links use the directory form `/x/` instead of `/x/index.html`.
- `llms.txt` and `llms-full.txt` printed `Ellipsis` for the JSON `{ ... }` example.
- The thank-you page is `noindex` and left out of the sitemap; `robots.txt` no longer blocks the `noindex` pages.
- `security.txt` expires within a year and names `/contact/` as its contact page.
- Accessibility (WCAG 2.2 AAA, pa11y axe + htmlcs: 20 of 20 pages pass, was 2 of 21 in the gallery):
  - The colour-mode control's accessible name includes its state ("Colour theme: Dark"), restored after a reload.
  - Pages reflow at 320 px: the home terminal grid stacks below 64rem, and code blocks, terminals and long inline code wrap instead of scrolling.
  - The code-block window bar is a border rather than a pseudo-element overlay, so contrast is measurable; the breadcrumb separator, FAQ counts and button links in prose meet 7:1.
  - The FAQ filter is a group of `aria-pressed` buttons (it was a `tablist` with no tabs); breadcrumb links and FAQ controls are 44 px targets; wide tables are focusable, named scroll regions.

## [0.0.2] - 2026-10-31

### Changed

- Bumped the `python-test` dependency group in `requirements/` (`hypothesis` 6.170.13 and `pytest` 9.2.0).

### Fixed

- Removed redundant `aria-label` on `<ul class="hero-assurances">` in `_posts/index.md` to satisfy `html-validate@10` (`aria-label-misuse`) in CI and unblock GitHub Pages deployment.
- Ordered `python3 scripts/post-build.py` before `ssg audit` in `.github/workflows/release.yml` so `/.well-known/security.txt` is present during release link auditing, and preserved `docs/_csp/` assets in `.github/workflows/ci.yml`.

## [0.0.1] - 2026-10-31

### Added

- Launched `frontmatter-gen.com` (`frontmatter-gen.github.io`) compiled with
  native Rust Static Site Generator (`ssg` 0.0.69) and the Skeletonic CSS
  `kairo` brand-matched terracotta, parchment cream, and slate-navy theme.
- Documented `frontmatter-gen` v0.0.15 across 20 pages: zero-copy extraction
  (`extract_raw_frontmatter`), YAML 1.2 (`noyalib`), TOML 1.1, and JSON parsing,
  configurable DoS budgets (`ParseOptions`), HTML `<meta>` tag synthesis
  (`generate_metatags`), `fmg` CLI, Miri Tree Borrows verification, and
  structure-aware `Arbitrary` fuzzing.
- Enforced WCAG 2.2 Level AAA accessibility across 41 audited color token pairs
  (`>= 7.51:1` light mode, `>= 7.53:1` dark mode), full keyboard navigation, and
  3-state theme persistence (`Light`, `Dark`, `System`).
- Added Subresource Integrity (`sha384-` SRI), strict Content Security Policy
  (CSP) headers, RFC 9116 `/.well-known/security.txt`, CycloneDX SBOM
  generation, and `llms.txt` / `llms-full.txt` bundles.
- Dual-licensed under Apache-2.0 OR MIT.

[Unreleased]: https://github.com/sebastienrousseau/frontmatter-gen.github.io/compare/v0.0.1...HEAD
[0.0.1]: https://github.com/sebastienrousseau/frontmatter-gen.github.io/releases/tag/v0.0.1
