# Three elliptic factors in the negative Gale chart

Use C14/tritangent.md §3 at a split tame prime of odd residue characteristic different from three, with the line character $\beta$ cutting out the unramified cubic $F/k$, $\alpha=0$. Denote the uniformizer by $\varpi$, the residue field by $l$ and its cardinality by $Q$. In the integral Gale chart the three $a_i$ reduce to one nonrational orbit, the $b_j$ are integral and rational, and $q=\varpi^{-3e}q'$, $e>0,\ q'$ a unit. Write $a_\Sigma=\sum a_i$ and
$$
 \begin{split}
   D_i&=\prod_{h\ne i}(a_i-a_h),\qquad
   \Delta=\prod_i(a_i-a_{i+1}),\qquad \xi=-1/\Delta^2,\\
   m_{ij}&=a_i^2+(b_j-a_\Sigma)a_i,\qquad
   \Delta_j=\prod_i(m_{ij}-m_{i+1,j})=\Delta\prod_i(b_j-a_i).
 \end{split}                                                     \tag{1}
$$
Indices are modulo three. All differences occurring in the products in (1) are units. In particular distinctness of the $b_j$ modulo the maximal ideal is not required.

The cyclic cubic threefold with coefficient $c$ has equation
$cZ^3=N X-qY_0Y_1Y_2$, with the two linear trace relations of C14/tritangent.md. First take $c$ a unit. The following describes its **rational** local representation, including the deck action. Denote the threefold by $Y$, the Tate object $\mathbf Q_3(-1)$ by $\mathbb L$, and the finite étale triple $z^3=\xi/c$ by $D$. Let $E_j$ be the elliptic curve over the residue field given by
$$
                        V^3=\frac{\xi}{c\Delta_j}t(t-1).       \tag{2}
$$
Reductions of units are understood. Then, in the Grothendieck group of Galois representations with the commuting cubic deck action, one has
$$
 \boxed{\quad [H^3(Y_{\bar k})]
      =\mathbb L\sum_{j=0}^2[H^1(E_{j,\bar l})]
          +(\mathbb L+\mathbb L^2)\big([H^0(D_{\bar l})]-1\big).\quad}  \tag{3}
$$
The right hand terms are inflated from the residue field. The deck action uses the same scaling of $Z,z,V$. Formula (3) gives the semisimplification, without assuming a splitting of an integral extension.

In particular, in the active signed graph of C29/toric-lifts.md §1, the normalized first Frobenius digit vanishes. This forces
$$
                 \boxed{\quad [\Delta_j]=0\ \ (j=0,1,2),
             \qquad [N_{F/k}(a-b_j)]=-[\Delta]\quad}           \tag{4}
$$
in residue cube classes. For the old zero scalar digit one also needs $[\xi/c]=0$. These are necessary constraints. No exclusion of the negative chart is inferred.

## 1. Rescaling and the three singularities

Put $Y_j=\varpi^e y_j$ and use the free coordinate $H$ to set
$$
               X_i=(H-\varpi^e\sum_j m_{ij}y_j)/D_i .
$$
This solves both linear relations, since $\sum_i a_i^r/D_i$ for $r=0,1,2,3$ is $0,0,1,a_\Sigma$, respectively, by interpolation. Moreover
$m_{ij}-m_{hj}=(a_i-a_h)(b_j-a_k)$ for the remaining index $k$, and $\prod D_i=-\Delta^2$. The integral projective model is
$$
      q'y_0y_1y_2=\xi\prod_i(H-\varpi^e\sum_j m_{ij}y_j)-cZ^3.
                                                                    \tag{5}
$$
It is smooth over the integers off the three special-fibre singularities $H=Z=0,\ y_i=0$ for $i\ne j$, with $y_j=1$. This follows by the five partial derivatives on the special fibre and generic smoothness here, which holds by the given smooth branch surface.

In a henselian neighbourhood of the $j$-th point the equation is equivalent to
$$
                  xy=\xi\prod_i(H-\varpi^e m'_{ij})-cZ^3        \tag{6}
$$
with $m'_{ij}$ unramified conjugates reducing to $m_{ij}$. All these local changes keep the deck action on $Z$.

Here are details for the henselian assertion. Set $y_j=1$. For the part of the right-minus-left difference of (5) excluding $-cZ^3$, solve the two critical equations in the other two $y$'s over the henselian local parameter ring in $H$. The Hessian reduces to the hyperbolic plane with off-diagonal $-q'$. After translation by the solution the difference from its critical value $\Phi(H)$ is $A x^2+Bxy+C y^2$ in the two translated variables, with $B$ a unit and $A,C$ zero at the closed point. Solve $r(B-rA)=C$ for the small root. The two factors $x+ry$ and $Ax+(B-rA)y$ are étale parameters, and a sign can be absorbed into one.

For $H=\varpi^e h$ the two critical coordinates are divisible by $\varpi^{3e}$, directly from the equations since each derivative of the product contributes $\varpi^e$ times two factors divisible by $\varpi^e$. Equivalently one can set the two critical coordinates equal to $\varpi^{3e}$ times unknowns and divide both equations by $\varpi^{3e}$, with invertible residual Jacobian. Hence $\Phi(\varpi^e h)/(\xi\varpi^{3e})$ reduces to $\prod_i(h-m_{ij})$, with three simple roots. Hensel gives $m'_{ij}$ in the unramified field. The function $\Phi(H)$ is divisible by each $H-\varpi^e m'_{ij}$ in the corresponding unramified henselian ring, by evaluation. These are distinct prime factors, so division by their product descends to the base. The quotient reduces to $\xi$, as $\Phi(H)\equiv \xi H^3\bmod\varpi$. Extract the cube root of the quotient divided by $\xi$ and rescale $Z$ and one hyperbolic parameter, giving (6).

## 2. Local comparison by a proper conic bundle

The only nearby-cycle input is the specialization triangle for a proper family over a trait, with the vanishing term supported at the nonsmooth points and its stalk depending on the strict henselian neighbourhood. See [Illusie, *Vanishing cycles over general bases*, §§1–2](https://www.imo.universite-paris-saclay.fr/~luc.illusie/vanishing1b.pdf), for the classical triangle of SGA 7 XIII. We use only its alternating sum with $\mathbf Q_3$ coefficients. In particular two proper families with isomorphic henselian singularity germs and smooth elsewhere have the same difference of generic and special cohomology classes. This holds equivariantly for the deck action here.

For each (6), form the proper conic bundle $T_j$ over $\mathbf P^2_{H,Z,W}$ given in projective fibre coordinates by
$$
            xy=\big(\xi\prod_i(H-\varpi^e m'_{ij}W)-cZ^3\big)v^2 .
$$
Use a degree-three twist for $x$ and degree zero for $y,v$, so this equation glues. Write $\Gamma_j$ for the plane discriminant. On the special fibre the discriminant consists of the three lines indexed by $D$ through $[0:0:1]$, smooth away from that point. The conic bundle has a single nonsmooth point over the trait, in $v=W=1$ at $x=y=H=Z=0$, with precisely (6). The generic discriminant is smooth.

For a variety $B$, use $[B]=\sum_i(-1)^i[H_c^i(B)]$ on the respective geometric fibres. On each fibre the two sections $v=0$, the $x\ne0$ stratum in $v=1$ and the remaining affine line over the discriminant give
$$
                    [T_j]=(1+\mathbb L)[\mathbf P^2]+\mathbb L[\Gamma_j].
$$
For the generic discriminant scale $H,Z$ by $\varpi^e$, giving good reduction
$C_j:\ cZ^3=\xi\prod_i(H-m_{ij}W)$. Thus
$$
 [\Gamma_{j,\eta}]=1+\mathbb L-[H^1(C_j)],\qquad
 [\Gamma_{j,s}]=1+\mathbb L[D].
$$
Smooth proper base change justifies the first equality, and the second counts the common point and three affine lines. Consequently
$$
                 [Y_\eta]-[Y_s]
          =3\mathbb L^2(1-[D])-\mathbb L\sum_j[H^1(C_j)].        \tag{7}
$$
No calculation of individual local monodromy matrices has been used.

## 3. The two global fibres and the elliptic twists

On $Y_s$ the locus $H=Z=0$ is a triangle of lines with class $3\mathbb L$. On the complement project to $[H:Z]$. Off $D$ the fibre is a two-dimensional split torus, while on $D$ it is a union of three coordinate planes in affine three-space. The class calculation works equivariantly, for instance by using $H=1$ and the separate fibre $H=0$. A linear scaling on a torus coordinate preserves its compactly supported cohomology. Thus
$$
 \begin{split}
 [Y_s]&=3\mathbb L+(1+\mathbb L-[D])(\mathbb L-1)^2+
                         [D](3\mathbb L^2-3\mathbb L+1)\\
      &=1+2\mathbb L-\mathbb L^2+\mathbb L^3+[D](2\mathbb L^2-\mathbb L).
 \end{split}
$$
The smooth cubic threefold has class $1+\mathbb L+\mathbb L^2+\mathbb L^3-[H^3]$ by weak Lefschetz and duality. Substitution into (7) gives (3) with $C_j$.

Write $m_i=m_{ij}$ and $W=1$. Set
$$
 t=\frac{(H-m_0)(m_1-m_2)}{(H-m_2)(m_1-m_0)},\qquad
 V=\frac{Z}{(H-m_2)(m_1-m_0)} .
$$
These give exactly (2). Cyclic conjugation of the $m_i$ changes $(t,V)$ to $((t-1)/t,-V/t)$, an automorphism preserving $dt/V^2$. It acts by translation, since in characteristic greater than three the origin-preserving group acts faithfully on the differential. Translation induces the identity on $H^1$, so the identification of cohomology descends to the residue field, compatibly with deck action. This completes (3).

## 4. Comparison with the marked representation

The Fano incidence correspondence identifies $H^3(Y)(1)$ with $H^1(J)$ for the Albanese $J$ of the Fano surface, compatibly with automorphisms. See paper/mastergeo.tex and [Huybrechts, *The geometry of cubic hypersurfaces*, Chapter 5, Corollary 3.3](https://www.math.uni-bonn.de/people/huybrech/Notes.pdf#page=236), with comparison in characteristic zero. Dualize for the rational Tate module. Under (3) this gives two Tate characters with the cubic twist of $D$ and three elliptic terms. For the unity-coefficient elliptic curve $V^3=t(t-1)$ all the three-torsion is rational over $l$: it is $y^2=4V^3+1$, and the three-division polynomial gives $V=0$ or $V^3=-1$ with the resulting $y$'s rational since $\zeta\in l$. Its Frobenius is therefore one modulo $\lambda^2$. Also $Q\equiv1\bmod3$.

Changing the coefficient of $t(t-1)$ to $a$ changes this action by the deck root given by the Kummer character of $a$, with identical convention to the permutation of the roots $z^3=a$ in the Tate terms. This follows by using the same identification by division by $\sqrt[3]{a}$ in both cases. In the signed graph at this prime the scalar action is common, and after removing it the mixed action is also one modulo $\lambda^2$ on its principal lattice by $\alpha=\rho=0$ (C29/toric-lifts.md §1). Consequently the first digits of the five eigenvalues over the Eisenstein field must agree. The Tate term uses $a=\xi/c$, the elliptic terms $a=\xi/(c\Delta_j)$. Distinct cube roots of unity differ to depth exactly one. This forces (4), and if the common scalar digit is zero then $[\xi/c]=0$. Any initial nonunit $c$ can first be replaced by a unit by a common cubic twist for the comparison of relative digits. The assertion about an old zero digit uses unramified scalar and normalized action, which require $v(c)=0\bmod3$ by (3) for the untwisted model.

This computes necessary conditions on the negative chart of C14/tritangent.md. It does not identify the full integral gluing, and $\beta$ can act by a translation invisible on the three elliptic $H^1$'s. Passing merely to semisimplification therefore does not remove the need to study that gluing.
