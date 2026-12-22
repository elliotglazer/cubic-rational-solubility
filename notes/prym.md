# Cubic Prym descent, a conditional switching argument

Research note, 21 December 2026. The local calculations and the conditional group-theoretic argument below are independent of the existence of a suitable slice on a cubic surface. **The full Galois image hypothesis and the simultaneous initial Selmer conditions are hypotheses.** I have not established either of them for all cubic surfaces.

## 1. The four maps

Let \(k\) be a number field without a primitive cube root of unity and let \(\chi\) denote its mod-3 cyclotomic character. Suppose \(D\) is a smooth geometrically connected projective curve over \(k\), \(b_0\in D(k)\), and \(C_v\to D\) the normalization of \(z^3=f/v\), \(v\in k^*\). Write \(\Omega\) for the nonempty geometric branch set, and \(m_i=\operatorname{ord}_i(f)\pmod3\). Write \(\sigma\) for the deck generator over \(k(\zeta_3)\). All unlabelled dimensions below are over \(\mathbf F_3\).

Put \(J_0=J(D)\), \(J=J(C_v)\), \(P=\ker(\operatorname{Nm}:J\to J_0)\), \(Q=J/\pi^*J_0=P^\vee\). Ramification makes \(\pi^*\) injective. Indeed a nonzero geometric kernel point would yield an étale cyclic triple cover of \(D\) through which \(\pi\) factors. Duality then gives connected norm kernel. The maps used here are
\[
 P\xrightarrow{j}Q\xrightarrow{d}P^\chi
 \xrightarrow{j^\chi}Q^\chi\xrightarrow{e}P .
\]
Here \(j\) is the induced polarization, \(d\) is induced by \(\sigma-\sigma^2\) on \(J\), and \(e=d^\vee\). The sign in \(e\) is negative with our convention for \(d\). The composition is multiplication by 3 because \((\sigma-\sigma^2)^2=-3\) on \(P\). Write
\[
 T=J_0[3]=\ker j,\quad W=P[\sigma-\sigma^2],\quad
 U=\mathbf F_3[\Omega]^0/\langle m\rangle,
\]
where the superscript 0 means degree zero. Then
\[
 0\longrightarrow T\longrightarrow W\xrightarrow j U\longrightarrow0,
 \qquad
 0\longrightarrow U\longrightarrow W'\xrightarrow d T^\chi\longrightarrow0,
 \quad W'=Q[\sigma-\sigma^2].
\]
In particular \(U=\ker d\). To check this, push degree-zero branch divisors upstairs to their ramification points and pass to \(Q\). Their only relations modulo pullbacks are multiples of 3 and the divisor of \(z\). Indeed a function whose divisor is invariant under \(\sigma\) is a \(\sigma\)-eigenvector, of the form \(z^a h\) with \(h\) pulled back. Subtract a pullback dividing the norm by 3 to lift such a class to \(W\). The counts agree since the genus formula gives \(\dim P=2g(D)+|\Omega|-2\) and \(\#W=3^{\dim P}\). The second sequence is the ordinary linear dual of the first after the identifications \(T^*=T^\chi\) and \(U^*\simeq U\). The latter identification can also be seen from the diagonal pairing with entries \(m_i^{-1}\). For the duality of the maps, Cartier duality gives \(W^\vee=W'^\chi\), and the annihilator of \(T\) gives the kernel of \(d\) on \(W'\). All four kernel modules and the displayed sequences stay fixed under cubic twisting since \(\sigma\) acts trivially on them.

There is a class \(\tau\in H^1(k,W)\) independent of \(v\) lifting the class of the \(P\)-torsor \(\operatorname{Nm}^{-1}(b_0)\subset\operatorname{Pic}^1 C_v\). Pick one ramification point \(R\) and take the coboundary of \(R-\pi^*x\), where \(3x=\pi R-b_0\) on \(J_0\). Its projection to \(U\) is the cocycle \(g\mapsto gR-R\) on the branch set, modulo \(m\). If \(\tau\) is everywhere locally Kummer for \(dj\) and its image in \(H^1(k,P)\) vanishes, then \(C_v\) has index one provided it has local index one everywhere. Indeed there is a rational class of degree one and the obstruction to representing it by a divisor is in \(\operatorname{Br}(k)\) and vanishes everywhere locally. This is the same last step as [Colliot-Thélène–Scavia–Skorobogatov, Lemma 6.1](https://arxiv.org/pdf/2607.18906).

## 2. What the four Selmer groups suffice to prove

Use subscripts on \(s\) for the dimensions of the four isogeny Selmer groups, and let \(b=\dim U(k)\), \(b'=\dim U^\chi(k)\). Assume finiteness of the relevant 3-primary Tate–Shafarevich groups. The [Cassels–Tate pairing and its functoriality](https://arxiv.org/pdf/math/9911267) show that the order of \(\operatorname{Sha}(P)[3^\infty]\), modulo squares, equals \(\#\ker(j|\operatorname{Sha})\). Indeed the induced skew pairing is alternating on this odd-primary part and has precisely that kernel. The same applies to \(P^\chi\). Since \(d,e\) are dual, the ratio \(\#\ker(d|\operatorname{Sha})/\#\ker(e|\operatorname{Sha})\) equals the order ratio of the two groups for \(P,P^\chi\). Consequently the sum of the four dimensions of the respective kernels on \(\operatorname{Sha}\) is even.

Multiplying the four Mordell–Weil cokernel orders divided by kernel orders gives \(3^{\operatorname{rk}P(k)}\) by composition. If \(T(k)=T^\chi(k)=0\), it follows that
\[
 s_j+s_{j^\chi}+s_d+s_e\equiv\operatorname{rk}P(k)+b+b'\pmod2 .
\]
For the rank argument it is sufficient to know \(s_j-b\equiv s_{j^\chi}-b'\pmod2\), which is equivalent to \(\operatorname{rk}P(k)\equiv s_d+s_e\pmod2\).

If both \(j\)-Selmer groups are exhausted by known Kummer classes, \(s_e=0\), and \(s_d\le1\), then \(\operatorname{Sha}(P)[dj]=0\). Indeed \(j,j^\chi\) induce isomorphisms on the finite 3-primary groups by duality. Both group orders are squares. The map \(e\) is injective on these groups, so \(d\) is surjective and its kernel a square of order at most 3. This proves the assertion.

A weaker sufficient condition allows \(\ker(j|\operatorname{Sha})\) and \(\ker(j^\chi|\operatorname{Sha})\) to have the same dimension parity, provided every class of the \(j\)-Selmer group comes from \(J_0(k)/3\subset H^1(k,T)\) or is already Kummer for \(j\). The order argument still gives injectivity of \(d\), so the image of \(\tau\) in \(H^1(k,P)\) is killed by \(j\). Any class induced by \(J_0(k)/3\) dies upon mapping to \(H^1(k,J)\) by functoriality of \(\pi^*\). The required rational class in \(\operatorname{Pic}^1(C_v)\) still follows.

## 3. Exact local widths

At any place \(q\) one has, for the local Kummer condition \(L_j\subset H^1(k_q,T)\),
\[
 L_j\cap\delta_3 J_0(k_q)
 = \delta_3 \operatorname{Nm} J(k_q).
\]
Indeed the image of \(\delta_3 x\) in \(H^1(k_q,P)\) is the norm connecting class of \(x\), as seen by lifting \(x/3\) via \(\pi^*\).

Consider a finite place of residue characteristic different from 3, good for \(D\), the branch divisor and the untwisted cover. Let \(F\) denote arithmetic Frobenius and \(\epsilon=\chi(F)\). Write
\[
 t=\dim T^F,\quad t'=\dim(T^\chi)^F,\quad
 u=\dim U^F,\quad u'=\dim(U^\chi)^F.
\]
Here \(t=t'\) by the Weil pairing. Write \(r\) for the rank of the connecting map \(U^F\to T_F\) of the first kernel sequence, and \(r'\) for its counterpart twisted by \(\chi\). Subscripts \(F\) denote coinvariants. By ordinary duality the second sequence has connecting rank \(r\), and its twist has rank \(r'\).

For a unit twist the four conditions are unramified. For a twist of valuation prime to 3 the following table gives, in order, old dimension, dimension of intersection with the old condition, and new dimension.
    
| map | old | common | new |
| --- | ---: | ---: | ---: |
| \(j\) | \(t\) | \(r\) | \(t\) |
| \(j^\chi\) | \(t'\) | \(r'\) | \(t'\) |
| \(d\) | \(u\) | \(r\) | \(u'-r'+r\) |
| \(e\) | \(u'\) | \(r'\) | \(u-r+r'\) |

Proof. For a tame ramified cubic twist the inertia-invariant 3-primary torsion of \(P\) and \(Q\) is exactly \(W,W'\) because inertia acts by a nontrivial power of \(\sigma\). Frobenius acts on these modules independently of the twist. Local Kummer images may be computed on the 3-primary torsion as the prime-to-3 and pro-residue-characteristic parts are uniquely 3-divisible. For a local point of 3-power order the image is unramified precisely when it lifts to an inertia-invariant preimage, again necessarily of 3-power order. Thus the \(j\)-intersection is \(U^F/jW^F\), of dimension \(r\), and the \(d\)-intersection is \((T^\chi)^F/d(W')^F\), of dimension \(r\). Counting the rational inertia-invariant domain and codomain then gives the last column. The same calculation applies to the twisted dual maps.

Over a real or complex place \(H^1(k_q,V)=0\) for these modules by order, so every local Selmer condition has dimension zero. Real and complex terms in expressions using Tamagawa ratios must be retained as kernel-order factors if one uses that formulation. They cause no *variation* in the local-condition calculation here.

For the \(j\) and \(j^\chi\) Selmer groups, the local Kummer subspaces are Lagrangians in the symmetric cup-product space given by the alternating Weil pairing. The pairing on \(T\) is the inverse of that from \(J_0[3]\), as is also seen from the isotropic graph giving \(J_0\times P\to J\). In particular this pairing is unchanged by twisting. The parity of the change in the global Selmer dimension is the sum of the losses of local directions, by [Mazur–Rubin, Theorem 1.4](https://annals.math.princeton.edu/2007/166-2/p08), or the Lagrangian proof of [Klagsbrun–Mazur–Rubin, Theorem 3.9](https://arxiv.org/pdf/1111.2321). If old and new differ only at one prime and each loses one direction, the global Selmer dimension changes by exactly one. It drops when an old class leaves, and increases otherwise. This follows by intersection of the global groups and the parity assertion.

For \(d,e\) the local structures are mutually orthogonal by duality. Poitou–Tate, or the Greenberg–Wiles formula, gives the change in \(s_d-s_e\) as the sum of the changes in the local dimension for \(d\). This does not require a parity conjecture.

## 4. A local way to change the parity

Suppose \(q\) has residue characteristic prime to 6, \(\#\kappa(q)\equiv-1\pmod 3\), and \(D\) has good reduction. Suppose the branch points are integral and distinct modulo \(q\) except for one pair with equal exponent, coalescing at a rational residue point with local model \(y^3=z^2-\pi\) over the strict henselization, \(\pi\) a uniformizer. Inverting the function handles exponent two. Assume no vertical twisting in this unit model and separable remaining branch locus. Consider changing from a unit to a twist with valuation prime to three.

The table of §3 still applies with \(U,W,W'\) replaced by their invariants under the transposition \(\iota\) switching the colliding points. Here is a verification. Over the maximal unramified field adjoin \(\rho\) with \(\rho^6=\pi\), and separate the two sections with a tail in the coordinate \(t=z/\rho^3\). The cover on the tail is \(w^3=t^2-1\) with \(w=y/\rho^2\). At the attaching point the base equation is \(zs=\rho^3\). The cover is \(y^3=z^2(1-s^2)\), giving \(z=a^3,\ s=b^3,\ ab=\rho\) after absorbing a unit cube. Thus the tail attaches at a single separating node. The central component is the normalized cyclic cover with the one merged branch point of exponent two. Its genus drops by one and the tail is elliptic. This is compact type, so the prime-to-residue-characteristic Tate module splits as that of the two Jacobians by the good reduction of the relative \(\operatorname{Pic}^0\) of a compact-type curve. The normalization construction is local and the other simple branch points have smooth models.

On the elliptic tail a tame generator acts as \((t,w)\mapsto(-t,\zeta_3^{\pm1}w)\). Its cube acts by elliptic negation, still true after a cubic twist. The tail contributes no inertia invariants to 3-primary torsion. On the main part inertia is trivial for a unit twist and acts by a nontrivial power of \(\sigma\) for a ramified twist. The two kernel sequences have inertia of order at most two, since lifts can be made using division by 3 in the good Jacobian over the field of the branch points. The anti-invariant summand has no local \(H^1\), by inflation-restriction and the tame-inertia calculation, or the local Euler characteristic and duality. In the unit model the inertia-fixed summands are unramified. This gives the stated replacement in the table.

Write \(r,r',u,u'\) for the modified ranks. The variation of \(s_j+s_{j^\chi}\) at this prime is congruent to \(r+r'\) modulo two, and that of \(s_d-s_e\) equals \(u'-u+r-r'\). The sum of the two changes is congruent to \(u'-u\). For a branch set of even size and constant exponents, collapsing the pair gives an odd number of letters including one fixed by Frobenius. The plus-one eigenspace of the permutation representation has dimension the number of cycles and the minus-one eigenspace has dimension the number of even cycles. Passing to the degree-zero quotient by \(m\) removes exactly two plus-one dimensions, since the fixed letter has weight two, nonzero in \(\mathbf F_3\), and thus splits the degree map. Equivalently one can split off the invariant hyperbolic plane spanned by \(m\) and this letter using the invariant diagonal pairing. Hence \(u-u'\) is the number of odd cycles minus two and is odd. This supplies one local parity flip if the prescribed local solubility data can be met simultaneously. At an ordinary good place with an even branch set and a Frobenius orbit of length prime to three, the analogous contribution is even, by splitting off the plane using the orbit sum.

For example it is sufficient for local solubility of both norm torsors at the collision to have a separate simple rational branch point congruent to \(b_0\) modulo \(q\). The difference then lies in \(3J_0(k_q)\) by good reduction, and subtracting the pullback of a third of that difference gives the required norm. Another sufficient condition is a separate simple rational branch point and \(J_0(\kappa(q))[3]=0\). A local computation alone does not impose those conditions on the global slice.

## 5. A conditional width-one lemma, and where it fails for the proposed surface

Take a block set \(\Omega\) of \(3n\) letters, \(6\mid n\), with block group \(B=S_n^3\rtimes S_3\). Suppose the sign \(\epsilon\) of the block permutation is independent of \(\chi\), as in the construction using a fixed irreducible binary cubic. Take all exponents \(m_i=1\). As an abstract group computation, first assume the joint image on \(\Omega,T\) is \(G_0=B\times\operatorname{GSp}(T)\), and the image on \(W\) above it has full translation kernel \(M=\operatorname{Hom}(U,T)\). Assume \(\dim T\ge6\).

Then \(b=b'=0\). Indeed invariance under the three internal symmetric groups forces the three blocks to be constant, since their product has no homomorphism to \(\mathbf F_3\). The remaining module is \(\mathbf F_3^3/\langle(1,1,1)\rangle\) and has no \(S_3\) invariants. The same assertion for its \(\chi\)-twist is immediate by independence.

Assume at the outset that \(s_j,s_{j^\chi}\) have equal parity, that \(\tau\) is everywhere locally Kummer and that the curves have local index one. Then both polarization Selmer groups can be killed by cubic twisting while leaving both \(d,e\) Selmer groups unchanged and preserving these local conditions. At the auxiliary primes used here a companion isogeny with kernel \(\epsilon\) and its dual have zero local \(H^1\), and a companion equation \(vX^3+g(Y,Z)=0\), where \(g\) gives the block permutation, has a local point with \(X=0\).

Here are details of the argument under the stated image hypothesis.

1. Let \(G\) denote the joint finite image. Inflation \(H^1(G,T)\) vanishes. Indeed the central element \((1,-I)\) kills \(H^1(G_0,T)\) by Sah's lemma. Restriction to \(M\) has image in \(\operatorname{Hom}_{G_0}(M,T)=U^{G_0}=0\), since the natural symplectic module has only scalar endomorphisms. The same argument works for \(T^\chi\).
2. The projected branch class \(\eta\in H^1(G_0,U)\) is nonzero since an invariant degree-one vector modulo the ramification relation would give a homomorphism \(G_0\to\mathbf F_3\), necessarily zero, and a constant vector cannot have degree one. No cocycle with values in \(W\) projecting to \(\eta\) can inflate from \(G\). Otherwise its restriction \(a:M\to T\) would be evaluation at a vector \(u\in U\), by equivariance under the symplectic subgroup. Conjugation by a general \(g\) gives \(a(gLg^{-1})=g a(L)-(gLg^{-1})\eta(g)\), forcing \(\eta(g)=gu-u\).
3. On the absolute subgroup fixing \(G\), the restrictions of the two Selmer bases and \(\tau\) therefore have joint image the full product of copies of \(T,T^\chi\). Indeed dependence of the \(T\)-valued restriction of \(\tau\) on the other \(T\)-valued cocycles would contradict point 2 by subtraction. The modules \(T,T^\chi\) are absolutely simple and mutually nonisomorphic, so their direct sum with multiplicities is semisimple. One may also impose trivial Frobenius in the exponent-three quotient of any ray class field. There is no common quotient of order three, since \(G_0\) has none and \(M\) has zero symplectic coinvariants. The additional trivial modules do not intersect the \(T,T^\chi\) evaluations.
4. Choose Frobenius split for \(\chi\), transposing two blocks with combined cycles \(2,2(n-1)\), and with cycles \(1,n-1\) on the fixed block. Thus \(u=u'=2\). Choose a symplectic transformation fixing a plane, acting by one transvection on a second plane and minus identity on the complement. Then \(t=t'=3\). Prescribe translation component giving a rank-two map \(U^F\to T_F\), possible by the full translation hypothesis. The local table shows that the \(d,e\) conditions remain unchanged and the other two change by one line each. Prescribe \(\tau(F)=0\), possible by basing its construction at the fixed branch point, and make one old class from each nonzero polarization Selmer group evaluate outside the corresponding intersection. Points 1–3 allow these simultaneous prescriptions by Chebotarev.
5. Require the prime to be a cube in the ray class group for a modulus supported at all places to be protected, including those over 3, with exponents sufficiently large to force local cubes. Thus there is a global factor of valuation \(1\bmod3\) there and \(0\bmod3\) elsewhere, a local cube at all protected places. Multiply \(v\) by this factor. Every nonzero polarization Selmer dimension drops by one, and any zero one rises by one. Equal starting parity guarantees success after the larger of the starting dimensions many steps. Local solubility at the new prime follows from the fixed branch and the Frobenius value of \(\tau\), and the other good places retain unramified conditions.

### The fixed geometric part

This proof does **not** apply verbatim to the marked surface. If the three block divisors differ by multiples of three geometrically, the translation group over the fixed geometric part annihilates the block vector \(w=(1,-1,0)\) constant by blocks. Here \(w\) transforms by \(\epsilon\), so the choice of Frobenius in step 4 deliberately removes that vector from \(U^F\). This by itself would allow \(M=\operatorname{Hom}(U/\langle w\rangle,T)\) in the local rank computation. But the global cohomology calculation and the reducible residual module still require attention. In particular, the class of the other block vector in \(U/\langle w\rangle\) is invariant, so one must re-evaluate the inflation group as well.

Let \(S\) be a fixed isotropic subspace of \(T\) coming from the ambient surface's mod-3 cohomology. The induced local condition on \(H^1(k_q,S)\) is the preimage of \(L_j\). Old classes coming from \(H^1(k,S)\) can be invisible to a width-one change using \(S^F=0\). The same problem arises for the twisted subspace. A useful two-stage test, conditional on its local and global hypotheses, is as follows. Suppose at a split prime the induced condition on \(S\) loses and gains one line and an old class and an old *dual induced* Selmer class each evaluate outside the respective intersections. Then the induced Selmer dimension drops by one. This follows from reciprocity against the old dual class, which rules out a new ramified direction. It is necessary here to use the exact orthogonal complement of the induced condition on \(S\), not merely a class in the other polarization Selmer group. The latter implication would require a separate local comparison.

Separate branch support alone does not prove the full translation hypothesis. If \(S\) restricts trivially to each individual branch curve on the surface, Kummer translations obtained by moving a point on one such curve have no component in \(T/S^\perp\simeq S^*(1)\). Conversely, the affine obstruction attached to the 27 lines need not disappear just because the geometric translation on \(w\) vanishes. For an elliptic order-three line action \(g\) with only \(H=-K_X\) fixed over the rationals, \(1+g+g^2\) sends a line class \(L\) to \(H\). Modulo three this operator is \((g-1)^2\). No degree-one vector \(\ell\) can therefore satisfy \((g-1)\ell\in\langle H\rangle\bmod3\). Such an element moves every possible affine lift modulo the radical of \(E_6/3\).

The actual action on the fixed part, the possible induced local conditions, and control of the two independent induced Selmer groups are remaining issues. The parity flip in §4 and the conditional argument above do not resolve them.

## 6. The fixed lattice factor

Use the marked surface with an independent binary cubic from [vertex-slice.md](vertex-slice.md), §§8–10. Write \(R=E_6=H^\perp\), \(\Lambda=R^\vee=\operatorname{Pic}\bar X/\mathbf ZH\), \(\mathcal R=R/3\Lambda\). Let \(E\) be the companion Jacobian, whose isogeny \(\lambda=\sigma-\sigma^2:E\to E^\chi\) has kernel the line \(\epsilon\) of flex differences. Define
\[
 A'=E\otimes R,\quad A=E\otimes\Lambda,\quad
 A'\xrightarrow{a}B\xrightarrow{b}A .
\]
The tensor notation is the twist of a product by the integral lattice action, with homomorphisms read covariantly. The lattice inclusion has kernel \(E[3]\) by the tensor exact sequence. Divide first by \(E[\lambda]\) in it to get \(B\), so \(a,b\) have kernels \(\epsilon,\epsilon\chi\). The polarization \(A'\to A\) from the positive root form descends to a principal polarization on \(B\), since this is a maximal isotropic subgroup. Equivalently for \(\mathcal O=\mathbf Z[\zeta_3]\) the intermediate Hermitian lattice \(M=R_{\mathcal O}+\lambda\Lambda_{\mathcal O}\) is self-dual, because \(x\in\Lambda_{\mathcal O}\) satisfies \(\lambda x\in R_{\mathcal O}\) exactly when \(x\in M\). Thus \(a,b\) are dual.

The isogeny \(\alpha=\lambda:A\to B^\chi\) has kernel \(S=\epsilon\mathcal R\) and \(b^\chi\alpha=\lambda_A\). Its dual up to sign is \(\lambda:B^\chi\to A'\). Each line of \(X\) gives a map from \(C_v\) to the companion genus-one curve by intersecting the moving hyperplane and using the isotrivialization. The pullbacks give \(i:A\to P\). Indeed restriction to the generic hyperplane is additive on divisor classes, the hyperplane class gives a constant class on the isotrivialized cubic, and pointwise addition of maps to an elliptic curve adds the maps on Jacobians. The image lies in the Prym because the deck action is a nontrivial cubic automorphism on the target Jacobian. Inverting the chosen deck generator changes signs. On \(A[\lambda]\), root differences map onto \(S\subset T\) by §10 of vertex-slice.md. The remaining degree-one generator maps to a lift of \(w\). Thus \(i\) is injective on \(A[\lambda]\), hence on the 3-primary torsion. The resulting map \(i':B^\chi\to Q\) satisfies \(ji=i'\alpha\) and \(di'=i^\chi b^\chi\). The image of \(\ker b^\chi\) spans \(w\).

Let \(L_S\) be the preimage of \(L_j\) in \(H^1(k_q,S)\), and use primes for \(\chi\)-twists. Let \(L_w\) be the preimage of \(L_d\) in \(H^1(k_q,\epsilon)\), and \(L'_w\) its analogue for \(e\). At each place,
\[
 L_S\supset L_\alpha,\quad L'_S\supset L_{\alpha^\chi},
 \quad L_w\supset L_{b^\chi},\quad L'_w\supset L_b.
\]
These inclusions follow by functoriality. They need not be equalities. For example surjectivity of \(i^\vee:Q(k_q)\to A^\vee(k_q)\) would give equality in the first by local Tate duality.

Compare the two horizontal maps in the commutative square
\[
\begin{array}{ccc}
 B^\chi &\xrightarrow{\lambda}& A'\\
 \downarrow b^\chi &&\downarrow a\\
 A^\chi &\xrightarrow{\lambda}& B .
\end{array}
\]
The horizontal kernels map isomorphically to each other, as do the vertical kernels, by the three lattices. Thus \(L_{\alpha^\vee}\subset L_{\alpha^\chi}\) and \(L_{b^\chi}\subset L_a\). The quotients have equal dimension by the snake lemma. In particular local duality yields
\[
 \dim L_\alpha+\dim L_{\alpha^\chi}-\dim H^1(k_q,S)
 =\dim L_a-\dim L_{b^\chi}=:\delta_q\ge0.
\]
For the two lower bounds on the \(w\)-conditions, the analogous sum minus \(\dim H^1(k_q,\epsilon)\) equals \(-\delta_q\). This includes archimedean places, where all terms vanish.

### Tame change of induced conditions

Under the good-place hypotheses of §3 put \(s=\dim S^F,\ s'=\dim(S^\chi)^F\), and
\[
 l=\dim\operatorname{im}(S_F\to T_F),\qquad
 h=\dim\left(\operatorname{im}(S_F\to T_F)\cap
                 \operatorname{im}(U^F\to T_F)\right).
\]
Then the old induced \(S\)-condition has dimension \(s\), the new one has dimension \(s-l+h+s'\). The unramified part is the preimage on coinvariants, of dimension \(s-l+h\). Every vector of \((S^\chi)^F\) is realized as a ramified residue. Choose a lift in \(A[3]\) of this vector under \(\lambda\) by taking an \(E[3]\) lift tensored with a representative \(r\in R\). Frobenius carries \(r\) into \(\chi(F)\epsilon(F)r\bmod 3\Lambda\). Thus the Frobenius difference of the lift is in \(S\), and tame inertia difference is a nonzero scalar times the desired vector. Its Kummer cocycle is induced by a point in \(B^\chi(k_q)\), hence belongs to \(L_S\). This exhausts possible residues by local cohomology.

The two induced Selmer Euler ratios therefore gain \((s-l)+(s'-l')+h+h'\ge0\) in total. In particular an elliptic line action with \(a_F(w)\ne0\) coming from \(S_F\) costs at least one. This explains why repeating the one-sided procedure in [de-switch.md](de-switch.md) can obstruct trying to make both induced polarization groups vanish.

When the line action is identity or a reflection, choose a block diagonal lift on \(T=S\oplus T_0\oplus S^*(1)\) and use only the variable \(T_0\) for the connecting images. Then \(l=s,\ h=0\) and similarly after twisting. At an inert prime with \(\epsilon=+1\) and identity on lines the two Euler ratios change by \(-5,+5\). At an inert prime with \(\epsilon=-1\) and reflection on lines they change by \(+3,-3\). Coupling the two drives the first down by two with unchanged total, and interchanging the line actions reverses this change. This controls Euler ratios, not actual Selmer dimensions.

## 7. An alternative filtration for the branch groups

This reduction addresses a way to avoid switches on the elliptic order-three element of the line group. Denote the branch permutation space by \(F=\mathbf F_3^\Omega\), \(N\subset F\) the two-dimensional subspace of block constants whose three values sum to zero, and \(\Delta\) the constant line on all letters. Then \(N\) is totally isotropic. Put
\[
 U=\Delta^\perp/\Delta,\quad w=N/\Delta\simeq\epsilon,\quad
 D_1=w^\perp\subset U,\qquad M_1=D_1/w=N^\perp/N .
\]
The two outer grade-one terms in \(U\) are both the character \(\epsilon\). Write \(c_g\in H^1(k,\epsilon)\) for the cocycle of one root of the binary cubic in the affine line of its three roots, with the scalar normalization below.

At a place, use the preimage \(L_w\subset H^1(\epsilon)\) for the lower line, and the image in \(H^1(\epsilon)\) for the upper line. The latter is exactly the annihilator of the twisted lower condition \(L'_w\). For the middle define
\[
 L_M=\operatorname{im}\left\{x\in H^1(D_1):x_U\in L_d\right\}\subset H^1(M_1).
\]
Define \(L'_M\) with \(e\) and twisted modules. These middle conditions are exact orthogonal complements. Indeed a class orthogonal to \(L_M\) maps in \(H^1((U/w)^\chi)\) to the image of \(L_e\) by linear algebra and local Tate duality. A matching pair in \(L_e\oplus H^1(M_1^\chi)\) lifts to \(H^1(D_1^\chi)\) by exactness for
\[
 0\to D_1^\chi\to U^\chi\oplus M_1^\chi\to (U/w)^\chi\to0 .
\]
This proves membership in \(L'_M\); the reverse inclusion follows from the pairings themselves.

The upper projection of the branch-point cocycle \(\eta\) is \(c_g\), by evaluating the difference of two letters on the block vector \(w\). The lower inclusion sends \(c_g\) to zero, since the difference of two block sums is a coboundary of one block sum in \(U\) and represents the same nonzero affine class up to scalar. If both lower and both upper global Selmer groups are reduced to \(\langle c_g\rangle,0\) respectively, and both middle groups are zero, then \(\operatorname{Sel}_d=\langle\eta\rangle,\ \operatorname{Sel}_e=0\). In fact subtracting a multiple of \(\eta\) first kills the upper projection. Lift to \(H^1(k,D_1)\); the middle class satisfies exactly the conditions just defined. Its vanishing leaves a global lower-line class, killed in \(H^1(k,U)\). The twisted argument omits the subtraction.

For the block group \(G=S_n^3\rtimes S_3\) one has \(H^1(G,M_1)=0\). Indeed \(H^1(G,F)=0\) by Shapiro, and \((N^*)^G=0\), so \(H^1(G,N^\perp)=0\). Also \(H^2(G,N)=0\) by \(0\to N\to\mathbf F_3^3\to\mathbf F_3\to0\), Shapiro for the block stabilizer, and vanishing of the first two cohomology groups of the symmetric factors with trivial \(\mathbf F_3\) coefficients. The latter follows from abelianization and the Schur multiplier. The independent \(\chi\)-twist gives zero as well. Every nonzero submodule of \(M_1\) contains the line \(\ell\) of a single block sum. For nonconstant coordinates within a block, a transposition difference and conjugation give all within-block differences. The remaining block constants modulo \(N\) span precisely \(\ell\).

Under the external perfectness and translation hypotheses in de-switch.md, the inflation computations persist. The commutator argument for imposing exponent-three ray classes does not apply directly to the trivial line \(\ell\). To prescribe a nonzero character there, allow a compensating prime split on \(\chi\), with \(\epsilon=-1\) and full connecting rank on both sides. It changes neither branch nor companion local conditions. Its ray class modulo cubes can be chosen freely since the external group has no abelian quotient of order three. The product of the two ray classes can thus be made a cube. This may affect the polarization conditions, so it belongs before any final polarization step.

### Middle switches under those image hypotheses

Use good primes with branch Frobenius of order prime to three, a fixed letter, and enough cycles in each requisite eigenspace. Let \(K_+\) and \(K_-\) be the kernels of the connecting maps \(a_+,a_-\) of de-switch.md at an inert prime. If \(K_-=0\), the new \(d\)-condition is unramified orthogonal to \(K_+\), and \(e\) retains its full unramified part and gains the corresponding ramified residues. Interchange signs for the reverse. Use identity on the lines, a split lift on \(T\), and images purely in the variable summand. Thus \(w\) belongs to the kernel on the sign of \(\epsilon\). Choose a hyperbolic plane there \(H=\langle w,r\rangle\) with \(r\cdot w=1\). Its orthogonal complement computes the middle space. Taking the kernel equal to \(H\) changes the lower and upper line conditions by one and leaves the middle conditions alone. Enlarging \(H\) by \(m\) from the middle eigenspace changes one middle condition by one direction, and the dual in reverse.

The following schedule is available at the level of the middle groups, assuming independent marked-point and Frobenius prescriptions as in de-switch.md.

* At \(\chi=-1,\epsilon=+1\) take \(K_+=H+\langle m\rangle,\ K_-=0\) with \(m\cdot\ell\ne0\). Prescribe nonzero evaluation on \(m\) of a chosen old middle class, using the available direction \(\ell\). The untwisted middle group drops one and its dual stays unchanged. Compensate the outer lines' Euler changes by an opposite-sign inert prime with \(K_-=H,\ K_+=0\). Repeat until the untwisted group vanishes.

* If the twisted middle group remains, first increase the untwisted group by one. Use \(\chi=-1,\epsilon=-1\) with sufficiently many transpositions, \(K_-=H+\langle m\rangle,\ K_+=0\). Impose zero evaluations on all old twisted classes. Choose an involution on the branch and evaluation data by taking an order-two lift and using vanishing of \(H^1\) of a group of order two. This need not be an involution on \(W\), where the chosen connecting translations produce unipotent terms. The absence of maps from the geometric translation group to sums of middle modules makes these prescriptions independent. Compensate by an opposite-sign inert prime using only \(H\).
* Now use \(\chi=+1,\epsilon=-1\). There is no local outer cohomology. Choose a single common kernel direction \(m\) with \(m\cdot\ell\ne0\). Both old middle Selmer classes may simultaneously be prescribed nonzero on \(m\). Indeed the joint restriction image has each coordinate projecting onto \(\ell\) or more, and a vector space is not a union of two proper affine hyperplanes over \(\mathbf F_3\). Each old group loses one direction, and a replacement ramified direction is impossible by reciprocity against the old class for the other group. Thus both drop by one. Repeat the last two steps.

This plan does not force the four outer global Selmer groups to their target dimensions at the old places. The possible local excesses of §6 are serious. Equality of each induced outer condition and the orthogonal of its opposite, plus control of the corresponding Euler ratios, would simplify that problem. In particular, the proposed schedule is not a proof that all the Selmer groups required for the cubic-surface problem can be made small at once.
