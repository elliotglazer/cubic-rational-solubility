# C25. Removing the second scalar condition with an opposite pair of Frobenii

22 December 2026. Continue [direct.md](direct.md), with [C12/hierarchy.md](../C12/hierarchy.md) and [C12/preserve.md](../C12/preserve.md). We work in full rotation image. Assume a seed satisfying (45) of direct.md for the hierarchy field $F_1=F_0 C^+$, with the four auxiliary probes of C12/hierarchy.md §1. In particular $F_0/K$ is an exponent-three group fixed before this seed and contains $C$. The seed action and the other inputs of direct.md are as there. This note removes the extra condition (47), including when its local quadratic coefficient (48) is identically zero. It does not remove the seed condition (45).

For $s=\epsilon\delta=+1$ no preparation is needed. Henceforth $s=-1$. Write $\mathcal A(E)$ for the scalar characters factoring through a finite Galois extension $E$ of the positive field. By (52)–(53) of C12/hierarchy.md,
$$
 \Theta=\mathcal A(F_1)=\mathcal A(F_0)+\langle[f_1],[f_2],[f_3]\rangle,\qquad
 S_P\cap(\Theta\otimes P)\subset
       (\mathcal A(F_0)+\langle\tau,c\rangle)\otimes P.
 \tag{53}
$$
Use fixed signs, compatible seed representatives and the projected global primitive $Z=(Z_r,Z_t)$ of direct.md §2. Its field over $F_1$, denoted $F$, is chosen with no extra additive character as in that section. All groups over $K$ here are three-groups. For the lower mixed block write
$$
 B_P=\begin{pmatrix}u&v'\\-v'&w'\end{pmatrix}.
$$
All entries are fixed before the seed and are included in $C$. The differentials in the positive field are
$$
 dZ_r=b_0\cup c-(\tau+u)\cup\psi,\qquad
 dZ_t=\gamma\cup c+v'\cup\psi.\tag{54}
$$

## 1. A commutator on which only the second primitive is visible

There exist $g,h\in G_K$ such that $[g,h]$ fixes $F_1$, but
$$ Z_r([g,h])=0,\qquad Z_t([g,h])\ne0.\tag{55}$$
Indeed choose $g$ with $b_0(g)=\psi(g)=0$, $\gamma(g)=1$, by the full rotation assumption. Let the hierarchy generators be $\beta_i$ as in C12/hierarchy.md. Choose $h$ fixing $F_0(\sqrt[3]{\beta_i}:1\le i\le m)$ and with $c(h)=1$. This is possible by the proof of (52) there. No new additive character arises from the $\sqrt[3]{\beta_i}$ alone, since the images of cubes $g_0^3$ on those roots span the kernel over $F_0$. The character $c$ is independent of $\mathcal A(F_0)$ by the first-output inertia probe. The commutator fixes this intermediate field because it is normal and $h$ fixes it. Both $g,h$ fix $\beta_1,\beta_2$ and hence all the remaining radicands in (51) there. They fix $\zeta$, so act by commuting translations on the roots of those radicands. This proves that the commutator fixes $F_1$. Applying the primitive commutator identity to (54) gives (55), with $Z_t([g,h])=-1$ for the differential convention of direct.md. In particular the restriction of $Z_t$ to $G_{F_1}$ is nonzero. This argument works for **every** global primitive of (54), as adding a character does not change a commutator reading.

The identical argument at any further seed with the same fixed $F_0$, full rotation image and independent output probes proves one more useful fact. In applying direct.md §2 at that seed, the $t$ primitive can be fixed to be **any prescribed** global primitive in its required sign. In fact the class of $dZ_t$ in degree two of the finite hierarchy quotient cannot be zero. Otherwise a primitive factoring through that quotient would vanish on the commutator just constructed, contrary to (55). Therefore in choosing the basis of differentials modulo exact cochains in the transgression argument one can begin with $dZ_t$ and its prescribed primitive. If $dZ_r$ depends on it, choose the required combination plus a primitive on the finite quotient for the remaining exact term. The elementary quotient still does not increase.

## 2. An intermediate choice with opposite readings

Apply one instance of the marked hierarchy, choosing $k_*/k$ split over all the relevant old places and disjoint from $F$, as in direct.md §3. Choose two large new primes $q_+,q_-$ of $k_*$ with Frobenii at chosen lifts equal to the images of $[g,h]$ and $[g,h]^{-1}$ in $Fk_*/k_*$. This is possible after restriction by disjointness. They split in $F_1k_*$, so in particular the marked roots and all their pairwise ratios have the desired local splitting. All coefficients of (54) vanish on their local absolute Galois groups, the $r$ primitive is zero there, and the $t$ primitive is an unramified character with opposite nonzero readings on these two lifts.

Use the specialization of direct.md §7, now with **no global bottom correction**. Keep all old places near the seed, split into copies, and at each of $q_+,q_-$ prescribe all branches near the **same** geometric marked root $r_I$ using the chosen lifts, with $h_I$ of order one and all remaining $h_J$ cubes and units. Require all fresh output primes split in $Fk_*$. In (51) of that note the two exceptional nonunit evaluations over the chosen marked root field each have order equal to the common degree $m$. Their Frobenii are opposite in the abelianization over that root field. This is because the chosen lifts refer to the same representative, the marked root field is contained in $F_1k_*$, and each affected place has degree one over $k_*$. All other evaluations at these places are units and all field data unramified. Hence the ray compatibility survives. The remaining interpolation and signature arguments of direct.md apply unchanged.

Call this new seed pair $K_1/k_1$, with new labels $\tau_1,c_1$ and three chart outputs $f_i^{(1)}$. It still satisfies the four probes of C12/hierarchy.md §1 by keeping the old places split near zero and normalizing the affine representative to agree at the origin. Indeed the normalized output values are locally unchanged modulo cubes. Its mixed and common first local conditions hold. Take the global projected primitive
$$ Z_1=\operatorname{res} Z+A$$
of (49) in direct.md, choosing the actual elliptic divisions as there. We do **not** claim a length-two Selmer lift at this intermediate step.

At each old place the projected discrepancy of this primitive from an admissible local lift is exactly the old one by (50) of direct.md. At all other places except those above $q_+,q_-$ it may be taken zero modulo the local adjustment space by (58)–(59) of C12/preserve.md and good reduction. At the two selected primes each of the $m$ branches has
$$
 L_w=\langle\tau_1\rangle\otimes P,\quad
 y_{r,w}=0\bmod\langle\tau_1\rangle,\quad
 y_{t,w}=-Z_{t,w}\bmod\langle\tau_1\rangle,\tag{56}
$$
where $Z_{t,w}$ is the old unramified reading just chosen. Indeed the mixed first graph is scalar and the new term $A$ is in the displayed line by (58). Every actual compatible local lift has bottom projected entry in this line by the scalar action through $\lambda^3$. The two conjugate components have the corresponding signed readings.

## 3. Preservation of the finite linear test

Rebuild the hierarchy on this intermediate seed using the base change of the same $F_0$. Its angular radicand representatives can change by cubes but the angular characters are the same. This yields $F_1^{(1)}$ and
$$
 \Theta_1=\mathcal A(F_1^{(1)})=
 \operatorname{res}\mathcal A(F_0)+\langle [f_1^{(1)}],[f_2^{(1)}],[f_3^{(1)}]\rangle
$$
by C12/hierarchy.md (52). For $Y_1\in S_{P,1}^+\cap(\Theta_1\otimes P)$ its fourth probe gives
$$ Y_1=\operatorname{res} y_0+\tau_1 u_0+c_1 w_0,$$
for $u_0,w_0\in P$ constant and $y_0\in\mathcal A(F_0)\otimes P$. Put $Y_0=y_0+\tau u_0+c w_0$. This is a positive projected seed test. At all old places use the split comparisons of §2, which identify it with $Y_1$. At all remaining seed places the old data are unramified and satisfy the unramified condition. Positivity follows by the coefficient signs and independence of $\tau,c$ and $\tau_1,c_1$ modulo fixed characters, or by averaging this expression.

Use the global cocycle $Z_1$ with its forced $e$ coordinate in the trace defining $\Phi_1$. The old contributions equal the common extension degree times $\Phi(Y_0)$, zero by (45). At the two designated primes $Y_1=\tau_1(u_0+a_Iw_0)$ locally, since the fixed characters and old $\tau,c$ are zero there. Consequently by (56) the only possible extra contribution is the invariant pairing of the old $t$ reading with a fixed multiple of $\tau_1$. The latter has the same nonzero inertia on both sets of branches, measured by the valuation of the same scalar factor. The opposite Frobenius readings therefore cancel by the tame invariant formula. Their conjugates cancel as well. At other places the global primitive was admissible, so contribute zero. This proves (45) on the new hierarchy quotient, even though $Y_1$ may not have been inherited literally.

## 4. The final adjustment

Use the sign-invariant representatives at this seed. The $t$ primitive of §2 can be averaged in its required sign before the transgression step, retaining the reading (56). To spell this out, $s=-1$ makes the $t$ bottom coordinate positive. On the two conjugate primes the seed $t$ primitive has the same unramified reading after identifying the completions by conjugation, and $A$ is a multiple of the local line at each. The conjugation average therefore does not change the displayed class modulo that line. A change of the lift of conjugation acts on an old commutator only by inner conjugation on the positive subgroup. Its projected $Z$ reading is unchanged because the old additive coordinates vanish on it and (54) is a cup of these coordinates. On the new term the change is still in the local scalar line. The averaged elliptic choices and compatible local lifts are as in direct.md §2.

Choose the reference primitive for the second hierarchy with this $t$ primitive kept fixed, by the last paragraph of §1. Changing the $r$ primitive by a global scalar character only changes the choice of reference and does not affect the $t$ reading. Thus (46) of direct.md is soluble by §3, with (56) still valid for its $t$ component. In any one of the split places above $q_+$ the full local restriction of $\Theta_1$ lies in $\langle\tau_1\rangle$. Indeed the fixed characters vanish, the two moving output classes there are supported only on the one noncube $h_I$ up to cubes, and the third output changes by a cube. The previous three outputs are locally cubes because they split in the first $F_1$, by (53). All these properties are retained by the next marked field choice, taking the places split into copies as usual.

Now add an arbitrary multiple of $\tau_1 r$ to the chosen local correction at just one such place and make the conjugate signed adjustment. This lies in $L_w$ and has zero pairing with every linear test in (46). Its effect on (47) is a nonzero multiple of the invariant of $\tau_1\cup Z_{t,w}$. This is nonzero because $\tau_1$ ramifies and $Z_{t,w}$ is nonzero unramified. The conjugate contributes the same by $s=-1$. Thus we can achieve (47) while keeping (46). The construction of direct.md §§5–7 now proves the full projected length-two result (43) without an additional quadratic hypothesis.

**Scope.** In full rotations, it suffices to arrange the seed condition (45), given the other geometric inputs of direct.md and the hierarchy. Its §8 supplies this with the stated common-kernel condition. The new conclusion is global projected length-two compatibility on the entire final field, with no dimension restriction on its new projected tests. Controlling the primary radical and the remaining lower comparison for actual Kummer classes is still required.
