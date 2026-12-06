# T3 | Software design and UML

## Architecture
Static single-page application using semantic HTML, CSS and vanilla JavaScript. index.html supplies eight sections and native controls; styles.css controls layout, responsive breakpoints and theme variables; profile.js exposes profile and link configuration; app.js contains three translation dictionaries and handlers for language, theme, navigation and safe links. No server-side logic, database, third-party runtime library or account is required. Browser localStorage stores language and theme if available; try/catch allows operation with storage blocked. The default is English and light mode.

## Navigation and accessibility
Desktop side navigation points to section anchors. Mobile layout uses a toggle with aria-expanded, Escape dismissal and focus restoration. Language controls update html lang and page metadata. Decorative project covers use aria-hidden. Meaningful visible content remains readable without those covers. Skip link and native buttons support keyboard access. See the editable diagram sources in docs/diagrams/.

## Design decisions and trade-offs
1. Static HTML/CSS/JS rather than a framework: minimal deployment complexity and runtime dependencies, at the cost of manually maintaining UI state and dictionaries.
2. One page plus anchor navigation instead of separate pages: fast access to sections and shared language/theme state; a long document requires careful responsive layout and navigation.
3. Local translation dictionaries instead of online translation: deterministic offline content, no external API; all keys and wording must be reviewed manually.
4. Local storage instead of account-based preferences: no backend, but settings are browser-specific and may be unavailable.
5. Original illustrative covers rather than screenshots: consistent design and no third-party assets, but they must be identified as concepts, not product evidence.

## Models
- sitemap.mmd: eight content sections and external destinations.
- use-case.puml: visitor use cases.
- component.puml: application components and browser storage.
- wireframe-desktop.svg and wireframe-mobile.svg: editable low-fidelity views of the final layout, documenting the final layout.
