# C12. One rational prime-value assumption and exact preservation of the projected lift

This strengthens [schinzel.md](schinzel.md) in the case $\epsilon=+1$ and full rotations. Assume the common geometric and compatible length-two inputs of [original.md](original.md) §3, with the retained good split probes of [C25/probes.md](../C25/probes.md) on the axes and spanning the kernel of the rotations on the fixed scalar characters. Use the notation
$$
  e,r,t\text{ of signs }(-,+,\delta),\qquad
  B=\begin{pmatrix}0&b&-\gamma\\-b&U&G\\-\gamma&-G&V\end{pmatrix},
  \qquad D=\tau I+B,\qquad X=ce+\psi r .
$$
The column convention is that of [exceptions.md](exceptions.md). Thus $b,\psi$ are positive, $\gamma$ has sign $\delta$, $G$ has sign $-\delta$, and $c,\tau,U,V$ are negative. The three rotations $b,\psi,\gamma$ and the scalar labels $c,\tau$ are independent. We impose one extra input:

*An irreducible nonconstant integer polynomial with positive leading coefficient and no fixed prime divisor takes prime values at arbitrarily large positive integers.*

The only polynomial to which this is applied below comes from taking the norm of a single irreducible boundary polynomial, as in [C26/oneprime.md](../C26/oneprime.md) §1. In the first commuting row of (78) and more generally for $\delta=-1,\ G\in\langle b,\psi\rangle$ its degree over the final base before taking rational norms is just nine. This is also the degree throughout $\delta=+1$.

**Claim.** After allowable preliminary extensions of degree prime to three there is one fixed base $k$, $K=k(\zeta)\ne k$, and a final scalar on this field with the following properties. There are two actual elliptic points, their first labels and the mixed $X$ are unchanged by the last specialization, and the marked class has its compatible mixed second Selmer with the actual lower elliptic comparison. On this same scalar
$$
 \begin{split}
 S_\Sigma^+ &=\langle b,\psi,\gamma\rangle^+,\\
 \text{every positive scalar coordinate part of }S_W,\ S_P,\
 S_\pm &\text{ belongs to } A=
 \begin{cases}
        \langle b,\psi,G\rangle&(\delta=-1),\\
        \langle b,\psi,\gamma\rangle&(\delta=+1).
 \end{cases}
 \end{split}                                                       \tag{151}
$$
Here $S_P$ is the projected local system of [relative.md](relative.md) §2, and $S_\pm$ are the two elliptic first systems. The rank bound $\dim R_W/U_W\le1$ on this twist would therefore suffice under finite three-primary mixed Sha. We do not prove that bound.

## 1. A tangent parameter with one degree-nine orbit

Begin with the two actual elliptic points on a compatible seed, taking $C=y_0$ for the first point $(x_0,y_0)$ of $y(y+AT_0)=x^3$. In the equations in this section $A$ denotes the elliptic coefficient, not the character space in (151). Consider the smooth cubic surface of [C25/variation.md](../C25/variation.md) §2
$$
          \operatorname{Im}\Big(\frac{w^3/C-Cz^3}{A}\Big)=0,\qquad
     T=\frac{w^3/C-Cz^3}{A},\qquad O=(x_0,1)
$$
in $\mathbf P(K\oplus K)$. It gives actual points with $y=Cz^3,\ x=zw$, and the conjugate, of the same first labels. Let
$$
           K_c=K(\sqrt[3]C,\sqrt[3]{\bar C}),\qquad
           \Gamma_{K_c}=\ker(b,c)\subset\Gamma_K .
$$
Over $K$ the zero divisor of $T$ is geometrically the nine lines with defining ratios $w_1/z_1=\alpha,\ w_2/z_2=\alpha'$ in the two components, where $\alpha^3=C^2,\ (\alpha')^3=\bar C^2$. These form one free orbit of $\operatorname{Gal}(K_c/K)$, since $c,b$ are independent.

Cut by the tangent plane at $O$. It contains none of the nine lines and none of their intersection points. Indeed the three intersection points of each type, with one pair of coordinates zero, are conjugate under the positive group. A plane through one must contain the whole coordinate line through that triple, impossible since the two corresponding tangent coefficients are nonzero. Containing one of the nine lines is consequently impossible as well. This proves that the boundary consists of nine distinct simple points, on the smooth locus of the section by transversal intersection with each line. Each has field exactly $K_c$ over $K$, by unique membership of its boundary line and the free action.

The section has an ordinary node at $O$. In fact its tangent quadratic is the restriction, modulo the span of $O$, of the nondegenerate diagonal form with coefficients the four diagonal cubic coefficients multiplied by the four coordinates of $O$. The tangent plane is the orthogonal complement of $O$ for this form and $O$ is isotropic, which proves nondegeneracy on the quotient. The determinant of the four-space over $k$, modulo squares, is $N_{K/k}x_0$. In the split coordinates it is $N_{K/k}x_0/((2\sqrt{-3})^4 N_{K/k}(A)^2)$, and the basis change to the two pairs of conjugate coordinates has determinant $(2\sqrt{-3})^2$ up to sign in $k$. Removing the hyperbolic plane therefore gives tangent-cone discriminant $N_{K/k}x_0$ modulo squares.

The section is geometrically irreducible. Any proper component defined over $K$ would meet the boundary in a nonempty proper Galois-invariant subset by the intersection degrees and simplicity of the nine points. Geometric reducibility without such a component would require three conjugate lines. A singular rational point would then be on all three, contrary to the ordinary node. Projection from $O$ gives the usual rational normalization by directions of lines through the node.

We may arrange that adjoining $\sqrt{N x_0}$ leaves the cyclotomic field quadratic. If $k$ has a real place this is immediate. Otherwise, at the initial seed construction retain an extra good large inert prime with the quadratic sign fixed, all rotations zero, all outputs units and $N(x_0)$ a local square. This is an admissible open prescription in the positive chart (3). In the residue quadratic field choose $q\ne0$ with $F\ne0$, and $s\ne0$ with $G,H\ne0$ and square $N(sq)$. For a residue field downstairs of size $Q$, each vanishing exclusion costs at most $3(Q-1)$ choices out of $Q^2-1$, while the norm-square condition gives half the choices. The norm of the scalar multiplier $R$ in (3) is a square. Use split copies at every successive extension up to the seed and retain the open condition at the near-seed changes. Thus $N(x_0)$ and $-3$ have distinct local square classes somewhere. This auxiliary unit condition contributes no new ray cost.

The resulting extension of degree at most two, when needed, preserves the independent three-characters. A split axis probe retained over degree two still has a nonzero reading in the required line since the local degree is one or two. Likewise the multiples of preseed kernel readings still span that kernel. Pass to this field and rename it $k$. Place a rational branch above the node at parameter zero, and all nine boundary points at finite nonzero coordinates. Choose homogeneous cubic forms for the normalization with no common zero, scaled at zero to the seed coordinates. The resulting scalar ratio $T/T_0$ is a degree-nine polynomial with constant coefficient one and precisely that transitive boundary, simple. Let $\theta$ be a root. Its field over $k$ has degree nine, and $K(\theta)=K_c$.

## 2. An optional extra labelling

This paragraph is needed only if $\delta=-1$ and $G\notin\langle b,\psi\rangle$. Enlarge the field at a boundary root by imposing one additional label, the cyclic cubic of the positive character $\psi$ over $k$. Such a field exists by extension of the invariant character across the quadratic group, and is disjoint from $K_c$ over the base in the sense that their compositum has degree three over $K_c$. Denote by $F=K_c k_\psi$ the Galois compositum. Use [C10/splitcurve.md](../C10/splitcurve.md) §§6–7 with a single transitive label set above the single boundary orbit, the three embeddings of $k(\theta)k_\psi/k(\theta)$. Retain the old seed parameter by the zero-to-input convention. One may use a primitive polynomial of $F$ for the initial degeneration and blocks of size at least five. The proof there uses only the free orbit of primitive conjugates, general critical values, the product of symmetric groups on the geometric fibres, and Hilbert specialization preserving the within-block group. The assigned labels are transitive by the above independence. It works also with the conjugation action here. Require split copies at all protected finite places using [fixed.md](fixed.md) §2 for the local open conditions in that Hilbert specialization.

After this preliminary prime-degree extension rename the fields. We have a single irreducible boundary polynomial $h$ normalized at zero, degree divisible by three and $T/T_0\equiv h$ modulo cubes. For its root $\theta'$ put $E=k(\theta')$. Then
$$
 E\supset k(\theta)k_\psi,\qquad E\cap F=k(\theta)k_\psi,\qquad
                 E K/F\text{ has no cyclic cubic subfield}.         \tag{152}
$$
The last assertion follows because the within-block action over $F$ is the full symmetric group and the root field is its point field, of degree bigger than three and without an intermediate field. In particular $K\not\subset E$. The equation for the scalar uses a homogeneous scaling of the input coordinates, with scalars changing $T$ only by cubes.

In all other cases use the original degree-nine polynomial as $h$ and $E=k(\theta)$, $F=K_c$, without further movement. Here $EK=F$. In both versions $F/K$ is an elementary abelian three-extension, and its positive additive quotient is contained in $A$ of (151).

## 3. A second cochain on the $t$-direction

For $\delta=-1$, write $N_t$ for the bottom $t$-coordinate in the compatible seed mixed second cocycle $N_2$ lifting $X$. Use a first-coordinate splitting modulo $\lambda^2$ as in [C25/inert-rank.md](../C25/inert-rank.md) §2. Then
$$
                       dN_t=\gamma\cup c+G\cup\psi .                \tag{153}
$$
The formula is unchanged by the scalar part of $D$ since $X_t=0$. The convention $dZ(g,h)=Z(h)-Z(gh)+Z(g)$ is used. If $G=u b+v\psi$, put $\widetilde N_t=N_t+v\psi^2/2$, with the pointwise square. Otherwise put $\widetilde N_t=N_t$. Then $\widetilde N_t$ restricts to an additive character on $\Gamma_F$, by (153) and the fields in §2.

We may and do use positive sign for $\widetilde N_t$ on $\Gamma_F$ under the chosen involution over $k$. To see the compatibility here, fix an order-two lift of the sign on the finite data of the two layers, in particular on $N_2$ and its conjugate, and use an equivariant residual splitting. A lift of $X$ is of signed type plus in the signed length-two model, so its bottom $t$ has positive scalar sign. Average the mixed and the elliptic length-two representatives with their conjugates. The averaging can be done on cocycles with the same first entries and $\eta$ in the comparison. In detail the two elliptic representatives after conjugation differ by coboundaries of division translations. These have bottom digits of torsion Kummers. Hence the averages still come from choices of actual divisions of the same points. The mixed average remains Selmer and $p$ still gives the fixed signed mark. Equivalently the conjugation of two such choices is allowed throughout and every equation below is linear. The first residual actions over $K$ are trivial, so the signed splitting and the averaged second bottom are literal on the chosen finite quotient. A possible change of first-coordinate splitting adds an old additive character and causes no issue if the same choice is made before selecting primes.

On $\Gamma_F$ this additional character is independent of all restrictions of additive characters over $K$. Indeed take a commutator $[g,h]$ of elements of $\Gamma_K$ with $\gamma(g)=c(h)=1$, all their other entries among $b,\psi,c,\gamma$ zero. This is possible by independence. The commutator lies in $\Gamma_F$ and reads a nonzero value on (153), irrespective of $G$, since both $\psi$ readings vanish. This also works with any additional additive characters on the list. Finally the same independence holds on $\Gamma_{EK}$, since any nonzero linear combination of additive characters over $F$ disappearing there would give a cyclic cubic subfield forbidden by (152).

## 4. The fixed-field prime choice and the last Frobenius

Let $S$ contain all protected places, all ramification of the displayed data, all bad places, all places over three, the exceptions for $h$ in [schinzel.md](schinzel.md) §1, and all places needed there for local continuity. Enlarge using all the finitely many components and constants before choosing probes. Let $H_S^+$ be the positive scalar space unramified outside $S$ on $K$.

Choose good inert probes at which $h$ has the specified simple root, with readings over $K$ spanning the annihilator of $A$ in the dual of $H_S^+$. Require zero on $A$ at every probe, and in the case $\delta=-1$ require
$$
                         N_t(\mathrm{Fr}_K)=0.                     \tag{154}
$$
Indeed choose a complement of $A$ in $H_S^+$. Its characters and the characters in $A$ modulo those factoring through $F$ retain full independent evaluations on $\Gamma_{EK}$, by (152). In the negative-$\delta$ case append the independent character in §3. For precision about the square of the inert Frobenius, choose a lift $s\in\Gamma_E$ of conjugation having order two on the finite coefficient and cochain data. Such a lift exists because the finite quotient for these data has three-group kernel over $K$ and $\Gamma_E$ projects onto the order-two quotient. The data include $H_S^+$ and the normalized cochain of §3, not the entire symmetric closure of the boundary. Its restriction on the three-part can differ from a previous choice of involution by conjugation. At elements killing $c,b,\psi,\gamma,G$ this difference does not change a reading of $N_t$, by the commutator formula from (153). When adjusting a lift by $g\in\Gamma_{EK}$, choose $g$ to kill all of $b,\psi,G,\gamma,c$, prescribing half the requested complementary readings and zero on $\widetilde N_t$ when present. In the negative-$\delta$ case $\gamma$ is a further independent negative character over $F$, independent of the positive list and of $\widetilde N_t$ by the same commutator. In the positive-$\delta$ case $G$ is negative and can be set to zero with the positive readings. Then $(gs)^2$ gives exactly the requested data. Chebotarev on the finite joint quotient including the boundary supplies the desired primes with this element and the chosen embeddings of $E$. Their residue fields fix the selected root. At all such places the rotations vanish and $B=0$ locally over $K$, since negative scalar characters unramified at inert primes vanish there.

Add extra probes of zero prescribed readings to arrange (147) for the one polynomial $h$. At every probe impose order one in the indicated simple branch. Use [schinzel.md](schinzel.md) §1 with $s=1$, keeping the parameter sufficiently near zero at all finite places of $S$. Write $u\in k$ for the resulting parameter. The only new scalar ramification outside the probes is one further inert prime $q_*$, of order one on $h(u)$.

Every character in $A$ vanishes also at $q_*$. Indeed apply reciprocity over $K$ with $h(u)$. At $S$ it is sufficiently near one and at the probes the readings vanish. At $q_*$ there is one prime of $K$, of order one on $h(u)$, so the unramified Frobenius reading must vanish. All the remaining entries of $B$, and $c$, vanish locally by negative sign. Thus this prime also has $v=0,\ B=0,\ X=0$ over $K$.

For (154) at $q_*$ use instead the character $\widetilde N_t$ on $EK$ and the element
$$
                           1-u/\theta',
                \qquad h(u)=N_{EK/K}(1-u/\theta') .
$$
Use $\theta$ for $\theta'$ in the undeformed case. Its local values at $S$ are near one. Outside $S$ it is integral. At each probe or $q_*$, precisely one place above the place of $K$ has positive order, and that order and relative residue degree are one by the norm equality. The chosen probe evaluation is on this very place by the specified simple root. Thus all probe contributions to reciprocity vanish by (154). The unique remaining valuation one forces zero on the Frobenius at $q_*$ as well. Its restriction is an ordinary reading of $N_t$, because $\psi$ vanishes locally and the characters in its differential vanish there. This proves (154) at **every** new ramified place without any auxiliary condition on Frobenius in the prime-values assumption.

## 5. The projected lift on every final test

At each new place every mixed and elliptic coordinate condition is the common negative line of scalar inertia. Thus their positive scalar parts vanish there, including those of the projected tests and the scalar sum $S_\Sigma$. The remaining places off $S$ are good with unramified conditions. The probe readings consequently give inclusion in $A$ as in (151). For $\delta=-1$, if $G$ is independent of $b,\psi$, its extra contribution to $S_\Sigma^+$ is excluded by a retained split probe killing $v$ with $G\ne0$. Such probes were included on the fixed character space. At that probe the elliptic and $e$-projected lines are the common ramified scalar line, so the unramified positive combination must vanish. This proves the first assertion of (151), using the actual elliptic labels and the mixed torsion for the reverse inclusion. All first comparisons hold since at each new ramified place $X=0,\eta=0$.

Consider $\Phi$ of (31) on the new projected tests $Y\in S_P^+$. The first elliptic labels are fixed. Choose the new actual elliptic divisions using their normalized $g$-roots from [relative.md](relative.md) §1 equal to the old roots multiplied by $z,\bar z$ in the normalized surface coordinates. At old protected places they are precisely the near-seed continuations in the near-one scalar identification, as in [C25/projected.md](../C25/projected.md) §2. Take a global mixed cochain lift with $p$-comparison against these elliptic divisions by pointwise adjustment in the bottom $e$-coordinate.

For $\delta=-1$, $Y_r\in\langle b,\psi,G\rangle$. Subtract projected torsions $D e,\ D t$ and the projected mark $X$ to reduce to $Y_r=0$. These three tests already have zero $\Phi$. In this last case use the seed $N_t$ as the bottom $t$-coordinate of our global cochain. Its differential in this coordinate is correct by (153), which is independent of the scalar. The global contracted differential in (31) is therefore identically zero. At old places the continued local mixed lifts also have this $t$-coordinate. A scalar frame change adds a multiple of $X$ at the bottom and $X_t=0$. The coherent elliptic division choices allow the same lifts with the required $p$-comparison, since the global frame is simultaneous on all three factors and $Q\cdot X_{\rm total}=0$. At new scalar-ramified places the chosen global $t$-cochain vanishes locally by (154) and unramifiedness. One may use zero local lifts of the zero mixed upper class plus a bottom multiple of $D e$ to match the actual elliptic lower contributions. This works since both elliptic upper classes are zero there, the two bottom Kummers lie in the same scalar line and $D e=\tau e$ locally. The $t$-coordinate stays zero. All other good terms are unramified. This proves $\Phi(Y)=0$.

For $\delta=+1$ both $Y_r,Y_t$ are positive, hence in $\langle b,\psi,\gamma\rangle$. These characters are unramified at each retained axis probe. The local projected graph of the mixed derivative forces the value pair of $(Y_r,Y_t)$ to be proportional to $(-b,-\gamma)$ there, since the only possible inertia not observed in the projection is that of the $e$-component. Evaluating on the three independent axes gives $Y_r\in\langle b,\psi\rangle,\ Y_t\in\langle\gamma\rangle$. Subtracting $\operatorname{pr}_P D e$ and $\operatorname{pr}_P X$ leaves at most $b r$, handled by (33) of [projected.md](projected.md) with its stated geometric inputs. The compatibility at the old places and zero rotations at the new places are precisely those required in §4 of that reference.

In either case $\Phi$ thus vanishes on the whole new $S_P^+$. For clarity, the resulting global lift can be obtained as follows. Lift the first $X$ globally as a length-two cocycle using local liftability and the Brauer injection on the constant bottom over $K$, then impose $p=\eta$ by the bottom $e$-adjustment, which is now additive by (12). At every place compare to the local actual lifts with the same $p$-value. Their differences are bottom classes in $P$. The dual Poitou–Tate tests for correcting these differences modulo $P\cap\mathcal K_v(W)$ are exactly $S_P$. The signed sum of their pairings is (31), using zero differential for the chosen global lift. Only the plus tests are required after averaging by conjugation with the coherent elliptic comparison, as in [C25/direct.md](../C25/direct.md). Hence there is a global $P$-correction, giving the claimed exact second Selmer. Alternatively for the rank implication it already suffices that $\Phi$ vanish on $\operatorname{pr}_P S_W^+$, by (32).

The two actual elliptic points, (151), and the nonzero mixed first mark occur on a **single** final field and scalar. The claims at arbitrary $\delta$ here concern this conditional reduction. The primary radical of $W$ on that scalar remains uncontrolled.
