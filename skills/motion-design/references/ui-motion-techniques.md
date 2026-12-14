# The UI-Native Motion Toolkit — Zajno's Eight Techniques

Source & further reading: **[motion.zajno.com](https://motion.zajno.com/)** (Zajno Digital Studio).

If [the twelve principles](twelve-principles.md) are the *physics and emotion* of motion — **why** a moving thing feels alive — these eight are the *practical move-set*: the **techniques** you actually reach for in an interface. The twelve tell you how motion should feel; the eight are the vocabulary of moves that produce it on a screen. They map onto the principles rather than replacing them.

Zajno's framing thesis, which matches this skill's: **motion is a strategic tool, not decoration** — it emphasizes the details a user should pay attention to and helps them navigate. Every technique below is a way to *direct attention*.

One useful distinction it draws: **real-time** motion (responds live as the user interacts — hover, drag, scroll) vs. **non-real-time** motion (plays after an interaction completes — a transition, an entrance). Reach for real-time when the motion should feel *connected to the user's hand*, non-real-time when it's a scripted response.

Recipes below assume the shared easing/duration system in [motion-floor.md](motion-floor.md).

---

## 1 · Easing — the foundation

Objects accelerate and decelerate; never constant velocity. This *is* principle 6 (slow-in/slow-out). Zajno's vocabulary — Linear, Ease, Ease-in, Ease-out, and cubic variants — is exactly the named-curve system in [motion-floor.md](motion-floor.md). Everything else here rides on top of it. **Linear is only ever correct for genuinely mechanical, continuous motion** (a marquee, a spinner); everything expressive gets a curve.

## 2 · Offset & delay — stagger for hierarchy

Multiple elements appearing on a staggered offset reads as *soft* and *directs the eye* in sequence. This is principle 5 (overlapping action) — **the biggest lever** — seen from the UI side. Keep the step small enough to overlap (see the stagger step in [motion-floor.md](motion-floor.md)); the offset itself becomes a hierarchy cue (what arrives first reads as more important).

## 3 · Fade in / fade out — but never alone

Opacity transitions for appearance/disappearance. The key rule Zajno stresses and that catches most amateurs: **a fade is weak on its own — pair it with a position or scale change.** A bare opacity fade has no direction and no weight; `opacity` + a small `translateY` or `scale` gives it both.

```css
/* Fade coupled with movement — never a naked opacity change */
@keyframes fade-rise { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
.reveal { animation: fade-rise var(--dur-base) var(--ease-out) both; }
```

## 4 · Transform & morph — continuity of focus

One shape smoothly becomes another, keeping the viewer's eye locked on a single continuous object instead of a cut. In UI this is the **shared-element transition**: a card that grows into a detail page, an icon that morphs into a close button, a search pill that expands into a bar. The point is *continuity* — the user never loses the thread.

```css
/* Icon morph via animating SVG path data or clip-path; simple case: a play/pause toggle */
.morph-shape { transition: clip-path var(--dur-base) var(--ease-standard), border-radius var(--dur-base) var(--ease-standard); }
```

For layout-level morphs (card → page), use a **FLIP** technique (measure First & Last positions, invert with a transform, play) or the View Transitions API where available — both animate `transform` only, staying on the compositor. Avoid morphing by animating `width`/`height`.

## 5 · Masking — reveal within a boundary

A shape acts as a **container/window**, and content scales, moves, or rotates *within* its bounds — the reveal happens through the mask, not by moving the whole element. Great for text reveals (wipe a headline in line by line), image reveals, and clipped shape transitions.

```css
/* A headline that wipes in behind a mask edge */
.mask-reveal { clip-path: inset(0 100% 0 0); transition: clip-path var(--dur-slow) var(--ease-out); }
.mask-reveal.is-in { clip-path: inset(0 0 0 0); }
```

Use `clip-path` or `mask-image`; animate the clip/mask, not the element's box. Masking is how you get a *directional* reveal (left-to-right, center-out) instead of a flat fade.

### Hide a scene change behind a solid object

To change scenes on a scroll story, wipe the new scene in *behind* something solid that's already in the frame: a column, a tree trunk, a door edge, a wall pier. Don't crossfade. A crossfade puts both photographs on screen at half strength, a double-exposure ghost that reads as a slideshow. Instead:

- Keep **both scenes at `opacity: 1`**. The incoming scene sits above the outgoing one and is clipped with `clip-path: inset(0 0 0 X%)`, where `X` follows the screen position of the solid object's opaque core (its "spine"), so the seam is always hidden inside it.
- The object moves across the frame with scroll, and the clip edge travels with it. When the object leaves, the new scene is whole.
- **Turn the incoming scene on only inside the wipe window,** with no early start, or it flashes unclipped on top for a frame. Capture `start − 0.001` and `start` to prove it doesn't (see `web-design` → accessibility-report → scroll-driven pages).
- Symmetrical doors or shutters work the same way: they close across the frame, the scenes swap behind the closed seam, and they open again.

*Adapted from Google's [demolab `nano-banana-parallax` skill](https://github.com/google-gemini/demolab/tree/main/skills/nano-banana-parallax) (Apache-2.0).*

## 6 · Dimension — "floating dimensionality"

Volume and depth conveyed through **layered movement and spatial relationships** — elements at different depths respond differently. This is principle 11 (solid drawing) as an ambient, layered system rather than a single object: soft layered shadows, subtle `perspective`/`rotate` on hover, foreground elements that lift while background settles. Depth is built from *relationships between layers*, not one element's shadow.

## 7 · Parallax — depth through differential speed

Layered objects move at **different rates** across an axis; distant layers move less than foreground ones, exactly as the real world reads to the eye. A close cousin of dimension (6) and of principle 12's ambient appeal.

```css
/* Scroll-driven parallax — background lags the foreground */
.layer--back  { animation: rise linear; animation-timeline: scroll(); }  /* small translate range */
.layer--front { animation: rise linear; animation-timeline: scroll(); }  /* larger translate range */
```

**Restraint is the whole game with parallax** — subtle depth invites exploration; heavy parallax induces motion sickness and reads gimmicky. Damp it hard, and kill it entirely under `prefers-reduced-motion` (parallax is one of the worst offenders for vestibular discomfort — see [motion-floor.md](motion-floor.md)).

### Recipe: a multi-plane scroll scene

For a scroll-told story built from layered images (a background plate plus transparent cut-out layers in front), which `art-direction` generates as layered plates. The rules that make it read as depth rather than stickers sliding over a photo:

- **Three planes per scene:** background, mid (a grounded subject bled off the bottom or a side edge) and near (framing close to the lens along one or two edges). The near layer moves **2–3× the background's speed** and the mid layer sits between them. Save two-plane scenes for tight, intimate beats.
- **One stage, one shared frame.** A `position: fixed; inset: 0` stage over a tall scroll spacer. All layers sit in one shared 16:9 container sized to cover the viewport, with **6–10% overscan**, so the cut-outs stay registered to the background at every aspect ratio and movement never shows an empty edge.
- **Edge-anchored cut-outs only travel inward as far as their cut edge stays off screen.** A bottom-anchored branch can drift down past the edge freely, but it moves up only until its cut bottom edge would appear. Clamp the inward travel, not the outward.
- **Transitions are one-way.** Carry the camera in one direction between scenes: push through an opening, track past a column (see §5, Hide a scene change behind a solid object), lift an awning off the top, part a pair of doors. Never drop a prop in from an edge and pull it back out the same edge. That yo-yo (`sin(πt)`) reads as mechanical.
- **Hide a layer only once it's 100% covered or off screen,** never while any of it shows (a mid-screen pop). Then set `visibility: hidden` and clear `will-change` and `filter`. Keep **at most 6 heavy images live** at any scroll position. Warm-decode the next scene's images (`img.decode()`) before it arrives.
- **Every position comes purely from scroll.** Compute each transform, visibility and active-nav state from scroll progress `p` alone, with no state carried between frames, so scrolling back up plays the scene exactly in reverse and `?p=0.42` always renders the same frame:

```js
// p = 0..1 across the page; each scene owns [start, end]
const clamp01 = (v) => Math.min(1, Math.max(0, v));
function render(p) {
  for (const s of scenes) {
    const t = clamp01((p - s.start) / (s.end - s.start));
    s.back.style.transform = `translate3d(0, ${-2 * t}%, 0) scale(1.12)`; // overscan headroom
    s.mid.style.transform  = `translate3d(0, ${-4 * t}%, 0)`;
    s.near.style.transform = `translate3d(0, ${-6 * t}%, 0)`;             // 3x the background
  }
}
```

- **Pointer parallax is a garnish, and it's off on touch and under reduced motion.** A small opposing shift of the near layer on fine pointers only (`@media (pointer: fine)`); none on `pointer: coarse` and none under `prefers-reduced-motion: reduce`. Under reduced motion, scroll movement goes too: each scene rests in place and changes with an opacity step.
- **A cover title can sit between the layers,** behind the near layer and in front of the background, drifting at its own mid-depth speed as scroll begins (layout in `web-design` → section-patterns → Hero).

*Adapted from Google's [demolab `nano-banana-parallax` skill](https://github.com/google-gemini/demolab/tree/main/skills/nano-banana-parallax) (Apache-2.0).*

## 8 · Zoom — transition between states and depth

Smooth zoom transitions move between interface states while **communicating depth and revealing hidden content** — zooming into a thumbnail to open it, pushing the current view back as a modal comes forward. Often the mechanism behind a transform/morph (4) transition. Scale from the correct `transform-origin` so the zoom appears to emanate from the thing the user acted on, not the center of the screen.

```css
.zoom-in { transform-origin: var(--origin, center); transition: transform var(--dur-slow) var(--ease-standard); }
```

---

## Worked component: the add-to-cart stepper

An Add button that opens in place into a quantity stepper (− 1 +) shows several of these techniques working on one small control. Built from Stir's free component ([W Studio](https://x.com/wstudiodev/status/2131049355725475922)):

- **It grows to the left, so the plus never moves.** Closed: a quiet pill (about 80×36px), "Add" plus a plus in a fixed 36px slot on the right. On tap it widens to the left (about 108px) and inverts to the page's ink. The next tap lands exactly where the first did. "Add" slides out with a slight blur while the minus and the count slide in. Width about .32s, colour about .2s, on a strong ease-out such as `cubic-bezier(.23, 1, .32, 1)`. Animate the width with a transform or FLIP if the layout allows; if you do animate `width`, keep it on this one small, isolated element.
- **The count rolls, digit by digit,** up when it grows and down when it shrinks (about 12px of travel), in **tabular figures** (`font-variant-numeric: tabular-nums`), so the width doesn't jitter. The cart subtotal and item count roll the same way.
- **At one, the minus becomes a bin.** The next tap removes the item, and the pill closes back to "Add".
- **At the limit, the plus fades** (to about 40%). A tap there shows a short note above the pill ("Limit 3 per order") and shakes the count, a small horizontal shake that never moves the buttons.
- **Holding plus repeats, faster and faster** (a pause before the first repeat, then a shrinking interval). Stop on release, pointer leave and blur.
- **Accessible.** The two buttons are native `<button>`s with names that say what they do ("Remove one Oat Latte", "Add one Oat Latte", and "Remove Oat Latte" when the bin shows). The new quantity is announced in a **polite live region** ("2 in cart"). If you want spin-button keyboard semantics (arrow keys), use the number field from the project's headless library (React Aria `NumberField`, Base UI Number Field) rather than hand-rolling `role="spinbutton"`.
- **Reduced motion changes everything at once:** no slide, roll, blur or shake. The new state simply appears, and the live region still speaks.

---

## How the two lenses fit together

| Zajno technique (the *move*) | Twelve-principle root (the *why*) |
|---|---|
| Easing | 6 slow-in/slow-out |
| Offset & delay | 5 follow-through / overlapping action |
| Fade in/out (+ movement) | 3 staging · pairs with 1/6 |
| Transform & morph | 4 pose-to-pose · 7 arc |
| Masking | 3 staging · 10 exaggeration |
| Dimension | 11 solid drawing |
| Parallax | 11 solid drawing · 12 appeal |
| Zoom | 7 arc · 9 timing |

Use the **principles** to decide what a motion should *feel* like and whether it earns its place; use the **techniques** to build it. And the same discipline governs both: motion is a tool to direct attention, subject to hierarchy and restraint — never decoration applied uniformly.
