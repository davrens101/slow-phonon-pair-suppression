# Readable revision build record

The DOI records identify the original version 1.0.0 preprint and replay supplement.
The PDF in this checkout, [`note/main.pdf`](note/main.pdf), is not a new deposit.
Build logs and page renders go under `_readable/` and are not tracked.

## Pinned Tectonic build

Build from the repository root with Tectonic 0.17.0 and the fixed
`SOURCE_DATE_EPOCH=1795952422` (29 November 2026 at 11:40:22 UTC):

```powershell
$env:SOURCE_DATE_EPOCH = '1795952422'
New-Item -ItemType Directory -Path '_readable' -Force | Out-Null
& 'D:/dev/tools/tectonic/tectonic.exe' -X compile note/main.tex --keep-logs --outdir _readable
if ($LASTEXITCODE -ne 0) { throw "Tectonic exited with $LASTEXITCODE" }
```

The readable PDF is 11 pages, 184211 bytes, SHA-256
`566c91be342f002f3f2b7107a8aedacceade6e9143422cff9a7e033b0040e3fc`. With the same
command and epoch, the `origin/main` source baseline built to 8 pages, 120215 bytes, SHA-256
`2586807f4d209b41eddd5360b1329d22c6086dee92e6e89415b9ca745113c7b6`.

## Two-times page renders

Render every page at 2x with the installed PyMuPDF environment:

```powershell
@'
from pathlib import Path
import pymupdf

pdf = pymupdf.open('_readable/main.pdf')
out = Path('_readable/rendered')
out.mkdir(parents=True, exist_ok=True)
for number, page in enumerate(pdf, start=1):
    pixmap = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False)
    pixmap.save(out / f'page-{number:02d}.png')
print(f'{pdf.page_count} pages rendered at 2x')
'@ | D:/dev/.cache/venvs/paperpipe/Scripts/python.exe -B -
```

The 11 page images are 1224 by 1584 pixels.

## Figures and inputs

`note/figures/make_figures.py` generates both vector figures and their PNG exports using
Matplotlib and NumPy. `overview-path` is a proof-route schematic separating the annealed
static endpoint from the positive-phonon argument. `bound-vs-benchmark` plots the positive
roots of the theorem's sufficient temperature condition and the bare benchmark against
scaled phonon energy for the stated normalized witness. The curves are theorem bounds
and a bare comparison, not measurements or transition temperatures. The README uses the PNG benchmark plot; the paper
uses both vector PDFs. No third-party figure or data files are included.

## Clean archive build

From the repository root, use a fresh temporary directory and the committed tree:

```powershell
$clean = Join-Path $env:TEMP ("slow-phonon-clean-" + [guid]::NewGuid().ToString('N'))
$archive = "$clean.tar"
New-Item -ItemType Directory -Path $clean | Out-Null
git archive --format=tar --output=$archive HEAD
tar -xf $archive -C $clean
Push-Location $clean
try {
    $env:SOURCE_DATE_EPOCH = '1795952422'
    New-Item -ItemType Directory -Path '_readable' -Force | Out-Null
    & 'D:/dev/tools/tectonic/tectonic.exe' -X compile note/main.tex --keep-logs --outdir _readable
    if ($LASTEXITCODE -ne 0) { throw "Tectonic exited with $LASTEXITCODE" }
    $tracked = (Get-FileHash -Algorithm SHA256 note/main.pdf).Hash
    $rebuilt = (Get-FileHash -Algorithm SHA256 _readable/main.pdf).Hash
    if ($tracked -ne $rebuilt) { throw 'Clean archive PDF differs from note/main.pdf' }
} finally {
    Pop-Location
}
```

`MANIFEST.sha256` covers every tracked file except itself, including `note/main.pdf`.
In Git for Windows, verify with `'/c/Program Files/Git/usr/bin/sha256sum.exe' -c MANIFEST.sha256`.
