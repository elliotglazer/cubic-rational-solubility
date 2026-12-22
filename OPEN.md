# Where the proof stands

22 December 2026 · [Working compilation](output/pdf/cubic-solubility-working-2026-12-22.pdf) · [Index of sources and notes](INDEX.md)

## What would decide the problem?

A rational point proves solubility. To terminate the other search we need an obstruction that is both detectable and complete on the class in question. The main route here seeks to show that every smooth cubic surface with a Brauer–Manin family has a rational point. The draft also explores approaches that could decide exceptional classes individually. [The affine reduction](paper/decision.tex) spells out its separate hypotheses for elliptic curves and large line groups. A conclusion for plane cubic curves alone leaves cubic surfaces to handle.

The geometry attaches an abelian fivefold $J$ to the cyclic cover. Split it up to isogeny as $W\times C$, where $W$ is the smallest deck-stable factor containing the one-dimensional eigenspace of multiplicity one on the tangent space. Write $m=\dim W$. Thus $3+2$ and $2+3$ below refer to different positions of that eigenspace. The distinction matters for applying the parity arguments. See [the decomposition](paper/partition.tex).

## Case map

| Part of the compilation | Claim under investigation | Remaining check |
| --- | --- | --- |
| I, p. 14 | For one rational constituent, the descent aims to realize the marked class on a single twist. | Recheck the [simultaneous starting conditions](paper/basejoint.tex), [changes of twist](paper/affineswitch.tex), [higher lifts](paper/tower.tex) and [final construction](paper/finalpacket.tex) together. |
| II, p. 86 | The [separate factor argument](paper/properprecision.tex) and [parity construction](paper/prymparity.tex) are intended to handle $4+1$. | Check the choice of lattices, disjointness after base change and common twist. Aggregate rank parity alone would be insufficient. |
| III, p. 124 | The [partition argument](paper/partition.tex) proposes the implication for $m\geq 4$ and a separated $3+2$ case. For $m=1$ the [fourfold complement](paper/cmfour.tex) leads to a point or a geometrically cyclic surface. | Verify the group reductions actually exhaust the possibilities, including descent of the elliptic axes. |
| IV, p. 165 | The [cyclic construction](paper/cyclicbridge.tex) and [reversed construction](paper/reversebridge.tex) isolate special families and simultaneous local conditions. | Resolve the remaining dependent or zero characters. See the pencil below. |
| V, p. 277 | For $2+3$ there are reductions involving [definite axes](paper/cmaxes.tex), [Hesse families](paper/negativeassembly.tex) and exceptional low-degree loci. | Finish the arithmetic after the geometric reductions, including the wild case at three and the level-nine locus. |
| VI, p. 372 | For $3+2$ there are separate investigations of [exchanged axes](paper/deepexchange.tex), [repeated factors](paper/scalarassembly.tex) and [one projected character](paper/aone.tex). | Remove remaining special hypotheses or supply a separate argument in each omitted case. |

All six parts are research drafts. The first two rows describe the strongest proposed advances. They should be audited before being used as inputs to a theorem about all cubics.

## Where to resume

### The same twist must work on every factor

[The signed scalar comparison](paper/scalarassembly.tex) treats the line group $H_3$, a definite pair with elementary lengths $(2,2)$, and a specific principalization over $\mathbb Q$. The proof uses that global model in the local calculations. Recheck the passage to it before extending the claim to other lattices or descent actions. The [ordering calculation](notes/fano-scalar-ordering.md), [reflected case](notes/fano-reflected-scalar.md) and [lost rank calculation](notes/fano-reflected-pure.md) address adjacent cases.

For the abelian line group $A$, read [§102](paper/aone.tex) and [§103](paper/alocal.tex) together. The latter proposes local comparison arguments and a way to balance the two indices at zero. The former still assumes specified Selmer generators, local lifts and pairings. Realize those simultaneously. In particular, check whether the row correcting the second additive character can actually carry the required middle coordinate. A local dimension count alone will not produce it. When the plane rows are pure, the global pairing tests need a separate argument.

### Small polarization degrees

For a pair exchanged by conjugation, distinguish the case of degree divisible by nine from the case of divisibility by three only. For the first, see the [signed model](paper/signedmodel.tex), the [degree estimate](paper/signedbound.tex) and the [recent characteristic-three restrictions](notes/fano-signed-skeleton.md). A bound on the degrees of low-genus curves leaves the task of identifying those curves and testing the arithmetic on them. For the second, check the surfaces with three collinear Eckardt points and retain all the prescribed local conditions when parametrizing points on the two elliptic factors.

### The mixed surface and the cyclic case

* [The level-nine calculation](notes/h3-geodesic.md) has an accompanying [finite calculation](notes/h3-geodesic-check.js). Identifying a residual curve still leaves the rational point problem on its associated surfaces.
* Compare [the fourfold computation](notes/fano-additive-fourfold.md) with [the new comparison on the fivefold](notes/fano-old-lower.md) when $v_3(a)=2$. The proposed use of a nonzero lower obstruction to exclude the opposite lift still needs a full check of ranks, signs and the terminal pairing.
* In the [elliptic pencil](notes/reverse-pencil.md), track the two cubic discriminants separately. The [prime sieve](notes/reverse-primesieve.md) aims to control one isogeny Selmer group. Check the opposite Cassels–Tate pairing before drawing a conclusion for the surface. [A second parametrization](notes/reverse-twonorm.md) is also exploratory.

## Inputs and limits

Keep the exact hypotheses of each argument. The principal descent uses a three-primary finiteness assertion for abelian fivefolds. Some [parity arguments](paper/cmparity.tex) also require two-primary finiteness for an auxiliary elliptic curve. The [geometric finiteness route](paper/finiteness.tex) states extra hypotheses and explicitly distinguishes a finite set of geometric classes from an effective list of equations with their answer bits.

The working compilation covers selected arguments. The notebooks preserve failed attempts and objections as well. In particular, the [generic-section obstruction](notes/fano-scalar-monodromy.md) limits one construction. It gives no counterexample to rational solubility. No general height bound or exhaustive decision procedure is claimed here.
