# Readable revision record

Revision date: 30 November 2026. Baseline: `origin/main` at
`07e4f4776e6b3993bade682d3ca4b03c17f471f5`.

Built locally with Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1795952422`. The `origin/main`
source baseline produced an 8-page PDF, 120215 bytes, SHA-256
`2586807f4d209b41eddd5360b1329d22c6086dee92e6e89415b9ca745113c7b6`. The clean archive
of source commit `a3b9270` produced the tracked `note/main.pdf`: 11 pages, 186182 bytes,
SHA-256 `dd5ac9a9ac772922e16507ed6feac01b63ebbe44cdf39004720e9c3c60be148a`.
The revision has not been deposited. The original paper and replay DOIs continue to
identify their version 1.0.0 deposits.

## Organization and claim scope

The manuscript now opens with a plain-language overview and an argument map, followed by the
models, full headline theorem statements, a quantitative comparison, and a results table that
keeps the hypotheses, status, and claim boundaries visible. Proofs and extended derivations
remain in appendices. The results are limited to the stated fixed local electronic fields and
ensembles; the paper does not claim a general superconductivity ceiling, a finite-mass
helicity result, or a nonzero transition. The README leads with a summary, a key graph, and a
conditions-and-scope table. The citation abstract describes the result; the version and DOI
fields still refer to the original deposits. The PDF metadata identifies the paper and Davis
Rens as author. The summary retains the strict comparison near, but not at, van Hove filling.

## Review disposition

1. Retained the `texlive-latex-extra` dependency for `placeins` in the Ubuntu paper job. The compile, log, DOI, and URL assertions are unchanged.
2. Retained the README results table with the ordered spin-orbital index, full decay conditions, positive-root equation, charge-two definition, ordinary BKT implication without a jump assumption, and explicit exclusions.
3. Retained the abstract's near-but-not-at van Hove qualifier, the pair-matrix and phonon-energy definitions, the expanded model and BKT acronyms, the Organisation map, and the spelled-out transition temperature in the caption.
4. Retained the scaled phonon energy on the horizontal axis, the bare benchmark as a separate curve, and the certified witness ceilings separate from the exact-root curves.
5. Retained the bibliography's written-out issue and page ranges and the rendered em/en dash check without replacing the source or reference checks.
6. Tracked the verified manuscript PDF, linked it from the README, and refreshed the build facts and manifest. The citation abstract describes the science, not the build.
7. Retained removal of the stale claim that the DOI links were awaiting publication.

## Figures and sources

- `note/figures/overview-path.pdf` is the proof-route schematic. It separates the annealed
  static endpoint from the positive-phonon proof path and labels the local-electronic scope.
- `note/figures/bound-vs-benchmark.pdf` plots the positive roots of Eq. (2) and the bare
  benchmark of Eq. (3) against scaled phonon energy for the normalized witness. The curves
  are bounds and a bare comparison, not measurements or transition temperatures. At the
  witness, substitution of the two decimal ceilings into the root polynomial gives positive
  rational residuals `6169/6400000000` (Holstein) and `170041459/4000000000000` (bond SSH).
  The ceilings `0.205` and `0.233` are therefore distinct from the roots drawn on the plot.
- The matching PNG exports are included for README use. `note/figures/make_figures.py`
  generates both figures from the proof route, the stated theorem formulas, and their
  normalized witness. No third-party figures or digitized data were used.

All 11 PDF pages were rendered and visually reviewed at 2x (1224 by 1584 pixels).
The figure PNGs are 1354 and 1349 pixels wide. The two figures and the table are cited
in the text and finish before Appendix A. No float-only pages, mid-sentence float
breaks, or figure text collisions were found. The Tectonic log showed no undefined
citations or references, overfull boxes, or badness 10000.

The declared TeX packages installed in an isolated Ubuntu 24.04 environment, and
`kpsewhich` resolved `placeins.sty`. The workflow's unchanged build and reference
commands exited 0: three pdfLaTeX passes, BibTeX, the log and rendered dash checks,
10 DOI strings, and four annotation URLs. The source prose check and the same
DOI, URL, and dash assertions on the Tectonic PDF also passed. Hosted CI, Lean,
and the replay were not rerun for this revision.

## Protected statement and disclosure comparison

Command, run from the repository root in Git Bash:

```sh
D:/dev/.cache/venvs/paperpipe/Scripts/python.exe -B - <<'PY'
from collections import Counter
from pathlib import Path
import re, subprocess

def source(ref):
    return subprocess.check_output(['git', '-C', '.', 'show', f'{ref}:note/main.tex'])

base, inherited = source('origin/main'), source('a3b9270')
now = Path('note/main.tex').read_bytes()
env = re.compile(rb'\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition)\}(.*?)\\end\{\1\}', re.S)
refs = re.compile(rb'\\(?:label|ref|eqref|autoref)\s*\{[^}]*\}')
def statements(text):
    return Counter((kind, b' '.join(refs.sub(b'', body).split())) for kind, body in env.findall(text))

assert statements(base) == statements(now) and sum(statements(base).values()) == 2
assert env.findall(base.replace(b'[Static endpoint]', b'[Static endpoint]\\label{thm:static}')) == env.findall(now)
print('Normalized statement diff: empty (2 statements); raw difference: static theorem label only')
disclosure = re.compile(rb'^\\paragraph\{(Funding|AI use|Competing interests)\.\}[^\r\n]*', re.M)
assert not disclosure.findall(base)
assert len(disclosure.findall(inherited)) == 2
assert [m.group() for m in disclosure.finditer(inherited)] == [m.group() for m in disclosure.finditer(now)]
print('Baseline: no disclosure blocks; final: inherited funding and AI disclosures unchanged byte-for-byte')
PY
```

Output:

```text
Normalized statement diff: empty (2 statements); raw difference: static theorem label only
Baseline: no disclosure blocks; final: inherited funding and AI disclosures unchanged byte-for-byte
```

The baseline contains no funding, AI-use, or competing-interests statement. The
funding and AI-use disclosures added in `a3b9270` were retained without edits. That
commit records the AI-use wording as copied from `holstein-strong-coupling-pair-bound`
at `532143a03c580cf822882e869f0c31d8f2aca897`. No standalone competing-interests
statement was added; the funding disclosure states the author's employment.

## Statement corrections

None. Both theorem statements match `origin/main`; the only raw difference is the
static theorem's cross-reference label.