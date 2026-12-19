# Validation and scope

## What to check in the proof

* The exponential convention is positive and the complex square is bilinear. The two phase-conjugated factors commute, their product is real and transpose-symmetric, and the sign of the second-order correction in physical space is positive. Its Fourier multiplier therefore has a negative term.
* The seed vanishes through its third derivatives on the boundary before the fourth-order operator is applied. Cartesian differentiation reproduces (3) and gives the scale-independent lower bound $28992/89>300$ before normalization. A fourth derivative generally does not vanish. The logarithmic kernel normalization follows by its flux at zero, not from a radiating convention.
* A cell subtracts its own mean contribution, not a global constant. The derivative bound for the transfer uses a strictly positive separation between the input disk and the output collar. The mesh is selected **after** fixing those radii. The smooth potential cutoff is one throughout the input disk, including earlier layers. Corrections occur in disjoint successive collars. The alternative proof on p. 12 uses only the interior solution estimates and duality.
* In each band, angular walls inherited from previous bands narrow strictly on both sides. The inner gaps connect through all earlier seams. Every point of a closed void reaches the outer boundary by an angular segment and a single ray. Every compact subset inside the disk encounters only finitely many bands, so no unremoved interior limit set is silently added.
* The mass identity is exact; the entire error is bounded for each complex frequency by the area of the remaining annulus times a fixed exponential bound. A finite stage is a density, not an indicator everywhere. The indicator of the limiting open set is the answer.
* In the connected-exterior result, first show that the compact potential and its first derivatives vanish almost everywhere off the domain. Only then is it legitimate to drop the indicator inside the skew bilinear identity. No such assumption is used in the construction.

## Independent tests

The geometric code tests the cell formulas with prescribed rational void fractions at both permitted endpoints and in the interior. It clips the resulting rectangles against the grid to recompute area, checks the angular interval ordering, and checks that inner gaps contain old seam gaps. The test uses two separate seven-band runs, including a very thin collar, with grid counts from 4 through 1,024. It is a finite unit test for the construction rules; its targets are not the exact continuum corrections. Ten negative controls include a shifted ray, missing continuation, zero width, wrong mass and collision, at each of two scales.

The symbolic check independently differentiates in Cartesian coordinates, verifies the boundary jets by polynomial remainders, factors the symbol and checks fourteen consecutive log-series cancellations. The proof of the recurrence covers every order.

## Original proposal checks

We inspected [Yu's materials pinned at 94221d5](https://github.com/hmyuuu/OP/tree/94221d58e11fd0d48271a7ec3da18c38025bb6f4/research/OP-0006-off-center-fourier-circle-zeros). With the file verify_all.py (SHA-256 d51f38fcf48628317fa9969c8a01501cfb7795d46d25d9e714bba8020253141d), the isolated standard-library replay gave the same 1,345 bytes as verification_output.txt (SHA-256 b424aff37eba9c7970e8a1e9f475836c715f554ecbf9e46dde7736fcc42ff80e). Its exclusion tests are not a positive verifier.

At center $(3\pi,0)$ and radius $5\pi$, the containing radius is $25/(4\pi)<2$. With the hull $[-2,2]^2$ the checker returned INCONCLUSIVE along both axes and $(3/5,4/5)$, as it should. More generally the projection width in any direction is exactly $2R$ because the closure contains the entire outer circle. Hence
$$
 2R(\kappa-|c|)=32\kappa^2/((\kappa+|c|)\sqrt{\kappa^2-|c|^2})>16,
 \quad 2R\sqrt{\kappa^2-|c|^2}\ge32.
$$
The known strip exclusions and the sharper crossing test are therefore respected. This is a consistency check only.

The sources and page references are on p. 11. The strict convexity obstruction in Hovsepyan–Vogelius and the non-scattering construction for radial incidence in Cakoni–Levitin concern different hypotheses. No inference about publication priority is based on database searches.
