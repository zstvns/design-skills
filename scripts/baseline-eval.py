#!/usr/bin/env python3
"""Helpers for the baseline-eval process in CONTRIBUTING.md.

This does not call a model. It lists a skill's evals, prints prompts and
the PR results table, and blinds output files so a judge can pick a winner
without knowing which run is which. `diverge` checks whether several runs of
the same undirected brief converged on the same colours or fonts.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import math
import random
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

VARIANTS = ("no-skill", "previous", "candidate")
LABELS = ("A", "B", "C")
EXTENSIONS = (".md", ".txt")


def repo_root() -> Path:
    root = Path(__file__).resolve().parent.parent
    if not (root / "skills").is_dir():
        sys.exit("Could not find skills/ — run this from the design-skills repo.")
    return root


def skill_dir(root: Path, skill: str) -> Path:
    path = root / "skills" / skill
    if not path.is_dir():
        known = sorted(p.name for p in (root / "skills").iterdir() if p.is_dir())
        sys.exit(f"Unknown skill {skill!r}. Known: {', '.join(known)}")
    return path


def load_evals(root: Path, skill: str) -> tuple[str, list[dict]]:
    path = skill_dir(root, skill) / "evals" / "evals.json"
    if not path.is_file():
        sys.exit(f"No evals file at {path.relative_to(root)}")
    data = json.loads(path.read_text())
    evals = data.get("evals")
    if not isinstance(evals, list) or not evals:
        sys.exit(f"{path.relative_to(root)} has no evals array")
    return data.get("skill_name", skill), evals


def select_evals(evals: list[dict], ids: list[str] | None) -> list[dict]:
    if not ids:
        return evals
    by_id = {str(item.get("id")): item for item in evals}
    missing = [i for i in ids if i not in by_id]
    if missing:
        sys.exit(f"Unknown eval id(s): {', '.join(missing)}")
    return [by_id[i] for i in ids]


def first_line(text: str, width: int = 88) -> str:
    line = " ".join((text or "").split())
    if len(line) <= width:
        return line
    return line[: width - 1] + "…"


def cmd_list(root: Path, skill: str) -> int:
    name, evals = load_evals(root, skill)
    print(f"{name}  ({len(evals)} evals)")
    print()
    for item in evals:
        assertions = item.get("assertions") or []
        files = item.get("files") or []
        extra = f"{len(assertions)} assertion{'s' if len(assertions) != 1 else ''}"
        if files:
            extra += f", {len(files)} fixture file{'s' if len(files) != 1 else ''}"
        print(f"  {item.get('id')}  {first_line(item.get('prompt', ''))}")
        print(f"     {extra}")
    if len(evals) < 3:
        print()
        print("This skill has fewer than 3 evals — run all of them.")
    return 0


def cmd_prompt(root: Path, skill: str, ids: list[str] | None) -> int:
    name, evals = load_evals(root, skill)
    chosen = select_evals(evals, ids)
    blocks = []
    for item in chosen:
        lines = [
            f"=== {name} eval {item.get('id')} ===",
            "",
            "Prompt:",
            item.get("prompt", "").rstrip(),
            "",
            "Expected output:",
            (item.get("expected_output") or "").rstrip(),
            "",
            "Assertions:",
        ]
        assertions = item.get("assertions") or []
        if assertions:
            lines.extend(f"- {a}" for a in assertions)
        else:
            lines.append("- (none)")
        files = item.get("files") or []
        lines.append("")
        lines.append("Files: " + (", ".join(str(f) for f in files) if files else "(none)"))
        blocks.append("\n".join(lines))
    print("\n\n".join(blocks))
    return 0


def results_template(skill: str, evals: list[dict]) -> str:
    rows = [
        "| Eval | vs no-skill | vs previous | Notes |",
        "|------|-------------|-------------|-------|",
    ]
    if evals:
        for item in evals:
            rows.append(f"| {item.get('id')} | win / lose / tie | win / lose / tie | |")
    else:
        rows.append("| #    | win / lose / tie | win / lose / tie | |")
    table = "\n".join(rows)
    ids = ", ".join(str(item.get("id")) for item in evals) if evals else ""
    return (
        "## Baseline evals\n"
        "\n"
        f"Skill: {skill}\n"
        f"Evals run (id + why chosen): {ids}\n"
        "Judge (human / model, and which model if any):\n"
        "\n"
        f"{table}\n"
        "\n"
        "Win rate vs no-skill: _ / _\n"
        "Win rate vs previous: _ / _\n"
        "\n"
        "A rule or reference that lost or tied against the no-skill baseline was cut or rewritten: yes / n/a\n"
    )


def cmd_template(root: Path, skill: str, ids: list[str] | None) -> int:
    name, evals = load_evals(root, skill)
    chosen = select_evals(evals, ids)
    print(results_template(name, chosen), end="")
    return 0


def find_variant(directory: Path, variant: str) -> Path | None:
    for ext in EXTENSIONS:
        path = directory / f"{variant}{ext}"
        if path.is_file():
            return path
    return None


def discover_eval_dirs(run_dir: Path) -> list[Path]:
    if not run_dir.is_dir():
        sys.exit(f"Not a directory: {run_dir}")
    if all(find_variant(run_dir, v) for v in VARIANTS):
        return [run_dir]
    found = []
    for child in sorted(run_dir.iterdir(), key=lambda p: p.name):
        if child.is_dir() and all(find_variant(child, v) for v in VARIANTS):
            found.append(child)
    if not found:
        sys.exit(
            f"No eval outputs found in {run_dir}. Expected no-skill.md, "
            "previous.md, and candidate.md in the directory or in subdirectories."
        )
    return found


def cmd_blind(run_dir: Path, force: bool) -> int:
    eval_dirs = discover_eval_dirs(run_dir.resolve())
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    blinded = 0
    for directory in eval_dirs:
        blind_dir = directory / "blind"
        key_path = blind_dir / "KEY.md"
        if key_path.exists() and not force:
            sys.exit(
                f"{key_path} already exists. Refusing to re-shuffle after "
                "judging may have started. Pass --force to overwrite."
            )
        if blind_dir.exists():
            shutil.rmtree(blind_dir)
        blind_dir.mkdir()
        order = list(VARIANTS)
        random.shuffle(order)
        key_lines = [
            "# Blind key — do not show the judge",
            "",
            f"Shuffled {now}.",
            "",
            f"## {directory.name}",
        ]
        for letter, variant in zip(LABELS, order):
            src = find_variant(directory, variant)
            dest = blind_dir / f"{letter}{src.suffix}"
            shutil.copyfile(src, dest)
            key_lines.append(f"- {letter} = {variant}")
        key_lines.append("")
        key_path.write_text("\n".join(key_lines))
        blinded += 1
    where = "each eval's blind/ folder" if blinded > 1 or eval_dirs[0] != run_dir.resolve() else "blind/"
    print(
        f"Blinded {blinded} eval{'s' if blinded != 1 else ''}. "
        f"Judge the A/B/C files in {where}. Keep KEY.md hidden until after judging."
    )
    return 0


# --- Same-brief divergence -------------------------------------------------
# Run one undirected brief (no colours, no fonts given) several times and
# check whether the runs converged on the same defaults. Idea from Marcos
# Ambrosi's test: 4 runs of one brief, 2 picked the Uruguayan flag's colours
# (https://x.com/MarcosAmbrosi/status/2131028129032327320).

SCAN_EXTENSIONS = {".html", ".htm", ".css", ".scss", ".md", ".txt", ".svg",
                   ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".json"}
GENERIC_FONTS = {"serif", "sans-serif", "monospace", "cursive", "fantasy", "system-ui",
                 "ui-sans-serif", "ui-serif", "ui-monospace", "ui-rounded", "-apple-system",
                 "blinkmacsystemfont", "segoe ui", "roboto", "helvetica neue", "helvetica",
                 "arial", "noto sans", "apple color emoji", "segoe ui emoji", "segoe ui symbol",
                 "noto color emoji", "inherit", "initial", "unset", "emoji", "math", "fangsong",
                 "oxygen", "oxygen-sans", "ubuntu", "cantarell", "droid sans", "sans",
                 "sf mono", "sfmono-regular", "menlo", "monaco", "consolas", "cascadia code",
                 "cascadia mono", "liberation mono", "courier new", "courier", "dejavu sans mono",
                 "sf pro", "sf pro text", "sf pro display", "georgia", "times new roman", "times"}
HEX_RE = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
RGB_RE = re.compile(r"rgba?\(\s*(\d{1,3})[\s,]+(\d{1,3})[\s,]+(\d{1,3})")
HSL_RE = re.compile(r"hsla?\(\s*(-?[\d.]+)(?:deg)?[\s,]+([\d.]+)%[\s,]+([\d.]+)%")
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;}{\n]+)", re.I)
FONT_JS_RE = re.compile(r"fontFamily\s*[:=]\s*[\[{]?\s*['\"`]([^'\"`]+)['\"`]")
GFONTS_RE = re.compile(r"fonts\.googleapis\.com/css2?\?[^\"'\s)>]*", re.I)
CUSTOM_PROP_RE = re.compile(r"(--[\w-]+)\s*:\s*([^;}{\n]+)")
VAR_RE = re.compile(r"var\(\s*(--[\w-]+)")
NEXT_FONT_RE = re.compile(r"import\s*\{([^}]+)\}\s*from\s*['\"]next/font/google['\"]")


def _srgb_to_lab(rgb: tuple[int, int, int]) -> tuple[float, float, float]:
    def lin(c: float) -> float:
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda v: v ** (1 / 3) if v > 0.008856 else 7.787 * v + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def _delta_e(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return math.dist(_srgb_to_lab(a), _srgb_to_lab(b))


def _is_neutral(rgb: tuple[int, int, int]) -> bool:
    """Greys, off-whites, near-blacks and pale paper tints don't count as palette picks."""
    lightness, a, b = _srgb_to_lab(rgb)
    chroma = math.hypot(a, b)
    return chroma < 10 or lightness < 6 or (lightness > 93 and chroma < 16)


def _hex(rgb: tuple[int, int, int]) -> str:
    return "#%02x%02x%02x" % rgb


def _run_texts(path: Path) -> str:
    files = [path] if path.is_file() else [
        p for p in sorted(path.rglob("*"))
        if p.is_file() and p.suffix.lower() in SCAN_EXTENSIONS
        and not any(part in {"node_modules", ".git", "dist", "build", ".next"} for part in p.parts)
    ]
    chunks = []
    for f in files:
        if f.stat().st_size > 2_000_000:
            continue
        try:
            chunks.append(f.read_text(errors="ignore"))
        except OSError:
            continue
    return "\n".join(chunks)


def extract_defaults(text: str, top: int) -> dict:
    counts: dict[tuple[int, int, int], int] = {}
    for m in HEX_RE.finditer(text):
        h = m.group(1)
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h[:3])
        rgb = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        counts[rgb] = counts.get(rgb, 0) + 1
    for m in RGB_RE.finditer(text):
        rgb = tuple(min(255, int(v)) for v in m.groups())
        counts[rgb] = counts.get(rgb, 0) + 1
    for m in HSL_RE.finditer(text):
        h, s, l = float(m.group(1)) % 360 / 360, float(m.group(2)) / 100, float(m.group(3)) / 100
        rgb = tuple(round(c * 255) for c in colorsys.hls_to_rgb(h, min(l, 1), min(s, 1)))
        counts[rgb] = counts.get(rgb, 0) + 1
    # merge near-duplicates (tints written slightly differently) into the most frequent one
    chromatic = sorted(((n, c) for c, n in counts.items() if not _is_neutral(c)), reverse=True)
    merged: list[list] = []
    for n, c in chromatic:
        for group in merged:
            if _delta_e(group[1], c) < 6:
                group[0] += n
                break
        else:
            merged.append([n, c])
    merged.sort(key=lambda g: -g[0])
    palette = [g[1] for g in merged[:top]]

    fonts: dict[str, int] = {}
    def add_font(raw: str) -> None:
        for name in raw.split(","):
            name = name.strip().strip("'\"` ").lower()
            if not name or name.startswith("var(") or name.startswith("$") or name in GENERIC_FONTS:
                continue
            fonts[name] = fonts.get(name, 0) + 1
            return  # first real family only: the one that renders
    custom = dict(CUSTOM_PROP_RE.findall(text))  # --display: "Anton", sans-serif
    for m in FONT_FAMILY_RE.finditer(text):
        value = m.group(1)
        for _ in range(3):  # resolve var(--x) chains
            v = VAR_RE.match(value.strip())
            if not v or v.group(1) not in custom:
                break
            value = custom[v.group(1)]
        add_font(value)
    for m in FONT_JS_RE.finditer(text):
        add_font(m.group(1))
    for m in GFONTS_RE.finditer(text):
        for fam in re.findall(r"family=([^&:\"']+)", m.group(0)):
            add_font(fam.replace("+", " "))
    for m in NEXT_FONT_RE.finditer(text):
        for name in m.group(1).split(","):
            add_font(name.split(" as ")[0].strip().replace("_", " "))
    font_list = [f for f, _ in sorted(fonts.items(), key=lambda kv: -kv[1])][:2]
    return {"palette": palette, "fonts": font_list}


def _clusters(n: int, pairs: list[tuple[int, int]]) -> list[list[int]]:
    parent = list(range(n))
    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for a, b in pairs:
        parent[find(a)] = find(b)
    groups: dict[int, list[int]] = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    return [g for g in groups.values() if len(g) > 1]


def cmd_diverge(run_dir: Path, top: int, max_delta_e: float, min_shared: int, as_json: bool) -> int:
    run_dir = run_dir.resolve()
    if not run_dir.is_dir():
        sys.exit(f"Not a directory: {run_dir}")
    runs = [p for p in sorted(run_dir.iterdir(), key=lambda p: p.name)
            if not p.name.startswith(".") and (p.is_dir() or p.suffix.lower() in SCAN_EXTENSIONS)]
    if len(runs) < 2:
        sys.exit(f"Need at least 2 runs in {run_dir} (one folder or file per run).")
    found = [(r.name, extract_defaults(_run_texts(r), top)) for r in runs]

    palette_pairs, shared_colours = [], {}
    font_pairs, shared_fonts = [], {}
    for i in range(len(found)):
        for j in range(i + 1, len(found)):
            pa, pb = found[i][1]["palette"], found[j][1]["palette"]
            matches = []
            for c in pa:
                close = [d for d in pb if _delta_e(c, d) <= max_delta_e]
                if close:
                    matches.append((c, min(close, key=lambda d: _delta_e(c, d))))
            if pa and pb and len(matches) >= min(min_shared, len(pa), len(pb)):
                palette_pairs.append((i, j))
                shared_colours[(i, j)] = matches
            fa, fb = found[i][1]["fonts"], found[j][1]["fonts"]
            common = [f for f in fa if f in fb]
            if common:
                font_pairs.append((i, j))
                shared_fonts[(i, j)] = common

    def describe(shared):
        out = []
        for (a, b), items in sorted(shared.items()):
            out.append({"runs": [found[a][0], found[b][0]],
                        "shared": [f"{_hex(x[0])}~{_hex(x[1])}" if isinstance(x, tuple) else x
                                   for x in items]})
        return out

    report = {
        "runs": [{"run": name, "palette": [_hex(c) for c in d["palette"]], "fonts": d["fonts"]}
                 for name, d in found],
        "palette_convergence": describe(shared_colours),
        "font_convergence": describe(shared_fonts),
        "linked_runs": [[found[i][0] for i in g]
                        for g in _clusters(len(found), palette_pairs + font_pairs)],
    }
    converged = bool(report["palette_convergence"] or report["font_convergence"])
    report["converged"] = converged
    if as_json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Same-brief divergence: {len(found)} runs in {run_dir.name}")
        if len(found) < 4:
            print("(Run the same brief at least 4 times for this check to mean much.)")
        print()
        print("| Run | Top colours | Fonts |")
        print("|-----|-------------|-------|")
        for r in report["runs"]:
            print(f"| {r['run']} | {' '.join(r['palette']) or '(none found)'} | {', '.join(r['fonts']) or '(none found)'} |")
        print()
        for label, key in (("palette", "palette_convergence"), ("font", "font_convergence")):
            for c in report[key]:
                print(f"CONVERGED ({label}): {' and '.join(c['runs'])} share {', '.join(c['shared'])}")
        for g in report["linked_runs"]:
            print(f"Linked by shared defaults: {len(g)} of {len(found)} runs ({', '.join(g)})")
        if converged:
            print()
            print("Runs that land on the same palette or face without being told to are defaults, not choices.")
            print("Find the rule (or missing rule) that let them through and make the skill ask for, or derive, the choice.")
        else:
            print("No two runs share a palette or primary face.")
    return 1 if converged else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List eval ids and prompt summaries for a skill")
    p_list.add_argument("skill")

    p_prompt = sub.add_parser("prompt", help="Print full prompts, expected output, and assertions")
    p_prompt.add_argument("skill")
    p_prompt.add_argument("ids", nargs="*", help="Eval ids to print (default: all)")

    p_template = sub.add_parser("template", help="Print the PR results table for the chosen evals")
    p_template.add_argument("skill")
    p_template.add_argument("ids", nargs="*", help="Eval ids to include (default: all)")

    p_blind = sub.add_parser(
        "blind",
        help="Shuffle no-skill/previous/candidate outputs into unlabeled A/B/C files",
    )
    p_blind.add_argument("run_dir", type=Path)
    p_blind.add_argument(
        "--force",
        action="store_true",
        help="Overwrite an existing blind/ folder and KEY.md",
    )

    p_div = sub.add_parser(
        "diverge",
        help="Flag runs of one undirected brief that converged on the same colours or fonts",
    )
    p_div.add_argument("run_dir", type=Path, help="Folder with one subfolder (or file) per run")
    p_div.add_argument("--top", type=int, default=3, help="Chromatic colours kept per run (default 3)")
    p_div.add_argument("--max-delta-e", type=float, default=12.0,
                       help="Colours closer than this CIELAB distance count as the same (default 12)")
    p_div.add_argument("--min-shared", type=int, default=2,
                       help="Shared top colours that make two palettes converge (default 2)")
    p_div.add_argument("--json", action="store_true", help="Print the report as JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "blind":
        return cmd_blind(args.run_dir, args.force)
    if args.command == "diverge":
        return cmd_diverge(args.run_dir, args.top, args.max_delta_e, args.min_shared, args.json)
    root = repo_root()
    if args.command == "list":
        return cmd_list(root, args.skill)
    ids = args.ids or None
    if args.command == "prompt":
        return cmd_prompt(root, args.skill, ids)
    if args.command == "template":
        return cmd_template(root, args.skill, ids)
    parser.error(f"unknown command {args.command}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
