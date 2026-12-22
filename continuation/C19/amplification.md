# Amplifying a finite Selmer condition through an elementary cubic tower

Source snapshot 8983a79. This result uses the ordinary source, paired-prime, graph and filtered-inverse arguments of `paper/affineswitch.tex` and the ordinary-column part of `packet:kernel` in `paper/finalpacket.tex`. Its starting condition is exactly a finite conclusion on one twist. The amplification has no further dependency on the marked interpolation, the auxiliary order or a finiteness conjecture.

## Statement

Work over the working field $k$, with $\mu_3\not\subset k$. Put $K=k(\mu_3)$, $F=\mathbb Q_3(\mu_3)$ and $A=J_{t_0}$. Use `mastersetup.tex` for the two signs, $A_0=J_t,\ A_1=J_t^\chi$, the geometric $\lambda=\sigma^2-\sigma$ with $\lambda^2=-3$, and the identification of the common residual module $M=\ker\lambda$ and the class $\eta$ under twists. Let $L/k$ be a finite Galois extension containing $K$ splitting $M$ and through which $\eta$ factors. Assume there is a split scalar place in the old support with oriented inertia $\delta\in\Gamma_L$ acting by $\sigma$ on $A$'s Tate module. This is one of the retained scalar inertias in the construction.

Suppose at $t_0$ the following hold.

* The direct sum of the two residual isogeny Selmer groups modulo their target-torsion Kummer images has odd dimension.
* The two ordinary residual images through length $d\ge 1$, together and modulo those torsion images, are contained in the line of the class $\eta$ in sign zero, with $\eta$ in that Selmer group.

Call these two properties the finite condition at length $d$. Length $a$ in sign $i$ uses $T_i/\lambda^a T_i=A_{i+a-1}[\lambda^a]$ and projection to $A_i[\lambda_i]$. See [C02](../C02/fixed-twist.tex) for why the finite condition forces $\eta$ nonzero modulo torsion, with divisible image $\alpha_t\in\mathrm{Sha}(J_t/k)$ and
$$
 \operatorname{rank}J_t(k)+\operatorname{corank}_3\mathrm{Sha}(J_t/k)[3^\infty]=1. \tag{1}
$$
Here $\alpha_t$ is the class of the Albanese torsor $T_t$ of the Fano surface, by `mastergeo.tex`.

**Amplification.** There are $u_1,u_2,\dots \in k^\times/k^{\times3}$, independent even over $K$, such that **every** finite combination $t_c=t_0\prod_i u_i^{c_i}$, $c_i\in\mathbb F_3$, satisfies the same finite condition at the same $d$. The support of each $u_i$ in valuations modulo three consists of exactly
$$
 12N\quad\text{new split good primes},\qquad
 D=2d-1,\quad e=\lceil d/2\rceil,\quad
 N=3^{e+\lfloor\log_3 D\rfloor}.
$$
These supports are disjoint. At a prime in one support every other $u_j$ is a local cube. All the $u_i$ are local cubes at any prescribed finite set of old places, which includes the place of $\delta$, the places over three, ramification of $L$ and bad reduction of $A$. We can also arrange that at each fixed place all sufficiently late $u_i$ are local cubes.

Write $K_n=K(\sqrt[3]{u_1},\dots,\sqrt[3]{u_n})$, with $K_0=K$, and $K_\infty=\bigcup_n K_n$. Then $G_n=\operatorname{Gal}(K_n/K)=(C_3)^n$, every decomposition group over $K$ in this tower is cyclic of order at most three, and $A(K_\infty)_{\rm tor}=A(K)_{\rm tor}$ can be required. For every $n$ there is an $F[G_n]$-isomorphism
$$
 \left(A(K_n)\otimes_{\mathbb Z}\mathbb Q_3\right)
 \oplus\left(T_3\mathrm{Sha}(A/K_n)\otimes_{\mathbb Z_3}\mathbb Q_3\right)
 \simeq F[G_n]. \tag{2}
$$
In particular
$$
 \operatorname{rank} A(K_n)+\operatorname{corank}_3\mathrm{Sha}(A/K_n)[3^\infty]=2\cdot3^n. \tag{3}
$$
Each of the following is equivalent to the others at the same $n$.

1. $A(K_n)$ has positive rank.
2. $\operatorname{corank}_3\mathrm{Sha}(A/K_n)[3^\infty]<2\cdot3^n$.
3. $T_{t_0}(K_n)\ne\varnothing$.
4. $\alpha_{t_c}=0$ over $k$ for some $c$ supported on the first $n$ indices.

Any one gives $X(k)\ne\varnothing$ by `fano:point`. If $k$ is the quadratic working extension of the original field, a $k$-point suffices by the quadratic secant argument. Thus insolubility would force $A(K_\infty)=A(K)_{\rm tor}$ and the **second summand alone** to be the regular representation at every finite stage. This supplies a weaker sufficient input than finiteness for the initial twist. For example it suffices that the normalized coranks in (3) have lower limit strictly below two when divided by $3^n$, or that there be a single point of infinite order anywhere in the tower.

## Proof of a simultaneous ternary step

Start with a finite list of twists already satisfying the condition, all identical locally at $\delta$ with scalar inertia $\sigma$. Enlarge $S$ to include all their bad places and the previous supports, any additional fixed places, and enough good places to kill the $S$-class group of $L$ modulo three. Only now vary the number $R$ of new blocks. Use the single reference $\delta$, with its unramified column supported at one distinguished old place as in `affineswitch:sources`. Require every new Frobenius to agree with $\delta$ on all old data needed for the graphs, the unrestricted residual cocycles in both signs, and the preceding Kummer characters $u_j$. These characters are trivial on $\delta$, so every new prime splits in the preceding tower. All these specifications are on one finite quotient before choosing the new blocks. The quotient for the old data is unramified at the candidate primes. The source construction allows zero cross readings between blocks.

Give each block six pairs of this one type. In `affineswitch:duplicate` use zero matrix on the pair-constant part and $I_6\otimes U+T_6\otimes1$ on the pair-antidiagonal, with $T_6$ symmetric irreducible of degree six. This construction in the regular group ring works for both signs of $M$ and both choices $\varepsilon=\pm1$ in the following paragraph. Indeed no endomorphism $\varepsilon I-U_{M_s}$ of the five-dimensional residual module can have an eigenvalue of degree six. The unknown self readings modulo scalar are handled by the paired-prime lemma independently of the number of blocks, which here is finite.

Let $A_b=\sum_{q\in b} B_q(1)$ in the cyclotomic scalar module, using the sources of that section. It has residue one at each of the twelve primes in block $b$, zero distinguished Frobenius readings at all fresh primes, and zero old local class by balance. Consider the two **separate binary** families with scalar change $\varepsilon\sum_b a_b A_b$ for $a_b\in\{0,1\}$. The sign $\varepsilon$ is common to a family. At an active prime the graph of `affineswitch:graph` is
$$
 X(F_q)=\frac{R(F_q)-1}{\sigma^\varepsilon-1}X(\tau_q).
$$
The denominator generates $(\lambda)$ in either case, and the residual operator is $\varepsilon I$ since $R(\delta)=\sigma$. At an inactive prime the graph is $X(\tau_q)=0$. Thus the residual inverse on a block uses $\varepsilon I-C_{M_s}$. It sends the type-constant readings $z(\delta)$ to the type-constant array $\varepsilon z(\delta)$, balanced because $12=0\bmod 3$. It is invertible on both pair summands. The continuation is bijective on the unrestricted residual classes satisfying the fresh graphs and preserves all old localizations. On $\eta$ it is literal since $\eta(\delta)=0$.

For the torsion quotient, the old scalar inertia cuts out exactly $M_s$ among the geometric three-primary torsion fixed by that inertia, and the global residual action is unchanged. Thus target three-primary torsion in each sign is unchanged. For an invariant target element $p$ the Kummer cocycle of a division of $p$ has reading $p$ at $\delta$ in the residual coordinates, since $(\sigma-1)/\lambda\equiv1\bmod\lambda$. Changing twist adds the scalar cocycle $\varepsilon\sum_b a_b A_b$ multiplied by $p$ in the source residual module, up to a coboundary. Indeed the difference on the geometric division point is $(\sigma^{\varepsilon\sum a_b A_b(g)}-1)$ applied to its old translate, and the target point is fixed. Multiplication by $p$ is equivariant from the cyclotomic scalar module to that source. This is exactly the source correction obtained from the inverse on constants. Prime-to-three torsion contributes zero. Hence the same torsion subspaces are identified.

Now retain, for every old twist and both $\varepsilon$, the entire finite rectangular matrix of ordinary unselected outputs through length $d$ in `packet:kernel`. We only need its ordinary columns. For precision, here are the ingredients of that use.

* Use representatives for the unrestricted old residual $H^1(k,S,M_s)$, continued by the inverse just described. Project the differential onto residual two-coboundaries and keep the fresh graphs as selected equations. The remaining rows are the strict degree-two classes and the old local discrepancies modulo Kummer. Their number is independent of $R$. Indeed a strict dual degree-one class for the old support restricts to zero over $L$ by the class group condition, hence is trivial at the new split primes. A strict class for the larger support descends since all its fresh inertias are zero. Poitou–Tate gives the equality of strict dimensions. Inflation on old degree two is injective by subtracting the global sources with a primitive's new inertia readings.
* An exact right inverse for the lifted leading equations is affine in the $a_b$. This follows from the blockwise residual formula with $\varepsilon I$ on active constants and zero cross readings, lifting the source evaluations as in `affineswitch:inverse`. The higher error raises filtration strictly. A differential or local scalar transport using $\ell$ distinct labels costs at least $\ell$ orders because each change is congruent to one modulo $\lambda$. A fresh error costs at least one order and uses only its own label. In the finite inverse series each positive order $\ell$ therefore adds at most $\ell+1\le 2\ell$ labels, including the inverse. The initial continued column has at most one label. At grade $j$ the support bound is $2j+1$. This proof works unchanged for the negative scalar family, using $(\sigma^{-1}-1)/\lambda\equiv-1$. Equivalently modulo $\lambda^d$ every matrix entry is a sum of terms each depending on at most $D=2d-1$ bits. This formulation uses addition in the finite coefficient group and avoids assuming additivity of separate digits.
* The kernel represents all ordinary Selmer lifts at each activated pattern. Vanishing of the outputs gives a true lift by the first nonzero error argument in `affineswitch:fixed`. Conversely subtract a continued residual column combination and a lifted coboundary from any solution. The selected equations still hold, so division by $\lambda$ and iteration in the opposite sign recover the full lift in the kernel. Consequently equality of the whole rectangular matrix at two patterns preserves the residual images, including the identification just checked on torsion and on $\eta$.

Combine the matrices as a function $f(a)$ into one finite additive group of exponent dividing $3^e$ since $\lambda^2=-3$. Its order has a bound independent of $R$, with the finite old list and $S$ fixed. Boolean inclusion-exclusion gives
$$
 f(a)=\sum_{|I|\le D} c_I\prod_{b\in I} a_b,
 \qquad c_I=\sum_{J\subseteq I}(-1)^{|I|-|J|}f(1_J).
$$
Color the subsets of each size $1,\dots,D$ by the corresponding coefficient. By successive finite Ramsey applications, for sufficiently large finite $R$ there is a set $B$ of $N$ blocks monochromatic separately in each size. For $1\le j\le D$ one has
$$
 v_3\binom Nj\ge v_3(N)-v_3(j)\ge e
$$
by $\binom Nj=(N/j)\binom{N-1}{j-1}$. Therefore $f(1_B)=f(0)$ simultaneously for every old twist and for both signs. The Kummer class corresponding to $\sum_{b\in B}A_b$ is the required $u$. It has exactly the stated valuation support. Both $tu$ and $tu^{-1}$ preserve the finite condition for every old $t$. Neither the number of candidate primes nor the number of colors needs a uniform bound in successive steps. The number **used** per step is uniform.

At step $i$ take the old list of all $3^{i-1}$ previous products, and include the first $i$ places of an enumeration in the local-cube constraints. This proves the amplification by induction. Independence over $K$ follows from the private valuation at a split prime per generator. At a ramified prime the other characters vanish, and at an unramified prime the decomposition group is procyclic of exponent dividing three. In fact $K_\infty$ is disjoint over $K$ from every extension unramified outside the fixed old set, since each nontrivial cubic subextension ramifies at a private prime and every nontrivial intersection contains a cubic subextension.

For torsion stability fix two good places of $K$ of different residue characteristics and require their restrictions to split in the tower over $K$. Let $m$ be the product of the two orders of the special fibres' rational point groups. Reduction at each place is injective on prime-to-residue-characteristic torsion, so $m$ kills all the torsion in $A(K_\infty)$. Include places over primes dividing $m$ among the old exclusions from the outset. Then $K(A[m])/K$ is unramified outside the fixed old set by good reduction and the finite étale multiplication kernel away from $m$. Disjointness gives the claimed equality of torsion groups. These choices precede all the steps above.

## Proof of the regular representation and the criterion

For a number field $H$ and an abelian variety $B$, put $P(B/H)=B(H)\otimes\mathbb Q_3$ and $V(B/H)=T_3\mathrm{Sha}(B/H)\otimes\mathbb Q_3$. For finite Galois extensions, restriction identifies each with the invariant subspace upstairs. On the second space this uses that restriction and corestriction preserve local triviality and satisfy the degree and norm identities on cohomology, then on Tate modules. The extension degree becomes invertible over $\mathbb Q_3$ even for our cubic extensions. No descent assertion on integral divisible subgroups is needed.

For $B=J_{t_c}$, the two eigenspaces of $\operatorname{Gal}(K/k)$ on either space over $K$ give its versions over $k$ for $B$ and $B^\chi$. Their dimensions agree because $\lambda$ is an isogeny. Both spaces over $K$ carry the $F$-action via $\sigma$, so by (1) their combined dimension over $F$ is one. Over $K_n$ identify $J_{t_c}$ with $A$. The transported action of $g\in G_n$ is $\sigma^{\psi_c(g)}g$, with $\psi_c$ the Kummer character of the ratio. Its invariants correspond on the untwisted space to the $\sigma^{-\psi_c}$-eigenspace. These characters as $c$ varies are all the characters of $G_n$ over $F$, exactly once. Decomposition over this splitting field of characteristic zero gives (2) and (3).

Positive rank upstairs therefore means positive rank of some $J_{t_c}$ over $k$. By (1) and divisibility this implies $\alpha_{t_c}=0$. Conversely if $\alpha_{t_c}=0$, the non-torsion residual mark forces positive rank by the Kummer sequence. The geometric identification over $K_n$ sends all the marked classes to the same $\alpha_{t_0}|_{K_n}$, so (4) of the list implies (3) of the list.

For the last implication suppose $\alpha_{t_0}|_{K_n}=0$. The residual class $\eta$ stays nonzero there. Restriction from $k$ to $K$ is injective on three-torsion by degree two, and $L\cap K_n=K$ means the same cocycle of $\operatorname{Gal}(L/K)$ inflates injectively over $K_n$. This Kummer class cannot come from torsion. The retained inertia $\delta$ belongs to $\Gamma_{K_n}$ since its old place splits in $K_n/K$. Every three-primary torsion point fixed by it is killed by $\lambda$, and the Kummer cocycle for such a rational target point reads that point on $\delta$. Coboundaries read zero there, as does $\eta$. Thus a global target point giving $\eta$ must be of infinite order. This completes all the implications.

## Scope

The resulting tower is very specially chosen. A rank theorem for some unrelated infinite extension, or even for the compositum of all cyclic cubics, would not by itself give rank in this tower. The argument establishes a conditional obstruction to insolubility, without establishing positive rank independently of the external arithmetic input. It gives no density by height and supplies no upper bound on the stage of a successful rank test. The finite condition alone supplies a residual line at all lengths in both of the possible rank/corank cases.
