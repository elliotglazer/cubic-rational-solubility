# A test of the actual line mark at $a=9/10$

This note strengthens [the mixed-divisor obstruction](mixed-obstruction.md) on a set of arithmetic specializations of the [degree-seven tangent construction](tangent.md). It uses the line lattice from V2, the tangent comparison checked in C16, and the projection of a putative genuine mark from C16, \texttt{tangent-rank.md}. No parity or finiteness hypothesis is used.

**Theorem.** Take $a=9/10$. Let $k$ be a number field of degree prime to three over $\mathbf Q$, without $\zeta$, and put $L=k(\zeta)$. Assume that

* every ramification index over three is prime to three,
* there is just one place of $k$ over each of $7,13$.

Then at no good specialization of the degree-seven tangent curve over $k$ is the actual marked line class of V2 a Kummer class over $L$. This includes $k=\mathbf Q$. There are infinitely many degree-seven specializations of the type giving the three nontorsion points in the tangent construction to which the theorem applies.

The cubic being tested has the rational point $(206,20,-927,-927)$ in the Hesse form. The assertion concerns realizing its particular line class on this family of twists. The point shows why this is a restriction on the method.

## Notation and the second elliptic difference

Use the notation of the mixed-divisor note, with
$$
 H=a^2+27,\quad D=2aH,\quad \Theta=\frac{a+3\ell}{a-3\ell},\qquad
 \ell^2=-3,\quad \zeta=(-1+\ell)/2 .
$$
In particular
$$
\begin{gathered}
 A_0=ax+3,\quad A_1=(a+3)x-3(a-1),\quad A_2=(3-a)x-3(a+1),\\
 H_a(x)=ax(x^2-9)+27(x^2-1),\qquad p=(a^2-9)^3/D^2,\\
 p^2 v^3=A_0A_1A_2/(x^2-1),\qquad T\sim D^2 a^2 H_a(x),\\
 U=2(x^2-1),\quad w=(x-1)/(x+1),\qquad W=A_2/(A_1w).
\end{gathered}
$$
Here $\sim$ denotes equality modulo cubes. The good open has all displayed readings defined and nonzero and $x^2+3\ne0$. The specialization $v=0,\ x=-3/a$ is allowed by the good extension of all point classes.

Use $\kappa$ for the Kummer character over $L$, with $\mu_3$ identified by $\zeta$. Write $d,\tau,\theta$ for the fixed signed characters of $D,T,\Theta$, with $d,\tau$ using the same sign. The additive scalar $s$ below is a character with values in $\mathbf F_3$ defined over $k$ and restricted to $L$. All local pairings with a cube class use this identification. A common nonzero factor in a displayed pairing will be immaterial.

If the line mark is genuine, so is the difference from the genuine tangent Kummer. By the horizontal comparison this difference has literal first representative
$$
             C=c_b b+c_z z,\qquad
             c_z=\pm\kappa(W)\pmod{\langle\tau,d\rangle}.
$$
Here $b,z$ are the basis vectors on the original lattice. One may work with a signed lift over $k$, since the image in $H^1(k,J)[3]$ vanishes after a quadratic extension and hence before it. Take a genuine three-layer lift of $C$. The projection $f$ of V2 has zero first representative on $b,z$. Shortening its image by $\lambda$ gives a genuine two-layer Kummer on
$$
         Y=E(T)\times E(T/D)\times E(T)\times F_T
$$
with additive upper $s(e_1+e_2+e)+r(t-\beta_1)$. Write the lower entries on the first elliptic, second elliptic and second surface axis as $A,A',E$ respectively. Then
$$
        \partial A=-\tau\cup s,\qquad
        \partial A'=-(\tau-d)\cup s,\qquad
        A+A'+E=c_z .
$$
Indeed the upper lifts to $\lambda h$ and $\lambda b^*$ on the original lattice and makes no first contribution after the return map. The three indicated lower axes all reduce to $z$. These statements just use $gf=\lambda^2$ and the two lattice bases of V2. This is the projection argument of C16 without using independence of $D,T$.

The global two-layer cochain
$$
                           Z=(s,A-A')
$$
is therefore a cocycle on $E(D)[\lambda^2]$, since its lower differential is $-d\cup s$. Use the standard compatible elliptic generators in all three models. A second, actual two-layer Kummer on $E(D)$ comes from the point
$$
                      Q_0=(-H,-H(a-3\ell)).
$$
The product of its two ordinate factors is $-H^3$, and its ordinate has class $\Theta$. Write this Kummer as $Z_0=(\pm\theta,m)$. Global reciprocity applies to the three-Weil cup of $Z$ and $Z_0$. When $s=0$ locally this cup is, up to a fixed nonzero factor, the Hilbert symbol of $\Theta$ with $A-A'$. When $\theta=0$ it is the cup of $m$ with $s$, again up to a fixed nonzero factor. These follow from the cross entries of the alternating Weil form on the two digits, with the lower line self-orthogonal. Whenever both cocycles are unramified their local invariant is zero.

## At three the total is nonzero

At every place over three the local scalar is $T\sim D^2$. Indeed the parameter $t=-p^2 v^3/(Dq)$ from the depth calculation of the mixed-divisor note cannot be a nonzero unit when the ramification index is prime to three. The two elliptic first conditions on $s$ and the two surface conditions on $(r,s)$ therefore give
$$
                           s=0,\qquad r\in\langle d\rangle .
$$
For detail, the surface projections are $K(1/T),K(TD)$ by V5. The common image of $K(T)$ and $K(T/D)=K(1/T)$ is just their torsion line since $T$ has valuation nonzero modulo three. One may also see this over the field containing $\zeta$ by using the unit grades. If the absolute ramification index is $e$ and residue degree is $f$, the valuation line together with the $ef/2$ independent unit readings of grades congruent to the valuation of $T$ modulo three below $3e/2$ exhaust $K(T)$ by local duality. For $1/T$ the grades are disjoint. The space $K(TD)=K(1)$ contains only units, giving the asserted zero for $s$.

Thus $A'$ is a genuine first reading on $E(T/D)$ and pairs trivially with $\theta$. In the surface lift subtract a multiple of the $t$ torsion lift to erase $r$. Its lower on $e$ is a multiple of $\theta$ by V2, and the resulting first reading on $e$ belongs to $K(1)$. Hence $E$ pairs trivially with $\theta$ by the mixed-divisor note. Both $d$ and $\tau$ also pair trivially with $\theta$. It follows that the sum of the local invariants of the Weil cup over three is, up to a fixed nonzero factor,
$$
              \sum_{\nu\mid 3}\langle\Theta,W\rangle_\nu\ne0 .
$$
This is exactly the wild sum already proved there.

## The tame support

Throughout this section valuations are integral. If $D,T$ have valuation divisible by three, both layers of the elliptic cocycles used to form $Z,Z_0$ are unramified. This follows from good reduction after scaling, since the elliptic discriminant is a unit away from three for a unit parameter. In particular the invariant is zero at all these places.

### The two primes where the original class ramifies

The only tame primes with $3\nmid v(D)$ are over $2$ and $103$. First take the places whose ramification indices are prime to three. At either one $s=0$. Indeed if exactly one of $T,T/D$ has valuation divisible by three then the two respective first images are the unramified and a ramified line. Each first image at a parameter of nonzero valuation modulo three is its torsion line, by comparing valuations in $Y(Y+B)=X^3$. In the remaining case $v(T)\equiv-v(D)\bmod3$. Now the second surface reading is unramified. After a common cube scaling the two roots $r_i$ are units with $v(r_1-r_2)\equiv v(D)\bmod3$, using the scale $(a/3)^3$ at two. For an ordinary point on the curve over any residue extension, unequal orders $v(z-r_i)$ force $z$ to be a unit, the smaller order to be $v(r_1-r_2)$ and the sum to be $v(T)$ modulo three. Hence the difference is divisible by three. Taking norms of divisor representatives moved off the exceptional points proves the claim. The first elliptic line is ramified, so again $s=0$.

At two $\Theta$ is a cube. At $103$ it is a signed power of $D$ modulo cubes and $T\sim D^2$. To see the last equality, $p$ has valuation $-2$ over $\mathbf Q_{103}$. The zeros of the three $A_i$ and the poles $1,-1,\infty$ are six distinct residues. The parameter equation forces $x$ to reduce to one of these, since the order of $p^2$ remains prime to three. Rotation by $(x-3)/(x+1)$ permutes the three zeros and the three poles and preserves the scalar modulo cubes. At $x=-3/a$ one has $a^2H_a(x)=216$ and at infinity the leading term is $(ax)^3$. This proves the assertion. Therefore at $103$ the two genuine lowers $A,A'$ lie on the line of $D$, so the invariant at these places also vanishes.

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


### The two toric primes

At seven and thirteen, $\Theta$ is a unit whose residue is a primitive third root of unity up to inversion. It remains a noncube since there is just one place of $k$ above each prime and the degree is prime to three. These primes split already in $K$. The norm identity for $H_a$ in the mixed-divisor note gives $3\mid v(T)$, and $D$ is a unit. Consequently $s$ is unramified and the Weil cup invariant is zero. We will also need the following orders:
$$
                   v(W)\equiv v(U)\pmod3\quad\text{at seven},
     \qquad        v(W)\equiv-v(U)\pmod3\quad\text{at thirteen}.
$$
At seven $\omega=7/13$ has positive order. Use the first two identities in the dyadic calculation. If $w$ is small, the order of $\omega+(1-\omega)w$ equals that of $w$ modulo three by the first equation. If $w$ is near one, the order of $w-1+\omega$ equals that of $1-w$ modulo three. If $w$ has negative order use the second equation directly. At other unit residues both $W$ and $U$ are units. This proves the first formula. Replacing $a,x$ by $-a,-x$ replaces $w,W$ by their inverses and fixes $U$, proving the second. In either case $3\mid v(U)$ implies $3\mid v(w)$.

### A prime with ramified tangent scalar

Now work outside $2,3,7,13,103$. The three forms $A_i$ have coefficients integral with unit leading coefficients, after dividing them all by $a$ at five. The three zeros are disjoint from $\pm1,\infty$ in residue. If two of them coincide in residue then all three do, and the pairwise distances have equal valuation by the differences of the roots, proportional to $a^2+3$. The prime five has three different reduced roots $0,3,-3$.

At a place with $3\mid v(T)$, $s$ is unramified and $U,W,w$ all have orders divisible by three. For $x$ close to a pole of the parameter equation, its order of approach must be divisible by three, since $p\sim D$. Away from these poles all that needs checking is the difference of the orders of $A_1,A_2$. If a single form is small its order is divisible by three. When three roots coalesce the smallest two of the three orders are equal, and the sum is divisible by three. Thus their orders all agree modulo three. At $v=0$ one uses $A_1=A_2$ at $x=-3/a$ directly.

Suppose instead $3\nmid v(T)$. Denote this set of places, together with the indicated places over $103$, by $\mathcal P$. For now continue outside $103$. Then $x$ is integral with residue a root of $H_a$, normalized by dividing by $a$ at five. Away from five these roots avoid $0,\pm1,\pm3$ and the zeros of $A_i$, since $a^2H_a(-3/a)=216$ and the rotation permutes the latter zeros. At such a residue root one has
$$
   a=\frac{-27(x^2-1)}{x(x^2-9)},\qquad
   D\sim 2(x^2-1),\qquad
   W=\left(\frac{x+3}{x-3}\right)^3 .
$$
The class relation follows on substituting for $a$ in $2aH$. Also $D$ is a cube here. Indeed the norm identity implies that $\Theta$ is a cube. On the parameter curve the identity $p^2v^3+216=(9-a^2)H_a(x)/(x^2-1)$ then gives $p^2v^3\equiv-216$ in residue, and $p\sim D$. Thus $U,W$ are cubes and $w$ is a unit.

At five the reduction of the normalized cubic has roots $0,\pm3$. The scalars $D,\Theta$ are both cubes, since $D\sim 2$ in $\mathbf Q_5$ and $\Theta$ reduces to one. At all three residues $U$ is a unit with nonzero rational residue, so is a cube. At the root $0$ the same holds for $W$. At $3$ replace $A_1$ in the denominator of $W$ by using the parameter equation modulo cubes, and at $-3$ similarly replace $A_2$. The resulting representatives are
$$
 \frac{(A_0/a)(A_2/a)^2}{(x-1)^2},\qquad
 \frac{(x+1)^2}{(A_0/a)(A_1/a)^2},
$$
respectively, both with nonzero rational residues. All rational residue units at five are cubes. Again $w$ is a unit.

## The central reading and reciprocity

We compute the remaining second digit $m$ precisely on $\mathcal P$. Both $d$ and $\theta$ vanish locally. The ordered first division of $Q_0$ on $E(D)$ uses the roots of
$$
                   q^3-3Hq-D=0 .
$$
If $u^3=\Theta$, these are
$$
                   q_j=(a-3\ell)(\zeta^j u^2+\zeta^{-j}u).
$$
The ratio $q_1/q_2$ is the first reading of the division point up to a common choice of sign. Indeed with $\lambda P=Q_0$ the values $q_j=-D/X(P+jT_0)$, $T_0$ the chosen fixed torsion, have this cubic by the multiplication formula of V10. The chord formula gives $q_1/q_2$ up to inversion as the ratio of the two ordinate factors on $P$ with a minus sign. Their product is a cube, giving precisely the ordinate class up to sign. This sign is fixed by labeling over $K(\sqrt[3]\Theta)$ once for all. Changing $u$ cyclically permutes the three roots and only changes the class by a power of $D$, now trivial. Thus $q_1/q_2$ reads $m$ up to a fixed sign.

At the places of $\mathcal P$ outside $103$ take the cube root reducing to $-(x+\ell)/(x-\ell)$, possible by the norm identity for $H_a$, with the same normalization at five. Neither $x+\ell$ nor $x-\ell$ vanishes at such a root. Then
$$
          \frac{q_1}{q_2}=\frac{\zeta u+\zeta^2}{\zeta^2u+\zeta}
                           \equiv-\frac{x-1}{x+1}\pmod{\mathfrak p}.
$$
The places over $103$ use the same comparison as proved above. In particular $m=\pm\kappa(w)$ on the local groups in $\mathcal P$, with a common sign. The Weil cup invariant there is the corresponding fixed nonzero multiple of $\operatorname{inv}(\kappa(w)\cup s)$.

We finish by applying ordinary reciprocity to $\kappa(U)\cup s$ and $\kappa(W)\cup s$. The only possible terms are over seven and thirteen by all the local calculations above. There are two places of $L$ over each of these primes, exchanged by the sign. Their contributions agree because $s$ is defined over $k$ and the other argument is a Kummer class of an element of $k$. Since $s$ is unramified at both primes, the two opposite order relations give, for the totals $u_7,u_{13}$ of the first symbol at these primes,
$$
                         u_7+u_{13}=u_7-u_{13}=0 .
$$
Consequently each individual contribution is zero. Either $s$ is zero locally or the order of $U$ is divisible by three. In the latter case the order of $w$ is also divisible by three. Thus $\kappa(w)\cup s$ has zero invariant here as well. Its only remaining contributions are in $\mathcal P$. By reciprocity they sum to zero, contradicting the nonzero wild sum for the global Weil cup. This proves the assertion on the actual mark.

## Infinitely many specializations

The degree-seven polynomial of the tangent construction is obtained by prescribing $f=v(x^2-1)$:
$$
               p^2 f^3=A_0 A_1 A_2(x^2-1)^2 .
$$
At each of $2,3,7,13,103$ choose the valuation of $f$ sufficiently negative so all roots have negative valuation and the leading term strictly dominates all others. Choose that valuation so the resulting root valuation has denominator seven in lowest terms. This is possible since its numerator modulo seven varies by steps of three. The polynomial is then irreducible locally and totally ramified of degree seven. At another good prime use the simple specialization with valuation one of $T$ from the tangent note. This gives the same three genuine nontorsion classes and the two additional matched lower entries. The prescriptions coexist by weak approximation. One can require total ramification at an additional varying good prime outside the previous discriminants to get infinitely many distinct fields. All the hypotheses of the theorem hold by construction.


For an explicit example take
$$
                            f=\frac{127}{397221421641954}.
$$
The root valuations at $2,3,7,13,103$ are respectively $-4/7,-15/7,-10/7,-10/7,-10/7$. At $67$ the simple root is $3635$ modulo $67^2$ and $H_a$ at that root has valuation exactly one. These checks and the central character calculation on split residue roots are recorded in \texttt{actual\_checks.py}.
