# C28. Necessary positive ranks for the scalar H₃ problem

Work with full H₃ over Q, intrinsic m=3 and positive scalar action on the definite pair, in the notation of [C13, result.md §§1–3](../C13/result.md) and [C13, sextic.md §§1–2,7](../C13/sextic.md). The elementary λ-lengths are (2,2b), b≥1. Put k=Q(ζ), λ=ζ−ζ². No Sha assumption is needed for the following **necessary** tests. They neither prove existence of a point on the original surface nor supply the final simultaneous scalar twist.

For a nonzero conjugation-invariant class h in k*/k*³ write F_h for the rational cubic

    U³−V³=H,

where H is any rational representative of h, with origin [1:1:0]. Such a representative exists by restriction and norm since the degree is two. Changing it among rational representatives gives a rationally isomorphic curve.

* In the ordinary principalized four-label model over k, or the auxiliary fourfold of C13 with extra elliptic norm +1, put h=[x(y−1)]=[y(x−1)] for its normalized four labels x,y,0,1. Then **F_{−h} has positive rational rank**. The minus sign is additive cube-class notation, so the coefficient is a reciprocal.
* For the auxiliary fourfold of C13 with extra elliptic norm −1, write the six labels a,c,1,d,0,∞ as in [split.md](split.md), using c for the label called b in C13. Put p=[a−1]. Then **F_p has positive rational rank**. **F_{−p} also has positive rational rank**, by §3 when the first movement on the pair 0,∞ vanishes and by §7 otherwise.
* In the rescaled model of [neighbors.md §4](neighbors.md), the curve F_h with h=[X−Y] has **rational rank at least two for b=2**, and at least one for b≥3. Here the scaled principalization can be over any extension of k of degree prime to three as in that section.

In the first two assertions the nonzero invariant classes are given by the first-digit calculation in C13. In the third assertion h denotes the class on k whose restriction is [X−Y]. This class is a nonzero multiple of the opposition. All tests use the specified class up to the signs in these statements, not an arbitrary nonzero multiple chosen after the test.

## 1. The torsion test

A point of F_h(k) with both affine coordinates nonzero has infinite order unless U³=−V³. Here h is assumed nonzero. Indeed the rational change of variables

    x=12H/(U−V),      y=36H(U+V)/(U−V)

gives the elliptic curve y²=x³−432H². At every good prime l≡2 modulo three there are l+1 points over F_l by the bijectivity of cubing, so the Frobenius squared is multiplication by −l. The reduction over F_{l²} therefore has exponent dividing l+1. Injectivity on prime-to-l torsion and Dirichlet's theorem force the torsion over k to be killed by six. For example take l≡5 modulo 12 for the 2-part, l≡2 modulo 9 for the 3-part, and impose l≡1 modulo any specified prime ≥5 in addition to l≡2 modulo three to exclude that prime.

The three-torsion comprises only the three flexes at infinity, since the Hessian gives the coordinate flexes and h is nonzero. A nonidentity point of order two would have U+V=0 and exists only when H/2 is a cube. In that event multiplication of the two affine coordinates independently by cube roots of unity produces nine torsion points from this one. Each transformation preserves torsion because it takes the origin to a flex. Together with the three points at infinity these exhaust the upper bound of twelve. All nine satisfy U³=−V³. This proves the test.

An infinite-order point over k gives positive **rational** rank. On the Weierstrass form let ζ act by multiplication of x by ζ. For P over k both P+bar P and ζP+ζ² bar P are rational. If both were torsion their linear combination would make (ζ−ζ²)P torsion, impossible.

## 2. The ordinary four labels

The first equations give [x−y]=0 and [x(y−1)]=[y(x−1)]=h≠0. Put

    x(y−1)=H r³,    y(x−1)=H t³,    x−y=s³.

Then (t/s,r/s) is an affine k-point of F_{−h} with nonzero coordinates. By §1 the only exception to positive rank would have 2xy=x+y.

That harmonic case is impossible already from [x−y]=0. Set T=x/(x−1). Then y/(y−1)=−T, and

    s³=2T/(T²−1),          (T s³−1)²=1+s⁶.

There is no point on Y²=X³+1 over k with X a nonzero square. Here is an elementary verification. Translate X to X−1, giving Y²=X³−3X²+3X. Its two-isogeny partner is Y²=X³+6X²−3X. On the first curve the usual x-square-class map has image {1,3}, since X≥0 and only 3 supports it. On the partner the image contains −3 but cannot contain −1: a preimage would yield coprime integers u,v with

    w²=−u⁴+6u²v²+3v⁴,

which is impossible modulo three and then nine. Thus both images have order two, giving rational rank zero by the same explicit descent as [result.md §5](result.md). The two trace combinations in §1 give rank zero also over k. Reduction as in §1 bounds the torsion exponent by six. The flex abscissae are zero or satisfy X³=−4, the latter impossible over k. Thus there are at most twelve torsion points. The point at infinity, (0,±1), (−ζⁱ,0) and (2ζⁱ,±3) for i=0,1,2 give all twelve. None of the nonzero abscissae is a square since −1 is not a square in k and 2 has odd valuation at the inert prime two. This contradiction proves the first rank test.

## 3. The split fourfold

The equations of C13, sextic.md §7 imply

    [a]=[d/c]=0,       [a−1]=[d/c−1]=p.

In fact [c]=[d] and [c−d]=−q, so [d/c−1]=−q−[c]=p. The class p is invariant and nonzero because otherwise a and a−1 would both be cubes over k, excluded by the Fermat calculation in the draft.

For either z=a or d/c, write z=A³ and z−1=P B³ with [P]=p rational. Then (A/B,1/B) is a nonzero affine point on F_p. If the rank were zero §1 would force z=−1 for both choices. Thus a=−1 and d=−c. The sextic has the form

    w³=C T(T²−1)(T²−c²).

The involution (T,w)↦(−T,−w) has exactly two fixed points, at zero and infinity. Riemann–Hurwitz gives quotient genus two, and its pullback supplies a two-dimensional deck-stable abelian subvariety. This contradicts the isogeny decomposition as the sum of an elliptic curve and the original deck-simple threefold, by paper/partition.tex, Lemma partition:minority. This proves the first split test.

When the first movement on 0,∞ vanishes, all four finite nonzero labels are cubes. Now

    [c−1]=[a/d−1]=−p

by the same equations. The points obtained from c and a/d on F_{−p} cannot both be torsion either: this would give c=−1 and a=−d, yielding the identical involution argument. This proves the second test.

## 4. The rescaled model and two independent directions

Take k'/k of degree n prime to three and use the notation of neighbors.md §4. For [H]=h on k, write

    X−Y=λ³ H T³,       T∈k'*.

Use E_H given by Y₀²=X₀³−27H²/4, isomorphic to F_h by scaling the Weierstrass coordinates in §1 by 4 and 8. Over k' take the homomorphism

    Δ(P)=[Y₀+λ³H/2].

For completeness put C=λ³H/2. On a nonvertical line Y₀=mX₀+b the product of the three values Y₀+C is (b+C)³, by evaluating X₀³+C²−(mX₀+b)² at −(b+C)/m. Horizontal and vertical lines give the same zero-sum rule in cube classes. At (0,−C) use −1/(2C) and at infinity use 1. These regularizations follow from the local parameters X₀ and −X₀/Y₀ respectively. The line calculation extends to these exceptional points by deforming the line with a formal parameter, discarding the cubes of the local parameters before specialization. Hence the asserted homomorphism. It satisfies Δ(bar P)=−bar Δ(P) when both points are over k, since the opposite factor has product X₀³ with the first one.

For each of the three pairs

    (U,V)=(X,Y),     (X−1,Y−1),     (B+1,A+1)

the product UV is a cube, say S³, and U−V=X−Y. Thus

    (X₀,Y₀)=(S/T²,(U+V)/(2T³))

lies on E_H and has Δ-value [U]. It follows that the image of Δ contains

    [X]+[X−1],         [X]−[X−1]−[B+1].

The first is the short additive character α up to a nonzero constant. The second is [A/(B+1)] by the second cube condition of neighbors.md, hence is the independent long β up to a nonzero constant when b=2. Each such character is the restriction of an anti-invariant class on k. Taking the sum of the n conjugates over k multiplies its Δ-value by n, by the norm. Summing the resulting k-point with its conjugate multiplies the same class by another factor two. Both factors are invertible modulo three. We have therefore obtained the indicated independent classes from **rational** points. E_H(Q) has no nonidentity three-torsion by the flex argument of §1. Since Δ factors through reduction modulo three, the rational rank bounds follow.

This last argument uses the orientation U−V=X−Y. A change to the other cubic twist would not be justified simply by the nonvanishing of the opposition.

## 5. Rank growth over the cubic movement fields

There are stronger tests over the subfields of the line field. For a nonzero anti-invariant class r on k let K_r/Q be the cyclic cubic field for the corresponding additive character. Thus kK_r=k(∛r), and r and −r give the same field. For two independent such characters the four lines in their span give the four cubic subfields of the degree-nine compositum.

Here is a simple principle which applies to any two distinct nonzero u,v in k. Put

    D=uv(u−v),       ℓ=[D].

If ℓ is neither zero nor [2], the curve E_D over k with equation Y₀²=X₀³−27D²/4 has positive rank. Indeed it has the affine point

    X₀=−3uv,        Y₀=λ³ uv(u+v)/2.

The equation follows by squaring. Its abscissa is nonzero and thus it is not a three-torsion point, since the other flexes require D to be a cube. There is also no nontrivial two-torsion when ℓ≠[2]. Here the coefficient D need not be rational, so we justify the remaining torsion bound without the rational reduction argument of §1.

The only three-torsion is generated by the point (0,λ³D/2), which cannot be a triple since its Δ-value is [D]≠0 by §4. Thus there is no higher three-power torsion. For a prime l≥5, a point of order l would give one on E_1 over k(∛D), by the change of variables scaling coordinates by a square and a cube. Its multiples by ζ, and their complex conjugates, are all defined on E_1 over the compositum of this field and its conjugate, of degree a power of three over k. They span E_1[l]: if the original point and its ζ multiple are dependent, the point is an eigenvector over F_l with primitive cubic eigenvalue. Its conjugate is then an eigenvector with the distinct inverse eigenvalue. The Weil pairing would place μ_l in this compositum, impossible since [k(μ_l):k]=l−1 is even. This proves the claimed infinite order.

Suppose now that ℓ=h+r for an invariant h and a **nonzero** anti-invariant r. The exceptions 0,[2] are excluded automatically. We claim

    rank F_h(K_r) ≥ rank F_h(Q)+2.                              (4)

This also holds for h=0, using coefficient 1. Choose a rational H representing h and write D=H T³ in kK_r. The displayed point transported to E_H by dividing coordinates by T²,T³ gives a nontorsion point P satisfying σP=ζP for a generator σ of Gal(kK_r/k). Complex conjugation commutes with σ. At least one of P+bar P and ζP+ζ² bar P has infinite order by §1. Both points belong to E_H(K_r), have trace zero to Q, and are exchanged in this order by σ. Thus they span a rational vector space of dimension two modulo torsion, since the minimal polynomial on a nonzero trace-zero orbit is X²+X+1. This proves (4). For distinct lines r the contributions are independent even after passage to the whole compositum: the average over the subgroup fixing K_r acts as identity on its own contribution and as zero on every other trace-zero contribution. All rank growth statements below are lower bounds, not assertions about exact ranks.

## 6. Applications to four labels

Use the ordinary or auxiliary four-label data of §2 and write

    a=[x], b₁=[x−1], c=[y], d=[y−1],
    p=a−c=b₁−d,   q=a−b₁=c−d,   h=a+d=b₁+c.

The two movement entries p,q are anti-invariant. The following four identities follow directly using [x−y]=0.

|u|v|[uv(u−v)]|
|---|---|---|
|x|y|h+q|
|x−1|y−1|h−q|
|x|x−1|h+p|
|y|y−1|h−p|

If b=1 then p and q are independent. The elliptic curve **F_h over Q gains at least four in rank over K_p K_q**. This concerns the other cubic twist from §2. If b≥2 the span of p,q is the short movement line. Thus F_h gains at least two over K_α, with no claim yet over the long field. If one of p,q is zero the base rank of F_h is already positive. Indeed use either of the two rows giving h itself. The point of §5 has Δ-value [u²v]=[v]−[u], a nonzero additive character up to sign. Trace as in §4 gives a nonzero rational Δ-value.

There is a further strengthening when the auxiliary six-label model of C13 with extra elliptic norm +1 is available, as in the odd inert case with D₀≡1. Write t₁,t₂,t₃,t₄ for its four cube labels before the affine normalization to x,y,0,1. Then [t₄−t₃]=−h. In particular, choosing u=tᵢ and v=tⱼ gives the following four additional tests, since [uv]=0.

|ij|[tᵢ−tⱼ]|
|---|---|
|13|h−p−q|
|14|h−p+q|
|23|h+p−q|
|24|h+p+q|

For instance [t₁−t₃]=a−h=−d=h−p−q. Thus in the equal-length case we get **at least eight in rank growth over K_p K_q**, with two from every cubic subfield. This strengthening does require that extra fourfold, not merely a four-label Picard presentation.

In the unequal case, if p=±q≠0, two opposite edges in this last table have invariant class h. For each of those edges both labels are cubes, giving an affine point of F_h over k as in §3. If both points were torsion, the two paired ratios would both be −1. Then the finite nonzero labels are two pairs of opposites, giving the prohibited genus-two quotient of §3. Thus in every unequal case with this auxiliary fourfold, both F_h and F_{−h} have positive rational rank.

## 7. Applications to the split fourfold

Use the notation of §3. To avoid confusion with a rational representative, write J=[c]=[d] for the class denoted by H in C13, sextic.md §7. Set α=[a−c]−[1−d]. Then the two movement entries are α,J. With q=−p−J we have [a−d]=[c−1]=q, [a−c]=q−α, [1−d]=q+α. Apply §5 to the following pairs.

|u|v|[uv(u−v)]|Δ of the point|
|---|---|---|---|
|a|d|−p|J|
|a|c|−p−α|J|
|a−c|1−c|−p+J−α|α|
|a−d|1−d|−p+J+α|α|

For the Δ column, use [u²v]=[v]−[u] as in §6. When J≠0 the first row gives positive rational rank of F_{−p} by trace. When J=0 this was proved in §3. Thus **both F_p and F_{−p} always have positive rational rank in this split model**.

For b=1, the three distinct cubic fields K_α, K_{J−α}, K_{J+α} each give at least two further ranks on F_{−p}. Consequently

    rank F_{−p}(K_α K_J) ≥ rank F_{−p}(Q)+6 ≥ 7.

For b≥2 one of α,J vanishes and the other spans the short movement line. The same table gives at least two ranks over its cyclic cubic field, hence rank at least three there. This includes either short norm sign.

## 8. A check on the rescaled model

If the rescaled realization in §4 is already defined over k, take u=X,v=X−1. Then [uv(u−v)]=[X(X−1)] is the nonzero short movement up to sign. Formula (4) implies rank at least two for the untwisted Fermat cubic F_0 over that cyclic cubic field. The rational trace argument of §4 more generally allows k'/k of degree prime to three for the stated rank bounds on the opposition twist. This last growth assertion uses k'=k.

## Checks

[rank_check.py](rank_check.py) verifies the point identity and Δ formula at 32,388 ordered pairs over eleven small fields of characteristic 1 modulo three. It also checks the equivalent rescaled tests of neighbors.md and the short and opposition classes on 28,458 admissible pairs (1,176 satisfy all three tests), the mod-nine contradiction of §2, and two sample point counts. See [rank-check.txt](rank-check.txt). The arithmetic implications use the proofs above.
