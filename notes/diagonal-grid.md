# Single-prime control for a secondary pairing grid

21 December 2026. Working lemma for the arithmetic input to a higher pairing. This note does not assert the higher pairing formula.

Use the notation of [diagonal-independent.md](diagonal-independent.md). In particular $k=\mathbf Q(\sqrt{73})$, $K=k(\zeta_3)$, $k$ has class number one and $\delta$ is complex conjugation over a real embedding of $k$. Put $\kappa$ for the mod-3 cyclotomic character. Take real cube roots for defining all Kummer cocycles $a_y$ in $\mu_3$, so $a_y(\delta)=0$. In coordinates the chosen generator of $\mu_3$ identifies its additive group with $\mathbf F_3$, and $\mu_3^{\otimes2}$ with the trivial module.

Let $s$ be an anchor prime generator, over a prime split in $K/k$, away from $2,3$. Let $P$ be a finite space of classes that are units at $s$. Fix finitely many $x\in P$ that are cubes at $s$. Let $\Sigma$ contain the places dividing $2,3,s$, the old supports, all archimedean places, and enough additional places to detect the units of $k$ modulo cubes. Such places exist by Chebotarev, since a noncube of $k$ stays a noncube over $K$. Additional marked places, including previously chosen primes, may be added throughout.

**Lemma.** Choose tame inertia $\tau$ at a fixed place over $s$ with $a_s(\tau)=1$. There are arbitrarily many primes $q$ with generator $t$ satisfying the following conditions.

1. $t$ is a cube at every old place in $\Sigma$. At $q$, $K/k$ splits, $P$ consists of cubes, and $s$ is a noncube.
2. For every chosen $x$ there is a cochain $\ell_{t,x}:G_k\to\mathbf F_3$ with
$$d\ell_{t,x}=-a_t\cup a_x.$$
Over $K$ this cochain is unramified away from $\Sigma\cup\{q\}$, is a multiple of $a_x$ at every old place, and vanishes identically at both places over $q$.
3. In a sequence of such choices, impose also that each new $q$ splits the earlier $t$ as cubes, and that each earlier $\ell_{t,x}$ vanishes on both decomposition groups over the new $q$. All pairs of new primes then see one another's generators as cubes and all other corresponding $\ell$ as zero.
4. These requirements use the Frobenius $\sigma=[\delta,\tau]$ on suitable finite data. One may multiply it by any element of $\gamma_3(G_K)$, the third group of the lower central series of $G_K$. Any further finitely many conditions realized by the same element on finite Galois quotients can therefore be imposed as well.

**Proof.** For each $x$ use the module $M_x$ with coordinates $(r,z)$ and action
$$g(r,z)=(r+a_x(g)\kappa(g)z,\ \kappa(g)z).$$
Its determinant is $\kappa$, and the determinant pairing identifies it with its Tate dual. To construct an $M_x$ cocycle impose zero localization in cohomology at $\Sigma$, unramifiedness outside $\Sigma\cup\{q\}$, and at $q$ prescribe only inertia, with value $(0,1)$ on a tame generator normalized by the Kummer character of a uniformizer. The Frobenius chosen below acts trivially on $M_x$ at $q$.

Use the [Poitou–Tate comparison of Selmer structures](https://wstein.org/misc/sagedays18_papers/howard-the_heegner_point_kolyvagin_system.pdf#page=6), with strict conditions at $\Sigma$ and unramified conditions elsewhere, relaxed to unrestricted only at $q$. The obstruction is the pairing at $q$ against all dual classes unramified away from $\Sigma$. This is a fixed finite-dimensional list, independent of $q$. Normalize representatives $b$ to be zero on $\delta$, possible by the prime-to-three order of $\delta$. On $M_x$, $\tau$ acts trivially and $\delta$ acts by $(r,z)\mapsto(r,-z)$. Thus
$$b([\delta,\tau])=(\delta-1)b(\tau)\ \in\ \{0\}\oplus\mathbf F_3.$$
The determinant pairing with $(0,1)$ therefore vanishes. This is exactly the local obstruction because the other class is unramified and evaluation of its Frobenius against the tame inertia vector gives the local pairing up to nonzero scalar. Over $K$ each cocycle and the module action together factor through a subgroup of the semidirect product of the additive group $M_x$ by the upper unipotent group of order three, of nilpotency class at most two.

Choose the Frobenius at $q$ in these fields as specified. The commutator $\sigma$ fixes any abelian extension of $k$ and acts trivially on the cube roots of all the units at $s$ in our finite list. It has $a_s(\sigma)=-2a_s(\tau)=1$. Include a narrow ray class field over $k$ guaranteeing a generator $t$ in the cube class of 1 at $\Sigma$. Include prior generators in the list of units at $s$ and prior cochain fields. Prior $\ell$ vanish over both places at $s$ since the corresponding $x$ are cubes there. The associated two-dimensional cocycles vanish on $\tau$, which also acts trivially on their modules. They therefore vanish on $\sigma$. These choices all persist under $\gamma_3(G_K)$ perturbation. Chebotarev chooses a prime with this Frobenius, choosing a place in the finite compositum to realize the actual element. Conjugation by $\delta$ carries local vanishing to the other place over $q$. At an unramified prime splitting $t$ and $x$ as cubes, vanishing on Frobenius is vanishing on the full decomposition group.

Poitou–Tate now gives a cocycle $(Y,z)$ for each $x$. Its lower coordinate $z$ has Kummer class $t$, since it has valuation 1 modulo 3 at $q$, valuations 0 modulo 3 elsewhere, and is zero locally at the unit-detecting places. Here we use the trivial class group. Choose a coboundary to get $z=a_t$ exactly. Then
$$\ell_{t,x}=a_t a_x-Y,$$
where juxtaposition denotes the pointwise product, has the asserted differential. At old places over $K$, $a_t=0$, and localization of $(Y,a_t)$ is a coboundary, so $\ell$ is a multiple of $a_x$. At the new prime $\ell$ is unramified since $a_x$ vanishes and $Y$ has zero inertia. At both places over $q$ it has identical Frobenius value by our choice of real roots and $(Y,a_t)(\delta)=0$.

To see that this value vanishes, work over $K$ and apply reciprocity to the two-cocycle
$$\ell_{t,x}\cup a_t + a_t\cup(a_t a_x-\ell_{t,x}).$$
The differential vanishes by the product rule. At old places $a_t=0$, and elsewhere except over $q$ the cocycle is unramified. At each place over $q$ the class equals $2\ell_{t,x}\cup a_t$ by graded commutativity. The two local invariants are equal by conjugation, using values in $\mu_3$ and the naturality of the invariant. Their sum is zero. The cup of an unramified character with a uniformizer detects its Frobenius value, proving the vanishing. This proves the lemma.

**Use for first lifts.** On restriction to $K$ write a first lift of $x$ in the two-dimensional $D_{m_0}[3]$ module in coordinates $(\gamma_x,a_x)$ with $d\gamma_x=-c\,a_{m_0}\cup a_x$ in the normalization of the cubic twist, or with a fixed twist-independent term as well. Under $m=m_0\prod_{i\in I}t_i$, the lift
$$\big(\gamma_x+c\sum_{i\in I}\ell_{t_i,x},a_x\big)$$
has the new differential and satisfies the local 3-Kummer conditions if the base lift did. At old places the comparison by cubic roots is allowed because each $t_i$ is locally a cube. A change proportional to $a_x$ in the upper coordinate preserves the condition over $K$: under the identification of the two isogenies by CM, their Kummer images coincide up to a scalar, and $x$ already lies in that image. At the added primes all $\ell$ vanish. Require $\gamma_x$ to vanish there too. For the normalization with upper coordinate in the trivial module, its value on $[\delta,\tau]$ is zero: take the bottom Kummer coordinate and the extension class zero at $\delta$ by choosing real roots, and use $a_x(\tau)=0$ in the cocycle equation. These data again use only class-two quotients over $K$. At all other places the lift is unramified. Local descent to $k$ is by restriction and corestriction of index two when needed.

The lemma imposes no assertion about the dimensions or radicals of secondary pairings. Those require a separate argument.
