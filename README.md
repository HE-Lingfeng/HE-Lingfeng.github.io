# Lingfeng He · Personal Research Lab

Personal academic website of Lingfeng He, hosted via GitHub Pages. The static site ships a self-contained Liquid Glass bundle for the homepage controls.

## Preview

```bash
python3 -m http.server 8000
# Open http://localhost:8000
```

## Project structure

```text
.
├── index.html          # Profile, education, research, publications, projects, contact
├── posts/index.html    # Notes index
├── 404.html            # Custom not-found page
├── css/
│   ├── style.css       # Theme tokens, spacing scale, layouts, responsive rules
│   ├── fonts.css       # System sans-serif stack and section heading font
│   └── liquid-glass.css # Homepage controls
├── js/
│   ├── theme.js        # Theme toggle on secondary pages
│   ├── liquid-glass.js # Prebuilt homepage component bundle
│   └── navigation.js   # Current-section navigation
├── _liquid-glass/      # Homepage component source and bundle dependencies
├── assets/             # Portrait, publication figures, and locally hosted fonts
└── .agents/skills/
    └── project-ui-design/SKILL.md
```

## Design

Use the [project UI design skill](.agents/skills/project-ui-design/SKILL.md) for interface work.

The site uses neutral surfaces, a restrained accent, and open lists with generous whitespace. Theme values live in CSS custom properties; components reference semantic tokens. Dark mode is the default, with a persistent light-mode toggle. All pages share an 18px heading scale, 14px/16px body text, and spacing in multiples of 4px. At 560px and below, section headings increase to 20px and their content is indented by 8px. Locally hosted [Google Sans Code](https://github.com/google/fonts/tree/main/ofl/googlesanscode) appears in bold upright for `HLF Lab:` and italic for section headings. In the brand descriptor, only `human` and `AI agents` are italic; `1`, `+`, and `N` remain upright. Item titles, body text, and controls use the system sans-serif stack. Content layouts use 900px and 560px breakpoints; the header moves navigation to a separate row at 760px.

Before finishing a UI change, inspect actual browser rendering at desktop and mobile widths in both themes. Verify keyboard focus, navigation anchors, image loading, and text wrapping.

Regenerate the checked-in bundle when editing `_liquid-glass/`. It includes the original [Liquid Glass UI source](https://github.com/bilalgursen/liquid-glass/tree/6dedc5d0e7f54b04740bf250d82dab23f9f0a72e). GitHub Pages serves the generated file directly.

```sh
npm --prefix _liquid-glass ci
npm --prefix _liquid-glass run build
```

## Content

- Keep the homepage curated: selected publications, active projects, and current research.
- Keep education in reverse chronological order along an upward vertical timeline. Place milestone labels above each horizontal arrow and put dates and majors on the same row below it. Center each major in its study interval and set it in Google Sans Code Italic. BFSU's September 2020 change-of-major milestone separates English Language from Computer Science. Graduation is in June 2024.
- Put research notes, paper reading, agent logs, and retrospectives under `/posts/`.
- Keep publication facts, authorship, and source links accurate when changing presentation.
- Keep the stack lightweight; add richer interactions only when the content needs them.

## Deployment

Push to `main` to publish through GitHub Pages from the repository root. No build step is required.
