# C08 • Binary choices for an ordinary pivot with additional linear conditions

This note complements [C06/schedule.md](../C06/schedule.md) §§2–3 and [C06/inert.md](../C06/inert.md). It addresses the lower-test caveat for a pair of inert changes. It is conditional on the stated edge decomposition of the readouts and on using the hidden-selector lemma after the finite code length is fixed. It does not address an unrestricted mixed spin.

## 1. Replacing a single old ordinary generator

Use the notation of C06/schedule §2. One old spare generator $F$ has a linear functional $\ell$ on the old ordinary space, vanishing on the branch projections and on the first projection of the lower tests, taking value $1$ on $F$, and zero on the other protected ordinary generators. For any fixed integer $D$ use $D$ pairs of switchable positions from switches.md §2. At position $i$ the two possible private aggregates are
$$
              (D_{i,0},J_{i,0}),\qquad (D_{i,1},J_{i,1}).
$$
Require exactly one retained aggregate in every pair. Use a further $D$ fixed common cuts as in C06/schedule §2. For cut $i$ its old ordinary reading is $\ell$, its readings on $J_{i,0},J_{i,1}$ are $-1$, and those on every other aggregate are zero. Its sign reading is zero on old characters, $1$ on $D_{i,0},D_{i,1}$ and zero elsewhere. One can prescribe the aggregate readings by specifying them on the two corresponding anchor characters only. The private supports and the sign-versus-ordinary choice give these independent readings, subject as always to the assumed original restrictions.

For each $\boldsymbol t\in\{0,1\}^D$ retain the $i,t_i$ aggregate in each pair. The sign and ordinary matrices on the retained aggregates are respectively $I_D$ and $-I_D$. Hence the new cuts give no new ramification on the scalar groups or the joint lower tests, by the same reciprocity proof as in C06/schedule. The new sign groups and the branch groups are the old ones. In the two scalar ordinary groups replace $F$ by
$$
       F(\boldsymbol t)=F+\sum_i J_{i,t_i}.
$$
In the lower tests replace $(r_1,r_2)$ by
$(r_1,r_2+\ell(r_2)\sum_i J_{i,t_i})$. This follows just by solving the $D$ ordinary row equations. For example, on the first lower coordinate all the coefficients are zero because $\ell$ vanishes there. The baseline is $\boldsymbol t=0$. All changes are sums over a subset of the $D$ fixed differences $J_{i,1}-J_{i,0}$.

Assign the evaluations of the $J_{i,0}$ at the later inert gates to be zero. The evaluations of the $J_{i,1}$ are any prescribed code columns $v_i(x)$, with $x$ the index of the inert site. Realize these readings through the private anchors chosen before the inert sites, with duplicates zero there as in C06/schedule. Use a first spare whose readings are $1$ throughout the gate, and the above $F$ as the second spare, with baseline readings zero. On the pair $x=A+C,\ y=B$ of different inert site indices, the required two-by-two rank is equivalent to
$$
                       \sum_i t_i (v_i(x)-v_i(y))\ne0 .             \tag{1}
$$
At a matching triple $x=y$ the sites are both inactive and the baseline is used.

Suppose that $r$ additional conditions are to stay at their baseline values, their differences being
$$
                           \sum_i t_i\lambda_i=0,\qquad
                                     \lambda_i\in\mathbf F_3^r.     \tag{2}
$$
One may include individual terminal evaluations and the readout of $\mathcal P$ on the changed second coordinate of the lower tests when these are linear functions of the fixed aggregates in a common evaluation model. This qualification is important. A changed support which also changed the cochain used for every unchanged coordinate would require an independent comparison.

## 2. An elementary binary lemma

Let $e_i=v_i(x)-v_i(y)$. If no binary choice satisfies (1) and (2), there is a row $l\in(\mathbf F_3^r)^*$ with
$$
                  e_i=l(\lambda_i)
            \quad\text{outside at most }3^{r+1}\text{ indices}.    \tag{3}
$$
Indeed retain only the pairs $(\lambda_i,e_i)$ appearing at least twice. Their full linear span is reachable by binary subsets: coefficient two uses two equal copies. Failure of (1) with (2) says this span has no nonzero vector supported on the last coordinate. Its last coordinate is therefore a linear functional of the first $r$ coordinates. Extend this functional to the whole space. The discarded singletons are bounded as stated. A sharper bound is unnecessary.

Use $x,y$ in the cyclic group of order $m$ and denote by $e(x)$ the corresponding coordinate vector of $\mathbf F_3^m$. For the code vector $v(x)=(v_i(x))_{i\le D}$ repeat each coordinate of $e(x)$ exactly
$$
                          L=2\cdot3^{r+1}+1
$$
times, with $D=mL$. The block majority decoder $\mathfrak d$ recovers $e(x)$ under any $3^{r+1}$ errors, and the same is true of every vector repeated by this rule.

## 3. Separated labels

Suppose for the moment the additional readings split into two edges
$$
                    \lambda_i=f_i(a,b)+g_i(b,c).
$$
Here the labels $A,B,C$ are functions on the three respective vertices and are uniform on the cyclic group, with any independent fine indices. A failure of the binary choice at an unequal pair gives, for some $l$,
$$
               v(A+C)=F_l(a,b)+G_l(b,c)
                 \quad\text{with at most }3^{r+1}\text{ errors},   \tag{4}
$$
where the repeated vector $v(B)$ has been absorbed into the first term. For fixed $b$, the probability of (4) for that $l$ on uniform $a,c$ is at most $(2/m)^{1/4}$ if the repetition length is increased to $4\cdot3^{r+1}+1$. Indeed Cauchy twice gives the fourth power bounded by the probability of four simultaneous occurrences on independent $a,a',c,c'$. Subtracting the aligned edges eliminates the right sides. The repeated vectors on the left have mixed difference supported in at most $4\cdot3^{r+1}$ coordinates, so the choice of repetition length forces
$$
             e(A+C)+e(A'+C')=e(A+C')+e(A'+C).
$$
Since only two terms occur on each side, equality modulo three is equality of the two multisets. It forces $A=A'$ or $C=C'$, of probability at most $2/m$. Thus the probability of *any* failure is at most $3^r(2/m)^{1/4}$. In particular $m$ can be taken after $r$, with no need for an error bound exponential in $D$ in this step.

The bound extends to the upper-sieve weighted version of C06/inert §3 under the corresponding joint moments. To see it with the $ac$ weight included, first fix the divided variables and nonexceptional coarse fibers there. Split $ab,bc$ by the finitely many possible vectors of the $f_i,g_i$. Use the simultaneous bounded cut models of C06/inert §§4–5, with the sum of each edge's pieces bounded by one. Use the $ac$ upper edge itself as the third factor. The weighted total of (4) differs by $o(1)$ from its dense-model total since the number of pieces is fixed after $m,r$ have been fixed and the errors can be made arbitrarily small *after* that choice. Sample a label vector independently on each pair according to these bounded edge models, with a null label for any missing mass. The expected dense total is bounded above by the same unweighted four-cycle argument for deterministic labels, by discarding null labels and the third edge. One may equally sample all these labels first and then use Fubini. This proves the bound. It concerns all triples, with no condition that they match. In an application to removal, if no successful completion at a mismatch can use the binary adjustment, all such triangles in the exceptional graph lie in this small total. The matching mass in the removal argument is kept at its baseline without requiring the adjustment itself on matching triangles.

For several active gate positions use the same argument conditional on the other *coarse coordinates*. It is sufficient for each additional equation to involve a bounded number $r$ of trits per spare and for all the other spares to use disjoint private sets. One can preserve a common global requirement by preserving its value separately under each individual adjustment when the effects add. The hidden binary switches are used after $D$ is fixed. The available probability for a specified switch pattern can be very small as a function of $D$. To avoid circular estimates that probability must be factored out on both sides of a weighted comparison, for example by centering a selector indicator divided by its conditional probability, with the selector lengths chosen last. All arithmetic hypotheses specific to the target of the adjustments remain separate.

This argument cannot be applied directly to the mixed functional $J$ of spin.md with completely unrestricted $abc$ dependence. It also does not assert that the moving $G$-prime evaluations themselves separate as the two edges in (4).
