# Portfolio verification · 4 December 2026

## Project evidence

All twelve demo URLs and twelve repository URLs returned HTTP 200 and HTML identifying the expected project. The audit also ran 170 upstream Python tests and twelve JavaScript logic suites. [Project-by-project results, exact revisions and scope](project-evidence.md).

## Central portfolio

The local Chromium run passed case-study expansion and navigation for all twelve projects, all eight role-to-project mappings, search and category combinations, empty results and reset, keyboard palette search and activation, three note topic filters, both theme preferences across reloads, mobile menu navigation, copy-to-clipboard, résumé download, print styles and reduced motion. The public contact card and mail links use the approved professional email. The PDF exported from the public profile is one A4 page.

Widths checked for page overflow were 320, 390, 820 and 1440 CSS pixels. The run recorded zero browser console errors or page exceptions. On the homepage at 320 px, axe-core 4.10.3 reported zero violations in the automated WCAG 2.0/2.1 A and AA rules tested for each theme. Manual screen-reader, Safari and Firefox testing remain outside this run.

A warm-cache local Chromium navigation at 320 px recorded DOMContentLoaded at 32 ms and load at 33 ms, with 380,837 decoded bytes including cached responses. Production network timing and real-user Core Web Vitals will vary. The runtime uses static HTML, local assets, CSS and vanilla JavaScript.

## Captured views

| Viewport | Light | Dark |
| --- | --- | --- |
| Desktop · 1440 × 950 | [Screenshot](previews/desktop-light.jpg) | [Screenshot](previews/desktop-dark.jpg) |
| Tablet · 820 × 1180 | [Screenshot](previews/tablet-light.jpg) | [Screenshot](previews/tablet-dark.jpg) |
| Mobile · 390 × 844 | [Screenshot](previews/mobile-light.jpg) | [Screenshot](previews/mobile-dark.jpg) |

The [GitHub Actions workflow](../.github/workflows/portfolio-browser.yml) reproduces the checks and uploads the six screenshots, a print PDF, the accessibility result and a navigation sample.
