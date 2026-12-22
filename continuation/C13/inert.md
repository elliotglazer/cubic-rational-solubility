# An unramified nonsplit ν at three and an anisotropic plane

Keep the standing hypotheses on the extra sign ν of direct.md, except that ν at three is now **unramified nonsplit**. Keep lengths (2,2) and assume the definite determinant is 1 modulo 3. Thus the residual plane is anisotropic. Here is a candidate extension of the same conditional comparison to this case, subject as before to the arithmetic supplement C23/nu.md, the other manuscript inputs and the stated finiteness assumptions. Neither an everywhere principal mixed realization nor a tame movement hypothesis is imposed. The calculation at three is new even when a Picard model is available immediately.

## 1. Local characters and ordering

Write $K=\mathbf Q_3(\lambda)$, $H=K(i)$, $i^2=-1$, $v(\lambda)=1$. Write s for the sign negating λ and fixing i, and t for the one fixing λ and negating i. Thus t is the positive lift acting by ν on the plane and by 1 on the middle. Under both s and t the plane is negated relative to the middle in the signed first coordinates. The two simultaneous signs on the Hom and graph lattices are those of result.md §6 and direct.md §1. The first movement over H has entries anti-invariant under **both** s and t in cube classes. They have dimension at most one, the line
$$
    P=\left\langle[(1+i\lambda)/(1-i\lambda)]\right\rangle.
$$
Indeed the class space of H has the valuation, two residue dimensions on each of grades one and two, and the unramified line on grade three. On each noncritical grade s has sign the parity of the grade, and t acts by residue Frobenius. On the top grade t acts trivially by trace. This also shows that a cube in H has unit part, after a corresponding uniformizer power, equal to a Teichmüller unit modulo $\lambda^3$. Its possible additional coefficient on grade three is imaginary. A unit with leading term one at depth three is a cube exactly when this coefficient has trace zero.

When the Picard realization over the positive field is directly available, work on H with labels $x,y,0,1$. They satisfy
$$
      t(x)=1-y,\quad t(y)=1-x,\quad x-y\text{ a cube},\qquad
      A=[x]+[y-1]=[x-1]+[y].
$$
The first two equalities use the actual **positive** sign on ordered labels. As in result.md §3 the class A is invariant under both signs, and
$p=[x/y],q=[x/(x-1)]$ are in P, with movement $r=(-p,q)^t$ up to the indicated coordinates. The scalar coefficient is $C=[c]+A$. Opposition is globally nonzero by result.md §6 or sextic.md §8, which only use the global ordering over the positive field.

When the six-label auxiliary is necessary, the normalization and the all-cube assertion of sextic.md §§1–2 still apply over H. The positive involution gives
$$
    (t(t_1),t(t_2),t(t_3),t(t_4))
          =(t_4/t_2,t_4/t_1,1,t_4).
$$
Consequently $t_4$ and $t_1/t_2$ are cubes over K. We treat the outer configurations next.

## 2. The outer configurations of the six-label model

The four valuations agree. In fact order them $a_1\le a_2\le a_3\le a_4$, temporarily forgetting label names. Then $a_2=a_3=a$ as in sextic.md §3 by the extra E projection. Inversion and t imply the lower and upper singletons, if either is present, occur together and form one pair. At depth $a-1$ the same scalar grade-one exclusion as there forces the two middle residues to be opposite. Their difference has class $[2]$ modulo unramified classes, whereas the singleton difference is a cube by gap at least six. This violates the pairing equality of sextic.md §2.

Hence all are units. The residue partition is stable under a permutation induced by t and inversion. A class of size three would have to be stable under (12)(34), impossible. A class of size exactly two is excluded by taking $T=t_j(1+\lambda)$ at either of its labels. The coefficient imposed by the point has valuation 1 modulo three while $[T]$ is of grade one, contrary to scalarcluster:main.

### 2.1. Four distinct residues

The finite check localnu.py, function residue_checks, gives up to ordering
$$
                (t_1,t_2,t_3,t_4)\equiv(i,-i,1,-1)\pmod{\lambda^3}.
$$
It runs through the ordered distinct Teichmüller residues with third entry one, keeping the displayed t relation and the four-label digit equalities modulo the top grade. There are two surviving ordered tuples, interchanged by swapping the first pair. Now $t_4\equiv-1\bmod\lambda^4$ and $t_1/t_2\equiv-1\bmod\lambda^4$ by the cube condition over K. The possible common grade-three variation of $t_1,t_2$ thus takes the form $t_1=i+3j\lambda,t_2=-t_1$ modulo nine. For $j=1,2$ the character $p=[(t_1-1)/(t_2-1)]$ is nonzero unramified, impossible. For $j=0$ both p and q vanish. These checks use outer_checks in the same script.

At the scalar coefficient $C=[2]$ over $\mathbf Q_3$, one has
$$
                        D_v=P,\qquad L_B=F P
$$
with zero middle. Here and below $D_v$ denotes the scalar ν Kummer, and P as a subspace denotes the displayed one-dimensional line of characters. For this assertion over H use the exact calculation six_residue_model. Put $a=(i,-i,1,-1,0)$. For T in each of the following lists take the five characters $h_j=[T-a_j]$, keeping the row when $\sum h_j=-C$:
* units with reductions disjoint from all five labels,
* $a_j+\lambda^n u$ for $1\le n\le3$,
* $1/(\lambda^n u)$ for the same n.

In each list run through the units u modulo nine. In the second list use the **actual** center $a_j$ before rounding, so the small factor is exactly $\lambda^n u$. All other classes only use the indicated reductions modulo nine. The three projected coordinates are
$$
    h_1+h_2-h_3-h_4,\qquad h_1-h_2,\qquad h_3-h_4.
$$
A point sufficiently close to the fifth root provides a zero reference. These rows have rank nine, exhausting the P-factor first space by dimension. Projecting the middle to the invariant part for s and t, and the planes to the negative part for both, gives the two indicated pure plane rows. The scalar calculation of checks/scalar-plane.py gives $P\subset\mathscr D(C)$. This proves the assertion.

This scalar over $\mathbf Q_3$ gives the actual comparison. Here r is zero, so the mark has only a middle character δ up to a coboundary, as in split.md §5.3. If the lines split use zero. Every additive middle is available on the opposite threefold first space by duality, and every ν bottom on the graph is available from the scalar copies. The graph-map calculation of split.md §5.3, with the indicated signed summands, therefore gives the mark as an actual Kummer. Moreover the old Brauer invariant is preserved upon replacing the tangent copies by copies of this comparison of the same total degree modulo three. Indeed at every old choice restriction to the signs gives the pure middle first Kummer δ on the opposite threefold grade by dividing the projected marked lift by λ. Its pairing against middle torsion shows $(\tau+\rho)\cup\delta=0$ in local cohomology. Thus each initial invariant $-\tau\cup z_{ab}$ equals $\rho\cup z_{ab}$, a fixed class over $\mathbf Q_3$ since the center primitives are multiples of δ. This applies to the new comparison too. In particular one can take N copies of $\mathbf Q_3$ with no other three-adic sites. Here $d_v(E)=1,d_v(P)=2$, and $d_v(P)-d_v(E)-1=0$.

### 2.2. One residue

All four labels equal one modulo $\lambda^3$. If their differences have minimum valuation at least four use sextic.md §§4–5. All the estimates there work over H. The four normalized labels are
$$
   x=(t_1-1)/(t_4-1),\qquad y=(t_2-1)/(t_4-1),\qquad 0,1 .
$$
The first identities of §1 now hold up to factors one modulo $\lambda^4$, since
$t(x)=(1-y)/t_2$ and $t(y)=(1-x)/t_1$. The same holds for $t(x-1)=-yt_4/t_2$ and its partner. Thus the correspondence of classes and relative depths is exact. The first digits agree by sextic.md §2.

If the minimum is three, the within-pair differences have depth at least four by the two K cube conditions, and the cross differences have depth exactly three with imaginary leading term. The four digit equalities force both internal depths divisible by three, hence at least six. Now p and q vanish, since the ratios defining them differ from one to depth at least three and are anti-invariant for t. The four labels after normalization have the distant pair pattern of §3.2 below. In this case retain the six labels. The tree consists of the three pairs $12,34,0\infty$ with all gaps at least three. At the original H sites each of 12 and 34 gives the full scalar Kummer space on its own axis by the pair calculation of §3.2. Indeed the coefficient for each pair has class C by the diagonal compression, the changes from the two cross factors have depth at least three with trace-zero leading coefficient at residues in $\mathbf F_3$, and the remaining finite factor varies to depth at least six. For unit C all entries are units: at smaller distances all valuations are multiples of three, while a maximal disk of size four, two or one has size prime to three. This works over all finite extensions. Thus the unramified line occurs freely on all axes. These are exactly the facts used in §3.2. At the auxiliary places with constants killed and C zero, use the three-pair proof of nu.md §2.3 to obtain the scalar first space on every axis, whose projection to the first threefold is unchanged. These statements concern the true six-label equation and require no transfer to a four-label model at distance three.

## 3. The four-label configurations

The following arguments apply to the direct Picard model and to §2.2 with outer depth at least four. Interchange the two pairs first if necessary to put $n=v(x-y)\ge0$. This normalization retains the exact positive-sign formulas or their relative precision through depth four in §2.2. In the latter case this is just another ordering of the two pairs before normalization. If n is zero choose the order so $x-y=1+O(\lambda^4)$. The cube $x-y$ has t-invariant reduction in the direct case. In the auxiliary case use the ratio of the two within-pair differences, each being a K quantity up to the indicated precision. Their ratio after removing powers of λ is therefore a signed unit modulo $\lambda^4$.

### 3.1. An isolated pair

If n is positive, x and y have the same residue if integral. Neither can be near 0 or 1 by the t formulas. For unit y, $n=3$ would make the unramified term of $p=[1+(x-y)/y]$ nonzero, since the residue of $1/y$ has nonzero trace by $y+t(y)=1$ on residues. Thus $n\ge6$. In all cases p is zero and movement is only on the second axis. Write $a=(x+y)/2$.

For unit a the residue is actually $-1$. To prove this, use a sign-stable extension with all the constants cubes and $e=v_{\rm ext}(\lambda)$ divisible by three. It may have any further large three-power ramification degree. Use a test coefficient of valuation 2 modulo three chosen over the fixed field of the two signs. Suppose the residue of $a+1$ is nonzero. Put $k=a+1$ on residues, so $k$ is imaginary. The pole and zero samples in scalardonors:main are valid as point rows without assuming k zero. The isolated pair gives a pure first scalar axis. In the other two coordinates the grade-one sample near zero has leading vector $(1,k)$: after removing coefficient torsion the entries are $[1-T/a]$ and $[1-T]+[1-T/a]$. At complementary depth $3e-1$ the infinity sample $T=a+1/u$ has leading vector $(-(2a-1),1)=(k,1)$ by the same pole functions. Arbitrary leading coefficients are available. The two coordinates have opposite norms. Applying s to the second row changes the relative sign, while fixing k in the residue field. The resulting inner product is nonzero, contradicting the perfect complementary-grade pairing of result.md §2. This uses s on the original signed threefold, without a curve involution assumption.

For unit a the depth of $2a-1$ is consequently positive, and then either one or at least three since q cannot first occur at grade two. If a has negative depth $-h$, h is likewise one or at least three by q. The sole possible gap below six is $n=3,h=1$. This is excluded by result.md §4. Here the two endpoint ratios are cubes, the first g letter on f vanishes and the second g character must be negative for s. In that calculation $(R_3/R_4)^3-1$ has leading grade five with real coefficient, since the numerator difference has real leading coefficient and the leading coefficient of $y^2$ is real even when y has imaginary leading coefficient. Hence the V quotient gives nonzero **real** grade two, again impossible. The endpoint cochain estimates and the ambiguity by q are unchanged over H.

Thus the full isolated-pair first and second arguments of scalarplane:one and scalarkummer:isolated apply with f the first axis. In the large-center case the required gap is $n+h$. In particular the first f rows are pure and $FR\subset\Pi$ by torsion and the mark. One can keep the original packages over H in this case.

### 3.2. Two pairs

For n zero and y integral the only possibilities are the opposite close pairs $y,0$ and $x,1$. Indeed otherwise $y\equiv i$ or $-i$ by $t(y)\equiv-y$ on residues. Write $y=i u+O(\lambda^4)$ with $u\in K$ a unit, using the t formulas. The identity $[x(y-1)/(y(x-1))]=0$ forces $1+u^{-2}$ to be a cube over K. This gives $u\equiv\pm2\bmod\lambda^4$ by the unit cube test and simple roots modulo λ. But then p has nonzero imaginary second grade, as one sees by substituting $y=2i$ or its negative modulo nine. This excludes the extra residues for the four-label model.

In the close pair case $v(y)=v(x-1)=m$ is positive and divisible by three by the valuation of p. If $m=3$, y has imaginary leading term by $t(y)\equiv-y\bmod\lambda^4$. Thus $[x]=[y-1]=0$ in every case, and $[y]=-[x-1]$ lies on P. One has $r=([y],[y])$. For n zero and y of negative depth $-h$, $h=1$ is excluded by the cross ratio of depth two relative to one. The case $h=2$ is excluded by q. Thus $h\ge3$ and p and q vanish. In this distant case one may rescale the two pairs to 0 and 1 with both gaps h, the original pairs now being $x,y$ and $0,1$. If $h=3$ both relative distances have imaginary leading term by the t relation.

Here is the first-space argument at r zero in both configurations. Work over H on the original tangent comparisons. On either pair the normalized point equation is
$$
              c' u(u-1)\prod(1+a_j u)\text{ a cube}
$$
with $[c']=C$ by the diagonal compression. Every $v(a_j)\ge3$ and at exact depth three the leading coefficient is imaginary. For C of nonzero valuation the positive-depth samples and kernel points generate the full scalar condition as in scalarcluster:main. At unit C and gap exactly three, all evaluations are units. Indeed all label distances in the normalized model are multiples of three, the coefficient is a unit modulo cubes and the disk sizes are four, two and one. The valuation sum in the equation, also over finite extensions, gives the assertion. Thus all unramified lines occur by duality. On an integral scalar sample the correction factors are cubes for residues in $\mathbf F_3$. At other residues the unit derivative of $u(u-1)$ allows one to correct u to depth three, preserving both scalar classes modulo the available unramified line. Inversion supplies the pole samples. At gaps greater than three the correction factors are cubes directly. This supplies both original plane axes in the distant case. In the close case the two pair axes span the middle and the plane direction $(1,1)$, so the latter is available purely. These arguments give a common nonisotropic ordered axis and the graph inequalities at the split H sites when r vanishes.


## 4. Active opposite pairs and retaining small tangent fields

Assume that §3.2 has $r=(d,d)$ with d a nonzero member of P. Here use the ordered axis $f=(1,-1)$, proportional to the local marked direction. This differs from the axis used for r zero. The original direction algebra gives actual comparisons over each field factor T, with one scalar C. Retain T itself or descend further as specified below. Use multiplicity $4M$ over each factor of the tangent algebra (or multiply by the degree in case of further descent) instead of retaining the tensor product with both signs in multiplicity M. The total degree and each initial invariant are the same. Indeed these are restrictions of compatible Kummers. After descent the scalar class is the same on extension, and changing the local scalar second letter over fixed r by a dual Kummer gives zero cup by local duality.

For all the choices in this section
$$
                 D_v=R_v=\langle d\rangle,\qquad
                 FD_v\subset\Pi_v,\qquad h_v=z_{0,v}=0 .
$$
The second assertion follows from the pure mark and the middle torsion plane, since the metric is anisotropic.

1. For $T=\mathbf Q_3$ the entire ν space has dimension one. For $T=K$ it has dimension two with χ trivial and ν nontrivial. Thus scalar duality or the local index gives dimension one for the scalar space. At both fields d is nonzero on restriction. In the first case there is no projected defect in either direction, and in the second this follows from split χ duality, also valid with ν coefficients.
2. For T the unramified quadratic the scalar descends to $\mathbf Q_3$. In fact the part of C negative for t belongs to the one-dimensional $\chi\nu$ space on the base. Its perfect dual is the one-dimensional ν space. Over T the scalar torsion pairs to zero with d, so this negative part vanishes. Here the C coordinate is a fixed unit multiple of the scalar digit, and the pairing after restriction to T multiplies the invariant by two. The comparison for the descended coefficient follows by restriction and corestriction, since the cohomological mark and the common twist are defined on the base. Thus this reduces to the first case.
3. For the third quadratic $T=H^{st}$, if C descends use the same restriction argument. Otherwise the only possibilities are the two generators of P. Indeed $st(C)=C$, $t(C)\ne C$, and $P\subset\mathscr D(C)$ over H. This leaves just two classes by the scalar list in localnu.py, function outer_checks. The invariant subspace of $\mathscr D(C)$ under st has dimension one. On the B side all three Kummer coordinates are invariant cube classes under st since χ and ν coincide on T.

Here are details of the first-image check for the third quadratic. For $m=3,6$ use representatives
$$
       y=4i(1+i\lambda)^2\lambda^m,\qquad x=1-t(y).
$$
They give the same nonzero d for either m. At depth three replace y by $-y$ as well, keeping d and negating its leading term. These two computations suffice since applying t negates d and interchanges the two coefficient classes. The third-grade leading residue and d fix $y/\lambda^3$ modulo $\lambda^3$ since unit cubes of residue one have depth at least three. The same is true of $(x-1)/\lambda^3$ by the t relation. At depths at least six no leading residue is needed.

Use $c$ of class C, since A vanishes. With $a=(x,y,0,1)$ evaluate the four characters $h_j=[T-a_j]$ on the following samples and keep the rows of sum $-C$:
* units outside the two pair disks, and $T=1/(\lambda^j u)$ for $j=1,2,3$,
* $T=\lambda^j u,1+\lambda^j u$ for $j=1,2$,
* $T=y v,1+(x-1)v$ for $v=\lambda^j u$ with $j=0,1,2,3$ and $v-1$ a unit, and $v=1-\lambda^j u$ for $j=1,2,3$.

Here u ranges over the full unit list modulo nine. In the last samples the internal evaluations use the exact scale class and the two classes of v and $v-1$. The other factors need only the scale modulo nine. At depths one and two outside the two pairs, scale precision through depth five when $m=3$ suffices since division loses at most two. All scales of depth at least six disappear from these external calculations, justifying the representative $m=6$. These are the tests in close_samples and active_close of localnu.py. The three coordinates of §2.1 have rank nine over H, proving exhaustion. Taking the st-invariant part gives rank two with plane projection of rank two. Thus $\Pi_v=FD_v$ and $h_v=z_{0,v}=0$. This also shows that the pure marked plane is the only pure direction at these nonsplit sites.

### 4.1. The discrepancy check without averaging over different tangent scalars

For a symmetric trial S in the primary radical include all extra first middle tests as in direct.md §6.2. Hence the discrepancy vanishes on $E_{0,v}$ individually. For the ordered fourth comparison it is enough to show it vanishes against the pure marked row, since its plane spans $fD_v$. This follows from the two-letter pairing itself. Pair the trial $(\lambda\delta_S,Sr+\lambda SY)$ with the actual local marked lift $(\lambda\delta_J,Jr+\lambda JY)$ at the corresponding precision, over the splitting field of the signs. At the relevant coefficient the middles give no term, since both first middles are zero. The off-diagonal first digit maps one of the first planes into the middle and also contributes zero. The remaining pairing is the plane scalar pairing of the corresponding two actual elliptic Kummers, hence has zero invariant. For the metric use the signed basis in result.md §6, in which the plane entries are fixed by conjugation and therefore have no first-order term. The same conclusion follows from the first-plane pairing being a scalar combination of the actual elliptic isotropy identities. Subtracting a genuine Kummer continuation of the trial top gives the desired vanishing of the discrepancy. Thus no equality of separate tangent scalars is needed here.

The first equation for $d_S$ in C23/nu.md (10) with $\Delta_S=\delta_S$ is locally soluble. Its obstruction is the restriction of a class over $\mathbf Q_3$ with coefficient ν, since only the fixed line action and r enter it. This group of degree two is zero by local duality because $\chi\nu$ is nontrivial at three. At r zero use the full $V_v$ argument as usual. These are exactly the additional requirements of middlemore:ordered. For the isolated case of §3.1 use instead the lifted pure pair rows there. The same zero-obstruction argument applies to its ordered test.

## 5. Auxiliary odd-degree completions

This section is needed except in §2.1. Take $D_0/\mathbf Q_3$ of odd degree $n=e l$, with ramification index $e=2b+1$ divisible by three and residue degree l odd. Its compositum $H_0=D_0 H$ has signs s,t as above. Arrange the line action over $D_0$ to consist only of signs and require all the fixed constants used in the calculation to be cubes over $H_0$. Use a Sylow two-subgroup after including the cube roots, their conjugates and the line data. Its projection onto the two signs is an isomorphism and the fixed field has three-power degree. Enlarge further by odd ramified and unramified extensions as needed. Both signs remain independent. At such a place the fixed comparison is available since the order-two sign on lines fixes a line, and one may equivalently average the mark through the kernel splitting the lines. In particular the recorded comparison can be taken zero after sign restriction.

### 5.1. An isolated pair

Here take the nonzero valuation coefficient of scalardonors:main, using the integral-center or the large-center row respectively. The leading-coordinate and exhaustion calculations over the common splitting field work exactly as in that proof, using the gap from §3.1, and with residue dimension $2l$ in place of l. To descend to $D_0$ use a uniformizer for $D_0(\lambda)$ negated by s and fixed by t. The middle B grades are the even ones with t-fixed leading residue. The plane B and scalar ν grades are the odd ones with t-negative residue. Each surviving grade has dimension l. The valuation line occurs only on the middle. These counts use exactness of the two sign projections on the filtration. On a pure transverse plane grade a choice with leading coefficient of the indicated residue type is obtained simply by averaging. Thus in the notation of that lemma the B dimension is $1+2bl+\dim D_v$, and the scalar first dimension is $(b+1)l$ or $bl$ respectively. Neither first space has a local kernel dimension to subtract, since B has signs $\chi,\nu,\nu$ and the scalar has ν. Hence
$$
         d_v(P)-d_v(E)-n=1-l,\qquad h_v-z_{0,v}\le0 .
$$
For the second assertion the dual of the retained pure plane grades has *even* parity with t-negative residues, by the Hilbert pairing with cyclotomic sign. Thus the same odd-minus-even count as in scalardonors:main gives $-l$ for the integral center and zero for the large center. In particular all defects are confined to the transverse axis. The original active ordered axis remains available.

### 5.2. Two pairs or three pairs in the exterior model

Use C zero and $e\equiv3\bmod4$, requiring an unramified multiple of three when needed for the fixed critical constants. With all constant classes killed the splitting-field image is the scalar first space on every axis. For a gap exactly three the argument of result.md §8 applies to the two pairs and the disk at infinity, including the extra unramified line at every axis. In that proof the correction factors of depth three at the finitely many critical residues can be killed here because the residue degree over H is divisible by three. The six-label version of §2.2 is the three-pair argument of nu.md §2.3. All positions of the ordered plane axis now work at the auxiliary place.

For clarity, put $S=\mathscr D(0)$ over $H_0$. The ordinary scalar index over $D_0$ is $d=(e+1)l/2$ by tamebalance:two, after the indicated tame reduction and cube conditions there. The same formula over its unramified quadratic extension gives $2d$. Taking t-fixed and t-negative parts shows that the ν first space here has dimension $2d+1-(d+1)=d$. The middle B space has dimension $n+1-(d+1)=n-d$ by scalar duality over $D_0$. Thus $d_v(P)-d_v(E)-n=0$ and both defects vanish. This exact zero is useful in the active close case, since its ordered axis need not agree with the one in the nonzero-valuation donor calculation.

## 6. Index and arithmetic assembly

Use the odd degree schedule of direct.md §6.1 with one real embedding. Retain the same original total degrees, corestriction multiplicities and initial Brauer sum at three using the choices above. Each original local contribution to the excess has even multiplicity. At the exceptional place of §2.1 the excess is zero instead. In all other cases use one odd completion from §5, with the remaining degree over three filled by split copies of the same type. Their excess is zero, and they preserve the ordered-axis conditions. As in direct.md the remaining degree can be made divisible by the prescribed powers of three. Over the two signs at three a split filler may cost a multiple of four rather than two. Choose N in the corresponding odd residue class modulo four together with the prescribed congruence modulo a power of three. This works since the odd local choices are fixed before enlarging N.

The infinity and global contributions together, after adding the three-adic degrees, are $-1$ for a real ν field and 0 for an imaginary one. All the three-adic excesses sum to an even number by §5. In the real case the positive fundamental discriminant is $-1$ modulo three, so a prime congruent to $-1$ modulo three ramifies in ν. Use exactly one toggle of direct.md §3.1 there. In the imaginary case no toggle is required. The remaining tame choices are the same as in direct.md §5.1. When a local sign extension has degree four its use in an original package is already accounted for by the total degree eight. Odd Sylow fillers at other places may be taken with arbitrarily large odd unramified multiplicity. The resulting difference $d_P-d_E$ is even.

In fact it suffices that the final $d_P$ be even. Take sufficiently many good increments of $(1,3)$ to give elliptic index at least two, and good equal decrements to reach $d_E=2$. The even integer $d_P$ may differ from four. Use direct.md §6 with
$$
    \dim H_1=e_0+p-z_0+4-d_P,\qquad
      m=b+h-z_0+4-d_P,\qquad \dim A_P=4+b-d_P .
$$
These follow from the identical index and graph calculation. The number b is arbitrarily large with its stated parity, so all spare and private rows exist and the primary parity is unchanged. All matrix planes occur. The local inclusions above and the supplementary places give $fD\subset\Pi$ with the same nonisotropic f at every site, and the axis inequalities as before. For each pure symmetric row in the primary radical use the local tests of §4.1 or the full zero-movement tests. At every such site the first equation for $d_S$ was checked or is trivial. In the r-zero case the second middle primitive $\delta_S$ vanishes identically. The ordered test and terminal operation are therefore the same as direct.md §6, including its private transfers when no noncentral tame direction occurs. This supplies a candidate conditional comparison for this ν at three and determinant residue.

The finite calculations cited above are in [localnu.py](localnu.py), with [log](localnu.txt). They use the exact field-arithmetic routines in checks/scalar-plane.py. These tests concern only the local finite comparisons. They do not check the signed higher lifting arithmetic or the remaining ν types at three.
