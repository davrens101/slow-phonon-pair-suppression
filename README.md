# Suppression of electronic pair order for slow lattice phonons

Replay exact arithmetic for a bound on pair order in the stated slow-phonon models.

**Preprint, sole author: Davis Rens.** Lean covers the finite core only.

Quick check (see dependencies below): `python -B replay.py --all-mutants`.

Research record: [Suppression of electronic pair order for slow lattice phonons](https://doi.org/10.5281/zenodo.24366508).

Davis Rens, SuperMatics (acquired 2026) (ORCID 0000-0001-5839-5197).

## Summary

This repository accompanies the paper [10.5281/zenodo.24366508](https://doi.org/10.5281/zenodo.24366508) and its replay supplement [10.5281/zenodo.24366511](https://doi.org/10.5281/zenodo.24366511). The paper studies the spinful Holstein and bond SSH models without direct electron interactions. The proven slow-phonon bound concerns the decay of fixed local electronic correlations under the stated conditions. It is not a general ceiling on superconductivity, a finite-mass helicity theorem, or a prediction of a nonzero transition.

## Key figure

![The theorem's upper-bound roots compared with the exact bare benchmark; plotted bounds are not measurements](note/figures/bound-vs-benchmark.png)

## Results at a glance

| Result | Conditions and claim boundary | Status |
| :-- | :-- | :-- |
| Static endpoint | At $\Omega=0$ and $\tau>0$, $0\le\Gamma\le I$ on the normalized antisymmetric two-particle space indexed by ordered spin-orbital pairs $i<j$. Thermodynamic isothermal electronic helicity vanishes at fixed finite chemical potential or fixed limiting canonical density $0<n<2$. Empty and full sectors have zero helicity at every volume; the full sector has $\Gamma=I$. | proved |
| Slow phonons | At $t,U,\Omega>0$, set $(E,L_*)=(t,2^{26})$ for Holstein and $(t+U,2^{40})$ for bond SSH. For $\tau>0$ and $\tau^4\ge L_*U\Omega^2(E+\tau)$, equal-time two-point correlations of fixed finite-support electronic fields of opposite nonzero even charge decay exponentially, uniformly in grand-canonical volume and real chemical potential and in thermodynamic limits of periodic canonical states at fixed interior density. Let $T_{\rm pair}$ be the supremum of temperatures with algebraic correlations of some fixed finite-support charge-two electronic field in those states, or zero if none. Fixed-momentum oscillations and multiplicative logarithms are allowed. Then $k_BT_{\rm pair}\le\tau_*$, the positive root of $\tau_*^4=L_*U\Omega^2(E+\tau_*)$. An ordinary Berezinskii-Kosterlitz-Thouless (BKT) transition detected by those fields obeys the bound without assuming the jump. There is no positive-mass finite-volume canonical correlation or flux-response claim, no bound on finite-mass helicity or a helicity-only transition, and no bound on order detectable only by phonon-dressed operators. At $U=0$, use the free model directly. | proved |
| Bare-scale comparison | For $t,U,\Omega>0$, $3/4<n<1$, $1/2<u<1$, $1/4<Y<1/2$, and $64L_*<C_\infty^2a_j(n)<128L_*$, $\tau_*<tY$ while both sufficient stiffness crossings exceed $9/16$. The BKT interpretation assumes the conventional charge-two jump. | proved |
| Sharper upper bound | The positive root $\tau_*$ scales as $\Omega^{1/2}$ at fixed $t,U>0$. Whether $k_BT_{\rm pair}$ admits a sharper $O(\Omega)$ upper bound at fixed regular filling and fixed $u=U/t>0$ remains open. | open |

## Manuscript

[Read the manuscript PDF](note/main.pdf) (11 pages). The DOI links above identify the original version 1.0.0 deposits. See [BUILD.md](BUILD.md) for the PDF size and SHA-256.

## Reproduce the checks

With Python 3.12 or newer, run `python -B replay.py --all-mutants`. This standard-library replay checks the stated finite arithmetic and confirms rejection of 25 sign and coefficient mutants. The optional proxy modes of `replay/base.py` and `replay/linear.py` require an explicitly supplied external CSV; these digitized proxies are not needed for the exact replay and are not thermodynamic results.

For the finite Lean lemmas, enter `lean/`, install the pinned toolchain and run `lake exe cache get` followed by `lake build`. The pinned Mathlib revision and transitive dependencies are recorded in `lakefile.toml` and `lake-manifest.json`. The Lean lemmas and rational replay do not formalize the paper's analytic, infinite-volume or ensemble arguments. The expanded proof is in `RIGOR.md`.

For a pinned Tectonic build and clean-archive recipe, see [BUILD.md](BUILD.md). The source includes citations only, not third-party papers.

Code is licensed under Apache-2.0; the paper is available under CC BY 4.0. The GitHub Zenodo integration is not enabled for this repository.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24366508.svg)](https://doi.org/10.5281/zenodo.24366508)

For citation, see the associated Zenodo records: [Suppression of electronic pair order for slow lattice phonons](https://doi.org/10.5281/zenodo.24366508); [Replay supplement for Suppression of electronic pair order for slow lattice phonons](https://doi.org/10.5281/zenodo.24366511).

See [CITATION.cff](CITATION.cff) for citation metadata.

AI agents drafted code, proofs and manuscripts under my review; disclosed in each paper.
