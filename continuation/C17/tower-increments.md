# Pure cubic subspaces and a congruence for real Selmer corank increments

Astra, 22 December 2026. This is an extension of the [two-involution argument](towerparity.tex) and its [local calculations](cubetower.tex). It uses Theorem 2 of that paper, including the self-duality step. The lower bounds below need no condition on the cubic classes at three. The congruence applies to the negative part of the corank. It need not apply to the whole corank.

## Result

Take a rational elliptic curve $E_0$ given by $y^2=x^3+Ax+B$ with $A\equiv-1,\ B\equiv0\bmod64$ in $\mathbf Z_2$. Let $E=E_0^d$ be any quadratic twist, including the trivial one. Choose any positive rational $D$ with $v_2(D)$ odd. For a finite-dimensional $\mathbf F_3$-subspace $W$ of $\mathbf Q^\times/\mathbf Q^{\times3}$ put
$$
\begin{aligned}
 R_W&=\mathbf Q(\sqrt[3]m:[m]\in W),&
 u_0&=\sqrt{1+2/\sqrt3},& v_0&=\sqrt{2u_0/\sqrt3},\\
 F_W&=R_W(v_0,\sqrt D),&
 F_W^+&=R_W(u_0,\sqrt D),&
 \ell([m])&=v_2(m)\bmod3 .
\end{aligned}
$$
Use real cube roots and positive square roots. Write $s$ for the three-primary Selmer corank, and put
$$
 \Delta(W)=s(E/F_W)-s(E/F_W^+),\qquad
 C(W)=\begin{cases}
  0 &\ell|_W=0,\\
  3^{\dim W-1}&\ell|_W\ne0.
 \end{cases}
$$
Then $[F_W:\mathbf Q]=16\cdot3^{\dim W}$ and $[F_W:F_W^+]=2$. For **every** subspace $W'\subset W$,
$$
 \boxed{\ \Delta(W)-\Delta(W')\in
 2\big(C(W)-C(W')\big)+4\mathbf Z_{\ge0}\ }.
$$
In particular the gain of the full corank is at least $2(C(W)-C(W'))$. For every line $U$ with $\ell|_U\ne0$ the negative part gains dimension congruent to two modulo four, independently of the other directions. Finiteness of $\mathrm{Sha}(E/F_W)[3^\infty]$ suffices to replace all coranks here by ranks.

For example start with $\sqrt[3]2$ and then adjoin cube roots of **any** sequence of distinct odd primes, including 3 if desired. At the first step the gain is at least two and at every step $j\ge2$ it is at least $4\cdot3^{j-2}$. The gain in $\Delta$ over the initial field with no cube roots is $2\bmod4$ at every positive level. All of this holds simultaneously for all rational twists in the specified open set, for example for all the congruent number curves.

## Proof

Use the notation $P,K,a,b,u$ and the space $\mathcal S$ of the paper. Set $L_W=KR_W$. The rational classes stay independent over $K$ by norms, and $K$ contains the cube roots of unity. Kummer theory gives
$$
 G=\mathrm{Gal}(L_W/K)=\mathrm{Hom}(W,\mu_3).
$$
Indeed adjoining the real cube roots of a basis gives $R_W$ of degree at most $3^{\dim W}$, and the degree after adjoining $K$ proves equality and linear disjointness. Thus $P$ lifts fixing $R_W$, acting on $G$ through its action on $\mu_3$. All quadratic subfields of $L_W$ lie in $K$ since $G$ has odd order. The three quadratic subfields of $K$ have representatives $-1,3,-3$, excluding $D$. Taking the fixed field of $b$ and then also of $a$ gives $R_W(v_0)$ and $R_W(u_0)$ respectively. This proves the degree assertions.

For a rational twist parameter $e$ let
$$
 h_e(W)=\dim_{\mathbf Q_3}\mathcal S(E_0^e/L_W)^{a=-1}.
$$
Restriction and corestriction identify rational spaces over subfields with the corresponding invariants. On the $a=-1$ part, $u$ exchanges the two eigenspaces of $b$, so the contribution from $R_W(v_0)$ relative to $R_W(u_0)$ is $h_e(W)/2$. Over the quadratic extension adjoining $\sqrt D$ the plus and minus spaces identify with those for the two twists. For the minus space, use the twisting isomorphism over the extension. Its conjugate is its negative, so it carries the minus space to the invariants of the other twist. The isomorphism commutes with $a,b$ lifted to fix $\sqrt D$. Consequently
$$
             \Delta(W)=(h_d(W)+h_{dD}(W))/2 .
$$

Take one line $U=\langle[m]\rangle\subset W$. For the two twists apply Theorem 2 in $L_U/K$, which has precisely the specified action since $t$ and $b$ invert $\mu_3$. It gives
$$
 \Delta(U)-\Delta(0)\equiv 2(\delta_d+\delta_{dD})\pmod4 .
$$
Here $\delta_e$ is the starred dimension modulo two of the sum of the local norm quotients. We compute the **sum** of the two parities.

* At places over any prime other than two and three the proper-stabilizer argument of the [local lemma](cubetower.tex) applies separately for each twist. It only uses the group of the extension, tame inertia and the $P$-module structure of the local sum. The contribution is even. The archimedean places of $K$ are complex.
* At three, every rational square class has a representative among $1,-1,3,-3$ over $\mathbf Q_3$. Thus $K\otimes\mathbf Q_3$ contains a square root of $D$ fixed by $a$. Explicitly, take a rational local factor times a product of $i$ and $\sqrt3$ with exponents zero or one, diagonally across the factors of the local algebra. The same element upstairs is fixed by $\mathrm{Gal}(L_U/K)$. The isomorphism of the twists over this algebra intertwines the norm maps and the actions of $a$. Their negative local dimensions therefore agree. For each twist **on the sum over all places above three**, $u$ halves this dimension on passing to $b=1$. The starred dimensions agree as integers, even if the chosen isomorphism does not commute with $b$. This proves cancellation at three without a local splitting hypothesis.
* At two there is a single place $w$ of $K$, of ramification index eight. If $\ell([m])=0$, the extension splits there since every odd unit is a cube over $\mathbf Q_2$. Otherwise it is totally ramified of degree three, since $8v_2(m)$ is prime to three. For the twist of even dyadic valuation the local calculation in the paper applies unchanged and gives starred dimension one. In particular all its three-torsion is rational over $K_w$, no higher torsion appears in the totally ramified cubic extension, and $a$ acts by negation. For the other twist, the quadratic subfields of $K_w$ are precisely those generated by $i,\sqrt3,\sqrt{-3}$, since its local group is all of $P$. None contains a square root of a rational number of odd dyadic valuation. The three-torsion of $E_0$ is split over $K_w$, so the twist of odd valuation has no nonzero rational three-torsion there. Multiplication by three is bijective on its local points. In fact it is bijective on a sufficiently small open formal subgroup and injectivity on the full group implies injectivity, hence surjectivity, on the finite quotient. Every triple is a norm, which makes this local quotient zero.

Thus the increment on the line is two modulo four exactly when $\ell|_U\ne0$, and zero modulo four otherwise. It is nonnegative by restriction.

Finally for a subgroup $H\le G$ let $e_H$ denote its averaging idempotent over $\mathbf Q_3$. If $H_U$ annihilates $U$, then
$$
 1=e_G+\sum_{\dim U=1,\ U\subset W}(e_{H_U}-e_G).
$$
The summands are mutually orthogonal. After extending scalars each nontrivial character is trivial on exactly one hyperplane, which proves the identity. All these idempotents commute with $a,b$ since $P$ acts through scalars. On the invariants belonging to $W'$ exactly the lines in $W'$ survive along with the base summand. This decomposes the increment in $\Delta$ as the sum of the line increments outside $W'$. Each line on which $\ell$ is nonzero has a unique generator with $\ell=1$, proving the count $C$. The plus-field corank cannot decrease by restriction. If the rational Tate module of the divisible part of the top Tate–Shafarevich group vanishes, it vanishes over all the subfields by restriction as well. This proves the rank assertion.
