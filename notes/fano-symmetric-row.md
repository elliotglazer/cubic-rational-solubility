# The fixed row for a symmetric second digit

Working proof, 21 December 2026. This treats the fixed-entry problem at the end of fano-middle-interpolation.md §9, under the geometric and local hypotheses there. It does not require surjectivity of the first digit on the middle. It does not by itself settle the rank inequalities for a diagonal second digit. All cup products below are inhomogeneous group cochain products. Pointwise products are indicated separately.

## 1. Coordinates and claim

Use the full rotation group $V=\mathbf F_3^3$ and independent sign. Write $a:G_k\to V$ for the rotation characters. Use the hyperbolic coordinates of fano-grid-neighbor.md, with
$$
 \beta(E,E)=\text{dot product},\quad\beta(h,z)=-1,\quad
                u=\lambda h,\quad v=\lambda^{-1}z,\quad \beta'(u,v)=1 .
$$
The first-neighbor residue is $E\oplus\chi u\oplus\chi v$. We have changed the overall normalization from one with $\beta'(u,v)=-1$ so that the middle coordinates have norm one. On sign-positive elements, with the letter $c$ for the scalar digit on $z$, write
$$
 f'u=-a+c u,\quad f'v=B a+c v+\theta u,\quad
 f'e=Ae+(B a\cdot e)u-(a\cdot e)v .                            \tag{1}
$$
Here $B$ is a fixed **symmetric** matrix, allowed to be zero. This is exactly the specialization $b|_{G_L}=0$, $b=B a$ in the cited note. On twisting, $A=A_0+tI$ and $c=c_0+t$, where $t$ now denotes the scalar Kummer cocycle with the usual normalization $\zeta^{-t}=1+\lambda t-\lambda^2t^2\bmod\lambda^3$. In particular $A_0,c_0$ are one-cocycles on the absolute group with coefficient sign $\chi$.

Set $N=\operatorname{diag}(-1,1,0)$ and use the geometric line for which the original mark is
$$
        \eta=(N a,q_N(a)z),\qquad q_X(a)(g)=a_g^tX a_g .
$$
Thus $\eta$ has no pole. Use the old tangent places and select the scalar twist and a scalar cocycle $d$ with values in $\mathbf F_3\chi$ as below. The aim is the neighboring class
$$
             x=(Na,d u,0v)
$$
lifted from $(\eta,d u)$ on $D^\vee[\lambda]$ in the notation of fano-neighbor.md. For any $s\in\mathbf F_3$ and any diagonal matrix $D_0$ set
$$
          X=D_0-sBN,\qquad y=(Xa,b u,s d v).
$$
Here $b$ is an arbitrary one-cocycle with negative sign. We will obtain
$$
                 C_{J'}(x,y)=0\quad\text{whenever } y
                         \text{ is locally Kummer}.               \tag{2}
$$
This includes all diagonal hidden classes with zero $v$-coordinate. It also includes the fixed partner with $v$-coordinate equal to $d$. Indeed the three ramified axial tests $Xa_q=-b(\tau_q)a_q+s d(\tau_q) B a_q$ give the asserted formula for $X$ because $d(\tau_q)=-N_i$ on axis $i$ with normalized inertia.

## 2. The extra constant character

Write the action on the normalized neighbor Tate lattice as in fano-neighbor §1. For the action on the column $u$ divide out the residual sign, writing
$$
   \chi(g)^{-1}g u
   =u+\lambda(-a_g+c_g u)+\lambda^2(\alpha_E(g)+\alpha(g)u+\alpha_v(g)v)
       \pmod{\lambda^3}.
$$
All displayed arguments at digit one and two are reduced modulo three. Signed lifting of elements of $\mathbf F_3$ to integers may be used, since digit-one carries then vanish modulo $\lambda^3$. Multiplication, including the sign of $\lambda$, gives
$$
  \partial\alpha=(B a)\cdot\cup a-c\cup c.
$$
Here $\partial$ denotes the differential and the letter $d$ stays reserved for the marked scalar. For example the $u$ coefficient in the cross term of a product is $-(Ba_g)\cdot a_{g'}+c_g\chi(g)c_{g'}$. Since $\partial q_B(a)=(B a)\cdot\cup a$ and $\partial(c^2)=c\cup c$, the function
$$
                   \delta=\alpha+c^2-q_B(a)                         \tag{3}
$$
is an **ordinary additive character of $G_k$**. It does not change upon twisting. Indeed $\alpha=\alpha_0+t c_0-t^2$ and the cross coefficient in $c^2$ is $2=-1$. All products in (3) are pointwise.

## 3. The global primitive

Use $K=k(\zeta)$ throughout the computation of cup products and local lifts. All cochains below with sign $\chi$ are identified with $\mu_3$ by this choice of $\zeta$. For global Cassels–Tate values one can restrict to $K$ and divide by two. The formulas for the primitive are already valid over $k$ with the indicated signs. Work in the length-two module $J'^\chi[3]$, writing the kernel coordinate with a prefactor $\lambda$ and the quotient coordinate as an ordinary residue. A global cochain lifting $x$ is
$$
          n=(Na,d u,0)+\lambda q_N(a)v .
$$
The differential in the kernel coordinates is
$$
        \partial n=\big(A\cup Na-a\cup d,\quad
                   (Ba)\cdot\cup Na+c\cup d,\quad 0\big).          \tag{4}
$$
The last coordinate is zero because $\partial q_N(a)=a\cdot\cup Na$. In particular pairing this differential with $y$ uses no $b$.

Choose on the original number field a constant continuous two-cochain $R_X$ with differential $(A_0\cup Na)\cdot\cup Xa$, using vanishing of degree-three cohomology with these coefficients. Make the choices linearly in $X$. A primitive of $\beta'(\partial n\cup y)$ is
$$
 \mathcal R=R_X-t\cup q_{NX}(a)+q_{D_0}(a)\cup d
               -a\cdot\cup(d\,Xa)-s\,c\cup d^2 .                 \tag{5}
$$
Here $d\,Xa$ and $d^2$ are pointwise. Indeed $NX$ is symmetric, $X+sB^t N=D_0$, and $\partial(d\,Xa)=-d\cup Xa-Xa\cup d$. Taking the differential gives exactly (4) paired with $y$.

## 4. Tangent lift and specialization

Over a local field with a chosen tangent line on $W_t$ or over the generic direction field at the parameter $t=F(w)$ of fano-ambient §§4–5, set
$$
       Q=\operatorname{alb}(L_0-L_{P,w}),\qquad \partial Q=\eta .
$$
Choose a geometric lift $\widetilde Q$ through $\hat p:D^\vee\to J$ in the notation of fano-middle-interpolation. Because $\lambda:D^\vee\to D^{\vee\chi}$ factors through $\hat p$ and the subsequent map $J\to D^{\vee\chi}$ kills the whole $Z^\perp$, we have $\partial\widetilde Q\in D^\vee[\lambda]$. By the splitting in fano-neighbor this is exactly
$$
                       (\eta,d_Q u).
$$
Its last coordinate is a class in $H^1(\chi)$. Over $K$ its cocycle is independent of the choice of lift. We prescribe $d=d_Q$ at this place. Dividing $\widetilde Q$ once by $\lambda$ inside the opposite grade of $D^\vee$, taking the differential and mapping by $\hat\nu$ gives a local Kummer lift $n_Q$ of $x$. Passing from $D^\vee$ to $J'$ sends $z$ to $\lambda v$. Hence its kernel $v$-coordinate is exactly $q_N(a)$, so $n-n_Q$ has zero $v$-coordinate. Define the two-cocycle
$$
                       \mathcal B=\mathcal R-\beta'((n-n_Q)\cup y).
                                                                  \tag{6}
$$
It has no dependence at all on $b$, which may be set to zero in the generic construction. Where an actual local $y$ exists in the Kummer condition, its invariant is precisely the local term for the primary pairing, up to the common sign. This is the cochain formula for the exact sequence in §3 with its Kummer conditions.

For clarity, in constructing (6) over the generic direction field choose one lift and one division. Changing the division alters (6) by a coboundary. Changing the lift by a multiple of $u$ alters the correction term by that multiple of the cup pairing with the Kummer of $u$, which by (1) reads
$$
                   -a\cdot\cup Xa+s\,c\cup d.                    \tag{7}
$$
At a specialization having a locally Kummer $y$ this has invariant zero by local isotropy. We do not assume (7) is a generic coboundary. Its residue vanishes in the line calculation below. A change of the root of $t$ alters the length-two identification by $1+\lambda b_0$ for a scalar constant $b_0$. Its effect in (6) is zero in cohomology because $\beta'(x\cup y)=\partial(q_{NX}(a)+s d^2)$. Changes of tangent vector scale and translation are accommodated by the standard identification from fano-ambient.

The generic cochains and their identities spread over a common dense open, by using the finite covers for the torsion and divisions and a finite common quotient for the constant cochains. At old places choose points of that open. Formula (6) specialized there gives the same class as the local formula whenever the local $y$ exists. At places where $s=0$ and $D_0$ is diagonal, even (7) is a coboundary identically.

## 5. The residue at a line

Use a henselian discrete valuation of the direction field above a codimension-one point of the surface. Normalize the direction vector as in fano-ambient. If $F(w)$ is a unit, the cochains can all be taken unramified. Otherwise the tangent line reduces to a line of the surface, necessarily defined over the residue field. After adjoining the cube root identifying the threefold, $Q$ reduces to the difference $m$ between the distinguished line and that line. We can use $m$ in place of $Q$ in the cochain calculation. Indeed $Q-m$ is rational for the twisted action, reduces to zero and therefore has a unique isogenous lift reducing to zero at each stage. This lift is equivariant. Write
$$
                       m=r h+w_0+jz,\qquad w_0\in E.
$$
The rotation image of this decomposition group is either zero or a single axis $i$. In the latter case $(g-1)m=\eta(g)$ implies
$$
                  r=-N_i,\qquad (w_0)_i=0 .
$$
In either case $a\cdot w_0=0$ there. The lift of $m$ through $\hat p$ can be represented in the torus for $D^\vee$ by
$$
                 \lambda^{-2}r u+\lambda^{-1}(w_0+j z).
$$
Its differential has last coordinate $d_Q=r c$. Thus (7) is a coboundary on this group, since $a$ ranges on at most one axis. Dividing the displayed lift by $\lambda$ once more and taking the differential gives the two remaining correction coordinates of $n_Q-n$:
$$
             \big(r\alpha_E+A w_0,\quad r\alpha+(B a)\cdot w_0\big).
                                                                  \tag{8}
$$
Here the $j z$ term contributes nothing because its image after this division is $j v/\lambda$, a constant on the sign-positive group. To compute the residue of (6), one may work over the sign-split field. In the finite quotient on which these cochains depend, all data except $t$ are unramified after using (8), and the scalar inertia commutes with the unramified quotient. For a uniformizer twist take the alternating difference of the cochain entries on $(\tau,\sigma)$ and $(\sigma,\tau)$, with $t(\tau)=1$ on inertia and $t(\sigma)=0$ on a lift of the residue element. For valuation $m_0$ multiply the answer by $m_0$ modulo three. If $3\mid m_0$ the entire calculation is unramified.

Explicitly put $C=c_0(\sigma)$, $a=a_\sigma$ and $\xi=Xa$. The last four terms in (5), after $R_X$, give
$$
       r a\cdot\xi -r q_{D_0}(a) +0 -s r^2 C^2+s r^2 C.
$$
The correction (8) gives
$$
        w_0\cdot\xi -s r^2 C-s r^2\alpha_0(\sigma)-s r(Ba)\cdot w_0.
$$
These follow from $\alpha_E=\alpha_{E,0}-t a$ and $\alpha=\alpha_0+t c_0-t^2$. Now $\xi=D_0a+s r B a$, so the $w_0$ terms cancel, and $r a\cdot\xi-r q_{D_0}(a)=s r^2 q_B(a)$. The final formula is
$$
                 \operatorname{res}(\mathcal B)
                    =-s r^2\operatorname{ord}(F(w))\,\delta.       \tag{9}
$$
The residue convention is the one for which $t\cup \gamma$ has residue $\operatorname{ord}(F(w))\gamma$ for an unramified ordinary character $\gamma$. Reversing the convention reverses both formulas.

The identical calculation holds at a fresh good number-field prime of nonzero twist valuation modulo cubes, with a fixed line and a difference $m$ in place of the tangent argument. All constant cochains are unramified there. At an inert prime make the computation after the unramified sign extension and divide the invariant by two. Since an ordinary additive character reads twice its value on the square of Frobenius, the same normalized formula results. At a line-identity prime we may use any $r$ for which $d=r c$ locally, taking $m=r h$. It need not be a geometric difference since the local computation only requires $\partial m=\eta=0$ there.

## 6. Aligning the old scalar coordinates

For any linear form $\gamma$ on $V$ put $r_i=-N_i$ and write $R=\operatorname{diag}(r_i)$ here only. The following generic cup difference over the direction field is unramified above every divisor of the surface:
$$
                d_Q\cup\gamma(a)-t\cup\gamma(R a).               \tag{10}
$$
Indeed at a line it is unramified by $d_Q=r_i c$ on axis $i$, and if the line image is zero both characters vanish. Elsewhere all terms are unramified. Corestricting to the original surface and using purity gives a Brauer class. The same procedure may be applied to (6) for $s=0$ by (9). If $\delta=\gamma_0(a)$ factors through the rotations, one more family of unramified expressions is
$$
                    \mathcal B+s\,t\cup\gamma_0(R^2 a).           \tag{11}
$$
All these families are finite. Enlarge the old set over the original field for them and their constant cochains before choosing the quadratic extension in fano-ambient §5, and keep the sign field disjoint. If a generic expression was constructed over the sign field, corestrict from the compositum with that field, using both sign places and dividing by two. Local root choices and the lift ambiguity are harmless for (10). For (11) this use of corestriction is for the actual rows under test, so the specialization caveat in §4 applies.

Orthogonality of the old points and use of both directions now imply
$$
      \sum_{\rm old}\operatorname{inv}(d_Q\cup\gamma(a))
       =\sum_{\rm old}\operatorname{inv}(t\cup\gamma(R a)).       \tag{12}
$$
Here places are on the quadratic extension used for the tangent directions. We retain the same notation for the ground field after that change. If desired use a further disjoint quadratic extension to split the sign at all old places and copy the old data. All sums simply acquire a common degree factor. In the case $s=0$ the old sum of (6) is zero. In the case of (11) the old sum of the corrected expression is zero whenever the local $y$ exists. At unprotected places the corestricted Brauer classes have zero evaluation by the choice of the old set.

We may prescribe the resulting old local cube classes of both $t$ and $d$ **simultaneously**. Fix the scalar base prime $p_0$ split in the line and sign fields, and also split on $\delta$, with twist valuation one, and prescribe $d=0$ there. This place may simply be included in the old set of ray conditions after the tangent calculation. It contributes zero to (12). For (6) use $m=0$ there. Let $\Gamma$ be the vector space of ordinary characters unramified away from this enlarged old set, with values in $\mathbf F_3$. It contains the characters of $a$ and $\delta$. A prescribed list of valuations outside the old set can be realized with these old cube classes if and only if its total Frobenius functional on $\Gamma$ cancels the old local functional. This is the elementary idèle-class criterion in fano-ambient §5.

Take fresh inert primes whose Frobenius on the lines is a nonzero vector on one of the axes, giving each prescribed nonzero twist valuation $b_q$ and prescribing valuation $r_i b_q$ for $d$ there. The two requirements on the sum of Frobenius functionals $F_i$ for each axis are
$$
            \sum_i F_i=T,\qquad \sum_i r_i F_i=D_* .              \tag{13}
$$
Here $T,D_*$ are the negatives of the old local functionals for the two scalar classes, in the same normalization as (9). Each $F_i$ has restriction to the rotation characters supported on coordinate $i$. On these characters (13) is precisely (12). On a complement, since the $r_i$ run through all of $\mathbf F_3$, one may choose **arbitrarily** the third functional $\sum_i r_i^2 F_i$ in addition to (13), by the invertibility of the three-by-three Vandermonde matrix. Every required $F_i$ is achievable. Each is a sum of evaluations with nonzero axis $i$ component, because an evaluation with zero restriction to rotations is a difference of two evaluations with the same nonzero axis component. The sign is independent of the elementary abelian three-quotient, so Chebotarev realizes each one with negative sign at a separate fresh prime. Add canceling inverse pairs to have all three axes if necessary.

The resulting global $d$ has exactly $d=r_i c$ locally at each new axis prime, because at an inert place away from three there are no nonzero unramified scalar classes with coefficient sign $\chi$. Thus $x$ is locally Kummer there by §5. Everywhere else outside the old set both classes are unramified with good reduction.

## 7. The remaining moment and later switches

When $\delta$ lies in the rotation span, (11), (9) and global reciprocity for $t\cup\gamma_0(R^2a)$ give the vanishing of the sum of (6) immediately. In fact the corrected expression has zero local invariant at every fresh prime. If $\delta$ is independent of the rotations, let $\Theta$ be the sum of (6) at the old places for $s=1,D_0=0$. For this numerical definition choose local lifts arbitrarily and use the restriction to the sign-split fields with the degree normalization of §6. Even if the second argument fails to be locally Kummer this defines a number by the displayed cocycle formula. For an actual locally Kummer partner the choices are immaterial in the **combined** expression. Formula (6) is linear in $s,D_0$ when the lifts are fixed. The $s=0$ part of the old sum is zero by (9) and the comparison in §6. Hence the old sum is $s\Theta$. Use $\delta$ as a member of the complementary basis in (13) and impose
$$
                       \sum_i r_i^2 F_i(\delta)=\Theta.
$$
Formula (9) gives exactly (2). The sign of $\Theta$ in this prescription uses the convention of (9). At unused good places use unramified local lifts, so all invariants there vanish.

Here are sufficient conditions for preserving the conclusion through the treatment of mobile classes.

* Keep all prescribed old data. At additional inert axial primes use inverse pairs in the full quotient including $\delta$, and add to $d$ the new scalar twist multiplied by $r_i$ on pairs of axis $i$. Each such twist can be chosen separately with zero old class. All its unramified values at other inert primes are zero locally. The total of (9) on each pair is zero.
* At additional inert line-identity primes set $d=0$ locally. This is automatic for the unchanged $d$, so the sum remains unchanged. Such a place can serve as the gauge in fano-middle-interpolation. The marked class has zero residue there. Since $N$ has distinct diagonal entries, $d$ is nonzero on the sign field by the three axes.
* Use only line-split, sign-split primes also split on $\delta$ for additional scalar operations. Maintain the marked class in the form $(Na,d u,0)$ and its full protected local values, while permitting new scalar values of $d$ at these sites. The local Kummer graph on the $u$-line there is scalar with digit $c$, so $d=r c$ locally for some $r$. Formula (9) is zero regardless of $r$.

For the split operations with $b|_{G_L}=0$ one may implement the third requirement by enlarging the common linear field to $L(\delta)$. This does not diminish the original middle first-digit space: its characters on $G_L$ have negative sign, while $\delta$ is positive. More explicitly, passing from $G_L$ to the extra kernel loses a dimension of the middle readings only if a nonzero linear functional on them is proportional to $\delta$, contradicted by conjugation by the negative sign. To keep the hidden inflation test unchanged, when $\delta$ is independent include one negative prime of line-identity with nonzero $\delta$ during the inert preparation, using its inverse partner. The $E$ coordinate of a would-be hidden positive class has form $X a+e\delta$. At this negative prime the off-diagonal columns from $u,v$ to $E$ vanish, hence the unramified $E$ coordinate is zero, forcing $e=0$. For a hidden negative class the same line-identity test kills any extra $\delta$ coefficient on the scalar plane. In the neutral terminal operation over the sign field, commutators automatically kill the ordinary character $\delta$, as does the inertia used for the scalar gauge.

In these split operations the on-paper zero-output condition needs to preserve the actual chosen local values of the marked scalar, rather than just the dimension of its possible lifts. In particular if using the pure $E$ operations of fano-middle-interpolation §3 with $b|_{G_L}=0$, the $u$-line is stable over $L(\delta)$, and the effective growth and observation have zero old correction on that line. The unchanged $E$ part of the marked class is inflated, so at the new primes it is zero. The continuation from the physical source equations therefore changes only the $u$ component, and keeps all protected values. This is sufficient for §7. If a different operation changes the old scalar values or admits split sites with nonzero $\delta$ and uncontrolled $d$, a fresh argument for (2) would be needed.
