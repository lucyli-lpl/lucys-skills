#!/usr/bin/env python3
"""Cut a solid-background chibi illustration out to a transparent PNG.

Flood-fills the background from the image edges, uses the isnet-anime model to
decide which enclosed pockets (gaps between hair strands, beside the neck) are
background, softens the edges and removes the white fringe.

Setup:
    pip install "rembg[cpu]" scipy pillow numpy
    mkdir -p ~/.u2net && curl -sSL -o ~/.u2net/isnet-anime.onnx \
      https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-anime.onnx

Usage:
    python cutout.py input.png output.png [--main-only] [--flip]

    --main-only  keep only the largest connected shape (drops motion marks,
                 floating bubbles and cards around the character)
    --flip       mirror horizontally, to keep one facing direction per series
"""
import argparse

import numpy as np
from PIL import Image
from rembg import new_session, remove
from scipy import ndimage

_session = None


def cut(src, keep=None):
    global _session
    if _session is None:
        _session = new_session("isnet-anime")
    pil = Image.open(src).convert("RGB")
    im = np.asarray(pil).astype(float)
    ai = np.asarray(remove(pil, session=_session, only_mask=True)).astype(float) / 255

    edge = np.concatenate([im[:5].reshape(-1, 3), im[-5:].reshape(-1, 3),
                           im[:, :5].reshape(-1, 3), im[:, -5:].reshape(-1, 3)])
    bg = np.median(edge, axis=0)
    d = np.sqrt(((im - bg) ** 2).sum(-1))

    lab, n = ndimage.label(d < 40)
    bg_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    means = ndimage.mean(ai, lab, range(1, n + 1))
    sizes = ndimage.sum(np.ones_like(d), lab, range(1, n + 1))
    for i in range(1, n + 1):
        if means[i - 1] < 0.35 and sizes[i - 1] > 40:  # enclosed background pockets
            bg_labels.add(i)
    bgm = np.isin(lab, list(bg_labels))
    if keep is not None:  # restore areas that leaked through gaps in the outline
        bgm &= ~keep

    band = ndimage.binary_dilation(bgm, iterations=2) & ~bgm
    alpha = np.where(bgm, 0.0, 255.0)
    alpha[band] = (np.clip((d - 8) / 82, 0, 1) * 255)[band]
    rgb = im.copy()
    af = (alpha / 255)[..., None]
    m = band & (alpha > 0)
    rgb[m] = np.clip((im[m] - (1 - af[m]) * bg) / af[m], 0, 255)  # remove white fringe
    return np.dstack([rgb, alpha]).astype(np.uint8)


def largest(o):
    op = o[..., 3] > 0
    lab, n = ndimage.label(op)
    s = ndimage.sum(op, lab, range(1, n + 1))
    o = o.copy()
    o[lab != np.argmax(s) + 1, 3] = 0
    return o


def save(o, path, pad=12):
    im = Image.fromarray(o, "RGBA")
    b = im.getchannel("A").getbbox()
    im.crop((max(b[0] - pad, 0), max(b[1] - pad, 0),
             min(b[2] + pad, im.width), min(b[3] + pad, im.height))).save(path)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input")
    p.add_argument("output")
    p.add_argument("--main-only", action="store_true")
    p.add_argument("--flip", action="store_true")
    a = p.parse_args()
    out = cut(a.input)
    if a.main_only:
        out = largest(out)
    if a.flip:
        out = out[:, ::-1].copy()
    save(out, a.output)
