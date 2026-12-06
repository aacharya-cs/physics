#!/usr/bin/env python3
"""Mechanical quality gate for chapters (the countable part of CLAUDE.md's quality bar).

    python3 tools/qualitygate.py                    # every chapter of Volume IV
    python3 tools/qualitygate.py chapters/vol4/ch03-gauss.tex chapters/vol2
    python3 tools/qualitygate.py --strict ...       # warnings count as failures

For each chapter file it checks, and prints PASS or FAIL with the reasons:
  structure   \\ncertchapter first (after an optional \\partdivider); Summary, then
              Problem Types, then Practice and/or Challenge Problems; Answers present
  content     minimum counts of figures, worked examples, derivations, cautions,
              problem types and practice problems (thresholds below)
  figures     every \\tikzfig file exists; every figure is cited with \\ref in the text;
              figure files use no scale=/width=, raw colours, hand-set line widths, \\tiny
  MCQs        \\archans letters: all of A-D used, none more than 40%
  style       tools/stylecheck.py finds nothing in the file
  build       the file's last single-chapter build (build/test-*.log) has no errors,
              no overfull box over 1pt, and no undefined reference to its own labels;
              that log is newer than the file
  references  every \\ref/\\chref target is defined somewhere in the book
The qualitative bar (need, intuition, derivation, misconception, limits, links) is
judged by a reader, not here: see tools/quality-rubric.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import stylecheck  # noqa: E402

MIN = {'figures': 10, 'examples': 6, 'derivations': 2, 'cautions': 2,
       'problem types': 6, 'practice problems': 12, 'challenges': 3}
VOLDIR = {'vol1': 'I', 'vol2': 'II', 'vol3': 'III', 'vol4': 'IV'}


def strip(s):
    return '\n'.join(stylecheck.strip_comment(l) for l in s.splitlines())


def section_body(s, title):
    m = re.search(r'\\section\*?\{' + re.escape(title) + r'\}', s)
    if not m:
        return ''
    n = re.search(r'\\section\*?\{', s[m.end():])
    return s[m.end(): m.end() + n.start()] if n else s[m.end():]


def all_labels():
    labs = set()
    for f in (ROOT / 'chapters').rglob('*.tex'):
        t = strip(f.read_text())
        labs |= set(re.findall(r'\\(?:ch)?label\{([^}]+)\}', t))
        labs |= set(re.findall(r'\\figcaption\{([^}]+)\}', t))
    return labs


def figure_file(name):
    hits = list((ROOT / 'figures').glob(f'*/{name}.tex'))
    return hits[0] if hits else None


def check(path, labels):
    s = strip(path.read_text())
    fails, warns = [], []
    rel = path.relative_to(ROOT)

    # structure
    head = re.sub(r'\\partdivider\{.*?\n(?=\\ncertchapter)', '', s, flags=re.S).lstrip()
    if not head.startswith('\\ncertchapter'):
        fails.append('does not start with \\ncertchapter (after an optional \\partdivider)')
    order = [t for t in ('Summary', 'Problem Types', 'Practice Problems', 'Challenge Problems')
             if re.search(r'\\section\{' + t + r'\}', s)]
    pos = [s.find('\\section{' + t + '}') for t in order]
    if 'Summary' not in order or 'Problem Types' not in order:
        fails.append('missing Summary or Problem Types section')
    if not ({'Practice Problems', 'Challenge Problems'} & set(order)):
        fails.append('no Practice Problems or Challenge Problems section')
    if pos != sorted(pos):
        fails.append('end sections out of order: ' + ', '.join(order))
    if 'Practice Problems' in order and 'subsection*{Answers}' not in s:
        fails.append('Practice Problems without \\subsection*{Answers}')

    # content counts
    practice = section_body(s, 'Practice Problems')
    counts = {
        'figures': len(re.findall(r'\\tikzfig\{', s)),
        'examples': len(re.findall(r'\\begin\{exbox\}|\\wex\b', s)),
        'derivations': len(re.findall(r'\\begin\{derivbox\}', s)),
        'cautions': len(re.findall(r'\\begin\{trapbox\}', s)),
        'problem types': len(re.findall(r'\\archq\b', s)),
        'practice problems': len(re.findall(r'\\item\b', practice.split('subsection*{Answers}')[0])),
        'challenges': len(re.findall(r'\\begin\{challengebox\}', s)),
    }
    for k, v in counts.items():
        if v < MIN[k]:
            fails.append(f'{k}: {v} < {MIN[k]}')

    # figures
    figlabels = re.findall(r'\\figcaption\{([^}]+)\}', s)
    for lab in figlabels:
        if not re.search(r'\\ref\{' + re.escape(lab) + r'\}', s):
            fails.append(f'figure {lab} never cited with \\ref')
    for name in re.findall(r'\\tikzfig\{([^}]+)\}', s):
        f = figure_file(name)
        if not f:
            fails.append(f'figure file {name}.tex not found')
            continue
        t = strip(f.read_text())
        for rx, what in [(r'\\begin\{tikzpicture\}\[([^\]]*,)?\s*(scale|width)\s*=', 'scaled picture'),
                         (r'HTML|#[0-9A-Fa-f]{6}|rgb\s*[:,(]', 'raw colour'),
                         (r'line width\s*=\s*[\d.]', 'hand-set line width'),
                         (r'\\tiny\b', '\\tiny text (below the 6.5pt floor)')]:
            if re.search(rx, t):
                fails.append(f'{f.relative_to(ROOT)}: {what}')
        if re.search(r'\\scriptsize\b', t):
            warns.append(f'{f.relative_to(ROOT)}: \\scriptsize (check the 6.5pt floor)')

    # MCQ letters
    letters = re.findall(r'\\archans\{([A-D])\}', s)
    if letters:
        used = {c: letters.count(c) for c in 'ABCD'}
        if len(letters) >= 4 and min(used.values()) == 0:
            fails.append(f'MCQ answer letters not spread: {used}')
        if max(used.values()) > 0.4 * len(letters) and len(letters) >= 5:
            fails.append(f'one MCQ answer letter over 40%: {used}')
    if counts['problem types'] and len(letters) != counts['problem types']:
        fails.append(f'{counts["problem types"]} \\archq but {len(letters)} \\archans')

    # style
    import io
    import contextlib
    buf = io.StringIO()
    old = sys.argv
    sys.argv = ['stylecheck', str(rel)]
    with contextlib.redirect_stdout(buf):
        stylecheck.main()
    sys.argv = old
    issues = [l for l in buf.getvalue().splitlines()
              if l.startswith(str(rel)) or (l.startswith('duplicate label') and str(rel) in l)]
    for l in issues[:8]:
        fails.append('style: ' + l)
    if len(issues) > 8:
        fails.append(f'style: ... {len(issues) - 8} more')

    # build log
    parts = rel.with_suffix('').parts[1:]          # e.g. ('vol4', 'ch03-gauss')
    log = ROOT / 'build' / ('test-' + '-'.join(parts) + '.log')
    if not log.exists():
        fails.append(f'no build log {log.relative_to(ROOT)} (run tools/chapter.sh {"/".join(parts)})')
    else:
        if log.stat().st_mtime < path.stat().st_mtime:
            fails.append('build log older than the file: rebuild')
        L = log.read_text(errors='replace')
        if re.search(r'^!', L, re.M):
            fails.append(f'build errors: {len(re.findall(r"^!", L, re.M))}')
        for m in re.finditer(r'Overfull \\hbox \(([\d.]+)pt', L):
            if float(m.group(1)) > 1:
                fails.append(f'overfull box {m.group(1)}pt')
        own = set(re.findall(r'\\(?:ch)?label\{([^}]+)\}', s)) | set(figlabels)
        for m in re.finditer(r"Reference `([^']+)' on page", L):
            if m.group(1) in own:
                fails.append(f'undefined own reference {m.group(1)}')

    # references resolvable book-wide
    for r in set(re.findall(r'\\(?:ref|chref|eqref|pageref)\{([^}]+)\}', s)):
        if r not in labels:
            fails.append(f'reference to undefined label {r}')
    for a, b in re.findall(r'\\chsref\{([^}]+)\}\{([^}]+)\}', s):
        for r in (a, b):
            if r not in labels:
                fails.append(f'reference to undefined label {r}')

    return counts, fails, warns


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    strict = '--strict' in sys.argv
    paths = [ROOT / a for a in args] or [ROOT / 'chapters' / 'vol4']
    files = []
    for p in paths:
        files += sorted(p.glob('ch*.tex')) if p.is_dir() else [p]
    labels = all_labels()
    bad = 0
    keys = list(MIN)
    print(f'{"chapter":28s}' + ''.join(f'{k[:8]:>9s}' for k in keys) + '  result')
    report = []
    for f in files:
        counts, fails, warns = check(f, labels)
        ok = not fails and not (strict and warns)
        bad += not ok
        print(f'{str(f.relative_to(ROOT / "chapters")):28s}'
              + ''.join(f'{counts[k]:9d}' for k in keys) + ('  PASS' if ok else '  FAIL'))
        report += [(f, x, 'FAIL') for x in fails] + [(f, x, 'warn') for x in warns]
    for f, x, kind in report:
        print(f'  {kind} {f.relative_to(ROOT)}: {x}')
    print(f'{len(files) - bad}/{len(files)} chapter(s) pass')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
