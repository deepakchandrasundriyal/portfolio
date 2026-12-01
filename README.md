# Deepak Sundriyal: portfolio website

A static, responsive portfolio. It needs no framework and no build server: open `docs/index.html` in a browser.

## Files

| Path | What it is |
|---|---|
| `docs/index.html` | The page. It is generated from `gen.py`, so make content changes there. |
| `gen.py` | All the content: metrics, systems, websites, services, experience, skills and contact. |
| `docs/assets/css/style.css` | Design. Colours and fonts are at the top. |
| `docs/assets/js/main.js` | Animations (scroll reveals, counters, live website previews, hero effects, magnetic buttons), mobile menu, industry filters and the contact form. All motion turns off when the visitor's device asks for reduced motion. |
| `docs/assets/img/work/` | Full-page and mobile screenshots of the 11 live websites (the full-page image scrolls on hover). |
| `docs/assets/img/systems/` | Put the SparrowSuite, Fairlink and other system screenshots here. |
| `docs/assets/Deepak-Sundriyal-Resume.pdf` | The "Download resume" file. |

## Updating content

1. Open `gen.py` and edit the lists near the top.
2. Run `python3 gen.py`. This rewrites `docs/index.html`.

To add a system screenshot, save it as for example `docs/assets/img/systems/sparrowsuite.jpg` (about 1600 px wide), then set `"shot": "docs/assets/img/systems/sparrowsuite.jpg"` on that project in `gen.py` and run the script. Projects without a screenshot still lay out cleanly.

To add LinkedIn, set `LINKEDIN = "https://www.linkedin.com/in/..."` in `gen.py` and run the script.

## Publishing on GitHub Pages

1. Create a repository named `deepakchandrasundriyal.github.io`.
2. Upload everything in this folder to it, except `gen.py` and this README if you prefer.
3. In the repository, go to Settings → Pages and choose the `main` branch, root folder.
4. The site will be live at `https://deepakchandrasundriyal.github.io/`.
