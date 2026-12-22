# C14. Scalar audit and an odd-index alternative

This note supersedes all conclusions in result.md and enlargement.md which rely on the scalar terminal assertion of aone:mixed. The first-space graph and local calculations do not depend on that assertion. Snapshot 8983a79.

## 1. What adjointness actually implies

Use the notation $D_i=\mathrm{Sha}_i[3^\infty]$, $K_i=D_i[\lambda]$ and $R_i=K_i\cap\lambda D_{i+1}$ of the final paragraph of middleprobe.tex. Suppose $K_B=0$. Then $D_A[3]=K_A$, so by perfect alternating duality $\dim K_A$ is even. The primary radical modulo actual points is $R_A$. It too is even, since $K_A/R_A$ has a nondegenerate alternating form. This suffices when the prescribed primary radical has dimension one, as in aone:criterion.

It does not suffice for the assertion at aone.tex lines 1057–59. Take
$$
 D_A=(\mathbf Z/9)^2,\qquad D_B=(\mathbf Z/3)^2,
$$
with the standard determinant forms divided by 9 and 3 in $\mathbf Q/\mathbf Z$, respectively. Take $\lambda_A$ to be reduction modulo 3 and $\lambda_B$ multiplication by $-3$ into $D_A$. Then $\lambda_B$ is minus the adjoint of $\lambda_A$, and both compositions are multiplication by $-3$. We have $K_B=0,\ K_A=3D_A=\lambda_B D_B=R_A$. Thus two independent primary-radical classes in the additive grade can both survive in the finite group. Even the torsion and ordered-point counts fit formally: a single free rank generator in grade $B$ and a rational kernel generator contributing there give two genuine $B$-classes, and no genuine $A$-classes. This is a counterexample to the algebraic inference, not an arithmetic realization of these groups for the family. In particular neither the old mixed terminal assertion nor an index-zero variant derived only from the same argument can be used as a theorem without an additional input.

## 2. A free last-letter correction overlooked by a literal comparison

A last-letter plane change by $f\beta$ needs no genuine scalar $\beta$ at all. Indeed in aone:action the coboundary of the constant top vector $g$ in the **original fivefold residual module** is
$$
                    ((-\beta,0)^t,0,0).
$$
The top vector has trivial associated-graded sign in that module. Since the plane metric is diagonal and nonsingular, a difference by $\lambda^2 f\beta$ in either projection, with all lower letters fixed, changes the bottom entry of the recombined mark by exactly a unit times this coboundary. More explicitly, in the final argument of scalarassembly.tex integrality of $\psi^{-1}$ requires equality of the planes only modulo $\lambda^2$, and the bottom is $G$ times their difference divided by $\lambda^2$. So the integral recombined cocycle has the same residual **class**. This works also for $f(\beta+c\alpha)$, by the coboundary of the middle vector, and also when the change occurs in adding a two-letter adjustment multiplied by $\lambda$. It imposes no prior change on any local comparison. For $g\beta$ this argument fails: the top $f$ coboundary also has middle $-\alpha$, and cannot be used at fixed lower letters.

## 3. Why merely dropping $\beta$ from the scalar group does not work

Assume the ordered diagonal model of alocal.tex over $\mathbf Q$, with a single global signed frame, additive $\alpha,\beta$ and odd $\rho,b$ over $\mathbf Q$, the equal-norm normalization of result.md §§3–4, and the tame inertia inputs there. Then at each completion of $\mathbf Q$
$$
                 b\cup\alpha=0,\qquad \rho\cup\beta=0
                             \quad\text{in }H^2(\mu_3).
$$
Here is a verification independent of any initial scalar membership of $\beta$.

Away from 3 first pass to the local sign field, an injective restriction in this calculation. Divide the inertia and Frobenius matrices by the common scalar action. Write $R,Q$ for these normalized matrices and $N_I,N_Q$ for their first digits. On a pro-three tame inertia generator and a Frobenius lift the relation $QRQ^{-1}=R^q$ implies $[N_I,N_Q]=0$, since $q\equiv1\bmod 3$ and $R^q=R\bmod\lambda^3$. The normalized first digit is the symmetric matrix in result.md §4. In this paragraph $q$ denotes residue cardinality.

* If $\alpha(I)\ne0$, the determinant argument of §4 gives $\rho(I)=0$, and $R$ has three distinct cube-root eigenvalues and order three. Choose Frobenius with $\alpha(Q)=0$. First-digit commutation gives $\rho(Q)=0$. The second digit of $Q$ is skew and commutes with the symmetric $N_I$ with distinct eigenvalues, hence vanishes. In particular $b(Q)=\beta(Q)=0$. Thus $b,\beta$ are each multiples of $\alpha$ locally, and $\rho=0$.
* If $\alpha(I)=\rho(I)=0$, the normalized $R$ is identity modulo $\lambda^2$, so is unipotent with difference from the identity of square zero and rank at most one by the same inertia inputs as §3. Its second digit is skew, hence zero. This kills $b(I),\beta(I)$. All four characters are unramified and both products vanish.
* If $\alpha(I)=0,\rho(I)\ne0$, first-digit commutation gives $\alpha(Q)=0$. Lemma aone:oppaway gives $\beta=0$. Both products vanish.

The archimedean groups contribute nothing. Global reciprocity over $\mathbf Q$ now implies the two assertions at the sole place over 3. Restriction gives them over arbitrary base-change completions. This reasoning uses the frame **before** the base change. The frame change permitted in alocal.tex is global and may be made first.

Take any local comparison aone:compare at any such completion. The middle differential gives $\tau\cup\beta=0$ locally, because the products just considered vanish and $\alpha\cup y=0$ by scalar duality. At a tame completion with $\beta\ne0$, either $\beta$ is proportional to $\alpha$, or it is unramified by the cases above. In the latter case its annihilation of $\tau$ means that $\tau$ is unramified, so the scalar Kummer space contains the unramified line. One may check after passing to the sign field and descend by transfer. In particular the ramified-scalar choice at a new good tame place with $\alpha=0,\ \beta\ne0$ cannot meet the comparison.

At a completion over 3 first pass to the sign field. Proposition alocal:beta gives $\beta=c\alpha+u$ with $u$ unramified, also after restriction. The scalar torsion class $\tau$ annihilates $\alpha$, so if $u\ne0$ it annihilates $u$ as well and its cube class is a unit. The scalar first Kummer for a unit coefficient consists of units by the valuation calculation in scalarplane.tex, hence contains the unramified line by self-duality, as used in the proof of alocal:deep. This valuation argument persists over extensions: for the two factors $y_0-t,y_0+t$ with product a cube and $t$ a unit, either negative equal valuations are multiples of three, or at most one factor has positive valuation, then a multiple of three. The exceptional torsion values are units too. Thus $\beta$ is scalar Kummer here also. Transfer descends the assertion.

Consequently in this ordered situation every local comparison of the specified shape already forces $\beta\in A_E$. Simply redesigning the first-space graph to omit that row is unavailable.

## 4. A graph with a single additive scalar radical

Use the initial data of result.md §9 but take $d_E=1,\ d_B\le0$ even, and $R=\langle\alpha,\beta,\gamma\rangle$. As there, assume $gD$ pure, $g\tau,gy$ pure, $\alpha,\beta$ annihilating $G$, $y\notin T$, and $[\sigma]\ne0$. Assume $q=1$ or $2$ and set $d=2-q$. For the allowed $f$-defects assume $P_0=K_0+(X\cap P_0)$ as in §9. Use local coupled copies with $C(f\alpha)\ne0$ as in result.md §8, and as many direct sum sites as in §2. Assume the supplementary coordinates of that construction are available. The two coefficient rows when $b,\rho$ are independent can be retained; in the dependent case only the one row is required for the first-space calculation, though not all prescribed higher tests are then automatic.

Arrange $\gamma$ by the temporary procedure of C15 result.md §3 with its own opposite coupled pair and a private pair of direct sites. More generally allow any nonzero combination of candidates on disjoint pairs of these kinds, zero on the original set. This gives $\gamma\notin E^\perp$. No differing slopes are needed: a pair of opposite values on identical coupled copies gives independence of $C(f\gamma)$ modulo $[\sigma],C(f\beta)$, even if these two old rows are proportional. It gives independence also modulo any prescribed $k_y\in G$ with identical values on each pair, such as the second-middle cost of the corrected $gy$ trial. Choose a coefficient $s\in\{0,1\}$ given by the rank of $C(f\beta)$ modulo $[\sigma]$, and let $e=1-s$.

The following simultaneous first spaces are achievable, before any later private pairs:
$$
\begin{split}
 A_E&=R,\qquad B_E=\langle\tau,y\rangle,\\
 B_P&=\langle t_e,G_\alpha,G_\beta,G_\gamma,
       \ (0,f(\beta+c\alpha))\ \text{if }e=1,\
                         (n_i^0,0)_{1\le i\le d}\rangle,\\
 A_P&=\langle t_f,t_g,v_*, \ (0,f\ell)\text{ for the }d
       \text{ relations on }P,\ W_0,\
                         (\mu_j,0)_{1\le j\le e-d_B}\rangle.
\end{split}
$$
Here $G_\delta=(0,g\delta)$, $\ell\in\langle\tau,y\rangle$, and $W_0=(\beta,fr)$ with $r\in\langle\tau,y\rangle$ if $\beta$ kills $K_0$. Otherwise $W_0=(\mu_0,0)$ is another private row. All $\mu$'s are independent modulo $R$, and all $n_i^0$ can be independently supported on fresh direct coordinates, avoiding $\gamma$. The middle tests satisfy $\mathcal U\cap R=\langle\alpha,\beta\rangle$. Thus the only extra $f$-row ever required beyond torsion is covered by §2 of this note. There are no $f\gamma$ rows.

Here is the proof, including the corrected $gy$ trial. Choose a representative of the desired second-middle cost $k_y\in G$ whose class is independent modulo $[\sigma],C(f\beta)$, by first subtracting a linear combination of these rows if $k_y$ is dependent. In the dependent case take the remainder zero. The subtraction is realized by a second-plane adjustment $f\delta$, $\delta\in\langle\alpha,\beta\rangle$. In the independent case reserve a global odd lift $\nu$ of the cost using the same constrained supplementary coordinates as for $h$ in result.md §2. Take $\nu_v=0$ on the private and temporary sites of $\gamma$, as well as its future independent supplementary coordinates away from all these sites. This assumes the same zero-choice conditions as in enlargement.md §2. The paired coupled costs cancel against $\gamma$. A pure $f\beta$ adjustment by §2 here is legitimate at the last letter without any earlier global scalar $\beta$ lift.

In the graph construction set $J\cap E=\langle n_i^0\rangle$. The dimension required for $Y=H\cap E^\perp$ is $p-z+2-d_B+d$. Start with $\alpha,\beta$. If $\beta|_{K_0}\ne0$, count it as the first of the $p-q-z$ duals on $K_0$, and set $u=1$; otherwise take $u=0$. Complete those duals by $p-q-z-u$ further tests killing $G$, using result.md §7. Choose $1+s$ tests on $G/E$ killing $[\sigma],[\nu]$, dual to $C(f\gamma)$ and, when $s=1$, to $C(f\beta)$. The independence just established guarantees these choices. Complete with $e-d_B+u$ pure private tests killing $T$. The total is
$$
         2+(p-q-z-u)+(1+s)+(e-d_B+u)
                       =p-z+2-d_B+d.
$$
Extend these tests as in result.md §2, giving distinct private inputs to the new tests and using opposite $B_j$ coordinates on pairs of equal $b_j/\rho_j$ for the pure private tests. Their support avoids the $\gamma$ pair and every $n_i^0$. Complete the graph in §7 imposing the $\nu$ constraint if needed. The additional coefficient rows $\nu,n_i^0$ are on fresh zero-input direct sites. Every input from $K_0$ is excluded by the duals killing $G$. On $FR$ only $f\gamma$, and $f\beta$ when $s=1$, are excluded by the remaining duals. If $s=0$, subtracting torsion gives the displayed pure $f(\beta+c\alpha)$ row. The factorization giving $W_0$ is exactly that of result.md §9. The count $\dim B_P=4+e+d,\ \dim A_P=4+e+d-d_B$ proves the asserted opposite space by the index.

For clarity about the order of globalization, reserve the direct sites needed by this argument before the temporary operation of C15 result.md §3, taking all temporary inputs zero on the reservations. The original global scalar character is chosen including these sites. After the temporary operation, promote its new places to the ordinary recorded set. At any such place $\rho=b=\alpha=\beta=0$, and the three lines all equal the new ramified scalar line. In particular $E=T=G=D^\perp$ there, $P=X=Z=0$, and the image of the new local $D$ on the old-coordinate list of $E,\sigma,\nu,b$ is zero. Thus the number of reserved inputs needed to fill the missing image of the old $D$-space in result.md §2 does **not** increase with the number of temporary places. Their $E$-readings are already covered by projection to $W$, modulo the image of $D$, as in that proof. The independent private $E$-reading of $\gamma$ permits the final isomorphism completion, and the reserved $\nu,n_i^0$ coordinates still have zero $\gamma$-readings. This also supplies the corresponding completion detail for enlargement.md §3. Realize the final graph retaining the now genuine global **characters** $\alpha,\beta,\gamma,\rho,b,y$ (not a claim of genuine rational points). All later graph sites kill these characters.

This solves the first-space problem with a single possible additive scalar radical. In the terminal prime step one prescribes scalar primary $(\beta,\gamma)\ne0$ and both entries with $\alpha$ zero. By §1 only $\alpha$ is then guaranteed genuine. The remaining fourth-letter issue is that an adjustment by the corrected $V_2$ may change the tests against the forbidden $g\beta,g\gamma$ rows. The obstruction $N_\gamma$ can be imposed along with the initial fourth test by choosing $\gamma$ from three candidates as in C15. The corresponding $N_\beta$ is not settled by this graph. No implication for the full terminal problem when that entry is nonzero is claimed here.
