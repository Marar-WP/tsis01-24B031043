# Marat Irgaleyev — TSIS #01

Personal engineering portfolio for Software Engineering (CSCI2208).

## Features
- Eight content sections with academic background and five selected projects.
- English, Russian and Kazakh interfaces.
- Responsive navigation, light/dark themes and browser preferences.

## Run and architecture
Open `src/index.html` or run `python -m http.server 8000 --directory src`. No build step or runtime dependency. `index.html` defines content, `styles.css` defines layout and themes, `profile.js` contains profile configuration and `app.js` implements localization and interaction.

## Repository map
- `src/`: website files.
- `docs/`: requirements, design, diagrams, verification and development documentation.
- `ai/`: AI-assisted development summaries.
- `submission/`: report, source links, AI evidence, demo information and presentation.

## Verification
16 local test records passed, including 24 viewport/language/theme combinations. See `docs/tests.csv` for results. Deployment status is recorded in `docs/06_deployment.md`.

## Deployment
The four source files are deployed to InfinityFree `htdocs`: https://marat-portfolio.42web.io/. Release tag: `v1.0`. Release metadata: `submission.json`.
