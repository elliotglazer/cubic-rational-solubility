# The mixed obstruction for all prime-to-three elliptic neighbors of degree one modulo three

Use [the isogeny transfer](../C09/neighbors.md) and the [mixed test](../C09/mixed-obstruction.md). Fix a non-elementary rational $a$ with $v_3(a)=2$ and let $L$ be a finite extension of $K=\mathbf Q(\zeta)$ with $3\nmid[L:K]$. Suppose $C_c\to C_{c'}$ is an isogeny of degree $N\equiv1\bmod3$ as in the transfer. Take the aligned parameters
$$
       D'\sim D,\qquad \Theta'\sim\Theta,\qquad h_0'\sim h_0
$$
over $L$. Write $\omega'=(3-a')/(3+a')$ and $b'=a'/3$. Use the degree-seven tangent curve of $a'$ with parameter $x$, scalar $T$ and second target $W'$.

**Theorem.** For every good specialization over $L$,
$$
       [W']\notin\operatorname{pr}_2 I_L(T)+K_L(T)+K_L(T/D),
$$
where $I_L(T)$ is computed on the original genus-two Jacobian. The same holds with the primed Jacobian. This tests a sufficient construction of a line mark. It does not exclude all other lifts on the same scalar. There is no condition on the ramification indices in $L$, including those over three.

We record the proof with some flexibility. If the neighbor has not been rotated to the aligned parameter, the same conclusion holds for its two further rotations and its negations. This includes the original rotations of [the earlier note](rotated-obstruction.md). In these cases the required identities are $D'\sim D$, $\Theta'\sim\Theta^{\pm1}D^i$ and $\Theta'\cup\omega'=\zeta\cup h_0'$ with the indicated rotation of $h_0'$. We first prove the aligned assertion and specify the changes at the end.

## 1. A local isogeny estimate

Write $w(3)=1$. Over a 3-adic field, let $E\to E'$ be an isogeny of elliptic curves of degree $N\equiv1\bmod3$. If $w(j(E))\ge9/2$, then
$$
                           w(j(E'))\ge9/2.                            \tag{1}
$$
For the application $w(j(E))=5$.

Here is an elementary proof of the precision in (1). Work over a sufficiently large finite extension with good reduction. One can start with a good model for $E$ since $j$ is integral. For example solve $256(S+3)^3=j(S+4)$, where $S$ is integral and $S+4$ is a unit, and take $A^2=S$ in the model below. The prime-to-three kernel extends to a finite étale subgroup of the good model, so its elliptic quotient is good and the isogeny extends. Alternatively one can use good reduction preserved by isogeny and extension of the map between the good models. Over a further extension, completing the square, translating a 2-torsion abscissa to zero and scaling the unit linear coefficient to $-1$ gives models
$$
             Y^2=X^3+AX^2-X,\qquad Y^2=X^3+A'X^2-X .
$$
For the first model $j=256(A^2+3)^3/(A^2+4)$ with unit denominator. Thus $w(A^2+3)\ge3/2$ and $w(A)=1/2$.

Let $u$ be the derivative of the isogeny at zero in the parameters $z=-X/Y$. It is a unit by duality and $3\nmid N$. The formal multiplication by three is
$$
                            [3](z)=3z-8Az^3+O(z^4).
$$
Indeed the invariant differential is $(1+Az^2+O(z^4))\,dz$, so the logarithm through degree three is $z+Az^3/3$. Comparing the cubic terms after composing the isogeny with $[3]$ in both orders gives
$$
                             A'u^2\equiv A\pmod3 .
$$
It follows first that $w(A')=1/2$.

Put $\ell=\sqrt{-3}$. Modulo $\ell$ the two models are both the constant elliptic curve $E_0:Y^2=X^3-X$ over the Artinian ring $\mathcal O/(\ell)$ of characteristic three. The reduced morphism over this ring is the constant lift of its residue-field endomorphism of $E_0$. Indeed this ring contains its residue field, and subtracting that constant lift gives a morphism which sends the entire special fibre to the origin. Its image lies in an affine neighborhood of the origin. Such a morphism from the constant elliptic curve factors through the base, by its global functions, and a constant group homomorphism is zero.

Consequently $u\bmod\ell$ is the constant scalar $u_0$ of the residue endomorphism. This endomorphism $F_0$ satisfies $F_0^2-tF_0+N=0$ with $t=\deg(1+F_0)-1-N$. Indeed expansion of $(1+F_0)^\dagger(1+F_0)$ gives $F_0+F_0^\dagger=[t]$. Hence $u_0$ satisfies the same quadratic in characteristic three. If $u_0$ is in $\mathbf F_3$ then $u_0^4=1$, and otherwise it lies in $\mathbf F_9$ with norm $N\bmod3=1$, so again $u_0^4=1$. This proves $u^4\equiv1\bmod\ell$, and the preceding congruence for $A'$ gives
$$
                A'^2+3\equiv A^2+3\equiv0\pmod{\ell^3}.
$$
This proves (1). The reverse bound follows by the dual isogeny.

In terms of the flex parameter one has
$$
              j(C_c)=-27(9-\omega^3)^3(1-\omega^3)/\omega^9 .
$$
Since $w(1-\omega)=1$, the original $j$ has order five. The same is true on replacing $\omega$ by its inverse, corresponding to the flex quotient $C_{-4-c}$. The transfer supplies an isogeny of degree $N$ on these quotients as well, with target parameter $(\omega')^{-1}$. Apply (1) to both isogenies. For an argument $u$ of negative order the displayed expression has order $3+3w(u)<3$. Thus neither $\omega'$ nor its inverse has negative order. For this unit the estimate (1) gives
$$
                 w(1-(\omega')^3)\ge3/2,\qquad
                 w(1-\omega')\ge1/2,\qquad
                 \beta:=w(b')\ge1/2.                                 \tag{2}
$$
The middle implication follows by expanding the cube, since below depth $1/2$ the cubic term strictly dominates. In particular $1+\omega'$ is a unit. This proof requires no assumption on how much ramification the choice of the isogeny introduces.

## 2. A symbol independent of the neighbor

Use additive notation for cube classes and write $(\, ,\, )$ for the local invariant of the cubic Hilbert pairing. The following identity holds at every place for every parameter:
$$
                           (\Theta,\omega)=(\zeta,h_0).              \tag{3}
$$
Indeed put $X=[\omega]$, $C=[\zeta]$, $A_j=[1-\zeta^j\omega]$. Then $[\Theta]=C+A_2-A_1$ and $[h_0]=X-A_1-A_2$. By Steinberg,
$$
         (X+C,A_1)=0,\qquad (X-C,A_2)=0 .
$$
Hence $(C+A_2-A_1,X)=(C,X-A_2-A_1)$, proving (3). In particular at every wild completion of the aligned neighbor,
$$
                         (\Theta,\omega')=(\Theta,\omega).           \tag{4}
$$

## 3. The two elliptics away from three

Use the original $\Theta$ as the pairing class. The degree-seven construction for $a'$ gives true readings $D$ on $E(T)$ and $\Theta$ on $E(T/D)$. We have $(\Theta,D)=0$ by $D=\Theta(1+\Theta)(a-3\ell)^3$, and $(D,T)=(\Theta,T)=0$ by the elliptic first images and their torsion lines. Thus the second elliptic is orthogonal everywhere.

At a tame place where $D$ is not a cube, the first elliptic line is the line of $D$, hence also orthogonal to $\Theta$. When $D$ is a cube the two elliptic images coincide. It follows by reciprocity that both global elliptic images have zero **total** wild pairing.

## 4. The surface at the wild places

The transferred isogeny on the genus-two Jacobians is invertible at three and diagonal and invertible on the two first axes. Thus the projected images agree and we may work on the original $F_T$. Here V5 gives the second image in $K(B)$ for $B=TD$ modulo cubes.

By (2) the primed parameters satisfy
$$
 p'\sim D,\qquad D'q'=18(a'^2+3)\sim2,\qquad
                w(p'/q'^2)=0 .
$$
In fact $1+a'^2/3$ has depth at least two, and $w(a'^2-9)=2$. Write
$$
        t_*=-\frac{p'^2v'^3}{D'q'},\qquad
        G=\frac{27p't_*}{q'^2(1-t_*)^3},\qquad B\sim1-G
$$
when $t_*\ne1$. For nonzero $t_*$ we have $t_*\sim D^2/2\sim (3/2)b_0^2$ with $a=9b_0$, and $D\sim4t_*^2$. The formulas follow from the scalar identities of the tangent construction. Thus the depth argument of [the mixed-obstruction note](../C09/mixed-obstruction.md) applies with the original $D,\Theta$.

Here are the details for clarity. If $t_*$ is zero, is not a unit, or has $h=w(1-t_*)<1/2$, the class $B$ is a cube and $\Theta$ kills $K(1)$ by the original note. Otherwise $3$ divides the ramification index and $\Theta$ kills $2$ by restriction. The class $D$ has depth at least $\min(h,1)$, allowing $h=\infty$. Also $\Theta$ has depth at least $\min(1/2+h,7/6)$. Indeed choose $\xi$ with $3/\xi^3=-2t_*/b_0^2$, a unit of depth at least $\min(h,1)$. With $\pi=\ell/\xi$ the relation $\pi^3=-\ell(3/\xi^3)$ allows the first two terms in the expansion of $-\Theta$ to be removed by dividing by $(1+d_1\pi+d_2\pi^2)^3$ as in that note. This estimate for $\Theta$ holds also for $0<h<1/2$.

For $1/2\le h<1$, we have $G\sim D^2$ and may write $G=z^3D_0^2$ where $D_0$ has depth at least $h$. Then $(1-G)/(1-z)^3$ has depth at least $2-h>1$, exactly as in [the rotated calculation](rotated-obstruction.md), Section 2. Compare $K(B)$ against $K(1)$ by the elliptic depth comparison there, with threshold $m=\max(1-h,1/3)$. For $h\ge1$, compare instead against $K(BD)=K(T/D)$ using the depth-one representative of $D$ and threshold $m=1/3$. The square-root estimate in the mixed-obstruction note applies since $1>2m$. This proves orthogonality of $K(B)$ at every wild place.


## 5. The target at the wild places

Rotate $x$ if necessary to make it integral with residue different from $\pm1$, or of negative order. Rotation multiplies $W'$ by $D^2$ modulo cubes, irrelevant to pairing with $\Theta$. The two exact identities of [the rotated calculation](rotated-obstruction.md), Section 3, still apply:
$$
 \begin{split}
 \frac{W'}{\omega'}-1&=
 \frac{-8b'(1+b'x)}{(1-b')(x-1)((1+b')(x+1)-4b')},\\
 t_*&=
 -\frac{(1+b'x)(1+b'(x-3)/(x+1))(1-b'(x+3)/(x-1))}
                    {2(1+3b'^2)} .
 \end{split}
$$
If $j=-w(x)>0$ and $j\ge\beta$, the first error has depth at least $2\beta+j\ge3/2$. If $0<j<\beta$, the error has depth at least $\beta+2j$, and the second identity gives $h\ge\min(1,\beta-j)>0$. Thus the depths of $\Theta$ and the error add to at least
$$
              \min(1/2+\beta-j,7/6)+\beta+2j>3/2 .
$$
If $x$ is integral, $h\ge1/2$ and $\Theta$ has depth at least one. The error has depth at least $\beta\ge1/2$. Since $t_*$ is a unit, the ramification index is divisible by three, hence by six. In case of equality at depth $1/2$ one may divide by the cube of a principal unit of depth $1/6$ to improve this depth strictly, by perfection of the residue field.

It follows in every case that $(\Theta,W')=(\Theta,\omega')=(\Theta,\omega)$ by (4). The sum of these local invariants is $[L:K](\Theta,\omega)_{K_3}\ne0$ by the original wild computation. This contradicts Sections 3 and 4 and proves the theorem.

## 6. Other orientations

Replacing $\omega'$ by $\zeta^i\omega'$ preserves both $j$ bounds and (2). At wild places the right side of (4) is unchanged since $(\Theta,\zeta)=0$ as in the original mixed-obstruction note. Negating $a'$ replaces $\omega'$ by its inverse, giving at most an overall minus sign. The new second point gives $\Theta^{\pm1}D^j$ on the second elliptic. Thus in the $h\ge1$ part of Section 4 use the simultaneous approximations by the two elliptic curves of Section 2 of the rotated calculation, which require exactly these classes.

At tame places where $D$ is not a cube and is unramified, $T$ is unramified by the first elliptic line, so both lines agree there. For $D$ a cube both lines again agree and contain $\Theta$. At tame ramification of $D$ with $\Theta$ nontrivial, the prime must be odd by the original dyadic valuation of $a$. For the new orientation the primed parameter has either order zero with $H'$ of positive order, or strictly positive order itself. A negative order would make $v(D')=3v(a')$. The argument in Section 1 of the rotated calculation uses no other restriction on that primed parameter at an odd prime. It gives $T\sim D^2$, so both lines again equal the line of $D$. Thus all parts of the obstruction persist.

The same substitutions also preserve the $s\ne0$ necessity of the rotated calculation, Section 4. In particular all of these scalar families would require additional genuine classes beyond the stated mixed test if they were to yield an actual line mark.
