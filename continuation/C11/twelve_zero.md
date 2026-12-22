# C11 · Degree twelve with zero class, I. Irreducible quadratic projected graph

Provisional continuation of `degree12.md` and `twelve_pair.md`, 22 December 2026. Same $S,T,q,\sigma,\tau,R_0,R$, $p\ge61$ and nontrivial constant-character hypotheses. We treat the zero Jacobian class $[\Gamma-12O]=0$. After the preceding exclusions $\Delta\in|4O|$. In the hyperelliptic coordinate $Z$ this gives a quadratic divisor over $k(s)$, whose full inverse image on the genus-four curve is $\Delta$. Here we exclude the case in which this **quadratic divisor is irreducible**. We allow either a connected or split inverse image in the signed model.

## 1. Sign profiles and deformation degree

Some initial facts also hold for a reducible quadratic divisor. As in `nine_zero.md`, §1, each sign has at most two chains hit by $\Delta$, by the pairing of the two intermediate vertices under the hyperelliptic involution. There are no characteristic-zero chain intersections, since a chain missed at the sign without vertical inner components gives zero intersections and the others follow by symmetry. At each sign, after adding the corrections on the chains with zero endpoint coefficients, the two inner entries agree. In fact the two middle contacts on each chain occur in equal numbers, each contributing equally to the endpoint entries after the correction. An inner correction at just one sign is impossible by the asymmetric difference (4) of `degree9.md`. Thus in the notation of `nine.py` the characteristic-zero endpoint counts are
$$
             (12-6k,3k,3k),\qquad k=1,2 .
$$
The possibility $k=0$ misses the required fixed locus. Also $3 C_*=q^*\Gamma_*$ as in `twelve_pair.md`. Write the inserted-component intersections of $\Gamma$ at infinity as $\gamma_j$. Each is a multiple of six, since $\Delta$ has even inserted counts, the only vertical corrections there are on the disjoint inserted curves of square $-2$, and the intersections are already divisible by three. Put $g=\max_j(\gamma_j/6)$.

The generic lift equation in the analogue of `nine_zero.md`, §3, is
$$
       f=A+B_1 Z+C Z^2+L\mathcal U+M\mathcal V=0,\qquad
       \mathcal U^3=Y,\quad \mathcal V=X/\mathcal U .
$$
Indeed the three eigenspaces come from $4O,4O\pm3H$. Use primitive polynomials in $s$, with the invariant terms over the ground field $E$ and the other coefficients in the two nontrivial constant Galois eigenspaces as there. The $Z^2$ term cannot vanish identically, since the other terms in the section space all contain the lifted $O$. The reduced equation after normalizing Gauss valuations must have the invariant terms minimal by the residual class already established. At least one nontrivial term is present. The smaller nontrivial Gauss valuation is $k_0>0$ prime to three, and the reduction of that coefficient divided by $\pi^{k_0}$ is denoted $c(s)$.

The coefficient $c$ in the ordinary charts can be taken to have **degree at most $j-g$**, with $\Gamma.\widehat{\pm P}=3j$. At infinity with $g>0$ the full coefficient can have an extra forced factor of order $g$. Here are details. As in §3 of the degree-nine memo use
$$
           N=\max(\deg A,1+\deg B_1,2+\deg C,2+\deg L,2+\deg M).
$$
For $q_*\operatorname{div}(f)$ the horizontal part is $\Gamma-12O$ and the central order at infinity is $-3N$. The absence of cancellations follows as in that memo, using independence of $1,Z,Z^2$ where the coordinate is nonconstant. At an inserted component the order is $-3N+3(\gamma_j/6)$ by intersection with it. Both nontrivial coefficients must therefore have degree at most $N-2-g$. Indeed their scaled leading coordinates are units on each inserted component, and the evaluations are split over $E$ there by $X'=-1,W'=0$. The distinct constant Galois characters prevent cancellation with the invariant part or with one another.

At either sign the outer order is zero by primitivity. The inner orders are both $3k$, by the two endpoint intersection equations with the intermediate coefficients interpolated along their chains. As one nontrivial coordinate has order one on each inner component and the other has order two, with roles interchanged, both coefficients are divisible by $(1-s^2)^{k-1}$. The character terms separate there by the connected cubic lift. At zero denote the orders divided by three by $m_O,m_+,m_-,m_E$ in the arm and central order. The intersections with $H_\pm$ give $v+m_E=3m_+=3m_-$ where $\Gamma.H_\pm=3v$. In fact $m_+=m_-=0$, since $Z$ is nonconstant generically on these arms and either nontrivial coordinate is a unit on one arm. Use primitivity and character separation, the unit evaluations splitting over $E$. From $H_O$ one has $h-4+m_E=3m_O$, and intersection with $O$ gives $N=i+4+m_O$. Thus
$$
        m_O=-v-e/3,\qquad
        N-2-g-2(k-1)=i+4-v-e/3-2k-g=j-g.
$$
The last identity follows from the endpoint profile and the divisor of $Z$. Off zero, the signs and infinity the space of ordinary coefficients thus has the indicated degree bound. More precisely the available homogeneous coefficient on the whole parameter line after the sign factors have been removed has degree $j$, including the possible forced zeros at infinity. At an ordinary point of the lifted graph away from these parameters the local equation has invariant part plus $\pi^{k_0}$ times a term whose reduction is $c$ times a unit, since $\mathcal U,\mathcal V$ are units there if $Z$ is finite nonzero. At the smooth part of the central component at infinity this also holds after scaling, with the full homogeneous coefficient of degree $j$. These are equations of the closure after clearing the vertical orders, using the same central-component calculation as in the degree-nine memo. There is no additional central or smooth vertical component in the special image by `degree9.md`, §4.

## 2. Notation for the quadratic graph

Use $r=1/s$, $t=(1-s^2)/(sZ)$. Write $D$ here for the normalized projected graph in $(r,t)$, assumed irreducible of degree $d=2$ over $r$. The component genus bound from `degree12.md`, §2 gives $D\simeq\mathbf P^1_k$. The degree $b$ of $t$ on $D$ is positive, since a constant would give a section over $r$. Set $a=4-2k$. The sum
$$
  \sum_{r=\pm1}\min(\operatorname{ord}(r^2-1),\max(0,\operatorname{ord}t))=a
$$
counts the outer contacts on the graph. This follows by the chart $Zr'=1-s^2$, $r'=s t$, when both $Z,r'$ vanish. Else the point lies on just one side and contributes its full order or zero. In particular $b\ge a$.

At a pole of $r$ put $m=-\operatorname{ord}r$ and $n=\max(0,-\operatorname{ord}t)$. Thus $m=1,2$. For $3n>2m$ the pair meets each signed arm at zero to order $m$, since $Z$ is finite and $X$ vanishes. For $n=0$ both contacts are on $H_O$. The only other case is $m=2,n=1$, giving $X$ a simple pole and a ramified point of the hyperelliptic pair with orders four of $s$ and $-2$ of $Z$. It meets $E_0$ and $H_O$ once each by the zero chart. Write $e_D$ for its count, zero or one.

If $e_D=1$ then $e=3$ and there is no vertical correction at zero by intersection with $E_0$. Otherwise the two signed arms have equal corrections and the correction on $H_O$ is a multiple of three since $\Gamma.O$ is. All three corrections sum to $e=0$ or 3, so only $H_O$ can occur. Thus the sum of the $m$ in the large-pole case $3n>2m$ is exactly $v$. From the polar divisor of $t$ in `paper/signeddegrees.tex` its degree on $\Delta$ is $2b$ and on $\Gamma$ it is $6j+2e+6v$. An arm $H_O$ contributes two to the intersection with this polar divisor, and the other possible vertical components away from zero give zero. It follows that
$$
                       b=j+v+e_D.
$$
In particular $b\le5$ by the profiles below.

## 3. A differential identity and even roots

Use homogeneous polynomials $r=x/y$, $t=P/Q$ on $D$ of degrees $d,b$ respectively, with no base points. Write $u=r^2-1$, $h_t=t^3$, $H=h_t-9-6u$ and $G=h_tH^2+4u^3$. The ordinate extension of $D$ is the square class of $tG$. A homogeneous representative of degree $10b+6d$ is
$$
 F=P\left(P^3 y^2(P^3y^2-(3y^2+6x^2)Q^3)^2
                           +4(x^2-y^2)^3 Q^9\right).
$$
Consider also the differential
$$
  \omega=3u(h_t-3-2u)\,dt-t(h_t-9-2u)\,du .
$$
The crucial identity is
$$
 (h_t-3-2u)(u\,dG-3G\,du)=3t^2H\,\omega .                     \tag{1}
$$
It follows by expanding $G$, or using $h_t(h_t-9-2u)G_{h_t}+u(h_t-3-2u)G_u=3(h_t-3-2u)G$. The cleared differential $E=Q^5 y^5\omega$ is a section of degree $5b+5d-2$ on $D$. It is nonzero. Otherwise $G/u^3$ has zero differential by (1), unless $h_t-3-2u$ vanishes identically. The latter is impossible at a pole of $t$ by $3n\ne2m$. The degree of $G/u^3$ is at most $9b+6d< p$, so it would be constant. But at a pole of $t$, $h_t H^2/u^3$ has a pole or a zero since $3n\ne2m$, and $H$ cannot vanish identically by the same pole argument. This rules out a constant.

Remove from $F,E$ the following paired orders at each listed point, recording local remaining orders $A,B_E$ respectively. At a sign with $t$ vanishing to order $n$ and $u$ to order $m$, remove $4\min(m,n)$ and $2\min(m,n)$. At poles of $r$ with $3n>2m$ remove $6m$ and $3m$. At the exceptional pole $m=2,n=1$ remove 8 and 4. Set
$$
 W=5b+3d-2a-3v-4e_D=5b-2+4k-3v-4e_D.
$$
The remaining degrees are $2W$ and $W+2$.

Here is the full local estimate. Except as specified,
$$
                       B_E\ge\max(0,A-1).                    \tag{2}
$$
* At finite regular $r,t$ off the signs, a zero of $P$ of order $n$ gives $A=n$ and $B_E\ge n-1$. A root of $G$ with $t\ne0$ has $H\ne0$ so (1) gives (2), including at $r=0$. At a pole of $t$ with finite $r$ the homogeneous $F$ is nonzero.
* At a sign with $t$ zero and $n<m$ one has $A=0$ after removal and $\operatorname{ord}E\ge m+n-1\ge2n$. For $n\ge m$ put $z=t/u$. The remainders are the orders of $z(z^3H^2+4)$ and $(h_t-3-2u)d(z^3H^2+4)/(3H z^2)$, by (1). This gives (2) also at a zero of $z$.
* At a sign with $t^3=9$ write $m=\operatorname{ord}u$ and $n=\operatorname{ord}H$. When $2n\ne3m$, $A=\min(2n,3m)$ and $B_E\ge m+n-1$ by applying (1) to $G-4u^3$. This proves (2) for $m=1,2$. For equality $m=2,n=3$ one has $A\ge6$, $B_E\ge A-2$, by (1). We allow a loss of one in (2) there.
* At poles of $r$ with $n>0$ the initial orders of $F,E$ are $\min(6m,9n)$ and at least $m+n-1+\min(2m,3n)$. For the exceptional pole the remaining $A=1$ and $B_E\ge1$, giving an extra one in (2). If $n=0$ then $A=\operatorname{ord}P$, $B_E\ge m-1+A$.

Let $q_s$ count the contacts at a sign with $m=2,n\ge3$ and $t^3=9$, allowing a loss in (2) at all of them. They give singularities of the projected graph since both $dr,dt$ vanish there and the graph map is birational. Thus $q_s\le b-1$ by the arithmetic genus of bidegree $(2,b)$, and $q_s=0$ for $k=1$ since then only one full inner contact is available at each sign.

Let $N$ count **distinct positive even orders** $A$. There are two odd orders if the signed inverse image is irreducible and none if split, by rationality of every component. Summing (2), the number of distinct positive orders is at least $2W-(W+2)-q_s+e_D$. Consequently
$$
   N\ge W-4-q_s+e_D+2\epsilon,\qquad
     \epsilon=0\text{ for irreducible }\Delta,\quad
     \epsilon=1\text{ for split }\Delta.                     \tag{3}
$$

## 4. Where the even roots can go

The even roots from zeros of $P$ or the residual zero of $z$ at an outer contact account for at most $\lfloor (b-a)/2\rfloor$. At the signs with $t^3=9$, each even root other than the $q_s$ contacts has $2n<3m$ and gives two geometric branches with nonzero Kummer residues. Indeed the two inner ordinates have orders $n$ and $3m-n$ after division by the common cube in the inner chart, and $n=1$ or 2. For irreducible $\Delta$ at most one such even root is possible. Its two branches already use two of at most three by the genus bound on the inverse Kummer curve. For split $\Delta$ at most two such roots are possible. Each gives one branch on each of the two signed components. By the norm calculation of `split.md` the orders on each component sum to zero modulo three over **each** sign. Hence any sign with such branches has at least two. Both signs would require at least four, impossible by genus. There are at most two points of $D$ over one sign. Thus these even roots are at most $1+\epsilon+q_s$ in total. In the split case $k=1$ is impossible. At an intermediate contact the only possible inner point on that sign would have $m=1,t^3=9$ and thus give either one branch on each signed component or an odd order, both impossible.

At $r=0,t^3=1$ allow up to two more even roots. Every other even root is ordinary for the following argument. The point on the signed model is a smooth hyperelliptic ramification point with $Z$ finite nonzero on the appropriate chart. This includes the smooth central chart at $r=0,t^3=4$ and the outer chart of a sign with finite nonzero $Z$ and $z^3H^2+4=0$ in the notation of §3. In the latter case $k=1$, so there is no forced sign factor in the nontrivial coefficient. At the four other sixth roots a nodal point of the **fibre** may occur, but the total surface is smooth and the branch divisor is smooth there since the discriminant has a simple zero in the base. The normalized projection from the double cover splits into two local branches over a positive even order.

At such a point with $c\ne0$ the first noninvariant perturbation of the equation is a unit. Then **all the local branches must be attached on $Y_0$**. For clarity, at each of the three étale lifted points the reduced equation is squarefree, since $\Delta$ has multiplicity one and no relevant vertical part is present. If there were distinct points on the normalized closure, the completed equation would factor as $fh$ with relatively prime nonunit reductions in the sense of no common irreducible factor, by `twelve_pair.md`, §2. The equation is fixed modulo $\pi^{k_0}$ by $\tau$ and its difference from the conjugate at valuation $k_0$ is a unit modulo the maximal ideal after dividing by $\pi^{k_0}$. The two factors agree with their conjugates modulo $\pi^{k_0}$ up to reciprocal units. Indeed they agree modulo $\pi$ and at each lower successive order the relation $\bar f\,\delta h+\bar h\,\delta f=0$ permits correcting by reciprocal units by divisibility in the factorial power-series ring. But then the coefficient of the difference at order $k_0$ lies in $(\bar f,\bar h)$, a contradiction.

For irreducible $\Delta$, the attached pair of branches is impossible. For a single component over $\Delta$ it gives a circuit with a nonfixed vertex. For three components it would give such a circuit or join distinct members of the same nonfixed orbit by a path of nonfixed vertices. This is the graph argument of `twelve_pair.md`, §1. For split $\Delta$ at most **one** even root can use such an attachment. Indeed each would join the two component orbits with its three translates. Two matchings between two triples give a circuit, and if one orbit is a singleton the second attachment to a member of the triple likewise gives a circuit. If both are singletons already the first three translates give a circuit. If two points of $D$ have coincident image, the same argument uses their individual branches at the singular vertex, counting parallel edges. Thus every ordinary even root except at most $\epsilon$ must consume a zero of the homogeneous coefficient on $D$, which has degree $2j$ including forced zeros at $r=0$.

Combining with (3) gives the necessary inequality
$$
       L=W-4+e_D-2j-\lfloor(b-a)/2\rfloor\le3+2q_s.         \tag{4}
$$
Run `python3 -B tw_zero_count.py` with output `tw_zero_count.txt`. It gives the rows $(b,k,v,e_D,j,W,L)$; it allows both possible values of $e_D$ when $e=3$. Using $q_s\le\min(2,b-1)$, and zero for $k=1$, the only rows satisfying (4) are
$$
\begin{array}{c|ccccc|c}
 b&k&v&e_D&j&W&L\\\hline
2&1&0&1&1&8&3\\
2&1&1&0&1&9&3\\
2&1&2&0&0&6&2\\
2&2&2&0&0&10&5 .
\end{array}
$$
The first two rows must attain all the inequalities giving (4). The last row needs $q_s=1$ and also equality.

## 5. The degree-two edge cases

Use the following observation about an even root at $r=0,t^3=1$. Suppose it is the only preimage of that point of the graph, and the projected graph is smooth there. Then the two normalized branches of $\Delta$ each meet the corresponding inserted component once. This is immediate for an unramified $r$ by the chart dividing ordinates by $r$. If $r$ is ramified, $t-t_0$ has order one, and in the nodal coordinates $xy=r^2$ the orders are one and three in some order. Thus the inserted contact is again simple. When $\gamma_j=0$ for this column, each lift of that inserted component must occur once in $C_*$, by $3C_*=q^*\Gamma_*$ and the inserted square $-2$.

If $\Delta$ is irreducible this is impossible. The inserted lift is a moving component under inertia, of self-intersection $-2$, with at most one attachment to the components over $\Delta$ by the graph argument. No other vertical component meets it, and a single transverse branch supplies at most one order of pole for the normal displacement of `twelve_pair.md`, §2. The same applies for split $\Delta$ if each of its two component lifts is connected. Both horizontal vertices are then fixed, and a path joining them through an inserted vertex cannot occur, since paths connecting fixed vertices are pointwise fixed in the graph considered here.

In the last row $j=0$, so $g=0$. Equality requires both points over $r=0$ to be even roots at $t^3=1$ and, in the split case, the two branched sign contacts giving connected lifts for each component. But the one singularity allowed by bidegree $(2,2)$ is already at the sign for $q_s=1$. The observation applies, a contradiction.

In the third row $g=0$ and at least one such even root is required at $r=0$. Here $t,r$ share their pole divisors, since $v=2$ and both degrees are two. They cannot have the same fibre divisors at $t=t_0$ and $r=0$ since then $t-t_0$ would be proportional to $r$ and the graph would not be quadratic. Thus this image has a unique preimage and is smooth. Otherwise two preimages or simultaneous ramification would give precisely that prohibited common fibre. Again use the observation, recalling $k=1$ excludes a split $\Delta$.

In either of the first two rows $\Delta$ is irreducible and there are exactly two even roots at $r=0,t^3=1$. Equality requires the two ordinary even roots consuming the degree-two pullback of $c$. Neither of these is over $r=0$, so no zero of the full coefficient is available there. Hence $g=0$. By the observation the two points over $r=0$ have to map to the same $t_0$, and this is the only singularity of the graph. The function
$$
                       (t-t_0)/r
$$
has degree one. In fact its zero and pole divisors are the differences of the pole divisors of $r$ and $t$, since $t-t_0$ and $r$ have the same zeros. These pole divisors share exactly one point with multiplicity one, either by $e_D=1$ or by $v=1$ and the degree-two bounds. Thus at each of the points over $r=0$ the expansion of $t$ has nonzero quadratic coefficient in $r$. The local roots of $G=0$ at $t_0$ have distinct slopes $\pm2t_0/\sqrt3$ and zero quadratic coefficients, by substitution as in `nine_zero.md`, §2. The order of $G$ is therefore at most three, hence exactly two since it is even.

The other sign even contact has $m=n=1$ and order two as well. At the two ordinary even roots the order is also two. Here are details to justify this last statement and the needed bound on odd roots. Away from the sole graph singularity the projected graph is smooth. At a multiple intersection with the smooth Weierstrass branch curve take coordinates $u,z'$ on the plane in which the latter is $z'=0$ and the graph is $z'=g_0(u)$. The signed surface has $z'=w^2$. Lift the coordinates over $R_0$ by the same implicit chart. The invariant equation depends on $u,w^2$, so its critical ordinate is zero. As in `nine_zero.md`, §§4–5 the equation of the deformed lift has the form $y^2=g(u)$, with $g$ of reduction order $A$ and squarefree part of degree at most one. Indeed a remaining cusp or worse would exceed the genus bound in three translates, and a node is excluded by the graph argument. The reduction of $(g-\tau g)/\pi^{k_0}$ has the order of $c$ restricted to the Weierstrass branch, since the other leading factor is a unit and moving the critical ordinate affects only higher valuations. This order agrees with the order of $c$ on the graph whenever the latter is less than $A$, since the graphs agree modulo $u^A$. At either ordinary even root the coefficient has order one by exhaustion of degree two on $D$. For $A$ even the series $g$ is a square, and the difference of the two squares forces the coefficient order to be at least $A/2$. This proves $A=2$.

An ordinary odd root of order at least three is impossible by the same argument with $c$ a unit, using estimate (8) of `nine_zero.md`, §5. Its bound $\lfloor A/2\rfloor\le14$ suffices since here $2W\le18$. The remaining odd roots have orders at most three, since $b=a=2$ leaves no additional zeros of $t$, both points at $r=0$ were already accounted for, and $m=1$ at any sign contact with $t^3=9$. In the $e_D=1$ row one odd order is already one at the exceptional pole of $r$. We have accounted for five even orders of two, and the two odd orders contribute at most four for $2W=16$, at most six for $2W=18$. Both totals fall short. This excludes the last two rows, proving the claimed irreducible-graph exclusion.
