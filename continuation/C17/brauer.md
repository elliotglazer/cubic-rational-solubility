# C17. Brauer evaluations for all reducible H tests

**Update.** See [current.md](current.md) and the later [TeX supplement](reducible.tex) for the four-polynomial criterion, the number-field extension, and the unconditional examples.

This supplements [reducible.md](reducible.md). The conditional arithmetic implication there uses (E) and ordinary Schinzel for lists of at most six polynomials of individual degrees at most nine and total degree at most eighteen. This note identifies an unconditional obstruction on X itself sufficient to implement all its old tests. Retain the assumptions of §§1–2 of that file, in particular smoothness, a cubic field D, reducible H, and irreducible G,J.

## 1. The two direct evaluations

Write $M=\mathbf Q(\sqrt\delta)$, with $M=\mathbf Q$ when $\delta=1$, and let $L/M$ be the cyclic cubic splitting D. Let w denote the rotation character on this extension. For the H-roots $t_1,t_2$ in either of (A) or (B) use
$$
 \mathcal A_{12}=
 \operatorname{Cor}_{M/\mathbf Q}
        \left(w,\frac{S-t_1T}{S-t_2T}\right)
                    \quad\text{on }X_D,\qquad T=\operatorname{Tr}(u)/3 .
$$
The two linear factors cut triples of lines that are norms from L individually. Thus the divisor of the ratio is a norm, so this cyclic algebra lies in $\operatorname{Br}(X_M)$ before corestriction. For clarity, at each prime divisor the residue is the valuation times the restricted character. If the character does not vanish on its function field, the valuation of a norm divisor is a multiple of three, and otherwise there is nothing to check. Purity on the smooth surface gives the assertion. This same argument covers the additional ratio below. Corestriction sums the local invariants over all places above the rational place. The calculation of §2 there shows that all terms outside the fixed set vanish on local points. Consequently the corresponding old tests are ordinary Brauer evaluations. In the completely split H case one may simply impose both ratios, using any fixed H-root for the common denominator.

## 2. An additional tritangent plane when H splits and $D=J$

We treat the case of §6 of [reducible.md](reducible.md), so the three H-roots are rational. Over L use exactly the numbering and origin in §6.1 there, with rotation $\sigma P_i=P_{i+1}$ for the linear action on the split curve, and rotation point Q. The generic fibre $X_\eta$ of the original surface has affine rotation $R\mapsto\sigma R+Q$, choosing the sign of w and the numbering of the D and J triples compatibly. The three graph lines through the generic points
$$
                      P_0,\qquad P_1+Q,\qquad P_2+2Q
$$
are pairwise incident. In fact they have different J labels and relative permutation a three-cycle. This is the incidence calculation of [result.md](result.md) §9. They are therefore coplanar. If concurrent their common tangent plane contains all three, and otherwise they form a triangle. Denote the invariant plane over M by $F=0$, and put
$$
        R_X=\frac{F}{S-t_0T},\qquad
        \mathcal A_X=\operatorname{Cor}_{M/\mathbf Q}(w,R_X)
                       \in\operatorname{Br}(X_D).                     \tag{1}
$$
The denominator also cuts the norm of a line. A scalar choice of F changes (1) by a constant algebra. All data are effectively computable from the explicit lines. Formula (1) need only be imposed in this collision. At every good place outside an effectively enlarged finite set the evaluation vanishes. For instance choose a smooth proper integral model, extend the divisors and their norm equality away from finitely many primes, and discard ramification of L. The same residue check gives an unramified algebra on that model. One can also use the regular local ring at a section of the model over an unramified place. Over the unramified cubic splitting extension the divisor is the sum of the three conjugates of a Cartier divisor. A local equation and its two conjugates give the evaluated function up to a unit, so its valuation is a multiple of three.

**Claim.** A family of local points on X orthogonal to (1) and the vertical ratios of §1 automatically meets the extra test (G) whenever the soluble $\beta$-plane branch is needed. More precisely in that branch take any points on the corresponding old smooth plane fibres. Their value in (G) sums to zero. All choices can be taken off the finitely many generic exclusions by local density and constancy.

## 3. A divisor comparison on the product

Let $C_\eta$ be the generic fibre of the plane of $\beta$ in §6.1 of [reducible.md](reducible.md), with $k=0$. It suffices to treat a split plane because this branch assumes local points at every old place. The other places are covered by the unramified and line-section arguments there. Under the identification with the split $E=E_{H(s)}$ over $L(s)$, the affine rotation of this second fibre is $R\mapsto\sigma R+P_0$. Thus on the generic product, identified over $L(s)$ with $E\times E$, the action used for descent is the ordinary coefficient action followed by translation by $(Q,P_0)$.

Use the divisors
$$
 D_X=(P_0)-(O),\qquad D_C=(A_1)-(A_2),\qquad
 R_C=L_1/L_2 .
$$
Here $A_n=nQ$ and $L_i$ are the component lines at $t_0$ of that plane. On the corresponding generic fibres
$$
                  \operatorname{div}(R_X)=N D_X,\qquad
                  \operatorname{div}(R_C)=N D_C .
$$
For the first equality the denominator on a smooth section is $(s-t_0)T$, and T cuts the three coordinate flexes. For the second, the affine rotation cycles the three letters $A_l,B_l,C_l$ at fixed l and these are exactly the base points on $L_l$.

Put $\Gamma=\Delta_E-(O\times E)-(E\times O)$. The class of $(\sigma-1)\Gamma$ in
$\operatorname{Pic}^0(E\times E)=\operatorname{Pic}^0(E)\times\operatorname{Pic}^0(E)$
is
$$
                             (-P_0,-Q).
$$
Indeed the coefficient action fixes $\Gamma$ and differences by translation belong to $\operatorname{Pic}^0$. On a general slice $E\times\{y\}$ the difference has point class $(y+Q-P_0)-Q-y+O=-P_0$. The other slice gives $-Q$. Since the class of $D_C$ is $-Q$, the divisor
$$
       \operatorname{pr}_1^*D_X-\operatorname{pr}_2^*D_C
                                      +(\sigma-1)\Gamma
$$
is principal over $L(s)$. Here one uses the standard identification of the dual of a product of abelian varieties with the product of the duals, or the see-saw principle. A principal divisor defined over the field has a function there by Hilbert 90. Taking the norm of this function f gives
$$
                 N f = c(s) R_X/R_C,\qquad c(s)\in M(s)^\times.        \tag{2}
$$
This identity compares the two local cyclic symbols even when neither torsor over the fibre has a global point.

## 4. Removing the parameter factor

We show that modulo norms from $L(s)$,
$$
           c(s) \equiv c_0\prod_{i=0}^2(s-t_i)^{m_i},
     \qquad c_0\in M^\times,\qquad \sum_i m_i\equiv0\bmod3 .            \tag{3}
$$
Use the product of the two blown-up pencils over the parameter line. At a closed point outside the H-roots the special fibre is geometrically integral on each side, and generically smooth. This includes the irreducible nodal G members and the smooth members at infinity. The product fibre gives a discrete valuation on its generic smooth locus, with ramification index one over the parameter valuation. Neither $R_X$ nor $R_C$ has a vertical divisor there. Indeed the three numerator sections of F and the three exceptional denominator sections on the first pencil are horizontal, with the denominator having vertical part only above $t_0$. The two lines on the second plane have vertical part only above $t_0$ as well. Thus (2) forces $\operatorname{ord}c$ divisible by three whenever the residue field of that parameter does not contain L. This follows by geometric integrality, since the residue function field of the product then still has nontrivial cyclic cubic extension by L. At infinity in particular the order is divisible by three. At a finite parameter whose residue field contains L, the corresponding monic irreducible polynomial over M is a norm from $L[s]$, by factoring it over L into the three conjugate monic factors. Removing these norms and ordinary cubes proves (3).

Now take simultaneous local points of X orthogonal to the indicated evaluations. By smooth local density take them on smooth fibres off exceptional parameters without changing these evaluations. If $\beta$ is locally soluble at the old choices, it is locally soluble on the chosen fibres at all other places by §6.1 of [reducible.md](reducible.md). Choose local points of its plane on the same fibres. Evaluate (2), first on the open avoiding the auxiliary divisor and then by continuity at every point where the ratios are defined. One can avoid all excluded parameters since the generic identity excludes only finitely many fibres. In the sum of the symbols for $c(s)$, constants drop out by reciprocity. By (3) the rest consists of the H ratios. When $\delta=1$ their sums vanish by the imposed vertical evaluations. When $\delta\ne1$ they vanish after summing over M above each rational place, since the $t_i$ and chosen s are rational locally while conjugation negates w. This uses only the finite family of evaluations specified above. The total for $R_C$ is therefore zero. Its unprescribed terms vanish by the base-point check in §6.1 there. This is exactly (G).

Consequently in the collision one may impose (1) on X in the ordinary finite local test instead of testing (G) on the auxiliary plane. A rational point necessarily passes by reciprocity. No separate additional test is needed when the dual detector or private-twist branch succeeds, and imposing (1) there is harmless for the conclusion. In conjunction with [reducible.md](reducible.md), orthogonality to the indicated finite family suffices under its two hypotheses. In particular this gives the conditional Brauer–Manin implication for every reducible H in that setting.
