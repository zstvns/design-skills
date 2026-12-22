# Design Skills Versions

Plugin version: **2.0.0** — see [CHANGELOG.md](CHANGELOG.md).

Current versions of all skills. Agents can compare against local versions to check for updates.

| Skill | Version | Status | Last Updated |
|-------|---------|--------|--------------|
| brand | 1.30.1 | Built | 2026-12-22 |
| design-principles | 1.13.2 | Built | 2026-12-10 |
| brand-strategy | 1.12.2 | Built | 2026-10-28 |
| creative-direction | 1.23.0 | Built | 2026-12-22 |
| art-direction | 1.7.0 | Built | 2026-12-22 |
| logo-design | 1.14.0 | Built | 2026-12-16 |
| design-system | 1.1.2 | Built | 2026-12-13 |
| web-design | 1.19.0 | Built | 2026-12-13 |
| collateral-design | 1.15.1 | Built | 2026-11-18 |
| motion-design | 1.8.0 | Built | 2026-12-13 |
| product-film | 1.2.0 | Built | 2026-12-13 |
| mockup-design | 1.1.0 | Built | 2026-12-17 |
| design-critique | — | Planned | — |
| email-design | — | Folded into `collateral-design` | — |
| social-design | — | Folded into `collateral-design` | — |
| brand-naming | — | Planned | — |

## Unreleased Skill Changes

- **brand 1.30.1** — `.agents/brand.md` Pattern & Texture records the chosen **material boundary** and the materials left out, so downstream skills inherit them without reading the whole design record.
- **creative-direction 1.23.0** — each direction writes a **material boundary** before its board is built: the materials that exist in that world (physical, or graphic/light for a minimal system), what each stands for, and at least one material deliberately left out. Imagery, texture, and mockups stay inside it; a material outside it is a miss even when it looks polished. Sits next to pattern & texture (how a surface looks vs. which materials exist). Recorded per concept and on the chosen system in `.agents/design.md`. Evals 9–10.
- **art-direction 1.7.0** — each class's never list inherits the direction's excluded materials from its material boundary. Review rejects an out-of-boundary material even when the frame is polished. A system pass with no boundary recorded documents the existing one before generating, and distilling never overwrites brand.md's Material boundary / Left out lines. Eval 15.
- **mockup-design 1.1.0** — production lessons from a client set taken through seven review rounds to 111 pieces:
  - **Prompts:** three blocks in a fixed order (artwork lock with upright roman type, scene, house style). The scene states real-world size and what the object sits next to, plus the exact words allowed. Wide pieces are asked for at their true proportion.
  - **Rounds:** batch the stills, review them on a contact sheet, re-run only the failures. Each round shows on one page with numbered tiles and an Updated tag only on what changed, and every prompt is logged in `prompts.md`. Walkthrough remarks are mapped to tile numbers, and a one-off comment becomes a set-wide rule in the house style. The review page stays under host size caps.
  - **Motion:** storyboarded frame by frame and approved before it's built. Brand motion is built in code from the stylescape's own easing, springs and timing, rendered deterministically. Generated video is only for photographic plates where the camera or the world moves, never just the sign. Screens in video use a chroma-green plate with your own screen content keyed in (ffmpeg recipe). Scrambles step through the alphabet; carousels get motion blur.
  - **Cost:** video is quoted in dollars and approved before spending. Model notes add a Flora placement bake-off and Kling costs.
  - **Taste:** realism over cleverness (real props, paired pieces that fit, believable websites, no symbolic effects). Casting is fictional, believable for the trade and varied across the set; hands carry the trade's detail; a hands series keeps the phone and framing identical. No subject repeats.
  - **Artwork finish:** balanced breaks, no widows, hung quotes, one spelling convention, mesh gradients rather than one radial glow.
  - **Mix:** photo-in-context up to about 60%, flat at least a quarter, standalone motion 10–20%, which replaces the old cap of photoreal under half. A sequence opens on the mark, moving, and closes on scale.
  - Eight new failure-mode rows. Eval 6.
