# The two arithmetic Brauer directions on the compact model

Use the surface $Y$, field $K=\mathbf Q(\zeta)$, and the geometric lattice calculation of C22/compact-brauer.md §§1–4. Write $d:w\mapsto\zeta w$, $\lambda=1-d$, ${\cal O}=\mathbf Z_3[\zeta]$. In particular a lattice called rank two over ${\cal O}$ has ordinary rank four. Discriminant valuations below refer to the ordinary $\mathbf Z_3$-form. Using the two modular quotients of modular.md, the exponent bound of C22 can be sharpened to
$$
              \boxed{\big(\operatorname{Br}(Y)/\operatorname{Br}(K)\big)
                              [3^\infty]\simeq\mathbf F_3^2.}     \tag{1}
$$
Both classes are invariant under $s\mapsto1/s$ and under all three cubic rotations of $u,s,w$. Inversion of $u$ acts by minus one. This is a calculation on the proper model, with no claim about additional classes on the open locus.

## 1. The two signs of the transcendental lattice

Use the unimodular lattice $H=H^2(Y_{\bar K},\mathbf Z_3(1))$ with split Picard lattice $N$ and transcendental orthogonal $T$. Write $M=(H^d)^\perp,\ N'=N\cap M$, so $M=\lambda M^*$ and $T,N'$ are primitive complements in $M$. Here star means ordinary dual. These inputs, including the generators of $N'$, are from C22/compact-brauer.md. Let $\iota$ invert $s$ fixing $u,w$. This involution preserves the blowups, the two branch families together and the resolution of the nodes, and commutes with $d$. It fixes each $P_i$ and interchanges $Q_0,Q_\infty$ in the notation there. Its two eigenspaces split integrally at three and are orthogonal.

The minus part of $N'$ is generated over ${\cal O}$ by
$v=\lambda(Q_0-Q_\infty)$, since $2$ is a unit. Its matrix on $v,dv$ has diagonal $-12$ and off-diagonal $6$, giving discriminant valuation three. Since the total discriminant valuation is six, the plus part also has valuation three. The respective ${\cal O}$-ranks of $N'_+,N'_-$ are three and one.

By C22 §3, the rational part of $T$ consists exactly of the four characters with nontrivial $s,w$ characters and trivial $u$ character, each of multiplicity two over the splitting field. They come in two pairs according as the $s,w$ characters agree or are inverse. These two rational subspaces are orthogonal by the character pairing and are interchanged by $\iota$. In particular $T_+$ and $T_-$ both have ${\cal O}$-rank two. Applying the projection calculation in C22 §4 separately to the two signs gives
$$
 [\lambda T_\pm^*:T_\pm]=[\lambda (N'_\pm)^*:N'_\pm].
$$
For clarity, projecting $M_\pm^*$ onto either rational summand gives its dual by primitivity, and $M_\pm=\lambda M_\pm^*$. Thus either displayed index equals $[M_\pm:T_\pm+N'_\pm]$. As the determinant valuation of $\lambda$ is the ${\cal O}$-rank, this proves
$$
      v_3(\operatorname{disc}T_+)=2,\qquad T_+=\lambda T_+^*,
      \qquad v_3(\operatorname{disc}T_-)=4 .                     \tag{2}
$$

## 2. A reference lattice for the two rational factors

The first rational summand above identifies with the pullback of the transcendental part of the smooth elliptic surface $Z$ of modular.md after the cubic base change $q=-1/A^3$. The other summand is obtained by $\iota$. Here are the details needed for the reference lattice.

Put $t=-1/A$, so $q=t^3$. The resolved model of (2) in modular.md has two $I_{15}$'s and six $I_1$'s. Its topological Euler characteristic is 36. The three-division polynomial proof in modular.md §4.1 still excludes geometric generic three-torsion after this base change: a root over a cubic extension would either be rational or have minimal degree three, in the latter case leaving a linear factor in the quartic. Hence its $H^1$ vanishes rationally by the Leray sequence over the projective line, and $b_2=34$.

The fibre, section and two sets of fourteen nonidentity polygon components give a rank-thirty divisor lattice of discriminant valuation two: the fibre and section give determinant $-1$, and each $A_{14}$ has determinant 15. There are two independent regular two-forms
$$
       dt\wedge\frac{dX}{2Y+(1-q)X-q},\qquad
       t\,dt\wedge\frac{dX}{2Y+(1-q)X-q}.
$$
Indeed the invariant differential is the relative dualizing generator in a minimal Weierstrass chart. The two-form extends at a semistable node by the local expression $dt\wedge dx/x$ when $xy=t^m$, also regular after the successive point blowups (substituting $x=t x'$ leaves this expression unchanged). In the complementary chart $t=x t'$ the expression becomes $dt'\wedge dx$. At infinity (4) of modular.md changes the fibre differential by the factor $q=t^3$, so both forms extend there as well. Hodge decomposition now bounds the Picard rank by thirty. The displayed divisor lattice has index prime to three in the Picard group modulo torsion: restriction to the generic fibre after subtracting the appropriate multiple of the section sends the quotient by these divisors into the group of generic points of the elliptic curve. A divisor trivial on the generic fibre can be made vertical by subtracting the divisor of the rational function realizing that trivialization. The vertical classes are generated by the fibre and the indicated components. The resulting finite quotient has no three-torsion by the polynomial calculation. Thus the transcendental lattice of $Z$ in the free part of integral cohomology has discriminant valuation two by unimodularity and primitivity of the divisor lattice.

The nontrivial deck characters of $Z$ give exactly that transcendental rational space, as the displayed divisors are fixed by deck action and each parabolic character contributes two dimensions by modular.md §4. A resolution of the graph of the degree-nine map $Y\dashrightarrow Z$ pulls back its transcendental lattice to the first rational summand. The degree and characters are immediate from §1 of modular.md. The map on cohomology is interpreted on the resolution, where exceptional components from the source have zero pairing with every transcendental pullback by the projection formula. Thus it lands in the transcendental part on $Y$, multiplies the form by nine, and is an isomorphism onto this summand rationally by dimension. Let $R$ in this summand be the pulled back lattice divided by three. Its ordinary discriminant valuation remains two.

This lattice $R$ is deck-stable and stable under the semilinear order-four operation (4) of modular.md on the individual modular surface. The latter acts on the integral transcendental part since any birational change of smooth proper surface induces an integral isometry there by resolution of the graph. The character description identifies its rational representation with that of modular.md §4, Tate twisted by one. In this identification the semilinear action is exactly the one obtained by projecting a rational vector to its character component, since the conjugate component is obtained by coefficient conjugation. Thus (7) there implies that $G_K$ acts trivially on $R/3R$. No claim that the order-four operation preserves the integral cohomology of $Y$ is needed.

## 3. Comparing the plus lattice

Project $T_+$ to the first of the two rational summands and denote the image by $L$. On this diagonal subspace the full form is twice the projected form, since $\iota$ is an isometry to the other summand. The factor two is a unit. In particular $L=\lambda L^*$ and its discriminant valuation is two. The Galois action fixes $N$ pointwise. By unimodularity, every vector of $T^*$ is the projection of an integral vector of $H$, so
$$
                         (g-1)T^*\subset T\quad(g\in G_K).
$$
It follows that $(g-1)L\subset\lambda L$.

For geometric Frobenius $F$ at a prime above 7, on either rational summand the ${\cal O}$-linear trace after Tate twist is $5/7$ and the determinant is one by modular.md §4. Let $D=(F-1)/3$ on $R$. It preserves $R$ and
$$
                        \operatorname{tr}D=-3/7,\qquad
                        \det D=1/7.
$$
Its reduction modulo $\lambda$ is therefore irreducible, with characteristic polynomial $X^2+1$ over $\mathbf F_3$. Also $\lambda D L\subset L$ since $\lambda^2$ is a unit times three. Take elementary divisors $r\le s$ of $L$ relative to $R$, allowing negative exponents. Scaling $L$ by $\lambda^{-r}$ gives a lattice generated by $e_1,\lambda^{s-r}e_2$ in a basis of $R$. Irreducibility implies that $D e_1$ has unit $e_2$-coefficient, so stability by $\lambda D$ forces $s-r\le1$. Equality of discriminant valuations gives $r+s=0$. Thus both are zero and $L=R$. We have proved
$$
                          (g-1)T_+\subset 3T_+
                              \quad(g\in G_K).                 \tag{3}
$$
This step uses the integral comparison. Triviality modulo three of an arbitrary rationally equivalent lattice would not suffice by itself.

## 4. Arithmetic classes

For the same $F$, the determinant valuation of $F-1$ on either sign is four over $\mathbf Z_3$: its ${\cal O}$-determinant is $9/7$. Thus
$$
                 (F-1)T_-^*=T_-,\qquad
                 (F-1)T_+^*=3T_+^*.                          \tag{4}
$$
The first assertion follows by comparing the index with (2), and the second follows because the integral automorphism $D$ of $R$ induces one of $T_+$ and of $\lambda^{-1}T_+=T_+^*$.

For a $3^n$-torsion arithmetic Brauer class lift by Kummer to $H^2(Y,\mu_{3^n})$. As in C22 §6, project the restriction to $x\in T^*$. The condition $(F-1)x\in3^nT$ and (4) imply $x_-\in3^n T_-^*,\ x_+\in3^{n-1}T_+$, with the second implication using that $D$ preserves $T_+$. Thus the possible geometric images have order dividing three, within the two-dimensional group $T_+/(3T_+^*)$, which is $T_+/\lambda T_+$ by (2).

Conversely the classes of all $v\in T_+\subset H$ modulo three are invariant in $H^2(Y_{\bar K},\mu_3)$ by (3). They lift to arithmetic cohomology by Hochschild–Serre: the two outgoing targets vanish by $H^1(Y_{\bar K},\mu_3)=0$ from C22 §1 and by $\operatorname{cd}_3 K=2$. Their geometric Brauer images give the whole displayed quotient by the Kummer sequence. Finally the algebraic Brauer group contributes only constants at three as in C22 §6, since the Picard action is split modulo prime-to-three torsion. A rational point on the split curves permits normalization at that point, so the same conclusion holds for the three-primary part of the quotient by constants. This gives (1).

The action of $\iota$ is plus. The $w$-rotation acts trivially on $T_+/\lambda T_+$, and the $u$-rotation acts trivially on the rational transcendental space. The $s$-rotation is conjugated to its inverse by $\iota$, so also acts trivially on the displayed arithmetic quotient. Finally $u$-inversion acts by $[-1]$ on both elliptic quotients, which is minus on the two parabolic summands. This proves the stated symmetry properties.

## 5. The rational sign

Let $Y_{\rm sp}$ be this model over $\mathbf Q$ with $u$ a rational coordinate, and $Y_{\rm sg}$ its twist by $u\mapsto1/u$ for $K/\mathbf Q$. The latter has $u\bar u=1$ on rational points in this chart. Then
$$
 \big(\operatorname{Br}(Y_{\rm sp})/\operatorname{Br}(\mathbf Q)\big)[3^\infty]=0,
 \qquad
 \big(\operatorname{Br}(Y_{\rm sg})/\operatorname{Br}(\mathbf Q)\big)[3^\infty]
                       \simeq\mathbf F_3^2.                   \tag{5}
$$

Indeed let $T_Z$ be the integral transcendental lattice used for $R$ in §2 with Tate twist one. Its divisor orthogonal is generated at three by the section, fibre and the two sets of split polygon components, all defined over $\mathbf Q$. The deck operation fixes those classes. By the same projection argument as in (2), $\lambda T_Z^*\subseteq T_Z$. Both indices in $T_Z^*$ are nine, so $\lambda T_Z^*=T_Z$. Since the ordinary cohomology lattice modulo torsion is unimodular and the divisor lattice is split and primitive, $G_{\mathbf Q}$ acts trivially on $T_Z^*/T_Z$. Explicitly, a lift to full cohomology can only change by an element of $T_Z$ on applying $g-1$. But multiplication by $\lambda$ identifies that quotient with $T_Z/\lambda T_Z$, and complex conjugation takes $\lambda$ to $-d^{-1}\lambda$. Hence conjugation acts by minus one on $T_Z/\lambda T_Z$.

The rational pullback and rescaling by $1/3$ in §2 and the projection in §3 are defined over $\mathbf Q$ for the split model. In particular the projection onto the first rational summand is defined there: the two summands are distinguished by equality or inversion of the $s,w$ characters, a distinction preserved by simultaneous conjugation. We obtain the same minus action on $T_+/\lambda T_+$ for the split model. For the signed model the additional inversion of $u$ found in §4 makes this action plus. Restriction and corestriction for the quadratic extension identify the three-primary arithmetic quotients with the corresponding fixed subgroups, proving (5). Both models have the rational point $u=1,s=0,w=-1$ in a smooth unbranched chart.

## 6. Compact evaluations away from three

Normalize representatives by their value at $P=(1,0,-1)$ in coordinates $u,s,w$. Over $K$ the invariance under the three rotations and $s$-inversion and the minus sign under $u$-inversion then hold as identities in the Brauer group. Indeed $u$-inversion fixes $P$. The constant errors for operations commuting with it are both invariant and anti-invariant, hence zero. For the $u$-rotation the three images of $P$ are on the same rational curve $s=0,\ w=-1$ parametrized by $u$, where every Brauer class is constant.

**Claim.** Every such normalized class evaluates to zero at every signed rational local point away from three.

For odd residue characteristic other than three the construction of C22 §1 has smooth proper reduction: the two cubically indexed grids remain disjoint, the branch lines and blown-up sections have the same intersections, and the resolution of $z^3=xy$ commutes with reduction. Over the sign field the geometric special fibre has $H^1(-,\mathbf F_3)=0$ by proper smooth base change. Thus the vertical residue is constant, by purity and the Hochschild–Serre sequence for the special fibre. Evaluation at $P$ kills this constant. Since the Brauer group of a henselian DVR with finite residue field is zero, all evaluations vanish. One may pass from a completion of $\mathbf Q$ to a completion of $K$, since restriction is injective on three-primary groups in degree at most two. The real case has no three-primary Brauer group.

At two put $K_2=\mathbf Q_2(\zeta)$, unramified quadratic with residue field $\mathbf F_4$. Work on the original open, with $u\bar u=1,\ s,w\in\mathbf Q_2^\times$, and $U=u^3,\ S=s^3$. It suffices to see that a point and its $u$-inverse have equal evaluations over $K_2$, since they are negatives. We will use the following consequence of purity. On a smooth model over the local integers, a class on the smooth generic fibre has a residue in $H^1$ of the smooth special fibre with $\mathbf Z/3$ coefficients. Thus integral points with the same reduction give equal evaluations. The same holds on a component isomorphic to an affine plane over $\mathbf F_4$, even with different reductions, because its $H^1$ comes from the constants by Kummer theory. A generic birational map from a chart to $Y$ suffices here: a proper class pulls back unramified at every codimension-one valuation, and hence extends on the smooth generic chart. These assertions use purity with three invertible as in [Colliot-Thélène–Skorobogatov, §§3.7–3.9](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf). Equivalently the evaluation rule follows by restricting the residue sequence to a section, which has multiplicity one on the special fibre.

A rotation makes $u\equiv1\bmod2$, and inversion lets us assume $s$ integral. If necessary rotate the inverse point by the inverse root of unity. For $s$ even the original equation has unit denominator and unit radicand, so the points already have the same smooth reduction. For $s$ odd let
$$
   h=v_2(U-S)=v_2(US-1),\qquad f=v_2(1+S).
$$
The equality follows by conjugation and $U$ being a unit. Both integers are positive, and $3\mid h-f$ by the equation for $w$.

If $h\le f$, take
$$
         S=-1+2^fY,\qquad U=S+2^hX,\qquad w=2^{2(h-f)/3}W .
$$
The new equation is
$$
             W^3=\frac{X(SX+2^{f-h}Y(S-1))}{UY^2}.
$$
At the given points $X,Y,W,U,S$ are units, and the cube roots $u,s,W$ give an étale chart over $X,Y$ near these reductions. Since $v_2(U+1)\ge h,\ v_2(U-1)\ge1$, the difference $U^{-1}-U$ has valuation at least $h+1$. The two reductions therefore agree.

If $h>f$, use the change from C22/brauer-obstruction.md
$$
 r=\frac{U-S}{(1+S)uw},\quad t=\frac{US-1}{(1+S)uw}.
$$
Both valuations are $(h-f)/3>0$. Write $r=2R,\ t=2T$. The inverse equations are
$$
 u^3=1+8RT(R+T),\qquad
 s^3=\frac{1+8RT^2}{1+8R^2T},\qquad w=4RT/u.
$$
At the integral points these give a smooth chart, étale over the two variables $R,T$ after inverting only the displayed denominator and the two radicands. The special component $u=s=1$ is the **entire** affine plane. Both points lie on it, so their evaluations coincide here too. This proves the claim on the open. The same conclusion on a smooth proper model follows by density and local constancy.

In particular at three any global signed rational point has zero normalized compact evaluations by reciprocity. On the two special local points of C22/brauer-obstruction.md the same vanishing follows independently: they are exchanged by $u$-inversion, and equality of their evaluations there forces each value to be zero. Thus these compact classes do not individually distinguish or exclude either of those two points.

The local argument in [compact-three.md](compact-three.md) proves the stronger conclusion that evaluations vanish on the whole signed local chart at three, without requiring a global point.
