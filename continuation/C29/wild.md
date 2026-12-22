# C29. The untwisted coefficient is impossible for a nonzero deep first direction

This concerns the ordered diagonal case of §103. Assume the explicit graph identification, signed principal Picard model, and the cochain conventions of scalarkummer:cochains, scalarplane:one and middletwins:ramified. Write $K=\mathbf Q_3(\zeta)$, $\lambda^2=-3$ and $U$ for the unramified line in its cube classes. Assume the two close pairs have $y,x-1$ of depth at least six, $x,\ y-1$ cubes, and $[y]=-[x-1]=h\ne0$ anti-invariant, so $\alpha$ is a nonzero multiple of $h$ and the first projection of the mark is along $g$. As before $C=[c]+[x\bar x]=[c]$ denotes the scalar coefficient. Then an actual local marked comparison as in aone:compare cannot have $C=0$ over $K$ or $K(i)$. In particular the $C=0$ possibility still present in the finite enumeration in alocal:deepfull is excluded by the use of the second letter.

## 1. A nonzero alternating form on the two-dimensional first space

The reference curve for $C=0$ is $E_0:Y^2+Y=X^3$, equivalently $X^3=Y(Y+1)$. Its full three-torsion is rational over $\mathbf Q(\zeta)$: the three-division polynomial is $3X(X^3+1)$ and the ordinates are in this field. Hence the representation on the rank-one Eisenstein Tate module over this field is
$$
                      q=1+\lambda^2 a+\lambda^3 b \pmod{\lambda^4}.
$$
Here $a,b$ are ordinary cubic characters and under conjugation their signs are respectively positive and negative. Both are nonzero. At a prime over 7 the curve has nine points over $\mathbf F_7$ by substitution, so the Frobenius eigenvalues are $(-1\pm3\lambda)/2=1+\lambda^2/2\mp\lambda^3/2$. Equivalently the degree of $1-Q$ is nine and the determinant of $Q$ is seven by the Weil pairing, giving the same characteristic polynomial. Arithmetic Frobenius and the inverse convention both give nonzero readings. Good reduction away from three shows that these characters are unramified at all finite primes outside three. In the Eisenstein integers, which are norm-Euclidean, all such cube classes are spanned by $\zeta$ and $\lambda$. Indeed every valuation outside three is divisible by three, so remove the cube of a generator of the corresponding ideal. The two characters consequently correspond by Kummer theory to $[\zeta]$ and $[\lambda]$, respectively, up to a unit: converting characters to cube classes reverses the sign. Their restrictions at three are nonzero, the former by the depth-one calculation and the latter by valuation. In particular $b$ has nonzero valuation modulo three. This $b$ is only the third scalar digit of the reference curve in the present proof.

Put $D_*=\mathscr D(0)=\langle[\zeta],U\rangle$, as in middletwins:ramified. For $x\in D_*$, lift $x$ to an actual scalar two-letter Kummer and write $S_0(x)$ for its second letter modulo $D_*$. This is a linear map into $H^1(K,\mathbf F_3)/D_*$, with the local signs identified. The action is trivial on $E_0[3]$, so the second letter is a character. The ambiguity is precisely the first Kummer space by division, and a change of scalar splitting adds a multiple of $x$. The pairing
$$
                  (x,z)\longmapsto\operatorname{inv}_K(z\cup S_0(x))
$$
is alternating. Indeed the two-letter local Kummer image is isotropic for the Weil pairing, which pairs the first and second coordinates with opposite signs. On taking cups, skewness of the degree-one cup changes the sign a second time and gives zero for the sum of the two transposed entries. The first space $D_*$ is Lagrangian. Now a generator of $E_0[3]$ as an Eisenstein module is represented by $1/\lambda^2$ modulo the Tate lattice. Its two-letter Kummer is $(q-1)/\lambda^2=a+\lambda b$ in this notation. Thus $S_0(a)\ne0$, since $b$ has nonzero valuation and $D_*$ consists of units. A nonzero alternating form on a plane is nondegenerate, so
$$
                     S_0(x)\ne0\ \text{modulo }D_*
                         \quad\text{for every }0\ne x\in D_* .      \tag{1}
$$
Only the reference elliptic curve enters this computation. It requires no finiteness assumption.

## 2. Comparing the outer pair sums

Let $M'=K^{\rm nr}(\sqrt[3]{\zeta})$. The characters which vanish on $G_{M'}$ are exactly $D_*$, since a maximal unramified field kills exactly the line $U$, and the additional cyclic group has order three. At $C=0$, $L$ on the threefold is the direct sum of three copies of $D_*$. The internal pairs give $eD_*\oplus fD_*$: the two inner elliptic coefficients are $h,-h$, and for ramified $h$ each scalar space is $\langle h,U\rangle=D_*$ by the endpoint and last-unit arguments of middletwins:ramified. **For this step we assume $h$ ramified**. On the outer direction $g$ use $T$ and $T-1$ units with product a cube. On the Picard curve the other two factors agree with the respective $T,T-1$ to depth at least six. This realizes $gD_*$ by the same two unit sections as in middletwins:ramified. In particular every first Kummer on the threefold vanishes on $G_{M'}$.

For a scalar first letter $h$ on that outer direction, the second $g$ coefficient of the Picard lift on $G_{M'}$ is twice the corresponding scalar $S_0(h)$. Here the first entries are put in the same normalization. This is the $j=0$ calculation of middletwins:ramified. To recall the factor, take two values of $T$ near $-\zeta,-\zeta^2$ with ratio of prescribed class $h$, modifying one at depth three if necessary. The product $T(T-1)$ remains a cube since its derivative vanishes in the residue field at these units. All individual characters vanish on $G_{M'}$. Within a pair the variable $\xi$ of scalarkummer:coord has depth at most $-2$, so the ratio defining $v^3$ equals its limiting value up to depth three, a cube over $M'$. For a cross pair, the two relative variables agree with the corresponding elliptic ones to depth at least six before cube rooting and at least four after. The fractional linear expression has unit denominators at these residues. Hence each first label has two identical external contributions and no surviving internal one. The first evaluations are duplicated, while the second evaluations are doubled. The residual basis changes on both layers use the same unit, since both are identified by the deck operator; additions of first coordinates vanish on this subgroup.

But a marked comparison requires the second $g$ coefficient to be precisely the scalar one. The term $fy$ is on the other axis, and the term $\lambda\beta$ is on the middle. Any two actual lifts differ on this coefficient by a first Kummer, again zero on $G_{M'}$. Hence $2S_0(h)=S_0(h)$ on $G_{M'}$, contradicting (1). For the unramified quadratic extension one can first descend the two-letter comparison by restriction and normalized trace since the models at $C=0$ are defined over $K$ and the fixed first entries descend. More explicitly the first-coupled and scalar middle equations agree after this trace, and the projection to $g$ through two letters is scalar because the first digit from the middle to $g$ vanishes. Thus the same contradiction holds.

**Scope correction.** For this proof of the exclusion, take $h$ ramified, exactly the assumption needed in the outstanding exceptional-only case of C15. If $h$ is instead nonzero unramified, the equality of the two inner scalar spaces with $D_*$ cannot be asserted. It is enough there to project to the outer $g$-axis: the actual first Kummer space is a direct sum on the two inner axes and $g$ by the first-space calculation of scalarkummer:ramified (the decomposition uses only the gap and the three pair evaluations). Its projection to $g$ is $D_*$. The same outer calculation with two values near the **same** $-\zeta$, differing at depth three, realizes $h\in U$; the doubled formula on $G_{M'}$ is unchanged. Thus the stated exclusion extends to this case with that projection argument.

## 3. What this leaves

When $\alpha$ is ramified, alocal:deepfull lists the other possibilities. For $K$ with $C\in\langle h\rangle$ the only candidates are now $C=h,-h$. For $K(i)$ descending from the nonsplit-sign quadratic base, the remaining coefficient is one of the two nonzero classes in the second row of the finite table there. A tangent comparison over a nonsplit base therefore cannot be dismissed by taking the reference twist. This negative test alone does not produce a different local marked comparison.

## 4. The two coefficients $C=h,-h$ are impossible as well

Here $h$ is ramified. I now use the third letter and only the original graph, the first-space decomposition in scalarkummer:ramified, and the cochain computation used above. This strengthens §3. At an original completion with $H=K$, an actual marked comparison forces
$$
                         C\notin\langle h\rangle .
$$
At $H=K(i)$ the two coefficients $\pm h$ were already excluded in alocal:deepfull for a nonsplit-sign quadratic base. They are excluded by the following argument after restriction and normalized trace too.

Write $q_C$ for the action on the elliptic Tate line and $R$ for the threefold action after dividing out $q_C$. Thus $R$ is independent of the coefficient $C$, since both are twisted by the same character. We work over $K$, where both grades identify. Choose an integral lift of $g$ in the signed orthogonal frame. The first digit on $g$ in $R-1$ is zero. In its $g$ coordinate the second digit is zero as well, by $D_{gg}=0$ and the graph in aone:action. Define
$$
   \pi_g((R-1)g)=\lambda^3\psi\pmod{\lambda^4}.
$$
The first $g$ row vanishes too, by the isometry after scalar normalization, so $\psi$ is a character. The argument uses its class modulo the first scalar space $D_*$. In this section keep $a,b$ for the second and third digits of $q_0$ in §1, and not for the middle-from-$g$ character.

**The reference coefficient determines the discrepancy.** At $C=0$, the vector $g/\lambda^2$ modulo the threefold lattice is a rational torsion point. Indeed $(q_0R-1)g$ is divisible by $\lambda^2$. Its two-letter Kummer is obtained by taking
$$
                         (q_0R-1)g/\lambda^2 .
$$
The first $g$ coordinate is $a$, and its second $g$ coordinate is $b+\psi$. The other two first coordinates need not vanish. However they belong to $D_*$, since at this coefficient the first space is $D_*^3$. Every two-letter Kummer on the inner first rows has second $g$ coordinate in $D_*$, by the internal-disk calculation in alocal:deep, or its restriction to $G_{M'}$ as in §2. In detail, all first rows of the two inner axes are generated by differences of points in the pair disks, and all external ordered terms are constant on $G_{M'}$ by the depth bounds of middletwins:ramified. The two internal terms have constant sum there. Their difference therefore contributes only on the internal axis. Changes of frame add linear combinations of first classes in $D_*$; changing to any other Kummer lift adds a member of the same first space. Consequently the second $g$ coefficient modulo $D_*$ depends only on the first $g$ coefficient.

For the specific coordinate $a$, the outer calculation in §2 gives $2S_0(a)$. Use the unit sections near $-\zeta,-\zeta^2$, which realize a generator of this cyclotomic first line. They work whether or not $h$ is itself proportional to $a$. It follows that
$$
                  b+\psi=2S_0(a)=2b \pmod{D_*},\qquad
                  \boxed{\psi=b\ne0\bmod D_*}.                 \tag{2}
$$
This computation uses the rational torsion point of the reference curve, not a marked comparison at the excluded coefficient.

**The actual coefficient would force zero.** Suppose now $C=\pm h$. The inner scalar spaces are $\mathscr D(0)$ and $\mathscr D(-C)$ and the outer one is $\mathscr D(-C)$, so the full first space is again $D_*^3$. The same internal calculation shows that any two-letter Kummer with first $g$ entry zero has second $g$ entry in $D_*$. Moreover, the difference between the second $g$ entry of a threefold lift over $gx$ and the second of a scalar lift over $x$, taken modulo $D_*$, is zero for every $x\in D_*$. To verify this, the difference is a character since the first $g$ row agrees with the scalar. Its evaluation against first scalar classes is alternating, by subtracting the scalar and threefold Kummer pairings on the two layers as in alocal:deepfull. It kills $x=\tau\ne0$: the two divided $g$-kernel torsion points agree in this coordinate through two letters. On the plane $D_*$ a nonzero radical thus implies identically zero, and $D_*^\perp=D_*$. This proves the assertion even when other coordinates of the second letter are not specified.

Take $\epsilon=\alpha/\tau=\pm1$. Subtract from the scalar $g$ coordinate of the marked comparison and from its threefold projection the respective torsion Kummers
$$
                    -\epsilon(q_C-1)/\lambda,\qquad
                    -\epsilon(q_CR-1)g/\lambda .
$$
These match the first letters. Divide the resulting differences by $\lambda$. They are actual two-letter Kummers, by division of locally Kummer differences as in middlefour.tex. Their first $g$ entries are identical because the initial marked comparison agrees on $g$ through two letters, as do the two torsion trials. Their second $g$ entries consequently agree modulo $D_*$, using the preceding paragraph on both the inner and outer parts.

On the other hand the difference on $g$ of the original threefold and scalar coordinates at the third letter is $-(G^{-1})_{gg}\alpha$ by aone:compare, a member of $D_*$. The difference of the torsion trials there is $-\epsilon\psi$, directly from $q_C(R-1)g/\lambda$. We conclude $\epsilon\psi\in D_*$, contradicting (2).

For an unramified quadratic extension with $C=\pm h$ one may identify both models with their base changes from $K$ after a common frame identification, since the coefficient class has a representative there. The comparison of the two divided Kummers in the preceding paragraph requires only the identity of their first $g$ entries and the specified difference of their second $g$ entries. These identities are linear on the paired two-layer modules with matching first $g$ entries, since that first $g$ row is scalar. Apply normalized trace and, if necessary, subtract the common first-kernel coboundary on $g$ to make the first entries agree literally. Equivalently take the Galois trace of their two cohomology classes with the first $g$ equality imposed, in the module of pairs defined by this equality. The second $g$ difference is a quotient character on that module. The norm is compatible with each Kummer map, and the character $\alpha,\psi$ descends, so the same contradiction follows over $K$.

Thus for $H=K$ the table of alocal:deepfull leaves only the ramified coefficients **outside** the line of $h$. For $H=K(i)$ with nonsplit-sign quadratic descent its nonzero alternatives also lie outside that line. In both cases, the inner pure middle $h$ is impossible by the last finite test of scalarkummer:ramified. This is a local reduction, not a proof that all remaining coefficients admit the marked comparison.
