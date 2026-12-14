# The Motion Floor — Tokens, Performance, Accessibility

The technical craft beneath the twelve principles. Because this skill ships real code, these are not optional polish — they are the difference between motion that feels engineered and motion that feels janky and cheap. `web-design` keeps a *light* motion floor and points the deeper craft here.

## A named easing system — never raw `linear`, never one `ease` everywhere

Linear motion is the loudest amateur tell (nothing physical moves at a constant rate). But the opposite failure is nearly as common: a single default `ease` applied to everything, which flattens all motion into one texture. Define a small **system of curves by role** and use them deliberately.

```css
:root {
  /* Standard in-place state changes — symmetric */
  --ease-standard:  cubic-bezier(.4, 0, .2, 1);
  /* Entrances — decelerate into rest (more slow-out) */
  --ease-out:       cubic-bezier(.16, 1, .3, 1);
  /* Exits — accelerate away (more slow-in) */
  --ease-in:        cubic-bezier(.5, 0, .75, 0);
  /* Springy overshoot — the playful / follow-through curve */
  --ease-overshoot: cubic-bezier(.34, 1.56, .64, 1);
}
```

**Default to `--ease-out` for most enter/exit UI motion** — its immediate acceleration reads as responsive, which matters more on screen than physical accuracy (Emil Kowalski, [practical-tips.md](practical-tips.md) → tip 4). Reserve `--ease-in` for the rare deliberate "flies away" exit; its slow start otherwise feels like lag. Note the CSS built-in `ease-out` is usually too weak — the custom `--ease-out` above has more pull (build variations at [easings.co](https://easings.co/)).

Tune the curves to the brand's motion character: a premium brand leans on longer, gentler standard curves with little or no overshoot; a playful brand leans on `--ease-overshoot`. The *feeling* (from `.agents/design.md` / the emotional target) picks the curve.

## A duration scale mapped to the emotion lever

Don't invent a new duration per element. Pull from a scale, and remember the two rules: **small/fast/cheap ↔ big/slow/expensive**, and **small things move faster than big things.**

```css
:root {
  --dur-instant: 100ms;  /* micro-feedback: press, tiny toggles */
  --dur-fast:    180ms;  /* hover states, small transitions */
  --dur-base:    280ms;  /* standard component transitions */
  --dur-slow:    500ms;  /* larger panels, expressive entrances */
  --dur-xslow:   900ms;  /* "expensive" premium moments, big surfaces */
  /* Ambient loops live longer still — 1.2s+ — and should be barely perceptible */
}
```

Guideline ranges, not laws: micro-interactions ~100–200ms, most transitions ~200–400ms, expressive/premium moments ~500–1200ms. Anything faster than ~80ms reads as an instant snap (sometimes correct); anything slower than ~1s must earn the wait or it feels sluggish.

## Stagger with a consistent step

Overlapping entrances (principle 5) need a stagger step small enough to overlap, large enough to read as sequence. **~40–80ms per item** is the usable band. Drive it with an index custom property so it scales:

```css
.stagger > * { animation: card-in var(--dur-slow) var(--ease-out) both;
               animation-delay: calc(var(--i) * 60ms); }
```

Cap the total: a 20-item list staggered at 60ms takes over a second to finish arriving. For long lists, stagger only the first several items, or shrink the step.

## Animate compositor-friendly properties only

The browser can animate `transform` and `opacity` on the compositor thread without re-running layout or paint — these stay smooth at 60fps. Animating **layout properties (`width`, `height`, `top`, `left`, `margin`) or paint properties (`box-shadow`, `background-position` on large areas)** forces work on every frame and causes jank — and that jank is itself a "cheap build" tell.

- Move things with `transform: translate()`, not `top`/`left`/`margin`.
- Resize things with `transform: scale()`, not `width`/`height`.
- For shadow depth changes, cross-fade two stacked shadow layers via `opacity` rather than animating `box-shadow`.
- `filter` (blur, saturate) is GPU-accelerated but heavier than transform/opacity — fine for a hover or two, costly if animated on many elements at once.
- Use `will-change` **sparingly and temporarily** — on a handful of elements about to animate, not as a blanket. Overusing it wastes memory and can *cause* the jank it's meant to prevent.

## `prefers-reduced-motion` is non-negotiable — gate the motion, don't reset it

Vestibular disorders and motion sensitivity are real; large or continuous motion can make people physically ill. Every non-trivial animation needs a reduced path. This is a defect if omitted, not a nicety. Reduced motion means **calmer, not broken**: kill movement, keep the feedback that tells people what changed.

**Don't ship the blanket reset.** The popular `*, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important }` under `prefers-reduced-motion: reduce` is a trap: it also wipes the plain state transitions (a color or opacity change on focus, validation, a toggle, a disclosure) that communicate that something happened, it leaves any `transform` in place, and it has to out-shout every rule with `!important`. If you inherit one, replace it with the gating below rather than copying it.

**Write motion inside the gate.** The base styles are the calm version: the finished state, no movement. Add movement only for people who haven't asked for less:

```css
/* Base: calm. State changes keep a quiet opacity/color transition. */
.card { transition: opacity var(--dur-base) var(--ease-standard); }

@media (prefers-reduced-motion: no-preference) {
  .card { transition: opacity var(--dur-base) var(--ease-standard),
                      transform var(--dur-base) var(--ease-out); }
  .card:hover { transform: translateY(-2px); }
  .reveal { animation: rise var(--dur-slow) var(--ease-out) both; }
}
```

Anything that must stay visible when motion is off (a reveal's final state) belongs in the base styles, so an un-gated element never ends up hidden.

Models are good at the basic gate and routinely get these newer features wrong. Handle each one deliberately:

- **Smooth scroll.** Only `html { scroll-behavior: smooth }` inside `@media (prefers-reduced-motion: no-preference)`, never unconditionally on the root. For `scrollTo({ behavior: 'smooth' })` and `scrollIntoView`, check `matchMedia('(prefers-reduced-motion: no-preference)')` first and fall back to `'auto'`.
- **View transitions.** Gate the cross-document opt-in itself: `@media (prefers-reduced-motion: no-preference) { @view-transition { navigation: auto; } }`. Don't enable it everywhere and then try to cancel the `::view-transition-*` animations when reduce is on. For same-document `startViewTransition()`, skip the call (apply the change directly) when reduce is on.
- **Scroll-driven animations.** `animation-timeline: scroll()` / `view()` need the same gate: put the timeline and its keyframes inside `no-preference`, with the element's resting state in the base styles. A scroll-linked reveal with no reduced-motion check is a defect.
- **Carousels and scroll-snap strips.** Don't just zero the transition durations. If items scale or shift while scrolling (a focus-scale, a parallax offset), remove those `transform`s as well, or the items jump in size as the strip moves. Put the transform under `no-preference`; keep any opacity or active-state change.
- **Ambient, parallax and looping motion** (drifting gradients, marquees, autoplaying loops): off entirely under reduce, with a static state or a pause control, not a faster loop.
- **JS-driven motion** (GSAP, Lottie, `requestAnimationFrame`): a library bypasses the CSS gate, so check `matchMedia` in JS and skip or shorten the timeline (see Tooling below).

**Check it the way a user would.** Emulate `prefers-reduced-motion: reduce` (DevTools → Rendering, or the OS setting) and: scroll the page, follow an in-page link, navigate between pages, scroll each carousel, tab through the interactive pieces. Confirm nothing slides, scales or parallaxes, and that state changes (focus, hover, error, open and closed) still read. Then flip it back to `no-preference` and confirm the motion is intact.

Sources: Chrome's [Top 10 things AI gets wrong in web development](https://developer.chrome.com/blog/top-10-things-ai-gets-wrong-in-web-dev) (the reduced-motion mistakes above) and [Modern Web Guidance 1.0](https://developer.chrome.com/blog/modern-web-guidance-v1). `npx modern-web-guidance@latest legacy-scan .` is a static scan for some legacy patterns in a codebase, not a reduced-motion audit; the emulation check above is the test.

## Tooling — CSS first, GSAP when it gets real

**CSS is the right tool for state motion.** Hover, focus, press, disclosure, and single-property reveals should be plain `transition` / `@keyframes`; scroll-driven CSS animations (`animation-timeline: scroll()/view()`) cover many reveal cases with no library at all. Don't add a dependency for what the platform does natively.

**GSAP is the best option for smooth, complex, choreographed motion** — and it's entirely free, every plugin included. Reach for it when the sequence outgrows CSS:

- **Timelines** — the core win. Overlapping, staggered, multi-element choreography with real control over relative timing (`position` parameters, `stagger` configs) instead of hand-tuned `transition-delay` chains that break the moment you reorder anything.
- **ScrollTrigger** — scroll-driven sequences, **pinning** a section while content advances, scrubbing an animation to scroll position. This is the tool for a scroll-telling beat.
- **SplitText** — split a headline into characters / words / lines for staggered text reveals (pair with the stagger step above).
- **Flip** — FLIP-based shared-element and layout transitions; the practical way to do the transform & morph technique (card → detail view) without animating layout properties.
- **Smoothness** — GSAP's interpolation and its single rAF loop are noticeably steadier than many hand-rolled or competing implementations on demanding sequences.

The principles don't change with the tool: everything above still applies — `transform`/`opacity` where possible, durations from the scale, curves from the easing system (GSAP has its own eases; map them to the same intent), and **`prefers-reduced-motion` still honored** — check it in JS (`matchMedia('(prefers-reduced-motion: reduce)')`) and skip or shorten the timeline, since a library bypasses the CSS gate.

## The motion-slop checklist (what to catch in your own build)

Extends `design-principles` → ai-slop's Motion section. If the page does these, it reads assembled, not designed:

- **Fade-up-on-scroll on every element, identically** — motion with no hierarchy. The signature AI-motion tell.
- **A looping gradient / particle / blob background untethered to any story** — movement as filler.
- **Everything on `linear`** or one undifferentiated `ease`.
- **Sequential (not overlapping) entrances** — elements queuing one-after-another like a slideshow.
- **Uniform durations regardless of element size** — a tiny toggle and a full-screen panel taking the same time.
- **Janky layout-property animations** — visible stutter from animating `width`/`top`/`box-shadow`.
- **No reduced-motion path** — the animation can't be turned down. Or a blanket `.01ms` reset, an unconditional `scroll-behavior: smooth`, an ungated `@view-transition`, or a scroll-driven animation with no check.
- **Motion that fights the message** — a busy hero animation competing with the headline and CTA (`web-design` → calm the motif in the hero).

The root of every item is the same as all slop: a default substituted for a decision. Name each one you find on your own rendered page and cut or fix it.
