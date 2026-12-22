# The moving ordinary character with linear factors

Use the notation of [C08/result.md](../C08/result.md) §1 and [C07/affine.md](../C07/affine.md). The linear-factor idea is C07's. The local and algebraic checks below concern only this parametrization. They make no assertion of simultaneous prime realization or of scalar-rank control.

## 1. Parameters

Let $K=k(j)$, $j^2=-3$, $\zeta=(-1+j)/2$. Use $\operatorname{Im}(x+yj)=y$. Fix a representative $B$ of the ordinary $w$ of norm one, chosen to be a fourth power of another norm-one element. One may take a quotient by its conjugate with the correct orientation, then the fourth power. For $F\in K^\times$ put
$$
 R=N F,\quad \Phi=FR,\quad f=[\Phi],\quad \gamma=-f.
$$
The class $f$ is anti-invariant since $N\Phi=R^3$. Choose
$$
 A_i=B t_i^3\Phi,\quad A'_j=B s_j^3\Phi^2,\quad
 H_i=\operatorname{Im} A_i,\quad P_j=-\operatorname{Im} A'_j,\quad
 G_{ij}=\operatorname{Im}(A_i\overline{A'_j}).
$$
Their coefficients have the correct classes $w-\gamma,w+\gamma,\gamma$ for $A_i,A'_j,A_i\overline{A'_j}$, respectively. In the open set of nonvanishing factors the C08 formula gives
$$
 h_{ij}=\frac{\overline{A'_j}}{\bar A_i}\frac{H_i}{P_j},\qquad
 1+h_{ij}=\frac{G_{ij}}{\bar A_i P_j},\qquad
 c=[H_i/P_j],\quad M=[G_{ij} H_i P_j].
$$
Direct expansion gives $G_{ij}=A_i P_j+A'_j H_i=\bar A_i P_j+\overline{A'_j} H_i$. In particular $[h_{ij}]=\gamma+c$, $[1+h_{ij}]=w-\gamma+M-c$.

The output forms satisfy
$$
 H_i=R\operatorname{Im}(B t_i^3 F),\quad
 P_j=-R^2\operatorname{Im}(B s_j^3 F^2),\qquad
 G_{ij}=R^4\operatorname{Im}((t_i\bar s_j)^3\bar F).
$$
When $s_j=\kappa_j z_j^2$ with $\kappa_j\in k^\times$, the middle quadratic becomes
$$
 P_j=-2R^2\kappa_j^3
      \Re(B^{1/2} z_j^3 F)\operatorname{Im}(B^{1/2}z_j^3 F).
$$
In particular no square root of three is needed. The projective square condition on $s_j$ is equivalent to $N(s_j)$ square. In fact one may rescale to norm one, and then Hilbert 90 writes the result as $z_j/\bar z_j=z_j^2/Nz_j$.

## 2. Simultaneous old local patches

Fix a place $v$, including a split place, and use the quadratic algebra $K_v/k_v$. Every ordinary local $\gamma$ is possible here. Choose $F$ locally of norm one with $[F]=-\gamma$, so $R=1$. Indeed the anti-invariant class group is the image of $X\mapsto X/\bar X$ on cube classes. For a desired pair of actual ratios choose $h\in K_v^\times$ with $1+h$ invertible and
$$
                 [h]=\gamma+c,\qquad [h(1+h)]=M+w.             \tag{1}
$$
Avoid $h=\bar h$ by arbitrarily small changes, since all specified cube and square classes are open. Equation (1) gives projective representatives
$$
                A_i\sim1+h,\qquad A'_j\sim\overline{h/(1+h)}. \tag{2}
$$
To check, put $h=x+yj$. Then $H_i=y$, $P_j=y/N(1+h)$ with the representatives shown. Substitution gives $h_{ij}=h$. Multiplication of either representative by any nonzero base scalar leaves the ratio unchanged. Their cube-class differences from $B\Phi$ and $B\Phi^2$ are $M-c$ and $-M-c$ respectively, so each can be absorbed by a base scalar. If $N(h/(1+h))$ is a square we may take $s_j$ projectively square. Indeed the representative $A'_j$ can first be rescaled to norm one, and then any invariant part of the cube class is zero. It already has the correct anti-invariant class, so $A'_j/(B\Phi^2)$ is the cube of a norm-one element when $k_v$ has no nontrivial third roots of unity. In the split case adjust either component of a cube root by a cube root of unity to make its norm one. The same applies to $t_i$ when $N(1+h)$ is square. No square restriction on $t_i$ is needed for linearity.

For the old split non-three places assume that in each component the desired top belongs to the span of the elliptic label. This includes the unramified nonzero-label cases, all ramified-label cases, and a zero top with zero label. Write $m$ for the label $M\pm w$ there. One can take the ratio arbitrarily near $0,-1,\infty$ according as the desired top equals $m,0,-m$. For example use $h=\epsilon,-1+\epsilon,\epsilon^{-1}$, respectively. The required cube class of the tiny parameter $\epsilon$ is $m$ in all three cases. It can simultaneously have any prescribed square class by multiplication by cubes. In additive square classes the pairs
$$
              ([1+h]_2,[h/(1+h)]_2)
$$
therefore range respectively over
$$
                   (0,z),\quad (z,z+[-1]_2),\quad (z,0).
$$
Each of the three sets meets each of the others. Thus one can choose a common pair on the two components, giving square norms of both entries of (2). Taking the parameters sufficiently small preserves both square and cube classes also at dyadic places. In a fixed local twist these points approach the respective flexes, so prescribed flex neighborhoods can be retained. This test makes no assertion for a nonzero top at a zero label.

At any nonsplit place with $c=\gamma=0$, including the proposed rational and pure cubic places above three, take $h=-1+\epsilon$ for arbitrarily small $\epsilon$ of cube class $M+w$. Choose $N\epsilon$ square by choosing $\epsilon$ itself square. This meets both square-norm requirements, and gives a point arbitrarily close to the origin with zero three-division class. Indeed the normalization of the flex near $h=-1$ has its third coordinate tending to zero in the fixed twist; multiplication by three has open image on local points. This argument covers the nonsplit non-three places with the same zero tops.

At each old place take the same targets for all $i$ and for all $j$. These give one local $F$ and independent local factors $t_i,s_j$ serving the entire grid. Weak approximation for $F$ and for the auxiliary parameters (using quotient coordinates on the norm-one torus if desired) preserves any finite collection of these open patches. Pairwise distinct projective directions excluding finitely many coincidences may be imposed by avoiding proper closed subsets. Distinct local prescriptions at selected entries of the grid have to respect the shared factors; they are not included in this uniform conclusion.

## 3. A separate combinatorial lemma for the higher-power variant

For arbitrary fixed $m,n$ there are positive integers $a_1,\ldots,a_m$ congruent to one modulo three and $b_1,\ldots,b_n$ congruent to minus one modulo three, all even, with $a_i,b_j,b_j-a_i$ having only prime factors congruent to minus one modulo three. They may have all their nonconstant prime factors mutually distinct.

Indeed put $p_i=6x_i-1$, $q_j=6y_j-1$ and require that these and $2q_j-p_i$ are primes. The forms are pairwise nonparallel, and setting all variables to zero makes their values $-1$ modulo every prime, proving local admissibility. A box $X<x_i,y_j<1.1X$ is positive for all the forms. The affine linear forms theorem gives infinitely many prime tuples, and the coincidences can be discarded by removing finitely many proper hyperplanes, which contribute $O(X^{m+n-1})$ integer tuples. See [Green–Tao, Linear equations in primes](https://arxiv.org/abs/math/0606088) and [Green–Tao–Ziegler, An inverse theorem for the Gowers norm](https://arxiv.org/abs/1009.3998). In fact the incident edges at a vertex versus the remaining forms give complexity at most one, with the two groups for a target edge determined by incidence to its row. Now take $a_i=2p_i$, $b_j=4q_j$, giving $b_j-a_i=2(2q_j-p_i)$.

If repeated differences are desired, replace $p_i,q_j$ by $6x-1+12\ell_i(z)$ and $6y-1+6m_j(z)$ for integral homogeneous linear forms $\ell_i,m_j$ on a fixed tuple $z$. Distinct forms within each family and distinct differences $m_j-\ell_i$ give pairwise nonparallel required forms after duplicates are removed. Use a small fixed box for $z/X$ around zero and the same positive ranges for $x,y$. Local admissibility and the theorem still apply. The output differences now agree exactly at the prescribed equalities of the linear forms. This proves the finite exponent assertion without any bound on the extension degree required to split all the resulting forms.

## 4. The exceptional norm prime

At a good prime $q$ of $k$ split in $K$ write $F=(F_1,F_2)$ with $v(F_1)=m>0$, $v(F_2)=0$. Assume the constants and direction coordinates are units. In the first component
$$
     \gamma=[F_1/F_2],\qquad w=[B_1]=-[B_2].
$$
All of $H/R,P/R^2,G/R^4$ are units. Their reductions are respectively
$$
 \frac{-B_2 t_{i,2}^3 F_2}{2j},\qquad
 \frac{ B_2 s_{j,2}^3 F_2^2}{2j},\qquad
 \frac{(t_{i,1}s_{j,2})^3 F_2}{2j}.
$$
The index $j$ in $s_{j,2}$ is unrelated to the square root in $2j$. Since the factors lost on reduction are cubes, it follows that
$$
                 c=-\gamma,\qquad M=\gamma+w.                \tag{3}
$$
In particular these classes are common to the entire grid. Taking $u=w=-U$ gives $T=M_0=\gamma$ and the required tops on both scalar lines. The paired ratios $h_1,h_2$ are near $-1,0$ respectively, with $v(1+h_1)=v(h_2)=m$ by the displayed formulas of §1. For $w=u=U=0$ the omitted and negative second paired representatives are opposite flexes on the same local label. Their three-division entries cancel under compatible root choices, and the branch's second torsion column gives $p=0$ in the convention of [C07/result.md](../C07/result.md) §4.3. At a common exceptional prime selected by reverseprimes:main, the input multiplier replaces $F$ by $\beta^3F$ with $\beta$ coprime to the prime for height reasons. Equations (3) remain literally the same in cube classes.

At a fresh good zero only of $H$ one has $w=\gamma$ from the zero of $\operatorname{Im} A_i$, and a scalar unit $A_i$ modulo the prime. At a zero only of $P$ the corresponding relation is $w=-\gamma$. Imposing $w=0$ at these primes makes $\gamma=0$. Then $G\equiv A_i P$ in the first case and $G\equiv A'_j H$ in the second; the reducing scalar is a cube since the whole coefficient is a cube and base classes inject under the quadratic extension. Thus $M=c$ at the first kind and $M=-c$ at the second, so impose $u=0$ there. At a fresh good zero only of $G$, the two input directions agree projectively. Their quotient is a scalar modulo the prime of anti-invariant class $\gamma$, so $\gamma=0$ and $c=0$ there. All these assertions use unit input norm and unit, invertible constants away from the exceptional place, and at nonsplit primes use reduction in the unramified quadratic algebra.

## 5. Ordinary rays at the old patches

For $h=x+yj$ in §2 the scalars in (2) have classes $c-M,c+M$, respectively. With norm-one $F$ at the old places this gives
$$
         [H]=c-M+[y],\qquad [P]=-M+[y],\qquad [G]=-c+[y].     \tag{4}
$$
Take $s_j=z_j^2$ by absorbing an allowed projective scalar. Put $Z=B^{1/2}z_j^3\Phi$, so $A'_j=Z^2$. On $K_v$ one has
$$
 (w-\gamma)\cup[2jH]=0,\qquad
 (w+\gamma)\cup[2j\operatorname{Im}Z]=
 (w+\gamma)\cup[2\Re Z]=0.                                   \tag{5}
$$
Indeed for any coefficient $A$ of anti-invariant class the class of $A/\bar A$ is twice that of $A$. Apply Steinberg to $A/\bar A$ and to $-A/\bar A$, then use alternation. This proves (5) with $A=A_i,Z$. In interpreting these equations over the base use the class of $j$ descending from $k_v$, since $2[j]=[-3]$. In particular the three normalized linear outputs have zero local $w$-symbol wherever $\gamma=0$, including the three-adic choices. Dividing by the displayed fixed constants globally costs zero by reciprocity.

For the remaining old split choices of C07 §4.3 use the two copies with matching local identifications. In a component where $u=-U$ and $U\ne0$, let $T=w-U$, $M=w+U$. For $c=\gamma=T$ take $h_1$ near zero and $h_2$ near $-1$, giving $[2jy]=0$. For $c=\gamma=-T$ take $h_1$ near infinity and $h_2$ near $-1$, giving $[2jy]=T$. Thus $[2jH]$ in the two copies is $U,-w-U$ respectively, and $[2jP]$ is $-w-U,U$. Both sums of $w$-symbols vanish. One component of $Z$ dominates the other in both cases, so $[2\Re Z]=[2j\operatorname{Im}Z]$ and the two separate sums for $P$ vanish by
$$
          [2\Re Z]+[2j\operatorname{Im}Z]=[2jP].
$$
For $u=U=0$ and ramified $w$, take $M=w,c=\gamma=-w$ in both copies and $h_1,h_2$ near infinity with unequal valuations. Then $[2jy]$ is a multiple of $w$, so both total symbols vanish even in each copy. Here $Z$ is near a scalar in one copy and near an anti-scalar in the other, after scaling. Indeed $[c+M]=0$ and both components of $h/(1+h)$ are close to one. One may fix the same $h$ in both copies and reverse the sign of one component of $Z$ in the second copy. This is accomplished by reversing the sign of the corresponding component of $z_j$, leaving $s_j$ unchanged. This operation exchanges the two classes $[2\Re Z]$ and $[2j\operatorname{Im}Z]$ up to signs of representatives, which are cubes. Their separate sums consequently vanish. At $u=\pm w$ use $\gamma=0$, already covered by (5).

At an additional good split site let $\gamma$ be ramified, $w$ unramified, $s,t\in\{1,-1\}$, and impose $c=s\gamma$, $M=t\gamma-s w$, $u=-U=-s w$. The active ratio (first for $s=1$, second for $s=-1$) is near zero if $t=-s$ and near infinity otherwise. The other ratio is near $-1$. Hence $[2jy]=0$ or $-s\gamma$ respectively. In either case
$$
              [2jH]=-s\gamma+s w,\qquad [2jP]=s\gamma+s w .
$$
Again one component dominates in $Z$, so opposite $\gamma$ assignments on matching copies cancel separately for the three linear outputs. This calculation concerns the ordinary character $w$. Other required ordinary rays need their own reciprocity check.

For the exceptional input prime use the local choices $N F=1$ at the old places. In the quadratic field, pairing $[F]$ with $w$ sums to zero over each base place by the anti-invariance of both classes, with conjugation reversing the local scalar identification. Pairing it with either of $u,U$ amounts to pairing $-\gamma$ with that sign class and multiplying by two. The opposite assignments just described cancel both sums, and at the equal assignments $u=U=0$ both vanish. If no additional support contributes to these sums, global reciprocity therefore gives $w=u=U=0$ at the oriented exceptional prime. This is the zero option in (3).

## 6. Private linear roots

At a sufficiently large good place take $F=1$. For a prescribed single $G$ collision, use $D=B$ times a sixth power with both components, its imaginary part, and the real and imaginary parts of its square root units. These avoid a fixed finite number of proper residue conditions. Take $A_i=D(1+j x_i)$ and $A'_j=D(1+j y_j)$ with $x_i,y_j$ in the maximal ideal. Cube and sixth roots of the correction factors exist by Hensel when the residue characteristic exceeds three. Then
$$
                 G_{ij}=N(D)(x_i-y_j).
$$
For an isolated collision only the designated row and column need these near-one choices. Choose all other directions with pairwise distinct reductions avoiding the two selected directions and their excluded axes. There are sufficiently many such values because the sixth-power map on the residue torus has fibers of size at most six. This realizes arbitrary positive valuation and leading unit at that single collision. It also treats a rectangular set of collisions with the stated difference constraint.

For a single $H$ or $P$ root take $w=0$ as well. The coefficient $B$ then has a local cube representative, as does its square root. Choose $A_i$ near a scalar for $H$. For $P$ take $Z$ near a scalar or a pure imaginary element, according to which linear factor is to vanish. In the split algebra one may use $(1,-1)$ for the latter since both entries are cubes. In the inert algebra $j$ is a cube because $j^2=-3$ is a base unit and all base units are cubes. Near those values the selected factor has arbitrary leading unit and positive order by openness of the cube map away from three. Avoid every other zero as above. The finitely many places where fixed multipliers are not units need separate prescribed integral models as in reverseprimes:main.
