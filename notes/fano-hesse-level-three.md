# The level-three comparison elliptic curve

Input for the height argument. Fix a two-dimensional representation $T$ over $\mathbf F_3$ of the absolute group of a number field $k$, with determinant $\chi$ the mod-three cyclotomic character. There exists an elliptic curve $E/k$ with $E[3]\simeq T$. One can fix either of the two identifications $\wedge^2 T\simeq\mu_3$ in advance, and simultaneously approximate any local curves with marked identifications inducing that same orientation.

## 1. The parameter and its lift

On $x^3+y^3+z^3=3t xyz$, $t^3\ne1$, take origin $(1:-1:0)$ and ordered translation generators
$$
            V:(x,y,z)\mapsto(y,z,x),\qquad
            U=\operatorname{diag}(1,\zeta,\zeta^2).
$$
Indeed they commute projectively, have no fixed points on the curve, and give nine distinct projective transformations there. An automorphism of an elliptic curve without a fixed point is a translation since the difference of a nonidentity pointed automorphism and identity is onto. The points $V(O),U(O)$ thus give a full basis on the three-torsion. Under Galois the ordered basis transforms by $d_g=\operatorname{diag}(1,\chi(g))$ on going to the conjugate parameter.

The projectivities $\operatorname{diag}(\zeta^2,1,1)$ and the order-three Fourier matrix $(\zeta^{ij})_{0\le i,j<3}$ send $t$ respectively to $\zeta t$ and $(t+2)/(t-1)$ and conjugate the translations by
$$
        d=\begin{pmatrix}1&0\\1&1\end{pmatrix},\qquad
        s=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
Postcompose with the unique translation by a three-torsion point making the map pointed. These transformations define an action of $\mathrm{SL}_2(\mathbf F_3)$ on the pointed family. For a word giving the identity on the ordered basis the projectivity centralizes $U,V$. Any such projectivity is a product of their powers, as follows by diagonalizing $U$ and comparing entries against $V$. Thus the parameter has not moved, and fixing the origin forces the identity projectivity.

The action on the parameter lifts to an actual linear representation with
$$
        d\mapsto \operatorname{diag}(\zeta^2,\zeta),\qquad
        s\mapsto-\frac1{\zeta-\zeta^2}
                     \begin{pmatrix}1&2\\1&-1\end{pmatrix}.
$$
Indeed $d^3=s^4=1$, $(sd)^3=s^2$ and $s^2$ central are satisfied. These relations present $\mathrm{SL}_2(\mathbf F_3)$, since they give at most twice the order of the triangle group $(2,3,3)$, and the original matrices generate by elementary elimination. The action is Galois compatible by conjugation with $d_g$, as entry conjugation inverts the first matrix and negates the second.

Every elliptic curve over an algebraically closed characteristic-zero field with a full level-three marking of the chosen orientation arises in this family. Use the embedding by $|3O|$. Translations by the marked basis induce projectivities. Choose order-three linear lifts. Their commutator is a nontrivial scalar. If trivial, simultaneous diagonalization would give a projective subgroup of order nine consisting of diagonal cube roots, and one of its nonidentity elements would fix a whole line, impossible for a translation. By sign choice the commutator can be fixed as for $V,U$.
Diagonalizing the second lift and choosing a cyclic eigenbasis for the first then puts the generators in the displayed form. The cubic equation is invariant, since each generating projectivity has fixed eigenpoints off the curve and the chosen lifts cube to one. The invariant cubics are spanned by $x^3+y^3+z^3$ and $xyz$. The nine coordinate-side points are flexes, directly by the tangent line, and exhaust the flexes as there are nine three-torsion points. Thus a translation by a product of $V,U$ puts the origin at the stated one. The commutator orientation used in this argument agrees with the Weil orientation up to one fixed sign. Indeed the three-Weil pairing in the displayed marked family is constant by connectedness. Switching the marked pair negates both conventions, proving the same rule for every curve. Uniqueness of the parameter follows from the projective centralizer argument above.

Given the desired matrices $\rho(g)$ in an oriented basis of $T$, take $a_g=\rho(g)d_g^{-1}$. This is an $\mathrm{SL}_2(\mathbf F_3)$ cocycle for conjugation by $d_g$. The linear lift gives an ordinary $\mathrm{GL}_2(\bar k)$ cocycle, so the twisted parameter line is a projective line over $k$ by Hilbert 90. At any rational parameter off the four cusps, the pointed transformations give descent of the elliptic curve with Galois law $a_gd_g$ on its three-torsion. Compatibility follows from uniqueness of the pointed transformations for a given action on the marked basis. In particular the entire pointed family descends. The same description over local fields and uniqueness yield a local parameter for each prescribed local oriented curve. Weak approximation gives arbitrary finite simultaneous approximations.

This can preserve the local Kummer subgroups in $H^1(k_v,T)$. For each element of this finite group the corresponding twist of the family by the translation cocycle is proper and smooth over the open parameter curve. Its solubility locus in the local parameters is open by the implicit function theorem and closed by properness on local points. Solubility is equivalent to membership of the local Kummer image. Taking an intersection of the resulting finitely many neighbourhoods proves the assertion.

## 2. The place three over the rationals

Assume the representation starts over $\mathbf Q_3$; it may subsequently be restricted to an odd-degree extension $D$ cutting the joint finite image to a two-group. Since $\chi$ is ramified over $D$, a tame inertia generator on $T$ has determinant $-1$. Its eigenvalues are either $1,-1$ or conjugate over $\mathbf F_9$ of order eight.

In the first case the lines are stable under Frobenius. Thus $T$ over $D$ is $\delta\oplus\delta\chi$ for an unramified sign $\delta$. An explicit smooth ordinary model with split $1\oplus\chi$ is
$$
                        y^2+xy+y=x^3 .
$$
Its discriminant is $-26$, and the flex $(0,0)$ is a rational point of exact order three. Reduction is ordinary since this point reduces nontrivially. The inertia character on the connected part of the three-torsion is nontrivial: the étale quotient is rational on this point and the determinant is $\chi$. Thus the rational point splits the connected–étale sequence even after odd extension. Twist by the unramified sign if needed. Both orientations are obtained by changing sign on one factor.

In the second case the original image over $\mathbf Q_3$ already has trivial wild inertia. A nontrivial normal three-subgroup would fix a unique line and force the full image to preserve it. The tame cyclic image is therefore of order eight. A model for one of the two possible pairs of exponents is
$$
                         E_s:\quad y^2=x^3-x .
$$
For any nonzero three-torsion point the division polynomial $3x^4-6x^2-1$ shows $v_3(x)=-1/4$, so $v_3(y)=-3/8$ and the formal parameter $-x/y$ has valuation $1/8$. Every nonzero point thus has inertia orbit of size eight. Wild inertia is trivial since its orbits in a transitive orbit of size eight have three-power cardinality and equal sizes. Inertia acts through a cyclic group of order eight. Over $\mathbf F_9$ this gives one of the pairs $\{1,3\}$ or $\{5,7\}$ of exponents on a fixed tame generator. Multiplying by $\chi$ interchanges them. There is no further choice of Frobenius up to conjugacy: once inertia is a multiplication on $\mathbf F_9$, arithmetic Frobenius has the form $x\mapsto u x^3$, $N_{\mathbf F_9/\mathbf F_3}(u)$ fixed by its determinant. Multiplicative Hilbert 90 accounts for all choices of $u$. Consequently $T$ is either $E_s[3]$ or $E_s[3]\chi$ over $\mathbf Q_3$ already. Restrict to $D$ thereafter. In the latter case use the ramified quadratic twist of $E_s$, or interchange the two comparison systems. Only one orientation is promised in this irreducible local case; the global orientation can be chosen to match.
