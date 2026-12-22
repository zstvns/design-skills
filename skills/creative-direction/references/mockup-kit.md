# The Mockup Kit — A Shared Core, Then Each Direction's Own World

A founder can't compare three directions on three different sets of mockups. If concept A is shown on a billboard and a phone, and concept B on packaging and a tote, the founder is comparing *scenes*, not directions — and whichever designer picked the flattering scene wins. The fix is a **fixed kit**: the same scenes, the same angles, the same words, decided once per engagement before any direction is built. Each direction's assets get applied to it. Only the direction changes.

That makes the core a controlled experiment. The founder sees exactly what each direction is going after, because everything else is held still.

A controlled experiment alone undersells a direction, though. Every direction is presented as a complete identity concept, and a concept that only ever appears on the same laptop, card and billboard as its rivals never shows the world it would build. So each direction's Mockups view has two parts:

1. **The shared core** — this kit. Identical scenes, angles and words across every direction. It is the fair compare.
2. **The direction's own set** — 5–8 scenes, built with `mockup-design` in direction mode, chosen because *this* direction would live there: the typographic frame, the macro detail, the wildcard, the motion piece, the place only this concept would go. It is the proof of range.

The core always comes first, and the own set never replaces a core scene. A direction that looks weak on the core billboard can't hide behind a flattering scene of its own.

> **Board vs. kit.** The stylescape board is where each direction gets its *own* architecture (see [stylescapes.md](stylescapes.md) → Break the template). The core kit is the opposite: the scene is the constant, so the direction is the only variable. Vary the board and the own set; hold the core.

## The Kit

**Core scenes — every engagement, every direction (7):**

| # | Scene | What it proves |
|---|---|---|
| D1 | **Laptop — homepage hero.** Desktop browser in a laptop, three-quarter angle, hero and the first fold below it. | The system at its primary touchpoint: type scale, color roles, imagery, CTA. |
| D2 | **Phone — app screen or mobile homepage**, plus the **app icon on a home screen** if the brand has (or will have) an app. Held in hand or on a surface. | Whether the system survives a narrow screen and an icon-sized mark area. |
| D3 | **Social — one feed post and the OG/link card.** Use the platform where the audience actually lives (LinkedIn for B2B, Instagram for consumer); show the link card as it unfurls in a feed or message. | The system at thumbnail scale, competing in a feed. |
| D4 | **Email — newsletter or announcement**, header and first content block, in an inbox or phone frame. | The system inside someone else's chrome, with limited type and layout control. |
| P1 | **Business card and stationery** — card front and back, with a letterhead or envelope, on a desk surface. | The system in print, small, at arm's length; how the motif behaves without a screen. |
| P2 | **Out-of-home — billboard or poster in place** (street, roadside, transit). | The system at maximum scale and minimum read time: one line, one image, one mark. |
| P3 | **Merch — a tee** (or hoodie / tote where that fits the audience better), worn or flat-laid. | The system as something people would choose to wear: one or two colors, the motif or a line alone. |

**Business-type module — add 1–2, chosen by how the business makes money:**

| Business type | Add | Why |
|---|---|---|
| **Software / SaaS** | **Product UI tile** (a key screen or dashboard close-up, rendered in the direction) · **Conference booth or event backdrop** · **Swag set** (sticker sheet, laptop sticker, notebook) | Software has no physical product; events, swag, and the product UI are where it lives off the homepage. |
| **Physical product / CPG / DTC** | **Primary packaging** (box, bottle, bag, label — front and three-quarter) · **Shelf or unboxing** (retail shelf next to neutral competitors, or a shipping mailer opened) · **Product detail page** (digital) | The pack is the brand's most-seen surface; it has to win on a shelf and in a thumbnail. |
| **Services / local / hospitality** | **Storefront or office signage** · **Vehicle, uniform, or wayfinding** · **Proposal or pitch-deck cover** (or a **menu** for hospitality) | The brand is met in a place and in a sales document, not a product. |

A hybrid business picks the module for its **primary revenue surface** and may borrow one scene from another. Cap the core at **9 scenes**. Each direction's own set adds 5–8 more, so a bigger core doesn't add evidence: it adds work and crowds out the scenes that show a direction's range.

**Lock the core before any direction starts.** Write it into `.agents/design.md` (Presentation → Mockup kit) with each scene's number, camera note, and the copy-deck slots it uses. Every designer works to the same list. No direction drops a core scene because it looks weak there. A direction that looks weak on the billboard has told the founder something true.

**Then each direction gets its own set.** Run `mockup-design` once per direction: ask where this direction would live, write its shot list as a sequence, and build it with that skill's method. Give every direction the same *number* of own scenes, so none looks richer by volume. Own scenes may use lines the copy deck doesn't have, marked as proposals; they never rewrite a deck line.

## Rules for Applying a Direction to the Core

- **Same scene file.** Every direction sits on the identical base plate: same camera, angle, crop, lens, lighting, and background. Never regenerate the scene per direction. Image models drift on angle and light between runs, and drift reads as a difference between directions.
- **Same words, from the copy deck.** Every line on every mockup comes from the shared copy deck ([presenting-directions.md](presenting-directions.md) → The Shared Copy Deck), slot by slot: the billboard line is the same line in all three, the business card carries the same name and title. Different copy makes the founder judge the writing instead of the design.
- **Same slots, same order.** Every direction's mockup board has the same scenes in the same positions, so a slider or side-by-side compare lines up tile for tile.
- **Only the direction's assets change:** color roles, typefaces, the motif and texture, the imagery and its treatment, icons, the signature treatment, and material choices that are genuinely part of the direction (tee color, paper stock, a foil or a deboss the direction calls for). Scene geometry is never one of them.
- **Each direction carries its own mark, at the same finish.** In Revolution work with a new logo, each direction places its own logo concept from `logo-design`, in the same position and at the same level of finish as the others. Never let one direction carry a finished mark while another carries a sketch or a placeholder: the founder will pick the mark, not the direction. With no new logo in scope (or in Evolution), every direction places the kept logo. If concepts aren't ready, hold the mockups rather than fill the gap with a stand-in.
- **Apply to the surface, don't float on it.** Artwork follows the surface's perspective, curvature, folds, and lighting: displacement on fabric, specular highlights on gloss, ink sitting *in* uncoated stock. A flat graphic pasted over a photo reads as a comp, and it makes the direction look cheaper than it is.
- **Real production limits.** Print what could be printed: one to three spot colors on a screen-printed tee, a deboss only where the stock takes it, signage legible at its real viewing distance. A mockup that's physically impossible proves nothing about the direction.
- **Core physical scenes can be flat and live.** A flat vector shape of the object (billboard, tee, cap, tote, business card) with the direction's artwork set in HTML on top recolors from the direction's tokens, never drifts between directions, and costs nothing to regenerate. That's often the right call for the core, where fairness matters more than realism. Save photoreal placement for the direction's own set.
- **Digital scenes run live code where the shell allows it.** D1, D2, D4, and the product UI tile are best as real HTML set in a device frame (the direction's tokens and faces, actually rendering), not screenshots, so they stay crisp at any zoom and track changes to the direction.
- **The generator places type; it never sets it.** Generators asked to write lettering garble it and substitute faces. Set every line in the direction's actual faces as flat artwork, built to the surface's aspect ratio. Composite it onto the base plate yourself, or let an image model place it as supplied, then check every line and the mark against the artwork at 100% zoom. Anything re-lettered, restyled or invented is redone (method: `mockup-design` → production.md).

## Sourcing the Base Scenes

Build each scene in two layers: a **base plate** (the photo or render of the empty surface, shared by all directions) and an **artwork layer** (each direction's assets, composited onto it).

- **Get the base plates from `art-direction`.** Brief it with the scene list and camera notes; it produces the plates by the Toolkit's tier, the same way it produces any imagery ([../../art-direction/references/generation.md](../../art-direction/references/generation.md)): generated directly with a connected tool, prompt packs for a generator the operator runs, or licensed stock and mockup files. If your installed `art-direction` has node-based or canvas generator references for scenes, use them. Don't assume they exist.
- **Brief the plates neutral.** Empty, blank, or white surfaces, no lettering, no logos, neutral daylight, no brand color in the set. A scene lit warm or staged in one direction's palette biases the compare before any artwork goes on.
- **Generate once, composite per direction.** If you use an image model to apply artwork (an edit or inpaint pass), feed it the *same* base plate every time, then check the result against the plate: angle, crop, light. Anything that moved gets redone.
- **After the pick, the core's job is done.** Once a direction is chosen and the logo is locked, the case-study set (varied scenes, scales and media, chosen to show the one direction at its best) is `mockup-design` again. Carry over the chosen direction's own scenes that earned their place; re-place the locked mark on them. Don't stretch the comparison core into it.
- **Record the rights.** File the plates in the imagery library under `.agents/assets/imagery/mockup-scenes/`, with a line in `manifest.md` (source or tool, prompt or license, date). Licensed mockup templates carry usage terms. Note them.
- **Reuse across engagements.** A good plate set (laptop, phone, card, billboard, tee) is reusable from client to client. Only the business-type module usually needs new plates.

## How It Maps to the Presentation App

In a presentation app (see [presenting-directions.md](presenting-directions.md)), the Mockups view opens on the core: one fixed board per direction, the same tile grid and order in each, digital and physical scenes both on it. Because the slots line up, the slider and side-by-side compares work there: drag across and the same billboard switches direction. Below the core, each direction's own set runs as a sequence, with its motion pieces playing. The compare tools stop at the own set, because those scenes aren't meant to line up. Delivered as a single HTML file instead, each concept gets a core grid (the same in each) followed by its own set.

## Per-Direction Mockup Checklist

Run this on every direction before it's presented. Check the rendered mockups, not the plan:

- [ ] Every scene in the locked core is present, in core order. None dropped.
- [ ] Each scene sits on the shared base plate: angle, crop, and light match the other directions.
- [ ] Every line of copy on the core comes from the copy deck, in its assigned slot. No lorem, no direction-specific rewrites.
- [ ] The direction's own logo concept (or the kept logo) is placed in the same position as the other directions, at the same finish. No stand-ins.
- [ ] Color roles hold: the action color appears only where the system reserves it, even on merch and signage.
- [ ] The direction's own faces render (no fallback fonts in the live digital scenes).
- [ ] Imagery is from the approved or board-pass library, run through the direction's treatment.
- [ ] Every material on the mockups stays inside the direction's material boundary. A left-out material is a miss even when the frame looks polished.
- [ ] The motif or signature treatment appears in at least the physical scenes, and works there without the logo.
- [ ] Artwork follows each surface (perspective, folds, light). Nothing floats.
- [ ] Every physical piece could actually be produced as shown.
- [ ] Cover-the-logo on the billboard and the phone: still recognizably this direction (see `design-principles` → Distinctiveness Must Survive Application).
- [ ] Squint at the core next to the other directions: the scenes are identical and the directions are not.
- [ ] The own set has the same number of scenes as the other directions' sets, follows the core, and passes `mockup-design`'s direction-set checklist (a typographic frame, a composite or repetition field, a macro, a human frame or digital close-up, motion).
