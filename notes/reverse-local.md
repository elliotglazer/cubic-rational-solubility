# Local compatibility of the transposed-pair conic

Proof draft, 22 December 2026, using reverse-conic.md, cyclic-induced-bottom.md and the two prime lemmas cube-multiplier.md and relative-prime.md. This argument attempts to obtain **all three top Selmer conditions and everywhere local lower compatibility** simultaneously. No conclusion on the final global Selmer or Cassels–Tate tests follows yet.

## 1. Input and claim

Take the transposed frame of reverse-conic.md, with \(w\ne0\), and a Brauer-orthogonal adelic point of the smooth cubic surface \(X/k\). Write \(K=k(\zeta)\), \(\chi\ne1\). The local construction below allows a preliminary extension of degree 8, disjoint from any given finite extension including the frame field. We continue to use the original letters for the fields after that extension. With a representative \(A\in K^\times\) of the class \(u+w\), choose \(x,y\in k\) as in reverse-conic.md. We seek the following:
 
* the companion class \(c\) in its primary Selmer group, \(\gamma\) likewise on the omitted-0 elliptic factor and \(z=-w e_1-\gamma e_2\) on \(B\) in the conventions of cyclic-induced-bottom.md;
* the given **global** points on the exchanged pair, and local lifts at every place on the remaining factors such that the discrepancy in (4) of cyclic-induced-bottom.md is locally adjustable. On the paired axes even the chosen global points can be used, without changing their local representatives by an arbitrary opposite Kummer class.

We include prescribed old places in the finite set of places below. We take old places split in \(\chi\) after extension, except for the optional modification of §7. The degree 8 accounts for the two independent signs and the square root used for the conic. The proof uses weak approximation of fields, not uniform estimates over a variable number field: fix the field once, then impose all prime-value conditions there.

## 2. Sections and actual values in the paired factors

Let \(V\) be the incidence space of a general section line and a point \(P\in X\) projecting to it. This is rational over \(X\) with one parameter. At its generic point write \(g\) for the binary cubic cutting out the three section points of the branch and put \(F=k(V)(\sqrt{\operatorname{disc}(g)/(-3)})\). Thus over \(F\) the section sign is \(\chi\), and over \(FK\) the binary roots have a chosen cyclic orientation. In \(FK\) write \(H\) for the **actual** ratio \(l_0/l_1\) of the omitted-1 marked point on the model of reverse-conic.md §2. Let \(H'\) be its conjugate under \(FK/F\).

Here is an explicit check of these conventions. Choose binary linear forms with the three roots as kernels, normalize their sum to zero, and label so that the Galois permutations are \(i\mapsto\chi(g)i+c_g\). The three forms can be chosen equivariantly, since the residual common scalar can be removed by Hilbert 90. Over \(FK\) identify the companion with the reference model \(\prod l_i=T Z^3\), with origin at the flex of index 2. A cyclic permutation of the three forms acts as a translation, so this gives an identification of Jacobians without further cubic extension. The class of the companion is the displacement of this origin, the binary character \(c\) in the generator \(P_0-P_2\). The tangent ratio has the orientation giving that generator: on \(\prod l_i=\tau Z^3\), the Kummer class of \(P_0-P_2\) is \(\tau\). Indeed the cubic twist acts on the split model by \(\rho^{-c_\tau}\), and \(\rho^{-1}\equiv1+\lambda\pmod{\lambda^2}\) with \(\lambda=\rho-\rho^2\). The untwisted model has full three-torsion over \(K\), as is seen from the flexes or the triviality of the torsion boundary at \(\tau=1\).

The Jacobian action with section sign \(\chi\) uses a reflection as well. On the reference Jacobian this is negation, as one can choose the reflection swapping 0 and 1 and fixing the origin. Thus the action in cyclicbridge:Daction gives the point of the omitted-2 factor as the **negative** of the conjugate, when both factors are identified with the displayed models. The twist shifts are \(u+w,u-w\) respectively. In additive cube notation we have
\[
 \begin{split}
 [H]&=\gamma+c,\qquad [H']=-\gamma+c,\\
 [H(1+H)]&=T+u+w,\qquad [H'(1+H')]=T+u-w .
 \end{split}                                                       \tag{1}
\]
In particular the reflection of binary orientation in \(F/k(V)\) replaces \(H,H'\) by \(H^{-1},(H')^{-1}\), and changes \(c,\gamma\) to their negatives. These claims concern Kummer classes on the right and actual ratios on the left. Changing the representatives of the twist labels by cubes does not change the ratios.

The ratios are nonzero, finite and different from \(-1\) on a nonempty open. In fact, over \(K(V)\) the binary sign is nontrivial by the ordinary tangency locus. Neither of the marked paired factors can have a rational nonzero fixed point of \(\rho\), since that kernel transforms by the binary sign. If one marked point is zero generically so is the other by conjugation, forcing the generic cyclic binary class \(c\) to be zero by the filtration formula. But the incidence of an ordered pair of distinct branch points and their line is irreducible, and adjoining the point \(P\) on the geometrically integral generic companion does not change this. Thus the binary monodromy is \(S_3\) even over the constant field closure and the cyclic binary class is nonzero over the oriented function field. In particular \(F,K\) are independent over \(k(V)\).

## 3. Inversion

Set
\[
               m^2=(1+H)(1+H'),\qquad d_*=m^2-1 .
\]
Here \(m^2,d_*\in F\). If \(d_*=0\), then \(H'=-H/(1+H)\), which makes the two classes in the second line of (1) equal, impossible since \(w\ne0\) remains nonzero in these function fields. Work away from all degeneracies.

After adjoining either square root take \(x=m+1,\ y=m-1\). The required value of \(\bar A/A\) is
\[
                   B_*=\frac{H'(1+H)}{m H}.
\]
Indeed \(B_*\bar B_*=1\) and \(H=(m^2-1)/(1+m B_*)\), with the conjugate equality for \(H'\); substitution gives exactly the ratios in reverse-conic.md. In cube classes
\[
 [m]=T+u-c,\qquad [B_*]=w .
\]
This follows from (1) and \(2=-1\) on the cube groups. Writing \(A_0\) here for any fixed representative of \(u+w\), we therefore have \(B_* /(\bar A_0/A_0)\) a cube of norm one. In the split quadratic algebra its cube root may be chosen of norm one. The same holds in the nonsplit case since the ground field then contains no nontrivial cube root of unity. Hilbert 90 now gives \(A\) of class \([A_0]\) with \(\bar A/A=B_*\). The formula for \(T\) in reverse-conic.md reproduces its prescribed class by (1). An important identity for the exceptional prime is
\[
  F_1=ax+bjy=A(m+B_*)
        =A\,\frac{(1+H)(m^2-1)}{mH},\qquad
  [F_1]=u-w+\gamma-c+[d_*] .                                      \tag{2}
\]

For local lower compatibility the *point* matters, not merely \(H\). Two points off the flexes with a given ratio differ by \(\rho^j\). To identify the fixed paired factor for \(A_0\) with that for \(A=A_0r^3\), one uses \(r\) on the third coordinate. The choices \(r,\zeta r,\zeta^2r\) at each of the two components over a split place leave the ratio \(\bar A/A\) unchanged but realize all three points independently under this identification. Prescribe the required **root** \(r\), not just its cube, in the subsequent weak approximation. The identification for the common companion twist \(T\) uses the same scalar on all three axes; any choice may be made before fixing the \(r\)'s. The remaining unpaired axis representative at the old places is taken from the original section via that identification. Local equality of the required Kummer data survives sufficiently close approximation, since the twists are then identified by continuous local cube roots near 1, and point classes modulo 3 are locally constant.

## 4. A single unramified symbol

Regard \((w,b)\) as the cup of the ordinary cubic character \(w\) and the cube class \(b\). We claim
\[
                        (w,d_*)\in\operatorname{Br}_{\rm nr}(F/k).
\]
Take any divisorial valuation trivial on the constants. Adjoin \(\zeta\) if necessary; the valuation and residue extensions have degrees prime to 3, so unramifiedness can be tested there. If \(w\) becomes trivial over the residue field there is nothing to check, since the constant character is unramified. Otherwise we must show \(v(d_*)\equiv0\bmod3\). We work in the completion with its ordinary cube groups. All constant coefficients are units.

Suppose first \(v(T)\not\equiv0\bmod3\). At such a ramified cubic twist the Kummer image is generated by the torsion label. In fact over the totally ramified cubic trivializing field the normalized equation has good reduction. The reduction of a rational point on the twist is fixed by the inertia rotation, hence is the reduction of a \(\lambda\)-torsion point. The difference lies in the formal group, uniquely divisible by \(\lambda\) there, and the unique division descends. The residue characteristic is zero. Since the companion, the two paired labels and the unpaired label all come from the actual section, there are \(\alpha,\beta\in\mathbf F_3\) such that
\[
 c=\alpha T,\qquad\gamma=\beta(T+U+u),\qquad
 \gamma\pm c=(\beta\pm\alpha)(T+u\pm w).
\]
The coefficients in the last two equations are forced by valuation. Subtraction and addition give
\[
                    \beta U=\alpha w,\qquad \beta w=-\alpha u .
\]
Thus either both vanish or both are nonzero, because \(w\ne0\).

For a ratio \(H\), let types \(Z,M,I\) mean \(H\) reduces to \(0,-1,\infty\) respectively. They correspond exactly to \(v(H)\) modulo 3 equal to \(t,0,-t\), respectively, with \(t=v(T)\bmod3\). Indeed \(v(H)+v(1+H)\equiv t\), so one of these three reductions is forced. The same rule holds for \(H'\). When \(\alpha=\beta=0\), both types are \(M\). Otherwise exactly one is \(M\) since the classes of \(H,H'\) have valuation \((\alpha\pm\beta)t\). With \(M,M\) or \(M,Z\) one gets \(v(d_*)=0\). With \(M,I\) the valuation of \(m^2\) is a multiple of three, so only reduction \(m^2=1\) could cause a problem.
That reduction is impossible. If \(H\) has type \(I\), then
\[
 \frac{H(1+H)}{H'(1+H')}\frac1{H^3}
               =\frac{(1+1/H)^2}{H'm^2}
\]
reduces to \(-1\), forcing \(2w=0\) in the completion by (1). The reversed case gives the same contradiction.

If \(v(T)\equiv0\bmod3\), all four valuations of \(H,1+H,H',1+H'\) are multiples of 3, again by (1). Only \(m^2\equiv1\) in the residue field needs checking. The \(M,I\) case is already excluded. If both ratios and their translates by 1 are units, their reductions satisfy \(H'=-H/(1+H)\), again forcing the quotient of the two classes in (1) to be a cube. If one ratio has positive valuation, so does the other and \(d_*=H+H'+HH'\) has valuation the smaller of the two unless \(H/H'\equiv-1\) in the residue field. That exception forces \(2w=0\) too. This proves unramifiedness.

Corestriction to \(k(V)\) preserves unramifiedness by the residue formula for corestriction. Thus
\[
               \mathcal A=\operatorname{cor}_{F/k(V)}(w,d_*)
\]
comes from \(\operatorname{Br}X\), by purity and invariance under adjoining the rational incidence parameter. Here one can use the projective bundle of lines through the projected point of \(X\); the projection center is disjoint from \(X\).

## 5. Initial rays

Take a finite set \(S\) of places containing the archimedean places, all small rational primes required in the two prime lemmas, primes of bad reduction, ramification, denominators, all supports of the constant classes and the representative \(A_0\), and a set outside which the proper model of \(X\) and \(\mathcal A\) give zero evaluations. We may use all places over each of the indicated rational primes.

At each place of \(S\) choose a point of \(V\) in the open of the construction above the given local point of \(X\), moving the latter slightly if necessary without changing the value of \(\mathcal A\). Use the following degree-eight local étale algebra:
1. take both binary orientations, meaning the specialized algebra of \(F\);
2. tensor with \(K\);
3. adjoin \(m\) by its quadratic equation, taking both factors when split.

By weak approximation of polynomials realize these local algebras as the completions of a fixed field \(k'/k\) of degree 8. To arrange disjointness from a specified Galois extension, impose in addition an irreducible degree-eight reduction at one unramified place splitting completely in that extension. This proves irreducibility even over that extension by reduction at a place above it. In particular \(K'=Kk'\) is quadratic over \(k'\). All the old places of \(k'\) split in \(K'\). Choose the components of the paired data of §3 with the corresponding embedding of \(K\). We now verify the ray conditions, writing the norm-one quadratic variable over \(K'/k'\) with the same labels as before.

For any local test \(b\) over the old places of \(k'\), put \(W(b)=\sum_{v'\mid S}\operatorname{inv}_{v'}(w,b)\). The choices \(x=m+1,\ y=m-1\) give
\[
 W(x)=W(y)=2\sum_{v\in S}\operatorname{inv}_v\mathcal A(P_v)=0,\qquad
 W(x-y)=W(2)=0.
\]
Indeed the norm over the last quadratic algebra of either expression \(m\pm1\) is \(1-m^2=-d_*\), and \(-1\) is a cube. Tensoring with \(K\) contributes the factor 2. The first equality uses the original Brauer condition, the last one ordinary reciprocity. In particular also \(W(d_*)=0\).

For the prime of \(F_1\) in \(K'\) we require the three sums of local symbols
\[
       \sum_{\tilde v\mid S}\operatorname{inv}_{\tilde v}(b,F_1)_\zeta=0,
                         \qquad b=u,\ U,\ A_2/A_1.                   \tag{3}
\]
Here \((\, ,\,)_\zeta\) uses the fixed primitive cube root in \(K'\). Use (2). The constant terms have zero sum by reciprocity, including outside \(S\) where both entries are unramified. For \(b=u,U\), the terms with \(d_*\) cancel in conjugate pairs of places above the same \(v'\), since conjugation reverses \(\zeta\) and fixes both arguments. For \(b=A_2/A_1\) the \(d_*\) term is, up to sign, twice \(W(d_*)\). The remaining variable terms \(\gamma-c\) cancel between the two binary orientations: for each fixed embedding of \(K\) they change sign, and the degree of the last quadratic algebra is constant, also when the two algebras obtained in opposite orientations are not identical. Equivalently take the trace from that last algebra first and then use the orientation involution. This proves (3).

## 6. Prime choices and the remaining local places

Fix the auxiliary scalar \(r\in (K')^\times\) approximating the choices of §3 so \(A=A_0r^3\). We can take \(r\) supported away from \(S\) on one prime of \(K'\) of relative degree one over \(k'\), with valuation 1 there, by the ray class theorem for prime ideals (the desired ray follows by weak approximation). Choose it off the relative discriminant. Thus \(A,\bar A\) have no common zero away from \(S\), and \(a,b\) defined by \(A=a+bj\) are integral without common zero there. Ensure \(ab\ne0\), for instance by the asymmetric valuation at the new prime. Enlarge the list of local prescriptions to include all rational primes required for the newly fixed coefficients and maps in cube-multiplier.md and relative-prime.md. At each new place require \(x,y,x-y,x+y,F_1,\bar F_1\) to be units, choosing their initial residues via \(x,y\). This excludes only a bounded number of directions in a projective line since at least one of \(a,b\) is a unit. The small residue characteristics were included in \(S\) before. These extra unit conditions contribute zero to the preceding sums, even at the prime of \(r\).

Use cube-multiplier.md with \(F_1\) the quadratic-field variable. Here is the exact use of the rays. For any desired element local at a finite set of places, write its old valuation ideal \(\mathfrak d\) and approximate the data by \(b_0\) in the ground field. A prime \(\mathfrak p\) in the ray of \((b_0)\mathfrak d^{-1}\) then permits a generator of \(\mathfrak p\mathfrak d\) matching the prescribed accuracies. By reciprocity its Artin value on an abelian character unramified outside the given places is the negative sum of the old local symbols, in additive notation. Take all moduli sufficiently divisible by the conductors in use.

Thus a prime generator \(v_1\) for \(F_1\) matching the local data in \(K'\) automatically splits the three extensions in (3). Use an archimedean box of positive scaled volume matching the prescribed rays, with finitely many directions excluded for \(F_1\) and the four linear outputs. In fact \(k'\) is totally imaginary in the construction as stated. By Mitsui’s theorem there are \(\gg X^{[K':\mathbf Q]}/\log X\) such \(v_1\) of size \(O(X)\) with prime norm comparable in size to \(X^{[K':\mathbf Q]}\), and those supported over primes of higher relative degree can be discarded. Multiplication by the small cube in cube-multiplier.md changes no local cube classes. In using archimedean boxes take the multiplier in a suitable open small scaled box around 1. Positive scalar dilatation has no effect on the projective parameter. At finite places use the given approximation. Then the linear output prime ideals for \(x,y,x-y\) all split the extension of \(w\) by §5. For each also split in \(K'/k'\), impose the splitting requirements \(u=U=0\) by relative-prime.md. At the inert ones these classes are automatically zero. No additional requirement is made for \(x+y\). The four output prime ideals are distinct and avoid the prime under the exceptional prime by cube-multiplier.md.

This gives the local upper conditions of reverse-conic.md §3–4. We make the lower compatibility explicit, with the notation \(b,p\) for the bottom **cocycle** coordinates of cyclic-induced-bottom.md, unrelated to the constants in \(A\). A quadratic restriction and subsequent corestriction can be used to check membership in the sum of the two adjustable Kummer subgroups, or to check vanishing of a character, since the groups in question are of exponent 3. For the following computations we can therefore work at split places.

* At the old places use the original geometric points, with local paired representatives matched modulo 3 as in §3. The discrepancy of (4) is adjustable by its construction, including the universal multiple of \(c\).
* At any good place with unramified \(c,T\) and unramified character data, all lifts can be taken over unramified extensions, by good reduction and étaleness. The possible discrepancy is unramified and lies in the \(\pi\)-boundary of \(B(k'_{v'})\), by the unramified local condition for the good isogeny \(\pi\).
* At \(x,y,x-y\) one has \(w=u=0,\ \gamma=0\). Use the zero lift on \(B\) and zero representative on the omitted-0 factor. The paired actual points reduce, after the totally ramified cubic change giving good reduction, to opposite torsion points of the same elliptic twist. Indeed the first two rows of reverse-conic.md §3 put the appropriate two points at \(P_0\) or \(P_1\), with a sign reversal on the second axis. Subtraction leaves a point in the formal group over the good extension, uniquely divisible by 3 there with division descending. Hence the two coordinates may be replaced modulo 3 by opposite torsion points. Take opposite \(\lambda\)-divisions to give \(b=0\) and \(p=0\).
* At \(x+y\) the paired points both reduce to the origin and are divisible by 3 by the same argument. Here \(c=\gamma=0\), so take zero on the unpaired axis. The \(B\)-data are good unramified, and the possible unramified discrepancy is adjustable through \(\pi\).
* At the exceptional prime, \(u=w=U=0,\ c=T,\ \gamma=-T\), evaluated at the chosen component. All three twists now agree locally. The marked points on the pair are congruent modulo 3 to the origin and the appropriate torsion point, and one takes its negative on the unpaired axis. Again \(b=0\). On the branch choose \(Z=[(i^2 R)_i]\) in \(C^\vee\), where \(R=Q_{10}-Q_{00}\) as in cyclic-induced-bottom.md. This is rational as a torsion vector before the permutation twist, since \(U=\chi-1=0\). After the twist its displacement is \([(i c_g R)_i]\), as the constant shift is killed in the quotient. Thus \(\pi Z\) realizes \(z=c e_2\) with \(p=0\).

All statements in the final row are invariant under passing to the other embedding, with \(c\) a \(\chi\)-label, \(\gamma\) an ordinary label and the pair exchanged. The zero discrepancy computation can be made in the chosen component alone at the split prime.

## 7. Exceptional local modifications

A useful variant leaves specified places with \(\chi\ne1\) for Euler parity. Suppose one wishes to insert two admissible local choices at the same place, each over an extension of odd degree, and each satisfying the conic with local lower compatibility. Let those degrees be \(a_1,a_2\). Add three copies of the first and \(3r\) copies of the second to the eightfold data, where \(r\) is positive and \(a_1+r a_2=0\bmod8\). Thus \(r\) is odd, the local Euler contributions have the parity of one copy of each, and the local increment to each ray sum in §5 is zero. The total degree has increased by a multiple of 24. At the other old places pad by triples of the eightfold algebra. Use the disjointness argument with this new degree. Any desired auxiliary archimedean signs in the new places are covered by the ray and box restrictions above. This does not assert the existence of the two exceptional choices at every place.

The remaining global requirements, notably making the indicated Selmer labels actual Kummer labels and adjusting the lower character globally, are open in this argument.
