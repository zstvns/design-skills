# Generating the Mark — Tooling

The single hardest-won lesson of this skill: **an agent hand-authoring SVG primitives cannot construct a logo.** Typed-out `<path>` coordinates come out as rough clip-art — uneven curve tension, wrong optical weight, marks that misread. No amount of "trust your eyes" fixes it, because the agent has neither. The mark has to come from a **generative tool**, and the resolved artwork from a **designer**. This reference is how to run that step well.

## The rule

- **Generate the icon/abstract marks; never hand-draw them.** Use a generative surface to produce the sketch options and the candidate vectors.
- **Set the wordmark in a licensed face and *outline* it — never generate the wordmark.** Generative tools garble letterforms (misspellings, broken glyphs). The logotype is chosen type, hand-tracked, then converted to paths (see *Outlining the wordmark* below).
- **An agent-rendered mark is a wireframe stand-in, not delivery art.** Label it as such; a designer refines curve tension, optical weight, and the lockup ratio before it ships.
- **Generated sketches are exploration for the designer, never the concept.** Inside creative direction, the logo concept a founder sees is the designer's drawing (SKILL.md → Where it runs). Hand them the sketches as raw material.

## Tool-agnostic by design

Do **not** hardcode a provider or an API key into the skill — most users won't have one, and the skill must still run. Check `.agents/brand.md` → **Toolkit** for what the operator has (and update it if you find something it doesn't list), then route to the best surface available, in rough order of fit for logo work:

- **QuiverAI** — text → **SVG** (best fit: real editable vectors, not raster). Worked example below.
- **Flora** (MCP) — hosts Quiver's **Arrow** models (text → SVG and image → SVG), so a Flora account gets Arrow without a Quiver key; also a general generative canvas. Model ids change — list them (`flora_list_models`, query "arrow") and quote the cost before running.
- **GPT Image 2.0 / Nano Banana 3** / any image model — raster sketches (Nano Banana 3's layered SVG and transparent PNG included; see *Raster to SVG*); vectorize the winner before construction. When it's only in the operator's ChatGPT (Toolkit tier 1), write the prompts for them to run and work from the sketches they bring back.
- **Figma** (`use_figma` / generative) — draw/assemble vectors on a real canvas a designer can take over.

**Read the key from the environment** (e.g. `QUIVER_API_KEY`) and **degrade gracefully** when it's absent: fall back to code/vector sketches, clearly labeled *low-fidelity*, and still produce breadth across the families. These tools are **optional** — but the results are **substantially better** with them, and the skill should say so rather than pretend hand-drawn output is acceptable.

## Worked example — QuiverAI (text → SVG)

```
POST https://api.quiver.ai/v1/svgs/generations
Authorization: Bearer $QUIVER_API_KEY
Content-Type: application/json
{ "model": "arrow-2", "prompt": "<the mark, described>", "instructions": "<constraints>", "n": 1, "stream": false }
```

- Model ids change; `GET https://api.quiver.ai/v1/models` lists what the key can call and each model's `supported_operations`.
- Response: `data[].svg` — an SVG string (may contain literal newlines; parse leniently). Debits ~one generation's credits per `n`.
- Output is usually a single/multi `<path>` with no `fill` → **recolor by setting `fill` on the wrapping `<svg>`**, so one generation yields every color variant.
- Prompt discipline: say **"icon only, no text"** (it will otherwise append the name); ask for **flat, single-color, transparent, geometric, production-ready**. Generate several, keep the few that work — and keep the honest rejects (the too-literal one, the collision) for the "walk the ugly" step.

## Raster to SVG — vectorizing a generated sketch

**No chat image model gives you a master logo file, and that includes the ones that now say "SVG".** ChatGPT's image model outputs raster files (PNG, JPEG, WebP). Gemini's Nano Banana 3 (December 2026) can return an SVG, but per Google's docs it is a *layered* SVG: **embedded raster image layers (base64 PNG/JPEG, capped at 2K) plus live `<text>`**, with a flattened PNG preview. Google describes the output as image layers plus live text. The same page says 'vector text and shapes scale to any size', so some vector shapes may be present ([Google Cloud docs: editable layered SVGs](https://docs.cloud.google.com/gemini/platform/models/capabilities/svg-layering)). Its "transparent logo" is a raster PNG with an alpha channel. Neither is a master logo file:

- **The mark** inside that SVG is still pixels. Scaled up it blurs, and it can't be recoloured per path or checked node by node. Treat it like any raster sketch: trace it with Arrow or a tracer (below), then run construction ([logo-construction.md](logo-construction.md)).
- **The wordmark** in it is live `<text>` that re-renders in whatever font the viewer has, or a raster of generated letters. The wordmark is always set in the licensed face and outlined ([Outlining the wordmark](#outlining-the-wordmark)).
- Any chat model will also *write* SVG code if asked, but that's an LLM typing `<path>` coordinates, the hand-drawn failure this reference opens with.

So a raster or layered-SVG sketch from any of them can be used as a starting point for tracing, labeled as a sketch. It is never a brand reference, never filed in .agents/assets/logo/, and the vector has to come from a tracer. That includes a traced sketch or wireframe: never offer to save one as a logo file (e.g. `logo-icon.svg`) or anywhere in .agents/assets/logo/, not even as a labeled stand-in or temporary placeholder. Before treating any "SVG" as vector, open it: an `<image href="data:image/png;base64,…">` inside means it's raster. Options, best fit first. **Arrow is the quality bar**, wherever the operator reaches it:

| Path | Needs | Notes |
|---|---|---|
| **Quiver vectorize** | `QUIVER_API_KEY` | `POST https://api.quiver.ai/v1/svgs/vectorizations` with `{ "model": "arrow-2", "image": { "url": "…" } }` (or `{ "base64": "…" }`; png/jpeg/webp, ≤4096px; use base64 for unreleased work, never a public URL); options include `auto_crop` and `target_size`. Returns `data[].svg`. A generative model, not a pixel tracer (it takes `reasoning_effort`), so it interprets as well as traces — compare the result against the sketch. |
| **Arrow inside Flora or Paper** | A Flora or Paper account | The same Arrow models through a tool the operator may already pay for — vectorize the sketch on the canvas. In Flora, use the Arrow vectorize model (via MCP when connected). |
| **Adobe MCP** (`image_vectorize`) | Adobe connected | Image → vector through the connected Adobe account, alongside its background-removal and cleanup tools. |
| **Potrace, locally** | Claude Code + `brew install potrace` (and ImageMagick) | Free and offline. Single-color only — trace each color of a multi-color mark separately. `magick sketch.png -colorspace gray -threshold 50% sketch.pbm && potrace sketch.pbm -s -o sketch.svg`; tune `-t` (speckle size) and `-a` (corner smoothness). |
| **Figma image trace** | Figma | Place the raster in Figma and trace it to vector there — convenient when the mark is headed into Figma anyway, but noticeably rougher than Arrow. |
| **Vectorizer.AI** (web) | A browser | Upload, preview free, pay to download. A reasonable no-setup option for a Tier 1 operator. |

**Generate for tracing.** Ask the image model for **flat, solid black on pure white, no gradients, no shading, no texture, no text, centered with margin, large** — tracers turn shading and soft edges into lumpy, node-heavy paths. Then:

- **Trace output is still a wireframe.** It reproduces the sketch's wobble faithfully. Count the nodes, check curve tension at display size, and hand it to construction ([logo-construction.md](logo-construction.md)) before it's a resolved mark. Until then it stays out of .agents/assets/logo/, with no stand-in or placeholder file.
- **Never trace the wordmark.** Set it in the licensed face and outline it (below).

Never upload a client's existing or locked logo to an image model to "get an SVG" or a transparent version; use the locked files. A concept sketch goes to an outside model only if the client has agreed to that service, and never through a public URL. For tracing an unreleased sketch, prefer the local Potrace path.

## Outlining the wordmark

The deliverable wordmark must be **font-free vector paths** so the file never re-renders in a fallback. Convert the chosen licensed face to outlines — a designer does this in Illustrator (Type → Create Outlines); headless, `fonttools` does it:

```python
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
font = TTFont("Face.ttf"); gs = font.getGlyphSet(); cmap = font.getBestCmap()
x = 0
for ch in "Wordmark":
    pen = SVGPathPen(gs); gs[cmap[ord(ch)]].draw(pen)
    # emit <path transform="translate(x 0)" d="{pen.getCommands()}"/>, advance x by glyph width + tracking
# wrap in <g transform="translate(0 ascent) scale(1 -1)"> to flip font y-up into SVG y-down
```

Confirm the face's **commercial license** first for this use. Don't assume OFL: FaceTypes and Google Fonts both list faces under several licences, and the file that arrives with the download is the one that applies. See [logo-construction.md](logo-construction.md) and `creative-direction` → type-sources.md.

## Honesty (non-negotiable)

Every mark an agent renders itself is a **wireframe**. Say so, route the construction to real tooling, and never score an agent-drawn SVG as a resolved, distinct mark. This ties directly to the SKILL's Simple/Distinct bar: distinctiveness implied by a rough sketch is not distinctiveness — re-judge once the real vector exists.
