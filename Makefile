# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: all build audit contrast validate lint test verify serve theme-sync clean help

all: verify

help:
	@echo "Available Makefile targets:"
	@echo "  make build      - Build the site into public/ with ssg (mise.toml) and audit it"
	@echo "  make audit      - Run WCAG 2.2 AAA checks and SSG audit"
	@echo "  make contrast   - Verify color tokens against WCAG 2.2 AAA math ratios"
	@echo "  make validate   - Validate Markdown frontmatter schema integrity"
	@echo "  make lint       - Validate README, release versions, notes, and SPDX headers"
	@echo "  make test       - Run automated regression tests"
	@echo "  make verify     - Run full gate: lint, test, audit"
	@echo "  make serve      - Serve compiled site locally from public/"
	@echo "  make theme-sync THEME_DIR=<ssg-themes>/themes/metadata - copy _layouts/ from the theme"
	@echo "  make clean      - Remove build artifacts and temporary files"

# ssg comes from mise.toml; CI installs the same release from its
# checksummed archive. post-build.py makes the fixes ssg does not,
# prune-output.py drops what the host must not serve, then `ssg audit`
# and check-seo.py gate the final tree.
build:
	@rm -rf public
	@ssg build -f ssg.toml -q
	@python3 scripts/post-build.py
	@python3 scripts/prune-output.py public
	@ssg audit -f ssg.toml -o public --severity warn --fail-on warn
	@python3 scripts/check-seo.py public https://frontmatter-gen.com

test:
	@python3 scripts/regression-test.py
	@node --test tests/property.test.js

audit: contrast validate build

contrast:
	@python3 scripts/audit-contrast.py
	@python3 audit/contrast.py

validate:
	@python3 scripts/validate-frontmatter.py

lint:
	@./scripts/verify_release_version.sh
	@python3 scripts/validate_readme.py
	@python3 scripts/release_notes.py --check
	@python3 scripts/validate_spdx_headers.py

verify: lint audit test

serve: build
	@cd public && python3 -m http.server 8000 --bind 127.0.0.1

# The layouts come from the Metadata theme (themes/metadata) in ssg-themes.github.io;
# CI fails when _layouts/ differs from the theme at its pinned commit.
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

clean:
	@rm -rf public dist .cache .wrangler coverage *.log
	@echo "Workspace cleaned."
