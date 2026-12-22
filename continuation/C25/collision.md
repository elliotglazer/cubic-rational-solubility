# C25. Removing the extra seed pairing by a simultaneous zero of the three outputs

Work in the first row of (71) of [second.md](second.md), normalized as in [incidence.md](incidence.md), with the same marked seed and full rotations. Write $N=X+\lambda Z$ for the compatible mixed second Selmer class, $X=ce+\psi r$, and use $L e=r$, $Lr=-e+t$, $Lt=-r$. Assume $LX$ is first Selmer. We prove that if
$$
               A_2+C_2\ne0\quad\text{on }\ker(b,\psi,\gamma),          \tag{134}
$$
then **one can set $\Phi_N(LX)=0$** while retaining compatibility, both actual elliptic points, and the required good probes of the old seed. The cost is one additional change of constants of prime degree different from three and a specialization. This step uses no prime-value conjecture and no Sha hypothesis. It is an alteration of the seed, before the terminal switch.

Here $\Phi_N$ is the third lifting obstruction against a first Selmer test as in [cross-partners.md](cross-partners.md). For any global cohomological lift of $N$ to length three, subtract local actual third lifts and pair the resulting bottom errors with the test by $\beta$ and local invariants, summing over the positive field. The local definition and independence are the usual ones of [C12/tower.md](../C12/tower.md) §3. A global cohomological lift exists since the constant bottom obstruction in degree two vanishes everywhere locally. We use $K=k(\zeta_3)$, $\lambda=\sigma^2-\sigma$, and identify $\mathbf F_3$ cup products with Brauer classes over $K$ using a fixed primitive cube root. Compatible orientation changes only affect the overall nonzero factor in the computation.

## 1. A place whose third action is visible

Put $B_\gamma=\left(\begin{smallmatrix}0&0&-1\\0&1&0\\-1&0&0\end{smallmatrix}\right)$. Choose $g,h\in G_K$ such that
$$
     (b,\psi,\gamma)(g)=(0,0,1),\qquad (b,\psi,\gamma)(h)=0,\qquad
                  (A_2+C_2)(h)\ne0 .
$$
Take $c,\tau$ zero on both. The preseed data can include the fixed mixed second action, using the scalar slope probes to adjust $c,\tau$ independently while keeping that fixed action. The off-block sum in (134) is the restriction, up to sign, of the scalar-independent additive reading in [cross-partners.md](cross-partners.md) §1.

Let $q=[g,h]=ghg^{-1}h^{-1}$. The old mixed action $\rho$ is trivial on $q$ through level three. At the next level its $r,e$ coefficient is
$$
         \big((\rho(q)-1)/\lambda^3\big)_{re}\bmod\lambda
           =[B_\gamma,J_h]_{re}=A_2(h)+C_2(h)\ne0 .                \tag{135}
$$
Indeed the $g$ action begins with $\lambda B_\gamma$, that of $h$ with $\lambda^2 J_h$, and the scalar part of $J_h$ drops out. Both $g,h$ kill $X$ and the two elliptic first labels, so the three second torsor cocycles restrict to additive bottom characters on their generated subgroup. Thus $q$ kills them. It kills the two elliptic actions through level three since each is rank one over the scalar ring. It also fixes the line data given by the rotations and $\mu_9$.

Choose a sufficiently large good split place $p$ of $k$ with this Frobenius on the finite data at one specified positive completion. Protect all old places separately. Over the chosen completion let
$$
        R=\big((\rho-1)/\lambda^3\big)\bmod\lambda,\qquad K_r=R_{re}.
$$
Then $K_r$ is unramified and nonzero. This condition at a good split place, together with the indicated splitting of the old data and $\mu_9$, is all we will need from (134).

## 2. A split line with a simultaneous zero modulo $p$

Use the plus chart (3) of [C12/result.md](../C12/result.md) with seed at $z=0$. Choose the affine input line **after** $p$. At the split completion, after rescaling the two components of each of the inputs by units, the three outputs are constant units times
$$
       F\sim q_1^3-q_2^3,\qquad G\sim s_1^3-s_2^3,\qquad
                    H\sim(s_1q_2)^3-(s_2q_1)^3 .
$$
These simultaneous normalizations follow by normalizing the two component ratios of $U,V$ separately. Their fixed coefficients have cube ratios because $b=\psi=0$ locally. All seed components and outputs are units by excluding finitely many places before choosing $p$.

First keep $q_2,s_2$ constant. Take $q_1(1)/q_2$ and $s_1(1)/s_2$ congruent to cube roots of unity, with nonzero independent first-order differences of their cubes from one. Choose these differences so that
$$
        v_p(F(1))=v_p(G(1))=v_p(H(1))=1,\qquad
                 \frac{F(1)/G(1)}{F(0)/G(0)}\in k_p^{\times3}.        \tag{136}
$$
In fact after fixing the second nonzero difference the ratio for the first is prescribed up to a residue cube, and just one choice is forbidden by the $H$ condition. The field is large and the cube test lifts by Hensel. Both $F,G$ have three simple finite unit roots. Each of the three linear factors $s_1q_2-\zeta^i s_2q_1$ of $H$ has nonzero constant term. Avoid vanishing slopes by perturbation inside these open conditions. Now give $q_2,s_2$ sufficiently small generic nonzero slopes. Each factor of $H$ becomes quadratic and retains a simple local root, so its other root is local as well. We retain all conditions on $F,G$. Approximation and the nonempty open of [C12/fixed.md](../C12/fixed.md) §3 give a global line with all twelve roots simple, distinct, finite, nonzero and split at $p$, satisfying (136).

For a root $a$ let $a^\flat$ denote the slope of $c$ relative to the scalar first action $\tau$ there. By (7) of that note the slopes are opposite units on $F,G$ and zero on $H$. At $z=1$ the scalar ratio $f(z)=\prod_a(1-z/a)$ has order three, hence unramified cube class. The actual scalar $F H/G^2$ is a unit. Moreover $c(1)=0$ by (136) and $c(0)=0$. In particular $X(1)=LX(1)=0$ at $p$.

## 3. The attached tail and the collision multiplicity

Use [height.md](height.md) §§2,4–7 with $m=2$, the twelve-root line just chosen and precisely the splitting data of §7 there. All of its field $C$ splits at $p$. We can include the fixed mixed action through level three, the fixed scalar labels killed by $q$ used in (134), and $\mu_9$. Choose a primitive $\alpha\in C$ with distinct nonzero residues in the completions over $p$. This is possible by approximation since the degree bound for $C$ is independent of $p$ (even the full permutation group of the twelve roots is bounded). Write $Q(u)=\prod_g(u-g\alpha)$. The map $z=d u/Q(u)$ has its branches marked by pairs $(a,g)$. Use the moving step of height.md §5, splitting the new prime-degree field $k_*$ at $p$ and the protected places, and taking $d\ne0$ as close to zero as needed on the prescribed local copies of the pointed neighborhood. Write $K_*=Kk_*$. Each branch field over $K_*$ contains $C$.

On a copy over $p$ select the identity tail $u=\alpha+d v$. The solution $u_*$ of $z=1$ there has $v(0)=\alpha/Q'(\alpha)$. The root $r_{a,1}$ above $a$ on that tail has $v(0)=\alpha/(a Q'(\alpha))$. These initial values are distinct since $a\ne1$. For sufficiently small $d$ all roots are units and
$$
  v_p(1-u_*/r_{a,1})=v_p(d)+v_p(1-1/a),\qquad
  v_p(1-u_*/r_{a,g})=0\quad(g\ne1).
$$
Consequently
$$
        \sum_{a,g}(a^\flat)^2 v_p(1-u_*/r_{a,g})
          =6v_p(d)+v_p(F(1)/F(0))+v_p(G(1)/G(0))\equiv2\bmod3 .     \tag{137}
$$

The mixed second class at $u_*$ is locally unramified. Indeed the ordinary point $z=1$ of the special tail is away from the branch and node. There the descended torsor is given by the linear combination of the two **actual** elliptic second Kummers of height.md §7, over the split completion of $C$. Both are unramified by good reduction and (136). The finite étale torsor and the twisted coefficients on the unbranched ordinary neighborhood preserve this local assertion for sufficiently small $d$ by Hensel continuity. Both arithmetic orbits of tails use these elliptic lifts, so this holds on the other positive completion too. This argument uses no assertion of good integral reduction for the colliding branch sections. It is a statement about varying $d$ at one ordinary point in characteristic zero. The upper and the test are zero there. The $p$-identity holds by construction of the quotient in height.md; in this sentence $p$ denotes the lower comparison map. If needed, average the signed second lift, retaining this unramified property on both copies.

## 4. A third lift and its branch characters

Over $K_*$ take the projective parameter line with the indicated finite branches removed. At the complete field of a branch, with residue field $E$ containing $C$, the second torsor on the scalar cover has a point by the marked split fibre and Hensel's lemma. Since the old action is split through level three, the same cyclic calculation as in height.md §6 applies over this complete field. Thus $N$ is a second Kummer of a first torsion point. In particular it lifts to a third Kummer locally. The obstruction to a global third lift has zero residues, and constant part zero by specializing at zero to the seed. As in [C12/extended.md](../C12/extended.md) §1, pull back along a degree-three map
$$
                             u=v-\xi^2 v^3
$$
to kill the Chern class summand. Fix $\xi\in k_*^\times$ sufficiently small on all copies at $p$, avoiding ramification over the old roots. Locally each inverse cubic above a root $r$ splits into three distinct roots, since $y-y^3=\xi r$ has simple solutions near $0,1,-1$ in the variable $y=\xi v$. The nearby solution $v_*$ above $u_*$ with $v_*\sim u_*$ is integral. The normalized factors above $r$ multiply to $1-u/r$, and their slopes coincide. Thus (137) holds for the final normalized factors $h_i=1-v/\theta_i$ with slopes $a_i$:
$$
                           \sum_i a_i^2 v_p(h_i(v_*))=2
                          \quad\text{in }\mathbf F_3.               \tag{138}
$$
All final branch fields still contain $C$. This degree-three change of the *variable* is not a change of the field of constants.

Take a global third cohomological lift $N_3$ on the new open, matching a given seed lift at zero by adding a constant bottom class. The first action is $D=\tau I+B$, with $\tau$ the total scalar label including the seed. The second representative can be chosen as the reduction of the third, and one may adjust by coboundaries to match the specified second cocycle. In particular at the complete branch $\theta_i$ with residue $E_i$ one has
$$
                   X=a_i\tau e,\qquad LX=a_i\tau r.
$$
Here all the old rotations vanish. The equality for $X$ as characters follows also from the cyclic factorization above and the inertia slope.

Subtract the third Kummer of the local first torsion point used to obtain $N$, matching representatives at second level. The difference is a bottom character. Remove its inertia by a multiple of $\tau$ in the bottom, a coboundary at length three since the old action through that length is trivial and the first action is scalar. Write the remaining inflated character as $d_i\in H^1(E_i,M)$ and its $r$ coordinate as $d_{i,r}$. Equivalently fix a lattice lift of the first torsion point and compute its cocycle by dividing through level three. Changing that lift by $\lambda^2$ times a vector changes only the bottom by a multiple of $\tau$. A different lift agreeing as a second cocycle has precisely this freedom modulo $\lambda^3$, because a generator of tame inertia acts by a primitive scalar. This describes the regularization without any splitting assumption on the old action at level four.

At a good fresh boundary specialization the local contribution to $\Phi_N(LX)$ is therefore, up to the same nonzero factor at every place, the local invariant of
$$
                         a_i d_{i,r}\cup [h_i(v)].                   \tag{139}
$$
Here and below the brackets use a fixed Kummer orientation. Indeed the regularized character contributes in the bottom against $a_i\tau r$, with $\beta(r,r)=-1$, and $\tau$ is a fixed nonzero multiple of $[h_i]$ plus an unramified class. The indicated comparison specializes outside a finite exceptional set: after subtracting the torsion representative over the branch field the difference character is étale at the branch once its inertia has been removed. Spread over the integers outside finitely many primes and use the residue point at a good incidence. At a prime where scalar order is a multiple of three the invariant is zero. An incidence has a unique root at a degree-one completion outside the discriminant and resultant primes. Other factors are units there.

## 5. The Brauer calculation at the collision

Over the chosen completion at $p$ all final roots are rational. Use $c,\tau$ for the functions on the positive parameter line there. All rotations are zero as characters. Through $\lambda^3$ the action is purely scalar, with
$$
               \sigma^\tau\equiv1+\lambda\tau+\lambda^2\tau^2/2
                       \pmod{\lambda^3}.
$$
Write $Z_e,Z_r$ for second digits, $W_r$ for the third digit in the $r$ coordinate of $N_3$. The upper $r$ coordinate is zero, so its remaining two digits have exponent three and no carry. The cocycle identities are
$$
         dZ_e=-\tau\cup c,\qquad dZ_r=0,\qquad dW_r=-\tau\cup Z_r .
$$
With $Z_r c$ denoting the pointwise product, use the class
$$
              \mathcal B=W_r\cup c+Z_e\cup Z_r+\tau\cup(Z_r c).       \tag{140}
$$
It is closed because $d(Z_r c)=-Z_r\cup c-c\cup Z_r$. At zero and at $v_*$, $c=0$ and $Z_e,Z_r$ are unramified. Thus $\mathcal B$ specializes to zero at both places on the line.

At the complete branch $i$, for some constants $m,z,n\in\mathbf F_3$ depending on the branch, the torsion comparison in §4 gives
$$
 \begin{aligned}
      c&=a_i\tau, & Z_e&=a_i\tau^2/2+m\tau,& Z_r&=z\tau,\\
      W_r&=a_i K_r+z\tau^2/2+n\tau+d_{i,r}.
 \end{aligned}                                                       \tag{141}
$$
Indeed use the first torsion point represented by $(a_i e+\lambda m e+\lambda z r+\cdots)/\lambda$ in the rational Tate space modulo the lattice. Its third division uses the denominator $\lambda^4$. The old action starts in degree three, so its only contribution to the third $r$ digit is $a_i K_r$, as defined in §1. All contributions from the leading $t$ coordinate are zero since that coordinate of the upper vanishes.

Substitution in (140) gives, in cohomology,
$$
               \mathcal B|_i=(a_i^2 K_r+a_i d_{i,r})\cup\tau .
$$
Indeed $\tau\cup\tau$ is exact. The remaining term is $a_i z(\tau^2\cup\tau+\tau\cup\tau^2)$. It is a closed class inflated from the cyclic group of order three, whose degree-two group is generated by the connecting class for $\mathbf Z/9\to\mathbf Z/3$. The character $\tau$ lifts to $\mathbf Z/9$ by Kummer theory since this local field contains $\mu_9$, so that term vanishes.

The orientation $\kappa\ne0$ with $\tau-\kappa[h_i]$ unramified at the branch is independent of $i$ by the common scalar exponent in (7). Consequently
$$
              \mathcal B-\kappa\sum_i
                 (a_i^2 K_r+a_i d_{i,r})\cup[h_i]
$$
is unramified on the entire affine line. It is constant by the Brauer group of the affine line and zero at $v=0$. Evaluation at $v_*$ and (138) now give
$$
   \sum_i a_i\operatorname{inv}_p(d_{i,r}\cup[h_i(v_*)])
             =-2\operatorname{inv}_p(K_r\cup[\pi_p])\ne0              \tag{142}
$$
for a uniformizer $\pi_p$. Importantly, the $d_{i,r}$ need **not** be unramified at $p$. The full symbols on the left are required here.

## 6. Global consequence

Include in a finite set $S$ all old protected places, all places over $p$, all primes of bad integral extension and of ramification of the finite characters, and all denominators, nonunit constants, discriminants and resultants needed for the normalized factors. Choose the parameter integral outside $S$, sufficiently close to zero at $S$ except on selected copies of $p$, and close to $v_*$ on those copies. The field $k_*$ splits $p$, so we can use zero, one or two of its copies. Finite approximation by $S$-integers realizes the prescriptions, avoiding the deleted points. At the selected copies the actual elliptic points, unramified mixed second and vanishing $LX$ have already been checked. All other local conditions follow from height.md §6, or from near-zero continuation. In particular at a fresh branch the test $a_i\tau r$ is a first torsion Kummer. Both actual elliptic points and the exact lower quotient are preserved, and any fixed listed old probes are retained.

Apply reciprocity to $d_{i,r}\cup[1-v/\theta_i]$ over each root field, taking one representative of each orbit over $K_*$. The slopes are constant in each orbit. The sum outside $S$ of (139) is the negative of the sum on the selected copies of $p$, since at all other protected places the normalized factors are near one. On the split copies the terms range over all roots individually. At the two positive completions above one selected base copy the right sides of (142) agree. Indeed the $r,e$ entry of the third action has positive character sign under conjugation, using $\lambda\mapsto-\lambda$ and the basis signs $+,-$ on $r,e$. The uniformizer Kummer character has negative sign, canceled by the sign of the identification with $\mu_3$ in the invariant. Thus the pair contributes twice the same nonzero value. This also follows directly by signed averaging.

At the selected copies both the old and new tests vanish, so there is no separate local error there. At the other protected places the old contributions are unchanged by continuity, with the global sum multiplied by the field degree. Thus relative to the restricted seed each selected copy changes $\Phi_N(LX)$ by the same nonzero element of $\mathbf F_3$. Choose the number of copies to set it to zero.

In particular (129) of [cross-partners.md](cross-partners.md) can be dropped under (128), including $A_2=C_2\ne0$. Together with [axis-partners.md](axis-partners.md) and [defect-partner.md](defect-partner.md) this gives conditional stopping in the first commuting row whenever $(D_2,A_2+C_2)\ne(0,0)$ on the rotation kernel, with the common geometric hypotheses, compatible seed and probe hypotheses of those notes. Stopping still uses their one-polynomial prime-value conjecture, at most twice successively, and finite mixed three-primary Sha on the terminal twist. The collision itself uses neither. No claim here removes the remaining off-block vanishing or the terminal conjectures.
