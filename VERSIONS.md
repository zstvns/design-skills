# Design Skills Versions

Plugin version: **1.9.0** — see [CHANGELOG.md](CHANGELOG.md).

Current versions of all skills. Agents can compare against local versions to check for updates.

| Skill | Version | Status | Last Updated |
|-------|---------|--------|--------------|
| brand | 1.30.0 | Built | 2026-12-08 |
| design-principles | 1.13.2 | Built | 2026-12-10 |
| brand-strategy | 1.12.2 | Built | 2026-10-28 |
| creative-direction | 1.22.0 | Built | 2026-12-16 |
| art-direction | 1.6.0 | Built | 2026-12-15 |
| logo-design | 1.14.0 | Built | 2026-12-16 |
| design-system | 1.1.2 | Built | 2026-12-13 |
| web-design | 1.19.0 | Built | 2026-12-13 |
| collateral-design | 1.15.1 | Built | 2026-11-18 |
| motion-design | 1.8.0 | Built | 2026-12-13 |
| product-film | 1.2.0 | Built | 2026-12-13 |
| mockup-design | 1.0.0 | Built | 2026-12-16 |
| design-critique | — | Planned | — |
| email-design | — | Folded into `collateral-design` | — |
| social-design | — | Folded into `collateral-design` | — |
| brand-naming | — | Planned | — |

## Unreleased Skill Changes

- **mockup-design 1.0.0** — new Application skill: the finished brand out in the world, for a case study, a pitch or a founder's vision. One opening question for both routes (where would you love to see this brand? big and small), suggestions drawn from the positioning, the two tests (only this brand? would it really be here?), a shot list written as a sequence (idea → origin → parts → world → close) and checked for media mix, scale ladder, own-brand subjects and campaign lines on paid media. Runs in two places: once per direction inside creative direction (the shared core plus that direction's own set, on the direction's logo concept) and after the pick for the case study. A shorter direction-set checklist covers the 5–8 frames each direction adds inside creative direction. The full set checklist asks for typographic frames, composite (2-up to 4-up) frames, repetition fields, human-to-digital swings, a wildcard, camera and crop variety, and motion through the set. Six lanes (flat, surface, object, shoot, 3D, motion); artwork built in code at the surface's aspect ratio and approved flat (no Figma); surface frames base-plate-first, compared against the plate, every glyph checked. Tool-agnostic (Flora, Figma Weave, Krea, ComfyUI, Higgsfield, ChatGPT, Gemini, or Claude-only composites). References: presentation-patterns (from Pentagram, Koto, JKR and Turner Duckworth case studies), scene-ideation, production (from Jack Watson's Weave workflow and two client rounds). Evals 1–5.
- **creative-direction 1.22.0** — each direction is presented as a complete identity concept: stylescape, a finished logo concept (via `logo-design`, when a new logo is in scope), mockups (via `mockup-design`) and the website. The mockup kit becomes a shared core (identical scenes, plates and copy across directions, for a fair compare) followed by each direction's own equal-sized set; each direction carries its own mark at the same finish instead of a shared placeholder. The presentation app gains a Logo tab, phase and FAQ copy that answers the logo question by scope, a copy deck with a slot for every surface, and build rules from the reference template (one token set per direction feeding every view, disjoint shell and direction namespaces with a leak test, a quiet shell, one folder per author, imagery made at build time). Core physical scenes can be flat, recoloring vector shapes. Stylescape tiles are tagged by element so gaps show before presenting. Eval 6 updated. Mockup kit: "Never let a generator set the type" becomes "the generator places type; it never sets it": type is set in code as flat artwork, a model may place it on the base plate as supplied, and every line is checked against the artwork at 100%. Points at `mockup-design` for the case-study set after the pick.
- **logo-design 1.14.0** — when a new logo is in scope, runs once per direction inside creative direction to a finished, unlocked concept (full SAD pass and lookalike sweep, equal finish across directions), then refines and locks the chosen one after the pick. Concepts are filed under `.agents/assets/logo/concepts/<direction>/` until the pick. A designer draws each concept; the agent briefs, checks (SAD, lookalike sweep, implementation grid), prepares and places it, and never presents a generated mark as a concept. Applied frames come from `mockup-design`.
- **art-direction 1.6.0** — the no-logo, no-brand-type rule gains its one exception: finished artwork placed onto a surface for a mockup (`mockup-design`), checked letter for letter. Library imagery still never carries the mark or brand type. Figma Weave is a peer node canvas (routing table, per-tool notes, free tier), no longer "outside the stack"; eval 7 updated.
