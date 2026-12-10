# Producing Imagery — by Tier

Read `.agents/brand.md` → Toolkit first. The spec, the anchors, and the review are the same at every tier; only who presses "generate" changes.

## Tier 1 — the Operator Runs the Generator

Most operators have ChatGPT or Gemini. The trap is a fresh 200-word prompt per image: every one drifts a little, and by the tenth the set has wandered. The fix is to **set the style up once** and keep each request short.

### Set up the workspace once

- **ChatGPT:** create a **Project** for the brand and paste the primer below into the Project's instructions.
- **Gemini:** create a **Gem** for the brand and paste the primer as its instructions.
- **Either:** attach **2–3 anchors from the relevant class to every request.** Attached references are what actually carry the look; the primer carries the rules.
- **Say what to take from a reference.** Attached images carry their subject, equipment, and era along with their light — archival anchors will happily give you a 1960s room when you asked for today. Name the qualities to borrow ("only the light, contrast, and grain — not the equipment or era") in the primer and in any request that drifts.
- Save the primer and every prompt pack to `.agents/assets/imagery/prompts.md` so the setup can be rebuilt, shared, or moved to another tool.

### The primer

Write it from the spec — condensed, concrete, no adjectives the spec didn't earn:

```
You generate images for [Brand]. Every image must match this art direction.

FEELING: [the emotional target, one line]

PHOTOGRAPHY: [subjects + casting] · [light: source, direction, hardness] ·
[lens: focal feel, depth of field, angle] · [composition: subject placement,
negative space for type] · [palette: #hex, #hex, #hex dominate] ·
[grade: highlights / shadows / temperature] · [grain]

ILLUSTRATION: [technique] · [line weight + terminals] · [shape language] ·
[palette: exactly these hexes, max N per image] · [perspective] · [detail level]

TEXTURE: [materials, scale, contrast range]

NEVER: no text, letters, numbers, logos, or watermarks. [Class never lists.]

Attached images are the style to match — match their light, palette, grain, and
technique, not their subject.
When I ask for an edit, change only what I name and keep everything else identical.
Default aspect ratio: [e.g. 16:9 for photography, 1:1 for illustration].
```

### Each request

One line, plus the attached anchors:

```
[class] · [subject / scene] · [where it's used + aspect ratio] · [anything unusual]
e.g. Photography · hands sanding a walnut tabletop, late light · web hero 16:9, keep the left third empty for the headline
```

Give each request an id (`photo-hero-01`) and ask the operator to save results with it into `.agents/assets/imagery/inbox/`. Then review (SKILL.md Step 7) and send back either approvals or the next edit.

## Prompt Anatomy — for Standalone Prompts

When there's no primer (a one-off, a tool without projects), write the full prompt in this order — the order models weigh it:

- **Photography:** subject and action → setting → light → lens and camera → composition (and where the negative space goes) → palette hexes → grade and grain → aspect ratio → exclusions.
- **Illustration:** subject → technique → line → shape language → exact palette hexes and color count → perspective → detail level → background → exclusions.
- **Texture:** material → scale → lighting (flat and even, so it tiles) → tonal range → exclusions. Generators don't produce seamless tiles reliably; make it tile in code (crop, mirror, or blend the seams), and prefer a CSS/SVG texture whenever the style allows.
- **Icons:** **don't generate UI icons** — use the chosen library or a custom set on one grid. Generate only larger storytelling or spot icons — as SVG directly with Arrow (Quiver API, or inside Flora or Paper) where you can, otherwise as raster and then vectorized (see `logo-design` → generative-tooling.md → Raster to SVG) so they can be recolored and scaled.

Always end with **no text, no letters, no logos, no watermark.** Type and the mark are placed in layout, never generated.

## Edit Before You Regenerate

Current image models edit in place. When an image is mostly right:

- **Name what to keep, then the one thing to change:** *"Keep the composition, light, and subject identical. Only change: remove the mug on the left."*
- **One change per edit.** Stacked changes come back as a different image.
- **Three edits without convergence → re-prompt.** Something in the base prompt is fighting the spec; fix it there.
- **Promote winners to references.** When an image is approved, attach it alongside the anchors for the next requests in that set — consistency compounds.

## The Repaint Loop — a Reality Check for Visuals Built in Code

For a 3D scene, shader hero or other visual built in code (three.js, WebGL, a rendered film scene), the build can be coherent and still read as CG. Image models know what a live-action still of your scene would look like, so use them as an **art director for the code, not as a renderer**: they show the gap, you close it in the scene. Run it only when the approved direction calls for a photoreal or cinematic look. For graphic, illustrated, flat or shader-treated directions, skip it; looking "CG" can be the intent.

1. **Render 4–5 key frames of the current build at the final aspect ratio** (21:9 stays 21:9). Pick frames that differ: a wide, a hero close, a backlit or low-light moment, the end frame. Four near-duplicates teach you one thing four times. Leave the logo and brand type out of every key frame. Mask, crop, or pick frames without them. Never send the logo through a generative model, and never take a difference that touches it.
2. **Get them to the model.** Most services import only public HTTPS URLs, and many sandboxes can't upload directly. Use the tool's own private asset storage (Tier 2 note below). Never put client frames in a public folder or at a public URL. If a frame shows unreleased client work, unreleased product UI or the logo, don't send it to an outside model unless the client has agreed to that service; otherwise stop and ask.
3. **Run image-to-image on every frame with two different models**, one prompt per frame, in the form: *"Turn this render into a still in the direction approved in .agents/design.md [one line naming that look]. Keep the exact same composition, camera position, horizon and placement of every element. Replace the CG look with real materials, atmosphere and optics. No text. Aspect ratio 21:9."* Add a line on what the frame shows. Some models refuse some frames; move on to the next.
4. **Stack render | model A | model B, side by side, and list the differences.** Weight the ones **both** models make (a lit cloud underside, a cast shadow, cooler shadows, rust at the seams, depth haze); a change only one model makes is more likely that model's taste. Write each as a concrete fix to a material, light, shadow or atmosphere term. Compare each difference with the approved direction and imagery spec before listing it as a fix.
5. **Fix those in code, re-render the same frames, and compare again.** Two rounds is usually enough; stop when the remaining differences are off-direction or cosmetic.

**The model output never ships.** It is a mirror held up to the build, not an asset: don't composite it, don't trace it, don't file it in the approved library (an AI stand-in stays labeled as one if it is kept for reference at all), and don't present it as the work. What ships is the rendered build. If a difference would pull the build off the system (a hue outside the palette, a grade that fights the direction, an element the brief doesn't have), drop it; the approved direction, palette and protected action color win, as with every shader treatment in [style-specs.md](style-specs.md). If adopting a difference would change the direction's look (a new grade, material language or texture), it's a brand decision: Balerion, then Zach.

Method adapted from the AI-reference loop in [threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents) by Michael Heina (MIT); portions closely follow the source text. For film scenes, pair it with the checks in `product-film` → render-and-verify.md.

## Tier 2 — a Generator Connected to You

Same spec, same anchors, same review — you run it yourself.

- **Upload anchors into the tool first.** Model providers often can't fetch hotlink-protected hosts (Wikimedia, many CDNs) and fail the run with a download or parameter error. Bring the anchor into the tool's own storage (in Flora, `flora_create_asset` from the URL) and reference that copy.
- **Flora (MCP):** generate on a project canvas with the anchors attached as references. Flora also hosts Quiver's **Arrow** models, so flat and line-led illustration and spot icons can come out as real SVG, not raster. Once 10+ approved images exist in a class, train a style model on them if the workspace supports it — the strongest consistency lever available. Quote the cost before generating; the operator is paying for every run.
- **Other node canvases** (Krea, ComfyUI, Higgsfield Canvas, Magnific Spaces, Runway Workflows): same house graph, same review. Per-tool notes, free tiers, and what's unverified: [node-generators.md](node-generators.md).
- **Adobe (MCP):** the fix-up tools that make any tier's output usable — generative fill and expand, background removal, select-and-adjust, and vectorizing — plus layout and video handoff. What's shipped, what's announced, and what needs the desktop app: [adobe-mcps.md](adobe-mcps.md).
- **Higgsfield, or any connected video generator:** start from an **approved still** (image-to-video) rather than text-to-video, so the grade and composition carry. Take the motion character from `.agents/design.md` (see `motion-design`); keep loops short and seamless; no text.

## Tier 0 — Claude Only

- **Stock, chosen against the spec.** Turn the spec into search terms (the light, the subject, the crop) and search Unsplash, Pexels, and public-domain collections. Pick against the spec and the never list, not against "nice." Record the license.
- **Treat everything.** The grade is what makes free stock read as this brand's.
- **Draw what code draws well** — texture, pattern, geometric illustration, diagrams, product abstractions in SVG.
- **Be honest about the gap.** No generated photography at this tier. If the spec calls for images stock can't supply, write the prompt pack anyway and say which tier would produce them.
