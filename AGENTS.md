<!-- DCI-LAW:BEGIN 2026-11-30 -->
## DCI operating law (pinned 2026-11-30; source of truth: DigitalCurrensy/agent-skills law/DCI-LAW-BLOCK.md)
1. Step 0 first. Confirm `git remote -v` shows DigitalCurrensy/ICEWEAR-VEZZO-ROP4-WEBSITE, `git status` is clean, and you can open draft PRs. If not, stop and print: BLOCKED AT STEP 0: Not attached to DigitalCurrensy/ICEWEAR-VEZZO-ROP4-WEBSITE. Never build a standalone preview, mock server, or swapped stack.
2. Two-Track Unicorn Logic. Track 1 shared foundation (the 11 houses, dci-auth, dci-toolkit, dci-agent-mesh, dci-cli-house, dci-brand-research-kit, dci-workflow-engine, dci-layer-engine, schema-house-app, aio-geo-protocol) moves in one lockstep wave with zero skipped repos and every PR verified on main. Track 2 puts 80 percent of effort on paying customers for CLIP OR NOT and HOOK DROP.
3. Sovereign auth. DigitalCurrensy/dci-auth on Cloudflare Workers, D1 and WebCrypto. No Better Auth, next-auth, Clerk, Auth0, or other auth vendor in new code.
4. AIO.GEO. Public surfaces keep /llms.txt, AI-crawler-open robots.txt, sitemap.xml, JSON-LD, canonical and OG tags, and store an `@aio-geo/cli` audit receipt after every material public-page change. We do not sell LLM rankings.
5. S3b on every UI lane. High density, ultra-premium, ultra-3D realistic, original palette with WCAG contrast proof, no near-black plus gold default, no purple AI gradient, no sparse filler. Screenshots at 1440x900 and 375x812, Lighthouse accessibility 95 or more and performance 90 or more, designed empty, loading, error, offline and success states.
6. S0 to S10b. Every build has a Concept Ledger concept_id in dci.manifest.json, passes `dci-check validate` and `dci-check pins --all-houses`, pins houses through the current wave lockfile, ships a Founder Decision Packet, an IP Deposit checklist, and an S10b learned and earned entry. Every real production bug becomes an eval-house regression case.
7. Licenses. MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, OFL-1.1, Zlib only (canonical list: DigitalCurrensy/compliance-house policies/LICENSE-ALLOWLIST.json). Free tools only.
8. Safety. Code work runs in Cursor cloud agents as draft PRs (founder rule 2026-11-30); never the GitHub Copilot coding agent. Never push main, force push, merge, approve your own PR, use admin bypass, deploy, run remote D1 commands, print secrets, publish @dci/*, or touch DigitalCurrensy/logic-cube. Stripe test mode only. Zero em or en dashes. No stubs, placeholders, canned output, or fake data. Integer cents.
9. Full law and the 7-point operating playbook: DigitalCurrensy/agent-skills law/DCI-OPERATING-LAW.md.
<!-- DCI-LAW:END -->

## This repo

DigitalCurrensy/ICEWEAR-VEZZO-ROP4-WEBSITE is the static campaign site for Rich Off Pints 4 at https://richoffpints.com. Concept Ledger concept_id is 55 (MASTER.tsv row 55, status shipped, repo column empty, read at 049670cca086fa75bb7c0738ff573dfcd756de7c).

Keep the existing page, game embed, and The Drop CMS seat. Add logic only.

- There is no account and no sign-in. Do not add Better Auth, next-auth, Clerk, Auth0, or any other auth vendor. If a human later adds accounts, DigitalCurrensy/dci-auth is the only sign-in.
- `cms/` binds 127.0.0.1, localhost, or ::1. Do not publish private personal records. Do not publish minors' data. A minor subject on any future event stays `export_class` `internal_only`.
- Do not edit paths owned by open pull request 3: `.github/dependabot.yml`, `.github/workflows/ci.yml`, `.github/workflows/security.yml`, `.gitleaks.toml`, `.pre-commit-config.yaml`, `.sops.yaml`, `CODEOWNERS`, `SECURITY.md`.
- `build.sh` still fetches the approved HTML, then runs the link guards, then `scripts/assemble_public.sh` copies `robots.txt`, `sitemap.xml`, `llms.txt`, and `geo/album.jsonld` into `public/` and inserts the JSON-LD before `</head>` when the fetched page has none.
- Traction names already on the page are not v2.1 envelopes. `ledger/return_path.py` refuses product `icewear` until schema-house adds it to the envelope enum. There is no checkout on this site. Do not invent cents.
- Do not deploy from an agent. Do not run `wrangler deploy`. Do not print secrets. Do not publish `@dci/*`.
