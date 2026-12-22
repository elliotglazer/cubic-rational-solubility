# C25. A single cross-ratio criterion in the first cyclotomic row

Use [cyclotomic.md](cyclotomic.md), [descent.md](descent.md) and their open hypotheses, so $F=\mathbf Q(\zeta)$, $X=\nu,Y=\bar\nu,H=h,Z=1$, and $X^3+Y^3=H^3+Z^3$. Brackets are cube classes over $F$. Put
$$
 f(v)=\frac{1-\zeta^2v}{1-\zeta v},\qquad \varphi(v)=[f(v)],
 \quad A=Z^3-X^3,\quad B=X^3-H^3=Z^3-Y^3 .
$$
On this affine chart the two independent rotations from the ordered four labels are $b=[A/B]$, $\gamma=-[AB]$. Indeed with $\Delta=Y^3-X^3$, (80) of [C12/exceptions.md](../C12/exceptions.md) gives $x=-X^3 A/\Delta^2,y=-Y^3 B/\Delta^2,u=-Y^3 A/\Delta^2,v=-X^3 B/\Delta^2$.

## 1. A four-factor identity

On the cubic surface over $F$ one has the rational function identity
$$
 \frac{ f(HZ/(XY)) }
 {f(H/X)f(H/Y)f(Z/X)f(Z/Y)}
      =\left(\frac{X+Y-\zeta(H+Z)}
                    {X+Y-\zeta^2(H+Z)}\right)^3.                  \tag{81}
$$
To see this use the lines $L_{ab},M_{ab}$ of cyclotomic.md §2. Write $s(0)=0,s(1)=-1,s(2)=1$ as integers. The divisor on the left has coefficient $s(a+b)-s(a)-s(b)$ on either line with indices $a,b$, and no other components. For the numerator, the quadric $XY=\zeta^j HZ$ cuts out the six lines of sum $j$, accounting for its full degree. For the denominator each constituent plane is the union of the three corresponding lines. Thus the divisor is $3(L_{11}+M_{11}-L_{22}-M_{22})$. The plane $X+Y=\zeta^a(H+Z)$ cuts out $L_{aa},M_{aa}$ and the common line $X=-Y,H=-Z$. This proves equality up to a scalar. Specialize at the generic point of $H=0,Z=1$ and use the exact product formula of descent.md (74) with $f(1/v)=\zeta/f(v)$ to see that the scalar is one. On the affine rational open $H+Z\ne0$ and $X+Y$ real, hence there are no extra excluded poles here.

## 2. Criterion

The two descended character representatives of descent.md (75) therefore satisfy
$$
             D_0+R_0=\varphi(H/X)-\varphi(Z/X).
$$
Indeed substitute (81) for $\varphi(HZ/(XY))$ and collect terms. For $i,k\in\mathbf F_3$ put
$$
 F_{ik}=\frac{(X-\zeta^{i+2}H)(X-\zeta^{k+1}Z)}
             {(X-\zeta^{i+1}H)(X-\zeta^{k+2}Z)}.
$$
Since $\varphi(\zeta v)-\varphi(v)=[1-v^3]$, one has
$$
 [F_{ik}]=D_0+R_0+i[B]-k[A]=D_0-d b+R_0-j[AB],
 \qquad i=d-j,\quad k=d+j .                                       \tag{82}
$$
The change of indices is invertible modulo three. With the cyclic cubic parameter $\psi$ of positive additive sign, the two summands $D_0-db$ and $R_0-j[AB]$ are of opposite additive signs, respectively positive and negative. Consequently **the two readings in (72) of [second.md](second.md) vanish together exactly if some $[F_{ik}]\in\langle\psi\rangle$**. This includes the case of a cube, when there is no restriction on $\psi$ from (82). In particular when the class is nonzero the cyclic cubic field is determined by the cross-ratio. Taking the reciprocal of $F_{ik}$ gives the same criterion.
