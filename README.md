# Sonar Coding Loops: interactive presentation

An alternative to slide decks for Sonar Solutions Engineers: a single HTML page to introduce Sonar to a customer, then go into detail on each product only when the customer wants to.

- **Introduction**: an overview of the three verification-powered coding loops (Agentic, CI verification, Code maintenance), presented step by step.
- **Product detail**: each product opens a panel with what it does, where it runs (SonarQube Server / Cloud), and a key stat.
- **Deep dive**: some products go one level further (e.g. SonarQube: the Enterprise plan & edition; SonarQube Advanced Security: Detect / Fix / Governance and supported ecosystems).

## Presenting

Open the `index.html` file, or the published page at https://emmanuel-difede-sonarsource.github.io/presentation-tour/ (GitHub Pages serves `index.html` at the root, so keep that file name). That's it.

An internet connection is required (Three.js and fonts are loaded from CDNs). Logos are embedded in the page.

From the Gitar panel, **Open the Gitar tour** opens the Gitar presentation full screen on the same page; `Esc` or **← Sonar Coding Loops** brings you back.

| Action | Control |
|---|---|
| Next / previous step | `→` / `←` (or Space, PageDown / PageUp) |
| Zoom out one level | `Esc`, or double-click |
| Overview / jump to a loop | `0` / `1` `2` `3` |
| Fullscreen | `F` |
| Free navigation | Scroll to zoom, drag to pan, click a loop or product |

Deep links open a specific view directly: `#2` (loop 2), `#2.1` (loop 2, first product), `#2.1.1` (the SonarQube Enterprise deep dive), `#2.2.1` (the Advanced Security deep dive). Add `?instant` to skip the intro animation.

## Editing the content

Clone with `git clone --recursive`: the Gitar tour lives in the `gitar-tour/` submodule and is embedded into `index.html` by `python3 tools/embed-gitar-tour.py` (rerun it after updating the submodule).

All text lives in the `LOOPS` array at the top of the script in `index.html` (the "Content — edit here" block). All of it is shown to customers, and every product claim must come from an official Sonar source.
