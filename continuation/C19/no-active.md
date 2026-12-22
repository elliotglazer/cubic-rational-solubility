# Excluding the denominator case with no active prime

**Arithmetic theorem.** Let $A,C,d\in\mathbf Z$ with $\gcd(A,C)=1$, $d>0$ and
$$
                           A^3+C^3=9d^3.
$$
If $3\mid d$, then some prime $p\equiv2\bmod3$, possibly 2, has **odd** valuation in $d$.

The proof is unconditional. It does not require $v_3(d)$ to be odd, any tests on the numerator $A$, the real ordering sign, a nonsplit grid character or a finiteness hypothesis. The final contradiction is an elementary polynomial sign test. The small coefficients can be checked with [no_active.py](no_active.py).

## 1. Application to the level-nine denominator

Suppose $u=A/B$ in lowest terms with $B>0,\ v_3(B)\ge2$, and put
$$
             N=B^3-3A^3,\qquad q=B^3/N.
$$
Assume the denominator branch's inert-prime restrictions and the absence of any active split prime. The two inputs needed here are

* $3\mid v_p(q)$ at every $p\ne3$, using the inert-prime restriction for $p\equiv2\bmod3$ and absence of active primes for $p\equiv1\bmod3$,
* even $v_p(B)$ for $p\equiv2\bmod3$.

For the second input it suffices to know the quadratic sign $-3(1-4u^3)$ is unramified at such primes. Indeed for $p\mid B$, $v_p(1-4u^3)=2\mathbf1_{p=2}-3v_p(B)$, including when $v_2(B)=1$. Unramified or split quadratic classes have even valuation.

Since $3\nmid A$, $v_3(N)=1$, and all the other valuations of $N$ are multiples of three. Therefore $N=3C^3$ for some signed integer $C$, with $\gcd(A,C)=1$. Taking $d=B/3$ gives precisely the impossible situation of the arithmetic theorem. In the notation of the compilation this uses the inert-prime hypotheses of cmaxesnine:thin and the definition of active poles. The conclusion is that at least one active split pole exists in this branch. This argument makes no assertion about subsequent Selmer corrections or the location of that prime modulo nine.

## 2. Minimal elliptic model and rank without a generator assumption

Use
$$
            E:\quad Y^2+Y=X^3-1,\qquad P=(1,-1).
$$
The curve also appears in [LMFDB 243.a1](https://www.lmfdb.org/EllipticCurve/Q/243/a/1). We include the rank argument and all needed index checks to avoid dependence on saturation in a database.

There is no nontrivial rational torsion. At two the curve has good reduction and three points, so the odd torsion has order dividing three. Rational two-torsion would give $4X^3=3$, impossible. Nonzero three-torsion requires $3X(X^3-3)=0$, by the tangent formula, and neither $X=0$ nor $X^3=3$ gives a rational point. Hence $P$ is nontorsion.

Let $K=\mathbf Q(\zeta_3)$, $\mathcal O=\mathbf Z[\zeta_3]$, $\lambda=1-\zeta_3$, with $\zeta_3$ acting by $X\mapsto\zeta_3 X$. Over $K$ the kernel of $\lambda$ is rational of order three, given by the origin and the two points with $X=0$, hence isomorphic to $\mu_3$. The Kummer image
$$
                         E(K)/\lambda E(K)\hookrightarrow K^\times/K^{\times3}
$$
is unramified outside three. Indeed the discriminant is $-3^5$, and at every good place away from three the isogeny extends to a finite étale isogeny on the integral elliptic curve. Thus these Kummer classes have valuations divisible by three away from the unique prime above three. The Eisenstein integers are Euclidean, so the resulting space has dimension at most two, from the unit $\zeta_3$ and the prime $\lambda$.

As a finitely generated $\mathcal O$-module, $E(K)$ contributes its free rank and at least one further dimension to this quotient, since the torsion contains the nonzero $\lambda$-kernel. Its free rank is thus at most one. Rational independent points are $\mathcal O$-independent modulo torsion, by subtracting the conjugate of a relation and then using ordinary rational independence. Hence $E(\mathbf Q)$ has rank one. Let $R$ be a generator and write $P=jR$. We will not need $|j|=1$.

For any nonzero rational point $T$, write
$$
              X(T)=a/b^2,\qquad Y(T)=c/b^3,\qquad b=b(T)>0 ,
$$
with both $a,c$ coprime to $b$. The equation forces this common denominator shape by comparing negative valuations. We have
$$
             a^3=c^2+cb^3+b^6,\qquad
             (2c+b^3)^2=4a^3-3b^6.                                  \tag{1}
$$
Here $a>0$ and $3\nmid a$, since divisibility by three would make the right side of the second equality have valuation one. Consequently $a\equiv1\bmod3$, $w=2c+b^3\equiv\pm1\bmod3$, and the point is always nonsingular in reduction at three. Every prime factor of $a$ splits modulo three. Indeed for $p\mid a$ the element $c/b^3\bmod p$ satisfies $t^2+t+1=0$ and $p\ne3$.

The affine model with $x^3+y^3=9$ is
$$
             x=(Y+2)/X,\quad y=(1-Y)/X,\qquad
             X=3/(x+y),\quad Y=xX-2 .
$$
Thus $A=c+2b^3,\ C=b^3-c,\ d=ab$ for the point corresponding to $(A/d,C/d)$. These expressions are already primitive. A common prime of $c+2b^3,b^3-c$ must divide $3b^3$, and the only possibility 3 would give $c\equiv b^3\bmod3$, contrary to (1) and $3\nmid a$. In particular the theorem reduces to ruling out
$$
         3\mid b(T),\qquad v_p(b(T))\text{ even for every }p\equiv2\bmod3.
                                                                         \tag{2}
$$

## 3. The forced factors of the index

At three the nonsingular reduction group has order three, namely the origin and the two points with $X=1$. At two and five the good reduction groups have orders three and six, respectively. At three and two the image of $P$ has order three. At five its order is six, as is seen by rational addition:
$$
  2P=(7,18),\qquad 3P=(73/36,-703/216),\quad
  X(6P)=48833569/50979600,\qquad b(6P)=7140 .
$$
In particular $v_2(b(3P))=1$ and $v_5(b(6P))=1$. As $P=jR$, the orders of $R$ in these groups are also exactly $3,3,6$ at $3,2,5$, respectively. Moreover $3R$ is in the formal subgroup at two and $6R$ is in the formal subgroup at five, with the corresponding valuations of $b$ exactly one: they are positive and multiplication by $j$ cannot decrease them.

For a point in the formal subgroup the valuation of $b$ is the valuation of the formal parameter $-X/Y$. At two and five multiplication by an integer $n\ne0$ raises it by exactly $v_p(n)$. For completeness the formal multiplication series has linear term $nt$ and no quadratic term, since the Weierstrass coefficient $a_1$ is zero. For $n=p$ the linear term has strictly smaller valuation than terms of degree at least three even at two. Multiplication by a unit preserves the valuation. Thus
$$
  v_2(b(mR))=1+v_2(m)\quad(3\mid m),\qquad
  v_5(b(mR))=1+v_5(m)\quad(6\mid m),                                 \tag{3}
$$
with zero valuation outside the indicated divisibility conditions.

If $T=mR$ satisfies (2), reduction at three gives $3\mid m$. The first formula forces $v_2(m)$ odd, then the second forces $v_5(m)$ odd. Replace $m$ by $m/2^{v_2(m)-1}$. The result still satisfies (2). At two use (3), and at any odd inert prime dividing the new denominator the formal parameter valuation is preserved on multiplying back by the removed power of two. At three the new index is still divisible by three. Thus we may assume
$$
                  m=30l,\qquad l\text{ odd},\qquad Q=lR .
$$

## 4. Five necessary signs

For a positive integer $b$ define $\epsilon(b)\in\{1,-1\}$ by reducing $b/3^{v_3(b)}$ modulo three. Write $\epsilon_j=\epsilon(b(jQ))$. This sign is the parity of the total inert valuation, written multiplicatively. For $j\mid30$, at any inert prime other than two and five dividing $b(jQ)$, multiplication by $30/j$ preserves the valuation, so it is even by (2). For two and five use (3), the oddness of $l$, and $v_5(l)=v_5(m)-1$ even. Explicitly the contribution from two is negative exactly when $3\mid jl$ and $j$ is odd. The contribution from five is negative exactly when $6\mid jl$ and $5\nmid j$. It follows that
$$
 \begin{array}{c|rrrrr}
        &\epsilon_1&\epsilon_2&\epsilon_3&\epsilon_5&\epsilon_6\\\hline
  3\nmid l&+&+&-&+&-\\
  3\mid l&-&-&-&-&-
 \end{array}                                                        \tag{4}
$$

## 5. Direct denominator calculation

For any rational $T$ as in §2 put $z=X(T)^3>3/4$ and
$$
   w_0=2Y+1,\qquad s=3X(z-3),\qquad h=2z^2-30z-9,
$$
$$
     F(z)=(4z-3)^2h-27z(z-3)^3
            =5z^4-285z^3-135z^2+675z-81 .
$$
The doubling, tripling and quintupling formulas take the form
$$
            X(jT)=\phi_j/\psi_j^2,\qquad
 \begin{array}{c|cc}
 j&\psi_j&\phi_j\\\hline
 2&w_0&X(z+6)\\
 3&s&Xs^2-w_0^2h\\
 5&F(z)&XF(z)^2-w_0^2 h s(F(z)-h^2).
 \end{array}                                                        \tag{5}
$$
These follow by ordinary chord addition, or by the division polynomial recurrence with $\psi_4=w_0h,\ \psi_6=s w_0(F-h^2)$. A direct chord check is given in the accompanying script.

We claim
$$
              b(jT)=b\,|\Psi_j|,\qquad \Psi_j=b^{j^2-1}\psi_j(T)
                               \quad(j=2,3,5).                       \tag{6}
$$
Indeed after clearing denominators the numerator is $b^{2j^2}\phi_j(T)$. As a polynomial in $X$, each $\phi_j$ is integral monic of degree $j^2$, using $w_0^2=4z-3$. Hence no prime of $b$ cancels. Away from $b$ consider any common zero of $\phi_j,\psi_j$ modulo a prime. At three, $X\equiv1,\ w_0^2\equiv1,\ h\equiv-1,\ F\equiv-1$, giving no common zero. At other primes, $w_0=0$ would imply $z=3/4$ and $s\ne0$, with $w_0=0$ itself impossible at two. Also $s=0$ implies $z=0$ or 3, where $w_0^2 h\ne0$. These observations prove the first two cases using $\phi_2=Xw_0^2-s$. For the last case $F=w_0^4h-s^3=0$ implies $w_0 h s\ne0$, so $\phi_5\ne0$. This proves (6) without any assumption about cancellation at the bad prime.

Equation (1) gives $\Psi_3=3a(a^3-3b^6)$ with unit part $+1\bmod3$. Similarly $\Psi_5\equiv-1\bmod3$, by homogenizing $F$ and using $a\equiv1$. Positivity of the denominators in (6) is essential. We obtain
$$
 \frac{\epsilon(b(3T))}{\epsilon(b(T))}
       =\operatorname{sgn}(z-3),\qquad
 \frac{\epsilon(b(5T))}{\epsilon(b(T))}
       =-\operatorname{sgn}F(z).                                     \tag{7}
$$
All the signs are nonzero by absence of rational torsion.

## 6. Contradiction in both rows

Set $z=X(Q)^3>3/4,\ z_2=X(2Q)^3$. By doubling,
$$
   z_2-3=
   \frac{z(z+6)^3-3(4z-3)^3}{(4z-3)^3}
   =\frac{(z-3)(z^3-171z^2+27z-27)}{(4z-3)^3}.                        \tag{8}
$$
On $3/4<z\le100$ the cubic factor in the numerator is at most $-71z^2+27z-27<0$. For $z>100$ one has $F(z)>0$, directly from its coefficients.

In the first row of (4), applying the tripling identity (7) to $Q,2Q$ gives $z<3$ and $z_2<3$. This contradicts (8). In the second row the same identities give $z>3$ and $z_2>3$, so (8) forces $z>100$. But $\epsilon_5/\epsilon_1=+1$ forces $F(z)<0$ by (7), again impossible. This proves the theorem.

The argument uses the valuations at arbitrary inert primes only through the signs in (4). It requires no statement on the existence of a primitive divisor and no bound on heights or denominators.
