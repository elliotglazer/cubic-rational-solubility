# Common linear relations for the denominator primary argument

We supplement fiveprimary.md §§1–3. The distinction here is that a full matrix in the selected symbol calculation can also be used to implement a **linear relation**, by deliberately leaving a singular block at additional selected primes. This gives one more simultaneous square minimum over $\mathbf F_3$ than the union bound for random matrices. We use C10/denommiddle.md for the noncyclotomic middle calculation. No special identification of the middle condition at the ordinary cyclotomic places is needed.

## 1. Realizing a relation

Fix the selected scalar systems on $s,\sigma$ as in fiveprimary.md, including the prescribed row for $\xi$ in §2. Start with a matrix meeting that one row. Let $X=\mathbf F_3^n$ denote the space of main selected $s$-residues and $Y=m^\perp\subset\mathbf F_3^n$ the space of changes in the selected $s$-graph rows, where $m\ne0$ is the selected $\xi$-residue vector. For each scalar calculation the remaining map has the form
$$
             D\longrightarrow T,\qquad H+Q^{\rm t} A P,
             \qquad A:X\to Y,                                  \tag{1}
$$
or with $A^{\rm t}:Y^*\to X^*$ in the reversed orientation. The maps $P,Q$ mean projections to the indicated variable coordinates, including restriction of functionals to $Y$. The maps $H,P,Q$ can be different in every calculation. Factor out the invisible right and left spaces as in five.md §5. Thus $H$ is injective on $\ker P$ and $H^{\rm t}$ is injective on $\ker Q$.

Let $R\subset X\oplus Y$ be **any** subspace of dimension $\dim X$. Write $r=\dim (R\cap Y)$, choose $B:\mathbf F_3^r\to Y$ injective onto this intersection and $C:X\to\mathbf F_3^r$ surjective with kernel the projection of $R$ to $X$. Choose $A_0:X\to Y$ extending a linear section for the projected relation. Then
$$
 R=\{(x,A_0 x+Bv): Cx=0,\ v\in\mathbf F_3^r\}.
$$
Add $r$ identity-reference selected primes of type $d$, with zero old columns and residue zero in $\xi$. Prescribe on the two orientations the block
$$
                 \begin{pmatrix} A_0&B\\ C&0\end{pmatrix}
                     \quad\text{and its transpose}.               \tag{2}
$$
More precisely this adds the indicated changes on the old matrix, with the new three blocks literal. The extra columns have zero old local values, the old unramified classes have zero readings on the new rows, the angular terms on them vanish, and the $\sigma$ evaluations at the two negative outputs of the new sources can be taken zero by (4) of five.md and the free choice at $r_E$. Thus the extended map on (1) is exactly
$$
        (z,v)\longmapsto
        \big(H z+Q^{\rm t}(A_0 Pz+B v),\ C Pz\big).              \tag{3}
$$
The other orientation uses the transposed blocks with the indicated projections. Since $B$ has image in $Y$ and $A_0$ takes values there, the equation on $\xi$ also holds at the new primes. The full freedom of five.md §4, using separate invertible pivots for diagonal prescriptions if needed, realizes (2). There is no requirement to invert its lower right block. One may fix the old scalar maps before choosing these extra primes by choosing them after the main ones, with any required cross evaluations against the earlier sources. Equally, one can reserve $\dim X$ identity-reference indices beforehand and use independent identity blocks on all unused indices. The $\chi$-matrix is unrestricted on the enlarged set of indices, and the later argument of fiveprimary.md §§3–5 uses all of them as selected primes.

## 2. Rank probabilities

For (1) put $j=\dim T-\dim D\ge0$ on the quotients. The fixed subspace
$$
          Z=\{(Pz,y): H z+Q^{\rm t}y=0\}\subset X\oplus Y
$$
has dimension $\dim Y-j$. Indeed the defining map from $D\oplus Y$ is onto by the left injectivity, and projection from its kernel is injective by the right injectivity. By (3) a nonzero new kernel exists exactly when $R\cap Z\ne0$. For the other orientation replace $R$ by the transpose relation $R^\dagger\subset Y^*\oplus X^*$, the annihilator under $y^*(y)-x^*(x)$. This follows also from (2), since the kernel of $B^{\rm t}$ is the projection of $R^\dagger$ to $Y^*$ and $C^{\rm t}$ is injective. When $j=0$, transversality on the dual side is equivalent to $R$ avoiding a fixed subspace of dimension $\dim Y$, by taking annihilators.

Choose $R$ uniformly. A single event with surplus $j$ in either orientation fails with probability at most $3^{-j}/2$, by counting lines in the corresponding forbidden space and using the probability that a given line belongs to a uniform subspace. The following simultaneous estimates will be useful.

* Three square events, in any orientations, succeed with probability at least $1/9$. Indeed expose a basis of $R$ successively. If $l$ choices remain and earlier choices span a subspace avoiding all three forbidden spaces, the union of the three enlarged spaces to avoid has relative size at most $3\cdot3^{-l}$. For $l=1$ use instead that the complement of three linear hyperplanes over $\mathbf F_3$ has relative size at least $2/9$. For two distinct hyperplanes the complement has size $4/9$, and the third removes at most $2/9$ since it meets either of the first two in at least a ninth of the ambient space. Coincident hyperplanes only improve the bound. The product of the earlier success bounds is at least $1-3\sum_{l\ge2}3^{-l}=1/2$. Conditioning each choice to be independent of earlier vectors does not worsen these bounds.
* Two square events and one direct event with surplus at least one succeed with probability at least $11/54$. The final step has probability at least $4/9-1/9=1/3$. Earlier steps give at least $1-(2+1/3)\sum_{l\ge2}3^{-l}=11/18$. One further dual event with surplus at least one therefore leaves success probability at least $1/27$, by subtracting $1/6$.

For these lower estimates an event with positive surplus may always be treated as square by enlarging its forbidden space in the appropriate orientation. The estimates are independent of all old dimensions.

## 3. The additional middle system

Use the local middle conditions $L^M$ on $\sigma$ in fiveprimary.md §1, with the exact orthogonal on $s$, by the argument of C10/stopping.md. At the active place $v_0$ both are the ramified line of $\alpha$, by the displacement coboundary and local duality. On the new split and involutive sites they are the scalar conditions of fiveprimary.md, by the common pure Kummer calculation after splitting the lines. In particular both private characters used on their respective signs are available when needed. At untouched old good places the conditions are unramified after splitting the signs. At cyclotomic completions both systems identify and are self-annihilating, contributing zero centered Euler terms.

Write $c_{M,s}$ for the total centered contribution on $s$ at the noncyclotomic places over three. Assume
$$
                              c_{M,s}\ge-1.                    \tag{4}
$$
Then the middle $\sigma$-system has Euler difference $-2-c_{M,s}\le-1$ by the two negative outputs. Its invisible kernel is zero exactly as in fiveprimary.md §2. Its invisible cokernel has dimension at most one, since a potential $s$-class with zero selected residues after subtraction of $hV$ is an inflated multiple of $\psi$ plus $hV$ itself. The latter coefficient is zero by the condition at $v_0$. In particular its surplus is nonnegative. Its success as a square event ensures precisely item 3 of fiveprimary.md.

### Many active zero-scalar completions

Use one noncyclotomic $K''$ of degree six above three with $K=\mathbf Q_3(\sqrt[3]{3/2})$ as in C10/euler.md §2, with scalar class $q$. Pad by ordinary cyclotomic completions with the same class to a total degree prime to three. Keep at least fifty active zero-scalar completions (possibly above just one rational prime), one of these of sufficiently large unramified degree for the nonzero reading of five.md §1, and at least one additional $-\alpha$ completion. The total degree may be as large as necessary. Keep the order-108 group by disjointness. Elsewhere use the prescriptions of simultaneous.md §1 and ordinary good places. The centered contributions on $(E_1,B,W)$ at three are $(-1,0,-1)$, by C10/euler.md (5), giving the required total differences.

The inverse pair differences are both at most $-20$ by the count of C10/denomstop.md §3. On the mixed $s$-axis the noncyclotomic centered contribution is $-1$ by the coordinate comparison there, with the same argument over degree six using the closer depth in degrees.md and loss $1/9$. The first digit distinguishes the two coordinates. All other cyclotomic inverse deficits agree by duality, giving (1) of five.md. For (4) it suffices that the local middle contains the intersection of the three pure first conditions and that the two distinct pure conditions there differ by at most one dimension in the indicated sign, with the exchanged one of centered index zero. This is the local calculation reported in C10/denommiddle.md.

Use the distinguished and middle successes as two square events. If $d_0=0$ in (1) of five.md, the two inverse mixed events agree by duality and provide the third square event. Otherwise use the second estimate in §2 on the two inverse mixed events in addition to the first two. Their orientations are opposite and both surpluses are at least one. The remaining pair events of fiveprimary.md §3, including the relaxed inverse opposite event, cost at most $3\cdot3^{-18}/2$ in total. Thus all the requirements hold simultaneously. The remaining $\chi$ calculations and primary lift are exactly those of fiveprimary.md. This variant uses no numerator prime in the denominator branch.

### A single active zero-scalar completion when a numerator prime exists

Use the settings of five.md §7, enlarging the supplementary cyclotomic toric degrees at a numerator prime to kill the local line action before taking trivial scalar there. This ensures local solubility for the actual mark even if the original unramified line Frobenius was nontrivial central. To obtain the required number of local copies one may increase the total field degree, retaining exactly one active zero-scalar completion and imposing $-\alpha$ on the others. The comparison in C10/denommiddle.md identifies the middle with the exchanged pure condition on both degree-eighteen completions at three, giving $c_{M,s}=-1$. Use the distinguished, middle and inverse pair $s$ events as three square events. Their success includes the relaxed opposite pair statement by fiveprimary.md §3. The two mixed surplus events cost at most $(3^{-4}+3^{-3})/2$, leaving positive probability. This proves the analogous simultaneous primary statement in this range.

Both arguments use the local computations just indicated as inputs. Neither gives an implication from primary lifting to a global Kummer on the original fivefold.
