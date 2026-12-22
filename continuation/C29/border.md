# Unramified first character at three, including the two borderline signs

This note uses the actual signed ordered Picard and scalar comparison of paper/aone.tex, with the specialization formulas of C29/generic.md, and the local inputs cited below. It concerns the original places before supplementary donors and before a common twist is chosen. It gives a no-defect choice at the borderline places and a short arithmetic classification of the other unramified cases. It does not assert that the subsequent global schedule exists.

Write $K=\mathbf Q_3(\zeta)$, $\lambda=\zeta^2-\zeta$, $v(\lambda)=1$, and $U$ for the unramified line in $K^\times/K^{\times3}$. The first-character hypothesis in this note is $\alpha$ unramified at three, allowing zero. The line action is still the independent order-nine one globally. Work first in the signed coordinates $p=-q$, before the possible reordering in alocal:sym. Use $u,s$ as in C29/characters.md, so
$$
 x=u^3(1+s^3)/(1+u^3),\quad
 y=(u^3-s^3)/(1+u^3),\qquad x/(1-y)=u^3,\quad x-y=s^3 .
$$
Take $u\equiv\pm1\bmod\lambda^3$, a single global root choice. This implies $\beta$ is unramified at three, also true after any allowed shear since $\alpha$ is unramified. Interchanging the two pairs with both orders reversed corresponds to $s\mapsto1/s,\ u\mapsto u$ as in C23/fermat.md. It merely negates $\alpha,\beta$ in these coordinates. Use it to assume $v(s)\ge0$.

## 1. Classification by the two parameters

For this calculation use
$$
  \beta=-[B_1/B_2],\qquad
  \psi=\left[3(s+1)\frac{(u-s)(us-1)}{u^2-u+1}\right],
$$
where $B_1=\zeta(u-\zeta s)(us-\zeta^2)(s+\zeta^2)$ and
$B_2=(u-\zeta^2 s)(us-\zeta)(s+\zeta)$, from generic.md (1), (6). By characters.md §3,
$$
 \begin{aligned}
 B_1-B_2&=(\zeta-1)s(s-1)(u^2-u+1),\\
 B_1+B_2&=-\zeta^2(s+1)\big(s(u+1)^2+u(2s-1)(s-2)\big).
 \end{aligned}
$$
A ratio congruent to one at depth greater than three is a cube. At depth exactly three it generates $U$, since $z-z^3$ has zero image on $\mathbf F_3$.

* If $v(s)>0$, then $\alpha=0$ since $(u^3-s^3)/(1+s^3)$ is a cube. Here $v(B_2)=0$. A nonzero $\beta$ occurs exactly for $u\equiv1\bmod\lambda$ and $v(s)=2$. In that case $v(\psi)=2\bmod3$ in valuation coordinates.
* If $s\equiv u\equiv1\bmod\lambda$, write $k=v(s-1)$, $l=v(u-1)$. The former is even, the latter odd when finite, by rationality and norm one. The gap $n=v(y)=2+\min(k,l)$ is a multiple of three by the norm-ratio cube and $v(x)=0$. Thus $k\ge4,\ l\ge5,\ n\ge6$. Here $v(B_2)=2$, so $\beta\ne0$ precisely for $k=4$. In the whole case $v(\psi)=2+2\min(k,l)\equiv1\bmod3$.
* If $s\equiv1,\ u\equiv-1\bmod\lambda$, then $v(1+u^3)\ge5$ and $1+s^3$ is a unit. Hence $\alpha=0$ by adding one to the ratio defining it, and $\beta=0$ by the first difference formula with $v(B_2)=0$ and $v(u^2-u+1)=2$.
* If $s\equiv-1,\ u\equiv1\bmod\lambda$, put $k=v(s+1)$. Now $n=v(x)=2+k$ is a multiple of three, so $k\ge4,\ n\ge6$. Since $y$ is one to depth $n$, the class of $x/y$ equals $[x]$, invariant under conjugation because $x/(1-y)$ is a cube. But the class of $x/y$ is anti-invariant, hence $\alpha=0$ and all four cross differences are cubes. Here $v(B_2)=1$ and the braces in the second identity have unit value. Thus $\beta\ne0$ precisely for $k=4$. The internal axes are $e,g$, the external axis is $f$. This is the internal case of C15/wild.md.
* Finally suppose $s\equiv u\equiv-1\bmod\lambda$, and put $k=v(s+1),\ l=v(u+1)$. Then $k\ge2$ is even, $l\ge3$ odd, $v(x)=k-l$ and $v(B_2)=3$. The braces in the second identity have depth at least four. When $k=2$ they have depth at least six, since one of $2s-1,s-2$ is divisible by nine and $v(u+1)\ge3$. Thus $\beta=0$ in every case. If $k>l$, $n=k-l$ is a multiple of three by the norm-ratio cube, and $1-y$ has depth $n$. If $n>3$ then $\alpha=0$ as in the previous case, while at $n=3$ the anti-invariant last-unit component of $[x/y]$ is $-[y]\ne0$. If $k<l$, the pole depth $n=l-k$ is at least three, as in alocal:beta, or directly since $x/y=1+s^3/y$ at depth one would give ramified $\alpha$. Therefore $\alpha\ne0$ precisely for $n=3$, since this ratio then has depth three.

Here $v(\psi)$ refers to the valuation of its Kummer argument modulo three, not the size of an additive character. All nonunit-depth assertions use the normalization $v(\lambda)=1$.

The tame proof of C29/reciprocity.md applies unchanged outside three: each $\alpha\cup\psi$ invariant vanishes, and each $\beta\cup\psi$ invariant vanishes except possibly at a tame completion with $\alpha=0,\beta\ne0$, rank-one unipotent inertia and $\psi(I)\ne0$. Consequently the second case above cannot have nonzero unramified $\alpha$, and a nonzero $\beta$ in the first or second case forces one of those exceptional tame completions. This uses the nonzero valuation of $\psi$, the detection of valuation by $U$ and the single place of $\mathbf Q(\zeta)$ above three.

**Consequences.** Nonzero unramified $\alpha$ occurs only at the two signs of $k-l=\pm3$ in the final case. After interchanging $x,y$ there one has the exact setting of alocal:sym, with $s'=-s\equiv1\bmod3$, $y'=x$ and $p'=q'$. An unramified $\alpha$ with no exceptional tame completion has $\beta=0$ in the adjusted frame except possibly at depth six in the internal-$g$ case of C15/wild.md. In particular no additional nondeep case with $\alpha=0,\ \beta\ne0$ remains under that exclusion.

## 2. The first spaces at the two signs of depth three

Use the scalar class **$C=0$** in the normalization of scalarplane:one. Write $H=K$ or $K(i)$, $D_H=\mathscr D_H(0)$, and $F$ for the two-plane. Over $H$ the resulting first threefold Kummer condition is
$$
                 L_H=e E_H\oplus F D_H,\qquad
                     U\subset E_H,\quad \dim E_H=[H:K]+1.       \tag{1}
$$
Here $U$ in $H$ is by restriction. In the close case $E_H=D_H$. In both cases there is no extra projected input, no missing direction and zero plane cost. These assertions restrict to the indicated eigenspaces at a nonsplit completion by the two sign projectors.

Here are precise finite checks, using only the point rows in scalarplane:one. For the close case $p'=q'$ requires $y'/(x'-1)$ a cube. With $y'=\lambda^3\zeta^j(1+3\lambda h)$ to the stated relative precision and $x'=1-\bar y'$, this ratio has class $2j[\zeta]+2h[1+3\lambda]$, so $j=h=0$. For the distant case use $b=b'=\epsilon=\lambda^3 4^j$ with $j=0,1,2$, transformed coefficient $[\epsilon]$ and the inverse permutation of the four label coordinates in that reference. In each list take the span of
$$
               (A_1+A_2-A_3-A_4,\ A_1-A_2,\ A_3-A_4).
$$
For residue degrees one and two its rank is respectively six and nine, hence it is the entire first space by local duality. Adjoining each of $(0,D_H,0),(0,0,D_H),(U,0,0)$ does not increase that rank. The ranks of the plane and middle projections are respectively $(4,2)$ for degree one and $(6,3)$ for degree two, in each of the four lists. This gives (1). The script border.py executes these checks with the exact residue enumeration of checks/scalar-plane.py and asserts the close middle equality. It checks only these eight local lists.

## 3. Actual comparison, with zero $y$

The coefficient $C=0$ is defined over $\mathbf Q_3$ in the signed graph, since the compensating coefficient is the inverse norm class. Work first over $\mathbf Q_3$, then restrict. The scalar additive first condition is **all** $H^1(\mathbf Q_3,\mathbf F_3)$: over $K$, $D_K=\langle[\zeta],U\rangle$ is exactly the full anti-invariant Kummer subspace. This follows also by taking the two scalar generators in border.py. The projection of the first threefold Kummer condition to the planes contains both pure copies of this entire space by (1).

Apply the single frame choice of alocal:sym. Its resulting $\beta$ remains a local multiple of $\alpha$. Choose actual scalar letters above $\alpha$, and zero on the other scalar axis so $y=Z=0$. The pure threefold lift through two letters of $-g(\alpha+\lambda Y)$ exists by alocal:sym. Add $\lambda$ times a lift of the pure middle $e\beta$ from (1). This first middle is in the required opposite grade because $\beta$ is additive. These choices can be made over $\mathbf Q_3$: take the sign projectors on classes and use restriction and norm, since the degree to $K$ is two. Given the local Kummer class, choose a representative with the specified lower cochains by changing the division by a coboundary, and lift the cochain through the actual Kummer tower.

The two plane towers now agree modulo $\lambda^2$ and the threefold middle is divisible by $\lambda$. Thus by the graph lattice and saturation at the end of scalarassembly.tex they give a local fivefold Kummer tower. Its residual mark agrees with the required one modulo the bottom. The difference is a cocycle into the **trivial residual bottom plane** by aone:action. Over $\mathbf Q_3$ each of its two entries is therefore an additive character in the entire space just identified. Add $\lambda^2$ times pure first Kummers in the threefold plane to cancel the two discrepancies, using the invertibility of $G$. This preserves both lower letters and gives the literal comparison of aone:compare. No third-letter transfer theorem for nearby Picard curves is required.

Restricting the result gives actual comparisons at either field $H$ and the intermediate fields. Because $\beta$ is proportional to $\alpha$, aone:cyclicchange preserves the old fourth test at fixed completion. The local third summand for a pure $g$ trial over $y=Z=0$ is zero. More generally, if its second letter is corrected by a locally Kummer $\lambda(\nu,f\delta)$, the resulting third $g$ coordinate pairs trivially with $\beta$. Pair a lift of the correcting first row against the pure two-letter $g\beta$ lift and use local isotropy at order one, as in C15/wild.md. The correction has zero first $g$ coordinate and the action on $g$ is decoupled through first order.

## 4. Other zero comparisons and limitations

If $\alpha=\beta=0$ the zero comparison is available. At pole depth greater than three both original pairs are isolated, so the pure plane $FD_H$ occurs by the isolated calculation of scalarplane:one. Since $D_H$ is Lagrangian, the whole first condition splits off precisely these plane directions by isotropy. At two deep integral pairs of either orientation with zero gap classes, take $C=0$. Both internal and external first spaces are then $D_H$, as in scalarkummer:ramified and C15/wild.md. At a single isolated pair with integral $x,y$ and $v(s)>0$, the estimates $v(x-1/2),v(y-1/2)\ge5$ follow directly from $u\equiv1\bmod\lambda^3$. Over $K$, the first-space proof of C14/isolated.md §2 at $\tau=\rho$ gives $V^3$ independently of $\beta$, using an arbitrary generator of $U$ for those point rows. This yields full plane and no projected input. Replacing an $H=K(i)$ factor by two $K$ factors here uses the degree-schedule freedom specified in C14/isolated.md §5. At $\beta=0$ only the constant primitive of the fourth sum is relevant, and its restriction scales by degree.

In the paired branch of C14/paired-graph.md §4, where the fourth test is not required, $\alpha=0,\beta\ne0$ at three is also straightforward under the local inputs here. For the two deep integral pairs take $C=0$, giving $D_H^3$, and use the first middle $e\beta$ as above, with both scalar axes zero. In the isolated case use C14/isolated.md. For the no-exceptional branch with nonzero $\beta$ on the internal $g$ direction, §§5–8 below show how to change to the zero coefficient while preserving the fourth value and avoiding any $f$-defect.

The no-defect choices here concern the first spaces in the specified local models. The degree and index schedule, compatibility with the other prescribed old tests, common global twist, prime and finiteness hypotheses, and final graph realization are separate requirements.

## 5. Removing the depth-six internal defect over $K$

Assume $\alpha=0,\ \beta\ne0$, with $g$ internal at depth six. Thus $u\equiv1\bmod\lambda^3,\ v(s+1)=4$ in §1. Assume the signed graph, actual old local Kummer towers, and scalar membership of $\beta$, as for the fourth test of C15/positive.md. Write $D=\mathscr D_K(C), D'=\mathscr D_K(-C)$. The coefficient is a unit since its class pairs trivially with $\beta\in U$. Use C15/wild.md, last section, for the first condition $eD\oplus gD\oplus fD'$ and the pure two-letter lifts on $g$. The only $C$ with $D\ne D'$ over $K$ are $C=\pm U_0$, where $U_0=[1+3\lambda]$ generates $U$. For these, $D\cap D'=U$. This is the scalar enumeration of scalarplane:one, checked also in border.py.

**Claim.** For these two exceptional coefficient classes the scalar may be replaced by $C=0$, preserving the fourth test on $\beta$ and giving a comparison with $y=Y=Z=W=0$, $N_\beta=0$, and no first-plane defect. This claim concerns the value of aone:four, not all possible higher pairings. The case $C=0$ argument by unramified cubic restriction below was also obtained independently by C15.

First, $\psi=0$ locally. Indeed $[3(s+1)]=[1+s^3]=[1+u^3]=[2]$, because $x$ is a cube and $(s^2-s+1)/3$ is one to depth at least four. The remaining factor in $\psi$ has class $[4]$, since replacing $s$ by $-1$ there does not change its class and
$$
                  (u+1)^2-4(u^2-u+1)=-3(u-1)^2.
$$
This gives $[8]=0$. The statement is unchanged on a shear of the allowed signed frame. Indeed $\rho=0$ and $b=0$ here. For the latter, at $C=0$ the threefold first Kummer is $D_K^3$ for $D_K=\mathscr D_K(0)$, and the first digit vanishes on all three axes. Thus $g/\lambda^2$ is rational and its first Kummer has middle $b$, lying in $D_K$. This space is entirely additive and $b$ odd, hence zero.

### 5.1. Absorbing $Y$

For a scalar first $z\in D$, take its pure two-letter lift on $g$, with the same two scalar letters, and extend both to three letters by actual local Kummers. Denote the third threefold minus scalar $g$ entry by $c(z)$. It is a character by the scalar first block on $g$ and $D_{gg}=0$ of aone:action. For any two such first rows $z,z'$, pairing the local lifts and subtracting the scalar pairing gives
$$
   \operatorname{inv}_K\big(z\cup c(z')+c(z)\cup z'\big)=0 .
$$
This uses the coefficient of $\lambda^2$ and the same metric factor throughout. Through order one the $g$ block is scalar and decoupled, and the diagonal agrees also at order two. The pure first two letters remove all off-axis terms.

When $C=\pm U_0$, its torsion digit $\tau$ is a nonzero multiple of $\beta$. For $z'=\tau$ use the Kummer of $g/\lambda$ on the threefold and the scalar divided kernel on $g$. The second discrepancy is $f$ times a fixed unit times $\beta$, since $b=0$. Remove it by $\lambda$ times an actual first Kummer on $f\beta$, allowed by $\beta\in D'$. The third $g$ discrepancy is now $\psi$ minus a fixed multiple of the second $g$ entry of that lift of $f\beta$. This second entry annihilates $D$: pair its lift with a pure two-letter $g z$ for each $z\in D$ at order one. Hence $c(\tau)$ annihilates $D$, as $\psi=0$. The previous identity proves
$$
                   \operatorname{inv}_K(\beta\cup c(z))=0
                           \qquad(z\in D).                         \tag{2}
$$

In an old comparison with $\alpha=0$, division on the scalar shows $Y+\lambda W$ is an actual scalar two-letter Kummer. Add $\lambda$ times its pure $g$ trial on the threefold and the identical scalar adjustment, in the sign cancelling $Y,W$. This preserves the first graph mark. In the fourth test its change pairs $x_\beta$ with a residual Kummer whose top is $gY$ and bottom $g$ is a unit times $c(Y)$. The action on that top adds nothing to the bottom $g$, since $D_{gg}=0$. Thus the change is zero by (2) and scalar isotropy of $\beta,Y$. We may take $Y=W=0$. Also $y\in D\cap D'=U$: division in the threefold makes $(\beta,fy-gY)$ a first Kummer, and $y\in D$ on the scalar side.

### 5.2. Comparing the two coefficients

At $C=0$, take the comparison with $y=Y=Z=W=0$ obtained from a pure middle $e\beta$ with both second plane entries zero, as in the reflection argument of C15/wild.md. Alternatively the construction over $\mathbf Q_3$ in §3 applies, starting at $\lambda e\beta$. The third test over the zero trial vanishes, as it does for the corrections specified in §3.

Let $F/K$ be the unramified cubic. Under restriction to $F$, both old and new coefficients are trivial in cube classes. In both comparisons the first two threefold and scalar letters are **zero as cochains** on $G_F$, because $\beta,y$ are unramified and $Y=0$. Divide both actual Kummer towers by $\lambda^2$ there. This is justified by the point Kummer exact sequence and division by a rational point after the lower Kummer vanishes; the prescribed representative follows by the same choice of division. The resulting first plane letters agree by aone:compare. The second $g$-difference is a fixed unit times $X_{v,d_g}|_{G_F}$, where $X_v$ is the second graph letter in aone:four.

This difference is a **unit class over $F$**. Pair the divided towers with a pure two-letter $g$-trial over a generator of the unramified line of $F$, using the corresponding scalar trial. Subtracting at order one leaves just the pairing of the stated difference against that generator. Indeed the first actions on $g$ agree, the first letters on $g$ agree and the testing trial has no second off-axis entries. Local isotropy gives zero. Here the unramified line of $F$ is a new line, not the restriction of $U$. To see that the trial used exists, the internal-disk construction of C15/wild.md applies over $F$ at coefficient zero: the external cross terms still have depth at least six, their contributions on inertia are unchanged by the same estimates, and all three first spaces are $\mathscr D_F(0)$. This scalar space consists of units by the scalar point equation and is Lagrangian, hence contains the last-unit line. In particular any extra frame terms proportional to the testing first class can be removed from all axes. No assertion that $\mathscr D_F(0)$ is entirely additive is used.

Finally use the edge computation in aone:unramchange. That lemma's proof needs only the components of the inertia difference actually paired against $x_\beta$ after Frobenius transport. Here the first action on the plane is specified by $\alpha=0$ in aone:action. The two top components of the difference are zero on inertia, its middle does not pair with $x_\beta$, and the only remaining entry is its bottom $g$. The previous paragraph makes this a difference of unit Kummers on inertia over the unramified extension. Its edge is zero, proving the claim.

If the original completion $H=K(i)$ has $C$ restricted from $\pm U_0$ over $K$, first obtain a marked tower over $K$ by normalized trace, since the coefficient and residual mark descend and the extension has degree two. Correct its representative by a coboundary to give the literal residual mark. The previous argument over $K$ shows that $x_\beta$ annihilates **every first graph Kummer** there: adding $\lambda$ times any such tower to the chosen one preserves the residual mark and both towers give the same fourth value. Consequently $x_\beta|_H$ annihilates every first graph Kummer over $H$, by the projection formula and compatibility of norm with Kummer. The old $H$-tower and the restriction of the chosen $K$-tower have the same literal first mark, so their difference is $\lambda$ times a Kummer over $H$, and their fourth values agree. Now apply the $K$ replacement and restrict; the comparison of fourth values scales by the degree. This handles these two coefficients over $H$ without assuming $D\cap D'=U$ there. A general coefficient over $H$ not restricted from $K$ is not asserted by this argument.

## 6. A descent test for unit coefficients over $H=K(i)$

Continue in the depth-six internal-$g$ case of §5. Let $F/H$ be the unramified cubic. For a unit coefficient $C$, write $D_H(C)$ for its scalar first space, $D=D_H(C)$ and $D'=D_H(-C)$. The pure $g$ construction of C15/wild.md applies over both fields. In particular its proof for unit coefficients uses only that both inner axes have the same scalar coefficient, the cross terms change to the requisite depth, and the last-unit line lies in both scalar first spaces. The averaging which removes a possible constant first-to-second off-axis term uses the involution negating $\lambda$ and conjugating the twist. It extends over the unramified field while fixing its residue-field lift. Equivalently this averaging may be done on the two conjugate twists before returning to the chosen coefficient.

Here is a sufficient condition to dispense entirely with the old $f$-defect:
$$
 \begin{split}
        \operatorname{res}^{-1}D_F(C)&=D,\\
        \operatorname{res}^{-1}D_F(-C)&\subseteq D+D'.
 \end{split}                                                       \tag{3}
$$
The preimages are in $H^\times/H^{\times3}$. Under (3), the fixed testing cocycle $x_\beta$ is itself a first graph Kummer over $H$. Indeed start with scalar $-g\beta$ and its pure $g$ threefold lift agreeing through two letters. This gives a graph Kummer with top $-g\beta$ and zero middle. Its difference from $x_\beta$ is a bottom character, say $f a_f+g a_g$. Upon restriction to $F$, $\beta$ and $x_\beta$ vanish as cochains. Divide both towers by $\lambda$ over $F$, obtaining the same first plane on $g$, with zero middle. Compare the second letters with the pure $g$ scalar-matched two-letter trial over this first row. Differences of lifts with the same first cochain are first Kummers, so
$$
                   a_g|_F\in D_F(C),\qquad
                   a_f|_F\in D_F(-C).
$$
The comparison of first planes here is literal, with the same scalar second letter used for the trial. The two entries are read up to the fixed diagonal metric units. Now (3) permits correcting both bottom characters by $\lambda^2$ times first rows on the threefold and scalar planes. This proves the claim.

It follows that **all** actual Kummer comparisons with the specified residual mark have the same fourth value at this coefficient: their difference is $\lambda$ times an actual Kummer, pairing trivially with $x_\beta$. Take the reflection comparison with $y=Y=Z=W=0$ of C15/wild.md. Its third test vanishes. The proof of §5.2 works verbatim for this comparison to pass to $C=0$. The coefficient over $F$ need not have become trivial: for the unit test it suffices that the pure $g$ lifts over the new unramified line are available at the restricted coefficient. Thus (3) yields a no-defect replacement preserving the old fourth value.

### 6.1. All classes with nonzero first unit digit

Normalize the coefficient by a Teichmüller unit so that it has form $1+\lambda c_1+O(\lambda^2)$. Teichmüller units are cubes. Over any of these unramified fields $B/K$ of residue degree $d$, write $k_B$ for the residue field. Scalar first classes are units: for $z^3=c\,w(w-1)$ the valuation of $w$ is zero modulo three, including at poles, and the elliptic first group is generated by such evaluations. The scalar first group is Lagrangian of dimension $d+1$, as in scalarplane:one, also by the local index for $\lambda$ and the first kernel. Hence it contains the unramified line.

If $\bar c_1\ne0$, projection to the first unit digit maps $D_B(C)$ onto $k_B$, with kernel the unramified line. To prove surjectivity for $d\ge2$, for each $a\notin\{0,1,-1\}$ solve $c\,w(w-1)=\widetilde{a(a-1)}$ with residue $a$, using Teichmüller lifts on the right. The derivative is a unit. The leading digit of $w/\widetilde a$ is
$$
                      -\bar c_1\,(a-1)/(2a-1).
$$
Here differences between Teichmüller lifts of residue sums and the corresponding sums of lifts are divisible by three. The displayed digits have cardinality $|k_B|-3>|k_B|/3$, so span the whole field over $\mathbf F_3$. For $d=1$ the torsion class already suffices. The kernel follows by dimension.

Apply this also to $-C$, i.e. the reciprocal coefficient. If a base class restricts to $D_F(C)$, subtract a member of $D_H(C)$ with the same first unit digit. The resulting class has depth at least two and restricts to the last-unit line over $F$. Its second unit digit must already be zero over $H$, since restriction is injective on the second residue grade. It therefore belongs to the last-unit line of $H$, contained in $D_H(C)$. This proves both equalities in (3), the second with $D'$ alone. Thus every coefficient with nonzero first unit digit, including a coefficient without an initial signed descent, is covered by this argument.

### 6.2. Classes with no first digit in the scalar space

For an independent check on part of the complementary case suppose $C$ is represented by $1+\lambda^2 c_2+O(\lambda^3)$. The possible nonzero first digits of $D_B(C)$ span the root line of
$$
                              t^2=1+\bar c_2.
$$
A noncritical unit residue gives first digit zero by the derivative calculation of §6.1. A point approaching zero, one or infinity contributes only the coefficient and last-unit classes by its scalar equation. At the critical residue write $w=-1+\lambda t$, with first digit $-t$. Then $-c\,w(w-1)$ has second unit digit $1+\bar c_2-t^2$, which must vanish for a cube. Conversely a nonzero root lifts by the unit derivative of $(-c\,w(w-1)-1)/\lambda^2$ in $t$. This proves the assertion.

If $1+\bar c_2$ has no nonzero square root in $k_H$, the same holds in $k_F$ by odd degree. In both fields the scalar space is then the whole depth-two subspace by dimension. For $-C$ the root line, whether nonzero or zero, is likewise unchanged under the residue extension. Consequently (3) holds: the first equality uses injectivity on the first digit, and for the second subtract a member of $D'$ with the same first digit and use that $D$ contains the whole depth-two subspace. This argument also works over $K$ with its unramified cubic. In particular it handles the coefficients over $K$ represented by $4^{\pm1}(1+3\lambda)^j$, since $1+\bar c_2$ is then zero or a nonsquare over $\mathbf F_3$.

This descent check alone does not settle all remaining active root lines. For complementary signed coefficients over $K(i)$ see C15/internal.md, when using its hypotheses. The proof of §5 covers the two exceptional unramified coefficients over $K$ even though (3) was not established for those coefficients.

## 7. A uniform version for the internal $g$-axis

Here is a simplification completing the remaining coefficient cases of §6. This uses C15's observation to restrict once, then use norms from a second unramified cubic. The norm identity below follows directly from the scalar depth-one calculation. This gives a separate proof that the old fourth value can be preserved with **no first-plane defect**, even for arbitrary unit coefficients over $K$ and $K(i)$. It assumes the pure two-letter inner-$g$ comparison of C15/wild.md over unramified extensions as in §6, and the signed comparison equivariance used in C15/internal.md. The ordinary graph alternative of C14/ordinary.md §5 does not need this strengthening.

Suppose $C$ has zero first unit digit, since §6.1 applies otherwise. For any unramified field $B/K$ under consideration put $V_B=B^\times/B^{\times3}$, $D_B=\mathscr D_B(C)$, $D'_B=\mathscr D_B(-C)$ and let $U_{2,B}$ denote the entire second-unit subspace. This is a Lagrangian, for instance $U_{2,B}=\mathscr D_B(4)$ by §6.2 since $1+\bar c_2=0$ for the coefficient $4=1-\lambda^2$. Write $U_B$ for the last-unit line.

### 7.1. A norm consequence of the first-digit computation

If $B'/B$ is unramified cubic then
$$
                  D_B\cap U_{2,B}\ \subseteq\ N_{B'/B}D_{B'}.      \tag{4}
$$
In fact §6.2 gives exactly the same first-digit subspace for $D_{B'}$ and $D_B$, since a quadratic equation does not gain a root over a cubic residue extension. Thus
$$
       \operatorname{res}^{-1}D_{B'}\subseteq D_B+U_{2,B}.
$$
There is no new valuation kernel under restriction here. By the local projection formula and the Lagrangian property,
$$
    (N_{B'/B}D_{B'})^\perp=\operatorname{res}^{-1}D_{B'}.
$$
Taking perpendiculars proves (4).

### 7.2. No charge from a third $g$-difference

For $z\in D_B$ let $c_B(z)\in V_B/D_B$ be the third $g$-difference of a pure matched two-letter trial, as in §5.1, with common scalar and threefold coordinates. It is well-defined and linear: a change of the common scalar second letter is an element of $D_B$ and can be made on both sides by adding $\lambda$ times a matched pure two-letter trial. The remaining differences are first rows at order two and their $g$-coordinates belong to $D_B$. Use exact cochain matches through two letters as in aone:compare. The assignment respects restriction. It also respects norm on inputs from an extension, modulo $D_B$. To see this corestrict the two matched trials using the same coset representatives and actual continuations. The normalized first column from $g$ is zero. Hence the two first letters remain matched on $g$ with no off-axis terms, and so do the second letters. The third $g$-difference transfers by ordinary corestriction: the action on the first two pure letters can only add a discrepancy in that coordinate from the normalized second $g,g$-digit, and this is zero. This is the transfer argument in C15/internal.md §2.

Let $H=K$ or $K(i)$, $F/H$ the unramified cubic, and $F'/F$ a further unramified cubic. Over $F$ the coefficient $C$ is fixed under the involution negating $\lambda$ and fixing the maximal unramified subfield over $\mathbf Q_3$. Indeed it can be written $1+\lambda^2\widetilde c_2$ times a last-unit class over $H$, and the last-unit class dies on restriction. Choose the invariant representative over $F$. The common scaling to this representative preserves the third $g$-difference modulo the first space: the common deck change has identical action on the lower matched letters. Decompose $z|_F=z^++z^-$ in cube coordinates under this involution. Both terms belong to $D_F$, by invariance of the scalar condition.

For $z^+$ its first unit digit vanishes, since the involution negates that digit. Hence (4) gives $z^+\in N_{F'/F}D_{F'}$. By the transfer just proved, $c_F(z^+)$ pairs trivially with $U_F$, since $U_F$ restricts to zero on $F'$. For $z^-$, $c_F(z^-)$ is anti-invariant modulo $D_F$ in cube coordinates. Indeed the signed $g$-axis and scalar have identical first signs, and the difference at the third letter has two further powers of $\lambda$, giving the same sign. Conjugating a common pure trial has the same lower form, and any order-two frame change proportional to $z^-$ lies in $D_F$. This is also the sign argument of C15/internal.md. An anti-invariant class modulo units has zero valuation since the involution preserves valuation. It follows that $c_F(z^-)$ also consists of unit classes.

Restriction to $F$ preserves valuation. Consequently $c_H(z)$ is a unit for every $z\in D_H$, and the pairing identity of §5.1 proves
$$
                 c_H(\beta)=0\quad\text{in }V_H/D_H              \tag{5}
$$
because $\beta$ is unramified and $D_H$ is Lagrangian. No division of a Brauer invariant by three has occurred.

### 7.3. The remaining bottom coordinate

Suppose $D_H\ne D'_H$. Then $U_{2,H}\subseteq D_H+D'_H$. Indeed the common intersection $D_H\cap D'_H$ must have zero first unit digit. A nonzero common digit would be in the same root line of §6.2 for $1+\bar c_2$ and $1-\bar c_2$. The two first-digit images are then the same one-dimensional line. Both intersections with $U_{2,H}$ are the annihilator in $U_{2,H}$ of this line, since $U_{2,H}$ and the two first spaces are Lagrangian. A common element outside $U_{2,H}$ would make the two full spaces equal. This contradiction proves $D_H\cap D'_H\subseteq U_{2,H}$, and taking perpendiculars gives the claim.

Use the candidate for $x_\beta$ from §6. The difference on the bottom $g$-coordinate belongs to $D_H$ by (5), the extra prescribed term being a multiple of $\beta$ itself. The $f$-difference restricts to $D'_F$ by the same division argument as in §6. Thus it belongs to $D'_H+U_{2,H}$, by equality of the first-digit images under odd unramified extension. This lies in $D_H+D'_H$, as required. Correcting the two coordinates proves $x_\beta$ is a first graph Kummer. The last paragraph before §6.1 now gives the claimed replacement. If $D_H=D'_H$ with zero first-digit image, (3) already applies. If $D_H=D'_H$ with nonzero first-digit image, equality of the two root lines forces $\bar c_2=0$, so $C$ is a last-unit class. For $H=K,K(i)$ these are restrictions from $K$. Nonzero last-unit classes give distinct scalar spaces already over $K$, and equality over the quadratic extension would imply equality there by norm and restriction. The zero class already has the desired comparison; $x_\beta$ is a graph Kummer there by the pure two-letter trial over $-g\beta$ and the same full additive bottom correction over $\mathbf Q_3$ as in §3.

This proves the uniform no-defect replacement under the stated local hypotheses. The separate proof of §5 over the smaller local field and the finite signed enumeration of C15/internal.md are useful checks on the order of the restriction and norm operations.

## 8. Check on the local comparison under unramified extension

Here are details of the input from the last section of C15/wild.md used in §§5–7. They also dispense with reflection in the internal case. Let $B/K$ be any of the finite unramified fields used above. The hypotheses are that the internal gaps have depth at least six, all finite differences are cubes in $K$, and the signed graph and scalar use the same first digit. Write $D_B=\mathscr D_B(C)$, $D'_B=\mathscr D_B(-C)$ for a unit coefficient $C$. Both contain the last-unit line of $B$, as in §6.1. The label order is $x,y,0,1$, with $x$ close to $0$ and $y$ close to $1$. The internal axes $e+g,e-g$ are the individual differences on the two pairs. The outer axis is $f$.

For either internal pair $t_i,t_j$, set $T=t_i+(t_j-t_i)w$ with $w$ integral. The remaining two factors are their constant values modulo cubes, with ratios one to depth at least six. The scalar equation $z^3=cw(w-1)$ therefore gives points in the disk, since the squared gap and both external constants are cubes. Here the Picard coefficient equals $c$ up to a cube, by the vanishing gap classes. Differences in this disk generate exactly the first scalar space on that internal axis. This is the integral evaluation argument of scalarplane:one, using the two limiting branches for the coefficient and $w\mapsto1/w$ for poles. On the outer axis use $T=1/u$ for integral $u$ with $1-u$ a unit, away from $0,1$. The linear factors on each pair now agree modulo cubes. The equation is
$$
                    [u]+[1-u]=C,
$$
and the projected evaluation is a nonzero multiple of $[1-u]$ on $f$. This and $C$ generate $D'_B$: interchange $u,1-u$ and invert for poles. The class $fC$ itself is obtained by dividing the first kernel vector on $f$, since the normalized first action is zero. This proves the lower bound $eD_B\oplus gD_B\oplus fD'_B$, and equality follows from first-level local duality and the dimensions. In particular there is no need to identify an evaluation with a perturbed point at relative depth three.

For the internal axes fix constant roots coherently, choosing the roots of the two cross differences from a fixed external label to agree relatively to depth at least four. This is possible simultaneously since every cross difference is $1$ or $-1$ to depth at least six. In the disk choose the two internal roots by multiplying the corresponding elliptic roots by the same chosen gap root. Choose external roots close to their constant values. The product determines the rational Picard cover coordinate because the two internal roots times $\sqrt[3]c$ already have rational product; constants can be absorbed in the choice of the Picard coefficient root. These choices of *constant* roots do not depend on the twist, after identifying the simultaneous twists geometrically as in alocal:transport.

In scalarkummer:coord, the internal ordered terms are exactly the two elliptic terms. Their sum together with the two square terms is constant on the disk by the two-label identity in alocal:beta, since the sum of the two first characters is fixed. For a cross term with the external index first, $\xi$ is one to depth at least four and the exponent in the multiplier is zero. Thus the fractional linear ratio changes from its value at one by a relative unit of depth at least three, a cube over the maximal unramified extension by the separable last-unit equation. The reverse term is constant on inertia by the same two-label identity, since the external first character is zero. For the external ordered pair, both variables have negative depth and change relatively to depth at least four. The fractional linear ratio changes relatively to depth greater than three and the multipliers to depth greater than one, as in alocal:deep. Hence these terms also agree on inertia. The arguments use the same depths for every $B$; unramified extension does not alter $v(\lambda)=1$. After projecting off constants the two second coordinates on the disk thus agree on inertia with the scalar second coordinate on the internal axis. The deck normalization of scalarkummer:cochains is identical in both dimensions. The discrepancy is a character because the first action is scalar, hence lies in the last-unit line on each axis.

After passage to the chosen signed orthogonal frame the only additional terms at the second letter are linear combinations of first letters, with fixed coefficients independent of $C$. Combining the two internal axes gives the desired pure $g$ trial modulo first rows, except possibly a term $kz$ on $f$ for first input $gz$. To check that term, define $S_C(z)$ modulo $D'_B$ as the second $f$-coordinate above $gz$. Two lifts differ there by $D'_B$, and the computation just made gives $S_C(z)=kz\bmod D'_B$. Under the involution $\iota$ fixing the unramified coefficient field of $B$ and negating $\lambda$, the signed $f,g$ axes have the same first sign, while their second signs are reversed. Thus
$$
                S_{\iota C}(\iota z)=-\iota S_C(z)
                        \pmod {D'_B(\iota C)} .
$$
This compares the two conjugate twists and does not require $C$ itself fixed. A common coefficient-root change adds only a scalar diagonal term on the first letters, hence no $f$-term above $gz$. The same $k$ for the two twists gives $2kz\in D'_B$, proving the required vanishing. Subtracting $\lambda$ times first rows now gives the literal pure trial with any specified scalar second letter.

For $e\beta$ no conjugation is needed. The same disk combination puts all second plane errors in the unramified line, including any frame terms since $\beta$ is unramified. They can therefore be removed on both plane axes. Multiplying this lift by $\lambda$ gives the marked comparison with zero scalar letters directly at every unit coefficient in the internal case. This justifies the input to §6 without making any assertion about the symmetric transport of higher letters.
