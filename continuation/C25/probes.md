# C25. Eliminating the classes from the preceding field and fixing the possible extra coefficients

This continues `result.md` with the same notation, initial hypotheses and finite-place version of the interpolation in `../C12/support.md`. Use its archimedean estimate only when archimedean approximation of actual points is also desired. The probes below occur *inside* the construction of the final field, before the choice of the output primes. No subsequent change of twist is made.

Let $K=k(\zeta)$ denote the positive field **before** the last specialization, $k'=k(\theta)$ the final field, and $K'=k'K$. Work on $G_K$ for the following vector spaces over $\mathbf F_3$. Write $M$ for the constant first kernel on the mixed threefold, in the ordered basis $e,r,t$ of C12. Put $V=\operatorname{im}(v_1,v_2,v_3)\subset\mathbf F_3^3$ and $V_{\rm ax}\subset V$ for the span of the coordinate axes contained in it. Write

$$D_W=\tau I+B,\qquad B e=-(v_2-v_1)r-v_3 t.$$

Here $\tau$ over $K'$ is the mean elliptic first digit of the final twist. The operator-valued character $B$ is defined over $K$ before specialization since the common scalar cancels. Let

$$C=\{w\in M:B(g)w=0\text{ for all }g\in\ker(v)\},\qquad e\in C.$$

Write $S=\operatorname{Sel}_\lambda(W/K')$, $U=D_W M$ the torsion Kummers, and $H=H^1(K,\mathbf F_3)$ without prior ramification restrictions. The actual mixed class is $X=c e+\psi r$ with $\psi=v_1+v_2$ and $c$ as in `../C12/gluing.md`.

**Proposition.** We can achieve the desired mixed parity of `result.md`, both actual elliptic points and all the first common local conditions there, with the additional bound

$$\dim \frac{ S\cap\big( (\operatorname{res} H)\otimes M+\tau M+c M\big)}{U+\langle X\rangle}
 \le \dim C-1+3\dim(V/V_{\rm ax}). \tag{15}$$

In particular if $V=\mathbf F_3^3$ and the lower $(r,t)$ block of $B|_{\ker v}$ has trivial common kernel, this intersection is **exactly** the four-dimensional space $U+\langle X\rangle$. The pure restriction part of $S$ is then zero. The latter vanishing holds for $V=\mathbf F_3^3$ regardless of $C$. There is no finiteness assumption for these assertions. The statement is about the old space plus the two moving characters, and places no bound on all characters of the new field.

## 1. Keeping the old space finite

Choose $n$ a sufficiently large prime congruent to $2\bmod3$. This is possible even by the elementary Euclidean argument for primes congruent to $2\bmod3$. At any additional probing prime of $k$ prescribe $P$ to have *one* root near $1$, where the requested scalar ramifies, and the other $n-1$ distinct roots near $0$, where all outputs are units. This is compatible with the affine line as in §3 of `result.md`. For its parity adjustment one may do the same or omit that one root, changing the dimension difference by $3-2m_+$ instead of $n(3-2m_+)$. The local Artin calculations now refer to one branch, with the same conclusions.

At a designated new output prime $p$ of a polynomial $g_i$, force the scalar-ramified place of $k'$ to have local degree one. Indeed the specified prime of the root field has absolute degree one, so there is a specified simple root $a_i$ of $g_i$ modulo $p$, and $P(a_i)=0\bmod p$ by the determinant norm calculation. In the interpolation $P=R+GH$ from `result.md`, vary $H(a_i)$ modulo $p$ to avoid $R'(a_i)+G'(a_i)H(a_i)=0$. This is one exclusion, since $G'(a_i)$ is a unit, imposed after the prime generators are known, simultaneously at all the pairwise distinct output primes. One may instead use this argument over the original C12 line whether or not it carries extra probes. Even with the archimedean point approximation of C12 the extra exclusions cost only bounded coefficient errors. Namely take a nonzero rational integer $A$ divisible enough to preserve all old finite congruences under $H\mapsto H+jA$. Choose all new primes over rational primes greater than the number $m$ of output polynomials and not dividing $A$. Each exclusion removes at most one of the choices $0\le j\le m$, so one choice works and the perturbation divided by the archimedean scale $Y$ tends to zero. In the finite-place version of §3 of `result.md` simply apply the same argument to preserve signatures. Hensel gives a degree-one branch. Its output order is one and all other branches have order zero by the resultant calculation. Over a prime of $K$ the same distinguished branch is still degree one, and the other degrees sum to $n-1$, prime to three.

Let $S_0$ be the finite set of original places on $K$ including the correction data, above three, all bad places and ramification of the original data. Enlarge it to include the support of the constants. All later exceptional denominator and resultant places have unit-output prescriptions. At a place outside $S_0$, there is at least one extension place of degree prime to three at which the scalar is unramified modulo cubes. If there is a distinguished scalar-ramified branch use the sum $n-1$ just proved. Otherwise use the sum $n$. The moving characters $\tau,c$ are unramified on that branch by their formulas and good reduction. Consequently any

$$Y=\operatorname{res} y +\tau u+c w\in S,\qquad y\in H\otimes M,$$

must have $y$ unramified at that place of $K$. Indeed an inertia character ramified of order three would remain ramified under a local extension of degree prime to three, since the ramification index is prime to three. Thus $y$ belongs to the finite space $H_{S_0}\otimes M$, where $H_{S_0}$ consists of characters unramified outside $S_0$. This reasoning is uniform in subsequent choices. In particular the probing primes themselves do not enlarge the old space. The class $B$ is unramified outside $S_0$.

## 2. Local probe types

Take a good prime split in $K/k$ with chosen positive Frobenius $g$. Prescribe $v(g)=0$ or a nonzero multiple of a coordinate vector in $V$. Use a scalar-ramified branch of valuation two at a single output and unit outputs on all other branches. The allowed inertia ratios $a$ there, defined by $c|_I=a\tau|_I$, are

| $v(g)$ | $a$ |
| --- | --- |
| $0$ | $0,1,-1$ individually |
| $(u,0,0),\ u\ne0$ | $1$ |
| $(0,u,0),\ u\ne0$ | $-1$ |
| $(0,0,u),\ u\ne0$ | $0$ |

To verify that these rows can actually be imposed, use (3) or (4) of `../C12/result.md` in the split algebra. For $v_1=v_2=0$ both angular classes $b$ and $[A/\bar A]$ vanish. For $a=0$ make $V_0/U_0$ a scalar unit in (3), with both imaginary parts nonzero, where $U_0,V_0$ denote the auxiliary cubic variables. This is possible since $B_0^2(s/q)^3$ can be made scalar, with $B_0$ the constant called $B$ by C12. Perturb one component by a factor $1+\pi^2$ to make the determinant have order two. When $b=0$ globally one may start with $s=q$ to use $h_0$. In (4) set $N(U_0)=N(V_0)$ with both $D$ components units, then perturb as in §2 of `result.md`. In the split algebra there are at least $(|\kappa_p|-1)/3$ norm-one cube choices, so the necessary unit exclusions can be met.

For $a\ne0$ use one of the first two outputs. In (3) the condition for the first or second imaginary part to vanish with unit inputs is vanishing of one of $b\pm[A/\bar A]$, up to sign. Choose the other imaginary part nonzero. The determinant is then a unit, and one component of the vanishing output can be perturbed to exact order two. For (4) the two possible equations are $(U_0)_1=-(V_0)_2$ and $(U_0)_2=-(V_0)_1$. Their cube conditions are the same two classes. Choose only the desired equality, making $L$ a unit since $\bar D U_0-DV_0=L$. Perturb to exact order two. When $v=0$ either choice is possible, with opposite nonzero values of $a$ by the valuation formula for $y$ and $T$ in (7)–(8) of C12. When exactly one of $v_1,v_2$ is nonzero, precisely one vanishing condition is possible and the required sign of $a$ follows from (5) there. At all these places the cubic Artin sums are unchanged, since $\gamma=0$ for any nonunit first output and $\psi=0$ for any nonunit third output. All quadratic signs are split at the probes. Thus the extra local conditions can be used in the same CRT and ray-class construction, including when the $h_i$ split factors are used.

At a designated ramified branch the local Kummer condition is the graph of $D_W$. In particular $X$ has to be the local torsion Kummer of $ae$, so $c(g)=a\tau(g)$ on local Frobenius even with the scalar term included. For $Y$ as above the inertia uniquely specifies the local torsion vector $u+a w$. Hence at that branch

$$y(g)=B(g)(u+a w). \tag{16}$$

This identity uses one chosen component over the split prime. The other component is also covered by the local formulas, and no independence of its data is required.

## 3. Finite simultaneous choice and proof

The finite evaluation space $H_{S_0}$ is stable under the conjugation sign after taking $S_0$ conjugation-invariant. Its evaluation quotient of $G_K$ is elementary abelian, normal over $k$, and includes $v$ and $B$. Choose enough split primes with Frobenius representatives in $\ker v$ to span the corresponding kernel in that quotient. For each representative use the row $a=0$ and at a different prime one row $a\ne0$. Also choose one representative for each nonzero coordinate axis in $V$, using its prescribed row. Chebotarev on the same fixed finite quotient supplies every such prime with a chosen component over $K$. These choices are made *before* the affine line and the final specialization. No Frobenius of a character first defined over $K'$ is being prescribed.

Subtracting $D_W u$ from $Y$ leaves $\operatorname{res} y'+c w$ where $y'=y-Bu$. Equations (16) at $v=0$ force $y'$ to factor through $V$, and $w\in C$. The other probe rows force the values of $y'$ on $V_{\rm ax}$ from $w$. Therefore, modulo torsion, the surviving space has dimension at most $\dim C+3\dim(V/V_{\rm ax})$. The $X$ term is nonzero modulo torsion because two different slopes were imposed (if the kernel is trivial one can still use the two $v=0$ rows). This proves (15). The same proof with $u=w=0$ gives the pure restriction assertion. The lower-block formulation of $C=\langle e\rangle$ uses self-adjointness and $B e=0$ on $\ker v$.

Thus when the right side of (15) vanishes, it would suffice for the mixed part, under the Sha hypothesis of C12 (14), to put the full primary radical inside this constrained space. Indeed its dimension modulo torsion is then at most one and is odd by `result.md`, so its sole surviving line must be $X$. This use of parity no longer requires a separate test of the primary row on $X$, *conditional* on that containment. At present the construction does not establish the containment. A class with even one scalar coefficient outside $\operatorname{res}H+\langle c,\tau\rangle$ is left uncontrolled. In particular disjointness from the initial fixed splitting data alone cannot remove it. The lower comparison (13) of C12 is also necessary for concluding the original first-kernel assertion.

## 4. The lower scalar comparison on the same space

Use $S_\Sigma,\mathcal D,D_0$ of `../C12/gluing.md` §3 on $K'$ *without* assuming any rank condition. Put

$$H_{\rm sm}=\operatorname{res} H+\langle\tau,c\rangle\subset H^1(K',\mathbf F_3).$$

For **all** rotation images in the present setup the same probes give the exact equality

$$ S_\Sigma\cap H_{\rm sm}=\mathcal D\cap H_{\rm sm}=D_0
       =\langle\tau,c,v_1,v_2,v_3\rangle. \tag{17}$$

Indeed $D_0\subset\mathcal D$ follows from both actual elliptic points, their torsion, and the $e$-coordinate of the torsion Kummer of $t$, which is $-\gamma$. Conversely suppose $d=\operatorname{res} y+j\tau+l c$ belongs to $S_\Sigma$. At a good unramified branch every summand in the local sum condition is unramified. The degree argument of §1 proves $y\in H_{S_0}$. At a ramified probe with $v=0$ the two elliptic local lines are $\langle\tau\rangle$. The $e$ row of $B$ vanishes locally by the first column and symmetry, so the mixed projection is the same line. Since $c=a\tau$ there and the unramified line intersects $\langle\tau\rangle$ trivially, $y(g)=0$. These evaluations force $y$ to factor through $V$, proving (17).

In particular if the mixed class is globally Kummer, the actual scalar discrepancy $d$ in (13) of C12 for $a=0$ is harmless whenever one lift has $d\in H_{\rm sm}$. This consequence is unconditional on any finiteness of Sha. The assertion that every discrepancy has this property is neither made nor needed. With $\mathcal D$ as defined in C12 the exact question is whether its image modulo $H_{\rm sm}$ contains that of $d$, since (17) removes the difference. A negative answer to this question concerns the chosen $a=0$ and does not refute the full existential criterion (13).

## 5. What new characters can occur

One can in addition require the Galois closure $L$ of $K'/K$ to have group $S_n$. To arrange this, use another large prime of $k$ split in $K$, avoiding the exceptional primes of all $g_i$. Prescribe $P$ there to have squarefree reduction of factorization type $(2,1,\ldots,1)$ with no root in common with any $g_i$. There are enough residue elements and irreducible quadratics by taking the prime sufficiently large. Then all output evaluations are units and this adds no ramification in the scalar or Artin contributions. The additional Eisenstein prime may also be taken split in $K$. Thus the group over $K$ is transitive of prime degree and contains a transposition. A transitive group of prime degree is primitive, and the graph of all conjugates of the transposed pair has invariant connected components, hence is connected. Its edge transpositions generate $S_n$.

Let $K^{(3)}$ be the maximal Galois pro-three extension of $K$, and $\Omega=G_{L K^{(3)}}$. Let $N$ be obtained from $L K^{(3)}$ by adjoining the fields of all conjugates of $\tau,c$. Then

$$H_{\rm sm}=\ker\left(H^1(K',\mathbf F_3)\longrightarrow
                                     H^1(N,\mathbf F_3)\right). \tag{18}$$

Thus (15)–(17) apply to **all** first characters factoring through the indicated normal field, even allowing arbitrary old pro-three data and conjugates of both moving classes. The fixed positive Tate image on $T'$ is pro-three by trivial residual action. There is no limitation here to some preselected Tate precision.

For a proof, $S_n$ has no nontrivial three-group quotient since it has no quotient of order three. Thus

$$G_{K'}/\Omega=S_{n-1}\times\operatorname{Gal}(K^{(3)}/K).$$

By the same abelianization observation on $S_{n-1}$, a scalar character trivial on $\Omega$ is exactly an old one. For any $y\in H^1(K',\mathbf F_3)$ write $y_i$ for its $n$ conjugates restricted to $\Omega$, indexed by the embeddings. They are well defined since $y$ is a homomorphism invariant by conjugation in $G_{K'}$, and $G_K$ permutes them. Their sum vanishes as the restriction of $\operatorname{cor}_{K'/K} y$. If $y^1,\ldots,y^b$ are independent modulo old characters then these $b$ sum relations are their **only** joint linear relations on $\Omega$. Indeed apply any transposition $(i,j)$ to a proposed relation and subtract. If its coefficient vectors at $i,j$ differ, a nonzero combination $z$ of the $y^a$ satisfies $z_i=z_j$. All its conjugate readings are then identical by double transitivity. As $3\nmid n$, the sum relation forces $z_i=0$, implying $z$ is old, a contradiction.

The two moving classes are independent modulo old ones, by the split probes with $v=0$, $a=0,1$, each with at least one unramified branch. An old class in their span would be unramified at those primes by that branch, so the two ramified readings force both coefficients zero. Now a character trivial on $G_N$ restricts to $\Omega$ in the span of the conjugates of $\tau,c$ by elementary abelian duality. Joint independence applied to a third character proves (18).

More quantitatively, a single scalar class outside $H_{\rm sm}$ generates over $N$, together with its conjugates, an elementary abelian extension of rank $n-1$ with the usual permutation representation on the sum-zero subspace. For $b$ independent such classes modulo $H_{\rm sm}$ the rank is $b(n-1)$. Restriction to $G_N$ removes precisely the two moving families of conjugates in the argument just given. This statement characterizes the missing extension data. It does **not** preclude those families in an actual Selmer group. In particular one cannot count their $n-1$ conjugates as independent classes on the chosen twist over $K'$.

## 6. Checks and next test

`check.py` and `check.txt` in this directory test the local constructions modulo $p^3$ on 280 split charts with at least one angular class permitting a nonunit output ($p=7,13$), and 744 inert order-two charts ($p=5,11,17$). They also check the four sign cases and the kernel of each of the 18 invertible self-adjoint two-dimensional blocks over $\mathbf F_3$. These are tests of the local computation, not of the global ranks. The next arithmetic target is controlling the characters detected by restriction to $G_N$ in the primary radical and in the single scalar lower discrepancy. Neither the signed dimension difference nor the first common local conditions settle these independent assertions.
