# Physics: A Reasoning-First Companion (JEE/NEET)

A LaTeX physics textbook for JEE and NEET preparation, published as one PDF in volumes:

- **Foundations**: the mathematical toolkit every volume uses (numbered F).
- **Volume I, Mechanics**: 17 chapters in five parts, from measurement and kinematics through
  Newton's laws, energy and collisions, rotation and rolling, to gravitation and Kepler's laws.
- **Volume II, Properties of Matter and Thermal Physics**: solids, fluids, thermal properties,
  thermodynamics and kinetic theory (5 chapters, three parts).
- **Volume III, Oscillations and Waves**: simple harmonic motion and the systems that execute it;
  damped, forced and resonant oscillations; travelling waves, their speed, superposition and standing
  waves, beats and the Doppler effect (7 chapters, two parts).
- **Volume IV, Electricity and Magnetism**: charge, field, Gauss's law, potential, capacitors;
  current and circuits; the magnetic force, fields of currents, magnetism in matter; induction,
  alternating current and electromagnetic waves (13 chapters, four parts).
- **Volume V, Optics**: reflection and mirrors, refraction and lenses, prisms and optical instruments;
  wavefronts and interference, diffraction and polarisation (5 chapters, two parts).
- **Volume VI, Modern Physics**: the dual nature of radiation and matter, atoms; the nucleus,
  radioactive decay and its law, nuclear reactions and applications; semiconductor electronics
  (8 chapters, four parts), with a glossary.

Volumes I-III are the Class 11 course, IV-VI Class 12. Chapter numbers restart in each volume. All 908 figures are drawn natively in TikZ/PGFPlots; every
chapter ends with exam-style Problem Types (single-correct MCQs with the method and the trap).

**Read online:** https://aacharya-cs.github.io/physics/Physics.pdf (opens in the browser)<br>
**Download:** https://github.com/aacharya-cs/physics/releases/latest/download/Physics.pdf

Every push to `main` is built by CI, and the new PDF replaces the one on the **Latest build**
release and on the GitHub Pages site, so both links always serve the current book. Each run also
keeps the PDF as the workflow artifact `Physics`.

## Building locally

You need a TeX Live installation (2023 or later) with `latexmk`.

```bash
latexmk -pdf main.tex        # or: make pdf
make release                 # also writes the compressed Physics.pdf
```

All figures are drawn in TikZ/PGFPlots from `figures/` with the shared style
`bookstyle.tex`; no Python is needed to build the book. To work on one figure at its printed size:

```bash
make fig F=grav_shell        # writes figures/preview-grav_shell.pdf
```

The release step (`make release`) needs Python 3.10+ with `pymupdf` for PDF compression.

## Repository layout

```
main.tex                  document skeleton: \input's the preamble and every chapter, in order
preamble.tex              packages, page layout, box environments, macros
chapters/frontmatter.tex  title page, how to use the book, contents
chapters/foundations.tex  the mathematical toolkit (numbered F)
chapters/volN/            volume.tex (divider), opening.tex (Vols II-VI), chNN-*.tex one per chapter;
                          a Part divider sits at the top of its first chapter
figures/                  bookstyle.tex (shared palette and styles), preview.tex (make fig F=name),
                          foundations/ vol1/ vol2/ vol3/: one .tex per figure; cached in figures-cache/
tools/chapter.sh          build one chapter on its own: tools/chapter.sh vol2/ch01-solids
tools/stylecheck.py       house-style checks (em dashes, spelling, hard-coded numbers, duplicate labels)
tools/census.py           content census (boxes, figures, words per chapter) and diff of two copies
tools/compress_pdf.py     font subsetting and stream compression for the release PDF
tools/index.html          landing page for the GitHub Pages site (redirects to the PDF)
archive/                  superseded matplotlib figures and scripts (not used by the book)
build/                    single-chapter PDFs and logs (not tracked)
.github/workflows/        CI: compile, compress, upload artifact, optional Pages deploy
CLAUDE.md                 conventions and working notes for anyone (human or AI) editing the book
```

## Publishing

1. Create an empty repository on GitHub and push this folder to its `main` branch.
2. In the repository, open **Settings → Pages → Build and deployment** and set **Source** to
   **GitHub Actions**.
3. Under **Settings → Secrets and variables → Actions → Variables**, add `DEPLOY_PAGES` = `true`
   (deployment is off without it).
4. Push any commit (or run the workflow from the **Actions** tab). When it finishes, the PDF is at
   `https://<github-user>.github.io/<repo-name>/Physics.pdf`, and the site root
   redirects there. That link stays the same; it always serves the latest build.

Each workflow run also attaches the PDF as a downloadable artifact, and pull requests are built
(but not deployed) so a broken change is caught before it reaches the live link.

Pages from a private repository need a paid GitHub plan; on the free plan, make the repository public.

## Copyright

Copyright © 2026 Ayan Acharya. All rights reserved. No part of this book may be reproduced, stored or
transmitted in any form without the author's prior written permission, except for brief quotations in reviews and for
private study.
