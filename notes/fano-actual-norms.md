# Actual cyclic norms, the symmetric pairing and the cube shift

Proof for audit, 21 December 2026. This strengthens §§5–8 of [fano-scalar-descent.md](fano-scalar-descent.md). It uses the honest norm on Mordell–Weil points, not an approximation by first Selmer norms. The argument does not presume the first or second digit of the Fano representation. The final paragraph of §4 locates what is still missing.

## 1. The auxiliary variety

Let $J=J_t$ be the Fano fivefold with principal polarization, as in [fano-ambient.md](fano-ambient.md), over the independent-sign ground field $k$ of [fano-scalar.md](fano-scalar.md). Let $K/k$ be the cyclic cubic line field with $I=\langle z\rangle$, $n=z-1$, $T=1+z+z^2$, and $\chi$ the nontrivial mod-three cyclotomic sign. Our original kernel is $M=J[\lambda]$, with its symmetric nondegenerate pairing $\beta$. On $M$ one has $n^2=0$, $H=M^I=U\oplus\mathbf F_3 l$ with $U=nM=H^\perp$ and $\beta(l,l)\ne0$. Write $\eta(z)=l$.

Form
$$
 R=\mathrm{Res}_{K/k}(J_K),\quad
 B=\ker(N:R\to J),\quad D=B^\vee=R/J,
$$
where the copy of $J$ is diagonal. Let $\mathcal I=\ker(\mathbf Z[I]\to\mathbf Z)$, $\mathcal D=\mathbf Z[I]/\mathbf Z T$. In regular coordinates $R=J\otimes\mathbf Z[I]$, $B=J\otimes\mathcal I$, $D=J\otimes\mathcal D$. The lattices $\mathcal I,\mathcal D$ are dual under the regular dot product. The homomorphism
$$
                    b=n:D\longrightarrow B
$$
is an isomorphism, since multiplication by $n$ on $\mathbf Z[I]$ has this kernel and image. Its dual is $b^\vee=z^{-1}-1=-z^{-1}b$. The dot product identifies the residual pairing between $B[\lambda]$ and $D[\lambda]$ with the tensor product of $\beta$ and the regular dot product, up to the fixed unit of the normalization. The scalar twists affect the first digit on either variety by the same scalar as on $J$.

For $m\in H=J(k)[\lambda]$ take its connecting class $x_m=\partial_N m\in H^1(k,B)$ and put $y_m=b^{-1}x_m\in H^1(k,D)$. They have explicit representatives already in their respective $\lambda$-kernels. On $z$ these cocycles take the values
$$
             x_m(z)=m\otimes n,\qquad y_m(z)=m\otimes 1.           \tag{1}
$$
Indeed a geometric lift of $m$ to $R$ is $m\otimes1$ and its coboundary is the first of (1). These cocycles factor through $I$, since $T=0$ on $\mathcal D$ and $m$ is fixed. Moreover $x_m$ is fixed by the *endomorphism* $z$ acting on cohomology: the two lifts differ by a rationally defined geometric element of $B$, or equivalently $N z=N$.

Put
$$
 L=\{m\in H:m\in N J(K\otimes_k k_v)\ \text{for every place }v\}.
$$
Then $m\in L$ if and only if $x_m\in\Sha(B/k)$, equivalently $y_m\in\Sha(D/k)$. Thus the two representatives (1) are actual first Selmer elements on the respective varieties exactly for $m\in L$. No claim that the classes were projections of Selmer elements on $R$ is necessary. One has
$$
        x_m=0 \quad\Longleftrightarrow\quad m\in N J(K).
$$

## 2. A symmetric pairing

Define on $L$
$$
                  S_t(m,u)=\langle x_m,y_u\rangle_{B,D}
                             \in\tfrac13\mathbf Z/\mathbf Z
$$
using the Cassels–Tate pairing of the two dual varieties. It is symmetric. Indeed skew reciprocity under biduality and functoriality give
$$
 \begin{aligned}
 S_t(u,m)&=-\langle y_m,x_u\rangle_{D,B}
           =-\langle b^\vee y_m,y_u\rangle_{B,D}\\
         &=\langle z^{-1}x_m,y_u\rangle_{B,D}=S_t(m,u).
 \end{aligned}
$$
The symmetry here is important. Choosing a conventional symmetric polarization on a different variety and relying on an alternating form would give no test on a single vector.

In particular
$$
               H\cap N J(K)\ \subseteq\ \operatorname{rad} S_t.   \tag{2}
$$
If the positive $\lambda$-Selmer on $D$ is cut to inflations by the inert method then it consists exactly of (1) with $m\in L$. In fact $H^1(I,M\otimes\mathcal D)$ means here the cohomology of the tensor product reduced modulo three. By the connecting map for
$$
     0\to M\xrightarrow{\otimes T}M\otimes\mathbf F_3[I]
                           \to M\otimes\mathcal D\to0
$$
it identifies with $H^2(I,M)=H/TM=H$, the middle coefficient module being induced. The value $m\otimes1$ gives $m$ under this identification (up to the convention for the connecting map). Cutting is possible just as for $J$, since a negative-sign line-split prime has trivial line action on the coefficient module and the ramified positive local condition is zero. No such cutting is needed for (2).

## 3. Variation at one good prime

Take a finite protected set containing all places above three, all archimedean places, all places of bad reduction or ramification in the data, and any prescribed further finite set. For a scalar multiplier of $t$ that is a local cube at these places and supported modulo cubes at new good primes split in $K$, $L$ remains **identical**. Indeed (1) is literally zero over the split primes, the old local cubic identifications preserve $J[\lambda]$, and at remaining places unramified cocycles lie in the local condition by good reduction.

For $m,u\in L$ use the degree-two cochain
$$
                     C_{m,u}=\beta_{\rm reg}(x_m\cup y_u)
                             \in Z^2(k,\mathbf F_3),
$$
with $\beta_{\rm reg}$ the pairing of the two residual kernels in §1. At a place split in the sign this class vanishes by local duality for the two $\lambda$-isogenies, since both classes are locally Kummer. At a nonsplit place $H^2(k_v,\mathbf F_3)=0$ by local duality, including the prime-to-three archimedean case. Hence it vanishes globally by restriction to $k(\mu_3)$, the Brauer local-global injection there and transfer. Choose normalized continuous primitives $P_{m,u}$ with $\partial P_{m,u}=C_{m,u}$, bilinearly in $m,u$. For a positive or negative lift $\gamma$ of $z$, the cocycle rule yields
$$
 \begin{aligned}
 P_{m,u}(\gamma^3)&=-C_{m,u}(\gamma,\gamma)
                          -C_{m,u}(\gamma^2,\gamma)\\
         &=-\beta(m,u)\big((z-1)\cdot z+(z^2-1)\cdot z^2\big)\\
         &=-2\beta(m,u).
 \end{aligned}                                                       \tag{3}
$$
This uses the regular dot product, $x_m(\gamma^2)=m\otimes(z^2-1)$, and $y_u(\gamma)=u\otimes1$. In particular when $L$ contains a vector outside $U$, this computation automatically supplies a cyclic-nine lift of the line character via the nonzero carry class. No such lift is assumed in advance.

Take $\gamma$ above $z$ of **negative** sign, possible by independence. Use Chebotarev in the finite data including the line and sign fields, the primitives, and an elementary three-ray quotient for the protected places. Enlarge the protected set before taking the ray quotient to protect the finitely many cochains in the computation of the original pairings. The primitives factor through a finite quotient by continuity, and can be included by first choosing them. A Frobenius equal to $\gamma^3$ at a chosen lift gives a fresh prime $\mathfrak q$ split in $K$, negative on the sign, and trivial in the elementary three-ray quotient. Take a scalar multiplier with valuation one modulo three there, zero modulo three elsewhere, and locally a cube on the protected set; concretely use a prime ideal times the inverse cube of a fractional ideal in its ray class modulo cubes, and a sufficiently large ray modulus. Either nonzero valuation is available by inversion.

Here are details of the scalar change in $S_t$. Use a two-layer lift $W$ of $x_m$ in $B^\chi[3]$ with projection through $\lambda'$ to $B[\lambda]$, and a primitive $Z$ of $\beta_{\rm reg}((\partial W)\cup y_u)$ with values in $\mu_3$ (using the twisted kernel on the first argument). The finite-isogeny formula uses local Kummer lifts $W_v$ with the same projection, and the local invariant of
$$
                    \beta_{\rm reg}((W-W_v)\cup y_u)-Z .
$$
We use the same conventions as [fano-scalar.md](fano-scalar.md) §3, up to fixed nonzero units. Such lifts of the original $x_m$ are afforded by local points, and one may correct by coboundaries to have the given projection literally. A change by scalar Kummer cocycle $a$ adds $a\cup x_m$ to the differential of the unchanged global lift, after a common choice of unit. Thus replace $Z$ by $Z-a\cup P_{m,u}$. At a protected place $a=\partial c_v$ locally; transport the local Kummer lift to $W_v-c_v x_m$, since the new differential of the old lift is $a\cup x_m$. The local expression increases by
$$
                 c_v C_{m,u}+a\cup P_{m,u}=\partial(c_v P_{m,u}).
$$
Here $c_v x_m$ denotes multiplication on the value of the cochain and hence agrees with the indicated cup. This also follows by using local cube roots in the scalar-twist identification.

At the fresh prime the two cocycles of (1) vanish identically. The only change in the local expression is the cup $a\cup P_{m,u}$, where the primitive is an unramified character locally. Elsewhere one may use unramified data so there is no change. It follows by the tame invariant formula and (3) that the new $S$ is
$$
                S_{t'}=S_t+\epsilon\,\beta|_L                 \tag{4}
$$
for a nonzero scalar $\epsilon$ depending linearly on the valuation. Identify $\frac13\mathbf Z/\mathbf Z$ with $\mathbf F_3$. Either nonzero scalar in (4) is thus available, as is zero by doing nothing. This is a direct primary-pairing calculation. It makes no comparison of higher-torsion Galois actions at different twists.

## 4. Excluding the trace ambiguity

If $L\subset U$ there is nothing to do. Otherwise write $m=u_m+e(m)l$, so that $\beta|_L=\beta(l,l)e\otimes e$ has rank one. At most one scalar $c$ has
$$
                    \operatorname{rad}(S_t+c\beta|_L)\not\subset U.
$$
Indeed if two different scalars worked, take respective radical elements $m,u$ with $e(m)=e(u)=1$. By symmetry both equations for $S_t(m,u)$ give the same scalar, a contradiction. Thus after the change above one always has
$$
           H\cap T J_{t'}(K)\ \subseteq\ U.                     \tag{5}
$$
This also holds in the $3$-adic completion by finite generation and since the obstruction in the invariant quotient by norms is killed by three. In addition, if both other inflated directions are positive Selmer and their primary alternating entry must be nonzero, the *same* change adjusts that entry with nonzero coefficient by [fano-scalar.md](fano-scalar.md) §3, modification 3. There are at most two forbidden scalars among three. If $L\subset U$, use the ordinary inflated-pair change alone. The $\eta$-row on inflations never changes because $nl=0$. The inert line-split change preserves any vanishing positive Selmer condition over $K$ already prepared as in [fano-scalar-descent.md](fano-scalar-descent.md) §1. If a parity correction is necessary, one further negative-sign prime with Frobenius an involution in the relevant finite data does not affect (4) or the inflated entry, since the primitives restrict to characters on this subgroup of order two.

Consequently in the notation of [fano-scalar-descent.md](fano-scalar-descent.md), under its standing assumptions after the change,
$$
                     l\in n N\quad\Longleftrightarrow\quad
                     l\in n\bar N .
$$
Indeed in (4) of that note any trace term in $M$ is fixed and so lies in $H$. By (5) it is in $U\subset nN$. In particular one need not prove a non-norm statement for the opposite **Selmer** group $Y$, and one need not assume that the local norm defects vanish. The remaining requirement is the actual membership $l\in n\bar N$, equivalently removal of the invariant obstruction in $\Sha(J^\chi/K)[\lambda']$ described there. This last requirement is not proved by (5).

