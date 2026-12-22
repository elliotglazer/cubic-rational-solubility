# The cyclic cubic threefold of an arbitrary cubic surface

Work over a number field k. Let \(X:F(x)=0\) be a smooth cubic surface. For \(t\in k^\times\) put
\[
 W_t:F(x)=t z^3,\qquad S_t=F_1(W_t),\qquad J_t=\operatorname{Alb}(S_t).
\]
Fix \(\zeta\) a primitive cube root, write \(\chi\) for the mod-3 cyclotomic sign, and use \(\sigma:z\mapsto\zeta z\) covariantly. All these threefolds are smooth.

## 1. The sufficient torsor

**Claim.** If \(\operatorname{Alb}^1(S_t)\) has a k-point, then X has a zero-cycle of degree 5. In particular a single such point over any extension of degree prime to three suffices for \(X(k)\ne\varnothing\).

Over the algebraic closure, the incidence divisor D on S attached to a general line on W has
\(D^2=5,\ K_S\equiv 3D,\ \chi(\mathcal O_S)=6\).
See Clemens–Griffiths, *The intermediate Jacobian of the cubic threefold*, pp. 324–326, (10.8)–(10.12), [paper](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf#page=47). The incidence correspondence gives a k-morphism \(S\to\operatorname{Pic}^{D}(S)\), where the target denotes the component of the Picard scheme. Indeed one can take the incidence divisor on \(S\times S\), closing the divisorial incidence over general first coordinate. This is Cartier by smoothness, and the class of its restriction is in the indicated component by connectedness. By universality the morphism factors through \(\operatorname{Alb}^1(S)\), so our hypothesis gives a k-point of the Picard component.

A line bundle \(\mathcal L\) representing this invariant geometric class has \(\chi(\mathcal L)=6+(5-15)/2=1\) by surface Riemann–Roch. It descends: scalar automorphisms act on \(\det R\Gamma(S,\mathcal L)\) with weight 1, so twisting by the inverse of this one-dimensional vector space cancels the descent scalar. Equivalently the Brauer obstruction is killed by the Euler characteristic. Thus \(c_1(\mathcal L)^2\) is a zero-cycle of degree 5 over k. A closed point of S gives a line on W over its residue field. Its intersection with \(z=0\) gives a point on X over that field, and if the line is contained in X any point on it works. Pushforward yields the claimed degree on X.

After an extension of degree m prime to 3 this gives degree \(5m\) over k. Intersecting with a general k-line provides degree 3, so the index is one. Apply the [Alexeev–Schreieder theorem on cubic hypersurfaces](https://arxiv.org/abs/2609.15930). This only uses their theorem to pass from a zero-cycle to a rational point.

## 2. Integral level and reduction at \(\lambda\)

The difference of two points of S defines a canonical morphism \(S\times S\to J\) over k. Its reduced image is a theta divisor giving a principal polarization preserved by the automorphisms of W. Indeed over the complex numbers the Abel–Jacobi map identifies the Albanese with the intermediate Jacobian and this image has the polarizing class, by Clemens–Griffiths [Theorem 11.19](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf#page=55) and [Theorem 13.4](https://publications.ias.edu/sites/default/files/intermediatejacobian.pdf#page=69). This also identifies the Albanese class of a difference of lines with their Abel–Jacobi difference. It is enough to use these facts over the complex numbers by base change, since both the difference morphism and its image are defined over k.

There is no invariant subspace of \(H^3(W,\mathbf Q)\) under \(\sigma\): the finite quotient W by the deck group is projective three-space, and taking rational invariants of the finite direct image computes the quotient cohomology. Thus \(1+\sigma+\sigma^2=0\) on J. Put
\[
 \lambda=\sigma-\sigma^2:J\longrightarrow J^\chi .
\]
On the opposite quadratic twist use the same geometric map. Then \(\lambda^2=-3\) and \(\lambda^\dagger=-\lambda\). The Tate module \(T_3J\) is free of rank 5 over \(\mathbf Z_3[\zeta]\) since it is torsion-free over this DVR, of rank 10 over \(\mathbf Z_3\). Hence \(J[\lambda]\) has dimension 5 over \(\mathbf F_3\). The twist identification \(W_t\to W_1:(x,z)\mapsto(x,\sqrt[3]t\,z)\) makes the Galois action on the whole Tate module
\[
 g_t=\sigma^{-c_t(g)}g_1,\qquad
  \zeta^{c_t(g)}=g(\sqrt[3]t)/\sqrt[3]t.
\]
The action is semilinear via \(\chi\). In particular the residual action is independent of t.

Write \(\Pi=\operatorname{Pic}(\overline X)\), \(h=-K_X,\ M=h^\perp,\ \Lambda=M^\vee\) for the intersection dual in \(M_{\mathbf Q}\), \(\mathcal R=M/3\Lambda\). Here M is the negative \(E_6\) lattice of discriminant 3. There is a canonical Galois isomorphism
\[
 \mathcal R \longrightarrow J_t[\lambda],\qquad
       L-L'\longmapsto\operatorname{alb}([L]-[L']).
\]
It carries **no quadratic twist** in this direction.

First, line differences generate M. The relation that all tritangent triples have the same sum is sufficient to present \(\Pi\) on the 27 lines. Indeed, with a blowdown to the plane write \(E_i,L_{ij},Q_i\) for exceptional, joining and conic lines. Besides the common sum h the relations \(E_i+L_{ij}+Q_j=h\) for \(i\ne j\) give \(q=Q_j-E_j\) independent of j and \(L_{ij}=h-q-E_i-E_j\). One relation of the form \(L_{12}+L_{34}+L_{56}=h\) gives \(2h=3q+\sum_i E_i\). Setting \(H=h-q\) recovers \(h=3H-\sum_i E_i\) and the usual free basis, so no further relations are needed. All triple sums on W are rationally equivalent as plane sections, so Abel–Jacobi gives the desired homomorphism on M. Each line of X is fixed by \(\sigma\). Consequently the image is in \(J[\lambda]\) and the map factors through \(M/3M\).

The kernel in \(M/3M\), expressed in a marking, is constant across the connected complex family of marked smooth cubic surfaces. One can take ordered six points of the plane in general position, a frame of anticanonical sections, a nonzero scalar for the cubic equation and \(t\in\mathbf G_m\). These are connected choices, and over the resulting family our differences are sections of a finite étale local system. Changing marking by a permutation of the six points or by a quadratic Cremona transformation centred at three of them therefore preserves the kernel. These changes include the reflections in the simple roots \(E_i-E_{i+1}\) and \(H-E_1-E_2-E_3\). A vector not in the mod-3 radical pairs nontrivially with at least one simple root. Taking the difference with its reflection gives that root up to a unit. Successive reflections along the connected Dynkin diagram give all simple roots. Thus either the kernel lies in the radical or it is everything.

Here is a way to exclude the second alternative without any injectivity theorem for the Albanese embedding. If it held, then all 27 lines would give the same geometric point of \(\operatorname{Alb}^1\) for every surface, hence a rational point of that torsor. But
\[
 X_0:x^3+2y^3+7(u^3+2v^3)=0
\]
over \(\mathbf Q\) has no zero-cycle of degree 5. Over an extension of \(\mathbf Q_7\) of degree prime to 3, the ramification index and residue degree are both prime to 3. As \(-2\) is a noncube modulo 7 it stays a noncube in the residue field. Each nonzero binary value therefore has valuation divisible by 3, and the two summands in the equation cannot cancel. This contradicts §1. Since the source has dimension 6 and the target 5, the kernel is exactly the one-dimensional radical \(3\Lambda/3M\).

For the induced symmetric form write \(\beta(x,y)=\log_\zeta e_3(x,\widetilde y)\) with \(\widetilde y\in J[3]\) and \(\lambda\widetilde y=y\), all on geometric points. The image of \(\lambda\) in \(J[3]\) equals the kernel and is isotropic by skew-adjointness, proving well-definedness. Alternation of \(e_3\) and skew-adjointness give symmetry. Perfectness of \(e_3\) gives nondegeneracy. The two copies of \(\chi\) from the pairing and the choice of lift cancel. The same connected family argument makes this form Weyl invariant. A reflection in a simple root has that root as its negative eigenline and its intersection orthogonal as fixed hyperplane, so \(\beta\) paired with the root is proportional to intersection paired with the root. Adjacent roots give the same scalar by symmetry. Thus it is the intersection form times a single nonzero scalar.

## 3. The marked element and the target

For one geometric line \(L_0\) on X put
\[
 \eta(g)=(g-1)L_0\bmod 3\Lambda\in\mathcal R.
\]
Its cohomology class is independent of the line and of t. The image in \(H^1(k,J_t)\) is precisely the class of \(\operatorname{Alb}^1(S_t)\), by evaluating the Albanese map at \(L_0\). Thus our single sufficient target is
\[
 \eta\in\delta_\lambda\bigl(J_t^\chi(k)\bigr)
  \subset H^1(k,\mathcal R).
\]
It is enough to attain this after any finite extension of degree prime to 3. This asks for global Kummer membership, not just membership in the Selmer group. At any place where X has a rational line the restriction of \(\eta\) is zero. More generally an actual local line of \(W_t\) gives the required local Kummer membership even if \(\eta\) does not vanish as a residual class.

## 4. Local lines and the Brauer condition for choosing t

Let \(K=k(\text{27 lines})\), \(\Gamma=\operatorname{Gal}(K/k)\). Write
\[
 \mathcal C_\Gamma=\{a:\Gamma\to\mathbf Z/3\ \text{homomorphism}:
        a(g)=0\ \text{whenever }g\ \text{fixes some geometric line}\}.
\]

Let \(\Phi\) be the symmetric polarization of F, with \(\Phi(x,x,x)=F(x)\). On the open locus where the second fundamental form is nonsingular, a point P of X has two asymptotic directions over an étale quadratic algebra. Concretely
\[
  \Phi(P,P,w)=0,\quad \Phi(P,w,w)=0,\qquad
       0\ne w\bmod \langle P\rangle.
\]
The locus is nonempty: the Gauss map has ample pullback of the hyperplane bundle, hence is finite onto its image, thus generically of rank two in characteristic zero. Its differential gives the second fundamental form. For P off all lines one has \(F(w)\ne0\), and its cube class depends only on the chosen direction because adding a multiple of P to w leaves F unchanged. The line
\[
 [u:v]\longmapsto [uP+vw:v]
\]
lies on \(W_{F(w)}\). Scaling the z-coordinate handles any t in that cube class.

Over \(k(X)\) let R be this quadratic étale algebra, choose a direction vector w over R, and put \(f=N_{R/k(X)} F(w)\) up to cubes. The cyclic algebra
\[
                      (a,f)\in\operatorname{Br} k(X)
\]
belongs to \(\operatorname{Br}_1 X\) for every \(a\in\mathcal C_\Gamma\). Indeed at a codimension-one point D other than a line, extend the valuation to each field in R. Choose P primitive integral at D. Smoothness makes its tangent quotient locally free, so scale w to be primitive in the quotient and choose an integral lift. The reduction of F(w) cannot vanish, since otherwise the two independent reductions span a geometric line in X containing the generic point of D. Thus each valuation, before these normalizations, was divisible by 3, and so is \(\operatorname{ord}_D(f)\). This also treats ramification of the quadratic algebra. At a line the residue field splits a because it fixes that line. The residue formula for a constant character and purity for smooth X now give the claim. The algebra splits after extension of constants, hence is algebraic.

## 5. Existence of an initial global Selmer twist

Assume \(X(\mathbf A_k)^{\mathrm{Br}}\ne\varnothing\). For this lemma it suffices to be orthogonal to the finite family in §4. There is a quadratic extension \(k'/k\), disjoint from any given finite extension, and a \(t\in k'^\times\) with
\[
                  \eta|_{k'}\in\operatorname{Sel}_\lambda(J_t/k').
\]
More precisely, at any specified finite set of old places enlarged as below, the local cube classes may be taken from actual local lines on \(W_t\). At every new prime of nonzero valuation modulo 3 the surface X itself has a local line.

Choose \(\Sigma\) containing all archimedean places, places over 3, ramification of K, places of bad reduction of \(J_1\), and all places where one of the finitely many algebras in §4 might have nonzero evaluation. The last set is finite by spreading out and properness. Move the prescribed adelic points at the places in \(\Sigma\) slightly so they are off the lines and in a common open on which the directions, F-values and norms specialize. This is possible by smoothness and preserves the finitely many evaluations by local constancy.

Take \(k'/k\) quadratic realizing the local direction algebras at each such place. One can ensure disjointness from the compositum of K, \(k(\zeta)\) and any prescribed finite extension by asking for ramification at one auxiliary prime unramified in that compositum. These finitely many square-class conditions are met by weak approximation. In particular the line Galois group after base change is still \(\Gamma\). At each \(w\mid v\in\Sigma\) choose \(t_w\) to be the corresponding direction F-value, using both directions at a split place. Let \(\Sigma'\) denote the set of these w. By local corestriction and the projection formula, for all \(a\in\mathcal C_\Gamma\),
\[
 \sum_{w\in\Sigma'}\operatorname{inv}_w(a,t_w)
   =\sum_{v\in\Sigma}\operatorname{inv}_v(a,f(P_v))=0.
\]

Call an unramified prime outside \(\Sigma'\) allowed if its Frobenius in \(\Gamma\) fixes a line. In the finite elementary abelian ray quotient
\[
 \mathbf A_{k'}^\times\big/
 \left(k'^\times\mathbf A_{k'}^{\times 3}
                   \prod_{w\notin\Sigma'}\mathcal O_w^\times\right)
\]
the idèle given by the old \(t_w\) and 1 elsewhere belongs to the subgroup generated by the uniformizer idèles of allowed primes. To see this, a character annihilating the latter is, by class field theory, an order-dividing-three character unramified off \(\Sigma'\). Applying Chebotarev to its compositum with \(Kk'\) first at elements inducing the identity on K and then at all line-fixing elements shows it factors through a member of \(\mathcal C_\Gamma\). Conversely each such member annihilates those idèles. The displayed sum is exactly the vanishing against this annihilator. Any additional finite set of primes can be excluded from the allowed generators.

Unwinding the idèle relation gives a t with precisely the prescribed old local cube classes and all valuations outside \(\Sigma'\) divisible by 3 except possibly at allowed primes. At old places the line constructed in §4 gives the local Kummer condition. At an allowed prime the restricted cocycle is a coboundary since a local line is fixed. At every other new prime the twist is unramified, so \(J_t,J_t^\chi\) have good reduction. There \(\eta\) is unramified and the Kummer image equals the unramified subgroup, by reduction, Lang's theorem and invertibility of the isogeny on formal groups away from 3. This proves the lemma.

**Scope.** The argument so far constructs a locally soluble Albanese torsor and identifies exactly which class would have to vanish globally. The additional passage from its Selmer membership to a global Kummer class by varying t has not been made here.
