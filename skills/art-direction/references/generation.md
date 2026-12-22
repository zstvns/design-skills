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

NEVER: no text, letters, numbers, logos, or watermarks. [Class never lists.] [Materials the direction's boundary left out.]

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

Newer models (Nano Banana 3 and its peers) can target one part of an image directly. Where the tool offers it:

- **Select first, then edit.** Mark the object (a tap, a doodle or a mask), then name the change. A mask keeps every pixel outside it untouched, which is more reliable than "keep everything else identical" in words. Never select, mask or edit the logo or brand type.
- **Recolour with exact hex codes from the approved palette tokens** ("recolour the jacket #2F4A3A"), never with colour names. Only a palette token hex, never a new hue. Never recolour the logo, and never recolour anything to or from the protected action color unless the spec allows it there. A model won't hit a hex exactly, so afterwards sample the recoloured area and check it against the token: **ΔE (CIEDE2000) ≤ 2**. If it's off, grade it in the treatment step or redo it.
- **Split the image into layers and swap one.** Layer splitting returns the background (with the hidden area filled in), the objects and any text as separate layers. Replace or move one layer instead of regenerating the frame, and throw away any text layer: type is set in layout.
- **Transparent cut-outs for spot illustrations and product shots.** Ask for a transparent background rather than cutting out by hand. Then check the edge at 200% over both a light and a dark ground for halos or leftover background.
- **Edits start from an existing image, so the repaint loop's upload rules apply.** Attach the source through the tool's own private asset storage, never a public folder or public URL. If it shows unreleased client work, unreleased product UI or the logo, don't send it to an outside model unless the client has agreed to that service.
- **Naming a font doesn't lift the no-text, no-logo rule.** A model that "restyles text in [font]" is still drawing letters. It isn't the brand's licensed type, and house-banned faces stay banned. Headlines, labels and the mark are set in layout from the real files.
- **Keep the credentials and say what it is.** Nano Banana 3 images carry an invisible SynthID watermark and C2PA Content Credentials. File the original download, credentials intact, in the library, and note in the manifest that it's AI-generated and with which tool. Tell the client plainly which images are AI-made. Image optimisers and many CDNs strip C2PA metadata, so the shipped web file usually loses it. That's why the library copy keeps it.

## Layered Plates for Depth

For a scroll story or layered hero (moved with `motion-design` → [ui-motion-techniques.md §7 Parallax](../../motion-design/references/ui-motion-techniques.md), and laid out in `web-design`), an image is delivered as a stack: an opaque background plate plus transparent cut-out layers in front of it. A stack only reads as depth if every layer belongs to the same photograph.

**Only when the approved direction calls for depth.** A layered scroll story or parallax hero is a look. It has to trace to the concept and the approved direction in .agents/design.md. If it doesn't, propose it to Balerion, then Zach, before generating any plate. Every plate follows its class spec: palette hex anchors, the never list, and the action color kept out of imagery unless the spec says where it may appear.

1. **Plan the whole frame before generating anything:** where the focal point sits, where the copy goes (a calm area tall enough for the headline *and* the last line of body text on a short 16:9 laptop screen), and which edges hold the mid and near layers.
2. **Generate the background first, and make its prompt reserve that space.** Name where the focal point sits, where the empty copy area sits, and which corners or edges stay simple for the foreground layers. No text, as always.
3. **Check the background before you generate any foreground.** Is the focal point clear? Are the foreground zones empty? Does a horizon or treeline run through the copy area's bottom band? Generators drift. If the background fails, regenerate it now; a foreground can't fix it.
4. **Generate each foreground layer on a transparent background, with the background attached as the reference.** Match its camera height and angle, its real-world scale (no oversized props beside furniture) and its ground contact (feet on the floor, table legs on the deck). Bleed each layer off one or two outer edges so no cut edge floats mid-frame.
5. **Run the one-photograph test.** Composite the stack and ask: could this be one real photograph, taken with one camera? A layer whose perspective, scale or contact breaks that gets rescaled, moved or regenerated.
6. **Check the stack against the raw background.** A composite can look convincing while a foreground layer hides the background's best feature: a face, a peak, the product. Compare side by side, and move any layer that covers the focal point.
7. **Approve and file the stack as one asset:** every plate in the library with its layer role (background, mid, near) in the manifest. Then review the composite in place against the spec and the imagery-slop list (SKILL.md Step 7), including generic layered-parallax looks, and disclose to the client that the plates are AI-made.
8. **Hand off with the motion requirements.** Give the web team a static composite for reduced motion (no parallax, scenes change with a cut or opacity step) and keep the stack to three planes, within the ≤ 6 heavy images live budget in motion-design.

*Adapted from Google's [demolab `nano-banana-parallax` skill](https://github.com/google-gemini/demolab/tree/main/skills/nano-banana-parallax) (Apache-2.0).*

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

- **Stock, chosen against the spec.** Turn the spec into search terms (the light, the subject, the crop) and search Unsplash, Pexels, and public-domain collections. Pick against the spec and the never list, including the materials the direction's boundary left out, not against "nice." Record the license.
- **Treat everything.** The grade is what makes free stock read as this brand's.
- **Draw what code draws well** — texture, pattern, geometric illustration, diagrams, product abstractions in SVG.
- **Be honest about the gap.** No generated photography at this tier. If the spec calls for images stock can't supply, write the prompt pack anyway and say which tier would produce them.
