# The canonical genus-two pencil of the signed model. Excluding branched bisections

Assume (4) and (5) in fano-signed-cover.md over the function field of a smooth geometrically integral curve $\Gamma/\mathbf Q$ of genus at most one, with Zariski-dense rational points. Assume $u$ nonconstant. This note introduces another pencil, independent of $s$. Its coordinate
\[
                    t=\frac{1+3u^2}{3uz}
\]
is the trace in §3 of fano-signed-arithmetic. I obtain the following restriction on branching of the class of $Y$ over $E(\Gamma)$.

* If $t$ is nonconstant its degree is even.
* If $t$ has degree two, the only possible quadratic divisor on the genus-two generic fibre coming from such a curve is a hyperelliptic pair. In this case $Y$ has no geometric branch points. If $\Gamma=\mathbf P^1$, then $Y$ is a cube over $E(\Gamma)$.
* If $Y$ has geometric branch points then $t$ is nonconstant of degree at least four.

## 1. Equations

Use the cubic with roots $\alpha_i$ in §3 of fano-signed-arithmetic. They are permuted by a cyclic group, so its discriminant is a square. With
\[
 h=t^3,\qquad v=1/(3u),\qquad n=-3v^2=s^{-2},\qquad k=n-1,
\]
the elementary symmetric functions are $t,(t^3+k)/(3t),n/3$. Thus the discriminant is $-G(k)/(27h)$ for
\[
              G(k)=h(h-9-6k)^2+4k^3 .
\]
If $y$ is 108 times its square root, our genus-two curve $C/\mathbf Q(t)$ and its two elliptic quotients are
\[
\begin{array}{rl}
 C:& y^2=-432 G(-3v^2-1)/t^3,\\[1mm]
 E_1:& y^2=x^3-108t^2 x^2-432t(h-9)x-432(h-9)^2,\qquad x=-12k/t,\\[1mm]
 E_2:& w^2=t n G(n-1),\qquad w=t^2 v y/12 .
\end{array}
\]
Indeed $G$ has discriminant $-3888 h^2(h-9)^3(h-1)$ and $G(-1)=(h-1)^2(h-4)$. The involutions giving the quotients are $(v,y)\mapsto(-v,y)$ and $(v,y)\mapsto(-v,-y)$. The origin chosen on $E_2$ is $n=0$. With $c=(h-1)^2(h-4)$ and $b=-12(h^2-3h-1)$ its Weierstrass coordinates are
\[
 X_2=tc/n,\quad Y_2=tcw/n^2,\quad
 Y_2^2=X_2^3+tbX_2^2+12t^2(3h-1)cX_2+4t^3c^2.
\]
In the discriminant expression the factor $h$ is cubic but not square; in particular the indicated twists are essential.

At a geometric branch point of $Y$ we have $s=\pm1$, $n=1$ and $t^3=9$ by cancellation in §2 of fano-signed-arithmetic. This forces $t$ nonconstant. If $t<0$ is real and the coordinates are finite then $k=-3v^2-1<0$ and $G(k)<0$, contrary to $y^2=-432 G(k)/h$. Thus the nonconstant map $t:\Gamma\to\mathbf P^1$ has even degree, since a generic negative real fibre consists of conjugate pairs.

## 2. Exact Mordell–Weil lattices over the rational parameter

Write $\lambda=\zeta-\zeta^2$, $r_i=\zeta^it$ for $i=0,1,2$. In this note indexed $r_i$ refer to these parameters only. The sections
\[
 \begin{split}
 A_i&:\ (x,y)=(-12r_i(r_i-2)/t,\ 12\lambda((r_i-2)^3+1)),\\
 P_i&:\ (n,w)=((r_i-1)^2,\ t^2(r_i-1)((r_i-2)^3+1)),\\
 Q&:\ (n,w)=(1,\ t^2(h-9))
 \end{split}
\]
are on $E_1,E_2,E_2$ respectively, by substitution. With $A=A_1-A_2$ and $P=P_0$, one has
\[
 E_1(\mathbf Q(t))=\mathbf Z A,\qquad
 E_2(\mathbf Q(t))=\mathbf Z P\oplus\mathbf Z Q.
\]
In the elliptic surface normalization $\langle R,R\rangle=2\chi+2(R.O)-\sum \mathrm{contr}_a(R)$ the respective heights are
\[
              6m^2,\qquad (12j^2+9(k'+j)^2)/10
\]
for $mA$ and $jP+k'Q$. Here $k'$ is an integer, unrelated to the coordinate $k$.

### First quotient

The singular fibres are $I_3$ over $h=9$ and $I_1$ over $h=1$, three of each. This follows immediately from the nodal cubics and $G$'s discriminant, using the stated Weierstrass coordinates at zero and dividing $x,y$ by $t^2,t^3$ at infinity. Thus $\chi=1$ and the geometric rank is at most two by Shioda–Tate. Torsion injects into a nodal $I_1$ torus and a nonzero torsion section needs three nonidentity components at $h=9$ for height zero. Thus torsion is cyclic and killed by three. The points $x=0,\ y=\pm12\lambda(h-9)$ are flexes, so rational torsion is zero.

Each $A_i$ has height two, since it misses $O$ and all nonidentity components. Two different sections meet simply at infinity and at the single finite solution $r_i+r_j=2$. Indeed their $x$-difference is a nonconstant linear polynomial, their $y$-coordinates agree at that zero as $(r_i-2)^3=(r_j-2)^3=8$ there, and the leading normalized coordinates agree at infinity with nonzero ordinate. The pairings are therefore $-1$ for distinct indices. Complex conjugation takes $A_i$ to $-A_{-i}$, so the fixed rank is one and $A$ has height six. For any rational section the three $I_3$ component contributions are all equal over the Galois orbit. Its height is therefore an even integer, proving primitivity of $A$.

### Second quotient

The singular fibres are $I_5$ over $h=1$, $I_2$ over $h=4$, $I_3$ over $h=9$, and $I_0^*$ at infinity. In fact the discriminant is a nonzero constant times $t^6 c^2 h^2(h-9)^3(h-1)$. At zero use $(X_2-tc)/t^2,Y_2/t^3$, giving good reduction. At infinity divide $X_2,Y_2$ by $t^8,t^{12}$, yielding coefficients of valuations $1,2,3$ with distinct roots after removing these powers in the auxiliary cubic. The other listed fibres all have nodal cubic reduction. Thus $\chi=3$ and the geometric rank is at most $30-2-4-3(4+1+2)=3$. Torsion injects into the component group at infinity because the identity component is additive there. Nonzero torsion would have order two. But $G$ is irreducible over $\mathbf C(t)$: a root would give a nonzero two-torsion section on $E_1$. Thus $E_2$ has no torsion.

For verification here are the intersection and component calculations in detail.
* Each $P_i$ misses $O$. The section $Q$ has $Q.O=1$ from infinity alone. All four have identity component at infinity. At zero the shifted abscissas have distinct limits, $-8\zeta^i$ for $P_i$ and zero for $Q$.
* At $h=4$ all have nonidentity component, contributing $1/2$ per fibre for each pairing. At $h=9$ only $Q$ has nonidentity component, contributing $2/3$ to its square. In these assertions one uses $X_2=tc/n$ at $h=4$ and the double root $k=0$ at $h=9$.
* At $h=1$ the section $P_i$ with $r_i=1$ meets the identity component, since $c/n$ is a unit. The others and $Q$ have labels $2$ or $-2$ on $I_5$, with the two $P_i$ of the same label and $Q$ opposite. Indeed the critical abscissa of the reduced-node chart has expansion $-tc/3+O((h-1)^3)$. For $n=-3\zeta,-3\zeta^2,1$ its difference from $X_2$ has order two. The two tangent signs are read from $Y_2/(X_2+tc/3)$ at the limit. Using $w=\pm2t^2 n(n+3)$, the sign is positive for the $P_i$ and negative for $Q$. Thus the diagonal contributions and pair contributions on the same component are $6/5$, and opposite components contribute $4/5$.
* The $P_i$ and $Q$ are pairwise disjoint. For $P_i,P_j$ equality of $n$ away from zero requires $r_i+r_j=2$ and gives opposite nonzero $w$ there. For $P_i,Q$ it requires $r_i=2$, again with opposite nonzero $w$. In the singular charts at $h=4$ and $h=1$ the nonidentity points are distinguished by $X_2/c=t/n$ on the first and second blowup respectively. At infinity the three $P_i$ have distinct normalized abscissas $\zeta^i$, whereas $Q$ meets $O$.

The height matrix of the $P_i$ therefore has diagonal $21/10$ and off-diagonal $3/10$, so they span rationally. One has $\langle Q,Q\rangle=9/10$ and $\langle P_i,Q\rangle=9/10$. Consequently $\sum P_i=3Q$ by positive definiteness and torsion-freeness. Conjugation of constants permutes $P_1,P_2$, so $P,Q$ span the rational rank two.

To verify saturation, the pairings over $\mathbf Q(t)$ have denominators dividing ten. The $I_3$ denominators cancel across the orbit and the others divide ten. The determinant of the pairing on $P,Q$ after scaling by ten is $108$. Thus only two or three could divide the index. Divisibility of $jP+k'Q$ by three forces $3\mid j$ by the height formula and then $3\mid k'$ by the $I_3$ components of $Q$. Divisibility by two forces $j+k'$ even by the height formula. Finally $P+Q$ is not divisible by two at $t=3$ modulo seven, a smooth specialization: it is $(3,4)$ while the doubles are $O,(6,2),(6,5)$. This proves the lattice claims.

## 3. A uniform bound on both traces

Suppose $e=\deg(t)=2$. Denote by $R_i$ the two quotient points over $\mathbf Q(\Gamma)$ and by $T_i$ their group traces over $\mathbf Q(t)$. We use [Ulmer–Urzúa, Bounding tangencies of sections on elliptic surfaces, Theorem 7.1](https://arxiv.org/pdf/2002.01906#page=19). For a nontorsion section $U$ on a nonisotrivial minimal complex elliptic surface over a curve of genus $g$ with Euler characteristic $\chi$ and $\delta$ singular fibres, it implies
\[
 \sum_{\nu:\ U(\nu)=O(\nu)}\big((U.O)_\nu-1\big)
                                 \le 2g-2-\chi+\delta .
\]
Indeed at an intersection with $O$ the invariant Betti leaf through that point is the zero section, so the local index there is precisely the intersection multiplicity. At other points the index is at least one except possibly at singular fibres, where it is nonnegative.

For $E_1$ take the auxiliary point $L$ with $n=0$ over the at most quadratic extension adjoining $\sqrt{-3t(h-4)}$. For $E_2$ take $L$ with $n=\infty$ over the extension adjoining $\sqrt t$. Each pair of choices of $L$ differs by negation on the corresponding elliptic curve. Base change to a connected component $\Omega$ of the normalization of the compositum with $\Gamma$ over $\mathbf C$, of degree $N$ over the parameter line. Choose the sign so that
$\hat h_\Omega(R_i-L)\ge\hat h_\Omega(R_i)$ by the parallelogram identity. If the former is zero the desired trace height bound is immediate. Otherwise apply the tangency estimate to $R_i-L$. Both fibrations have multiplicative singular fibres and hence are nonisotrivial.

Away from the eleven values $0,\infty,h=1,4,9$, each intersection of $R_i$ with $L$ has even multiplicity. Indeed $n$ or $1/n$ respectively vanishes simply in the transverse direction along $L$, and $n=-3v^2$. With $g=g(\Omega)$, $\chi,\delta$ now those of the base changed surface, the intersection number is at most
\[
             2(2g-2-\chi+\delta)+11N .
\]
This uses $m\le2(m-1)$ for even positive multiplicities and one extra unit at each exceptional place. We have $\delta\le10N$ and $2g-2\le2N$, the latter by Hurwitz on the at most quadratic cover of $\Gamma$ branched over the pullback of at most four values. Thus the height formula gives
\[
 \hat h_\Omega(R_i)
 \le 2\chi+4(2g-2-\chi+\delta)+22N\le70N.
\]
Under a degree-$f$ extension of function fields the height scales by $f$. The two conjugates over the $t$-line have the same height, so by the norm triangle inequality
\[
                  \hat h_{\mathbf P^1}(T_i)\le 4\cdot70 <400 .
\]
This intentionally leaves slack for a simple finite check.

## 4. A finite test on the quadratic divisor

The pair of quotient pushforwards on $J(C)$ is an isogeny to $E_1\times E_2$ of degree four, with kernel isomorphic as Galois module to $E_1[2]$. Here are details. The pullbacks from the two quotients are injective since the double covers ramify. They have zero cross pushforward, as the two deck involutions differ by the hyperelliptic involution. Each pushforward composed with its own pullback is multiplication by two. Duality gives degree four for both combined maps. Their kernel on the pushforward side is precisely the image of the four $E_1[2]$ points by pullback. These arguments apply in the good finite characteristic fibres used below as well. There is no rational two-torsion on $E_1$ over $\mathbf Q(t)$ by §2, so the ordered pair $(T_1,T_2)$ determines the degree-two divisor class uniquely over this field. The origin in $\mathrm{Pic}^2$ is the canonical class, mapping to $(O,O)$ since the hyperelliptic involution negates both projections. A noncanonical effective divisor in degree two is the unique divisor of its class.

Write $T_1=mA$ and $T_2=jP+k'Q$. Signs can be reversed independently by the involutions of the curve. Use $m,j\ge0$, $k'\ge0$ if $j=0$. From §3 the following box suffices:
\[
 0\le m\le8,\quad 0\le j\le19,\quad |k'|\le57,\quad
                 12j^2+9(k'+j)^2\le4000 .
\]
It has 5,436 triples. If the divisor is not canonical, its quadratic algebra over $\mathbf Q(t)$ must be given by a square root of a squarefree polynomial $f(t)$ of degree at most four: for a genuine quadratic orbit this is Hurwitz using $g(\Gamma)\le1$, and for a repeated section one has the degenerate case of a double point. Repeated sections may be discarded here by the parity of the degree, since a rational section over $\mathbf Q(t)$ is impossible already for $t<0$.

The following finite test uses just $p=19$ and $K=\mathbf F_{19^2}$. A standard-library implementation is in checks/signed-bisections.py. These are all the steps:
1. Keep one representative from each conjugate pair $t\in K-\mathbf F_{19}$ away from $0,\infty,h=1,4,9$, and omit every $t$ for which $E_1$ has rational two-torsion over $K$. For a cube root $\zeta$ in $\mathbf F_{19}$ specialize the generators and the candidate traces by the formulas of §2.
2. Enumerate all $K$-points on $C$ by $v$ and the quadratic equation. At hyperelliptic infinity there is a point for each $r^2=t$ in $K$, projecting to $O$ on $E_1$ and $(0,2r^3c)$ on $E_2$. Form the set $S$ of projection sums of two distinct points and the set $D$ of sums of doubled points.
3. For each triple test whether **one** monic polynomial $F$ over $\mathbf F_{19}$ of degree at most four passes at all these values of $t$. Allow every $F$ at a test where the trace pair is $(O,O)$, belongs to $D$, or $F(t)=0$. Otherwise require that $F(t)$ be a square in $K$ precisely when the pair belongs to $S$.
4. The surviving triples are $(0,0,0),(0,0,2),(0,2,0),(1,1,-3)$. One may stop after the first 30 eligible tests using $\sqrt d$ with $d$ the least positive quadratic nonresidue modulo 19, and $t=a+b\sqrt d$ ordered first by $b=1,\ldots,9$, then by $a=0,\ldots,18$.

To justify necessity, take $f$ primitive integral, reduce modulo 19, and normalize the nonzero reduction to be monic. Scalars from $\mathbf F_{19}^\times$ are squares in $K$. At any test the class extends over the two-dimensional regular local ring at the indicated closed point of the smooth parameter open over $\mathbf Z_{(19)}$. Indeed the quotient traces extend by their explicit generators and addition. Their lift to the Jacobian extends because the isogeny is finite étale and the ring normal. In residue characteristic 19 the absence of rational two-torsion makes the lift unique on rational points. Away from the canonical image, the inverse Abel map to the degree-two symmetric product is regular. When the special divisor consists of distinct points, the rank-two algebra is étale over the local ring. Its generic square class therefore has a unit representative reducing to the split or nonsplit class of the special divisor. If $F(t)\ne0$, the ratio of that unit to $f$ is a unit square in the fraction field and hence a square in the normal local ring. This gives precisely the necessary test above. At doubled divisors and canonical images no restriction was imposed.

## 5. Survivors

For $(0,0,2)$, the two independent lifts over the constant field $E$ of the point $Q$ to $C$ give a single divisor with $v=\pm1/\lambda$. The two lifts are interchanged by $(v,y)\mapsto(-v,-y)$, and their two pushforwards are $O$ and $2Q$. The same argument for $(0,2,0)$ uses the lifts of $P$ with $v=\pm(t-1)/\lambda$. For $(1,1,-3)$ reverse the sign on the second quotient. Use the point
\[
 v=(r_1-1)/\lambda,\qquad y=12\lambda((r_1-2)^3+1)
\]
and its constant conjugate. The two traces are $A_1-A_2=A$ and $P_1+P_2=3Q-P$. Thus each of these three noncanonical divisors is a pair over the constant extension $E(t)$, not an orbit from a geometrically integral curve over $\mathbf Q$. Uniqueness of the divisor in its class is essential here.

In the canonical case the two points have the same $v$, so $v\in\mathbf Q(t)$. At a branch point of $Y$ we would have $s=\pm1$, hence $n=1$, and $h=9$. But $v(t)^2=-1/3$ is impossible in the residue field $\mathbf Q(\sqrt[3]{9})$, which has a real embedding. Thus $Y$ has no geometric ramification. If $\Gamma$ is rational then $Y$ modulo cubes over $E(\Gamma)$ must be constant. The hyperelliptic involution fixes $u,t,z$ and exchanges the ordinates at fixed $X$, hence inverts the cube class. More explicitly, negating the discriminant square root swaps two roots of the cubic for the $\alpha_i$. The inverse Fourier transform in §3 of fano-signed-arithmetic exchanges $U$ and $-V$ up to cube roots of unity, so $U^3=Y$ goes to $-V^3=-Y-AX-B$ in the notation of the signed model. A constant class is fixed, so it must be trivial.

This proves the stated exclusions for the canonical pencil. The argument does not address degrees four and higher for $t$.


## 6. Further checks on the pencil

The pencil here is indeed the canonical pencil of the resolution in fano-signed-cover.md §6. The canonical sections of the double Fermat cover are the linear forms, and taking cyclic invariants leaves the sum and the homogenizing coordinate. The ratio is $t$ up to a constant factor, by the expression for the $\alpha_i$.

There is also a norm constraint over the field of definition. Put $r=1+3v^2=-k$ and $\beta=(h-9+6r+\lambda y/36)/2$. Then
\[
          N_{E/\mathbf Q}(\beta)=r^3/h,\qquad
          t=N_{E/\mathbf Q}\left(\frac{(1+\lambda v)^3}{t\beta}\right).
\]
These identities follow by substituting the genus-two equation. In particular every odd-order zero or pole of $t$ has residue field containing $E$. This recovers the degree parity without a density hypothesis. Finally $\beta$ modulo cubes gives the character $\psi$ up to inversion, by taking the third powers of $\sum\zeta^i\alpha_i,\sum\zeta^{-i}\alpha_i$. They are $-\beta,-\bar\beta$ in some order, and the inverse Fourier relations identify them with nonzero cube multiples of $Y,\bar Y$.


For the height normalization and component contributions used here and in fano-signed-trisection, see Schütt–Shioda, [Elliptic surfaces, §11](https://arxiv.org/pdf/0907.0298#page=50). The tangency inequality uses the weighted identity of Ulmer–Urzúa, not just their bound counting distinct points.

