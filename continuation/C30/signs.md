# Removing the two independence restrictions in the contact equation

Consider equation (10) in `parameter.md` with $h\in\mathbf Q^\times$, $H=h^3,\ D=9-8H,\ R=HD$. Exclude $H=1,1/8$, which give coincident or repeated triples. The formal values $H=9/8,3/8$ are not rational cubes. Let $\delta$ be the character of $(1-8H)D$, and put
$$
    s=(5-8H+\sqrt{(1-8H)D})/4,\qquad K=\mathbf Q(s,\zeta).
$$
Thus $8H=(2s-1)(2-s)/s$, $D=2(1+s)^2/s$.

**Claim.** Either the model has a point by the two direct tests below, or $\delta,\chi$ are independent and the classes of $2s-1,D$ are independent modulo cubes in K.

The direct tests are that D is a rational cube, or that $2s-1$ is a cube in K. In the first case take $z=0,y=1,w=\sqrt[3]D$ in the plane of `local_parameter.md`. In the second case the displayed row point in `row.md` §1 is over K. That formula uses no independence. Since K is obtained by adjoining at most two square roots, descend the point twice by the secant through conjugate points if needed. If this secant is contained in the surface it is a rational line over the smaller field. Equivalently use the stated degree-prime-to-three result.

If the two signs are independent, take an automorphism fixing $\zeta$ and sending $s$ to $1/s$. It fixes D and negates $[2s-1]$, as the product of $2s-1$ with its conjugate is $8H$. Two nonzero classes of these signs are independent, and D cannot become a cube in a two-power extension if it was not one originally. It remains to deal with $\delta=1,\chi$.

## 1. The rational sign

Here $s=a/b$ for coprime nonzero integers a,b. Replace s by its inverse if necessary so b is odd. This change negates the row cube class and preserves both direct tests. Put $c=2a-b,\ d=2b-a$, both nonzero. We have
$$
                     \frac{cd}{ab}=(2h)^3 .
$$
The only possible prime shared by $c,d$ is three, and primes shared between $ab$ and $cd$ divide two. Thus b is a cube, $a=2^e u^3$ with $e=0,1$, and $c=3^j w^3$ with $0\le j\le2$. For e, if $v_2(a)\ge2$ then $v_2(d)=1$, forcing $v_2(a)=1\bmod3$; the other cases are immediate. If three divides $ab$, it does not divide $cd$, so the exponent in $ab$ is also a multiple of three. Write $b=v^3$.

If three does not divide c then the row class $c/b$ is a cube. Otherwise $a,b$ are units at three and $c,d$ are both divisible by three. For $e=0$ we have $u^3\equiv-v^3\bmod9$, so both valuations are exactly one, a contradiction. For $e=1$ we have $u^3\equiv v^3\bmod9$, so $v_3(c)=1$ and $v_3(d)=2\bmod3$. The equations become
$$
                    4u^3-v^3=3w^3,\qquad v^3-u^3=9z^3.
$$
Therefore $u^3-w^3=3z^3$ with $z\ne0$, impossible by the descent in §3.

## 2. The cyclotomic sign

Now $s=(a+b\sqrt{-3})/(a-b\sqrt{-3})$ with a,b coprime integers, since $s\bar s=1$. Both are nonzero. Then
$$
                  (2h)^3=\frac{a^2+27b^2}{a^2+3b^2}.
$$
If three divides a then the valuation of this fraction is one or two, impossible. If three divides neither a nor b the fraction is $1-3b^2/a^2=7\bmod9$, again impossible for a cube. Thus $3\nmid a,\ 3\mid b$.

Put $m=2$ if both a,b are odd and $m=1$ otherwise. The Eisenstein integers $\alpha=(a+b\sqrt{-3})/m,\ \beta=(a+3b\sqrt{-3})/m$ have odd norms prime to three. Their norms are coprime since any common prime must divide $24b^2$, and the original integers are coprime. Hence each norm is a rational cube. Each of $\alpha,\beta$ is also coprime to its own conjugate by considering sum and difference, since the potentially exceptional primes over two and three cannot occur. Unique factorization thus gives each as a unit times a cube. The units can be taken rational. In fact both integers are congruent to rational units modulo 3, and every invertible cube modulo 3 is rational there, whereas the four nonrational units have nonrational reductions. The rational units $\pm1$ are cubes. It follows that $2s-1=\beta/\bar\alpha$ is a cube as claimed.

## 3. An elementary descent for three times a cube

Suppose $x^3+y^3=3z^3$ with nonzero z, and choose primitive integers with $|z|$ minimal. Then x and y are coprime. Reduction modulo nine forces $3\mid z,\ 3\nmid xy,\ 3\mid x+y$, and $v_3(x^2-xy+y^2)=1$. The two rational factors on the left are coprime away from three. Hence $x+y=a^3$ with $3\mid a$. In the Eisenstein ring the factors $x+y,\ x+\zeta y,\ x+\zeta^2y$ are pairwise coprime away from $1-\zeta$, which divides $x+\zeta y$ exactly once. Thus
$$
       x+\zeta y=\epsilon(1-\zeta)(b+c\zeta)^3,\qquad
        (b+c\zeta)^3=B+C\zeta,\quad
        B=b^3+c^3-3bc^2,\quad C=3bc(b-c).
$$
Here $b,c$ are coprime, $3\nmid B$. The possibilities for $x+y$ under the six units are $\pm 3C,\pm3(B-C),\pm3B$. Since $27\mid x+y$, only the first pair is possible. Consequently
$$
                           a^3=\pm9bc(b-c).
$$
The three nonzero factors $b,c,b-c$ are pairwise coprime. Two are signed cubes, and the third is three times a signed cube, giving another equation $x_1^3+y_1^3=3z_1^3$. With $N=b^2-bc+c^2$, we have $|z|=|a|N$ by taking norms. But $3|z_1|^3\le 2\sqrt{N/3}$ since each of the three factors has absolute value at most this last bound. Thus $0<|z_1|<|z|$, a contradiction.

This completes the independence reduction. In particular the conditional point construction of `axes.md`, with all its arithmetic hypotheses, now covers every nondegenerate rational parameter in the product equation. This conclusion concerns the displayed equation, independently of whether a particular earlier surface admits that model.
