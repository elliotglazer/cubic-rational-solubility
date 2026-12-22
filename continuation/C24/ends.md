# Two alternative profiles at coincident ramification

Here $d=0$ at three, every tame ramification of $d$ is also a ramification of $\theta$, and all such places are sign-split. As in C24/equal.md, assume $n_0=v_3(a)=1$ or $n_0\ge6,\ 3\mid n_0$, and the non-elementary character hypotheses. The active case means the cyclotomic digit $\mu$ is nonzero at some such ramification. Use C09/equal-index.md for the corresponding primary difference and C16/equal.md for the necessary genuine projections. In particular the all-positive active graph of C24/positive.md does **not** by itself produce a Kummer mark. This note checks the graph dimensions for the alternative signed profiles proposed by C16 and C22. The secondary pairings, ordered comparison and finite group conclusion are separate steps.

## 1. All negative when $\mu$ is active

Use $s=0$ by C22/universal.md §4 and C16/additive.md §10.1 with all tame ramified copies negative. In particular $A=\langle\theta\rangle$. The two first elliptic conditions agree on the entire profile, including all scalar graph sites. The target is
$$
\begin{array}{c|cc}
 &\text{odd}&\text{additive}\\\hline
 E_1,E_2&\langle\tau,d,\gamma\rangle&\langle\theta\rangle\\
 F&\langle\tau t,dt,(\tau+d)e\rangle&
        0\text{ or }\langle\theta t,\delta_t t+\delta_e e\rangle .
\end{array}                                                        \tag{1}
$$
Write $r=0$ or $1$ according as the fixed $\theta t$ is excluded or included, respectively. The negative ramification excludes $\theta e$ on a pure unramified odd $e$-line. For $n_0=1$ the wild diagonal with $\theta\ne0$ also excludes $\theta t$, so $r=0$. At $n_0\ge6$, the only possible additional exclusions are at toric places. Include a basic split copy at each initial tame place as in C24/equal.md before fixing $r$.

The odd row $\gamma$ has just two nonzero localizations in this prescription.
* Take $\gamma=d$ at one active negative tame copy and zero at a second identical copy. It annihilates $\theta$ since $\theta=c d$ there.
* Take a private split diagonal place with $\theta=d=0,\ T=1$. Use a split degree-twelve wild copy at $n_0=1$, and a split tame toric copy killing $\theta$ at $n_0\ge6$. Take $\gamma\ne0$ in its common odd elliptic line or plane.

In particular $\sum_{d\ \mathrm{ramified}}\inv(\mu\cup\gamma)\ne0$. For $B=\langle\tau,d,L,\gamma\rangle$ the good split $L$-exclusion place removes $L$ as before and shows independence of the first two odd directions. In a pair in $K_F\cap B^2$, the two active copies force the $e$ component to be a multiple of $\tau+d$, with no $\gamma$ component. The private diagonal then excludes $\gamma$ on $t$. The same two active copies on the odd $e$ projection give the final $U_z=\langle\tau+d\rangle$. Use C22's movement, which requires no zero $U_z$. The terminal comparison must allow this extra test.

The indices required by (1) are $k_1=k_2=h+2,\ k_F-2k_1=-1-2r$, where $h=1+r_2+l$, so
$$
                                r_2=k_1-l-3 .
$$
Use even prime-to-three degree and split initial tame places, filling unused degree by an unramified extension of even degree at each rational prime as in C24/equal.md. For $n_0\ge6$ use two rational $T=1$ wild copies and a multiple of six degree-27 fillers with difference of $\pi^2$ and $\pi$ counts equal to $-1-2r$. Use large paired counts and enough $T=1$ padding as before. This gives the required signature and all the rank-one margins of C24/n1.md §6, last paragraph; no positive tame copies are required for elliptic separation here.

For $n_0=1$ use the following three nonsplit wild copies and $J$ additional split wild copies:
$$
\begin{array}{c|r|c|rr}
 \text{field}&\text{degree}&T&k_1=k_2&k_F\\\hline
 \mathbf Q_3(\zeta_9)^+&3&\pi&3&5\\
 \mathbf Q_3(\sqrt[3]3)&3&9&2&4\\
 \mathbf Q_3(\sqrt3)&2&9&2&4\\
 \mathbf Q_3(\zeta_9,i)&12&1&7&14 .
\end{array}
$$
On the first and last field $\theta=d=0$, so take $X_2=0$. At the middle two fields take the restrictions of the rational $T=9,\ s=0$ Kummer from C16/additive.md §10.1 with the local zero projected letter. The middle cubic dimensions are in C24/equal.md. The first and third elliptic dimensions follow by the grade count of C09/c09local.tex, using $v(\pi)=1,\ v_{\sqrt3}(9)=4$, both one modulo three. The complementary grades for the inverse scalar and the exact torsion intersection make these dimensions equalities. For a nonsplit scalar of nonzero class at this wild place, the odd surface consists of the diagonal on the full odd scalar space together with one independent torsion axis, as in C24/equal.md. Thus its dimension is the local degree plus two. The trivial scalar gives the local degree plus one. The required $\theta$ remains nonzero over the quadratic copy by restriction and trace.

Consequently $N=8+12J,\ k_1-l=7+6J,\ r_2=4+6J=N/2$. At the split active ramification of $d$ use $9J+O(1)$ negative rational copies, with at least two of the required type. The $J$ wild copies cost seven each on their common diagonal and save seven each on either axis. Each negative split tame copy with $d$ ramified saves one on each diagonal, since the two surface lines are distinct. All unallocated initial completions contribute only a bounded loss. Thus the rank-one margins grow without bound.

For the graph put $v=n-h-4,\ w=h-1$ with $n=\dim U$. The common odd elliptic input has dimension $k_1-3=w$. A random complement misses it automatically. The reduced surface input is of dimension
$$
                 2n-k_F-(8-3)-r=2v+r .
$$
Apply C24/negative.md §3 for $r\le1$, with the stated growing margins. When $r=1$ both witness components can be taken independent modulo the elliptic additive space. Indeed at an unmarked split toric place the pure $t$ coefficient gives a saving, and at a negative split ramification a nonzero $e$ coefficient gives a saving against the common elliptic condition. The fixed number of quotient losses is absorbed. This yields precisely (1). The $\theta t$ witness has the usual $(1,0)$ residue with the commutator of C24/equal.md §3, if needed.

At the level of primary pairings, $d$ lifts on $E_1$ through the true projection $B^\dagger$. The two odd $E_1$ directions modulo torsion therefore have zero primary pairing, and the corresponding $E_2$ directions pair nontrivially by the cyclotomic difference. The additive radical on each elliptic has dimension one. The desired secondary analysis concerns $\gamma,\theta$ on $E_1$. These numerical assertions alone do not prove either a secondary entry or the final Kummer assertion.

## 2. All positive when $\mu$ vanishes

Use $s=\theta$. With no active prime the projected $p$ at ramified $d$ is zero. Drop $p,q$ and the private odd $\Gamma$ or $b$ from C24/positive.md. Thus $B=\langle\tau,d,L\rangle$ and $A=\langle\theta\rangle$. Keep $k_1=k_2=h+1$. The targets are
$$
 \begin{array}{c|cc}
 &\text{odd}&\text{additive}\\\hline
 E_1&\langle\tau,d\rangle&\langle\theta\rangle\\
 E_2&\langle\tau-d\rangle&0 .
 \end{array}                                                     \tag{2}
$$
For $v=n-h-3,\ w=h-1$, the two reduced odd elliptic inputs now **both** have dimension $w$. To avoid both take a random complement to the first. An individual projective line of the second has probability at most $3^{-w}$, so the failure probability is less than $1/2$. When another failure estimate close to $1/2$ is present one can strengthen this as follows. If their common intersection has codimension $b$ in each, the probability of also missing the second is exactly
$$
             \prod_{j=1}^b(1-3^{-j})\ge (2/3)(1-1/6)=5/9 .
$$
Indeed the projected graph on the $b$-dimensional quotient is a uniform square matrix up to a fixed translation, and its invertibility is the test. For the bound isolate $j=1$, and sum the tails $j\ge2$. This leaves fixed positive margin in the surface estimates below.

For $n_0=1$ use C24/positive.md §3 with $J$ of the **other** parity, so $j$ is even and $\rho=j+1$ odd. The split active prime there is replaced by any split ramification of $d$, which exists. All the subspace bounds remain valid, with $\dim B=3$ reducing the possible losses and no need for the extra elliptic separation. Thus the additive diagonal has odd dimension $1+j$. The common odd diagonal has dimension $1+\rho$, containing $\tau,d$, and the opposite odd diagonal has exactly $\tau,d$. There are $\rho-1$ extra odd diagonal directions modulo the two fixed ones, an even number. By the identity movements of C09/identity.tex one can prescribe full alternating forms on these extra directions. Under those comparisons one can leave one additive diagonal radical $x(t+k_3e)$, with $x\ne0$. The odd primary radical modulo torsion is exactly $dt,de$. The $de$ entry is zero by the inactive hypothesis and the formula there, including the rational $T=9$ case by the same identity modulo $\langle\tau\rangle$.

For $n_0\ge6$, the fixed surface input $R_F=A^2\cap D_F$ has dimension $r$ as in C24/positive.md §2. Keep exactly the four fixed odd surface rows and specify the total additive surface dimension
$$
                 m_F=1\quad (r=0,1),\qquad m_F=3\quad (r=2).
$$
Thus choose the difference of the degree-27 $\pi^2,\pi$ counts to be
$$
                 k_F-2k_1=2-m_F .
$$
Use the same padding and repetitions as before. The reduced input $M$ of C24/positive.md has dimension
$$
                 2n-k_F-(6-4)-r=2v+(m_F-r).
$$
Here $m_F-r$ equals one for $r=0,2$ and zero for $r=1$. The rank-one and projection estimates from C24/positive.md §2 therefore give the required counts, with failure probability at most $1/2+o(1)$, compatible with the improved elliptic bound. For $r=0$ the resulting single additive pair has both entries nonzero and independent modulo $A$. For $r=1$ it is the fixed diagonal $\theta(t+k e)$, necessarily with nonzero second entry.

For $r=2$ a private $\pi^2$ mark can supply the missing test of the $\theta t$ row while leaving the projected second elliptic letter zero. Here $K=K_\circ$ has degree 27, $d=\theta=0$, and $T=\pi^2$. Put $G=K(T)$, $G'=K(1/T)$. The dimensions are $14,15$ respectively, with intersection $\langle\tau\rangle$. The odd $Y$-Kummers supported on $\langle Q,R\rangle$ are
$$
                          GQ+\langle\tau\rangle R .
$$
By the same proof as C09/c09local.tex's mark lemma, now with the signs interchanged, the obstruction to shortening a two-layer Kummer from this space is an alternating form on it. In particular its radical has odd dimension. It contains $\tau Q,\tau R$. Indeed on $J$ the residual action on the positive group is trivial here, and $h,b^*$ are invariant torsion directions of the required sign. The actual torsion first Kummers obtained by dividing their coboundaries by $\lambda$ project under $f$ to the two displayed torsion rows, since the first digit on $Y$ is scalar. These rows have zero obstruction by lifting the actual local torsion Kummers and applying $f$. Hence the radical has dimension at least three. Subtracting the torsion rows gives a first $J$-Kummer with $h$-coordinate $a\in G\setminus G'$ and $b^*$-coordinate zero.

Choose a two-layer elliptic Kummer $P_2$ on the common local elliptic with first coordinate $a$. Use $\lambda(e_2-e_1)P_2$ on $J$, and add a last-layer Kummer of $h$-coordinate $-a$ from the preceding paragraph. The divided integral axis exists by the same comparison as in C16/additive.md §9. Its $f$-projection has last digits $(-a,a,0)$ in the order $e_1,e_2,e$. The added last layer gives $(-a,-a,-a)$. Thus the final entries are
$$
                          (a,0,-a).
$$
The upper and $h$ second letter are zero, as required for $s=\theta$ locally. In the graph impose the private functional on the extra additive surface row $(u,b)$ given by
$$
                           \Lambda(u,b)=\inv_*(a\cup u_*) .
$$
It is nonzero on $M$, since at the private copy the entire $B$ localizes to $\langle\tau\rangle\subset G'$, whereas $a\notin G'$. It vanishes on $A^2$. As in C24/positive.md §2, apply the estimates to its kernel, now of dimension $2v$. This costs at most $1/2+o(1)$ and guarantees that the extra row has nonzero $\Lambda$. The asserted first-elliptic comparison with the pure $\theta t$ lower cochain must use precisely these projected letters. Under that comparison the resulting additive three-space has a nonzero $\theta t$ row and therefore its one-dimensional radical is not the pure $t$ line. Its $e$ coordinate cannot vanish since the extra witness components are independent modulo $A$.

These are the dimensions and linear positions for C22's proposed secondary comparison. Its nonzero entry on $de$, vanishing on $dt$, and the ordered comparison are distinct requirements.

## 3. Forcing the additional survivor off the $\theta$ direction

The strengthened request in the inactive branch is for the last additive radical $x=(x_t,x_e)$ to have $x_e\notin\langle\theta\rangle$. For $n_0=1$, take $J$ large in §2. The dimension $1+j$ is odd and at least three. The diagonal controls of C09/identity.tex allow a prescribed extra survivor independent of $\theta$, by making the alternating form nonsingular on the span of every other basis vector and killing the survivor row.

For $n_0\ge6$ retain the same odd dimensions, and replace $m_F$ in §2 by
$$
                          m_F=2r+1 .
$$
The difference of the two wild filler counts is now $1-2r$. The input $M$ then has dimension $2v+r+1$. Let $W=M\cap (H/A)^2$, so $\dim W\ge r+1$. For $r=0,1$ apply the expected count from C24/negative.md §3 directly, now with surplus $r+1$. For $r=2$ use instead $\ker\Lambda$ of dimension $2v+r$, with the private mark of §2. In either case the failure probability is bounded by
$$
         (3^a/2+2\cdot3^{-30})\big/\big((3^{a+1}-1)/2\big),
$$
where $a=r+1$ or $r$ respectively. It is less than $1/2$. On the original $M$ impose additionally that no nonzero member of $W$ has rank one modulo $A$, costing at most $2\cdot3^{-30}$. The same rank-one estimates apply with the new bounded filler difference. Together with the elliptic estimates this gives $\dim W=r+1$, and for $r=2$ a nonzero functional $\Lambda$ on $W$. Both coordinate projections
$$
                        \pi_t,\pi_e:W\longrightarrow H/A
$$
are injective. In fact a nonzero row with a zero coordinate, or with the two coordinates proportional, would have rank one.

The following verification explains the exact amount of alternating control required. For $r=1$ the only fixed row has a nonzero $e$ coefficient. For $r=2$ use the two fixed axes $\theta t,\theta e$. For any functional $\phi$ on $H/A$, the C09 additive identity with normal $\phi$ on the current graph and adjustment by $[g_d,g_\theta]$ at sites 2 and 3 permits variation of the fixed $e$-entry by a multiple of $\phi\pi_e$. Here $\phi\ne0$ is used for a movement and the scalar old source has value one under $\phi$. The $y$ lower reading is fixed by the commutator, since $s=\theta$; the difference of the $e,t$ lower letters has differential $-d\cup\theta$ and changes by a unit on this commutator. A changed witness has residue $\phi$ on each component at site 2, zero at sites 1 and 3. All unchanged local frame contributions cancel by local isotropy. If $r=2$, use the projected first elliptic lower $\xi_y-d\theta$ and the prescribed zero second elliptic letter. The first lower thus vanishes at the new sites and the $t$-entry is unchanged. This is the fixed-letter comparison from C22 and is required here. By injectivity of $\pi_e$, the available functionals on $W$ are arbitrary.

For $r=1$ make the pairing with the fixed row nonzero. For $r=2$ with mutually orthogonal fixed axes, make the second such functional independent of the nonzero first one. The resulting form has rank $2r$ because the map against the fixed rows has full rank on $W$. The one-dimensional radical then has nonzero projection to $W$. For $r=2$ with the fixed plane nonsingular, split this plane off by orthogonal projection. To obtain rank two on the remaining three-dimensional space it suffices to vary one entry of the common scalar alternating form $\Omega$ modulo $\theta$, in the metric combination
$$
                 \Omega(\pi_e u,\pi_e v)-\Omega(\pi_t u,\pi_t v).
$$
This variation is nonzero for some $u,v$. Otherwise $\bigwedge^2\pi_e=\bigwedge^2\pi_t$. For every independent pair its two image planes would then coincide. Intersecting the planes through one axis of any basis of $W$ shows the two projections send each basis vector to proportional vectors. Comparing the pairwise products of the proportionality factors gives the same scalar $1$ or $-1$ for every vector. This contradicts the absence of rank-one rows. The ordinary scalar variation here is the one in the last paragraph of C09/identity.tex, applied to the two components with the indicated metric. It leaves the fixed rows unchanged because all the exterior evaluations kill $\theta$. This supplies rank two on the complement. Again the radical projects nontrivially to $W$. For $r=0$ this last assertion follows directly from dimension one.

In every case a generator $x$ of the last additive radical has both components nonzero modulo $A$, in particular $x_e\notin\langle\theta\rangle$. No independence of six coordinates is required. As before the secondary variation itself is separate.

## 4. All negative when $\mu$ vanishes

This gives the simultaneous first spaces for C22's alternative to §§2–3. Assume the hypotheses at the start of this note, with all tame ramification of $d$ sign-split and $\mu$ zero there. Take all such places negative. Use the local $s=0,\ A_{1,v}=0$ profiles of C16/additive.md §10.1, the restricted first interpolation of C22/universal.md §4 and the three-prime graph movement of C22/three-prime.tex. In particular this step does not assume the old $U_z=0$ version of graph movement. Keep $A=\langle\theta\rangle,\ B=\langle\tau,d,L\rangle$. The targets are
$$
 \begin{array}{c|cc}
 &\text{odd}&\text{additive}\\\hline
 E_1,E_2&\langle\tau,d\rangle&\langle\theta,x\rangle\\
 F&\langle\tau t,dt,(\tau+d)e\rangle&
      0\ \text{or}\ \langle\theta t,\delta_t t+\delta_e e\rangle .
 \end{array}                                                     \tag{3}
$$
Here $r=0,1$ records the absence or presence of the fixed $\theta t$ as in §1. We can take $x$ independent of $\theta$. For $r=1$ the four additive entries $\theta,x,\delta_t,\delta_e$ are independent. In particular no additional odd surface rows of diagonal type are needed.

The two elliptic conditions coincide locally, including at tame ramified places where both are the ramified line. Thus $A\subset D_1=D_2$. The good split $L$-exclusion site and any ramified negative place give
$$
 B\cap K_1=B\cap K_2=\langle\tau,d\rangle,\qquad
 B^2\cap K_F=\langle\tau t,dt,(\tau+d)e\rangle .
$$
Indeed $L$ is excluded separately on every axis. The negative place forces the $e$ reading of a pair in $B^2$ to vanish there, since the allowed line is unramified but $\tau,d$ are ramified, with $\tau=-d$. The three remaining rows are admitted everywhere by the local profiles. The same negative place excludes $\theta e$ and the rational $T=9$ place at $n_0=1$ excludes $\theta t$ once that $e$ coefficient vanishes. In this case $r=0$.

The needed indices are
$$
                 k_1=k_2=h,\qquad k_F-2k_1=3-2r,\qquad
                 r_2=k_1-l-1,\qquad h=1+r_2+l .
$$
Use C24/equal.md §2's wild choices and signature, replacing all positive tame copies by negative ones. This does not alter the indices since the initial tame places are all split. Their scalar dimensions are two, with each elliptic odd dimension one and surface odd dimension two. At a split rational ramification of $d$ use an unbounded growing block of negative rational completions. All other initial tame choices can be kept bounded except for the indicated unmarked split toric copies at $n_0\ge6$.

* For $n_0=1$, take the rational wild $T=9$ place, the restriction of this datum to $C_{3,3}=\mathbf Q_3(\sqrt[3]3)\mathbf Q_3^{\mathrm{ur},3}$, and $J$ copies of $P=\mathbf Q_3(\zeta_9,i)$ at $T=1$. Their respective triples (degree, odd elliptic dimension, odd surface dimension) are $(1,1,3),(9,4,10),(12,7,14)$ by the calculation in that section. Thus $N=10+12J,\ k_1-l=5+6J,\ r_2=4+6J$, giving two real places. The growing tame block has $9J+O(1)$ negative copies, fitting within $N$.
* For $n_0\ge6$, use two rational $T=1$ places, the degree-27 blocks with excess $3-2r$ of $\pi^2$ over $\pi$, and many $T=1$ padding copies, giving $N\equiv2\bmod6$. As in C24/equal.md, each padding copy adds $13$ to $k_1-l$ and $27/2$ to $N/2$. First fix arbitrarily many unmarked split toric copies killing $\theta$ and negative tame copies. Then increase the wild paired blocks and finally the padding count. The budget allows the chosen tame multiplicities and signature. Only the basic split copies used in determining $r$ can impose an additional condition on $\theta t$, since all further toric copies can kill $\theta$.

Here is the graph argument with a single elliptic input. Put $n=\dim U$, $v=n-h-3,\ w=h-1$. In $E=A^\perp/B$, of dimension $v+w$, the common reduced odd elliptic space has dimension $k_1-2=w-1$. Enlarge it arbitrarily to a $w$-plane and take a uniform random complementary $v$-plane $Z$. Thus the common elliptic conditions have exactly the desired odd intersections. For the corresponding $H$, the additive dimension on either elliptic equals
$$
 h-k_1+\dim(H^\perp\cap K_1)=2 .
$$
The reduced additive surface input $M$ in $(E^\vee)^2$ is the image of $D_F\cap(B^\perp)^2$ modulo $A^2$. Its dimension is
$$
                  2n-k_F-(6-3)-r=2v+r .
$$
Here imposing $B^2$ costs $6-3$ by the fixed odd intersection, and the kernel in $A^2$ has dimension $r$. The residual metric has opposite signs on the two axes, which leaves all these spaces and dimensions unchanged.

For clarity, a fixed row pair of rank $j=1,2$ in $(E^\vee)^2$ lies in $(Z^\perp)^2$ with probability at most $3^{-jv}$. Indeed restriction of its independent rows to the selected $w$-plane either retains their independence, imposing $jv$ scalar graph entries, or makes the condition impossible by complementarity. Each of the four rank-one slopes in $M$ has dimension at most $v-30$ for large blocks. At $n_0=1$ each $P$ copy saves seven dimensions on either pure axis and the opposite diagonal relative to the local elliptic additive dimension, at a cost of seven on the common diagonal. Each negative split ramification saves one on both diagonals. Thus the common diagonal saving is $2J+O(1)$, and the others grow as well. At $n_0\ge6$ the unmarked toric copies save one on each pure axis, the paired wild copies save on the two diagonals by disjointness of their surface axes, and negative tame copies save one on either diagonal. The shared $T=1$ padding contributes zero loss. Passing through $B$ and $A$ changes these estimates only by a bounded amount. In particular, for a slope imposed modulo $A$ the two coordinates differ from that slope by at most one independent $A$ entry.

The expected number of projective lines in $M\cap(Z^\perp)^2$ is at most $3^r/2+2\cdot3^{-30}$. The dimension is at least $r$, and the probability that it exceeds $r$ is at most
$$
              \frac{3^r/2+2\cdot3^{-30}}{(3^{r+1}-1)/2}.
$$
For $r=1$ exclude every surviving rank-one row, costing at most $2\cdot3^{-30}$. Also exclude every surviving rank-two row whose two coordinates have any nonzero combination in $D_1$ modulo $A$. For a combination with nonzero $e$ coefficient, requiring this loses one at every negative split ramification, since the allowed $e$ line differs from $D_1$ there while the $t$ line equals it. For a pure $t$ coefficient the unmarked split toric copies each lose one. Increase those counts so that the restricted dimension is at most $2v-30$ after the bounded quotient corrections. The four combination lines together then cost at most $4\cdot3^{-30}$. The total failure probability is less than one. This proves (3) by scalar duality, including the claimed independence when $r=1$.

One can use a last identity movement with normal zero on $\theta$, one on $x$, and values $(1,0)$ on the two components of $\delta$ if present. Alternatively separate these choices. The commutator in C24/equal.md §3 preserves $\xi_y$ for $s=0$, and can make the first elliptic $(\theta,x)$ primary entry and the surface $(\theta t,\delta)$ entry nonzero under the comparisons there. The second elliptic has a two-layer lift of $-\theta$ by $A_1=0$, so its two-dimensional additive primary form vanishes. These are statements about the first spaces and the available primary controls. For the proposed secondary step C22 needs a nonzero entry with $x$, and the twisted comparison in C24/twisted.md with C16/equal.md concerns the entry against $\theta$. These comparisons and the finite deduction require separate proof.
