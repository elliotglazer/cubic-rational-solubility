## General valuation-two parameters

We now allow any rational $a$ in the non-elementary valuation-two case of V, with the signed tangent comparison as above. Retain the degree and sign assumptions on $k$ and require ramification indices above three prime to three. Put
$$
                 \omega=\frac{3-a}{3+a},\qquad
                 \Sigma_\pm=\{\mathfrak p\text{ of } k:
                                    \ \pm v_{\mathfrak p}(\omega)>0\}.
$$
The two sets omit three since $\omega$ is a three-adic unit. The distinction of the signs permits the following somewhat stronger form of the result.

**Theorem.** Suppose that, separately for each of $\Sigma_+$ and $\Sigma_-$, one can choose $i_\pm\in\mathbf F_3$ for which
$$
                v_{\mathfrak p}(w)\equiv i_\pm v_{\mathfrak p}(U)
                        \pmod3
                \qquad (\mathfrak p\in\Sigma_\pm).
$$
Then the actual line mark is not Kummer over $L$. The hypothesis holds whenever each set contains at most one place. It also holds if all those places have $x$ of negative valuation. In particular, for every such $a$ there are infinitely many degree-seven specializations with the three nontorsion points of the tangent note and with the actual line mark impossible.

**Proof.** We check the support assertions of the preceding proof with the general set of primes. The two-layer comparison, the nonzero wild invariant and the Cardano formula for $Q_0$ were independent of the numerical choice of $a$. At a tame place with $3\nmid v(D)$ the same two-unit-root argument forces $s=0$. Indeed at odd primes the only mixed unit and nonunit roots would require $a\equiv\pm3$, where $D$ is a unit. For negative valuation of $a$ divide both roots by $(a/3)^3$. At two a rational unit $a$ has $v_2(D)=3$, and the other cases already have the two units after scaling.

If also $\Theta$ is not a cube here, then the prime is odd with $v(a)=0$, $v(H)>0$. As before the six zeros and poles of the parameter equation are disjoint in residue, and $3\nmid v(p)$, so $T\sim D^2$. Thus the Weil invariant is zero, as are the three ordinary cups.

We are left with $3\mid v(D)$. Whenever $3\mid v(T)$ the Weil invariant is zero and $s$ is unramified. Whenever $3\nmid v(T)$ and $s\ne0$, we have $d=0$ and $s\in\langle\tau\rangle$, by the distinct orders of $T,D$ modulo three. Also $\Theta$ must be a cube at such a ramified scalar, by the norm identity and the factorization $D=\Theta(1+\Theta)(a-3\ell)^3$. In detail, the only possible nonzero valuations of $\Theta$ at odd primes occur above $H$ with $a$ a unit, and are then divisible by three here. At two the numerator and denominator have equal order. A noncube class of $\Theta$ would therefore define an unramified cubic extension, and the norm identity would force $3\mid v(T)$.

### The ordinary odd primes

At an odd prime different from three assume first that $a$ is a unit. Write $C_x=A_0A_1A_2/(x^2-1)$. If $v(H)>0$, the six zeros and poles of $C_x$ are disjoint in residue as before. If $v(H)=0$ and $v(a^2-9)=0$, the earlier proof at an ordinary prime applies verbatim, including the possibility that all three $A_i$ coalesce at a prime of $a^2+3$. In both situations, when $3\mid v(T)$ all three ordinary cups are zero. The case $v(a^2-9)>0$ with unramified scalar is reserved for the final slope calculation.

When $3\nmid v(T)$, the residue of $x$ is a root of $H_a$ disjoint from $0,\pm1,\pm3$ and the zeros of $A_i$. This holds also if $a\equiv\pm3$, since the reduced zeros of the $A_i$ then lie among the poles. In all cases $W$ is a cube by the residue identity in the preceding proof. If $v(H)=0$ then $U\sim D$ in residue, giving a cube whenever $s\ne0$. The same hypothesis gives $d=0$ even when $s=0$ because $p^2v^3\equiv-216$. If $v(H)>0$ then $U\equiv-8$ and the triple-root calculation above applies. Indeed $a\equiv3\ell$ gives $x\equiv\ell$, so $u^{-1}$ has positive order and $q_1/q_2$ reduces to $\zeta^2$. For $a\equiv-3\ell$ both ratios are inverted. These are precisely ordinary contributions to $\mathcal P$ with $m=\pm\kappa(w)$ as before.

If $v(a)<0$, then $D\sim2$, $\Theta\sim1$, and the forms divided by $a$ have distinct affine roots $0,\pm3$, as in the calculation at five. For $3\mid v(T)$ all three ordinary readings have orders divisible by three. In the other case we may assume $s\ne0$, since $\theta=0$ and the Weil cup otherwise vanishes. Thus $D\sim2$ is a cube. The reduced $H_a/a$ again has roots $0,\pm3$. The first reading $U$ reduces to $-2$ or $16$. For $W$ the representatives at $3,-3$ from the calculation at five reduce respectively to $27,-1/27$, and at zero the original expression reduces to $-1$. Hence both are cubes. The same formula $m=\pm\kappa(w)$ holds by the normalized root calculation.

### Small parameters and the prime two

At odd primes with $v(a)>0$, and at two with $v_2(a)\ne0$, let $e'=v(1-\omega)>0$. We have
$$
                   e'\equiv v(D)\equiv0\pmod3,\quad
                   D\sim3(1-\omega),\qquad \Theta\sim1 .
$$
Indeed $D=(3+a)^3(1-\omega^3)$ and $1+\omega+\omega^2$ reduces to three. For small $a$ this also follows from $D\sim 2a$ and $1-\omega\sim 2a/3$. At two the factor three is a cube. As in the dyadic argument $Q_0$ has good formal reduction to the identity, because the order of its scaled first coordinate is $-2e'/3$. Thus the Weil invariant vanishes outright.

The displayed $w$ formulas for $U,W,C_x$ are unchanged, and the general scalar reads
$$
 T\sim -4D^2a^2
        \big(2a-3(a+9)w-3(a-9)w^2+2aw^3\big).
$$
When $v_2(a)<0$ divide the parenthesis by $a$ and put the factor $a$ into the outer coefficient. In every case the constant and cubic terms have order $e'$, the two middle coefficients are units and their sum has positive order, and the outer factor has class $D$. In the odd case the coefficient of $w$ reduces to $-27$, a cube. These assertions follow directly by reducing the displayed formula, with the outer factor understood after dropping the indicated cubes and incorporating a unit sign. Hence if $w,1-w$ are units then $T$ has order divisible by three and $W$ is a unit.

The rotation obeys $\sigma w=(w-1)/w\sim Uw$, $\sigma U\sim U$ and $\sigma W\sim D^2W$. Here $D$ kills $s$ by elliptic isotropy. It suffices therefore to check the three ordinary cups after a rotation. After rotating to $j_0=v(w)>0$ we have $U\sim w$ and $W\sim D^2$. For $j_0<e'$ we have $T\sim Dw$. For $j_0=e'$ and $3\nmid v(T)$, cancellation forces $w\sim D$. For $j_0>e'$, $T\sim D^2$ and $v(W)=e'-j_0$ forces $3\mid j_0$. These are exactly the cases already analyzed, proving vanishing of all three ordinary cups. At $v=0$ use the same statements by direct evaluation of $U_0,W_0$ or continuity.

There remains the prime two with $a$ a rational unit. Then $D$ is a cube and the place belongs to one of the two sets $\Sigma_\pm$. For $3\nmid v(T)$ the normalized parenthesis in the scalar formula divided by $2a$ reduces to one of
$$
                     1+w+w^3,\qquad 1+w^2+w^3 .
$$
Indeed among $(a+9)/2,(a-9)/2$ precisely one is odd. Its residue roots lie in the field of eight elements and avoid $0,1$. Thus $w,U,W$ are cubes in this case. For $W$ one may first replace $a,x$ by $-a,-x$ to put $\omega$ in the maximal ideal. The point $Q_0$ has unramified two-layer Kummer over the original sign completion, with trivial action on both digits because $D$ is a cube. The residue degree above that completion is a multiple of three here. Hence the two-layer class restricts to zero, giving zero Weil invariant as well.

### Finishing the two slope sums

The remaining places are precisely those in $\Sigma_\pm$ with $3\mid v(T)$. The proof at seven applies whenever $v(\omega)>0$, at any tame residue characteristic. The proof at thirteen is its inverse. Thus $v(W)\equiv\pm v(U)\bmod3$, with $s$ unramified. The ordinary reciprocity sums for $U,W$ now show separately that the totals for $U$ at the two slopes are zero, since the places with ramified $T$ there have all three readings of order divisible by three. The stated hypothesis then shows that the totals for $w$ are zero too. Here orders over $k$ can be used over $L$ as well since extension simply multiplies the two orders by the same index. The remainder of the proof by the global Weil cup is unchanged.

The one-place assertion follows from $U\sim w(1-w)$, which implies $3\mid v(w)$ whenever $3\mid v(U)$. For the infinite family impose sufficiently negative valuation of $f$ at three and every rational prime supporting $\omega$. As above one may choose each order so that the root valuation is strictly negative with denominator seven. Repeat the simple-root prescription and use a further varying prime for distinctness. This gives the asserted applications.
