# C12. All three independent third readings and their iteration

Continue [split.md](split.md) in the invariant-line case $\epsilon=+1,\delta=-1,G=b,V=0$, assuming $b,\psi,\gamma$ independent, $c,\tau$ independent modulo the preseed data and a compatible mixed second Selmer $N_2$. Assume the projector $P=P_w$ commutes through length three as in (215). We give the missing third reading of [C25/projective-reading.md](../C25/projective-reading.md), supplementing (149), (151). The construction of the single transitive boundary uses the geometric and field-choice inputs of split.md, in particular the full symmetric blocks and the separated comparisons there. No prime-value conjecture or finiteness of Sha is needed for this note.

## 1. The elliptic bottom difference

Use the nodal parameter with one degree-nine boundary of [oneprime.md](oneprime.md) §1. In this note the **old** roots are these nine, and the first labelled roots are those of the deformation in split.md §1. At a first labelled root $i$ let $g_i$ be its label as there. Put
$$
      b_i=b(g_i),\qquad p_i=\psi(g_i),\qquad \sigma_i=\chi(g_i).
$$
Both additive characters on the signed group are extended by zero on the involution. An old root fixes $b_i$ but permits every $p_i$ at either sign: its compositum with $K$ is $K(b,c)$ by the degree-nine construction. The values $b_i$ over the nine old roots cover all three possibilities, each three times, by the regular action over $K$. We can include any additional additive labels independent modulo $b,\psi,c$ in $F_0$ and then use $F=F_0(N_t)$. Throughout, $F_0$ contains the first digits and $c$, omitting $\tau$.

Write $\xi=\kappa\sum_i u_i$ for the scalar change as in (156). Define permutation sums
$$
   S_b=\kappa\sum_i b_i u_i,\quad
   S_p=\kappa\sum_i p_i u_i,\quad
   S_{bp}=\kappa\sum_i b_i p_i u_i .
$$
On the positive group with the inhomogeneous differential,
$$
 d S_b=-b\cup\xi,\quad d S_p=-\psi\cup\xi,\quad
 d S_{bp}=-b\cup S_p-\psi\cup S_b-(b\psi)\cup\xi,                   \tag{263}
$$
where adjacent scalar functions denote pointwise products. These follow by the permutation rule in split.md §2. At infinity the sums of all three sets of weights vanish modulo three. This follows by summing over the regular label set with common multiplicities and using the independence of $b,\psi$.

Take the two actual elliptic Kummers on the original nodal line with first labels $c-b,c+b$, with the compatible divisions at the input. Write $A=(A_+,A_-,A_e,A_r,A_t)$ for the change of the five bottoms relative to the input, after pullback to the first labelled line and using (156) for the mixed part. The change of second representatives is $\lambda A$ and the uppers are fixed. Then
$$
 A_r=\xi\psi-S_p,\quad A_t=0,\quad A_++A_-+A_e=0,\qquad
                 A_+-A_-=\xi b-S_b+s\xi                            \tag{264}
$$
for some $s\in\mathbf F_3$.

Only the last assertion needs proof. On the original nodal line use the same formula for $S_b$, with one weight per old root equal to its $b_i$, and choose normalized cube roots specializing to one at the input. This sum pulls back to the displayed $S_b$ since the common denominator contributes the sum of the nine weights, which is zero modulo three. Equivalently, choose the roots of each pullback product by multiplying those of the new factors and dividing by the root of the common denominator, with all choices normalized at zero. The permutation convention is then compatible. On the original line the difference of elliptic bottoms has differential $-\xi\cup b$ because the upper difference is $b$. The same holds for $\xi b-S_b$ by (263). Their difference is an additive character unramified off the nine roots including at infinity, and zero at the input. For the actual elliptic classes this follows from the proper sections and finite étale division over the punctured line, as in extended.md §1. For the explicit expression it follows from the weight sum. By Kummer theory on the rational line the character is a scalar multiple of $\xi$: the nine valuations modulo three are equal by transitivity over $K$, and after subtracting that multiple of $\xi$ the remaining class is constant, zero by specialization. This proves (264). The formulas used at the input on a later parameter line are always taken with the originally normalized sections.

## 2. Contracting the third change

Use the total mixed and elliptic module $T'$, the vector $Q=e_++e_-+e$ and its residual bilinear form, writing a dot for contraction. Write $X_\mathrm{tot}$ for the fixed upper, and $Z$ for the total second digit of the input. With $D$ the **total** first action,
$$
 \begin{split}
 DQ&=\tau Q+\psi(e_+-e_-)-br-\gamma t,\\
 Q\cdot X_\mathrm{tot}&=0,\qquad Q\cdot Z=b\psi+z_0,\quad
                         z_0\in\langle b,\psi\rangle .             \tag{265}
 \end{split}
$$
In fact $d(Q\cdot Z)=-(\psi\cup b+b\cup\psi)$, by the first equation and the formula for $X_\mathrm{tot}$. Thus $z_0$ is additive. By $p(R_E,N_2)=\eta$ and (12) its value is determined by $X_\mathrm{tot}$ and $\eta$, hence by $c,b,\psi$, since the initial line in the $12$ grid is fixed by the third rotation. It has positive sign, using the sign of $Q$ and the extra bottom sign. Thus the negative character $c$ drops out. We take a signed splitting of the coordinates through length two. One can also see (265) by choosing an integral signed basis and reducing the pointwise formula for $p$.

Choose a global mixed third **cohomology** lift at the input and actual elliptic thirds. The mixed lift exists by the Brauer injection as in extended.md §1. After splitting the regularized second readings and the Chern change (174), choose global third lifts through the open line matching these at zero. The elliptic lifts are again the actual ones. Put
$$
              \mathcal N'_3-\mathcal N_3=\lambda A+\lambda^2 C
$$
for their difference from the input total representative. The two digits of this difference belong to an exponent-three group, so no carry from integer representatives enters their differential. Choose $Q\cdot C$ to be
$$
             \xi b\psi-S_{bp}+s S_p+\xi z_0-S_{z_0},              \tag{266}
$$
where $S_{z_0}$ uses the same linear combination of $S_b,S_p$ as $z_0$ of $b,\psi$. The expression is already defined on the first labelled line.

Indeed the new first and second action digits are $D+\xi I,\ J+\xi D+\xi^2 I/2$. Subtract the cocycle equations at order two in $\lambda$ and contract with $Q$. Using (264)–(265) gives
$$
  d(Q\cdot C)=
       -\psi\cup(A_+-A_-)-b\cup A_r-\xi\cup(b\psi+z_0)
                   -(\xi\psi)\cup b-(\xi b)\cup\psi .                \tag{267}
$$
Here $Q\cdot A=0$, the $t$ term is zero, and $\xi^2 I/2$ pairs trivially with the total upper. Differentiating (266) with (263) gives exactly (267). In particular the coefficient of the quadratic weight $b_i p_i$ is nonzero. The difference between (266) and the old choice of $Q\cdot C$ is therefore an additive character on the open curve, zero at the input. Add it in the mixed $d=e-t$ bottom to obtain (266), since $Q\cdot d=1$. This preserves the projected $w$ third of C25/projective-reading.md §1 and does not affect either actual elliptic Kummer or the required lower comparison. All expressions can be taken with the signed convention. The weights for $b,\psi$ are sign invariant, the $u_i$ have the Kummer sign, and the residual $d$ at the third bottom has negative sign. One may average at the end, since the specified contraction is signed.


## 3. Regularization and independence

Denote the full three-coordinate regularization of the mixed third by $\Delta_3$. Use the convention (126) at the reference branch of identity label. Then
$$
  \Delta_{3,e},\ \Delta_{3,w},\ \Delta_{3,r}
    \text{ are independent modulo the restrictions from }F,
      \text{ together with the angular }Z_i\text{ of (157)}.          \tag{268}
$$
The entry $\Delta_{3,e}$ means the coefficient of $e$ in the $e,r,t$ basis. The other two entries use $w,d,r$. These three linear forms are independent since $e=-w-d,\ t=d-w$. One may include the further ordinary second readings and $\Delta^Y_d,\Delta^Y_r$ of (151) for independently marked first labels there, as specified below.

Here is a precise verification that the first coordinate in (268) descends from the first labelled field $E_1$ and has the angular term in (266). We may include the first non-Galois Chern pullback in $E_1$, retaining its separated comparison as in (149). Over the final complete branch the total second is a coboundary $\lambda\tau' m$ with $\tau'=\tau+\xi$ and $Q\cdot m=0$. The total upper is zero. Indeed the elliptic representatives are coboundaries by actual liftability through length three and primitive scalar inertia, the mixed part by (157), and the vanishing $Q$ contraction by (12). The vector $m$ is the second inertia coefficient divided by the scalar inertia. It is fixed at the observed root independently of the embeddings of $E_1$ above the given label: the elliptic inertia is pulled back from the same old value, the $r$ coefficient is $-p_i$, the $t$ coefficient is zero, and the remaining one comes from $Q\cdot m=0$. Alternatively it suffices throughout this comparison that $m$ is one fixed constant vector in the chosen reference completion.

Over $\Gamma_F$, the seed total third has zero upper and vanishing $Q$ contraction of its second by (265). Its $Q$-contracted third coefficient therefore defines an additive character there: the first action is scalar, and the lower contracted terms vanish. Call this character $q_3$. Subtract from the family third the coboundary of a lift of $m$. The contribution at the third coefficient, after contraction, is $Q\cdot J m$ up to a multiple of $\tau'$ from the higher coordinate of the lifted vector. The extra terms in $J'$ are scalar since $D=\tau I$ on $\Gamma_F$ and are killed by $Q\cdot m=0$. The function $Q\cdot J m$ is itself additive on $\Gamma_F$ by the multiplication formula for $J$. These calculations are made in integral coordinates lifting the chosen residual basis, so that all remaining cochains here have zero upper and their last two digits are in the exponent-three group.

After removing inertia, the total regularized bottom evaluates on $Q$ as the mixed $e$ entry alone. In fact regularized elliptic thirds are zero by actual fourth liftability at the complete branch, using the inertia-fixed calculation of extended.md §1 at one further level. Explicitly a fourth lift with zero upper at a primitive scalar branch becomes inertia trivial by subtraction of a coboundary. Its values then lie in the last kernel, so the third reduction is a coboundary. At our identity label the terms of (266) with $\xi$ vanish on the complete group since $b,\psi,z_0$ vanish there. The weight of the observed factor is zero. Consequently regularization gives
$$
        \Delta_{3,e}=q_3-Q\cdot J m
              +\left.(-S_{bp}+s S_p-S_{z_0})\right|_{u=r_i}.        \tag{269}
$$
A multiple of $\tau'$ has no regularized value as it is a bottom coboundary. All terms in (269) descend from $E_1$. In particular evaluation of the last three sums is independent of the choice of roots of the factors, since the weights are invariant over the labelled root field and the observed factor has zero weight. Pullback preserves the formula by grouping all factors above a given old one; the common denominator cancels by the weight sums. This also treats the further degree-three Chern pullback.

At the first separated comparison use the same observed labelled member and vary one other member over a fixed old root. Any contribution from $F$ has identical inertia under the two embeddings extending the fixed embedding of $F$. Changing the $N_t$ label alone first gives a nonzero variation of $\Delta_{3,w}$ by (150) and its proof, with none in (269), $d_i,Z_i$. Next change $p_j$ by one at fixed sign over each of two different old values with distinct $b_j$. This is possible because there are three old values for each prescribed $b_j$, so we do not need to move the observed member. In the pair $d_i,\Delta_{3,e}$ the variations up to the common nonzero factor are
$$
                   \big(-1,\ s-z_{0,\psi}-b_j\big) ,
$$
where $z_{0,\psi}$ is the coefficient of $\psi$ in $z_0$. They span the plane. Finally a sign variation detects $Z_i$. If further ordinary second readings (122) are used, their independent labels can be varied first at fixed $b_j,p_j,\sigma_j$, by their assumed independence, detecting them separately. These comparisons prove joint independence on $E_1$. The proofs with a Chern pullback use the local three-cluster shape in [C25/third-reading.md](../C25/third-reading.md) §1, keeping the orders within each cluster nonzero modulo three and the other orders zero modulo three.

Killing $d_i$, with any needed additional independent second defects, therefore retains the independence of $\Delta_{3,w},\Delta_{3,e},Z_i$ modulo restrictions from $F$, by the same elementary-kernel argument as in split.md §4. At the next separated comparison (126) gives $\Delta_{3,r}$ independently modulo **all** restrictions of the preceding labelled field. If the additional marked $Y_2$ is used, (151) gives its two readings independently at this same step. The modification in (266) preserving the $w$ projection does not change any $r$ reading. This proves (268).

The middle computations only use identities of finite cochains. For example (266)–(267) on the terms involving $b\psi$ and $s$, after removing the additive $z_0$ terms, can be checked on the $3^9$ choices of
$$
 b(g),\psi(g),\xi(g), b(h),\psi(h),\xi(h),s,S_b(h),S_p(h).
$$
The terms of $S_b(g),S_p(g),S_{bp}(g),S_{bp}(h)$ cancel before the check.


## 4. Iteration on one orbit

Let a signed compatible mixed Selmer through a prescribed finite length $l\ge2$ be given at the input. We obtain a single-boundary family, after the same sort of prime-to-three extensions as in split.md, preserving all of it at sufficiently close good specializations. On the family the length $l$ class is a coboundary over every complete branch. There is also a global cohomology lift to length $l+1$ with three independently variable regularized readings modulo the angular $Z_i$ and **all restrictions from** $F$. The terminal root field has no cyclic cubic subextension over $F$. This construction does not assert an initial Selmer lift to arbitrary height.

For $l=2$ this is (268) together with split.md. Suppose a class on the open line at length $j\ge3$ has already been obtained, reducing to a class trivial on complete branches at length $j-1$, with its three regularized readings jointly independent over all the earlier fixed readings as asserted. Take the degree $27$ elementary abelian extension of the reference field $E$ killing its three regularized characters. No nonzero additive character of $F$ dies on this field: its restriction to $E$ would be in their span, which is impossible by independence and the preceding absence of cyclic cubic subextensions. The same argument keeps $Z_i$ independent and any additional earlier readings that were retained. Because regularization describes the translation on the inertia-fixed affine fibre, the zero condition transports to every conjugate root. Use the embeddings of this degree $27$ field over $E$ as labels for one more transitive norm deformation, with the separated comparison as in split.md §4. The block field has no cyclic cubic subextension over the specified labelled field by the full symmetric block condition. The new class at length $j$ is a coboundary on every complete branch by the very definition of the regularizations.

Apply (174) and the argument of extended.md §1, now at length $j+1$. The obstruction is in degree two with coefficients in the constant last kernel, zero locally on the complete branches. Its constant term vanishes because the input at length $j$ is Selmer, hence has a cohomology lift by the Brauer injection. The degree-three pullback kills the Chern term. A constant bottom adjustment matches a specified input lift. The cubic may be chosen with the same separated local shape and non-Galois condition as at the previous step. The new root field retains all the required independence. If the input has higher prescribed Selmers, use their appropriate reductions at these steps.

For the three new readings, compare at the fresh auxiliary prime split in the preceding data and the splitting labels. There is a local lift on the preceding punctured line by the same vanishing there, since a deleted rational root kills the Chern class. Over a complete old root the inertia-fixed affine fibre at length $j$ is a torsor under the last constant kernel, with translation group the entire three-space by the induction hypothesis. In detail, modulo $\lambda^j$ a primitive inertia scalar minus one has image $\lambda T_W/\lambda^j T_W$ and kernel $\lambda^{j-1}T_W/\lambda^j T_W$. The lifted affine action has zero upper translation at inertia. Consequently a length $j+1$ lift selects a unique member of the earlier inertia-fixed fibre by reduction of its inertia-fixed points. Changing the new label by a translation vector changes that selected point by exactly the same vector, by equivariance. This is the full three-space version of (126).

Compare the global lift with the pullback of the local one, matching the reductions first. The difference is a bottom character on the split punctured line, thus a constant plus a sum of the normalized Kummer factors weighted by vectors $m_s$. Changing the selection at one old root by a translation vector changes the corresponding weight by that vector times one fixed nonzero scalar, by division by the primitive inertia difference. In the inertia of the regularized character at the observed root $i$, each such weight contributes via
$$
                     \sum_{s\ne i}(m_s-m_i)[1-r_i/r_s].
$$
This subtracts the inertia coboundary at the observed root, with the constant scalar first digit contributing only a fixed term. In two clusters with fixed observed label, replace one other label by each of the three basis translations, keeping all other labels fixed. The common order within a cluster is nonzero modulo three, and the other orders vanish modulo three. Hence differences of the three-coordinate inertia readings span the full space. Every restriction from the preceding labelled field has identical inertia at these two completions. The new readings are therefore independent even modulo all restrictions of that field, proving the induction. This argument applies to signed choices of the global lifts since it used only the equivariant selection of the old fibre.

After the last step the length $l$ class at each good specialization remains Selmer. At old places use near-input continuity. Off the boundary the data are unramified outside the fixed finite set; at the boundary the complete coboundary trivializations and integral Hensel comparison apply as in extended.md §1. Two actual elliptic points and the exact lower comparison persist because all deformations after (156) are pullbacks. For specialization by the single-polynomial method, the new independent readings use exactly the normalized residual-prime rule (127), component by component. The same proof works for a direct sum of several lifts whenever their initial independent regularized readings fill their simultaneous last kernels. One uses the elementary extension of that whole dimension and the corresponding simultaneous translation basis at each step. If a block is to be lifted on its own, the Galois projector onto it is required through the target length.
