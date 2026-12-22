# Candidate decision algorithm for diagonal cubics with independent coefficient ratios

21 December 2026. Draft for independent checking, extending [diagonal.md](diagonal.md). No claim of priority is intended.

Let
$$
X\colon a_1 x_1^3 + a_2 x_2^3 = a_3 x_3^3+a_4 x_4^3,\qquad
a=a_2/a_1,\quad b=a_4/a_3,\quad R=a_1a_2/(a_3a_4).
$$
Use additive notation for cube classes. Assume $a,b,R$ independent in $\mathbf Q^\times/\mathbf Q^{\times3}$. Equivalently the three $a_i/a_1$ for $i=2,3,4$ are independent. Assume finiteness of the relevant 3-primary Tate–Shafarevich groups over $k=\mathbf Q(\sqrt{73})$. Put $K=k(\zeta_3)$. The independence persists by corestriction. Solubility over $k$ suffices by the line through a point and its conjugate.

Keep $D_m,E_m,\phi,\psi,S_m,C_m,T(m,u)$ of the first draft over $k$. Koymans–Smith (KS) formulas (4.1)–(4.4) hold verbatim for parameters in $k$. For the pairing see [Morgan–Smith, Theorem 1.3, Definition 3.2 and §6.1](https://arxiv.org/pdf/2103.08530) and [Corollary 4.9(3)](https://arxiv.org/pdf/2206.13403#page=14) for the factor two under restriction. The local Kummer images are stable under restriction and corestriction by point norms.

Solubility is equivalent to simultaneous solubility of
$$
T(m,a),\quad T(m',b),\qquad m-m'=R .\tag{A}
$$
The common value $B$ of the binary cubics gives parameters $a_1a_2B,a_3a_4B$, and conversely. The ratios are noncubes, excluding $B=0$ and points at infinity.

Let $W_v(m)$ denote the local $\phi$-Kummer image of dimension $w_v(m)$. At finite $v\nmid3$ it is the unit subgroup for $v(m)=0\bmod3$ and the line spanned by $m$ otherwise as in the first draft. Call these places split or inert according to $K/k$. At split places $W$ always has dimension one. Both completions above 3 are $\mathbf Q_3$ where testing the finitely many smooth projective torsors computes $W$ by compactness and Hensel lifting.

The field $k$ has class number one, unit rank one and only the roots of unity $\pm1$. By Minkowski it suffices to check norms 2,3,4. Use $(9+\sqrt{73})/2$ of norm 2 and $17+2\sqrt{73}$ of norm $-3$. Also $\operatorname{Cl}(K)[3]=0$. The three quadratic subfields have class numbers $1,1,4$ for discriminants [73](https://www.lmfdb.org/NumberField/2.2.73.1), $-3$ and [−219](https://www.lmfdb.org/NumberField/2.0.219.1). So a 3-class has zero norm to all these subfields. Each nonidentity involution acts by $-1$ on it. Multiplying two gives the third and forces vanishing.

## Pairing comparisons

For $u,v\in S_m$ their Kummer cocycles $a_u,a_v$ have zero cup class in $H^2(k,\mathbf F_3)$, identifying $\mu_3^{\otimes2}$ with $\mathbf F_3$. Indeed at each split completion the local image is a line and cup products are alternating. Elsewhere the target local cohomology vanishes by local duality. Restrict to $K$, use Brauer reciprocity, and corestrict. Choose
$$
d g_{uv}=a_u\cup a_v
$$
with $g_{uv}$ on $G_k$ unramified over $K$ outside 3 and the supports of $u,v$, as in the first draft. That argument works since $\operatorname{Cl}(K)[3]=0$, so arbitrary divisor coefficients modulo 3 can be realized by a principal divisor. This construction applies whenever the cup vanishes locally for other reasons too.

Suppose $u,v\in S_m\cap S_\ell$, and $m-\ell$ vanishes locally at a set $Z$ including the places above $2,3$ and the supports of $u,v$. At all other places supporting $m$ or $\ell$ suppose both $u,v$ are cubes. Then
$$
2(C_m-C_\ell)(u,v)=c\sum_{w\not\mid Z,\ w\mid m\ell}\operatorname{inv}_w(a_{m-\ell}\cup g_{uv}),\tag{B}
$$
where $w$ ranges over $K$, support means union of supports modulo cubes, and $c\in\mathbf F_3^\times$ is independent of the twists. Here $a_{m-\ell}$ means the character of the quotient. Use the pairing formula from the first draft with $\epsilon=-c\,a_m\cup g_{uv}$ over $K$, and likewise for $\ell$. At places over $Z$ the local Kummer characters agree literally. The local lift terms cancel using the KS (4.4) comparison between the $D[3]$ sequences. This comparison preserves the local conditions since the ratio of the chosen cube roots defining the two identifications with $E_{1,4}$ belongs to the completion of $K$. At remaining bad places both arguments vanish. At good places use unramified lifts. This proves (B).

## Finite old data

Let $S_0$ contain the rational primes $2,3,73$ and all primes supporting the ratios. Let $S$ consist of the places of $k$ above them. Enumerate assignments of rational local classes $m_v^*,{m'}_v^*$ at $S_0$ differing by $R$ and satisfying $a\in W_v(m_v^*)$, $b\in W_v({m'}_v^*)$ over $\mathbf Q_v$. Extend each pattern to $k$ by restriction. This loses no rational point. Denote the two lists of old local conditions by $W_1,W_2$.

Construct twists $m,m'$ extending the local pattern. Outside $S$ they have the same support and all new support primes split $a,b$ as cubes. Thus $a\in S_m,b\in S_{m'}$. Whether $a\in S_{m'}$ or $b\in S_m$ is determined by the old pattern. When **both** cross-memberships hold, impose
$$
(C_m-C_{m'})(a,b)=0 .\tag{C}
$$
Indeed if a rational point gives genuine twists $m_*,m_*'$ with that pattern then both cross-memberships hold globally for those too. At all new places supporting the genuine twists the primary classes are units, hence local cubes by the ramified local condition. Formula (B) applies to $(m,m_*)$ and $(m',m_*')$ with $Z=S$. The ratios coincide and both genuine pairings vanish on $(a,b)$ by solubility and alternation. This proves necessity and independence of (C) from auxiliary choices. If either cross-membership fails there is no test (C).

Test (C) effectively by the cochain definition. Global finite cochains can be found by enumeration of finite Galois extensions and testing differential equations. Local Kummer lifts can be found by searching for algebraic local points in the required class and taking division cocycles. This terminates since classes are open and algebraic local points are dense in a smooth elliptic curve by étale coordinates and Hensel lifting. Local invariants over $K$ are obtained by comparing with the three multiples of a uniformizer cupped with an unramified generator. Equality up to coboundary is witnessed on a finite splitting extension. Enumerate the three searches in parallel, using finite extensions of the henselization.

## Constructing the Selmer spaces

Start with the space $P$ of cube classes supported in $S$. It has the old prime generators and one unit as a basis. Append finitely many new inert primes with chosen generators, adding their classes to $P$, until both maps
$$
P\longrightarrow\bigoplus_{v\in S} (k_v^\times/k_v^{\times3})/W_i(v),\qquad i=1,2,
$$
are onto.
 Indeed, one can make localization onto the entire direct sum of local spaces. Old generators allow arbitrary valuations, and inert prime generators can have arbitrary old unit classes. Use CRT for a representative, with independent signs at the two places above 3 (signs are cubes), making their product $-1\bmod3$. Impose total positivity. By primes in narrow ray classes there is a prime generator with these congruences. Its absolute norm is $-1\bmod3$, giving inertness. This permits any number of extra inert generators with zero old class as well.

Let $L_i$ be the kernels. If $I_i$ counts the inert places where twist $i$ is ramified, including appended inert primes, then
$$
\dim L_i=I_i+\sum_{v\mid3}w_v(i)-1 .\tag{D}
$$
Each old split prime and each inert unramified prime away from 3 cancels its own valuation by one condition. At the two places above 3 we have $2-(4-\sum w_v)$ and the global unit adds one. Both dimensions have the same parity. Indeed a rational prime inert in $k$ has square norm and so is split in $K/k$ away from 3. The ramified rational prime 73 is $1\bmod3$ and split in $K/k$. Thus each inert old prime occurs in a pair with identical conditions, as do the places above 3. Include enough extra inert generators with zero localization, among them $t_0$ and a final $t$ specified later, that both dimensions are even and at least six.

Choose a functional $\lambda:P\to\mathbf F_3$ killing $a,b,t$ but nonzero on $R$ and $t_0$. This is possible by independence and the fresh valuations. Set
$$
U_i=L_i\cap\ker\lambda,\qquad J=U_1\cap U_2.
$$
Then $t\in J$, the $U_i$ have odd dimension, and $a,b$ belong to $J$ precisely as their cross-memberships permit.

Choose a generator $s$ of a new split prime whose cubic residue functional on $P$ is $\lambda$ at one chosen place of $K$ above $s$. Require that $m=m_0s$ has the prescribed old classes, where $m_0$ is a product of old generators to the prescribed valuations and all appended inert generators to exponent one. Put $m'=m-R$. These are unit congruences on $s$. Fix a narrow principal ray class satisfying them with signs adjusted for splitting. The ray class field over $k$ enlarged by $K$ is abelian over $k$. The Kummer extension of $K$ generated by cube roots of $P$ is abelian of exponent three over $K$, and the nonidentity involution acts by inversion since the classes come from $k$. The intersection is therefore just $K$. Chebotarev gives the desired prime, with a generator in the specified congruence classes by the definition of the principal ray class.

Every Selmer class has support in $S$ and the appended primes and $s$. Subtract a multiple of the soluble parameter $m$ or $m'$ to eliminate the $s$-valuation. The remaining class lies in $P$, satisfies the old conditions and must be a cube at $s$. These conditions suffice as well. Consequently
$$
S_m=U_1\oplus\langle m\rangle,\qquad S_{m'}=U_2\oplus\langle m'\rangle.
$$
The Greenberg–Wiles ratio of each Selmer size to its dual is 3 to the power (D). The global factor is $1/3$, each inert ramified prime contributes 3, the places over 3 give $3^{w_v}$, and all other places give 1. Thus both dual Selmer groups vanish.

In fact $S_m\cap S_{m'}=J$. A common vector of $s$-valuation $z$ gives $zR\in\ker\lambda$ by subtracting $zm$ and $zm'$ respectively, so $z=0$. Thus no common vector involving the two twist directions has been overlooked.

## Controlling the common pairings

Write $\Delta=C_m-C_{m'}$ on $J$. With $t$ and all other inert primes fixed, varying $s$ as above adds the restrictions of an arbitrary alternating form on $P$ to the two pairings on $U_1,U_2$ simultaneously. In particular $\Delta$ is unaffected.

To verify this, choose a basis of $J$, extend it separately in each $U_i$, and take the union, an independent list. Choose cochains $g_{uv}$ just for basis pairs in a common $U_i$. They exist by the cup vanishing already proved. Compare any two $s$ choices by (B), with $Z$ including the inert generators. Only the two split primes being exchanged contribute. At both, $u,v$ are cubes and the two conjugate places have equal invariants. Thus each entry varies by the same nonzero scalar times the difference of the values of $g_{uv}$ at the two Frobenius elements over $K$. The commutator calculation in the first draft prescribes all these entries independently while preserving the Kummer and ray class conditions. Specifically, for $h,j\in G_K$ the value on $[h,j]$ is the negative determinant of $(a_u,a_v)$ on $h,j$. The full Kummer image for $P$ permits arbitrary basis directions. Products of commutators fix both abelian extensions of $K$ already specified. Chebotarev applies in a finite Galois field containing the cochains and all these data.

We choose the last inert generator $t$ so that
$$
\Delta(a,t)\ne0\quad\text{if }a\in J,\qquad
\Delta(b,t)\ne0\quad\text{if }b\in J.\tag{E}
$$
If $u=a$ or $b$ belongs to $J$, then $R\cup u$ vanishes locally in the Kummer sense. At split places in $S$ where $u\ne0$ the two local lines agree and contain $m$ and $m'$, hence $R$. At all other split places both classes are units and at nonsplit places local duality applies. Choose $g_{Ru}$ before $t$ is specified.

In the pairing formula of the first draft for $(u,t)$ over $K$, at every bad place one argument is a cube. At old places it is $t$, at the added inert places $u$, and at $s$ both. Hence
$$
2\Delta(u,t)
=c\sum_{w\mid S}\operatorname{inv}_w(a_R\cup g_{ut})
=c\sum_{w\mid t}\operatorname{inv}_w(a_t\cup g_{Ru}).
$$
Indeed $R$ is a cube at the new inert primes and both factors in the first cup are unramified at $s$. For the second equality apply reciprocity to the cocycle $g_{Ru}\cup a_t+a_R\cup g_{ut}$. At old places $a_t=0$ as a cochain over $K$ even when $g_{Ru}$ is not a local character. At $t$ both old characters vanish, so interchange the factors of the surviving cup by graded commutativity. Elsewhere use unramifiedness. The final expression is a nonzero scalar times $g_{Ru}(\operatorname{Frob}_{K,t})$.

Fix the old ray class for the inert generator $t$ as above. If $\sigma$ is a compatible Frobenius on the ray class field and an extension to the cochain field, multiply it by a product $h$ of commutators of $G_K$. This preserves the ray class and changes the values on $(h\sigma)^2$ by twice their values on $h$, since the targets are trivial $G_k$-modules. Independence of $R,a,b$ gives arbitrary values as needed. Chebotarev now gives (E), with finitely many excluded primes harmless. The order of choices is the earlier inert generators, $t$, $\lambda$, then $s$. The memberships in (E) are known already from the old pattern.

## Linear algebra and conclusion

It suffices to find alternating forms $F_1,F_2$ on $J$ differing by $\Delta$ and extending to $U_1,U_2$ with radicals precisely $\langle a\rangle,\langle b\rangle$. Then the simultaneous commutator prescription realizes the extensions. For each side an extension exists whenever the required vector belongs to the radical if inside $J$, and after passage to the quotient by its line the image of $J$ has a form of maximal possible rank. Indeed pair its possible one-dimensional radical with a new direction in the even-dimensional quotient and add hyperbolic pairs. A weaker rank bound would sometimes suffice.

On any even-dimensional $\mathbf F_3$-space, for any prescribed difference, two alternating forms with that difference can be chosen simultaneously nonsingular. The probability a uniform alternating form is nonsingular in dimension $2e$ is $\prod_{j=1}^e(1-3^{1-2j})$, by successively pairing a basis vector. This exceeds $1/2$ by the union bound on the omitted factors. The same reasoning works on two even-dimensional subspaces for restrictions of a random alternating form and its translate, since each marginal is uniform.

* If neither $a$ nor $b$ is in $J$, take simultaneous nonsingular restrictions on $J$ if even-dimensional or on a hyperplane otherwise, and extend with the required difference.
* Suppose only $a\in J$, interchanging sides and negating $\Delta$ if needed. Impose $F_1(a,-)=0$. If $\dim J$ is odd take simultaneous nonsingular restrictions on a complement of $a$. If it is even, decompose $J=\langle a,t\rangle\oplus H$ with $H\subset\ker\Delta(a,-)$ using (E). Choose simultaneous nonsingular restrictions on $H$. Then $F_2$ is nonsingular by its nonzero pairing of $a,t$ and $F_2(a,H)=0$, and $F_1$ has rank $\dim J-2$, as needed.

* If both are in $J$, assume test (C) passes. Start with $J_0=J$ if odd-dimensional or an odd-dimensional hyperplane containing $a,b,t$ otherwise. On $J_0=\langle a,b\rangle\oplus H$ impose
$$
F_1(a,-)=0,\qquad F_1(b,-)=\Delta(b,-),\qquad F_2=F_1-\Delta .
$$
These requirements are compatible by (C). The functionals $\Delta(a,-),\Delta(b,-)$ are nonzero on $H$ by (E). Choose $F_1|_H$ so its restriction to the kernel of the second functional and $F_2$'s restriction to the kernel of the first are nonsingular. Both kernels in $H$ are even-dimensional. The radicals on $J_0$ are then exactly the two required lines, by pairing $b$ or $a$ with a direction outside the corresponding kernel. If $J_0$ is proper extend the two prescriptions on $a,b$ to the last coordinate with the same difference. Both forms now have rank $\dim J-2$ as claimed.

We have arranged that $C_m$ has radical $\langle m,a\rangle$ and $C_{m'}$ has radical $\langle m',b\rangle$. The radicals contain the twist classes because those torsors have points. Since the dual Selmer groups are zero, the 3-Selmer groups of $D_m,D_{m'}$ have dimension two. The rational 3-torsion over $k$ has dimension one as $\mu_3(k)$ is trivial. Finiteness of the 3-primary Tate–Shafarevich groups implies that their 3-torsion dimensions are even, hence zero. Both radicals therefore consist entirely of soluble classes, proving (A).

**Proposed algorithm.** Search the finite old patterns. For each compatible pattern, skip test (C) when a cross-membership fails, and otherwise evaluate (C) on preliminary twists. If a pattern passes then the preceding construction gives solubility. If none passes then necessity excludes a rational point. No effective bound on the time of the enumeration is required.
