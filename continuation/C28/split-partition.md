# C28. Applying the partition calculation to the true elliptic factor

Use the full H₃ scalar setting over Q, now with lengths (2,2b), b≥1 and the split residual mixed plane. Use the nontrivial auxiliary fourfold of [C13, sextic.md §7](../C13/sextic.md), with labels a,c,1,d,0,∞ over K=Q(ζ). Here c denotes the label called b in C13. Put p=[a−1], H=[c]=[d], α=[a−c]−[1−d] in additive cube classes. Thus p is nonzero invariant, α and H are anti-invariant, and they span the two movements for b=1. We prove that in the latter case, provided ac≠d, the twist F_{−p} gains at least eight in rank over the line abelianization. The possibility ac=d is addressed in §3 below. This is a necessary condition only.

## 1. New phases on the split model

Take the new first four labels

    A=a/c,    B=1/c,    1,    D=d/c.

The true E partition is now the axis g of [partition.md §1](partition.md). The coefficient scalar class is H for the normalized family, since the old coefficient class was −H and the scaling adds 5H. The first-digit identities of C13 give

    [A]=[B]=−H,      [D]=0,      [B−1]=[A−D]=−p+H,
    [A−B]=p−H,       [D−1]=p,
    [A−1]=−p+H−α,   [B−D]=−p+H+α.

In particular the new scalar agrees with the class of (B−1)(D−1). The three parameters

    u³=(A−D)/(D(B−1)),    v³=(A−B)/(B(D−1)),    q³=BD/A

are in K up to the indicated cube roots, and all three right sides are cubes. Suppose ac≠d, equivalently A≠BD. The universal calculations of partition.md §§2–3 apply directly, since those sections do not require individual label cubes. The true axis g has exactly the common scalar action in an adapted orthogonal basis, so we can choose simultaneous phases with **all three V entries and Θ zero** in (4) there. The normalized first-digit scale and the determinant of the other axes play no role for this vanishing.

Write C=[q³−1]. The seven classes at the start of partition.md §4, in the same order, become

    C+p+H,  C+p−H,  C−p,  C−p,  C−p−α,  C−p+α,  C.

Indeed [A−BD]=C−H. The signed sum is p−C, and the quadratic phase change picks up the extra term H(i²−(i+k)²)=Hk(i−k). Hence, for M defined in partition.md §1,

    [M(ζ^(−i)u,ζ^(−j)v,ζ^(−k)q)]
      = p+p(i−k)²+(i−k)(α(j−k)+Hk).                           (1)

Again the sum of the first four classes is C. Thus the identity [M]=[(X−Y)(R−S)(X−R)(X−S)(Y−R)(Y−S)] of partition.md §5 applies unchanged.

## 2. Rank consequences

For b=1 take i−k=1. Formula (1) gives **every** class −p+r with r∈⟨α,H⟩. For each nonzero line of movements apply [rank.md §5](rank.md) to the four-label pencil of partition.md §5. The base rank is positive by rank.md §7. In particular

    rank F_{−p}(K_α K_H) ≥ rank F_{−p}(Q)+8 ≥ 9.

The new gain over the ordinary calculation of rank.md §7 occurs at K_H. When b≥2 one of α,H is zero, and this computation only reads the other one. The rank gains from the long direction in [six-rank.md](six-rank.md) remain available for b=2 without the exception ac=d.

## 3. The possible exception ac=d

Under ac=d the curve in the A,B,D coordinates has the involution T↦A/T of partition.md §1. Its quotient has genus one and its pullback is the true E by deck-simplicity of P. Unlike the case in that note, the residual axis of E is precisely the invariant line of this permutation, so no contradiction follows.

The induced polarization multiplier of E is then **two**. Indeed the degree-two map ramifies, so pullback on the elliptic Jacobian is injective. A nonzero kernel point would have order two by the norm map and define a connected étale double cover split by the map, impossible for a ramified map of the same degree. The norm-pullback composite is multiplication by two, giving the stated multiplier. In particular the exception requires the integer m of C13, sextic.md §1 to be two for the chosen realization.

Conversely if the multiplier is two, the elliptic projection of the Jacobian composed with the Abel map induces a degree-two map to E. For clarity, the pullback of this curve map is the given inclusion E→Jac by duality, since the Abel map induces the identity. The norm-pullback composite is therefore multiplication by two. The cover involution commutes with deck, because the map is equivariant up to a translation on E. Its induced transformation on the base is nontrivial and normalizes the six branch labels. The involution has six fixed points on the genus-four curve by Riemann–Hurwitz. Its two fixed base points must therefore be off the labels, with all three points above each fixed. Hence it is a triple transposition on the six labels. Its invariant residual line is the E partition, so the transpositions pair exactly the labels of equal weight in that partition. These are the original pairs (a,c),(1,d),(0,∞). The Möbius involution is consequently T↦d/T and ac=d.

For this exceptional divisor q³=u³=v³=1, (1) as a rational-function test is undefined. The prior bound from rank.md §7 remains

    rank F_{−p}(K_α K_H) ≥ rank F_{−p}(Q)+6 ≥ 7.

No universal fourth-field gain is asserted on this divisor.

## 4. A local check related to the extra sign

The vanishing of (4) in partition.md does not by itself eliminate the following exceptional local arrangement in the extra quadratic-sign setting of [C13, nu.md](../C13/nu.md). Assume p=0, α=H≠0 unramified, v(a)=v(d)=6, v(c)=0 and the pairs a,d and c,1 have relative gaps at least three over K₃ with v(λ)=1. Each relative gap equals three by the unramified classes. Put x=a/d−1 and y=c−1. Then

    u³=−cx/y,    v³=(1−a)/(1−d/c),    q³=1/(c(1+x)).

Suppose ac≠d. Since [1+x]=−H and [1+y]=H the leading residues at depth three cancel. Let n=v(1−c(1+x))≥4. Then u³ is a cube unit near one of exact depth n−3, forcing n≥7. The other depths for v³ and q³ are n+6 and n. Choose nearest roots with respective depths n−5, n+4, n−2 for u,v,q relative to one. At these phases J(v)=J(q)=J(vq)=Z and J(v/u)=2Z−J(u). Also J(uvq)=J(uq)=J(u), since relative changes have depth at least n−2 and the J quotient loses at most one. Thus the three V expressions vanish. For M the ratio to −(q³−1)/(3(v−1)) is a cube, by cancelling the factors differing from each other to relative depth at least six. Replacing 3(v−1) by v³−1 does not alter the class. The quotient is now −(1−d/c)/a, a cube. The unshifted calculation of §1 gives Θ=0 as well. This is compatible with the true E equations at this precision.

The option `--split` in [partition_check.py](partition_check.py) checks the formulas of §1 with the explicit nonzero V and Θ corrections allowed, together with the four-label identity, on 198,288 phase shifts. See [split-partition-check.txt](split-partition-check.txt). The multiplier choice of [auxiliary.md](auxiliary.md) shows that the exception in §3 can always be avoided when D₀>2.
