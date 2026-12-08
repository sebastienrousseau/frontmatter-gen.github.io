---
name: "Frontmatter Gen"
short_name: "frontmatter-gen"
title: "Changelog & Release History: Frontmatter Gen"
description: "Release history and semantic changelog for frontmatter-gen through v0.0.15 and the frontmatter-gen.com documentation portal."
keywords: "frontmatter-gen changelog, frontmatter-gen v0.0.15, noyalib migration, release notes"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://frontmatter-gen.com/changelog/"
logo: "https://cloudcdn.pro/clients/frontmatter-gen/v1/logos/frontmatter-gen.svg"
banner: "https://cloudcdn.pro/stocks/images/quantum-computer-room-1200.webp"
banner_alt: "Frontmatter Gen: Zero-Copy Frontmatter Extraction and Parsing in Rust"
eyebrow: "Release History"
headline: "Changelog"
lead: "Every release increments strictly by +0.0.1 with signed tags, full test coverage, and zero unsafe code."
category: "Information"
changefreq: "weekly"
date_published: "2026-01-15T00:00:00Z"
date_modified: "2026-10-31T00:00:00Z"
priority: "0.8"
slug: "changelog"
url: "/changelog/"
apple_touch_icon_sizes: "192x192"
schema_type: "WebPage"
theme_color: "#22242f"
locale: "en_GB"
icon_png: "https://cloudcdn.pro/clients/frontmatter-gen/v1/icons/192x192.png"
icon_apple: "https://cloudcdn.pro/clients/frontmatter-gen/v1/icons/180x180.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2026"
licence_note: "Frontmatter Gen. Dual-licensed under Apache-2.0 OR MIT."
tagline: "Zero-copy frontmatter extraction and multi-format parsing library and CLI for YAML 1.2, TOML, and JSON in Rust with HTML meta tag synthesis and zero unsafe code."
software_name: "frontmatter-gen"
software_language: "Rust"
software_runtime: "Rust 1.85.0+ (Edition 2024)"
software_repo: "https://github.com/sebastienrousseau/frontmatter-gen"
software_version: "0.0.15"
software_licence: "https://opensource.org/licenses/Apache-2.0"
nav_1_label: "Formats"
nav_1_url: "/formats/"
nav_2_label: "Architecture"
nav_2_url: "/architecture/"
nav_3_label: "API & CLI"
nav_3_url: "/api/"
nav_4_label: "Benchmarks"
nav_4_url: "/benchmarks/"
nav_5_label: "FAQ"
nav_5_url: "/faqs/"
nav_cta_label: "Get Started"
nav_cta_url: "/getting-started/"
foot_a_title: "Documentation & API"
foot_a_1_label: "Getting Started"
foot_a_1_url: "/getting-started/"
foot_a_2_label: "Supported Formats"
foot_a_2_url: "/formats/"
foot_a_3_label: "Pipeline Architecture"
foot_a_3_url: "/architecture/"
foot_a_4_label: "Rust API & CLI Reference"
foot_a_4_url: "/api/"
foot_a_5_label: "Performance Benchmarks"
foot_a_5_url: "/benchmarks/"
foot_b_title: "Ecosystem & Workflows"
foot_b_1_label: "Static Site Generators"
foot_b_1_url: "/use-cases/"
foot_b_2_label: "Markdown CMS Pipelines"
foot_b_2_url: "/use-cases/"
foot_b_3_label: "SEO Meta Tag Synthesis"
foot_b_3_url: "/use-cases/"
foot_b_4_label: "Miri & Fuzzing Assurance"
foot_b_4_url: "/security/"
foot_b_5_label: "Enterprise & Support"
foot_b_5_url: "/contact/"
foot_c_title: "Trust & Legal"
foot_c_1_label: "About & Governance"
foot_c_1_url: "/about/"
foot_c_2_label: "Release Changelog"
foot_c_2_url: "/changelog/"
foot_c_3_label: "Accessibility (WCAG AAA)"
foot_c_3_url: "/accessibility/"
foot_c_4_label: "Privacy Policy"
foot_c_4_url: "/privacy/"
foot_c_5_label: "Terms of Use"
foot_c_5_url: "/terms/"
---

All notable changes to **Frontmatter Gen** (`frontmatter-gen`) are documented below following strict `+0.0.1` Semantic Versioning.

## [v0.0.15] - 2026-10-31
### Fixed
- Resolved a Miri symbolic alignment check failure (`_mm_load_si128` 16-byte alignment requirement on 8-byte aligned slice inside `memchr` 2.8.2) during `edge_case_tests::test_large_frontmatter` by upgrading `noyalib` to `0.0.60`.
### Added
- Reached **100.00% line, function, and region unit test coverage** across all 10 source files (`src/lib.rs`, `src/extractor.rs`, `src/parser.rs`, `src/meta.rs`, `src/error.rs`, `src/config.rs`, `src/engine.rs`, `src/fs.rs`, `src/markdown.rs`, `src/template.rs`).

## [v0.0.14] - 2026-04-19
### Changed
- Migrated YAML parsing and serialization from `serde_yml` (archived YAML 1.1) to pure-Rust **`noyalib`** (YAML 1.2) as recorded in ADR-0003.
- Preserved explicit YAML 1.2 tags via `Value::Tagged(String, Box<Value>)` and `Value::as_tagged()`.
- Added `ParseOptions` (`validate`, `max_depth`, `max_keys`) and `parser::parse_with_options` for configurable DoS budget enforcement.
- Added Miri verification with `-Zmiri-strict-provenance -Zmiri-tree-borrows -Zmiri-symbolic-alignment-check`, 4 `cargo-fuzz` targets, and `cargo-vet` supply-chain auditing.

## [v0.0.1 - v0.0.13] - 2023-2026
### Added
- Core zero-copy frontmatter extraction (`extractor::extract_raw_frontmatter`), automatic format detection (`detect_format`), multi-format parsing (YAML, TOML, JSON), HTML meta tag synthesis (`meta::generate_metatags`), optional `cli` (`fmg`) binary, and optional `ssg` static site builder.
- Full historical release notes are available in the [GitHub CHANGELOG.md](https://github.com/sebastienrousseau/frontmatter-gen/blob/main/CHANGELOG.md).
