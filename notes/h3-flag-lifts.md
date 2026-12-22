# The affine flag for the odd-odd H3 case

Reduction. Use h3-mixed-terminal with both \(\alpha,\psi\) odd and line field \(L\) giving the full Heisenberg group of exponent three over the positive field. This note only addresses the obstruction at each finite stage, not a termination theorem.

Write
\[
 M=U^*\oplus\mathbf F_3\oplus U,\quad \dim U=2
\]
with form \((h,t,u)^2=2h(u)+t^2\) up to normalization. The sign element acts by \((-1,1,-1)\). The positive group consists of
\[
 (h,t,u)\longmapsto(h,t+h(x),u-t x-\tfrac12h(x)x+A h)
\]
for \(x\in U\) and \(A:U^*\to U\) skew. The three actual elliptic axes reduce to the three distinct lines represented by \(w_1,w_2,w_3\) of h3-mixed-terminal. The upper projection of the line cocycle \(\eta\) is a nonsingular skew map \(Jx\). Indeed the commutator subgroup is central and the upper cocycle is a homomorphism. The norm condition \((g-1)^2\eta(g)=0\) forces \(Jx(x)=0\). Nonvanishing is the marking hypothesis of h3-mixed-terminal §1.

Every affine orbit of centres for this mark spans \(M\) affinely. Its differences project onto all \(U^*\) by \(J\), and their span is stable. Applying \(g-1\) then fills the middle modulo the lower, and once more fills the lower.

The centralizer on \(M\) of the positive group consists precisely of scalars plus maps \(U^*\to U\). To see this preserve the fixed plane \(U\) and its preimage \(U^\perp\) as the fixed space modulo \(U\). Commuting with the first subdiagonals forces the same scalar on all three graded pieces. If the remaining first-subdiagonal entries are a linear functional \(b\) on \(U^*\) and a vector \(v\in U\), commutation gives \(v h(x)=-b(h)x\) for all \(h,x\). This forces \(v=b=0\).

In affineswitch:annihilator a matrix \(P\) must lie in that centralizer and \(P\eta\) must be a coboundary. Thus its scalar part is zero by projection to \(U^*\). The remaining lower map must have \(PJ\) scalar, since the coboundary has zero middle and arises from a middle vector modulo the lower. Consequently \(P\) is skew and commutes with the sign. It vanishes for even stage \(n\) by adjointness and for odd stage \(n\) by the sign. When \(P=0\) the fixed vector \(c\) in the criterion gives only a torsion Kummer, by taking the differential of a first-layer lift of \(c\), dividing by \(\lambda\), and restricting to the line kernel.

The remaining tests inflate from \(G=\mathrm{Gal}(L/k)\). One has
\[
 H^1(G,M\chi)=0,\qquad
 H^1(G,M)=\langle \eta,\, \bar w_i\bar w_i^\dagger\eta\ (1\le i\le3)\rangle .
\]
Indeed on the positive subgroup any upper cocycle satisfies the same skew norm condition and can be killed by subtracting a multiple of \(\eta\). Its middle is now a scalar homomorphism, killed by an upper coboundary. The remaining lower homomorphisms are linear maps \(U\to U\) modulo the scalar map from the middle coboundary. They are represented by the three projections, since the three symmetric squares of the distinct directions span the symmetric matrices and \(J^{-1}\) is skew. All these classes have positive sign in \(M\) and hence negative sign in \(M\chi\), proving the assertion by degree-two descent.

The obstruction at stage \(n\) therefore annihilates the exceptional tests. For \(n\) odd each inflated test is obtained from the mark by an actual self-adjoint endomorphism \(P_0\) on the whole lattice, either the identity or an elliptic projection product. The Cassels--Tate expression on the class of a length-\(n\) lift is zero because \(\lambda^{n-1}P_0\) is self-adjoint. For \(n\) even there is no inflated test. Torsion Kummers always contribute zero. This leaves the issue of preserving a rank witness or achieving termination after finite depth.

## Transfer on the first principal neighbor

In h3-mixed-terminal §§4–5 let \(f:J'^\chi\to J\), \(g:J\to J'^\chi\) be induced by \(\lambda\), so \(fg=gf=-3\) and \(f^\dagger=-g\). If the class of \(\eta\) in \(\Sha(J)\) belongs to \(\mathrm{im}(f)\), its preimage \(x\) is killed by \(\lambda^3\) because \(\lambda f x=0\). Lift \(x\) to a three-layer Selmer class \(X'\). The difference \(fX'-\lambda^2\eta\) is a Kummer class of a point \(P\). Both cocycles have values in \(f(J'^\chi[\lambda^3])\), since \(\lambda^2T\subset\lambda T'\). The quotient by this image is \(\ker(f)\) via \(\lambda^3/f\), and the Kummer maps to the connecting class for \(f\). Hence \(P\) has a rational \(f\)-preimage and its Kummer can be subtracted, giving \(fX'=\lambda^2\eta\) in cohomology. Under the assumed finite Sha, membership in \(\mathrm{im}(f)\) is equivalent to annihilating \(\ker g\). When this latter kernel is represented by pure lower \(U\)-classes it suffices to kill the corresponding primary row. None of this alone proves that \(\eta\) is Kummer.
