# Vivek Kumar Verma · Technical portfolio

[Live portfolio](https://vivekiitb2708.github.io/) · [One-page profile PDF](assets/vivek-verma-profile.pdf) · [Audited project evidence](docs/project-evidence.md) · [Browser verification](docs/verification.md)

A static portfolio for an IIT Bombay BS Chemistry graduate working on AI evaluation, numerical reasoning and data analytics. The directory contains twelve interactive learning projects. Each case study has a shareable URL, a demo, a repository link, testing details and a source pinned to the audited revision. Eight hiring interests link to hand-selected cases and the skills behind each match.

## Content and maintenance

- Edit project records in `data/projects.json`. Recheck the upstream data, reports and tests before changing a statistic.
- Edit role recommendations, methods and reading guides in `data/editorial.json`. The reading guides are editorial introductions to the linked projects.
- Edit the homepage and public résumé in `templates/`. Run `python scripts/build.py` and commit the rendered homepage, case studies, guides and sitemap. The browser serves these files directly.
- To export a revised résumé, start the local site, install the test dependencies listed below and run `node scripts/export-profile.js`. This prints the same public profile that visitors see on the homepage.
- The GitHub Pages site serves the main branch from the repository root. There is no production build, external font request, analytics service or backend.
- Search and recommendations run locally. The project directory, education, résumé, contact links and all individual case studies are available as HTML. The command palette opens with Ctrl+K or Command+K.

## Development and browser checks

Use Python 3 and Node 22 or newer. From the repository root:

```sh
python scripts/build.py
python -m http.server 8001 --bind 127.0.0.1
```

In another terminal:

```sh
npm install --no-save --package-lock=false playwright@1.58.2 axe-core@4.10.3
npx playwright install chromium
node test-portfolio.js
```

The test runner saves screenshots, an accessibility result, a local navigation measurement and a print check in `qa-output/`. Set `PORTFOLIO_BASE_URL` to test a deployed copy, or `CHROMIUM_PATH` to use an installed Chromium binary. GitHub Actions runs the suite on pushes and pull requests and saves the previews as artifacts.

## Credits

The linked repositories document the synthetic inputs, original source attributions, licenses and AI-assisted implementation work. EvalPulse retains Ricky Raushan’s MIT-licensed original evaluator and dataset. The central site links to those sources. The project diagrams were adapted from the original portfolio. The hero and sharing image use an illustrative computational orbital. Font licenses for DM Sans and Instrument Serif accompany the local font files in `assets/fonts/`.

## Engineering roadmap

[Review the evidence-first roadmap and current draft extensions](docs/engineering-roadmap.md). Published case studies retain their audited baseline until new results are reviewed and verified.
