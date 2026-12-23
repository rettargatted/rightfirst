# Websites and landing pages

A number in brackets [n] points to a source below. A rule without one is a working habit, not a norm.

## Before the code
1. Decide the kind of page: to persuade, to work, to read, to show [8]. Work needs density and the familiar, persuasion needs one strong thought. Asked to improve: keep what is recognisable; asked to redo: anything may change.
2. Write four lines: who comes, the one thing they should do, how the subject differs from its neighbours, what the visitor will remember.
3. Choose one design idea from the subject itself (material, tool, gesture, place), not from fashion. Test: if the page fits just as well under someone else's name, there is no idea.
4. Set variables before layout: 1 main colour, 1 accent, neutrals; 1 or 2 fonts that contain the alphabet of the text; a size scale; a 4 or 8 px spacing step; corner radii; motion durations.
5. Real text and pictures before decoration. No invented reviews, figures or client logos; what is missing gets a visible placeholder and is listed in the answer.

## What makes a page strong
6. The first screen answers "what is it, who is it for, what do I do". One main action, the others visually weaker.
7. Strong size contrast: the heading is much larger than the text, not one step larger. Line length 45–75 characters.
8. Rhythm: neighbouring sections are built differently (grid, strip, large detail, table). Three identical icon cards in a row give a template away.
9. Do not take by default what gives a template away [1][8]: Inter and Roboto; a purple gradient; a cream background with serifs and terracotta; black with an acid accent; gradient text; a small label above every heading; 01/02/03 without a real order; a side stripe on a rounded card; emoji instead of icons. If the customer asks for exactly this, do it.
10. People scan pages rather than read them: 79% do. Short text is 58% more usable, text laid out for scanning 47% [2]. The point of a section is in its heading. There is more space above a heading than below it. Squint: the main thing should still be visible [8].
11. One memorable movement per page beats ten appearances on scroll. Animate `transform` and `opacity`. The content is visible without scripts.
12. Every state exists: hover, press, keyboard focus, loading, empty, error, success.
13. If 3D is needed, add the `3d.md` set.

## Speed
14. The largest picture or heading of the first screen is in the original HTML; a CSS background and the font are loaded early with `preload` [3]. That picture does not get `loading="lazy"` [4].
15. Pictures and video have `width` and `height` or `aspect-ratio`, otherwise the page jumps. Pictures below the screen are lazy.
16. Fonts in WOFF2, only the weights in use.

## Search
17. Every page has its own `title` and description, a clear address and `canonical`; `robots.txt` and `noindex` do not hide what is needed; there is a sitemap. Do not promise a place in the results [9].

## Checks
Command: `node measure.mjs <page> [folder for screenshots]`, from the folder of this file. It checks the lines marked "script".

| Criterion | Threshold | How |
|---|---|---|
| No sideways scroll at 320 wide | 0 px [5] | script |
| Text contrast | 4.5:1; large text 3:1 [5] | script (solid background); by eye on photos and gradients |
| Size of a press target | from 24×24 px [5]; 44 is comfortable | script |
| Motion stops under `prefers-reduced-motion` | no endless animations | script |
| One `h1`; `title`, description, language, `alt` are present | all | script |
| LCP, CLS | up to 2.5 s; up to 0.1 [6] | script, a trial run on this computer |
| INP | up to 200 ms [6] | only on a live site with visitors |
| Fonts loaded, no console errors | 0 | script |
| Main action and key part of the first screen fully visible | 390×844 and 1440×900 | screenshots |
| Everything reachable with Tab, focus visible | yes | by hand |
| The main action can be completed | yes | by hand |

Judge the look by phone and computer screenshots, with the weights of the Awwwards jury: design 40, usability 30, creativity 20, content 10 [7]. A model scores itself too high: name three weak spots and fix them, and do not give the person the score as proof.

## Sources
1. Anthropic, guidance on interface design (from search results).
2. nngroup.com, How Users Read on the Web.
3. web.dev, Optimize LCP.
4. web.dev, Browser-level image lazy loading.
5. w3.org, WCAG 2.2: 1.4.3, 1.4.10, 1.4.11, 2.2.2, 2.5.8.
6. web.dev, Web Vitals: threshold at the 75th percentile of visits.
7. awwwards.com, evaluation system.
8. pbakaus/impeccable; anthropics/skills: frontend-design (Apache-2.0).
9. addyosmani/web-quality-skills: seo (MIT).
