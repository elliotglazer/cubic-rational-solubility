# The two additive characters are genuine on a common fixed scalar

Use the coherent frame of generic.md. Assume $s\in\mathbf Q^\times,\ s\ne\pm1,\ u\bar u=1,\ u\in K^\times$ with $K=\mathbf Q(\zeta)$, and
$$
 w^3=\frac{(u^3-s^3)(u^3s^3-1)}{u^3(1+s^3)^2}\in\mathbf Q^{\times3}.
$$
All the nondegenerate signed labels under consideration satisfy these conditions. Put $M=s^3-1$, and on the smooth cubic
$$
             E_M:\quad X^3+Y^3=M Z^3,\qquad O=(1:-1:0)
$$
write $\kappa$ for the additive first Kummer on rational points in the normalization below. This is a **fixed** scalar attached to the labels. It need not be the eventual scalar used in constructing the threefold.

## 1. Four rational points

Set
$$
 v_j=\zeta^j u+\zeta^{-j}/u\in\mathbf Q,\qquad P=(s,-1),
 \quad Q_j=\left(\frac{s^3v_j+1}{(s^3+1)w},
                 \frac{-s(v_j+s^3)}{(s^3+1)w}\right),\quad j=0,1,2 .
$$
These are rational points on $E_M$. Indeed with $T=s^3$,
$$
 (Tv+1)^3-T(v+T)^3=(T-1)(T+1)\{T(v^3-3v)-T^2-1\}
$$
and $v_j^3-3v_j=u^3+u^{-3}$. The last bracket is $(1+T)^2w^3$. The three $Q_j$ are collinear on $X+s^2Y=(1-s^3)/w$ in affine coordinates.

For $v=v_0$, the passage to $Q_0=(X,Y)$ forgets precisely the inversion of $u$ on the open set in question. Indeed
$$
      w=\frac{1-s^3}{X+s^2Y},\qquad
      v=-\frac{s^4X+Y}{s(X+s^2Y)} .
$$
Conversely these formulas and the curve equation imply the displayed cubic equation for $w$ in $s,v$. With $v\ne-2$ the norm-one parameter lifts exactly when $(2-v)/(3(2+v))$ is a rational square. If it is $b_0^2/a^2$, use $u=(a+(\zeta-\zeta^2)b_0)/(a-(\zeta-\zeta^2)b_0)$.

## 2. Additive first Kummers

Use cube classes additively over $K$. The normalized first Kummer on $E_M(\mathbf Q)$ is, up to the fixed choice of generator,
$$
  \kappa(X,Y,Z)=\left[\frac{X+\zeta Y}{X+\zeta^2Y}\frac{1-\zeta^2}{1-\zeta}\right]
        =\left[\frac{X+\zeta Y}{X+\zeta^2Y}\right]-[\zeta].
$$
Here is the usual tangent-function justification. Each of the two linear forms cuts out triple the corresponding point at infinity. These points and $O$ are exactly the fixed points of the deck map $Z\mapsto\zeta Z$, hence the kernel of $1-\zeta$. The difference of the two points is a generator. Thus the divisor of the quotient is three times a divisor representing this generator. Normalizing at $O$ gives the Tate function for the three-Kummer paired with the generator. The resulting pairing factors through the quotient by $1-\zeta$, since the adjoint $1-\zeta^2$ kills the generator. On the full three-torsion its kernel is exactly the first-kernel line, so it gives the first Kummer up to the choice of generator. Complex conjugation negates this cube class, giving the additive sign. Equivalently one has the Weierstrass model $Y_W^2=X_W^3-432M^2$ with $X_W=12M/(X+Y),\ Y_W=36M(X-Y)/(X+Y)$ on $Z=1$.

For $a=[\zeta]$, use
$$
 B=\left[\zeta\,\frac{(u-\zeta s)(us-\zeta^2)(s+\zeta^2)}
                        {(u-\zeta^2s)(us-\zeta)(s+\zeta)}\right]=-\beta
$$
by generic.md (1). For $i=1,2$ the factorization
$$
  (s^3v_0+1)-\zeta^i s(v_0+s^3)
       =(s^2-\zeta^i)\,\frac{(u-\zeta^i s)(us-\zeta^{-i})}{u}
$$
gives
$$
 \left[\frac{X(Q_0)+\zeta Y(Q_0)}{X(Q_0)+\zeta^2Y(Q_0)}\right]
      = B-a-\left[\frac{s-\zeta}{s-\zeta^2}\right].
$$
Subtracting $a$ and using $\kappa(P)=[(s-\zeta)/(s-\zeta^2)]-a$ yields $\kappa(Q_0)+\kappa(P)=-\beta$. The same calculation with $u\mapsto\zeta^j u$ and generic.md §5 gives
$$
 \boxed{\quad \kappa(P+Q_j)=-\beta+j\alpha,\qquad
              \kappa(Q_1-Q_0)=\alpha .\quad}                    \tag{1}
$$
The two characters therefore have simultaneous global rational point lifts through every order on this fixed scalar. The congruences here are character identities on the original field before any supplementary extension.

## 3. Rank consequence

At a tame coupled place write $s\equiv\zeta^k,\ u\equiv\zeta^j$ as in integral.md §2. When $k=0$, the full local class $\kappa(P)$ vanishes by the normalization at $s=1$. When $k\ne0$, exactly one of $s-\zeta,s-\zeta^2$ has the positive valuation $v_\ell(s^3-1)$ prime to three, so $\kappa(P)$ ramifies. In particular, if two distinct $\beta/\alpha$ slopes occur with $b(I)=0$ at tame coupled places and a third tame coupled place has $b(I)\ne0$, then
$$
               \kappa(P),\ \alpha,\ \beta
                 \quad\text{are independent over }\mathbf F_3 .
$$
The first two sites force the coefficients of $\alpha,\beta$ to vanish, and the third detects $\kappa(P)$. For the rank conclusion the rational points of order three on the Weierstrass curve are tested by
$3X_W(X_W^3-1728M^2)=0$. The first alternative is impossible over $\mathbf Q$, and the second would require $M$ a rational cube. Here it is excluded already by the positive valuation of $M$ prime to three at a coupled prime. Consequently the stated independence yields rank at least three. In the general case independent $\alpha,\beta$ yield rank at least two whenever $M$ is not a cube.

## 4. Scope

A possible benefit is that the second and third letters of these two point lifts can be fixed together without an extra auxiliary point theorem. A separate comparison is still needed in C22/auxiliary-middle.md, where the proposed auxiliary scalar *moves* with the final scalar, and in the single-group graph one may need an odd point as well. The identities do not put such a point on the chosen twist and do not establish the one-twist solvability criterion on their own.

The companion mordell.py verifies the curve equations, inversion formula and first character identities at 600 finite specializations over three split residue fields. See auxiliary.md for related coefficients, including an actual odd class on a different twist.
