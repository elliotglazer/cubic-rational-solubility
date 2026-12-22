# The ramified quadratic at three distinct from the cyclotomic quadratic

This is a companion to inert.md. Keep all of its global hypotheses, including lengths (2,2), definite determinant 1 modulo 3 and the independent scalar sign ν. At three take ν equal to the product of χ and the nontrivial unramified quadratic sign. The following gives a candidate conditional comparison with the same arithmetic inputs as direct.md §6, inert.md §6 and C23/nu.md. As there, the construction uses a single final twist. The auxiliary twists below are local tests of the given Kummer spaces or local components at distinct places of the eventual field.

## 1. Signs and a comparison under perturbation

Use the same K,H as inert.md and depth with λ of depth one. The positive t still changes i alone. The negative s fixing ν changes both i and λ. Now the movement coordinates are on the line
$$
                 P=\langle [1+3i]\rangle
$$
in cube classes. Indeed t is negative and st is positive on these classes. The middle B cube classes are invariant under s and t. The plane B coordinates and the scalar ν first condition are positive under st and negative under t.

We record an observation for the second cochain calculation. Suppose a permutation of finite labels agrees with a map $T\mapsto b-T$ to relative precision of depth four on **all differences**. More precisely, if the permutation is σ, require
$$
      (t_{\sigma j}-t_{\sigma i})/(t_i-t_j)=1+O(\lambda^4).
$$
For each sample T, choose a nearest label j and use $T'=t_{\sigma j}-(T-t_j)$. Then all evaluation factors match to the same relative precision, up to sign. The point equation is preserved modulo cubes. Suppose σ has order two and consists of transpositions and at most one fixed label. Choose cube roots of the differences compatibly with these comparisons up to sign and relative depth two, using the cube root near one. This is consistent by involutivity and the rule for opposite roots. The point roots can be matched in the same way, choosing the section value of the product accordingly.

In scalarkummer:coord the resulting first letters and all quadratic terms agree under σ. In the notation of that lemma the cochains $D_{ij}$ agree on inertia. Indeed $\xi,b_{\rm pair}$ vary relatively to depth two. If $v(1-\xi^3)=m>0$, the relative precision for ξ improves to $m+2$ by the corresponding normalized relation for $b_{\rm pair}^3$. Each $1-\zeta^a\xi$ has depth at most m, and the sum of the two depths for a=1,2 is at most m. Thus the U terms vary relatively to depth at least two and the V terms to depth at least three, by the determinant of V. These bounds hold directly at nonsingular units and on inverting a nonunit argument of negative depth. For a quotient of V values at depth three or greater its cube root can be taken of the form $1+\lambda u$ with u integral. On inertia the quotient of this root by its image has depth strictly greater than one, since inertia fixes the residue of u. Therefore the two roots of unity defining $D_{ij}$ agree there. This argument also works when the normalized roots are in a ramified extension. Taking differences of sections removes the constant ambiguity in the division map.

In particular one can symmetrize a collection of samples and references. If a first row is supported on a σ-fixed vector, a length-two lift of this row has second component on each σ-negative direction unramified up to linear first terms in the adapted coordinates. Here the σ-negative *raw* second entry vanishes on inertia on the symmetrized combination. When it is a character, the stated interpretation is immediate. In using a six-label transfer at outer depth at least four we also use sextic.md §5, with its harmless unramified errors in the projected plane.

## 2. The exterior configurations

The proof of inert.md §§1–2 through the residue classification applies unchanged. The ordered residue tuple in the four-residue case is $(i,-i,1,-1)$ up to exchange. Its possible common shift at depth three vanishes since p cannot be nonzero unramified. In particular the finite labels, including zero, agree modulo nine with
$$
                    (i,-i,1,-1,0).
$$

Use coefficient $C=[2]$ over the original $\mathbf Q_3$. The scalar ν first condition is zero, and **all** three B first coordinates are zero. To see this use the samples of inert.md §2.1 and include the extra projected coordinate $h_5-C$. A reference point at a sufficiently distant pole has all five characters C. The script ramified.py, function outer, gives rank twelve over H, all signed B projections zero, and contains each row $(\delta,0,0,0)$ for δ fixed by t and negative for st. For the latter characters this also follows by duality, but the sample assertion will be useful.

Here r is zero. The actual central mark can be represented by such a δ in the middle with top and bottom zero, as in split.md §5.3. Use the pure middle row in the full sample space. The permutation (12)(34) fixing zero satisfies §1 with $T\mapsto -T$. Symmetrize the samples, including references. The raw second plane vanishes on inertia. After passing to the adapted coordinates its additional terms are linear in δ. Under the t-negative projection onto the bottom **all** such terms and the unramified characters vanish, since both δ and unramified characters are t-positive. Explicitly the plane over zero top in the graph computation of split.md §5.3 is a character because r=0. The discrepancy has just been shown to have zero signed projection. Thus averaging over both signs supplies the marked comparison without needing any scalar bottom class. As usual if the lines split use the zero comparison.

The Brauer sum is preserved exactly as in inert.md §2.1 by the middle torsion pairing on each original tangent field. Take N copies of this base choice and no auxiliary three-adic sites. Both local indices are zero, hence the local excess per copy is −1.

For a single exterior residue, inert.md §2.2 still applies, including its case of minimum depth three. There the two internal differences have depth at least six. The characters p,q are zero because they are t-negative and of depth at least three. Use the argument of that section, including its auxiliary three-pair case below. At exterior depth at least four pass to the four-label comparisons as there, retaining the relative precision.

## 3. Four-label possibilities

Use the normalizations and t relations of inert.md §§1 and 3. In particular $n=v(x-y)\ge0$ is a multiple of three, and for n zero, $x-y=1+O(\lambda^4)$ after ordering. Write $r=(-p,q)$.

* If n is positive, the center $a=(x+y)/2$ is a unit away from 0 and 1, or has depth $-h<0$. The unit case has $n\ge6$ by the nonzero trace of $1/y$ when $n=3$, as in inert.md §3.1. We permit a nonreal residue for a. In the second case $h\ge2$ since q cannot have grade one. Thus $p=0$, and the isolation gap is at least five. Use the original comparisons over H. The axis $f=(1,0)$ supplies all pure $fD$ by scalarplane:one, whose integral pair samples need only gap greater than three. For active q the proof of scalarkummer:isolated works with gap five. The two external-to-internal V values have relative depth at least two from their limiting constant, since the ξ roots have precision at least three. Their differences therefore give characters in $U_2$. The external-to-external terms still agree since the U terms vary relatively to depth three and V to depth at least four. Pairing $U_2$ with $q\in U_2$ gives zero, which suffices in place of unramifiedness. Coordinate changes by linear first terms pair to zero by scalar isotropy.
* If n is zero and y is small, the two opposite pairs have common gap $m=v(y)=v(x-1)$ divisible by three. At $m=3$ the leading terms are imaginary. In all cases $[x]=[y-1]=0$, $[y]=-[x-1]=d$ on P, $A=0$, $r=(d,d)$. When d is zero keep the original split comparisons of inert.md §3.2 with axis $(1,1)$.
* If n is zero and y has negative depth −h, $h=1$ is excluded by the cross ratio. For $h\ge3$ the motion vanishes and inert.md §3.2 applies. For $h=2$ put $u=1/y$. Then $r$ spans the column $(1,-1)$ with nonzero character in P. Indeed $p=q=[1+u]$ and $[1-u^2]=0$. As $A=2[y]$ is invariant, the leading imaginary residue of $u/\lambda^2$ and its class give the representatives $u=\pm i\lambda^2 4^j$ through relative depth four. Here t applied to u agrees with −u to relative depth four, so there is no undetected imaginary depth-three ambiguity in these representatives.
* In the remaining case n is zero and y is a unit. The same t and cross-ratio calculation as in inert.md §3.2 gives $y=\pm2i+O(\lambda^4)$. This time the resulting nonzero imaginary second grade is allowed. The column is again $(1,-1)$, since $[x-1]=[y]$ and $p=q$.

At all three active cases with n zero use $f=Jr$ as a **direction**, independent of the nonzero scalar giving r. Thus f is the difference direction for the close pairs and the sum direction for the other two. The first equation for the fourth trial has zero obstruction as in inert.md §4.1 because $\chi\nu$ is locally nontrivial. This applies to the isolated case as well.

## 4. Original active comparisons for n zero

Retain or descend the tangent fields T with unchanged scalar upon restriction, with the multiplicities of inert.md §4. For $\mathbf Q_3,K$ the same dimension argument gives $D_v=R_v=P$ and $h_v=z_{0,v}=0$ from the pure mark, torsion and duality. On the ν quadratic $H^s$ the scalar descends by the same perfect pairing of ν and χν, using scalar torsion over the ν quadratic. On the remaining quadratic $H^{st}=\mathbf Q_3(i)$ descend whenever the scalar does. All these descents use compatible actual comparisons by restriction and corestriction. The ordered discrepancy there is the pairing with the mark and the pure middle tests, as in inert.md §4.1.

For the remaining quadratic when C does not descend write $p_2=[1+3i]$, $R=[4]$. The possible C over H are
$$
     \pm p_2,\qquad -R\pm p_2,\qquad
                    [\lambda]+jR\pm p_2\quad (j=0,1,2).
$$
Indeed they satisfy $st(C)=C$, $t(C)\ne C$ and $P\subset\mathscr D(C)$ over H. The scalar test and the first images below are in ramified.py. Use (12)(34) for both s and t on the residual labels, so st fixes the three B coordinates as vectors. Project the cube classes in the three entries to st-invariants. In the order of cases in §3 the results are as follows.

| case | allowed C after the pure mark test | scalar rank | rank of B | rank of Π |
|---|---|---:|---:|---:|
| close | $\pm p_2$ | 2 | 5 | 4 |
| distant | unit | 2 | 7 | 4 |
| distant | nonunit | 3 | 7 or 8 | 6 |
| four residues | unit | 2 | 6 | 4 |
| four residues | nonunit | 3 | 7 | 6 |

In every row $\Pi=FD_v$ and $fD_v$ occurs purely. Thus $h_v=z_{0,v}=0$. Here are reproducible sample details. In the close case use inert.md §4 with $y=\pm i(1+3i)\lambda^m$, $x=1-t(y)$, $m=3,6$. This gives $d=p_2$. Both leading signs at three are necessary, and t gives the other d. The precision argument there is unchanged. In the distant case scale by u to labels $(1+u,1,0,u)$ and coefficient class $C+[u]$. Take either leading sign by t. Use the corresponding pair samples with scale u at each pair, and only the depth-one intermediate samples since the gap is two. The actual first pair scale is $u(x-y)$, with exactly the same relative precision through depth four and the same cube class. In the four-residue case use $x=1+2i,y=2i$ and the samples of inert.md §2.1 with the four finite labels and coefficient class $C-A$. In all cases the H rows have rank nine, exhausting the first image. In the close case the eight other classes fail the pure $Jr$ test before any discrepancy calculation. The ranks concern the full two-dimensional plane, including its pure subspace.

### 4.1. The discrepancy in the distant and four-residue cases

For a symmetric trial in the primary radical, only pure $fD_v$ has to be tested besides the individual pure middle tests. Subtract a local multiple of the marked lift to remove the f component of the first trial. The second f term now belongs to the scalar dual condition, by scalar comparison over first entry zero. Any remaining first plane term is transverse and proportional to P. Apply §1 with σ=(13)(24). The needed difference condition is precisely $x-y=1+O(\lambda^4)$, including relatively on the two close scales of the distant case. The middle and the transverse plane change sign and the ordered axis f is fixed. Thus each pure f test lifts with transverse second entry unramified up to first terms. The latter pair to zero since the corresponding first rows and the movement belong to the same scalar Kummer over H. The unramified part pairs to zero since P is a unit class. The middle terms and any first off-diagonal terms vanish as in scalarkummer:isolated. This proves the ordered discrepancy assertion.

### 4.2. The discrepancy in the close case

Only $fR$ remains beyond the mark since $D_v=P+\langle R\rangle$. The calculation in ramified.py uses just the exterior unit samples, with residues outside 0,1, to obtain this pure row over H. Each of their first evaluations has grade at least two. For the latter assertion the script checks the three projected entries and the coefficient is itself of grade two, so the individual four have that property. Use a common reference at a sufficiently distant pole with all four characters $-C$.

Pass to the field L obtained over the maximal unramified extension of H by taking cube roots of the whole second unit grade. Here all a and l in scalarkummer:coord vanish. In a point difference the transverse second entry is a character since the pure first test is on f alone. Its restriction to L is represented by a product of V values and their inverses, of total unit depth at least two. Indeed each internal ordered pair contributes $V(\infty)$ times a unit of depth at least $1+m/3$, with the same constant at the reference. For cross terms the transverse functional has opposite coefficients on the two source labels of each close pair. With a fixed exterior target their normalized arguments have cubes differing relatively to depth at least three, and hence roots differing relatively to depth at least one even with arbitrary phases. Neither V denominator nor numerator is small on the exterior samples. By the determinant the paired V quotient has depth at least two. The same bound at the reference follows by taking the pole sufficiently distant. This verifies the stated bound also for arbitrary sums of the samples. Linear changes of coordinates contribute first terms of grade at least two.

This character on H belongs to $U_2$. For precision, use the usual upper ramification filtration of a Kummer extension over a field containing the cube roots of unity. In λ-depth one a class of first nonzero grade j=1,2 has break $3-j$, and a class of valuation prime to three has break 3. These values follow by taking the difference of a cube root and one in the unit case, of valuation j in the normalized cubic extension. A generator sends the difference to itself times a unit of depth $3-j$ relative to one. Raising it to an exponent prime to three and multiplying by a base uniformizer power gives a uniformizer and the same relative depth. The nonunit case uses the root itself. The same argument at absolute λ-depth E gives $3E-j$ for $3\nmid j$. Grades divisible by three below $3E$ are removed successively by cubes, so depth at least $2E$ gives break at most E. The elementary abelian extension defining L has degree nine and unique break one over the unramified field. By the subgroup rule for upper numbering any break $b>1$ of an H character becomes $1+9(b-1)$ after restriction. This exceeds nine for $b\ge2$, contrary to the depth-two bound just proved since the absolute λ-depth on L is nine. One may make the entire argument over finite unramified fields first, keeping the two radicals from H. Thus the transverse second entry pairs trivially with P. Subtracting the marked lift as in §4.1 finishes this discrepancy too.

## 5. An odd auxiliary place

Use $D_0,H_0$ as in inert.md §5. Write $n_0=e l=[D_0:\mathbf Q_3]$, $e\equiv3\bmod4$ divisible by three, l odd. Use a uniformizer of $D_0(\lambda)$ negated by s, fixed by t. On the graded unit classes the middle B space uses the even grades with t-real residues, and the scalar ν and the two B plane spaces use even grades with t-imaginary residues. Valuation occurs only on the middle. None of the three coefficient types χ,ν,ν has a rational fixed vector. The prescribed auxiliary comparisons may be zero since the line group is reduced to its two-part. As in inert.md all fixed constants can be cubes, enlarging the three-power degree at the start. This includes extra constants in extensions of degree two or four over H: work over those fields and their conjugates first if their combined degree is a power of two, then take a Sylow two-subgroup. In our applications the only preliminary extension needed is the unramified quadratic over H.

### 5.1. One isolated pair or two pairs

Use C zero. We claim that over $H_0$ all three axes carry exactly the same scalar first condition
$$
                   S=U_{(3e+1)/2}.
$$
For two or three pairs with gaps at least three the previous arguments of inert.md §5.2 apply. Here is a proof covering also a distant gap two and a unit isolated center of either residue type. It uses the power series calculation of C20/private.md §6. All depths in this paragraph use $v(\lambda)=e$, kept on extensions. Include the critical roots and critical values specified below among the constants made cubes.

For a polynomial with integral coefficients cubes modulo 3, the equation $F(T)=z^3$ at a unit derivative implies T is a cube modulo 3 by solving the polynomial of coefficient roots at z with the appropriate residue. At a simple critical point r with $F(r)=z_r^3$ and $F(r+u)=z_r^3+u^2 B(u)$, $B(0)$ a unit, take r also a cube modulo 3. Then u agrees with a cube to absolute depth at least $3e/2$. Indeed for $d=v(u)<3e/2$ one has $v(z-z_r)=2d/3$ and
$$
           u^2 B(u)=(z-z_r)^3(1+O_{2e-4d/3}).
$$
Here $O_a$ has depth at least a. Choose the square root of $B(u)/B(0)$ near one. Since $B(0)$ agrees with a unit cube modulo 3 the new parameter $u\sqrt{B(u)/B(0)}$ agrees with a cube to absolute depth $2e-d/3\ge3e/2$, by taking square roots as in that proof. The inverse power series has coefficients that are cubes modulo 3 by formal inversion and the square-root recursion, so the same holds for u. This also treats a double root. All calculations remain valid on finite extensions, so unit estimates persist after taking norms.

For a unit isolated center replace the close pair by its double root a for the two remaining projections as in C20/private.md §6. For $v(T-a)\le3e$ this replacement is a cube change since the half-gap has depth at least $6e$. For $v(T-a)>3e$ the exterior factors are individually cubes, giving both projected entries zero. The two nonbranch critical residues of $T(T-1)(T-a)^2$ solve $T^2+aT+a=0$ in characteristic three. Its discriminant $a(a-1)$ is nonzero. These critical points therefore lift over at most the unramified quadratic over H. At infinity use the double root in the reciprocal equation. Thus both projected entries are in S. The isolated pure first axis is already scalar, so scalar duality on it gives the assertion for all axes.

For a large isolated center rescale to two pairs. In general write their labels as $0,u,1,1+v$ with $v(u),v(v)>0$, where here v as an argument denotes the second scale. Take u and v to be cubes. On either pair disk scale to its integral pair coordinate. The polynomial, after removing a cube, reduces to $T(T-1)$ times a constant and has a simple nonbranch critical point lifting the residue $1/2$. The unit and simple critical calculations apply and at a simple root the remaining unit factors determine the last class. Away from both residue disks the reduction is $T^2(T-1)^2$, again with simple nonbranch critical point. Infinity is treated by a double root.

On the intermediate annulus $0<v(T)<v(u)$ write the equation, absorbing constant cubes, as
$$
               T^2(1-u/T)(1-T)(1+v-T)=z^3.
$$
The right side is a square, so choose $w$ with $w^2=z^3$ and $w/T$ near one. Then w is a cube. The quotient $T/w$ is a convergent power series in $u/w,w,v$ at zero with constant one, by implicit solution of
$$
             X(X-u/w)(1-wX)(1+v-wX)=1
$$
near $X=1$. Its integral coefficients are cubes modulo 3. All three arguments are cubes, so this unit and all four factors after removal of the corresponding powers of w are cubes modulo 3. The other annulus is identical after reversing the pairs. Thus all first entries lie in S. The scalar and mixed dimensions give equality, as in C20/private.md §6.

There are $(e-1)/2$ even grades in S below its final trace line. The latter is st-negative and t-positive. Thus each of the three B coordinates and the scalar ν space has dimension $(e-1)l/2$. In particular
$$
                 d_v(P)-d_v(E)-n_0=-l,\qquad h_v=z_{0,v}=0 .
$$

### 5.2. Four different Picard residues

Here use C of nonzero valuation modulo three. The ordered axis is $f=(1,1)$, with transverse axis $g=(1,-1)$. The labels may be replaced by $(1+y,y,0,1)$ for the purpose of the first Kummer space. In fact the error has depth at least $4e$. Move a sample near the changed label by the same amount, and keep the other samples unchanged. The changes to all other factors are cubes since the four residues are distinct. This works for arbitrary extension points and in both directions. The involution $T\mapsto1+y-T$ on the new model fixes f and negates the two other coordinates. Its quotient has equation
$$
                z^3=c\,U(U+y),\qquad U=T(T-1-y).
$$
The quotient evaluation is exactly the f-coordinate, up to a fixed factor. After scaling the quotient it is the scalar condition since the fixed constants are cubes. Pullback and norm of degree two therefore give the entire pure f space and no excess on this axis.

Over $H_0$ the remaining two coordinates have dimension $2(1+2el)$. There is a valuation row on each by torsion. For every $j<3e$ positive with $j\equiv -v(C)\pmod3$ use the near-branch sample at $T=1+y$ of depth j, varying the leading coefficient arbitrarily by the simple derivative. After removal of constant rows the other three entries on the leading grade are the inverses of the label differences times the displacement. The remaining entry is minus their sum, which is zero on this grade. For residue $y=i$ the four entries are
$$
                          (0,1,-1+i,-i).
$$
Thus the middle e and transverse g coordinates are both nonzero, their ratio imaginary. Subtract the pure f part. At every $j\equiv v(C)\pmod3$ use the pole samples with $1/T$ of depth j and arbitrary leading coefficient as in result.md §2. The leading entries are minus the four residues up to a common shift. Again the e and g entries are both nonzero with imaginary ratio. The sign $y=-i$ changes the entries by residue conjugation. There is one full residue dimension on each grade prime to three. Together with the two valuations this exhausts the remaining dimension.

Projection to both signs keeps only the middle valuation row and l dimensions on every even grade prime to three. Indeed at these grades a real middle coefficient gives an imaginary transverse coefficient. All these unit rows are coupled, since their leading middle and transverse terms are both nonzero on the same grade. Consequently the projected g space is the whole local ν character space, while its pure subspace is zero. This yields
$$
             h_v=z_{0,v}=0,\qquad d_v(P)-d_v(E)-n_0=1 .
$$
There is no defect in either direction. A filler splitting both signs still has the entire ordered f axis, with pure g exactly the scalar valuation line, by the same leading-grade argument. By duality the projected g space at this split place is the orthogonal of that line and hence contains the scalar space. Thus there is no defect there either.

## 6. Assembly

Use inert.md §6. The original choices, other than the all-base exterior case, have even multiplicities. In §§3–4 these may be the actual small tangent fields in the same restriction multiplicities as in inert.md §4. Use one odd completion of §5 and sign-split copies for the remaining degree over three, choosing N in the corresponding odd congruence class modulo four. In the all-base exterior case take the N original copies of §2 instead. The total three-adic excess is odd in each case.

If the ν field is real, no toggle is needed. If imaginary, its negative fundamental discriminant divided by three is 1 modulo three, so its absolute value after division by three is −1 modulo three. A prime congruent to −1 modulo three therefore ramifies away from three. Use one tame toggle there as in direct.md §3.1. This is consistent with the asserted residue of the signed discriminant since the local quadratic is $\mathbf Q_3(\sqrt3)$. The remaining choices, arithmetic supplement, index controls with arbitrary even $d_P$ and ordered tests are exactly inert.md §6. All local requirements used there have been checked above. This supplies the candidate conditional comparison in this additional sign case.

The exact first-image checks are in [ramified.py](ramified.py) with [log](ramified.txt). These verify the stated rank and column tests only. The higher comparisons, in particular the unit-depth and ramification arguments, are separate mathematical arguments. The local sign ν equal to χ is outside this calculation.
