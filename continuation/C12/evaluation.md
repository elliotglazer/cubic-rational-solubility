# C12. Computing the last lower obstruction by curve evaluations

This is an independent continuation of [gluing.md](gluing.md), equations (10)–(13). Use the fixed final $K=k(\zeta)$. For the explicit Picard equations assume the two degree-three axes give principally polarized elliptic factors and the mixed principally polarized factor $W$ is geometrically Eisenstein-simple, hence an ordered Picard Jacobian over $K$ with its deck action. This geometric implication is the argument of paper/picardrestriction.tex, subsection “The five branch points.” It works over $K$: the permutation of the four labels and the Torelli sign are both detected on the constant first kernel. Normalizing three labels removes the projective coordinate ambiguity, and the remaining deck twist is a scalar. One may instead assume this model and its markings directly. The reduction uses no Sha finiteness.

## 1. A bounded comparison field

Suppose given actual points $P_+,P_-,P_W$ over $K$ realizing $X$ of (10). Let $F/K$ be the elementary abelian extension cut out by
$$
                 D_0=\langle v_1,v_2,\gamma,\tau,c\rangle .
$$
It has degree at most $3^5$. This is an auxiliary field for calculating a character, **not** an extension over which to prove the mark Kummer and then descend by transfer. Over $F$ the original residual representation, $\eta$, $X$, both elliptic torsion digits and the column $D_W e$ are respectively trivial or zero. Thus all $\lambda$-divisions $\widehat P_i$ of the three points are $F$-rational. For $d=(\eta-pR)/z$ with $R$ any length-two lift via the actual fixed points, equation (12) gives
$$
 d|_F=-\big(\kappa_F(\widehat P_+)+\kappa_F(\widehat P_-)
                           + e\cdot\kappa_F(\widehat P_W)\big),        \tag{21}
$$
where elliptic coordinates use the two generators $e_\pm$, and $\kappa_F$ denotes first Kummer. The right side is independent of choices of divisions because the two digits vanish and $D_W e=0$ with $D_W$ self-adjoint. The elementary character identity
$$
                           d|_F=0\ \Longleftrightarrow\ d\in D_0      \tag{22}
$$
is exact. As $D_0\subset\mathcal D$, this implies the last line of (13). If more actual Kummer projections than $D_0$ are known, adjoin the matching cube roots as well to test the enlarged subspace. The test with just $D_0$ is sufficient and need not be necessary for (13).

## 2. The three curve models

The $e$ direction has norm one. By the residual labeling in paper/picardrestriction.tex, take
$$
 W=\operatorname{Jac}(C),\qquad
 C:\quad Y^3=a(T-x)(T-y)T(T-1),\qquad e=P_x-P_y ,
$$
where $P_i$ are ramification points, with the orientation of $e$ fixed. On the elliptic factors use $E_A:y(y+A)=x_E^3$, with $A$ including the chosen twist and with generators $(0,0)-(O)$ in the same orientations as $Q$. Orientations can equivalently be handled by inverting the appropriate evaluations. For a degree-zero divisor $D$ the projection of $\kappa(D)$ on the chosen vector is represented, up to a common nonzero factor, by evaluation of
$$
          U=(T-x)/(T-y)\quad\text{on }C,\qquad U=y\quad\text{on }E_A .
$$
Indeed $\operatorname{div}(U)=3E$ for the indicated representative $E$ of each vector. The argument of paper/scalarzero.tex, Lemma scalarzero:opposition, applies to any degree-zero divisor $D$: use a three-division $D'$ and a function of divisor $3D'-D$. By Weil reciprocity the ratio of the conjugate cube roots of $U(D)$ is the three-Weil pairing with $E$ of the three-division cocycle. Since $\lambda^2=-3$, this is the residual first pairing with $E$. The uniform factor is common by using the same polarized Weil pairing and $\lambda$ throughout, normalizing the three residual norms to one as above. This is important for the product in (25).

On $C$ put $V_0=Y(U-1)^2$. Then
$$
  V_0^3=A_0\,U(U-B)(U-C_0)(U-1)^2,\quad
  B=x/y,\quad C_0=(x-1)/(y-1),\quad A_0=a(y-x)^2 y(y-1).
$$
Over $F$, all of $A_0,B,C_0$ are cubes. Indeed the first evaluation above on the torsion classes $P_0-P_\infty,P_1-P_\infty,P_y-P_\infty$ gives respectively these last two ratios and the leading coefficient $A_0$ at $P_y$. Here $U(P_\infty)=1$ and $V_0/U^2$ is a uniformizer at $P_y$ with $U$ of leading coefficient $A_0$. Using the leading coefficient at an overlapping point computes the same class modulo cubes: move the divisor by a principal divisor canceling the overlap and apply the tame-symbol form of Weil reciprocity. All exponents from $\operatorname{div} U$ are multiples of three, and $-1$ is a cube. These evaluations vanish modulo cubes by $D_W e=0$ and symmetry. On $E_A$ evaluation on $(0,-A)-(O)$ gives $-A$, since the leading coefficient at $O$ is one. This too is a cube by vanishing of the elliptic digit.

Choose roots $b^3=B,\ c_1^3=C_0$, divide $V_0$ by a cube root of $A_0$ to get $V$, and on the elliptic model use $b^3=-A,\ V=x_E$. Both curves now have the common shape
$$
 V^3=f(U),\qquad
 \begin{array}{c|cc}
   & f(U)&g(R)\\ \hline
 C&U(U-b^3)(U-c_1^3)(U-1)^2 &R(R-b)(R-c_1)(R-1)^2\\
 E_A&U(U-b^3)&R(R-b).
 \end{array}
$$
Thus $\prod_{i=0}^2g(\zeta^i R)=f(U)$ for $R^3=U$.


## 3. One explicit norm function

Let $\sigma$ on the curve be the deck operator inducing the chosen $\lambda=\sigma^2-\sigma$ by pushforward, so the pullback on functions sends $V$ to $\omega V$ for $\omega\in\{\zeta,\zeta^2\}$. Write $\sigma G$ for this pullback. On the auxiliary curve adjoining $R^3=U$, extend $\sigma$ fixing $R$, and let $\rho$ multiply $R$ by $\omega$ and fix $V$. Set
$$
 A_1=g(R)/V,\qquad
 h=1+A_1^{-1}+\rho^2 A_1,\qquad
                     G=N_\rho(h)=h\,\rho h\,\rho^2 h.                \tag{23}
$$
This gives a rational function on the original curve over $F$. It is nonzero: $1,V,V^{-1}$ are independent over $F(R)$ since $f(R^3)$ has a simple zero at $b$. We have $N_\rho A_1=1$ and $\rho h=A_1 h$. Consequently
$$
             \rho(\sigma h/h)=\omega^{-1}(\sigma h/h),\qquad
             \frac{\sigma G}{G}=\frac{(R\sigma h/h)^3}{U},
                       \qquad R\sigma h/h\in F(U,V).                 \tag{24}
$$

The divisor of $G$ is divisible by three. The cover $R^3=U$ is geometrically connected because $E$ is a nonzero class, and étale since all orders of $U$ are multiples of three. Away from $R=0,\infty,b,c_1,1$ and their deck conjugates the orders of $A_1$ vanish. At $R=0,\infty$ the orders of $g(R)$ and $V$ coincide. Above each remaining branch value $U=b^3,c_1^3,1$, the orders of $g(R)$ are multiples of three because $R$ minus the corresponding chosen root has order three there. Thus over every geometric point downstairs the orders of $A_1$ at the three points upstairs are **congruent modulo three**. From $\rho h=A_1h$ the three orders of $h$ there form an arithmetic progression modulo three. They sum to zero modulo three, as required. The elliptic proof uses only the branch values present in its row of the table.

It follows by Weil reciprocity that $G(D)\bmod F^{\times3}$ depends only on the rational divisor class of $D$. Representatives can be moved away from zeros and poles, or leading coefficients can be used. The curves have rational base points, so these evaluations apply to all rational points of their Jacobians. By (24),
$$
         [G(\lambda\widehat D)]
           =[(\sigma^2G/\sigma G)(\widehat D)]
           =-[U(\widehat D)]
$$
in additive notation for the cube-class group. Thus the last scalar obstruction has the following explicit test on the **undivided** points, with the functions (23) chosen for each curve:
$$
 \boxed{\quad d\in D_0\quad\Longleftrightarrow\quad
         G_+(P_+)\,G_-(P_-)\,G_W(P_W)\in F^{\times3}.\quad}           \tag{25}
$$
Use degree-zero divisors for all three evaluations, with the orientations specified above. The proof is (21)–(24), and requires no choice of actual global second divisions in the computation. Different choices of the displayed cube roots give the same test by (21). Where $U$ is individually a cube and the evaluation avoids the deleted sets, the formula simplifies further because $G=A_1^2(\rho A_1)h^3$. At such a point its class is $[g(\omega R)/g(R)]$. In particular this simplification is available for the numerators of generic elliptic point evaluations over $F$; the subtraction at the origin must still be included.

## 4. Scope

This does not produce the mixed point. It supplies a direct check once a mixed divisor is known, and an explicit additional cube condition when searching for one. It applies to the fixed labels of (10); for the generalized labels $X+aQ$ in (13), first enlarge $F$ to kill $a$ as well and compare with the corresponding enlarged known Kummer subspace only when $a$ belongs to it.


The exact finite-field audit in [evaltest.py](evaltest.py) covers ten primes and both deck orientations. It verifies the equality (24), the next quotient modulo cubes, and the simplified point evaluation. Counts away from zero denominators were 990 split and 2,376 irreducible $R^3-U$ tests on elliptic models, and 3,180 split and 6,555 irreducible tests on Picard models. It also checks independence on changing the constant root choices on differences of points with equal first labels. These tests check rational function identities and cube classes, not global existence of a divisor.
