# T1 | Requirements and Agile plan

## Audience and goals
The portfolio serves university instructors, classmates and potential internship reviewers. Its goal is to organize education, technical knowledge, selected projects and professional links in an accessible interface.

## Scope and constraints
- Eight content sections: introduction, education, subjects, activities, projects, plans, contact and privacy.
- English, Russian and Kazakh; desktop and mobile layouts; two visual themes.
- Static HTML, CSS and JavaScript; free InfinityFree hosting; no backend or external runtime packages.

## Risks and mitigation
| Risk | Technical mitigation |
|---|---|
| Layout overflow | Responsive CSS and viewport tests |
| Inconsistent translations | Shared translation keys and language tests |
| Invalid links | HTTPS URL validation |
| Unavailable browser storage | Default settings and exception handling |
| Inaccurate content or licensing | Verify project descriptions and asset sources |

## Prioritized backlog and requirements baseline
The course brief established the initial scope. The detailed traceability matrix was consolidated during development. The CSV contains 8 FR, 7 NFR, 8 US and 8 AC with stable IDs. Core content, navigation, language switching, responsive layout and security have high priority. See requirements.csv for the complete backlog and iteration assignments.

## Development iterations
1. Prototype: semantic page structure, eight sections, multilingual navigation, responsive layout and preliminary browser checks.
2. Refinement: expanded project catalog, light/dark themes, side navigation, project illustrations, localization refinements and accessible link names. Local verification results are recorded in tests.csv.
