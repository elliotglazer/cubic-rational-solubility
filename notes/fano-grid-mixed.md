# Pairing a single moving class by two fresh blocks

Research draft, 21 December 2026. This extends [fano-grid-middle.md](fano-grid-middle.md) to the elementary repeated-coordinate group
$$
                   U=\mathrm{Rep}=\langle e_1,e_2+e_3\rangle
$$
with independent cyclotomic sign. All geometric, finiteness and interpolation assumptions are as in that note. In particular assume the first digits preserve $Z$, the induced algebra on $E$ is $\operatorname{End}(E)$ and the second digit $w$ is nonzero on $G_L$. The letter $w$ below, without an argument, also denotes a particular middle vector. The two uses are distinguished explicitly.

The problem is that the common gauge marker sees a nontorsion mobile class in this case. Moving a twist then changes the class itself. I use a mixed difference of two separate changes instead of treating that class as a fixed cocycle.

## 1. Setup and the extra class

Use the notation of fano-grid-middle §§1–4. There is just one available axis. Include a negative-sign ramified prime over $e_1$ in the initial inert preparation. The primary now consists of the diagonal inflations for Rep, modulo scalars, and $\eta$ has zero row on these by fano-grid. The opposite torsion $T$ now has dimension two, with one-dimensional intersection $T_Z$ with $B_Z$. The second invariant direction is $U^\perp$ in the middle. Both torsion Kummers take values in the lower hyperplane, by stability of the line and adjunction. Arrange opposite parity for $\dim A$ and $\dim B/T$ as before.

The partial-lift computation with $N/Z$ is unchanged. The old bound for $\dim(R/T_Z)$ from common inert pairs is still valid. In particular we can start with
$$
            \dim B_H\ \ge\ 2\dim(R/T_Z)+6 .                    \tag{1}
$$
This uses the nonzero second digit on $G_L$ in precisely the same way as in fano-grid-middle §3. The same argument below works starting from (1) without that assumption.

On both grades the algebra (6) of fano-grid-middle is still available. In proving this, a single nonisotropic rotation and arbitrary middle matrices suffice. Consequently the middle growth, projection bookkeeping through $D=N/Z$ and all zero-output preparations work unchanged. Use unit growths to make $\dim A$ odd and $\dim(B/T)$ even with sufficient primary mobile partners.

Use $R_0$ at the chosen old axis as in fano-grid-middle §5, and write
$$
          K=\{x\in B:\widehat R_h x\in Z\text{ for every }h\}.
$$
Then
$$
              B_Z+T\ \subseteq\ K\ \subseteq\ B_L,\qquad
              \dim K/(B_Z+T)\le 1 .                            \tag{2}
$$
Indeed $R_0$ in the opposite grade has zero top component on the entire local space. The defining condition for $K$ implies the restriction of its top to the splitting field is zero. Hence the top class is zero by the independent sign. On $K$ the map $R_0$ projected to $E$ has image in $e_1^\perp$. Its kernel on $K$ is exactly $B_Z$: if it vanishes, then all actual readings modulo $Z$ vanish, so the restriction of that projected class is zero, and the independent sign again gives vanishing. The torsion accounts for $U^\perp\subset e_1^\perp$, leaving at most one dimension.

Choose representatives of $B/T$ as a direct sum
$$
                        R_Z\oplus Y\oplus X,
$$
where $R_Z$ represents $B_Z/T_Z$, $Y$ is a lift of $B/K$ and $X$ is either zero or a line representing the extra quotient in (2). Make their $R_0$ bottom readings zero by subtracting the bottom torsion. If $X\ne0$ choose its generator $x$ so that $R_0(x)=w$ with $w\in e_1^\perp$ and $v\cdot w\ne0$ for some $v\in U$. The addition of multiples of $U^\perp$ is immaterial.

The adjusted middle and top readings span the dual of $Y$, by definition of $K$. Subtract the middle readings of $R_0$ on $Y$ by the pure middle markers of fano-grid-middle. Thus the gauge on the entire opposite local space has image in $Z^\perp$, kills $R_Z$ and $Y$ on global representatives, and takes $x$ to $w$. On the entire primary local space it is zero. We have the same pure primary middle markers and scalar opposite markers as in fano-grid-middle, and arbitrary opposite middle markers on $Y$. When using marker differences to remove a common gauge, pure primary markers are zero on the entire opposite local space. Take enough independent designated marker blocks, including the three copies for the gauge inertia product $\delta_0$. The first digit of $\delta_0$ is the identity. All these statements refer to actual readings after the preparation of fano-higher §2.2.

## 2. Setting the fixed submatrix

The terminal neutral calculation of fano-higher §5 applies with a small change. Use the same product of commutators, with the following restriction on terms of the first type $[g,\delta]$: the marker $\delta$ is a pure primary middle marker, formed as a difference so that it reads zero on the entire opposite local space. In the positive grade it takes only middle values on the entire old local space. These are the only commutators with a nonzero row $C$ on the scalar restriction space. The other commutators are between marker inertias.

Here are the details of the change in the proof of neutrality. Write $P_i,R_i,Z_i$ for the marker preparation equations as there, and $B_i,C_i$ for the gauge and difference selectors, not for Selmer groups. Before the additional correction the composed selectors satisfy, on the **whole** original local space,
$$
 \begin{split}
 B_+P_+^{-1}R_+&=0,\qquad \operatorname{im}(B_-P_-^{-1}R_-)\subset Z^\perp,\\
 C_-P_-^{-1}R_-&=0,\qquad \operatorname{im}(C_+P_+^{-1}R_+)\subset Z .
 \end{split}                                                     \tag{3}
$$
The last inclusion is the action of a rotation difference on the middle. Arrange
$$
      B_iP_i^{-1}B_{-i}^\dagger=B_iP_i^{-1}C_{-i}^\dagger
      =C_iP_i^{-1}B_{-i}^\dagger=C_iP_i^{-1}C_{-i}^\dagger=0 .
$$
The first equality comes from the three gauge copies, and the next two from disjointness. For the last one use three identical copies of each designated difference reader with coefficients $1,1,-1$. They have the same total reading and zero self contraction, and separate designated blocks have zero mutual contractions. The input and output spaces are unchanged by the copies since they are zero-output operations.

Apply the rank-two correction (9) of fano-higher §5. Applying the two row selectors to the corrected preparation equation recovers exactly their old composed values evaluated at the midpoint input, since all four contractions vanish. Applying $Z_iP_i^{-1}$ now gives zero output: the products of composed maps cancel separately by (3) and duality, using $Z\perp Z^\perp$. Thus the midpoint input equals the old input and the corrected residue array is uniquely determined. In particular dimensions are preserved. The extra opposite class need not keep its cocycle. Every primary representative, every member of $R_Z$ and $Y$, and all inflations do keep theirs, since the Frobenius words have zero reading on them and so do the gauge and the identity. On the extra opposite class the old designated gauge readings remain unchanged by the vanishing contractions. Designate separate, unused opposite scalar markers for later use; their differences also have unchanged values by disjointness. The same reasoning applies to any chosen lifts of those representatives to the old actual Selmer groups.

Use this single operation to prescribe the desired primary matrix as in fano-grid-middle §6. The injectivity test on primary inflations now uses a basis of $U$ in the formula $\sum (Xv)\cdot m_v$, with the sole constraint $\sum v\cdot m_v=0$. Its annihilator is exactly the scalar multiples of inclusion $U\hookrightarrow E$, so the same prescription is valid. Simultaneously the fixed opposite representatives $R_Z,Y$ retain the same freedoms as in fano-grid-middle: scalar changes $W(u,b_H)$ on $R_Z\times Y$ and arbitrary alternating changes on $Y\times Y$. The first-type words do not affect this opposite submatrix as their markers have zero opposite readings.

If $X=0$ there is nothing further to prove, by the completion argument there. Suppose $X$ is a line. On $R_Z\oplus Y$ let $Y_L$ be the kernel of the top reading in $Y$, and put
$$
           R_0^*=\{b\in R_Z:C_B(b,R_Z+Y_L)=0\}.
$$
Then $\dim R_0^*\le\dim(R/T_Z)+1$ since only the one extra row has been omitted when testing against the lower part. Compute this **before** the last neutral operation, after the preparation. The right-hand bound in (1) still holds there by the simultaneous $D$ argument. Use the scalar adjustment $W$ to pair $R_0^*$ injectively against a set of independent top directions disjoint from it, by (1) as in fano-grid-middle §7. Thus the bottom rows are injective against $R_Z+Y$.

There remains a vector $y_0$ in $R_Z+Y$ with nonzero top class which is orthogonal to all of $R_Z$. Indeed the space of possible top classes has dimension $\dim B_H$, and killing the functionals on $R_0^*$ leaves a nonzero choice. The remaining bottom pairings can be made zero by adding a vector of $R_Z+Y_L$ by the defining annihilator property. By the free $Y$-pairing make $y_0$ orthogonal to the entire fixed block. Its image modulo $R_Z$ is nonzero. On the quotient by $y_0$ the injective bottom block completes to a nonsingular alternating form by fano-grid-middle §7, since that quotient is even-dimensional. Thus on the fixed opposite representatives the radical is exactly $\langle y_0\rangle$. All these changes are made with a single terminal word and only designated fixed representatives are used to compute their effects.

It now suffices to make the entry of the one moving class against $y_0$ nonzero, leaving the whole fixed submatrix unchanged. Rename the present moving representative $x$ and the present fixed vector $y=y_0$. They have gauge readings $w,0$, respectively. Choose a product $\delta_y$ of reserved scalar marker differences whose reading on the top of $y$ is nonzero. Such a product exists by the scalar injection in fano-grid-middle §5. In particular the top class of $y$ remains nonzero. Up to this point we have made no use of what the entry against $x$ actually is.

## 3. A family of disjoint neutral blocks

Call all places and classes used so far old. Enlarge the old set for the scalar localizations and the cochain primitives of the fixed pairings. For every new physical vertex use the same type $b$ reading the product $\delta_0$ on the old scalar characters over $L$. In old local coordinates it is the linear combination of unramified columns at the already designated gauge sites. Thus $f_b=1$. Require the new Frobenius to act exactly as $\delta_0$ on all the old finite data, including the old cup primitives of the fixed classes. This is compatible with the selected type.

Use a disjoint block with $2r$ actual vertices, $r$ sufficiently large and divisible by three. All have this type. The required matrix $P^0$ on regular coefficients is zero on the diagonal part of $r$ pairs, with no couplings to the antidiagonal part. This is realizable despite the unknown self blocks. One may divide the pairs into several subtypes before the selection and use a common self color within each subtype as in fano-interpolation §5. Each subtype uses its own large field-degree padding on antidiagonals, and only the total count needs to be divisible by three. Use minus the chosen self representative as within-pair block. The diagonal part is then zero. On the antidiagonal choose the same self representative twice plus the matrix $T_r\otimes 1$ of that section. Allow scalar adjustment in the self representative and its compensating within-pair block for the diagonal of $T_r$. Its off-diagonal entries couple only the antidiagonal coordinates. All choices satisfy the signed-adjoint rule and kill the required global gauge vector. The actual scalar self part is automatic. After adding the identity first digit, the diagonal system is the identity and the antidiagonal system is invertible by the field-degree argument. Copies of a given input have equal residues in every position, with value exactly the reading at $\delta_0$. The total old output is zero since $3\mid 2r$. This is a direct calculation, independent of the earlier preparation matrices. For different blocks take every cross block zero; this makes all scalar sources of one block literally trivial at the other blocks. Here the centered and raw cross blocks agree because the single old type is unramified in its supporting old coordinates and its pairings with its translates vanish.

Let $\xi_i$ be the sum of the scalar sources of block $i$ over $L$, with values in $\mu_3$ and valuation one at the distinguished prime over each site. Its old localizations are zero by the multiplicity. Write
$$
       \kappa_i=\operatorname{cor}_{L/k}\xi_i,\qquad
       \Xi_i=\operatorname{cor}_{L/k}(\xi_i\otimes w).
$$
Here the coefficient on $\Xi_i$ is $M\chi$ and $w$ has been read in $E\subset M$. The scalar multiplier of this block is $\kappa_i$. All fixed representatives continue literally. The additional one continues as $x+\Xi_i$ by the residue computation above, and with several selected blocks it continues as $x+\sum\Xi_i$. The $\Xi_i$ have zero old localizations and vanish at every other block. At old sites one can choose cochains for their local trivializations additively. At a site of the block the full fixed submatrix has literal cocycle value zero. All its pairings are unchanged by any selection of blocks: their variation is the sum of identical old primitive readings over $2r$ sites. Torsion continues as new torsion, so independence can be read either via the old-coordinate isomorphism or via the original base site and the continued middle readings.

## 4. The mixed difference

Let $P_i$ be a scalar cochain on $G_k$ with
$$
                      dP_i=\beta(y\cup\Xi_i).
$$
It exists since the cup is locally zero: $\Xi_i$ is locally trivial on the old set, $y$ is trivial at the active sites, and all other sites are unramified. Use injectivity after restriction of index two and the Brauer invariant theorem. The cochain can be chosen unramified outside the old set and block $i$ by enlarging the old set first to kill the strict scalar dual as in fano-grid-neighbor §4b. Let $E_I$ be the primary opposite entry with first argument $y$ and second argument $x+\sum_{i\in I}\Xi_i$ at the corresponding twist. With a common nonzero unit the mixed difference is
$$
 E_{\{i,j\}}-E_{\{i\}}-E_{\{j\}}+E_\varnothing
     =\sum_{q\in i}P_j(F_q)+\sum_{q\in j}P_i(F_q).                \tag{10}
$$

To see this take the finite cochain formula with a fixed lift of $y$ in the length-two module. Its differential changes by the scalar twist cupped with $y$. At all protected sites transport the original local lift under the local scalar identifications, and at every moved site use zero since $y$ vanishes there. The mixed differential paired with the second argument is the sum of $\kappa_i\cup\beta(y\cup\Xi_j)$ and its interchange. A primitive is $-\kappa_i\cup P_j-\kappa_j\cup P_i$. At the active sites the mixed local terms apart from that primitive vanish, giving (10).

For clarity, the old-site cancellation does not require literal triviality of the twisting cocycles. If at an old place $\kappa_i=dB_i$, the local lift of $y$ changes by $B_i y$ in the lower layer, since its differential then changes by $\kappa_i\cup y$. This is exactly the transported lift under the scalar identification. The mixed primitive $-\kappa_i\cup P_j$ and the corresponding local comparison term $-B_i\cup\beta(y\cup\Xi_j)$ sum to the coboundary $-d(B_i\cup P_j)$. The other order is identical. At the active sites the shift in the local lift is zero as $y$ vanishes. At remaining places one can take all terms unramified. One may justify the last assertion either on a fixed Galois group unramified outside the old and active sets, using the vanishing of degree three there after including the places over three, or by observing that the mixed primitive is the explicit cochain above and the linear terms cancel.

## 5. Reciprocity reduces (10) to a one-sided reading

For each $g\in G=\operatorname{Gal}(L/k)$, put $c_g=\beta(y,gw)$ on $G_L$, with $g$ acting on the untwisted coefficient $M$. It has values in $\mu_3$. Let $P_{i,g}$ over $L$ have differential $c_g\cup\xi_i$, with trivial scalar values. The same local proof and old enlargement give existence and the specified ramification. Under restriction to $L$ the differential of $P_j$ is $\sum_g c_g\cup g\xi_j$ by restriction of corestriction. These equations are literal on $G_L$ since it acts trivially on the residual modules.

Global reciprocity over $L$ gives
$$
      \sum_{q\in i}P_j(F_q)
              =-\sum_{q\in j}\sum_g (g^{-1}P_{i,g})(F_q).
$$
In this formula cochains and Frobenius elements are evaluated over the distinguished sites; use a fixed lift of each $g$ for the transport. Indeed for scalar cochains $a,b,c$ with lifts $dP_{cb}=c\cup b$ and $dP_{ca}=c\cup a$ the signed cocycle is
$$
    a\cup P_{cb}+b\cup P_{ca}
            -(ac)\cup b-(bc)\cup a-c\cup(ab).
$$
Parentheses denote pointwise products. It is closed by the product differential of degree-one scalar cocycles. Apply this with $a=\xi_i$, $b=g\xi_j$, $c=c_g$, summing and using $P_j$ in the first term for the total primitive. At the indicated sites of $i,j$ the $c_g$ needed there are zero, and the other block source vanishes. At old sites the block sources vanish literally upstairs, and all remaining sites are unramified. Thus the only contributions are the two sums above; transport preserves the local invariant. In the sums at a distinguished lift all primitive readings use the common normalized residue convention.

Consequently (10) is read at the later block $j$ on a cochain
$$
             Q_i=P_i|_{G_L}-\sum_g g^{-1}P_{i,g},\qquad
             dQ_i=\beta\big(y\cup(\Xi_i-\kappa_i w)\big)|_{G_L}.
                                                                    \tag{11}
$$
In deriving its differential, $g^{-1}c_g=c_1$ because $y$ is a global cocycle and its restriction is equivariant. Everything on the right is determined before selecting the later block. The difference $\Xi_i-\kappa_i w$ on $G_L$ takes values in the bottom since each of the rotations changes $w$ only by a multiple of $z$.

Here is an independent change to a single reading of (11). Take $\tau_i$ normalized inertia at a distinguished physical vertex of the earlier block, take an absolute lift $\sigma$ of a positive-sign rotation $v$ with $v\cdot w\ne0$, and use the reserved inertia product $\delta_y$ from §2. Multiply the proposed Frobenius by a power of
$$
                      [[\sigma,\tau_i],\delta_y].
$$
The inner commutator lies in $G_L$. On it $y$ reads zero since $y(\tau_i)=0$. The scalar $\kappa_i$ also reads zero, whereas $\Xi_i$ reads $(r_v-1)w=-(v\cdot w)z$. The top reading of $y$ on $\delta_y$ is nonzero. Therefore (11) reads a nonzero scalar on the outer commutator, by comparing the two orders of the factors in the definition of the differential. Both arguments are additive on $G_L$, so the outer commutator changes none of their values, and the reading at the proposed Frobenius changes by precisely this scalar. The word fixes all old fields unramified at the earlier site, all scalar characters on $G_L$, and all other earlier cochain fields in (11) unramified at that site. Thus every earlier mixed entry can be prescribed independently by Chebotarev. This is where the distinction between the two terms of (10) is essential: the single reading from one order need not by itself equal the mixed change.

## 6. Choosing two blocks

Take a large array of blocks and prescribe the mixed scalar for every pair. A new block may be selected after fixing all earlier ones. Its vertices can be selected to have arbitrary readings on the finitely many earlier $Q_i$, while keeping all raw scalar cross blocks to the earlier selected blocks zero. Indeed one first prescribes the raw scalar readings and old data as in fano-interpolation §3, then adjusts the $Q_i$ by the commutators just proved, which are invisible on all those scalar characters. Further vertices within the block permit the same selection; the $Q_i$ fields have no ramification at the new vertices, so the earlier new-vertex sources retain their independent inertia readings.

To avoid any assumption of independence from the self colors, take two subtypes. The first has zero vector of readings on all earlier $Q_i$ and $r_0\equiv1\bmod3$ pairs. The second has the required vector of mixed readings and $r_1\equiv2\bmod3$ pairs. Their combined number of pairs is divisible by three, and $2r_1\equiv1\bmod3$ supplies exactly the desired total. Both counts can be arbitrarily large. Apply the color argument of fano-interpolation §5 separately on the two subtypes, with the cross patterns between them also prescribed. Equivalently select the first subtype, then fill a large supply for the second with all its cross entries to the first prescribed as zero, and make the second selection. The same shape from §3 works despite the two possibly different common self colors. This proves the claimed freedom of the mixed scalar for every pair.

If the original fixed-radical partner $y$ already pairs nontrivially with $x$, no such blocks are needed. Otherwise use a block with $E_{\{i\}}\ne0$ if any occurs. If none does, prescribe at least one pair with nonzero mixed difference. Equation (10) now says that this pair gives $E_{\{i,j\}}\ne0$. In fact just two blocks with mixed value one suffice. Every indicated choice leaves the fixed matrix unchanged, and the moving representative survives as the only remaining partner of $y$ by the exact dimension calculations. This proves opposite radical exactly $T$. The primary radical is still the line generated by $\eta$, since its fixed matrix was unchanged. The parity conclusion of fano-grid-middle §7 therefore applies.

The argument so far uses just one additional moving direction. Here is its extension when a moving top direction is present.

## 7. Several moving directions, including the sum-zero rotation plane

Take $U=\{v:\sum v_j=0\}$, still with independent cyclotomic sign. Retain the two digit hypotheses of §1. There is no axis available, so use an inert identity-line scalar inertia for $R_0$. This keeps $R_{0+}=0$ on the entire local space. Its opposite reading can now have a top component.

First address the initial marked row. After cutting to inflations there are at most four positive directions, and at most one entry of the marked row is not covered by fano-grid §§3–4. If present make that entry zero by the commutator switch in the last paragraph of §4 there. The split support preserves all the inflations. Cut any new primary mobile coordinates away using further inert identity-line pairs: prescribe inverse elements in the old ray **and the finite cochain fields** for the marked row. The readings on inverse Frobenii cancel since the two cocycles vanish on the kernel of the line action. The same statement follows by the twist comparison on an inert site, where the local scalar invariant of the primitive is the valuation times its unramified scalar reading. The extra parity element may be taken to be a negative involution even on the old relevant data: lift a negative involution of the line/sign group into a finite quotient consisting of the indicated elementary three-extensions and take the three-primary part out by an odd power. Equivalently for a reading on the line kernel, it suffices to cube a negative lift, since the value there is additive. This gives zero primitive reading and zero ray obstruction. Use inverse pairs in the subsequent common-Frobenius step as well. The middle growth and preparation preserve all these entries, as in fano-grid-middle.

The argument for (2) now gives
$$
        \dim K/(B_Z+T)\le \dim E-\dim U^\perp=2 .
$$
Indeed if the adjusted readings vanish modulo $Z$, then over $G_L$ the projected class reads $f_g\overline{w}$ with $\overline{w}=R_0(x)\bmod Z$. Equivariance, using the original scalar base inertia where $f$ is the identity, forces $\overline{w}$ to be fixed by $U$ on $M/Z$. This fixed space is precisely $E$, so the top is still zero on $K$ and $K\subset B_L$. The kernel of the reading on the middle is $B_Z$ as before. The second torsion direction still accounts for $U^\perp$.

Choose the lift of $B/K$ inside the hyperplane of top inertia reading zero, **except** for one additional distinguished vector when that functional is nonzero. Put the distinguished vector into the moving part $X$, keeping the name $Y$ for the rest of the lifted complement. The functional factors through $B_H$, since it is evaluation on the scalar top class. Thus $Y$ has top image of codimension at most one in $B_H$. That image consists of classes whose scalar reading at the base inertia $R_0$ is zero, so it does not contain $a$. Choose the gauge by subtracting the middle readings on the entire lift of $B/K$. This is possible even on the distinguished vector since it is outside $K$. Normalize bottom readings by the torsion. The moving gauge vectors are now at most two independent middle vectors modulo $U^\perp$ and possibly the single vector $h$ in the top. Gauge readings on the fixed representatives $R_Z,Y$ and the primary are zero. As before, adjusted scalar markers read arbitrary common functionals on the scalar representatives $R_Z$ and the top images of $Y$. Opposite middle markers read arbitrary functions on $Y$.

One modification is needed in (3). The gauge may have arbitrary opposite top, so enforce
$$
                       C_+P_+^{-1}R_+=0                            \tag{12}
$$
on the entire old local space. For each primary mobile functional choose a single extension $\ell$ on the local space through the combined adjusted top and middle readings. Use that *same extension* times each vector $m_v$ of the required tuple. It is available by (6) of fano-grid-middle. Then the composition is identically zero by $\sum v\cdot m_v=0$, rather than merely bottom-valued. The other three maps in (3) still have the required vanishings except that the opposite gauge can be arbitrary. The proof of neutrality now works because both composed difference selectors vanish. More explicitly all four self or mutual selector contractions are zero by replication and disjointness. The correction hence gives zero old output on both sides by (12), its counterpart, and duality; the gauge values are unchanged. The same calculation now permits a top moving representative. All claims about the literal continuation and pairing freedom of the *fixed* representatives still apply.


Put $d=\dim X\le3$. Increase the additive allowance in (1) from six to twelve using further common pairs. In testing $R_0^*$ as in §2 one has discarded at most two nontorsion lower rows, so its dimension is at most $\dim(R/T_Z)+2$. The available top image has codimension at most one. The same scalar changes therefore make the bottom injective on $R_Z+Y$, leaving at least $d$ independent top classes in the kernel of the conditions from $R_0^*$. Correct each by a vector of $R_Z+Y_L$ to kill all bottom pairings. Use the arbitrary $Y$-pairing to make these $d$ vectors $y_1,\ldots,y_d$ exactly the radical of the fixed opposite block. Indeed quotienting by them gives an even-dimensional space with the inherited bottom injection and a free alternating choice off the bottom. The primary and opposite fixed blocks can again all be set in the same terminal selection. The readings of the gauge on the $d$ moving representatives and of the $d$ reserved top markers on the $y_j$ remain as prescribed. If $d=0$ the argument is complete.

For $d>0$ use the blocks of §§3–6 with all $d^2$ moving-by-fixed entries at once. The moving classes continue by the identical formula with their respective gauge vectors in place of $w$, including $w=h$. Neither (10) nor the reciprocity proof of (11) required the moving vector to lie in the lower hyperplane. For $h$ the final statement after (11) changes: the difference $\Xi_i-\kappa_i h$ is now lower-hyperplane-valued, not necessarily bottom-valued. Its value on $[\sigma,\tau_i]$ is still exactly $(r_v-1)h=-v-(v\cdot v)z$.

The mixed readings on the $d$ columns can be adjusted independently by choosing the product of reserved inertias $\delta_y$ with the selected top row of evaluations on the $y_j$. These top evaluations are independent by their construction. For a middle moving row $w$ the variation is a common nonzero multiple of the selected top evaluation times $v\cdot w$. For the top moving row $h$ there is also dependence on the middle reading of the marker. Take the product of the two outer commutators for $v,-v$ with the same marker. All middle-row variations and the dependence on the middle reading cancel, leaving the factor $-2(v\cdot v)$ times the selected top reading, up to the fixed sign. There is a nonisotropic $v$ in $U$, for example $e_1-e_2$. Thus the top row alone can be adjusted. The linear functionals $v\mapsto v\cdot w$ for the middle rows are independent by their independence modulo $U^\perp$. After compensating any top change, the middle rows therefore also vary arbitrarily. As in §5, the commutator readings add because both arguments of the primitive's differential vanish on each outer word.

This gives an arbitrary matrix of mixed differences for every unordered pair of blocks. To allow for the unknown individual changes, choose finitely many blocks with the following edge coloring, by $d$ by $d$ matrices. Every subset of size at least $n/3^{d^2}$ of the $n$ blocks must contain an edge of every color. Such a coloring exists for large $n$: independently uniform colors fail on any one subset and color with probability at most $\exp(-c_d n^2)$, while there are at most $3^{d^2}2^n$ tests. Prescribe these edge colors as mixed differences by the chronological construction of §6. The individual matrices $E_{\{i\}}$ are unknown, but some matrix $P$ occurs at least $n/3^{d^2}$ times. In that subset select an edge of color $1_d-2P+E_\varnothing$, writing $1_d$ for the identity matrix. By (10) the resulting two-block matrix is the identity. The moving rows now pair perfectly with the radical of the fixed submatrix, regardless of any pairing among the moving rows themselves. This proves the desired opposite radical and hence the Kummer conclusion for the sum-zero group.

The proof still assumes the stated algebra on the middle and a moving second digit or the corresponding dimension bound. It does not address a nontrivial line action of the negative sign.
