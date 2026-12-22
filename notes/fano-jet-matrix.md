# A presentation for the higher obstruction and its perturbation

Draft. We use fano-jet-affine.md, abbreviated FA, and fano-jet-words.md. This note concerns the actual self-dual Tate lattices $T_s$, not the larger auxiliary order. All statements are finite-precision statements. The purpose is to vary a pairing against a class whose **own** earlier obstruction has already been made nonzero. In that situation one cannot simply declare both arguments to have long lifts.

## 1. Coordinates and signs

Use the hypotheses and notation of FA, with a fixed **old** twist and $S$ containing every place currently needed. Include $3$, all bad primes and enough primes to have the scalar class-group condition over the chosen $L$. Suppose we have an inflated marked $x$ with a pointed $X_2$ and a scalar reference frame of its centres as in FA §9. Let $H_s$ be the residual Kummer Selmers on the old twist, of signs $s=+,-$. If $\chi$ is trivial use a single space and drop all sign subscripts. Write $T_s^0$ for the torsion Kummers of the global kernel in the opposite sign. They admit lifts to every length. A scalar inertia with nonzero first digit ensures that the expected map from that kernel is injective. The dimension of the invariants, and hence of this subspace, stays fixed for the twists used below.

The basic input columns, before removing unit pivots, are a basis of $H^1(G_{k,S},M_s)$, represented by global cocycles. The output rows are the old quotients of local degree-one cohomology by local Kummer and the strict global degree-two coordinates, all in the correcting sign. At grade zero the matrix $M_0$ is the ordinary old localization map with zero strict component. Its kernel is $H_s$. Its cokernel is perfectly dual to $H_{s\chi}$ by Poitou–Tate. In this statement the duality in the presence of nonzero strict coordinates uses a choice of strict representatives and local primitives, as in FA §5.

Work to a fixed precision much larger than all grades to be used, on both signs together. A degree-zero column of sign $s$ multiplied by $\lambda$ has sign $\chi s$ in the joined coordinate system, and $\lambda^2=-3$.
 More explicitly, in the combined free $\mathcal O$-module on both signs, the sign-$s$ part consists of the $\mathbf Z_3$ coefficients on its own columns and the $\lambda\mathbf Z_3$ coefficients on the opposite columns. Applied to cochains these two parts together are ordinary cochains of the chosen sign, as multiplication by $\lambda$ changes the Galois action by $\chi$. Use the same convention on the rows. With trivial $\chi$ all modules are simply $\mathcal O$-modules. All inverses on complements of cochains below use lifted bases with these parity conventions; an operation on one sign extending to the other by shifting one layer defines an $\mathcal O$-linear operation on the joined modules. Equivalently first take the two parity bases for the associated graded modulo $\lambda$, lift them, and extend by $\lambda$ and by compatible $\mathbf Z_3$-linear combinations.

## 2. The matrix before unit pivots

Apply a binary family of FA §§2–4,9, with every $P_r$ invertible, no new packets here. Thus both residual spaces continue, and an arbitrary unrestricted input $z$ continues by the same balanced formula (5) there. Use the inverse with **all old equations unselected**. Choose the residual cochain continuation
$$
                     z+\sum_i a_i S_i(z),
$$
where $S_i(z)$ is the block of global sources of residues (5). Use arbitrary adapted lifts with no readings on other new blocks for the lifted sources. If the residual representative is inflated and has a chosen first lift, use the affine continuation (6) of FA through length two, with its own $x=z$ and $\xi=\xi_z$. The equation (7) there has a unique solution by invertibility, and its answers are balanced for every one of the endpoint blocks; §6 below gives the readings. We only require geometric centres for the distinguished actual mark. For torsion columns use the true torsion lifts throughout, obtained by applying $R_{\chi s}(g)-1$ to a lifted invariant and dividing by $\lambda$. This cochain has bound $j+1$ on the number of binary variables in grade $j$, by the scalar action on the undivided vector.

Use the projection to global coboundaries and fresh local generator equations as selected equations. Solve them from the initial cochains by the triangular inverse FA §5, using fixed old lifts as far as desired at zero. Concretely one may choose initial columns through old precision satisfying the selected equations at zero; for columns with actual old lifts choose those. Fresh inactive equations on these old lifts are automatic since one works with cochains on the old unramified-outside-$S$ group. The enlarged projections at zero may be chosen to extend the old ones, using injectivity of old degree-two cohomology under inflation as in fano-jet-general §5. For complements to local cocycles and to global cocycles one may choose arbitrary linear splittings, extended to the needed finite precision by lifting bases. The continuous cochain modules admit such lifts: compactness gives finite image at each precision, and a residual basis of locally constant functions lifts to a basis in this sense by the usual successive subtraction modulo powers of $\lambda$.

Call the resulting column cochains $Y(a)$, and the unselected output matrix $M(a)$. The latter includes the full projected discrepancies at $S$ and the strict degree-two coordinates. At $S$ use linear projection to local Kummer representatives, including local coboundaries, followed on the complement by projection to residual cohomology modulo Kummer. As in fano-jet-general §5, lifted local Kummer bases generate the projected Kummer space to every precision because a Kummer cocycle of zero first digit divides to a Kummer cocycle in the opposite sign. At the fresh primes the graph is imposed on both generator readings in each precision. A column satisfying all equations modulo $\lambda^j$ gives a genuine Selmer lift through length $j$ by the first-error argument. Conversely every such lift is represented by a kernel vector of $M(a)$ through that length, modulo actual coboundaries. To see this match its residual column using the residual continuation, subtract it and an actual lifted coboundary, then divide by $\lambda$. The remaining cochain still satisfies the selected equations, which are linear. Their residual kernel is precisely the unrestricted old cocycles continued by the fresh graphs: degree-two strict classes cannot occur as differentials of actual residual cochains. Iterate through the needed precision. This argument only compares selected equations until the last subtraction.


The cochains and outputs have binary degree at most $2j+1$ in grade $j$, with degrees always taken additively before splitting digits. For a column with an explicitly continued inflated first lift, the degree is at most $2j-1$ for $j\ge1$ and zero in grade zero. Indeed in the ordinary case the starting degree is one, and a weight-$l$ change in the equations costs at most $l$ variables followed by at most one new inverse variable by FA (9). Fresh graph corrections of positive weight and the starting fresh adjustments involve at most their own variable. The improved bound in the inflated case is FA §6.

## 3. Reconstructing the defect

We give a detail allowing one to use **both** directions of the cross terms even when one of the two lifted arguments has already failed an earlier ordinary obstruction.

For a solved column let $Q=d_aY$ and $L_v=Y|_v-K_v$, with $K_v$ the chosen actual local Kummer cocycle. At each fresh site take $K_v$ to match the two generator evaluations. For an active prime take the integral scalar graph using the inertia value. For an inactive prime take the unramified Kummer using the Frobenius value. Thus $L_v$ has both values zero. At old places use the fixed projections with local scalar transport. On pairs $(Q,L)$ consider the linear map with components
$$
       d_a Q,\quad
       (\operatorname{res}_v Q-d_a L_v)_v,\quad
       (L_v(\mathcal F_v),L_v(\tau_v))_{v\text{ fresh}},\quad
       \text{old Kummer projections of }L,\quad
       \text{global coboundary projection of }Q,\quad
       \text{old output coordinates}.
                                                               \tag{1}
$$
The last component is the strict projection of $Q$ and the old local quotient projections of $L$. Every earlier component is zero for our pairs. The map is injective modulo $\lambda$, independently of all switches.
 Indeed a residual kernel has $Q$ a locally exact cocycle, hence zero by its two global projections. Then every $L_v$ is a cocycle. At old places its Kummer component and its image modulo Kummer vanish. At fresh places the two generator readings suffice since the residual module is split there and the wild inertia is pro-prime-to-three.

Choose a fixed left inverse modulo $\lambda$ and lift it by triangular inversion. The difference from the lifted constant operator in (1) has weight at least one and binary degree at most $l$ in weight $l$. This applies also to old Kummer transports obtained by locally choosing scalar cube roots separately in each block. Hence there is a reconstruction $R(a)$ of $(Q,L)$ from the output coordinates alone, of degree at most $j$ in grade $j$. This means an exact identity $(Q,L)=R(a)M(a)$ on the column families, using a fixed linear extension to output vectors not arising from columns. At the residual level one can use a strict representative of each strict degree-two basis element and arbitrary compatible old local primitives with specified quotient coordinates; at fresh sites compatible primitives may be taken unramified and zero on Frobenius. Thus the reconstruction there agrees with the usual relative-cohomology pairing on the whole residual output. The compatibility of the fresh choices follows by inflation from the old group.

## 4. A Hermitian matrix

Restrict to $K=k(\mu_3)$ and use the Hermitian cup, conjugate-linear in its first argument and linear in its second, with target $\mathcal O(\kappa)$ where $\kappa$ is the cyclotomic character. Normalize traces by dividing by $[K:k]$. Use linear extensions $I_v$ of the local invariant on degree-two cocycles and a global degree-three functional $I$ with
$$
                     I(dB)=\sum_v I_v(B|_v)
$$
for every global scalar degree-two cochain. The sum is at the allowed places over the current set. This can be done compatibly to the desired precision. For completeness, local invariant on integral scalar cocycles is zero on boundaries and is compatible under reduction. Local cocycles mod $\lambda^j$ lift as cocycles because degree three vanishes at each precision. On the global side reciprocity makes the displayed prescription well-defined on coboundaries, and global degree three also vanishes at each finite precision.
 Choose extensions by successively lifting bases of the scalar cocycle spaces and complements, using this divisibility and the corresponding surjectivity in degree two. All scalar trace choices are fixed independently of the binary variables.

For two columns $Y,Z$ write $Q_Y,L_Y,K_Y$ and similarly for $Z$. The expressions
$$
 \begin{aligned}
  I(Y\cup Q_Z)+\sum_v I_v(K_Y\cup L_Z),\\
  I(Q_Y\cup Z)-\sum_v I_v(L_Y\cup Z)
 \end{aligned}                                                  \tag{2}
$$
are equal. Indeed the difference is the Leibniz rule for $Y\cup Z$ and the vanishing of the local cup of $K_Y,K_Z$ by Kummer duality in both orders at every precision. The Hermitian version follows from the Weil pairing by allowing scalar multiples in one argument over $K$. For nontrivial $\chi$, a scalar entry on row and column of signs $s,t$ is projected to parity $b=-st\,\bar b$, via $(b-st\,\bar b)/2$. This is the part retained by descent: a sign-reversing element acts on the coefficient after twisting off $\kappa$ by minus conjugation, with the additional product of column signs. The projection is compatible with the two sesquilinear slots when multiplied by $\lambda$. With trivial $\chi$ use the whole coefficient.

By §3 the first line of (2) has the matrix form $B_1(a)M(a)$ and the second $M(a)^\dagger B_2(a)$. Here $\dagger$ on scalar matrices means conjugate transpose. At residual level, paired with a residual Selmer column, the rows of $B_1$ and $B_2^\dagger$ both give the usual dual identification of the residual cokernel. Indeed $L$ is a primitive for the local restriction of $Q$ on the relative cocycle. In the two orders of the cup one uses primitives of opposite signs. Relative graded commutativity in degrees one and two therefore gives the same pairing. In particular
$$
       B(a)=\tfrac12(B_1(a)+B_2(a)^\dagger),
       \qquad B(a)M(a)=(B(a)M(a))^\dagger.                        \tag{3}
$$

Each coefficient of $B(a)$ through grade $j$ has binary degree at most $2j+1$. In fact use §3 for one input and §2 for the other; $K_Y=Y-L_Y$ satisfies the same bound by that reconstruction. The coefficient action in the cup has degree at most its weight. All scalar traces and parity projections preserve the bound. In these estimates the arguments of a cochain slot can be taken from the single group allowing all potential switch sites, and the trace maps from the same group.

Remove unit pivots of $M_0$, i.e. choose bases of its kernel, a complement of that kernel, the image, and a complementary output space. Let $J(a)$ be the embedding of the remaining columns given by solving the image rows to zero with the invertible block of $M(a)$; write $M'(a)$ for the remaining output after substitution. Then
$$
        B'(a)M'(a)\ \text{is Hermitian},\qquad
        B'(a)=J(a)^\dagger B(a)|_{\rm remaining\ outputs}
$$
by (3), and $B'(a)$ is invertible by the residual identification. Use fixed basis lifts and the same bases at zero and at all switch values. One may equally construct the two factors of this reduced identity from the original rectangular matrix even if its full row count and column count differ.

For the estimates below impose $M(a)\equiv M(0)\bmod\lambda^p$ and $B(a)\equiv B(0)\bmod\lambda^p$. These conditions hold automatically on the word families of arity $2p+1$ below. Consequently $J(a)-J(0)$ and $B'(a)-B'(0)$ are $O(\lambda^p)$, by elementary inversion. Use as the **fixed-row** matrix
$$
                          C(a)=B'(0)M'(a).
$$
It is Hermitian at zero and it has the correct kernel for every $a$. To precision strictly below $2p$, its change is a fixed linear function of $M(a)-M(0)$, namely the derivative of the unit-pivot elimination followed by the fixed coefficient $B'(0)$. This uses the square of the ideal $(\lambda^p)$, and needs no bound on the full degree of the inverted matrix.

On columns on which $M'(0)$ vanishes through any fixed number $j\le p$ of layers, the difference between $C(a)$ and the truly Hermitian $B'(a)M'(a)$ is $O(\lambda^{p+j})$. Thus cross entries between any two such columns agree with their Hermitian transposes modulo that power. This includes the case where a packet ceased to lift at the next grade $j$.

Torsion columns may be omitted together with their paired rows when deriving an **upper bound** on the image of a high Selmer in $H_s/T_s^0$. Indeed take the actual torsion columns from §2, which always have zero output. Subtraction of their multiples preserves the equations. At zero the corresponding rows of $C(0)$ are zero by Hermitian symmetry. At other values dropping a row can only enlarge the apparent kernel. Thus this operation does not assert unjustified freeness of a Selmer group over the truncated coefficient ring.

## 5. Weights of high columns

At zero take a basis of the image $H_s[d]\subset H_s$ of the Selmer through some given high length $d$. In its quotient by torsion give weight zero to a complement of the subspace represented by inflations from $G$ plus torsion, and weight one to that latter subspace modulo torsion. In the weight-one case subtract actual torsion lifts, then choose truly inflated residual representatives $z$, and choose the first correction $\xi_z$ from the actual lifting column $Z_2=z+\lambda\xi_z$. Use these choices in §2. One can take the initial cochain lifts of the high columns to be their actual lifts at zero, so the elimination of unit pivots has no correction on those columns to that precision. In a subsequent congruence change by positive-order multiples of other columns at zero, use the resulting **actual** first lifts of the relevant high columns, not just their residual values.

The effective sign of a weight-$w$ column of sign $s$ is $\chi^w s$. Write $R$ for an endpoint reading. At a scalar reference $\delta_i$ start with the value
$$
            v_i(z)=
            \begin{cases}
            z(\delta_i)& w=0,\\
            -\xi_z(\delta_i)& w=1 .
            \end{cases}
$$

Use the following vector readings on such columns, with the same physical endpoint choices as in FA.
$$
 \begin{array}{c|c|c}
 &w=0&w=1\\ \hline
  1 & v_i-v_j & v_i-v_j\\
  2 & \chi(g)\rho_s(g)v_i-v_i
       &\rho_s(g)v_i+z(g)-v_i\\
  3 &z(h)-f(h)v_j+\sum b_q v_{j(q)}
       &-\xi_z(h)-f(h)v_j+\sum b_q v_{j(q)} .
 \end{array}                                                     \tag{4}
$$
In line 3 the coefficients $b$ are those of FA §9 for the **distinguished mark** and reference $h$. A common nonzero scalar on the weight-one inputs is immaterial; with (6) of FA the actual contribution of those inputs to the first symbol is the **negative** of the displayed readings.

The readings (4), jointly on all columns of a given effective sign, separate the columns modulo torsion. To prove this suppose a combination of a weight-zero class $z$ of sign $s$ and a weight-one class $x'$ of sign $\chi s$ has zero readings. By linearity use the same notation for sums of such classes. From line 1 the corresponding sum of reference values is a single vector $c$. Then line 2 says
$$
                            x'(g)=c-\rho_{\chi s}(g)c .
$$
Thus the inflated class is zero in cohomology, eliminating the weight-one combination by the chosen basis. The remaining reference vector $c$ is invariant in sign $\chi s$, and line 3, using $\sum b_q=0$, gives $z(h)=f(h)c$ for every $h\in G_L$. Subtract the torsion Kummer of $c$ and the class is inflated by inflation–restriction. Hence the weight-zero combination vanishes as well. If the sign on the weight-one inputs is reversed, just negate that combination in the same proof.

This calculation does not assume the old classes to be locally nonzero. In particular it detects an everywhere locally trivial inflated class by its first lift. An arbitrary finite spanning list of the readings suffices.

## 6. The joint symbol

Fix an integer $p\ge2$. Use $p+1$ inverse blocks $Q_0,\dots,Q_p$ and $p$ ordinary scalar blocks between them exactly as in FA §7. Thus the arity is $r=2p+1$. At the first endpoint take one of (4). At the last endpoint take a probe of line 1, the difference of two old scalar inertia readings, that reads exactly the chosen old packet coordinate and vanishes on all the indicated residual old columns. This last vanishing requirement will be relaxed below. Assume both endpoint sites use genuine centres for the distinguished mark. All blocks use the same geometry-preserving rule of FA §9. On a block of type 3 the coupled equations for an arbitrary inflated column still have the balanced solution of FA §9, with the matched-minus-spare difference given by line 3 of (4), since the linear inverse is unchanged.

In output grade $p$ on a weight-zero input, or $p+1$ on a weight-one input, evaluate against a residual packet test $Z$. Every selected highest contribution has arity $2p+1$. The full mixed coefficient, up to the same nonzero scalar, is
$$
             \beta(R(z),R_{\rm last}(Z))+
                 (-1)^p\beta(R_{\rm last}(z),R(Z)),              \tag{5}
$$
with the additional minus sign mentioned above for weight one. Here $R_{\rm last}(Z)$ is the arbitrary packet vector, $R_{\rm last}(z)$ uses its indicated weight, and $R(Z)$ is the ordinary weight-zero reading at the first endpoint. All test signs are the required complementary signs for the specified output grade; in particular the same effective sign gives the same test sign in the two formulas. There are no other terms of maximum arity, even with many disjoint paths.

For the weight-one formula this is the calculation of FA §§6–7 with $n=p+1$, applied to the corresponding inflated input rather than just the distinguished mark. For weight zero, the starting cochain family already has the balanced source $S_i(z)$, of degree one **in grade zero**. Each of the $p$ steps of maximal degree must insert an ordinary scalar differential and a new inverse variable on a distinct block. The first step therefore uses the two terms $A_i\cup S_j(z)+A_j\cup S_i(z)$.
 Each $A_i$ is a corestriction of a balanced scalar combination; the cup with the source on the other block is locally zero upstairs, so gives a genuine primitive by the same projection argument as FA §6. Every following step is identical to the corresponding step in the weight-one proof. In the weight-zero case the initial inertia values are plus the answers in (4), giving the relative minus sign. The last inverse on the correcting sign transposes to the inverse on the test sign. A residual packet test always has its own continued value by (5) of FA, even when it does not itself admit a high lift.

To see that (5) is read on the matrix of §4, there are no highest terms on the strict projection, and the last source's old output is precisely the reciprocity evaluation (11) of FA. Unit-pivot removal projects that output to the residual cokernel. Pairing with the residual packet row uses exactly the old identification of (3). More explicitly, after the extraction below $\Delta M=M(a)-M(0)$ is $O(\lambda^p)$ and on an explicitly continued weight-one column is $O(\lambda^{p+1})$. To the leading order in each column the change of the reduced matrix on our chosen old columns and paired packet rows is thus the residual old projection of that column of $\Delta M$. If the old columns have been altered by $\lambda$ times other columns, the corresponding change to (5) is exactly the change of the weight-one reading: multiplication by $\lambda$ adds that other residual value to the first correction with the indicated sign. This explains the need for the actual first lifts in §5.

### Removing the reverse term

Suppose the packet pairs are in many copies of fixed types with the same single-vector coupling in each copy, and the number of high nonpacket columns is bounded. By taking linear combinations of the last endpoint probes within each type, require the last reading to vanish on **all** of these columns, with their indicated weights. This costs at most $\dim M$ scalar conditions per column in each multiplicity space. Use actual linear combinations of disjoint path variations, available by summing their desired highest terms. Select mutually dual subspaces in the two halves of each repeated packet type for the inverse multiplicity pairing. They still have codimension bounded independently of the multiplicity. One may equally impose these zeros on every nonpacket column remaining after unit-pivot elimination, provided one uses weight zero on columns without a chosen high lift.

## 7. Exact control of direct terms

Suppose the residual packet columns are products of multiplicity spaces and $M$, and their complement after removing units and torsion has bounded dimension, in the sense independent of their multiplicities. Choose endpoint variations as above for each of many independent packet multiplicity directions. Realize each requested linear combination by repeating paths, with equal parameters on the required labels or with the indicated integer scalar multiple.

Apply fano-jet-words to all the raw outputs through the precision needed below, including $B(a)$ through grade $p-1$. Each family has a fixed old set during this extraction. Thus there is **no** dimension bound needed for the coordinates of degree below $2p+1$; they stay fixed identically. In particular $M(a),B(a)$ agree with their initial values modulo $\lambda^p$. On every weight-one column the stronger estimate for $M$ is agreement modulo $\lambda^{p+1}$. The leading cross entries at grades $p+w$ with packet rows are exactly the linear combinations (5) of the chosen parameters modulo three. The $\lambda^{p+1}$ estimate applies to the direct matrix prior to unit-pivot removal; shifting the lifted first correction by a positive-order combination of other columns preserves it, with the leading change already described.

At any precision through grade $j<2p$, all direct raw output changes are linear in the **integer** parameters after word extraction. Indeed $2j+1<2(2p+1)$, and the lifted map into the filtered abelian group is used. The changes of the fixed-row reduced matrix through these grades are likewise linear by §4. Consequently, by imposing a bounded-index condition on the integer parameters, one can require the entire **nonpacket square** of that matrix to stay fixed through grade $j$. This costs only bounded codimension on the reduced parameters by fano-jet-words §3. It is unnecessary to require the large packet square to stay fixed past grade $p-1$.

The leading cross form is compatible with arbitrary subsequent **fixed** integral congruence changes of the retained high and packet coordinates, provided the readings are those of the actual high lifting columns. In particular if the initial packet block is obtained by a Smith elimination, one can equally choose those columns before computing the path symbol. Their leading readings at the recording inertias are precisely the multiplicity combinations specified in §6.
