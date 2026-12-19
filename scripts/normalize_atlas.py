#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Constructivist Medical Atlas — Universal Post-Processing & Optical Normalization Script
Handles single images or entire folders of AI-generated medical constructivist emblems:
1. Auto-detects background type:
   - Native transparent RGBA PNG -> preserves lossless alpha;
   - Pure black opaque RGB/JPG -> edge-decontaminated alpha extraction (zero dark fringe, preserves exterior drafting hairlines);
   - Pure white opaque RGB/JPG -> corner flood-fill alpha extraction (protects warm-sand/ivory interior facets!).
2. Measures the solid organ body bounding box (ignoring 1-2px exterior compass hairlines) and optically centers/scales
   all emblems to a uniform visual weight on a clean square transparent canvas (default 420x420).
3. Exports crisp WebP and/or PNG + optional light/dark dual-backdrop QA contact sheet.

Usage:
  python normalize_atlas.py --input raw_organ.png --output out_dir/
  python normalize_atlas.py --input raw_dir/ --output out_dir/ --size 420 --fill 0.80 --format both --qa
"""

import argparse
from collections import deque
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

SUPPORTED_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def detect_bg_mode(im: Image.Image) -> str:
    """Detect whether image already has genuine alpha, or has a solid black / solid white background."""
    if im.mode in ("RGBA", "LA"):
        a = np.array(im.convert("RGBA"))[:, :, 3]
        if (a < 20).mean() > 0.08:
            return "rgba"
    rgb = np.array(im.convert("RGB"))
    corners = np.array([rgb[0, 0], rgb[0, -1], rgb[-1, 0], rgb[-1, -1]], dtype=np.float32)
    if corners.max() <= 18:
        return "black"
    if corners.min() >= 238:
        return "white"
    return "rgba"


def decontaminate_edges(arr: np.ndarray, body: np.ndarray, steps: int = 3) -> np.ndarray:
    """Propagate interior solid RGB outward into anti-aliased edge ring to eliminate dark/white fringes."""
    fill_rgb = arr.copy()
    valid = body.copy()
    for _ in range(steps):
        acc = np.zeros_like(fill_rgb)
        cnt = np.zeros(valid.shape, dtype=np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == 0 and dx == 0:
                    continue
                sv = np.roll(np.roll(valid, dy, axis=0), dx, axis=1)
                sc = np.roll(np.roll(fill_rgb, dy, axis=0), dx, axis=1)
                acc += sc * sv[:, :, None]
                cnt += sv.astype(np.float32)
        upd = (~valid) & (cnt > 0)
        fill_rgb[upd] = acc[upd] / cnt[upd, None]
        valid = valid | upd
    return fill_rgb


def matte_from_black(im: Image.Image) -> Image.Image:
    """Extract crisp alpha from pure-black flattened artwork while keeping fissures & subtle drafting hairlines."""
    arr = np.array(im.convert("RGB"), dtype=np.float32)
    maxc = arr.max(axis=2)

    raw_mask = Image.fromarray((maxc >= 44).astype(np.uint8) * 255, "L")
    opened = raw_mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    body = (np.array(opened) > 127) & (maxc >= 38)

    dilated = np.array(Image.fromarray(body.astype(np.uint8) * 255, "L").filter(ImageFilter.MaxFilter(5))) > 127
    aa_ring = dilated & (~body)
    fill_rgb = decontaminate_edges(arr, body, steps=3)

    out_rgb = np.zeros_like(arr)
    out_a = np.zeros(maxc.shape, dtype=np.float32)

    out_rgb[body] = arr[body]
    out_a[body] = 255.0

    ring_a = np.clip((maxc - 10.0) / 34.0, 0.0, 1.0) * 255.0
    out_rgb[aa_ring] = fill_rgb[aa_ring]
    out_a[aa_ring] = ring_a[aa_ring]

    far_out = ~(np.array(Image.fromarray(body.astype(np.uint8) * 255, "L").filter(ImageFilter.MaxFilter(9))) > 127)
    hair_mask = far_out & (maxc >= 11.0)
    hair_a = np.clip((maxc - 10.0) / 28.0, 0.0, 1.0) * 110.0
    out_rgb[hair_mask] = np.array([104.0, 115.0, 126.0])
    out_a[hair_mask] = hair_a[hair_mask]

    rgba = np.dstack([np.clip(out_rgb, 0, 255), np.clip(out_a, 0, 255)]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def matte_from_white(im: Image.Image) -> Image.Image:
    """Exterior flood-fill + enclosed pure-white pocket removal, protecting warm-sand facets & thin fissures."""
    arr = np.array(im.convert("RGB"), dtype=np.float32)
    h, w, _ = arr.shape
    minc = arr.min(axis=2)
    maxc = arr.max(axis=2)
    chroma = maxc - minc

    # Pure achromatic near-white: background & enclosed empty pockets trapped inside closed compass rings/domes.
    # Warm-sand / ivory mineral facets (#E4D0A3, #DFD4C2, #ECE2CA, #E8E1D2) remain safely colored/protected.
    is_pure_white = (minc >= 238) & (chroma <= 12)

    bg = np.zeros((h, w), dtype=bool)
    visited = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if is_pure_white[y, x] and not visited[y, x]:
                visited[y, x] = True
                bg[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if is_pure_white[y, x] and not visited[y, x]:
                visited[y, x] = True
                bg[y, x] = True
                q.append((y, x))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_pure_white[ny, nx]:
                visited[ny, nx] = True
                bg[ny, nx] = True
                q.append((ny, nx))

    # Remove enclosed pure-white pockets (>= 60 px) trapped inside closed compass arcs, incubator domes, or vessel arches
    ys, xs = np.where(is_pure_white & (~visited))
    for sy, sx in zip(ys.tolist(), xs.tolist()):
        if visited[sy, sx]:
            continue
        comp = []
        visited[sy, sx] = True
        cq = deque([(sy, sx)])
        while cq:
            cy, cx = cq.popleft()
            comp.append((cy, cx))
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_pure_white[ny, nx]:
                    visited[ny, nx] = True
                    cq.append((ny, nx))
        if len(comp) >= 60:
            for cy, cx in comp:
                bg[cy, cx] = True

    body = ~bg
    # Smooth 2px anti-alias boundary around exterior & interior pocket edges
    eroded = np.array(Image.fromarray(body.astype(np.uint8) * 255, "L").filter(ImageFilter.MinFilter(3))) > 127
    aa_ring = body & (~eroded)
    fill_rgb = decontaminate_edges(arr, eroded, steps=3)

    out_rgb = arr.copy()
    out_a = np.where(body, 255.0, 0.0)
    rim_a = np.clip((248.0 - minc) / 38.0, 0.0, 1.0) * 255.0
    out_rgb[aa_ring] = fill_rgb[aa_ring]
    out_a[aa_ring] = np.minimum(out_a[aa_ring], rim_a[aa_ring])

    rgba = np.dstack([np.clip(out_rgb, 0, 255), np.clip(out_a, 0, 255)]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def to_transparent_rgba(im: Image.Image) -> tuple[Image.Image, str]:
    mode = detect_bg_mode(im)
    if mode == "black":
        return matte_from_black(im), "black->rgba"
    if mode == "white":
        return matte_from_white(im), "white->rgba"
    return im.convert("RGBA"), "native-rgba"


def measure_solid_body_bbox(rgba: Image.Image) -> tuple[int, int, int, int]:
    """Filter out 1-2px exterior drafting hairlines so optical scaling matches the solid organ mass."""
    alpha = np.array(rgba)[:, :, 3]
    k = 7 if max(rgba.size) > 700 else 5
    mask = Image.fromarray((alpha >= 170).astype(np.uint8) * 255, "L")
    opened = mask.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k))
    solid = np.array(opened) > 127
    ys, xs = np.where(solid)
    if len(xs) == 0:
        ys, xs = np.where(alpha > 20)
        if len(xs) == 0:
            return (0, 0, rgba.width, rgba.height)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def normalize_organ(rgba: Image.Image, canvas_size: int, target_fill: float) -> Image.Image:
    x0, y0, x1, y1 = measure_solid_body_bbox(rgba)
    bw, bh = max(1, x1 - x0), max(1, y1 - y0)
    bcx, bcy = (x0 + x1) / 2.0, (y0 + y1) / 2.0

    scale = (canvas_size * target_fill) / max(bw, bh)
    new_w = max(1, int(round(rgba.width * scale)))
    new_h = max(1, int(round(rgba.height * scale)))
    resized = rgba.resize((new_w, new_h), Image.Resampling.LANCZOS)

    paste_x = int(round(canvas_size / 2.0 - bcx * scale))
    paste_y = int(round(canvas_size / 2.0 - bcy * scale))

    canvas = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    canvas.alpha_composite(resized, (paste_x, paste_y))
    return canvas


def build_qa_sheet(results: list[tuple[str, Image.Image]], out_path: Path) -> None:
    """Render side-by-side light (#FCFBF8) and dark (#1A1D23) QA preview sheet."""
    tile = 220
    pad = 12
    n = len(results)
    qa = Image.new("RGB", (tile * 2 + pad * 3, n * (tile + pad) + pad), (235, 232, 226))
    for i, (_, im) in enumerate(results):
        t = im.copy()
        t.thumbnail((tile - 16, tile - 16), Image.Resampling.LANCZOS)
        y = pad + i * (tile + pad)
        for col, bg_rgb in enumerate([(252, 251, 248), (26, 29, 35)]):
            cell = Image.new("RGBA", (tile, tile), bg_rgb + (255,))
            cell.alpha_composite(t, ((tile - t.width) // 2, (tile - t.height) // 2))
            qa.paste(cell.convert("RGB"), (pad + col * (tile + pad), y))
    qa.save(out_path, optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize constructivist medical atlas emblems to uniform transparent assets.")
    parser.add_argument("--input", required=True, help="Single image file or directory of raw images")
    parser.add_argument("--output", required=True, help="Output directory")
    parser.add_argument("--size", type=int, default=420, help="Square canvas size in px (default: 420)")
    parser.add_argument("--fill", type=float, default=0.80, help="Solid organ body fill ratio (default: 0.80)")
    parser.add_argument("--format", choices=["webp", "png", "both"], default="both", help="Output format")
    parser.add_argument("--qa", action="store_true", help="Also write a light/dark dual-backdrop QA contact sheet")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    files = [in_path] if in_path.is_file() else sorted(
        p for p in in_path.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED_EXTS
    )
    if not files:
        raise SystemExit(f"No supported images found in {in_path}")

    processed = []
    for f in files:
        im = Image.open(f)
        rgba, mode_tag = to_transparent_rgba(im)
        norm = normalize_organ(rgba, args.size, args.fill)
        stem = f.stem
        saved_info = []
        if args.format in ("webp", "both"):
            wp = out_dir / f"{stem}.webp"
            norm.save(wp, format="WEBP", quality=88, method=6)
            saved_info.append(f"{wp.name} ({wp.stat().st_size / 1024:.1f} KB)")
        if args.format in ("png", "both"):
            pp = out_dir / f"{stem}.png"
            norm.save(pp, format="PNG", optimize=True)
            saved_info.append(f"{pp.name} ({pp.stat().st_size / 1024:.1f} KB)")
        processed.append((stem, norm))
        print(f"[OK] {f.name:28s} | {mode_tag:11s} -> " + " + ".join(saved_info))

    if args.qa:
        qa_path = out_dir / "qa_light_dark_check.png"
        build_qa_sheet(processed, qa_path)
        print(f"[QA] Dual-backdrop preview written: {qa_path}")


if __name__ == "__main__":
    main()
