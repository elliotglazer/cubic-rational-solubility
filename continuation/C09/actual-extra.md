### Allowing arbitrary ramification at two and at 103

We now treat the other places above the same two primes, those of absolute ramification index $e$ divisible by three. Here $3\mid v(D)$. The conclusions needed at these places are that the two ordinary cups with $U,W$ have zero invariant and the Weil invariant is zero except for possible contributions over $103$ counted in $\mathcal P$ below.

First take the prime over two. We have $D\sim2$, while $\Theta$ is a cube. The point $Q_0$ reduces to the identity after scaling $D$ by a cube to a unit. In fact its scaled first coordinate has order $-2e/3$. Multiplication by three is invertible on the formal group, so $Z_0$ is locally trivial and the Weil invariant is zero.

We show directly that the three ordinary cups of $s$ with $U,W,w$ vanish at this dyadic place. When $3\mid v(T)$ the character $s$ is unramified. When $3\nmid v(T)$ and $s\ne0$, the two elliptic first lines force $s\in\langle\tau\rangle$ and $d=0$ since $v(D)$ is divisible by three. Hence in either case $\kappa(D)\cup s$ has zero invariant. The case $v=0$ has $T\sim D^2$ and $U,W,w$ of orders divisible by three, so assume the parameter $v$ is nonzero.

Write $\omega=7/13$. The identities
$$
\begin{split}
 p^2v^3&=(a+3)^3
 \frac{(1-\omega w)(\omega+(1-\omega)w)(w-1+\omega)}{w(1-w)},\\
 W&=\frac{w-1+\omega}{w(\omega+(1-\omega)w)},\qquad
 U\sim w(1-w),\\
 T&\sim 2(2-33w+27w^2+2w^3)
\end{split}
$$
follow from the definitions. If $w,1-w$ are both units then all three readings have order zero, and $v(T)$ is divisible by three since the last parenthesis reduces to $w(1+w)$. Otherwise rotate so that $w$ has positive order $j_0$. Indeed the rotation acts by $w\mapsto(w-1)/w$, changing $w$ by the class of $U$, $W$ by the class of $D^2$, and fixing the classes of $T,U$.

Now $U\sim w$ and $W\sim D^2$ by the first two equations, since $\omega$ reduces to one. If $j_0<e$ then $T\sim2w$, proving vanishing of all three cups in both cases for $s$. If $j_0=e$ then $w$ is unramified as a class, and when $3\nmid v(T)$ cancellation in the last equation forces $w/2$ to reduce to one. Thus in this latter case $w\sim D$, as required. Finally if $j_0>e$ then $T\sim D^2$. The order of $W$ is $e-j_0$, so $3\mid j_0$ and the claim follows.

At a place over $103$ with $3\mid e$, the six zeros and poles of the parameter equation are still distinct in residue. When $3\mid v(T)$ the same elementary unramified argument as for the ordinary primes below applies to all three readings. Suppose $3\nmid v(T)$. Then $x$ reduces to the triple root of $H_a$ modulo the prime, which is $\ell$ or $-\ell$. This residue avoids $0,\pm1,\pm3$ and the zeros of $A_i$. We have $U\equiv-8$, and substitution for $a$ from $H_a(x)=0$ in residue gives $W\equiv((x+3)/(x-3))^3$. Thus both are cubes. The identity
$$
             p^2v^3+216=(9-a^2)H_a(x)/(x^2-1)
$$
gives $p^2v^3\equiv-216$, so $D\sim p$ is a cube as well.

In this last case include the place in the set $\mathcal P$ of the next calculation. The two summands in
$$
             2H_a(x)=(a-3\ell)(x+\ell)^3+(a+3\ell)(x-\ell)^3
$$
have orders divisible by three. Since the order of their sum is not, they must have equal order and cancel to strictly greater order. Therefore $u_* = -(x+\ell)/(x-\ell)$ has $u_*^3/\Theta$ reducing to one. Choose $u^3=\Theta$ with $u/u_*$ reducing to one. One of $u_*,u_*^{-1}$ has positive order. The rational ratio $(\zeta u+\zeta^2)/(\zeta^2u+\zeta)$ is a unit with the same residue at $u$ as at $u_*$. This gives exactly the comparison to $-w$ used below.
