# C12. A direct cochain preserving the projected length-two lift under variation

The terms in [C25/moving.md](../C25/moving.md) (32) have a simultaneous primitive after the free marking of [fixed.md](fixed.md) or [hierarchy.md](hierarchy.md). The primitive below acts on the **mixed cochain itself**, so the comparison applies to all tests on the final field. It does not require knowing those tests or controlling the elementary quotient of the final field. For the construction of an initial lift the separate finite-field control in [hierarchy.md](hierarchy.md) enters at the seed stage.

## 1. Notation and the precise claim

Work over $K=k(\zeta)$ as in [relative.md](relative.md), continuing to use these letters after restriction to any moving or final field. Fix actual seed elliptic length-two cocycles $R_E$ with (15), the seed mixed upper $X=c e+\psi r$, and
$$
 P=\langle r,t\rangle,\qquad
 D=\tau I+B,\qquad \operatorname{pr}_P D e=-b_0r-\gamma t .
$$
Take any continuous mixed length-two cochain $N$ over the seed with upper $X$ and $p(R_E,N)=\eta$ pointwise. Its bottom $P$-coordinate in fixed length-two coordinates is denoted $Z$. The residual action over $K$ is trivial, so the length-two action is $1+\lambda D$, with our additive coordinates in $\mathcal O/\lambda^2=\mathbf F_3[\lambda]/\lambda^2$. The upper lifts used to define bottom coordinates are fixed in these coordinates throughout.

Use either of the two moving families above, with the common field $C$ of the parameter roots containing the characters $b_0,\psi,\gamma$. Let $I=(i,g)$ denote the free labels as in [hierarchy.md](hierarchy.md) §4, $r_I$ their parameter roots, and $h_I(u)=1-u/r_I$. In the four-input affine version use all twelve initial roots, and in the two-output version just the six. For any specialization write
$$
    \Delta\tau=\tau'-\tau,\qquad \Delta c=c'-c,\qquad
    X'=X+\Delta c\,e,\qquad D'=D+\Delta\tau I_{\rm mat}.
$$
We will give a cochain $N'$ compatible with the new actual elliptic representatives $R'_E$ and $p(R'_E,N')=\eta$, such that:

* Its differential in the bottom $P$ equals that of $N$, restricted to the new field.
* At each prescribed old place with parameter sufficiently near zero, its bottom difference from a compatible local Kummer lift equals the old difference, with the local lift continued as in (15).
* At every good new output prime split in the required fields, its extra bottom $P$-term is in the new local Kummer line tensored with $P$. At a prescribed split defect it therefore suffices to put the old $Z$ in this same line. For unramified comparisons away from the outputs all extra terms are unramified.

Thus a global cocycle $N$ with the desired local comparisons except for split defects produces a global mixed length-two **Selmer** lift once those defects are matched and the specified splitting is arranged. An everywhere admissible seed cocycle in particular needs no defect adjustment. The conclusion by itself gives neither an actual global mixed Kummer lift nor a bound on the radical.

## 2. A permutation primitive

As in [C25/moving.md](../C25/moving.md) §2, factor the scalar and first elliptic ratios, omitting rational cubes whose chosen cube roots have value one at zero. Their normalized noncube factors are exactly the $h_I$, with exponents $k_I,\ell_I\in\mathbf F_3$ incorporating the fixed units orienting the two Kummer maps. Thus
$$
 k_I\ne0,\qquad a_I=\ell_I/k_I\in\{0,\pm1\},\qquad
 \sum_{i} k_{i,g}=\sum_{i}\ell_{i,g}=0\quad\text{for each }g.       \tag{55}
$$
Indeed the two cubic factors both have degree three, and the optional third factor has degree six. Powers from scaling by $Q$, and in the smaller family from $N(w)^3$, are cubes. The $k_I,\ell_I$ are invariant under $G_K$. For the elliptic ratios $w_\pm=Y'_\pm/Y_\pm$, (16) gives $w_+/w_-=\rho^3$ with $\rho(0)=1$. Use one choice of global cube root of $w_+$, and divide it by $\rho$ for $w_-$, as in [C25/moving.md](../C25/moving.md) §3. In particular the two changes in upper labels are both $\Delta c$.

Choose cube roots $s_I^3=h_I(u)$ for the specialized point. Use their products with the omitted rational factors in choosing the global roots for the scalar and first elliptic ratios. For $\sigma\in G_K$ define
$$
 \zeta^{\xi_I(\sigma)}
      =\sigma(s_{\sigma^{-1}I})/s_I,\qquad
 \Delta\tau=\sum_I k_I\xi_I,\qquad \Delta c=\sum_I\ell_I\xi_I .
$$
The $\xi_I$ form a permutation-module cocycle. Write $b_g,\psi_g,\gamma_g$ for functions on $\operatorname{Gal}(C/k)$ with $b_{\sigma g}=b_g+b_0(\sigma)$ and likewise for $\psi,\gamma$. Such functions exist by choosing one value on each orbit of $\operatorname{Gal}(C/K)$ on the free index and extending by the rule. The same functions work after any field restriction. Put
$$
 V_I=(\psi_g+a_I b_g)r+a_I\gamma_g t,\qquad
 \boxed{\quad A(\sigma)=-\sum_I k_I V_I\xi_I(\sigma)
                  +\Delta\tau(\sigma)\psi(\sigma)r .\quad}          \tag{56}
$$
In particular for each $g$, $\sum_i k_{i,g}V_{i,g}=0$ by (55).

Use $Z'=Z+A$ for the new bottom $P$-coordinate. Choose the remaining bottom $e$-coordinate uniquely to give $p(R'_E,N')=\eta$ pointwise by [gluing.md](gluing.md) (12). This is possible since the change of the combined upper is $\Delta c\,Q$. The entire differential lies in $\lambda P$ since $R'_E,\eta$ are cocycles. For trivial scalar coefficients use $d f(\sigma,\nu)=f(\nu)-f(\sigma\nu)+f(\sigma)$. The differential of the negative sum in (56) is
$$
 \sum_I k_I(V_{\sigma I}-V_I)\xi_I(\nu)
      =(\psi\cup\Delta\tau+b_0\cup\Delta c)r
                              +(\gamma\cup\Delta c)t .
$$
The product term contributes $-(\Delta\tau\cup\psi+\psi\cup\Delta\tau)r$. Therefore
$$
 d A=(b_0\cup\Delta c-\Delta\tau\cup\psi)r
          +(\gamma\cup\Delta c)t
       =-\operatorname{pr}_P(D'\cup X'-D\cup X).
$$
The term involving $\Delta\tau\cup\Delta c$ is entirely along $e$. This proves literal equality of the old and new bottom differentials. The order of the cup with $\Delta c$ differs from the transported-section calculation in [C25/moving.md](../C25/moving.md) §3 because we used the fixed direct-coordinate section $e$ throughout. The two conventions differ by the indicated bottom product cochain in that calculation.


## 3. Old and new places

At a place where $u$ is sufficiently close to zero, let $s_{I,v}$ be the near-one local roots and write $s_I=\zeta^{p_I}s_{I,v}$ using the chosen prolongation. Then $\xi_I(\sigma)=p_{\sigma^{-1}I}-p_I$. With the root discrepancies
$$
                 j_T=\sum_I k_I p_I,\qquad j_c=\sum_I\ell_I p_I
$$
we obtain
$$
          A=-j_T\psi r+j_c(-b_0r-\gamma t)
            =\operatorname{pr}_P(-j_T X+j_c D e).                 \tag{57}
$$
Indeed $\Delta\tau=\Delta c=0$ as local characters. The continuation of any local mixed lift in (15) has exactly this projected change in the global frame. The change from the near-one scalar frame contributes $-j_T X$. The actual elliptic first divisions, using the ratio of §2 and the normalized functions of [relative.md](relative.md) §1, differ from the near-one continuation by the same translation $j_c$ on both factors. Their bottom changes from translation are $j_c(\tau+\psi),j_c(\tau-\psi)$. Use $j_c D e$ on the mixed factor to cancel their total $Q$-contraction, since $2\tau+\tau=0$. The scalar-frame term acts on the full upper in $Q^\perp$ so does not disturb that contraction. This proves (57) is precisely the change of the admissible local representative. It preserves the old projected difference, also when the seed lift $N$ itself has a nonzero old difference.

At a good new place suppose the local action splits on $C$, on the untwisted mixed lattice through $\lambda^3$, and on the old characters $c,\tau$ and the line data. Thus the first derivative and second digit on the new mixed lattice are scalars and $X=0$. Suppose only $h_I(u)$ may be noncube there. In view of the split label action, $\xi_J=[h_J]$ locally. Formula (56) gives
$$
            A=- V_I\Delta\tau,\qquad X'=a_I\Delta\tau\,e.          \tag{58}
$$
At a new place of nonzero scalar ramification the mixed local first Kummer space is $\langle\Delta\tau\rangle\otimes M_W$. A mixed local actual length-two lift with this upper exists by (15), since the rotations vanish. Its bottom $P$-component is in $\langle\Delta\tau\rangle\otimes P$. Indeed the torsion lift of $a_Ie$ has bottom component along $e$ by the scalar action through $\lambda^3$. Any other actual lift with the same upper differs at the bottom by a local first Kummer, including the changes of division representatives. Hence, since two compatible lifts with the same elliptic cochains differ only in $\lambda P$, the required test on the global $N'$ is just
$$
                     Z_v\in\langle\Delta\tau_v\rangle\otimes P.      \tag{59}
$$
At split defects enforce (59) by the choice of the local parameter. At good fresh outputs with vanishing old $Z_v$ it is automatic. For (58) at a defect use [hierarchy.md](hierarchy.md) §5. At an unintended output with distinct good reductions of the roots it holds when the prime splits also in the larger field $C^+$, by (54) and Hensel's lemma.

At remaining good places outside a fixed exceptional set, assume the seed data including $Z$ are unramified and no output root is met in primitive coordinates. When the parameter is integral, all $h_I$ are units in the unramified root fields and the extra cochain is unramified. If the parameter has a pole, all $r_I$ are units and all $h_I$ have the same valuation. Their inertia contributions cancel both in the two scalar changes and in (56), by (55) and $\sum_i k_{i,g}V_{i,g}=0$. More precisely, $\xi_I(\sigma\nu)=\xi_I(\sigma)+\xi_{\sigma^{-1}I}(\nu)$ for inertia $\nu$, with the last term independent of $I$. Thus $A$ factors through the unramified quotient. At a multiple-of-three output valuation under (58) the terms are unramified as well. The twist has good reduction after removal of a cube and the upper and lower conditions hold by the unramified Kummer criterion. In this assertion the elliptic representatives are unramified because they are actual local Kummer cocycles on a good model away from three. These arguments apply also on all additional unramified copies of old places, using (57) at the places singled out for continuation.

In particular, if $N$ was a cocycle locally admissible except at the designated split defects, $N'$ is an everywhere locally admissible cocycle under these hypotheses. It satisfies (15) globally with the actual new elliptic cochains. Taking $R_W^0=N'$ and $R_{W,v}=N'|_v$ in [projected.md](projected.md) (31) shows
$$
                                  \Phi'=0                         \tag{60}
$$
on the **whole** new projected test space. No restriction on its size or its field of definition has been used.


## 4. Once a lift exists, all further parameters in a fixed family can preserve it

Assume now that an everywhere admissible seed length-two cocycle $N$ as in §1 has been found, with $p(R_E,N)=\eta$ globally. There is a version of [fixed.md](fixed.md) using **all three** moving outputs, for which every allowed future specialization preserves this property. This version needs neither full rotation image nor prescribed elementary character control on the chosen field $C$.

Choose the general affine line of [fixed.md](fixed.md) §3 with all twelve initial roots $a_i$, and include in $C/k$ the Galois data of §3 above, the seed cochain $N$, all initial roots, and cube roots of all nonzero differences $a_i^{-1}-a_{i'}^{-1}$. This choice is made **before** choosing a nonzero primitive element $\alpha$ for $C/k$. Put $q(u)=\prod_g(u-g\alpha)$, $P(u)=d^3u$, $Q(u)=q(u)$, and mark $r_{i,g}=g\alpha+d^3v_{i,g}$ as in §4 of [hierarchy.md](hierarchy.md). At $d=0$ the equation after canceling $d^3$ has the simple root
$$
                  v_{i,g}(0)=\frac{g\alpha}{a_i q'(g\alpha)} .
$$
Indeed the equation is $g\alpha+d^3v=a_i v\prod_{h\ne g}(g\alpha-h\alpha+d^3v)$. The same étale and free-index argument applies.

For each $I$ it is sufficient that the following **weighted** products, with integer representatives of the indicated exponents, be cubes in the marked field $C k_*$:
$$
 \prod_{J\ne I}(1-r_I/r_J)^{k_J(V_J-V_I)},
             \qquad
 \prod_{J\ne I}(1-r_I/r_J)^{\ell_J-a_I k_J}.                         \tag{61}
$$
The first product is interpreted coordinatewise. To impose these equations, replace every factor with equal second index by its quotient by $d^3$. For $I=(i,g)$, $J=(i',h)$ the initial values of the resulting units are
$$
      1-g\alpha/h\alpha\quad (g\ne h),\qquad
      (a_{i'}^{-1}-a_i^{-1})/q'(g\alpha)\quad(g=h).
$$
For fixed $h$ the sum of each indicated set of exponents over $i'$ is zero modulo three by (55), also when omitting $I$ since its exponent would have been zero. Thus all cross-index factors contribute cubes at $d=0$, and the common derivative denominator cancels modulo cubes within the equal-index product. The remaining differences are cubes by the original choice of $C$. This proves that each normalized product has a cube root in $C$ at the degeneration. Impose these roots independently by restriction of scalars from $C$, an étale extension at that point. No Galois-equivariance of the chosen $V_I$ as a list of constants is necessary. Move by [fixed.md](fixed.md) §2 into the open of nonzero $d$, retaining (61) since all canceled powers are cubes.

Now every good new output prime splits in $C$ by freeness of the marked index. At a prime meeting $r_I$, reduction and (61) give
$$
 \Delta c-a_I\Delta\tau=0,\qquad
 A+V_I\Delta\tau=-\sum_{J\ne I} k_J(V_J-V_I)\xi_J=0.
$$
They hold since all factors with $J\ne I$ remain units congruent to their values at $r_I$, and the place is away from three. Thus (58) still holds without individual cube conditions. The old $Z$ vanishes at every such prime by the choice of $C$. At fixed old places keep the parameter sufficiently near zero as in (57), enlarging that finite set to include all bad reductions of the new polynomials and all nonunit constants. The good unramified argument of §3 applies everywhere else.

Consequently the bounded-additional-support and determinant constructions of [fixed.md](fixed.md) §§4–7 apply to this single family, preserving (60) and the global compatible Selmer lift throughout. The initial fixed field change can be chosen of arbitrarily large prime degree split at every specified place. This establishes stability of the projected length-two condition under these variations. The determinant bound still permits a nontrivial mixed radical and a nonzero discrepancy for an actual global mixed point, as distinct from a length-two Selmer lift.
