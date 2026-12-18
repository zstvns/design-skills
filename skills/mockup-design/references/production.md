# Production — From Shot List to Finished Frames

How each frame gets made, with whatever generator the operator has. Tool-agnostic: the method is the same in Flora, Figma Weave, Higgsfield, Krea, ChatGPT, Gemini or ComfyUI. Sources: Jack Watson's Figma Weave workflow ("The New Way to Make Insane Mockups in 2027", 2026-12-13) and a client mockup set taken through seven review rounds to 111 pieces (65 photos, 32 flats, 14 motion; 2026-12).

## The House Style — Written Once

One block of text, written once per brand and put at the start of every generation prompt. It's why a hundred frames look like one shoot. Save it to `.agents/assets/mockups/house-style.md`.

Three parts:

1. **The fidelity clause** (fixed, every brand):
   > The supplied image is finished brand artwork. Wherever it appears, reproduce it exactly: same letterforms, words, colors, proportions and marks, with the type upright roman. Do not redraw, re-letter, translate, recolor, crop or add to it, and add no other text or logos. It takes the perspective, light and material of the surface it sits on, and every edge of it is visible in frame.
2. **The brand's world**, from `.agents/design.md` (Art Direction) and `.agents/brand.md`: the color anchors in hex, the photographic grade, the kind of places and people, what the category default looks like so you can avoid it. Example (a brand for local businesses): "Candid, documentary, real small-town streets: honest local business, not a staged ad and not tech-startup gloss."
3. **The camera and light**, as a look: "Natural light, real materials, true perspective and shadows, full-frame camera, natural depth of field. No HDR, no lens flare, no CGI sheen." Some brands want a harder case-study look; decide it once here, not per frame. One that held across 65 photos: "35mm film, warm true color, fine grain; daylight outside, direct flash for interiors, tabletop and night; real worn materials; fictional locals; no other legible text; no HDR or CGI sheen."

Then each frame adds one paragraph: **THE SCENE** (place, surface, what's on it, whose it is), **SHOT** (lens, angle, distance), **LIGHT**, **MOMENT** (one human or ambient detail that makes it a photograph). Keep the scene paragraph concrete enough that a photographer could shoot it.

So every prompt has three blocks in the same order: **the artwork lock, the scene, the house style.** Two things the scene must always say:

- **The real size, and what it's next to.** Without it, models scale the branded object to show it off: a bumper sticker as wide as the tailgate, enamel pins the size of badges. "A standard 11 × 3 in bumper sticker, small relative to the tailgate"; "about 2.5–3 cm across."
- **The exact words that may appear**, and "no other legible text or logos" for everything else in the scene.

## Six Lanes

Each frame in the shot list gets one lane. The lane decides how it's made.

### 1. Flat — built in code, no generator

Logo on a field, typographic frames, color cards, icon grid, pattern, campaign posters as flat artwork, the multiples frame, hybrid frames (brand graphic over a photo), and **composite frames** (two to four approved frames laid into one, with the brand's gutter and radius). Build in HTML/CSS/SVG from the real tokens, faces and locked logo files; export at the target size with a headless browser. These are a third to a half of a good set, cost nothing to generate, and are never wrong about the type.

**Repetition fields** are built here too: generate or shoot one object once (overhead, on a transparent or brand-color ground, artwork placed and checked), then tile it in code across the brand-color field with small rotations and one or two broken from the grid. Generating twenty boxes in one image multiplies the chance of a wrong glyph by twenty.

### 2. Surface — finished artwork placed on a real surface

Billboards, posters, vans, signs, screens, packaging faces, cards. The workflow that makes this reliable:

1. **Generate the base plate first, empty.** The scene with the surface blank: "the advertising face is completely blank matte white paper with no text, logos or graphics; its edges crisp and fully in frame." Check it: is the surface believable, fully in frame, at a usable angle? Note its exact aspect ratio.
2. **Build the artwork to that aspect ratio**, flat, in code (lane 1), from the copy deck. This is the step that replaces Figma. When the artwork's proportions don't match the surface, the model stretches the headline or crushes the last line to fit.
3. **Place it.** Base plate + artwork + house style + one line saying where and how ("printed vinyl following the panel seams", "backlit behind glass", "white cut vinyl on clear glass").
   For wide pieces (banners, fascias, billboards) add "at its true wide proportion, fitting inside the frame, complete", or the model crops or truncates them.
4. **Compare against the base plate.** Slider or side-by-side: anything other than the surface that moved (people, cars, light, the building) gets redone.
5. **Check every glyph.** At 100% zoom, read every line of copy and compare the mark against the source file. Re-lettered, italicised, re-spaced, misspelled or redrawn means redo. This is the only acceptable way for brand type to appear in a generated image.

Screens follow the same lane: the artwork is a real screenshot or a page rendered from code, never a UI the model invents.

### 3. Object — the mark or a character becomes a thing

A mascot as a ceramic money box, the mark as an enamel pin, an embroidered cap, a 6-metre inflatable. Attach the flat art, the house style and the shot line; **attach the flat art again** on later passes so the model checks the character against it. Check likeness: silhouette, proportions, the features that make it this character. Models differ here (see Model Notes).

### 4. Shoot — one hero becomes a set

When a frame works, expand it into a shoot instead of inventing new scenes one by one:

1. Write a brief the way you'd brief a photographer: who the brand is (two sentences from `brand.md`), the hero object, the mix you want ("two wide shots, three close details, three in use: at home, on a shop counter"), and the bans.
2. Hand it to an LLM with the role "a photographer planning a branding studio's case-study shoot; write each shot as one concrete sentence a photographer could shoot from, one per line, nothing else."
3. Each line × house style × assets → one generation. Batch it.
4. Curate hard. A batch of 16 to 100 is a contact sheet, not a delivery.

**Bans to write into every brief:** no phones, screens, cards or products other than the ones supplied; no words or numbers anywhere except the supplied artwork; if a hand appears, say whose it is (age, job, a ring or a watch, the detail their work leaves on a hand) and keep the nails bare unless the job says otherwise.

### 5. 3D

The mark or a product as an object you could pick up: a glass or metal version of the mark, a rendered keg, a character in the round, a render-led scene. Two paths: an image model given the flat mark plus a material and lighting brief (check the silhouette against the locked file the way the object lane checks likeness), or a real 3D build in code (three.js) or a 3D tool when the piece has to turn or animate. A 3D mark is a rendering of the locked mark, never a redesign of it.

### 6. Motion

Motion runs through the set, so most lanes have a motion variant: the flat frames animate in code (the mark building, type setting itself, the pattern drifting, a repetition field shuffling), screens play real recordings, and photographic frames can become subtle loops. Route timing and character to `motion-design`, and code-built films to `product-film`.

**Storyboard before you render.** Motion that is built and then shown gets rejected; motion that is storyboarded frame by frame, approved, and only then built gets approved. Treat the storyboard as its own step with its own review, not a sketch on the way to the render.

**Build brand motion in code, from the stylescape's own pieces.** Take the easing curves, spring constants and scramble timing from the approved stylescape's code, and name the component each principle came from. Render deterministically: every frame a pure function of time, captured frame by frame (1920×1080 at 30 fps), so the loop is exact and the render costs nothing. The logo resolving, type animating and UI moving are always built this way.

Motion craft:

- **Scrambles step forward through the alphabet** to the next letter, like an odometer, never through random glyphs. Hex values count 0–9, then A–F.
- **Carousels and slides get motion blur** while they travel.

**Generated video is for photographic plates only**, where the camera or the world has to move (image-to-video from an approved still):

- **Move the camera or the world, not the sign.** A billboard that wobbles while the road stands still reads as fake. Describe a motivated move: "the driver turns his head to read it; the camera pans to keep the billboard centered while the road streams past with parallax."
- **Never let the model animate a screen.** Generate the plate with a uniform chroma-green screen, run the video with "locked static camera, the screen stays uniform chroma green", then key your own code-built screen recording in with a perspective warp (ffmpeg `perspective=…:sense=destination`, then `chromakey=0x00B140:0.13:0.06,despill`). People who walk in front of the screen stay in front for free.
- **Quote video in dollars and wait for a yes** before spending. Stills are cents; video is where the money goes (see Model Notes).

## No Figma Required

The only thing a design tool did in the source workflow was make flat artwork. Here, Claude builds it:

- **Input:** the stylescape and system in `.agents/design.md`, the locked logo files in `.agents/assets/logo/`, the copy deck, and a sketch (any fidelity) or a sentence.
- **Build:** HTML at the base plate's exact pixel size, the brand's tokens and licensed faces, the locked logo file placed (never redrawn), real copy.
- **Show it flat first.** The designer or founder approves the artwork before it's placed. Fixing a line flat costs nothing; fixing it after placement costs a generation, and a copy fix becomes a re-render, not a re-generation.
- **Finish the artwork like a designer would:**
  - Break lines by meaning, balance them, and leave no widows: "…rings / first." becomes "Now his phone / rings first."
  - Hang quote marks.
  - Use one spelling convention, the brand's, everywhere.
  - Gradients are meshes, not one radial glow centered under the icon. Put the same strong tint in opposite corners (top-left and bottom-right), softer tints in the other two, and a faint center. Use tints and opacities of one accent per piece.
- **Export** with a headless browser (Playwright, agent-browser) to PNG. Keep the HTML in `.agents/assets/mockups/artwork/` so the next round edits it rather than starts over.

## Rounds — Batch, Review, Show the Deltas

A set this size is made in rounds, not frame by frame:

1. **Batch** the round's generations: one image-to-image run per shot, artwork lock + scene + house style.
2. **Review the batch as a contact sheet**, then re-run only the failures. Don't re-roll a frame that passed to chase a slightly better one.
3. **Show everything on one review page**, grouped into chapters with numbered tiles. Tag only what changed this round as **Updated**, and clear the tags every round, so the reviewer sees just the deltas.
4. **Log every prompt and decision** per round in `.agents/assets/mockups/prompts.md`. The rules pile up fast, and the log is what keeps round seven consistent with round one.

**Taking feedback:**

- For a recorded walkthrough, transcribe it and map every remark to a tile number before acting on any of it.
- For comments left on the page, read the screenshot that comes with them, not just the element label; the label alone is ambiguous. A comment with no text is usually a stray selection.
- **Turn a one-off comment into a set-wide rule.** "No falling leaves" on one tile means no symbolic effects anywhere. Write the rule into `house-style.md` or the log so it applies to every frame, not just the one that drew the comment.

**Keep the review page light.** Hosted artifacts and shared pages have size caps (8 MB on some hosts). WebP at about 60 quality with 700 px thumbnails, and 720 px H.264 clips at CRF 26–30, held 111 pieces under that.

## Tools, by What the Operator Has

Read the Toolkit in `.agents/brand.md`. Take the first path that's available; never sign the operator up for a tool to fill a row.

| Tier | Path | How |
|---|---|---|
| **Connected node canvas** — Flora, Figma Weave, Krea, ComfyUI | Run the lanes directly: base plate node → artwork node → placement node → compare. Batch shoots from a shot-list node. | Everything above, in-session. |
| **Connected generator** — Higgsfield or another MCP | Generate and edit directly, one frame at a time. | Same steps; do the compare and glyph check yourself on the downloaded files. |
| **Generator the operator runs** — ChatGPT (GPT Image), Gemini (Nano Banana) | Write a primer for a ChatGPT Project or Gemini Gem that carries the house style and the fidelity clause. Each request becomes: attach base plate + artwork, paste one scene line. | The operator saves results to `.agents/assets/mockups/inbox/`; you review and file. |
| **Claude only** | Composite artwork onto licensed or free stock scenes in code (perspective transform, multiply for print, screen for backlit). | Say plainly that the result is a composite, lower fidelity than a generator. Flat lane runs at full quality. |

## Model Notes (December 2026 — check again before relying on them)

Observations, not rules; models change monthly.

- **Nano Banana 3:** the strongest realism and placement fidelity seen so far; holds small body copy; handles three artworks in one scene; adds creases, peel, reflections a multiply layer can't. Hands still look generated.
- **Nano Banana 2:** holds a character's drawn likeness more faithfully than NB3 when turning a mascot into an object. Worth running both on object frames.
- **GPT Image 2.6:** placed one client set's artwork on 14 scenes reliably at about $0.09–0.17 each; two re-rolls (a silhouette cut flat, screen type set in italic), both caught by the glyph check.
- **Bake-off for placement (Flora):** Nano Banana 3, Nano Banana 2.1 and GPT Image 2.6 all held artwork fidelity; Nano Banana 3 at 2K won on price and speed at about $0.08 a still.
- **Video:** Kling 3.0 Pro, 5 s, about $0.75; Kling v4, 5 s at 1080p, about $1.30. Use v4 for camera moves; 3.0 Pro is enough for locked-off shots.
- **Cost reference:** a round of 15–30 stills cost $1–2.50 in Flora; 100+ Weave runs ≈ 1,500 credits ≈ $24 (Jack Watson). Video costs ten to fifteen times a still, so it's what to quote.

## Failure Modes to Look For

| Failure | Cause | Fix |
|---|---|---|
| Headline stretched or last line crushed | Artwork aspect ratio ≠ surface | Rebuild artwork to the base plate's ratio |
| Type re-lettered, italicised or re-spaced | The model set type instead of placing it | Re-run with the fidelity clause; name the failure ("every line upright roman, letter for letter") |
| Scene shifted between base plate and placement | Model regenerated the scene | Compare and redo; re-attach the base plate |
| Hands look generated | Model default | Crop them out, or specify whose hand and what their work leaves on it |
| Invented UI on a phone or screen | No screenshot supplied | Supply a real screenshot, or ban screens |
| Mascot drifts from the drawing | Model reinterprets | Re-attach the flat art; try the other model |
| Surface nobody would brand | Scene picked for looks | Believability test (scene-ideation.md) |
| Object at the wrong scale (sticker as wide as the tailgate, pins like badges) | No size in the prompt | State real size and what it's next to |
| Wide banner cropped or truncated | Model fits it to the frame | "At its true wide proportion, fitting inside, complete" |
| Invented text on background signs | Model fills the world with words | "No other legible text or logos", and name the exact words that should appear |
| Gold leaf or etched lettering garbled | Fine material detail breaks the letterforms | Use a simpler material (frosted etch, vinyl), or render the lettering in the artwork |
| Symbolic effect (falling leaves, sparkles) | Prompt reached for a metaphor | Ban it; frame closer with nothing in the air |
| Video moves the sign, not the world | No camera or world motion described | Describe a motivated camera move with parallax |
| Screen content garbles in video | Model animated the screen | Chroma-green screen, locked camera, key your own motion in |
| Real car badges or brand names in the background | Model ignores "not legible" | Accept it when it helps realism; a real car reads as a real car |

## Filing

```
.agents/assets/mockups/
├── house-style.md        # the shared prompt block, dated, plus set-wide rules from review
├── prompts.md            # every prompt and decision, per round
├── shot-list.md          # the ordered set: lane, rung, medium, camera, motion?, scene, status
├── artwork/              # HTML sources + exported PNGs, one per surface
├── plates/               # empty base plates
├── approved/             # finished frames, numbered in sequence order
├── inbox/                # operator-run results awaiting review
└── manifest.md           # per frame: file, tool, model, prompt, cost, rights, AI-generated, alt text, date
```

Inside creative direction, give each direction its own folder (`.agents/assets/mockups/<direction>/`, same layout, one shared `plates/` for the core scenes). After the pick, the case-study set lives at the top level and copies over the chosen direction's frames that earned their place.

Record every generated frame as AI-generated in the manifest and keep the originals with their Content Credentials. Append the set's summary (house style, shot list link, tools used) to `.agents/design.md` → Application Notes.
