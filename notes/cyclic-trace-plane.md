
# Cyclic permutations with the augmentation rotation plane

Working proof, 22 December 2026. This supplements [trace-elliptic.md](trace-elliptic.md), [cyclic-hesse.md](cyclic-hesse.md) and [cyclic-split.md](cyclic-split.md). It proves the elliptic and integral lattice conclusion only. Assume the indicated 3-primary Tate–Shafarevich groups finite.

## 1. Hypotheses and initial marking

Use the Hesse normalization and the notation of cyclic-hesse §§1–3 and trace-elliptic §§1–4. The cyclotomic sign $\chi$ is nontrivial, the three Hesse axes form a cyclic cubic field $L/k$ with generator $\sigma$, and the rotations over $L(\zeta)$ form the augmentation plane
$$
  V_0=\{(a_0,a_1,a_2):\textstyle\sum a_i=0\}.
$$
The transformation from axis to trace rotations is invertible and preserves this plane. The proof works as well with all rotations. With the augmentation plane one cannot use a split Frobenius with a rational flex and nonconstant rotations. Indeed a nonconstant vector of $V_0$ has three distinct entries.

Suppose $X$ has local points everywhere. Use the Hilbert choice of trace-elliptic §1 with the general Hesse equation and the flex-tangent avoidance, omitting the special slope-exclusion place. It gives the initial locally soluble companion $B$, binary sign $\epsilon$ independent of all line data and $\chi$, and companion class $c$. Take $T=\mathrm{Res}_{L/k} E_0$ and $N\hookrightarrow T$ as in trace-elliptic. The degree-three lattice is
$$
       N=\{v\in\mathcal O^3:\textstyle\sum v_i=0\bmod\lambda\}.
$$
The tritangent identities give $\gamma_i-\gamma_{i-1}=\mathrm{res}\,c$, where $\gamma_i$ are the primary Kummers of the three conjugate initial points. Indeed restriction on $H^1(L,\epsilon)$ to the kernel of the signs and rotations is injective, since none of their additive quotients has type $\epsilon$. The cyclic translates of $\gamma_0$ span the two-space $\Gamma=\langle\gamma_0,\mathrm{res}\,c\rangle$. The sum of the coordinates vanishes, hence the three initial points lift through $N^\chi$ by the degree-three isogeny criterion of trace-elliptic §3. The composite norm obstruction is zero already over $k$ since $H^1(k,\epsilon)\to H^1(L,\epsilon)$ is injective by independence of $\epsilon$ from $L$.

Write $F=N[\lambda]$, $\theta$ for that lift's primary class. The projection $F\to V_0\epsilon$ has bottom kernel of character $\epsilon\chi$. The image of $\theta$ on the kernel of all linear data is full. Its projection is the full plane by independence of $\gamma_0,\mathrm{res}\,c$. The shear to the bottom line given by dotting against the trace rotations is nonzero: $(0,1,-1)\cdot(0,1,-1)=2$. Consequently a commutator of a rotation with a translation adjusts the bottom coordinate while preserving all linear readings over $L$, including the prescribed primary and dual scalar evaluations. The central binary inversion is independent and acts by $-1$ on $F,F^*$. With this observation the prime choices and local moves of trace-elliptic §4 work exactly as there. In particular at each added ramified prime require $\theta$ locally zero. This also kills $c$ through the cyclic difference quotient
$$
     l_c:V_0\epsilon\longrightarrow\epsilon,\qquad v\longmapsto v_1-v_0
$$
up to a common nonzero scalar. Equality of classes over $L$ suffices for this identity over $k$ by the same injectivity.

## 2. Euler adjustment and final quotient

Allow a quadratic extension split at the old places as in trace-elliptic to give even initial Euler differences. Recompute $h=\dim(G\cap\Gamma)$ there, where $G$ is the primary Selmer group over $L$ for $E_0$ and $A$ the companion primary group over $k$. At every new ramification prime the whole $\Gamma$ vanishes locally; hence $h$ is unchanged. If $h=1$ the argument in trace-elliptic §§4–5 applies without change. It uses only that the restriction of $c$ misses $G$ and that the trace rotations include a nonconstant vector.

Now suppose $h=2$. Use the same Euler balancing over both fields to achieve differences $(1,3)$ rather than $(1,1)$, possible by equal parity. Add $n$ primes of type $\chi=\epsilon=-1$, split in $L$, killing all the dual groups and then continuing to arbitrarily large $n$. As in trace-elliptic, after this
$$
             \dim A=n+1,\qquad \dim G=3n+3.
$$
In the quotient by $\Gamma$ put $U=\operatorname{im}(\mathrm{res}\,A)$ and $V=\operatorname{im} G$ of dimensions $n$ and $3n+1$, respectively. Write $Z=\sigma-1$. Then $ZU=0$, and $\dim Z^2 V\ge n-O(1)$ by the surjection onto triples of inertia after the dual groups have been exhausted.

Use split moves with $\chi=\epsilon=1$, trace rotation vector $d=(0,1,-1)$ and old evaluations nonzero on $U$, surjective from $V$ to the three scalar coordinates over $L$. These moves preserve both dimensions and both zero dual groups by local reciprocity. The rank argument of trace-elliptic §4 gives
$$
                V\cap\ker Z=0,\qquad \dim(V\cap\ker Z^2)\le1.
$$
Explicitly, the Frobenius and inertia triples of a new element in $\ker Z$ are constant, forcing zero by the distinct slopes. For one in $\ker Z^2$ both triples have sum zero, forcing the inertia into a space of dimension one. The unramified parts of these new subspaces lie in the old ones cut by the evaluation. As long as the first intersection is nonzero require detection on a vector in it. Then while the second has dimension at least two require rank two on two independent vectors there: their $Z$ images are independent and together all four are independent, so this is possible in addition to nonvanishing on $U$, with exactly the bounds of trace-elliptic §4. In particular the success fraction is bounded below independently of $n$, while surjectivity failure has probability $\le13\cdot3^{-\dim Z^2 V}$ and the rank of $Z^2$ on $V$ has not decreased.

Make one more such move at $q$ with the same $d$, detecting any surviving line in $V\cap\ker Z^2$, so both bounds persist. After this move the new $G$ surjects onto all three inertia coordinates there. Indeed the unramified subspace is exactly the old subspace cut by the surjective evaluation, and the dimensions before and after agree. This surjection descends to $V$ since $\Gamma$ vanishes locally.

Choose $v\in V$ with nonzero sum of the inertia triple at $q$ and
$$
                   Z^2v\notin U+Z(V\cap\ker Z^2).
$$
These are two proper subspace exclusions because $\dim Z^2 V\ge3n$. Let $P$ be the span of $v,Zv,Z^2v$ in the ambient quotient. We have $U\cap P=0$, since the fixed space in $P$ is generated by $Z^2v$. Also $V\cap P=\langle v\rangle$: if $aZv+bZ^2v\in V$, applying $Z$ puts $aZ^2v$ in $Z(V\cap\ker Z^2)$, hence $a=0$ and then $b=0$.

In the quotient by $P$ the spaces $\bar U,\bar V$ have dimensions $n,3n$ and the two bounds on intersections with kernels persist. In fact $Z^2 x\in P$ for $x\in V$ implies $x\in\langle v\rangle+(V\cap\ker Z^2)$, and if $Zx\in P$ the second summand has zero $Z$ image by the choice of $v$, so is zero. Now the final linear lemma of three-elliptic §5 applies. Its $n$ common functionals, lifted to vanish on $\Gamma$ and $P$, supply $n$ moves with $\chi=-1,\epsilon=1$, split in $L$, cutting the primaries to
$$
                 A=\langle c\rangle,\qquad G=\Gamma+\langle\alpha\rangle
$$
for any lift $\alpha$ of $v$ in the preceding $G$. Both dual groups stay zero. In particular $\operatorname{cor}_{L/k}\alpha$ has nonzero inertia at $q$, which is split in $L$.

## 3. The extra alternating value

By Shapiro regard $G$ as the primary group of $T/k$ with product polarization. The class $\mathrm{res}\, c$ in $G$ corresponds to the diagonal class. Beyond the zero Cassels–Tate row of $\theta$ against the primary group of $N^\vee$, impose
$$
                         \operatorname{CT}_{T}(\mathrm{res}\,c,\alpha)\ne0.
$$
Use the neutral commutator moves of trace-elliptic §5; local acyclicity and the conditions on the common root sign apply to both $N,N^\vee$ and $T$. The lattice rows alone have no obstruction by that argument. An annihilator involving the additional increment, after absorbing nonzero normalization factors, would imply
$$
            y+l_c\operatorname{cor}_{L/k}\alpha=P_0\theta
                 \qquad\text{in }H^1(k,F^*)
$$
for a primary class $y$ of $N^\vee$ and a linear map $P_0:F\to F^*$. Indeed the commutator evaluation of the new increment contracts $\theta$ by $l_c$, and pairs that scalar with the sum of the three coordinates of the other reading by the product polarization. This sum is corestriction. Vanishing of their antisymmetrized pairing for all commutators factors the combined second reading through $\theta$ on the linear kernel by surjectivity. Conjugating gives equivariance, and the central independent inversion removes any inflation by the same argument as in trace-elliptic.

At $q$, $\theta$ is locally trivial. But $l_c\operatorname{cor}\alpha$ is not Kummer on $N^\vee$. As in cyclic-split §4, $T\to N^\vee$ has kernel the diagonal first kernel. A local triple mapping to a Kummer there therefore differs by a diagonal local class from a Kummer on $T$, by exactness in Weil–Châtelet cohomology. The three local slopes on $T$ are $s+u d_i$ for common $s$ and $u\ne0$. In triples modulo constants $l_c=(-1,1,0)$ agrees with a nonzero multiple of $d$. Thus the inertia of the proposed triple is $a d$ for $a\ne0$ and its Frobenius is $b d$, up to the diagonal terms. Its Frobenius discrepancy modulo $\langle\mathbf 1,d\rangle$ is $-ua\, d^2$ with the componentwise square, which is nonzero because $d$ has three distinct entries. This contradiction proves the needed independence, hence a single neutral move achieves the two requirements.

Since the dual Selmer group of $T$ is zero, its opposite $\lambda$ map on finite 3-primary Tate–Shafarevich groups is injective. By duality the primary map is surjective. Its kernel has even dimension by square orders, at most three by the Selmer bound and at least two by the nonzero alternating value. It therefore has dimension two with nondegenerate restricted pairing. The opposite group injects into its orthogonal complement, so the primary map is injective on that image. Consequently multiplication by $-3$ is injective on the opposite group, forcing the opposite group to vanish. Thus $\lambda$ kills the primary group on $T$. The companion conclusion follows as in trace-elliptic from its dimensions one and zero. Finally $\lambda:N^\vee\to(N^\vee)^\chi$ factors through $T^\chi$, since $\lambda N^\vee\subset T$. Hence its 3-primary Tate–Shafarevich group is killed by $\lambda$ and the vanishing row on $N$ suffices. This proves
$$
              B_t(k)\ne\varnothing,\qquad
                      \theta\in\partial_\lambda N_t^\chi(k).
$$
No step here treats scalar-only rotations or a reflected action.