# CLAUDE.md: working notes for editing this book

This repository is a physics textbook in LaTeX (JEE/NEET level), published as one PDF in volumes:
Foundations (the shared mathematical toolkit), Volume I Mechanics, Volume II Properties of Matter and
Thermal Physics, Volume III Oscillations and Waves (2026-12, converted from a standalone source volume, since
discarded), Volume IV Electricity and Magnetism (2026-12), Volume V Optics and Volume VI Modern Physics (2026-12;
Volume VI holds the earlier Nuclei and Radioactivity volume as its Chapters 3-7). Volumes I-III are the
Class 11 course and IV-VI Class 12; the order was set on 2026-12-06 (Nuclei was Volume III, Oscillations Volume V,
and the folders `chapters/vol3`, `vol5` and `figures/vol3`, `vol5` were swapped to match). It was written for a student, so every change should serve a reader learning the material for the first time: say why
before how, derive rather than quote, and be candid about where a model or method stops working.

## Build and check

```bash
latexmk -pdf main.tex                      # must finish with no errors
grep -c "undefined" main.log               # expect 0 undefined references
grep "Overfull" main.log                   # nothing over ~3pt is acceptable
```

Baseline (2026-12-13, after the deep coherence/notation passes and about 150 new figures): 1381 pages (Foundations and Vol I to p. 274, Vol II pp. 275-426,
Vol III Oscillations and Waves pp. 427-638, Vol IV pp. 639-984, Vol V Optics pp. 985-1142, Vol VI Modern Physics
pp. 1143-1381), 0 errors, 0 undefined references, no overfull boxes, 908 figures (all native, all cited in the text),
about 560,000 words; every chapter of Volumes III-VI passes `tools/qualitygate.py`. Building from an
empty figures-cache through main.tex is very slow (each figure re-reads the whole book); fill the cache first
with parallel single-chapter builds (`tools/chapter.sh`), which write the same cache files, then run latexmk. Every source label should appear in
`main.aux` (a label at the very start of a box can be lost when the box starts at a page foot).
Expected harmless warnings: about 50 tcolorbox "Discard zero height first box part" (a box starting
at a page foot; checked, nothing visible is lost), each with a pdfTeX "pop empty color page stack" warning on the same
page (the discarded empty box part takes its colour push with it; all text is black, so nothing changes), font size substitutions for the sans-serif `\mathsf` dimension letters, and two hyperref
"bookmark levels" notes (a volume bookmark is followed directly by its unnumbered opening).

Layout (chosen by the owner from three test settings): Palatino 10.5pt via the `fontsize` package,
line spread 1.0, A4 margins inner 25 / outer 22 / top 22 / bottom 25 mm. Ruled boxes keep 13pt above
(their small-caps label needs it), other boxes 6-6.5pt; the label of a left-hairline box (Derivation, Example, Remark, Problem type, Challenge) is real text inside the box, never an overlay, because an overlay's clearance is dropped when a box starts a page and the body then overprints the label; sections 14pt above. Figure labels are \small
(9.6pt, subscripts 6.7pt), so they stay in proportion to the body; preview.tex matches. A clean build: fill the cache with parallel `tools/chapter.sh` runs (a few minutes), then latexmk.
`python3 tools/census.py` prints the content census; `python3 tools/census.py OLD NEW` diffs two copies.
CI: `.github/workflows/build.yml` builds every push (latexmk with shell-escape, TeX Live pinned to 2023 to match the local install, so the published PDF has the verified layout; TeX Live 2026 gave 2 fewer pages and 3 overfull boxes), fails on errors or
undefined references, attaches `Physics.pdf` as the run's artifact, and on `main` replaces the PDF on the
"Latest build" release (tag `latest-build`; link `releases/latest/download/Physics.pdf`). Deploying `main` to GitHub
Pages (https://aacharya-cs.github.io/physics/Physics.pdf, opens in the browser) is on: the repository variable `DEPLOY_PAGES` is `true`. The first run passed (2026-11-16).
Every Experimental Skills item of JEE Main, NEET and JEE Advanced has an "In the laboratory" subsection (`sec:lab-*`) in the chapter that teaches its theory (vernier and screw gauge in Vol I Ch 1, cited from later labs); uncertainties print as (82 \pm 2) and an explicit plus is kept (sign conventions need it) via `\sisetup{uncertainty-mode=separate, retain-explicit-plus}`. Terms fixed by the audit: escape speed and terminal speed (each glossed once as "velocity"), electron-volt, metre scale, callipers, spring constant for real springs; `Section~\ref`, never `\S\ref`; the Foundations cited as `\chref{ch:toolkit}`.
`python3 tools/stylecheck.py [path]` checks the house style (em dashes, spelling, hard-coded numbers,
duplicate labels); it should report 0 issues. Mark a deliberate exception with `% stylecheck: ok`.

## Structure

- `main.tex` only `\input`s files; do not put content in it.
- `preamble.tex` holds every package, environment and macro. Add new macros there, never in a chapter.
- Layout: `main.tex` and `preamble.tex` in the root; `chapters/` (front matter, Foundations, `vol1`-`vol6`);
  `figures/` (`bookstyle.tex`, `preview.tex`, one folder per part); `tools/`; `archive/` (superseded,
  unused); `build/` (single-chapter PDFs and logs, ignored by git).
- Files: `chapters/frontmatter.tex`, `chapters/foundations.tex`, then `chapters/volN/volume.tex` (the `\volumedivider`),
  `chapters/volN/opening.tex` (Volumes II-V: an unnumbered `\volumeopening{About This Volume}`
  with the volume's purpose, map and notation table; no numbered boxes or figures in it), then
  `chapters/volN/chNN-slug.tex`. `tools/chapter.sh volN/chNN-slug` builds one chapter on its own
  (jobname `test-...`, PDF in `build/`), so several chapters can be worked on at once.
- **Numbering.** Foundations is numbered F (`\foundationschapter`), so its sections, boxes and figures
  read F.1, F.2. Chapter and part numbers restart in every volume (`\volumedivider` resets them); the
  hyperlink anchors include the volume, so equal numbers in different volumes never collide.
- Chapters are started with `\ncertchapter{n}{Title}\chlabel{ch:slug}` (`\chlabel`, not `\label`:
  it records the volume). `\chref{ch:slug}` prints "Chapter~11" within a volume, "Volume~I,
  Chapter~11" from another volume, and "the Foundations" for `ch:toolkit`. Never type "Volume I,
  Chapter 11" by hand.
- Parts use `\partdivider{Letter}{Title}{thesis}{chapter list}`, the first thing in the first chapter
  file of its part. Volume I: Parts A to E (ch01, ch07, ch11, ch13, ch16). Volume II: A (ch01-ch02),
  B (ch03), C (ch04-ch05). Volume VI (Modern Physics): A Quanta and Atoms (ch01-ch02), B The Nucleus and Its Decay (ch03-ch05),
  C Nuclear Energy and Its Uses (ch06-ch07), D Semiconductor Electronics (ch08). Volume V (Optics): A Ray Optics
  (ch01-ch03), B Wave Optics (ch04-ch05). Volume IV: A Electrostatics
  (ch01-ch05), B Current Electricity (ch06-ch07), C Magnetism (ch08-ch10), D Electromagnetic Induction and
  Waves (ch11-ch13); every Volume IV chapter has both Practice and Challenge Problems. Volume III (Oscillations and Waves): A Oscillations
  (ch01-ch03), B Waves (ch04-ch07); both Practice and Challenge Problems in every chapter.
- Every chapter ends in the same order: `\section{Summary}`, `\section{Problem Types}`, then
  `Practice Problems` (with `\subsection*{Answers}`) and/or `Challenge Problems`. Each part closes with
  `\section*{Looking Back on Part X}`, and the last chapter of each volume closes with
  `Looking Back on the Volume`. That closing points forward to the next volume (Volume VI: back over the book), and each volume
  opening's "What This Volume Builds On" points back, with `\chref`. A reference to a later volume is framed as a
  preview ("treated later, in", "as \chref{..} will show"), never as something already known; an idea taught
  earlier is recalled with its `\chref` and its original symbol and form, not taught again. Volume I: Practice Problems in Ch 6, 10, 12, 14, 16; Challenge
  Problems in Ch 8, 10, 12, 15, 17.
- A table's `\label` goes after `\end{tabular}` inside its `tablebox` (directly after `\begin{tablebox}{...}` it was once not written to the aux file); cite it as `Table~\ref{tab:...}`.
- Labels must be unique across the whole book: use descriptive names (`fig:bernoulli-tube`,
  `sec:carnot`, `ex:dam-force`), never `fig:2`. Check with `grep -rn 'label{NAME}' chapters` first.

## Notation across volumes

Within a volume one symbol means one quantity. Across volumes a letter may be reused only when each
volume's notation table says so (e.g. `\lambda` is the mean free path in Volume II and the decay
constant in Volume VI; `k` is the spring constant in Volume I and the neutron multiplication factor in
Volume VI). Frequency is `f` in the Foundations and Volumes I, III, IV and VI, and `\nu` in Volume V only (where `f` is
the focal length); a chapter that mentions NCERT's `\nu` says so once and then writes `f`. Volume I has no notation
table: `k` is its spring constant, and also NCERT's radius of gyration (`I=Mk^2`, one paragraph of Ch 14) and a named
constant in two worked examples (Ch 10, 13), never in a chapter where a spring appears. When a quantity from an earlier volume reappears, it keeps its earlier symbol (kinetic
energy `K`, period `T_{\text{per}}` where `T` is taken, length `\ell`, spring constant `k`, CM).
Book-wide symbol rules (settled 2026-12-13): generic vectors are `\vc{A}`, `\vc{B}` (the macros `\A`, `\B` mean only the
area vector and the magnetic field); Stefan's constant is always `\sigma_{\!s}`; the Gaussian-integral constant is `a`
(`\int e^{-av^2}dv=\sqrt{\pi/a}`, Foundations and Volume II; `c` is the speed of light); in inline maths a denominator of
more than one factor is bracketed, `1/(4\pi\varepsilon_0)`, `e^2/(4\pi\varepsilon_0)`, `Z_1Z_2e^2/[4\pi\varepsilon_0(R_1+R_2)]`;
a letter naming a point counts as a use, so a point is not named by a letter that is a quantity in the same chapter
(Vol III Ch 6 listener `Q`, Vol V Ch 1 foot of the perpendicular `K`) unless the opening's double-use table declares
it (Vol V's pole `P`); a running index in a sum or a sequence of stages is `j` or `i` when `k` is a constant nearby;
an electric dipole moment is `p=2qa`; Vol I Ch 13's walker on a boat is `m_{\text{p}}`, `s_{\text{p}}`, the boat `m_{\text{b}}`, `s_{\text{b}}`.
Volume II: temperature `T` (kelvin), Celsius `t_C`; `\alpha_\ell, \alpha_A, \alpha_V` expansion
coefficients; `\gamma = C_p/C_v` only; specific heat `s`, molar heat capacity `C`; conductivity `K`;
Boltzmann `k_B`; stress `\sigma`, Stefan's constant `\sigma_{\!s}`; Young's modulus `Y`, bulk modulus `B`, shear modulus `G`, Poisson's ratio `\nu`; tension `F_T` (never `T`), bending moment `M_{\text{b}}`, torque `\tau` (Ch 1); terminal speed `v_t`, time constant `\tau` (Ch 2); surface tension `S`; reservoirs `T_h, T_c`, heats `Q_h, Q_c` (magnitudes); polytropic index `x` (`PV^x`), so `n` is always moles; `C_v, C_p`; heat current `H`, cooling constant `\kappa`. Declared double use: `\eta` is viscosity in Ch 2 and efficiency in Ch 4 (never in one chapter).
Volume V (Optics): Cartesian sign convention (NCERT); object distance `u`, image distance `v`, focal length `f`
(so frequency, where needed, is written `\nu` in Volume V only), radius of curvature `R`, refractive index `n` (JEE
papers often write `\mu`; say so once), magnification `m`, magnifying power `M`, lens power `P` (dioptre), angles of
incidence and refraction `i, r`, critical angle `i_c`, prism angle `A`, deviation `\delta`, minimum deviation `\delta_m`,
dispersive power `\omega` (Ch 3 only), least distance of distinct vision `D` (Ch 3), objective and eyepiece focal
lengths `f_o, f_e`; wavelength `\lambda`, speed of light `c`, speed in a medium `v`; slit separation `d`, slit-to-screen
distance `D` (Ch 4-5), fringe width `\beta`, path difference `\Delta x`, phase difference `\phi`, intensity `\Inten`,
slit width `a`, Brewster angle `i_B`; lens shape factor `\kappa=1/R_1-1/R_2` (Ch 3; `K` is kinetic energy); `\Inten_0`
is one beam's intensity in Ch 4 and the central single-slit intensity in Ch 5, `\Inten_{\text{in}}` the light incident on a polaroid;
`\alpha=\pi a\sin\theta/\lambda` (Ch 5).
Volume VI (Modern Physics), new chapters: Planck's constant `h`, photon frequency `f`, work function `\phi_0`,
threshold frequency `f_0`, stopping potential `V_0`, maximum kinetic energy `K_{\max}`, momentum `p`, de Broglie
wavelength `\lambda`; principal quantum number `n`, orbit radius `r_n`, energy level `E_n`, Bohr radius `a_0`, Rydberg
constant `R_\infty` (never bare `R`: that is the nuclear radius in Ch 3-7); atomic number `Z`; band gap `E_g`, carrier
densities `n_e, n_h, n_i`, barrier potential `V_B`, Zener voltage `V_Z`, Boolean inputs and output `A, B, Y` (Ch 8 only;
`A` is the mass number in Ch 3-7). Ch 8 also: period `T_{\text{per}}` (`T` is temperature), photocurrent `I_{ph}`, ideality
factor `\eta`, mobilities `\mu_e, \mu_h`, donor/acceptor levels `E_d, E_a` and densities `N_d, N_a`, cross-section `S`.
Ch 2: series limit `\lambda_{\text{limit}}`, X-ray cut-off `\lambda_{\min}`, `k_e=e^2/(4\pi\varepsilon_0)` (collapse derivation only),
levels `n_i, n_f` of a transition. Ch 3: `V_{\text{nucleon}}`, half-density radius `R_{1/2}`, nuclear density `\rho` (resistivity
`\rho` in Ch 8). Coulomb barrier `U_B=Z_1Z_2e^2/[4\pi\varepsilon_0(R_1+R_2)]` (Ch 6-7); intensity `\Inten` of light (Ch 1) and of
a gamma beam (Ch 7); neutrinos `\nu_e`, `\bar\nu_e` are particles, not frequencies.
`\lambda` is a wavelength in Vol VI Ch 1, 2, 8 and the decay constant in Ch 3-7. Vol V Ch 4-5: fringe or order number
`m` (magnification `m` belongs to Part A), Malus angle `\psi`, aperture diameter `a`.
Volume VI (Modern Physics), Chapters 3-7 (the former nuclear volume): mass number `A`, atomic number `Z`, neutron number written `A-Z` (never `N`, which is
the number of undecayed nuclei `N(t)`); `\nuc{A}{Z}{X}`, `\iso{A}{X}`; decay constant `\lambda`,
half-life `\Thalf`, mean life `\tau`, activity `\Act`, production rate `\Prod`, binding energy
`\Eb`, `Q`-value `Q`, electron lepton number `L_e` (never plain `L`, which is angular momentum); units through siunitx (`\si{\MeV}`, `\si{\fm}`, `\si{\amu}`,
`\si{\becquerel}`, `\si{\curie}`, `\si{\gray}`, `\si{\sievert}`, `\si{\year}`).
Volume IV (macros in `preamble.tex`): charge `q, Q`, elementary charge `e`; Coulomb's law written with
`1/(4\pi\varepsilon_0)` (never `k`); relative permittivity (dielectric constant) `\varepsilon_r` (never `K`,
which is kinetic energy); field `\vE` with magnitude `E`, so energies are `U` (potential or stored), `K`, `W`,
energy density `u`; potential `V`, a volume `\Vol`; charge densities `\lambda, \sigma, \rho`; electric dipole
moment `\vp`; polarisation `\vP` (Ch 5 only); power `P`; flux `\Phi_E, \Phi_B`; area vector `\A`, `d\A`;
length element `d\vl`; current `I`, current density `\vJ`, drift speed `v_d`, carrier density `n`, mobility
`\mu_{\mathrm{d}}`; emf `\emf`, internal resistance `r`; magnetic field `\B`; `\mu_0`, relative permeability `\mu_r`
(permeability is always written `\mu_0\mu_r`, never bare `\mu`); magnetic moment `\vmu` (magnitude `\mu`);
magnetisation `\vM`, intensity `\vH`, susceptibility `\chi`; Earth's field `B_H, B_V`, declination `D`, dip
`\delta`; turns `N`; self and mutual inductance `L, M`, coupling coefficient `\kappa`, torsion constant `k` (Ch 8), helix pitch `h`, surface current density `J_s`; Curie constant `\mathcal{C}`, moment of inertia `I_{\text{rot}}`, mass density `\rho_m`, pole strength `q_m`
(scopebox only); galvanometer resistance `R_G`, full-scale current `I_G`, figure of merit `\mathcal{F}` (Ch 8 lab; manuals write `k`), bridge and post-office-box arms `R_1, R_2, R_3`, unknown `X`, wire under test `\ell_{\mathrm w}`, `d` (Ch 7 labs), refractive index `n` (Ch 13 only), radiation pressure `P_{\text{rad}}`, Poynting vector `\vc{S}`; in Ch 7 `n` cells in series and `m` rows in parallel
(carrier density is not used there), potential gradient `k` (Ch 7); stretch factor `k` (Ch 6); also tension `T` (Ch 1), resistivity `\rho` in Ch 11, spring constant `k`
(Volume I meaning) where a real spring appears (Ch 5, 12), Planck's `h` (Ch 13); electron mass `m_e` (never bare `m`),
magnetic latitude `\lambda_m` (Ch 10), polygon sides `k` (one Ch 9 challenge problem), `\alpha` the temperature
coefficient (Ch 6) and elsewhere a generic angle; strain `\epsilon` (Ch 6), Boltzmann `k_B` (Ch 6, 10), Bohr magneton `\mu_B`,
moments per unit volume `n_\mu`, retentivity `B_R` (NCERT's symbol; `B_r, B_\theta` are the dipole field's polar components),
coercivity `H_c`, Curie temperature `T_C` (Ch 10); scale divisions `N_{\text{div}}` (Ch 8); ammeter and voltmeter resistances
`R_A, R_V` (Ch 7); transformer `N_p, N_s, V_p, V_s` (Ch 12); dipole moment `p=2qa`. The normal force is named in words in
Volume IV, never `N` (turns, or a count). AC instantaneous `v(t), i(t)`, amplitudes `V_0, I_0`,
`V_{\text{rms}}, I_{\text{rms}}`, reactances `X_L, X_C`, impedance `Z`, phase `\phi`, resonance `\omega_0`, quality
factor `\Qf`; wave intensity `\Inten`, wave number `k`, displacement current `I_d`; temperature `T`, Celsius
`t_C`. Declared double uses (never two meanings in one chapter): `\rho` volume charge density (Ch 2-5),
resistivity (Ch 6-7); `\sigma` surface charge density (Ch 2-5), conductivity (Ch 6-7); `\lambda` linear charge
density (Ch 2-5), wavelength (Ch 13); `n` carrier density (Ch 6, 8), cells in series (Ch 7), turns per unit length (Ch 9-11); `\tau`
torque (Ch 2, 4, 8, 10), relaxation time (Ch 6), time constant (Ch 7, 11); `M` magnetisation (Ch 10),
mutual inductance (Ch 11-12); `T` temperature (Ch 6, 10), period (Ch 8, 12, 13); `L` angular momentum (only
the orbital moment of Ch 10), inductance (Ch 11-12); `\vp` dipole moment (Ch 2-5), momentum (Ch 13). The opening's notation tables are the full
list; keep them in step with the chapters.
Volume III (Oscillations and Waves): displacement `x` (oscillations), `y(x,t)` (waves); amplitude `A`; angular frequency `\omega`, frequency `f`
(NCERT writes `\nu`; say so once), period `T` (the period only, except temperature `T` in Ch 5's sound section, where no
period appears); phase constant `\phi`; spring constant `k` (Ch 1-3), angular wave number `k` (Ch 4-7); energies
`K, U, E`; pendulum, string and pipe length `\ell` (never `L`); string tension `F_T` (never `T`: that is the period);
linear mass density `\mu`; damping constant `b`, natural angular frequency `\omega_0`, driving `\omega_d`, damped
`\omega'`, quality factor `\Qf`; wave speed `v` (Ch 4-7; `v` is the oscillator's velocity in Ch 1-3), particle velocity `v_p`; Mach number `\mathrm{Ma}`; wavelength `\lambda`; intensity `\Inten`;
mode number `n`, mode frequency `f_n`; beat frequency `f_b`; Doppler observer and source speeds `v_o, v_s`
(`v_o` is orbital speed in Volume I); bulk and Young's moduli `B, Y`, adiabatic index `\gamma`, density `\rho`
(Volume II symbols); moment of inertia `I` (Volume I). Ch 3: damping rate `\beta=b/2m` (sound level `\beta` in Ch 4), roots `s_1, s_2` of the characteristic equation
(`s(x,t)` is sound displacement in Ch 4-6), amplitude-resonance frequency `\omega_r`, damping time constant `\tau=m/b` (torque `\tau`
only in Ch 2), phase lag `\delta`, critical damping constant `b_c`, driving amplitude `F_0`, average power `\bar P`. Ch 2: torsion constant `\kappa`, spring length `\ell_s`, liquid column `\ell_c`, Earth radius `R_E`, pivot-to-CM distance `d`. Ch 4-6: longitudinal (sound) displacement `s(x,t)`, cross-section area `\mathcal{A}` (Ch 2, 4-6; `A` is the amplitude), reduced mass `m_{\text{red}}` (Ch 2), sound displacement amplitude `s_0`, pressure change `\Delta p` with amplitude `\Delta p_0`, power `P` (Ch 4, 6), ambient pressure `P_0` (Ch 4-5), distance along a spring `s` (Ch 2 effective-mass derivation only), observer and source angles `\beta`, `\alpha` to the line of sight (Ch 7). Ch 1-2: equilibrium position `x_{\text{eq}}`;
`x_0` is the starting displacement in Ch 1 and 3 but the static extension of a vertical spring in Ch 2 (declared); `v_{\max}, a_{\max}`;
`g_{\text{eff}}` (Ch 2); critical resistance `R_c` (Ch 3; `R_c` is a radius of curvature in Ch 5). Ch 4: `\varphi` short for
the phase `kx-\omega t`. Ch 6: reflected-wave phase constant `\phi`, junction amplitudes `A_i, A_r, A_t`, mode `\lambda_n, \omega_n`,
listener point `Q` (`P` is power there); Ch 7 approach and recession frequencies `f_a, f_r`. Part B (enriched 2026-12-08) also: gas or slab volume `V` and any pressure change `\Delta P` (Ch 4-5; `\Delta p` is the wave's excess pressure), average energy per length `\bar u`, hanging block mass `m_b`, radius of curvature `R_c` (Ch 5; `R` is the gas constant), half-sum and half-difference angles `\theta_\pm` (Ch 6 sum-to-product, `eq:sum-to-product`), resultant amplitude `A_{\text{res}}`, wind speed `w`, speed of approach or of a reflector `u`, Doppler-shifted wavelength `\lambda'`, heard and echo frequencies `f'`, `f''` (Ch 7). The string speed is derived once, in Ch 4 (`key:string-speed`); Ch 5 owns the speed of sound, Ch 6 the sum-to-product identity and the fitting rule for modes, Ch 7 one general Doppler derivation.

## Style conventions (keep these consistent)

- **A formal book, not a slide deck.** Text is black. Colour lives in the figures, not the prose;
  boxes are hairline rules, never filled panels.
- **Impersonal voice; no "you".** Write objectively ("the ball falls", "a listener hears", "this shows"), never
  "you/your" (owner, 2026-12-13); a direct quotation is marked `% stylecheck: ok`. **No comparisons with school
  classes** ("Class 9 said...", "Class 10 trigonometry"): state what is needed and point to the Foundations instead.
  `tools/stylecheck.py` checks both.
- **No em dashes.** Use a comma, colon, semicolon, parentheses or a new sentence. En dashes (`--`)
  only for ranges and named pairs (work--energy).
- **British spelling** (centre, metre, colour, behaviour, modelling).
- **Never hard-code a number** for a chapter, section, figure, example or equation. Use `\label` and
  `\ref` (labels look like `sec:shell`, `ex:slack`, `fig:...`). Hard-coded numbers broke repeatedly
  during earlier restructures. Every chapter carries a label (`ch:toolkit`, `ch:measurement`,
  `ch:straightline`, `ch:vectors`, `ch:projectiles`, `ch:relative`, `ch:circkin`, `ch:newton`,
  `ch:connected`, `ch:friction`, `ch:circdyn`, `ch:energy`, `ch:collisions`, `ch:com`, `ch:rotation`,
  `ch:rolling`, `ch:gravitation`, `ch:kepler`); write `\chref{ch:energy}` ("Chapter~11") or
  `\chsref{a}{b}`. There are currently no hard-coded chapter numbers anywhere; keep it that way.
- Terminology: "normal force" (not "normal reaction"), "pseudo-force", "centre of mass (CM)" spelled out
  at first use in each chapter, "that is," rather than "i.e.". Every Problem Types entry is an `\archq`
  MCQ (the old `\arch` is no longer used), with answer letters spread over A to D.
- Maths in a sectioning title needs `\texorpdfstring{...}{plain text}` for the PDF bookmarks.
- **`toward` is written `towards`**, and -ise spellings are used (memorise, rationalised).
- **Settled word forms (2026-12-13).** `upward`/`downward` only directly before a noun ("a downward force", "the upward
  pull"); everywhere else `upwards`/`downwards` ("$g$ downwards", "accelerates upwards", "the force is upwards").
  `de~Broglie` (tie, lower-case `de` except at a sentence start). An equation is cited as `Equation~\eqref{...}`
  (plural `Equations~\eqref{a} and~\eqref{b}`), never `Eq.~` or lower-case `equation~`.
- **Percentages.** A numeral takes the sign, with no space: `$63\%$`, or `\num{0.2}\%` (never `\SI{x}{\percent}`,
  which prints a space). A number in words or a vague amount takes "per cent" ("one per cent", "a few per cent");
  the word `percent` is not used.
- **Units in maths.** Every number with a unit goes through siunitx (`\SI{3}{cm}`, `\SI{1}{atm}`, `\SI{2}{mol}`,
  also in box titles), never `$3$\,cm` or `3~cm`. Angles in degrees are `^\circ` (`$30^\circ$`); `\ang` only for
  arcminutes and arcseconds (`\ang{;43}`). Dioptres are `\SI{2.5}{D}`. Ohm prefixes are literal letters:
  `k\ohm`, `M\ohm` (not `\kilo\ohm`); other prefix macros (`\micro\farad`) print the same and may stay.
- **Citing the Foundations.** `\chref{ch:toolkit}` prints "the Foundations" (article included, lower case), so
  never write "the \chref{ch:toolkit}" and never start a sentence with it (type "The Foundations" there). A section
  of it is cited as "(\chref{ch:toolkit}, Section~\ref{sec:...})" in parentheses, or "the Foundations
  (Section~\ref{...})" in running text, never "(Foundations, Section ...)". A bare "Section~\ref{sec:approx}" (it
  prints "Section F.4") is acceptable where the Foundations is already named nearby, as in the volume openings.
- **MCQ explanations** (`\archans`) give the working for the answer and then say in a short clause why each wrong
  option fails, naming it as (A) to (D); the distractor's value usually shows the mistake it encodes. Assertion-reason
  items (Vol VI Ch 7) may instead settle the truth of A and of R, which fixes the option.
- **One symbol per quantity**, used book-wide: `\theta_r` for the angle of repose, `\ell` for the
  length of a rod or string (never `L`), `L` for angular momentum, `T_{\text{per}}` for a period
  wherever `T` is a tension, `c` for the shape factor in `I=cMR^2`, `v_o` for orbital speed, `\vF`, `\va`, `\vv`, `\vr`, `\vL`, `\vtau` for vectors.
- **Physics must be checked, not trusted.** Earlier drafts contained a bicycle-stability myth
  (gyroscopic effect as the reason bikes stay up) and a Newton's-cannon figure whose "too slow"
  paths went into orbit. Both were fixed; do not reintroduce either.

## Box semantics

All boxes share one counter (`bxcount`, numbered chapter.N). Use the box whose meaning fits:

| Environment / macro | Look | Use for |
|---|---|---|
| `defbox{Title}` | rules above and below | Definition |
| `keybox{Title}` | rules above and below | Result (a formula or law to carry forward) |
| `methodbox{Title}` | rules above and below | Method (a procedure) |
| `tablebox{Title}` | rules above and below | Table of results |
| `derivbox{Title}` | left hairline | Derivation |
| `exbox{Title}` (or `\wex`) | left hairline, ends with a square | Worked example |
| `\archq{Title}{Tell}{Method}{Trap}{Question}{A}{B}{C}{D}` (builds an `archbox`) | left hairline | Problem type with an exam-style MCQ; put `\archans{Letter}{reason}` at the end of the (D) argument, which stores the answer and prints it below the options |
| `challengebox{Title}` | left hairline | Challenge problem (`\challengeans` for answers) |
| `remarkbox{Title}` | left hairline | Remark, aside, history |
| `trapbox{title}` | small italic lead | Caution (common error); it prints "Caution: title.", so the title starts lowercase (except proper names: Newton's, Lenz's, Bohr) |
| `motivbox{Lead}`, `\why{}`, `\inwords{}`, `\scopebox{}` | small italic lead | Motivation, why it matters, plain-words restatement, syllabus scope |

`\ans{...}` right-aligns a short answer at the end of a practice problem.

## Figures

- Figures are floats: `\begin{figure}[htbp]\centering\includegraphics[width=..]{name.pdf}\figcaption{fig:label}{Caption.}\end{figure}`.
  `\figcaption` numbers and labels the figure; the caption should say what to notice, not just
  what is drawn.
- **Minimum printed text size is 6.5pt** (measure at the width used in the book, not at the
  native size). Thirteen figures failed this once and were redrawn.
- After any figure change, render the page and look at it. Check for overlapping labels, clipped
  arrows, and that the physics drawn matches the text.
- **All figures are native TikZ/PGFPlots** (see the next section). `archive/` holds the superseded
  matplotlib PDFs and scripts and one unused figure, kept only for reference; nothing
  in the book uses them, and they can be deleted once the owner is satisfied with the new figures.

## Native-LaTeX figures

The owner wants the book as close to native LaTeX as practical. Status and rules:

- **Shared style:** `figures/bookstyle.tex` (loaded by `preamble.tex`) holds the palette as
  `cInk cPrim cTeal cAcc cCrim cFor cSteel cPlum cAmber cGrey` plus fills (`cEarth cMoon cBlock cSlope
  cRock cSun`), and the named styles every figure must use: `force applied velocity accel momentum`
  (arrows), `dim dimtick leader guide orbitpath`, `body planet moon point mass ground`, `curve thin line`,
  and the PGFPlots style `bookplot`. Colours carry the same meaning in every chapter (see the file's
  header). No raw HTML colours or hand-set line widths in figure files. (The prefix `c` avoids the text
  greys in `preamble.tex`, where `ink` is pure black.)
- **One file per figure** in `figures/<part>/NAME.tex` (part = `foundations`, `vol1`-`vol6`:
  the part whose chapter uses it), containing only the `tikzpicture`. `\tikzfig{NAME}` finds the folder. Include it
  with `\tikzfig{NAME}` inside the usual `figure` float, keeping the existing `\figcaption` label.
- **Draw at printed size.** Never scale with `width=`/`scale=` afterwards. Figure text is `\small`
  (subscripts 7pt); `\footnotesize` is the floor and only for plain words.
- **Compute, don't import.** Curves come from closed forms in pgfmath (conics for orbits, Newton's
  method for Kepler's equation), with the physics written in the file's header comment.
- **Preview one figure:** `make fig F=NAME` writes `figures/preview-NAME.pdf` at printed size.
- **Caching:** `.latexmkrc` enables shell-escape, and `\tikzfig` pictures are cached in
  `figures-cache/` (other TikZ, such as tcolorbox frames, is never externalised). Without shell-escape
  the figures are drawn inline, so the book still builds. The cache keys on the picture's own code
  only: **after editing `bookstyle.tex`, run `rm -rf figures-cache`**.
- **Status:** Volume I's 93 original figures converted and 7 added (2026-11-16); Volumes II and III
  added about 70 more (2026-11-17), all native, about 171 in the book. Audited for the colour legend and
  shared styles, and checked in their pages. Many old figures had physics errors that are now fixed (cone angle,
  rolling friction direction, vertical-circle slack points, movable pulley, cross product drawn in the
  plane, door torque, collinear vs parallel vectors, and others).
- **Colour legend** is in the header of `bookstyle.tex`: crimson every force; accent friction/applied
  pushes and kinetic energy; forest velocity and omega; primary acceleration and alpha; teal momentum
  and L; plum U, E and potentials; steel dimensions; grey guides; gravitational field g primary (an acceleration);
  torque ink as an axial vector (`moment`), crimson as a curved turning arrow (`rotation,cCrim`), a plain sense of
  turning ink (`rotation`); relative-velocity triangles (Vol I Ch 5) frame or medium teal, added velocity accent,
  resultant forest. Documented exceptions: generic
  vectors in Ch 3, third-law pairs, Lami's three forces, cross product, paths coloured by category.
  Volume II: heat Q and heat current accent, work W plum; isotherms primary (hot/cold isotherms of a
  cycle crimson/primary), adiabats teal, isobars forest, isochores accent (they exchange only heat);
  hot reservoir `cAmber!55` fill, cold `cEarth`. Volume VI (nuclear physics): proton pale accent disc, neutron `cMoon`
  disc, alpha plum, electron and beta-minus primary, positron and beta-plus crimson, neutrino teal
  dashed, gamma and photon accent and always wavy (so never confused with a proton disc).
  Volume IV: E field accent (`efield`, `E line`), B field teal (`bfield`, `B line`), forces crimson,
  velocity forest, current primary (`current`, `current arrow`), potential and equipotentials plum
  (`equipotential`), dipole moments and area vectors ink (`moment`); positive charge crimson disc,
  negative primary disc (pics `pos charge`, `neg charge`); Gaussian surfaces and Amperian loops steel
  dashed (`gaussian`); `conductor`, `dielectric`, `north pole` (pale crimson), `south pole` (pale
  primary). Circuits use circuitikz (american symbols, `[circuit]` style, ink).
  Volume V (Optics): rays accent with a mid arrow (`ray`), virtual extensions accent dashed (`virtual ray`),
  normals grey (`guide`), principal axis (`optic axis`), lenses and slabs (`glass`), mirrors (`mirror`,
  `mirror back`), object forest (`object`), real image primary (`real image`), virtual image primary dashed
  (`virtual image`), wavefronts teal (`wavefront`). Volume VI semiconductors: `electron`, `hole`,
  `conduction band`, `valence band`; diodes and logic gates from circuitikz.
- **Shared pieces** (use them, never re-implement): `component resultant parallelogram rotation axis
  hidden slice ghost stable point unstable point U bar K bar ground strip rotation right angle contact
  point construction dot angle arc strip area fill mid arrow proton neutron photon`, pics
  `cm particle out of page into page`, and `\persp` for horizontal circles in perspective. Wished-for
  but not yet shared: pulley, spring, bracket.
- CI (`.github/workflows/build.yml`) restores `figures-cache` from the Actions cache (keyed on bookstyle,
  preamble and the figure sources), draws missing figures with parallel `tools/chapter.sh` runs, then runs latexmk.
- Volume IV chapters are checked with `python3 tools/qualitygate.py [files]` (structure, minimum
  figures/examples/derivations/cautions/MCQs/problems, figure citations, MCQ letter spread, style, a
  clean single-chapter build) and read against `tools/quality-rubric.md`; a chapter is done when both pass.
- The book's `ground` style (hatched surface) hides circuitikz's `ground` symbol: in circuits use
  `tlground` (or `rground`) for earth and `ocirc` for terminals. Field-line generators live in `tools/figgen/`.
- `tikzphysics`, `physketch` and `memoize` are not in the installed TeX Live 2023; do not depend on them.

## Quality bar for every pass

- Every concept has its need, definition, intuition, derivation (or an explicit "quoted, because"),
  a worked use, its standard misconception, its limits, and links back and forward.
- Flow: every section and box says why it comes next. Notation: every symbol is introduced (meaning,
  units, vector or scalar) at or before its first use, and recalled when it reappears from an earlier
  chapter. Every figure is cited in the text where it is meant to be looked at.

- Build clean (0 errors, 0 undefined references, no overfull box, no new warnings).
- Every number in a changed passage recomputed (python3; numpy is not installed, so standard library).
- Every result the book uses is derived, or explicitly flagged as stated without proof, with the
  reason. Every model states where it stops working (uniform Earth, no air resistance, rigid bodies).
- MCQ answer letters spread over A to D; explanations refer to options as (A) to (D).
- Content census shows no loss unless intended; changed pages rendered and looked at.

## Verification protocol for substantive edits

1. **Content census** before and after any restructure: count `defbox`, `keybox`, `derivbox`,
   `exbox`, `archbox`, `challengebox`, `trapbox`, figures and words. Nothing should disappear
   unless that was the intent.
2. **Check new formulas** symbolically or numerically (e.g. a short sympy script) before committing.
3. **Check environment nesting** after any scripted edit (a regex once swallowed two
   `\ncertchapter` lines into an `enumerate`).
4. **Compile, then read the rendered pages** you changed, including figure placement and
   whitespace.
