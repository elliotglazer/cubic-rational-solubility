# Independent checks of the packet matching argument

These checks concern [C23/packet.md §§3–8](../C23/packet.md) with the local data of [packet.md](packet.md). They are relative to the underlying Selmer, norm-prime, duality and Chebotarev arguments of the draft. I have not independently proved those inputs. All indices and signs in this note follow C23. The two uses of b are separated by calling the long exponent b_long.

## The graph and the private pairs

Let s=2−ℓ. Expanding the formula in §3 gives

    n=N−d+1−e₀−p+h+b,
    dim ((T∩R^⊥)/Q)=e₀+p−h−ℓ−b=N−d−1−(n−s).

Thus reserving n−s graph inputs in the new ker(τ) is correct. The s other pure additive rows come from R itself. For §8 take n−s≥t+s+c₀, and reserve disjoint pairs for the t modified rows, s partners of the ν rows, and c₀ radical rows. This bound is compatible with either parity of b. In the toric schedule t=4, j=1, d_M=−3, h=0, z₀=5, so n=1+b.

The old mᵢ attached to modified rows are in D∩T^⊥. The annihilation of Q therefore uses zero new scalar coordinates on these pairs, exactly as for the unmodified rows. To see the remaining surjectivity, quotient the new T∩R^⊥ by Q using the independent direct coordinates of the chosen basis of Q. The old component is T_old∩R^⊥. On the complement to the reserved inputs the lift of the old ℳ=U/D plus the freely specified old D/R components spans U_old/R. The reserved vectors map to zero in the required dual. Thus the remaining freely specified new scalar coordinates complete a surjection because of the dimension identity above.

The defect support in §8 gives codimension 3−ℓ+t for Π+FH. In fact the independent restrictions of the three τ readings have rank ℓ on Π. After those, the remaining cokernel is the one on FD, where the graph map into Z vanishes because there is no input on the exceptional sites. The Z quotient is D_I/R_I. Thus the extra pure odd plane vectors are precisely Vγ modulo the usual torsion projections. Extension of a functional from D+H proves (15), since H∩D=R.

## Pairings and order changes

Read §5's disjoint-support and two-reading instructions for ordinary private pairs only, as qualified in §8. At the preliminary prime the scalar test characters setting the old α orders are chosen scalar at every reserved pair. They are independent modulo R and all the private rows, including the modified ones: the private rows have separate nonscalar cosets on these pairs, while the test characters have independent assigned cosets away from them and the pivot. The same argument applies to the terminal scalar gauges. The elementary commutators changing the ν versus ordinary μ products therefore preserve the α-order gauges. Their second entries have r=0, so their line action is central and these commutators preserve the line condition. The ν versus ordinary μ products are locally exact by disjoint support. At the terminal operation both L components on the ordinary pairs are kept zero. This preserves the preliminary entries because the pair primitives with ν are linear combinations of these components up to global additive characters and pointwise products, all zero at the representatives.

For a modified μ use middlelocal:kernel, including the α transfer there from the already matched old order. No separate β reading is required for this μ. The possible overlap of μ with r is confined to negative places, with additive H² zero. On a private pair its character still lies in the middle line, so the private choice of L for invariance under τd works unchanged. To perform the terminal correction choose the positive element dual to this μ in a basis of zero odd row tests modulo R containing the ordinary private rows first. The commutator with the central line word then changes only the intended skew reading and preserves all degree-two entries. Conversely the commutators correcting scalar gauges can kill the ordinary private μ on the element with r=0, preserving their β readings as well as all α readings. This uses the independent scalar test cosets just checked. The degree-three and degree-four changes of middlefour:vanish preserve each other's required readings by (12) of C23. The V coordinate does not enter either the middle row or the two-coordinate graph primitive, since the upper movement has third component zero.

In (16) the primary test against Vγ sees only the second scalar projection of the μ lift. One may set the global U second letter identically zero since its differential vanishes by π and the zero first plane. The local defect in U is in D. At sites outside I it pairs to zero with γ, and at I the local map on pure eD is (13) of C28. The natural ambiguity in choosing old γ modulo τ is killed by D. At preliminary and terminal switch sites the continued γ is locally odd scalar, and subtracting t_V there has no effect on the test. Thus the t by t block against the modified rows is invertible, with zero against every ordinary private row.

No control of the primary block among the Vγ's is needed. In the order ν, designated ordinary partners, Vγ, modified μ, remaining ordinary pairs, prescribe the designated partners to have the identity against ν and zero against every other block. The ν couplings to any other block are removed by adding designated partners, leaving the entire other pairing unchanged. On Vγ and modified μ the block has invertible cross matrix and zero lower-right matrix. The remaining complementary dimension on A, after reserving c₀ radical rows, is

    3−j+b−d_M−2s−2t−c₀.

On B let ℓ' be the rank on N_B of the radical of the symmetric block alone. Then c'₀−ℓ'−c₀ is even since it is the rank of that alternating block. After removing its nondegenerate part and ℓ' pairs the free complementary dimension on B is 2−j+b−c'₀−ℓ'. Both displayed dimensions have parity b−j−c₀ for d_M odd. Fixing b in that parity class is valid since only fresh zero-old-coordinate rows are needed to enlarge the earlier choice.

## Graph signs and reproducible finite tests

In the residual fivefold pairing the raw bottom coefficients are u_f and (−1)^(b_long+1)u_g by pairing λd_f and λ^b_long d_g against λ⁻¹p_f and λ^(−b_long)p_g on scalar axes of norms −u_f,−u_g. Thus the normalized dual is (g d_f,−c d_g). In C23's fourth calculation the plane difference after dividing by λ² has first (a,b',0). The V-coordinate trial being zero, the UV pairing only sees the V second difference, with coefficient c. Subtracting g times the single scalar pairing removes the f corrections. The common first scalar action contributes zero on the cross terms, and the lower first movement is −G⁻¹(r,0)^t. This gives the stated minus bracket of C23 §6.

[packet-check.py](packet-check.py) and [packet-check.txt](packet-check.txt) contain 1,440 exact rational lattice and metric tests in both norm signs and 2≤b_long≤13, 648 alternating completion and parity checks including t through five, and 162 tests of the class-two transfer of C28 §8.3. These are algebraic consistency checks. They do not certify the arithmetic, the analytic selection of prime ideals or the input geometry.
