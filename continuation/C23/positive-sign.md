# C23. Positive short norm with independent signs at three

Assume the unequal-lattice hypotheses of C28/cases.md, including the auxiliary six-label model over the positive field, with the extra sign of [packet-nu.md](packet-nu.md). Here the local signs $\chi,\nu$ at three are independent. Put $K=\mathbf Q_3(\zeta)$, $H=K(i)$, $i^2=-1$, $\lambda=\zeta-\zeta^2$, $v_H(\lambda)=1$. Let $t$ denote the generator of $H/K$. Torsion classes are written additively. We use the coordinate conventions of C28/six-rank.md §1. All assertions are local supplements, conditional in particular on the isogeny and good-model inputs cited.

## 1. The six labels

Use $G,G'$ for the two positive pair lines in the long plane and f for the short pair, with signs as in C28/six-rank.md. Put G at $0,\infty$ and $G'$ at $1,d$. The labels in f are $a,c$. Take the orientation with the true scalar E having a nonzero projection on G. If $G=E$ the first row formula in C28/positive-local.md (3) has zero right side on this axis, and the same first and higher equations on exchanging $G,G'$ use the g direction. If the two positive axes are $g\pm E$, all changes use only their residual directions in the indicated exact Tate span. In every case $a,c,d$ are cubes over H. We normalize the coefficient by that first digit, as in C28/six-rank.md.

The extra sign acts as the permutation exchanging the two labels in each of the three pairs. Indeed that permutation fixes the partition axis e, acts negatively on each pair difference and the projective action on the difference lines is faithful. Thus in the chosen coordinate it sends $T\mapsto d/T$ under t. Consequently
$$
                t(d)=d,\qquad c=d/t(a),\qquad a/c\in K .
$$
In particular $d$ and $a/c$ are cubes over K by degree two. The edge classes are
$$
 [a-c]=[1-d]=-h,\quad [a-1]=[a-d]=h-\alpha,\quad
                [c-1]=[c-d]=h+\alpha .                          \tag{1}
$$
Here h is the opposition in that convention. It is invariant under both signs. Each movement is of type $\chi\nu$ in cube classes, so the movement space P has dimension one. For unramified $\nu$ this is the imaginary first grade. For ramified independent $\nu$ it is the imaginary second grade. There is no unramified movement.

If $(h,\alpha)\ne(0,0)$ all four nonzero labels have valuation zero. In fact two different valuations, both divisible by three, force their difference class to be zero or unramified. All four cross edges in (1) have neither property. Thus each height equals the height of 1.

Suppose $d$ has residue 1 and a has residue different from 1. Then c also has residue different from 1. The point test of C28/sign.md §3 works on the true elliptic factor, which reads
$$
                [T]+j[(T-1)/(T-d)]
$$
up to a fixed unit, with $j=0,\pm1$. Take $T=1+\lambda$, with coefficient $C=-[T(T-a)(T-c)(T-1)(T-d)]$. Its valuation is one modulo three. Since $d$ is a cube in K with residue one its distance from one is at least four, so the displayed reading is a unit with nonzero first grade. This contradicts the scalar first condition at C. Therefore if $d$ has residue one all four nonzero labels have common residue.

If $d$ has residue $-1$ then $d=-1\bmod\lambda^4$ and $h=-[2]$. A residue $a=\pm1$ is impossible: the distant cross edge has grade-two rational reading $[2]$ by the identity for differences of Teichmüller cubes in C28/sign §4.1, contradicting (1). For any other residue u of a, equality of the two cross classes gives
$$
                      \frac{u}{(u-1)^2}=\frac{-u}{(u+1)^2}.
$$
This is the same Teichmüller identity, since the units in question are cubes and the first nontrivial corrections occur on grade two. Hence $u^2=-1$. Interchange the labels in f if necessary. We obtain
$$
     (a,c,1,d)=(i,-i,1,-1)\pmod{\lambda^4},\qquad
               \alpha=0,\quad h=-[2].                           \tag{2}
$$
Indeed a cube of residue i is $i(1+l i\lambda^3)$ modulo $\lambda^4$, $l\in\mathbf F_3$. The variation of $(a-1)/(a+1)$ from its value i at $a=i$ has third-grade coefficient a nonzero rational multiple of l. Since this ratio is a cube we have $l=0$. Then (1) gives $\alpha=0$ and the assertion for c follows by t. The actual opposition $\rho$ is a nonzero invariant unit, of sign fixed below by the scalar orientation. In fact the edge matrix with (1) is $h\,ee^t$ in the convention of the normalized first action, up to the overall deck sign. The middle digit is determined by the wild action on the three-torsion, computed also in §2.

## 2. Exterior square, good model

In (2) the coefficient-one six-label curve has equation
$$
             W^3=F(T)=T(T-a)(T-c)(T-1)(T-d).
$$
Put $\epsilon^2=\lambda$, $J_0=K(\epsilon,\sqrt[3]4)$ and $J=HJ_0$. Use integral depth on J, with $v_J(\lambda)=6$. As in C13/formal.md we use $\pi=(\sqrt[3]4-1)/\epsilon$ of depth one. There are four disjoint disks centered at the Teichmüller roots $\xi^4=-1$. Put
$$
         T=\xi+\epsilon^3 X/\xi,\qquad
         W=b_\xi(1+\lambda Y),\qquad b_\xi^3=-2\xi .
$$
The normalized reductions are
$$
                           Y^3-Y=X^2 .                          \tag{3}
$$
Indeed $F(T)$ agrees with $T^5-T$ modulo $\lambda^4$ on the unit disk. At $\xi$ the derivative is $-6$, the constant is $-2\xi$, and the normalized quadratic coefficient is $-5\xi^2/\xi^2\equiv1$. The four genus-one reductions exhaust the genus as in C13/formal.md §5, giving good reduction of the Jacobian over J. The tame involution of the $\epsilon$ extension is $[-1]$ on all four elliptic components. The deck acts by the same nonzero translation on the Y coordinate of each equation (3).

The descent to $J_0$ is important. Under t the transformation is
$$
               T\longmapsto d/T,\qquad
               W\longmapsto c_0 W/T^2,\quad c_0^3=d^4/(ac).
$$
The scalar can be chosen with $t(c_0)c_0=d^2$ by a cube-root factor, since t fixes $\zeta$. On reduction each disk is fixed since $\xi^3=-1/\xi$, and the X coordinate transforms to itself: its linear multiplier is $\xi^3\xi^{-1}/\xi^2=1$. The Y coordinate can only change by a constant in $\mathbf F_3$ by (3), the expression for W and the fact that the T correction has depth $3/2>1$ in H normalization. Squaring the descent makes this constant zero. Thus the special reduction with descent consists of four identical copies of (3) over $\mathbf F_3$. In transporting the model to the actual packet at stage zero, one can average the prime-to-three isogeny map with its t transform in the localized homomorphism group. Indeed they agree on the first kernel by the signed permutation and the actual residual signs. Their average is still invertible on the three-divisible group, since it is invertible modulo $\lambda$, and commutes with deck. This explains the use of the actual descended packet in this calculation.

On the special three-divisible group $\lambda/F_0$ is therefore a **scalar** $\pm1$, with $F_0$ the relative-to-$\mathbf F_3$ Frobenius. For example the Frobenius on (3) has trace zero by the count of its $\mathbf F_3$ points and square $[-3]$. It commutes with deck, and hence with $\lambda$. The two are equal up to sign since they commute, both square to $[-3]$ and the rational endomorphism algebra of an elliptic curve is a division algebra. They have the same sign on each of the four copies.

The scalar identity $\lambda=\pm F_j$ transfers to every neighbor $M_j$ of positive.md §5 simply by isogeny over $J_0$. In particular there is no self-pairing condition on the kernel at this step. The tame involution also transfers. At coefficient one the first digit on $M_j$ for $j\le b-2$ is supported on e since $\alpha=0$, with the invariant unit opposition. Thus the three-kernel is rational over J. All first points are H-rational.

### 2.1. Signed leading coordinates

At every stage with this three-kernel rationality, the depth and pairing argument in positive.md §5.1 gives all nonzero $\lambda$ points depth three, with independent leading vectors $a_j(P)=P/\epsilon\bmod\mathfrak m_J$. To be explicit about the residue degree, the leading map is initially $\mathbf F_3$-linear into $\mathbf F_9^4$. Its bilinear pairing matrix on a basis of the points is nonsingular over $\mathbf F_3$ and hence over $\mathbf F_9$, so these vectors are a basis over $\mathbf F_9$. In particular the same argument gives integral $D_j=d\lambda/\lambda$. Now
$$
            \bar D_j a_j(P)=\mp a_j(P)^{(3)}
                            =\mp a_j(tP).                      \tag{4}
$$
The first equality is the leading equation for a $\lambda$ point, and the second is Frobenius descent with $\epsilon$ and $\sqrt[3]4$ fixed. On the residual basis t is $+1$ on e and $-1$ on $f,U,V$ (or on $f,g,E$). Thus the three-dimensional majority space is $f,U,V$, the minority is e, by the generic multiplicities of the Lie eigenvalues. In the normalized torsor coordinates of C13/formal.md §2 the leading map of the first points is the numerical basis up to a common fixed scalar, so (4) gives the two constant eigenspaces in those coordinates. A three-point $Y_w$ with $[\lambda]Y_w=w$ has depth one. Its leading vector is a nonzero multiple of $a_j(w)^{(3)}$ by the same $\lambda$ equation. In particular, for a t eigenvector w its leading direction coincides with $a_j(w)$.

First assume $\nu$ is unramified. At $j=b-2$ take $Y_U=\lambda^{-2}U_j$ in the Tate quotient notation. Its $\lambda$-Kummer on J has first possible grade ten on the U direction only. This is the evaluation of the $\lambda$-torsor target functions $f(Y_U)$ of C13/formal.md §§2,4.3 using (4): the derivative has depth nine and normalized matrix proportional to $\bar D_j$, and higher terms have depth at least eleven. In Tate terms the e entry is the restriction of $\beta$ up to a nonzero scalar. But a nonzero first-grade class on H restricts to exact grade ten on J. The calculation is the one in C13/formal.md §4.2: divide $1+l\lambda$ by $(1+l'\pi^2)^3$ with $(l')^3=l$ in Teichmüller representatives and use $\pi^6=\lambda(1-h_0-h_0^2)^2$ for $h_0=\sqrt[3]4-1$. The correction has nonzero depth ten and further unit grades start at least at twelve. Thus
$$
                             \beta=0.
$$
This verifies three-kernel rationality at $j=b-1$ and justifies the final application of (4). At that last stage use the same $Y_U$. Its f reading is the normalized $R_{fg}/\lambda^{b+1}$ in C28/packet.md §1, hence the central reading up to a unit now that $r=0$, by the graph action on the two bottom coordinates. It too has no term at depth ten. This class comes from a rational ordinary character, so on H it is generated by $[\zeta]$ and the unramified line. Consequently the center, and in particular $\delta_J$, is unramified at three.

The stronger congruence of $\mathcal D_j$ in torsor coordinates modulo $\lambda$ follows as in positive.md §6, final paragraph. Namely the only extra first action on the three-kernel on inertia is the projector on e, commuting with (4). The three-torsor derivative representative is therefore invariant modulo depth seven on inertia, with tame averaging and the cubic descent eliminating depths two and four. Working over the additional unramified quadratic extension changes neither uniformizer nor these differences. The residue matrix in (4) has constant entries on the given numerical basis. This establishes the full congruence needed for the transfer below.


## 3. A shallow-ball comparison and the original unramified-sign square

Continue §2 with $\nu$ unramified and take
$$
                              C=\rho=[2] .
$$
Here $e$ has first digit zero and the three plane directions have the scalar digit. To check the sign, reorder the square as $(-1,-i,0,1,i,\infty)$. The e axis in C28/sign.md §4.2 is then the negative of the present e, hence it gives precisely the same rank-one projector and $\rho=[2]$ in the coefficient-one normalization. This depends only on the edge classes. In particular the majority scalar first condition on the required sign is the full one-dimensional P, by the scalar calculation there. Its opposite sign condition is zero.

We detail the extra formal argument needed for the lattice after the long shifts. The scalar and packet have good reduction over J after this unit twist since its radical is already in J. The coordinate and derivative estimates for both twists are taken on the untwisted good model as in low.md. Use $v_J(\lambda)=6$, so the depths from low.md are divided by three. Let $\mathscr B=\mathscr B(H)$ be the packet first condition over H.

### 3.1. Comparison on the depth-three closed ball

On the good model consider a descended point of depth at least three. Its first $\lambda$-Kummer, on inertia, is a sum of the corresponding first Kummers of scalar points placed on their respective axes. The references for $f,U,V$ are the usual scalar of coefficient C, and on e use the reversed scalar of first digit $\rho-C=0$ as in C13/ax.md §3.2.

Here are details to allow arbitrary leading residues on the ball. For each axis w and $z\in\mathbf F_9$, choose a point p on the corresponding scalar over H with normalized coordinate $X_E(p)/\epsilon\equiv z$. This is precisely the construction before the Frobenius correction in low.md §1, taking the unramified auxiliary field to be H itself and $\bar z$ arbitrary. The hypothesis is satisfied since the first action on inertia has no valuation part. The approximation and the Lie averaging are unaffected by the choice of z. The same construction holds with reversed deck using its actual first digit, or for the zero digit just by tame and wild averaging as in C13/formal.md §4.1.

By C13/ax.md §§2,3.2 there is an H-rational tangent comparison with column w modulo depth six. Indeed before the common twist the first action is diagonal and each axis agrees with its reference. The derivative matrix congruence was established at the end of §2.1. Apply this comparison by logarithms to $[\lambda]p$ of depth at least nine. As in low.md §2, take a $\lambda$-division $p'$ over H with
$$
                    X(p')=w X_E(p)\pmod{v\ge9}.
$$
For clarity, the logarithm of $[\lambda]p$ is evaluated on the open ball. The comparison sends it to a point with zero first Kummer there because $[\lambda]p$ was divisible and C13/ax.md §3 transfers its first Kummer. The high-precision division congruence then uses the scalar $\lambda$ expansion and the integral tangent congruence on w. The argument for the reversed reference uses $Dw=-w\bmod\lambda$ on e throughout both expansions. There is no need to prescribe a Frobenius difference in this use of low.md.

For $[\lambda]d=p'$ and $[\lambda]d_E=p$, their normalized coordinates agree under w modulo depth three by low.md (5). The ratios $g_{2,i}(d)/g_{2,E}(d_E)^{w_i}$ are one modulo depth six by the same derivative calculation there. Their inertia quotients equal one to strictly greater depth, since the depth-six boundary is the depth of $\lambda$ and the residue is fixed by inertia. The remaining transformation factors through $[3]$ vanish to greater depth and the corrections through $[\lambda]$ agree at depth six by equality of the two first actions on w. Hence the first Kummer of $p'$ agrees on inertia with w times that of p. This proves the comparison for every chosen leading vector.

It remains to check that matching leading vectors suffices. Subtracting a sum of these points leaves one of depth $r>3$. The tame involution $[-1]$ on the good special fibre forces r odd. The two possibilities $5,7$ are impossible. Indeed for a coordinate with exact depth r take its normalized $\lambda$-source unit g. Then $g-1$ at this point has exact depth $3+r$. A generator of $\operatorname{Gal}(J/H(\epsilon))$ acts on $\pi$ with first difference at depth three. Thus the difference of that unit has depth exactly $5+r$, since neither 8 nor 10 is divisible by three. This statement can be checked by expansion in $\pi$ with fixed residue lifts in H. On the other hand the character of g is fixed, so its quotient by the transformed eigenfunction is the pullback along $[\lambda]$ of an integral unit equal to one at the origin. Evaluating gives difference of depth at least $6+r$, a contradiction. In this argument the semilinear action is the twisted one, whose first kernel is still H-rational. Thus the remaining point has depth at least nine. Its $\lambda$-division is on the logarithmic ball when the depth exceeds nine, and at depth nine the target functions from C13/formal.md §2 evaluate in units of depth at least eighteen on J. In the latter case one can conclude unramifiedness over H directly by the following check, which also avoids assuming that an unramified class over J is unramified over H.

On J a class of H restricting to depth at least eighteen can have only an unramified part and a multiple of $[2]$. Indeed the valuation line gives grade four, both first grades give grade ten, the nonrational second grade gives grade sixteen, and $[2]$ dies. For the last assertion write $h_0=\sqrt[3]4-1$ as before. Dividing $1+i\lambda^2$ by $(1+i h_0)^3$ gives a leading nonzero multiple of $i h_0^4$ since $3=h_0^3/(1-h_0-h_0^2)$. The leading surviving grades listed are prime to three. Thus in particular **no imaginary grade-two part** remains. This weaker conclusion is sufficient below. One can remove the potential $[2]$ ambiguity for the assertion on the whole depth-three ball: at depth at least nine choose a division d of depth at least three. The target unit gives an unramified extension of J for d. For a lift of the wild generator $\sigma$ fixing $\epsilon$ and the unramified residues, $g_2(d)-1$ has depth at least six, so $\sigma g_2(d)/g_2(d)=1$ modulo depth strictly greater than six. The transformation correction through $[\lambda]d$ has depth at least twelve and that through $[3]d$ is deeper. As $g_2$ restricts on the first kernel to the chosen character, this kills the wild reading. At depth exactly nine the indicated division exists by the leading cubic equation for $[\lambda]$ and all such divisions have depth at least three. This proves the inertia assertion.

### 3.2. Consequences for signed first classes and the mark

Suppose a signed A first class has middle zero. Its restrictions to H are purely plane classes of cube type $\nu$, i.e. multiples of the **imaginary grade-two class**. Any representative of the local point may be taken in the formal group: the tame sign on the special fibre is $[-1]$, so doubling and then doubling again kills reduction without changing the first class. Its leading depth over J is odd by the same tame sign. Depth one is impossible, as the first $\lambda$-torsor target functions would then give a nonzero grade ten on J, in contradiction with the indicated type, which is zero there or has grade sixteen. Hence the point is on the depth-three closed ball. By §3.1 each plane component on inertia belongs to the scalar first condition of C restricted to inertia. This scalar first condition has zero $\nu$ part, by scalar duality and the fullness of the opposite P. The unramified ambiguity has different type. Therefore the pure plane class in A is zero. Local duality now gives
$$
                            \Pi=FP .
$$

The middle projection of A is full. First it contains the unramified line through the pure $e n$ of low.md §1; every valuation digit is zero here. Second, the point $Y_e=\lambda^{-2}e$ is rational over H after the twist since the first action on e vanishes. Its $\lambda$-Kummer has a nonzero first grade on e by the same degree-ten calculation as in §2.1. More explicitly take the sign projection selecting the signed lift of e at the second kernel level by averaging the two involutions; this changes $Y_e$ only by a first-kernel point, and the first digit on e is zero. The projected Kummer is of type A and its e coefficient is a nonzero real first grade modulo higher units. Equivalently, the leading vector on e in (4) is fixed by t and the degree-ten grade over J is the image of the real first grade of H. Thus the two independent middle coordinates occur. By local duality $E_0=0$. We have
$$
                (d_v(E),d_v(M))=(1,3),\qquad h=z_0=0 .
$$
Here h in the dimension statement is the departure rank, unrelated to the opposition h of (1). The signed first-kernel invariant counts are zero for the scalar A and packet B.

Finally $\delta_J$ is unramified by §2.1. Use $\lambda$ times a packet Kummer above $e\delta_J$ and zero on the separate scalar. The inverse map of C28/packet.md (3) is integral on this pair of cocycles, and the exact comparison is Kummer by saturation. Its two remaining bottom discrepancies lie in P and can be removed using $\lambda^2$ times true scalar Kummers on the separate scalar and V. This gives a rational replacement at every required local copy. The original and new Brauer readings are zero: with $r=0$ the only possible old term involves the scalar digit against the central character. The lifted old mark paired with the torsion row forces $(\rho-C_{\rm old})\cup\delta_J=0$ after sign restriction, while $\rho$ is a unit and $\delta_J$ unramified. All symmetric trial tests are the zero-movement tests. The indices have the exact parity in packet-nu.md §4: in the absence of a tame toggle the sign is imaginary and the total number of rational copies at three can be odd; with the toggle use even degree.

This supplies the unramified-extra-sign case of (2). The ramified independent sign and the other geometric configurations are separate.


## 4. All-cube configurations

Assume $\alpha=\rho=0$ locally, with no assumption yet on $\beta$ or the center. The geometric pairs are precisely the designated pairs, and all gaps are at least three. This holds for **both** independent local signs.

### 4.1. Pair positions

In the ordinary Picard case use the notation of C28/positive-local.md §1. The two pairs are $x,y$ and $0,1$. The action t reverses both, hence
$$
                    t(x)=1-y,\qquad t(y)=1-x.
$$
Indeed on the four finite labels the two difference axes are negative and the partition axis is positive. The normalized transformation exchanging zero and one and preserving the weight-two point at infinity is $1-T$. All finite differences are cubes over H. The Teichmüller calculation of C28/sign.md §4.1 shows that a unit and its difference from 1 cannot both be unit cubes: if X,Y are units with distinct residues then $(X^3-Y^3)/(X-Y)^3=1+3XY/(X-Y)^2$ has nonzero second grade. If x is close to an endpoint y is correspondingly close to the other. In the notation $R^3=x/y$, $S^3=(x-1)/(y-1)$ of C28/positive-local.md §1.2 this gives nonzero opposite valuations on R and S. Then
$$
               v\bigl(\lambda(R-S)/((R-1)(S-1))\bigr)=1,
$$
contrary to the adapted diagonal identity (III) for g. This uses only the integral long-column bound and hence applies with the additional sign after restriction to H. The two labels therefore have the same negative valuation, divisible by three. The ratio $x/y$ differs from 1 by a cube, as is $x/y$ itself. It must have residue one by the same Teichmüller calculation. This proves the assertion in this case.

In the six-label case choose either G or $G'$ as the pair at zero and infinity. In either orientation all labels and differences in (1) are cubes. Moreover for adapted cube roots $A_i$ of the four finite nonzero labels the diagonal identity of C28/six-rank.md §1 gives
$$
                   \sum_{i<j}v(A_i-A_j)=0\bmod3.              \tag{5}
$$
Only the self identity, valid also for an actual scalar axis, is used. Write $A=v(a)$, $D=v(d)$, so the four heights are $0,A,D-A,D$. They are multiples of three. Any two labels of equal height have equal leading residues, by dividing by the one label and applying the Teichmüller calculation. If precisely one middle pair has equal height while the outer two are different, scale the root heights to $0,m,m,m+n$ with $m,n>0$. For the middle pair the relative roots differ to depth one modulo three. In fact the relative cubes differ to positive depth divisible by three, and the possible depths of the root difference are one and that depth minus two, by expansion of the cube. Thus (5) has left side $3m+1\bmod3$, a contradiction.

If the two middle heights are distinct, the gap between them separates a triple from its complement. This includes the case with two groups of size two. Sorting $0,A,D-A,D$ gives gap
$$
                   \min(|D|,|2A-D|).
$$
Both $d$ and $a/c$ are K-cubes and $1-d,1-a/c$ are H-cubes. A nonzero height of either of these K-cubes is therefore of absolute value at least six. Indeed at height three, or after inversion at height minus three, the difference from one gives a nonzero third-grade rational class, nonzero also on H by restriction. This triple is impossible by C28/sign.md §2. For its annulus argument one may use the two finite inner labels of positive depths at least the gap and two finite exterior labels of nonpositive depth, one of each attaining the corresponding boundary. At gap six the leading linear terms at the two ends are the leading sums of the inner labels and of the inverse outer labels on those scales. A term with only one label attaining the extremum is nonzero, and with two labels the leading residues coincide. This gives precisely the two simple poles in that argument. At larger gap the open split annulus applies without any equality of heights within an end.

These alternatives exhaust the nonequal-height cases by the symmetry of the four heights about $D/2$. Hence each designated long pair has gap at least three: in its orientation all four other labels are units with equal residue, and all differences have valuation divisible by three. To finish, the tree is trivalent with edge lengths divisible by three, by the same Teichmüller test in every disk rescaled by a cube, as in C28/sign.md §4.1. A remaining separating triple would contain a designated long pair together with one endpoint of f. Its vector lies on an isotropic line of the $e,f$ plane, moved by t. This contradicts C28/triple.md §§1–2, since it is perpendicular to the elliptic factor and the descent on the actual mixed factor preserves its line. Thus f is also a pair, proving the assertion.

### 4.2. Special fibre with descent

Use $J,J_0,\epsilon$ of §2. The all-cube star calculation C13/formal.md §5.1 works with gaps **three**, with the following check at this boundary. On a pair scale s the extra analytic factor is a product of $1+c_j s$ with $v_H(c_j)\ge3$ and $[1+c_j]=0$ by the difference ratios. Hence every depth-three term has trace-zero leading coefficient. At $s=1/2+\epsilon^3 X$ its residue contribution is a trace-zero constant in $\mathbf F_9$ and may be removed by translating Y in the Artin–Schreier equation. At the middle scale put the two pairs at $0,1$ and the third at infinity in the auxiliary model, sending one of its members to infinity. The small translations of zero and one and the reciprocal of the remaining distant label are cubes of depth at least three, whose differences from one are cubes. Again their depth-three terms have trace-zero leading coefficients, so the same assertion applies to the middle scale near $1/2$, also after the reversal $W\mapsto W^2/(s(s-1))$ of deck action there. The constants on these scales are cubes by the difference formulas, except for the fixed scalar $-1/4$ in the critical coordinate, whose root belongs to J. All reductions can consequently be written
$$
                          Y^3-Y=-4X^2 .
$$
They exhaust the genus and have tame action $[-1]$ as in that reference.

Over $J_0$ the signed descent reverses both endpoints on **each** pair. In a pair coordinate its reduction at critical scale is $X\mapsto-X$. More explicitly, the fractional linear change in s exchanges 0 and 1 and its pole is at distance at least three towards the exterior in inverse coordinate, hence is $1-s$ modulo depth three. At the center it fixes each of the three outward directions and is the identity modulo that same depth, giving $X\mapsto X$. The map on Y has linear part one and differs by a translation in $\mathbf F_3$ by the equations and deck equivariance. Its square is identity after the normalization of the descent as in §2, so this translation is zero. The indicated fractional linear estimates use the unit-scaled coordinates on the disks. At the center one may check the estimate on one label in each direction, including the inverse coordinate for infinity. For the Picard center the third direction is the fixed point at infinity.

Consequently, relative to the common elliptic equation, the descended Frobenius has an extra minus sign on each tail and the deck difference has an extra minus sign at the center. Thus $\lambda/F_0$ is scalar, with the *same* scalar on all the factors. A genuine appended elliptic factor with negative t sign gives the same tail calculation using the scalar pair equation. The prime-to-three identifications and replacement of the auxiliary multiplier are as in §2 and C13/formal.md §5.1. In particular this argument applies also to the true packet after ordinary principalization.

### 4.3. Unramified extra sign

Apply §2.1 with zero opposition. It proves that $\beta=0$, the center is unramified, and the ultimate packet has the majority plane and minority e in the integral torsor coordinates modulo $\lambda$. The argument is unchanged since the three-kernel now has no initial opposition either.

Take $C=[2]$ for the rational copies. The majority scalar has $D=P$ by the same scalar calculation as in §3. The depth-three-ball argument of §§3.1–2 still applies to the plane, since the scalar and packet twists split over J and the first actions agree on each plane row. In particular there is no pure A plane, and $\Pi=FP$. The middle in A contains the unramified line by low.md §1, but the nonzero middle torsion Kummer $e(\rho-C)$ in B now forces the A middle projection to have dimension exactly one. Hence $E_0=\langle[2]\rangle$ in the cube convention and the local indices are $(1,4)$. The rational replacement of the mark and old vanishing are as in §3.2, with no need of the second A middle class.

If an odd supplementary degree is needed in the absence of a tame toggle, use the unramified cubic extension of $\mathbf Q_3$ killing the center and a coefficient of H-valuation two modulo three after adjoining the two signs. The exact valuation-twist calculation of C13/formal.md §§2–3 gives the first profile of packet-nu.md (10): the stronger congruence at the end of §2.1 identifies the majority and minority *modulo $\lambda$*, not just on residues. All fixed line data are zero after that restriction, so the zero comparison applies. By the first row of packet-nu.md (9) the packet contribution is odd as needed. No constancy of the original tangent coefficient is used.
