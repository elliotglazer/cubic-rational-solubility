# Reciprocal cubic twists and the order-27 question

**26 December 2026 · Research draft** · [Proof (PDF)](../../output/pdf/xu-descent.pdf) · [LaTeX source](xu-descent.tex) · [Issue #2](https://github.com/elliotglazer/cubic-rational-solubility/issues/2)

The [rank-one example](../alderliefste-mixed-example.md) asked how large the obstruction invisible to its first pairings could be. The answer for the curve in the question is **exponent nine**. With $p=1783$, $q=31$ and $E_m:y(y+m)=x^3$, the two twists have the following invariants.

| Parameter $m$ | Rank over $\mathbb Q$ | $3$-primary Tate–Shafarevich group over $\mathbb Q$ | First Selmer image dimensions at levels 1–4 |
| --- | ---: | --- | --- |
| $pq^2$ | 1 | $(\mathbb Z/9\mathbb Z)^2$ | 4, 4, 4, 2 |
| $p^2q$ | 3 | 0 | 4, 4, 4, 4 |

The first curve is isomorphic to $A$ in the question, so **there is no element of order 27**. The filtration uses powers of $\sqrt{-3}$ over $\mathbb Q(\zeta_3)$. The algebraic proof uses no BSD leading-term formula or conjectural finiteness input.

Pages 1–6 adapt [Shisong Xu’s comparison, §5](https://arxiv.org/html/2612.32072v1#S5), with a new local comparison at three for these rational parameters. At 31 the obstruction reduces to the unit 13, whose tenth power is 5 modulo 31.

## What this excludes

On pages 8–9 let $r\equiv31\bmod 9p$ be prime, with both $p$ and $3$ cubes modulo $r$. For two-thirds of **this restricted set** the noncube test proves that at least one of $E_{pr^2}$ and $E_{p^2r}$ has rank at most one. The primes triggering this test have density $1/144342$ among all primes. The original $q=31$ is handled separately. The test makes no assertion of success when it does not trigger.

Page 7 explains the [same-twist obstruction](../../continuation/C30/result.md#L53). The remaining task is to produce a nonzero additive class from a rational point while meeting the other factors’ conditions on that very twist. These calculations resolve one example and impose a restriction on one family. The case chart is unchanged.

## Reproduce the arithmetic

Run these commands from this folder using Python 3.10 or later. No packages or network access are needed. Assertions must remain enabled.

```
python -I -B verify_xu.py
python -I -B verify_order_27.py
```

- [verify_xu.py](verify_xu.py) checks the point coordinates, independence matrix, cyclic cubic field identities, norm witnesses, local residues and both examples in the extension. Compare with [arithmetic-output.txt](arithmetic-output.txt). The local and global duality arguments and the prime-density proof require mathematical review.
- [order-27.md](order-27.md) and [verify_order_27.py](verify_order_27.py) give a separate analytic check. The numerical interval contains exactly the integer 81. Using it to identify the full order of the group requires exact analytic-rank-one BSD. The algebraic computation of the 3-primary group in the PDF is independent of this input. Compare with [analytic-output.txt](analytic-output.txt).
- [xu-descent.tex](xu-descent.tex) is the LaTeX source. Running pdflatex on it produces the mathematical content. The distributed PDF adds running headers, footers and bookmarks.

The [root manifest](../../SHA256SUMS) gives file digests.

## Provenance

The comparison is adapted from [Shisong Xu, arXiv:2612.32072, sections 2 and 5](https://arxiv.org/abs/2612.32072). The curve is from the [rank-one example](https://github.com/elliotglazer/cubic-rational-solubility/blob/main/notes/alderliefste-mixed-example.md). The analytic sieve adapts the accompanying script. Two OpenAI Codex agents developed the adaptation. On 26 December 2026 a fresh Codex agent independently checked the proofs, density calculation and analytic supplement. It found no material gap. It did not verify the underlying BSD preprints. The draft awaits human review and has no formal verification.

PARI/GP was used to find witnesses. Their verification is independent of any PARI/GP rank estimate or class-group computation. For reference the discovery commands used the following inputs. The points or norm representatives returned by another run may differ.

```
p=1783; q=31; d=p^2*q;
ellrank(ellinit([0,0,d,0,0]),3)
B=bnfinit(x^3-x^2-594*x-5283,1);
bnfisintnorm(B,3)
bnfisintnorm(B,31)
bnfisintnorm(B,1783)
```
