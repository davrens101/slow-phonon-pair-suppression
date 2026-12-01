# Readable revision record

Revision date: 30 November 2026. Baseline: `origin/main` at
`07e4f4776e6b3993bade682d3ca4b03c17f471f5`.

Built locally with Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1795952422`. The `origin/main`
source baseline produced an 8-page PDF, 120215 bytes, SHA-256
`2586807f4d209b41eddd5360b1329d22c6086dee92e6e89415b9ca745113c7b6`. The readable revision
produced an 11-page PDF, 184211 bytes, SHA-256
`566c91be342f002f3f2b7107a8aedacceade6e9143422cff9a7e033b0040e3fc`. The revision remains
local and has not been deposited. The original paper and replay DOIs continue to identify
their version 1.0.0 deposits.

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

Every final PDF page was rendered and reviewed at 2x as a 1224 by 1584 pixel image. The PDF
and page renders are generated under `_readable/` and are not tracked.

## Protected statement and disclosure comparison

Command, run from the repository root in Git Bash:

```sh
D:/dev/.cache/venvs/paperpipe/Scripts/python.exe -B - <<'PY'
from collections import Counter
from pathlib import Path
import re, subprocess

def origin(repo, path):
    return subprocess.check_output(['git', '-C', repo, 'show', 'origin/main:' + path], encoding='utf-8')

old = origin('.', 'note/main.tex')
new = Path('note/main.tex').read_text(encoding='utf-8')
env = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition)\}(.*?)\\end\{\1\}', re.S)
refs = re.compile(r'\\(?:label|ref|eqref)\s*\{[^}]*\}')
def statements(text):
    return Counter((kind, ' '.join(refs.sub('', body).split())) for kind, body in env.findall(text))

before, after = statements(old), statements(new)
assert before == after
assert env.findall(old.replace('[Static endpoint]', '[Static endpoint]\\label{thm:static}')) == env.findall(new)
print(f'Normalized statement diff: empty ({before.total()} statements); raw difference: static theorem label only')
pattern = re.compile(r'^\\paragraph\{(Funding|AI use|Competing interests)\.\} (.+)$', re.M)
assert not pattern.findall(old)
sibling = origin('../holstein-strong-coupling-pair-bound', 'paper/main.tex')
funding = 'This work was supported by SuperMatics Inc., which employs the author and provided computing resources; no external grant was received.'
ai = ('Independent proof reviews were carried out by separate AI agents.',
      "AI agents generated proofs, certificates, code, and manuscript drafts and edits under D. Rens' direction and review.")
assert all(sentence in sibling for sentence in ai)
assert dict(pattern.findall(new)) == {'Funding': funding, 'AI use': ' '.join(ai)}
assert not re.search(r'(?i)competing interests?|conflicts? of interest|financial interests?', sibling)
print('Funding matches the authorized text; both AI-use sentences match sibling origin/main')
print('Sibling does not supply a competing-interests sentence; the funding disclosure states employment')
PY
```

Output:

```text
Normalized statement diff: empty (2 statements); raw difference: static theorem label only
Funding matches the authorized text; both AI-use sentences match sibling origin/main
Sibling does not supply a competing-interests sentence; the funding disclosure states employment
```

The baseline contains no funding, AI-use, or competing-interests statement. The funding
sentence is the authorized addition. The two AI-use sentences are copied verbatim from
`holstein-strong-coupling-pair-bound`, `origin/main` at
`532143a03c580cf822882e869f0c31d8f2aca897`, `paper/main.tex`, under “Supporting material
and disclosure.” That source has no competing-interests sentence to copy. No standalone
declaration was added; the funding sentence discloses the author's employment and the
company's support.

## Statement corrections

None. Both theorem statements match `origin/main`; the only raw difference is the
static theorem's cross-reference label.