# T7 | AI workflow and agentic review

AI platform: ChatGPT. Review criteria: requirements, security, accessibility and maintainability. The following table documents technical recommendations and implementation decisions.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Static trilingual architecture | accepted | Simple deployment and no runtime dependencies | src/index.html, src/app.js; T-01 to T-04 |
| R-02 | Light/dark preference | accepted | Flexible reading experience | src/styles.css, src/app.js; T-05 |
| R-03 | Structured coursework catalog | accepted | Clear scope and project descriptions | src/index.html, src/app.js; T-14 |
| R-04 | Expand academic topics and localize labels | corrected | Broader academic coverage and consistent language switching | src/app.js, src/index.html; T-11, T-12 |
| R-05 | Retain the earlier interface layout | rejected | Side navigation improves organization and visual hierarchy | docs/evidence/editorial-light.png, final-desktop.png |

## Review findings
- Requirements: eight section markers, language controls and project entries.
- Security: HTTPS URL validation, no authentication or server-side processing.
- Accessibility: semantic headings, named controls, language metadata and keyboard menu dismissal.
- Maintainability: separated source files, shared translation keys and CSS theme variables.
- Verification: local test results in tests.csv; deployment and independent testing tracked separately.

Development summaries are provided in ai/.
