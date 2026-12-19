# Off-center Fourier zero circles for simply connected planar domains

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) · 19 December 2026. Equal contributions (50% each), including supervision and computing resources.

**Yes for the open sets in [Physics Commons proposal #3613](https://github.com/OpenRSI-Foundation/physics-commons/issues/3613).** We give a proof for review, for every real center and radius with $0<|c|<\kappa$. The original Fourier question is [Hovsepyan and Vogelius, (2.1)](https://arxiv.org/pdf/2610.30329v1#page=2); we use the precise domain class in Huai-Ming Yu's proposal.

[Paper, 12 pages](proof.pdf) · [Source](proof.tex) · [Validation and limitations](validation.md) · [Work log](log.md) · [Technical excerpts](trace/actions.jsonl)

The constructed domain is bounded, open, nonempty, simply connected and equal to the interior of its closure. Its density is exactly one on the domain. The boundary has area zero, but is not Lipschitz. The complement of the **domain** is path connected; the complement of its **closure** is disconnected.

1. A [positive density](seed.tex) is obtained by applying a fourth-order operator to a compactly supported polynomial profile. Its transform vanishes on both shifted complex circles.
2. A [local fundamental solution](kernel.tex) allows us to [transfer a cell-balanced error](transfer.tex) to a separated outer collar. An independent [duality proof](dual.tex) gives a bounded correction as well.
3. [Successive annuli](construction.tex) are turned into actual material and voids using [nested channels](geometry.tex). The [proof of connectivity and convergence](conclusion.tex) uses a single final open set, not a sequence of separate domains used as an approximate answer.

![Schematic showing new holes, inherited channels and a gate between bands](channels.png)

The diagram illustrates topology only, with enlarged widths. The exact mass rule is (6) in the paper. No finite diagram or sampled frequencies certify this theorem.

A [separate obstruction](exterior.tex) applies if the boundary is null and the open exterior of the closure is connected. It forces another zero at $2c$ and orthogonality of distinct admissible incident exponentials at a common radius. In our example with $\kappa=1$ and $c=(1/100,0)$ the real part at $2c$ is strictly positive. We do not claim physical nonscattering, or resolve the Lipschitz or Jordan case.

## Reproduction

The analytic proof requires no computation. The independent checks use Python 3.12.3. Run from the repository root:

~~~sh
python3 -B bands.py
python3 -B algebra.py
~~~

The [geometric check](bands.py) uses the standard library. The [symbolic check](algebra.py) uses SymPy 1.14.0. Compare [recorded outputs](check_output.txt). To regenerate the diagram use `python3 -B figure.py` with Matplotlib 3.11.2. To rebuild the paper use `latexmk -pdf proof.tex` with TeX Live, newtx and Source Sans Pro.

OpenAI Codex (gpt-6.3-astra xhigh) for literature checks, derivation, programming, verification and writing, with Python, Poppler, TeX Live, GitHub CLI, curl, jq, arXiv and OpenAlex. The 70 dated tool excerpts are selected technical records, not a full transcript. Preliminary lines of investigation in the log are not claims of the paper.

Original text and data CC BY 4.0. Original code Apache-2.0. External works retain their own terms.
