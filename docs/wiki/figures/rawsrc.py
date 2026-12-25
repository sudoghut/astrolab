"""Helpers for the "where the numbers come from" figures: find a raw file in the study cache, turn pixels
into an embedded picture, and quote raw text.

The raw files (camera frames, scans, catalogue records) are fetched by the studies through ctx.http and
kept in the astrolab cache (astrolab.config.cache_dir()). These figures only read that cache: run the
study first. They never download anything themselves, except where a script says so in its docstring.
"""
from __future__ import annotations

import base64
import io
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from astrolab import config  # noqa: E402


def cached(url_part: str) -> Path:
    """The cached payload whose request URL contains url_part (exactly one must match)."""
    hits = []
    for meta in config.cache_dir().glob("*/*.json"):
        if meta.name.endswith(".payload.json"):
            continue
        try:
            req = json.loads(meta.read_text(encoding="utf-8"))["provenance"]["request"]
        except Exception:
            continue
        if url_part in req:
            stem = meta.with_suffix("")
            pay = [p for p in meta.parent.glob(stem.name + ".*") if p != meta]
            if pay:
                hits.append((req, pay[0]))
    if len(hits) != 1:
        raise SystemExit(f"{len(hits)} cached files match {url_part!r}; run the study first")
    return hits[0][1]


def request_of(url_part: str) -> str:
    for meta in config.cache_dir().glob("*/*.json"):
        if meta.name.endswith(".payload.json"):
            continue
        try:
            req = json.loads(meta.read_text(encoding="utf-8"))["provenance"]["request"]
        except Exception:
            continue
        if url_part in req:
            return req
    raise SystemExit(f"no cached request matches {url_part!r}")


def stretch(img, lo_pct=1.0, hi_pct=99.7, soft=8.0):
    """Display stretch for a raw frame: clip at percentiles, then asinh. Returns 0..1 floats."""
    img = np.asarray(img, float)
    lo, hi = np.percentile(img, [lo_pct, hi_pct])
    x = np.clip((img - lo) / max(hi - lo, 1e-9), 0, 1)
    return np.arcsinh(soft * x) / np.arcsinh(soft)


def data_uri(arr01, size=None, fmt="JPEG", quality=82, nearest=False) -> str:
    """0..1 greyscale array -> data: URI (JPEG or PNG), resized to size=(w, h) if given."""
    from PIL import Image
    im = Image.fromarray((np.clip(arr01, 0, 1) * 255).astype(np.uint8), mode="L")
    if size:
        im = im.resize(size, Image.NEAREST if nearest else Image.LANCZOS)
    buf = io.BytesIO()
    if fmt == "JPEG":
        im.save(buf, "JPEG", quality=quality, optimize=True, progressive=True)
        mime = "image/jpeg"
    else:
        im.save(buf, "PNG", optimize=True)
        mime = "image/png"
    return f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode()


def image(x, y, w, h, uri, pixelated=False, extra="") -> str:
    r = ' style="image-rendering:pixelated"' if pixelated else ""
    return (f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="{uri}" '
            f'preserveAspectRatio="none"{r}{extra}/>')
