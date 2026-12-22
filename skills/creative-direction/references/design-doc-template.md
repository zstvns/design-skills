# `.agents/design.md` Template

The creative-direction record, generated at the end of the exercise — the detailed visual-system spec the application skills build against. Counterpart to `brand-strategy`'s `.agents/brand-strategy.md`: this is the deep record; the distilled system also gets written into `.agents/brand.md`.

Create it as concepts take shape; finalize on the client's pick. Keep the rejected concepts — they document *why* the chosen one won and seed later flexes.

**This is a living record, not a snapshot.** `creative-direction` writes the founding sections; every downstream skill that *decides* a brand asset **appends its decision here** — `logo-design` writes the Logo section, `art-direction` the Art Direction specs, `motion-design` the Motion System as built, application skills their adopted libraries, application notes, and a five-field record for every component they adopt; any skill appends owner-approved Taste Rules from the brand owner's corrections. Each append carries a date and the one-sentence *why*, and updates the `Last updated` line. Read before deciding; append after deciding; never re-derive or contradict an existing section silently — if a decision changes, update the section and note what changed. The distilled result of any append also flows to `.agents/brand.md` where it affects the Fixed core / Flexible range.

```markdown
# Creative Direction — [Brand Name]
<!-- This file is .agents/design.md. With no project folder (the Claude app), it lives in the Claude Project's knowledge: read it from there, and whenever you change it, hand back the complete updated file so the user can replace the old one. -->

*Last updated: [date] · Status: [concepts presented / direction chosen / system finalized]*
*Depth: [Revolution / Evolution] · Source: .agents/brand-strategy.md + .agents/brand.md audit [date]*
*Chosen direction: [name] · Published copy: [none / Notion / PDF — regenerate from this file]*

## Emotional Target (carried from brand-strategy)
The Big Three the system must produce — every choice below traces here.

## Concepts Explored
<!-- All concepts presented, chosen one marked. Keep the rejected ones and why. -->
### Concept [name] — [chosen / not chosen]
- **Muses → abstractions:** [muse cue] → [abstracted brand element]. (e.g. Kaaba brick geometry → ownable grid; concentric rings → dotted "unity" motif)
- **Material boundary:** [the materials that exist, what each stands for] · **Left out:** [at least one material, and why]
- **Through-line / signature element:** [the one unforgettable functional hook]
- **Why it answers the feeling:** …
- **Why chosen / not chosen:** …

## Presentation
- **Presentation app:** [deployment URL, or the single-file HTML set] (see presenting-directions.md)
- **Copy deck:** [where it lives] — the shared words every direction's website and mockups use
- **Mockup kit (locked [date]):** [D1 laptop hero · D2 phone · D3 social/OG · D4 email · P1 business card · P2 billboard/poster · P3 tee · + module scenes], each with its camera note and copy-deck slots; base plates in `.agents/assets/imagery/mockup-scenes/` (see mockup-kit.md)
- **Own sets:** [N scenes per direction, via `mockup-design`; shot lists in `.agents/assets/mockups/<direction>/`]
- **Team verdict:** gains / trade-offs per direction; the team pick and why

## The System (chosen direction)
### Color
| Role | Name | Hex | Notes |
|------|------|-----|-------|
<!-- background · text primary/secondary · action/CTA (protected) · support. Ramps. Ownership vs competitor set. -->
### Typography
| Role | Typeface | Foundry / license | Weights | Notes |
|------|----------|-------------------|---------|-------|
<!-- display · heading · body · (mono). Chosen to suit the direction. Commercial license confirmed. -->
### Motif / Pattern & Texture
Ownable motif (its abstraction source), texture techniques, off-logo deployment.
### Material boundary
The materials that exist in the chosen world, what each stands for, and the materials deliberately left out. Imagery, texture, and mockups stay inside it; `art-direction` inherits the exclusions onto every class's never list.
### Iconography
Source of truth, stroke/fill/grid rules, tiers.
### Illustration / Product abstraction
Defined style, or explicit "none."
### Photography
Subjects, treatment/grade, or deliberate absence.
### Motion (directional note)
What the motion feels like.
### Design tokens
<!-- The :root token set from frontend-boilerplate.md, filled from the above. -->

## Documented Styles & Asset Sources
Photo / graphic / icon / type styles, and where sourced assets came from (stock, Envato, Freepik, generated — note tool). Saves the application skills from guessing.

## Application Proof
The chosen direction on the core mockup kit, its own set, and its homepage (links/exports). Confirms it has legs applied.

## Challenges & Differentiation
Implementation difficulties across the board; how different this is from each direct competitor; anything the client weighed to decide.

## Self-Audit (adversarial, on the rendered board)
AI-slop tropes found (listed, not "none"); cover-the-logo result on board AND applied fragment; foundational-category scores vs the competitor set.

---
<!-- ============ LIVING RECORD — appended by downstream skills ============ -->

## Logo *(appended by logo-design · [date])*
The approved mark: construction/geometry notes, lockups, clear space, minimum size, color/reversed variants, misuse rules — and the SAD verdict. Mirrors the Logo section of .agents/brand.md; this copy carries the fuller rationale.

**Locked assets** — the canonical files application skills PLACE (never rebuild, re-space, recolour, crop, box, or re-typeset):

| Asset | Canonical file | Use |
|-------|----------------|-----|
| Primary lockup | `.agents/assets/logo/logo-lockup.svg` | default, everywhere |
| Icon / mark alone | `.agents/assets/logo/logo-icon.svg` | favicon, avatar, tight spaces |
| Inverse | `.agents/assets/logo/logo-lockup-inverse.svg` | dark grounds |
| Mono | `.agents/assets/logo/logo-lockup-black.svg` · `-white.svg` · `-gray.svg` | 1-colour, print, etch |
| Social avatar · app icon | `.agents/assets/logo/avatar.svg` · `app-icon.svg` | square · rounded |
| Raster | `.agents/assets/logo/raster/` | PNG + JPEG, for surfaces that can't take SVG |

**Clear space:** · **Minimum size:** · **Reserved colour:**
<!-- If a needed variant doesn't exist, route back to logo-design and have it added — never improvise one at the point of use. -->


## Art Direction *(appended by art-direction · [date])*
The imagery specs — one per class, each opening with its plain-language style paragraph and closing with its never list (format: art-direction → style-specs.md).
### Photography · ### Illustration · ### Iconography · ### Pattern & Texture
### Combination rules
Which classes share a surface, layer order, shared DNA, which class leads in which medium.
### Treatment recipe
The one grade every image runs through — values, plus the file and web implementations.
### Anchors & library
Anchor set per class (`.agents/assets/imagery/anchors/`), the approved library and its `manifest.md`, the reference board, and the generator + primer in use (`prompts.md`).

## Icon Library — as adopted *(appended by art-direction, or the deciding skill · [date])*
The actual library/system shipped (named pack or custom set), grid/stroke/fill rules as implemented, where it diverged from the Iconography spec above and why.

## Motion System — as built *(appended by motion-design · [date])*
Easing tokens, duration scale, stagger step, reduced-motion rule, and the signature moves as shipped. Extends the directional Motion note above into the enforceable system.

## Application Notes *(appended by web-design / collateral / email / social / mockup-design skills · [date])*
Decisions made during application that future work must respect: grade/treatment implementations, places the system flexed and the ruling on whether the flex is now canon — and a record for every component the direction adopts.

### Components
<!-- One block per adopted component, all five fields filled. Why: a component recorded only by name gets rebuilt differently by whoever touches it next — later agents and designers shouldn't have to guess. Field set adapted from Octahedroid's AI-readiness criteria (https://x.com/OctahedroidHQ/status/2120608475969433971). -->
#### [Component name] *(adopted by [skill] · [date])*
- **What it is:** purpose, one line.
- **How it's built:** structure, the tokens it uses, the assets it places.
- **Behavior:** across breakpoints and content extremes — long or short text, missing image, many or few items.
- **Use / don't use:** when to reach for it, and when something else is right.
- **Must meet:** the accessibility, performance, and brand constraints it has to satisfy.

<!-- Example:
#### Proof strip (adopted by web-design · 2026-11-12)
- What it is: one row of customer logos that earns credibility directly under the hero.
- How it's built: <section> → label + <ul> of logos; --space-6 vertical padding; label in --color-muted; logos as mono SVG via currentColor, sourced per .agents/assets/imagery/manifest.md.
- Behavior: 6 across ≥1024px, 3×2 on tablet, scroll-snap row on mobile (no auto-marquee). Under 4 logos → swap for one pull-quote; over 8 → the strongest 8, never a carousel. Missing file → drop the logo, never type the name in its place. Label wraps to two lines max.
- Use / don't use: once per page, under the hero, when 4+ recognizable customers exist. Not as a section divider, not on pricing, never with logos the client lacks permission to show.
- Must meet: alt = company name on each logo; fixed aspect-ratio boxes, zero layout shift, each SVG under 4 KB; all logos mono in --color-muted — never their own brand colors, so the action color stays protected.
-->

## Taste Rules *(appended by any skill after owner approval · [date])*
Rules distilled from the brand owner's corrections — see `design-principles` → Corrections Become Rules. Precedence: brand.md > the fixed core above > Taste Rules > skill defaults; a taste rule only adds to or tightens the core, never loosens it — a correction that would is a brand change, routed to the brand lead.

<!-- One block per approved rule. Nothing lands here before the owner approves it. -->
#### [Rule, stated as a token or role where possible]
- **Why:** the owner's words, or an *inferred* reason they confirmed.
- **Scope:** component | brand.
- **Beats default:** the skill default it overrides, if any.
- **Signal:** asked / edited / nudge / revert-or-pick.
- **Source:** the session it came from · [date].
- **Check:** the lint rule or token restriction that enforces it, if any.

<!-- Example:
#### Hover and press transitions use --dur-fast
- Why: "the 400ms hover felt sluggish — it should feel instant." (owner's words)
- Scope: component.
- Beats default: motion-design's `--dur-base` for component transitions.
- Signal: edited (400ms → 200ms).
- Source: homepage build review · 2026-11-18.
- Check: lint rule — no raw ms values in transition / animation; durations must use --dur-* tokens.
-->

### Archived
<!-- Rules from a rejected direction, or superseded with the owner's approval. Keep the full block, add: Archived [date] — reason. -->
```
