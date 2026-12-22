# A single uncontrolled output and simultaneous residual variation

Assume C10/oneorbit.md with $F=L$ at precision $n\ge2$, on its **fixed** enlarged field $k$. We use its prescribed small neighborhoods of zero. Put $E=k(\theta)$, where the scalar is $T(t)=T_0G(t)$ modulo cubes and $G(t)=N_{E/k}(1-t/\theta)$. In particular $E$ contains the line field $L$, with no cyclic cubic subextension of $L$ in $E$. We take the following additional hypothesis for the single-output part of this note.

**Prime-value assumption.** An irreducible nonconstant integer polynomial with positive leading coefficient and no fixed prime divisor has infinitely many prime values.

The usual one-polynomial case of Schinzel's hypothesis over the rationals suffices. The geometric family, the formulas comparing old and new local conditions and the finite linear calculations do not use this prime-value assumption. This note addresses the first Selmer groups on the separated factors. It does not assert a stopping theorem for the fivefold.

## 1. Local approximation with one additional prime

Include in $S$ the protected places of C10/oneorbit.md, the places above three and infinity, all bad reduction and all primes needed for the integral models, discriminants and scalar sources of paper/affineswitch.tex. A further finite list of geometric characters or angular regularizations can be included. Let $q_1,\ldots,q_m$ be good primes with selected embeddings of $E$ into $k_{q_i}$. At $q_i$ prescribe $t$ near the chosen simple root so that the valuation of $G(t)$ is one with arbitrary chosen leading unit class. Require $t$ near zero at $S$, and integral elsewhere. We can require that at all the other primes the valuation of $G(t)$ is zero except at one $q_*$ of absolute degree one and order one.

To check this, enlarge the rational support to include all residue characteristics of the indicated primes and all primes at most $[E:\mathbf Q]$. At every extra place above these rational primes require $t$ integral near zero. Choose $a\in\mathcal O_k$ in the prescribed open congruences, and an integer $b\ne0$ supported on the rational set with sufficiently large valuations that $a+bj$ meets the conditions for every integer $j$. There are no real places in this construction. We can and do make $\theta-a$ primitive for $E/\mathbf Q$. Two distinct embeddings agreeing on $k$ already distinguish this element, while for distinct restrictions to $k$ equality defines a proper affine subspace in $a$. The permissible congruence lattice avoids the finite union. Thus $N_{k/\mathbf Q}G(a+bj)$ is an irreducible rational polynomial up to constant. At the protected rational primes its valuations are fixed and elsewhere all coefficients are integral with leading unit, enlarging the original finite set for the coefficients of $G$. Divide out all the fixed prime powers, including any denominators, and choose the positive sign. This is an integer polynomial, since its content at the protected primes is at least the indicated fixed order by taking $b$ sufficiently divisible. It has no fixed prime divisor, by the prescriptions and the degree bound at all remaining primes. A prime value outside the fixed support gives the asserted single place, by taking the norm and using integrality away from the protected set. This argument imposes no Frobenius hypothesis on the resulting prime. The simple root at $q_*$ itself selects the embedding of $E$ and forces $L$ to split.

## 2. The two linear spaces governing a switch

Use a first-layer coefficient module $V$ and its Cartier dual $V^*$, with global Selmers $\mathcal A,\mathcal B$ on the old scalar and $\mathcal A',\mathcal B'$ on the new one. They are assumed unramified at the switching primes before and exact local orthogonal complements both before and after. The residual modules are independent of the scalar and trivial over $L$. The local conditions away from the switches stay the same. At a switched prime in the chosen frame assume first Kummer is the graph
$$
                 f=(D(F)+[G(t)](F))m,
$$
where $m$ is inertia, $f$ is the Frobenius value, and $D$ is the additive first digit at the old scalar over $\Gamma_L$. The dual graph is the transpose under the local pairing. This follows from the first-kernel torsion argument of transfer.md §2. All the separated factor systems of interest have these properties. In their residual sign bases $D$ is the same scalar $t_0=[T_0]$ on the line kernel by the split coefficients and the first digits of notes/h3-mixed-terminal §1. We first allow a general $D$.

Let $E_A:\mathcal A\to V^m$ and $E_B:\mathcal B\to (V^*)^m$ denote the old evaluations at just the prescribed primes, with ranks $a,b$. Identify the local duality pairings with ordinary coordinate evaluation in the chosen frames. Put
$$
                K_A=\ker E_B^{\rm t}\subset V^m,\qquad
                K_B=\ker E_A^{\rm t}\subset(V^*)^m .
$$
At all chosen and unchosen roots compare using the **same** reference $\theta$, transported by the indicated embedding. For $v\in V$ define the angular class and its root reading
$$
     Z_v(t)=\operatorname{Cor}_{E/k}\big(v[1-t/\theta]\big),\qquad
     R_v=\left.(Z_v(t)-(D+[G(t)])v)\right|_{t=\theta}.
                                                               \tag{1}
$$
Use the ordinary additive Kummer basis over $E$, with one compatible primitive cube root throughout. There is an identical definition on $V^*$. At all the switches $Z_v$ has residue $v$ and graph defect $R_v(F)$. Indeed exactly one local factor has order one, all the others are units, and it suffices to evaluate these other factors at the root. At the old protected places $Z_v(t)=0$ since all the linear factors are close to one. Elsewhere away from the switches it is unramified by construction.

For any old class $x$ its evaluation at $q_*$ is minus the sum of its evaluations at the $q_i$. Pair with each opposite $Z_v$ to see this by reciprocity. More generally for an additive character $H$ on $\Gamma_E$, unramified off the prescribed set, one has
$$
               H(F_*)=-\sum_{i=1}^m H(F_i).                   \tag{2}
$$
Indeed use reciprocity over $E$ against $[1-t/\theta]$, whose only nonzero valuations outside the prescribed set are exactly one at the selected primes above the switches. The other local contributions vanish. This applies to all the $R_v$ in (1). In particular their readings at $q_*$ require no control of its local scalar unit.

Relax the local conditions at all switches. Modulo the old Selmer, the resulting global classes on $V$ are identified by inertia with
$$
              K_A\oplus V,\qquad
              (h,v)\longmapsto (h_1+v,\ldots,h_m+v,v).
                                                               \tag{3}
$$
Indeed the inertia image is the annihilator of the old dual evaluations by Poitou–Tate, and (2) gives (3). Use $Z_v$ to lift the second summand and choose any linear lifts of $h$ unramified at $q_*$. The dual statement gives $K_B\oplus V^*$. Pair the graph defects of these lifts with the opposite residues. This is independent of the lifts, and the two resulting bilinear forms are transposes by global reciprocity and the transpose graph conditions. Write $R_A(v)=(R_v(F_i))_i$, and define $R_B$ on the dual likewise. With primal columns and dual rows the form is
$$
     \mathcal H=
     \begin{pmatrix}
          H|_{K_B\times K_A} & R_A \bmod\operatorname{im}E_A\\
          (R_B\bmod\operatorname{im}E_B)^{\rm t} & 0
     \end{pmatrix}.                                           \tag{4}
$$
The corner is zero by (2), and the other extra row and column follow from the angular lifts just described. The new dimensions are exactly
$$
     \dim\mathcal A'=\dim\mathcal A-a+\dim\ker\mathcal H,\qquad
     \dim\mathcal B'=\dim\mathcal B-b+\dim\ker\mathcal H^{\rm t}. \tag{5}
$$
Indeed vanishing on every opposite residue means precisely that the graph defects can be killed by adding an old class, with freedom the kernel of the old evaluations.

## 3. Free matrices for the separated first systems

Suppose the first modules are direct sums of the four characters $1,\chi,\sigma,\chi\sigma$. The same argument applies to any finite collection of such systems with possibly different old local conditions. Fix arbitrary reference Frobenius elements in $\Gamma_E$ on all finite old data, including the angular regularizations. The old evaluations on $\Gamma_L$ can be specified freely on an independent list of its additive characters by the no-cyclic-subextension property. In the following assertion arbitrary extra switches with **identity** references may be used. They leave $a,b$ and the images of the extra angular rows and columns unchanged by inserting zero coordinates.

**Variation.** Up to choosing an initial fixed $H$ in (4), one can add, on the $m$ prescribed coordinates, arbitrary matrices $C_1,C_\sigma$ of size $m$, acting separately on sign lines. The increments on signs $\chi,\chi\sigma$ are $C_1^{\rm t},C_\sigma^{\rm t}$, respectively. The same increments are used for each occurrence of the same sign, including on different factors. The identity-reference auxiliaries can be eliminated by invertible pivots, so the nullities in (5) are exactly those of this smaller matrix problem.

To verify this, choose scalar columns $h_i$ over $L$ for the prescribed evaluations on $H^1(\Gamma_{L,S},\mathbf F_3)$, as in paper/affineswitch.tex, Lemma affineswitch:sources. The sources transferred to $V$ give the required residues at $q_i$, but may spoil old conditions. For each $h\in K_A$, their old local values are fixed before choosing the actual primes. Correct them by a fixed class unramified outside $S$. Such corrections exist linearly, since any one provisional realization has the lifts in (3) and subtracting the sources from those lifts leaves an old unramified-outside-$S$ class. Fix the evaluations of these corrections as part of the reference data. This prescription is consistent because they restrict to additive characters on $\Gamma_L$ already covered by the columns. The same proof works on the dual systems. The graph defect computed with these lifts varies only through the represented matrix of the sources and the chosen scalar unit at each prime. On transpose systems this fact holds simultaneously.

For different primes the cross readings in one orientation are arbitrary by the independent private inertia of the earlier sources. Keep the old evaluations, the root embeddings and (1) fixed in each Chebotarev choice. The reverse entries are prescribed by signed transpose up to fixed terms depending only on the old columns, as in transfer.md §3. The four evaluation maps on the regular group ring
$$
                        c\longmapsto\sum_g c_g s(g)
$$
for the four signs $s$ are independent, already on the sign complement of order four. The signed exchange law transposes the evaluations for $s,\chi s$. This proves the asserted freedom off the diagonal.

Here is a way to obtain the two independent diagonal increments without controlling any self reading of a scalar source in advance. First choose the prescribed primes and observe all their self readings. At a further prime with identity reference and zero old column, all the old and angular readings vanish. For these dummy primes the two dual diagonal values agree within each of the two sign pairs by reciprocity, since the old columns are zero. The scalar unit changes both simultaneous diagonal values by the same arbitrary scalar. There are at most two forbidden values in $\mathbf F_3$, so we can make both nonzero.

Give a dummy prime no cross entries to any other dummy prime. For a particular desired main diagonal and one of the two sign pairs, prescribe the two cross evaluations from the new prime to the indicated main prime to be one in both signs of that pair and zero on the other pair. Set every other such cross evaluation to zero. The reverse entries agree by the zero old column. Eliminating the new pivot now adds the same nonzero increment to the two transposed entries of the indicated pair, with magnitude the negative inverse of its observed diagonal. It changes no other entry. Among three candidates with these data two give the same increment. Keep zero, one or both of these candidates to obtain any desired value. Unused primes impose no new scalar ramification or corrections. They can be placed among extra places of approximation to zero. As the auxiliary coordinates are free summands in both $K_A,K_B$ by the zero evaluations, this elimination on the ambient matrix is exactly elimination on (4). Repeating for finitely many diagonals proves the variation.

## 4. Exact extra readings on the four signs

Keep the full labelled comparisons of C10/oneorbit.md, with primary upper shift $p_*$ having both coordinates nonzero. Write $e_-y+e_+b$ for the base specialization of the ordinary opposite pair class $W_1=(p_B X_2-Z_{B,2})/\lambda$ in induction.md. For a sign $s$, let $R_s$ be (1) on its chosen generator, identifying all the one-dimensional spaces with $\mathbf F_3$ on the line kernel. There are nonzero constants $c_1,c_\sigma$ such that
$$
   R_\chi=-t_0,\qquad R_1=c_1 b,\qquad R_\sigma=c_\sigma y
                              \quad\text{on }\Gamma_E.           \tag{6}
$$
The fourth reading $R_{\chi\sigma}$ is independent of **every** restriction from the additive characters of $\Gamma_L$.

For $s=\chi$ the transported coefficients are all one and the norm gives $[G(t)]$ exactly. For $s=1,\sigma$ respectively, the angular weights are the signs $\chi,\chi\sigma$ of the primary label $g$, since each transported coefficient includes the Kummer orientation $\chi(g)$. On the one-orbit primary curve the residues of $W_1$ are $-p_Bg p_*$, by the actual pair center calculation of C10/primary.md §10. These are a nonzero multiple of each of these weights in the respective $e_+,e_-$ coordinates. The class $W_1$ on that line is therefore its base class plus the corresponding angular terms, since geometric unramified additive characters on the whole projective line vanish. Subsequent pullbacks and additions above precision two do not change these formulas. At the final root both $X_2$ and the actual pair Kummer are coboundaries. Thus $W_1$ is the first Kummer of first-kernel torsion, with zero regularization, proving (6) by comparison of its two coordinates. All normalized angular terms in this calculation vanish at the chosen input zero.

For the fourth sign suppose $R_{\chi\sigma}$ extended from the line field. Descend this identity through each symmetric within-block extension and non-Galois cubic as in induction.md §3. In crossing a $d_j$-splitting extension the difference of the two characters factors as $P d_j$ for some linear functional $P$. For every $j\ge3$, compare two clusters at the previous splitting step with one label changed at another old point. The angular weights do not change, since they are pulled back from the primary line. The differences of $d_j$ span the five-space by C10/angular.md §§5–6. Hence $P=0$, and descent continues. At $j=2$ the comparison at the primary separated probe in C10/oneorbit.md §1 gives
$$
                        \sigma(g)+P(x(g)+g p_*)
$$
independent of the choices of $g$ above the reference old root, with a possible fixed unit absorbed in $P$. To justify this use the two completions of the tested root field over the same chosen completion of $L$ at a different root whose label is held fixed. The inertia of the regularization is the sum of the weights in the corresponding cluster up to the common scaling, and similarly for the signed affine centers in $d_2$. Comparing the choices $s,cs$ with $s$ in the sign complement and $c$ a nontrivial central element forces $P$ to kill the middle and lower, by the spanning calculation there. On sign elements the remaining displayed expression is consequently $\sigma$ plus a linear combination of $\chi,\chi\sigma$. It cannot be constant, by independence of the four sign characters. This contradiction proves the assertion. By combining this with the clean-root property one may choose Frobenius evaluations at the $q_i$ spanning the full dual of any fixed finite space of old additive characters over $L$ together with this additional independent character.

## 5. The exact minimum on the distinguished elliptic curve

Take $V=\mathbf F_3(\chi\sigma)$ on $E_1$ in the sign of the mark and $V^*=\mathbf F_3(\sigma)$. Set
$$
      e_1=\dim\mathcal A-\dim\mathcal B,\qquad
      \tau=\begin{cases}1&y\in\mathcal B,\\0&y\notin\mathcal B.\end{cases}
$$
Here $y$ is the signed additive class in (6), viewed in the distinguished opposite first module. Choose sufficiently many references as at the end of §4, using the old Selmers and $y$. Then the smallest two dimensions attainable by the matrix variation are achieved simultaneously and are
$$
       \dim\mathcal A'=\max(1,e_1+\tau),\qquad
       \dim\mathcal B'=\max(1-e_1,\tau).                        \tag{7}
$$
Indeed the only inflated class on the first side is the line $\langle\psi\rangle$, present by the actual mark. There is no inflated class on the opposite side. This follows from the two characters of the positive abelianization and the prime-to-three sign complement. Thus $a=\dim\mathcal A-1,\ b=\dim\mathcal B$. The last column of (4) has rank one modulo the old image by independence of $R_{\chi\sigma}$. Its last row has rank $1-\tau$, since $R_\sigma=c_\sigma y$ and the restriction on sign $\sigma$ is injective. The top-left block is arbitrary because the one relevant sign matrix is unrestricted and restriction to two subspaces is onto. Pivot on the indicated column and, when nonzero, on the indicated row. The remaining unrestricted rectangle can have full rank. With $\dim K_A=m-b,\ \dim K_B=m-a$, substitution in (5) gives (7). One can also require any prescribed bounded larger common nullity by adding enough references with zero old readings.

In particular $e_1=1,\tau=0$ suffices for a complete stop on this factor. Then the total first dimension is one and the first torsion groups have no global invariants. The rank is odd under the stated finiteness hypotheses, so it is one and both first Selmers are exhausted by Kummer images. The two first isogenies are injective on the respective three-primary Tate–Shafarevich groups, and their composition is multiplication by minus three. Thus both groups vanish and every precision on this factor is Kummer. At any retained active pole $p\equiv4,7\bmod9$ with the original prescription, $\tau=0$ automatically. In fact $y$ has nonzero unramified reading whereas the distinguished scalar is ramified and its first condition is the ramified line, by C10/lower.md §4 and C10/stopping.md. The value of $e_1$ is independent of all the switches in this note. Controlling it requires a choice of initial field and nonsplit local data.

For the other factors the same matrix formula (4) and the same four readings (6) apply. In particular the two free matrices have to be used simultaneously across all factors. The preceding proof of (7) for a single factor does not demonstrate simultaneous attainment of the individual dimension minima in the presence of these shared entries.
