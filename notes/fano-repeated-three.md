# Repeated character plus a third line

Calculations for the rank-three definite part, 22 December. This identifies a restricted shape left after the elliptic-axis and two-pencil arguments. The arithmetic obstruction below is to a particular reduction, not to the rational point conjecture itself.

## 1. Residual shape

Work after a field extension of degree prime to three, with $\mu_3$ present, all residual actions through three-groups. Use the coordinates $h,E=\mathbf F_3^3,Z=\langle z\rangle$ from fano-definite-pair §4, where $E$ has form minus the dot product. The form used on the entire module may be scaled uniformly. The maximal definite piece $P$ has CM rank three. Assume two copies of a single geometric equianharmonic curve $B$ with the same arithmetic and deck character, and a third $B'$ of the same deck type whose arithmetic character differs by a nonzero cubic character. Let $L$ and $L_1,L_2$ denote the saturated intersections of the integral lattice with $P$ and its two character spaces. Write $D=L/\lambda L\subset M$ and $U=L_1/\lambda L_1\subset D$. Assume the first kernels of all genuine elliptic directions are isotropic, since otherwise ellipticaxis applies. Then $U$ is a totally isotropic plane: any of its vectors can be attained by a genuine elliptic homomorphism by integral Tate comparison or the geometric Eisenstein Hom description.

Use the table of fano-definite-pair §4 and the two-pencil argument fano-elliptic-quotient. Outside the cases already solved by a stable six or a line, the only remaining Sylows with a totally isotropic fixed plane are $A,H$, and their fixed plane is exactly $U=Z+\langle u\rangle$, $u=e_1+e_2+e_3$.

Let $w'$ generate $L_2$. It reduces to a nonzero vector of $U$. The two projections onto the distinct rational characters carry the total saturated lattice $L$ to $\lambda^{-1}L_i$, by writing a projector as the difference from a scalar divided by the difference of two eigencharacters at an element separating them. Thus $L/(L_1+L_2)$ has length at most one by projection onto $L_2$. It is nonzero by the residual coincidence. Choose $w\in L_1$ matching the reduction of $w'$. Then
$$
          y=(w'-w)/\lambda,\qquad
          D=U+\langle \bar y\rangle,\qquad
          (g-1)\bar y=\psi(g)\bar w ,
$$
with $\psi$ the nontrivial ratio character in the convention $(\rho_{B'}/\rho_B-1)/\lambda\bmod\lambda$. This already forces $\psi$ to factor through the line group. The vector $\bar y$ has no $h$-part, since otherwise its rotation differences modulo $Z$ span a plane, not a single line. Some rotation moves it: the only fixed vectors of $A$ are in $U$. Hence $\bar w$ is proportional to $z$, which we now normalize by choosing the generators. Also $\beta(\bar y,z)=0$ by the same $h$-part assertion.

For $H$, the permutation must move $\bar y$ only by a multiple of $z$, forcing its $E$ part constant, impossible. Thus $A$ is necessary. For $A$ write $\bar y=v+c_0 z$ with $v\in E$, not in $\langle u\rangle$. Then, with the standard scalar convention for the action, $\psi(r_{(a,b,c)})=-(a,b,c)\cdot v$. Note that $U$ need not be the radical of $D$. Its pairing with $\bar y$ can be nonzero on $u$ when the off-diagonal Gram entry on $L_1$ has valuation one. This case must be separated.

## 2. An additional geometric test when $\langle\bar y,u\rangle\ne0$

Here $v$ has nonzero sum, so precisely two entries agree. Permute coordinates so these are the first two. The repeated character lets us change $w$ by $\lambda$ times any vector in $L_1$, hence normalize $v=b e_3$ and $c_0=0$, $b\ne0$. These choices can be made with actual elliptic maps on the geometric Hom lattice by approximation modulo $\lambda^2$ and descent, with the third line also taken primitive at three. Let $P_0$ be the abelian surface spanned by the chosen $w$ and $w'$, with the restricted polarization of $J$. Its three-adic Hom lattice has basis $w,y$ by the same projector-denominator argument as above. Write
$$
      m_w=3a,\qquad m_{w'}=3a'
$$
for the geometric degrees of the two restricted elliptic polarizations, measured on the actual maps. Both are divisible by three by isotropy. Then the Hermitian Gram determinant on the Hom lattice of $P_0$ is $3aa'$ times a three-adic unit, since $w,w'$ are orthogonal and $\mathrm{Nm}(\lambda)=3$. The norm of $y$ is $a+a'$, a unit by $v=b e_3$.

Consider the Albanese projection $S\to P_0^\vee$ based at the line labelled $(e_1-e_2)/\lambda_d$. This map is rational over the ground field and deck equivariant. Indeed the projection of the mark $\eta$ is literally zero since it pairs trivially with $z,e_3$. The fixed lines carried to zero are exactly the nine labels of the first pair $(1,2)$. Differences within the pair lie in $\langle z,e_1,e_2\rangle$, whereas the other two pairs are already separated by pairing with $z$, by the label formulas of fano-elliptic-quotient §2.

Pull back the origin and use the virtual intersection computation of fano-scalar-elliptic §7. The total degree is the Gram determinant, since a geometric identification of the surface with $B^2$ gives the two maps of fano-elliptic-quotient §3; one can equally use any genuine geometric basis of the Hom lattice. If $X$ has no zero-cycle of degree prime to three, the total is congruent to nine modulo nine. In applying the computation, every Galois orbit of lines has size nine, so the virtual Euler-characteristic contribution from each orbit is already a multiple of nine, independent of the individual weights. In detail, on the free deck locus descend the equivariant Koszul complex for the pullback of the origin. Its degree-zero virtual class on the quotient can be supported in dimension zero: over each component mapping to the origin its generic cohomology modules in degrees $0,-1$ have equal length, since the source is smooth of dimension two and locally at the generic curve a pair of equations generates a principal ideal in the discrete valuation ring. Remove finitely many closed points to cancel these classes, descending first by the free action. Away from that fibre there is no support. Thus the class on $S$ is a sum of free-orbit terms and terms supported on the fixed lines by equivariant localization. Each free term contributes three times a degree on the quotient, divisible by nine under the no-point assumption. Every fixed contribution is a multiple of nine by the orbit sizes. The Euler characteristic is the intersection number by ordinary Riemann–Roch.

It follows that $aa'\equiv0\bmod3$ is necessary in the unresolved case. Precisely one of these two is then zero modulo three. In particular the case of two elementary elliptic degrees (three-adic order one each) gives a point without invoking the interpolations.

## 3. Radical $U$ and the two cubic characters

Now assume $\langle\bar y,u\rangle=0$. The vector $v$ has sum zero, with three distinct entries, and after permutation and normalization we take $v=e_1-e_2$. We may arrange $c_0=0$. Write $r=(a,b,c)$ for a rotation with $a+b+c=0$, and denote
$$
              d=b-a,\qquad \theta=c.
$$
Then $\psi=d$, and the class $\eta$ with initial label as above has projections
$$
          \langle\eta,z\rangle=0,\quad
          \langle\eta,u\rangle\sim d,\quad
          \langle\eta,\bar y\rangle\sim\theta,
$$
up to the units from the common pairing and choice of signs. These follow immediately from $\eta(r)=(-a,b,0)\bmod Z$. The characters $d,\theta$ are independent on $A$.

Let $r_w,r_{w'},r_u$ denote the elliptic adjoints using these lifts. Work on any scalar twist $t$, and fix a length-two Kummer lift $X_2$ of $\eta$, meaning one reducing literally to this cocycle; the argument is local or global as applicable. The reductions $r_w\eta,r_{w'}\eta$ vanish. Thus the first nontrivial projected cocycles are
$$
              A_w=(r_w X_2)/\lambda,\qquad
              A_{w'}=(r_{w'} X_2)/\lambda
$$
in the respective first kernels. Using common coordinates from the geometric identification, their classes satisfy
$$
        A_{w'}-A_w=\nu\theta\quad(\nu\in\mathbf F_3^\times),
        \qquad d\in L_B,\quad A_w\in L_B,\quad A_{w'}\in L_{B'} .     \tag{1}
$$
Here $L$ denotes the first Kummer image for the given scalar twist. The difference formula follows by adjunction from $w'-w=\lambda y$, since division of the adjoint difference introduces just a sign and the image of $\eta$ by $y^\dagger$. One may use true maps or approximation at the indicated precision.

To see the first-kernel assertion explicitly, the Kummer class at the second level, paired via an elliptic projection, maps trivially to the Weil–Châtelet group. If its literal cocycle values lie in the first kernel, then the corresponding first-kernel cocycle maps to that same trivial class. This uses no injectivity of the map between the two first cohomology groups.

Write $\beta_0$ for the Kummer class of a generator of $B[\lambda]$, where the letter $B$ now includes the twist $t$. The corresponding class for $B'$ is $\beta_0+d$: the torsion connecting cocycle is the first digit $(\rho_B-1)/\lambda$ in the same chosen coordinates. At a place $q$ the local Kummer image on an elliptic curve is isotropic for the scalar cup product with itself. Indeed the Rosati dual of $\lambda$ is $-\lambda$ and we have fixed the common rank-one first kernel over a field containing $\mu_3$. Thus (1) implies locally
$$
              d\cup\beta_0=0,\qquad
              \theta\cup(\beta_0+d)=0.
$$

## 4. Full local image away from three

At any finite place $q\nmid3$ with $d,\theta$ locally independent, the local line group is $A$. Both first Kummer images have dimension one. This follows from the finite prime-to-residue-characteristic torsion group on which the index of the endomorphism is the size of its kernel, since the pro-residue-characteristic part contributes nothing. Hence
$$
       L_B=\langle d\rangle,\qquad
       A_{w'}\notin\langle d\rangle,\qquad
       \beta_0+d=0.
$$
Indeed $\beta_0+d$ lies in both Kummer lines. In particular $B'[3]$ is rational. It follows that $B'$ is isomorphic to $Y^2+Y=X^3$. To check this, the latter curve has all nine points of order dividing three rational over a field containing $\mu_3$, by the division polynomial $3X(X^3+1)$ and its fibres. The six automorphisms act faithfully on this group, so a twist with full rational three-torsion is trivial. This integral model has discriminant $-27$ and good reduction away from three, including at dyadic places. Its first Kummer line is therefore the unramified line, since prime-to-residue-characteristic division of a point extends over the maximal unramified extension.

Thus $d$ is ramified and, writing $\tau_q$ for a tame inertia generator on the three-part, we get
$$
        A_w|_q=-\nu\,\frac{\theta(\tau_q)}{d(\tau_q)}\,d|_q.      \tag{2}
$$
The ramification assertion applies already under local solubility of $X$, without assuming a chosen global twist. Indeed the asymptotic tangent construction gives a point of the Fano surface on some twist over a local extension of degree at most two. Its mark is Kummer there and has a length-two Kummer lift, literally reducing to the given cocycle by addition of a coboundary. Independence and the inertia ratio are preserved by restriction through extensions of degree prime to three. The argument requires no control of that twist at other places.

For a *single* global twist a constrained stopping proposal would be to require $A_w\in\langle d,\beta_0\rangle$ globally. This is necessary, for example, if the two projected points on $B$ come from a rank-one Eisenstein Mordell–Weil group modulo torsion and the torsion group at three is exactly $B[\lambda]$, with $d$ and $\beta_0$ globally independent. To see this, the point above $r_w X_2$ is divisible by $\lambda$ since its Kummer reduction is zero, and its quotient point gives the indicated $A_w$ up to a torsion Kummer. The projection via $u$ gives $d$ up to a unit. If $d$ and $\beta_0$ are globally independent, the rank bound then implies the constraint. In particular that independence holds if the torsion Kummer acquires fresh ramification at a place where the line group is unramified. By (2) all the inertia ratios would have to agree, since $\beta_0=-d$ at every full-image place. Disagreement survives all prime-to-three extensions, by taking above each such place a completion of degree prime to three. This is an obstruction to that specific arithmetic reduction, not a counterexample to the rational point assertion.

## 5. Two variants

The argument of §2 also applies to an isolated pair of distinct elliptic characters with saturated first kernel $\langle z,e_3\rangle$ when the line group is $A$ or the full rotation group $V$. The projections still annihilate the marking and all line orbits have size nine. In particular if a negative lift exchanges the two axes, their primitive norm valuations are equal. Because the norm of the divided difference is a unit, both valuations must be exactly one at three and the geometric test gives a point.

In the nonradical case of §2, the analogue of (1) after the indicated choice of $w$ has $A_{w'}=A_w$, since $\bar y$ pairs trivially with $\eta$. In this case $\psi$ is proportional to $c$ and the projected mark on $u$ proportional to $b-a$. These two characters are independent at any full-$A$ place. Away from three the Kummer line of $B$ there is generated by $b-a$, and the Kummer line of $B'$ contains $\beta_0+\psi$, independent of $b-a$. Thus $A_{w'}=A_w=0$ at such places.

## 6. Mixed inertia forced by full local image

Continue in §3 with a full-$A$ place $q\nmid3$ and local solubility. Write $R$ for the action on the whole lattice divided by the scalar character of $B$, so on the definite piece its action is the identity on $B^2$ and the cubic ratio on $B'$. It preserves the Hermitian form because both original similitude multipliers are cyclotomic. On reduction it is the original line action. Write $W=P^\perp$ for the mixed subspace, $K$ for its saturated rank-two lattice, and $H$ for the Gram matrix on $K$.

Then $K/\lambda K=U$ inside $M$ by primitivity, rank, and the fact that $D^\perp=U$. The elementary divisors of $H$ both have $\lambda$-valuation at least two. Indeed by unimodularity the discriminant modules of $K$ and $L$ are isomorphic equivariantly via the gluing graph. In detail, both projections of the total lattice are the full dual lattices, by primitivity and unimodularity, and the quotient by the sum of the two intersections projects isomorphically onto each discriminant module. In $L$, the Gram matrix on the basis $w,u$ of $L_1$ is divisible by $\lambda^2$: all entries are divisible by $\lambda$ by isotropy, the diagonal entries are rational, and the off-diagonal entry is divisible by $\lambda^2$ since the pairing of $u$ with $(w'-w)/\lambda$ is divisible by $\lambda$ in this radical case. The remaining basis vector $y$ has unit norm and pairs with $L_1$ into $(\lambda)$. Splitting it off proves the assertion by the integral Schur complement.

Choose a generator $\tau$ of the pro-three tame inertia, and an arithmetic Frobenius $\phi$ adjusted by inertia so $d(\phi)=0$. This is possible by §4. The decomposition action on the lattice is pro-three by its reduction, so wild inertia and non-three tame inertia disappear. With $Q$ the residue field size we have
$$
                R_\phi R_\tau R_\phi^{-1}=R_\tau^Q.
$$
The action of $R_\phi$ on $P$ is trivial, and its reduction on $M$ is a nonidentity scalar rotation $r_{(a,a,a)}$. The operator $R_\phi-1$ on the mixed piece has the form $C H$, where $C$ is integral, invertible, and skew modulo $\lambda$. Indeed it maps the dual lattice $K^\#$ into $K$ because $R_\phi$ is the identity on $P$. Thus factoring out $H$ on the right gives an integral $C$. The rank of $C\bmod\lambda$ equals the rank of $R_\phi-1$ on $M$ because projection to $K^\#$ is onto and $K$ is primitive. This rank is two by the rotation formula. Unitarity gives $C+C^*+C^*HC=0$, proving the skew assertion.

**Claim.** The restriction of $R_\tau$ to $W$ is nontrivial unipotent. Write $D_\tau=(R_\tau-1)/\lambda$ on $K$, integral since $K$ reduces to the fixed $U$. On the one hand $D_\tau\bmod\lambda$ has rank at most one. Indeed $(R_\tau-1)(\lambda^{-2}K)$ modulo $K$ lies in the image of $R_\tau-1$ on the discriminant module, a cyclic module by the action on $P$ since the latter difference has rank one there. The displayed image lies in $\lambda^{-1}K/K$, hence has dimension at most one. On the other hand the eigenvalues of $R_\tau$ are permuted by the $Q$-th power, so are roots of unity. They have three-power order since both reduce to one. Their degrees over $\mathbf Q_3(\zeta)$ are at most two, so they belong to $\mu_3$.

If the eigenvalues are distinct, $D_\tau$ has distinct eigenvalues modulo $\lambda$ and diagonalizes integrally. The eigenvectors are orthogonal because the two eigenvalues of $R_\tau$ have norm one. Since $Q\equiv1\bmod3$, Frobenius commutes with this semisimple inertia. Thus both $R_\phi$ and $H$ are diagonal on this integral basis. This contradicts invertible skew $C\bmod\lambda$. If both eigenvalues are the same nonidentity cube root, $D_\tau$ is invertible, another contradiction. Finally if $R_\tau$ is the identity on $W$, then its difference from the identity has rank one on the whole rational space and cannot reduce to a rank-two rotation. This proves the claim. In particular $W$ is isotropic over the local Eisenstein coefficient field, using the image of the unipotent difference: if $N=R_\tau-1$ on $W$, then $1+nN$ is unitary for all integers $n$, hence $N^* H N=0$.

Consequently the number $a=\langle w,w\rangle/3$ is zero modulo three, whereas $a'=\langle w',w'\rangle/3$ is a unit. To see this choose $k_0\in K$ reducing to $z=\bar w$. The vector $p=(w-k_0)/\lambda$ pairs with $L_1$ into $(\lambda)$, so $\bar p$ is in $U^\perp=D$. Its component along $\bar y$ modulo $U$ is $-a/(a+a')$, by direct pairing with $y$. Therefore
$$
           D_\tau\bar k_0=-(r_\tau-1)\bar p
            =\frac{a}{a+a'}d(\tau)z.
$$
Nilpotency proves the assertion.

One further consequence holds if $b=\langle w,u\rangle/3$ is a unit. In that case $H/3$ is invertible, by the Schur complement above (its off-diagonal entry on the definite side stays a unit after division by three, and its first diagonal entry vanishes modulo three). Then $R_\phi=1+3C(H/3)$. The last product reduces to an invertible trace-zero matrix, the product of a skew and a symmetric matrix, hence has distinct eigenvalues modulo three in an algebraic closure. The two eigenvalues of $R_\phi$ therefore differ by an element of three-adic valuation one. Their ratio is $Q$ or its inverse by the conjugation action on the rank-one nilpotent $N$. Thus $v_3(Q-1)=1$. This excludes any locally soluble full-$A$ place of residue size one modulo nine in this subcase.
