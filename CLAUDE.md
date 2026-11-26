# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Lingfeng He's personal academic homepage, published via GitHub Pages. Pure static HTML/CSS — no framework, no build step, no dependencies.

## Preview & Deploy

```bash
# Preview locally
python3 -m http.server 8000
# Then open http://localhost:8000

# Deploy — pushing to main publishes automatically via GitHub Pages
git push origin main
```

## Architecture

- `index.html` — profile, education, research directions, publications, projects, and contact.
- `posts/index.html` — notes index; currently an honest empty state with no inactive filters.
- `404.html` — custom not-found page using the shared header, theme, and styles.
- `css/style.css` — semantic light/dark tokens, 4px spacing scale, content breakpoints at 900px and 560px, and a header breakpoint at 760px.
- `css/fonts.css` — the system sans-serif stack with CJK fallbacks, plus locally hosted Google Sans Code for the brand and section headings.
- `js/theme.js` — accessible theme toggle; persists the selected theme when localStorage is available.
- `js/navigation.js` — scroll-based current-section navigation and header state.
- `assets/` — portrait and publication figures.

## Design system

Read `.agents/skills/project-ui-design/SKILL.md` before creating, editing, or reviewing UI. It is the project design standard for interface work.

- Keep the site buildless: semantic HTML, CSS custom properties, and vanilla JavaScript.
- Use open layouts and aligned lists. Avoid nested cards, gradients, glass effects, decorative tags, and complex shadows.
- Use the existing semantic color tokens. Keep concrete theme values in the root theme blocks; do not hardcode colors in component rules. Dark is the default; light mode uses `[data-theme="light"]`.
- Keep body text, controls, the profile name, and item titles in the shared system sans-serif stack. Section headings use `--font-section` (Google Sans Code Italic). The brand uses `--font-code`: `HLF Lab:` in upright 22px at weight 700, followed by `1 human + N AI agents` in 14px at weight 500. Only `human` and `AI agents` are italic; `1`, `+`, and `N` stay upright. Both font faces load locally from `assets/fonts/google-sans-code/`. Allow the brand to wrap; at 760px and below, navigation moves to a separate row. Headings are 18px at weight 600 or 700; body text is 16px or 14px at weight 400 or 500.
- Keep margin, padding, and gap on the 4px grid. Reuse spacing tokens and let whitespace carry hierarchy.
- Keep one restrained accent for primary actions and meaningful focus indicators. Navigation and publication metadata stay neutral.
- Keep navigation and theme controls consistent across all three pages. Icons use a 24px canvas, 18px artwork, and 1.5px strokes.
- Preview the actual pages at desktop and mobile widths in both themes. Check layout, wrapping, images, focus, anchors, and theme persistence before calling UI work complete.

## Content philosophy (from README)

- **Homepage stays curated** — only selected publications, important projects, current research directions. Update quarterly.
- **Posts accumulate** — paper notes, experiment write-ups, project retrospectives, quiet journal entries go under `/posts/`.
- **Stack stays lightweight** — prefer semantic HTML and CSS unless the site genuinely needs search, filtering, or richer interaction.
- Add one project page per mature project (motivation, method, links, citation, figures).
