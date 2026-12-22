# C11 · Degree nine with zero Jacobian class

This completes `degree9.md`. The degree-nine horizontal divisor on the genus-four fibration has class $M=[\Gamma-9O]=0$, with $\Delta=O+B$ over the residue field, $B$ a hyperelliptic pair. Use the normalization and residue notation of that memo. We keep the possible degree-nine ordinate term $W$ throughout; in degree nine the zero class need not contain a hyperelliptic pair in characteristic zero.

## 1. The residual bisection

In a sign fibre, the hyperelliptic involution interchanges $A_+$ and $A_-$ and interchanges the two intermediates of each chain. Accordingly $B$ has either two outer contacts counted with multiplicity, one contact with each $A$, or one contact with each intermediate on a **single** chain. In the last case the two contacts may be at their common point. Choose a sign where $V_*=\Gamma_*-3\Delta$ contains no inner $A$ component as in `degree9.md`, §4. On a chain missed by $B$ the correction is zero by negative definiteness. The characteristic-zero chain entries are therefore zero on every chain and at both signs, by Galois symmetry.

At a sign with $B$ on intermediates the two chain correction coefficients must now be three each, plus the linear interpolation from any inner endpoint coefficients. This follows from the two zero intersection equations with initial entries $(3,3)$. Those two threes contribute three to each adjacent endpoint. The resulting endpoint profile before any inner correction is consequently $(9,0,0)$ for the outer case and $(3,3,3)$ otherwise, counting also the three copies of $O$. A discrepancy between these two profiles could not have the shape (4) of `degree9.md`, because its entries are $\pm(6,-3,-3)$ and only an **outer** correction could give that pattern. Thus both signs have identical profiles with no inner correction. The profile $(9,0,0)$ misses the fixed locus at both signs. We conclude that the profile is $(3,3,3)$ and $B$ meets intermediates at one or both signs.

The pair $B$ must be an irreducible quadratic orbit over $k(s)$. Otherwise it consists of sections, and no section can meet an intermediate vertex, by `split.md` and the nonzero order of $Y$ modulo three there. This includes the double-section case. Its normalization is rational. Indeed a positive-genus normalization would force genus one by the specialization argument. A ramified connected cubic lift then has genus greater than one, and a split lift has three genus-one components. For a connected unramified lift the induced deck action on its normalization is free. But the unique good elliptic component of the source would give an equivariant map to this normalization with a fixed point, as in `degree9.md`, §4, impossible. Here we use factorization of a dominant map from a smooth curve through normalization, even if the lifted image in $T$ is singular.

At zero, $B$ has zero intersection with the central multiplicity-three component. Thus it contributes either twice to $H_O$ or once to each signed arm. Write $r_0=1$ or $0$ respectively. The coefficients of the vertical correction on these arms at zero are
$$
               c_O=1+2r_0-h,\qquad c_+=c_-=1-r_0-v,
$$
by their squares $-3$ and the absence of the central component. Put $b=B.O$, allowing either parity.
There is no vertical contribution to $\Gamma.O$ except at $H_O$. Since $O^2=-1$,
$$
           3i=-3+3b+c_O .
$$
If $e=0$, the three arm corrections sum to zero, so $h=1+2r_0$, $v=1-r_0$, $i=b-1$. Since $\beta=6$, $j=i+r_0$ and $i+2j\le7$. If $e=3$, $h=v=0$ and divisibility forces $r_0=1$, $i=b$ and $j=i\le2$. Thus in every case $b\le3$.

Write $r=1/s$ and $t=D/(sZ)$ as in the other memos. It is a rational function of $r$ on this hyperelliptic pair. Its degree as a function of $r$ equals $b$, by pulling back the zero divisor of $t$ and using the absence of outer contacts. At a chain contact $t^3=9$. The degree $b=0$ is impossible. In fact for constant $t^3=9$ the discriminant factor in §2 below is $4(r^2-1)^2(r^2+80)$, with order two at both signs. At each sign the two branches of the quadratic graph have nonzero orders of $Y$ modulo three by the inner equation, giving four branches for the cubic lift, impossible by genus. Hence $1\le b\le3$. If $r_0=1$ then $b\le2$, since $e=0$ gives $3(b-1)+2\le7$ and $e=3$ gives $b\le2$ directly.

## 2. Many repeated roots away from the special parameters

Write $t=P/Q$ in lowest terms in $r=1/s$. If $r_0=0$, the pair meets $H_+,H_-$ at zero, so $t$ has a pole at $r=\infty$ and $\deg P=b$, $\deg Q\le b-1$. If $r_0=1$ then $\deg Q=b$, $\deg P\le b$, since the pair meets $H_O$ away from the other components. The quadratic function field of the pair is given by the square class of
$$
 F=P\{P^3(P^3-(3+6r^2)Q^3)^2+4(r^2-1)^3Q^9\}.               \tag{1}
$$
Indeed putting $h=t^3$ the signed square equation gives the class of
$$
                 t\,G,\qquad G=h(h-3-6r^2)^2+4(r^2-1)^3,
$$
as also follows from the discriminant formula in `notes/fano-signed-bisections.md`. Clearing by $Q^{10}$ gives (1). Homogenize to degree $10b$ if $r_0=0$, and $10b+6$ if $r_0=1$. In the first case the finite polynomial has degree exactly $10b$. In the second its shortfall in degree is $b-\deg P$, counted at infinity and viewed as zeros of the homogeneous $P$. There is no other root at infinity.

For each geometric root write $m$ for its order and count $a=\lfloor m/2\rfloor$. The pair is rational and quadratic, so exactly two roots have odd order. Thus the total count of $a$ is $5b-1$ or $5b+2$, respectively. The roots of $P$ account for at most $\lfloor b/2\rfloor$. A root of $Q$ contributes nothing. At $r=\pm1$ a zero of $t$ would meet the outer component or $O$ in its support, both excluded by the inner profile of $B$ there. Hence at a sign with $F=0$ we have $h=9$; the order of $F$ is two or three directly by $G$. These two signs together account for at most two.

There is one other parameter to treat separately, namely $r=0$ if $t(0)^3=1$, which puts the graph at a node before the resolution at infinity. In this case $m\le4,6,7$ respectively as $b=1,2,3$. Here are details, verified by the small power-series calculation `infinity.py`. Normalize $t(0)=1$ by multiplication by a cube root of unity. Put $r=\sqrt3 x$. A contact of order $m\ge3$ requires $t'(0)=\pm2$ in the $x$ coordinate, and we may reverse $x$ to take the positive sign. Since the two local roots of $G=0$ have distinct first derivatives, contact of order $m$ requires agreement through degree $m-2$ with
$$
                   1+2x-\tfrac23x^3+\tfrac23x^4-\tfrac{10}9x^6+\cdots.
$$
This follows by direct substitution, the coefficient for the next unknown being $-108$. A linear numerator and denominator cannot agree through degree three. For a quadratic ratio, matching degrees three and four forces denominator $1+x+x^2/3$, then the degree-five discrepancy is $4/9$. For a cubic numerator with denominator at most quadratic, matching degrees four and five forces denominator $1+x+x^2$, then the degree-six discrepancy is $-4/9$. For $b=1,r_0=0$, if $m=4$ then $t=1+2x$ and at most one sign can have $h=9$, since the cubes of $1\pm2/\sqrt3$ differ by $52/(3\sqrt3)$.

Call the remaining roots ordinary. They include $r=0$ when $t(0)^3=4$, a smooth point of the central chart. At every ordinary root of order at least two the graph meets a simple root in the hyperelliptic coordinate on the regular chart. Indeed away from the signs and zero or infinite $s$ the only possible nonsimple roots are the nodes over the four remaining sixth roots, where the discriminant has order one in the parameter. A graph through such a node gives order one, since the partial derivative in the base parameter is nonzero. At $s=\infty$ use $Z/s,W/s^6$ and the special equation $(W/s^6)^2=((Z/s)^3+1)^2(4(Z/s)^3+1)$.

Combining the deductions gives the following lower bounds. In the column $i$ recall that $\Gamma.O=3i$.

| $r_0$ | $b$ | $i$ | total count | lower bound for $\sum_{\rm ordinary}a$ |
|---|---|---|---|---|
| 0 | 1 | 0 | 4 | 1 |
| 0 | 2 | 1 | 9 | 3 |
| 0 | 3 | 2 | 14 | 8 |
| 1 | 1 | $\le1$ | 7 | 3 |
| 1 | 2 | $\le2$ | 12 | 6 |

In every case
$$
                     \sum_{\rm ordinary}a>2i.                  \tag{2}
$$

## 3. The linear equation on the Kummer cover

Use $\mathcal U=\sqrt[3]Y$, $\mathcal V=X/\mathcal U$. As $M=0$, the common line bundle of the three lifts on the generic fibre is the pullback of $3O$, by (1) of `degree9.md`, §1 there and the three-torsion calculation. Its section space has basis
$$
                         1,\quad Z,\quad \mathcal U,\quad\mathcal V .
$$
Indeed the invariant system $|3O|$ is generated by $1,Z$, and each other character space has dimension one from the two unique divisor triples $3\widehat P,3\widehat{-P}$. The divisor formulas give the stated generators. Thus one lift has horizontal equation
$$
       f=A(s)+B_1(s) Z+C(s)\mathcal U+D_1(s)\mathcal V=0.       \tag{3}
$$
These coefficients may be taken primitive polynomials in $s$, with $A,B_1$ over $E$ and $C,D_1$ in the two distinct nontrivial eigenspaces of $EL/E$. In fact the divisor is defined over $EL$ and its projective coordinate tuple is unique in the displayed basis. Galois acts by translating the lift by a deck generator. Normalizing by any nonzero invariant coefficient gives the Galois types asserted, and a common denominator and common factors can be removed over $E$ since the nontrivial eigenspaces are constant scalar multiples of $E$. If both invariant coefficients were zero, the lift, hence its image, would be invariant under $\rho:Z\mapsto\zeta Z$ with $\mathcal U,\mathcal V$ fixed. Then $\Delta=O+B$ would be invariant as well, which is impossible for an irreducible hyperelliptic pair with $Z$ generically finite and nonzero. At least one nontrivial coefficient is present since the lift is not invariant under $\sigma$.

Define
$$
 N=\max(\deg A,1+\deg B_1,2+\deg C,2+\deg D_1),\qquad
 m_H=\min(v_0(A),v_0(B_1)-1,v_0(C)-1,v_0(D_1)-1),
$$
using the usual conventions for zero polynomials. Primitivity gives $m_H=-1$ or 0. Then
$$
                     N=i+3+m_H .                              \tag{4}
$$
For the verification, the horizontal divisor of $f$ is $C_i-3q^*O$. Intersect with $q^*O$, using $\Gamma.O=3i$ and $(q^*O)^2=-3$. The vertical order at infinity along each component meeting a lift of $O$ is $-N$, using $Z/s,\mathcal U/s^2,\mathcal V/s^2$ there. At zero the corresponding order is $m_H$, since each of $Z,\mathcal U,\mathcal V$ has a simple pole on $H_O$. No other parameter contributes. We detail the absence of cancellations.

At a smooth finite parameter away from zero, the cubic cover is connected by the divisor of $Y$ and the order-nine ramification class, or directly by the fact that $3(\widehat P-O)$ is nonprincipal on a smooth hyperelliptic curve of genus four with these marked points. Thus the three characters separate the terms and $1,Z$ are independent. At $s=\pm1$ on the outer elliptic curve the evaluation of $Y$ is nontrivial: the divisor of $Y/Z^3$ is three times the difference of two distinct points by the outer equation, so it is not a cube. Again the characters separate. At the four other sixth roots and at infinity the Kummer lift of the central component splits over $E$. This follows by writing the two reduced roots as cubes of two numbers of product minus the abscissa and sum $-A_{\rm ell}/3$ when $A_{\rm ell}^3=27D^3$, where $A_{\rm ell}=-3(s^2+2)$. At infinity use sum one and the scaled abscissa. The two numbers require at most a quadratic extension, so cubeness descends. On $H_O$ the leading evaluation is likewise split over $E$ by the dominant square-equals-cube term. Hence each lift of these components is defined over $E$. On each one the scaled leading terms multiplying $C,D_1$ are nonzero functions over $E$, while their constant coefficients lie in distinct Galois eigenspaces. They cannot cancel each other or a nonzero invariant part. The scaled leading coordinate for $Z$ is nonconstant on each component, including $sZ$ on $H_O$ by the exceptional parameter at zero. This proves the vertical orders, yielding $0=3i+9+3m_H-3N$ and (4).

Work now over the completion of the maximal unramified extension at $p$ and adjoin $\pi$ with $\pi^3=p$. This suffices for the ramified cubic field because the residue field is algebraically closed and $p\ne3$. Normalize $v(\pi)=1$ and let $\tau$ send $\pi$ to $\zeta\pi$ over the unramified field. The coefficient valuations of the invariant terms of (3) are zero modulo three, and those of the two other terms are respectively one and two modulo three, in some order. A minimal valuation in a nontrivial coefficient would reduce the horizontal orbit on the Kummer cover to a triple of one marked point on the quotient, already excluded. More explicitly the reduced horizontal divisor on the cover is the zero divisor of the reduced section in the basis of the pullback of $3O$, after scaling to have minimal coefficient valuation zero. This may be computed at the generic point of the residue parameter, where the cover is smooth. A sole $\mathcal U$ or $\mathcal V$ reduces to the pullback of $3\widehat P$ or $3\widehat{-P}$, and the sole constant to the pullback of $3O$.

Thus after invariant scaling the polynomial coefficients are integral, $\bar B_1\ne0$, $C,D_1$ reduce to zero, and the pair $B$ has graph $Z=-\bar A/\bar B_1$. Here bars denote reduction. Let $k_0>0$ be the smaller of the Gauss valuations of $C,D_1$, necessarily prime to three. Denote by $c$ the nonzero reduction of that polynomial divided by $\pi^{k_0}$. We regard it as a homogeneous polynomial of degree $N-2$ on the $s$-line, using $s^{-N+2}c$ in the chart at infinity. By (4),
$$
          \sum_{s\ne0}\operatorname{ord}_s c\le i,              \tag{5}
$$
since if $m_H=0$ the polynomial is also divisible by $s$.

At an ordinary root of order at least two in §2 the normalized $B_1$ coefficient is a unit in the local ring, using $s^{-N+1}B_1$ at infinity. Otherwise the normalized $A$ would vanish as well since the reduced graph has finite scaled ordinate $Z$ there. The whole central or smooth fibre component would then occur in $C_*$, impossible by §4 of `degree9.md`. Indeed (3) is a local equation of the closure after clearing the vertical orders of §3 and the valuation-ring scalar. There is no residual vertical term to subtract at these components, by the orders already checked on the characteristic-zero surface.

## 4. A local constraint from the genus of the reduced curve

Fix one ordinary root of order $m\ge2$ and a point of the Kummer cover over it. The lift is étale here. The formal neighbourhood can be taken over the unramified base, with coordinates $u$ a translated base parameter and $W$ the hyperelliptic ordinate, using the scaled chart at infinity. Indeed the derivative in $Z$ of the signed hyperelliptic polynomial is a unit by §2. Solve for $Z$ as a series in $u,W^2$ in this chart. The other two coordinates $\mathcal U,\mathcal V$ are units lifted by Hensel. We always use their scaled versions at infinity.

The equation $f=0$ now takes the form
$$
                         y^2=g(u),                             \tag{6}
$$
after an invertible formal coordinate change, with coefficients in the cubic valuation ring $R$. To see this, $f$ has second derivative a unit in $W$ at the point, since the invariant linear term in $Z$ has unit coefficient. Its critical ordinate $W_*(u)$ is determined uniquely near zero, and $f-f(u,W_*)$ is a square of $W-W_*$ times a unit. Take the square root of the unit and put $g=-f(u,W_*)$. These constructions give a local equation finite over the parameter, so no other vertical divisor is present. The reduction of $g$ has order $m$, by the graph equation and the unit derivative in $Z$. Moreover
$$
    v_{\rm Gauss}(g-\tau g)=k_0,\qquad
 \operatorname{ord}_u\overline{(g-\tau g)/\pi^{k_0}}
                  =\operatorname{ord}_s c.                  \tag{7}
$$
In fact the critical ordinate for the invariant part is identically zero. The change from evaluating there to evaluating at $W_*$ has valuation at least $2k_0$. At order $k_0$ only one of $C,D_1$ contributes, multiplied by the corresponding unit evaluated at $W=0$ and a nonzero root-of-unity difference. This proves (7).

**Local normalization assertion.** In (6), $g$ is a square times either one or a single linear factor $u-b_0$ with $b_0$ in the maximal ideal. Here a square includes a unit square in $R[[u]]$.

To prove this, let $\mathcal Y$ be the normalization of the closure of the chosen lift in the proper surface family. It is a normal proper model of its generic normalization. After any needed finite extension of the valuation field take the normalization anew. The reduced special curve of this model is connected and has arithmetic genus at most one. Here are details that also cover possible multiplicities away from our point. Resolve the rational map to the proper model from the regular model of the normalization in `degree6.md`, §1, by point blowups as described in §4 of `degree9.md`. The resulting proper birational morphism to $\mathcal Y$ gives an injection on first cohomology of the structure sheaf by normality and Leray. The source has torsion-free first cohomology, since it starts with a connected reduced special fibre on the regular Legendre or projective-line model and point blowups preserve that cohomology. The torsion-free assertion on the starting model follows by the exact sequence for multiplication by a uniformizer and lifting the constant functions. It follows that $H^1(\mathcal Y,\mathcal O)$ is torsion-free of rank at most one. Also $H^2(\mathcal Y,\mathcal O)=0$ by the corresponding exact sequence, vanishing on a curve and Nakayama. Thus $h^1$ on the special fibre is at most one, and passage to its reduction can only decrease it by the nilradical sequence. Connectedness follows from the proper birational map and the connected special fibre of the source.

We need the action on this reduced curve as well. The semilinear element of inertia corrected by a power of $\sigma$ as in `degree9.md`, §4, preserves the chosen lift and acts on the normal model by functoriality of normalization. It has a fixed point on the special curve by the rational point of the normalization. After an auxiliary finite Galois extension one takes a 3-power inertia element inducing the original generator on the cubic field. Its action still maps equivariantly to a nontrivial power of $\sigma$. It thus sends the chosen point of the ambient residue surface around three distinct points.

In $R[[u]]$ remove the square part of $g$ by Weierstrass preparation and factorization, and call the degree of the squarefree distinguished part $n$. All its roots reduce to zero. For $n>0$ the local normalization is the double cover given by this remaining part. Indeed that equation is Cohen–Macaulay and regular in codimension one since the branch divisor is reduced and there is no uniformizer factor. The resulting normal finite birational algebra computes the completed local normalization, using that normalization commutes with completion for these excellent rings. For $n=0$ it is split into two smooth branches. For positive $n$ the reduced special curve at the point therefore has local equation $y^2=u^n$ up to a unit square. The integer $n$ is unchanged under finite scalar extension.

If $n\ge3$, the difference between the local delta invariant and the number of branches less one is at least one. Indeed the delta invariant is $\lfloor n/2\rfloor$, seen by separating the two branches if $n$ is even or by the parameter $u=t^2,y=t^n$ if odd. The three distinct conjugate points would already force arithmetic genus at least three by the normalization sequence. More explicitly, the arithmetic genus of a connected reduced curve is the sum of the genera of its normalized components, the first Betti number of the incidence graph of components and singular points, and the sum of the nonnegative differences $\delta_x-(r_x-1)$ for the branch numbers $r_x$.

For $n=2$ the three points are nodes. Their branches lie only on components over $B$, because the point chosen is an ordinary root, away from all vertical components and $O$. There are either one or three such components, since $B$ is irreducible and the cyclic cubic pullback is connected or split. Each occurs with multiplicity one, as its pushforward is part of $3B$ and the special cycle is invariant. The normalization of the total closure is an isomorphism generically on such a component, also seen directly from the simple reduced local graph equation there. If the nodes are self-intersections they contribute at least three circuits. Otherwise the three components are cyclically permuted and the three nodes between them form a triangle. In a connected graph of first Betti number at most one this would be the unique circuit. A rotation of this triangle cannot have a fixed point anywhere in the graph, since every attached tree has a unique point of attachment. This contradicts the fixed point on the reduced curve, which would fix its component vertex or its singular-point vertex. Consequently $n\le1$, proving the local normalization assertion. The lone root when $n=1$ is defined over the initial cubic valuation field by uniqueness.

## 5. The tame comparison

For completeness we prove the needed power-series estimate. Let $R$ and $\tau$ be as in §3, with uniformizer valuation one and $\tau\pi=\zeta\pi$. For a series of nonzero reduction of order $m=2a$ or $2a+1$, $a\le14$, satisfying the local normalization assertion and $g\ne\tau g$, put
$$
 h_0=v_{\rm Gauss}(g-\tau g),\qquad
             E_*=\operatorname{ord}_u\overline{(g-\tau g)/\pi^{h_0}} .
$$
Then
$$
                           a\le 2E_* .                         \tag{8}
$$

For even $m$, write $g=H^2$. The factor $H+\tau H$ reduces to twice a series of order $a$, so $E_*\ge a$. For odd $m$, write $g=(u-b_0)H^2$ with $\operatorname{ord}\bar H=a$. If $b_0$ is invariant the same argument applies. Otherwise translate by the average of $b_0,\tau b_0,\tau^2 b_0$. This invariant translation reduces to zero and does not change any of the orders in question. Now $\ell=v(b_0)>0$ is prime to three since the invariant summand of $b_0$ has been removed.

In the $\pi$-adic completion of $R[[u]][u^{-1}]$ put
$$
             G=H(1-b_0/u)^{1/2},\qquad H=\sum_{i\ge0} h_i u^i .
$$
The binomial coefficients are integral since 2 is invertible. Reduction is to Laurent series. Using $g=uG^2$ and the order $a$ of $\overline{G+\tau G}$ shows that $G-\tau G$ has Gauss valuation $h_0$, and its reduction after division by $\pi^{h_0}$ has initial exponent $-J$, where $J=a+1-E_*$. Assume for a contradiction that $a>2E_*$. Set
$$
 N_*=\min_i(v(h_i)+i\ell),\qquad d=\max\{i:v(h_i)+i\ell=N_*\}.
$$
Then $d\le a$, $2J>d+2$. The coefficient of $u^k$ in $G$ has valuation at least $N_*-k\ell$. At $k=-J$ this forces $h_0\ge N_*+J\ell$. For $1-J\le k\le d$ with $3\nmid N_*-k\ell$ its term at valuation $N_*-k\ell$ must therefore vanish; a nonzero term at that valuation would survive subtraction of the conjugate. Explicitly these vanishing equations have matrix, up to invertible row and column scalings,
$$
             M_{ki}=4^{i-k}(-1)^{i-k}{1/2\choose i-k},
             \quad 0\le i\le d,
$$
setting entries with $i<k$ to zero. In fact the unknown leading coefficients are those of $h_i$ at valuation $N_*-i\ell$, and the other column and row scalings are powers of the nonzero leading residue of $b_0$ and of 4. At least the entry for $i=d$ is a nonzero unknown.

The permitted rows omit just one residue class modulo three. It suffices to take $J=\lfloor(d+2)/2\rfloor+1$ since the actual row range contains this one. For $0\le d\le14$ and each of the three omitted classes the first $d+1$ permitted rows have nonzero determinant with prime factors below 61, by `python3 -B odd_cluster.py` with transcript `odd_cluster.txt`. This uses the integer entries $1$ for difference zero and $-2\binom{2j-2}{j-1}/j$ for positive difference $j$. The matrix therefore has full rank at every prime in use, a contradiction.

One can also check the rank directly. Reverse the columns, remove powers of $-4$ from rows and columns, and put $t=d-k$. The entries are $\binom{1/2}{t-j}$ for $0\le j\le d$. Our selected $t$ are distinct integers between 0 and 22. Remove from each row the nonzero factor
$$
 \binom{1/2}{t} \bigg/ \prod_{h=1}^d(1/2-t+h).
$$
The columns are evaluations of the degree-at-most-$d$ polynomials
$$
       t(t-1)\cdots(t-j+1) \prod_{h=j+1}^d(1/2-t+h).
$$
These polynomials are a basis by evaluation at $0,\ldots,d$, where the resulting triangular matrix has nonzero diagonal. The bounds $d\le14$, $t\le22$, $p\ge61$ ensure all the stated factors are units. This proves (8).

Applying (8) to (6) with (7), and summing over the ordinary roots, gives
$$
              \sum_{\rm ordinary} a
           \le 2\sum_{\rm ordinary}\operatorname{ord}_s c
           \le 2i
$$
by (5). This contradicts (2). The zero class is excluded, completing the degree-nine argument.
