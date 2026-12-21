"""Regenerate all examples and verify expected classifications."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

import render
import sync


def benchmark():
    out = Path("examples")
    out.mkdir(exist_ok=True)
    results = {}
    with TemporaryDirectory() as tmp:
        for delay in (-120, -40, 0, 40, 41, 160):
            path = Path(tmp) / "marker.mkv"
            sync.fixture(path, delay)
            result = sync.inspect(path)
            if result["offset_ms"] != delay or result["passed"] != (-40 <= delay <= 40):
                raise AssertionError(result)
            results[f"sync {delay:+}"] = result
    ref = render.scene()
    render.save(ref, out / "reference.png")
    for key, candidate, expected in [
        ("identical", ref, True),
        ("noise", np.bitwise_xor(ref, 1), True),
        ("shift", render.scene(shift=12), False),
        ("lighting", render.scene(light=.65), False)
    ]:
        report, diff = render.compare(ref, candidate)
        if report["passed"] != expected:
            raise AssertionError(report)
        results[key] = report
        if not expected:
            render.save(candidate, out / f"{key}.png")
            render.save(diff.astype(np.uint8), out / f"{key}-diff.png")
    (out / "results.json").write_text(json.dumps(results, indent=2)+"\n")
    return results


if __name__ == "__main__":
    print(json.dumps(benchmark(), indent=2))
