# Changelog

Plugin-level releases. Per-skill versions live in [VERSIONS.md](VERSIONS.md).

## 2.0.0 — 2026-12-16

**Creative directions become complete identity concepts, and a new skill: `mockup-design`.** A founder no longer picks between three mood boards. Each direction is shown the way it would live: its stylescape, a finished logo concept when a new logo is in scope, mockups, and its website, on one presentation app with comparison, comments and the rationale. Mockups start from a shared core of identical scenes so the directions compare fairly, then each direction adds its own world of 5–8 frames. A designer draws each direction's logo concept; the agent briefs it, checks it (SAD, lookalike sweep, implementation grid) and places it, and never presents a generated mark as a concept. `mockup-design` puts the finished brand out in the world for a case study, a pitch or a founder's vision, with artwork built in code (no Figma), placed with any image tool and checked glyph by glyph, for designers and non-designers alike. Figma Weave joins the art-direction toolset as a peer.

- **mockup-design 1.0.0** — new Application skill: the finished brand out in the world, for a case study, a pitch or a founder's vision. One opening question for both routes (where would you love to see this brand? big and small), suggestions drawn from the positioning, the two tests (only this brand? would it really be here?), a shot list written as a sequence (idea → origin → parts → world → close) and checked for media mix, scale ladder, own-brand subjects and campaign lines on paid media. Runs in two places: once per direction inside creative direction (the shared core plus that direction's own set, on the direction's logo concept) and after the pick for the case study. A shorter direction-set checklist covers the 5–8 frames each direction adds inside creative direction. The full set checklist asks for typographic frames, composite (2-up to 4-up) frames, repetition fields, human-to-digital swings, a wildcard, camera and crop variety, and motion through the set. Six lanes (flat, surface, object, shoot, 3D, motion); artwork built in code at the surface's aspect ratio and approved flat (no Figma); surface frames base-plate-first, compared against the plate, every glyph checked. Tool-agnostic (Flora, Figma Weave, Krea, ComfyUI, Higgsfield, ChatGPT, Gemini, or Claude-only composites). References: presentation-patterns (from Pentagram, Koto, JKR and Turner Duckworth case studies), scene-ideation, production (from Jack Watson's Weave workflow and two client rounds). Evals 1–5.
- **creative-direction 1.22.0** — each direction is presented as a complete identity concept: stylescape, a finished logo concept (via `logo-design`, when a new logo is in scope), mockups (via `mockup-design`) and the website. The mockup kit becomes a shared core (identical scenes, plates and copy across directions, for a fair compare) followed by each direction's own equal-sized set; each direction carries its own mark at the same finish instead of a shared placeholder. The presentation app gains a Logo tab, phase and FAQ copy that answers the logo question by scope, a copy deck with a slot for every surface, and build rules from the reference template (one token set per direction feeding every view, disjoint shell and direction namespaces with a leak test, a quiet shell, one folder per author, imagery made at build time). Core physical scenes can be flat, recoloring vector shapes. Stylescape tiles are tagged by element so gaps show before presenting. Eval 6 updated. Mockup kit: "Never let a generator set the type" becomes "the generator places type; it never sets it": type is set in code as flat artwork, a model may place it on the base plate as supplied, and every line is checked against the artwork at 100%. Points at `mockup-design` for the case-study set after the pick.
- **logo-design 1.14.0** — when a new logo is in scope, runs once per direction inside creative direction to a finished, unlocked concept (full SAD pass and lookalike sweep, equal finish across directions), then refines and locks the chosen one after the pick. Concepts are filed under `.agents/assets/logo/concepts/<direction>/` until the pick. A designer draws each concept; the agent briefs, checks (SAD, lookalike sweep, implementation grid), prepares and places it, and never presents a generated mark as a concept. Applied frames come from `mockup-design`.
- **art-direction 1.6.0** — the no-logo, no-brand-type rule gains its one exception: finished artwork placed onto a surface for a mockup (`mockup-design`), checked letter for letter. Library imagery still never carries the mark or brand type. Figma Weave is a peer node canvas (routing table, per-tool notes, free tier), no longer "outside the stack"; eval 7 updated.

| Skill | Version |
|---|---|
| `mockup-design` | 1.0.0 |
| `creative-direction` | 1.22.0 |
| `logo-design` | 1.14.0 |
| `art-direction` | 1.6.0 |

## 1.9.0 — 2026-12-13

**Depth, measured details and safer imagery.** `web-design` gains independent review before shipping, measured Edge Lines, text-over-imagery contrast checks (with `scripts/check-text-contrast.mjs`, adapted from Google's demolab under Apache-2.0) and an interface-guidelines review (adapted from Vercel's Web Interface Guidelines, MIT). Reduced motion is gated rather than reset across `motion-design`, `web-design` and `creative-direction`, and `motion-design` adds a multi-plane scroll-scene recipe and an add-to-cart stepper. `art-direction` adds Layered Plates for Depth, select-first and hex-token edits with a ΔE ≤ 2 check, and a Nano Banana 3 tool entry (Balerion-reviewed); `logo-design` corrects Raster to SVG for Nano Banana 3's layered SVG and says a traced sketch is never filed as a logo file, even as a stand-in (Balerion-reviewed). `brand` asset intake measures from pixels, `product-film` pulls reference films first, and house bans cover Space Grotesk, Fraunces, Instrument and Cormorant by default.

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
- **logo-design 1.13.4** — `generative-tooling.md` → Raster to SVG corrects "ChatGPT and Gemini don't vectorize": Nano Banana 3 returns SVG, but per Google's docs it's embedded raster layers (base64, capped at 2K) plus live `<text>` (some vector shapes may be present), and its transparent logo is a raster PNG. A traced sketch or wireframe is never offered as a logo file or filed in `.agents/assets/logo/`, even as a stand-in. Neither is a master logo file: the mark still goes through Arrow or a tracer, then construction; the wordmark is outlined licensed type. Open any "SVG" and look for an embedded `data:image` before treating it as vector. Construction step in SKILL.md points at it. Eval 6.
- Repo process: `scripts/baseline-eval.py diverge` and a same-brief divergence check in `CONTRIBUTING.md` for skills that pick colour, type or layout (no skill version change).

| Skill | Version |
|---|---|
| `brand` | 1.30.0 |
| `design-principles` | 1.13.2 |
| `creative-direction` | 1.21.3 |
| `art-direction` | 1.5.0 |
| `logo-design` | 1.13.4 |
| `design-system` | 1.1.2 |
| `web-design` | 1.19.0 |
| `motion-design` | 1.8.0 |
| `product-film` | 1.2.0 |

## 1.8.0 — 2026-11-25

**New skill: `design-system`.** Design-system foundations agents can't skip. One page per foundation (color, typography, spacing, radius and nested corners, elevation, grid and layout, motion, iconography), each with sections, a mockup per section, edge cases with fixes, and Instructions for agents (steps, self-checks, do's and don'ts); written with the owner and approved before it counts. Tokens in code are the single source of truth, the design file (Paper by default) and `.agents/foundations/` stay in sync with them, and `scripts/check-foundations.py` (stdlib Python) checks WCAG contrast on token pairs per theme, raw and off-scale values, Tailwind arbitrary and default-palette classes, nested corners, and pages that drift from the tokens (new `references/foundation-page-template.md`, `foundations.md`, `design-file-sync.md`, `enforcement.md`).

| Skill | Version |
|---|---|
| `design-system` | 1.0.0 |

## 1.7.0 — 2026-11-24

**web-design 1.13.0 — template-hero and type-scale tells.** The 50/50 hero, hero KPI strips, body-size sprawl, a third mono face for numbers, button walls, and nested card cages; hero copy stays short, and blogs/docs/changelogs/tool pages skip the marketing hero.

- Repo process: every skill behavior change is tested in a blind head-to-head against a no-skill baseline and the previous skill version; a rule that doesn't beat the baseline gets cut or rewritten (`CONTRIBUTING.md`, `CLAUDE.md`).

| Skill | Version |
|---|---|
| `web-design` | 1.13.0 |

## 1.6.0 — 2026-11-23

**New skill: `product-film`.** Launch films, muted landing-page hero loops, and promo/social cuts built in code with Remotion from the product's real tokens, components, locked logo, and voice; message-first beat sheet, three style frames, pure-function-of-time scenes cut on bars, brand-in-motion rules (one end-card logo reveal from an allowed set, one motif, ΔE ≤ 2 color, real UI only), and decode-and-verify before sign-off (new `references/story-and-beats.md`, `engine.md`, `brand-in-motion.md`, `render-and-verify.md`).

- **motion-design 1.6.2** (2026-11-18) — routes launch films, hero loops, and promo/social cuts to `product-film`.
- **collateral-design 1.15.1** (2026-11-18) — routes launch films, hero loops, and promo/social video cuts to `product-film`.
- **design-principles 1.12.0** (2026-11-18) — Corrections Become Rules: end-of-session capture of the brand owner's corrections (asked, edited, nudge, revert-or-pick), filtered to reusable rules, owner-approved, precedence below the fixed core, core-contradicting corrections routed as brand changes; two new evals.
- **creative-direction 1.20.0** (2026-11-18) — Taste Rules section in the design doc's Living Record (rule, why, scope, default it beats, signal, source, check) with an Archived subsection.
- **collateral-design 1.15.0** (2026-11-17) — self-serve building-block kit: points to design.md and the art-direction specs, 2–3 approved examples per format, every slot locked / flexible / off limits, render checks, and governance for new examples (new `references/self-serve-kit.md`).
- **web-design 1.12.0** (2026-11-17) — interactive pieces built on a tested headless behavior library (stay with shadcn/Radix if present, otherwise Radix, React Aria, or Base UI), never hand-rolled ARIA; ship check tabs through each piece and confirms focus returns to the trigger.
- **web-design 1.11.0** (2026-11-17) — self-reported accessibility checklist in the ship check; each item reported as Passed / Issue found / Needs manual testing / N/A, never Passed unless fully tested (new `references/accessibility-report.md`).
- **art-direction 1.3.0** (2026-11-18) — Shader Treatments spec in style-specs.md (earned by the muse, palette-only, one per system, static first, rights travel with the image), shader tells in imagery-slop.md, and a CRT/chromatic-aberration eval.
- **collateral-design 1.14.0** (2026-11-12) — "shaders where the brand warrants" now links to `art-direction` → Shader Treatments so both skills use one rule.
- **creative-direction 1.19.0** (2026-11-18) — five-field record for every adopted component (what it is, how it's built, behavior, use / don't use, must meet) in the design doc's Application Notes.
- **web-design 1.10.0** (2026-11-12) — match loop against the source for replications/redesigns; agent-parity item in the ship checklist.
- **art-direction 1.2.1** (2026-11-18) — creative-direction's mockup kit added to the related-skills line (base plates for the fixed mockup scenes).
- **creative-direction 1.18.0** (2026-11-11) — present directions in the CF Stylescapes app with a fixed mockup kit (new `references/mockup-kit.md` and `references/presenting-directions.md`).
- **art-direction 1.2.0** (2026-11-11) — node-based generator paths and Adobe MCPs (new `references/node-generators.md`, `references/adobe-mcps.md`, `references/tool-sources.md`).
- README, INSTALL, and the plugin marketplace description now list all 10 skills, including `product-film`.
- **Releases.** Every plugin version now gets a matching `v<version>` git tag and GitHub Release (notes taken from this changelog), because skill aggregators subscribe to releases. A workflow at `.github/workflows/release.yml` creates the release when the plugin version changes on `main`.

| Skill | Version |
|---|---|
| `product-film` | 1.0.0 *(new)* |
| `motion-design` | 1.6.2 |
| `collateral-design` | 1.15.1 |
| `design-principles` | 1.12.0 |
| `creative-direction` | 1.20.0 |
| `web-design` | 1.12.0 |
| `art-direction` | 1.3.0 |

## 1.5.0 — 2026-10-29

**A worked example: Magister, end to end.** `examples/magister/` is one brand taken through every skill. It holds exactly what the skills write into a project: `brand.md` (with Toolkit), `brand-strategy.md`, the living `design.md`, the locked logo files, the art-direction library, and the Claude Design kit. It also holds the rendered deliverables: logo identity, homepage, motion pass, and collateral viewer. The README is honest about what was reconstructed after the fact (the strategy record has no verbatim session log, and the file says so) and lists the open items.

- **The art direction was run for real, with the 1.2.0 skill as written.** That covered references from the web, a spec, a style test run twice (GPT Image 2.5 and Arrow 2.0 in Flora, plus agent-drawn SVG), verdicts, edits, and an approved, treated library with a manifest. It cost $1.27. The test caught real failures and tightened the spec each time:
  - archival anchors dragged the 1960s into "present-day" photos
  - a hero image read as a trading floor
  - stock-home-office clichés
  - an operator marker echoed the logo's ring
  - an illustration collapsed at spot size
- `art-direction` 1.1.0 — lessons from that run, written back into the skill:
  - **Upload anchors into the tool first.** Providers often can't fetch hotlink-protected hosts like Wikimedia.
  - **Say what to take from a reference** ("only the light, contrast, and grain — not the equipment or era").
  - **A generated "archival" photo is fabrication.** Use the real archive.
  - The skill now links the worked example.
- README "Getting started" points at the example.

| Skill | Version |
|---|---|
| `art-direction` | 1.1.0 |

## 1.4.0 — 2026-10-28

**Easier to start, wherever you run it.** Two kinds of user were getting stuck at the front door: founders with no website yet, and people using the Claude app rather than a coding agent.

- **No website yet.** `brand` 1.29.0 no longer assumes a URL to crawl. For a brand that doesn't exist, it gathers the name, the idea, and anything already made, then confirms the competitor set. Instead of a meaningless scorecard, it shows the competitive visual landscape side by side with the shared lane named. It calls the depth a Revolution by default, records anything the founder loves as Fixed core, and routes to `brand-strategy`. New trigger phrases: "starting a new brand," "we don't have a website yet."
- **The Claude app.** The skills assumed a writable project folder. Now, with no folder, they read the brand documents from a Claude Project's knowledge and hand back complete updated files to replace them, never leaving the record only in chat history. The rule lives in `brand` and in the header of each document template (`brand.md`, `brand-strategy.md`, `design.md`), so every skill that reads the file inherits it (`brand-strategy` 1.12.2, `creative-direction` 1.17.1).
- **INSTALL and README** explain how to zip and upload the skills to the Claude app, and how to set up one Claude Project per brand.

| Skill | Version |
|---|---|
| `brand` | 1.29.0 |
| `brand-strategy` | 1.12.2 |
| `creative-direction` | 1.17.1 |

## 1.3.0 — 2026-10-28

**Claude Design.** Every Claude plan includes it, and it's where the people who never open a terminal will make most of their decks and one-pagers. The skills now put the brand there.

- `creative-direction` 1.17.0 — **publish the approved system to Claude Design** as a design system, so every new project inherits the type, color, logo, and components. Syncs from the site repo if one exists, otherwise from a small kit in `.agents/assets/design-system/` (new location, owned by `creative-direction`): `tokens.css`, license-permitting fonts, the locked logo files, rights-cleared imagery, and preview cards. The operator runs `/design-sync` and approves the plan; the agent checks the sync's validation rather than trusting the preview cards. Re-syncs as `logo-design` and `art-direction` add to the record. `.agents/` stays the source of truth. New reference: `claude-design.md`.
- `collateral-design` 1.13.0 — Claude Design is a first choice for decks and one-pagers non-designers will keep editing (exports PDF, PPTX, Google Slides). Photography sourcing now goes brand's own → `art-direction` library → licensed stock → open-licensed comps.
- `web-design` 1.9.0 — optional Claude Design canvas exploration, handed off to Claude Code; the handoff is a starting point for the custom build, not the build.
- `brand` 1.28.0 — the Toolkit question also asks about design canvases (Claude Design, Figma), and the template lists Claude Design.
- INSTALL gains a Claude Design section.

| Skill | Version |
|---|---|
| `creative-direction` | 1.17.0 |
| `collateral-design` | 1.13.0 |
| `web-design` | 1.9.0 |
| `brand` | 1.28.0 |

## 1.2.0 — 2026-10-28

**New skill: `art-direction`.** It was held for v2 on the grounds that it needed a connected generator. With the 1.1.0 Toolkit, Claude + ChatGPT or Gemini is a full working tier, so it ships now. It turns the creative direction into the brand's actual imagery across four classes — photography, illustration, iconography, pattern & texture — plus the rules for combining them.

- **Imply, then show.** Each style is first written as a plain paragraph traced to the muses and the emotional target. Then the agent finds real web references for each class (4–6, each captioned with the one quality it contributes, plus a deliberate near-miss), and the user points at what's right. References are marked reference-only or usable. Icons are rendered in candidate libraries using the brand's own concepts rather than shown from marketing pages.
- **A spec two people would converge on.** Field-by-field formats per class, hex palette anchors, a never list, combination rules, and one treatment recipe implemented in code (ImageMagick for files, an SVG filter for the web).
- **Test the style before locking it.** Illustration especially: a test sheet runs the same spec across deliberately different subjects (a person, an object, an abstract idea the brand must explain, the product), hard cases, and sizes, run twice to check the results are siblings. The user approves the style on the sheet, not on the written spec. The agent builds what it can in SVG itself and runs the rest in connected tools.
- **Produce by tier.** Tier 2 generates directly (Flora, Adobe, Higgsfield) with anchors attached. Tier 1 gets a primer for a ChatGPT Project or Gemini Gem, so each request is one line plus attached anchors, with an edit-first loop. Tier 0 uses treated free stock and draws in code, and is honest about what it can't produce.
- **Nothing enters the library unreviewed.** Every image is checked against its spec and a new imagery-slop list, judged in place next to the approved set, and given one verdict (approve / edit / re-prompt / reject). Approved files are treated, filed, and logged in `manifest.md` with rights and alt text.
- **Hard rules.** No logo or brand type inside generated images. No "in the style of" a living artist. No fabricated customers, team members, or product shots.
- **New context location: `.agents/assets/imagery/`**, owned by `art-direction` (documented in the README and CLAUDE.md context tables). `.agents/design.md` gains an Art Direction living-record section.

**Wiring**

- `creative-direction` 1.16.0 — the stylescape board gets its imagery from `art-direction`'s board pass; items 4–7 of the system are decided as direction and spec'd there.
- `logo-design` 1.13.0 — new **Raster to SVG** section. ChatGPT and Gemini output raster only, and SVG they write by hand is the hand-drawn failure. Real vectorizing paths are Quiver's Arrow (API `/v1/svgs/vectorizations` with `arrow-2`, or inside Flora or Paper), Adobe `image_vectorize`, local Potrace, Figma's image trace (rougher), and Vectorizer.AI, plus how to prompt a sketch so it traces cleanly. Quiver examples updated to `arrow-2`.
- `web-design` 1.8.0, `collateral-design` 1.12.0 — place imagery from the `art-direction` library; route new needs back to it.
- `brand` 1.27.1 — lists `art-direction` among the skills that write into `brand.md`.

| Skill | Version |
|---|---|
| `art-direction` | 1.0.0 *(new)* |
| `creative-direction` | 1.16.0 |
| `logo-design` | 1.13.0 |
| `web-design` | 1.8.0 |
| `collateral-design` | 1.12.0 |
| `brand` | 1.27.1 |

## 1.1.0 — 2026-10-28

Ask about tools once, and treat Claude + ChatGPT as a real working setup. Four skills used to ask "what image tools do you have?" separately, and INSTALL described anything short of a connected generator as low-fidelity.

- **Toolkit section in `.agents/brand.md`.** `brand` checks for itself which generator and canvas MCPs are connected and whether keys like `QUIVER_API_KEY` are set, asks one plain question about tools you run by hand (ChatGPT, Gemini, Midjourney…), and records a tier: **0** Claude only · **1** plus a generator you run yourself · **2** a generator connected to the agent. `creative-direction`, `logo-design`, `web-design`, and `collateral-design` read it instead of asking, and write back anything new they find connected. Existing `brand.md` files without the section still work — the first skill that needs it asks once and fills it in.
- **INSTALL leads with the tiers.** Tier 1 (Claude + a generator you run yourself) is documented as a complete working setup: the agent writes the prompt packs, you run them and bring the images back. Connected tools (Quiver, Flora / Higgsfield, Adobe, Figma, Paper) are listed under Tier 2.
- ChatGPT and Gemini are now named explicitly in the prompt-pack path in `creative-direction` and `logo-design`.

| Skill | Version |
|---|---|
| `brand` | 1.27.0 |
| `creative-direction` | 1.15.0 |
| `logo-design` | 1.12.1 |
| `web-design` | 1.7.2 |
| `collateral-design` | 1.11.2 |

## 1.0.1 — 2026-08-21

Documents the `npx` install path. No skill content changed — this worked at 1.0.0, it just wasn't written down anywhere.

- `npx skills add zstvns/design-skills --all` installs all 8 skills into `.agents/skills/` via the [skills](https://github.com/vercel-labs/skills) CLI, wiring up every detected agent (Claude Code, Codex, Cursor, Amp, Cline, Antigravity, and more) and writing a `skills-lock.json`. Verified end to end against the live repo: all 8 discovered with correct descriptions, every `references/` and `evals/` file intact after install.
- README and `INSTALL.md` now lead with npx for non-Claude-Code hosts and demote the manual clone-and-symlink to the "manage it yourself" option.
- Documented that re-syncing is safe: these skills never write state inside their own folder, so an update that replaces the skill files can't destroy a user's brand context, strategy record, or logo assets. (This is the failure mode that cost `makerskills` its users' archives — worth stating as a deliberate property rather than luck.)

## 1.0.0 — 2026-08-07

Initial public release. Eight skills, installable as a Claude Code plugin or symlinked into any Agent Skills host.

**Skills**

| Skill | Version |
|---|---|
| `brand` | 1.26.1 |
| `brand-strategy` | 1.12.1 |
| `design-principles` | 1.11.1 |
| `creative-direction` | 1.14.2 |
| `logo-design` | 1.11.2 |
| `web-design` | 1.7.1 |
| `collateral-design` | 1.11.1 |
| `motion-design` | 1.6.1 |

**Packaging**

- Added `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` — installable via `/plugin marketplace add zstvns/design-skills`
- Added `INSTALL.md` documenting the (entirely optional) recommended connections: Quiver API, Figma MCP, Adobe MCP, Paper MCP, and Flora or Higgsfield for generative rich media
- Rewrote `README.md` with an install path, a five-minute getting-started, an intent → skill routing table, and a roadmap

**Documentation**

- Documented the full context-document architecture. The library reads and writes four `.agents/` documents plus a logo asset directory; only `brand.md` had been documented, while `design.md` — which `web-design` and `collateral-design` both hard-gate on — was not mentioned anywhere.

**Cross-reference correctness**

- Removed every routing reference to a skill that doesn't exist yet. Shipped skills previously handed off to `email-design`, `social-design`, `art-direction`, `brand-naming`, and `design-critique` as though they were installed.
  - `email-design` / `social-design` → `collateral-design`, which already owns social posts, OG images, and email graphics as fixed formats
  - `art-direction` → `creative-direction`, which owns asset direction until a v2 art-direction skill can assume it
  - `brand-naming` → described as a separate naming exercise rather than a skill handoff
  - `design-critique` → prose reworded to "a later critique"; Related Skills entries annotated *(planned — not yet shipped)* so the roadmap signal survives without implying availability
