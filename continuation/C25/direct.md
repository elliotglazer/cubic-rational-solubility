# C25. A global projected length-two lift with at most two correction primes

22 December 2026. This combines [C12/fixed.md](../C12/fixed.md) and the six-root hierarchy of C12 with the projected obstruction in [C12/projected.md](../C12/projected.md). It uses the geometric seed data and signs in C12/support.md and C12/relative.md, and the first derivative $D=\tau I+B$ in the mixed orthogonal basis $e,r,t$ of C12/gluing.md. Use $s=\epsilon\delta$ for the sign of $t$ and $P=\langle r,t\rangle$. Work from one seed over $k$, with $K=k(\zeta)\ne k$. No finiteness of Sha is used for the construction.

## 1. Conclusion and inputs

We give an explicit sufficient criterion for a **global length-two Selmer cocycle** $N'$ on the mixed factor of one new twist, reducing to its mark $X'$, with the two actual elliptic representatives $R'_E$ satisfying
$$ p(R'_E,N')=\eta.\tag{43}$$
Both elliptic points are genuine and satisfy the required difference. The common first class is locally Kummer. In particular $\Phi'$ of C12/projected.md (31) vanishes on **every** final projected test, including those with genuinely new coefficients. Indeed use this global $N'$ and its own restrictions as the actual local lifts in that formula. Thus $X'$ is in the full primary radical. This does not give the dimension of the radical or prove $X'$ is an actual global Kummer.

Here are the precise inputs.

1. Start with C12's seed twist with $X=ce+\psi r$ in the mixed first Selmer and coherent actual elliptic representatives $R_E$, satisfying (15) of C12/relative.md. Use the projected obstruction $\Phi$ at this seed.
2. Use the following marked rational family from C12. Choose a finite normal $F_1/k$ containing $K$, the line data, the untwisted mixed action through $\lambda^3$, the first digits, the old labels and all needed marking constants. Over one finite extension $k_*/k$ of degree prime to three, disjoint from $F_1$, split at the prescribed finite seed places, there is a family through the seed, parametrized by $u$ with seed at zero. The two elliptic points are actual on the single varying scalar. The two changes $\Delta\tau,\Delta c$ are sums of Kummer characters of factors $h_i=1-u/r_i$ with respective coefficients $k_i,\ell_i\in\mathbf F_3$, where $k_i\ne0$. Here the $r_i$ are distinct and nonzero, grouped into Galois orbits. Products are interpreted by the permutation Kummer convention of §6. The marked roots have fields containing the required fixed angular fields, their free indices permit the cochains of §6, and
$$ r_i\in F_1k_*,\qquad 1-r_i/r_j\in(F_1k_*)^{\times3}\quad(i\ne j).\tag{44}$$
The family of C12/fixed.md §3 with the additional normalized cube markings of C12's hierarchy is the intended input. It is enough for these cubes to be in the larger fixed field, not in the individual root fields. We will prescribe new support only at places split in this larger field. All decompositions into $h_i$ are normalized at $u=0$, with the omitted cubes having rational roots equal to one there. The two actual $y$-coordinate changes have quotient a rational cube as in moving.md §2.
3. For $\Theta=H^1(\operatorname{Gal}(F_1/K),\mathbf F_3)\subset H^1(K,\mathbf F_3)$ assume
$$ \Phi\big(S_P^+\cap(\Theta\otimes P)\big)=0.\tag{45}$$
It suffices to verify this on the seed before $k_*$ is chosen. See §8 for a sufficient test using the proposed controlled elementary quotient. All old finite places needed for this verification can be split in $k_*$ by C12/fixed.md §2.
4. If $s=-1$, there is a secondary scalar condition (47) below. It is automatic for $s=+1$. For $s=-1$ it suffices to include four copies of a split good scalar-ramified place as in §4, where the displayed quadratic form is nonzero. This is possible in the seed probes, for instance if the lower block of $B$ is nonscalar somewhere on $\ker v$, or for full rotation image if $B_{rt}\ne0$.

The construction includes two extensions of degree prime to three after the seed, first $k_*$ as in (2) and then one large odd prime degree field over it. Auxiliary Galois fields used to choose primes need not have degree prime to three. All the assertions concern the same final specialization. The root marking and the elementary quotient bound in (2)–(3) are separate inputs to be verified when applying this argument.

## 2. A global reference cochain with controlled additive quotient

Over $K$ choose a linear splitting of the two-layer mixed module, with the first and bottom layers identified using $\lambda$. For the lift $N_0=X+\lambda Z$ the cocycle condition on the projected bottom layer is
$$dZ_P=-\operatorname{pr}_P(D\cup X).$$
This scalar pair is locally exact by the first Selmer property and local actual lifts. Thus it is globally exact by the Brauer injection over $K$. Choose $Z_P$ with this differential. The bottom $e$ coordinate is fixed uniquely by $p(R_E,N_0)=\eta$ using (12) of C12/gluing.md. Its differential also cancels, since $p$ commutes with the differential and its bottom functional is the $Q$ contraction. Thus $N_0$ is a global length-two cocycle, with no local Kummer claim yet.

We may choose a finite normal $F/k$ containing $F_1$ over which the projected cochain factors, **without increasing $\Theta$**. Here is the elementary transgression argument. For the span of the prescribed scalar differentials in the cochain complex of $A=\operatorname{Gal}(F_1/K)$, take a basis modulo exact cochains over $A$. For dependencies choose primitives on $A$ itself. For a basis modulo exact cochains choose arbitrary global primitives. The extension generated over $F_1$ by their restrictions has elementary abelian kernel, since each primitive restricts to a character there, and is central over $K$ by the prescribed differential factoring through $A$. If an additive character over $K$ of the new quotient is nonzero on this kernel, there is a linear combination of the basis primitives with the same restriction. Subtract the global character. The difference is constant on the cosets of $G_{F_1}$ and hence gives a primitive on $A$ for a nonzero linear combination of the chosen basis, a contradiction.

For the intended input take $F_1=F_0 C^+$ in [C12/hierarchy.md](../C12/hierarchy.md), so in particular $F_1/K$ is a three-group. The sign choices in this argument can be made equivariantly. The first action over $K$ is trivial and the relevant positive action through each finite precision is a three-group. Use a lift of conjugation involutory on the finite three-group data of the linear action, the primitive choices and their conjugates, averaging the splitting and the primitives in the required signs. Such a lift exists on the finite data by the odd kernel. One can choose the two differentials' basis and dependencies by signs first and average the selected global primitives before generating the final extension, so the preceding independence proof still applies. In more detail, the differentials are made from additive characters, and transform by the bottom signs $-, -s$. Any exact dependency of these cochains on $A$ is already witnessed on the maximal three-quotient generated by the additive coordinates and that primitive: its multiplication is a triangular group law on the coordinates with a scalar central layer. Thus the averaging for these choices only needs the three-group part, even if there are other data in $F_1$. The resulting projected primitives and their conjugates generate a normal field with the same elementary quotient. The full elliptic and remaining $e$ cochains need only have their finite ramification protected. They need not be added to $F$ for the splitting tests.

Use the sign-invariant version of the seed actual elliptic representatives. If necessary average the pair with its conjugate, and at each place average the corresponding local mixed lifts of (15). This preserves (15), the upper choices and actual local Kummer status, by additivity and invertibility of two on the finite modules. On the elliptics the underlying pair of target points is the same conjugate pair, so the averaged representative at length two is still a representative of those points. An integer lift of the averaging coefficient gives the same point modulo $3$, and differences of representatives of its Kummer class are realized by division choices. The projected obstruction on positive tests is unchanged, by equivariance and the bottom sign. Thus (45) is unaffected. All averaging here uses the finite conjugation action on the data or the corresponding action on cohomology. Changing an embedding by an inner element changes the global and local frames together, so the bottom differences are intrinsic.

## 3. Which finite prescriptions need correction

Put $K_*=Kk_*$, $F_*=Fk_*$. We may require $k_*$ disjoint from $F$ and split at the old finite places including bad reduction, all old ramification and all primes above three. This uses the free choice of degree and the split prescription of C12/fixed.md §2, without changing the marking constants. Let $S$ be a finite set of places of $k_*$ containing these lifted places, all ramification of $F_*/k_*$, all family denominators, root discriminants and other bad data, and all archimedean places. Use both places of $K_*$ whenever split.

For a place $w$ over $S$ choose a local actual lift $N_w$ of $X$ satisfying (15). Its projected discrepancy
$$
 y_w=(N_w-N_0)/\lambda\quad\text{lies in }H^1(K_{*,w},P)
$$
and can be changed by precisely
$$
 L_w=\mathcal K_w(W)\cap H^1(K_{*,w},P).
$$
Indeed the upper is the same, the bottom $e$ term is forced by the fixed elliptic pair, and bottom exactness for the local Kummer map identifies the allowable differences. Use the negative mixed sign, i.e. signs $-$ and $-s$ for the scalar coordinates $y_r,y_t$, by averaging the local lifts as in §2. The bottom has the extra sign of $\lambda$.

We can choose the $y_w$ in those cosets so that
$$ \sum_{w\mid S}\operatorname{inv}_w\beta(y_w\cup Y_w)=0
 \quad\text{for all }Y\in(\operatorname{res}\Theta\otimes P)^+.\tag{46}$$
All scalar cups use the identification by $\zeta$. To see this, the local annihilator of $L_w$ is $\operatorname{pr}_P\mathcal K_w(W)$ by the self-duality of the first Kummer condition. On the two signed tuples only positive tests pair with negative adjustments, since the scalar invariant from two first-layer arguments changes sign under conjugation. Thus the tests in (46) unchanged by every allowed adjustment are just the elements of this space in the projected Selmer. Indeed all these coordinates are unramified outside the protected set, and at any additional good places the unramified condition is the right one. These projected tests are restrictions of seed projected tests in (45), since the old places split into copies and the original characters were unramified outside them. For these tests the unadjusted sum is zero by (45) and the trace definition with global cocycle $N_0$, up to the common restriction multiplier. This proves (46) by finite linear algebra. Equivalently the condition holds separately for each component against the scalar dual sign. Notice that only the elementary abelian quotient is involved, even though $F_*$ can be nonabelian.

When $s=-1$ we also ask that the choice satisfy
$$
                  \sum_{w\mid S}\operatorname{inv}_w(y_{r,w}\cup y_{t,w})=0.
                  \tag{47}
$$
When $s=+1$ the same sum is zero by conjugation, since both scalar characters have negative sign. In (47) we use the actual chosen bottom differences, not their classes modulo the allowed adjustments.

## 4. A local quadratic adjustment for (47)

Suppose $s=-1$. At a good split place off three with scalar ramification the mixed first Kummer is the graph of $D$, as in C12/result.md §3. Fix tame inertia $i$ and arithmetic Frobenius $g$, with $\tau(i)\ne0$, and put
$$ B_P(g)=\begin{pmatrix}u&v'\\-v'&w'\end{pmatrix}.$$
An element of $L_w$ there comes from $m=xr+yt$ satisfying $b_0(g)x-\gamma(g)y=0$. This follows from the $e$-row and scalar inertia. Its two inertia coordinates are $\tau(i)(x,y)$ and its Frobenius coordinates are $\tau(g)(x,y)+B_P(g)(x,y)$. The local value of the quadratic expression in (47), up to a nonzero common factor, is
$$
 x(-v'x+w'y)-y(ux+v'y)=-v'(x^2+y^2)+(w'-u)xy.\tag{48}
$$
Suppose it is nonzero on one allowed vector. Require four identical split copies of this place with all the coordinates of $\Theta$ having the same local readings, and the same $\tau,B$ and $L_w$. Such copies are available by the split degree choice of $k_*/k$ after the seed, or already by replication in the seed construction for the prescribed data. On the first two copies vary the allowed vector by $a m,-a m$, also varying their conjugates in the required signs. This preserves all of (46). The contribution to (47) is a quadratic polynomial of $a$ with nonzero quadratic coefficient, since the two copies and their conjugates give a factor four and the sign of the invariant for $s=-1$ is positive. It assumes at least two values in $\mathbf F_3$. Do the same independently on the other two copies. Two subsets of size at least two sum to all of $\mathbf F_3$, proving that (47) can be achieved.

On $\ker v$ the allowed plane is full, and (48) is nonzero somewhere whenever the lower block is nonscalar. If $B_{rt}$ is nonzero on a representative of a nonzero coordinate axis in the rotation group, the other coordinate of $m$ is free on that axis, and (48) has a nonzero square coefficient. These places are available as the split probes of [probes.md](probes.md) §2. For full rotations, $\ker v$ and representatives of all three axes span the joint additive evaluation quotient. Hence $B_{rt}\ne0$ suffices. This argument does not presume that (47) is automatic in the remaining case.

## 5. At most two split correction primes

We use the following elementary consequence of Poitou–Tate. Let $E/k_*$ be finite Galois containing $K_*$ and unramified outside a set $S$ containing the primes above three and infinity. Let $V$ be a one-dimensional coefficient of either sign over $k_*$, $V^*$ its Cartier dual. Given prescribed local first classes $a_v$ at $S$, assume the sum of their local pairings with every dual class inflated from $E$ is zero. Then there is a global first class attaining them, unramified outside $S$ and at most one further good prime $q$ split in $E$. Any further finite list of places can be avoided in choosing $q$.

Indeed evaluate the desired functional on $H^1(G_{k_*,S},V^*)$. By hypothesis it kills the kernel of restriction to $G_E$, by inflation-restriction. The space of these restrictions consists of ordinary additive characters. Evaluation at an element $g\in G_E$ supplies the functional up to sign, since the finite elementary abelian evaluation quotient is dual to the character space. Use Chebotarev to choose $q$ with this image at a chosen lift, split in $E$. A dual test unramified outside $S$ whose local restriction at $q$ is zero now pairs with the prescription to zero. These are precisely the tests for imposing the given conditions at $S$, allowing the full space at $q$ and imposing unramified conditions elsewhere, by Poitou–Tate. If the functional was zero no new prime is needed. The argument imposes no unramified component on the class at its one allowed prime.

Apply this result first to $y_r$ with sign $-$ and $E=F_*$. The local sign-tuples over $K_*$ are equivalent by restriction and transfer to the corresponding data over $k_*$, since the degree is two. The sum of local pairings upstairs differs from the one downstairs by two. Thus (46) provides the hypothesis. Denote the resulting global character over $K_*$ by $y_r$, and the possible new prime of $k_*$ by $q_r$.

For $y_t$ of sign $-s$ include $q_r$ among the old places, prescribing **zero** there. Take $E$ to be $F_*$ with the field of $y_r$ adjoined. The additive characters of this extension over $K_*$ are spanned by those of $F_*$ and $y_r$. This follows by restricting a character to the cyclic kernel of order at most three over $F_*$ and subtracting a multiple of $y_r$. The extra character has the relevant dual sign only when $s=-1$, and then (47) supplies exactly the required zero. Thus (46)–(47) give $y_t$ with at most one more prime $q_t$, split in $E$. In particular $y_r=0$ there. If the functional in either application was zero, simply omit that correction prime.

The resulting $y=y_r r+y_t t$ is a genuine global bottom adjustment. At the old places $N_0+\lambda y$ is locally actual with (15). Away from $S$ it is unramified except at the chosen correction primes. At each such prime all fixed data in $F_*$ split and $y$ has **only one nonzero scalar component**. In the case where a prime was needed that component is ramified, for otherwise the same old data would have been achievable everywhere unramified off $S$. The sign prescriptions ensure the same local line at the two conjugate places in the following sense. Identifying the two completions by conjugation, a character of either sign becomes itself up to sign. Thus one scalar from the base with that local Kummer line suffices at both places.

## 6. The projected cochain on the marked family

Here is the needed cochain argument explicitly. On the final positive field work with the marked indices $i$ of (44) and the specialization of $h_i$. Choose roots $d_i^3=h_i$ in an algebraic closure. Denote the normalized permutation Kummer cocycle by
$$ \xi_i(g)=g(d_{g^{-1}i})/d_i\in\mu_3=\mathbf F_3.$$
Include the fixed kernel orientation in $k_i,\ell_i$. They are constant on positive Galois orbits, so $\Delta\tau=\sum k_i\xi_i$, $\Delta c=\sum\ell_i\xi_i$. On each positive orbit choose a basepoint and assign readings $b_i,\psi_i,\gamma_i$ by
$$ b_{g i}=b_i+b_0(g),\qquad \psi_{g i}=\psi_i+\psi(g),\qquad
                  \gamma_{g i}=\gamma_i+\gamma(g).$$
This is possible because the stabilizer of a marked root kills the angular characters. It holds, for instance, for the free markings of C12/fixed.md §1 with all rotation characters in $C$. Put
$$
 \begin{split}
 A_r(g)&=-\sum_i(\ell_i b_i+k_i\psi_i)\xi_i(g)+\Delta\tau(g)\psi(g),\\
 A_t(g)&=-\sum_i\ell_i\gamma_i\xi_i(g).
 \end{split}\tag{49}
$$
Since $\xi_i(gh)=\xi_i(g)+\xi_{g^{-1}i}(h)$, differentiating the two sums gives $b_0\cup\Delta c+\psi\cup\Delta\tau$ and $\gamma\cup\Delta c$. The differential of the pointwise correction is $-\Delta\tau\cup\psi-\psi\cup\Delta\tau$. Hence $dA$ is precisely the change of $-\operatorname{pr}_P(D\cup X)$ for $D'=D+\Delta\tau I$, $X'=X+\Delta c\,e$. This is the cochain with the untransported splitting, equivalent to the transported convention in moving.md §3.

Use the two actual new elliptic representatives with the first divisions chosen as in that section, multiplying the normalized seed root values by the same geometric cube root of the change in the plus $y$-coordinate and adjusting the minus by the normalized rational ratio root. Choose the common geometric cube root using the above $d_i$ and normalized rational cube factors, and likewise use them for the twist identification. With the seed $Z_P$ of §2 set
$$ Z'_P=Z_P+y+A_r r+A_t t.$$
Together with the prescribed upper $X'$, choose the bottom $e$ term by (43). The result is a global cocycle $N'$ by (49) and the bottom $Q$ functional as in §2.

At an old place we will have $u$ arbitrarily near zero. Choose a local equivariant family of roots of the $h_i$ near one. Write $j_i$ for the geometric-to-local discrepancy of $d_i$, in $\mathbf F_3$. Then $\xi_i(g)=j_{g^{-1}i}-j_i$ there, and $\Delta\tau=\Delta c=0$ locally. Write $j_T=\sum k_i j_i$, $j_c=\sum\ell_i j_i$. Substitution into (49) gives
$$ A_r r+A_t t=-j_T\psi r+j_c(-b_0r-\gamma t).\tag{50}$$
This is exactly the required local correction to the mixed representative. Indeed the twist frame changes its bottom by $-j_T X$ and the common first division translation on the elliptics changes their bottom coordinates by $j_c(\tau+\psi),j_c(\tau-\psi)$. The latter change is balanced by $j_c D e$ on the mixed factor, as its total $Q$ contraction is $3j_c\tau=0$. Continuation of the two actual points and their local divisions in the near-one frames holds at any prescribed fixed precision as in C12/relative.md §1. Consequently (50) is the exact $P$-projection of a local actual mixed lift respecting (43). Its $e$ term is forced by (43), so the entire new cocycle is locally actual there.

Here is another useful local test. Suppose an additional good place off three is split in $F_*$, and among the $h_i$ precisely one has nonzero Kummer class there, ramified. All the old characters and $Z_P$ vanish there, and the permutation action is trivial. If the additional adjustment $y$ takes values in the line of that Kummer character times $P$, then $Z'_P$ does too by (49). This suffices for a local actual lift. In fact $D'=\tau'I$, $X'=a\tau'e$ with $a=\ell_i/k_i$, and $\tau'$ generates the same line. A torsion lift of $a e$ to length two has its bottom $P$ entry in this line. To check this, the original untwisted action is trivial through $\lambda^3$, and the new action scalar through this precision. Divide the lift of $a e$ using the scalar divided difference. In a basis lifting $e$ it lies along $e$ at both layers, and any change of splitting adds a fixed vector times $\tau'$. The two actual elliptic representatives differ from their corresponding torsion lifts at the bottom by elements of this same line, by first Kummer exactness. The $Q$ contraction can therefore be matched using $D'e$ on the mixed bottom, and any remaining prescribed $P$ discrepancy in the line is supplied by $D'r,D't$. Equivalently one can start with the local length-two common lift of C12/gluing.md §3, whose existence follows here from $v=0$ and the first common condition, then adjust the elliptic bottom discrepancies by $D'e$. This argument checks the bottom $P$ condition together with the prescribed $e$ component, not just the mixed projection as a class. At the good unramified places where all data are unramified the cocycle is unramified and hence locally actual.

## 7. The single final parameter

After the two correction characters have been chosen, let $F^+/k_*$ be the compositum of $F_*$ and their fields. It is Galois since the two characters have prescribed signs. We now make one further prime-degree specialization of the variable $u$, with $u$ a root of a monic polynomial $P_0$ of degree $m$. Choose $m$ a large odd prime above all needed splitting degrees and above the total number of marked roots plus five.

At each old finite place prescribe a monic polynomial $P_{0,v}$ with $m$ distinct split roots arbitrarily near zero. At each correction prime $q$ choose one marked root $r_i$ locally and one component above $q$ in $K_*$. Because $q$ splits in $F_*$ all markings are rational there. Take $m$ distinct split roots $u_j$ near $r_i$ such that **each** $h_i(u_j)$ has the Kummer line of the nonzero correction character there and has order one. This is possible by scaling the nonzero class to order one modulo three and multiplying by cubes, since the linear factor has simple zero. Every other $h_l(u_j)$ is a local cube by (44) and the choice of a sufficiently good prime. Indeed we may exclude the finite support of all differences and denominators when choosing the correction primes. The same assertions at the conjugate component use the conjugate marked root and the same scalar line by §5. Include a separate large good prime where a monic Eisenstein polynomial is prescribed, with all root evaluations units.

Choose representatives $r$ of the marked orbits over $k_*$ and fields $L=k_*(r)$. Prescribe the normalized evaluation
$$
 a_r=\frac{P_0(r)}{r^m}\quad\text{near}\quad
          \frac{P_{0,v}(r)}{r^m}=\prod_j (1-u_j/r)\tag{51}
$$
at the finite places, with the evaluation at the Eisenstein place understood directly. Demand that its ideal outside those places be a single prime of exponent one split completely in $F^+/L$, distinct below all previous choices. The ray-class compatibility over $L$ is as follows.

* At the old places all values are arbitrarily near one and have trivial local Artin symbols in the maximal abelian subextension.
* At the extra Eisenstein place all are units and the extension is unramified.
* At every place above a correction prime, the fixed field $F_*$ splits. The only possibly nontrivial local extension in $F^+$ is the cyclic cubic of the one nonzero correction. Each factor in (51) is a cube or belongs to the Kummer line defining that same cyclic cubic. Thus its local Artin symbol is zero, by the alternating cubic Hilbert symbol or directly because $d$ is the norm of $\sqrt[3]d$ and all cubes are norms. This is the reason for requiring individual markings in (44).

There is no other cost. Take positive signs at real places if any. Ray-class Chebotarev in the compositum of the ray field and $F^+$ now gives these elements with prime of absolute degree one, as in variation.md §3. The underlying primes of $k_*$ split in $F^+$ by normality. Interpolate $P_0(r)=r^m a_r$ by polynomial Chinese remaindering with free multiple of the product of the distinct monic root polynomials, integral away from the protected places. The normalized evaluations are nonzero and the free coefficients can impose the prescribed approximations. Impose the derivative nonvanishing at every new output by the free multiple as in probes.md §1. Signatures can be handled exactly as in moving.md §5, choosing an even number of nonreal pairs at each real place.

The Eisenstein prescription gives a single $k'=k_*(u)$ of degree $m$. Outside the prescribed places nonunit factors occur only at the fresh output primes, with exactly one degree-one branch of order one for one marked factor and every other factor a unit. This is the integral monic resultant computation of C12/support.md §4. These primes split in $F^+$, so the remaining factors are cubes by (44) and both corrections vanish there. The local test in §6 applies at all those branches and all the correction branches. At the other good places the Kummer permutation cochains of unit inputs are unramified. At old places use (50). This proves (43) with actual local Kummer lifts at every place. The prescribed points are on the same final twist by the rational family formulas. In the six-root family the discarded third-output multiplier is a cube everywhere. Its nonunits are harmless after the cube identification of the twist. All extra scalar ramification is split for the sign and the choices of odd degrees and signatures preserve the signed parity as in variation.md §4, provided the first field $k_*/k$ also has the prescribed split archimedean places.

## 8. A practical elementary quotient input

Suppose $V=\operatorname{im}(v_1,v_2,v_3)$ is full, and the lower $(r,t)$ block of $B$ on $\ker v$ has trivial common kernel. Use the seed probes of probes.md §2, covering the simultaneous additive quotient of the preseed data used below. Assume that the hierarchy in input (2) gives the bound
$$
 \Theta\subset \operatorname{res} H_0+
       \langle [f_1],[f_2],[f_3]\rangle,\tag{52}
$$
where $H_0$ is a fixed finite preseed character space containing the rotations, $B$ and all needed fixed constants, and $f_1,f_2,f_3$ are the three seed outputs of C12/support.md §1 over the positive field. Include a further split probe with all rotations zero and the three outputs each of order one. The construction is the simultaneous small-order prescription of C12/support.md §3, here with $\gamma=0$, which costs no Artin symbol. The twist and $c$ are unramified there.

Any projected test with coefficients in (52) must therefore use the output classes with coefficient sum zero, by inertia at that last probe and the unramified projected condition. The surviving combinations are spanned by $\tau,c$ and the old constants, since the vectors $(1,1,1),(1,-1,0)$ span the sum-zero plane over $\mathbf F_3$. Write the test as $y+\tau u+cw$ with $y$ from $H_0\otimes P$. Subtract $\operatorname{pr}_P D u$ and absorb its old $B$ term into $y$.

At the old split probes with $v=0$ and slope zero, the new scalar in the seed is ramified while $c=0$ locally, and the projected unramified part of the graph is zero since $\operatorname{pr}_P D e=0$. These tests force $y$ to factor through $V$. At the corresponding probes of slope one the lower block of $B$ must kill $w$, by the projected graph with $c=\tau$ locally. Thus $w=0$. At each of the first two axis probes the surviving unramified value is a multiple of $b_0r$, and at the third it is a multiple of $\gamma t$. Hence the projected test belongs to
$$ \operatorname{pr}_P U+\langle b_0r,\psi r,\gamma t\rangle.$$
By (33) of C12/projected.md with its geometric assumptions this proves (45), using $\operatorname{pr}_P D e=-b_0r-\gamma t$ before testing a remaining multiple of $b_0r$. This argument requires only the elementary bound (52), not the absence of other projected Selmers over the seed or over either later extension.

## Scope

The conclusion is a first lift with the exact lower $p$ comparison and no obstruction on the whole new projected space. A length-two Selmer cocycle remains different from a global Kummer cocycle. Even assuming finite mixed three-primary Sha, (43) still requires control of the remaining primary radical and of the opposite mixed projection as in C12/projected.md (32)–(36), or a different argument for actual Kummer status and the lower correction. The hypotheses on the elementary quotient and, for $s=-1$, the quadratic adjustment in (47) are genuine inputs to this construction.
