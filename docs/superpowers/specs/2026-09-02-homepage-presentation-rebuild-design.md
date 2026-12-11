# Homepage Presentation-Layer Rebuild

## Scope

Rebuild the presentation layer used only by the site root (`/`). Preserve all homepage text, URLs, News items, publication data, navigation routes, site configuration, and non-homepage layouts.

## Problem

The homepage currently combines the Minimal Mistakes page/sidebar layout with an additional profile header and a broad `lab` CSS override. That produces duplicate profile DOM and lets generic selectors such as `h1 + ul` turn unrelated Markdown lists into News grids. The result is duplicated identity information, malformed list columns, and competing typography rules.

## Architecture

The root page will use a dedicated `home` layout. It renders exactly one profile partial and one main content region:

```
Header
main.home-container
  aside.home-profile
  section.home-main
    biography and contact
    News (dedicated date/content DOM)
    remaining Markdown sections
```

The default layout remains available for all non-homepage pages. The obsolete homepage profile header is removed from the root-page DOM rather than hidden.

## Data and Content Handling

`about.md` continues to own the biography, contact text, publications, and all links. Only the News list is emitted through a dedicated include/data shape so its date and body have stable elements. Every News item retains its existing text and destination URLs. Other Markdown lists are not targeted by homepage News CSS.

## Styling

Homepage-only styles live in `_sass/_home.scss`; the old `_lab.scss` homepage layout styles are removed. The layout uses normal grid/flex flow:

- Shared header/content container: `max-width: 1320px`, 32px desktop inset.
- Desktop: 250px sidebar and flexible main column with a 56px gap.
- Tablet: 220px sidebar and 36px gap.
- Mobile: one column with profile before main content.
- Body 16px; bio 17px / 1.48; navigation 13.5px; sidebar 16px; section headings 34px serif; explicit line heights throughout.
- No cards, shadows, gradients, fixed text heights, negative-margin layout, or absolute positioning for content layout.

News uses an 82px date column, 8px vertical row padding, a light divider, and 16px / 1.4 text. Its selector is scoped to `.home-news` only.

## Responsive Behavior

The header shares the content container. Desktop navigation is compact and does not distribute items across the viewport; its overflow menu/hamburger is used only when the navigation cannot fit. No content area may horizontally overflow. At widths below 768px, the profile precedes the main content and News remains a two-column date/content list sized for the viewport.

## Verification

Build with Jekyll and inspect local rendering at 1920x1080, 1440x900, 1280x800, and 390x844. Verify one profile heading/affiliation/social list, no text overlap or horizontal overflow, compact News rows, natural sidebar alignment, and a desktop first screen showing the complete bio, News title, and multiple News entries.
