# Design Skills Versions

Plugin version: **1.8.0** — see [CHANGELOG.md](CHANGELOG.md).

Current versions of all skills. Agents can compare against local versions to check for updates.

| Skill | Version | Status | Last Updated |
|-------|---------|--------|--------------|
| brand | 1.30.0 | Built | 2026-12-08 |
| design-principles | 1.13.1 | Built | 2026-12-01 |
| brand-strategy | 1.12.2 | Built | 2026-10-28 |
| creative-direction | 1.21.2 | Built | 2026-12-01 |
| art-direction | 1.5.0 | Built | 2026-12-10 |
| logo-design | 1.13.3 | Built | 2026-12-01 |
| design-system | 1.1.1 | Built | 2026-12-01 |
| web-design | 1.14.0 | Built | 2026-12-08 |
| collateral-design | 1.15.1 | Built | 2026-11-18 |
| motion-design | 1.6.2 | Built | 2026-11-18 |
| product-film | 1.1.0 | Built | 2026-12-08 |
| design-critique | — | Planned | — |
| email-design | — | Folded into `collateral-design` | — |
| social-design | — | Folded into `collateral-design` | — |
| brand-naming | — | Planned | — |

## Unreleased Skill Changes

- **design-principles 1.13.1** — house bans cover faces we choose; an existing client brand or locked wordmark that already uses one is flagged in a brand audit (don't silently swap it or refuse the work); replacing it is a brand change (brand lead, then the owner).
- **logo-design 1.13.3** — the wordmark house-ban pointer adds the same inherited-brand rule.
- **design-system 1.1.1** — the `allowBannedTypefaces` example in enforcement.md uses a `<Banned family>` placeholder, not a real banned face.
- **creative-direction 1.21.2** — frontend-boilerplate typography rule is one sentence: house bans (the four families, owner override only), then the rest of the wave cohort banned as defaults.
- **design-principles 1.13.0** — house-bans Space Grotesk, Fraunces, Instrument (any cut), and Cormorant (any cut) by default; only the owner can lift them with an explicit override in that project's typography foundation or brief, and agents never self-override.
- **design-system 1.1.0** — `check-foundations.py` flags those house-banned families unless `allowBannedTypefaces` records the owner's override; a `foundations-ignore` comment does not lift them.
- **creative-direction 1.21.1** — type sourcing and the boilerplate point at the house bans; the stylescapes specimen example no longer uses Cormorant Garamond.
- **logo-design 1.13.2** — wordmark guidance points at the house bans (owner override only).
- **creative-direction 1.21.0** — FaceTypes is the go-to free source for distinctive type: browse the site or its `fonts.json` catalog, pick against `brand.md`, download from the official source it names, and have the operator read each font's own licence (a listing is not a licence; licences are not all OFL). Self-host approved files as WOFF2 with `@font-face` and a preload. New `references/type-sources.md`.
- **logo-design 1.13.1** — wordmark licensing points at FaceTypes as the go-to free source and at the official-source licence check, not a blanket 'OFL Google fonts' assumption.
- **design-system 1.0.1** — typography foundations record self-hosted font files and point at FaceTypes / type-sources when a role still needs sourcing.
- **web-design 1.13.1** — craft floor and ship check: self-host brand faces (WOFF2, `@font-face`, preload); no production dependency on a third-party font stylesheet.
- **art-direction 1.4.0** — new "The Repaint Loop" in `generation.md` for visuals built in code: render 4–5 key frames at the final aspect ratio, run image-to-image with two different models ("a real live-action still, keeping the exact same composition"), stack render | A | B, list the differences, fix them in code. The model output never ships; the brand's palette wins. Pointers from style-specs (shader treatments) and the skill's Step 6. Adapted from Michael Heina's threejs-cinematic-skill-for-agents (MIT).
- **product-film 1.1.0** — render-and-verify gains "Checks Beyond Stills": stepped sequences at real frame timing, a brightness scan every 0.2 s for lighting jumps, confirm the shipped build is the approved one and that build-time look/version settings took in `dist/`, and paint an effect's mask in false colour before tuning numbers. Same source.
- **web-design 1.14.0** — the three.js / WebGL line in `tooling.md` points at the repaint loop.
- **brand 1.30.0** — asset intake gains two sections: "Measuring from pixels" (divide by capture scale, font size ≈ cap height ÷ 0.7 or ÷ 0.66 for wide faces, line height baseline to baseline, video stills at 10 fps with timing from frame counts, palette shown in proportion to coverage, every value read by eye flagged, canvas/WebGL/video heroes measured from stills) and "Rules that earn their place" (3–6 one-line rules each with a number, kept only if a capable model would get them wrong, layout as shares and relations, tokens named by role). SKILL.md ingest list points at both. Adapted from Julien Thibeaut's extract-taste (MIT).
- **art-direction 1.5.0** — `generation.md` gains "Layered Plates for Depth" (plan the frame; background first, its prompt reserving the copy area and foreground zones; check it before any foreground; foreground layers on transparent backgrounds using the background as reference for camera height, scale and ground contact; the one-real-photograph test; compare against the raw background so the focal point isn't hidden; file the stack as one asset), adapted from Google demolab (Apache-2.0). "Edit Before You Regenerate" adds select-first editing (tap, doodle, mask), hex recolours, split-into-layers-and-swap, transparent cut-outs, naming a font doesn't lift the no-text rule, and keeping SynthID / C2PA credentials in the library and telling the client it's AI-made (optimizers strip C2PA). `tool-sources.md` adds a Nano Banana 3 entry checked against Google's pages; the Adobe, Comfy, Unreal and Weave integrations are marked announced, not verified. SKILL.md Step 6 and the Step 8 manifest line follow. Evals 13–14.
