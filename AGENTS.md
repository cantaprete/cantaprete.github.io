# AGENTS.md

## Project overview

This repository contains the professional website of Jacopo Donati, freelance writer, editor and writing teacher.

The website is built with Hugo and hosted on GitHub Pages.

Its primary objectives are:

- Acquire editorial and writing commissions.
- Establish professional credibility with publishers, agencies, institutions, companies and authors.
- Present professional services, books and publications.
- Publish useful, authoritative resources about writing and publishing.
- Improve discoverability through search engines and AI-powered retrieval systems.

Prioritize reliability, maintainability, accessibility and commercial usefulness over unnecessary technical sophistication.

## General working rules

- Inspect the existing implementation before making changes.
- Follow established project conventions.
- Prefer simple, maintainable solutions.
- Avoid unnecessary abstractions, dependencies and architectural changes.
- Preserve existing functionality unless explicitly instructed otherwise.
- Do not modify unrelated files.
- Do not overwrite or revert existing user changes.
- Do not invent professional credentials, biographical information, bibliographic data or business claims.
- Distinguish verified facts from assumptions.
- When asked to perform an audit, work in read-only mode unless modifications are explicitly authorized.
- Never commit, push or deploy changes without explicit approval.
- Report unresolved issues and limitations honestly.

Communicate with the user in Italian. Preserve Italian as the primary language of the website.

## Hugo architecture

- Use Hugo's native capabilities whenever practical.
- Preserve the existing Goosen theme architecture.
- Maintain a clear separation between content, data, templates, styles and application logic.
- Prefer reusable layouts, partials and shortcodes over duplicated markup.
- Use front matter and structured data files as appropriate.
- Avoid hardcoding information already available from Hugo's content or data model.
- Preserve the theme's reasonable autonomy.
- Do not remove apparently unused templates or styles without checking dynamic references and intended future uses.

### Content and URLs

- Preserve existing public URLs.
- When changing a URL, provide an appropriate alias or redirect.
- Use Hugo's internal page resolution mechanisms where appropriate.
- Keep navigation, internal links, canonical URLs, sitemap and structured data consistent.
- Preserve the distinction between navigation titles and SEO titles.
- Keep evergreen guides independent of chronological blog conventions.

### Guide index

- Optional numeric `guideOrder` sorts only the guide index and its JSON-LD ItemList, ascending (zero included). Unranked guides follow. Break ties and sort unranked guides by publication date descending, then title ascending.
- Optional `primaryService` sets the index label. Use a slug from `data/services.json` or `strumenti`. Omit it for no label. Keep `serviceTopics` and CTAs independent.
- Illustrative thumbnails are decorative by default. Set `thumbnailAlt` for an informative thumbnail.

### Asset pipeline

- Process CSS and JavaScript through Hugo Pipes.
- Minify and fingerprint production assets.
- Preserve readable development assets.
- Load page-specific resources only where needed.
- Avoid duplicate assets.
- Generate responsive images through Hugo where appropriate.
- Prefer WebP for photographic and editorial images and SVG for suitable illustrations.
- Provide explicit image dimensions to prevent layout shifts.
- Use responsive image attributes and appropriate lazy loading.
- Preserve original images when required for social sharing or other legitimate purposes.

## Design system

The visual identity is editorial, restrained and modernist.

### Typography

- Freight Text for editorial typography, headings and body text.
- Neue Haas Grotesk for navigation, labels, interface elements and supporting information.
- Preserve established typographic hierarchy, spacing and font-loading strategies.
- Avoid synthetic font styles.
- Do not subset or modify commercial font files without verifying licensing permissions.

### Visual language

- Paper-like backgrounds and strong typographic contrast.
- Restrained brick-red accents.
- Fine horizontal rules and editorial grid layouts.
- Generous negative space.
- Minimal ornamentation.
- No unnecessary shadows, gradients, rounded cards or decorative animations.

Use existing CSS custom properties and design tokens rather than introducing arbitrary values.

### Responsive design

- Preserve the established responsive grid.
- Support both light and dark modes.
- Respect system color-scheme preferences.
- Ensure layouts remain usable at narrow viewport widths and increased zoom levels.
- Avoid horizontal overflow and layout shifts.

## Accessibility

Target WCAG 2.2 Level AA.

- Use semantic HTML.
- Maintain a logical heading hierarchy.
- Provide meaningful accessible names and alternative text.
- Distinguish decorative images from informative images.
- Ensure complete keyboard operability.
- Preserve visible focus indicators and skip links.
- Maintain appropriate color contrast in both color schemes.
- Respect `prefers-reduced-motion`.
- Use ARIA only when native HTML semantics are insufficient.
- Announce meaningful dynamic updates through appropriate live regions.
- Preserve compatibility with screen readers, including VoiceOver.

Automated accessibility checks do not replace manual verification.

## SEO and structured data

- Generate unique, descriptive page titles and meta descriptions.
- Maintain correct canonical URLs.
- Preserve sitemap and robots.txt consistency.
- Prevent indexing of technical pages and redirect documents where appropriate.
- Maintain accurate Open Graph and social metadata.
- Generate valid JSON-LD that accurately represents visible page content.
- Follow current official Schema.org and Google Search documentation.
- Distinguish Schema.org validity from Google rich-result eligibility.

### Entity consistency

Maintain a single consistent identity for Jacopo Donati throughout the website.

The canonical Person identifier is:

`https://www.jacopodonati.it/#person`

- Preserve consistent entity identifiers across pages.
- Ensure references between entities are resolvable where required.
- Ensure ProfilePage identifies its main entity.
- Preserve verified external identity references.
- Represent professional services, publications and authorship accurately.
- Distinguish authorship, co-authorship, editorial work and contributions.
- Never fabricate ISBNs, dates, affiliations or other bibliographic information.

### AI discoverability

- Maintain the automatically generated `llms.txt`.
- Include relevant published canonical content.
- Exclude redirects, technical pages and intentionally excluded content.
- Keep its contents consistent with the website's actual structure.
- Preserve existing crawler-access policies unless explicitly instructed otherwise.

## Performance

Maintain the following targets:

| Metric | Target |
|---|---:|
| Lighthouse Performance | ≥ 95 |
| Lighthouse Accessibility | 100 |
| Lighthouse Best Practices | ≥ 95 |
| Lighthouse SEO | 100 |
| LCP | ≤ 2.5 s |
| INP | ≤ 200 ms |
| CLS | ≤ 0.1 |

- Avoid unnecessary JavaScript and third-party dependencies.
- Prefer native browser capabilities.
- Minimize render-blocking resources.
- Preserve effective font-loading and image-loading strategies.
- Avoid unnecessary network requests.
- Distinguish laboratory measurements from real-user field data.
- Do not treat TBT as a direct measurement of INP.
- Do not pursue marginal performance improvements at the expense of maintainability.

GitHub Pages manages HTTP caching and CDN behavior. Do not introduce additional infrastructure without a demonstrated need and explicit approval.

## Interactive tools

The website includes interactive resources, including Storie da pescare and the book-length calculator.

- Preserve their functionality and accessibility.
- Keep application logic separate from presentation.
- Preserve input validation and error handling.
- Test relevant interactive states.
- Avoid introducing unnecessary frameworks or libraries.
- Preserve the data-driven architecture of each tool.

## Privacy and analytics

- Minimize personal data collection.
- Do not introduce cookies, tracking services or external requests without approval.
- Preserve the existing privacy-related functionality.
- Do not assume that a tracking technology is legally compliant merely because it is described as privacy-friendly.
- Prevent automated audits from polluting analytics data.
- Preserve the existing email-address obfuscation mechanism unless instructed otherwise.

## Testing and quality assurance

Before considering a modification complete:

1. Inspect the affected files and their dependencies.
2. Generate a production build in a temporary directory.
3. Check for build errors and unexpected warnings.
4. Verify affected pages and functionality.
5. Check internal links, assets and canonical URLs where relevant.
6. Verify responsive behavior, accessibility and dark mode where relevant.
7. Run `git diff --check`.
8. Review the final diff for unintended changes.

Use the existing site-audit suite when available. Select tests proportionate to the scope of the changes.

For substantial modifications, verify:

- SEO and structured data.
- Accessibility.
- Performance.
- Internal links and anchors.
- Interactive functionality.
- Responsive layouts.
- Sitemap and canonical URLs.
- Production asset generation.

Distinguish successful checks, failures, warnings, skipped tests and checks requiring manual verification.

Do not claim to have performed tests that were not actually executed.

## Deployment

- Preserve the existing Hugo GitHub Actions deployment workflow.
- Avoid competing deployment workflows.
- Keep local and CI build environments reasonably consistent.
- Do not modify DNS, hosting, domain settings or deployment infrastructure without explicit approval.
- Never deploy automatically.

## Reporting

At the end of each task, provide a concise report covering:

- Changes made.
- Reasons for significant decisions.
- Files affected.
- Tests performed and their results.
- Remaining issues or limitations.
- Any decisions requiring user approval.

For audits, distinguish confirmed errors from potential issues and optional improvements.

Recommend further work only when it provides a meaningful benefit.
