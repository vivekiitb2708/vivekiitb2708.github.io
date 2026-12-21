# Media QA Lab

[Explore the demo](https://vivekiitb2708.github.io/media-lab/) · [Measured outputs](examples/results.json) · [Test suite](test_media.py)

Two Python reference tasks for evaluating generated media pipelines. The examples use synthetic inputs and explicit acceptance rules. AI generated the reference code and initial tests for independent study. No client footage or production claims.

![Synthetic reference scene showing three overlapping spheres](examples/reference.png)

## Reproduce

Use Python 3.11+ with FFmpeg and ffprobe on PATH. Tested with FFmpeg 7.1.6, NumPy 2.3.5 and Pillow 13.0.0. From the repository root run these commands in a virtual environment.

```sh
cd media-lab
python -m pip install -r requirements.txt
python -m unittest -v
python -c "from sync import fixture; fixture('late.mkv', 160)"
python sync.py late.mkv
python render.py examples/reference.png examples/shift.png --diff delta.png
```

The last two commands intentionally exit 1. A valid passing comparison exits 0. Invalid inputs raise an error. Run each command separately and check the JSON. The tests regenerate the examples. To view the static demo locally, run `python -m http.server 8000` here and open http://localhost:8000.

## 1 · Detect a timing regression

A calibration export contains a one-frame flash and a 50 ms tone. Measure audio onset minus flash time and reject absolute offsets above 40 ms. Positive means late audio. A duration-only validator misses the fault because both streams still run for two seconds.

[Sync checker](sync.py) probes stream starts, decodes grayscale frames and mono PCM, and compares the bright frame with the first millisecond block above an RMS of 0.2. At 25 fps one frame lasts 40 ms. The tolerance is a task choice. The six fixtures cover early, aligned, late and boundary cases. Try `--limit 20` to change the policy.

Use short constant-rate marker clips with known stream starts, initial silence and a dark background. Only the first ten seconds are inspected. Matching nominal and average rates cannot prove constant cadence. Noise, codec priming, timestamps with gaps and non-marker content can invalidate the estimate. A single marker cannot measure drift.

## 2 · Catch a render regression

Compare an RGB frame with a reference. Flag a pixel if any channel differs by more than 8 levels, then reject if more than 0.5% of pixels are flagged. Report an inclusive bounding box and a grayscale maximum-error image.

[Renderer and comparator](render.py) compute sphere intersections for parallel camera rays, resolve depth, shade surfaces and encode RGB. Signed subtraction prevents unsigned wraparound. The [benchmark](benchmark.py) checks identical frames, a one-level perturbation, a 12 px object shift and reduced diffuse light.

| Candidate | Difference |
| --- | --- |
| ![Moved sphere](examples/shift.png) | ![Shift diff](examples/shift-diff.png) |
| ![Lower light](examples/lighting.png) | ![Lighting diff](examples/lighting-diff.png) |

Compare equal-size 8-bit RGB frames in the same color space. The checker does not align frames, normalize ICC profiles or estimate perceptual similarity. Calibrate tolerances on accepted renders before using it for another scene.

## Reviewing a candidate solution

Verify the signed offset and boundary decisions, then inspect the changed pixel count and bounding box. Reject hard-coded answers by moving the tone to an unseen time or changing a single channel by 9. Record the command, observed output, expected output and smallest failing input. Evaluate the explanation separately from numerical correctness.
