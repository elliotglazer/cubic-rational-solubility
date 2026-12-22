# Unequal lengths with an additional scalar quadratic sign

Use the standing hypotheses in [cases.md](cases.md), with the extra scalar sign $\nu$ on both definite axes globally independent of $\chi$. In particular assume the reduction on the joint kernel is the full marked H₃ graph. All conclusions concern the local interfaces for [C23/packet-nu](../C23/packet-nu.md). The global arithmetic and finiteness inputs there are separate.

## 1. Signs and the negative short model

The positive lift of $\nu$ acts by $+1$ on e and by $-1$ on the whole plane in the coordinates of [packet](packet.md) §§1–2, by the simultaneous signed averaging of C13/result §6. The common scalar on the elliptic factors includes $\nu$. Thus the prime-to-three quotient producing the auxiliary model of packet §3 is stable over $\mathbf Q(\zeta)$: the glued discriminants have the same scalar action there. Use its ordered labels when the short norm is negative. Write
$$
    e=(1,-1,0,1,-1,0),\quad f=(1,-1,0,-1,1,0),\quad
    V=(1,1,1,0,0,0),\quad U=(0,0,1,1,1,0)
$$
on the six labels $x,y,0,u,v,\infty$. The projective permutation of the positive involution is $(x\,u)(y\,v)(0\,\infty)$: it has exactly these eigenvalues on the four displayed lines. Permutation action is projectively faithful since it permutes faithfully the fifteen pair-difference lines. For the involution t over $\mathbf Q(\zeta)$ the fractional linear comparison therefore sends the coordinate to $A/T$ with the indicated permutation, so
$$
        q=x/u,qquad r=y/v
$$
are fixed by t. All the edge classes (5) of packet.md hold on the sign splitting field, with the same normalization. Thus q and r are cubes and $[q-1]=[r-1]=\rho$. In particular the global opposition is nonzero by restriction and norm down to $\mathbf Q(\zeta)$ and the nine-flex Fermat calculation of scalarzero.tex. This argument requires only the positive involution on the auxiliary labels. The cyclotomic involution need not preserve a chosen prime-to-three quotient.

At three suppose $\nu$ is nontrivial and different from $\chi$. Write $K=\mathbf Q_3(\zeta)$ and $H=K(i)$, $i^2=-1$. Normalize $v(\lambda)=1$. The two characters $\alpha,\beta$ in cube classes have the common sign $\chi\nu$, and $\rho$ is invariant under both signs. Use the unit filtration in C13/inert §1 and C13/ramified §1. When $\nu$ is unramified the movement space is the line of grade one with imaginary leading coefficient. When $\nu$ is ramified it is the line of grade two with imaginary leading coefficient. In both cases it has zero intersection with the unramified cubic line, whose grade is three. The invariant plane consists of the valuation and the rational unit grade two. The element t acts on the residue field by Frobenius, and fixes λ. All of these assertions concern characters after restriction to H. Their restriction is injective by the sign degrees.

If $\alpha\ne0$ we may arrange $\beta=0$ in (5). Indeed a simultaneous cyclic rotation in the two triples fixes e and V modulo constants and takes f to $f+cV$ for nonzero c. This is verified by applying the permutation to the four vectors above. It commutes with t and exhausts the three possible changes of $\beta$ by a multiple of $\alpha$. Renormalize the coordinate by putting the new designated labels at $0,\infty$ and making the coefficient a cube, as in packet §3. This is a calculation on first labels which does not change the actual lattice. We use the labels only in coordinates for which the scalar coefficient was thus normalized.

## 2. Excluding reduction with a torus or positive 3-rank

This exclusion holds for **either** short norm under the independent local signs of §1. If such a reduction occurred, take the canonical isotropic Tate line in $K'$ as in C23/positive §1. The isotropic line is stable under the full local action, by the functoriality of the torus or the étale quotient after a good extension. Its primitive vector w has g coordinate a unit. Otherwise its nonzero residual vector is in $e,f$ and could only be isotropic on a line with both entries nonzero, which is not stable under t. The g row of the normalized action now gives the same conclusion as in C23/positive §1: the cyclotomic line times a finite character on inertia has relative eigenvalue $\bar\pi_E$ times a sixth root of unity. Since the g row differs from identity only in depth $b\ge2$, this forces the finite character to be trivial. The second cyclotomic digit is nonzero on inertia over H by ramification of the ninth roots. Thus $b=2$ and the e component of w is also a unit. That contradicts stability under t, since e and g have opposite signs.

Consequently a three-against-three separation in the negative packet with gap at least six is impossible. Here are the specific reductions used below. Take $x,y$ small of common depth $k\ge6$ and $u,v$ units. For $k>6$ the interior annulus $3<v(T)<k-3$ has three lifts since the equation is a constant times $T^3$ times four factors analytic cubes there, after extending the constants. If one endpoint has opposite leading residues and $k=6$, the corresponding pair product has an extra unit of depth in its linear term and the annulus still exists. In either case the two endpoint reductions have a simple or double nonzero root, so each endpoint has connected preimage. This gives a torus by the harmonic skeleton argument in packet §5. If $k=6$ and neither leading sum vanishes, the scale $T=\lambda^3 t$ gives the Artin–Schreier component $Y^3-Y=a/t+b t$ with $ab\ne0$, as in C13/packet §3.1. That gives positive 3-rank in potentially good reduction. The genuine scalar factor is potentially supersingular, so the contradiction from §2 applies to the mixed factor.

## 3. Negative short norm and unramified quadratic ν

In this case **both movements vanish at three**. This uses no global principal idèle calculation. The true elliptic projection in packet §3 is essential. For every T off the labels over H put
$$
 C=-[T(T-x)(T-y)(T-u)(T-v)],\qquad Y=[T(T-x)(T-y)].
$$
Then $Y\in\mathscr D(C)$ for the scalar first space. On scaling all five finite entries by a cube the test is unchanged. We use the following two consequences of the scalar first calculation.
* If $v(C)=1\bmod3$ then every unit row in $\mathscr D(C)$ has zero first grade, by the simple-root samples in scalarcluster:main.
* If C is a unit of nonzero first grade then $\mathscr D(C)$ contains no unit of exact grade two. This is the finite unit calculation over H recorded in the accompanying check. One direct verification is to enumerate the $8\cdot9^3$ unit representatives modulo $\lambda^4$, the unit filtration cutoff. For each sample $s$ of depth zero through three with $s-1$ a unit, insert $[s]$ at $C=-[s]-[s-1]$, and include the coefficient line. These are genuine scalar classes. The computed spaces have full dimension three by local duality. All 216 coefficients of nonzero first grade have two independent first-grade readings and the unramified line, proving the assertion.

### 3.1. Nonzero short movement

Suppose $\alpha\ne0$ and use the change giving $\beta=0$. Hence $x,y,u,v$ are cubes and
$$
 [x-u]=[y-v]=\rho,\quad [x-v]=[y-u]=-\rho,\quad
 [x-y]=-\rho+\alpha,\quad [u-v]=-\rho-\alpha.                 \tag{1}
$$
Write $a=(x-u)/(v-u)$, $b'=(y-v)/(v-u)$. Direct division gives
$$
 [a]=[b']=-\rho+\alpha,\qquad
 [1-a]=[1+b']=\alpha,\qquad [1+b'-a]=-\alpha .                \tag{2}
$$
The common first grade of a and $1-a$ is nonzero, interpreting the first grade after removing the uniformizer power and leading Teichmüller unit. If $v(a)=0$, the residue cannot be one since that would give $v(1-a)=1$ whereas the class has valuation zero. For residue $a_0\ne1$, equality of the two first grades would require $-a_0/(1-a_0)=1$, impossible. The same argument applies to $-b'$. If $v(a)>0$, then $v(a)=1$. Thus also $v(b')=1$, since a negative valuation of $b'$ would be divisible by three by $[1+b']=\alpha$, whereas $[a]=[b']$. But then
$$
          \left[\frac{1+b'-a}{(1-a)(1+b')}\right]=0
$$
is impossible since the quotient is one plus a term of exact grade two. This also excludes $v(b')>0$.

Thus both valuations are negative multiples of three. From $[1-a]=[a]$ modulo the unramified line it follows that $\rho=0$. Also
$$
 v(x-u)=v(y-v),\qquad v(x-y),v(u-v)\ge v(x-u)+3 .               \tag{3}
$$
In fact if $v(a)\ne v(b')$ or their leading residues differed, the remaining difference $1+b'-a$ would have the same first grade as a. For distinct valuations this follows by factoring the dominant term. For equal valuations with distinct residues it follows because both first grades of the summands are equal. The required grade is the negative of that of a, a contradiction. The ratio $b'/a$ is a cube with residue one and thus differs from one to depth at least three, proving (3).

Since both differences within $x,y$ and $u,v$ have nonzero first grade, each pair has equal valuations and equal leading residues. Indeed a difference of two cubes of distinct valuations or distinct leading residues has zero first grade. If both pairs have the same valuation scale to units by a cube. Put $T=u+\lambda(x-u)$. The two blue factors have valuations $v(x-u)+1$, and the two red factors have valuations $v(x-u)$, so $v(C)=1\bmod3$ since $x-u$ is a cube. The reading Y is a unit class of nonzero first grade. To check the latter divide by the cube $u(x-u)^2$; the first grade is the reduction of $(x-u)/u-2=x/u$ by (3). This contradicts the projection test.

In the remaining case interchange triples by inversion if needed so $v(u)=v(v)=0$ and $v(x)=v(y)=k>0$. Inversion only introduces a cube factor as all four labels are cubes. The new red evaluation is the old blue evaluation modulo a coefficient contribution and sign, so the same scalar test applies. The integer k is divisible by three. Section 2 excludes $k\ge6$. For $k=3$ take $T=\lambda$. Then
$$
 Y=[(1-x/T)(1-y/T)]
$$
has exact grade two by the equal leading residues. The coefficient C has exact first grade by the equal leading residues of u,v. This again contradicts the projection test.

### 3.2. Nonzero long movement alone

Suppose $\alpha=0$ and $\beta\ne0$. The pairs $x,y$ and $u,v$ have equal valuations internally: otherwise their differences would have first grade $\pm\beta$ in contradiction to (5) of packet.md. If the pair heights differ, $[x-u]=\rho+\beta$ forces $\rho=0$ since the two heights differ by a multiple of three. Then $[x-v]=-\beta$ forces $x,y$ to have higher valuation, and $[q-1]=0$ with q in K forces that gap to be at least six. Indeed q is a cube of positive valuation in K and at depth three $1-q$ would have nonzero unramified class. This contradicts §2.

At equal heights put $z=v/u$, so $[z]=\beta$ and q,r from §1 are unit cubes in K. Now
$$
            [q-z]=-\rho+\beta,\qquad [1-z]=-\rho-\beta .
$$
If the leading residues of q and z differ then the first grade of $q-z$ is $-z_0/(q_0-z_0)$ times the first grade of z, impossible. Thus $v(q-z)=1$, so $v(\rho)=2\bmod3$. Since $q-1$ has class $\rho$ and q is a unit cube in K, it follows that $v(q-1)\ge5$. Consequently $q-z$ and $1-z$ differ relatively in depth at least four, contrary to the two displayed classes. This finishes the proof.

## 4. Negative short norm and zero movement, both independent local signs

Assume $\alpha=\beta=0$. This is automatic when $\nu$ is unramified by §3. Put $v(\lambda)=1$ throughout the classification. All four nonzero labels are cubes. Every edge class is zero when $\rho=0$ and is otherwise $\rho$ on the two edges $xu,yv$ and $-\rho$ on the remaining four edges. The following exhausts the possibilities.
* Three pairs have gaps at least three from the central vertex. All are mixed, meaning that each contains one of $x,y,0$ and one of $u,v,\infty$. If $\rho\ne0$ the pairs are $xu,yv,0\infty$.
* After a cube scaling and exchange by t the labels satisfy
$$
        (x,y,u,v)\equiv(-1,-i,1,i)\pmod{\lambda^4},
                          \qquad \rho=[2].                      \tag{3}
$$

### 4.1. The classification

First let $\rho=0$. The tree is trivalent and its gaps are multiples of three. Indeed after scaling any disk to unit separation by a cube, three distinct residues would give a unit cube differing from another unit cube by one, impossible over H modulo $\lambda^3$. One elementary check is that for Teichmüller X,Y with distinct nonzero residues the grade-two reading of $X^3-Y^3$ is the nonzero term $3XY/(X-Y)^2$ in the identity
$$
             X^3-Y^3=(X-Y)^3(1+3XY/(X-Y)^2).
$$
All critical separations are measured by differences which are cubes. The same assertion after changing the label sent to infinity follows by cross ratios. A trivalent six-leaf tree has either three pairs or a separating triple edge. A triple must be one of the two V triples by packet §3. Choose an internal pair on each side and put the remaining labels at $0,\infty$ respectively. Normalize so the pairs are $x,y$ and $u,v$ with the latter units. Differences are still cubes, as is the fixed coefficient by the zero first digit. At gap three take $T=\lambda$ in the projection test of §3. The two equal leading residues in each pair give the same contradiction there. Larger gaps are excluded by §2. Thus only three pairs remain. Their colors follow from the first-space test in §5 below.

Now let $\rho\ne0$. Distinct valuations of the four nonzero labels would give a zero or unramified class of their difference, impossible. Normalize $u=1$ by cube scaling and write $x=q$, $v=z$, $y=r z$ as in §1. If the valuation of $\rho$ is nonzero modulo three, all four labels have the same residue. In (2) with $\alpha=0$, the valuations of $a,b'$ are nonzero modulo three and cannot be negative since $1-a,1+b'$ are cubes. Thus they are positive, and in fact at least four since $1-a,1+b'$ are cubes. The common central gap $v(v-u)$ is likewise at least four, since $v/u$ is a cube, with nonzero separation valuation modulo three. This gives the specified three pairs.

Suppose $\rho$ is a nonzero unit class, hence $\pm[2]$. All gap valuations are multiples of three. In any disk with at least two distinct residual groups, a strictly closer pair has the same edge readings to every label outside that group, modulo the unramified line. By the distinct signs of $\rho,-\rho$ in (1), any such proper group in the four labels can only be $xu$ or $yv$. Indeed a three-label group has unequal readings to its singleton exterior. A pair other than the two listed also has unequal readings to either other label.

If all four residues are distinct, q and r are unit cubes in K. Enumerate the 24 unit cubes modulo $\lambda^4$ in H, imposing the two K cube conditions and (1) with $\alpha=0$. The two results, exchanged by t, are precisely (3). See [sign-check.py](sign-check.py), function check_exterior. If the residues are neither all equal nor all distinct, there is a closer pair $xu$ or $yv$. Interchange the pairs if necessary. At $T=1+\lambda$ the first two close factors have depth one and the others are units. Here $v(C)=v(Y)=1\bmod3$. The unit $Y-C$ has first grade that of
$$
                      -[T]+[T-v]-[T-y] .
$$
If $y,v$ have the same residue this has nonzero first grade since their gap is at least three. If they have distinct residues, use the following equivalent reduction. As $q\equiv1$ on residues, the two classes $[x-y]$ and $[u-y]$ agree modulo unramified, as do $[x-v],[u-v]$. But $[y-v]=\rho$ and $[1-y]=[1-v]=-\rho$. The residue quotient $y/v=r$ is $-1$, and then $\rho=[2]$. The norm relation $z t(z)=q/r$ would give $z_0^4=-1$. This contradicts $[1-v]=-[2]$ since a cube v with that difference class has residue $\pm i$ by the displayed Teichmüller identity. Thus only the equal-residue case in this test was needed, and the unit contradiction excludes it.

Finally suppose all four residues agree. Put $d=v(v-u)$. By the proper group argument, d is the minimum of the six gaps. Use
$$
           a=(x-u)/(v-u),\qquad b'=(y-v)/(v-u)
$$
as in §3. If both a and $b'$ have positive depth then both have depth at least three, giving the three pairs. If just a has positive depth, use $T=u+\lambda(v-u)$ and put $s=\lambda$. The two factors at x and u have depth $d+1$, and the other two have depth d. In $Y-C$ the contributions from x and u cancel through grade one since $v(a)\ge3$, all constants from the edge readings have zero first grade, and T is a cube through that grade. The remaining first grade is that of
$$
                     [s-1]-[s-1-b'] .
$$
This is nonzero since $b'$ is a unit and $1+b'$ is a unit. Again $v(C)=v(Y)=1\bmod3$ contradicts the projection test. Interchanging the two designated pairs gives the other case. If all four residual groups at depth d are distinct, (2) reads
$$
   [a]=[b']=-\rho,\qquad [1-a]=[1+b']=[1+b'-a]=0 .
$$
The finite test check_ratio in [sign-check.py](sign-check.py) shows that the leading residues of a and $b'$ are then independent over $\mathbf F_3$. But $a/b'=(q-1)/((r-1)z)$ has rational leading residue, since q,r lie in K and $z\equiv1$ on reduction. This contradiction finishes the classification.

### 4.2. The four distinct residues

Here $\rho=[2]$. Put $P=H^1(\mathbf Q_3,\nu)$, viewed in H. It is the one-dimensional movement space of §1, even though the actual movements vanish here. Write $\delta=\delta_J$ for the additive central reading. Use the following coefficient on a rational copy.
* For unramified $\nu$, take $C=\rho$.
* For ramified $\nu\ne\chi$, choose C zero if $\delta$ is unramified. Otherwise choose $v(C)=1\bmod3$ with $(\rho-C)\cup\delta=0$. This determines the rational unit component since a ramified additive character pairs nontrivially with $[2]$.

In each case the scalar and packet first conditions in the stated grades are
$$
                   D=P,\qquad L_B=e\langle\rho-C\rangle+FP .   \tag{4}
$$
Here are full finite verification details. For $(x,y,0,u,v)=(-1,-i,0,1,i)$ modulo $\lambda^4$ enumerate the five readings $h_j=[T-a_j]$ for units T with other leading residues, $T=a_j+\lambda^k z$ and $T=1/(\lambda^k z)$ with $1\le k\le3$ and unit z modulo $\lambda^4$. Use the actual center before rounding, so every small factor is specified exactly. Keep $\sum h_j=-C$ and subtract the constant C in all five entries to obtain sum zero, using the branch at infinity as reference. This subtraction is precisely the class at a sufficiently large T, since near infinity all five terms equal $[T]$ and $5[T]=-C$. In the order $x,y,0,u,v$ denote the entries after subtraction by $h_x,h_y,h_0,h_u,h_v$. The e,f,U,V coordinates are
$$
 h_x-h_y+h_u-h_v,\quad h_x-h_y-h_u+h_v,\quad
       -h_u-h_v,\quad-h_x-h_y .
$$
Project e to invariants under both signs, and all three plane entries to $\chi\nu$ in cube classes. For C zero or $[2]$ the H samples have rank twelve, the full half-dimension. For each of the three valuation-one coefficients their rank is ten and their e coordinates have zero first grade.

For the latter cases the remaining two dimensions over H are detected by the e first grade alone. Take a representative c of C with $v(c)=1$, put $\epsilon^2=\lambda$ and solve at infinity
$$
                  U\prod_{a=x,y,u,v}(1-aU)=(\epsilon z)^3/c
$$
over $H(\epsilon)$ for a unit z of H. The derivative at zero is one on reduction, so this is possible. Here $T=1/U$ gives the required curve point since the right quantity multiplied by c is a cube. We have $U=\epsilon w+O(\epsilon^3)$ for $w=\lambda z^3/c$ since the sum of the four label residues is zero. On the norm to H each $1-aU$ therefore has first grade $-\lambda a^2 w^2$. The e reading has first grade
$$
               -\lambda(x^2-y^2+u^2-v^2)w^2,
$$
with nonzero parenthesis on reduction. The square residues of w span $\mathbf F_9$ over $\mathbf F_3$. These two new directions complete the H rank to twelve. Any signed B row has invariant e entry, hence zero e first grade, so is already in the rank-ten span. Thus projecting the original samples suffices. The projections give precisely (4) by [sign-check.py](sign-check.py), function check_square. The scalar assertions use the same exact three-dimensional enumeration as in §3. The [output](sign-check.txt) includes both signs and every coefficient tested.

To obtain the true mark, $e\delta$ belongs to A by (4) and the choice of C. Use λ times its packet lift and zero scalar companion in the inverse of packet (3). This gives an actual graph Kummer by saturation, with top zero and the prescribed middle. Both remaining bottom discrepancies belong to P, hence can be corrected by $\lambda^2$ times true scalar Kummers on the separate factor and V. At every old tangent lift, shortening the packet by λ gives an A first row with middle $\delta$. Pairing with $t_e$ gives $(\rho-C_{\rm old})\cup\delta=0$ after splitting the signs, since both movements are zero. Thus every old primitive contribution is the restriction of $\rho\cup z_{ab}$, as the $z_{ab}$ on a central line image are multiples of $\delta$. The same holds on the replacements by construction. The trial vanishes on the required subspace by scalar isotropy over zero and zero quadratic middle. No nonsplit equation obstruction arises with $r=0$ and this zero correction.

The rational indices in order $d_v(E),d_v(M)$ are $(1,3)$ with unramified $\nu$ and $(1,4)$ with ramified $\nu\ne\chi$. Use rational copies for the entire local degree at three in C23/packet-nu §4. In the absence of the tame parity switch the odd total degree gives the required odd and even local packet contributions respectively, with the same archimedean choices as there. In the presence of that switch use the even schedule of §4.1. The total degree over three in both schedules agrees modulo three with the retained old multiplicity times eight.

## 5. The three mixed pairs at gaps at least three

Use the notation $e'$ for the partition constant on each geometric pair with distinct values $1,-1,0$, and $d_i$ for the three pair differences. They are four orthogonal axes. If $\rho\ne0$ the axes satisfy $e'=e$ up to sign. In the zero opposition case the following argument will prove mixed colors and identify the allowed $e'$.

### 5.1. Supplementary field and colors

Take the odd supplementary field of C23/packet-nu §4.2 after killing all fixed three-data over the signs. Write $H_0$ for the sign extension, $E=v_{H_0}(\lambda)$, and write C for a coefficient of the valuation prescribed there on $H_0$. In a coordinate with the third pair sent to a distant pole the equation after cube factors has form
$$
               w^3=c(1+\delta t)t(t-a)(t-1)(t-1-b'),
          \qquad v_{H_0}(a),v_{H_0}(b'),v_{H_0}(\delta)\ge3E .
$$
Here $[c]=C$ since every fixed factor is killed. On each pair use the positive-depth scalar samples at its branch, as in C13/nu §2.3. Relative changes to the other factors have depth strictly greater than $3E$, and the valuation coefficient line is supplied by kernel divisions on all four axes. This gives $d_i\mathscr D(C)$ purely. Orthogonality forces the condition on these three axes to be exactly scalar and splits off a pure first condition $L'$ on $e'$ of scalar dimension.

The leading grades of $L'$ are those of $\mathscr D(-C)$, including the coefficient line. In detail choose $s$ with $0<j=v_{H_0}(s)<3E$, $[s]=C$, $j\equiv v_{H_0}(C)\bmod3$, with arbitrary nonzero leading residue. Put $t=su$ and solve
$$
       (1+\delta t)t(t-a)(t-1)(t-1-b')=s^2
$$
for u near one by dividing by $s^2$ and using the unit derivative two. On differences from the branch $t=0$, the first-pair product is read by the equation, and the second-pair product varies in exact grade j since its leading term varies by $-2t$ after dividing by its constant. The fifth finite factor is unchanged. Therefore the $e'$ reading, the first-pair product divided by the second-pair product, has that same nonzero grade. These readings realize every leading residue on every indicated j and exhaust $L'$ together with C by dimension. We only require this graded assertion at gap three. In particular $L'\cap\mathscr D(C)=\langle C\rangle$ by their disjoint noncritical unit grades.

The true V inclusion gives $V\mathscr D(C)$, forcing $V\perp e'$. Equivalently every pair is mixed. Indeed if two colors do not occur in each pair there is an all-red pair and an all-blue pair, and summing the three red coordinates of $e'$ gives a nonzero difference of two partition values. Also the span of the three pair axes is the exact set of constant directions w satisfying $w\mathscr D(C)\subset L$. It is sign-stable because C is defined over the fixed field. Consequently its perpendicular $e'$ is sign-stable. In the original packet this means $e'=e$ or $e'=f+c'V$ up to a unit, since in F it lies in $V^\perp$ and has nonzero norm. In the latter case let $f'=e'$ and take the perpendicular isotropic $U'=U+k f+lV$ with the same U projection.

This gives both rows of C23/packet-nu §4.2 (9) for the signed dimensions, even without exact equality of $L'$ with $\mathscr D(-C)$. Indeed on each grade the leading residues are all present and averaging over the two signs is exact. The sole scalar intersection on $e'$ was proved above. Thus the same $h,z_0$, projection onto U and ordered-axis conditions of (10) hold. The line image on the supplementary field is of order prime to three and has a fixed line (or use signed averaging on the residual mark). Use zero comparison. The symmetric trial vanishes on the required tests with zero middle correction by scalar isotropy.

### 5.2. Original split sites

Retain the full tangent and sign packages. The positive completions at three are H since every quadratic over $\mathbf Q_3$ embeds there. For any old coefficient C we have
$$
                         d_i\mathscr D(C)\subset L_H
$$
for every pair. For gaps greater than three use the direct pair sections of C13/packet §4.1. The effective internal coefficient on each pair has class C since the normalized first digit kills the difference $d_i$. This follows also by reading the two corresponding off-diagonals to each exterior label, which are equal, and the diagonal in the negative Laplacian. At exact gap three every external factor in the integral pair coordinate s has the form $1+c_j s$ times its constant, with $v(c_j)\ge3$ and $[1+c_j]=0$. The last equality uses the two equal off-diagonals. For nonunit C the positive-depth samples and coefficient torsion suffice exactly as above.

For unit C in this boundary case, all first readings on H are units. To see this over every finite extension, first choose a normalization with all finite label distances multiples of three, fixed coefficient of valuation divisible by three and infinity a label. This is the original chart here since all edge classes have valuation zero. If the distances from T to the finite labels are not all multiples of three in the integral valuation of the extension, precisely the nearest group has a common nonmultiple distance. Its size is one, two, four or five since the tree has no triple. The equation excludes this by its valuation. The chart at the branch points follows by continuity. Norms of point differences from closed points therefore give only unit classes, proving the assertion on the Jacobian. By self-duality the unramified line is present freely on every axis.

For any integral elliptic sample $s$ of residue $0,1$ or $-1$ all extra factors are cubes: at grade three the trace of their leading coefficient vanishes by $[1+c_j]=0$. At other residues the derivative of $s(s-1)$ is a unit. Solve the modified equation with the same value of the right-hand side, changing s to depth at least three. This preserves all linear classes modulo the freely available unramified line. Integral samples and references generate by elliptic inversion, so this proves the pair inclusion for every old coefficient.

It follows that when $e'=e$, $\Pi=\Xi=F\mathscr D(C)$. In the transposed case, $U'\mathscr D(C),V\mathscr D(C)$ occur purely, and both the pure and projected remaining conditions on $f'$ are the same scalar-dimensional space. Thus the departures and deficits on that line have equal dimension, and the f reading detects the whole departure. The ordered axis is the same as at the supplementary field. Since both movements vanish, there is no subtraction by $FR$ on these coordinates. The rank condition of C23/packet-nu §1 is obtained by sending the f departure injectively to the corresponding deficit, leaving any surplus deficit for the pure f controls there. The symmetric discrepancy over zero first row and the two extra order provisions have zero correction. The prescribed marks and invariant sums at the old sites are literal.

This proves the proposed conditional input for negative short norm with independent local signs whenever the movement is zero, hence for **all** such cases with nontrivial unramified $\nu$. The grade-two movement case for ramified independent $\nu$ is separate.

[sign-check.py](sign-check.py) and [its log](sign-check.txt) implement the finite calculations in §§3–4 using the field operations and unit enumeration of the repository's checks/scalar-plane.py. They do not test the geometric model, the odd auxiliary construction or the global comparison.

## 6. Negative short norm when the extra sign splits at three

Here the positive field is $K=\mathbf Q_3(\zeta)$. We retain the ordinary local cyclotomic involution. No vanishing of a global principal idèle term is assumed. In particular write
$$
        \alpha,\beta\in\langle Z,n\rangle,
        \qquad Z=[\zeta],\qquad n\text{ unramified}.
$$
All pair permutations below are changes of residual basis on the label model. A change of $\beta$ by $k\alpha$ does not change the packet. It selects the corresponding ordered comparison of C23/packet §10 when needed.

### 6.1. A ramified movement forces the toric profile

For a torus or nonzero geometric 3-rank the argument of C23/positive §1 applies with the following observations. The e,f plane is anisotropic, so the canonical isotropic vector has unit g entry. As in §2 the g row forces $b=2$ and unit e entry, and the negative sign then forces zero residual f entry. Thus g has positive norm. The first e and f rows force $\rho=\alpha=0$ on inertia, hence $\rho=0$. In fact $\alpha=0$ on the full decomposition group. To see this, apply the f row to the same stable line. Its relative eigenvalue is one modulo λ because the residue action is trivial, and the f coordinate is zero modulo λ. Thus the first f entry on e vanishes. The g equation forces $\beta$ ramified. In the toric case the character calculation of packet §5 gives $\beta$ a nonzero multiple of Z.

Suppose $\alpha$ has nonzero first grade. Rotate the labels to make $\beta$ unramified. The four nonzero labels are then cubes modulo the unramified class. In the notation of (2) we now have
$$
 [a]=-\rho+\alpha+\beta,\quad [b']=-\rho+\alpha-\beta,\quad
 [1-a]=\alpha-\beta,\quad [1+b']=\alpha+\beta,\quad
 [1+b'-a]=-\alpha.                                          \tag{4}
$$
Indeed all five identities follow from packet (5). The valuation and grade-one argument in §3.1 gives (3) again. The exclusions of zero and positive valuations use only the first grades and the exact zero rectangle class in (4). For negative valuations the ratio $b'/a$ can now be an unramified class of residue one, still one through depth two. The equality modulo unramified forces $\rho=0$. Thus the equal-height contradiction of §3.1 still applies, since unramified constants do not affect the first grade. For different heights invert if necessary, using that the product $xyuv$ is a cube. At gap three the same $T=\lambda$ gives a second grade against a first-grade coefficient, impossible since over K the scalar condition in that case is spanned by C and n. At gap at least six the reductions in §2 contradict the preceding paragraph. Therefore $\alpha$ is unramified.

If $\beta$ has nonzero first grade, $x,y$ and $u,v$ respectively have equal heights by the zero first grades of their differences. At equal heights of all four, $q=x/u$ is a cube in K and $z=v/u$ has class $\beta$. The proof in §3.2 still applies since $[1-z]$ changes there only by an unramified term. For unequal heights, comparing $[x-u]$ first forces $\rho=0$, then $[x-v]$ shows that $x,y$ have higher valuation. The gap is at least six as in §3.2. Within each of the two pairs the residues at its scale are opposite, since equal residues would give a gap one and $[x-y],[u-v]$ have valuations zero modulo three. Hence the annulus of §2 gives a torus. The toric profile and comparison of packet §§7–8 and C23/packet-nu §3 now apply. Conversely the first paragraph rules out both types of reduction whenever both movements are unramified.

### 6.2. The compact tree

Assume both movements unramified. The four nonzero labels are cubes modulo the unramified line. We claim that there are three mixed pairs of gaps at least three, with the same dichotomy of $e'$ as in §5.1.

For $\rho=0$ apply the trivalent tree argument of §4.1 modulo unramified classes. The obstruction from distinct nonzero residues is already on grade two. Any triple must again be monochromatic by packet §3. In the coordinates used there and in §4.1 the fixed equation coefficient is at worst unramified, by the difference formula, and so the grade test at $T=\lambda$ is unchanged. Larger gaps are excluded by §6.1.

For $\rho\ne0$ all four heights agree. If the valuation of $\rho$ is nonzero modulo three, both a and $b'$ in (4) have positive valuations not divisible by three. Neither $1-a$ nor $1+b'$ can have a nonzero unramified class. Indeed such a class forces exact depth three or lower if the difference from one is nonzero. Depth one or two gives a ramified class and depth three is excluded by the valuations. Thus $\alpha=\beta=0$ and the argument of §4.1 gives the three designated pairs.

For $\rho$ a nonzero unit, the closer-group argument of §4.1 still applies modulo unramified. A closer proper group must be $xu$ or $yv$. If the four unit residues are not all equal, the two nonempty residue groups in $\mathbf F_3^\times$ must therefore be those two pairs. Taking $T=u+\lambda$ gives the same contradiction from $Y-C$ as in §4.1. If all residues agree, consider their first differing depth. Four distinct groups cannot occur over $\mathbf F_3$, and a single closer pair is excluded by the $T=u+\lambda(v-u)$ test of §4.1, or its counterpart. All constants used in the first-grade calculation are unchanged through that grade. This proves the three-pair assertion, and when $\rho\ne0$ the geometric partition is e.

Use §5.1 over the ordinary odd donor field of C23/packet §9.2, killing all fixed data as there. The argument uses only the local negative sign and the true V, hence proves that the pairs are mixed and $e'=e$ or $f'=f+cV$ up to sign. It also gives the graded donor conditions, with the same signed dimensions as in C23/packet §9.2. In particular the donor is available even in the transposed case. If the movements vanish, retain the full old tangent packages and use §5.2. For that proof the positive completions may now be K as well as its unramified quadratic, and the same computations apply over both.

Suppose $e'=f'$ instead of e. Then $\rho=0$. Use the simultaneous rotation to put $e'=f$ in the new coordinates, so the pairs are $xv,yu,0\infty$. Write $U'$ for the new U in the original coordinates. The four nonzero labels have equal height and may be scaled to units. The gap k at $0\infty$ is $v(x/u-1)$. This is a multiple of three, and $x/u$ is a cube in K of residue one. Such a cube is one modulo $\lambda^4$, hence $k\ge6$. Thus $v/u$ is also one modulo $\lambda^6$, forcing $\beta'=0$ in these coordinates. The only possible first movement therefore exchanges e and $f'$.

### 6.3. Three pairs with unramified movement

It remains to handle nonzero unramified movement. Here $\rho$ is a unit class or zero. We give the good model details since a gap of three can change the special Frobenius. Put the geometric pairs at $0\infty$, AB, DE, where $(A,B,D,E)=(x,u,y,v)$ in the aligned case and $(x,v,y,u)$ in the transposed coordinates of §6.2. Scale all four to units by a cube. Write $l_{ij}=[i-j]$. The two pair centers $a_0=(A+B)/2$, $b_0=(D+E)/2$ have relative separation of depth $k\ge3$. Each internal difference has depth at least $k+3$.

On the AB disk put $T=A+(B-A)s$ and center s at $1/2$. After removing $s(s-1)$ the residual coefficient at that center has class
$$
      2l_{AB}+\tfrac12\bigl([A]+[B]+l_{AD}+l_{AE}+l_{BD}+l_{BE}\bigr).
$$
In fact a midpoint and the two endpoint factors agree by averaging in cube classes, since the error in the squared factor is of relative depth at least six. This class is zero by packet (5). For the aligned case the sum of the four cross edges is $-4\rho$ and $2l_{AB}=2(\rho+\beta)$. For the transposed case $\beta'=\rho=0$ and the two cross movements cancel. Likewise the DE coefficient is a cube. At $0\infty$ put $t=1/(T-x)$, giving the equation
$$
               w^3=t(1+xt)\prod_{z\in\{y,u,v\}}(1+(x-z)t).
$$
With $s=-xt$ the coefficient at $s=1/2$ after removing $s(s-1)$ has class
$$
            -[x]+\tfrac12\sum_{z\in\{y,u,v\}}([z]-[x])=0 .
$$
Here $[xyuv]=0$. Finally on the central scale put $T=a_0+(b_0-a_0)s$. After removing $s^2(s-1)^2$, the coefficient at $s=1/2$ has class
$$
          [(a_0+b_0)/2]+4[b_0-a_0]
              =\tfrac14[xyuv]+l_{AD}+l_{AE}+l_{BD}+l_{BE}
              =-\rho .
$$
The pair deviations on this scale enter quadratically, of relative depth at least six.

Use $H_1=K(\epsilon,\sqrt[3]4)$, $\epsilon^2=\lambda$. All these coefficient classes vanish there. On $s=1/2+\epsilon^3 X$ the varying factors change from their midpoint values to depth strictly greater than three, since the nonconstant coefficients have depth at least three before the substitution. Thus the four geometric components have residual equation $Y^3-Y=-4X^2$ by C13/formal §5.1, with the central deck reversed. That argument gives good reduction over $H_1$, Frobenius square $-3$, integral special $S=\lambda/F$ and the negative tame involution. The entire three-kernel is unramified over $H_1$ by the given first matrix. Apply C23/positive §5.1 and the Lie integrality argument there to this fourfold itself. There is no neighbor step because the label model is already the terminal packet up to prime-to-three isogeny.

Here is an identification of the exceptional line **before** assuming the stronger Lie congruence. In the λ-torsor coordinates (4) of C13/formal §2 put $D=d\lambda/\lambda$. The reduction $\bar D$ acts on the character readings as the leading involution on λ-points, by the derivative and character calculation there. Its majority sign has multiplicity three by the three ordinary components and the one reversed component. Enlarge $H_1$ to L killing all fixed data. Choose $v_L(C)=2$ and put $L'=L(\sqrt[3]C)$ with $v_{L'}(\lambda)=3E$. On each geometric pair direction $d_i$ the entire ordinary scalar space occurs by §5.1. In particular one obtains $d_i[1+w]$ with $v_L(w)=1$, by a scalar section near the branch. Its restriction has exact grade $6E+1$. Indeed approximate $1+w$ in $L'$ by the cube of $1+z$ with $z\in L\theta$, $v_{L'}(z)=1$, $\theta$ a Kummer uniformizer. Since $z^3\in L$, choose z to give $v_L(w-z^3)\ge2$. Continue stripping all the higher terms of w modulo depth $6E+2$ by approximating it by a single cube in $L'$: use a sum of residue lifts times powers of $\theta$, matching the successive coefficients of w as a power series in $\theta^3$. All mixed terms in the cube have depth at least $6E+3$. Thus $3z$ from the first term gives the exact grade, which is prime to three.

Use now only the first ball and logarithm calculation of C13/formal §2.1. Its estimates through the construction of y do not need D constant. The subtracted λ-points have trivial Kummer on $L'$ by choice of L. On the remaining ball $r>3E/2$ the first possible grade of $f(x)-1$ is $6E+1$, and an entry there equals the leading term of $\epsilon^3 y$ by the strict contraction. The linear twisting constraint puts every such leading vector in a single eigenspace of $\bar D$: the two eigencoordinates have distinct valuations modulo three. The same coefficient and grade occur on the ordinary elliptic scalar, hence the eigenspace is the majority one. This shows that all $d_i$ lie in it. Consequently the exceptional axis is precisely $e'$ by self-adjointness.

Now C13/formal §3 applies if $\rho=0$. If $\rho\ne0$, $e'=e$, so the only additional inertia term is the e projector, commuting with $\bar D$. The wild derivative argument at the end of C23/positive §6 applies verbatim. This gives the constant congruence of D modulo λ in both cases.

### 6.4. Comparisons and degree

For $e'=e$ use C13/unram §§1–5. The sign of the short norm is immaterial after the good model and exceptional axis inputs: the first matrix, skewness and pairing identities there use the actual plane metric, and the exceptional line is e throughout. For $\rho=0$ these comparisons also follow from C13/formal §§4,6 with the general unramified row. The old invariant identity is C13/unram §2. Use the prescribed rational copies, with $\tau=0$ or $-\rho$ as there.

In the transposed case $\rho=0$ and the unramified first matrix N exchanges just the opposite-sign eigenspaces e and $f'$ by §6.2. Thus $S_zN=-NS_z$ in C13/formal §4. The proof of its (6) and (7) applies. It gives the full additive plane and A middle at $\tau=0$ and signed indices $(1,3)$. The actual mark has top in $\langle U',V\rangle$ after the change of order: in the original plane it has zero V entry and is orthogonal to $f'$ since the rotated $\beta'$ is zero. Its lift therefore agrees through two letters with the scalar on the whole plane by the majority assertion of (7). The inverse, middle and bottom corrections are exactly those of C13/unram §4 for $\rho=0$. The old sum is unchanged by §2 there. For a symmetric trial the only possible extra second-plane discrepancy after sign is on $f'$ by (7). It pairs to zero with the ordered test on $e\oplus U'D$, which suffices by C23/packet §10. In particular this use of the transposed case requires no matching of the scalar second digit on the exceptional direction.

Use C23/packet-nu §3 with these rational replacements and the even-index odd-degree donor of §6.2, or with the retained packages if the movements vanish. This proves the conditional local inputs for negative short norm and split extra sign for arbitrary b.

## 7. Independent ramified sign and the three-pair configuration

Here $\nu$ is locally ramified and different from $\chi$. Retain H and t from §1. Write $P=[1+3i]$, so the plane additive space on $\mathbf Q_3$ is the single line of P. The corresponding opposite-sign space is the line of a trace-zero grade-one class $P^*$. The middle additive space is $\langle Z,n\rangle$, its opposite the invariant classes. These identifications follow from the two sign projections of §1.

In this section assume nonzero movement, $v(\rho)=1\bmod3$, and the geometric pairs $xu,yv,0\infty$ with gaps at least two. This gives a conditional local comparison using $C=\rho$ over $\mathbf Q_3$ and a separate odd donor. We normalize the four nonzero labels to units by cube scaling. They have the same residue, with each pair strictly closer than the separation of the two pairs.

### 7.1. Balanced coordinates and the donor

The following coordinate choice also applies after arbitrary finite extensions. On one of the three pairs take endpoints 0 and 1, and let $r_1,\ldots,r_4$ be the reciprocals of the four exterior labels, initially allowing a pole label. Write $v(\lambda)=1$. Each $r_j$ has depth at least two. For the two exterior twin pairs we have
$$
                v(r_1-r_2),v(r_3-r_4)\ge4 .
$$
This follows by the cross ratios of the three gaps, using a pole in one of the exterior pairs. Take $h=(r_1+r_3)/2$ after that initial choice and replace $s$ by $(1-h)s/(1-hs)$. The new reciprocals are $(r_j-h)/(1-h)$, with the first and third opposite. Hence in the new coordinates, again called s, the equation up to cubes is
$$
      w^3=c_*s(s-1)\prod_{j=1}^4(1-r_js),
                  \qquad \prod_j(1-r_j s)=1+O(\lambda^4)       \tag{5}
$$
on the entire integral disk. The exterior twin factors coincide in cube class up to constants, as their relative difference is one to depth four. In particular the **three pair readings** on differences of scalar integral sections are exactly the ordinary scalar reading on the chosen axis and zero on the other two.

The class of the untwisted $c_*$ is zero. Indeed evaluate after dividing by $s(s-1)$ at $s=1/2$. Before the balancing change the value there was a cube by the midpoint computations of §6.3, which use only relative errors squared, now of depth at least four. Under a coordinate change a cubic radical is rescaled by a cube factor. At the new midpoint the old coordinate differs from $1/2$ in depth at least two, changing $s(s-1)$ to relative depth at least four and the exterior factors to the same precision. Thus (5) is the actual scalar coefficient for each twist.

For the odd supplementary field of C23/packet-nu §4.2 let $E=v_{H_0}(\lambda)$ in integral normalization on the sign extension $H_0$, with $3\mid E$, all fixed data killed, and $v_{H_0}(C)=1\bmod3$. Let L denote the first space on the full sign extension. The projection onto the three pair readings contains $F\mathscr D(C)$ by (5) and the coefficient lines. A possible additional e reading is allowed. In fact the **signed B departures and deficits are both zero**. Here is the dimension argument.

The scalar rows just constructed on all three axes can be taken with zero e entry on the coefficient line. For the row of grade $j\equiv2\bmod3$, $0<j<3E$, take a near-branch sample of depth j. The e error has depth at least $2E+j$, because both exterior pairs vary only there, and the sum on the two internal entries is fixed by the equation and the exterior readings. In particular these rows have independent leading entries solely in the plane. We now construct a complementary collection with **e** readings of grades $j\equiv1\bmod3$, $0<j<3E$. Use the central normalization
$$
            (1+\delta T)T(T-a)(T-1)(T-1-b')
$$
of §5.1 with the three parameters of depth at least $2E$. For $0<j<2E$ choose s of depth j with $[s]=C$ and solve for $T=s u$ near s with the expression equal to $s^2$, by the same unit derivative. The e reading on the difference from the branch has nonzero leading grade j with all leading residues, since the second pair product divided by its constant varies as $-2T$ and the extra factor is deeper. The first pair difference can have an earlier grade, so we give the needed refinement below.

For $2E\le j<3E$ first fix $j_0\equiv1\bmod3$ in $[E,2E)$ and put $j=j_0+3m$, with $0<m<E$. Use differences between s of depth $j_0$ and $s(1+w)^3$, $v(w)=m$. By the same unit derivative in the normalized equation, T changes by $3m$ relatively and by j absolutely, with the indicated arbitrary leading residue. This follows as well by substituting $T'/T$ and noting that its leading change equals that of $s'/s$. The e reading again has the nonzero indicated grade, from the second pair product and the sum equation.

To see independence of all these e readings **modulo the plane lifts**, a simpler observation avoids bounds on the first pair difference. Pair the plane lifts of (5) with one another. Their e leaks have depth strictly greater than $2E$, so are mutually orthogonal. A linear relation of the new e samples modulo these lifts would have zero e reading below $2E$. Thus only the high samples can remain, and in those differences the first pair reading has depth at least $2E-j_0+3m>0$. If this reading belongs to the scalar space, subtract its plane lift. The e change has depth at least
$$
                   4E-j_0+3m>j_0+3m=j ,
$$
using $j_0<2E$. The other two pair readings change to depth at least j. In applying this to a combination, fix the same $j_0$ for all high samples, group by the least j, and use an independent residue basis on each grade. A scalar row of any given positive depth is a combination of the indicated near-branch scalar basis of at least that depth, by its distinct leading grades. The coefficient line on e is independent by valuation. This proves independence and hence exhaustion by local duality.

The preceding basis statement alone must be supplemented to compute **pure** departures. Let $L_0\subset L$ be the span of the three plane lifts, so $L_0$ projects bijectively to $F\mathscr D(C)$. A pure plane element of L is orthogonal to $L_0$ and therefore lies in $F\mathscr D(C)$. This proves the zero departure assertion. Zero deficits follow already from the projections. Both properties descend under the sign projection.

The signed dimension follows from the same construction. In the quotient by $L_0$ the central samples are graded by their e readings after correcting plane entries. To be explicit, choose a linear retraction of the full plane to $F\mathscr D(C)$ preserving the unit filtration and valuation, by extending a graded basis. Compose it with the e errors of the chosen lifts and subtract this composite on every vector to form a new e reading. It is well-defined on the quotient. The correction has depth strictly above the indicated e grade on all the central samples by the bounds just proved. For the sign argument use the following refinement if the lifts themselves are not equivariant. Average each of the three lift maps over the signs on the plane and middle, keeping its projection fixed. The correction still raises positive depth by $2E$ and vanishes on the coefficient. The retraction may also be averaged, preserving its filtration property. Repeat the same independence argument with this equivariant choice. The resulting e coordinate on the quotient is equivariant with leading grades of $\mathscr D(-C)$. The dimensions in the ramified independent row of (9) of C23/packet-nu are thus $d_E=q$ and $d_M=1+3q+w$ in its notation. In particular the required even packet index and rank conditions hold. This argument used no ordinariness of the good special fiber. The comparisons at the donor have zero movement and zero trial.

### 7.2. Rational replacement at the opposition coefficient

Use $C=\rho$ over $\mathbf Q_3$, so the e torsion digit $\tau+\rho$ is zero. On H the signed scalar B condition is $D=\langle P\rangle$ by its positive-depth grade two and the valuation. By (5), for each pair axis $d_i$ we get a pure first Kummer $d_iP$: choose a scalar sample at depth two near zero with $[1-s]=P$ up to sign and a reference sufficiently near zero. All exterior variations have depth at least four, and the scalar coefficient is unchanged. The resulting rows are pure on H even before sign projection. The three pair axes span F.

The entire additive A middle occurs. To see this use the central coordinate
$$
          s=(T-a_0)/(b_0-a_0),\qquad
          a_0=(x+u)/2,\quad b_0=(y+v)/2 .
$$
The relative errors in each of the two pair products are of depth at least four at $s=-\zeta$ and $s=-\zeta+\lambda^3$. The coefficient at the center was $-\rho$ by §6.3, canceled by C. The one remaining error is the change in $T$ from the center, namely
$$
          1+(s-1/2)\frac{b_0-a_0}{(a_0+b_0)/2}.
$$
This is a cube. Indeed $s-1/2$ has depth one with rational leading residue. If the second factor has depth two its leading residue is imaginary: it is the leading coefficient of $v/u-1$ since pair deviations have depth at least four, and $[v/u]=\beta$. Otherwise the relative change has depth at least four. In the boundary case the grade-three trace is zero. Since $s(s-1)=-1$ at the first sample and varies only in depth four at the second, both samples give points of the twisted curve.

Against the reference at infinity the e reading has nonzero first grade, from $2([s]-[s-1])$, and their difference has nonzero grade three with rational leading residue. The two derivatives on the latter difference are distinct modulo λ since s reduces to $-1$. The plane readings on each sample have zero first grade: this follows from the two pair ratios and from $[T]$ on the third pair. Therefore averaging to A kills the whole plane, whose sign there is the line of $P^*$. This gives the pure e readings $Z,n$. By orthogonality the signed B first space is exactly $FD$ and the A first space is exactly the additive e middle. In particular $d_E=1$ and $d_M=3$ on these rational replacements.

### 7.3. The second letters at the same coefficient

For each pure row $d_iP$ above, its three plane second readings agree with those of the corresponding scalar times $d_i$, after averaging. The assertion is independent of the basis used on the plane. We give details of the ramification bound.

Let L be the Kummer extension over H killing the four-dimensional subspace of classes with zero first grade after removing powers of λ. This is generated by λ, the two grade-two units and the unramified line. A character on H whose restriction to L is unramified belongs to this subspace: pass to the maximal unramified extension of H, where a grade-one character remains independent of these classes. It suffices therefore to prove a depth-three bound for the discrepancy on L.

In (5) all the labels and their pairwise differences which are nonzero are cubes over L. Here are details for the choice of pole. In the initial coordinate with one exterior pole all classes of the nonzero reciprocals, their differences and $1-r_j$ are in the indicated four directions by the cross-ratio formulas. The balanced numerator $r_j-h$ is half the difference $r_1-r_3$ up to sign for the two selected entries. For a twin the relative correction is one to depth at least two since the difference from its twin is smaller by the corresponding exterior gap. Also $1-h$ is one to depth at least two. Thus no first-grade class enters. All the linear entries at the chosen scalar samples become cubes over L as well, since the samples have positive depth at least two, $[s]= -C-[1-s]$, and the exterior factors vary only to depth four. The same holds for the reference chosen sufficiently close to zero.

Use the six-finite-label version of scalarkummer:coord in C23/long §2, all weights one. Every tested pair difference has weight sum zero, so contraction is independent of the representative modulo constants. On $G_L$ the differences of the second letters are read by contracting the negative sum of the $D_{ij}$, since the linear and pointwise terms vanish. Each directed term is the character of
$$
             V(\xi)=\frac{1-\zeta\xi}{1-\zeta^2\xi},
                       \qquad \xi^3=\frac{s-t_i}{t_j-t_i}.
$$
The valuation estimates below compare these characters on the two sections. Changes of choices or lifts add only first differences, zero over L. The reversal identity there changes the sign of a term upon interchanging i,j. For clarity V in this calculation denotes a rational function, unrelated to the elliptic inclusion.

First, the comparison between the two internal entries agrees exactly with the scalar. In the scalar one can use the very same s since the exterior product is a cube. Next, between two exterior entries the ratio of the two $\xi^3$ values changes relatively to depth at least four. Hence the roots may be chosen with relative change to depth at least two. For the two exterior pairs of different centers the cube of ξ reduces to $1/2$, so the denominators are units. Within a pair ξ has negative depth. In both cases the determinant identity for V gives relative change to depth at least three, since the determinant has depth one.

For an internal index $a=0,1$ and exterior k, write $r_k$ for its reciprocal. Put $s_0$ for the reference. Choose compatible roots in L and write
$$
       \xi_k(s)=h_k (s-a)^{1/3},
        \qquad h_k^3=\frac{r_k}{1-a r_k},
        \qquad B_a=(s-a)^{1/3}-(s_0-a)^{1/3}.
$$
Both $h_k$ and $B_a$ have depth at least $2/3$. For $a=1$ use the binomial expansion on the difference of two unit roots whose cubes differ in depth two. The determinant identity for V gives
$$
        V(\xi_k(s))/V(\xi_k(s_0))
            =1-\lambda h_k B_a+O(v\ge3)
$$
since the denominator is one modulo depth $2/3$. On twin exterior indices k,l the difference $h_k-h_l$ has depth at least $4/3$ since their cubes differ in depth at least four. Also $h_1+h_3$ has depth at least $4/3$ because $r_1=-r_3$ and the denominator correction has depth at least four. These estimates follow immediately by cubing the relevant difference, since a difference of depth less than $4/3$ would have cube depth strictly below four with mixed terms deeper. Thus $\sum_k h_k$ has depth at least $4/3$. Summing over all exterior indices for either internal reading, and taking differences on each exterior pair using reversal, all crossed variations cancel modulo depth three. This does not require any comparison of the two different $B_a$.

The plane discrepancy before restriction to L is a character on H, since the first actions on the plane are scalar when applied to a pure plane row. The calculation shows that none of its coordinates has a first grade, by the restriction bound above. After averaging the only possible sign for such a discrepancy is $P^*$, so it is zero. This proves the second-letter claim. It also proves it for any linear combination of the pair axes. Different scalar seconds over a common first row agree after averaging by scalar duality, because the signed opposite scalar space is zero.

### 7.4. Return and original invariants

For the mark take the pure plane lift with top $Jr$ of §7.3. Its f second agrees with the true scalar, and its V second vanishes. The prescribed middle differs by an additive character and can be corrected by a pure A middle from §7.2. Invert packet (3) on cocycles as in packet §2. The bottom discrepancies are additive characters of the plane sign and therefore both multiples of P. The two scalar corrections via the separate companion and the true V remove them independently. This proves a genuine comparison. The same second tests on each plane direction and the full pure A middle give the symmetric trial of C23/packet (9) with zero correction.

For the old sum write $r=r_0P$ and take $Q=Jr_0$ in the original coordinates. On H the marked middle $\delta$ is additive since the skew expression on this cyclic row vanishes. The calculation of C13/unram §2 now gives
$$
                    (\tau+\rho)\cup\delta=\text{fixed class}.
$$
One does **not** assume that the second e entry contracted with Q pairs trivially with P. Instead keep that term on the right. It is fixed since the first normalized matrix kills Q. More precisely the middle kernel division has first $((\tau+\rho)e,-G^{-1}(r_0,0)^t P)$ in those conventions. Its second plane entry pairs with $QP$ through the second normalized e column alone, because a scalar first times the first movement contracts to zero. This contraction is a character by the first annihilation. The other plane term pairs P with a scalar second over zero and hence vanishes, since the actual mark gives P as scalar Kummer. All of this works over every original tangent completion. The class on the right is zero by evaluating at the newly constructed comparison, for which $\tau=-\rho$. Thus the same Brauer identity of C13/unram §2 holds with P in place of n. The scalar diagonal calculation uses the actual scalar class, independently of its conductor. This permits replacement by the corresponding number of rational copies, preserving the old sum.

Use C23/packet-nu §4 with (5) and §7.1 for odd extra degree if needed. Repeated packages of degree eight and the new donor have even total packet index before any global adjustments. The old split places away from three are treated as in that note.

## 8. Classification with independent ramified sign

Still assume nonzero movement. After the rotation of §1 and changing i to its negative if necessary, take
$$
             (\alpha,\beta)=(P,0)\quad\text{or}\quad(0,P).
$$
The only cases are the configuration of §7 and a four-residue interior disk with $\alpha=P$, $\rho=[2]$ and an isolated $0\infty$ pair at gap at least six. The finite tests in this section use [sign-inner.py](sign-inner.py) with [its log](sign-inner.txt).

### 8.1. Proof of the classification

Within each pair $x,y$ and $u,v$ the heights agree. Indeed if $\beta=0$ the two labels are cubes while their difference is not, and if $\beta\ne0$ a difference between labels of distinct heights would have class $\pm P$ instead of the invariant class $-\rho$. Distinct heights of the two pairs would then force $\rho=0$ by $[x-u]$ and the heights being multiples of three. In this case q or its inverse is a cube in K of positive valuation with one minus it a cube. Thus the height gap is at least six and §2 excludes it.

Scale by a cube to units and put $z=v/u$. We have $[z]=\beta$, $zt(z)=q/r$ and $q,r$ unit cubes in K. The residue of z must be one. Here are the full checks in case it is not. Then $[1-z]=-\rho-\alpha-\beta$ forces $\rho$ a unit or zero. Take $q,r\in\{1,-1\}$ modulo $\lambda^4$ and enumerate the unit representatives of z modulo $\lambda^4$ with its specified class and norm. For each entry below which is a unit impose its indicated class:
$$
\begin{array}{c|rrrrrr}
 & q-1&r-1&q-z&rz-1&q-rz&z-1\\ \hline
 &\rho&\rho&-\rho+\beta&-\rho&-\rho+\alpha-\beta&-\rho-\alpha-\beta .
\end{array}
$$
These are packet (5) after division by u or v. No entry survives for either choice of the movement.

Write $k=v(z-1)$. For $\beta=P$, $k=2$, so $v(\rho)=1\bmod3$. Since $q,r$ are cubes in K with $[q-1]=[r-1]=\rho$, both differences have depth at least four. This is §7. For $\alpha=P$, $z$ is a cube and $k\ge3$. If $v(\rho)$ is nonzero modulo three the two valuations of a and $b'$ in (2) are nonmultiples of three and cannot be negative since $1-a$ and $1+b'$ have valuation zero modulo three. They must then both equal two by their grade-two classes. Thus $v(\rho)=1\bmod3$, $k\equiv2\bmod3$ and $k\ge5$, another instance of §7.

We may now take $\alpha=P$ and $v(\rho)=0\bmod3$. The common residues of q,r coincide since $zt(z)=q/r$. If both are negative then $\rho=[2]$ by $[q-1]$, but $[q-z]$ agrees with $[2]$ modulo the unramified line, contradicting its required negative. Thus both are positive and
$$
       d=v(q-1),\quad d'=v(r-1)
$$
are multiples of three at least six. Neither exceeds k: otherwise $[q-z]$ or $[rz-1]$ would agree with $[z-1]$ modulo unramified, impossible by P. If either is less than k, the same comparison with $[q-1]$ or $[r-1]$ forces $\rho=0$. At any equality with k the corresponding a or $-b'$ is a unit of class $P-\rho$ with complement of class P. Its residue cannot be one, since a unit one on reduction of this class differs from one in depth two. Enumerating the units for this condition gives no possibilities unless $\rho=[2]$, and then the sole solution modulo $\lambda^4$ is $2+5i$.

Hence either $d=d'=k$ with
$$
      \rho=[2],\qquad a\equiv-b'\equiv2+5i\pmod{\lambda^4},     \tag{6}
$$
or $d,d'<k$ and $\rho=0$. In the latter case $q-rz$ cannot have depth $\min(d,d')$ since then its class modulo the unramified line would be that of $q-r\in K$, contrary to P. Thus $d=d'$ and $v(x-y)\ge d+3$. The $T=u+\lambda(x-u)$ projection contradiction of §3.1 applies verbatim, since $x-u$ is a cube and both inner differences are deeper by at least three. This proves the classification.

### 8.2. Orthogonality on the original coefficient in (6)

Use the coordinates of (6), hence $\beta'=0$ and the exceptional long pair $G=U'+V$ up to the usual normalization. It is mixed, with residual vector $P_0-P_\infty$ since $U'+V=(1,1,-1,1,1,0)$ modulo constants. We write f,U for the rotated coordinates in this subsection. Let $C_0$ be any original tangent coefficient over H. The mark has first row a nonzero multiple of U, possibly with an extra V after the rotation. Thus $P\in\mathscr D(C_0)$ by true scalar projection. The center $\delta$ is additive over H and lies in $\langle Z,n\rangle$ by the two signs. We claim that it is **unramified**.

Here is the comparison used to read the claim. The entire scalar first conditions on V and G occur purely over H. For G take the pair coordinate sending $0,\infty$ to $0,1$ and one exterior label to infinity. The other three labels have depth at most $-k$, and the scalar coefficient on the pair equals $C_0$ by the zero normalized first column on G. Equivalently use $T/(T-u)$ and the product of the four nonzero labels, a cube. Thus the whole integral scalar disk is available, giving the assertion by inversion. Orthogonality splits off $\langle G,V\rangle\mathscr D(C_0)$, since their residual span is nonsingular. The remaining e,f readings are therefore a self-orthogonal space in these two axes.

Take a lift on G over the required multiple of P. Its exterior second e,f readings are unramified up to linear multiples of P, as in C13/nu §2.2. We spell out the estimates here. The exterior first entries are constant on integral sections, and the sum of the two inner first entries is constant. For exterior first and interior second indices the cubes $\xi^3$ in scalarkummer:coord differ from one to depth at least k. Choose the root nearest one. Then the cochain is read by $V(\xi)$ as in §7.3, with variation of depth at least $k-3\ge3$, so unramified. For two exterior indices the cubes of $\xi,b$ change relatively through depth k and the roots through $k-2$. Since an exterior evaluation has exactly the absolute size of its label in this chart, the relative changes of the factors $1-\zeta^j\xi$ have depth at least $k-3$ after the allowed phase choice, and the relative change of V has depth at least $k-3$. For unit ξ choose its phase so the two denominators have depths at most one. For nonunits use their common depth $\min(0,v(\xi))$. The cube root of the V ratio can be chosen one to depth at least one. Its ratio with its inertia conjugate is then one to depth strictly greater than one. Comparing the root-of-unity factors in scalarkummer:coord gives the same values on inertia. All reference, phase and geometric first-coordinate terms on differences are linear in the first reading, hence multiples of P. When $v(C_0)=1\bmod3$ we can take scalar sections at positive depth at least two near zero for P, with a reference closer still, by the scalar grade calculation. Then each variation bound gains two and the comparison is zero on the entire group modulo the same linear terms. For V the comparison is tautological from the genuine inclusion.

Subtract these two lifts from the actual marked packet cocycle. The residual top is zero, so shortening gives a genuine first row. Its e,f entries have the form
$$
              (\delta+\mu P+c n,\eta),\qquad
                       \eta\in\mathscr D(C_0),                 \tag{7}
$$
up to a fixed unit on $\delta$. Indeed the f second in the original packet is a true scalar reading and the U second is another by π. In the rotated coordinates their combination over zero first entry is therefore a scalar first Kummer. Any additional linear P term belongs there too. For a unit coefficient the unramified line lies in the scalar space by duality since all scalar first entries are units, and for a nonunit coefficient this error was absent. We permit the **whole** scalar space on f.

We verify directly that (7) forces $\delta$ unramified. In the coordinate $s=(T-u)/(v-u)$ the four inner labels are $a,1+b',0,1$ and the distant factor T has class zero whenever s is integral. Put
$$
        x_1=[s-a],\quad y_1=[s-1-b'],\quad
        u_1=[s],\quad v_1=[s-1].
$$
The coefficient at this sample, and its e and f readings against the reference at infinity, are
$$
        C_0=\rho+P-x_1-y_1-u_1-v_1,\qquad
        E=x_1-y_1+u_1-v_1,\qquad F=x_1-y_1-u_1+v_1 .
$$
These follow from $[v-u]=-\rho-P$. Enumerate all integral s away from the four leading residues modulo $\lambda^4$ and, at each of the four labels, all s with difference $\lambda^j z$, $1\le j\le3$, z a unit modulo $\lambda^4$. Use actual labels in these latter differences, so all other unit factors are determined by (6).

For every $C_0$ with $P\in\mathscr D(C_0)$ this gives a linear combination satisfying
* E is a unit class with zero imaginary first grade and **nonzero** invariant unit coordinate.
* F belongs to $\mathscr D(C_0)$.

The finite check is a rank increase by one on adjoining the invariant unit coordinate to the columns for the valuation of E, the imaginary first grade of E and the six coordinates of F, allowing all rows $(0,0,\mathscr D(C_0),0)$. The script verifies all 18 unit and 81 valuation-one possibilities, without assuming that the projected coefficients descend to any smaller field. Pair this combination with (7). The F part contributes zero. The E part kills P and n by the complementary grades, trace and valuation. It pairs nontrivially with Z through its invariant unit coordinate. This proves the claim.

### 8.3. Rational replacement in (6)

Use $C=0$ on rational copies. The signed scalar space D is P, and the packet B condition is
$$
                           e\langle\rho\rangle+FP .
$$
In fact the projected e,f rows of §8.2 at this coefficient span the two indicated lines by the finite check. No further invariant e valuation is possible since every first row is a unit class as in §5.2. The pair U,V is already split off. Thus $d_E=1,d_M=4$ and the pure A middle contains n.

On G the comparison of §8.2 can equally be made on **every** coordinate perpendicular to G. In the label model any such weight has equal entries at the two internal labels and hence may be represented with both entries zero. On the signed lift of $GP$ all second plane entries perpendicular to G vanish by the estimate there: their required character is the imaginary first grade, absent from P and n. The genuine scalar second on π fixes the remaining entry since $\pi(G)=1$ on the first two digits. The e error after sign is unramified. Combine with the true V inclusion to obtain the mark, using the scalar on the original f axis with its specified top. Correct the e error using the pure A middle and the unramified $\delta$ just proved. Apply packet (3) and the two independent P corrections to finish. The old sum is preserved by the fixed-class argument of §7.4, now with $\tau=0$ on the new copies. Indeed the right side is then $\rho\cup\delta=0$.

Use the order $\beta'=\beta+k'\alpha$ corresponding to the selected rotation, with unordered $U'$ as in C23/packet §10. For a symmetric trial its second discrepancy on the pure middle is already tested in the primary radical as there. On $U'D$ use the lift on G just computed, subtracting the scalar V lift, with unramified middle corrected to zero when necessary. Its entire plane second agrees with the corresponding scalar. The trial has scalar plane entries over its top and zero V in the original coordinates, so the two-letter pairing on this row vanishes by scalar duality. Equivalently subtract the actual mark times a scalar to remove the $U'$ top and apply the same pairing. This is (17) with zero correction. No split provision is required on these rational copies.

The parity schedule uses rational copies for the entire wild degree, as in §4.2. In particular no new odd-degree geometric donor is needed in this configuration. This completes the proposed negative-short local comparisons under both independent signs.
