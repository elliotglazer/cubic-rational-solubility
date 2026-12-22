# C12. Additional automatic rows from the second derivative

This continues [projected.md](projected.md), with the same geometric setup, the full first chart choices of [support.md](support.md), and the projected obstruction $\Phi$ of (31). It supplies additional old tests killed on the same construction. Hypotheses for the linear maps are in §1; §6 gives the explicit applicability test. There is no finiteness assumption here.

## 1. Statement

On the fixed mixed first kernel $M=\langle e,r,t\rangle$, write $D=D_W=\tau I+B$ for the symmetric first torsion digit of the current twist, so $B e=-b_0r-\gamma t$. In the notation of [C25/probes.md](../C25/probes.md) it is $B$ that is fixed before specialization. Work on the preliminary cyclotomic field $K_0=k_0(\zeta)$, then restrict to the single final $K$ chosen by the construction. Let $L$ range over the linear space of self-adjoint endomorphisms of $M$ such that
$$
 L\text{ commutes with the conjugation signs},\quad
 w=L e\in P=e^\perp,\qquad
                    L D(g)e=D(g)w\quad(g\in G_{K_0}).                \tag{41}
$$
The last condition is independent of the scalar twist. The zero-order sign conventions use $\beta=\operatorname{diag}(1,-1,1)$. The test is $Y_L=\operatorname{pr}_P L X_W$, with $X_W=c e+\psi r$.

**Claim.** One can add finitely many good correction places in support.md §3, preserving all its assertions and the geometric comparisons of projected.md, so that simultaneously for each (41)
$$
                  Y_L\in S_P\quad\Longrightarrow\quad
                                \Phi(Y_L)=0.                          \tag{42}
$$
In fact the same proof works on any linear combination of these tests and the $\psi r,b_0r$ tests of projected.md, with a projected condition only on the sum after the known $\psi r$ and torsion subtractions. The construction concerns the original affine charts and is also compatible with the optional split probes of C25. It does not restrict the number of new Selmer classes.

## 2. An additive second-digit character

Fix a lift of the signed basis of the mixed lattice through $\lambda^3$ and write on the positive group
$$
                  R(g)=I+\lambda D_g+\lambda^2 E_g
                                               \pmod{\lambda^3}.
$$
Use integer lifts for entries of $D_g$; changing them by multiples of three changes nothing. One can arrange that a conjugation representative is diagonal with the given signs on the basis, and semilinear on the coefficients. Indeed over the positive field the residual action is trivial, so the image through the required level has three-power order. In the extension by the sign take an involution and average the lifted basis vectors with their appropriately signed images. The equations for multiplication are
$$
                 D_{gh}=D_g+D_h,\qquad E_{gh}=E_g+E_h+D_gD_h .
$$
For $L$ as above define
$$
                  \theta_L(g)=\beta(E_g e,w)
                         -\tfrac12\beta(D_g e,D_g w).                 \tag{43}
$$
This is additive because $\beta(D_h e,D_g w)=\beta(D_h e,L D_g e)$ is symmetric in $g,h$, exactly canceling the cross term in $E_{gh}$. It is unchanged by scalar twisting: the changes $D_g\mapsto D_g+sI,\ E_g\mapsto E_g+sD_g+s^2I/2$ cancel in (43), using $w\perp e$. The deck expansion follows from $\sigma\equiv1+\lambda+\lambda^2/2\bmod\lambda^3$. Its conjugation sign is positive, since $e,w$ have the same residual sign and the two powers of $\lambda$ contribute no sign. Thus $\theta_L$ descends to an additive character of $k_0$. Include the ramification of all these fixed characters in the initial old set.

## 3. A formula for the projected trace

Write $X=X_W$ in this note. On any twist with a local actual length-two lift $X+\lambda Z$, use the scalar two-cochain
$$
  F_L(X,Z)(g,h)=
       \tfrac12\beta(D_g X_h,L X_h)+\beta(Z_g,L X_h).                 \tag{44}
$$
This is a cocycle. In fact $\beta(D_g u,Lv)$ is symmetric for $u,v\in\langle e,r\rangle$: equality when one is $e$ is precisely (41) and both operators are self-adjoint. Thus the differential of the first term is $\beta((D\cup X)\cup L X)$, by expansion of $X_{gh}=X_g+X_h$. The differential of $Z$ is $-D\cup X$. Formula (44) is linear in $L$.

When $Y_L\in S_P$, the sum of local invariants of (44), up to a fixed sign, computes $\Phi(Y_L)$ using the local lifts of (15). Indeed the first arguments of the two contracted cups in (31) lie in $P$, so we may replace $Y_L$ by $L X$ there. If $R_W^0=X+\lambda Z^0$ is the global cochain of (31), the primitive for this formula is exactly (44) with $Z^0$ in place of $Z$, by the same differentiation without assuming a cocycle lift. Subtracting cancels all global lower entries.

At an original old place we may use the **geometric** mixed lift in (44). The adjustment for (15) is a multiple of the bottom $D e$, and
$$
             \beta(D e\cup L X)=\beta(D w\cup X)
$$
is exact by the existence of $Z$, since its negative is the differential of $\beta(w,Z)$. Equally, changing a scalar frame adds a multiple of $\beta(X\cup L X)$, exact by symmetry. All cups in these assertions are literal cochains on the positive field.

At good unramified places off three we may take unramified lifts. At fresh ramified places $X=aD e$ as in result.md §3, so $L X=aD w$ is an actual local first Kummer. Thus arbitrary bottom Kummer adjustments are harmless there by exact local self-duality. In particular one can take $Z=aE e$ by literal division of the torsion point $ae$. These preferences also give a fixed sum of (44) without first knowing $Y_L\in S_P$, and are linear in $L$.


## 4. The residue and every dependent character

Let $\phi$ be the scalar change to the first digit from the fixed unvaried model, so it is the Kummer cocycle of the twist parameter up to one fixed unit. At a good fresh prime with ramified scalar let $i$ be a tame inertia generator, $s=\phi(i)$, and $g$ an arithmetic Frobenius. In the finite data being used inertia is scalar of order three and commutes with $g$. Compute the commutator value of (44) with $X=aD e,\ Z=aE e$. The four terms of
$(F_L(i,g)-F_L(g,i))/a^2$ when $a\ne0$ are
$$
  \tfrac{s}{2}\beta(D_g e,D_g w)
    +\tfrac{s^2}{2}\beta(e,D_g w)
    -\tfrac{s^2}{2}\beta(D_g e,w)
    -s\beta(E_g e,w)=-s\theta_L(g).
$$
For $a=0$ the value is zero. Thus the Brauer residue is the residue of
$$
                         -a^2\phi\cup\theta_L.                       \tag{45}
$$
One can read this without any choice of normalization of numerical invariants: both sides restrict trivially in degree two on tame inertia and the residue is computed by the same mixed commutator. In the finite quotient for this calculation a splitting on inertia exists since (44) is zero on pairs of inertia elements by $w\perp e$. The same comparison works at a horizontal divisor of the direction variety with $g$ any residue group element, not just Frobenius. At a good finite prime equality of residues gives equality of local invariants.

Suppose first $\theta_L\in\langle \psi,b_0,\gamma\rangle$. Write $\theta_L=\theta_0+\nu\gamma$, $\theta_0\in\langle\psi,b_0\rangle$. Over the geometric direction cover of support.md, the class
$$
                         F_L(X,Z)+\phi\cup\theta_0                    \tag{46}
$$
is unramified. Here $X,Z$ are from the geometric mixed point and a division through the common lattice. To check canonicity, the common cobounding point over the original one is ambiguous by a multiple of $Q$ on $J'$, hence the first mixed division by a multiple of $e$. This changes $Z$ by a multiple of $D e$; final-division ambiguity is in the constant first kernel. Neither changes the class, by §3. This proves invariance on the open, where the finite division choices are étale. At a boundary divisor replace the old cobounding point by $m_0=L_0-\ell$, using the henselian difference argument of paper/basejoint.tex. The corresponding rational mixed point is $ae$, where $a$ is the top coordinate of $m_0$ up to the fixed convention. Indeed represent $m_0$ in $J$ by $\lambda^{-1}\widetilde m_0$; use the same point upstairs on the common lattice and project to $J'$. Multiplying by $\lambda$ gives the first-kernel vector of $\lambda\widetilde m_0$ on $J'$, which equals $aQ$. Hence $X=aD e$; for the residue use $Z=aE e$. Other lifts at this point change $Z$ by $D m$ for some constant vector $m$, whose cup against $D w$ is exact by the second-digit formula.

On the $12$ grid $a=0$ and $\psi,b_0$ vanish on its stabilizer. On the other two grids $a=\pm1$ and $\gamma$ vanishes there. These are the literal rotation formulas of paper/definitepair.tex, by subtracting the labels from $\ell_{12}(0,0)$. Thus (45) gives zero residue for (46) in every case. Purity and corestriction to the original surface apply as in projected.md §3. Include all such transferred classes in the finite initial geometric comparison. Their Brauer–Manin sums vanish, with both local directions counted.

At a new ramified place the same cancellation holds by (5)–(6): if $a=0$ then $b_0=\psi=0$ locally, and if $a\ne0$ then $\gamma=0$. At a new unramified good place all terms have zero invariant. The additional symbol in (46) has global sum zero by reciprocity. Thus the chosen sum of (44) vanishes for every dependent $\theta_L$. This argument includes $\theta_L=0$.


## 5. The independent characters

Let $f_1,f_2,f_3$ be the three functions in support.md; write $\phi=\kappa[f_1 f_2 f_3]$ in the common Kummer convention, for a fixed nonzero unit $\kappa$. At each new nonunit output prime of the CRT construction there is just one nonunit output in primitive homogeneous coordinates. Its order is one. The optional probes of C25/probes.md §2 also have just one nonunit output, of order two. At a first or second output $a\ne0$ by the $y$-valuation, whereas at a third output $a=0$. Consequently the fresh contribution of (44) equals that of
$$
                      -\kappa[f_1 f_2]\cup\theta_L                  \tag{47}
$$
by (45). This holds at every new prime left out of the fixed geometric and correction places: if all outputs are units the invariant is zero. Homogeneous rescaling changes the indicated values only by cubes. Additional good places used for coefficient denominators in the construction have unit-output data.

By reciprocity, the **total** invariant sum of (44) is therefore computed from the fixed geometric and correction places alone, by summing
$$
                 F_L(X,Z)+\kappa[f_1f_2]\cup\theta_L                 \tag{48}
$$
there. These are stable finite data under the approximations in support.md. Use the two local directions after their quadratic realization over $k_1$ and over the associated $K_1$. Each of these places is then replicated $n$ times by the prime-degree construction, so we may work with (48) over $K_1$ before the last field choice. The value of this sum is linear in $L$. By §4 it vanishes on the subspace where $\theta_L\in\langle\psi,b_0,\gamma\rangle$: apply the ordinary specialization once, or just use reciprocity in this identity on that specialization, since $3\nmid n$.

For the remaining linear functional take a good prime of $k_1$ split in $K_1$ with all three rotation readings zero, and prescribe arbitrary compatible values of the $\theta_L$ on the chosen Frobenius. Chebotarev permits exactly the functionals on their span modulo the rotations. Indeed the evaluation pairing with the common kernel of the rotations has that kernel on the character side, and all these fields were fixed before the degree-$n$ specialization. The $\theta_L$ have positive sign. Use the local choices of support.md §3 (the pure $\gamma$-prime prescriptions there, now with $\gamma=0$). They give all three output orders exactly one, with both split components in the second chart. This only uses $b_0=\psi=0$ locally. The scalar twist is unramified, so (44) has zero invariant using unramified local lifts. All the Artin sums of support.md are unchanged because the rotation readings vanish. The added term in (48) has order two against $\theta_L$ at each of two split components, giving $4\kappa$ times the prescribed Frobenius reading, up to the fixed orientation of the invariant. This is a nonzero unit. Thus one can cancel (48) simultaneously for all $L$. The additional prescribed place has unramified scalar and is treated like the other correction places, before selecting the affine line or the final polynomial. No independent assignment to a character of the as-yet unknown number field is made.

This proves (42). For the assertion on combinations, the equality of traces on cochains used for $\gamma t$ in projected.md does not require membership of $\gamma t$ in $S_P$ separately when the preferred local choices are used. The corrections at the old places and at $a=0$ were multiples of $D e$, invisible on this test, and at $a\ne0$ it is zero. Thus the same common local choices give zero on that summand as well. For the sum lying in $S_P$, independence and the projected interpretation then follow from (31).


## 6. Which projected tests this covers

Suppose the rotation image is full and the entries of the fixed $B$ have no dependence involving $\psi$, in the precise sense that
$$
      \psi\notin\langle b_0,\gamma,\text{all entries of }B\rangle .
$$
This last condition is natural for a variable cyclic cubic $D$ outside the fixed splitting fields in the model of firstdigit.md, but is an explicit hypothesis here. Put $C_P=\{w\in P:B(g)w=0\text{ on }\ker(v)\}$, the possible extra kernel of C25. For $w\in C_P$ write
$$
                     B w=b_0 A_w+\gamma C_w
$$
with constant vectors $A_w,C_w$, possible by the hypothesis. If $w$ has sign $-\epsilon$, the only candidate in (41) is
$$
            Le=w,\qquad Lr=-A_w,\qquad Lt=-C_w .
$$
This commutes with conjugation: the signs on $A_w,C_w$ are $+1,\epsilon\delta$ from the semilinear transformation of the first digit. Symmetry on the pairs involving $e$ is automatic by symmetry of $B$. The only further condition is
$$
                       (A_w)_t+(C_w)_r=0.                            \tag{49}
$$
When $\epsilon\delta=-1$ both terms are zero by their signs. When $\epsilon=\delta=+1$ there is no nonzero $w\in P$ with the required negative sign. Only $\epsilon=\delta=-1$ can require the additional equation.

To see the application to [C25/variation.md](../C25/variation.md) §6, take the seed of support.md with C25's probes and the correction just proved, and write a surviving positive projected class over the seed in the form
$$
                  Y=c w+b_0 u+\psi v',\qquad w,u,v'\in P .
$$
We consider precisely the intersection with these coefficient classes, as in (21) there. Since $c,b_0,\psi$ are independent, $w$ has sign $-\epsilon$. The probes at $v=0$ and $c=\tau$ locally force $w\in C_P$ because the $e$-column projects to zero on these probes. At each of the two nonzero first and second axis probes the local relations are $c=a\tau,\ b_0=-a\psi,\ \gamma=0,\ a=\pm1$. Subtract the projected local torsion $aD w$; the remaining unramified class must be a multiple of $\operatorname{pr}_P D e=-b_0r$. Hence
$$
       b_0u+\psi(v'+\operatorname{pr}_P A_w)\in\langle b_0r\rangle
$$
at both. The two independent readings give $u_t=0,\ v'_t=-(A_w)_t$. Whenever (49) holds we have proved
$$
                Y-\operatorname{pr}_P L X\in\langle b_0r,\psi r\rangle .
$$
Equations (33) and (42), with their stated combination rule, kill these projected tests simultaneously. Thus the nontrivial common kernel itself need not be excluded for this part of the argument. In the single exceptional sign configuration above, the unresolved subspace of such tests has dimension **at most one** modulo the ones killed, because (49) is one linear condition.

After the fixed-label elimination of C25/variation.md §6 the same comparison still holds on the inherited classes described in (21) there. At the newly ramified places $a=0$, so (44) has zero invariant; the other terms are copied or unramified, using the phase compatibility of §4 there. This assertion does not cover arbitrary new coefficients or prove mixed radical stopping.


The finite algebra test [quadratic_test.py](quadratic_test.py) uses all 729 pairs of lower blocks $B_{b_0},B_\gamma$ and four projective directions $w$. It checks (49), and for each allowed pair and direction checks additivity, frame invariance of (43) under scalar changes, the cocycle identity (44) and (45) on both possible inertia readings, giving 1,944 tests. The Brauer comparison and the arithmetic choices are separate arguments.
