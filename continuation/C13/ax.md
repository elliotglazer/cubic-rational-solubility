# Lifting a scalar tangent direction in the compact case

Use [formal.md](formal.md) §§1–2. All depths below have $v(\lambda)=18$, so $v(3)=36$ and $v(\epsilon)=9$, even over larger extensions. Take $K=\mathbf Q_3(\zeta)$ or a finite unramified extension. Let A have potentially good reduction, with compatible integral Eisenstein action and prime-to-three polarization. Assume the following.

* The λ-kernel $W$ is K-rational, and over a good field $d\lambda=\lambda D$ with $D$ integral, $D^2=1$, and special $[\lambda]$ an invertible map after relative Frobenius. Use the positive Fermat normalization until taking simultaneous twists.
* In the source coordinates $X_i=(g_i-g_i^{-1})/(2\epsilon)$ of [deep.md](deep.md) §2 the residual matrix $\bar D$ has entries in $\mathbf F_3$. Fix a nonzero residual column $w\in W$ with $Dw=w\bmod\lambda$, using signed integral lifts of the coordinates.
* The first digit N of the positive action, i.e. the actual action $1+\lambda N$ through two letters in a Tate lift of the chosen basis, satisfies $N_\sigma w=0$ for all σ. The valuation component of $N\bar D$ is diagonalizable over $\mathbf F_3$. More precisely, decompose the characters into unit Kummer characters and the character of a uniformizer. We require the constant matrix multiplying the latter in $N\bar D$ to be diagonalizable over $\mathbf F_3$. Zero is allowed.

The Fermat scalar E has $D=1$ in this convention. The conclusion is a pure first Kummer comparison on w for every scalar first class represented by a point of depth at least 15 in the good formal group after untwisting, and for the torsion class. In particular this supplies $w\mathscr D(C)$ at every simultaneous twist C of valuation prime to three over K. The argument is independent of a principalization of the packet and uses no rationality of higher torsion over the chosen good field.

## 1. Higher characters and normalized derivatives

Work over a finite extension containing the indicated torsion, and extend all good models. Use the eigenfunctions g of the λ-torsor as in formal §2. Choose successively $\mu_3$ characters on the three-kernel and $\mu_9$ characters on the $\lambda^3$-kernel extending these coordinate characters. Such choices exist by the elementary divisors, and over a sufficiently large field they are integral Cartier characters by properness of the dual kernel. Write $g_1=g,g_2,g_3$ for the three lists of source eigenfunctions, with constant one, for $[\lambda],[3],[\lambda^3]$. By descent as in formal §1 arrange that $g_i-1$ has coefficients of depths at least $9,3,1$ respectively. Indeed these are the minimum depths of the corresponding dual torsion points by the linear and Frobenius-cubic estimates. Define the integral matrices
$$
                       A_i=dg_i/\epsilon .
$$
In the chosen coordinates $A_1=I$. The ratios $g_2/g_1$ and $g_3/g_2$ descend respectively by λ and by three to units congruent to one through depths 3 and 1. Consequently
$$
               A_2-I=O(v\ge12),\qquad A_3-A_2=O(v\ge28).
                                                               \tag{1}
$$
Write $A_i^E$ for the scalar analogues, with first character in the same convention.

We need the stronger relative assertion
$$
                     A_3 w=w A_3^E\bmod v\ge18.                 \tag{2}
$$
Here are the details. Take a scalar three-point with λ-multiple the generator marked 1, of coordinate $x_0$ in the corresponding source chart. For a three-point Y with λ-multiple the kernel vector w, choose its coordinate x. Formula (3) of deep §2 applies over any good extension at this normalization:
$$
             x^{(3)}-\lambda x=-\epsilon D w/2
                                                   \bmod v\ge27.
$$
Subtract the scalar equation multiplied by w. The difference $x-wx_0$ has depth at least nine. Otherwise the cube of its smallest coordinate would be the unique leading contribution below depth 27, using $Dw=w\bmod\lambda$ and the factors of three in the mixed products. Write $g_2=g_1\,h_2\circ[\lambda]$ componentwise and $B=dh_2$. Evaluate at Y. Its $g_2$ value belongs to $\mu_3$, whereas the λ-multiple of Y has exact coordinates $\epsilon w/2$. Thus
$$
                        B w=-2 x_0 w\bmod v\ge9.
$$
Indeed the linear terms of depths at least twelve are $\epsilon x$ and $\epsilon B w/2$; the others have depth at least eighteen. The same identity holds for the scalar $B^E$. Since $A_2=I+\epsilon BD$, (1) gives (2).

Write $\mathcal D=A_3 D A_3^{-1}$. For the semilinear action of σ on the cotangent rows $A_3$ one has
$$
      \sigma A_3=\frac{\epsilon}{\sigma\epsilon}
                (I-\lambda N_\sigma\mathcal D+O(v\ge36))A_3 .     \tag{3}
$$
The formula denotes the intrinsic action on the covectors including transport on the tangent space. To prove it, use the extension characters $\chi_i$ on the third kernel, together with $\chi_i\circ[\lambda]$ and $\chi_i\circ[\lambda^2]$. The transformed characters are the original ones composed with the inverse Galois action and raised to the cyclotomic power. The cyclotomic adjustment is a multiple of three in the exponent and therefore contributes only in the last layer. The first correction is the product of the $\chi_i\circ[\lambda]$ with exponent matrix $-N_\sigma$. This follows also by restricting to the second kernel, where the character ratio factors through λ, and using the chosen coordinates on W. The remaining characters vanish on the second kernel and are products of the $\chi_i\circ[\lambda^2]$. Thus the derivative correction is $-\lambda N_\sigma A_3D$ plus terms of depth at least 36. The ambiguity of a $[\lambda^3]$-pullback has normalized depth at least 45, proving (3). For the scalar the same formula has zero first correction. In particular for the tentative map $T=A_3^{-1} w A_3^E$ of tangent lines,
$$
              v(\sigma T-T)\ge36,\qquad v(T-w)\ge18 .            \tag{4}
$$
Indeed $\mathcal D w=w\bmod v\ge18$ by (1)–(2), and $N_\sigma w=0$.

## 2. Descent with loss at most eighteen

Let V be the K-vector space of all linear maps from the scalar tangent line into the tangent space of A. Its extension to $\mathbf C_3$ has the norm in the integral good tangent lattices, using minimum coordinate depth. The same norm is given in the $A_3$-normalized frames since these are invertible integral matrices. We prove that any vector of V after scalar extension whose differences under all σ have depth at least a is within depth $a-18$ of a K-vector.

We use the scalar result of [Le Borgne, Théorème 1.7](https://arxiv.org/pdf/0901.0682#page=6), with $m=0$. For $v(3)=36$ the optimal loss $v(3)/(3-1)$ is eighteen. We must check the hypothesis on the **norm** before applying this componentwise. In general a basis orthogonal over K in a descended norm need not stay orthogonal over $\mathbf C_3$.

In the $A_3$-normalized frames (3) for the homomorphism space cancels the common tame sign. Up to errors of depth strictly greater than eighteen the action matrix differs from the identity by λ times a linear combination of Kummer characters with constant matrices over $\mathbf F_3$, the valuation coefficient diagonalizable by hypothesis. For a unit u take its cube root after dividing by the cube of its Teichmüller factor, so $z=\sqrt[3]u-1$ has positive depth. Then
$$
                    \sigma z-z=-\lambda [u](\sigma)
                                             \bmod v>18
$$
with the character in the convention $\sigma\sqrt[3]u=\zeta^{[u](\sigma)}\sqrt[3]u$. Multiplying the frame by factors $I+zB_u$ removes each unit term by a suitable choice of the constant matrix $B_u$. Products of a positive-depth factor with a depth-eighteen correction are negligible. After the constant diagonalization the action in this integral frame is diagonal modulo depth strictly greater than eighteen, with the diagonal multipliers chosen to be genuine characters, powers of the character to $\mu_3$ of a uniformizer. All error bounds are uniform in σ, since the data are in a finite extension.

Denote these diagonal characters by $\sigma b_i/b_i$, replacing by inverses as dictated by the frame convention. For a K-fixed vector of depth d, each coordinate is therefore, to depth strictly greater than d, a scalar multiple over K of the corresponding $b_i$. Indeed divide by the correctly oriented $b_i$ and apply the scalar theorem with error bound strictly greater than $18+d-v(b_i)$. Hence the leading support of the vector consists only of coordinates with $v(b_i)\equiv d\bmod v(K^\times)$.

Choose an orthogonal K-basis for the norm. Such a basis exists by successively choosing a vector outside the previous span and subtracting a best approximation from that span, which exists by local compactness in finite dimension. Scale the basis vectors so their depths are representatives of the distinct residue classes of depths modulo $v(K^\times)$, with the same representative within each class. For one such class the leading coefficient vectors, after dividing the coordinates by $b_i$ times a suitable fixed K scaling for each eligible coordinate, have entries in the residue field of K. They are linearly independent there by orthogonality over K, hence also over the algebraic closure of the residue field. Different classes have disjoint leading supports. This proves orthogonality after scalar extension. The scalar theorem applied to the coefficients in this K-basis, with the individual basis norms included, now proves the asserted vector estimate.

By (4) there is a K-linear map $T_0$ of tangent spaces with $T_0=w\bmod v\ge18$ in the original source coordinates. Project it onto the matching deck type by $(1+D)/2$ on the target. This preserves both K-rationality and the same congruence since $Dw=w\bmod\lambda$. Call the result L. It intertwines deck and hence gives the same tangent map over K for every common cubic twist.


## 3. Exact first Kummer transfer on the logarithmic ball

Let x be a point of the scalar twist over K whose coordinate, after untwisting over a good field, has depth $r>9$. The formal logarithm is a bijection on this ball for A and E by the convergent iteration in formal §2. Put
$$
                       y=\exp_A(L\log_E x).
$$
This is a point of the matching twist over K by equivariance. Its first Kummer is exactly w times the first Kummer of x.

First we check
$$
                        v(y-wx)>27                              \tag{5}
$$
in the source coordinates. For a vector z of positive depth, use $g(z)=1+\epsilon z+O(\epsilon^2 z^2)$, and
$$
       f(z)=1-\epsilon^3 D z+
                           O(\epsilon^6 z^2,\epsilon^3 z^3).
$$
Here the higher terms of degree at least three have coefficients divisible by $\epsilon^3$, and the quadratic term has the stronger divisibility from inversion symmetry. Substitution in $f([\lambda]z)=g(z)^3$ gives for $v(z)>9$
$$
               [\lambda]z=\lambda D z-D z^{(3)}
                                                      \bmod v>45 .
$$
Indeed the quadratic error after division by $\epsilon^3$ from the coefficient $3\epsilon^2$ has depth $27+2v(z)>45$, and the higher pure cubic error from the cube of the nonlinear part has depth at least $27+6v(z)$. The errors on the f side are still deeper since $v([\lambda]z)>27$. Therefore
$$
                  \log_A z=z-z^{(3)}/\lambda \bmod v>27 .
$$
The first omitted term of the logarithm iteration has depth at least $3v(z)-18+36>27$. This same expression holds for E, and w has coordinates $0,\pm1$. Since $L=w\bmod v\ge18$, the two logarithms at y and wx agree through depth 27. The logarithm is an isometry on this ball by the strict contraction argument, proving (5).

Choose a λ-division d of x. All such divisions are in the formal group since the special kernel is connected. They have depth strictly greater than three by the cubic leading terms. The same calculation at depth $v(d)>3$ gives
$$
                 [\lambda]d=\lambda D d-Dd^{(3)}\bmod v>27,
$$
on either space. Indeed $v([\lambda]d)>9$ and the previously displayed errors, with the weaker required cutoff, still suffice. Since $Dw=w\bmod\lambda$, the point with coordinates wd satisfies $[\lambda](wd)=y\bmod v>27$. A further division of the error is possible in the ball of depth strictly greater than nine by the logarithm. Thus choose a division $d'$ of y such that $d'=wd\bmod v>9$.

On the ball of depth strictly greater than three, any formal addition or inverse agrees with coordinate addition or negation modulo depth strictly greater than nine. Use odd parameters so the error begins in degree three. This also holds for the deck action, since its linear matrix is the identity modulo λ. For Galois descent in the source coordinates, the g functions are transformed by a common character convention and a unit pulled back by $[\lambda]$, with the latter unit congruent to one modulo $\epsilon$. Evaluated on the division points the pulled-back factor contributes zero through depth nine to the normalized coordinates, since $[\lambda]d$ and $[\lambda]d'$ have depth strictly greater than nine. More explicitly the normalized odd coordinates of a product of the unit with g differ from those of g by a term of depth at least $v([\lambda]d)$. The remaining scalar normalization factor $\epsilon/\sigma\epsilon$ or its inverse is the same on the two models. This uses the K-rationality of both first kernels; the additional common twist only applies powers of deck. Hence all Galois differences of the two divisions agree via w through depth nine. Since a nonzero λ-point has exact depth nine, their λ-Kummer cocycles agree.

### 3.1. The covered scalar rows

For the scalar equation $s(s-1)=w_0^3/c$, $C=[c]$, write $q=w_0/\sqrt[3]c$. It is enough here to use the smooth Weierstrass model
$$
               X=(s-1/2)/\epsilon^3,\quad
               Y=(q/(-1/4)^{1/3}-1)/\lambda,\qquad
               Y^3-Y-\lambda Y^2=-4X^2
$$
with the sign of the quadratic coefficient given by $3/\lambda=-\lambda$. The point at infinity is the identity and a formal coordinate is $Y/X$ up to sign. If $v(s)>0$, then $v(q)=v(s)/3>0$ and this coordinate has depth nine. Its difference with the coordinate of the branch at zero has depth strictly greater than nine since the leading residues agree. Thus the point differs by a branch torsion point from one in the logarithmic ball. This statement is unaffected by integral changes between formal parameters.

Consequently all near-zero scalar samples of scalarcluster:main transfer. The coefficient class itself transfers by division of the corresponding packet kernel point, since $N w=0$ in the untwisted normalization. The nonunit twist assertion follows from their exhaustion of the scalar first condition. This includes further unit residue degrees, since the local arguments and scalar near-zero tests are unchanged.

For a unit coefficient the unramified scalar line also has a logarithmic-ball representative. Take $s$ near zero of depth three in the original λ valuation with $c\,s(s-1)$ a cube, and choose the leading residue so that $[s-1]$ is nonzero unramified. This is possible by the simple-root inverse near zero and surjectivity of the residue trace, since the leading coefficient of the cube can be freely prescribed. The class $[s-1]$ is a scalar reading up to sign and the coefficient, by the product relation. Thus over K of residue degree one these and the coefficient exhaust the unit case when $C\ne0$ is invariant under the negative involution. If $C=0$ over that K, the first condition is the full anti-invariant space. The second generator, of first grade one, is supplied by a scalar three-point of depth three and is outside the stated logarithmic-ball hypothesis. Additional arguments are needed for this generator and for any extra unit generators over larger residue degrees.


### 3.2. Reversing the reference direction

The following variant will also be used. Give the reference elliptic curve either deck orientation, with differential $s\lambda$, $s=\pm1$, and take any reference coefficient before making the common twist. Replace the conditions on w by
$$
                Dw=sw\bmod\lambda,\qquad N_\sigma w=n_\sigma w
$$
where n is the actual first digit of this reference. Retain the valuation diagonalizability condition. Then the same first transfer holds with the new reference. The comparison here uses the same abstract deck for the twist on both sides. Reversing the deck reverses the exponent of the change of the equation coefficient.

Indeed in (2) use the scalar equation with $s$ on the right. The linear evaluations of B are unchanged and the factors of s in the derivative comparison agree. In (3) the reference correction is now $-\lambda n_\sigma s$, which cancels on w. On the homomorphism space subtracting the scalar matrix from the valuation coefficient preserves diagonalizability. Use $(1+sD)/2$ for the tangent projection. The logarithmic expansion of §3 is unchanged since its division by the differential cancels s, and the λ-division expansion matches by $Dw=sw\bmod\lambda$. All descent statements on the first kernel are unchanged. In particular when the middle is of the reversed type and the actual digit there is $\sigma_0=\tau+\rho$, the reference first condition is $\mathscr D(\sigma_0)$, in additive cube-class notation. The majority equation coefficient is $C=-\tau$. In fact in $z^3=c\,t(t-1)$ the descent operator relative to the coefficient-one model is deck to the power $[c]$, giving digit $-[c]$ because $\zeta=1-\lambda\bmod\lambda^2$. With reverse orientation this becomes $+[c]$.

## 4. Application to a separated packet with only opposition at three

Use the compact configuration of [deep.md](deep.md) and suppose that the **local** movements $\alpha,\beta$ are both zero. Write K for $\mathbf Q_3(\zeta)$ here, $H$ for K or its unramified quadratic extension, and $v_K(\lambda)=1$ for the cube-class filtration. We first take $\rho$ of nonzero valuation modulo three. After the last neighbor, $D$ in the torsor coordinates is constant modulo λ, with e of reversed type and $f,U,V$ of majority type. Indeed repeat deep §5 (5) also for $P=e$, $i=V$ and $P=U$, $i=e$. Both entries of the first digit are zero because $\beta=0$, so the only possible grade-six terms vanish. These coordinates together with the functorial U row and V column give the claim. Equivalently here deep §2 applies on the last model too.

Let $F=\langle f,U,V\rangle$. In the following local formulas $\mathscr D$ is the full first scalar condition over the positive field, and $D_C=\mathscr D(C)^-$ over the rational negative base. In particular $D_C$ denotes a space of characters, distinct from the differential matrix D above. Put $\sigma_0=\tau+\rho$. At every old site the transfer gives
$$
 \begin{array}{ll}
 F\mathscr D(C)\text{ purely}, & v_K(C)\ne0\bmod3,\\
 e\mathscr D(\sigma_0)\text{ purely},&v_K(\sigma_0)\ne0\bmod3 .
 \end{array}                                                    \tag{6}
$$
Here $v_K(C)$ denotes the valuation of a representative modulo three. The first assertion uses §3 on each axis. The second uses §3.2 with the reversed reference of original coefficient ρ. In both cases the projection to those axes equals the indicated condition by local self-duality and nonsingularity of their metric. For a unit argument the corresponding inclusion at least supplies the coefficient and unramified lines.

### 4.1. The zero digit on one block over K

Two boundary assertions over K will be useful.
* At $\tau=0$ the signed B plane projection is all $FD_0$, where $D_0$ is the full two-dimensional anti-invariant space.
* At $\sigma_0=0$ the pure e first condition is $e\mathscr D(0)$, so its A part contains all additive characters on e.

Here is a direct check. The unramified direction on every zero-digit coordinate is already supplied by §3.1. A coordinate P with zero digit has a rational lift $Y_P=\lambda^{-2}P$ to the three-kernel, and its first Kummer is the column of the actual second action digit. The diagonal e reading when $\sigma_0=0$, or f reading when $\tau=0$, is the scalar cyclotomic reading, a nonzero multiple of $Z=[\zeta]$. Indeed the first digit on the column vanishes, and the diagonal of the Hermitian similitude identity to second order gives twice this reading as the second digit of the cyclotomic character. Since $\lambda^2=-3$ this gives the assertion by the Kummer interpretation of $\mu_9$. This calculation uses the literal orthogonal e and f basis lines in [C28/packet.md](../C28/packet.md) §1.

When $\tau=0$ the f column has U reading zero by the true scalar projection. The U column has U reading the scalar second digit by the same projection. The V line has the scalar condition by the true inclusion. Project to B. These readings and the unramified rows span the full anti-invariant plane, as required. When $\sigma_0=0$ the plane first space is pure and complete by (6). Hence all plane errors in the e column can be subtracted, giving $eZ$ purely. With the unramified direction this exhausts the e condition. The scalar equality $\mathscr D(0)=\langle Z,\text{unramified}\rangle$ follows by the same scalar three-point calculation and the local dimension two.

### 4.2. The original invariant and actual marks

Write $\delta=\delta_J$ on the local group. This is an additive character since $r=0$. Every restriction of the old primitive $z_{ab}$ in middlestart:Brauer is a fixed scalar multiple of δ, since the line group is central and δ is nonzero on the center. For **any** of the actual tangent comparisons one has
$$
                      (\tau+\rho)\cup\delta=0.                  \tag{7}
$$
Indeed the packet projection of the marked Kummer has zero first row. Shortening it by λ gives a first Kummer with middle δ. Pair with the middle kernel point's first Kummer, which is $\sigma_0 e$. The old value $-\tau\cup z_{ab}$ therefore equals $\rho\cup z_{ab}$, a restriction of a fixed class over the original field. In particular a change respecting (7) preserves the invariant sum for the same total local degree. The sign-field computation suffices, since restriction through degree two is injective on the three-part and the local invariant scales by that degree.

When $\delta=0$ the lines are split, so one can retain any chosen nonunit coefficient at the old split sites and take the trivial mark. Suppose henceforth that $\delta\ne0$.

If δ is unramified, every actual old coefficient C has nonzero valuation modulo three by (7) and the unit annihilator of the unramified class. This remains true on H. If δ is ramified and $v_K(\rho)=1\bmod3$, the same conclusion holds. Otherwise $\sigma_0$ has valuation one modulo three, and the pure e comparison in (6) forces δ into $\mathscr D(\sigma_0)$. The unit part of this scalar condition is of depth at least two by the near-zero generators of scalarcluster:main, whereas a ramified additive character over $\mathbf Q_3$ has nonzero grade one in cube classes on K and retains it on H. This is impossible. In both cases retain the **actual** tangent and sign algebras with their coefficients and marks. Their positive completions are K or H as above, since a compositum of K with a second distinct quadratic over $\mathbf Q_3$ is unramified quadratic over K. The first assertion of (6) gives the full pure scalar plane at every retained site.

It remains to handle ramified δ and $v_K(\rho)=2\bmod3$. Use four rational copies instead of each original degree-four tangent and sign algebra at three.
* If $\rho\cup\delta=0$, take $\tau=0$. Then $\mathscr D(\rho)$ has one invariant coefficient line and a grade-one additive line by scalarcluster:main. The latter is exactly the additive annihilator of ρ by scalar duality and dimensions. Thus $e\delta$ is a pure A Kummer by (6), and the signed B plane projection is full by §4.1.
* If $\rho\cup\delta\ne0$, take $\tau=-\rho$. Then $e\delta$ is pure by §4.1 and the full plane has the scalar condition by (6). Moreover $D_C$ is the annihilator of ρ in the additive two-space, so $D_C+\langle\delta\rangle$ is that whole space.

In either case take λ times a packet Kummer above $e\delta$ and zero on the separate scalar. The inverse of C28/packet (3) is integral on this pair of cocycles, and is a genuine Kummer by the saturation argument there. Project to the required sign, using that the middle is already correct. The remaining bottom error is a pair of additive characters, since top and middle agree. Each bottom can be changed by an arbitrary element of $D_C$ via $\lambda^2$ times a scalar Kummer on the separate factor or on the true V line. It can also be changed independently by a multiple of δ using a residual top coboundary. In fact for $r=0$ the matrix $D_g$ in the first display of middlefour.tex is alternating and on the nontrivial center is a nonzero multiple of an invertible skew matrix times δ. These coboundaries do not change the middle. They lift to actual Tate coboundaries, and one may again project to sign. This proves the full actual marked comparison since $D_C+\langle\delta\rangle$ is the additive space in both cases. Formula (7) holds for both choices, proving the invariant assertion too.

## 5. Global use of these profiles

Continue in the conditional setting of [C23/packet.md](../C23/packet.md) §§1–7,9.2 and [C28/positive-packet.md](../C28/positive-packet.md) §1, with positive short norm and lengths $(2,2b)$, $b\ge2$. At the original wild sites just constructed the signed B projection is precisely $FD_C$, so $h=z_0=0$ there and $fD_C\subset\Pi$. At retained split sites the same assertion uses the full scalar space. For the symmetric trials the first movement is zero. Their prescribed quadratic middle primitive is zero, and the scalar seconds over zero are genuine first scalar Kummers by shortening. Hence the discrepancy on $L\cap(*\oplus FD_C)$ is zero by scalar duality. This gives the local symmetric criterion without imposing that split old middle projections be scalar. At the supplementary odd site use deep §5.1 with the cubic radicals included there. With $\beta=0$ the differential matrix is diagonal modulo λ, giving the whole aligned profile of formal §6.3 by the same calculation.

For completeness the local index pairs at the rational replacements $\tau=0$ and $\tau=-\rho$ above are respectively $(1,4)$ and $(0,0)$. In the first case the e part of B has dimension one by the scalar condition of coefficient ρ, and the signed plane has dimension six. In the second case the e part of B is zero and the signed plane has dimension three. Subtract the three-dimensional first kernel for the packet and the one-dimensional first kernel for the scalar. For retained original algebras the contribution per degree-four copy is $(2,8)$ as in C23/packet §9.2. With $M_0$ copies of the original local degree at each original finite prime, use the same schedule there, increasing the auxiliary odd residue degree l if necessary. In the two rational replacement cases the shifts in the initial indices are respectively
$$
                      (2M_0,8M_0),\qquad(-2M_0,-8M_0).
$$
Thus the scalar index can still be reduced to one by the good negative decrements $(-1,-2)$, and the packet index remains odd. The common additional field and the odd tame fillers have trivial lines. The calculation of the old sum above permits precisely this substitution of rational copies. All local choices prescribe one simultaneous global twist.

This proves the proposed compact local input for nonunit opposition and zero local long movement. In the same geometry a nonzero unramified β is impossible. The second digit in row e and column U of the Fermat-normalized packet action has differential a nonzero constant times $\rho\cup\beta$ because $\alpha=0$. The latter cup is nonzero for nonunit ρ and a nonzero unramified β. The remaining ramified β case requires a different comparison.
