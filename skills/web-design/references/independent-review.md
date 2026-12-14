# Independent Review — A Fresh Pair of Eyes Before You Ship

You have looked at this build for hours. The self-check in "Validate Before You Ship" in [SKILL.md](../SKILL.md) finds what you know to look for; a reviewer who never saw your plan finds what you stopped seeing. This is the last step of validation, after the self-check passes and before you call the site shipped.

It is a second opinion on the **rendered page**, not a gate on your reasoning. It does not replace the functional checks you run yourself.

## When to run it

| Change | Review |
|---|---|
| A new site or page, a redesign, or a section built from scratch | **Visual review.** Always. |
| Any real flow: a form that submits, signup, checkout, a multi-step path, anything that saves | **Visual review plus a UX walkthrough**, in the same round. |
| A small named tweak ("make the CTA label 'Start free trial'", "swap this image", "tighten the footer links") | **No review.** Look at the change and its neighbours at 1440 and 390px yourself, and say what you checked. |
| Static screenshots only, no live page | Visual review only. Call the walkthrough a **static walkthrough** and do not say the flow works. |

## What the reviewer gets

Only these:

- **The page.** The live URL, or current screenshots at 1440 and 390px (say which states they cover and which are carried over from an earlier round).
- **The brief.** Who the page is for, what it must get them to do, and the one primary action.
- **The competitors.** The confirmed competitor set the audit uses (names or URLs).
- **Hard constraints, in one line each.** For example: "the brand requires the wordmark on every screen."

## What the reviewer never gets

- **The plan.** Your rationale, your design notes, the direction card, the muse. *Intent doesn't render*: a reviewer who knows what you meant grades the meaning, not the pixels.
- **The code.** The reviewer judges the page a visitor sees.
- **A defense of your choices**, or a previous score, or an earlier reviewer's report. Scores must be independent.

## Two reviewers, two jobs

**Visual reviewer.** A fresh agent, no history. It scores the page against the audit categories (Creative Direction, Color, Type, Layout) at the competitors' bar, does the cover-the-logo test, and names the slop it sees ([web-slop.md](web-slop.md)). It reports; it does not edit files.

**UX walkthrough reviewer** (only when there is a flow). A fresh agent working on the **live page**, with no source, no task script, and no expected path. It says in its own words what the product is and who would use it, picks the most important path it can see, and walks it from the real entry to an observable result. For each step it records what it saw, why it acted, and what happened. It marks where it got **stuck**, went the **wrong way**, or **hesitated**, and whether it knew a result was pending, done, or failed. At most three findings, each with the observed fact, a guess at the cause, and the result that would fix it. It does not score aesthetics and does not claim to speak for real users.

## Sort every finding before you act

| Bucket | What it is | What you do |
|---|---|---|
| **Real issue** | Reproducible on the page, with a location and evidence | Fix it. Fix the entry point, the feedback, the context or the recovery, not just a line of explanation. Re-render and look. |
| **Tool glitch** | An artifact of the reviewer's setup: a lazy image not yet loaded, a font blocked, a headless browser with no hover, a cut-off viewport, a cookie banner it could not dismiss | Re-check on your own render. Don't redesign for it. If real visitors would hit the same thing (a slow image, a banner covering the CTA), it is a real issue. |
| **Guess** | An opinion or inference with no observed evidence ("users will probably be confused", a style preference) | Note it. Act only if a second look backs it up. |

Don't argue a finding away with what you intended; if you can't reproduce it, say so and sort it as a glitch or a guess.

## You still verify function

A review report is not proof the page works. Do these yourself, on the rendered page: submit the form, **save → refresh → read it back**, trigger the failure path and confirm recovery. See the accessibility and interactive checks in the SKILL.

## If no reviewer is available

No isolated agent that can see images or open pages? Run the self-check and ship with the line **"not independently reviewed"** in the delivery note. Do the same for the walkthrough: "no independent UX walkthrough." Never relabel your own self-check as a review, and never claim a flow passed on a reviewer's word when it only saw screenshots.

## Credit

The handoff packet, the three-bucket triage, and the lightweight UX walkthrough are adapted from [Oil UI](https://github.com/oil-oil/oil-ui) (MIT), `references/visual-review.md` and `references/ux-review.md`, v0.34.x.
