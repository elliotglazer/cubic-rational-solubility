# A simultaneous rank consequence over a real quadratic field

Use the residual and arithmetic identifications, including the order-108 line group, of the global corollary of C26/rm.md and its extension to $v_3(u)\le -4$. Thus $u=A/B$, $D^2=12u^3-3<0$, $k=\mathbf Q(D)$, and $\nu$ is the common rational normalization of C26/discriminant.md. Assume a prime $p_0\mid A$ satisfies $p_0\equiv-1\bmod9$.

**Claim.** There is a real quadratic field $K/\mathbf Q$, disjoint from any prescribed finite extension, and infinitely many cube classes of norm-one scalars $T\in K^\times$ such that over $K$
$$
 \eta\in \operatorname{Sel}_\lambda(J_{\nu T}),\qquad
 \operatorname{rank}W_T\equiv\operatorname{rank}E_{1,T}\equiv1\pmod2 .
$$
Here the Selmer group denotes the first kernel with the sign carrying the line mark, $W$ is the normalized mixed surface, and $E_1$ is the normalized distinguished pure elliptic curve. Only the ranks assume finiteness of the corresponding three-primary Tate–Shafarevich groups as in C26/rm.md over $L=Kk$ for $W_T$, and paper/prymparity.tex, Lemma prymparity:index, over $K$ for $E_{1,T}$ and its cyclotomic sign twist.

**Field and scalar.** Take a finite set of rational places containing infinity, three, the numerator primes, the poles of $q$, all ramification of the lines and all bad reduction in rm.md. Require $K$ ramified at $p_0$, with completion $\mathbf Q_p(\zeta)$ at three and at every inert numerator prime other than $p_0$. Require splitting at all remaining places of the set. This is possible by weak approximation, using a fresh ramified prime for disjointness, in particular from the line field. Over $p_0$, $k$ is unramified quadratic, so the place of $k$ is nonsplit in $L/k$. All other places of $k$ in the set split, because $k$ has local completion $\mathbf Q_p(\zeta)$ at three and the inert numerator primes.

Write $\tau$ for conjugation of $K/\mathbf Q$, extended to $L$ fixing $k$. Take $T=x/\tau x$ for $x\in K^\times$. At numerator primes where $[P]\ne0$ prescribe $x=\zeta$ locally modulo cubes when $K$ has completion $\mathbf Q_p(\zeta)$ of degree two, and $(\zeta,1)$ when it splits. Thus at every place of $L$ over these primes $[T]=\pm[P]$ as required. Elsewhere in the finite set prescribe $x=1$ modulo cubes, including at $p_0$ and at three for $v_3(u)\le-4$. Apply the ray class construction of rm.md now over $K$, choosing a single fresh prime of absolute degree one split in the line field as support of $x$ modulo cubes away from the set. This is possible since the line group over $K$ still has order 108 and no quotient of order three. Already its subgroup fixing $D$ has no such quotient by rm.md and that subgroup has index two. The primes of absolute degree greater than one have density zero. The conjugate prime is distinct and also splits. Varying this pair gives infinitely many twist classes. The local calculations of rm.md give the first Selmer assertion over $L$, hence over $K$ by restriction and corestriction at each nonsplit place.

**Mixed rank.** The half-rank result of rm.md yields $\operatorname{rank}W_T(L)\equiv2\bmod4$. We have $gHg^{-1}=\sigma(g)H$ over the rationals for $H=\lambda j$, where $\sigma$ cuts out $k$. Indeed this holds over the cyclotomic field by cmaxesell since $j$ transforms by $\sigma$ there. A possible additional quadratic scalar on the Tate action does not change conjugation on endomorphisms. Over $k$ it holds by the choice of $j$ in rm.md, and the two subgroups generate the rational group. The off-diagonal endomorphism of rm.md on the restriction of scalars acts on $W_T(L)\otimes\mathbf Q$ as the map from the conjugate twist by $H$ composed with $\tau$. It has square three and anticommutes with $\rho\in\operatorname{Gal}(L/K)$ nontrivial. Indeed $\rho$ commutes with $\tau$ on $L$, fixes $T$, and negates $H$. The conjugate-twist map is independent of cube root choices. Thus the two eigenspaces of $\rho$ have equal dimension, proving the odd rank over $K$.

**Distinguished rank.** Apply prymparity:index. At the single three-adic place the index is one from the degree-two completion containing $\zeta$. The two real contributions agree because every real scalar is a cube. Away from three the index is zero at places containing $\zeta$. At every remaining finite place the residue characteristic is inert in the cyclotomic field. Over the local cyclotomic extension the other sign also splits by its unramifiedness, and $q$ is a cube by its valuation and the rational unit group. The normalized distinguished axis there is isogenous to $y^2+y=x^3$ by notes/h3-descent §1. The further twist is unramified since the only new support primes split in the line field containing the cyclotomic field. Hence the elliptic curve has good reduction over this unramified local extension, and therefore already over the original completion. Its sign twist has good reduction as well, giving index zero. The claimed odd sum follows.

**Scope.** The exchanged pure pair still has even rank by C10/result.md §11. Neither a point on that pair nor the global Kummer lift of the mark follows here. The numerical hypothesis occurs, for example, at $u=-408$, since $-408=-2^3\cdot3\cdot17$, $N=203751937$ and $M=271669249$ are primes satisfying the tests of C26/result.md. The exact coordinate comparison passes, and the auxiliary splitting certificate for the 27 lines uses $11329$ and $(10101,2094,59,2260,2253,5262)$ in the order of the table in that file. As throughout, applying the arithmetic argument requires the stated geometric identifications.

## Extension to any inert numerator prime, or to the numerator at three

The same conclusion on the first Selmer group and two odd ranks holds over a totally real field of degree prime to three under substantially weaker assumptions. Drop the norm-one requirement, retain the other residual and arithmetic hypotheses of rm.md, and allow also $v_3(u)=-2$. Assume only that there is a numerator prime $p\mid A$ with $p=3$ or $p\equiv2\bmod3$. In particular this covers **all** $v_3(u)>0$, and it covers $-24/73$ already using two. Here assume three-primary finiteness as in prymparity:index over the working field for the two factors and their cyclotomic sign twists. No rank consequence for the exchanged pair is asserted.

### One local pair

Over $\mathbf Q_p$ the two signs agree and are nonsplit. Let $M$ be the splitting field of the 27 lines there together with $\zeta$, and let $K_0$ be the fixed field in $M$ of a negative involution. Thus $M=K_0(\zeta)$ and $m=[K_0:\mathbf Q_p]$ is a power of three. In fact $m\le9$, since $\alpha=0$ and the positive group is contained in the kernel of this nontrivial global character on $H_3$. The lines split over $M$, so the mark vanishes over $K_0$ by restriction and corestriction, or directly by existence of a fixed line under the involution. Every local normalized scalar works.

We assert that the indices of $W_T$ for $T=1$ and for any noncube $T\in K_0^\times$ have opposite parities. We use the mixed local calculation of C10/wild.md §1, spelling out its sign and local-extension issues here.

Over $M$ the two eigencurves of the normalized mixed surface are split Tate curves as in rm.md, with absolute valuations of their invariants in ratio three. Their sum is a degree-four isogeny. Let $H=M^\times/M^{\times3}$. The untwisted local first Kummer image over $M$, in the notation of C10/wild.md, is $lH$, where $l$ spans the toric line of $W[\lambda]$. For nonzero $t=[T]$ the corresponding image is
$$
                         l\,t^\perp + e\langle t\rangle ,
$$
where $e$ is any complementary vector and perpendicularity is for the cubic Hilbert pairing. We give the verification to cover both residue characteristics. The uniformizing torus has cocharacters free of rank one over the Eisenstein integers since the deck acts with minimal polynomial $X^2+X+1$ and their class number is one. It is split before twisting. The image from the torus is all of $lH$ then. After nontrivial twisting the torus is the norm-one torus for $M(\sqrt[3]T)/M$ because the augmentation lattice of the cyclic group of order three is that Eisenstein lattice. Its $\lambda$-kernel is the diagonal $\mu_3$, so its Kummer map gives $l t^\perp$ by the norm sequence. The full first-kernel torsion gives $W[\lambda]t$, since the original mixed representation is trivial modulo $\lambda^2$ on $G_M$ by cmaxesell:congr and $\alpha=0$. Both displayed descriptions have dimension $\dim H$, the full Kummer dimension by the order-nine rational kernel and the local determinant index of $\lambda$ in dimension two (zero away from three and $[M:\mathbf Q_3]$ at three). The toric kernel embeds because the period lattice is torsion-free. This proves the formulas.

The involution of $M/K_0$ acts **by a scalar** on $W[\lambda]$. Indeed $j$ is defined over $K_0$ by the transformation rule $\chi\sigma$ proved above, so both eigencurves are defined over $K_0$. Let $\epsilon$ be the sign of the splitting of the Tate torus on the curve with the smaller absolute invariant valuation. On the other it is $\chi\epsilon$, because the isogeny $\lambda$ between them transforms by $\chi$, and its restriction to the tori is nonzero. The isogeny from the smaller valuation to the larger one has toric kernel $\mu_3$ over the splitting field, by the period valuations (quotient by the roots of unity cubes the period, whereas a nontoric subgroup divides its valuation by three). Its kernel character over $K_0$ is thus $\chi\epsilon$. The reverse isogeny has period kernel with character $\chi\epsilon$ as well. Equivalently it is the dual isogeny with the cyclotomic sign of the map included. The product sum isogeny is prime to three, proving the scalar assertion. Twisting fixes this first kernel.

Now $t$ is invariant in $H$, and the quotient $H/t^\perp$ is anti-invariant by the sign of the Hilbert pairing and its nondegeneracy. Thus the two Kummer images exchange one eigendirection for the opposite sign, regardless of the common sign from identifying coefficients with $\mu_3$ or twisting the source by $\chi$. Taking invariants gives the local Kummer spaces over $K_0$ by restriction and corestriction, and the rational kernel term is unchanged. The two indices therefore differ by one.

For $p\ne3$ one may always use the unramified cubic extension for $K_0$, even if the minimal field is smaller. Indeed at every such numerator prime the line action over $\mathbf Q_p(\zeta)$ is unramified. The pure normalized factors have good reduction there since $q,P$ are units, and the monodromy divisibility in rm.md, §Exact choices for the mark, holds independently of $[P]$ since the two Tate valuations are $9h,27h$. Consequently inertia is trivial modulo $\lambda$ on the glued lattice. The geometric line action is faithful there and $H_3$ has exponent three. This proves the assertion. As a separate parity check, for the first local scalar the two Tate lengths over $M$ have sum odd since the valuations differ by a factor of three, as in the final Tate calculation of cmaxesnine:dyadic applied at a genuine numerator prime. For a uniformizer twist the mixed inertia-fixed three-primary group has length two by the unipotent-times-scalar determinant there.

### Global realization

If $m=1$, enlarge $K_0$ by an odd cubic extension. Take a totally real field $K$ of degree $2m+2$, hence prime to three. Prescribe the local algebra at $p$ to be
$$
                     K_0\times K_0\times\mathbf Q_p(\zeta).
$$
Use $T=1$ and a uniformizer on the first two factors and any admissible class from rm.md on the third. At every other old finite prime $l$ take $m+1$ copies of $\mathbf Q_l\otimes\mathbf Q(\zeta)$, using identical admissible local choices on the copies by rm.md and denom.md. Include every bad prime and all primes ramified in the lines. At the prime $p$, the last factor has even mixed index (zero or two). Every other old prime contributes even parity on the mixed and distinguished factors since $m+1$ is even. All real contributions occur with even multiplicity. At the distinguished factor the index sum may have either parity, so reserve one more prime as follows.

Choose a fresh rational prime of good reduction with Frobenius a negative involution in the line field by Chebotarev. Require it to split completely in $K$. At one of its places one may choose $T$ trivial or a uniformizer, keeping it trivial at the others. A line is fixed so the mark vanishes. The original indices are zero by good reduction away from three. For a uniformizer scalar the inertia-fixed three-primary group over the cyclotomic completion is precisely the first kernel on either factor. This kernel is rational there because the lines split and the pure and mixed residual actions on $G_F$ are trivial. Thus the mixed index stays even and the distinguished index changes by one by the local length calculation in C10/result.md §11. Select this option to make the distinguished sum odd.

All these prescribed completions are realized by polynomial approximation and Krasner's lemma. Requiring additionally total ramification at a fresh prime unramified in the prescribed finite extension enforces irreducibility and disjointness from that extension, chosen also to contain the lines. Indeed every intermediate field of the chosen global field is totally ramified there. Now use the ray class construction over $K$ as above for $T$ itself, with one new prime split in the line field, varying it to obtain infinitely many cube classes. That prime contains $\zeta$ so contributes no index, and the mark vanishes there. Everywhere outside the prescribed set and the new prime the twist is unramified at good reduction. The first Selmer assertion follows, and prymparity:index gives the two odd ranks.

This argument does not need an absolute formula for $\nu$ except to use the explicit denominator choices. In particular the mixed parity variation at three uses the split Tate torus of the numerator branch, independently of any approximation by potentially good reduction. The case of a denominator at three with **no inert numerator prime** is left out of this extension.

## The entire denominator branch at three

In fact the two odd ranks and the first Selmer assertion extend to the entire residual branch $n=-v_3(u)\ge2$ with $1-4u^3$ square at three. No numerator condition is needed. Use the same three-primary finiteness hypotheses as in the preceding section for the rank assertions. Together the two sections cover all the residual parameters under consideration. The required totally real degree is at most twenty. We retain the geometric identifications and the finite exceptions in the cited sections of the paper.

The local comparison in paper/cmaxesdeep.tex can be used here **without ordering the pure axes**. Unlike the case of that proposition we now have $\sigma=\chi$ locally, and we compute only the mixed index, leaving the distinguished elliptic parity to the auxiliary prime. We give the field and descent details.

Use $v(3)=1$. Here $[q]=[9]$ over $\mathbf Q_3$. The normalized scalar
$$
                              T=q
$$
makes the mark locally Kummer over $\mathbf Q_3$ by denom.md at $n=2$ and by the rational tangent calculation in explicit.md for $n\ge4$. Choose $\pi^3=3/2$, $D_b=\mathbf Q_3(\pi)$. Then $2q$ is a cube over $D_b$ while
$$
      a=\frac{-1}{2(1-\pi)^3},\qquad [a]=[q],\qquad
      v(a-1)=4/3 ,
$$
since $-1/2=1-\pi^3$. Adjoin a root of
$$
                           r^3+3(r-1)=a.
$$
Putting $r=1+x$ shows $v(x)=4/9$ by the Newton polygon, so $D_0=D_b(r)$ is totally ramified of degree nine over $\mathbf Q_3$. Moreover
$$
                   v(a/r^3-1)=13/9 .
$$
Its integral depth in $D_0$ is thirteen, below the critical depth $27/2$ and prime to three. Thus its class is nonzero by the cube expansion. For a unit congruent to one with a cube root in $D_0$, the root reduces to one and its difference from one has either valuation below $1/2$, giving integral depth divisible by three for the cube, or valuation above $1/2$, giving depth above the critical one.

Take $D'$ the unramified quadratic extension of $D_0$, $K'=D'(\zeta)$, and $L'=K'(\sqrt[3]q,\sqrt[4]3)$. In particular $[D':\mathbf Q_3]=18$. These fields satisfy precisely the local depth requirements of cmaxesdeep:comparison. Indeed $K'$ contains all quadratic extensions of $D_0$, and $L'/D'$ is Galois. The degree over $K'$ is three or six, and $L'$ contains $\sqrt[3]2$. Write $a/r^3=q/y^3$ with $y\in D_0$. The element
$$
               (\sqrt[3]q/y-1)^2/[L':K']
$$
has trace one and valuation $2(13/27)-1=-1/27>-1/12$. The trace follows by summing the three cube roots, and the valuation follows from the cube expansion since $13/9<3/2$.

For the descent, $X=(\lambda+D)/(\lambda-D)$ belongs to $\mathbf Q_3$ because $D/\lambda$ does. The involution $j$ is defined over $\mathbf Q_3$ by its character $\chi\sigma$. The two eigencurves over $K'$ have the respective equations
$$
                y^2+3(1+X^{\pm1})xy+qy=x^3
$$
from cmaxesdeep. Each descends separately to $D'$ in those coordinates up to a sign character trivial over $K'$. These signs agree. Indeed the degree-three isogeny given by $\lambda$ from one to the other transforms by $\chi$, and in those equations its differential multiplier is $\pm\lambda X$ or $\pm\lambda/X$ by cmaxesdeep. The simultaneous scaling by $\sqrt[3]q$ does not change the multiplier. Since $X$ is fixed, field action alone already accounts for the character $\chi$, forcing the two additional signs to coincide.

Apply the good-coordinate comparison of cmaxesdeep, paragraphs “The nearby elliptic equations” through the graph quotient. All valuations and formulas remain the same, with $v(Y)=n/2+1/3$ for $Y=(1+X)/\sqrt[3]q$. In particular the good equations agree with the central pair modulo valuation $5/6$, the maps $\lambda$ agree by the same special-fibre computation and rigidity, and the differential divided by $\lambda$ is integrally invertible. The descent check here uses no exchange of the two equations. The extra common sign acts by the same negation on the completed ordinates, independent of the parameter, and hence still respects the comparison. The common scalar twist $T=q$ is defined by roots already in $L'$, so the comparison after twisting applies too.

The central operator is $(P,Q)\mapsto(\mu Q,\mu P)$ for $\mu=\pm\lambda$, as in cmaxesdeep. The diagonal and antidiagonal consequently descend, with opposite orientations of the deck. Up to the common sign and prime-to-three isogenies the two elliptic parameters in the short models of mixedpairthree:cube are
$$
                   qT/2=q^2/2,\qquad q/(2T)=1/2.
$$
The first is a cube over $D_0$, the second is not. Since the two possible signs differ by $\chi$, and the indices on those two sign twists sum to the even integer eighteen, neither affects the required parity. By mixedpairthree:cube the index of the mixed surface over $D'$ is odd.

Finally take a totally real degree-twenty field with local algebra $D'\times\mathbf Q_3(\zeta)$ at three. Use $T=q$ on both factors, with mixed contribution odd plus even. At all remaining old places use ten copies of the cyclotomic algebra, as in the preceding construction. Tune the distinguished elliptic rank parity by the separate negative prime and realize the scalar globally as before. This proves the extension.

**Limitation.** These results provide two positive ranks on the same twist as a local Kummer mark. The remaining exchanged pair has even rank over every field in this construction by C10/result.md §11. A positive rank for it and a compatible global lift of the class on the original fivefold are both still open here.
