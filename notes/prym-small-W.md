# Restricting the affine 243-cover to the monomial Weyl subgroup

Research note, 21 December 2026. These are representation and switching calculations, conditional on the full indicated affine image, and complement [prym-243.md](prym-243.md). The argument does not provide the required initial Tate–Shafarevich or Selmer hypotheses.

## Group and filtration

Take the Weyl subgroup
\[
 H=(\mathbf F_3^3\rtimes\langle\rho\rangle)\rtimes\langle\tau\rangle
\]
where \(\rho\) cyclically permutes coordinates, \(\tau\) inverts the three translations and commutes with \(\rho\). Require \(\chi(\tau)=-1\), trivial on the 3-subgroup. Keep \(\epsilon\) independent. In the \(A_2^3\) model let \(\mathcal O=\mathbf Z[\zeta_3]\), \(\lambda=\zeta_3-\zeta_3^2\), and \(\mathbf e=(1,1,1)\). The root lattice and its dual can be represented by
\[
 R_0=\mathcal O^3+\lambda^{-1}\mathcal O\mathbf e,\qquad
 \Lambda=\{\lambda^{-1}x:x\in\mathcal O^3,\ \sum x_i=0\bmod\lambda\}.
\]
The pairing is the trace Hermitian form on the three factors. Simultaneous inversion in the Weyl group is minus complex conjugation, which acts trivially on the discriminant. The residual orthogonal module \(R=R_0/3\Lambda\) has coordinates \((t,x,u)\) of dimensions \(1,3,1\). After scalar choices the action is
\[
 n_a(t,x,u)=(t,x+ta,u-a\cdot x+(a\cdot a)t),\quad
 \rho(t,x,u)=(t,\rho x,u),\quad
 \tau(t,x,u)=(t,-x,u).
\]
The form is \(x\cdot x+2tu\). These formulas follow by taking the successive grades \(\lambda^{-1}\mathbf e,\ \mathcal O^3/\lambda,\ \lambda\mathcal O^3/(3\Lambda)\), choosing the first vector isotropic by adding a multiple of the last, and normalizing the three unipotent generators. The action on the middle grade is by permutation and sign.

The label module is \(C=\epsilon\oplus\epsilon\chi R\), with affine shifts denoted by \(\theta=(c,b)\). Write labels \((i,t,x,u)\). As before \(F=C^*\) is identified with \(C\) by its orthogonal form. The monomial subgroup does **not** give the full-Weyl cohomology from the other note. In particular it has an abelian quotient of order three via \(\rho\). A compensating ray prime must respect that quotient.

## Cohomology of label functions

Use \(G=S_n^C\rtimes(C\rtimes(H\times\langle\epsilon\rangle))\), with \(V,M,U,F,N\) as in prym-243.md. Then
\[
 \begin{split}
 H^1(G,V)&=\langle\bar\eta\rangle\oplus H^1(H,\operatorname{Sym}^2 C^*),\\
 H^1(G,M\chi)&=H^1(H,\operatorname{Sym}^2 C^*\chi).
 \end{split}
\]
To verify the first formula, start with \(L/N\). Cohomology in degree one on the internal symmetric groups vanishes by Shapiro and their zero second cohomology with trivial coefficients. Internal invariants are the block functions modulo affine functions \(J=\mathbf F_3[C]/N\). The second formula uses the same internal invariants, and the possible extra term \(N^*\chi\) on internal-group cohomology has zero invariants since its translation-fixed submodule is \(C\chi\) and \(\epsilon\) acts by minus one.

On \(C\), \(H^1(C,J)=H^2(C,N)\) by regularity of the function module. Its central-\(\epsilon\) plus part is zero. Indeed in \(0\to1\to N\to C^*\to0\) all exterior-square terms in \(H^2(C,1)\) are taken by cup product with the translation class, and the Bockstein terms surviving the sign in \(H^2(C,C^*)\) map injectively to \(H^3(C,1)\) by the same cup product. Thus only the invariants \(J^C=\operatorname{Sym}^2 C^*\) matter, identified by taking quadratic functions modulo affine functions. The degree sequence for \(V\subset L/N\) adds precisely \(\bar\eta\): quadratic functions have degree zero since the block size is divisible by three, and their cocycles already land in \(V\).

The independent sign removes no quadratic functions. Direct calculation gives

| coefficient | \(i^2\) | mixed \(iR\) | pure quadratic on \(R\) | total |
| --- | ---: | ---: | ---: | ---: |
| \(\operatorname{Sym}^2 C^*\) | 1 | 0 | 2 | 3 |
| \(\operatorname{Sym}^2 C^*\chi\) | 1 | 3 | 3 | 7 |

Every nonzero class in either row has nonzero evaluation \(f(p)(z)\) for some \(p\in\mathbf F_3^3\rtimes\langle\rho\rangle\) and some label \(z\) fixed by \(p\). This is an evaluation of the homogeneous quadratic representative. It vanishes on coboundaries for the indicated pair, so is a cohomological test. For a reproducible calculation see [prym-small-W.js](../checks/prym-small-W.js), with no dependencies. It computes derivation relations for the five generators, quotients by principal derivations and checks the rank of the fixed-label tests on each direct summand. The rank is the full dimension in every case. The three types of tests also separate direct sums since the fixed labels form the product of the full \(i\)-axis and the fixed vector space in \(R\).

## Two different test elements suffice

Use split \(\chi=1\), \(\epsilon=-1\), zero affine shift and line element \(p\) as in the tests. Then \(-p\) has no fixed direction in \(C\), so all local \(H^1\) on \(F,F^\chi\) and the companion is zero. Over opposite labels \(\pm z\) take a two-cycle of letters and subtract twice an origin letter. Its total and first moment vanish, and pairing against the quadratic cocycle gives \(2 f(p)(z)\). In the untwisted case one should first subtract the \(\bar\eta\)-coefficient by choosing the representative inflated from homogeneous quadratics. The fixed origin letter gives zero local evaluation of \(\bar\eta\).

For noninflated classes use \(p=1\) and the same restriction argument as in §5 of prym-243.md. Every nonzero submodule in the restriction image either gives all internal differences or contains a nonzero quadratic modulo affine functions by translating labels and taking successive finite differences. In the twisted dual group this first requires discarding classes coming from lower \(F^\chi\), which must be analyzed separately.

Two classes need not be detectable for the same \(p\). There is a way around this issue for the dual groups on \(V,V^*\chi\). Suppose their dimension difference is fixed at one, all needed marked and translation prescriptions hold, and the dual group injects into the middle cohomology. Choose a one-dimensional connecting kernel detecting an old \(V\)-class. The chosen invariant vector \(m\) can also be required nonconstant on the fixed origin block. Indeed take enough origin letters fixed and add a multiple of an internal difference there, avoiding the two bad conditions. The resulting two local conditions each change by one line.

If an opposite old class is detected as well, both groups drop one as usual. Otherwise the old dual group survives. The old \(V\) group loses one direction, and the dual dimension difference is unchanged. The local width bounds both possible increases. Thus the dual dimension is unchanged, and there is a new \(V\)-class ramified in direction \(m\). Its restriction to the common branch extension has image containing all within-block differences: inertia supplies \(m\), and the internal transpositions generate them. This class is therefore detectable at **any** of the test elements above with enough fixed letters over the origin. Take the element for an old dual class and pair these two targets. This time both dimensions drop. Subsequent switches iterate the same argument.

If the chosen Frobenius requires nontrivial image in the exponent-three ray field, compensate by a prime with inverse class and a compatible line element \(p'\) having inverse \(\rho\)-coordinate. Maintain \(\chi=1,\epsilon=-1\), no label shift, and zero connecting kernel. The compatible quotient here is exactly the cyclic order-three coordinate under the stated full affine and geometric assumptions, since the central signs kill all other order-three abelian quotients. Use the product of these primes in the ray construction.

This takes care of the extra quadratic inflations for the mobile branch step. It does not dispose of the affine lower classes.

## Exceptional affine classes

The linear endomorphism calculation on \(R\) is
\[
 \operatorname{End}_H R=\langle 1,t\mapsto u\rangle,\qquad
 \operatorname{Hom}_H(R,R\chi)=\langle D\rangle,\qquad
 D(t,x,u)=(0,t\mathbf e,-\mathbf e\cdot x).
\]
For example the three translations have a common fixed line and a common trivial top quotient. Commuting with their nilpotent parts forces the diagonal scalars equal, and the only remaining maps are the scalar top-to-bottom map and the infinitesimal translations \(D_a\). Commuting with \(\rho\) leaves \(a\) a multiple of \(\mathbf e\), and the conjugation sign separates the displayed two spaces. In particular
\[
 V^G=\langle i^2,Q_R(v),t^2\rangle,\qquad
 (V\chi)^G=\langle it\rangle .
\]
The possible affine inflation classes in \(H^1(G,F^\chi)\) come from \(\operatorname{Hom}_{H\times\langle\epsilon\rangle}(C,C^*\chi)\), since \(\epsilon\) is central on the linear group and acts negatively on the module. They are
\[
 (t(b),cu),\qquad (t(b),-cu),\qquad (0,Db),
\]
where \(u\) in this formula denotes the bottom basis vector. The first maps to zero in \(H^1(k,U^\chi)\) by the coboundary of \(it\). Hence literal vanishing of the enlarged lower group is impossible in this version.

The second is detected at a suitable inert mixing place of [prym-affine.md](prym-affine.md), provided its local geometric hypotheses and the indicated Frobenius can be achieved. Take \(\epsilon=\chi=-1\), \(g=\tau\rho\). With \(\ell=(1,-1,0)/\lambda\) in the dual lattice one has \(\tau\ell=\ell\), \((g-1)\ell=(-1,2,-1)/\lambda\) up to cyclic relabelling. Thus its top coordinate is nonzero. The induced \(t(b)\) is a nonzero unramified class in the trivial local line \(\epsilon\chi\). In particular \((t(b),-cu)\) maps to the same class as pure \(2t(b)\) in the local \(U^\chi\) by the first coboundary. The unramified weight test of prym-affine.md excludes this class.

The third class is necessary, since the integral operator \(z-z^{-1}\) for simultaneous cubic rotation \(z\) on all three root factors carries Galois character \(\chi\). It sends the dual lattice into the root lattice and induces \(D\) up to scalar on the residual five-dimensional factor, and zero on the line represented by \(\lambda\ell\). It carries \(\theta\) to \((0,Db)\). Hence whenever \(\theta\) is locally Kummer, so is this class. It becomes globally Kummer as soon as \(\theta\) does. This is the setting for the [second-skew lemma](second-skew.md). The lemma does require further control of the ordinary \(\lambda\)-Selmer groups. The inert and Coxeter moves for the full Weyl group in prym-243.md cannot be reused unchanged for the smaller group.
