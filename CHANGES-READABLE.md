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
conditions-and-scope table. Citation metadata keeps the original published version and
clarifies that the local revision is not deposited. The PDF metadata identifies the paper and
Davis Rens as author.

## Figures and sources

- `note/figures/overview-path.pdf` is the proof-route schematic. It separates the annealed
  static endpoint from the positive-phonon proof path and labels the local-electronic scope.
- `note/figures/bound-vs-benchmark.pdf` plots the positive theorem-root curves and the bare
  benchmark for the normalized witness described in the manuscript. The curves are a bound
  and a bare comparison, not measurements or transition temperatures.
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
import re
import subprocess

names = ('theorem', 'lemma', 'proposition', 'corollary', 'conjecture')
env = re.compile(r'\\begin\{(' + '|'.join(names) + r')\}(.*?)\\end\{\1\}', re.S)
refs = re.compile(r'\\(?:label|ref|eqref)\s*\{[^}]*\}')
def statements(text):
    return [(kind, ' '.join(refs.sub('', body).split())) for kind, body in env.findall(text)]
origin = subprocess.check_output(['git', 'show', 'origin/main:note/main.tex'], text=True, encoding='utf-8')
readable = Path('note/main.tex').read_text(encoding='utf-8')
old, new = statements(origin), statements(readable)
assert Counter(old) == Counter(new)
for label, items in (('origin', old), ('readable', new)):
    counts = Counter(kind for kind, _ in items)
    print(f'{label} counts: ' + ', '.join(f'{kind}={counts[kind]}' for kind in sorted(counts)))
print(f'normalized statement comparison: PASS ({len(old)} statements match)')
disclosure = re.compile(r'(?im)^.*(?:funding|acknowledg(?:e)?ments?|competing interests?|conflicts? of interest|ai assistance|ai disclosure|data availability|peer reviewed).*$', re.M)
old_lines, new_lines = disclosure.findall(origin), disclosure.findall(readable)
assert old_lines == new_lines == []
print('disclosure-related lines: none in either source')
PY
```

Output:

```text
origin counts: theorem=2
readable counts: theorem=2
normalized statement comparison: PASS (2 statements match)
disclosure-related lines: none in either source
```

The comparison extracts theorem, lemma, proposition, corollary, and conjecture environments,
removes `\label`, `\ref`, and `\eqref` commands, normalizes whitespace, and compares the
full statement multiset by environment. Both theorem statements match. The disclosure scan
found no funding, acknowledgment, competing-interest, AI-assistance, data-availability, or
peer-review lines in either source.