# Non-Galois cubic permutations without the auxiliary flex place

Proof draft, 22 December. This supplements [cyclic-nonsplit.md](cyclic-nonsplit.md) and [cyclic-hesse.md](cyclic-hesse.md). We prove the same elliptic conclusion with no flex-place exclusion, including the case in which the rotation group over the splitting field of the axes is just the sum-zero plane. The argument uses finiteness of the relevant 3-primary Tate–Shafarevich groups and the primary comparison by commutators of [trace-elliptic.md](trace-elliptic.md) §5. The geometric application is separate.

## 1. Hypotheses and the possible persistent class

Use $\chi,\epsilon,\omega=\epsilon\chi$, $T,N,F=N[\lambda]$, $\theta,\beta$, and $A,B,C,D$ as in cyclic-nonsplit §1. Thus $A,B$ are the two isogeny Selmer groups for the elliptic companion over $k$, with primary coefficient $\epsilon$ and opposite coefficient $\omega$. The corresponding groups $C,D$ of the threefold $T$ have coefficients $V_\omega,V_\epsilon$, the signed triples. The non-Galois Hesse axes have permutation sign $\chi\ne1$ and the binary sign $\epsilon$ is independent. The rotation subgroup contains
$$
    \mathscr A=\{v\in\mathbf F_3^3:\ v_1+v_2+v_3=0\}.
$$
The rotation coordinates of $T$ are those of (3) of cyclic-hesse, taken with the inverse phase. The change of rotation coordinates carries $\mathscr A$ isomorphically to itself. For example modulo three the displayed exponent at the omitted position is that coordinate plus the coordinate sum. Work up to the indicated prime-to-three base changes, with ordinary old local choices and no special flex prime. The original binary section is locally soluble and has independent full root group, obtained as in trace-elliptic §1 with the extra auxiliary prescription omitted.

For clarity the following is the marked input. The companion has its root class $c\ne0$. The lattice is
$$
 N=\{x\in\mathcal O^3:\sum x_i=0\bmod\lambda\},\qquad
 N^\vee=\mathcal O^3+\lambda^{-1}\mathcal O\mathbf 1 .
$$
Write $i:N\to T$ and $b:T^\chi\to N$ for the inclusion and multiplication by $\lambda$, so $ib=\lambda^\chi$ on $T^\chi$. Here $i,b$ also denote the corresponding isogenies. The restriction of the exponent relation (3) in cyclic-hesse gives $D_i$ with transformation $\chi a$ times the displayed rotation, with permutation by omitted index. Consequently the three marked points belong to $T^\chi(k)$ and lift together to $N^\chi(k)$: the obstruction is the sum of the three connecting classes, zero on the simultaneous linear kernel since successive differences are $\operatorname{res}c$, and then zero globally by the independent binary sign. Write $\theta$ for the connecting class of this lift, $\beta=i\theta\in C$. On $F$, write $\pi:F\to\epsilon$ for the projection to the augmentation plane modulo the constants, normalized so $\pi\theta=c$. Such an equality holds on the linear kernel by the same difference identity, and globally in cohomology by the independent sign. Take $c=\pi\theta$ also on cocycles. The marked class is globally Kummer on $N$ before any changes.

Let $G_{\rm lin}$ be the kernel of the finite signs, permutations and rotation data and $G_{\rm aff}$ its subgroup where $\theta=0$. The image $\theta(G_{\rm lin})=F$. Indeed $c$ has full image there, and cyclic permutation gives the other direction of the augmentation plane. Rotation differences add the bottom line of $F$, since the dot product on $\mathscr A$ is nonzero. In particular its coinvariants by these rotations are just the augmentation plane. The independent sign annihilates first cohomology on the linear quotient for all these modules, by restriction to the central sign subgroup and inflation--restriction.
 Therefore the only scalar classes whose restrictions to $G_{\rm aff}$ vanish are the multiples of $c$ on sign $\epsilon$, and zero on $\omega$. On either triple any class with zero restriction to $G_{\rm aff}$ factors through a homomorphism from $F$. This homomorphism kills the rotation differences, and its image lies in the augmentation plane since a 3-cycle acts there with nilpotent length two, strictly shorter than on the full triple.

We obtain a twist for which $c$ is Kummer on the companion and $\theta$ is Kummer on $N$. The two outcomes for the dimensions are
$$
  (\dim A,\dim B,\dim C,\dim D)=(1,4,3,0)
      \quad\text{or}\quad (1,0,1,2).
$$
Use $H,Y,Z$ on each triple for the bottom, middle and top scalar structures of cyclic-nonsplit §2. The bottom is the constant line and the top is the sum. A scalar condition is formed by taking the preimage of the whole local condition in the given filtration step and then projecting to the graded piece. Thus these groups bound the successive grades of the Selmer group and the dual structures are $H_C^\perp=Z_D$, $Y_C^\perp=Y_D$, $Z_C^\perp=H_D$. The possible extra class is $c\in H_D$. We shall allow it to remain.

## 2. Initial moves

Make the old places split on $\chi$ by a disjoint quadratic base change as in cyclic-nonsplit. The Euler differences for the companion, the triple and the middle start at zero, and those for the two bottom structures start equal. This follows from the local Euler formula, since the old signs agree and unramified contributions at all other places vanish. The hypotheses on signs, rotations and marked classes persist.

The moves of cyclic-nonsplit use only $\mathscr A$ and a signed reflection. In particular one may take an order-two lift $x_0$ of the reflection on the linear line data. Its individual phase can be absorbed by a diagonal change of frame, or one can use that its square is one. Use $w=(1,0,-1)$ on the swapped pair 1 and 3.

The local calculations give the following table, including one additional move $N'$. Here $U$ means unchanged unramified, $+$ full from strict, and $-$ strict from full; in the last row and the reflection rows a one-dimensional unramified space is already full when its coefficient has positive sign. At $Q$ the changes $+$ and $-$ mean full or strict in place of the original unramified line in a two-dimensional space.

| Move | $\chi,\epsilon$ | linear line action | $(H,Y,Z)_C$ | $(H,Y,Z)_D$ | $\Delta\kappa_A$ | $\Delta\kappa_C$ |
|---|---|---|---|---|---:|---:|
| $Q$ | $+,+$ | $r_w$ | $-,U,+$ | $-,U,+$ | 0 | 0 |
| $N_0$ | $-,-$ | $x_0$ | $-,+,-$ | $+,-,+$ | 1 | −1 |
| $P_0$ | $-,+$ | $x_0$ | $+,-,+$ | $-,+,-$ | −1 | 1 |
| $P'$ | $-,+$ | $r_w x_0$ | $U,U,+$ | $-,U,U$ | −1 | 1 |
| $N'$ | $-,-$ | $r_w x_0$ | $-,U,U$ | $U,U,+$ | 1 | −1 |

Here and throughout $\kappa$ denotes dimension minus dual dimension. The local proof for the first four rows is the one in [modular-twists.md](modular-twists.md) §3 with the signs interchanged. We detail the last row below. In every move require $\theta$ literally zero on Frobenius. This has no effect on the ability to prescribe homomorphism values on $G_{\rm aff}$, as $\theta(G_{\rm lin})=F$. The required local values of the twist are cubes at all old and earlier sites. An extra compensating prime with $\chi=+,\epsilon=-$ and trivial permutation may be used for the exponent-three ray prescription, as in modular-twists.
 For detail, include the needed ray field in the finite Galois quotient, with elementary abelian exponent-three Galois group on this field. The subgroups cut out by the signs and trivial permutation have full image in that ray quotient, since the remaining finite quotient on signs and permutations has no abelian quotient of order three. At the compensating prime we may fix the signs and trivial permutation and then multiply by this subgroup to realize the needed inverse ray class. Any rotations left there are harmless: the negative companion sign makes the local first cohomology zero, including on $F$ and its dual, since the remaining action is unipotent before that sign. This works with either valuation $+1$ or $-1$ modulo three at the designated prime.

Use $Q$ enough times that the common bottom Euler difference $h$ is at most $-10$. These moves preserve membership or nonmembership of $c$ in $H_D$, since the localizations of $c$ at the new sites are zero. Use $n$ moves $N_0$ for $n$ large, killing $B,H_C,Y_D,Z_C$. All have sign $\omega$, no affine inflations, and the new conditions are strict. As in cyclic-nonsplit we can target one at a time; a remaining nonzero class has a nonzero evaluation for some lift of the required Frobenius and none of the other groups increases. At the end
$$
 \dim(A,H_D,Y_C,Z_D)=(n,n+h,n,n-h).
$$
Apply $n-1$ moves $P_0$. In these four groups ask for a nonzero evaluation on every group nonzero modulo its possible line of affine inflations. The dimensions before each step with $j$ descending from $n$ to $2$ are
$$
              j,\quad\max(d,j+h),\quad j,\quad j-h ,
 \qquad d=\dim(H_D\cap\langle c\rangle)\in\{0,1\}.
$$
Indeed a nonzero evaluation drops its group by one and prevents the dual from increasing. Only $Z_C$ may grow after $H_D$ reaches its floor. The excluded fractions are at most $1/3+2\cdot3^{-10}+3^{-20}$ when $H_D$ is still being targeted, and at most
 $2/3+3^{-11}$ afterwards, by the restrictions on affine inflations. Thus
$$
       A=Y_C=\langle c\rangle,\qquad B=H_C=Y_D=0,\qquad
       H_D=d\langle c\rangle.
$$
Apply four $P'$ moves. The dimensions become
$$
 \dim A=1,\quad \dim B=4,\quad \dim C-\dim D=3,\qquad
 C_{\rm aug}=\langle\beta\rangle,\qquad D_{\rm aug}=d\langle \mathbf1 c\rangle .
$$
The scalar bounds and the retained classes give the two augmentation equalities.

Next remove all $D$ classes outside its augmentation by $Q$ exactly as in cyclic-nonsplit §3. For clarity, if $\dim D>d$ the dimension of $C$ modulo its augmentation is at least three. The traces on $C$ of three independent classes modulo $\beta$ are independent on $G_{\rm aff}$. Their joint triple image on this kernel is stable under the cyclic permutation $p$, and hence is all three triples by surjectivity modulo $p-1$. Thus one can require evaluations onto the entire width three on $C$. The other requirements are nonzero evaluation of $D$ and $B$; every $D$ class outside its augmentation is nonzero on $G_{\rm aff}$. The union of excluded fractions is at most
$$
       1-(1-3^{-1})(1-3^{-2})(1-3^{-3})+3^{-1}+3^{-4}<1 .
$$
Reciprocity forces any new $D$ class to have zero inertia, hence to be an old class with zero evaluation. This cuts its dimension, and the $B$ evaluation likewise leaves $A$ unchanged. The lower two flags preserve the stated augmentation equalities. Repeat to reach $\dim D=d$.

If $d=0$ this gives the first outcome. The pairing argument of cyclic-nonsplit §4 now applies verbatim. It uses neither the extra scalar rotation nor the flex prime: the evaluations on $B$ and on the two-dimensional trace space of $C$ are full over the affine kernel. We continue with $d=1$.

## 3. A single top class on the opposite triple

We now have $\dim(A,B,C,D)=(1,4,4,1)$, with the prescribed $c,\beta,\mathbf1c$. At a reflection with $\chi=\epsilon=-1$ write
$$
 S=\{(u,v,u):u,v\in\mathbf F_3\},\qquad
 R=\langle w\rangle,\qquad d_0=(1,0,1).
$$
The local coordinates are unramified and tame inertia readings, in that order. For $C$ they lie in $S\oplus R$ and for $D$ in $R\oplus S$. This is the reflection decomposition after applying the signs. One can use the unramified quadratic extension, on which the residual actions are trivial, and take the indicated eigencomponents. The old lines are the unramified subspaces; the new ones are graphs over the full inertia spaces.

At $N_0$ both graphs have zero slope. At $N'$ the graph for $C$ has the form
$$
                   m w\longmapsto s m d_0
$$
and the graph for $D$ has the form
$$
                   (u,v,u)\longmapsto s' u w
$$
with nonzero $s,s'$ changing sign when the valuation of the twist changes sign. Indeed the square of the old linear action adds the nontrivial rotation $2w$. The common first digit of the companion cancels on squaring a sign-negative semilinear element. On the quadratic extension divide the Frobenius increment of a lift of the desired kernel element by its new inertia increment, an associate of $\lambda$ times the valuation; the two indicated slopes then follow by coordinatewise multiplication by $w$. A scalar multiple of the inertia input does not contribute to the indicated opposite eigenspace. This also proves the last row of the table: on $C$ the unramified discrepancy of nonzero inertia has nonzero sum. On $D$, constant inertia has nonzero unramified discrepancy on the middle, while the sum of the inertia in $S$ is arbitrary.

Apply two $N_0$ moves with old $C$ evaluation onto $S$ and $B$ evaluation nonzero. The full-triple argument above supplies the arbitrary $C$ evaluations after projection onto $S$, since there are at least two independent traces. The fraction of permitted $C$ evaluations is at least $(1-3^{-1})(1-3^{-2})$, and failing on $B$ costs at most $3^{-3}$. Full width on $C$ prevents new inertia on $D$ by reciprocity and hence $D$ stays equal to its one line. The same reasoning on $B$ leaves $A$ fixed. Both Euler differences give $\dim(A,B,C,D)=(1,2,2,1)$ at the end.

Use an $N'$ prime where $B$ evaluates nontrivially and the old $C$ evaluations span a line in $S$ different from $\langle d_0\rangle$. This is possible since $C$ modulo $\beta$ has one free trace and the excluded fractions are at most $3^{-1}+3^{-2}$. Consider the relaxed $C$ group, with all local conditions except at this one prime. These are the old global conditions with this site added to the allowed ramification. The group and its localization do not depend on the eventual sign of the new twist valuation. In its localization the space with zero inertia is exactly the indicated old line. There is at most one possible unramified part modulo this line for inertia $w$. The two choices $s d_0$ are distinct modulo the line. Choose the valuation that prevents this inertia. It follows that the new $C$ has no inertia, hence is exactly $\langle\beta\rangle$. The extra acyclic compensation prime in the ray prescription has zero local cohomology and does not change this calculation. The $B$ evaluation keeps $A$ fixed, yielding
$$
           \dim(A,B,C,D)=(1,1,1,1).
$$

Finally take another $N'$ prime where the old $B$ again evaluates nontrivially. The old $C,D$ evaluations are zero since $\theta=0$ there. In the relaxed $D$ localization the unramified part is therefore a single-valued linear function of the inertia. In particular the two values $s'w$ for constant inertia $\mathbf1$ cannot both occur.
 Choose the twist sign excluding constant inertia. Then $\dim D$ is at most two, because its inertia image has dimension at most one and its zero-inertia part is the old line. On the other hand $\kappa_C=-1$ and $\beta$ persists. We obtain
$$
   A=\langle c\rangle,\quad B=0,\quad C=\langle\beta\rangle,\quad
   D=\langle\mathbf1c,y\rangle .
$$
At this last prime $y$ has nonconstant inertia in $S$, so its trace $\tau=\sum y_i$ has nonzero inertia.

## 4. The two pairing prescriptions are independent

Write $F^*$ for the ordinary linear dual of $F$. At the last $N'$ prime
$$
             \pi^\vee\tau\notin\mathcal L_\lambda(N^\vee),
             \qquad \pi^\vee:\epsilon\longrightarrow F^* .          \tag{1}
$$
Here the target kernel can be expressed as the reduction of the dual lattice $N^\vee$ with the same coefficient sign $\omega$. Restrict to the unramified quadratic field at this prime to check the failure. In this field the quotient has a bottom plane $\mathbf F_3^3/\langle\mathbf1\rangle$ and one further generator represented by $\lambda^{-1}\mathbf1$. On the bottom plane the image of $\pi^\vee$ is the nonzero line represented by $w$, by orthogonality to the constants and nontriviality on the middle. The Frobenius minus identity on $F^*$ has image this same line, since the quadratic Frobenius has rotation $2w$. The class $\tau$ has no unramified component before restriction, and even an extra multiple of $w$ on Frobenius after restriction maps to zero in the coinvariants.

The new Kummer slope for inertia $w$ gives a nonzero element of these coinvariants. Indeed lift $w$ by the integral vector with the same entries. Dividing the quadratic Frobenius increment by the inertia increment gives in the bottom plane a nonzero multiple of $(1,0,1)$ up to a multiple of $w$. The coordinate sum of this vector is nonzero. This proves (1) by the local graph formula, also if a different tame generator or scalar twist unit is used.

Use neutral primes as in trace-elliptic §5, with $\chi$ split and $\epsilon$ negative, trivial rotation and permutation on the linear data, and Frobenius varied by commutators from $G_{\rm lin}$. The common order-two lift in the finite cochain quotient can be used because over the linear data the additional kernels are 3-groups. These primes and any required ray choices preserve all the Selmer groups. The movable primary row of $\theta$ against $z\in\operatorname{Sel}_\lambda(N^\vee)$ is the antisymmetrization on $G_{\rm lin}$ of
$$
                 (l,l')\longmapsto\langle\theta(l),z(l')\rangle
$$
up to a nonzero multiplier. Its annihilator consists of $z=L\theta$ with $L$ equivariant symmetric, whose values are already zero by comparison with the globally Kummer initial marking as in trace-elliptic. The corresponding movement of the $D$ pairing on $\mathbf1c,y$ is the antisymmetrization of
$$
         (l,l')\longmapsto c(l)\tau(l')
                     =\langle\theta(l),\pi^\vee\tau(l')\rangle
$$
up to a nonzero multiplier, by the dot product. If the latter were a linear combination of the former, their difference would give
$$
             z-\pi^\vee\tau=L\theta
$$
in cohomology, after absorbing any nonzero multiplier in $z$. Indeed a vector in the kernel of $\theta$ on $G_{\rm lin}$ then has zero difference reading by surjectivity of $\theta$ there. Thus a linear $L$ exists there, symmetry follows from antisymmetrization, and equivariance from conjugation. The independent binary sign kills the remaining inflation. But $\theta$ is locally zero at the last $N'$ prime while $z$ satisfies its local condition there, contradicting (1). This proves independence. Set the entire $\theta$ row to zero and the opposite triple pairing nonzero in a common neutral operation.

## 5. Passing through the dual lattice

Write $\Sha$ for its 3-primary part in this paragraph. The companion's opposite kernel is zero and its primary dimension is one, so $c$ is Kummer by the square orders and isogeny duality.
 The nondegenerate pairing on the two classes of $D$ makes them a basis of $\Sha(T^\chi)[\lambda]$. The primary kernel on $T$ is zero by parity since $\dim C=1$. The image of $\Sha(T)$ under $\lambda$ lies in the orthogonal complement of $\Sha(T^\chi)[\lambda]$, which meets that kernel trivially. Thus multiplication by $-3$ on $\Sha(T)$ is injective and $\Sha(T)=0$. Consequently $\Sha(T^\chi)=\Sha(T^\chi)[\lambda]$.

The dual isogeny factorization
$$
     N^\vee \xrightarrow{b^\vee} T^\chi
                   \xrightarrow{(i^\chi)^\vee} (N^\vee)^\chi
$$
is $\lambda$ up to sign under the product polarization. On $\Sha$ the first arrow has image perpendicular to $\mathbf1c$, since the augmentation plane on $T^\chi[\lambda]$ is in the kernel of $b$. Hence that image lies in $\langle\mathbf1c\rangle$ by nondegeneracy and dimension two. The second arrow kills this line since its kernel is the constant line in $T^\chi[\lambda]$, by the dual lattice description. Therefore $\lambda\Sha(N^\vee)=0$. The zero primary row of $\theta$ now pairs trivially with all of $\Sha(N^\vee)$, so $\theta$ is globally Kummer on $N$ as required.

This proof addresses the non-Galois permutation case with rotation subgroup containing the sum-zero plane. It uses no arithmetic assertion for the scalar-only or trivial rotation subgroups.
