# C11 · The constant character in degree nine

Provisional continuation of `degree6.md`, 22 December 2026. All notation for $S,T,q,\sigma,\rho$, the signed sections and the cycles $C_*,\Gamma_*$ is as in that memo. The only uses of the characteristic-zero signed classification so far are the rational section lattice, the contact bound, the low-degree exclusions and the fibre and character calculations from the snapshot.

**Claim.** Under the hypotheses of `degree6.md` with $d=9$, the geometrically constant character is again trivial. Thus for a curve of genus at most one with a rational point, any nontrivial geometrically constant character requires $d\ge12$.

As before we work by contradiction. A smaller horizontal image degree would be one or three, already excluded. Use a rational prime $p$ ramified in the constant cyclic cubic field $L$. We have $p\equiv1\bmod3$, with 3 a cube mod $p$, so $p\ge61$ by the small finite check of `nine_w.py`. We give the details of the specialization constraints, the finite test and the two cases left by it.

## 1. Linear equivalence of the conjugate lifts

By §1 of `degree6.md`, $\Gamma^2\ge0$ and the horizontal part of the special cycle $\Gamma_*$ is $3\Delta$, now with $\deg_s\Delta=3$. The support of $\Gamma_*$ must meet the branch chains at one sign. As in §1 of the previous memo, at most one component of the common special cycle $C_*$ on $T$ has positive geometric genus. In particular at most one of all outer and inner components $E_s,A_+,A_-$ at the two signs can occur in the vertical correction $\Gamma_*-3\Delta$.

We strengthen the specialization argument. The three conjugate strict transforms $C_i$ are **linearly equivalent on $T$**. Indeed $H^1(T_k,\mathcal O)=0$ over geometric residue constants. The Fermat sextic dominates $T_k$ by a rational map of degree four by the double Fermat coordinates of `notes/fano-signed-fano.md`, §§1,5. The map is given by $x_i=z_i^2$, $b=\prod z_i$ followed by the inverse Fourier change. The four choices come from even sign changes modulo simultaneous sign change, and all formulas remain valid in this characteristic. Resolve the map by point blowups of the source, which preserve vanishing of $H^1(\mathcal O)$ on the smooth hypersurface. One can eliminate the projective coordinate system's base points after removing its fixed part by the usual intersection argument: blowing up a base point of multiplicity $m>0$ decreases the square of the moving system by $m^2$. In the Stein factorization the finite part has degree four and normal source, so trace divided by four splits its structure sheaf over $T_k$. Its first cohomology injects into that of the blown-up source by the connected-fibre part. This proves the vanishing.

Over the valuation ring of a finite extension containing the constant cubic field the closures of the $C_i$ in the smooth surface family are Cartier divisors with identical special cycles. Hence the line bundle of their difference restricts to the trivial bundle on the special surface. Its first cohomology vanishes over the ring by the cohomology sequence of multiplication by a uniformizer, finiteness and Nakayama. The constant section one on the special fibre therefore lifts, and the lift has empty vanishing locus by properness. This proves the equivalence. The same proof applies in any degree.

Write $G$ for the generic genus-four fibre of $S$ over the parameter $s$ and $\widetilde G$ for its connected étale cubic cover in $T$. On $G$ the divisor of $Y$ is $9(\widehat P-O)$, so this cyclic cover corresponds to the order-three class $3H$. Over algebraically closed characteristic-zero constants, the common line bundle of the three $C_i$ has a $\sigma$-linearization. An isomorphism with its translate has third iterate a nonzero scalar by properness, which one normalizes to one by rescaling. On $\widetilde G$ this gives descent along the free action to a line bundle $\mathcal L$ of degree three on $G$, defined over the rational function field in $s$. The norm gives
$$
  \mathcal L^{\otimes3}\simeq\mathcal O_G(\Gamma).
$$
Here the pushforward of the horizontal divisor of any one lift is the degree-nine orbit $\Gamma$. The section space on $\widetilde G$ is the direct sum of the three eigenspaces
$$
             H^0(G,\mathcal L+3zH),\qquad z=0,1,-1,
$$
in additive notation. **At least two of these must be nonzero.** Otherwise every divisor of a section on the cover would be invariant, whereas the three generic horizontal divisors are permuted transitively and distinct.

## 2. Divisibility and the finite test

Write $M=[\Gamma-9O]$ and $N=[\Delta-3O]$. The same specialization gives $3N=M$ in signed section coordinates. We again obtain
$$
 M=3(l_1U+l_2V+l_3B_0+l_4B_1),\qquad
 N=l_1U+l_2V+l_3B_0+l_4B_1+3zH,\quad z=0,\pm1 .             \tag{1}
$$
Here the first equality is in characteristic zero, the second over $k(s)$. Only the fixed-component argument of `degree6.md`, §2, requires a check for degree three. At each sign the sum of the orders of $Y$ on $\Delta$ is zero modulo three as before. If no individual contact gives a nonzero order modulo three, the component class is fixed by $\rho$. An intermediate contact then consists either of one point hitting both successive components with equal orders one, or a triple contact with a single intermediate component. In the first case the two vertex classes add to the sum of the end classes. In the second, three times either intermediate class is a combination of the end classes by the two chain relations. All other contacts are already on fixed vertices. If the class is not fixed, there are at least two nontrivial orders modulo three at that sign. No section contributes one by `split.md`. In degree three there is at most one irreducible orbit of degree greater than one. If both signs failed, this orbit would have four or more geometric branches and its connected cubic lift would have genus at least two, impossible by §1. The rest of the divisibility proof applies literally.

Here are the minor changes to the numerical test. Use
$$
     e=\Gamma.E_0,\quad h_O=3h,\quad h_+=h_-=3v,\quad
     I=3i,\quad I_+=I_-=3j .
$$
The three $H$ components have split generic evaluation, as do the sections. Indeed generically on $H_+$ or $H_-$ the limit of $Y$ or the other root is $-1$, and on $H_O$ the square of the leading coefficient is a cube by the dominant $X^3$ term. The cover is étale along all three, so the same degree argument as for the sections applies. Also $3\mid e$. To see this, $t=D/(sZ)$ has degree $6j+2e+6v$ by its pole divisor. A nontrivial constant character requires $3\mid\deg t$, since the fibre $t=1$ always splits as shown in `result.md`. The constant value $t=1$ itself gives the trivial character. Thus
$$
 e\in\{0,3\},\qquad h+2v+e=3,\qquad i+2j\le7,\qquad
           \beta=3(i-j+h+v)+2e\in[0,9].
$$
The last equality is the divisor-of-$Z$ relation. Keep the notation $(a_1,b_1,E,F)$ for the chain data from $s=1$, where $E,F$ are the common intersections with each first and second intermediate component. We may assume $E-F\equiv0\pmod3$. Indeed the character is geometrically constant in characteristic zero. At each point of the normalization the two local orders against the successive chain components are congruent modulo three by the divisor of $Y$.

The central potential of the star at zero is $3e+6v$ and the potentials of its signed arms are $e+3v$ by the three linear equations. Thus in (4) of `degree6.md` replace the star correction by $3e^2+12ev+18v^2$, and use $2dI+d^2$ for $d=9$. In (5) use $I+d$ and replace the signed-arm correction by $e+3v$. All other terms are unchanged. Run `python3 -B nine.py`, with transcript `nine.txt`. This gives 1,422 profiles and 874 vectors in the initial bound up to sign. The intersection tests leave 847 combinations with 60 distinct $l$. They include the zero vector, since $W$ has pole order nine and the exclusion of the zero vector for degree six would no longer apply.

## 3. Testing the three eigenspaces

By (1) and the three-torsion calculation of `degree6.md` in characteristic zero, the eigenspaces of §1 are the section spaces of the three degree-three classes
$$
      3O+l_1U+l_2V+l_3B_0+l_4B_1+3zH,\qquad z=0,1,-1.        \tag{2}
$$
The residual $\Delta$ is also represented by one of (2) in characteristic $p$.

Apply the signed expression length of `degree6.md`, §4, step 3 to each of the 180 classes. The 33 expressions of length four and 40 of length five cannot give degree three by the same hyperelliptic reduction argument there. The 85 expressions of length six through eight are excluded as follows. Given the effective signed sum $D_m$ of length $m$ with no opposite pairs, effectivity in degree three requires a nonzero function in $\mathcal L((m+3)O)$ vanishing on $D_m$. Indeed if $D_m\sim D_3+(m-3)O$, adding the hyperelliptic conjugate of $D_3$ gives $(m+3)O$. The functions
$$
 Z^a\quad(0\le a\le\lfloor(m+3)/2\rfloor),\qquad
 W Z^b\quad(0\le b\le\lfloor(m-6)/2\rfloor)
$$
form a basis of size $m$. Evaluate at the signed points with multiplicity using successive derivatives by the regular vector field
$$
      2W\partial_Z+F'(Z)\partial_W,\qquad
 F(Z)=(D^3-3(s^2+2)sZ^3)^2+4s^3Z^9 .
$$
In our characteristics these are valid multiplicity tests at the generic points of the sections, since $W$ is generically nonzero and the multiplicities are at most eight. The resulting determinant must vanish identically as a function of $s$.

The exact computation in `python3 -B nine_w.py` uses $\mathbf Z[\zeta]$ and fraction-free elimination. For the row-$0$ signed points it clears denominators by $s^{8+5r}$ on the $r$-th derivative, valid since the denominator weights of $Z,W$ are one and three and each differentiation increases that weight by at most five. At integer samples $s=2,3$ the gcd of the two determinant norms, after stripping primes below 61, is one for **each** of the 85 expressions. The script permits further samples through 20, but its transcript `nine_w.txt` shows the first two suffice in all cases. This excludes these expressions in both characteristics, independently of which embedding of $E$ was used for reduction.

Requiring two possible nonzero eigenspaces leaves exactly the five vectors
$$
 l=0,\qquad (1,1,0,0),\qquad
    (1,1,-1,0),\quad (1,1,0,-1),\quad (1,1,-1,-1).          \tag{3}
$$
All their effective classes except $l=0,z=0$ have an explicit expression of length three with no opposite pair, hence a unique effective divisor. The exceptional degree-three system $|3O|$ consists of $O$ plus a hyperelliptic pair.

## 4. A useful restriction on the vertical correction

The rational point actually implies more than the single positive-genus allowance of §1. Choose a finite Galois extension of the local field containing $L_p$ over which the genus-one curve, if present, has a Legendre model as in `degree6.md`. Take a 3-power element $\tau$ of inertia inducing a generator on $L_p$. On the normalization of one strict transform $C_i$, identified with the original $\Gamma$, ordinary semilinear Galois action of $\tau$ corresponds on $T$ to semilinear action followed by a nontrivial power of $\sigma$, since $\tau$ permutes the three lifts. On the residue surface this is that nontrivial deck transformation.

If any component of $C_*$ has positive genus, the argument of `degree6.md`, §1, shows that the source has good reduction and the given component is the image of the original smooth elliptic special fibre. It contains a fixed point of $\sigma$. Indeed the semilinear generic automorphism extends to the smooth elliptic model. Resolve the base points of the isomorphism to the conjugate model by point blowups; each exceptional tree maps to a point since the target special curve has positive genus. Its graph thus projects properly and quasi-finitely to the source, hence is the source by normality. The action on the good special curve fixes the reduction of the rational point. The induced rational map of that curve to $T_k$ is equivariant and extends to a morphism by properness. The fixed point maps to a fixed point, as claimed.

For the elimination of base points used here and below, one may embed the target projectively and remove common divisors from the coordinate system on a regular surface. Its remaining base points are isolated. Blowing up a base point of order $m>0$ decreases the total local intersection of two general members over the point by $m^2$ after the common exceptional factor is removed. For any prescribed finite sequence take coefficients general enough to realize the minimal orders at all successive centres and the generic finite intersection at the original base points. The latter condition is seen modulo sufficiently high powers of the maximal ideal, as the finite length is minimal generically and detected in a finite jet quotient. This bounds the number of blowups. Geometric residue constants can be used throughout.

Consequently the vertical correction
$$
                         V_*=\Gamma_*-3\Delta
$$
cannot contain $E_0$, either outer component $E_s$, the central elliptic component at infinity, or any other fibre of positive-genus normalization away from the two signs. Their preimages have positive genus and are disjoint from the fixed locus since they avoid the branch components. Thus $V_*$ is supported on the $H$ components at zero, the inserted components at infinity, and the inner components and chains at the two signs. At most one inner $A$ component at one sign can occur.

Here is the elementary rule we use for the sign fibres. Compare the intersections of $\Gamma_*$ and $3\Delta$ at $1$ and at $-1$, **interchanging the two signed labels and reversing the chains at the negative sign**. In this comparison the characteristic-zero intersection profile of $\Gamma$ is the same at both signs. Write the three endpoint data in order outer, inner plus, inner minus.

If $\Delta$ misses the intermediate chains, at the sign with no vertical $A$ component there can be no vertical correction. On each chain the two endpoint coefficients of the correction are zero, while the intersection with each intermediate vertex must be nonnegative. The negative chain matrix forces the two intermediate coefficients to vanish. Thus the characteristic-zero chain entries are all zero, at both signs by symmetry. At the other sign the intermediate coefficients now interpolate linearly between the inner endpoint coefficients by the two zero intersection equations. If an inner component has positive coefficient $c$, the difference between the endpoint profiles of $\Gamma_*$ and $3\Delta$ is accordingly
$$
                c(1,-2,1)\quad\text{or}\quad c(1,1,-2).         \tag{4}
$$
Indeed the three length-three chains act as one edge, and the inner endpoint meets the outer. The integer $c$ must be divisible by three for the interpolations to be integral. A zero difference gives no correction anywhere at that sign.

## 5. Residual sums of sections

For $l=(1,1,0,0)$ the possibilities for $\Delta$ are the three full signed rows, as seen in `nine_w.txt`. The row of index zero has identical endpoint data at both signs. Thus no correction can occur there by §4, contrary to the required meeting with the branch chains. For a full plus or minus row the difference of endpoint data of the two triples after multiplication by three is a signed permutation of $(9,-9,0)$, impossible by (4).

For $l=0$, $z=\pm1$ in (1) would give the triple $3\widehat{\pm P}$, excluded by the same difference $(0,9,-9)$ up to sign. Thus only the residual $\Delta=O+B$ with a hyperelliptic pair $B$ still requires treatment for $l=0$. If the pair is supported on $O$ or on $\widehat{\pm P}$ the endpoint data are symmetric and miss the chains, again impossible. The general case is treated separately in `nine_zero.md`.

For the remaining three vectors of (3) the options are the two triples $D_+,D_-$ corresponding to $z=1,-1$ respectively. Write $\iota$ for the hyperelliptic involution. Here are the positive triples; the other triples are their characteristic-zero arithmetic conjugates, interchanging the two signed rows and negating the column index. The lists are explicit sections and can therefore be used in either characteristic.

| $l$ | $D_+$ | $3D_+$ at $1$ | $3D_+$ at $-1$ after swapping |
|---|---|---|---|
| $(1,1,-1,0)$ | $S_{+1}+S_{+2}+\iota S_{-0}$ | $(6,0,3)$ | $(3,6,0)$ |
| $(1,1,0,-1)$ | $S_{+0}+S_{+2}+\iota S_{-2}$ | $(6,0,3)$ | $(3,6,0)$ |
| $(1,1,-1,-1)$ | $S_{+2}+\iota S_{-0}+\iota S_{-2}$ | $(3,0,6)$ | $(6,3,0)$ |

Take $\Delta=D_+$ for notation; the calculations for $D_-$ interchange signs. By (4) the endpoint profile of $\Gamma$ must have outer entry six, and at the other sign there is a vertical inner component of coefficient three with coefficients two and one on each chain in order from that endpoint. This uses the entire positive-genus allowance. At zero all members of $D_+$ meet $H_+$. Since the only possible vertical correction there is a sum of the three $H$ components with square $-3$ each, nonnegativity forces $h_O=h_-=0$. By conjugation $h_+=0$, so $e=3$ and the correction is $3H_+$. None of these sections or vertical corrections meets $O$, and the inserted components at infinity also miss $O$. Therefore $i=0$ and $\beta=3$ gives $j=1$.

The final lines of `nine.txt` verify that the only infinity data $\gamma$ are $(3,3,3)$ in the first row and $(3,0,0)$ in the other two. The square $\Gamma^2$ is **zero** in all three rows. The correction at infinity is zero in the first row and three times the inserted component indexed by column 2 in the other two, by the three diagonal entries $-2$ of the intersection matrix. For $D_-$ use column 1 instead.

## 6. The square-zero pencils

Define a characteristic-zero divisor $F_+$ using exactly the sections $3D_+$ and the vertical corrections just specified for that case. Define $F_-$ by conjugation. Their special cycles are given by the identical section and component formulas. By construction one of these cycles equals $\Gamma_*$. Both $F_\pm$ are linearly equivalent to $\Gamma$. Indeed their horizontal divisors give the same degree-nine class by (2) and $9H=0$. The difference is therefore linearly equivalent to a vertical divisor. Since all component intersections agree, each vertical part is a multiple of a full fibre by the fibre matrices. Its degree on the base is zero by intersection with $O$. This proves the equivalence.

The two divisors have no common component by their lists, including the opposite sign levels of the inner correction and the different inserted components. They are disjoint by their zero intersection, also in the residue characteristic since the lists remain distinct. Their sections give a pencil without base points over the valuation ring: the line bundle equivalence extends since any divisor supported over the closed point is a multiple of the entire special surface and is principal. The irreducible $\Gamma$ is disjoint from both marked fibres in characteristic zero by the same intersection calculation. It is itself a fibre of the pencil since the parameter is constant on it and the class leaves no effective remainder. Its parameter specializes to one of the two marked values.

The support of each marked fibre has relative simple normal crossings. Here are checks beyond the fibre charts. At $H_+$ the three horizontal contacts have distinct $Z$ coordinates of the forms $-\zeta^j$ and $+\zeta^j$. On an inner component, a meeting with a horizontal section has $(Z/D)^3$ with denominator 8 up to sign, distinct from a node with denominator 9. At infinity, in a column containing both a plus row and a conjugate of a minus row, the inserted component separates them because the first derivatives of $Z/s$ in $1/s$ have opposite signs. Each meets the inserted component transversely. Distinct columns in one row are disjoint. A plus section and a hyperelliptic conjugate of a minus section of different column can meet only at the unique solution of $\zeta^a(s+1)=\zeta^b(s-1)$, where $s^2=-1/3$. Their $W$ are units there and their distinct $Z$ slopes give transversality. These possible crossings for two different column differences are at distinct parameters. The other sign follows identically. All these assertions remain valid at $p\ge61$.

Near a point of a marked fibre, the pencil parameter measured from that fibre is therefore a unit times $x^a$ or $x^ay^b$ in relative regular coordinates, with positive exponents among $1,2,3$. Every characteristic-zero fibre at a different parameter specializing there is smooth in that neighbourhood. At a point of such a fibre with $x$ reducing to zero, the logarithmic derivative multiplied by $x$ is $a$ plus an element reducing to zero and is a unit. Properness ensures any singular point of the supposed $\Gamma$ would specialize to such a neighbourhood. But a smooth member would have genus ten by $\Gamma^2=0$ and $K_S.\Gamma=2I_*+9-e=18$. This contradiction excludes all three pencils.

It remains only to exclude $M=0$ with a nonconstant residual hyperelliptic pair. See `nine_zero.md` for that argument.
