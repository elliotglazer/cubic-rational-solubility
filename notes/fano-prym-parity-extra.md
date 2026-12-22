# Extensions of the Prym parity calculation

Companion to fano-prym-parity.md, 22 December. This addresses three restrictions of that note. The chosen line may carry one or two Eckardt points, the tame inertia order at three may be any power of two, and the image at two need not preserve an isotropic line. The dyadic argument uses a transparent finite computation included below. All steps are conditional on the remaining arguments of the Prym note. In particular this is a parity input and does not prove stopping on a proper summand.

Here is the version aimed for. Over $\mathbf Q$ suppose the Fano Albanese $J_t$ has, up to isogeny, an **odd** number $r$ of specified deck-stable elliptic factors, each over $\mathbf Q$, each with the majority eigenvalue on invariant one-forms. The factors are chosen on $J_1$ and transported to every twist. No residual condition on the image of their Tate lines is needed here. In the notation and with the finiteness of the Prym note, its choice of field and old twists gives
$$
             \sum_v\left(d_{k_v}(J_t)+\sum_{i=1}^r d_{k_v}(E_{i,t})\right)
                     =1\pmod 2.
$$
Thus the complementary summand has odd rank. The case $r=1$ includes an elliptic factor associated to a rational Eckardt point with nonisotropic Tate direction. An orbit of factors individually defined only after extension needs a separate argument.

## 1. A line containing Eckardt points

Use the incidence construction of §2 of the Prym note on a rational line $\ell$. In the $2+1$ blocking of the residual conic matrix, let $q$ be the determinant of its upper binary block and $d$ the full determinant at the scalar coordinate zero. Both are separable. An Eckardt point on $\ell$ corresponds exactly to a common root of $q,d$. Indeed a singular residual conic consists of two distinct lines, and $q=0$ means their intersection with $\ell$ is a double point of the restriction. Conversely a tritangent plane with all three lines concurrent has this property. Write $e=0,1,2$ for the number of these common roots.

At a common root the upper block has rank one. Vanishing of the full determinant forces the mixed vector into its image. After completion of the square the conic in the indicated vertical pencil has the form
$$
                  a(x+b y)^2+(c-tY^3)y^2=0,\qquad ac\ne0.
$$
Here $c=0$ would give a double residual line on the smooth cubic surface, which is impossible since the tangent-plane map along a line is nonconstant. The double cover choosing a component of this conic is therefore the elliptic curve
$$
                       V^2=a(tY^3-c).
$$
Geometrically we have one such curve for each common root. The two curves in the case $e=2$ may be interchanged by Galois. They give additional components of the normalized incidence curve. The involution $V\mapsto -V$ acts as $-1$ on the elliptic Jacobian. The order-three action $Y\mapsto\zeta Y$ has the majority eigenvalue on the differential $dY/V$.

On the main component cancel the common roots in $d/q$. The curve on the double cover $B'$ given by adjoining $\sqrt{-q}$ has $2(5-e)$ simple zeros and $2-e$ marked double poles, apart from divisors of cubes. At the $e$ cancelled poles the order is zero. Thus the number of branch points all of weight one modulo three is $n=12-3e$. The genus of the main incidence normalization is $n-2=10-3e$. The quotient by the involution has $7-2e$ branch points for its map of degree three to the base line, hence genus $5-2e$. The negative part has dimension $5-e$.

The total incidence cycle is the sum of these components with multiplicity one. Each general incident line determines its plane with $\ell$ uniquely. The determinant is generically reduced on every component, and at a general rank-two conic the double cover choosing a component is étale. This last assertion follows by splitting the conic after choosing a coordinate transversal to its two components, with the two intersection points distinct. The scheme of line components locally maps isomorphically to this double cover, since a reduced pair of lines is uniquely factored up to order. There are no further curve components from the lower-rank loci, which consist of finitely many planes and have finitely many lines per plane. Equivalently the discriminant in the projection plane is the union of the cancelled vertical lines and the graph closure of $tY^3=d/q$ with common factors removed. No extra component lies over the indeterminacy point of $[a:b:Y]\mapsto [a:b]$.

The incidence correspondence from the product of the normalizations to $J_t$ kills each invariant part by the constant sum of the two line classes. As in §2 its map $\psi$ on the product Jacobian satisfies $\psi\psi^\dagger=2$ by summing the component cycles. The negative dimensions add to five. On Tate modules at three, with two invertible, projection to the negative part thus gives an isomorphism. The sum of the elliptic components carries its natural permutation descent if necessary.

## 2. The count on the marked tree

Use the Kummer and Cartier calculations of §§3–5 for $n=12-3e$. For the trace of the involution on the main component, include **both** fixed ends of the projective involution in the tree. The cancelled ones are auxiliary ends of weight zero with residue identically zero. They introduce no new flow variable and no constraint. In particular they are excluded from the set of zero-weight **internal** edges in counting constraints. Adding these ends is legitimate, since every new vertex can be tested by the same local norm construction. The scaling data again have valuations divisible by three after the indicated ramified extension. Zero-residue auxiliary directions contribute no poles to the input differential. The active forest argument is unchanged because every nonempty component of the edges of nonzero weight has a genuine marked end.

Use the even representative of $h$ with fixed-end orders $-2$ or $0$. The internal path edges cancel as before. In the half-trace formula (4) replacing $-2$ by zero decreases the total trace by one at $j=1$ and leaves it unchanged at $j=2$. Thus
$$
\begin{array}{c|cc}
 & j=1&j=2\\\hline
 \dim P_j &3-e&7-2e\\
 \operatorname{tr}\iota &1-e&-1\\
 \dim P_j^- &1&4-e .
\end{array}
$$
Each extra elliptic component supplies ranks $(0,1)$ by the calculation for $n=3$. In particular the total type-one rank for $J_t$ is still one. Orthogonality of the type-one and type-two spaces on the main negative part and the elliptic components is Galois equivariant, with the direct sum pairing on the permuted components. After adding $r$ majority elliptic factors the same calculation gives ranks $(1,4+r)$ on the total residual module $U$ of even rank $5+r$.

For an Eckardt incidence curve of the vertical pencil the evaluation and the branch permutation rule used here apply over the splitting field: writing $tY^3$ as a quadratic in $V$ gives three branch points including infinity. The common-coordinate quotient and degree-zero test ensure invariance under changes of parameter. In a permuted pair, Galois acts by sending branch labels to the corresponding labels of the conjugate pencil.

## 3. Any tame order at three

The calculation in §6 does not need $a=e(H/D)\le4$. Take $a=2^h$, $h\ge1$. For each exponent $s$ the two counts $M_1(s),M_2(-s)$ add to $2b+1$. Indeed in the interval from $0$ to $3a(2b+1)$ exactly $2b+1$ integers satisfy the first pair of congruences. Reflection in the midpoint gives the second pair. The midpoint and endpoints have zero residue modulo three. Hence replacing the type-two contribution of the dual of the type-one line by the type-one contribution always changes parity by one.

It remains to count the type-two contribution on $U$. Group the exponents by their exact character order $d\mid a$. On a given order $d\ge 8$ all multiplicities are equal: multiplication by $3^f$ for odd residue degree $f$ and inversion generate the units modulo $d$. This follows for powers of two by the order $d/4$ of $3$ and $-1\notin\langle3\rangle$ (reduce modulo eight for the latter, then use $v_2(3^{2^j}-1)=j+2$ for $j\ge1$). Orthogonality supplies inversion. For these exponents the total count without multiplicities is $(2b+1)d/4$, even. In fact write $m=(a/d)m'$; then $m'$ is odd, less than $3d(2b+1)/2$, and congruent to $-2d$ modulo three, which gives the count. Frobenius has determinant $+1$ on the sum of each such order since its eigencharacter orbits are disjoint from the opposite orbits and paired perfectly with them. For the smaller orders $1,2,4$ divide $m$ by $a/2$ or $a/4$ in the respective counts and recover the table of §6. Thus the formula of §6 with the additive bit one is unchanged. This argument needs only even total rank, a one-dimensional type-one part, and the stated orthogonality.

## 4. A dyadic lemma for the full five-dimensional image

After cutting to a Sylow two subgroup as in §7, let $G_2$ be the image on $U$ and the cyclotomic sign and $I$ its inertia. The group embeds in
$$
                     P\times C_2^{r+2},\qquad
                     P=C_2^4\rtimes D_8
$$
where $D_8\le S_4$ preserves the partition into two pairs. Indeed the isometry group of the five-dimensional space over $\mathbf F_3$ has order $2\cdot3^4(3^2-1)(3^4-1)$, with two-part $2^8$. After a scalar change the form is the identity, and the indicated signed permutations on the first four coordinates and a sign on the fifth realize that two-part. The remaining factors account for the elliptic and cyclotomic signs.

Fix $\phi\in G_2$ lifting arithmetic Frobenius. Let $\Delta$ be the determinant on $U$. Either there exist $x\in I$ and a lift $y\in I\phi$ with
$$
       \Delta(x)=-1,\qquad y\langle x\rangle y^{-1}=\langle x\rangle ,
$$
or $\Delta|_I=\alpha\alpha^\phi$ for some quadratic character $\alpha$ of $I$ fixed by $\phi^2$.

To prove this, project $I$ to $I_0\le P$ and write $f$ for the projection of $\phi$. If $\Delta$ is nontrivial on the kernel, a central element supplies the first alternative. Otherwise descend it to the $f$-invariant character $\Delta_0$ on $I_0$. The following finite assertion suffices. Put $\Phi=I_0^2$ for the subgroup generated by squares. Then
$$
 \{x\in I_0:fxf^{-1}x^{-1}\in\Phi\}
 \subseteq
 \langle\Phi,\ [f,I_0],\
       x\in I_0:\ \exists y\in I_0 f,\ 
                  y\langle x\rangle y^{-1}=\langle x\rangle\rangle .
$$
If $\Delta_0$ takes a negative value on one of the last generators, the pair lifts from $P$ since conjugation on that cyclic group uses an odd power and the other factors are central of exponent two. Otherwise $\Delta_0$ kills every generator on the right. In the vector space $I_0/\Phi$ it therefore kills the kernel of $1+f$. By duality it has the form $\alpha_0\alpha_0^f$. Invariance forces $\alpha_0^{f^2}=\alpha_0$, and pullback proves the second alternative.

Here is a complete finite verification in JavaScript, run with result $[576,3331]$. No group or math libraries are needed. A finite set traversed by a for-of loop includes entries added during that traversal, which gives closure under positive products and enumeration by adjoining one generator. The subgroup test visits every coset of every subgroup in its normalizer. Replacing a representative by an inner multiple does not change the asserted inclusion since conjugation by an element of $I_0$ acts trivially on $I_0/\Phi$.

```javascript
"use strict";
const G = Array.from({length: 128}, (_, i) => i);
const p = G.map(g => G.slice(0,4).map(i =>
    i ^ ((g & 64) ? 2 : 0) ^ ((g >> (4 + (i >> 1))) & 1)));
// g(e_i) = (-1)^bit_i(g) e_{p(g)(i)}. The low four bits are signs.
const mul = G.map(g => G.map(h => {
    const perm = p.findIndex(t => t.every((x,i) => x === p[g][p[h][i]]));
    if (perm % 16) throw Error("permutation failed");
    let signs = h & 15;
    for(let i = 0; i < 4; ++i) signs ^= ((g >> p[h][i]) & 1) << i;
    return perm + signs;
}));
const inv = G.map(g => mul[g].indexOf(0));
const conj = G.map(g => G.map(x => mul[g][mul[x][inv[g]]]));
function subgroup(gens) {
    const elems = new Set([0]);
    for (const x of elems) for (const y of gens) elems.add(mul[x][y]);
    return elems;
}
const cyc = G.map(x => subgroup([x]));
const code = S => [...S].sort((x,y) => x-y).join(",");
const all = new Map([["0",new Set([0])]]);
for (const I of all.values()) for(const g of G) if(!I.has(g)){
    const J = subgroup([...I,g]);
    all.set(code(J),J);
}
let cases = 0;
for(const I of all.values()){
    const A = [...I], Phi = subgroup(A.map(x => mul[x][x]));
    const skip = new Set();
    for(const f of G){
        if (skip.has(f) || !A.every(x => I.has(conj[f][x]))) continue;
        const lifts = A.map(x => mul[x][f]);
        for(const y of lifts) skip.add(y);
        const d = x => mul[conj[f][x]][inv[x]];
        const C = A.filter(x => lifts.some(y => cyc[x].has(conj[y][x])));
        const H = subgroup([...Phi, ...C, ...A.map(d)]);
        if (A.some(x => Phi.has(d(x)) && !H.has(x))) throw Error("failed");
        cases++;
    }
}
if (all.size !== 576 || cases !== 3331) throw Error("unexpected census");
[all.size, cases];
```

In the first alternative one obtains a local field with cyclic inertia image $\langle x\rangle$ and negative sign on Frobenius. To avoid a possible extra power of a Frobenius lift inside inertia, first enlarge the quotient by recording the unramified degree equal to the exponent of $G_2$. In this quotient lift $y$ to an element with Frobenius coordinate one and take its subgroup together with $(x,0)$. The inertia intersection is exactly $\langle(x,0)\rangle$ by the normalization and exponent choices. On this field the parity is odd by cyclicity and the negative determinant. One can then use the totally ramified quartic of §8 of the Prym note.

In the second alternative, extend $\alpha$ over the unramified quadratic extension by assigning value one to the chosen Frobenius square. Its corestriction agrees with $\Delta$ on inertia. Consequently $\Delta$ is a norm character up to the unramified quadratic character. Its representing square class has even valuation, so the bit against $-3$ vanishes, exactly as in §8.

## 5. Assembly

The remaining arguments of §§7–9 use even rank, the determinant character, and the one extra bit at three. At split three-adic completions the index valuation is $(5+r)[D:\mathbf Q_3]/2$, even because the absolute degree is even. Under the other hypotheses of the Prym note the same repetitions and local choices give the claimed odd parity. At places with an available line, further finite precision conditions on its scalar and its line lift can be added to the finite old data. This does not establish existence of an interpolation scheme on every rational factor or simultaneous retention of the higher conditions. It removes the three restrictions above from the parity calculation.


## 6. Simultaneous parity for several elliptic lines

In the setting over $\mathbf Q$ above, assume the $r$ majority elliptic factors are individually defined over $\mathbf Q$. A single choice realizes
$$
           \operatorname{rank} E_{i,t}(k)\equiv1\quad(1\le i\le r),
       \qquad \operatorname{rank} W_t(k)\equiv1 \pmod2 ,
$$
where $W_t$ is the complementary summand. In particular $r=3$ gives the mixed surface and three elliptic curves. This conclusion uses the same finiteness and initial adelic hypotheses as §1 of the Prym note. The individual parities persist at later changes supported at good sign-split primes and preserving all initial nonsplit local scalar classes. It is sufficient at already ramified fresh nonsplit primes to keep scalar ramification.

Order the $r+1$ entries by $J,E_1,\ldots,E_r$. Write
$$
 B=\mathbf F_2^{r+1}/\langle(1,\ldots,1)\rangle,\qquad
 \gamma(g)=\overline{([\det T(g)],[\delta_1(g)],\ldots,[\delta_r(g)])}\in B .
$$
Use the same bar for the projected local index vector $d$ and let $e_0$ be the $J$ coordinate vector. Every functional on $B$ is an even subset of entries. Consequently every parity statement modulo the diagonal can be tested by an even direct sum of odd-dimensional orthogonal representations. For $r$ odd the target in $B$ is $\bar e_0$ and for $r$ even it is zero.

Take first $r$ odd. Away from two use an odd-degree special field $D$ at each initial place as in §§2, 7 of the Prym note. Require all the branch fields and second kernels needed in those arguments simultaneously, possible by cutting to Sylow two on the joint finite data, taking odd extensions and choosing a uniformizer as specified there. At a sign-split place the projected index vector is zero. At every initial place other than two the combined formulas are
$$
                 \bar d_D =
       \gamma(\operatorname{rec}_{\mathbf Q_v}(-3))+
                    {\bf1}_{v=3}\bar e_0.                            \tag{A}
$$
Indeed the odd-degree restriction does not change the quadratic bit against $-3$, by norm compatibility. At three §§1–3 here and §6 of the Prym note apply to each even subset containing $J$. For an even subset of elliptic entries alone there is no type-one line, so one uses only the type-two count on the even total rank and deletes the extra bit. At real places this is the determinant formula for conjugation, and at odd finite places other than three it is the cyclic-inertia calculation.

At two take the initial odd-degree field $D$ of §4 with line and with all the original second kernels cut to a joint two-group. In the notation there let
$$
        \mathcal C=\{x\in I : \exists y\in I\phi,\ 
                           y\langle x\rangle y^{-1}=\langle x\rangle\}.
$$
Then
$$
           \gamma(\operatorname{rec}_{\mathbf Q_2}(-3))
                \in\operatorname{span}\{\gamma(x):x\in\mathcal C\}.     \tag{B}
$$
To prove this take any functional killing the right side. Its determinant character $\Delta$ satisfies the second alternative of §4, since none of those $x$ gives a negative determinant. Thus its bit at $-3$ is zero. Odd degree transfers this equality back to $\mathbf Q_2$. Duality gives (B). The group and set $\mathcal C$ here must be taken on the joint data, even when testing just two entries.

Realize every term of a selected expression (B) by a local field with inertia image $\langle x\rangle$ and with nonsplit sign as at the end of §4. Using a uniformizer on this field, formula (7) of the Prym note for all even subsets, and cyclic inertia, one gets exactly $\gamma(x)$ as the projected contribution. Follow with the totally ramified quartic of §8 there and use a uniformizer on the final field. This preserves the inertia image and the residue degree and gives a contribution with degree divisible by four. Also take both $D$ itself and its corresponding quartic extension, with their respective uniformizer twists. Their contributions to $B$ agree by (7) since their inertia images agree, hence cancel. Their total degree is $5[D:\mathbf Q_2]$, odd. This last pair is useful even if (B) has an empty expression. We have realized (A) at two, with odd total degree, using a product of local fields. No simultaneous diagonalization of distinct dyadic determinant characters is required.

At each initial place repeat the whole special product by a positive power of three chosen large and making its degree one modulo four. This preserves the projected vector. As in §9 there fill to a common degree $N$ prime to three and one modulo four by the degree-four direction and cyclotomic algebra. Its factors have split sign and contribute zero in $B$. Choose a globally disjoint field of that degree. Every fresh scalar place contributes zero in $B$ by §7 there applied to each even subset, including for nonsemisimple Frobenius. Therefore by quadratic reciprocity the projected sum of indices is $\bar e_0$. If instead $r$ is even, take **only** the degree-four fillers everywhere, with $N$ now divisible by four and prime to three. The projected sum is zero.

Finally, before forming the first approximation in the affine argument, optionally insert the single extra sign-negative, two-power Frobenius prime of the last paragraph on parity in basejoint.tex. Disjointness retains nonsplit global sign even for the all-filler construction. On every one of our $r+1$ entries the change of parity is one. Indeed the orthogonal action is semisimple of two-power order and odd dimension; the two sign eigenspace dimensions sum to an odd number because all remaining eigenvalues pair by inversion. Thus this prime toggles the whole diagonal on the index vector. Residues at the chosen line are characters of exponent three, so it has zero effect on the tested affine sums. All indices outside the first support are already known to be zero individually at good sign-split places or at good unramified places. This chooses the actual parity vector $(1+r,1,\ldots,1)$ in $\mathbf F_2^{r+1}$. The global parity argument in §1 there now applies individually to $J$ and each elliptic curve. Subtracting the elliptic ranks gives the claimed odd rank for $W$. One does not need a polarization of prime-to-three degree on $W$ for this subtraction.

## 7. Use with the full simultaneous first lift

Here $K/\mathbf Q$ of degree $N$ takes the role of the quadratic extension in basejoint.tex; it is not followed by a quadratic extension. Use its fixed $L_{\rm aux}$, which includes all data for order preservation, and only then choose the finite set $S_0$. Include the bad places for each factor, two and three, together with the data required above. The exact pure terms and sums of the quadratic terms over $\mathbf Q$ involving $y$ through this fixed finite quotient have bounded $3$-primary exponent, say dividing $3^a$, modulo the fixed base classes. Choose $a$ also to bound the orders of the fixed base classes and of the finite representatives and their evaluations. Indeed the local restrictions use fixed finite-level cocycles on a finite quotient of the group of triples. Take the special product multiplicity divisible by $3^a$ at **each** initial place. This is compatible with all preceding choices by selecting the parity of the exponent of three in every repetition.

The proof of descent of residue-free tests in basejoint.tex remains valid. Disjointness identifies both finite Galois groups and every line stabilizer image, while $\operatorname{cor}\operatorname{res}=[K:\mathbf Q]$ is a unit at three, so no new exact $E$ occurs. A residue-free sum over $K$ descends by the spanning-column argument there. At repeated special fields use the same line solution, scalar and frames on each copy, transporting along the chosen local isomorphisms over $\mathbf Q_v$. All the descended local tests on these factors cancel by the multiplicity. A direction filler contributes twice the invariant for the ordinary two-direction algebra by restriction and norm. The number $m_v$ of fillers satisfies
$$
              4m_v\equiv N\bmod 3^a
$$
at each initial place. Hence the global sum of the descended evaluations is a fixed multiple of the Brauer-orthogonal sum for the direction algebra. It is zero. Extra good places contribute zero as in the original proof. The global base terms of the additive relations also sum to zero by reciprocity.

Thus the original first finite support $Q_0$ can be chosen with the same simultaneous residue cancellations, with the optional parity prime just explained. All the subsequent affine changes use split primes and preserve the projected and individual parities. This establishes the compatibility at the level of the initial construction, independently of any later stopping argument. The replacement does not require a larger field depending on the eventual precision, since the exact pure representatives and the auxiliary data occur at a fixed bounded level in the first lift.
