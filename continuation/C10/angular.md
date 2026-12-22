# C10. Separating additive extensions in the next lift

This gives a preparatory field lemma for C26/higher.md; the method of using auxiliary labelled blocks for this purpose is due to C26. It addresses the common additive field issue exhibited by C10/primary.md §10. It does not alone show that arithmetic local conditions can be preserved at every later step.

## 1. Setup

Let $L/k$ be the line field and $D\subset\mathbf P^1$ the finite simple scalar boundary as in C26/higher.md. Let $n\ge2$ and assume a length-$n$ class $x_n$ unramified off $D$ with the fixed first mark. Keep a rational base input $o$ off the boundary with a prescribed Selmer specialization. Use a coordinate with $o=\infty$ and all original boundary roots $\theta_i$ finite and nonzero. Write $d=\#D(\bar k)$, a multiple of three. Assume the action on the roots includes an orbit such that, for each $g\in G=\operatorname{Gal}(L/k)$, at least two roots in that orbit can be given a chosen label acted on by $g$, in the following sense. For a representative root with field $K$, label its conjugates by the embeddings of $KL$ over their own fields. Every restriction to $L$ of the given embeddings occurs over at least two distinct roots. This holds for the primary construction by the within-label block size, and persists in further pullbacks with sufficiently large blocks. All finite extensions of constants below can be taken disjoint from the originally specified finite Galois data by the moving lemma of splitcurve.md.

Put $A=M\chi^{n-1}$, the bottom coefficient of the length-$n$ lift. Choose a vector $m$ in the common underlying residual vector space with both upper eigen-coordinates nonzero. Its translates span the full five-dimensional space, since the two signs separate the two upper lines and the positive displacements then give the middle and the lower plane. The same is true after any global sign twist.

## 2. A preliminary deformation and one angular addition

Use splitcurve.md §7 with a finite Galois field containing the original boundary and $L$. Give every original orbit two disjoint transitive label sets, called $0$ and $1$, each a copy of the labels of its field $KL/K$. Make both ordered block sizes at least five, and preserve the full symmetric group inside each labelled block even over the fixed finite fields. The polynomial norm identity uses the product of the two norms. The starting primitive orbits can be chosen independently for as many assignments as needed. Denote the pulled-back roots by $\xi_j$, with preimage multiplicities counted separately. Each new field contains $L$, with the indicated old root and label.

Retain the pullback of $x_n$ and add a bottom-layer cocycle. At roots of label set zero assign inertia vector zero. On label set one assign a chosen vector $m$ at a representative label and all its translates under the action on $A\chi$. Write these vectors as $m_j$. The extra sign accounts for the Kummer inertia generator. Explicitly take the sum of corestrictions of $[1-t/\xi_j]m_j$ over one representative of each new orbit of type one, then multiply by $\lambda^{n-1}$. The sum of the residues on the geometric line is zero if the sizes of all type-one blocks are divisible by three, which we can ensure by tripling the initial assignments. Thus this is an allowed class on the punctured parameter line including infinity. It vanishes at $t=0$, the preimage of the prescribed base point, so the specialization there is unchanged.

At each new root $\xi_j$ let $d_j$ be the regularized boundary class of the modified length-$n$ lift in the notation of C26/higher.md §2. Its coefficient field $F_j=k(\xi_j)$ contains $L$ in the present notation, so $d_j$ is an additive character with values in the common five-dimensional space. We claim that for every nonzero linear form $a$ on this space, the scalar class $a d_j$ does **not** come from an additive character on $L(\theta_i)$, where $\theta_i$ is the corresponding old root. The claim includes both types of new orbits.

## 3. Inertia comparison

Use a large good prime split in all the fixed original data, including the original boundary fields and the line field, avoiding the ramification of the original regularized classes. Use the separated-cluster prescription of splitcurve.md §7 at a distinguished copy of this prime with $v(s)=1\bmod3$ sufficiently large. All old roots and conjugates of primitive inputs are distinct units in their respective sets. Thus each cluster has $d$ new roots, one per original point, with all differences within that cluster of valuation $v(s)$. Between clusters the differences are units.

At a root $j$ the angular contribution to the change of regularized class, restricted to this split place, is
$$
              \sum_{l\ne j}[1-\xi_j/\xi_l](m_l-m_j)
$$
up to the common sign and a term unramified at the chosen place. Indeed to remove the added inertia, change the old center lift by $\lambda^{n-2}$ times a lift of $m_j$ with the appropriate sign. Its differential at the bottom adds the opposite scalar Kummer multiple of $m_j$; the rest comes from the constant first-digit matrix, unramified at the chosen place. This is exactly the bottom-layer computation of primary.md (8)–(9). The pullback of the original regularized class is unramified there. It follows that the inertia reading of the full modified $d_j$ at this place equals, up to a common nonzero constant,
$$
                         \sum_{l\text{ in the cluster}}m_l ,
$$
since $d\equiv0\bmod3$.

Hold fixed the chosen label over $\theta_i$, including its type and embedding of $L$. Compare two independently assigned clusters with this same label there and differing only at another original root $\theta_{i'}$, where a zero label is replaced by a one label. Such pairs may be included for every required comparison. The two roots in question each belong to the same new arithmetic orbit by full within-block transitivity, so define two completions of $F_j$ over the **same** completion of $L(\theta_i)$. They are copies of that completion. The difference of inertia readings is precisely the new vector at $\theta_{i'}$ up to a common unit. The assumption on the old roots allows these differences to include five independent vectors, even with $i'\ne i$. Thus every nonzero $a$ gives at least one pair of different inertia readings for $a d_j$, proving the claim.

## 4. Consequences for extensions and further pullbacks

The field $F_j/L(\theta_i)$ of a single root with fixed label has no proper intermediate field by the full symmetric block group, and is non-Galois of degree at least five. In particular it has no additive subextension. Let $F'_j/F_j$ be the elementary abelian extension cut out by $d_j$. Then $F'_j/L(\theta_i)$ contains no nontrivial cyclic cubic extension of $L(\theta_i)$. Otherwise its restriction to $F_j$ is a nonzero additive character factoring through $d_j$, in contradiction with §3. This gives the desired separation from the old fields even though $F'_j/F_j$ itself is additive.

When killing $d_j$ in the next deformation use the labels $F'_j/F_j$. Again retain full symmetric within-block monodromy and block sizes at least five. Each new root extension over the assigned $F'_j$ has no additive subextension. Thus any additive character over $L(\theta_i)$ killed after these two successive operations must have vanished already. Indeed at the last step such a character would either vanish on $F'_j$ or cut out a cyclic cubic subextension over it.

For the extra degree-three pullback used to kill the projective-space term of C26/higher.md §3, one can likewise avoid introducing additive fields. In a coordinate with base point zero and infinity and zero off the boundary, use
$$
                             t=w^3+a w^2+b w .
$$
For general $a,b\in k$ this has a non-Galois cubic fibre above each boundary root, even after adjoining any fixed finite extensions to the respective root fields. Indeed over an algebraic closure of the constants, for fixed $a$ general and root $c\ne0$, the equation $w^3+a w^2+b w=c$ gives the degree-three rational map $b=c/w-w^2-a w$ whose finite branch points are generically simple with distinct values. At $a=0$ the three critical points satisfy $2w^3=-c$, giving pairwise different finite images. The geometric group is therefore $S_3$. Retain the group for the finitely many extensions simultaneously by Hilbert irreducibility with the same finite-cover argument as splitcurve.md §6. This degree-three map is unramified above the boundary and fixes zero. Its degree still annihilates the projective-space term. The non-Galois cubic fibres have no cyclic cubic subfields.

## 5. A second comparison at the deformation that splits $d_j$

Use a fresh split probe at the second deformation, where the modified regularized classes are killed. The following statement handles a potential error in passing an angular identity down through this step. In order to make the length indices transparent, rename the old lift $x_{n-1}$ and its chosen new lift $X_n$, with $n\ge3$. Thus the old boundary fields $K_i$ contain $L$ and each has a regularized homomorphism
$$
                 d_i:\Gamma_{K_i}\to M\chi^{n-2}
$$
of full image by §3. At the current deformation the label extension is exactly the elementary abelian field cut out by $d_i$. Write $a_j$ for the new roots above the old roots $\theta_i$ and $d^{\rm new}_j$ for the length-$n$ regularized classes. At each old root choose a **single transitive set of labels** corresponding to the splitting field of $d_i$. Include enough primitive orbits to realize all comparisons changing just one such label. Retain full within-block monodromy under the moving lemma. Each old arithmetic orbit therefore has one new arithmetic orbit above it.

At the probe the old data have good reduction with separated nonzero finite boundary coordinates, and all the old root and label fields are split. Take $v(s)$ positive, sufficiently large and prime to three. After the deformation every new root is rational over the distinguished local completion $K_v$. The roots in one cluster have pairwise distances of valuation $v(s)$ and all distances to other clusters are units. We allow one further degree-three pullback as in §6 below. We will compare two clusters with identical label choices except above one old root $\theta_b$; observe the regularized classes at the roots in these clusters over a **different** fixed root $\theta_a$. Then
$$
     \text{the differences in inertia readings of }d^{\rm new}_j
                        \text{ span } M .                         \tag{1}
$$
All comparisons can be made over the same old completion including the same label over $\theta_a$. The assertion applies to **any** global length-$n$ lift of the pulled-back class, with no prior arithmetic choice of its local representative.

### A local lift on the old line

Over $K_v$, before this deformation there exists a generic length-$n$ lift $Y_n$ on the old punctured line. Indeed $d_i$ vanishes at the probe by choice of the splitting fields, so the connecting obstruction has zero residues by C26/higher.md §§2–3. Its constant component is zero by evaluating at the old base input, since one may choose the probe away from ramification of that input and all its old data. Unramified cohomology through length $n-1$ lifts through length $n$ on a good twist by surjectivity of Frobenius coinvariants. The projective-space component restricts to zero on the old open line since a rational boundary point has degree one, and its Gysin image spans the entire projective-space summand. This proves existence over the local field; no global lift on the old line has been assumed.

On the pulled-back family adjust lifts by coboundaries to agree through the preceding length. Their difference through length $n$ is then a bottom class $\lambda^{n-1}Z$ with
$$
                Z=Z_0+\sum_j w_j[1-t/a_j],
                          \qquad \sum_j w_j=0                     \tag{2}
$$
in constant coefficients over the probe. Indeed all new roots are split, the coefficient module is trivial there and the field contains $\zeta$. Kummer theory on the rational function field gives this expression by taking valuations and excluding unauthorized branch points. An arbitrary bottom coboundary has no effect on the readings. We identify Tate twists locally by a single choice of $\zeta$.

### The meaning of the coefficients in (2)

Here it matters that the coefficient changes are dictated by the assignment, even if the global lift was obtained by a non-explicit existence proof. Regard a cocycle of length $l$ as an affine torsor with action
$$
                   m\longmapsto R(g)m+x_l(g)
$$
on the underlying length-$l$ module. Above an old boundary point the geometric inertia-fixed set of the length-$n-1$ torsor is nonempty because the inertia value is divisible by $\lambda$. It is a torsor under its linear inertia invariants $\lambda^{n-2}M_{n-1}$, identified with $M\chi^{n-2}$, and the arithmetic action on this torsor is exactly the regularized cocycle $d_i$, by subtracting an inertia-fixed origin. This description is intrinsic: equivalently take the inertia-invariant fibre of the finite étale torsor over the punctured local disk. The unramified pullback in the curve direction identifies it with the corresponding fibre at every point above that boundary point.

The fixed set for a length-$n$ lift reduces to **one point** of that old fixed torsor: its translation space $\lambda^{n-1}M_n$ dies on reduction. Thus a global lift selects points on those old torsors equivariantly at the new roots. Above each fixed old geometric root the new roots are partitioned by their splitting-field labels. The selected points are constant within each label block, since the within-block action is transitive even over the splitting field of the old torsor. On the labels themselves the old Galois action is the regular action of $\operatorname{im}d_i$, which acts by translations on the old fixed torsor. An equivariant assignment therefore carries a change of label by $\delta$ to a change of point by $\delta$. The local lift $Y_n$ on the old line selects a single point independent of that change. The difference of these two selected points is precisely $w_j$ in (2), up to one common unit: evaluate the two cocycles on geometric inertia, subtract and divide by $1-\zeta$ to obtain the difference of inertia-fixed origins modulo $\lambda^{n-1}$. The scalar zeros are all simple, so this unit can be kept the same at every root. Consequently a change in the assignment at a single old point changes exactly its one $w_j$ in that cluster, by an arbitrary vector, when compared to a cluster with the other assignments held fixed.

### Reading the new regularized classes

The regularized class of the pullback of $Y_n$ at a fixed old root has the same inertia reading at every copy of that root. The constant term $Z_0$ likewise contributes equally. In regularizing (2) the extra contribution at $a_j$ is, up to fixed signs,
$$
       \sum_{l\ne j}(w_l-w_j)[1-a_j/a_l]
$$
and a base first-digit matrix applied to $w_j$, exactly as in §3. At the old root being observed, $w_j$ is unchanged between the two clusters, and each cluster size is divisible by three. The difference of inertia readings is therefore $v(s)$ times the change in the one other coefficient. This proves (1).

## 6. Keeping this probe through the projective-space correction

Use the non-Galois cubic variant in §4, allowing an arbitrary nonzero leading scalar. Locally at the new probe choose it arbitrarily near
$$
                         t=\varpi^{-3N} w(w-1)(w-a),
$$
where $N>0$, $a,1-a$ units and $\varpi$ a uniformizer. This fixes the new base input zero. Every root on the previous parameter line is then a unit; it has three simple rational preimages by Hensel near $0,1,a$. Within any one of these three inverse branches the valuations of differences increase by exactly $3N$, and between the branches the differences are units. This follows from the unit derivative of $w(w-1)(w-a)$ in each disk. Each preimage near zero has valuation $3N$; all the others are units. Thus the valuations of the expressions $1-a_j/a_l$ used in (2) are unchanged modulo three on each copy, and zero modulo three between the copies. The full lift still selects one point per old label because the extra cubic is transitive over each new root field and the old torsor is already split there. The comparison (1) thus persists on any one copy. Hilbert irreducibility with approximation gives this cubic together with the field conclusions of §4. In taking (2) one can compare directly to the pullback of the local lift on the original line, so no global length-$n$ lift on the intermediate line is needed.

## 7. Eliminating a possible residual term in a descent of angular tests

Here is a precise consequence useful in C26's higher ray calculation. Suppose a family of linear test coefficients $\ell_j$, in a constant twist of $M$, is equivariant for the absolute Galois action on the new roots. On restriction to each old field containing $L$, all the labels of that old root give the same $\ell_j$, since they are conjugate over that field and the linear action is then trivial. For the linear angular expression
$$
     \rho_{\ell,j}= B\ell_j+
              \sum_{l\ne j}(\ell_l-\ell_j)[1-a_j/a_l]
$$
at the probe, the two inertia readings in (1) consequently agree. The same conclusion holds under transposition or a fixed common sign convention for this expression, and for matrices of such readings. Suppose a comparison on the current root fields gives an identity
$$
                   \rho_{\ell,j}-\nu=P_j d^{\rm new}_j ,
$$
where $\nu$ is pulled back from the old field and the linear operator $P_j$ is unchanged over the two completions of the same root field being compared. Then $P_j=0$: in (1) the other label can be varied through every vector while the left inertia readings coincide. This statement uses a full labelled probe in the immediately preceding lift. The length-two initial lift, where the translating group is only the original Heisenberg group, needs a separate argument.
