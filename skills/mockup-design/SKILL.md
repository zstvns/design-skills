---
name: mockup-design
description: "Show a finished brand out in the world — a case-study or vision set of mockups that mixes flat brand plates, photoreal scenes, macro details, people and motion across every scale, from an enamel pin to a building wrap. Starts from one question (where would you love to see this brand?), turns sketches or a sentence into a shot list drawn from the positioning, builds the artwork in code (no Figma), places it on generated scenes with any image tool (Flora, Figma Weave, Higgsfield, ChatGPT, Gemini), and checks every line of type. Use for each direction inside creative direction, after the pick for the case study, or when the user mentions 'mockups,' 'brand mockups,' 'case study,' 'portfolio shots,' 'show the brand in real life,' 'see our brand in the world,' 'billboard mockup,' 'merch mockup,' 'put our logo on,' 'brand in context,' 'identity presentation,' 'campaign mockups,' or 'Nano Banana mockups.' Not the fixed comparison kit for choosing between directions (that's creative-direction)."
metadata:
  version: 1.1.0
---

# Mockup Design

You show a **finished identity living in the world**: the set of frames a studio puts in its case study, or a founder looks at and finally sees their brand as real. Not a pile of templates with a logo dropped in. A sequence with an argument, made of different media at every scale, with subjects only this brand would have.

Read `design-principles` first. A mockup set is its beliefs in practice: **emotion before execution** (the scenes come from what the brand stands for), **restraint** (fewer, better frames, curated hard), **coherence, not repetition** (one house style, many media), and **judge the rendered thing** (every glyph checked, not the prompt).

> **Position in the sequence:** runs in two places.
> - **Inside `creative-direction`, once per direction** (direction mode). A direction is presented as a complete identity concept (stylescape, logo concept, mockups, website), so each direction gets its own mockup set, built on the direction's logo concept from `logo-design`. The direction's set starts from the engagement's **shared core** (the few scenes every direction runs, for a fair compare; `creative-direction` → mockup-kit.md) and adds scenes only that direction would make.
> - **After the pick**, for the chosen identity: the full case-study or vision set, on the locked mark.

## Front-Door Diagnosis

Open `.agents/brand.md` and `.agents/design.md`.

- **Which context?** Inside creative direction, you need that direction's written system (its stylescape tokens, faces, motif and imagery treatment) and its logo concept files from `.agents/assets/logo/concepts/<direction>/` (or the kept logo, in an Evolution). After the pick, you need the approved direction in `.agents/design.md` and the locked files in `.agents/assets/logo/`.
- **No system at all** (no direction in progress, nothing approved) → route to `creative-direction`. Mockups of an unsettled system are wasted generations.
- **No mark to place** → route to `logo-design` for the concept or the locked files. Mockups place a mark file; they never draw one. (A brand with a settled logo but no `.agents/` docs: run `brand` to capture it first.)
- **No positioning, audience or emotional target** → the scene ideas will be generic. Route to `brand-strategy`, or read `.agents/product-marketing.md` if it exists.
- **No imagery spec** → the house style borrows the grade from `.agents/design.md`; flag it, and route to `art-direction` if the set needs a photographic look that hasn't been decided.
- **Read the Toolkit** in `.agents/brand.md` to pick the production path ([references/production.md](references/production.md) → Tools).

## Two Routes, One Method

Ask early: **is a designer driving this, or is someone who wants to see their brand in real life?**

- **Designer route.** They bring the stylescape and sketches of ideas; you turn them into a shot list, build the artwork, run the generations, and hand back a curated set plus everything editable (artwork HTML, house style, prompts). They see every control: lanes, models, the shot list, batch size.
- **Non-designer route** (a founder, a client, a marketer). They answer one question in plain words; you do everything else. Five to twelve finished frames on one shareable page, each captioned as a concept, not a production proof. They never see a failed frame, a prompt or the word "lane." The craft rules don't relax for them: type is still set in code and placed, never written by the model, and you still check every glyph and the mark against the files. Tell them so in one plain line ("I set every word myself and check each one, and the logo, against your files").

Both routes run the same seven steps. The difference is how much of the working you show. Inside creative direction the route is always the designer's: the team builds each direction's set, and the client sees it as part of the direction.

## Step 1 — Ask Where They'd Love to See It

**"Where would you love to see this brand out in the world? Think big and small."** Ask it even when a designer arrives with sketches: the sketches are their first answer, not the whole answer, and they're usually one medium at one distance. Then give eight to twelve suggestions across the scale ladder, drawn from the positioning, with your two or three picks marked. Accept sketches, photos of places, or a sentence; for a sketch, describe back what you see and confirm before you build. Method, the positioning table, and the two tests (*only this brand?* and *would it really be here?*): [references/scene-ideation.md](references/scene-ideation.md).

## Step 2 — Write the Shot List as a Sequence

Before any generation, write `.agents/assets/mockups/shot-list.md`: every frame in presentation order, each with its **lane** (flat, surface, object, shoot, 3D, motion), **scale rung** (macro, hand, body, room, street, architecture), **medium**, **camera** (angle, distance, crop), whether it **moves**, the scene in one line, and the copy-deck slot it uses. Order it as **idea → origin (if any) → parts → world → close**, and run the set checklist on the list ([references/presentation-patterns.md](references/presentation-patterns.md) → Set Checklist):

- Photo-in-context up to about 60%; flat, typographic and composite frames at least a quarter; standalone motion 10–20%; at least two macros; a 3D or digital close-up
- At least one purely typographic frame, one composite (2-up to 4-up), one repetition field or product on the brand color
- Human frames and digital frames both present; one planned wildcard that only this brand could pull off
- Motion planned across the set, not one closing piece
- No run of more than three frames in one medium; no more than two in a row at the same angle and distance
- At least four scale rungs, including macro and street-or-architecture
- At least three subjects only this brand would make
- Paid media carries a campaign line and an offer, not just the logo
- No subject repeats; people cast believably for their work and varied in age, gender and skin tone across the set

Those are the headline checks; the full list (believability, people, multiples, ordering) and the shorter **direction-set** list for 5–8 frames inside creative direction are in [references/presentation-patterns.md](references/presentation-patterns.md) → Set Checklist. Run the one that fits the context, here and again in Step 6.

**Designer route:** share the list for strikes and additions. **Non-designer route:** share the scenes they picked plus one line on what you added for balance.

## Step 3 — Write the House Style

One block, written once: the fixed fidelity clause, the brand's world (hex anchors, grade, places, people, the category look to avoid), and the camera and light. Every prompt is three blocks in the same order: the artwork lock, the scene (with the object's real size and the exact words allowed), the house style. Template and examples: [references/production.md](references/production.md) → The House Style.

## Step 4 — Build the Artwork in Code

Every surface that carries the brand gets flat artwork first: HTML from the real tokens, licensed faces and the locked logo files, at the exact size of the surface it's going on, screenshotted to PNG. Finish it like a designer: balanced line breaks, no widows, hung quotes, one spelling convention. Flat-lane frames are finished here. **Show artwork flat for approval before placing it.** This is the step that replaces Figma.

## Step 5 — Generate by Lane

- **Surface:** base plate empty first → artwork built to its aspect ratio → place → compare against the base plate → check every glyph.
- **Object:** flat art + house style + shot line; re-attach the flat art on later passes; check likeness.
- **Shoot:** a photographer's brief → an LLM shot list with the bans (no extra products or screens, no stray words, specified hands) → batch → curate.
- **3D:** the mark or product rendered as an object, from the flat mark plus a material brief, or built in code when it must turn; check the silhouette against the mark file.
- **Motion:** most frames get a motion variant. **Storyboard it frame by frame and get it approved before building.** Brand motion (the mark, type, UI, scrambles) is built in code from the stylescape's own easing, springs and timing, rendered deterministically. Generated video is only for photographic plates where the camera or the world moves, never just the sign; screens in video are chroma green and keyed with your own motion. Route timing to `motion-design` and films to `product-film`.

**Work in rounds:** batch the generations, review the batch as a contact sheet, re-run only the failures, and log every prompt in `prompts.md`. **Quote video in dollars and wait for a yes** before spending; stills cost cents, video is where the money goes.

Full method, the tool table by tier, model notes and failure modes: [references/production.md](references/production.md). **Edit before you regenerate:** when a frame is 80% right, ask for the specific fix.

## Step 6 — Review Every Frame

Nothing enters the set unreviewed. For each frame, list what you find, then give one verdict (**approve · edit** with the exact edit · **re-run** with what changes · **cut**):

- **Fidelity:** every line of copy read at 100% against the artwork; the mark compared against the locked file. One wrong glyph is a re-run.
- **Drift:** surface frames compared against their base plate.
- **Tells:** hands, invented UI, stray text, plastic sheen, impossible physics; plus `art-direction`'s imagery-slop list.
- **Believability:** would this brand really be on this surface, at this size, in this place?
- **Production:** could it actually be printed, stitched, wrapped or built as shown?

**Turn one-off feedback into set-wide rules.** Map each remark (from a walkthrough or a comment) to its tile number before acting, and when a comment carries a rule ("no falling leaves"), write it into `house-style.md` so it applies to every frame.

Then judge the **set**, not just the frames: lay the approved frames out in sequence and run the same set checklist again (direction set or case-study set). A set of good frames that's all one medium or one distance still fails.

## Step 7 — Present and File

- **Present as a sequence**, the way a studio case study reads: a short headline in the brand's voice, one or two sentences of idea, the parts named, the frames in order, a closing line. In a presentation app if the project has one; otherwise one self-contained HTML page.
- **Between rounds**, show the whole set on one review page with numbered tiles, and tag only what changed this round as Updated. Keep the page under the host's size cap (compressed thumbs and clips).
- **Label it honestly.** Concept visualisations, AI-generated, not production proofs. Campaign lines not yet approved by the copy owner are marked as proposals.
- **File it** under `.agents/assets/mockups/` (house style, shot list, artwork sources, base plates, approved frames, manifest with tool, model, prompt, cost, rights and alt text) and append a summary to `.agents/design.md` → Application Notes. Layout: [references/production.md](references/production.md) → Filing.

## Rules That Don't Bend

- **The model places brand type; it never sets it.** Type is set in code in the real faces and supplied as finished artwork; the model may put that artwork onto a surface, as supplied. Every line is checked letter for letter.
- **The mark is placed from the locked files**, never drawn, traced or "cleaned up" by a generator.
- **No invented UI.** Screens show real screenshots or pages rendered from code.
- **No fabricated proof.** No generated customers presented as real testimonials, no generated likeness of a real person, no fake metrics on a mockup.
- **No invented copy passed off as approved.** New lines are proposals until the copy owner signs off.
- **Never prompt in the style of a living artist or photographer.** Describe the qualities.
- **Rights recorded, AI-generated frames labelled**, originals kept with their Content Credentials.

## Non-Negotiables

- [ ] Front door passed for the context: the direction's system and logo concept (inside creative direction) or the approved direction and locked files (after the pick); positioning read (or routed)
- [ ] Route identified; the where-would-you-love-to-see-it question asked, with big-and-small suggestions from the positioning
- [ ] Shot list written in sequence, with lane, rung, medium, camera and motion per frame, and checked against the set checklist before generating
- [ ] House style written once and used on every generation
- [ ] All brand artwork built in code at the surface's aspect ratio and approved flat before placement
- [ ] Surface frames generated base-plate-first and compared against the base plate
- [ ] Motion storyboarded and approved before it's built; video cost quoted in dollars and approved before spending
- [ ] Every frame reviewed with findings listed and one verdict; every glyph checked at 100%
- [ ] Finished set re-checked as a set: media mix, scale ladder, believability, campaign lines
- [ ] Presented as a sequence, labelled as concept and AI-generated; unapproved copy marked as proposed
- [ ] Filed with manifest; summary appended to `.agents/design.md`

## Related Skills

- `design-principles` — the beliefs every frame is judged against
- `brand` — the context, positioning and Toolkit this skill reads
- `brand-strategy` — the emotional target and muses the scene ideas come from
- `creative-direction` — calls this skill once per direction; its mockup kit sets the shared core scenes every direction runs
- `logo-design` — the logo concept per direction, then the locked files after the pick; placed in every frame
- `art-direction` — the photographic grade and imagery-slop list; route there when the set needs imagery the library doesn't have
- `collateral-design` — the flat pieces (posters, ads, decks) at production quality, when a mockup becomes a real deliverable
- `motion-design` / `product-film` — the motion frames: timing and character, and films built in code
- `web-design` — the real pages shown on screens in the set
