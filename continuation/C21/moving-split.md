# The case of a split nodal sextic

Here D will again denote the original rational parameter $9-8H$, and $d_6$ the monic nodal sextic of moving-geometry.md. Write $d=\alpha-\beta$, $\theta=b/a$, and use
$$
 M=1-8H,\quad n_0=1-H,\quad P=63-120H+64H^2,\quad
 \delta=MD,\quad \tau=64n_0^2/M,\quad g=P/M=\tau-1.
$$
Then
$$
 C=-D(9+33H-56H^2)/P,\quad
 d^2=81n_0^2(3-8H)^2\delta/P^2,\quad
 \gamma d^2=(81+D(3-8H)^2)M/(8P),
$$
and
$$
 \theta=(d-C)/(d+C),\quad
 \kappa=(\theta-1)(1-3\tau)+2\gamma d^2\tau^2/(C+d).
$$
The involution of the sign field sends $y=\ell\beta u/d$ to
$y^\dagger=-g/y$, with the conjugation of coefficients. We consider factorizations $d_6=\Phi\Psi$ into distinct monic irreducible cubics over the sign field $k_0$. The involution either preserves the factors after this variable change or exchanges them.

## 1. At three

If $h\equiv1\bmod3$, put $n=v_3(1-H)\ge2$. Then $M,D,C,P$ are units, $v_3(d)=n+2$, $v_3(\tau)=2n$, $v_3(1+\theta)=n+2$, and $2\gamma d^2/(C+d)$ is a unit. The latter follows directly from $D(3-8H)^2$ being a unit. With $L=2\gamma d^2\tau^2/(C+d)$, the coefficients of $d_6(1+Y)$ in increasing order are
$$
 \begin{aligned}
 &\theta\tau^2(\tau-3)+L,\quad
 -3\tau(1+\theta+\theta\tau)+3L,\quad
 -3\tau(3+\theta+\theta\tau)+3L,\\
 &1+\theta-3\tau(3+\theta)+L,\quad 3-3\tau,\quad3,\quad1 .
 \end{aligned}
$$
The lower Newton polygon therefore has vertices $(0,4n),(4,1),(6,0)$. The sign field is unramified at three and the first slope has denominator four. There cannot be two cubic factors in this case.

If $h\equiv-1\bmod3$, let $m=v_3(M)\ge2$. Here $D,C,P$ are units, $v_3(d)=2+m/2,\ \theta\equiv-1$, $v_3(g)=v_3(\tau)=-m$, and $v_3(\kappa)\ge-m$. Scale $Y=\sqrt\delta\,y$ and multiply the polynomial by $\delta^3$. Its reduction is
$$
                           Y^6+1=(Y^2+1)^3.
$$
A cubic factor is impossible unless the local residue field contains $\sqrt{-1}$, so the sign field must be the unramified quadratic extension at three. In particular m is even. The semilinear action on Y has the extra involution $Y\mapsto PD/Y$; it fixes each of the two residual values before applying Frobenius. Frobenius swaps the two values. Thus these two size-three clusters are exchanged by the sign action, and no odd-sized subset of the roots is preserved by it. In this case the cubic factors must be exchanged.

## 2. The primes dividing M or D

At a prime $q\ge5,\ q\ne7$ with $v_q(M)>0$, one has
$H\equiv1/8,\ P\equiv49,\ D\equiv8,\ C\equiv-2$.
In particular $C,P,D$ are units and $v_q(d)=v_q(M)/2$,
$\theta\equiv-1,\ v_q(\kappa)\ge-v_q(M)$. With the same scaling Y the reduction becomes
$$
                           (Y^2-PD)^3 .
$$
If the order of M is odd, sign inertia interchanges the coefficient embeddings while fixing the two residual values individually, because the extra involution $Y\mapsto PD/Y$ fixes each. A size-three cluster cannot be partitioned into two subsets interchanged by inertia. Thus for exchanged factors every such positive order of M is even.

Conversely let $q\ge5$ and $v_q(D)>0$. Then $H\equiv9/8,\ P\equiv9,\ M\equiv-8$, and $3-8H\equiv-6$. Here $g,\tau,\theta$ are units, $C$ has order at least $v_q(D)$, $d$ has order $v_q(D)/2$, and $\gamma d^2$ is a unit. Consequently
$$
                         v_q(\kappa)=-v_q(D)/2 .
$$
There are two clusters of three roots each with orders $v_q(D)/6$ and $-v_q(D)/6$. When $v_q(D)$ is odd, the semilinear sign inertia exchanges the two clusters by the inversion in $y^\dagger$, so the cubic factors cannot be individually preserved. When $3\nmid v_q(D)$, both clusters are individually irreducible over a completion of the sign field by the denominator of the slope. Hence the constant terms $t_1,t_2$ of the two monic factors have orders $v_q(D)/2,-v_q(D)/2$ in some order, with valuations normalized on $\mathbf Q$.

## 3. The exchanged-factor obstruction for invisible adjustments

For conjugate factors with the inversion above,
$\overline{t_1}=(-g)^3/t_2$ and
$\overline{t_2}=(-g)^3/t_1$.
Thus $Q=t_1/t_2$ is rational. Put $e=[\Phi/\Psi]$. The combined sign action takes e to $-e+[Q]$, so $e^- =e-[Q]/2$ has odd sign and its value at the endpoint $y=0$ is $[Q]/2$, an even class. The sign is combined with $u\mapsto v$, so the evaluation of an odd character need not be odd at the endpoint. The odd normalization of w has zero even part there because $w_0+\overline w_0=m_0$.

Suppose a linear combination of e, w, the pure extra z, the torsion m and constants is invisible over all original triangle fields, with nonzero e coefficient and admissible endpoint. By projecting to the two signs and the restriction calculation of moving-geometry.md, its odd part differs from a nonzero multiple of $e^-$ by the odd normalization of w and an odd constant. For clarity, the even constant and torsion ambiguity is determined as follows. Under inversion $w\mapsto-w,\ m\mapsto m,\ z\mapsto z$ modulo cubes in the original coordinates. An even global constant with zero triangle restrictions must vanish because the triangle fields are not all equal. Thus the even part is in the span of z and m. The endpoint evaluation of w has even part $m_0/2$, and that of an odd constant has no even part. It follows that some character
$$
                         [Q]+j[D M(1-H)]
$$
is admissible at the endpoint. The obstruction below only uses this necessary condition. One must distinguish projection of the invisible function on the u-line from projection of its endpoint. It is the even part of the endpoint of the *original* admissible combination that has just been used.

At $q\ge5$ dividing D, the endpoint has good reduction. In particular, if $3\nmid v_q(D)$, the order computation above forces $j\ne0$. At every prime $q\ne7$ with $n=v_q(1-H)>0$, the element Q is a unit. Indeed $g,\theta$ are units and $\kappa$ is integral there for $q\ge5$, so all roots are units. At three the split case has already been excluded in §1 if $n>0$. At two one has $d$ of positive order, $\alpha,\beta$ units by their sum and product, $v_2(\tau)=6+2n$, and $v_2(\gamma d^2)=-2$. Hence $\theta$ and g are units and $\kappa$ integral there too. As in moving-arithmetic.md the endpoint primary Kummer condition is zero at these primes. If $j\ne0$, it follows that $3\mid n$, so
$1-h^3=7^i y_0^3$ for $i=1$ or 2. Reducing modulo nine forces h a three-adic unit. For $i=2$, the coefficient 49 is $\pm4\bmod9$ up to sign, so $3\mid y_0$ and $h\equiv1\bmod3$, impossible. Thus $i=1$ and $h\equiv-1\bmod3$.

If no $q\ge5$ divides D to order prime to three, then D is a cube times a power of two and a power of three. When h is a three-adic unit or has negative three-adic valuation, reduction of the unit part of $D=9-8h^3$ modulo nine forces D a cube, impossible. If $v_3(h)>0$, the order of D at three is two. The local behavior of Q at three in this last case and the remaining possibility $j=0$ need a separate argument. Thus the Fermat conclusion above is presently conditional on the existence of such a q or on $j\ne0$.


## 4. A genus-two condition in the $j\ne0$ branch

Continue with $j\ne0$, $1-h^3=7 y_0^3$. At seven put $n=v_7(1-H)$ and $m=v_7(M)$, so $n=1\bmod3$ and $m\ge1$. If $m=1$, the parameter $\tau$ has positive valuation, $P$ has order one, $d^2$ has order $2n-1$, and $C$ is a unit because $\alpha\beta=HD$ is a unit. The monic polynomial has integral coefficients and unit constant, so Q is a unit. The primary Kummer group at this endpoint is zero, since its triangle parameter has positive order. But the order of $D M(1-H)$ is $n+1\not\equiv0\bmod3$, impossible. Consequently $n=1,\ m\ge2$. If $m>2$, then $P=64(1-H)^2-M$ has order two, $v_7(d^2)=m-2$, $v_7(\kappa)\ge2-m$. Scaling $Y=\sqrt\delta\,y/7$ gives the reduction
$$
                      (Y^2-PD/49)^3.
$$
Here $PD/49\equiv1\bmod7$ since $1-H=7y_0^3$ with $y_0$ a unit, and the involution again fixes both residual values. In particular $m>2$ odd is impossible in the exchanged case. This proves that the positive orders of M at all odd primes are even.

Write $h=X/Z$ with coprime integers, so $Z^3-X^3=7Y^3$. The coprimality of X and Z ensures $Y\in\mathbf Z$. Then
$$
                  Z^2+2XZ+4X^2=3R^2                         \tag{1}
$$
for some integer R. Indeed the two integral factors of $Z^3-8X^3$ are relatively prime outside two and three. At three we have $Z\equiv2X\not\equiv0$, so the quadratic factor has order exactly one. At two it has even order, zero for odd Z and two for even Z. The sign is positive.

In fact Z must be even. If Z is odd, reduction of (1) modulo eight gives X odd and $XZ\equiv3\bmod4$. But then Y is even and $X^3\equiv Z^3\bmod8$ forces $X\equiv Z\bmod8$, impossible. Moreover $7\nmid XZ$. Use the Eisenstein integers with $\zeta^2+\zeta+1=0,\ \pi=1-2\zeta$, of norm seven. The factors $Z-X,Z-\zeta X,Z-\zeta^2 X$ are relatively prime away from three, and coprime also there because $h\equiv-1\bmod3$. Thus $X-\zeta Z$ is a unit times a cube, possibly times $\pi$ or $\bar\pi$. Modulo two the unit must be $\pm1$, since $X-\zeta Z\equiv1$, both primes over seven chosen above reduce to one, and every unit cube in $\mathbf F_4$ is one. Modulo three, $X-\zeta Z\equiv\pm\zeta^2$, unit cubes reduce to $\pm1$, $\pi\equiv-\zeta^2,\ \bar\pi\equiv-\zeta$. This forces the factor $\pi$. Consequently for some coprime integers A,B and abbreviations $C=A^3-3AB^2+B^3,\ U=AB(A-B),\ D_0=3U$, we have
$$
                 X-\zeta Z=\pi(A+B\zeta)^3,\qquad
                 X=C+2D_0,\qquad Z=2C-3D_0.                 \tag{2}
$$
The remaining linear factor $Z-X=C-5D_0$ must be a cube, since all seven factors have been absorbed in the Eisenstein norm. Substitution into (1) gives the genus-two equation
$$
 R^2=4A^6+6A^5B+9A^4B^2-88A^3B^3+99A^2B^4-30AB^5+4B^6.
                                                               \tag{3}
$$
Its discriminant is nonzero by the squarefree reduction test in sextic_curve.py. Moreover $Z-2X=-21U$, so every odd prime outside seven occurs in U to even order, by (1) and evenness of the positive orders of M. The order of U at seven is odd, since $X/Z\equiv4\bmod7$ by (2), and hence seven divides the linear factor $Z-2X$ to even order and not the quadratic one. Multiplying $A+B\zeta$ by a power of $\zeta$ we may take $7\mid B$. Then A and $A-B$ have equal signs, since both are squares or twice squares up to sign and $-1$ is nonsquare modulo seven. A simultaneous negation permits taking them positive. Thus it suffices to consider
$$
        A=a r^2,\quad B=b s^2,\quad A-B=c t^2,\qquad
        a,c\in\{1,2\},\quad b\in\{\pm7,\pm14\},\quad 4\nmid abc.
$$
A bounded test of primitive $|A|,|B|\le800$ for (3) finds only $U=0$. This is not a proof of completeness. The two remaining obstructions to using this reduction are the $j=0$ exceptional case of §3 and the rational point calculation with these additional constraints.
