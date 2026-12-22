# The odd first mixed block

Proof for audit, 22 December 2026. This continues **fano-high-derivative.md**, referred to as HD below. All its hypotheses on the split neighbor, full rotations, the independent sign, generation on the middle over the line field, the initial twist and the higher variation theorem apply. This note assumes the earlier local Kummer splitting in HD §2. It treats a first failure of **module** splitting of odd index, even when that failure is zero on the middle over the line field. All obstructions below are computed over the sign field $K$ using the standard restriction and division by two as needed. $\Omega$ denotes the alternating local cup with sums over the designated places, coefficients paired by $\beta$ when vectors are used. The line-and-sign field is $L$. Write $G_K,G_L$ for the absolute groups. Distinguish $\chi$ (the cyclotomic sign) from scalar characters.

## 1. Assumption and signs

Let $h\ge3$ be odd. Suppose the $w,W$ decomposition of HD §2 is stable modulo $\lambda^h$ and the old Kummer conditions split through $\lambda^{h-1}$. Use the notation
$$
    w=p u+v,\quad l=p u-v,\quad E=\mathbf F_3^3,\quad
    W=E+\langle l\rangle,\quad f w=cw,\quad
    f l=-2p a+c l,\quad f e=A e-(a^t e)l.
$$
Here $f$ is the neighbor first digit and $a$ the rotation vector. Let $P$ project orthogonally onto $w$. Use sign-compatible orthogonal lifts. By HD §§3–7 we may suppose
$$
       D=\lambda^{-h}\operatorname{pr}_W R_g w\bmod\lambda
                     = C a_g+\rho_g l,                         \tag{1}
$$
with $C$ a fixed matrix and $\rho$ a sign-negative character. The action is $R$. The discrepancy (1) is unchanged by scalar twisting.

We assume
$$
                          C\ \text{nonscalar}\qquad\text{or}\qquad \rho\ne0 .
                                                               \tag{2}
$$
This is the first failure after allowing an order $h-1$ lift change. Indeed replacing $w$ by $w+\lambda^{h-1}r l$ shifts $C$ by $-2pr I$ and preserves $\rho$, the previous splitting and all sign conditions.

Take a diagonal marking $N$ as usual. If $C$ is nonsymmetric, choose the two active entries of $N$ on a pair with $C_{ij}\ne C_{ji}$. The choice differs from the original marking at most by scaling and adding a constant diagonal, which corresponds to a coboundary in the original line module. Write
$$
 x=(Na,d u)=s_0+\mu,\qquad s_0=\frac d{2p}w,\qquad
                \mu=Na+\frac d{2p}l .
$$
Here $d=d_*$ in HD. The initial corrections of **fano-middle-brauer.md** use the character $\xi$. We include in those corrections a finite list of additional sign-positive characters specified in §8 below. They too belong to the original arithmetic data, before any choice of the scalar twist, and enter the same detecting-triple prescription of HD §6. The extra old data include all their ramification and that of any preliminary constant cochains. All auxiliary extensions can be chosen disjoint from the required fixed finite data.

## 2. The mixed discrepancy and a negative test

Define $\delta_w(s_0)$ locally as the $W$ component in digit $h-1$ of an actual length-$h$ Kummer lift with pure $w$ lower part reducing to $s_0$. As in HD §4 this is well-defined modulo the **positive** residual local $W$ condition. Its dual is the negative condition. Define $\delta_W(\mu)$ similarly, with values on $w$. The lower projection and lifting argument works locally without any prior global higher lift.

At an inert fresh axis $i$, $\delta_w(s_0)$ is represented by the unramified middle coordinate
$$
                            B_0 a,\qquad B_0=-C N/(2p).
$$
This follows by dividing the residual $w$ torsion with coefficient $-N_i/(2p)$. The $l$ discrepancy vanishes there over $K$, since $\rho$ is negative and the restricted Frobenius is a square of a sign-negative element. At a fresh split prime with trivial rotation and valuation one the discrepancy lies on $l$, with zero inertia and Frobenius $\rho(\operatorname{Fr})d(\tau)/(2p)$, again by actual torsion division. At unused good places the discrepancy is trivial modulo unramified classes.

Consider all negative pure middle Kummer tuples $Y$ at the protected sites before growth and inert testing. Require the three linear conditions
$$
                         \sum_v\Omega_v(a_i,Y_i)=0
                               \qquad(1\le i\le3).              \tag{3}
$$
If
$$
                 \sum_v\Omega_v(\delta_w(s_0)-B_0a,Y)\ne0        \tag{4}
$$
for one such tuple we are done. Here are the realization details.

At fresh inert auxiliary sites a negative pure middle condition permits any inertia value $m\in E$ satisfying $a^t m=0$, with no further condition. Indeed these coefficients have sign $\chi$, so their unramified cohomology is zero there, and the graph on the plane uses $-(a^tm)l$. Add inverse pairs on each axis with the usual marked assignment. Extend $Y$ by such values so that all nine moments against the characters $a_j$ vanish: the off-diagonal moments are unrestricted on the corresponding axis while the diagonal ones are already zero. Also kill the moment of each coordinate against each of the additional positive protecting characters, using the detecting inert identity places. They were chosen to span precisely all the readings of these characters modulo rotations. At the gauge take zero. These adjustments preserve (4), since the discrepancy there is $B_0 a$ modulo Kummers.

Apply the negative version of HD §9 on $E$ with types of sign **negative**, killing the protecting characters. The additional annihilator inside $H_+(E)$ consists of the positive middle characters whose coordinates are linear combinations of rotations and the protecting characters. Indeed on these types $f_h$ in the notation of **fano-interpolation.md** vanishes, since the line-split first digits are negative. Unadjusted and adjusted columns coincide. A positive character annihilating all allowed evaluations therefore restricts over $L$ to a combination of the protecting characters. The difference is inflated, hence a combination of rotations. This proves the required decomposition of the tuple as old-global plus adjusted columns by the moments just imposed. All sign-negative old local inputs on $E$ are killed by the chosen types, so the same singular growth block realizes $Y$ on a negative pure $E$ mobile member. The positive old Kummer classes continue since the single obstruction from the opposite kernel is the local pairing with $Y$ and therefore zero. In more detail the possible right-side obstruction on the middle pairs an old global input with the sum of the output columns. Subtracting the global part of $Y$ makes no change by reciprocity. Both plane systems retain zero effective output, and the positive hidden members are preserved with zero middle readings. Use ordinary private middle observations if necessary.

For later inert additions choose the Frobenius readings on the newly created negative member so that it continues. Its restriction to any such new place, prior to ramification, is automatically zero by sign. At later line-split sites all mixed terms from (1) are on $l$ and the test is pure $E$. Thus (4) remains the mixed value. Apply the odd case of HD §§3,5,7 with this negative private class, making $d_h(\mu,Y)=-d_h(s_0,Y)$ after killing the lower relevant entries. This gives the point.

## 3. A global correction of the positive discrepancy

Suppose now no such test exists. By duality for the finite tuple and the three conditions (3) there are a diagonal matrix $D_0$ and local classes $b_v$ of sign $\chi$ such that
$$
 B=B_0+D_0,\qquad
                  B a+b_v l\equiv\delta_w(s_0)
                      \pmod{\mathcal L^+_W(v)} .                 \tag{5}
$$
Indeed annihilating the negative pure $E$ subspace is exactly membership in the sum of the positive $W$ condition and the unrestricted $l$ coordinate. The three allowed changes are the three diagonal components of $a$.

We can realize $b_v$ by a single global character $b$ while keeping (5) at all additional sites. First, at every inert axial site of type $i$ already inserted prescribe the valuation of $b$ to be $-(D_0)_{ii}/(2p)$. By the first-digit graph this is precisely (5). At the existing inert identity sites take zero. At all other good unramified sites use unramified local terms for the moment computation. The extra split scalar base prime from **fano-middle-brauer.md** can have $d=b=0$. We impose these by prescribing the local values and the auxiliary Frobenius before the final ray correction.

The necessary ray moments against all $a_i$ hold. To see this take the negative torsion test $y=(A e,-(a^t e)l)$ for each $e\in E$. Then
$$
                       \sum_v\Omega_v(\delta_w(s_0),y)=0.         \tag{6}
$$
For a local proof, use the length-$h$ coefficient pairing induced by the polarization and the identification by $\lambda^h$ with its opposite. Over the sign field it is the Hermitian pairing followed by the coefficient functional of even degree $h-1$ in $\lambda$, up to a unit. Pair the local lift defining $\delta_w(s_0)$ with the actual length-$h$ torsion Kummer of $e/\lambda$.

These Kummer images pair to zero. The torsion lift is purely in $W$ up to its last digit, whose $w$ coordinate is the constant global character $\lambda^{-h}\operatorname{pr}_w R_ge\bmod\lambda$. Thus the pairing of that digit against $s_0$ sums to zero by reciprocity. This proves (6), accounting for both orders in the length-$h$ pairing. Explicitly for $h=2m-1$ one can use the real coefficient of the Hermitian form modulo $3^m$, or the Weil pairing at $3^m$ after multiplying one argument by $\lambda$. Both descriptions give the same coefficient pairing up to a unit. Over the sign field the test and the lower lift have their ordinary local Kummer meanings; the restriction sum is twice the one downstairs on the residual terms.

Now $B a$ pairs to total zero against $A e$ by global reciprocity, and (5) and (6) give the required moments of the proposed $b_v$ against the coordinates of $a$. Complete $b$ by inert identity inverse pairs with arbitrary $b$ valuations, taking zero marked valuations there. They span the kernel of the rotation map in the ray group. This remains possible with the full old set, including all sites whose $b_v$ are already specified. All other new parameters are locally cubes there. Thus
$$
                   R_*=B a+b l
$$
is global and represents (5) everywhere. At later inert axial inverse pairs extend $b$ by the matching multiple of the pair character, and at later inert tests with trivial rotation extend it without change. Both choices retain (5), and at the inert gauge $b$ is zero.

One can include the ordinary inert cuts in this construction. For example impose them before the final correction of $b$; the cuts cannot be undone by the inert identity pairs. The auxiliary pure middle growth and the many axial pairs come afterwards. Additional old places needed to write down interpolation matrices carry the existing unramified classes.

### Continuing (5) through the split preparation

Only blocks whose test types occur entirely in the **lower** half of the ordinary word matrix are necessary. In fact a middle observation can always be obtained with types there and readings in the upper half of a unit block. Growth has zero test types except in the derivative block below. For a new split site of valuation one the required equation on $b$ is
$$
                b(F_i)=(c(F_i)+t_i)b(\tau_i)
                             +\rho(F_i)d(\tau_i)/(2p),            \tag{7}
$$
where $c$ uses the old twist, $t_i$ is the new scalar unit digit and $F_i$ a Frobenius lift. Keep $B a$ unchanged. This equation can be solved with zero old output simultaneously with the continuation of $d$. Indeed evaluate the regular system over dual numbers, transporting $d/(2p)+\varepsilon b$ and replacing the scalar first digit $c$ by $c+\varepsilon\rho$. This is valid for the free scheme of **fano-interpolation.md** §§5–6,12: regular constants are unchanged, every digit comes from a linear evaluation of the prime type, and auxiliary inverses remain invertible since they are so modulo $\varepsilon$. Gauge inertia evaluates the perturbed digit to one and both input characters to zero there. The lower half of the ordinary scalar response is still zero because the upper input is zero and the ordinary word matrix is invertible on the scalar system in both signs. Therefore the effective output is zero even on dual numbers. The literal formulas for corestriction recover a character $b$ satisfying (7) with its prescribed old data. This also proves that the degree-two cochains used below may be taken after all earlier preparations. The original scalar $Z$ test is still handled by the ordinary systems.

## 4. A next derivative separated from the primary

For $g\in G_L$ let
$$
 D'(g)=\lambda^{-h-1}\operatorname{pr}_E R_g w\bmod\lambda,
 \qquad
 J(g)=\lambda^{-2}\operatorname{pr}_E R_g l\bmod\lambda .
$$
These are additive and sign-negative. The first statement follows by multiplying actions: (1) on $G_L$ has only an $l$ coordinate and there the first-digit map on $l$ is scalar. Both are unchanged by scalar twist and both vanish on the gauge normalized inertia. Write $\widetilde A=A-cI$. For $g\in G_K$, $k\in G_L$ one has
$$
\begin{aligned}
     D'([g,k])&=-\widetilde A_k C a_g-2p a_g\rho_k,\\
       J([g,k])&= 2p\widetilde A_k a_g ,
\end{aligned}                                                    \tag{8}
$$
using the commutator $gkg^{-1}k^{-1}$. This follows by multiplication in the mixed block of orders $h+1,2$, respectively. For example the $w$-to-$W$ block of the commutator at order $h+1$ is $(f_g|_W-c_g)D_k-(f_k|_W-c_k)D_g$. In that block dividing by the indicated powers is valid even though it is not possible to divide the $E$ projection of a general $R_g w$ by $\lambda^{h+1}$.

Use a word with both ordinary evaluations zero and with two derivative insertions as in **fano-derivative.md** §§3–4. Both have the same left evaluation on $E_-$ and right evaluation on the positive plane. We need derivative $e_1$ for $D'$ and derivative zero for $J$. It suffices to use sums of left multiples of the single commutator symbols of (8), which have zero first digit. The joint span of the pairs in (8) under the full left $\operatorname{End}(E)$ is all of $E\oplus E$. Indeed the second projection spans. If the first projection were a fixed scalar $u$ times the second, we would have
$$
             \widetilde A_k(C+2p u I)=-2p\rho_k I
                                   \quad\text{for every } k\in G_L .
$$
A nonzero right side forces $C+2puI$ invertible and all $\widetilde A_k$ proportional to the same matrix, impossible for the full middle algebra. With zero right sides the common kernel of the $\widetilde A_k$ is zero by the same hypothesis, implying $C$ scalar, contrary to (2). The joint span assertion follows by simplicity and scalar commutant of the middle. In left multiplying a commutator symbol its zero ordinary value kills any derivative of the left multiplier. All protecting positive characters vanish on those symbols, and the multiplying generators can be chosen with zero such readings by sign.

Use this word in place of (3) in §5 of that note. Give its only effective input type the normalized inertia at a protected axial place where $d$ is nonzero. Let the new positive pure middle class be $y$, with old data zero. It has the same kernel coordinates and private readings as there. It can be made together with the final observations and free growth. Use odd dimension in the positive $w$ complement, and even dimension in both $W$ grades as in HD §3.

We claim that
$$
           d_2(Z_l,y)=0,\qquad d_{h+1}(s_0,y)\ne0                \tag{9}
$$
whenever the latter arguments survive as far as required. Here $Z_l$ is the positive pure $l$ space of HD, which is unchanged in dimension by this growth. The second entry will only be used after keeping the stated arguments alive. No assertion is made about $d_{h+1}$ on classes which do not survive.

For the second calculation use any actual global lift of $s_0$ through $h$. Project to $w$ and add $\lambda^{h-1}R_*$, with $R_*$ as in §3. This is still locally Kummer by precisely the local subtraction argument of HD §11. A pure lower part is possible since it is only its final $W$ digit that is prescribed. Its global obstruction in the middle, at the next layer, is the two-cocycle
$$
                    C a\cup d/(2p)+A\cup B a-2p a\cup b ,        \tag{10}
$$
up to differential convention. This follows from the order $h$ contribution out of $w$ and the first digit on $R_*$. Here $C a$ denotes the product of matrix $C$ with the rotation vector and $B$ is as in (5). For the first calculation the analogous middle defect for a positive pure $l$ class with scalar character $z$ is just
$$
                            -2p a\cup z .                         \tag{11}
$$

Choose primitives of both before the final split growth, one for each member of a basis in (11), including their ramification in the old data. This is possible by the Hasse principle in degree two on the sign field. For (10) there is no dependence on the later existence of global higher lifts: at each local field first lift $s_0$, project and adjust by $R_*$ as above, and then lift locally again. This proves local triviality of (10). It also holds for (11) by local Kummer lifting.

The changes in (10) and (11) caused by that growth are linear combinations of cups of a rotation with one of the four changes in $d,t,b,z$, in either order. Here $t$ is the scalar twist acting on the $A$ block. These contributions through the primitive must be included; their cancellation is proved in §5. The earlier primitive contributions are zero by the test types of $y$ as in HD §11. At a fresh split site the local middle discrepancy for the second entry in (9) equals $D'(F_i)d(\tau_i)/(2p)$ unramified, because $C a$ and the first-digit middle block out of $l$ are both zero. More explicitly, the lift of the rational $w$ torsion gives this digit, a difference in the lower $w$ lifts with zero residual transports at this layer with zero middle discrepancy, and a last-layer $l$ correction can enter the next middle digit only through the zero first-digit block. The same computation for the first entry gives $J(F_i)z(\tau_i)$. These are exactly the two derivative evaluations from §4 of **fano-derivative.md**. Thus (9) follows once the change of primitives has been checked.

We will also need
$$
                          d_2(H,y)=0                              \tag{12}
$$
before the terminal controls. For a positive hidden member the middle coordinate is $X a$, for some diagonal $X$, and the remaining coordinates are on $w,l$. On the new sites $X a=0$. The middle global defect in the primary calculation now has an additional term $A\cup X a$ treated just like the corresponding one in (10). In the actual local divisions only $J$ can contribute, since order two out of $w$ to $E$ vanishes. Its derivative was set to zero independently of the scalar input. Hidden members are transported with unchanged old localizations as in HD; there are no new ones. This proves (12) by the same calculation.

## 5. The regular matrix calculation on the changed primitives

Let $T$ be any of the scalar changes in §4. It is locally zero at the old places; denote its new residues by $m_i$. With the notation of **fano-interpolation.md** §§3–4 it is the sum of the physical scalar sources with these residues, corestricted from $L$ in the character $\chi$. This is a literal equality in cohomology: for the continued classes it is the source construction with zero old correction and for the twist it is the balance equation. There is no ambiguity from an old class trivial on restriction: such a class with coefficients $\chi$ is a negative inflation on the elementary rotation group and is zero.

For one coordinate $a_j$ of the rotation use the extension of $\chi$ by itself
$$
                 g\longmapsto\chi(g)
                            \begin{pmatrix}1&a_j(g)\\0&1\end{pmatrix}.
$$
Corestrict the same scalar sources on its second basis vector. Their upper coordinate gives a primitive of $-a_j\cup T$. For the opposite order also use the ordinary degree-one cup homotopy (the pointwise product). This latter term is zero wherever $y$ is nonzero since $a_j$ is literally zero there. At each designated new site the primitive from corestriction is unramified: the only outgoing ramified term corresponds to the identity label and $a_j(1)=0$. Its Frobenius coordinate is
$$
                   \sum_{i,g} C^{\rm src}_{q,1;i,g}
                                        \chi(g)a_j(g)m_i ,
$$
where $C^{\rm src}$ is the matrix $C$ of **fano-interpolation.md** §3. Here $q$ is the physical site selected for evaluating the primitive. This is exactly the restriction of corestriction, with the labels and residue orientation of that note. We must contract this expression with the residue of $y$ and sum over $q$.

First $C^{\rm src}$ can be replaced by its balanced version $A^{\rm src}$ there. The correction has entries proportional to $\Omega(h_q,g h_i)$, and
$$
                            \sum_q m_{y,q} h_q=0
$$
already as vectors over $L$. Indeed the two types in each pair of §6 there are $a_i'\pm h_i'$ with opposite $y$ coordinates, and the single input type $h_i'$ is at a zero coordinate. All other $h_i'$ are zero. Padding and auxiliary gauge coordinates of $y$ are zero. This proves the replacement.

Now replace $A^{\rm src}$ by $-P^0$ in that notation: their difference is supported at identity labels. In §5 there the unknown self blocks occur only in the discarded antidiagonal coordinates of each physical doubling, or in auxiliary zero and padding groups with zero $y$ coordinates. In the original diagonal coordinates the entire prescribed regular block, **including its label entries**, was realized exactly. This remains true after applying the upper triangular representation to the regular constants. All our regular constants there can be chosen supported on just the two sign labels $(1,\pm)$ with trivial rotation. Indeed we use only scalar matrices, the sign element and the first-digit symbols. The latter are on the separate variable diagonal, not in $P^0$. The scalar congruences, padding constants and the constant removal in §6 of that note do not require other labels. On both sign labels $a_j(g)=0$. This proves that the contraction vanishes. It completes (9) and (12).

## 6. The corrected self-adjoint comparison

We next arrange the other marked entry at the even depth $h+1$. The issue is that $P$ commutes only through length $h$. We use a last-digit correction of $P$ **on the marked class**. This removes any requirement to point long lifts globally at the geometric divisions.

The local discrepancy $\delta_W(\mu)$ is represented modulo the positive $w$ condition by a global character $\gamma w$ with $\gamma$ of sign $\chi$. This follows from Poitou–Tate because the negative $w$ Selmer was killed. Require $\gamma$ to have zero gauge reading, by subtracting the positive $w$ torsion Kummer $c w$ if needed. At the gauge the local condition is determined by the reading, and the discrepancy is zero there. Put
$$
                           Z=R_*-\gamma w .                      \tag{13}
$$
This character has positive grade and is zero at the gauge. The local representatives of $\gamma$ are only needed after the split preparation of §§3–5.

For every local Kummer lift $U_h$ of $x$ the class
$$
                         P U_h+\lambda^{h-1} Z                   \tag{14}
$$
is locally Kummer. Indeed split its lower part as the sum of pure lower parts of $s_0,\mu$, using the local splitting through length $h-1$. Lift each locally to length $h$; the discrepancies in the two off-diagonal directions are exactly the two terms of (13). The ambiguity of a final-digit Kummer can be split, since residual local conditions split. The classes and projections here can equivalently be calculated after adjoining $\mu_3$.

Write $h+1=2m$, and $\mathcal E$ for the Weil pairing at $3^m$ on the neighbor, normalized by the Hermitian form as in HD §6. Let $\epsilon_0$ be the unit for this normalization, so that the coefficient pairing on an argument with second entry $\lambda^h y$ is $\epsilon_0(-3)^{m-1}\beta(-,y)$ in coordinates modulo $3^m$. In formulae for order-three values below suppress the scale $(-3)^{m-1}$ common to them. For a length-$h+1$ local lift $U$ of $x$ take over $K$
$$
 \mathcal B(U)=
     \frac12\mathcal E(U\cup P U)+
                    \mathcal E(U\cup\lambda^{h-1}\widetilde Z)-b_0,
                                                               \tag{15}
$$
with $\widetilde Z$ the zero second digit lift of $Z$ (modulo $\lambda^2$ we are in characteristic three). If $\mathcal C_g=\lambda^{-h}[R_g,P]\bmod\lambda$, use any global two-cochain $b_0$ with differential
$$
     -\frac{\epsilon_0}{2}\beta(x\cup\mathcal C\cup x)
                           -\epsilon_0\beta(x\cup f\cup Z).       \tag{16}
$$
Such a primitive exists by cohomological dimension. The last contribution uses the global one-cochain $\lambda^{h-1}\widetilde Z$ whose differential is $\lambda^h f\cup Z$.

Thus (15) is a cocycle. It is independent in local cohomology of the choice of $U$ with the same residual $x$. Indeed the difference is $\lambda Y$, where $Y$ is locally Kummer of length $h$ by the isogeny preimage property. Expanding the difference of (15), the two linear terms from its quadratic part combine with the term involving $Z$ into the length-$h$ cup of $Y$ with (14), up to a uniform unit. Here $P$ is equivariant in this shorter cup and self-adjoint. This is zero by Kummer duality. The remaining quadratic term is the length-$(h-1)$ cup of the reduction of $Y$ with its projection up to a unit, again zero by the assumed local splitting. These arguments use reductions of the actual lower lifts, so they apply even if the upper lifts differ by coboundaries not realized by coboundaries in the kernel layer.

Whenever $x,s_0$ survive to $d_{h+1}$, the sum of local invariants of (15) computes
$$
                              d_{h+1}(x,s_0)                     \tag{17}
$$
up to a fixed nonzero unit. To verify, take a global Selmer lift $X_h$ of $x$ and a cochain lift to length $h+1$. If the latter has differential $\lambda^h K_0$, the differential of (15) on the global cochain is
$$
       -\frac{\epsilon_0}{2}
              \{\beta(K_0\cup s_0)+\beta(s_0\cup K_0)\} .
$$
Indeed (16) cancels exactly the commutator and $Z$ terms. Any product of the defect with the second term in (15) vanishes. Local final-digit corrections give the corresponding relative symmetrization with their order-one cochains. The two orders coincide in compactly supported cohomology by graded commutativity and the symmetric residual pairing. This is the ordinary finite-isogeny formula for (17), as in HD §1 or **fano-secondary-brauer.md** §2. Independence already proved allows the use of the geometric $U$ locally.

There is a global scalar primitive $\Phi$ of $\beta(x\cup Z)$. Indeed the length-$h$ coefficient pairing is symmetric, so its cup of $U_h$ with $P U_h$ vanishes by idempotence and alternation. Its cup with (14) vanishes by duality. This proves the desired local zero for $\beta(x\cup Z)$, and restriction to $K$ permits the scalar Brauer Hasse principle. Take $\Phi$ sign-positive, by averaging. Then at the inert gauge its inertia reading is zero, since the local differential is zero and the underlying coefficient character is positive.

### Variation under terminal operations

For a terminal scalar change $T$, the original $x,Z$ remain literal. This uses only sites where they are zero, as ensured by the gauge and commutator Frobenii, or by the later higher variations trivial on this finite data. Thus (14) and all the correction conditions remain valid. At the old sites identify the actions by the chosen local cube scalings and use the same local cochains. The only change to (16) is $-\epsilon_0\beta(x\cup T\cup Z)$. By the pointwise cup homotopy interchanging $x,T$, the change of primitive can be taken as
$$
                  -\epsilon_0 T\cup\Phi
                  +\epsilon_0\beta((x\cdot T)\cup Z).
$$
At the new sites $x=Z=0$, and one can take $U=0$. Hence the ordinary balanced terminal commutator moves the prospective total in (15) by the alternating expression
$$
                 \beta(x(g),Z(g'))-\beta(x(g'),Z(g))              \tag{18}
$$
up to a nonzero common unit. This holds before higher lifts are known. Higher neutral variations using Frobenii at the gauge on the old fields of $\Phi$ do not move it. At all unused good places take unramified choices throughout.

## 7. Simultaneous terminal choices

First impose the marked row against $H$ as in HD §3 and the rank estimate on $Z_w/\langle d w\rangle$ and $Z_l$. The row against $y$ is already zero by (12), and may be kept so. We describe the extra constraints needed on these choices.

* Use negative-sign readings on $G_K$ for every change of the scalar forms, killing the positive middle readings of the positive classes. These do not alter (9) or (12). For the second entry of (9), the only new primitive contribution from a terminal change is the one for $T\cup B a$ in (10); its contraction uses the primitive of $\beta(B a\cup y)$, which exists since at every place at least one of $a,y$ is zero. Thus the possible change is proportional to $(B a)\wedge y$ contracted on the middle, just as in §6. The earlier primitive may be taken unramified at all such sites. Require the extra higher choices to be trivial on this primitive as well. One can make its gauge inertia reading zero by sign averaging.
* For the ordinary E changes against $H$ use private middle readings on the other mobile columns and positive rotation readings killing $y$ on the remaining factor. Such choices exist by the private readings over the line field. Thus they preserve (9), (12), and also (18), since $Z_E=B a$. For mobile-mobile entries use private readings on both ends, with trivial rotation, including all changes needed for $y$ to be radical. Negative entries may be restored with private middle readings for the negative system, killing all positive middle readings and the positive scalar readings of positive classes. The last assertion uses the same rank separation as **fano-middle-interpolation.md**: on the chosen private inertia differences the positive gauge complement is killed on the required projections.

If $C$ is nonsymmetric, (18) on two positive readings of rotations is the alternating part of $N B$, nonzero by choice of $N$. Kill the $y$ readings on both factors by the same private choices. Such a commutator preserves all hidden primary entries because their middle matrices are diagonal, and preserves all rows on pure planes by sign. Use it to set (15) to zero, restoring any changed mobile entries as just described. Thus in this case the even-depth marked entry vanishes.

Suppose $C$ is symmetric. If the $v$ character of $Z$ does not lie in the span of the $v$ characters of $H$, use one negative reading killing those characters and nonzero on $Z_v$, and a second one nonzero on $d$. This moves (15) by (18) and keeps the marked row against $H$. It can be used before the random rank choices. Those choices use scalar forms modulo $d$, so do not change (18). We again obtain zero.

In the remaining case subtract a positive hidden Selmer member from $Z$ so that its $v$ character vanishes. This does not change (14); we will compute the prospective sum for this choice. The middle matrix is changed only by a diagonal. Subtract also positive torsion with middle matrix proportional to $I$ so the new middle matrix has zero diagonal entry at the inactive index of $N$. For this use the torsion Kummer $f u=-a+c u$, keeping the $v$ entry zero. Thus
$$
                 Z=T_E N a+r u,\qquad T_E=T_E^t,\qquad
                      M=C/(2p)+T_E\ \text{diagonal}.             \tag{19}
$$
Indeed the off-diagonal entries of $T_E$ can all be taken as those of $-C/(2p)$, and the two active diagonal entries are then fixed. Here $r$ is a global character of sign $\chi$. The character need not be a multiple of $d$.

After this replacement there is no need to control (18). The new torsion need not be gauged and is transported as actual torsion on each further twist. The identity (19) persists because the continued hidden member retains its inflation and its $v$ character at all terminal sites, while (13) continues with unchanged data on the original gauged representatives. The character $r$ may consequently vary. The following geometric formula eliminates $r$.

## 8. The last geometric value

Use $T_E$ of (19) as a self-adjoint lift, zero on the plane. Set
$$
                  \Pi=P+\lambda^{h-1}T_E,\qquad
                  [R_g,\Pi]=\lambda^h C_g+\lambda^{h+1} D_g
                                                     \pmod{\lambda^{h+2}} .
$$
Here $C_g$ denotes an operator, distinct from the fixed matrix $C$ of (1). For this section use the **original** hyperbolic coordinates $u,E,v$ of **fano-middle-brauer.md**. In them $P$ is the actual projection to the lifted line; it need not be the constant-coordinate projection, only reduce to it. Use $T_E$ literally on the original middle coordinates. Thus the two-layer cochain identity $P_v=Q_N$ of that note remains valid. The computations of the first nonzero commutator coefficient use only the residual identification of the lifted line with $w$.

Over $K$ direct multiplication gives
$$
                C_g u=\rho_g u+M a_g,\qquad
                (C_g)_{EE}=[A_g,T_E].
$$
Indeed the two off-diagonal blocks of $R_g$ at order $h$ are adjoints since $h$ is odd, so the commutator with $P$ is skew-adjoint there. The $w\to l$ part gives $\rho_g u$ upon applying the commutator to $(w+l)/(2p)$. Finally $[f_g,T_E]u=T_E a_g$. The operator $C_g$ is skew-adjoint modulo $\lambda$, additive and invariant under scalar twisting.

For a geometric lift $U$ reducing to $x$, write its two-layer part $x-\lambda P_1$ in the original coordinates. In these coordinates $\partial P_1=f\cup x$ and $(P_1)_v=Q_N$ with $Q_N(g)=-a_g^t N a_g/2$. Replace the two terms before the primitive in (15) by
$$
                         \tfrac12\mathcal E(U\cup\Pi U).           \tag{20}
$$
This is valid up to adding a single **global** two-cochain and a local coboundary, which only changes the required primitive in (15). Here is the cochain check. The $r u$ term in (15) contributes, in the order-three normalization,
$$
 \epsilon_0\{\beta(P_1(g),u)+\beta(x_g,f_g u)\}r(g')
                      =\epsilon_0 Q_N(g)r(g').
$$
For the middle term the difference of (15) before its primitive and (20) is $\epsilon_0/2$ times
$$
 \beta(P_1(g),T_E x_{g'})+\beta(P_1(g'),T_E x_g)
                         +\beta(x_g,f_g T_E x_{g'}).
$$
Modulo a coboundary the sum of the first two terms equals
$\beta(f_g x_{g'},T_E(x_g+x_{g'}))$,
by differentiating $\beta(P_1(g),T_E x_g)$. Thus no nonglobal expression remains in the change. The same identities hold on the fixed-line lifts at the fresh sites. At unused good places choose the unramified lifts from the covering variety as in **fano-middle-brauer.md** §6.

The differential of (20) is $-\epsilon_0/2$ times
$$
    (Na)^t\cup[A,T_E]\cup (Na)
       +a^t N M\cup a\cup d - d\cup a^t M^t N\cup a .
$$
The notation in the last two terms indicates the contraction on the two rotation entries. The first expression is constant since the scalar part of $A$ cancels. Choose a primitive of it over the original sign field. A primitive of the last two terms together is $Q d+d Q$ in cup notation, with $Q(g)=-a_g^t NM a_g/2$, since $NM$ is symmetric. This defines a single corrected geometric class over the direction field. For a change of division by a coboundary with reduction $m_0$ the change of (20) modulo coboundaries is
$$
            -\tfrac{\epsilon_0}2
                \big(\beta(m_0,C\cup x)+\beta(x,Cm_0)\big)
$$
as in (8) of **fano-pointed-middle.md**. Only $m_0=0$ and multiples of $u$ occur for changes of the geometric divisions. For $m_0=u$ the two terms cancel by symmetry of $NM$. The deck scalars preserve all data. Thus the class is defined independently of those choices. It is unramified off the branch by the same finite étale construction.

### Residue and fresh contribution

As in HD §6 take the witness $n=j u+\lambda m_E$ at a generic branch valuation or fresh scalar ramification. Write $s$ for the deck scalar of a tame inertia generator $\tau$, and $R=R_g$ with cyclotomic multiplier $\kappa_g$ for a lift of a residue Galois element. Use the same reduction to $U_g=(R_g-1)n/\lambda$ as in HD, now modulo $\lambda^{h+1}$. Denote the Hermitian form by $\mathcal H$, conjugate-linear in its first argument. The contribution of (20) to the difference of orders $(g,\tau)-(\tau,g)$ is
$$
    \frac{\epsilon_0}{6}
       [(s-1)\{(\kappa_g-1)\mathcal H(n,\Pi n)-
                              \mathcal H(n,[R,\Pi]n)\}]_\lambda .
$$
This follows by expanding the two terms and using $s\bar s=1$ and $\lambda\bar\lambda=3$. The primitive $Qd+dQ$ gives no difference because it is symmetric. The actual tame residue subtracts $(\kappa_g-1)/3$ times the sum of the two values in orders $(\tau,\tau),(\tau^2,\tau)$, as in **fano-pointed-middle.md** §3. This sum for (20) is $\epsilon_0[(s-1)\mathcal H(n,\Pi n)]_\lambda/2$. Hence the first term cancels, including the action on the $3^m$ coefficients. Both primitives have zero inertia-cube term.

Now $\beta(u,C_g u)=0$, and the order $h+1$ terms involving $m_E$ are proportional to $j\,m_E^t M a_g$, zero because $M$ is diagonal and the fixed-line condition gives $m_E^t a_g=0$ with $a_g$ zero or axial. Thus
$$
             \mathcal H(n,[R,\Pi]n)\equiv
             \lambda^{h+1} j^2 \vartheta(g)\pmod{\lambda^{h+2}},
                    \qquad \vartheta(g)=\beta(u,D_g u).
$$
The residue is in the order-three subgroup and equals a fixed nonzero multiple of the tame valuation times $j^2\vartheta(g)$. The divisibility here uses $h+1=2m$ and the displayed denominator six.

The character $\vartheta$ is additive. Indeed in multiplying commutators, the cross terms in the coefficient on $u,u$ are
$$
  \beta(f_g u,C_{g'}u)+\beta(u,C_g f_{g'}u)
                     =-a_g^t M a_{g'}+a_g^t M^t a_{g'}=0 .
$$
The character is unchanged by scalar twists by the preceding vanishing in order $h$. It is sign-positive. For the latter one can use a conjugating involution represented by the sign matrix and scalar conjugation in these coordinates. To explain the possible lift issue with the original $u$, the involution can be taken to preserve the original hyperbolic basis up to order one as indicated below.

In fact choose the original hyperbolic lifts at the outset equivariantly for an involution in the finite image of sufficiently high precision. Such an element exists by the odd order of the kernel after the sign. On the original lattice it acts residually as identity, and averaging the lift of $z$ in (2) of **fano-neighbour.md** changes that lift modulo $\lambda^2$ only by an order-one multiple of $z$. The normalized hyperbolic and middle lifts can then be taken in the invariant coordinates by the same Gram adjustments, using that the involution has Hermitian multiplier one and $\lambda$ changes sign. Norm corrections to $z$ begin in order two. This gives the sign matrix on the actual original neighbor coordinates, preserving the description by $u,E,z$ on the covering lattice. Take the lifted $w$ projection sign-compatible through the extra finite digits, by averaging and projecting onto the lifted line. Thus $\Pi$ is invariant under the involution, and $h+1$ is even as required.

Include the $\vartheta$ for all possible $N,T_E$ in the initial protecting list. Apply simultaneous cancellation as in HD §6, also keeping $\xi$. The later split sites have zero readings by the sign choices, and the inert inverse pairs cancel because their $j$ are equal. At the terminal switches $x=0$ on the new support, so the geometric formula can use zero-height fixed-line witnesses; the constant primitive and rotation expressions are unramified there. Thus the sum (15) in the case (19) vanishes. The argument is over the original sign field and its disjoint quadratic base changes, with the two directions taken with equal multiplicity, as in **fano-middle-brauer.md**. It is important that the protecting list was finite before the choices of the final scalar characters and that $r$ disappeared by the calculation preceding (20).

## 9. Completion and order of choices

The choices above can be taken in the following order.

1. Fix the constant lattice data, and include the finite list of normalized residue characters, primitives, and exceptional Brauer classes in §8. Take the original direction assignments and simultaneous corrections with detecting identity triples and zero-height gauge. If necessary enlarge the original protected set for the fixed classes before testing local splitting. Arrange the inert cuts.
2. Test (4). If it holds use §2. Otherwise use (5) and §3. Continue those prescriptions through ordinary pure growth, many axial inverse pairs, parity changes and the last designated derivative growth, as in HD §3 but with the pure $y$ of §§4–5. Keep the $Y'_j$ columns and private observations of HD. Choose (13) **after** this preparation but before any terminal action.
3. Use the ordinary terminal choices of §7. Our positive $w$ and $W$ spaces are orthogonal for the primary, and (12) allows keeping the designated pure $y$ radical. There is no need to add $Y'_j$ to this $y$. The scalar rank estimate can use just those $Y'_j$. The primary radicals are thus exactly $\langle s_0,\mu,y\rangle$ and zero, and (15) has total zero for the indicated $Z$. The nonzero calculation in (9) still holds.

4. Use HD §7 at the required even indices below $h$. The only potentially moving entry there is $d_r(\mu,y)$, which is controlled by the indicated private reading of the pure $E$ member. At the odd indices up to and including $h$ there is no negative target. Thus the three classes all survive to $h+1$. The higher neutral switches preserve every computation above by their gauge Frobenii on the earlier finite data. In particular at $h+1$ we have
$$
             d_{h+1}(s_0,\mu)=0,\qquad d_{h+1}(s_0,y)\ne0 .
$$
Here the first equality uses (17) and alternation, and the second is (9). Use the same higher variation with the private $E$ member to set $d_{h+1}(\mu,y)=-d_{h+1}(s_0,y)$. Hence the only residual radical is $x$. The scalar $Z$ test of the original lattice has been maintained, so the usual finiteness and exact neighbor argument gives the point.

This proves the conditional reduction under (1)–(2) and the earlier local splitting hypothesis. The input from **fano-jet.md** is specifically its ability to preserve the lower ordinary forms and lower solvability, to use only old gauge Frobenii on the earlier finite fields, and to vary the stated single coordinate. No claim of simultaneous freedom on other higher entries is needed.

## 10. An odd local failure visible to pure middle tests

Here is also a case in which (2) is **not** assumed. Keep the assumptions of §1 through (1), but put $D=0$ (so the projection commutes through length $h+1$), and retain splitting of Kummer conditions through length $h-1$. At an originally protected place $v$ suppose there are a residual $w$ Kummer $z$ and a residual **pure middle** negative Kummer $e$ such that
$$
                 \Omega_v(\delta_w(z),e)\ne0.                   \tag{21}
$$
Here $\delta_w$ has the meaning of §2 on arbitrary pure $w$ arguments. As in HD §2 all original completions can be taken to contain $\mu_3$. Thus both signs of residual classes may be identified at this place. The mixed form at $h$ on surviving positive $w$ and negative $W$ arguments is, up to a fixed unit, the sum of these local pairings by HD §4. It is supported at the original places since the module splits through length $h+1$.

Make two disjoint successive quadratic extensions splitting at all initial places and disjoint also from the original fixed auxiliary data. Copy the same local assignments, with the same identifications over the initial places. The earlier ray and Brauer calculations simply multiply by four. Use the initial corrections and protecting list of §9, including the characters of §8 for $C=\rho=0$. If any test (4) now works, apply §2 and finish. Otherwise use (5) and (13) as before. Their constructions required neither (2) nor any derivative calculation.

Apply HD §13 to obtain positive $w$ classes $z_1,z_2$ taking the value $z$ separately at the first two copies of $v$ and zero at all other original places, with special axial residues ensuring independence modulo $d$ and the pure $l$ classes. Obtain two negative pure middle classes $\eta_1,\eta_2$ by §2, giving the first the local values $e,-e$ at copies one and three, the second the same values at copies two and four, and zero elsewhere. Opposite values ensure (3) and all the protecting moments already. Use also a third negative pure middle class $\eta_3$ with zero old values. The construction may be iterated with successive fresh sets, setting all subsequent tuples zero at the preceding auxiliary sites and applying the ordinary private observations after growth. To be explicit, at a growth with negative kernel the previously selected ordinary classes of that sign have zero effective output and can continue with new kernel coordinates zero. Positive classes continue because the output tuple is orthogonal to every one of them by local duality. The existing global correction (5) continues by (7), here with $\rho=0$. Use ordinary growth for many extra positive $W$ classes and for the parities. We shall need two mobile positive $W$ members $Y_1,Y_2$, besides the ordinary $Y'_j$ of HD §3.

The primary radicals can be set to
$$
 \langle s_0,z_1,z_2,\mu,Y_1,Y_2\rangle,\qquad
 \langle\eta_1,\eta_2,\eta_3\rangle ,
$$
using odd dimensions for both $W$ grades and the positive $w$ complement. Impose the marked row and the condition on (15) as in §§7–8. The restrictions for protecting the derivative test $y$ there are unnecessary. To obtain the additional scalar radical directions use HD §13; the changes modulo $d$ preserve the value of (18). The positive hidden scalar rows remain independent on the many $Y'_j$, so we can arrange both positive mobile members to annihilate them. All other required entries are completed by private middle readings. Thus the sum of (15) is zero. In particular this last assertion uses the second alternative of §7 if $Z_v$ there is independent of the hidden span and (19)–(20) otherwise.

For $2<r<h$ impose zero on all surviving entries. At even $r$ the three scalar classes have independent characters, yielding every alternating form on them, and the private middle readings give all alternating forms on the two remaining blocks. Indeed one positive reading may be chosen with nonzero $Na$, followed by a private reading on one of the $Y_i$, to prescribe the entries involving $\mu$. Pairs of private readings give the rest. At odd $r$ exactly the same argument gives every entry on $\langle\mu,Y_1,Y_2\rangle$ against $\langle\eta_1,\eta_2,\eta_3\rangle$. The mixed conditions follow by splitting. All prescriptions here and below use HD §7, keeping lower solutions and forms and the gauge readings on the comparison fields.

At $h$ the matrix on $s_0,z_1,z_2$ against $\eta_1,\eta_2,\eta_3$ is fixed. The first row vanishes by opposite values, and after normalizing the $\eta_j$ the two further rows are the first two coordinate vectors by (21). Obtain for $\mu,Y_1,Y_2$ the rows zero, minus the first coordinate vector, and the third coordinate vector, respectively. The matrix has rank three and leaves positive radical
$$
                  \langle s_0,\mu,z_1+Y_1\rangle
$$
and zero negative radical. At $h+1$ the comparison (17) gives zero on $s_0,\mu$. The two entries on these classes against $z_1+Y_1$ can be set independently. Indeed the first uses $d\wedge z_1$, with $w$ scalar coefficients understood, and the second the private middle reading on $Y_1$ and the rotation of $\mu$. Even if the former affects the latter it can be corrected by the latter independently. The private middle change has zero first entry by orthogonality. Prescribe nonzero opposite values. The unique remaining radical is then $s_0+\mu$, as desired.

**Bookkeeping for §5.** A scalar congruence in the regular linearization preserves $\sum h_q\otimes m_{y,q}=0$, transporting the rows by $h\mapsto U^t h$ and the column by $m_y\mapsto U^{-1}m_y$. Put the derivative input endpoint outside the internal variable pairs in the Schur linearization, so that its zero kernel coordinate used there is literal.
