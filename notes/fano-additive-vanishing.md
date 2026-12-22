# The local simultaneous lift with vanishing first scalar

This uses fano-rational-genus-two.md and the first neighbor of fano-additive-slopes.md. Here \(s=0\) means the free coefficient of \(Q\), not a root of the quartic branch divisor. Write \(r_1,r_2\) for those two roots, \(h=r_1-r_2\). All statements in this note use \(\delta=\chi\) and \(a\in\mathbf Q\).

## 1. Reductions

Use \(N=T_0/\lambda T_0=z^\perp\times_{z^\perp/z}Q^\perp\) as in negative:common. The middle of the true mark is
\[
           \theta y+d b^*+d b,\qquad y=e-e_2,\quad Q=e_1+e_2+e.
\]
On the original module \(h_{\rm top},z,b,b^*\) have negative sign, and \(y\) additive. The first module on \(J'=E_1 E_2 C\) is trivial on the positive subgroup, with \(e_1,e_2,e\) additive, \(b,b^*\) negative. The positive digit on \(C\) is
\[
        D_C=\tau I+
          \begin{pmatrix}
           0&L&-\theta\\
           0&0&0\\
           0&-\theta&d
          \end{pmatrix}
\]
in the order \(b,b^*,e\). Use \(D_0=2a(a^2+27),\ h_0=(a^2-9)/(a^2+27)\), so \(d=\epsilon\kappa(D_0)\) and \(L=-\epsilon\kappa(h_0)\) as on the geometric positive family of negativeconstant. The radical of \(\theta\) is \((a+3\lambda)/(a-3\lambda)\) up to inversion. The additive/odd conditions on \(E_1,E_2\) are respectively the annihilators of \(K(T),K(T/D_0)\) and those spaces themselves.

We claim there are local scalars \(T\) making
\[
           (\eta,X)\in\mathrm{Sel}_{\lambda,\mathrm{loc}}(N),\qquad
           X=\theta(e-e_2)+d b^*+d b.
\]
Here the notation means the first Kummer condition on the common abelian variety. Five rules will be used.

1. The \(db\) summand can be omitted in testing \(X\) on \(J'\) when \(d\in K(T)\), by the actual elliptic \(b\) axis. In particular this holds for \(T\sim D_0^{\pm1}\). If \(L=l d\), the \(C\)-class \(d b^*+\theta e\) for \(\tau=-d\) comes from the torsion Kummer \(D_C(-b^*-l b)\). This is compatible with signs. If \(\tau=d,\theta=0\), use \(D_C(b^*-l b)\). More generally it suffices that \(L\in K(T)\), using the same torsion with \(l=0\) and correcting on the elliptic.
2. Write \(K_Q\) for the additive scalar classes \(c\) with \(cQ\) Kummer on \(J'\). If \(K_Q=0\), Kummer membership of \(X\) is sufficient. If \(\dim K_Q\le1\), then any simultaneous lift \((\eta,X+s_v Q)\) may be adjusted to \((\eta,X)\) as soon as \(X\) is Kummer on \(J'\). This is negativeold:criterion with the signs interchanged on the \(Q,z\) lines. Indeed the only lifting ambiguity in the bottom is paired against \(K_Q\) by local Tate duality. On the subspace of shifts \(s_v Q\) the obstruction is alternating by orthogonality of the two-layer Kummers. In this argument lifts of \(e_1,e_2,Q\) can have no \(z\)-component by sign. Any possible change in the bottom from chosen lifts of the odd \(b,b^*\) is irrelevant when \(K_Q=0\). When adjusting by \(s_vQ\) the odd coordinates have not changed.
3. A geometric direction at a local point of the surface supplies such a simultaneous lift with initially unknown \(s_v\). This follows by lifting its Albanese cobounding point through the common lattice and projecting. One always has \(s_v\in K(T)^\perp,\ s_v-\theta\in K(T/D_0)^\perp\).
4. If \(d=0\) locally, after representatives are fixed in the sign normalization the original mark is just \(\theta y\) on the original middle. The bottom is zero since the mark is even quadratic there and the middle self-displacement on this direction is zero. The actual vector \((w'-w)/\lambda\) is a local elliptic axis map into the common lattice. Indeed the two unit axes \(w/\lambda,w'/\lambda\) of \(J'\) have the same Galois scalar locally, and the difference of their generators lies in \(T_0\). One can use the lattice/Kummer argument of properprecision:lattices. Its reduction on \(J'\) is \(e_2-e_1=y-Q\), and that on the original side is \(y\), by sign. Thus if \(\theta\in K(T)^\perp\) we have a simultaneous lift with \(s_v=-\theta\). In particular \(d=\theta=0\) allows any twist and the zero class.
5. If \(u b+v b^*+w e\) is in the opposite Kummer of \(C\), then \(v\) is additive and lies in \(K(T)^\perp\), \(w\) is odd. Passing to the second neighbor by \(\lambda\) gives \(v t\) in the pure additive Kummer of \(F\). More precisely projection gives a two-layer Kummer on \(F\) with first coefficient \(v t\) and lower \(e\)-coordinate \(w\), up to signs. In fact the \(C\)-lattice projects into the \(F\)-lattice plus the span of \(\lambda^{-1}t\); \(\lambda^{-1}b^*\) projects to \(\lambda^{-2}t\), \(\lambda^{-1}e\) to \(\lambda^{-1}e\). Apply the projection to a local cobounding point on a common finite cover as in the adjustment proof of negativeold:local. In particular, if \(v=0\) then \(w\) belongs to the projection of the odd \(F\)-Kummer to \(e\). In this last inference the lower \(t\)-coordinate is **not** prescribed. To require a pure \(e\) conclusion one must also control that coordinate, as explained below.


There is a useful refinement of rule 5. Write \(R=t-\beta\) on the second neighbor with \(\beta=b/\lambda\), \(t=\lambda b^*+\beta\). For \(v=0\) the first Kummer on \(C\) lifts to the first kernel of the intersection lattice. Indeed lift a local cobounding point through the degree-three map. Its differential lies in the first kernel since its projection is in \(b^\perp\). Therefore for some odd scalar \(z\) one has
\[
                z\in K(T),\qquad zt+w e\in K_F^{\rm odd}.
\]
These are the projections of the upper \(zR+w e\), allowing sign changes. Conversely any allowed upper has a lift for some \(u\), by projecting an actual cobounding point or by a two-layer lift as in the criterion. Also
\[
        K_b^{\rm odd}\ \supset\ K(T)+\operatorname{pr}_t K_F^{\rm odd},
\]
by \(\lambda\) from the second neighbor into \(C\). In particular the right side being the entire odd space implies \(v=0\) in all opposite Kummers, by orthogonality.

For the genuine fourfold \(A=\ker w^\dagger\) use \(q=e_2+e\) in place of \(Q\), with the \(e_1\) coordinate omitted in every test. Its lattice is the inverse image of \(q^\perp\) in \(E_2\times C\), since \(E_1\) has axis \(w/\lambda\) and the lattice of \(J\) intersects the zero-first-coordinate space inside \(T_0\). Therefore the same two-layer proof gives the criterion against \(K_q\). In particular if \(K_q\subset K(T)^\perp\) the simultaneous test with \(s=0\) implies the fourfold test. Similarly \(A'=\ker (w')^\dagger\) uses \(q'=e_1+e\) and \(s=\theta\), i.e.
\[
                   X'=\theta e_1-\theta e+d b^*+d b .
\]

## 2. Away from three

If \(d\ne0\) then \(\theta=c d,\ L=l d\) locally. At a ramified odd place over \(a=0\) or \(a^2=-27\) use negative:threetame and the same unit reductions as negativeold:local over the positive field. At two with \(a\) a unit the character \(d\) vanishes, and otherwise \(\theta=0\), with \(h_0\) a unit in the case \(v_2(a)<0\), or \(v_2(a)>0\). If \(d\) is nonzero unramified the place is split, \(\theta\) is unramified by the same valuations and \(L\) can only ramify over \(a=\pm3\), where \(D_0\) reduces to a cube.

Choose \(\tau=-d\) for \(s=0\), taking \(\tau=d\) instead for \(s=\theta\). The indicated \(C\) class is Kummer by torsion and \(b\), and the nonvanishing elliptic component is a multiple of the local torsion. If \(d\) is unramified the mismatch is unramified and both fourfold tests follow by negativeold:local. At ramified \(d\) for \(s=0\), the \(C\) inertia projector reducing to the direction \(e-cb\) excludes the ramified scalar on \(e\) from the \(C\) Kummer and even from the projection of \(F\) onto \(e\), exactly as in the same proof. Here \(K_2=K(d)\) annihilator for the additive condition, so \(K_q=0\) (at an inert place the additive condition already vanishes). Thus \(A\) works. For \(s=\theta\) one instead gets \(K_2=K(1)\) unramified and \(K_Q=0\) by the first elliptic term, giving simultaneous solubility. This choice excludes ramified \(d\) from the odd \(E_2\) condition. The extra fourfold test for \(A'\) needs care, see below.

For \(d=0,\theta\ne0\) choose \(T=1\). The class \(\theta\) is unramified by the same valuations. Inertia on \(C\) is trivial or unipotent with logarithm of rank one and saturated kernel reducing to \(b^\perp\), by the proof of negativeold:local. Hence the \(e\) vector has a lift fixed by inertia, and so do \(e-e_2\) and \(e_1-e\). Their reductions on \(J\) can be arranged to have no extra \(z\)-component by subtracting multiples of \(\lambda e_i\) on the retained elliptic. Thus the required unramified cocycle is Kummer even on the corresponding fourfold, since Frobenius minus one on the divisible group arising from the rational inertia kernel is surjective by finiteness of local torsion.

**Extra fourfold obstruction for \(A'\) at ramified \(d\).** For \(\theta=0\) either \(\tau=-d\) or \(\tau=d\) works for \(A'\), using the latter if one wants the \(E_2\) exclusion. For \(\theta=c d,\ c\ne0\) at split ramified \(d\) the \(\tau=d\) choice has \(K_{q'}=\langle d\rangle\). Indeed \(d e\) is Kummer via \(D_C(e)\) and a correction on \(b\). Take a Frobenius \(f\) with \(d(f)=0\). Its first digit on \(C\) vanishes. Its second digit has the same scalar part \(\mu(f)\) as on \(E_1\) by unitarity, and the skew part kills \(b\) since that is a true elliptic axis. The skew part also kills \(e-cb\), since the second digit preserves the nontrivial inertia eigenline reducing to this vector of nonzero norm. Hence the skew part is zero. The torsion lift of \(b^*+(1-l)b+c e_1\) gives mismatch at \(f\) equal to \(c\mu(f)\). Here no upper-coordinate change of lifts matters since those upper readings vanish at \(f\). The test against \(d\) therefore requires \(\mu(f)=0\), i.e. \(p\equiv1\bmod9\). Otherwise the required \(z\)-correction is unramified modulo \(d\), locally allowed by \(E_2\) but potentially obstructed globally.


## 3. The place three

Put \(n=v_3(a)\).

For \(n\le0\), \(h_0\equiv1\bmod9,\ L=0\), \(d\) is a nonzero unit and \(\theta\) is unramified or zero. The direction with \(T\sim D_0^2\) at \((0,0,\sqrt[3]{h_0},1)\) is geometric, as in §4 of fano-rational-genus-two. Now \(K_1=K_2\) is the unit line, \(X_C\) comes from torsion and \(b\), and the remaining elliptic coordinate is unramified. Thus rules 2 and 3 give the simultaneous lift for \(s=0\) and the same rule gives \(A\), since \(K_q\subset K_2^\perp=K_1^\perp\). For \(A'\) use the geometric direction \(T\sim D_0\) instead. Then \(X'_C\) comes from torsion and \(b\), \(K_1^\perp\) is unramified and \(K_2^\perp\) the full additive space, so the same argument gives \(s=\theta\) and \(A'\).

For \(n=1\), write \(a=3u\). Then \(D_0\sim2u(u^2+3)\equiv\pm1\bmod9\) is a cube. The additive character \(\theta\) is ramified by its radical of depth \(1/2\) in the cyclotomic extension. Choose \(T\) of valuation two modulo three pairing trivially with \(\theta\). This is possible since \(\theta\) is nonzero on units. We have \(K_1=K_2=\langle T\rangle\). The two rational branch roots have valuations zero and at least three, in either order. The charts of fano-rational-genus-two §2 case 3, over \(\mathbf Q_3\) with \(v_3(T)=2\), give
\[
 K_F^{\rm odd}=\langle(T,0),(0,T)\rangle+\text{diagonal units}
\]
up to a coordinate sign. In fact one uses the small-\(w\) chart with \(z=r_2/w,\ v_3(w)=1\) over the base field, and its companion chart over the cyclotomic quadratic field in the nonzero anti-invariant unit grade. They give respective bounds three and one, forcing equality by duality. Rule 5 and its refinement now force \(v=0,\ w\in\langle T\rangle\) in every opposite class on \(C\). Thus \(\theta e\) is Kummer by orthogonality. Apply rules 4 and 2 and the equality \(K_1=K_2\) to get both fourfold choices.

For \(n=2\), take the geometric direction with \(\tau=-d\) of fano-rational-genus-two §5. Here \(K_1\) is the full odd space, so \(s_v=0\) automatically. The entire odd \(e\)-projection on \(F\) excludes \(d\), by the valuation test of §4 there. This argument gives the simultaneous class on \(N\), without claiming the extra fourfold test on \(A\). Instead for \(A'\) take \(\tau=d\). The odd condition on \(F\) is full in both coordinates by §5 there. The refinement of rule 5 implies that every odd correction on \(b\) is allowed and the additive pure \(e\) condition on \(C\) vanishes. Indeed every pure opposite \(w e\) on \(F\) lifts to \(u b+w e\) on \(C\) for some \(u\). Hence \(K_{q'}=0\). Now \(X'_C\) is Kummer by \(D_C b^*\) and the correction on \(b\). Also \(K_1=\langle d\rangle\) and \(\theta\) annihilates \(d\) by Steinberg. This proves the genuine fourfold test for \(A'\).


For \(n\ge3\) with \(3\nmid n\), we have \(\theta=0\). Choose \(\tau\in\{d,-d\}\) with valuation one modulo three. Then \(K_1\) is the full odd space. Hence \(K_{q'}=0\), and \(X'_C=X_C\) is Kummer via torsion and the free correction on \(b\). This proves the \(A'\) test and the simultaneous \(s=0\) test.

For \(n\ge3,\ 3\mid n\), both \(d\) and \(\theta\) are unramified as radicands in the sense that \(d\) is a unit class and \(\theta\) an unramified additive class. If \(d=0\), use rule 4 as follows, with the same unit digit \(i\) and the same adjustment. When \(d\ne0\), take the geometric solution of negativeold:local over \(D=\mathbf Q_3(i)\), \(T\) of unit digit \(i\), \(i^2=-1\). Indeed \(m=a/(3\lambda)\) has \(v_3(m^2)\ge3,\ n'=v_3(m^2-1)=0\), so the displayed calculation there has coefficients over \(\mathbf Q_3\) and applies verbatim. Here \(K_1\) is the whole unit plane, \(K_2\) lies in it. The elliptic upper coordinates for either target are unramified. To adjust \(s_v\) from the geometric solution or from rule 4 it remains to prove that the unramified additive \(e\) line is Kummer in \(C\). Indeed \(K_Q\) has dimension at most one by \(K_1\), and \(K_{q'}\subset K_1^\perp\subset K_2^\perp\). This then gives both the \(s=0\) simultaneous test and the genuine \(A'\) test.

In rule 5 the upper \(v\) is unramified additive. Every odd reading projected onto \(e\) on \(F\) is a unit, by valuations in the \(v=(z-r_1)/(z-r_2)\) chart in fano-rational-genus-two §4. It is enough to exhibit one lift of a nonzero unramified additive \(t\) class through two layers on \(F\) with lower \(e\) coordinate also a unit.

Use the tritangent proof of negativeold:local at the geometric cusp \(m=0\), so \(c=0\) there and one has \(e_F'=e,\ t_F'=t\) through two layers. In the valuations of that proof put \(\nu=n-3/2\) in place of the integer denoted by \(n\) there. Thus \(\nu\ge3/2\), \(v_3(H)=n\), and the same formulas give valuations \(2\nu/3,4\nu/3+1,-\nu,\ge1-\nu/3\) for \(X_0,Y_0,P_1,P_0\). Over \(D(\zeta)\) take the pair of points in the second evaluation there, \(z\equiv i\bmod3,\ x'=(1+\lambda i)x\), where \(v_3(z'-z)=3/2\). The first coordinate is a nonzero unramified class as there, the second coordinate vanishes by \(v_3(h)=n\). Their \(y\)'s differ by an element of valuation at least \(3/2\). The two values of \((y-P(x))/(-P_1x^3)\) therefore have ratio differing from one by an element of valuation at least \(2\nu/3+1/2\), directly by the coefficient bounds in that calculation. In fact the terms involving \(y/P_1\) have differences of valuation at least \(\nu+1/2\), and every nonconstant inverse power of \(x\) has gained at least \(1/2\).

Over \(D(\zeta,\sqrt[3]{C_0/h})\) this ratio thus defines at most an unramified cubic character, including equality at depth \(3/2\) by Artin--Schreier reduction. The tritangent evaluation computes the lower \(e\) reading there since the upper one is zero. Projecting the divisor to the additive first grade forces the lower \(e\) to be odd. Such an unramified odd character is zero since the extension by the cube root of this unit is trivial or totally ramified and the sign involution acts trivially on unramified characters. The kernel of restriction on odd characters is generated by \(\tau+d\), a unit, as required.


## 4. Parities and global scalar

The simultaneous profile on \(N\) with \(s=0\) works everywhere. The alternative profile with \(s=\theta\) also works everywhere, including tame places by the stated choices. In both cases the unavoidable fixed additive scalar for one of the two elliptics can affect its separate parity. The Greenberg--Wiles **difference** in each scalar has the same parity for the two elliptics after the following local choices. For any finite set of places use an odd degree field of prime-to-three degree as in fano-rational-genus-two §3, with even multiplicity for all the profiles above and one filler of common degree a power of three. The fillers kill \(d,\theta\), use uniformizer \(T\), and impose the zero class. Then the odd and additive gauged dimensions of \(F\) have odd sum by §3 of that note. The gauged elliptic dimension differences have equal parity because on all fillers the first conditions agree, and so do they at fresh sites with trivial line readings. An extra inert site with vanishing line readings flips their common parity.

For the scalar prescription alone the only test after allowing good inert sites with \(\theta=0\) is the inflated \(\theta\). Indeed on the positive kernel all other noninflated additive classes have arbitrary readings there. The test against \(\theta\) is zero place by place. For \(s=\theta\) this holds since \(\theta\) is in the additive first elliptic condition, and for \(s=0\) the second elliptic gives the test against \(\tau-d\) while \(\theta\cup d=0\) by Steinberg. The freedom in parity follows by triple repetition in the auxiliary scalar prescription. This observation treats no additional equations for higher lifts.


## 5. The other fourfold at three and a useful obstruction test

For \(n\ge4,\ 3\nmid n\), the \(A\) test admits a different simple solution. We have \(\theta=0\). Take \(\tau\in\{d,-d\}\) of valuation **two** modulo three. Then the odd \(K_t=K(1/T)\) is full, so any odd \(b\) correction is permitted. Thus \(X_C\) is Kummer by torsion. If \(n=1\bmod3\) then \(\tau=-d\), \(K_2=K(d)\) is full and \(K_q=0\). If \(n=2\bmod3\) then \(\tau=d\), \(K_e=K(TD_0)\) is full, so \(K_q=0\) by rule 5. The same reasoning does not prove this assertion for \(n=2\) since \(\theta\ne0\).

For \(n\ge3,\ 3\mid n\), \(A\) passes the geometric test of §3 as well. For a zero unit digit on \(d\) we have \(K_1=K_2\). For a nonzero unit digit \(D_{\rm u}\) we have either \(K_2\) or \(K_e\) the unit plane by the displayed table in negativeold:local, since the two parameters have digits \(i\pm D_{\rm u}\). The latter assertion only needs the lower bound by reading the pure \(e\) coordinate on unit points. In using the inner comparison when \(n=3\), the residue choices giving that bound have \(Y,Y+1\) units so the error has valuation at least three. Equivalently the proof of that comparison works for \(n=3\) too because the discrete valuations for those choices are strictly below \(3/2\). Thus \(K_q\) is contained in the unramified additive line, already in \(K_1^\perp\).

At \(n=2,\ \tau=-d\), an obstruction for the \(A\) test can be computed without any local fourfold geometry at three, as follows. Assume for this test that the global number is in the indicated geometric family. Define a global **auxiliary** twist with \(\tau=-d\) everywhere, and write \(p_C\) for the \(e\) coordinate of the lower digit of the torsion lift of \(-b^*\). At every place the additive \(-\theta\) is in the local Kummer condition on \(E_2\). Indeed its odd opposite is \(K(d)\), annihilated by \(\theta\) by the explicit local list and Steinberg. At a place with \(d=0\) this uses \(K(1)\) unramified off three. Take \(p_{2,v}\) to be the lower cochain of any local length-two Kummer lifting \(-\theta\) on \(E_2\). Then
\[
                 R_v=p_C+p_{2,v}-\eta_z
\]
is a cocycle up to a fixed global character caused by the choices of lifts, since \(D_C(-b^*)-\theta e_2\) has the same projection on the \(b^*, e,e_2\) coordinates as \(X\). More simply its differential is computed using \(D_C(-b^*)-\theta e_2\), whose extra pure \(b\) term has zero contraction against the first action digit of \(q\). The signs are those of the criterion. The sum \(\sum_v{\rm inv}_v(R_v\cup\theta)\) is zero. Indeed replace the local lifts by the global lower cochain \(\eta_z-p_C\), and pair the local and global length-two cochains against themselves. Each local Kummer self-cup is zero, the global one sums to zero by reciprocity, and the difference is twice the desired contraction up to a common sign by the alternating Weil form with the same upper coordinates. At three the test is necessary if \(\theta e\) is Kummer on \(C\), since \(L b\) and \(d b\) contributions can be lifted on the actual elliptic without changing this coordinate.

At a tame prime with \(\theta\) ramified and \(\theta=c d\), a Frobenius killing \(d\) has \(R_v(f)=-c\mu(f)\) since now one uses the elliptic torsion lift of \(-c e_2\). At an unramified \(\theta\) only ramification of \(L\) can contribute. At a toric cusp with \(d=0\), \(L\) ramified, this is the second matrix coefficient of normalized inertia from \(b^*\) to \(e\). It is nonzero. In fact a generator of the saturated logarithm image can be normalized to \(b+\lambda k e\bmod(\lambda^2,\lambda b)\). Orthogonality to the actual axis \(b\) forces the \(b^*\) coefficient to have valuation two with leading coefficient \(-3\) in the normalization with \(b\) of norm three. Thus isotropy forces \(k^2=1\) modulo \(\lambda\). Since the first coefficient from \(b^*\) to \(b\) is nonzero by \(L\), the second one to \(e\) is nonzero as well.


At three this test is indeed necessary. For \(n=2,\ T\sim1/D_0\), the projection of the entire odd \(F\) Kummer onto \(e\) is zero. Use divisors of points over extensions of degree at most two over \(\mathbf Q_3\), by Riemann--Roch with a rational base. For
\[
       v=(z-r_1)/(z-r_2),\qquad
       x^3\sim v/((1-v)(r_1-r_2v)),
\]
if \(v_3(1-v)\le0\) then \(r_1-r_2v\sim1-v\) since \(r_2\) is a cube and \(v_3(h)=2\). The norm of the resulting class of \(v\) belongs to \(K(1)=0\) by the inner elliptic comparison. For \(0<v_3(1-v)<3/2\), the only possible values would be \(1/2,1\), both impossible as the valuation on the right is then \(-1,-2\) respectively, and the ramification index divides two. At depth at least \(3/2\) the norm of \(v\) is a cube since it is rational and has depth at least two. Use regularization on the branch locus. Now \(K_1\) is full, hence \(v=0\) in the notation of rule 5, and every opposite \(w\) vanishes. This proves that \(\theta e\) is Kummer and the test applies.


## 6. Nonzero obstruction at \(n=2\) over the rational completion

The test of §5 is nonzero at the three-adic place. The following computation assumes the generic radical family and the generic first-digit coordinates, as elsewhere, omitting finitely many geometric classes. It concerns the ordinary rational completion and \(\tau=-d\).

First \(a=9u\) with \(u\equiv\pm1\bmod9\). Indeed \(\theta\) pairs trivially with the scalar 3 at every tame place. At ramification this is negative:threetame. Hence also \(\theta(3)=0\) at three, by reciprocity. At \(u=1,-1\) the radical is a primitive sixth root and this assertion holds by the cyclotomic character. Changing \(u\) by a nonzero multiple of three modulo nine multiplies the radical by a nontrivial depth-\(3/2\) unit in \(\mathbf Q_3(\lambda)\), giving a nonzero unramified cubic character. This proves the assertion. In particular \(D_0\sim9\) at three.

The obstruction is constant as \(u\) varies in either of these two residue classes. We give the argument since constancy on cubes alone is not automatic for a second matrix digit. Work first over the function field \(K(a)\) with \(K=\mathbf Q(\lambda)\). The lower \(p_C\) of §5 has differential a fixed nonzero multiple of \(\theta\cup d\). On the kernel of \(\theta\) it is a character. Put
\[
        v=(a+3\lambda)/(a-3\lambda),\qquad t^3=v,\qquad
        H(t)=(1+\zeta t)/(1+\zeta^2 t).
\]
Then \(v(v+1)\sim D_0\), and
\[
 H(\zeta t)/H(t)=(1+\zeta^2 t)^3/(1+v).
\]
Consequently the character of \(H(t)\) has the same conjugation defect as \(p_C\) on this kernel, up to a nonzero multiplier. The invariant difference extends to a character on \(K(a)\). Indeed for a lift \(g\) of a generator of the cyclic quotient one needs only its value on \(g^3\) to vanish. It vanishes for \(p_C\) since \(1+\lambda A\) has cube one modulo \(\lambda^3\), and for \(H(t)\) since the product of the three conjugates equals one (apply \(g^3\) to a cube root using that its norm product is a cube root of unity fixed by \(g\)). By Kummer theory the extended character is given by
\[
       c_0 a^{i_0}(a+3)^{i_1}(a-3)^{i_2}
                       (a+3\lambda)^{i_3}(a-3\lambda)^{i_4}.
\]
Indeed the original class and the radicals are geometrically unramified off these sites and infinity. For the original class use good reduction of the Hesse pencil there and the first and second lattice isogenies. Smoothness follows directly in the binary form since the two binary cubics \(G\) and \(H\) have nonzero discriminants and the axis twist is nonzero, as in negative:interface. Apparent additional exclusions from choices of binary coordinates can be removed using \(G=U^3-h_0 V^3\) and \(t_{\rm lin}=((a^2-9)V-(a^2+3)U)/12\). Thus every valuation elsewhere of the rational function representing the extended character is a multiple of three.

Specialize two parameters with the same \(u\bmod9\). The displayed rational factors all have equal cube classes at three. Choose the two \(t\)'s in the same local field with ratio differing from one at depth at least \(3/2\), by extracting a cube root of the ratio of the two \(v\)'s of depth at least \(5/2\). Each \(1+\zeta^j t\) has valuation \(1/6\), by taking their product \(1+v\) and noting \(v_3(\zeta-1)=1/2\). Therefore the ratio of the two \(H\)'s differs from one at depth at least
\[
                     3/2+1/2-2/6=5/3 ,
\]
using the determinant \(\zeta-\zeta^2\) of the fractional linear transformation. In particular the two \(p_C\)'s agree on the positive kernel of \(\theta\). These are comparisons of specialized characters via fixed geometric coordinates on the finite torsion cover. Changing paths by conjugation can at most change the lower character by a linear combination of \(d,\theta\) by the commutator formula. This is harmless as the comparison is required only modulo \(d\) in odd sign. More explicitly the upper \(\theta,d\) are unchanged, so the difference of the two cochains is an odd character over the rational completion and the ambiguity from \(\theta\) disappears by sign. The remaining character \(d\) pairs trivially with \(\theta\). The matched elliptic factor is the same local scalar twist and the bottom of the original mark is the same quadratic expression. This proves the claimed constancy of the test.

For each residue class specialize instead to a parameter with \(\theta\) globally a nonzero cyclotomic cubic character. This is possible by taking \(v=v_*\xi^3\) where \(v_*\) is the value at \(u=1\) or \(-1\), and \(\xi\in K\) has norm one and is sufficiently close to one at three. Rational parametrization of the norm-one torus gives infinitely many such choices. One may also require the parameter close to the same value at two, so \(v_2(a)=0\). The generic character calculations and the test of §5 apply without requiring local solubility of this auxiliary surface. Indeed \(\theta\) is unramified at all tame sites, and if \(d\) is ramified then \(\theta\) vanishes. For the latter assertion use \(a=0\) on reduction or the valuation of \(a^2+27\); the latter is divisible by three since the ratio \(v\) is a root of unity times a cube. At two \(d\) is trivial. Thus the elliptic condition on \(-\theta\) and the cochain comparison hold there as required.

It remains to add the tame terms. At a tame site where \(\theta\ne0\), \(d\) is unramified. If \(L\) is also unramified the lower cocycles may be chosen unramified, with the same inertia argument as in negativeold:local. Otherwise we are at a toric cusp. There \(d=0\), including at two. With \(k\in\{\pm1\}\) as at the end of §5 we have
\[
                      R_v|_I=-k L|_I .
\]
Indeed the elliptic lift at this site is unramified, and the saturated image of inertia contains its \(e\)-term at relative digit \(\lambda k\) after its \(b\)-term. We check that \(k\) depends only on which root \(r_1,r_2\) vanishes after rescaling by a common cube, reversing sign on interchanging them. The image line on the surface \(F\) under the change of basis is \(t+k e\), by dividing the displayed saturated vector by \(\lambda\). It is also the toric unramified line. One can extend the local field to make the torus split and include \(\zeta\), which does not change this lattice line. Unramified Kummer characters land there because an inertia-fixed division point projects to the divisible period group with trivial Frobenius, and the rational toric subspace reduces to that line. This is the toric calculation in fano-negative-profile §3.

For the sign, normalize the unit root to one. When the vanishing root is first, a point on the outer component with \(z,z-1\) units has \(z-1\) a cube at reduction (the scalar is trivial). Its two readings are thus \((z,z)\) modulo cubes, whereas for the second vanishing root they are \((z,1/z)\). Such unit readings with \(z\) a noncube occur after enlarging the finite residue field. Indeed as \(x\) varies the values \(1+x^3\) cannot all be cubes over sufficiently large such fields, by counting points on the smooth plane cubic \(y^3=1+x^3\) with the Hasse bound. Hensel lifting supplies the readings, using the unit derivative in \(x\). One may take a difference with a reading having \(z\) a cube and \(z-1\) a nonzero cube, also available by the same bound. The two residual coordinates agree with these Kummer readings up to fixed signs over the parameter field, so this proves the assertion about \(k\).

At this toric site \(\theta\) is the cubic character of \(\zeta\) up to a fixed sign depending on the vanishing root, reversing on interchanging the roots. For odd primes reduce \(a\) at \(3\) or \(-3\) in \(v=(a+3\lambda)/(a-3\lambda)\). At two reduce \(a\) at \(3\) or \(-3\) modulo four, according to which of \(a-3,a+3\) has higher valuation. The numerator and denominator each have valuation one and the ratio after reduction gives the same answer. Consequently the total tame sum of \({\rm inv}(R_v\cup\theta)\) is, up to a fixed nonzero factor, the tame sum of the invariants of \(L\) against the additive cyclotomic cubic character. The latter sum is nonzero by reciprocity. At three \(h_0\sim2/3\), and the cyclotomic cubic character is nonzero on the unit 2 and trivial on 3. Off three its only nonzero contributions are the toric sites just considered. Hence the necessary three-adic test of §5 fails.

In particular simply passing to a local extension of degree prime to three without changing \(\tau\) cannot cure this obstruction, by restriction and corestriction on the actual \(A\)-torsor. This does not exclude a different profile over an extension, a global \(z\) correction, or use of the full \(N\).

