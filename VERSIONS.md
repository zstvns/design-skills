# Design Skills Versions

Plugin version: **1.8.0** — see [CHANGELOG.md](CHANGELOG.md).

Current versions of all skills. Agents can compare against local versions to check for updates.

| Skill | Version | Status | Last Updated |
|-------|---------|--------|--------------|
| brand | 1.30.0 | Built | 2026-12-08 |
| design-principles | 1.13.2 | Built | 2026-12-10 |
| brand-strategy | 1.12.2 | Built | 2026-10-28 |
| creative-direction | 1.21.3 | Built | 2026-12-13 |
| art-direction | 1.5.0 | Built | 2026-12-13 |
| logo-design | 1.13.3 | Built | 2026-12-01 |
| design-system | 1.1.2 | Built | 2026-12-13 |
| web-design | 1.19.0 | Built | 2026-12-13 |
| collateral-design | 1.15.1 | Built | 2026-11-18 |
| motion-design | 1.8.0 | Built | 2026-12-13 |
| product-film | 1.2.0 | Built | 2026-12-13 |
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
- **web-design 1.15.0** — independent review before shipping: after the self-check, a fresh reviewer gets only the URL or screenshots, the brief and the competitors (never the plan); a UX walkthrough reviewer for flows; findings sorted real issue / tool glitch / guess; the builder still does save → refresh → read-back; no reviewer means "not independently reviewed"; small named tweaks skip it. New `references/independent-review.md`, adapted from Oil UI (MIT).
- **design-principles 1.13.2** — Judge Your Own Work points at the fresh-reviewer step for built sites.
- **web-design 1.16.0** — craft details gain "Edge Lines (measured)" under Alignment: one text line and at most one box line per container, an icon column, a trailing line, edge-or-centered rows, fixes in container padding or a shared inset, and a pass defined as within 1px at 1440 and 390px with overlays open. Ship check and Non-Negotiables gain the matching edge-lines step. Adapted from pritamux/gridlines (MIT; its probe is not bundled).
- **design-system 1.1.2** — Spacing foundation points at recording a product's edge lines, so layout work measures against them.
- **motion-design 1.7.0** — reduced motion is gated, not reset: motion lives inside `@media (prefers-reduced-motion: no-preference)` with a calm base instead of the blanket `.01ms` reset; smooth scroll, `@view-transition` and scroll-driven animations are gated; carousels drop the transform, not just the transition. Rewrites the section in `motion-floor.md`, drops a stray vendor aside from the GSAP note, and adds the check-by-emulation step. Sources: Chrome's Modern Web Guidance 1.0 and Top 10 things AI gets wrong in web development.
- **web-design 1.17.0** — motion floor and ship check follow the gating rule; new modern-platform scan step (`npx modern-web-guidance@latest legacy-scan .`, provisional and partial); drops the same vendor aside from the GSAP paragraph.
- **creative-direction 1.21.3** — Magister stylescapes example gates `scroll-behavior: smooth` behind `prefers-reduced-motion: no-preference`.
- **product-film 1.2.0** — new "Reference pull" step between Discovery and Interview Round 2: pull 2–3 similar launch films (Retriever's launch video library), note each one's technique, length and why it fits in `brief.md`, and use them to name the Round 2 options. References set technique and pacing, are never copied shot for shot, and the brand tokens win.
- **web-design 1.18.0** — text over imagery is measured, not sampled: per-box checks on the rendered page at 1440×900, 1366×768 and 390×844 (median 4.5:1 body / 3:1 large, worst 15% of pixels, weakest 3×2 cell, last-line band, background variance) with new `scripts/check-text-contrast.mjs` (adapted from Google demolab, Apache-2.0, license kept); fix order move/redo plate → focus blur → feathered radial veil → text-shadow last; scroll pages get `?p=` / `?screenshot=1` / `?reducedMotion=1` and transition captures at start−0.001, start, 25%, 50%, 95%; display type sized with `clamp(min(vw, dvh))`. Hero patterns gain the no-header opening and the title sandwiched between depth layers. Evals 15–16.
- **web-design 1.19.0** — new `references/interface-guidelines.md`: a line-by-line interface review (keyboard and focus, targets and touch, forms, state and URLs, loading, content, motion, layout, performance) adapted from Vercel's Web Interface Guidelines (MIT, notice kept), with house rules on top — interactive pieces on Radix, React Aria or Base UI; brand voice beats Vercel's copy preferences; WCAG 2 stays the contrast floor (APCA a second opinion). The tooling list points at it. Evals 17–18.
- **motion-design 1.8.0** — UI motion techniques gain a multi-plane scroll scene recipe under §7 Parallax (three planes, near layer 2–3× background, 6–10% overscan in one shared 16:9 frame, edge-anchored cut-outs clamp only inward travel, one-way transitions, no yo-yo, hide layers only when 100% covered, ≤ 6 heavy images live, positions computed purely from scroll, pointer parallax off on touch and under reduced motion); "Hide a scene change behind a solid object" under §5 Masking (clip-path at a column or door edge, both scenes at full opacity, no crossfade ghost); and a worked add-to-cart stepper from Stir (grows left so the plus stays put, rolling tabular digits, bin at one, limit fade and shake, accelerating hold-to-repeat, polite live region, instant under reduced motion). Sources: Google demolab (Apache-2.0), W Studio. Evals 7–8.
- **art-direction 1.5.0** — `generation.md` gains "Layered Plates for Depth" (plan the frame; background first, its prompt reserving the copy area and foreground zones; check it before any foreground; foreground layers on transparent backgrounds using the background as reference for camera height, scale and ground contact; the one-real-photograph test; compare against the raw background so the focal point isn't hidden; file the stack as one asset), adapted from Google demolab (Apache-2.0). "Edit Before You Regenerate" adds select-first editing (tap, doodle, mask), hex recolours, split-into-layers-and-swap, transparent cut-outs, naming a font doesn't lift the no-text rule, and keeping SynthID / C2PA credentials in the library and telling the client it's AI-made (optimizers strip C2PA). `tool-sources.md` adds a Nano Banana 3 entry checked against Google's pages; the Adobe, Comfy, Unreal and Weave integrations are marked announced, not verified. SKILL.md Step 6 and the Step 8 manifest line follow. Evals 13–14.
