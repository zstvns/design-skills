#!/usr/bin/env node
// Copyright 2026 Google LLC
// SPDX-License-Identifier: Apache-2.0
//
// Adapted from the `check-contrast` subcommand of
// google-gemini/demolab skills/nano-banana-parallax/scripts/layer_pipeline.mjs
// (https://github.com/google-gemini/demolab, Apache-2.0; full license text in
// ./LICENSE-Apache-2.0.txt next to this file).
//
// Modified for the design-skills `web-design` skill, 2026-12-10:
//   - extracted the pixel-contrast audit into a standalone script (no image
//     generation, no Gemini SDK; `sharp` is the only dependency);
//   - added `--json` output and a per-box `viewport` label;
//   - added the threshold report in the summary line;
//   - otherwise the measurement logic (median, worst 15 %, 3x2 sub-cells,
//     bottom-30 % last-line band, background luminance spread) is unchanged.
/**
 * Measures WCAG 2.1 contrast of text drawn over imagery, from a screenshot.
 *
 * For each text box it reads the rendered pixels behind the glyphs and checks:
 *   - median contrast       >= 4.5:1 body text, >= 3:1 large text (>= 24px, or >= 18.66px bold)
 *   - worst 15 % of pixels  >= 0.85 x that floor
 *   - weakest sub-cell      >= 0.85 x the floor (3x2 grid; 2x2 for boxes under 90px wide)
 *   - last-line band        bottom 30 % of the box, 20th percentile >= 0.85 x the floor
 *   - background spread     luminance std <= 0.20 (flags boxes that cross a horizon or busy edge)
 * Exits 1 if any box fails.
 *
 * Usage:
 *   node check-text-contrast.mjs --image shot.png --boxes boxes.json
 *   node check-text-contrast.mjs --image shot.png --region "Hero h1|#f4efe6|120,180,980,330|72|700"
 *
 * boxes.json: [{ "label", "color", "fontSize", "fontWeight", "x0", "y0", "x1", "y1" }, ...]
 *   or { "boxes": [...] }. Coordinates are screenshot pixels (CSS px x device scale),
 *   or 0-1 fractions of the image. `allowBusyBg: true` on a box skips the spread check
 *   for that box only (e.g. a cover title deliberately tucked behind a foreground layer).
 *
 * Install once:  npm install sharp   (in this folder or the project)
 */

import fsp from 'node:fs/promises';
import path from 'node:path';
import process from 'node:process';
import { parseArgs } from 'node:util';

let sharp;
try {
  sharp = (await import('sharp')).default;
} catch {
  console.error('This script needs `sharp`. Run `npm install sharp` in this folder or your project.');
  process.exit(2);
}

const WEIGHT_MAP = { normal: 400, bold: 700, bolder: 700, lighter: 300 };
const HEX_RE = /^#([0-9a-f]{3}|[0-9a-f]{4}|[0-9a-f]{6}|[0-9a-f]{8})$/i;
const RGB_RE =
  /^rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)(?:\s*,\s*([\d.]+))?\s*\)$/i;

const LIN_LUT = Float64Array.from({ length: 256 }, (_, i) => {
  const c = i / 255;
  return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
});
const rgbLuma = (r, g, b) => 0.2126 * LIN_LUT[r] + 0.7152 * LIN_LUT[g] + 0.0722 * LIN_LUT[b];
const wcagRatio = (l1, l2) => (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);

function parseNum(raw, label, lo = -Infinity, hi = Infinity, gt = false) {
  const s = String(raw ?? '').trim();
  const n = s ? Number(s) : NaN;
  if (!Number.isFinite(n) || (gt ? n <= lo : n < lo) || n > hi) {
    throw new Error(`Invalid ${label}: "${raw}".`);
  }
  return n;
}

function parseCssColor(raw) {
  const text = String(raw ?? '').trim();
  const hexM = HEX_RE.exec(text);
  if (hexM) {
    let h = hexM[1];
    if (h.length <= 4) h = h.replace(/(.)/g, '$1$1');
    return [
      parseInt(h.slice(0, 2), 16),
      parseInt(h.slice(2, 4), 16),
      parseInt(h.slice(4, 6), 16),
      h.length === 8 ? parseInt(h.slice(6, 8), 16) / 255 : 1,
    ];
  }
  const m = RGB_RE.exec(text);
  if (m) {
    const ch = [m[1], m[2], m[3]].map((v) =>
      Math.round(parseNum(v, `RGB channel in "${raw}"`, 0, 255))
    );
    const a = m[4] !== undefined ? parseNum(m[4], `alpha in "${raw}"`, 0, 1) : 1;
    return [...ch, a];
  }
  throw new Error(`Unsupported color format: ${JSON.stringify(raw)} (use #hex or rgb()/rgba())`);
}

function percentileSorted(arr, q) {
  if (arr.length <= 1) return arr[0] ?? 0;
  const idx = (q / 100) * (arr.length - 1);
  const lo = Math.floor(idx);
  const hi = Math.ceil(idx);
  return lo === hi ? arr[lo] : arr[lo] + (idx - lo) * (arr[hi] - arr[lo]);
}

function resolveBoxPixels(region, imgW, imgH) {
  const norm = (vals) => Math.max(...vals.map(Math.abs)) <= 1.05;
  let x0, y0, x1, y1;
  if ('x0' in region && 'y0' in region && 'x1' in region && 'y1' in region) {
    [x0, y0, x1, y1] = ['x0', 'y0', 'x1', 'y1'].map((k) => parseNum(region[k], k));
    if (norm([x0, y0, x1, y1])) { x0 *= imgW; x1 *= imgW; y0 *= imgH; y1 *= imgH; }
  } else {
    let [x, y, w, h] = ['x', 'y', 'w', 'h'].map((k) => parseNum(region[k], k));
    if (norm([x, y, w, h])) { x *= imgW; w *= imgW; y *= imgH; h *= imgH; }
    x0 = x; y0 = y; x1 = x + w; y1 = y + h;
  }
  const ix0 = Math.max(0, Math.min(imgW - 2, Math.round(x0)));
  const iy0 = Math.max(0, Math.min(imgH - 2, Math.round(y0)));
  return [
    ix0,
    iy0,
    Math.max(ix0 + 2, Math.min(imgW, Math.round(x1))),
    Math.max(iy0 + 2, Math.min(imgH, Math.round(y1))),
  ];
}

// Background statistics for one patch. Pixels close to the (rendered) text colour are
// treated as glyph strokes and masked out, so the ratios describe what sits behind the text.
function patchBgStats(rgb, imgW, x0, y0, x1, y1, fgRgb, fgAlpha, fgLuma) {
  const [fr, fg, fb] = fgRgb;
  const threshSq = 38 * 38;
  const w = x1 - x0;
  const total = (y1 - y0) * w;
  const translucent = fgAlpha < 0.999;

  let [mr, mg, mb] = fgRgb;
  if (translucent && total > 0) {
    const step = Math.max(1, Math.floor(total / 256));
    const sr = [], sg = [], sb = [];
    for (let p = 0; p < total; p += step) {
      const i = ((y0 + Math.floor(p / w)) * imgW + x0 + (p % w)) * 3;
      sr.push(rgb[i]); sg.push(rgb[i + 1]); sb.push(rgb[i + 2]);
    }
    const med = (a) => a.sort((x, y) => x - y)[a.length >> 1];
    mr = fgAlpha * fr + (1 - fgAlpha) * med(sr);
    mg = fgAlpha * fg + (1 - fgAlpha) * med(sg);
    mb = fgAlpha * fb + (1 - fgAlpha) * med(sb);
  }

  let bgCount = 0;
  for (let y = y0; y < y1; y++) {
    for (let x = x0; x < x1; x++) {
      const i = (y * imgW + x) * 3;
      const dr = rgb[i] - mr, dg = rgb[i + 1] - mg, db = rgb[i + 2] - mb;
      if (dr * dr + dg * dg + db * db > threshSq) bgCount++;
    }
  }

  const useAll = bgCount < Math.max(20, Math.floor(0.45 * total));
  const count = useAll ? total : bgCount;
  const ratios = new Float64Array(count);
  const lumas = new Float64Array(count);
  const rs = new Uint8Array(count);
  const gs = new Uint8Array(count);
  const bs = new Uint8Array(count);

  let k = 0;
  for (let y = y0; y < y1; y++) {
    for (let x = x0; x < x1; x++) {
      const i = (y * imgW + x) * 3;
      const r = rgb[i], g = rgb[i + 1], b = rgb[i + 2];
      const dr = r - mr, dg = g - mg, db = b - mb;
      if (!useAll && dr * dr + dg * dg + db * db <= threshSq) continue;
      const bgLuma = rgbLuma(r, g, b);
      const effFgLuma = translucent
        ? rgbLuma(
            Math.round(fgAlpha * fr + (1 - fgAlpha) * r),
            Math.round(fgAlpha * fg + (1 - fgAlpha) * g),
            Math.round(fgAlpha * fb + (1 - fgAlpha) * b)
          )
        : fgLuma;
      lumas[k] = bgLuma;
      ratios[k] = wcagRatio(effFgLuma, bgLuma);
      rs[k] = r; gs[k] = g; bs[k] = b;
      k++;
    }
  }

  ratios.sort(); rs.sort(); gs.sort(); bs.sort();
  let sum = 0;
  for (let i = 0; i < count; i++) sum += lumas[i];
  const mean = count ? sum / count : 0;
  let sq = 0;
  for (let i = 0; i < count; i++) sq += (lumas[i] - mean) ** 2;

  return {
    ratios,
    std: count ? Math.sqrt(sq / count) : 0,
    medBgRgb: [rs, gs, bs].map((c) => Math.round(percentileSorted(c, 50))),
  };
}

export async function checkTextContrast(
  imagePath,
  regions,
  { minRatioOverride = null, worstFactor = 0.85, maxLumaStd = 0.2, allowBusyBg = false, quiet = false } = {}
) {
  if (minRatioOverride !== null && minRatioOverride !== undefined) {
    minRatioOverride = parseNum(minRatioOverride, '--min-ratio', 0, Infinity, true);
  }
  maxLumaStd = parseNum(maxLumaStd, '--max-luma-std', 0, 1);
  const log = quiet ? () => {} : console.log;

  const { data, info } = await sharp(imagePath).removeAlpha().raw().toBuffer({ resolveWithObject: true });
  const { width: imgW, height: imgH } = info;
  log(`Text-over-imagery contrast on ${path.basename(imagePath)} (${imgW}x${imgH}):`);

  let allPassed = true;
  const results = [];

  for (const region of regions) {
    const label = String(region.label || 'text');
    const [fr, fg, fb, fgAlpha] = parseCssColor(region.color);
    const fgRgb = [fr, fg, fb];
    const fontSize = region.fontSize != null && region.fontSize !== ''
      ? parseNum(String(region.fontSize).trim().replace(/px$/i, ''), 'fontSize', 0, Infinity, true)
      : 16;
    const rawW = String(region.fontWeight ?? 400).trim().toLowerCase();
    const fontWeight = Object.hasOwn(WEIGHT_MAP, rawW)
      ? WEIGHT_MAP[rawW]
      : Math.round(parseNum(rawW, 'fontWeight', 1, 1000));
    const isLarge = fontSize >= 24 || (fontSize >= 18.66 && fontWeight >= 700);
    const reqRatio =
      minRatioOverride ??
      (region.minRatio != null
        ? parseNum(region.minRatio, `${label}.minRatio`, 0, Infinity, true)
        : isLarge ? 3.0 : 4.5);
    const reqWorst = reqRatio * worstFactor;

    const [x0, y0, x1, y1] = resolveBoxPixels(region, imgW, imgH);
    const fgLuma = rgbLuma(fr, fg, fb);
    const main = patchBgStats(data, imgW, x0, y0, x1, y1, fgRgb, fgAlpha, fgLuma);
    const medRatio = percentileSorted(main.ratios, 50);
    const worstP15 = percentileSorted(main.ratios, 15);
    const bgStd = main.std;

    const boxW = x1 - x0;
    const boxH = y1 - y0;
    const botY0 = Math.max(y0, Math.min(y1 - 2, y0 + Math.round(boxH * 0.7)));
    const bot = patchBgStats(data, imgW, x0, botY0, x1, y1, fgRgb, fgAlpha, fgLuma);
    const lastLineMed = percentileSorted(bot.ratios, 50);
    const lastLineP20 = percentileSorted(bot.ratios, 20);

    let worstCellMed = medRatio;
    if (boxW >= 30 && boxH >= 16) {
      const cols = boxW >= 90 ? 3 : 2;
      for (let r = 0; r < 2; r++) {
        const cy0 = y0 + Math.round((boxH * r) / 2);
        const cy1 = y0 + Math.round((boxH * (r + 1)) / 2);
        for (let c = 0; c < cols; c++) {
          const cx0 = x0 + Math.round((boxW * c) / cols);
          const cx1 = x0 + Math.round((boxW * (c + 1)) / cols);
          if (cx1 > cx0 && cy1 > cy0) {
            const cell = patchBgStats(data, imgW, cx0, cy0, cx1, cy1, fgRgb, fgAlpha, fgLuma);
            worstCellMed = Math.min(worstCellMed, percentileSorted(cell.ratios, 50));
          }
        }
      }
    }

    const reasons = [];
    if (medRatio < reqRatio) reasons.push(`median ${medRatio.toFixed(2)}:1 < ${reqRatio.toFixed(2)}:1`);
    if (worstP15 < reqWorst) reasons.push(`worst-15% ${worstP15.toFixed(2)}:1 < ${reqWorst.toFixed(2)}:1`);
    if (worstCellMed < reqWorst) {
      reasons.push(`weakest cell ${worstCellMed.toFixed(2)}:1 < ${reqWorst.toFixed(2)}:1`);
    }
    if (lastLineP20 < reqWorst) {
      reasons.push(`last-line band ${lastLineP20.toFixed(2)}:1 < ${reqWorst.toFixed(2)}:1`);
    }
    if (!(allowBusyBg || region.allowBusyBg) && bgStd > maxLumaStd) {
      reasons.push(`busy background (luminance std ${bgStd.toFixed(2)} > ${maxLumaStd.toFixed(2)})`);
    }

    const passed = reasons.length === 0;
    results.push({
      label, viewport: region.viewport ?? null, passed, box: [x0, y0, x1, y1], required: reqRatio,
      median: +medRatio.toFixed(2), worst15: +worstP15.toFixed(2), weakestCell: +worstCellMed.toFixed(2),
      lastLineMedian: +lastLineMed.toFixed(2), lastLineP20: +lastLineP20.toFixed(2),
      bgStd: +bgStd.toFixed(3), medianBg: main.medBgRgb, reasons,
    });
    const metrics =
      `median=${medRatio.toFixed(2)} worst15=${worstP15.toFixed(2)} cell=${worstCellMed.toFixed(2)} ` +
      `lastline=${lastLineMed.toFixed(2)}(p20 ${lastLineP20.toFixed(2)}) std=${bgStd.toFixed(2)}`;
    if (!passed) {
      allPassed = false;
      log(`  [FAIL] ${label} (${Math.round(fontSize)}px, need ${reqRatio}:1, box ${x0},${y0}..${x1},${y1}, ` +
        `bg median rgb(${main.medBgRgb.join(', ')})): ${metrics} -> ${reasons.join('; ')}`);
    } else {
      log(`  [PASS] ${label} (${Math.round(fontSize)}px, need ${reqRatio}:1): ${metrics}`);
    }
  }

  log(allPassed ? 'PASSED.' : 'FAILED. Fix in order: move the copy or redo the plate, then focus blur, then a feathered radial veil; text-shadow last.');
  return { passed: allPassed, results };
}

async function main() {
  const { values } = parseArgs({
    options: {
      help: { type: 'boolean', short: 'h' },
      image: { type: 'string' },
      boxes: { type: 'string', multiple: true },
      region: { type: 'string', multiple: true },
      'min-ratio': { type: 'string' },
      'max-luma-std': { type: 'string' },
      'allow-busy-bg': { type: 'boolean' },
      json: { type: 'boolean' },
    },
    strict: true,
  });
  if (values.help || !values.image) {
    console.log(`Usage: node check-text-contrast.mjs --image <png> [--boxes <json>]... [--region "label|#hex|x0,y0,x1,y1[|fontPx[|weight]]"]...
       [--min-ratio <n>] [--max-luma-std <0-1>] [--allow-busy-bg] [--json]`);
    process.exit(values.help ? 0 : 2);
  }
  const regions = [];
  for (const boxPath of values.boxes || []) {
    const payload = JSON.parse(await fsp.readFile(boxPath, 'utf8'));
    const list = Array.isArray(payload?.boxes) ? payload.boxes : Array.isArray(payload) ? payload : null;
    if (!list) throw new Error(`Unsupported JSON structure in ${boxPath}`);
    regions.push(...list);
  }
  for (const spec of values.region || []) {
    const parts = spec.split('|').map((p) => p.trim());
    if (parts.length < 3) throw new Error("Region format: 'label|color|x0,y0,x1,y1[|fontSize[|fontWeight]]'");
    const coords = parts[2].split(',').map((v) => parseNum(v, 'region coordinate'));
    if (coords.length !== 4) throw new Error(`Expected 4 coordinates in ${JSON.stringify(parts[2])}`);
    regions.push({
      label: parts[0], color: parts[1],
      x0: coords[0], y0: coords[1], x1: coords[2], y1: coords[3],
      ...(parts[3] ? { fontSize: parts[3] } : {}),
      ...(parts[4] ? { fontWeight: parts[4] } : {}),
    });
  }
  if (regions.length === 0) throw new Error('Provide at least one --boxes JSON file or --region spec.');
  const { passed, results } = await checkTextContrast(values.image, regions, {
    minRatioOverride: values['min-ratio'] ?? null,
    maxLumaStd: values['max-luma-std'] ?? 0.2,
    allowBusyBg: Boolean(values['allow-busy-bg']),
    quiet: Boolean(values.json),
  });
  if (values.json) console.log(JSON.stringify({ image: values.image, passed, results }, null, 2));
  if (!passed) process.exit(1);
}

import { fileURLToPath } from 'node:url';
import fs from 'node:fs';
const realpathSafe = (p) => { try { return fs.realpathSync(p); } catch { return path.resolve(p); } };
if (process.argv[1] && realpathSafe(process.argv[1]) === realpathSafe(fileURLToPath(import.meta.url))) {
  main().catch((err) => {
    console.error(`Error: ${err.message}`);
    process.exit(2);
  });
}
