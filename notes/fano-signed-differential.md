# A Fermat differential for the order sign in the shallow case

Note for the signed surface, 22 December 2026. This is a restriction, not a solution in the ramified sign case. Let $B/\mathbf Q$ be a smooth geometrically connected projective curve of genus at most one giving a nonconstant configuration in the open of paper/signedmodel.tex, with $s$ nonconstant. Assume the cubic character $\psi$ of $Y$ is **geometrically nontrivial and unramified**. Thus $g(B)=1$. The field calculations below are geometric except where descent is explicitly used. Write $B_0$ for the cover of the base ordering the labels, of degree at most two, and retain the symbols
\[
  x-y=s^3,\qquad g^3=\frac{xy}{(x-1)(y-1)},\qquad
  \iota(x,y,g)=(1-y,1-x,g^{-1}).
\]
Use the following phase property of this cover.

(P) If $x$ and $y$ have poles of positive orders $a,b$ on $B_0$, and $a+b\ne0\bmod3$, then $g$ approaches 1.

For configurations with the monodromy bound of paper/signedmodel.tex this is the good-phase assertion at type 0 in its §5 if $a=b$, and at type p in fano-shallow-picard §4 otherwise. The property is also visible directly for unequal orders. If $a>b$, then $a=3n$ and $b\not\equiv0\bmod3$. If $g$ approaches a primitive cube root, the elliptic point in signedmodel:E has $a_E=g/(1+g)^2$ with $\operatorname{ord}(a_E-1)=b$, and $\operatorname{ord}(v)=b-3n$. At infinity the minimal coordinates $x_E/s^4,y_E/s^6$ tend to the node $(-4,0)$, with both displacements of order $b$. The fibre is type $I_{6n}$ and the component index is $\pm b$ since $b<3n$. Here one may use that the critical abscissa has displacement $O(s^{-6})$ from $-4$ by the scaled Weierstrass equation. But the point is $Q$ plus the image of a point under the isogeny from $I_{2n}$, and $Q$ has index $3n$. The image has index divisible by three by the torus-quotient description, a contradiction. Interchange $x,y$ in the other order. The calculation in §4 of fano-shallow-picard gives the same conclusion without use of component groups.

## 1. The cover and two maps

On $B_0$ write $A=[x], B_1=[y], C=[x-1], D=[y-1]$ in the function field modulo cubes. We have $A+B_1=C+D$. Up to reversing $\psi$, its restriction is $A-C=D-B_1$ by the first-digit braid formula for entry $(1,2)$. Define the cubic class $\Theta$ by the invariant function
\[
                xy(1+1/g)^3.
\]
If $g$ is constantly $-1$, use $xy(x+y-1)^3$ instead, with the anti-invariant factor $x+y-1$ nonzero generically. The class restricts to $A+B_1$ on the ordered cover. Under arithmetic conjugation $\psi$ is anti-invariant as a Kummer class and $\Theta$ is invariant, using either $x\leftrightarrow y$ or $(x,y)\mapsto(1-x,1-y)$ from Section 8 of signedmodel. These assertions also follow by checking after restriction to the ordering cover, using both components if geometrically split. Since its degree is prime to three, restriction is injective. In particular $\psi$ and $\Theta$ are independent unless $\Theta$ is zero.

On a common cube-root cover choose
\[
        u^3=x,\quad v^3=y,\quad p^3=x-1,\quad q^3=y-1,
              \qquad uv=g p q.
\]
The maps $P=(s/u,v/u)$ and $Q=(s/p,q/p)$ go to the elliptic Fermat curve $F:U^3+V^3=1$ with origin $(0,1)$. With $\omega=dU/V^2$ their differential difference is
\[
          \Omega=P^*\omega-Q^*\omega
                =\frac{v\,du-u\,dv-q\,dp+p\,dq}{s^2}.
\]
It is regular on the common smooth cover and equals
\[
       \frac{uv}{3s^2}\left(d\log(x/y)-g^{-1}d\log((x-1)/(y-1))\right).
\]
It descends to the smooth cover $B_\Theta$ defined by $\Theta$, since $uv(1+1/g)$ is its cube root and swapping by $\iota$ sends $uv$ to $pq$ and $s$ to itself. Regularity follows either by pullback or by the local differential order formula. A deck change of $(u,v,p,q)$ with exponents $(i,j,k,l)$ acts on this differential by $\zeta^{i+j}$. On $P,Q$ its action has first coordinate factors $\zeta^{-i},\zeta^{-k}$ and second coordinate factors $\zeta^{j-i},\zeta^{l-k}$, respectively.

In particular $\Omega\ne0$. Otherwise $P-Q$ is constant. Use a deck change with $i+j=k+l=0$ and $i-k\ne0$, which exists by the independence just proved. On the two maps it acts by different translations, since $(U,V)\mapsto(\zeta U,\zeta^{-1}V)$ is a nonidentity automorphism preserving $\omega$. This contradicts constancy.

## 2. Branches

The only branches of $B_\Theta\to B$ have $x,y$ both poles on $B_0$. Indeed $A-C$ and $D-B_1$ are unramified, so all orders at $0$ or $1$ of either coordinate are multiples of three. A single pole has order divisible by three by $s^3=x-y$. At a branch of $\Theta$ choose a point of $B_0$ above it, with orders $a\ge b>0$ of the poles (interchanging $x,y$ and changing $s$ to $-s$ if necessary). Put $e$ equal to the ramification index for $B_0/B$ and $l=\operatorname{ord}_{B_0}s$. By (P), $g\to1$.

If $a=b$, then $m=a+3l>0$ since $3\nmid a$. On the common cover the local ramification over $B_0$ is exactly three. The first coordinates of $P,Q$ vanish to order $m$ there. Up to translation of $Q$ by a power of $(U,V)\mapsto(\zeta U,\zeta^{-1}V)$ these coordinates have the same leading term and the second coordinates have the same limit. Indeed the multipliers needed to identify both limits are compatible precisely when $uv/pq\to1$. The ratio of the first coordinates of the adjusted maps is $1+O(z^{3a})$ in a uniformizer $z$, using $(x-1)/x$. Thus their difference has order at least $m+3a$ and the differential difference order at least $m+3a-1$. Descending across the ramification $e$ to $B_\Theta$ gives
\[
                 \operatorname{ord}\Omega\ \ge\ (m+3a)/e-1 .
\]
For $e=1$ this is at least three. For $e=2$ it is at least three unless $a=m=1$. Indeed $\iota$ sends $x$ to $1-y$ with $y/x\to1$, so $a$ is odd. If $a=1$, $l$ is even, so $m$ is one or at least seven. At the exceptional case, called a low pole, $\operatorname{ord}\Omega=1$ by the nonzero leading term in the difference of the first coordinates.

If $a>b$, then $e=1$ and $a=-3l$. Use second coordinates instead, which have order $a-b$. Their ratios after translation are $1+O(z^{3b})$ by $(1-1/x)/(1-1/y)$ and $g\to1$. This gives $\operatorname{ord}\Omega\ge a+2b-1\ge4$.

## 3. Consequences

If $\Theta$ has $L$ low branches and $H$ other branches, and is ramified, then
\[
    \boxed{\quad L\ge H \quad}
\]
by Riemann--Hurwitz, since $2(L+H)=\deg K_{B_\Theta}\ge L+3H$. In particular some low pole must occur. If it is geometrically nonzero unramified, the connected cover $B_\Theta$ has genus one and its deck group acts by translations, contradicting the nonzero $\zeta$-eigenform $\Omega$.

If $\Theta$ is geometrically trivial, $B$ is geometrically isogenous to the Fermat elliptic curve. Indeed, the difference map $P-Q$ is nonconstant by §1. Over the ordered function field it transforms under deck changes by the translation $\zeta^{-i+k}$ in the notation there. The sign identification $(u,v,p,q)\mapsto(-q,-p,-v,-u)$ acts by $(P,Q)\mapsto(-Q,-P)$ since $(U,V)\mapsto(-U/V,1/V)$ fixes the origin and reverses the differential. With the invariant cube root of $\Theta$ fixed, any deck element involving the sign is a composition with a pure change satisfying $i+j=k+l=0$. Thus the difference map factors over the cyclic cover for $\psi$, which has genus one. The induced morphism from that cover to the Fermat elliptic curve is a translate of an isogeny carrying its deck translation to a nonzero translation of order three.

In particular the order cover $B_0\to B$ must ramify. For otherwise there is no low pole and $\Theta$ must be geometrically trivial. Then every pole of $x,y$ has order divisible by three. This holds for single poles by $x-y=s^3$, for unequal poles by the same equation and $\Theta$, and for equal ones by $\Theta$. Thus $u,v,p,q$ all give unramified covers over $B_0$. On the resulting genus-one cover all five differences $x,y,x-1,y-1,x-y$ are cubes. This is impossible by the unramified argument in paper/picardrestriction.tex using the two maps $(u,-p),(v,-q)$ modulo translation and their three differences.

The exceptional low poles are genuine in the local model. At a generic such pole $g=1$ and the point on $\mathcal E$ has $(a_E,v)=(1/4,1/4)$, as opposed to $(1,-2)$ at the two forbidden phases. Eliminating these low terms requires a further idea. The bound here does not apply directly when $\psi$ is ramified since then there are additional branches at the two finite corners.

