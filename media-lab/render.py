"""Orthographic ray tracer and RGB regression checks."""
import numpy as np
from PIL import Image


def scene(shift=0, light=1.0):
    y, x = np.mgrid[:270, :480]
    rgb = np.broadcast_to([.009, .016, .033], (270, 480, 3)).copy()
    depth = np.full(x.shape, -np.inf)
    for cx, cy, cz, radius, color in [
        (151, 130, 0, 87, [.04, .45, .86]),
        (296, 120, -30, 101, [.04, .80, .57]),
        (225 + shift, 182, 80, 65, [1., .32, .09])
    ]:
        u, v = (x-cx)/radius, (y-cy)/radius
        disc = 1 - u*u - v*v
        w = np.sqrt(np.maximum(disc, 0))
        z = cz + radius*w
        visible = (disc >= 0) & (z > depth)
        diffuse = np.maximum(0, -.48*u - .64*v + .6*w)
        specular = np.maximum(0, (-.48*u - .64*v + 1.6*w)/np.sqrt(3.2))**60
        surface = (.065 + light*diffuse[..., None])*color + .75*specular[..., None]
        rgb[visible] = surface[visible]
        depth[visible] = z[visible]
    return np.rint(255*np.clip(rgb, 0, 1)**(1/2.2)).astype(np.uint8)


def compare(reference, candidate, tolerance=8, budget=.005):
    if reference.shape != candidate.shape or reference.ndim != 3 or reference.shape[-1] != 3:
        raise ValueError("Expected equal RGB dimensions")
    if reference.dtype != np.uint8 or candidate.dtype != np.uint8:
        raise ValueError("Expected uint8 RGB")
    error = np.abs(reference.astype(np.int16) - candidate).max(axis=2)
    changed = error > tolerance
    y, x = np.where(changed)
    box = [int(x.min()), int(y.min()), int(x.max()), int(y.max())] if x.size else None
    return dict(changed_pixels=int(changed.sum()), changed_pct=round(100*changed.mean(), 4),
                bbox_xyxy=box, passed=bool(changed.mean() <= budget)), error


def save(array, path):
    Image.fromarray(array).save(path)


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("candidate")
    parser.add_argument("--diff", default="difference.png")
    args = parser.parse_args()
    with Image.open(args.reference) as a, Image.open(args.candidate) as b:
        if a.mode != "RGB" or b.mode != "RGB":
            parser.error("Provide two RGB images")
        report, diff = compare(np.asarray(a), np.asarray(b))
    save(diff.astype(np.uint8), args.diff)
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
