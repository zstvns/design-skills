# `.agents/brand.md` Template

Copy this structure when creating the brand context document. Fill what's known; leave a `*(TBD — see brand-strategy / creative-direction)*` note where a section is still upstream. Prefer concrete specifics (hex values, named faces, real muses) over adjectives.

```markdown
# Brand Context — [Brand Name]
<!-- This file is .agents/brand.md. With no project folder (the Claude app), it lives in the Claude Project's knowledge: read it from there, and whenever you change it, hand back the complete updated file so the user can replace the old one. -->

*Last updated: [date]*
*Sources ingested: [live site, logo files, style guide, social, decks, tokens — what this was built from]*

## Brand at a Glance
**Name:**
**Name usability:** (radio test — hear it, spell it? · mouth test — easy to say? flag if phonetically/orthographically taxing)
**One-liner:**
**Category:** (what shelf they sit on / how people describe the type of thing this is)
**REO depth:** (Revolution / Evolution / Optimization — and what that means here)

## Emotional Target (Big Three)
The feelings this brand must produce. Everything is judged against these.
1.
2.
3.

## Muses
Each muse needs a *stealable visual cue* — not just admiration.
| Muse | What we steal (the visual cue) |
|------|-------------------------------|
| | |

## Audience
Who this must feel right *to*. (If `.agents/product-marketing.md` exists, link it instead of duplicating.)
**Primary:**
**They already find [X] beautiful / trustworthy / premium:**

## Visual System
*Value tags:* `[eye]` = read by eye · `≈ [basis]` = a derived estimate (e.g. `≈ 40px, from cap height`). Use ≈ for estimates only, keep the tag on the value here, and list each tagged value in the asset inventory with its source. Rules from a reference, muse or competitor are labeled "Reference: [source]" and go under Muses, never here (see asset-intake.md → Rules that earn their place).

### Color
| Role | Color | Value | Ramp (base +2 shades +2 tints) |
|------|-------|-------|-------------------------------|
| Background | | | |
| Text — primary | | | |
| Text — secondary | | | |
| Accent / action | | | |
| Support | | | |
**Action-color protection:** (where it must NOT appear)

### Typography
| Role | Typeface | Weights allowed | Style rules |
|------|----------|-----------------|-------------|
| Display | | | |
| Heading | | | |
| Body | | | |
**Prohibited:** (system fonts, fallbacks, weights/styles never to use)

### Composition
**Grid / spacing logic:**
**Density:**
**How the eye is directed:**

### Pattern & Texture
**Patterns:**
**Textures / surface treatment:**
**Motifs:**
**Where they apply / don't:**
**Material boundary:** (2–3 materials that exist in this world, what each stands for)
**Left out:** (at least one material deliberately excluded)

### Illustration
**Style:**
**When used:**
**Branded / product abstractions:**

### Iconography
**System / source:**
**Rules:** (one icon per concept, stroke/fill, sizing)

### Photography
**Photo styling:**
**Treatment / grade:**
**Art-direction notes:**

## Logo
**Locked assets:** `.agents/assets/logo/` — `logo-lockup.svg` (primary) · `logo-icon.svg` (mark) · `-inverse` / `-black` / `-white` / `-gray` · `avatar.svg` · `app-icon.svg`
**Primary lockup:**
**Secondary / mark:**
**Clear space:**
**Minimum size:**
**Misuse:** (what never to do — at minimum: never recolour, crop, box, re-space, or re-typeset it; place the locked file, don't rebuild it)

## Voice
(If `.agents/product-marketing.md` exists, link it.)
**Tone:**
**Personality (3–5 adjectives):**

## Fixed Core vs. Flexible Range
*The section that lets a later critique tell a legitimate flex from a drift.*

**Fixed core — must ALWAYS hold** (the non-negotiables that make it recognizably this brand):
-
-

**Flexible range — free to flex** (and the contexts where flexing is right):
-
-

**A flex is legitimate when:** it still produces the Emotional Target above, even if it drops the everyday type/color/layout.

## In Use
Links and examples of correct application across mediums.
-

## Toolkit
*What the operator can actually use to produce assets — about the person running the skills, not the brand. Captured once by `brand`; every skill reads it before choosing a tool path and updates it when something changes.*

**Tier:** (0 — Claude only · 1 — plus a generator the operator runs by hand · 2 — a generator connected to the agent)
**Generators the operator runs by hand:** (e.g. ChatGPT / GPT Image, Gemini, Midjourney — or none)
**Connected to the agent:** (MCPs and keys detected in-session — e.g. Flora, Adobe, Figma, Paper, `QUIVER_API_KEY`)
**Design canvas:** (e.g. Claude Design, Figma, Paper — or none)
**Last confirmed:** [date]
```
