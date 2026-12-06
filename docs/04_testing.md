# T6 | Testing, security and quality

## Local verification
Environment: Chromium / Playwright. The release source was rendered as a self-contained document. The suite recorded 16 PASS results, including 24 combinations of four viewport widths, three languages and two themes. Each acceptance criterion is linked to at least one test in tests.csv. Detailed observations and browser evidence are included in docs/evidence/.

## Quality and security checks
- Navigation, section markers, headings and accessible control names.
- Language switching, translation keys, page metadata and theme controls.
- Mobile menu behavior, layout overflow and JavaScript runtime errors.
- HTTPS link validation and handling of unavailable links.
- Original static assets and separation of application files.

## Verification coverage
| Check | Status |
|---|---|
| Local Chromium suite | 16/16 PASS |
| Independent manual user test | Pending |
| Hosted desktop home page | PASS — rendered in browser, T-17 |
| Detailed hosted HTTPS and resource checks | Pending |
| Preference persistence after reload on hosting origin | Pending |
| Additional browser and assistive technology checks | Not included in local suite |

The manual-test template is included in docs/evidence/. Record observed results and corrections in tests.csv.
