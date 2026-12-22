# C28. Additional rank tests from the unused phases

These refinements of [partition.md](partition.md) and [split-partition.md](split-partition.md) use only explicit Kummer classes on the displayed parameter bases. They can strengthen the lower bounds at arithmetic specializations. In each use the same adapted phases as in the corresponding note are fixed throughout.

## 1. A residual class in the partition formulas

Use J(t)=[(t−ζ)/(t−ζ²)] and set

    W=J(u)−J(uq)−J(v)+J(vq).

In partition.md take H=0 and p=d. In split-partition.md retain H,p. Put a=i−k and b=j−k in the phase formulas of either note. Then the point on E_ℓ from the four-label pencil at (i,j,k) has Δ-value up to sign

    W+aH−kp,                                                    (1)

where ℓ is the class of the shifted M. Here Δ and E_ℓ are defined in [rank.md §§4–5](rank.md). The sign depends only on which of the two products is taken first.

Indeed multiply all four shifted labels by ζ^(−k), which preserves their cross ratio and their bracket class. They are then

    X_a=ζ^(−a)qu+ζ^a/u,        Y_b=ζ^(−b)qv+ζ^b/v,
    p_{k+1},p_{k−1},            p_s=ζ^s q+ζ^(−s).

Put m_s=[X_a−p_s]−[Y_b−p_s]. By rank.md §5 the claimed value up to sign is m_{k+1}−m_{k−1}. In [X_a−p_s] use the two factors u−ζ^(a+s) and uq−ζ^(a−s) from partition.md §5, ignoring the common monomial independent of s. The difference at k+1 and k−1 is

    J(u)−J(uq) − a(U−U′) − k(U+U′)

where U=[u³−1], U′=[(uq)³−1]. The same holds for v,b. Since U−U′=−H and U+U′=2(C+p), whereas the corresponding v expressions are zero and 2(C−p), subtraction proves (1).

## 2. Both norms negative, elementary lengths (2,4)

Under partition.md, H=0. For each v₀=0,1,−1 the three choices

    i−k=1,     j−k=v₀,      k arbitrary

have class ℓ=−d+β′−v₀α and give Δ-values spanning W,d. The negative orientation i−k=−1 with the same j−k supplies the identical span on the conjugate twist. If W is outside ⟨d,β′−v₀α⟩, these values are independent modulo ℓ. By [minus-rank.md §2](minus-rank.md) this supplies **four** new ranks in that field in place of two. In particular the growth over the full line abelianization is

* at least fourteen if W is outside ⟨d⟩,
* at least sixteen if W is outside ⟨d,α,β′⟩.

For the first assertion at most one of the three planes contains W, since any two intersect in ⟨d⟩. The four short-field ranks come from transfer.md in both assertions. There is no claim here that W always satisfies the extra hypothesis.

## 3. Split plane, equal lengths

Under split-partition.md assume ac≠d and lengths (2,2). For the α line take i−k=±1, j−k=1, k=0. The original Δ-value H on the twist of class −p±α in rank.md §7 is supplemented by W±H. Thus if W is outside ⟨H⟩, at least one of the orientations gives two independent Δ-values modulo its twist, since the planes ⟨H,−p±α⟩ intersect in ⟨H⟩. This contributes two additional ranks over K_α.

For either mixed line r=α+tH, t=±1, take i−k=±1, j−k=1, k=t. The original Δ-value α up to sign is supplemented by W±H−tp. Modulo the twist −p±r the latter is W up to a multiple of α. The two planes ⟨α,−p±r⟩ intersect in ⟨α⟩. Thus W outside ⟨α⟩ contributes two additional ranks for **each** mixed line. For the negative orientation one may conjugate the initial point of rank.md §7, since this negates its Δ-value after conjugation and so preserves the α line.

The growth in split-partition.md §2 is consequently at least

    8 + 2·1_{W outside ⟨H⟩} + 4·1_{W outside ⟨α⟩}.

As in §2 the improvement uses the explicit extra cube-class test, not an assumed generic independence.
