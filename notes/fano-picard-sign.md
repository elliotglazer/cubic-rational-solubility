# The sign on the single unit direction in the Picard period argument

This note supplements fano-picard-exchange.md and fano-picard-phases.md. It treats a varying compact source of genus at most two and includes the area bound needed for the simple abelian surface possibility. The order-two sign is allowed to ramify arbitrarily often a priori.

## 1. Statement and labels

Use the situation of §1 of fano-picard-exchange, with $M=3^d c$, $d\ge3$, and with **even valuation of $c$ at every inert prime**. In particular this applies to $M=27,81$. Allow either sign on the residual unit line. Then the period on a compact base of genus at most one is constant when the cubic branching described below has no mixed order-six point with a simple root parameter. In genus two the argument also gives a uniform area bound under the same assumption. Section 5 treats further cases where this extra assumption is unnecessary.

The principalization in fano-picard-phases §6 acts on the principal lattice modulo $\lambda$ by $\operatorname{diag}(\pm1,1,1)$ in three mutually perpendicular directions of norm $-1$. The Picard Jacobian and its four finite labels are interpreted as in paper/picardrestriction.tex, after a finite cover if necessary. Geometric simplicity among deck subfactors is part of the hypotheses. There are exactly three norm-$-1$ directions in the residual space, the partition directions of fano-picard-phases §1. Number them there as $d_0,d_1,d_2$, with $d_0$ the distinguished unit line. The nontrivial sign acts projectively as the double transposition $(12)(34)$. The order cover $Z\to B$ is therefore of degree at most two. If it has degree one the claims follow from fano-picard-exchange §6. In the other case denote its involution by $\tau$. The proof below works on the normalization of each cover with its points filled in.

In the affine coordinates $t_1=x,t_2=y,t_3=0,t_4=1$ on $Z$,
\[
                       \tau(x,y)=(1-y,1-x).
\]
We may assume $x+y\ne1$ identically. Otherwise the reflection $T\mapsto1-T$ lifts to an involution on the Picard curve fixing $Y$ and commuting with the deck. The quotient has genus one, by writing its equation in $(T-1/2)^2$ and $Y$, contrary to geometric simplicity. Constant configuration is excluded throughout.

Take the connected root cover $D$ of $Z$ from fano-picard-phases §§2–3 with
\[
 u^3=x,\quad v^3=y,\quad p^3=x-1,\quad q^3=y-1,\quad w^3=x-y.
\]
In particular $P=u/q,Q=v/p,w$ are in $\mathbf C(Z)$. Write $A=[x]=[y-1]$, $B_1=[y]=[x-1]$ in the group modulo cubes. All claims there about the types and the simultaneous phases hold on $Z$ by the same positive-sign argument, including comparisons across the two sheets. The type-0, type-1, type-2 ramifications have respective nonzero valuation profiles $(i,i),(i,0),(0,i)$ in these two classes.

Choose the root constants as in (1) of that note. Then $\tau(P)=1/P,\tau(Q)=1/Q$. Indeed at type 0 their values are one, while at type 1 the value of $Q$ is $-1$ and at type 2 the value of $P$ is $-1$. The types are preserved and these conditions fix the root multiplier whenever the corresponding type occurs. For an unused root we can arrange this directly by rescaling. Also $\tau(w)=w$ since $\tau$ has order two. The two classes in the Kummer span are individually fixed by $\tau$, so the group of $D/B$ is an abelian extension of the order-two group by the Kummer deck group. The unique order-two lift, again denoted $\tau$, acts by
\[
             (u,v,p,q,w)\longmapsto(-q,-p,-v,-u,w).
\]
Indeed the possible extra cube roots on $u,q$ agree by the action on $P$, and are one since the square is trivial. Likewise on $v,p$.

## 2. The fifth elliptic map

Use $\omega_1,\ldots,\omega_4$ of fano-picard-phases §4 and put
\[
 \Omega=-\omega_1+\omega_2+\omega_3-\omega_4,\qquad
 F_5=(-u q/w,v p/w),\qquad t=-\frac{x(y-1)}{x-y}.
\]
The two cubes in $F_5$ are $t,1-t$, and $t\in\mathbf C(B)$. Write $\omega_5=F_5^*(dU/V^2)$ on the Fermat cubic $U^3+V^3=1$. The involution exchanges $\omega_1,\omega_2$ with negatives, and likewise $\omega_3,\omega_4$, so $\Omega$ and $\omega_5$ are invariant. Their order-three characters are opposite. Consequently the product descends as a meromorphic quadratic differential $\Xi$ on $B$.

First exclude constant $t$. Here $t\notin\{0,1,\infty\}$ and $y=(1-t)x/(x-t)$. The three cube-class relations for $P,Q,w$ imply
\[
 [x]=[x-1]-[x-t],\quad [x-1]=[x]-[x-t],\quad
 [x]+[x-1]-[x-t]=0 .
\]
Thus all three classes vanish on $Z$. The resulting map from $Z$ to the smooth curve with function field
$\mathbf C(x)(\sqrt[3]x,\sqrt[3]{x-1},\sqrt[3]{x-t})$
is equivariant for an involution of that curve. This follows by applying $\tau x=t(x-1)/(x-t)$ to the roots, which are taken to constant multiples of monomials in them. This standard abelian cover has degree 27, four branch values of index three, and genus ten. Each of the two fixed values of the involution on the $x$-line is outside these four. On the fibres the action has linear part
\[
               (a,b,c)\longmapsto(b-c,a-c,-c),
\]
so at most three fixed points per fibre. Riemann--Hurwitz gives quotient genus at least four, impossible for a nonconstant map from $B$.

Let $r$ be the number of branch values on $B$ for the cubic part of the cover $D/B$, i.e. pure order-three points and mixed order-six points counted once each. They are precisely the points above which the local degree $e$ of $t$ over $0,1,\infty$ is not divisible by three. Indeed the two coordinate roots of $F_5$ transform by the two opposite sum characters, and the sum is nonzero on each of the three possible inertia directions. At the three types the value of $t$ is respectively infinity, zero, one.

The signed differential $\Omega$ vanishes to order at least three upstairs at every such point by fano-picard-phases §4. At a pure order-three point $\omega_5$ has order at least one. In types 1,2 the vanishing coordinate of $F_5$ is the product of two vanishing roots divided by a unit. In type 0 use $w/(u q)$, a local parameter at infinity of the Fermat curve. In each case the order of this parameter is the sum $a+b$ of the two small-coordinate root orders of fano-picard-phases §4, so $e=a+b\ge2$ there. At a mixed point the order upstairs of the parameter is $2e=a+b$. In type 0 both small coordinates change by a factor with limit $-1$ under the sign, making $a,b$ odd. In type 1 the two vanishing coordinates are exchanged up to sign, so $a=b$, and likewise in type 2. The two orders are congruent modulo three. Thus unless $a=b=1$ we have $e\ge2$, and at type 0 even $e\ge4$.

More precisely, on the intermediate cyclic cubic cover of $B$ for the sum character, $\omega_5$ has order $e-1$ at each branch. Also $\Omega$ has order at least three there at a pure branch, and at least one at a mixed branch. At a mixed branch with $m=\min(a,b)$ the fine estimate for $\Omega$ upstairs is at least $4m-1$, whence at least $2m-1$ on that cubic cover. The product on $B$ has therefore
\[
  3\operatorname{ord}\Xi+4
     =\operatorname{ord}_{\rm cubic}\Omega + e-1 .
\]
This gives regularity for pure branches. At mixed high branches with $a=b=e\ge2$ it also gives regularity. At mixed type 0 with $e=4$ and $\min(a,b)=1$ it gives regularity but no excess. For the quantitative bound we shall exclude in addition the latter case and any larger imbalanced mixed type 0 with $\min(a,b)=1$. Thus the assumption for the estimate below is **no mixed point with $\min(a,b)=1$**, not just the simultaneous pair. At order-two points outside these both forms descend separately and are regular.

Suppose $\Xi\ne0$, and impose that assumption. At each of the $r$ points the order of $\Omega$ on the sum cover is at least three. Hence
$\operatorname{ord}\Xi\ge (e-2)/3$.
For a point over $0,1,\infty$ outside the $r$ values, $3\mid e$ and $\operatorname{ord}\Xi\ge e/3-1$ since both forms descend locally and the fifth map has that much ramification. At other points $\operatorname{ord}\Xi\ge e-1$. By Riemann--Hurwitz applied to $t$,
\[
  2g(B)-2 =\sum_{t=0,1,\infty}(e/3-1)
                         +\sum_{\rm other}(e-1)
                 \le 4g(B)-4-r/3 .
\]
Thus $r\le6g(B)-6$. More generally, if there are $b_*$ bad mixed branch values with $\min(a,b)=1$, the same calculation for the meromorphic quadratic differential gives
$r\le6g(B)-6+2b_*$.
The possible simple pole of $\Xi$ at a mixed point with $a=b=1$ cannot be discarded. The threshold for descent of a quadratic differential through an index-six map is ten upstairs.

## 3. The identically zero case of the differential

The case $r=0$ will be handled separately by area. Suppose $r>0$ and $\Xi=0$. Then $\Omega=0$ since $t$ is nonconstant. The rank-two Kummer span is impossible by the deck translation contradiction in fano-picard-phases §5. For rank one only one type of ramification can occur.

If this is type 0, replace $\Omega$ by $\omega_3-\omega_4$. This form is also invariant for the involution and has the vanishing estimates above by the paired difference at type 0. It is not identically zero by the matching argument of paper/picardrestriction.tex. Thus we have the same quantitative estimate for $r$ as above.

For the other types we may assume type 1 by exchanging labels 1 and 2, retaining the sign permutation. This case needs a different argument because the separately matched differences are no longer invariant for the sign. Choose $p,v$ so that at a type-1 point $p=-1,v=1$. This is possible because $Q_1=-1$ and now $p,v\in\mathbf C(Z)$. Also $w_1=-1$. Use the projective Fermat cubic $X^3+Y^3=Z^3$ with origin $(0:1:1)$. Put
\[
 G_1=(u:-p:1),\quad G_2=(q:1:v),\quad
 G_3=(u:-w:v),\quad G_4=(-q:p:w).
\]
These are obtained by cyclic permutations of $(X,Y,-Z)$ on the first four maps, hence with the same pulled-back differentials. All four values at the chosen point agree with the origin. The identity $\Omega=0$ therefore implies
\[
                          G_2-G_1=G_4-G_3 .
\]
Inversion on this model is $(X:Y:Z)\mapsto(-X:Z:Y)$. Write
\[
  S=p+v,\quad C=u+q,\quad k=(S/C)^3,\quad
  a=(pq-uv)/C,\quad b=(up-qv)/C .
\]
Neither $S$ nor $C$ is identically zero since $x+y\ne1$. The chords through $G_2,-G_1$ and $G_4,-G_3$ respectively have equations
\[
               (S/C) X=aY+Z,\qquad
               w(S/C) X=-wY+bZ .
\]
Their third points on the cubic agree, counting multiplicity. The endpoints are generically distinct by the same condition on $x+y$. Moreover the common third point specializes to the origin at the chosen branch. In particular generically $Y\ne0$, and $k\ne1$ since otherwise the first chord would already have a third point with $Y=0$.

Put $r_0=Z/Y$ at the third point, $s=a+r_0$. The three roots of
\[
                            (a+z)^3+k(1-z^3)=0
\]
are $v,-p,r_0$. Also $w(s+1)=b r_0$ by the two chords. To avoid a clash with the branch count denote $r_0$ by $R$ in the finite calculation below. If $R^3=1$ identically, $R=1$ by specialization and then $s=0$. The common third point is the origin, so $G_2=G_1,G_4=G_3$. The first gives $q=vu,\ p=-1/v$, the second gives $w=-v^2$. Using $w^3=u^3-v^3$ and $u^3=1-1/v^3$ forces $v^6=-1$, impossible for a nonconstant curve.

Otherwise $k=s^3/(R^3-1)$. Write
\[
 \begin{split}
 J&=R^3-1,\quad L=s^3-J,\quad a=s-R,\\
 N&=R L-3aJ,\quad T=NR-3a^2J .
 \end{split}
\]
Vieta gives $p-v=N/L$, $-pv=T/L$, and $b=N/L-a$. Since $w^3=1+p^3-v^3$, the two functions $R,s$ satisfy
\[
      ((N-aL)R)^3-(s+1)^3 (L^3+N^3-3NTL)=0 .
\]
These are functions on $B$ since $a,b,k$ and the remaining third-root ratio $R=p-v+3a/(k-1)$ are unchanged by both deck operations. They cannot both be constant, since then $p-v,pv$ are constant. The factor $R-s-1$ is impossible. Indeed it gives $a=-1$, so the first chord passes through the origin, neither of its two endpoints generically. This was just excluded.

The other two factors, monic in $R$, have degrees six and eight respectively, are absolutely irreducible and have normalization genera at least three and six. This suffices even in genus two. Here is a reproducible short verification, with integer identities and reductions using only the indicated prime. The operations below use SymPy.

```python
from sympy import symbols, Poly, factor_list, expand, discriminant
s, R = symbols('s R')
a, J = s-R, R**3-1
L = s**3-J
N = R*L-3*a*J
T = N*R-3*a**2*J
F = expand(((N-a*L)*R)**3-(s+1)**3*(L**3+N**3-3*N*T*L))
f = Poly(F, R, s).exquo(Poly(R-s-1, R, s))
factors = sorted((p.degree(R), p.as_expr()) for p, m in f.factor_list()[1])
assert [d for d,_ in factors] == [6,8] and expand(f.as_expr()-factors[0][1]*factors[1][1]) == 0
for (d,p), (i,j,n) in zip(factors, [(10,2,16), (8,8,26)]):
    assert Poly(p, R).LC() == 1
    assert Poly(p.subs(s,2),R,modulus=5).is_irreducible
    tangent = sum(c*R**a*s**b for (a,b),c in Poly(p.subs(R,R+1),R,s).terms() if a+b<=2)
    assert expand(tangent - (9*R*(R-2*s) if d==6 else 9*R*(3*R-s))) == 0
    D = Poly(discriminant(p,R),s).exquo(Poly(s**i*(s+1)**j,s))
    D5 = Poly(D.as_expr(),s,modulus=5)
    assert D.degree()==D5.degree()==n and D5.is_sqf and D5.eval(0) and D5.eval(-1)
print("verified")
```

Monicity and irreducibility after specialization prove irreducibility over $\mathbf Q$. At $(R,s)=(1,0)$ the two distinct rational tangents give rational smooth points after one blowup, hence geometric irreducibility. Each of the indicated $n$ simple discriminant roots gives one unit of ramification for projection to $s$ in the normalization, since a simple discriminant zero is simple ramification at a smooth point. Equivalently use the discriminant-index formula over the local DVR. Thus the genus is at least $1-d+n/2$. The argument for the remaining type is thereby complete.

## 4. An area identity and the sign cost

Write $h$ for the degree on $D$ of the configuration map
\[
                     [x:y:1]\ \text{ to }\mathbf P^2
\]
and $h_0=h/3$. More precisely take the morphism
$[u:p:v:q:w:z]$ with $z=1$ on the displayed affine chart and extend it from the function field. It pulls the hyperplane class back to degree $h_0$, since $[u^3:v^3:z^3]$ has no basepoints on this image and all pair differences have the same homogeneous description.

The period area divided by $2\pi$ on $D$ is $2h_0$. Here is a verification. A generator of the minority differential line for the Picard model is $dT/Y$. Its squared Hodge norm, up to a fixed scalar, is
\[
           I=\int_{\mathbf C}\prod_{i=1}^4|T-t_i|^{-2/3}\,dA(T).
\]
In a chart multiply the four affine points by an arbitrary common scalar so their coordinates extend regularly without all becoming equal at the limiting point. Under scaling by $b$, $I$ multiplies by $|b|^{-2/3}$. Thus it defines the squared norm for the cube root of the configuration hyperplane class, equivalently use the cubed local frames for an ordinary line bundle of degree $h$. In each chart $I$ is bounded below by a positive constant and bounded above by a constant times $1+|\log|\pi||$ in a local parameter $\pi$. For the upper bound infinity is integrable. Split a bounded region by closest finite point $t_i$. At most two other points can lie near $t_i$ at a limit since not all four coincide. Down to a disk of radius the minimum separation divided by two the integrand is bounded by a constant times the inverse square of distance to $t_i$. On the smaller disk use the same bound for the other two factors with the radius in place of that distance, integrating the remaining inverse two-thirds power. The minimum separation decays at worst by a fixed power of $|\pi|$. The lower bound follows from an annulus avoiding all the points.

The ball area form is $-2dd^c\log I$, with the convention of fano-picard-angle §3, because periods of this differential span the negative line. The curvature measure has no atom at a puncture, since the subharmonic potential $-\log I$ extends and has sublogarithmic growth, hence zero Lelong number. Integration gives the asserted area by the degree of the line bundle. None of this requires a global choice of the differential up to a cube root.

Let $s_0$ be the number of fixed points of $\tau$ on $D$. We have
\[
                              s_0\le h_0.                       \tag{1}
\]
At a fixed point of the projective root map the image is either in the $+1$ eigenspace, where $u+q=p+v=0$, or in the $-1$ eigenspace, where $u=q,p=v,w=z=0$. Points of the first kind are common zeros of two degree-$h_0$ sections. At a point of the second kind $u,p$ are nonzero and $u=\epsilon p$ for some cube root $\epsilon$ of one. Since $u^3-p^3=v^3-q^3=z^3$, both $u-\epsilon p$ and $q-\epsilon v$ vanish to order at least three. Thus for
\[
                         \phi=(u+q)/(p+v)
\]
the fibre over $\epsilon$ receives multiplicity at least three there. The function cannot be identically a cube root of unity. For $\phi=\epsilon$ the pairs $(u,q)$ and $(\epsilon p,\epsilon v)$ have the same nonzero sum and sum of cubes, hence the same product. Both possible identifications contradict the original configuration. An identically zero sum would imply $x+y=1$, already excluded. The sum of the numbers of points of the second kind over all three $\epsilon$ is therefore at most the degree of $\phi$, even when it is constant. Subtracting the common zeros of the two sections proves (1).

Let $n=[D:B]$ and let $c_0$ count the translation ends on $D$. The possible finite period ends are exhausted by this cover. Indeed pure order three and the order-three parts of mixed ends in fano-picard-exchange §§2–3 have nontrivial diagonal projective first digit on the ordered model. This follows by taking the square for mixed ends, and using the two distinct eigenvalues differing by $\lambda$ times a unit. Ordered first-digit monodromy is precisely what the root cover kills by the braid formula. All order-two parts have negative sign and are killed by the ordering. Schwarz--Pick after filling these ends, together with Riemann--Hurwitz, gives
\[
                  2h_0\le n(2g(B)-2)+s_0+2nr/3+c_0 .
\]
Here an index-six point contributes $n/6$ to $s_0$ and $4n/6$ through the cubic count, as required.

For the cusp estimate use the lattice $K$, not the principalized lattice. The primitive translation shifts and height calculation of fano-picard-angle §3 hold by fano-picard-exchange §§2–4, but one can use any $D_0<9\sqrt3$ since the squared pairing of distinct cusp vectors is at least $81$. No area has to be reserved for finite centers in this estimate. In particular
\[
                  2h_0\ge\frac{9\sqrt3}{2\pi}c_0.
\]
As $4\pi/(9\sqrt3)<1$, combining with (1) yields
\[
       \left(1-\frac{4\pi}{9\sqrt3}\right)h_0
                 \le n(2g(B)-2+2r/3).                           \tag{2}
\]
If $r=0$ this directly gives the result. Otherwise apply §2 or §3 to bound $r$ by $6g(B)-6$ under the stated mixed-point restriction. This proves the claim, with a uniform area bound on genus two.

## 5. Remaining mixed points

For the record the signed-differential estimate alone, without the extra restriction, is
\[
                  r\le 6g(B)-6+2b_* .
\]
Section 3 fully excludes the rank-one, type-1 or type-2 case with identically zero signed differential regardless of mixed points. The rank-two case with identically zero differential was already impossible. The remaining question in this approach is how to handle the simple-root mixed points.
