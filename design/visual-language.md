# 313 visual language and illustration standard

## Purpose

The 313 website should explain a proposed connected virtual civilization to readers of different ages, backgrounds and reading habits. Visuals are explanatory interfaces to the project—not decoration, marketing promises or substitutes for evidence and requirements.

## Visual identity

- **Character:** welcoming, thoughtful, humane, imaginative and credible. The site should feel like a serious public-interest project with the warmth of a world people can picture inhabiting.
- **Palette:** deep navy and blue for trust and structure; warm gold for emphasis; soft paper, ivory and cool neutral surfaces for reading; restrained green only for a clearly defined positive state. Do not assign religious meaning to colours.
- **Typography:** readable sans-serif for body copy and restrained serif display headings. Support Persian, Arabic and Urdu shaping, diacritics and appropriate line-height. Never force Latin typography onto RTL scripts.
- **Composition:** clear section hierarchy, generous whitespace, meaningful grids, responsive cards, diagrams and short captions. Avoid dense walls of text, decorative clutter, excessive gradients and badge-heavy interfaces.
- **Illustration:** coherent editorial vector / isometric illustration style. Prefer original, purpose-made diagrams and illustrations over unrelated stock imagery. Avoid childish caricature and overly realistic imagery that implies the game already exists.

## Visual storytelling principles

1. Show 313 as one connected society, not a collection of unrelated mini-games.
2. Depict people with dignity and agency. Represent varied ages and abilities without stereotyping or implying that a pictured person represents a real stakeholder.
3. Show homes, learning, work, care, enterprise, infrastructure, public services, culture, governance and justice as mutually connected parts of civic life.
4. Use a diagram when relationships, flows, responsibilities or dependencies matter; use an illustration when the reader needs to imagine a place or human activity; use a table only when exact comparison is more useful.
5. Every visual must have a clear explanatory purpose and a nearby caption or heading. If it does not help the reader understand, remove it.
6. Do not depict unapproved features, finished gameplay, live services, measured outcomes or institutional endorsements as facts.
7. Do not use religious symbols or sacred text as generic decoration. Religious imagery and claims require careful context and qualified review.

## Page patterns

- **Homepage:** a concise invitation, a single strong world illustration, a few key highlights and clear paths into the project. Do not move the long-form case onto the homepage.
- **Why 313:** a visual narrative—why the question matters, selected lessons from existing games, one connected-world map, ethical direction, everyday life, safeguards and next steps. Keep the four language versions structurally equivalent.
- **Start Here:** a visual orientation to the world, a short reading journey and clear destinations.
- **Requirements index:** clean chapter tiles, readable numbering, a visible language switcher and concise review status. Do not repeat translation-status labels beside every chapter.
- **Requirements chapters:** give each major section a consistent visual cue where useful: system maps, lifecycle diagrams, responsibility flows, risk models, decision trees or small explanatory illustrations. Preserve exact requirement IDs, priorities and acceptance criteria.
- **Architecture and system documents:** use diagrams for boundaries, interfaces, data flows, trust boundaries and dependencies. Keep diagrams aligned with the written specification.

## Multilingual and accessibility rules

- English is LTR; Persian, Arabic and Urdu are RTL. Use logical CSS properties such as margin-inline, padding-inline and inset-inline, and test every visual in all four languages.
- Do not use left/right positioning assumptions for meaning-bearing content. Avoid mirrored diagrams when mirroring would change their semantics.
- Do not place translatable words inside image pixels. Put labels in HTML/SVG text or provide language-specific assets.
- Provide useful alternative text for informative images; mark purely decorative graphics as hidden from assistive technology.
- Maintain readable contrast, scalable text, keyboard navigation, visible focus, reduced-motion support and mobile reflow without horizontal scrolling.
- Never rely on colour alone to communicate status or meaning.

## AI and contributor workflow

Before adding or changing a visual:
1. Read the relevant requirements and decision records.
2. Identify whether the visual explains an agreed requirement, a proposal or an unresolved question; label it accordingly.
3. Verify that every label and relationship is supported by project documents.
4. Update English, Persian, Arabic and Urdu visitor-facing versions together.
5. Check desktop, tablet and narrow mobile layouts, plus LTR and RTL.
6. Check keyboard access, screen-reader naming, contrast and reduced motion.
7. Verify links, assets, stylesheet loading and the production build.
8. Do not claim a visual or feature is live until deployment succeeds.

## Current implementation note

The four Why 313 pages use a dedicated stylesheet and a connected-world diagram. This is the first application of the visual language, not completion of the website-wide visual redesign. Extend the system deliberately to the homepage, Start Here pages, requirements indexes, requirements chapters and architecture pages without changing the project's documentation-first scope.
