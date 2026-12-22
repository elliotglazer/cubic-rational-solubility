# C25. Varying both projected coordinates on the original affine charts

22 December 2026. This continues [variation.md](variation.md) and [projected.md](projected.md). We work from one seed in the two charts of [C12/result.md](../C12/result.md), with both elliptic points actual, $x_+-x_-=b_0$, $X=ce+\psi r$ mixed, and (15) of [C12/relative.md](../C12/relative.md) for one fixed pair of actual elliptic length-two lifts. Require the seed on the open of the formulas with all inputs, denominators and outputs needed below nonzero. Such a seed is supplied by the construction of C12/support.md under its hypotheses. Use $S_P,P,\Phi,D,\tau,B,\gamma,\epsilon,\delta$ as in the preceding notes. Here $D=\tau I+B$ denotes the mixed first derivative, and the auxiliary field called $D$ in projected.md is replaced below by new fields. In particular $\operatorname{pr}_P D e=-b_0 r-\gamma t$, and the two elliptic derivatives are $\tau\pm\psi$.

## 1. Claim

This time the common first elliptic label is allowed to move, while the two points remain actual and the required difference is unchanged. A single specialization over $k'/k$ of large prime degree $n\equiv2\pmod3$ retains every inherited mixed and projected first Selmer class, the common first-kernel local condition, the coherent (15), all specified finite-place approximation and the signed parity of the seed. The new marked class is $X'=c'e+\psi r$. The changes
$$ Y\longmapsto \Phi'(\operatorname{res}Y)-n\Phi(Y),\quad Y\in S_P^+,$$
can be any functional annihilating the following subspace, simultaneously on the entire indicated space. Put $v_a=b_0+a\psi$ for $a=0,1,-1$. The subspace is
$$
 \left\{Y\in S_P^+:
   Y_r\in\langle b_0,\psi\rangle,\qquad
   Y_t\in\bigcap_{\substack{a=1,-1\\ \gamma\notin\langle v_a\rangle}}
                        \langle v_a,\gamma\rangle
        \right\}.\tag{29}
$$
An empty intersection imposes no condition on $Y_t$. This is the exact annihilator for the commutator changes constructed below.

In particular for **full rotation image**, (29) says $Y_r\in\langle b_0,\psi\rangle$, $Y_t\in\langle\gamma\rangle$. Indeed $v_1$ and $v_{-1}$ in the notation $v_a$ are nonzero multiples of different first two rotation coordinates, so the common span in the intersection is just $\langle\gamma\rangle$. To avoid confusion we write $b_0+a\psi$ directly below. Under the geometric comparison (33) of [C12/projected.md](../C12/projected.md), the seed $\Phi$ is zero on this entire subspace. To see this, use $\operatorname{pr}_P D e$ to remove the $\gamma t$ part, then subtract a multiple of $\psi r$. If a nonzero multiple of $b_0r$ remains, that class belongs to $S_P$ and (33) applies. Thus
$$
 \boxed{\ \Phi'(\operatorname{res} S_P^+)=0\ }\tag{30}
$$
is attainable for full rotations with that geometric input, with no condition on the lower block of $B$. In particular the new $X'$ pairs to zero against the whole inherited mixed space by (31) of C12/projected.md. No finiteness of Sha is needed. Neither the dimension of the new mixed radical nor the vanishing on all new projected tests follows.

## 2. The affine data and their three slopes

Fix the exact affine seed inputs as origin $z=0$ on a general $k$-line of inputs of (3) or (4) of C12/result.md, keeping $l$ fixed in (4). Denote the twist there by $T(z)$ and the actual two $y$-coordinates by $Y_+(z),Y_-(z)$ with the appropriate signed conjugation. Let
$$ u=T(z)/T(0),\qquad w=Y_+(z)/Y_+(0),\qquad
                       w_-=Y_-(z)/Y_-(0).$$
There is a rational function $\rho\in K(z)$ with $w/w_-=\rho^3$, $\rho(0)=1$, by (16) of C12/relative.md or the explicit signed coordinates. This uses only ratios between two points on the **same chart**. Consequently the change of either first elliptic label is $\Delta c=c'-c$, since $c=-x_+-x_-$ and $-2=1$ in $\mathbf F_3$. In fixed kernel conventions $\Delta c$ is the Kummer character of $w$ times one fixed nonzero unit, and $\Delta\tau$ that of $u$ times another. Write $[\,\cdot\,]$ for Kummer characters with the two fixed units understood when reporting slopes.

In the positive chart the multiplicative factors of $u$ are the normalized ratios of $F,H,G$ with exponents $1,1,-2$, and the noncube factors of $w$ are those of $F,G$ with exponents $2,-2$. In the negative chart they are respectively those of $D_1,\bar D_1,L_1$ with exponents $1,1,1$, and those of $D_1,\bar D_1$ with exponents $2,-2$, where $D_1,L_1$ are the outputs named $D,L$ in (4), (8). All omitted factors in $w$ are rational cubes with cube root one at $0$. All ratios of output factors are normalized by their values at $0$. Thus every output root is assigned a slope
$$ a= \frac{\text{coefficient in }\Delta c}
                 {\text{coefficient in }\Delta\tau}\in\{0,1,-1\}.$$
The two separate cubic outputs carry the two opposite nonzero slopes and the third output carries slope zero. Conjugation multiplies the slope by $\epsilon$ since $\Delta\tau$ has odd sign and $\Delta c$ sign $-\epsilon$. The degree-weighted exponent sums in $u$ are $3$ and $12$ respectively, and for $w$ the noncube sums are zero. In particular common homogeneous rescaling adds only cubes.

Choose the line so all output divisors pull back to full-degree separable polynomials with pairwise disjoint roots. This is possible through the fixed origin outside the divisors, since geometrically the cubic outputs split into distinct hyperplanes and the third into distinct rank-four quadrics, all reduced and with distinct components as in C12/support.md §4. Projection from the origin is generically separable in characteristic zero on each component, and directions meeting intersections have smaller dimension. There is no need to force irreducibility of the quadratic restrictions in this argument. Factor the total product over $k$ into monic irreducibles $g_i$ with roots $\alpha_i$, and set $L_i=k(\alpha_i)$. For each chosen component over $K$ the following description holds:
$$
 \begin{array}{c|c}
 a\ne0 & K(\alpha_i)=K_{b_0+a\psi}\\
 a=0 & [K(\alpha_i):K_{b_0}]\le 2.
 \end{array}\tag{31}
$$
Here $K_\eta$ is the field of the indicated additive character over $K$, with $K_0=K$.

For the first row the three roots over $K$ of each output are the three branches of one cube root, with nontrivial angular character by the nonvanishing of the first two rotation coordinates as in C12/support.md §1. Restriction to a general line recovers the angular root by a linear fractional transformation. The sign assignment can also be checked without choosing a Kummer orientation. At the generic valuation $z=\alpha_i$ the scalar has nonzero order modulo three. Each actual elliptic point has first Kummer equal to a multiple of its first torsion derivative. Indeed after adjoining the cubic root of the scalar, reduce on the good constant model. Inertia fixes the reduction in the first kernel, its lift in that kernel exists by étaleness, and the remaining formal point has unique first division in the formal group. This is the same henselian calculation as in C12/support.md §2. Both multiples agree by the unramified difference, and their value equals $a$ by the inertias and $-2=1$. Their difference then gives $b_0=-a\psi$ on the residue field. Since this angular character is nonzero and the root degree is three, the first row follows. For the second row the third-output quadrics are indexed over $K$ by the cube roots of $B_1/\bar B_1$ or $B_1^4$, respectively, with $B_1$ the constant of (3) or (4). Their fields are $K_{b_0}$. At a separated root one recovers this component from the ratio in the determinant equation. Over its field the restriction is quadratic. This proves (31) also when $b_0=0$.

## 3. The cochain formula with a moving label

For $Y\in S_P^+$ put
$$
 C_T=\beta((\psi r)\cup Y),\qquad C_c=-\beta((\operatorname{pr}_P D e)\cup Y),\qquad
 C_a=C_T+a C_c=-(\psi+a b_0)\cup Y_r+a\gamma\cup Y_t.\tag{32}
$$
All are scalar two-cocycles over $K$. Use the trace (24) of [projected.md](projected.md) with the indicated right cup factor in place of $C$, denoting it by $\Xi(\cdot\,;C)$. At old places the local roots for the changes in $u,w$ are always the near-one roots, and their orientation units are included. At probes and output primes below all the old characters used in (32), as well as the full test, vanish. At other places outside the old set the changes are unramified.

For any specialization with these properties and all old branches near $0$, we have
$$
 \Phi'(\operatorname{res}Y)-n\Phi(Y)
  =\Xi_{K'}(u(\theta);C_T)+\Xi_{K'}(w(\theta);C_c),\tag{33}
$$
using the conventions just specified. We verify the change of global and local lifts. Write $N$ for the old global mixed cochain in C12/projected.md (31). Choose identifications via a global geometric cube root of $u$, so the length-two action changes by $1+\lambda\Delta\tau$. Let $\tilde e$ lift $e$ to length two. Before projecting, a valid choice for the new global cochain is
$$ N'(g)=N(g)+\Delta c(g)\ g'\tilde e+\lambda j(g)e,$$
where $g'$ denotes the new action and the scalar cochain $j$ enforces the $p$-image $\eta$ against the chosen new actual elliptic cochains. This is possible by C12/gluing.md (12), because the upper change is $\Delta c\,Q$ on the combined neighbor. The transported lift is useful. The differential of its middle summand at $g,h$ is $-\Delta c(g)\,g'(h'\tilde e-\tilde e)$. Thus after dividing by $\lambda$ and projecting to $P$, the change is exactly
$$ \Delta\tau\cup(\psi r)-\Delta c\cup\operatorname{pr}_P D e.$$
The possible product involving $\Delta\tau$ in the second term is along $e$ and drops out. This gives the right global terms in (33).

For the chosen elliptic divisions multiply the seed values of the two normalized division roots $g_\pm$ of C12/relative.md by $\sqrt[3]w$ and $\sqrt[3]w/\rho$ respectively, using the same global geometric root. Near the seed in local near-one frames both choices continue the old ones, just as in projected.md §2. The discrepancy from the global $w$-root is a **simultaneous** translation by $j_c$ on the two first divisions, using the unit identifying its Kummer character with $\Delta c$. This follows from the same translation character of the normalized roots on the two kernels. The two elliptic length-two representatives change at the bottom by $j_c(\tau+\psi),j_c(\tau-\psi)$, so the compatible mixed local representative changes by $j_c D e$ at the bottom. Indeed their $Q$ contraction is $j_c(2\tau+\tau)=0$. The old local representative has already satisfied (15). The deck change from the near-one $u$ frame to the global one contributes $-j_T X$ at the bottom as in projected.md §2. Here $j_T$ is the root discrepancy using the unit identifying $[u]$ with $\Delta\tau$. Thus the projected global-minus-local correction contracts to $j_T C_T+j_c C_c$, as required. At the ramified branches the test is zero and at all other good places use unramified lifts. This proves (33), including preservation of (15) at old places. At the other places the local proof in C12/relative.md §1 applies with the common first-kernel checks in §5 below.

## 4. Killing the Brauer classes without losing any old linear readings

Choose a finite Galois $F_0/k$ containing the old cochains and characters, all old mixed and projected tests, the output splitting fields, and the usual old finite precision. Choose an old set containing the ramified, bad, denominator, discriminant and leading coefficient places, the primes over three and all supports of the values at $0$. This includes all finite places at which the scalar two-classes (32) could have nonzero local invariant. Outside them the two cup factors are unramified, which gives zero invariant.

Choose $d\in k^\times$ of valuation one at these finite places and at a further prime unramified in $F_0$. Weak approximation suffices. Then $D_*=K(\sqrt[3]d)$ is cyclic cubic over $K$, Galois over $k$, disjoint from $F_0$ over $K$ by its extra ramification, and has local degree three at every indicated place over $K$. Indeed the valuations over $K$ there are one or two. Therefore all the classes (32) vanish over $D_*$ by multiplication of the local invariant by three and the Brauer injection. Define
$$ E_i=K(\alpha_i)D_*.$$
Choose normalized primitives of the $C_a$ on the corresponding $G_{E_i}$, linearly in the old basis of tests, and include their fields and all conjugates in a finite Galois $F/k$ containing $F_0D_*$. Enlarge the protected set for these additional data. No additional Brauer killing is needed, since every new place already had zero invariant.

Restriction of the old simultaneous additive evaluation quotient to $G_{E_i}$ has image exactly that of $\ker(b_0+a\psi)\subset G_K$ for its slope. Indeed the disjoint cubic costs nothing on $F_0$, and the extra degree of at most two in (31) costs nothing on an elementary abelian three-quotient. This is why killing the Brauer classes by the independent cubic is useful. The field $D_*$ is only an auxiliary field in selecting primes. The final field of the construction has degree prime to three.

## 5. Simultaneous primes and specialization

Choose $n$ a prime congruent to two modulo three, larger than $[F:k]$ and at least $\sum_i\deg g_i+5$. Fix any finite list of probes. For each choose an output $i$, a pair $g,h\in G_{E_i}$, and an order $\mu=1,2$. Choose distinct large good primes $p$ of $k$ with designated lifts having Frobenius the image of $[g,h]$ in $F/k$. This is a commutator over $E_i$ and fixes $E_i$ itself, so the chosen prime has a degree-one lift there. It lies over the designated component of the root field $L_i$. The prime is split in $K/k$, and the commutator kills all old additive characters over $K$.

Prescribe monic $P_v$ of degree $n$ split into distinct roots near $0$ at every protected finite place. At one extra good place use a monic Eisenstein polynomial with the $g_i(0)$ units. At each probe use one simple branch near the specified simple root of $g_i$, with exact order $\mu$ at $g_i$, and the other $n-1$ branches near $0$. All local evaluations
$$ r_{iv}=P_v(\alpha_i)/\alpha_i^n$$
are near one at the protected places. At the extra place and probes they are units except at the specified degree-one component with order $\mu$.

For each $i$ we impose the stronger global condition
$$ P(\alpha_i)=\alpha_i^n r_i,\qquad r_i=N_{E_i/L_i}a_i.\tag{34}$$
Choose local inputs for $a_i$ at protected places arbitrarily near one with norm equal to $r_{iv}$. This is possible for $P_v$ sufficiently close to $z^n$, even at primes over three, since the norm of a scalar is its power by the fixed local algebra degree and this power has open image near one. At the remaining indicated places the extension is unramified, so units are local norms. At a probe for $i$ impose the full nonunit order at its specified degree-one lift in $E_i$ and units elsewhere over that local place. It can carry any prescribed value since the component extension is trivial.

Off all these places choose $a_i$ to have just one degree-one prime of order one split completely in $F/E_i$, with all the underlying primes distinct. The ray-class construction of variation.md §3 applies over $E_i$. The local abelian Artin contributions outside the initial small neighborhoods are zero since every specified nonzero order has Frobenius a commutator of two elements over $E_i$. There is no archimedean sign issue in $E_i$ since it contains $K$. The specified local approximations give all the required $r_i$. Their one fresh prime over $L_i$ has valuation one. In particular each such prime of $k$ splits in $F/k$.

Interpolate $P$ using polynomial Chinese remaindering and the free multiple of $G=\prod_i g_i$ as in C12/support.md §4. We can take $P$ monic throughout. The prescribed $P_v$ were monic and the free polynomial may be taken monic of degree $m=n-\deg G$. All coefficients are integral outside the protected places, with the additional probe and Eisenstein congruences. Impose the further nonzero derivative at each fresh designated output by varying the free multiple there, as in [probes.md](probes.md) §1. All finite conditions on the free coefficients are compatible. To retain signature parity with the monic choice, at each real place choose a real polynomial $H_\infty$ of degree $m-1$ with nonzero leading coefficient, with simple roots disjoint from $G$, and either zero or one pair of nonreal roots so that $GH_\infty$ has an even number of nonreal pairs. Approximate arbitrarily large common multiples of these prescribed lower coefficients by the finite congruence lattice as in variation.md §3. After dividing by the common multiplier the monic degree-$n$ polynomials tend to $G H_\infty$ of degree $n-1$. As degree-$n$ binary forms their remaining root tends to the simple real root at infinity. Thus at each real place the number of nonreal pairs for $P$ is even. The complex places require no prescription here.

The Eisenstein condition gives the single degree-$n$ field $k'=k(\theta)$ for a root of $P$. At each probe there is one scalar-ramified degree-one branch of the indicated slope and order. Outside the protected places, probes and extra place the integral monic interpolation and (34) give one nonunit branch of order one at each fresh output prime, and none elsewhere. This follows either by the resultant and derivative test of probes.md or by summing the nonnegative local orders in the norm formula, whose value is one at the designated prime. All the rotation and inherited test readings vanish at the newly ramified places, so (6) of C12/result.md holds for every slope and the old mixed and projected tests survive. The new elliptic coordinates are actual by (3) or (4). The hypotheses on the remaining local terms of (33) now hold. The common (15) persists also at all new places by C12/relative.md §1, since both elliptic lines there are $\langle\tau'\rangle$ and the projection of $D'e$ contains it. All new scalar-ramified primes are split, and the parity proof of variation.md §4 applies. The seed torsion dimensions are assumed as in that note, which holds for the C12 seed with a fresh prime. There are outputs of slope zero and of nonzero slope, so the inertia test for $X'$ being nontorsion still applies.

## 6. Reading the two projected coordinates

For every normalized factor over $K$, with a chosen root $\alpha$ and its monic irreducible polynomial $g$ over $K$, we have
$$
 N_{K'/K}\left(\frac{g(\theta)}{g(0)}\right)
   =N_{K(\alpha)/K}\left(\frac{P(\alpha)}{\alpha^n}\right).\tag{35}
$$
This follows by multiplying $1-\theta_j/\alpha$ over the $n$ roots of the monic $P$. In (34), after base change to $K$ and taking this product, each $i$ yields two norms to $K$, from $E_i$ and its conjugate. If $K\subset L_i$ these correspond to the two conjugate factors of $g_i$ over $K$. Otherwise $K L_i/L_i$ is quadratic and $E_i\otimes_{L_i} K L_i$ has these two components. In both cases use slope $a$ on one and $\epsilon a$ on its conjugate. For $a\ne0$ in the negative chart the field $L_i$ contains $K$ by the disjoint conjugate factors. All cube terms omitted in §2 have roots one at $0$, and all actual old values in (34) are near one. Therefore (35), including the near-one old cube roots, can be used in the trace projection formula (25) of [projected.md](projected.md).

By additivity in the scalar input and in the right cup factor, (33) becomes the sum of relative traces over the $E_i$ and their conjugates with left inputs $a_i$ and their conjugates, multiplied by the corresponding coefficients in $\Delta\tau$, and right cup factor $C_a$ of (32). These coefficients of $\Delta\tau$ are all the same nonzero unit modulo three. On $E_i$ choose the primitive already included in $F$ in §4. As in projected.md §3 the only nonzero contributions come from the designated probe places. At a probe they are the primitive's value at $[g,h]$ times the prescribed valuation, up to the common nonzero constant. The conjugate contribution is identical since $Y$ is positive, $\psi,Y_r$ are positive, $b_0$ has sign $\epsilon$, $\gamma$ sign $\delta$, $Y_t$ sign $\epsilon\delta$ and the slope becomes $\epsilon a$. Thus, writing $(u\wedge v)(g,h)=u(g)v(h)-u(h)v(g)$, the resulting changes are sums of the following functionals with arbitrary coefficients in $\mathbf F_3$:
$$
 \big((\psi+a b_0)\wedge Y_r-a\gamma\wedge Y_t\big)(g,h),
       \qquad g,h\in G_{E_i}.\tag{36}
$$
This calculation does not require primitives over the original field $K$. The normalization of the prime generators as norms from the independently chosen cubic is essential to this proof.

For slope zero, the evaluation space is that of $\ker b_0$ on all old coordinates by §4. Since $\psi$ does not vanish there, the common kernel of these functionals is $Y_r\in\langle b_0,\psi\rangle$. For slope $a=\pm1$ the character $\psi+a b_0$ vanishes on $\ker(b_0+a\psi)$, so only $\gamma\wedge Y_t$ remains. When $\gamma$ is nonzero there its kernel is $Y_t\in\langle b_0+a\psi,\gamma\rangle$. If $\gamma$ vanishes there this slope imposes no constraint. These are precisely (29). For $\epsilon=-1$ a conjugate slope may come from the same orbit $i$. One can use the conjugate as the chosen lift for any new prime. Equivalently the linear conditions on a positive test are conjugate and hence the same. Finite-dimensional duality and the simultaneous prime choices prove the claim.

**Scope.** The entire calculation is on an inherited space. A projected test whose coefficients first appear over $K'$ cannot be incorporated in the old evaluation quotient in §4. In particular (30) needs a further argument to imply vanishing on $S_P^{\prime +}$ in C12/projected.md (32). Also the alternating form on the full mixed space may have other radical elements. These issues remain even when all assumptions for (30) hold.
