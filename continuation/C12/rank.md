# C12. A conditional stopping theorem for the generic full-rotation exchange

Continue [split.md](split.md). Assume the geometric and compatible seed hypotheses specified there, including full rotation image, $\epsilon=+1$, and the probe choices below. In addition to **finite $\mathrm{Sha}(W_*/K)[3^\infty]$ on the terminal twist over the final positive field $K=k(\zeta)$** (equivalently finiteness in both signs over $k$) assume the rational single-polynomial prime-value conjecture of [oneprime.md](oneprime.md). There is no elliptic Sha assumption. Write
$$
  D=\tau I+B,\qquad
  B=\begin{pmatrix}0&b&-\gamma\\-b&U&G\\-\gamma&-G&V\end{pmatrix},
  \qquad M=\langle e,r,t\rangle,\quad\beta=\operatorname{diag}(1,-1,1).
$$
Work with either sign $\delta$, so $M$ has signs $(-,+,\delta)$. Use the additional first-digit condition
$$
 \boxed{\qquad
 \bigcap_{g\in\ker(b,\psi,\gamma)}\ker B(g)=\langle e\rangle .
 \qquad}                                                          \tag{158}
$$
This is the common-kernel condition of [C25/probes.md](../C25/probes.md). In a Picard model [firstdigit.md](firstdigit.md) gives explicit tests for it. It fails in the exceptional first commuting row. We give a proof for (158), with the precise linear uses of that condition isolated. This is a conditional statement and makes no claim that (158) holds on all surfaces.

**Conclusion.** With the above inputs, the two signed mixed first Selmers on one common scalar over one common field can be chosen to have dimensions
$$
          s_+=u+1,\qquad s_-=v,\qquad
       u=\dim M^\chi,\quad v=\dim M^1,\quad u+v=3 .                 \tag{159}
$$
The positive group is spanned by its torsion Kummers and $X$, the negative group by its torsion Kummers. The two elliptic points are actual and $X$ has the exact compatible mixed second Selmer. Consequently the original mark is Kummer under the stated finiteness hypothesis. The argument uses a random matrix **only in a finite vector space** after all field choices. Its distribution will follow from the scalar source construction and the one-polynomial assumption, without a conjecture about prime distribution in a nonabelian field.

## 1. Fixed local and field preparations

A signed subspace is one preserved by the sign involution. No nonzero proper signed subspace of $M$ is invariant under every $B(g)$ under (158). For dimension two take the orthogonal line, which is also invariant by self-adjointness and is signed even if the original plane were degenerate. For $\delta=+1$, the line $e$ fails by $B e=-br-\gamma t$, and a line in $r,t$ fails by independence of $b,\gamma$ in the $e$-row. For $\delta=-1$ the $r$-line fails by $b$, and a line in $e,t$ other than $e$ would have $G=\pm b,\ V=0$. Indeed $t$ alone fails by $\gamma$, and testing $e+l t$, $l=\pm1$, gives $-b+lG=0,\ -\gamma+lV=-l^2\gamma$. This contradicts (158).

We use arbitrarily many copies of the following good, scalar-ramified, split probes **in the seed construction**, before any terminal switches:
* representatives spanning the kernel of the rotations on the preseed fixed character space, each with slopes zero and one;
* representatives of the three rotation axes with the prescribed slopes.

These are exactly the probes of [C25/probes.md](../C25/probes.md) §§2–3. Include $U,V,G,b,\psi,\gamma$ in the preseed space. The matrices $B(g)$ at these probes span the full space of first matrices. The repeated probes can be taken with all branches ramified for this purpose. More precisely, in [support.md](support.md) §4 use additional split primes beyond those needed for the one-distinguished-branch argument, and prescribe at each one the permitted input for a single output of order two. Take **all** the local roots of the interpolating polynomial near that input. The other outputs are units. The same vanishing of cubic Artin costs holds for each branch by the indicated axis or zero-rotation condition. The corresponding quadratic signs are split. At each such prime this yields the full degree of identical split copies. The original distinguished probes remain unchanged. Later changes retain all these places split and near the prescribed inputs. The optional quadratic field splitting the node in [oneprime.md](oneprime.md) §1 can cost a factor at most two in the number of copies relative to the degree. Its local degrees are one or two, so both the nonzero inertia and the span of the indicated Frobenii are preserved.

Use [original.md](original.md) §3 to have at least three good inert places of primitive scalar ramification and $B=0$ on the seed, retaining the split probes above. That construction preserves the compatible second lift. One may take as many such inert places as desired by the prescribed probes there, split under the later constant changes. For the node-splitting quadratic extension, ensure it leaves at least three of these places inert over the new base in the following sense. On an inert prime in the six-root family with $v=0$ and prescribed output order one, $x=sqR$ on the positive chart. The moving $s,q$ are both multiplied by the same $w$, up to common scalar rescaling, so the square class of $N(x)$ in the base never changes during this family. The node field thus comes by restriction from the input before the inert primes were chosen. Require the selected inert probes to split in this additional quadratic field. This is compatible with the Frobenius prescriptions since the node field is disjoint from the cyclotomic field by the protected inert-unit condition of [oneprime.md](oneprime.md) §1, and their other finite fields have three-group kernel over the cyclotomic field. Alternatively one can adjoin the node field before that inert step. The chart-point identity $N(x)\sim N(sq)$ here is modulo squares, independently of a standard scalar identification of cubic twists.

Perform [split.md](split.md) including all field choices, keeping copies of the selected inert places and split probes. Finally apply the quadratic choice of [C25/imbalance.md](../C25/imbalance.md) §1, with this modification. At exactly $n=3$ selected inert places if $\delta=-1$, and $n=1$ if $\delta=+1$, take the new quadratic extension **ramified** locally. Each remains one inert place of the cyclotomic extension since it was unramified quadratic there. Its scalar order is multiplied by two and is still nonzero modulo three. At every other old nonsplit bad place and above three take the local cyclotomic field. Keep the old split probes, including the separated comparison of [split.md](split.md), split. Make the base totally imaginary and the quadratic change disjoint from the prescribed finite Galois data by an extra ramified prime. Weak approximation gives these conditions together. In particular the assertions of [split.md](split.md) hold on this final base, with the fields of constants understood after base change.

Use $k$ for that fixed base and $K=k(\zeta)$ for the positive field. Until the last paragraph of the proof, $S^\pm$ denote the two **old** first Selmer groups, $S^+$ for $M$, $S^-$ for its Cartier dual $M^*=M\chi$ via $\beta$. The local conditions are orthogonal complements. By (98)–(99) of [C25/imbalance.md](../C25/imbalance.md) the raw difference is
$$
       d=\dim S^+-\dim S^-=(u-v)(n-1)=1+u-v.                       \tag{160}
$$
Indeed the only nonsplit exceptional finite places are the $n$ primitive inert places. The split places over three balance the complex places. The difference is unchanged by any of our last split switches.

## 2. Bounds at the old places

Let $\mathcal L$ be the space (155), $\ell=\dim\mathcal L\le7$. The subspaces of $S^\pm$ with all coordinates in $\mathcal L$ have dimensions
$$
                     a_0=1,\qquad b_0=0 .                          \tag{161}
$$
Here the only surviving class is $X$. Indeed write such a class as $y+cw$ with $y$ in the fixed character space and $w\in M$. At a probe with slope $a$, its local torsion vector is $aw$, by inertia. Thus $y(g)=aB(g)w$. The two slopes at the rotation kernel imply that $y$ factors through the rotations and (158) forces $w\in\langle e\rangle$. The axes determine $y$, and $X$ supplies the solution. This proves (161) on the final marked field, regardless of new unrestricted Selmers there.

For $N\subset M$ nonzero proper signed, write $s=\dim N$. Use the old inverse local conditions on $N$, namely membership in the first local Kummers of $M$, and the dual projected conditions on $N^*$, the images of the old dual local conditions. Write $d_N$ for the global difference of these two Selmer dimensions. We can and do arrange
$$
                              d_N\le-50                             \tag{162}
$$
simultaneously for all these $N$. At a good split primitive scalar probe the old Kummer consists of all local classes with inertia $m$ and Frobenius $(\tau_{\rm loc} I+B(g))m$ in normalized coordinates. Therefore its intersection with the $N$-valued classes has dimension $s-\operatorname{rank}(N\xrightarrow{B(g)}M/N)$. Its contribution to the dimension difference is the negative of this rank. Each $N$ has such a rank at least one on some repeated probe by §1. Good unramified sites off three contribute zero. At any split prime of good untwisted reduction off three, a scalar ramification imposes the same type of graph, hence contributes nonpositively. This includes new scalar support at any other stages.

To justify the size assertion even for isotropic signed lines, fix the base of the initial probe construction before adjoining the many copies. Fix its finite set of bad primes for the **untwisted** factor together with three. If its cardinality is $b_{\rm bad}$, the total possible positive contributions over them at any later field $k$ are at most $3(b_{\rm bad}+1)[k:\mathbf Q]$. Indeed at a split positive completion at three the ambient full Kummer has dimension $3+3[k_w:\mathbf Q_3]/2$, and at all remaining split finite places it has dimension three. The nonsplit exceptional sites contribute at most $3n$, and the invariant term is at most three. The archimedean terms are nonpositive. The number of identical copies of each repeated probe is at least the relative degree from the initial base divided by two, by §1. Thus sufficiently many initial repetitions give (162), uniformly in the subsequent degrees. This estimate uses no nondegeneracy of $\beta|_N$.

We also require at least 200 copies of each probe type for the following separate bound. Let $\mathcal V$ be the direct sum of the old positive local Kummer spaces at the finite protected places, containing all the probes. For $x\in\mathcal V$ and coordinates $i$ of sign $\chi$ and $j$ of sign 1 define
$$
              Q_{ij}(x)=\sum_{w}\operatorname{inv}_w
                                       (x_{w,i}\cup x_{w,j}).        \tag{163}
$$
The two scalar modules in each cup multiply to $\mu_3$. There are $uv=2$ such forms. Every nonzero combination has quadratic rank at least 200. At a split probe its value up to a unit is $\omega(m,B(g)m)$, where $\omega$ is the associated alternating cross-coordinate form. If this is zero identically for every probe, write $\omega(x,y)=\beta(x,T y)$. Then $T$ is skew-adjoint and anticommutes with the sign. Vanishing says $T B(g)$ is skew-adjoint, so $[B(g),T]=0$ at all probes. A nonzero alternating form on a three-space has rank two. Thus $\ker T$ would be a signed line invariant under every $B(g)$, excluded in §1. A nonzero quadratic form at one probe has rank at least one, and the copies occur on independent local summands. This proves the assertion.

## 3. The terminal switching data

We give the details since the count needs actual tuples of old localizations, not merely the nullity formula (5) in [C26/oneprime.md](../C26/oneprime.md). Protect a finite set $S$ of places containing all those above, all bad, denominator and discriminant places of the family in [split.md](split.md), all fixed cochain ramification and all small residue characteristics needed for the single prime-value argument. Enlarge to kill the $S$-class group of $K$ modulo three. In particular we use the scalar sources of paper/affineswitch.tex, Lemma affineswitch:sources, with $L=K$.

Take $m$ prescribed good split switching primes, each with a lift fixing the **same** reference boundary root $\theta$ of the final family over $k$. Put $E=k(\theta)$. All these primes split in $F$. Denote their reference Frobenii by $F_i\in\Gamma_E$. Require that their evaluations separate all the restrictions of $H_S=H^1(\Gamma_{K,S},\mathbf F_3)$ to $\Gamma_F$, and the one additional independent character $Z$ of (157) on $\Gamma_E$. Such a list exists by the last paragraph of [split.md](split.md), since a character over $F$ trivial on $\Gamma_E$ would give a cyclic cubic subextension. Repetitions at distinct primes are allowed. These finite specifications will be met by Chebotarev together with the matrix choices below. For old scalar characters the kernel of evaluation is exactly $\mathcal L$, by (155). Write $E_A,E_B$ for evaluation on $S^+,S^-$ at the $m$ prescribed primes, in the positive and Cartier dual frames. Thus
$$
            \operatorname{rank}E_A=\dim S^+-1,\qquad
            \operatorname{rank}E_B=\dim S^- .                      \tag{164}
$$

At the prescribed primes approach the indicated simple roots with scalar order one, with arbitrary chosen leading units. These units prescribe the Frobenius coordinate of the scalar change freely in each local character group relative to its fixed nonzero inertia. At $S$ be sufficiently near zero. Apply the rational norm argument of [schinzel.md](schinzel.md) §1 to this **one** polynomial, now with split prescribed primes. The argument for one additional prime $q_*$ of order one is unchanged, and there is no sign requirement: the prime fixes a root and $E\supset F\supset K$, so it splits in $F$. Choose the lift at $q_*$ using that root, i.e. the embedding of the same $\theta$. There is exactly one degree-one place above each switch where $1-u_{\rm par}/\theta$ has order one. Here $u_{\rm par}$ denotes the final parameter. For every additive character on $\Gamma_E$ in our finite list, reciprocity applied to this element gives
$$
                 H(F_*)=-\sum_{i=1}^m H(F_i).                       \tag{165}
$$
Indeed the individual factors are near one at the protected places, and all remaining valuations outside the list are zero. This applies in particular to restrictions of old characters and $Z$.

Normalize the tame inertia readings at all the switches so that the scalar change $\xi$ has residue one. In these frames the local first Kummer graph is
$$
             f=(\tau(F_i)+\xi(F_i))m_i
$$
with $f$ the Frobenius coordinate and $m_i$ the inertia coordinate, also at $q_*$. Indeed $B$ vanishes there. To describe the common residue at all the switches, use the two scalar classes
$$
       Z_\chi=\xi,\qquad
       Z_1=\kappa\sum_j \sigma_j u_j ,
$$
with the weights pulled to the final roots as in [split.md](split.md) §4. These are the signed transfers of the single Kummer $1-u_{\rm par}/\theta$, as in (1) of [C26/oneprime.md](../C26/oneprime.md). For sign 1 the extra factor $\sigma_j$ cancels the change of the Kummer orientation under conjugation. Both classes vanish locally at $S$, and have residue one at all switches in the chosen frames. Their graph defects at a switch are exactly $-\tau(F_i)$ and $Z(F_i)$, respectively. This follows by evaluating the unit factors with the given sign differences at the reference root. We identify the dual frame by coordinate evaluation, absorbing the nonzero constant diagonal entries of $\beta$.

## 4. Exact parameters and the free matrix

Write an arbitrary signed positive new first class as
$$
                         a=a(x)+Y+Z_\chi b_\chi+Z_1 b_1 ,           \tag{166}
$$
where $b_\chi\in M^\chi,\ b_1\in M^1$ give its residue at $q_*$. Subtracting the new torsion $D' b_\chi$ sets $b_\chi=0$ uniquely. Indeed the positive torsion Kummers have precisely these possible residues and the new scalar inertia is primitive. The difference $x$ between the prescribed residues and that at $q_*$ now belongs to
$$
              K_A=\ker E_B^{\rm t}\subset M^m .
$$
This follows by Poitou–Tate for relaxing the old unramified conditions at the $m$ prescribed primes only. Conversely every $x\in K_A$ has a linear lift $a(x)$ unramified at $q_*$, satisfying all old local conditions and no restriction at the prescribed primes beyond its specified residues. The remaining freedom is $Y\in S^+$. Hence with $b_\chi=0$ these parameters are unique once the linear lifts are fixed.

A necessary condition on $x$ is
$$
        x\in L_A=\ker(E_B^{\rm t},R_B^{\rm t}),\qquad
        \dim L_A=3m-\dim S^- -u ,                                 \tag{167}
$$
where $R_B$ is the list of angular columns for the dual system. Indeed pair against the dual signed transfers with constant residues using global reciprocity. The terms at old places vanish. At switches the actual class satisfies the new graph, so only its inertia against the dual graph defect survives. The constant part of the inertia drops out by (165). This proves (167). The dual columns in the coordinates opposite $M^1$ have defect $-\tau$ and are already in the image of $E_B$ by the old torsion. The ones opposite $M^\chi$ have defect $Z$, independently in all $u$ coordinates by our choice of the evaluations. Thus the codimension in $K_A$ is exactly $u$.

For these fixed parameters, the vector of graph defects of (166) at the $m$ prescribed primes can be varied, with the same variation for every tuple, by
$$
                    (C x_i)_{i\ {\rm of\ sign}\ \chi},
                \qquad (C^{\rm t} x_j)_{j\ {\rm of\ sign}\ 1},
             \qquad C\in\operatorname{Mat}_{m}(\mathbf F_3),       \tag{168}
$$
where $x_i$ denotes the column of the $i$-th **module** coordinate across the $m$ primes. The old localizations of $a(x)$ are fixed during this variation, and the chosen lifts may be parameterized over all the matrices with identical old localizations.

For completeness fix the old scalar columns over $K$ representing the pairings of the chosen reference Frobenii with all $H_S$. For each prescribed prime use the scalar source with that column and private residue one at its chosen place. Take the sum or difference with its conjugate for the two signs. The resulting signed scalar sources have residue one in their reference frames, with the common harmless rescaling if required for the inertia convention. They have fixed localizations at $S$. For $x\in K_A$ sum them with the prescribed coordinate weights. Any correction needed to make the old conditions hold can be taken from old classes unramified outside $S$, and fixed linearly before the matrix variation. Indeed for one preliminary realization the correction exists by the preceding Poitou–Tate assertion, by subtracting the sources from an actual relaxed lift. The localizations and the prescribed evaluations of these old corrections remain the same at every realization.

At two distinct primes, in one orientation the two readings of the previously chosen positive-field sources at the new Frobenius can be prescribed arbitrarily while keeping the old data and designated root embedding fixed. Multiply the reference element by inertias at the two earlier places. These inertias fix all finite old data including the full boundary field and the angular readings, and have independent private residues. Chebotarev realizes the resulting choices. The sum and difference for the two signed sources are independent since two is invertible. The readings in the reverse orientation are the transposes on opposite signs up to constants fixed by the old columns. This is reciprocity between a source and an opposite source: the sum of the old local terms is fixed and the two new terms are the two cross readings with opposite signs. The same argument at one prime gives a fixed difference of the two diagonal readings. The freely chosen local scalar unit changes both diagonals by the same amount. Thus one shared arbitrary matrix and its transpose give (168), before passing to any quotient by old evaluations. All reality conditions of the prime-value step concern only the positivity of the signed norm polynomial at large rational integers. In particular the scalar unit choices are independent of the previous choices of primes.

The parameters $x,Y,b_1$ will be counted with their actual old localizations. No randomness of (165), and no choice of a unit at $q_*$, is used in the count.

## 5. The full-span count

Give $C$ in (168) the uniform distribution. For a residue vector $x\in M^m$ let $N_x$ be its signed span, the sum of the spans of the $\chi$-projections and of the trivial-sign projections of all its entries. Put $u_x=\dim N_x^\chi,\ v_x=\dim N_x^1,\ s_x=u_x+v_x$. The rank of the map (168) on this fixed $x$ is
$$
                           s_x m-u_xv_x.                          \tag{169}
$$
Indeed prescribing $C$ on a fixed $u_x$-space and $C^{\rm t}$ on a fixed $v_x$-space amounts to prescribing a bilinear form on these columns and rows, with $u_xv_x$ overlapping entries. Extend the two chosen bases separately to full bases to see that there are no further relations. Hence the probability that any fixed tuple satisfies all the prescribed graph equations is at most $3^{-s_xm+u_xv_x}$.

For a tuple which gives an actual new Selmer, all the forms (163) on its old localizations must vanish. Indeed each switch, including $q_*$, has the same scalar line on all coordinates. Their local cup is zero, as is the unramified cup elsewhere away from $S$. Reciprocity gives exactly the assertion. By (166) the old tuple is the localization of $a(x)+Y$ and does not depend on $b_1$ or the varied matrix.

The linear map
$$
                   L_A\oplus S^+\longrightarrow\mathcal V,
              \qquad (x,Y)\longmapsto\operatorname{loc}_S(a(x)+Y)
$$
has codimension at most $3\ell+u$ in its target. First omit the old Kummer conditions at $S$ and relax at just the $m$ prescribed primes outside $S$. The annihilator of the possible tuples at $S$ consists of the old localizations of dual classes unramified off $S$ and zero at all the prescribed primes, by Poitou–Tate. Their coordinates belong to $\mathcal L$ by (164) and the full scalar evaluation choice, so their dimension is at most $3\ell$. Intersecting with $\mathcal V$ costs no more codimension. This is the image with $x\in K_A$. Restricting to $L_A$ costs at most $u$ more by (167).

Restricting a quadratic form to a subspace of codimension $j$ decreases its rank by at most $2j$, by removing $j$ rows and columns in an adapted basis. Thus every nonzero combination of (163) still has rank at least 100 on our parameter space, by §2 and $\ell\le7$. The fraction satisfying all $uv=2$ equations is at most
$$
                         3^{-uv}(1+8\cdot 3^{-50}).                 \tag{170}
$$
This follows by summing the additive characters of the two equations, since the normalized sum of a nontrivial additive character on a quadratic form of rank $R$ has magnitude $3^{-R/2}$. Diagonalize the form and use $|1+2\zeta|=\sqrt3$ for the one-dimensional sums.

Now the total parameter dimension with $b_\chi=0$ is
$$
        \dim L_A+\dim S^+ +v=3m-\dim S^- -u+\dim S^+ +v=3m+1
$$
by (160). The fixed line $\langle X\rangle$ always survives and translates the tuples representing any given class modulo this line freely. Consequently the expected number of classes **modulo this line and the torsion** with $N_x=M$, counting nonzero vectors rather than projective lines, is at most
$$
     3^{-1}\,3^{3m+1}\cdot 3^{-uv}(1+8\cdot3^{-50})
                                  \cdot3^{-3m+uv}
                      =1+8\cdot3^{-50}.                            \tag{171}
$$
Indeed (170) upper bounds the number of tuples before restricting to this stratum, and (169) applies on the stratum. It is essential to count $Y$ as a free variable here. Counting only residues and assuming two independent last graph equations in a shared matrix would miss the cross-coordinate overlap in (169).

## 6. Proper spans and conclusion

Fix a nonzero proper signed $N\subset M$ and consider $N_x=N$. Project (166) to $M/N$ after subtracting the $\chi$-torsion. The projection of $a(x)+Y$ is unramified outside $S$, since its inertia at all prescribed primes is zero. At the prescribed primes the graph equations on this quotient say that its vector of old evaluations plus $Z(F_i)$ times the projection of $b_1$ vanishes. By independence of $Z$ this forces $b_1\in N^1$, and all scalar coordinates of the projected old class belong to $\mathcal L$. This argument applies also when $\beta|_N$ is degenerate, since we are taking a module quotient and the graph is scalar. There are at most $3^{(3-s)\ell}$ possible projected classes.

For a fixed projected class, the number of pairs $x,Y$ prior to the new graph equations is bounded by the size of the old inverse Selmer on $N$ relaxed at the $m$ prescribed primes. Indeed the difference of the two old lifts $a(x)+Y$ after projection is zero; $N$ has an equivariant complement since the sign action has order two, so the difference is a global $N$-class. The pair is determined by the lift by its inertia and the fixed linear section. These assertions may be used uniformly in (168): the old projection for a residue in $N^m$ is independent of the varied source readings because the scalar sources of a given sign are common to all its coordinates. Equivalently their projected combinations vanish identically in the quotient, leaving only the fixed old corrections. Thus the following bound counts a fixed set of candidate tuples, not a set changing with the random matrix.

Let $A_N$ denote that old inverse Selmer, $B_N$ its dual projected Selmer. The dimension of the relaxed group is
$$
              \dim A_N+sm-\operatorname{rank}(E_{B_N})
                         \le sm+d_N+s\ell .
$$
Here again relaxation is governed by orthogonality to the old dual evaluations. Their kernel has dimension at most $s\ell$, since the dual is a sign module of that dimension and every scalar coefficient must belong to $\mathcal L$. Including the projected-class choices and $b_1$ with at most $3^v$ possibilities, and applying (169), the expected number in this stratum is at most
$$
          3^{(3-s)\ell+sm+d_N+s\ell+v}\,3^{-sm+u_xv_x}
              =3^{d_N+3\ell+v+u_xv_x}\le 3^{-25}.                 \tag{172}
$$
The final loose bound uses (162), $\ell\le7,\ v\le2,\ u_xv_x\le2$. The same projection argument when $x=0$ forces $b_1=0$ and $Y$ in the old fixed-character part. Thus by (161) only $\langle X\rangle$ is left in that case.

There are only ten nonzero proper signed subspaces, since a two-space has six subspaces and a one-space two. Combining (171)–(172), the expected number of nonzero classes modulo torsion and $\langle X\rangle$ is strictly less than two. A nonzero vector space over $\mathbf F_3$ has at least two nonzero vectors. Hence there is a matrix giving positive first Selmer exactly $\langle X\rangle$ plus its torsions. Choose the actual probes, their units, and the final parameter as in §§3–4 for this matrix. Formula (160) gives the simultaneous negative dimension $v$, already accounted for by torsion. This proves (159).

The mark $X$ is nontorsion by the retained probes, and lifts by [split.md](split.md). Thus $R_W/U_W$ has dimension one. Under finite mixed three-primary Sha the parity and duality argument of [gluing.md](gluing.md) §3 makes $X$ an actual Kummer. In fact the whole mixed Sha at three vanishes, since every first Selmer is accounted for and every nonzero three-primary module would have a nonzero element killed by $\lambda$. The given compatible second Selmer is consequently actual. Its $p$-image with the two actual elliptic lifts is the original $\eta$, which is therefore Kummer. The surface conclusion uses paper/fano.tex, Lemma fano:point and the degree-prime-to-three descent, under the same geometric hypotheses as the seed.

The conditional theorem above uses (158) in two places, for (161) and for the lack of proper signed invariant subspaces used in (162) and (163). More generally the same proof works whenever (161) holds, the signed $B$-action has no nonzero proper invariant signed space, and the repeated probes are retained. The common-kernel criterion is a convenient sufficient condition for these inputs. In a commuting row or whenever extra fixed classes necessarily survive, the estimates for the proper spans or the target radical must be changed. Also the argument is not an unconditional arithmetic stopping theorem: it uses the prime-value conjecture for the one rational polynomial of §3.

## 7. Checks

[rank_check.py](rank_check.py) enumerates all 28 and 220 signed full-rotation first-character images on the six displayed characters for $\delta=+1,-1$ respectively. The 23 and 85 satisfying (158) pass all 1,080 proper-space and 864 nonzero cross-form tests. The shared-matrix rank (169) passes 40,878 signed tests of size one through three. The separate split finite-field tangent and node-discriminant calculations in [oneprime.md](oneprime.md) pass 5,760 tests over $\mathbf F_7,\mathbf F_{13},\mathbf F_{19}$ with the indicated noncollision assumptions. These computations address finite algebra only. They do not test the arithmetic hypotheses, the global cohomological arguments or the geometric inputs.
