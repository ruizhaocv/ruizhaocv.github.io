# Rui Zhao Homepage Redesign

## Goal

Redesign the existing academic homepage so it feels technologically current, visually distinctive, and editorially elegant without becoming decorative or difficult to read. The page should immediately communicate Rui Zhao's research identity around omni world models, then make representative work and academic details easy to scan.

The redesign will remain a static Jekyll site. It will be developed on the isolated `redesign/homepage-v2` branch and will not affect the live `master` branch until explicitly merged.

## Approved Visual Direction

The approved direction combines:

- The supplied desert portrait as a wide, natural hero image.
- A warm ivory, sandstone, charcoal, and restrained cobalt palette.
- An editorial typographic hierarchy rather than a dashboard aesthetic.
- A prominent, text-only Research Agenda.
- Publication imagery only in the Selected Work and publication sections.

Research directions will not use icons, diagrams, orbital graphics, or decorative schematics. Their hierarchy will come from numbering, typography, spacing, and thin dividers.

## Page Structure

### 1. Header

A compact sticky header contains:

- `RZ` wordmark.
- About, Research, Publications, News, and CV links.
- A light background with a subtle lower border.

Internal navigation remains in the same tab. External research and profile links may open in a new tab.

### 2. Hero

The desert portrait spans the content width and occupies approximately 40% of the initial desktop viewport.

- Rui Zhao remains visible on the left.
- The open landscape on the right carries the text.
- The image keeps its natural color and does not receive technical overlays.
- Text includes the NUS / Generative AI affiliation, the title “Building omni world models,” and the statement “Generative models that understand, simulate, and interact with the visual world.”
- Contrast is maintained with a subtle localized image treatment or text shadow only when necessary.

The hero introduces the research identity; it does not duplicate the full biography.

### 3. Research Agenda

The Research Agenda follows immediately after the hero and is the strongest content section in the first viewport.

It presents four equal typographic columns on desktop:

1. **Intervention** — Steering virtual worlds in human-desired ways. Representative projects: P-Flow and MotionDirector.
2. **Autonomy** — Enabling generative models to evolve and improve themselves. Representative projects: EvolveDirector and DoraCycle.
3. **Omni-modality** — Unifying vision and language in one generative framework. Representative projects: DoraCycle and FlowInOne.
4. **Efficiency & Downstream** — Faster generation and actionable world knowledge. Representative projects: Glance and Dream.exe.

Each column uses a large muted number, a concise heading, a two-line thesis, and project links. Thin dividers and whitespace are the only visual separators.

### 4. Selected Work

Selected Work contains a compact, curated set of representative publications:

- P-Flow
- DoraCycle
- EvolveDirector

Each entry includes a real project thumbnail, title, venue and year, a short contribution summary, and relevant links. These cards are visually quieter than the Research Agenda.

The existing full publication list remains available below or through the Publications anchor. Existing publication content and links remain the source of truth.

### 5. Supporting Sections

The remaining content is retained but simplified:

- About / biography
- News
- Honors
- Academic service
- Contact and academic profiles
- Tsiolkovsky quote and Pale Blue Dot reference

News should emphasize recent entries and allow older items to remain accessible without dominating the page. Honors and service use restrained lists rather than additional card systems.

## Visual System

### Color

- Warm ivory background: approximately `#F7F4EE`
- Charcoal text: approximately `#20201E`
- Sandstone accent: approximately `#B87352`
- Cobalt links and focus states: approximately `#2457D6`
- Hairline borders: low-opacity charcoal

Color contrast must meet WCAG AA for body text and interactive elements.

### Typography

- A refined serif stack for the hero and major editorial headings.
- A neutral system sans-serif stack for navigation, body text, and publication metadata.
- A monospace accent may be used sparingly for labels such as “Research Agenda.”
- Body text remains at least 16px on desktop and mobile.

No external font dependency is required for the initial implementation. This keeps rendering fast and avoids layout shifts.

### Spacing and Shape

- Maximum content width around 1200–1280px.
- Generous section spacing and a consistent column grid.
- Hairline rules instead of heavy borders.
- Minimal corner rounding.
- No glassmorphism, neon effects, pill-heavy controls, or generic SaaS card styling.

## Responsive Behavior

### Tablet

- Hero remains a landscape image with the text aligned to available negative space.
- Research directions become a two-column grid.
- Publication entries use two columns or stacked rows depending on available width.

### Mobile

- The hero image uses an art-directed crop that keeps Rui Zhao visible.
- Hero text moves below the image when overlay contrast or space is insufficient.
- Research directions become a single-column numbered list.
- Publication entries stack vertically.
- Navigation uses an accessible compact menu.

The page must remain usable at 320px width without horizontal scrolling.

## Accessibility and Performance

- Semantic landmarks and heading order.
- Visible keyboard focus states.
- Descriptive alternative text for the portrait and project thumbnails.
- Respect for `prefers-reduced-motion`.
- No content-dependent animation.
- Responsive image sizing and lazy loading below the hero.
- Hero image optimized to modern formats where compatible, with a fallback.
- Existing analytics may remain, but visual rendering must not depend on third-party scripts.

## Implementation Boundaries

- Keep Jekyll and the current content repository.
- Reuse existing publication, news, honors, and service content instead of duplicating facts.
- Replace the inherited homepage shell with focused homepage includes and SCSS.
- Do not alter publication claims, venues, years, awards, or links for visual purposes.
- Do not change the live `master` branch during development.
- Do not include generated mockup copy or fabricated metadata in production.

## Legacy Cleanup

The redesign branch should not retain the inherited theme infrastructure when the new homepage no longer uses it.

- Remove the legacy sidebar, author profile, masthead, greedy navigation, lightbox, sticky sidebar, and jQuery-based behavior after their replacements are working.
- Remove unused legacy Sass modules, vendored theme Sass, icon-font assets, JavaScript plugins, and obsolete content includes after a reference scan confirms they are unreachable.
- Keep Jekyll, SEO metadata, analytics, publication content, the Scholar data workflow, and other repository automation that remains relevant.
- Keep publication images and personal content assets that are still rendered by the redesigned page.
- Run a final repository-wide reference scan and Jekyll build after cleanup so deleted files do not leave broken imports or includes.

## Commit Style

- Use short, natural commit subjects that describe the product change.
- Keep commits scoped to independently reviewable milestones.
- Do not add tool attribution, generated-by text, or automated co-author trailers to commit messages or bodies.

## Backup, Preview, and Activation

- Development occurs in `/Users/ruizhao/Documents/ruizhaocv-homepage-v2` on `redesign/homepage-v2`.
- Changes are committed in reviewable milestones and pushed only to the redesign branch.
- Preview is served locally from the redesign worktree.
- The live site changes only after an explicit future merge into `master`.
- The redesign branch remains a durable backup even if activation is postponed.

## Acceptance Criteria

- The first viewport clearly communicates “Building omni world models.”
- All four research directions are visible and legible without diagrams or icons.
- The desert portrait is used without obscuring the subject or key text.
- Research directions have stronger visual priority than publication cards.
- Existing academic content and links remain accurate.
- Desktop, tablet, and mobile layouts are responsive and keyboard accessible.
- The Jekyll build succeeds without new warnings introduced by the redesign.
- No redesign commit is made to or pushed from `master`.
