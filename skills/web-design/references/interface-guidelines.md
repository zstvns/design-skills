# Interface Guidelines Review

A line-by-line review list for the built page, run after the accessibility report and before you ship. It catches the small interface decisions that make a page feel solid or flimsy: focus, forms, loading, URLs, numbers, touch. It is adapted from Vercel's [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) (MIT; notice at the end). Where this skill already sets a stricter or different rule, ours stands, and the item says so.

**How to run it.** Go through the rendered page and the code together. For each finding, report the file and line (or the element on the page), the rule, and the fix. Group findings by file. Skip sections that don't apply (no forms, no lists) and say so. Don't report what passes. Fix what you can and re-check; whatever is left goes in the hand-off with the accessibility report.

**Two house rules sit above this list:**
- **Interactive pieces come from a headless library:** Radix, React Aria or Base UI. Menus, dialogs, tabs, comboboxes, toasts, sliders: never hand-rolled ARIA (see [tooling.md](tooling.md) → Interactive behaviors). Most focus, keyboard and announcement items below come free with them; check they weren't broken.
- **Brand voice wins on copy.** Vercel's guidelines include house copy preferences (Title Case buttons, `&` over "and"). Those are Vercel's brand, not rules. Follow `.agents/product-marketing.md` and the brand's voice instead.

## Keyboard & Focus

- Every flow works by keyboard and follows the [WAI-ARIA patterns](https://www.w3.org/WAI/ARIA/apg/patterns/).
- Every focusable element shows a visible focus ring: `:focus-visible` (not bare `:focus`), `:focus-within` on grouped controls. Flag `outline: none` with no replacement.
- Sticky headers, footers, banners and overlays never cover the focused element. Set `scroll-margin-top` on anchored headings and focus targets.
- Dialogs and drawers trap focus, then return it to the trigger on close.
- Headings run in order, and a "Skip to content" link is the first tab stop.
- Keyboard shortcuts show the platform's symbols and work on non-QWERTY layouts.

## Targets & Touch

- Hit target matches the visual target. Anything drawn under 24px gets a hit area of at least 24px, and 44px on mobile.
- No dead zones: if part of a control looks clickable, it is. A checkbox or radio and its label share one hit target.
- `touch-action: manipulation` on controls (no double-tap zoom delay); set `-webkit-tap-highlight-color` on purpose.
- Every drag, swipe or pinch also works with a tap or click and the keyboard. While dragging, disable text selection and make the rest `inert`.
- `overscroll-behavior: contain` in modals and drawers. Never disable browser zoom.

## Forms

- Every control has a `<label>` (a placeholder is not a label), and clicking the label focuses the control.
- Correct `type`, `inputmode` and `autocomplete`, plus a meaningful `name`. Spellcheck off for emails, codes and usernames. Search and other non-login fields don't trigger password managers.
- Inputs are at least 16px on mobile, or iOS Safari zooms on focus.
- Never block paste (one-time codes especially), and never block typing. Accept the input and explain what's wrong.
- Submit stays enabled until the request starts. Don't pre-disable it on an incomplete form; let submit surface the errors. During the request, disable it, show a spinner, keep the label, and send an idempotency key.
- Errors sit next to their field. On submit, focus moves to the first error. Async validation and toasts are announced in a polite live region.
- Enter submits a single-field form. In a `<textarea>`, ⌘/Ctrl+Enter submits and Enter adds a line.
- Trim pasted or auto-expanded trailing spaces before validating.
- Warn before leaving with unsaved changes.
- Placeholders show an example value or pattern and end with `…`.
- Native `<select>` sets its own `background-color` and `color`, or Windows dark mode breaks its contrast.

## State, URLs & Navigation

- State lives in the URL (filters, tabs, pagination, open panels), so share, refresh and Back/Forward work.
- Links are `<a>` elements, so ⌘-click, middle-click and "open in new tab" work. A `<button>` or `<div>` never stands in for navigation.
- Back/Forward restores the scroll position.
- Destructive actions ask for confirmation or offer Undo.
- Optimistic updates roll back, or offer Undo, on failure.
- No dead ends: every screen, including empty, error and 404, offers a next step.
- `<title>` matches the current page.

## Loading & Feedback

- Loading buttons keep their label and add an indicator.
- Spinners and skeletons wait about 150–300 ms before showing, then stay at least 300–500 ms, so fast responses don't flicker.
- Skeletons match the final layout, so nothing shifts when content arrives.
- Follow-up menu items and in-progress states end with `…` ("Rename…", "Saving…").
- The first tooltip in a group waits before opening; its neighbours open with no delay.
- Design every state: empty, sparse, dense and error, plus very short and very long user content.

## Content & Typography

- Tabular figures (`font-variant-numeric: tabular-nums`) wherever numbers are compared or change in place.
- Curly quotes and the real ellipsis `…`. Non-breaking spaces keep units and key combos together (`10&nbsp;MB`, `⌘&nbsp;K`).
- Headlines get no widows or orphans (`text-wrap: balance` on headings, `pretty` on body).
- Status is never carried by colour alone: add a label or icon.
- Icon-only buttons have an accessible name. Decorative icons and images are `aria-hidden`. Use native elements before reaching for `aria-*`.
- Dates, times, numbers and currency follow the visitor's locale. Detect language from `Accept-Language` / `navigator.languages`, never from IP. Wrap brand and product names in `translate="no"`.
- Video has captions; audio-only content has a transcript.

## Motion

This skill's own motion floor (SKILL.md → The floor you build to here, and `motion-design`) is stricter, so apply it. The guideline items it overlaps:
- Never `transition: all`. List the properties (`transform`, `opacity`).
- Animations can be interrupted by input. Anything that moves for more than 5 seconds gets pause, stop or hide.
- `transform-origin` sits where the motion physically starts. On SVG, animate a `<g>` with `transform-box: fill-box`.
- `prefers-reduced-motion` gets a real reduced path.

## Layout & Visual

- Check mobile, laptop and ultra-wide (zoom out to 50% to fake ultra-wide). Respect safe areas with `env(safe-area-inset-*)`.
- No stray scrollbars. Test with macOS "Show scroll bars: Always" to see what Windows users see.
- Let CSS size things (flex, grid, intrinsic sizing) rather than measuring in JavaScript.
- Nested radii are concentric (child radius ≤ parent radius minus the padding). Shadows are at least two layers; borders and shadows tint toward the background's hue.
- Hover, active and focus states have *more* contrast than the resting state.
- `<meta name="theme-color">` matches the page background, and `color-scheme: dark` is set on dark themes.
- **Contrast:** WCAG 2 ratios stay the pass/fail floor (see [accessibility-report.md](accessibility-report.md)). Vercel prefers APCA; you can run it as a second opinion, but it doesn't replace the WCAG result in the report.
- Animate a wrapper rather than the text itself, so text rendering doesn't shift. Avoid gradient banding on dark fades.

## Performance

- Test in Safari on macOS and in iOS Low Power Mode, with CPU and network throttled and extensions off.
- No layout shift from images: set explicit dimensions. Preload only above-the-fold images; lazy-load the rest.
- Preconnect to asset and CDN origins. Preload the critical font cut and subset fonts (`unicode-range`).
- Virtualize long lists, or use `content-visibility: auto`.
- Heavy work goes to a Web Worker, off the main thread. Keep re-renders few and keystrokes cheap (prefer uncontrolled inputs).
- Use video, not GIF, for loops (`autoplay muted loop playsinline`), with a still for reduced motion.
- Server-rendered markup matches the client's: no hydration flashes, and inputs keep focus and value through hydration.

---

*Adapted from [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) (commit `434b7f9`, 2026-10-05), reorganised and edited for this skill. Vercel-specific copy preferences are left out.*

> MIT License
>
> Copyright (c) 2025 Vercel Labs
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
