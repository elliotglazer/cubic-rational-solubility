# C06 AD. Scalar preparations after fixing the first norm

This note concerns the approach of [C07/affine.md](../C07/affine.md), first for independent $u,U$ with $U=[-9]$, $v_3(u)=2\bmod3$ and ramified $w_3$. It uses $u=U+j[4]$ at three with $j\in\{0,1,2\}$. The ordinary $\gamma$ is fixed, independent of $w$, with old $r$ places where $u=w=-U\ne0$ is unramified, $c$ is ramified and $M_0=T=\pm c$, as in [C27/fixedbranch.md](../C27/fixedbranch.md). Include the usual opposite copies or triples for the local ray sums. Require the non-three old actual point and lower data, including their simultaneous approximation across the first-norm family. Write $\mu=[-2H/3]$ and $y=\gamma-w$.

The results below concern the dimensions, the available auxiliary cuts, and the positions of the signs for a fixed finite family of first-norm labels. In particular they use the common three-adic data being investigated by C07, including any higher local comparison needed to synchronize them. They do **not** give the analytic rank selection at moving primes, the mixed or lower variation, or a resolution of all the local approximation requirements.

## 1. Indices and a distinguished inert prime

Take $r\ge1$ fixed inert primes ramifying $H$ and one terminal inert prime of $P$, with $w=\gamma=0$ at each. Normally $r=3$. Use a single further fixed inert prime of type $G$. The description here leaves out the remaining inert and split factors of $G$, and any switches intended to adjust for their number. All unspecified bad finite places outside three are assumed split or to make zero contribution to the sign-minus-ordinary indices. The fixed additional places may be chosen of absolute degree one with distinct residue characteristics, away from three.

Take one rational completion above three with $c=\gamma=0$, $d_X(\mu)=1$ and write $(a,b)=(d_X(M_0),d_X(T))$ there. For example take the nonzero class of valuation two in the annihilator of $w$ at this rational completion. In the table of C07 §4.1 its ordinary group is the line of $w$. Here the ordinary elliptic group has no rational three-torsion since the quadratic character is nontrivial and the extension class $\mu$ is nonzero. Its three-adic part is a free rank-one module. A point with the nontrivial ordinary first class is a generator since $[3]$ factors through the relevant isogeny. Thus for every member of the family its integer multiples congruent to one modulo three can approximate any specified point having that same first class. This use of the three-adic multiplier concerns just **one** place. With $H=P=h$ in the local normalization of C07, take the opposite parameter $b'$ very close to $-a'$ for the selected $a'$ on the first curve. Then $M=[a'+b']$ can be prescribed. Indeed the two points are on the same smooth affine branch after reflection and $a'$ has open local image at a nonflex. Choose the other three-adic data stable under the multipliers used here, or impose compatible congruences.

The other nonsplit completions are cubics
$$
 F_s=\mathbf Q_3(\pi_s),\qquad \pi_s^3=3(1+s\pi_s),\qquad s=-1,0,1.
$$
Use $c=\gamma=0$ and the following **input table**. The two nonzero $s$ rows use C07's new local calculations. The $s=0$ rows use [C08/mwlocal.md](../C08/mwlocal.md). The entries are dimensions over $\mathbf F_3$.

| place and choice | $d_X(e)$ | $d_X(\mu)$ | $d_X(M_0)$ | $d_X(T)$ |
|---|---:|---:|---:|---:|
| rational | 0 | 1 | $a$ | $b$ |
| $F_{-1}$ | 1 | 1 | 2 | 1 |
| $F_{+1}$ | 1 | 1 | 1 | 2 |
| $F_0$, $\mu=0$, $j\ne2$ | 2 | 2 | 1 | 1 |
| $F_0$, $\mu=-[4]$ | 2 | 1 | 1 | $1+1_{j=1}$ |

For the last entry $M=[4]$ and $U=0$ at $F_0$. Thus when $j=1$ the row still gives local data with $T=0$ and the dimension two of $X(0)$. Let $B$ be the intended even upper bound for the number of further inert $G$ factors. Let $L$ be the number of $F_0$ copies using $\mu=-[4]$, and put $\tau=L\,1_{j=1}$. Use the counts
$$
 n_+=B+a+2r,\qquad n_-=B+b+2r+\tau,\qquad
 n_0=2B+a+b+2r+1+\tau.                                   \tag{AD1}
$$
For $j\ne2$ take $L=1$, and for $j=2$ take $L=n_0$ (then $\tau=0$). In particular $L\ge1$. The total degree is $1+3(2n_0+2r-1)$, even and prime to three. Further neutral split completions of degree divisible by six do not alter this calculation, provided their conditions really have zero index contributions on all the pairs.

Include $L$ other inert sites with $w=\gamma=0$ at which $H$ and $P$ have the same positive valuation $s\not\equiv0\bmod3$ and $G$ has valuation $s+3$. All units are cubes there. Thus $c=M=0$ and the only index contribution is $+1$ for $\mu$. Use one of these as $\mathfrak h$ of C07 §4. The entire pure sign group is automatically zero at that site by the good unramified condition and inertness. These local profiles are available in the fixed-$H$ construction. Prescribe a ramified $\mu$ there initially. The nonsplit ordinary target curve has no rational three-torsion by the same kernel and extension argument as at the rational completion. Multiples of any of the global non-torsion points with multiplier congruent to one modulo three can therefore approach the origin and fill an open formal subgroup as in C07 §3. The three translated preimages of the origin are the roots of $H$ since $y=0$. After normalizing the coefficients to trivial unit classes, take a common sufficiently close direction of $t$ with $H$ of valuation $s$ in its prescribed class, allowing $s$ arbitrarily large. Choose $v$ so $G$ has order $s+3$ by approximation to its simple scalar root. Since $G=\operatorname{Re}(A)P+\operatorname{Re}(A')H$ with unit real parts, $P$ has order $s$. Congruences on the separate rational prime multipliers may be combined as in C07. This argument establishes the primary local data. Any further lower comparisons of transported roots need their usual separate verification.

Using the constant $-1$ in the global sign-minus-ordinary index, the common scalar pair $e$ has index
$$
 -1+(n_0-n_+-n_--1)/2+r+1=0.
$$
The index of $\mu$ differs by $1-L$ from the three-adic dimensions and by $L-1$ from the extra inert sites and the skipped $P$ prime. Thus it too is zero. Right after the $r+1$ norm sites and before the fixed inert $G$, the indices of $0,T$ are respectively
$$
 a-1+2r-n_+=-B-1,\qquad b-1+2r-n_-+\tau=-B-1.
$$
The fixed inert $G$ raises both to $-B$. In particular the distinguished inert prime does not require an additional change on these axes.


If using [C07 §7](../C07/affine.md) for the extra local digit, include the rational place in $V$. Its local difference after that adjustment belongs to $3\lambda E(\mu)=9E(\mu)^\chi$ on the three-adic factor, since the nonzero ordinary boundary has dimension one and this factor is free of rank one. Further multipliers congruent to one modulo nine can approximate the **observed baseline** point at the rational place. Choose the opposite parameter there only after seeing this point. This permits the arbitrary $M$ just described without spending the common multiplier on an incompatible prior target.

## 2. The first scalar preparation

Use the local H data of §1 and the non-three old data in [C07 §6](../C07/affine.md). The ray sum with $w$ is necessary and is assumed. At the old $r$ site $y=\gamma-w$ is ramified and is not on the unramified line of $w$. Since it is a local ordinary boundary on $\mu$, the scalar line is $y$ there, excluding $w$ and excluding the sign character $U$. Its intersection with the sign span of $u,U$ allows at most $u+U$. At $F_{-1}$ this last class has nonzero grade one, whereas $X(\mu)=X(0)$ there has only grade four, by the table calculations for C07 §8. Indeed $[4]=0$ there and $U=[1-\pi_{-1}]$. Thus the intersection on the sign span is zero. The ordinary intersection with $\langle w,\gamma\rangle$ is exactly $\langle y\rangle$.

Take a private split place $q$ with $w=\gamma=u=U=0$. Give it the local line of a global sign class $\delta$ ramified simply at $q$ and zero at the critical earlier places. This is the usual generator of a split prime in a sufficiently small ray class, with the inverted sign conditions over $K$ imposed separately. Include $q$ among the old places. Prescribe $\mu_q$ on its nonzero line. This changes none of the preceding exclusions. Cut the scalar pair down to
$$
                       X_{\rm pre}=\langle\delta\rangle,\qquad
                       Y_{\rm pre}=\langle y\rangle .
$$
In detail, the index is zero. As long as either group is oversized, both are. A fresh split prime with zero prescribed readings on $w,\gamma,u,U,\delta$ can have a nonzero evaluation on each oversized part simultaneously, by the two exclusions and independence of ordinary and sign evaluations over $K$. Give $\mu$ a ramified line there. Opposite nonzero evaluations and reciprocity exclude any new inertia, and the rank drops by one on both sides. The new local $y$ is zero, so the local boundary and the old ray sum remain valid. At all these auxiliary sites the eventual first input may approach the scalar $H$ root.

The last split prime $h$ and the globalization of $\mu$ may now be taken as in C07 §6, with $\delta(h)\ne0$ and $w=\gamma=u=U=0$ there. The already specified three-division classes are retained at the critical sites. At the private $q$, at the cuts of $\mu$ and at $h$, choose first directions near the $H$ roots using C07 §3, keeping the prescribed ramified classes and using a unit second input with $P$ a unit. Then $G/P$ is a cube and $M=T=M_0=c$. Treat these common ramified lines as old data for all subsequent pairs. No additional $H$ ramification is needed for the following cuts.

## 3. What can be prescribed after $\mu$ is fixed

At a new good split prime, require $w=\gamma=0$ and $\mu$ nonzero unramified. Use primes of absolute degree one at pairwise distinct rational primes. By C07 §3 the first direction can be taken arbitrarily close to a common $H$ root, with prescribed sufficiently high precision, since all first labels coincide locally at the places selected before the Boolean changes. Keep $H$ of large positive valuation divisible by three. The following two profiles are then available.

* At a type $P$ place choose $P$ of smaller positive valuation prime to three and as close as needed to its root. Then $G/P$ is a cube, since the reduction of $A$ at the scalar root is a unit cube after the norm-one normalization. Here $M=c$ and its ramified line is arbitrary. With $u=0$ one has $T=c$ and $M_0=c+U$.
* At a type $G$ place take $G$ of greater valuation than $H$, so $P$ and $H$ have equal order and $H/P$ is a cube. Here $c=0$ and $M=[G]-[H]$ is arbitrary ramified by varying the leading digit and order at the simple $G$ root.

These choices refer to local **cube classes**, with the actual projective directions permitted to vary in small neighborhoods. Any changes of covering roots in a lower calculation must still be compared. The inert place $\mathfrak h$ guarantees that the sign condition $\mu\ne0$ is independent of the protected readings used in these cuts. In fact all sign classes in the old scalar or pure first groups vanish at $\mathfrak h$, as do $u,U$ and the auxiliaries below. Thus the linear span of the proposed zero readings on signs never contains $\mu$.

Here is the ordinary globalization used below. Prescribe the ordinary local characters at the old places $S$ and add just one fresh split prime $q$ of simple nonzero inertia. For an earlier sign class unramified off $S$, its value on this inertia contribution is determined by the negative of the sum of the prescribed local pairings. One chooses the sign evaluations at $q$ accordingly, on the *whole* earlier sign space. The desired ordinary character then exists by the localization argument of reverseupper (or the global duality sequence with the unramified conditions off $S\cup\{q\}$). The ordinary evaluations at $q$ may be set independently of these inverted sign conditions over $K$. In particular vanishing of $w,\gamma$ there is allowed. One cannot independently choose a sign evaluation already determined by this calculation. We will repeatedly use the resulting nonzero $\mu(q)$.

## 4. Ordinary columns and their norm readings

Denote the $r$ fixed inert $H$ sites by $h_1,\dots,h_r$. Initially give them the unramified conditions in the old scalar and lower calculations, likewise the further fixed inert $G$ site. Use the following lists of ordinary characters. A reading on $h_i$ means a local unramified ordinary character with the indicated Frobenius value.

1. For each $i$ give $\psi_i$ the reading $1$ at $h_i$, zero at every other earlier place, and one private split prime of inertia. At this prime $u=U=0$ by reciprocity, and $\mu\ne0$ by the simple ramification at $h_i$. Use type $P$ there with $c$ on the line of $\psi_i$. The character belongs to all three old ordinary groups.
2. For $\psi_0$ use a first private type $P$ place with $u=w=\gamma=0$ and $U,\mu$ both nonzero unramified. Such a place is available by independence of $u,U$ and the extra $\mathfrak h$ ramification of $\mu$. Give $\psi_0$ the ramified line of $M_0=c+U$ there. Globalize with zero restrictions at all earlier places including all $h_i$, and one final private split prime. The $u$ value there is zero, and $U,\mu$ are both nonzero, forced by reciprocity from the first place. Choose type $G$ there with $M_0$ on the ramified line of $\psi_0$. Then $\psi_0$ belongs to the omitted group and is excluded from both other scalar groups at its first private prime.
3. For $\eta$ use the same two-prime construction with **both** primes of type $G$, $u=w=\gamma=0$, $U,\mu\ne0$, setting $T$ on its line at both. Its earlier restrictions are zero. This puts it in the companion ordinary group alone. Any further commutator conditions needed for a nonzero companion pairing are not included in this assertion.
4. A common ordinary probe $F_l$ outside the branch may be made by the construction in item 1 with reading $1$ on $h_1$, but using a new type $G$ prime on its line, $u=U=0$. It lies in the omitted and companion groups and is excluded even from the first projection of the ordinary branch at this prime by good unramifiedness of the branch. Subtract $\psi_1$ to make all its $h_i$ readings zero. This does not affect the exclusion. Use as many such columns as specified in §5.

Keep all earlier protected ordinary characters zero at later private primes. The two-prime recipes in items 2 and 3 are important: a single prime with all earlier restrictions zero would force $U=0$ there. For item 1, if the raw $H$ valuations at the $h_i$ are not one, use their nonzero residues modulo three in the following product relation.

At the final inert $P$ prime the evaluations of these columns are forced by reciprocity with $c$. On the $r$ common columns the $P$ row is a linear combination of the $h_i$ rows. For $\psi_0$ the $h_i$ readings are zero, but the symbol with $c$ at the first private prime is nonzero since the lines $c$ and $c+U$ differ. Every other old symbol is zero. Thus the $P$ reading of $\psi_0$ is nonzero. Both $\eta$ and every corrected $F_l$ have zero $P$ reading, since all the old symbols and the $h_i$ readings vanish. The reading of $\gamma$ is zero by the norm-site assumptions. Consequently the ordinary norm ranks are exactly $r$ on $e,T$ and $r+1$ on $0$. This conclusion is conditional on the actual terminal norm factorization and the vanishing of $w,\gamma$ at its prime.


## 5. Separate sign columns for the moving split sites

Suppose $d\le n_--1$ sign columns are wanted on each of $0,T$, in addition to the torsion generated at the norm primes. One needs the omitted sign columns in the **pure sign branch** as well, for the second-coordinate lower restriction. The companion columns have no such requirement.

At $F_{-1}$ the construction of C07 §8 gives $M$ of grade two. Indeed the difference of the two displayed small branches divided by $\pm\pi_{-1}^3$ starts with $1-\pi_{-1}^2$ independently of the ramified rational label. Both $M_0=M+U$ and $T=M-U$ have grade one since $[4]=0$ here. They are independent: their sum has grade two while either of them has grade one. In particular $z=M_0$ is a unit class in $X_0\cap P_X$ outside both $X_T$ and $X_e$. Here $X_T$ is the line of $T$, $P_X$ is all units by [C27/wild_unit.md](../C27/wild_unit.md), and $X_e$ has only grade four. Across the $n_-$ copies choose $d$ independent vectors with components multiples of these $z$'s, subject to the single linear condition
$$
                         \sum_{v\mid3}\operatorname{inv}_v(z_v\cup w)=0.
$$
Use zero localizations at all other earlier places. The resulting subspace meets the product of the $X_T$ trivially, and likewise the product of the $X_e$.

For each such vector globalize a sign class $\delta_{0,i}$ with one new private split prime, after the ordinary construction in §4. Its prescribed localizations annihilate all earlier protected ordinary characters: the supplementary sum with $w$ was just imposed, and all the others vanish at the chosen cubics. The generator-ray argument therefore permits all those ordinary evaluations to vanish at the prime. Impose $u=U=0$, zero earlier private sign readings, and $\mu\ne0$ there. These are sign prescriptions independent of the ordinary rays over $K$, with the nonzero requirement permitted by $\mathfrak h$. Take a type $P$ profile with $c=T=M_0$ the local ramified class of $\delta_{0,i}$ up to sign. Write $\Delta_0$ for their span. Each belongs to the omitted and pure first sign groups. Their span has zero intersection with each of the other two scalar groups by the cubic localizations.

For the $d$ companion signs $\delta_{T,i}$ use generators zero at all earlier sites and ramifying at one new private split prime each. Set $u=w=\gamma=0$, $U,\mu\ne0$, all earlier protected readings zero, and take type $G$ with $T$ their ramified class. These belong to the companion group and their span $\Delta_T$ has zero intersection with either other sign group by the private sites. In particular no ramified change of the common scalar sign group is needed to supply these $2d$ tests.

With $\Psi=\langle\psi_1,\dots,\psi_r\rangle$ and $\mathcal F$ spanned by $B+d$ independent common probes of §4, the old targets before the norm and fixed inert $G$ slots are
$$
\begin{array}{c|c|c}
 & X &Y\\ \hline
 e&0&\Psi+\langle\gamma\rangle\\
 0&\Delta_0&\Psi+\langle\gamma,\psi_0\rangle+\mathcal F\\
 T&\Delta_T&\Psi+\langle\gamma,\eta\rangle+\mathcal F .
\end{array}                                                     \tag{AD2}
$$
The dimensions have exactly the indices of §1. Here and in §4 use the ordinary $\gamma$ only under the assumption that it qualifies for each of these scalar groups. At the non-three places where it is nonzero one needs this old input, as in the construction of the fixed independent character. At $r$ it holds since $\gamma$ is on the common ramified line.

To see that the scalar cuts can reach (AD2), put all the signs in the displayed targets and $u,U$ on the protected sign list, and all the displayed ordinary characters and $w$ on the ordinary list. At the $r$ place the line contains $\gamma$ but excludes $w$, which removes the $w$ coefficient from any qualifying ordinary combination. The separate private places in §4 then show that the intersections with the ordinary list are precisely the three targets. For signs, the first private place of $\psi_0$ has $u=0$, $U$ nonzero unramified, all three scalar lines ramified, and the new signs zero. This removes the $U$ coefficient from any qualifying combination. At $r$, $u$ is nonzero unramified, excluding its coefficient. At the private sites of $\Delta_T$ the other signs vanish, excluding any such coefficient on $0,e$. The $F_{-1}$ tests then give the remaining exclusions for $\Delta_0$.

Cut $e$ first by common type $P$ places with $w=\gamma=u=U=0$ and zero protected readings. Oversized groups on both sides admit simultaneous nonzero evaluations by these intersections, and $\mu\ne0$ is independent of those requirements by $\mathfrak h$. This cuts both dimensions by one without new inertia. Next use type $G$ places with the same zero requirements on protected readings to cut $0,T$ while preserving $e$. For each of the two signs of the duality there are at most two proper linear subspaces to avoid for the oversized groups. If one pair is already at target, the zero evaluations on it allow at most one forbidden slope for the ramified line, by the ordinary scalar cut argument of reverseupper. Thus the cuts terminate.

Now change the $r+1$ norm slots. No new ordinary inertia is permitted there and no sign evaluations are required. By §4 their ordinary ranks are $r,r+1,r$ and the new sign dimensions are bounded by the numbers of slots minus these ranks. The actual sign class $c$ supplies the new direction on $e,T$, by its ramification there. All earlier signs are zero there by inertness. Hence the pairs become
$$
\begin{array}{c|c|c}
e&\langle c\rangle&\langle\gamma\rangle\\
0&\Delta_0&\langle\gamma\rangle+\mathcal F\\
T&\Delta_T+\langle c\rangle&\langle\gamma,\eta\rangle+\mathcal F .
\end{array}                                                      \tag{AD3}
$$
This accounting concerns local conditions at the norm primes and the unramified conditions at the remaining $G$ slots. The class $c$ qualifies at those slots by the intended type $G$ profiles. All the $\Delta_0$ survive in the preterminal pure sign group. They vanish at $\mathfrak h$ as required in C07 §4.

Finally, the auxiliary Boolean $H$ changes of C07 §2 give the same scalar conclusions by [AA §5](schedule.md). Require the private primes to kill the protected signs and the full fixed pure sign list, $\mu$ nonzero there, and the inactive $c$ nonzero unramified. The local $P$ direction may be chosen accordingly. For a change use the corresponding $d_i$ and the transverse ramified line. Unchanged ordinary classes are automatically zero there by reciprocity with $d_i$, and the same test excludes new ordinary inertia. The earlier protected signs persist and index equality gives the same bounds. In applying C07 §7 also impose the extra zero readings there and keep its order of choices.

## 6. What the sign ranks at fresh $G$ do and do not imply

Suppose exactly $d$ fresh split $G$ sites change the scalar conditions to ramified ones, with unramified branch. If the evaluation of $\Delta_0$ there has rank $d$, then neither the omitted ordinary scalar classes nor any second-coordinate lower test acquire new inertia there. The latter assertion is worth detailing. In the notation of [Y](projection.md), an admissible pair has $(r_1,t)$ in the ordinary branch and $r_2-t$ in the omitted ordinary scalar group locally. Each $\delta\in\Delta_0$ lies in both the pure first sign branch and the omitted sign condition at every other prime, so it annihilates both $t$ and $r_2-t$ there. At other inert changes its restriction is zero. The reciprocal sum with $r_2$ consequently gives a homogeneous system in precisely the possible new inertia entries at those $d$ split primes, with evaluation matrix of rank $d$. All these entries vanish. First-coordinate inertia is already excluded there by the good branch. Similarly full rank of the separate $\Delta_T$ excludes new ordinary inertia on the companion. These signs may be different, so no common intersection with $X_T$ at the cubics is needed.

This sign calculation alone does not force the ordinary ranks at $G$, does not adjust the number of inert factors, and does not give an adaptive change of $d$ after observing the factors. At the fixed inert $G$ slot and at other fresh inert slots the ordinary condition on $0,T$ will be zero, while the lower second test may still be unramified. This distinction remains as in [AA §3](schedule.md). For the target of a global proof all those conditions and the lower functional must be handled simultaneously.


**Variant for the companion test.** In §4 item 3 one can replace the first private $G$ prime of $\eta$ by a private $P$ prime, still with $u=w=\gamma=0$, $U,\mu\ne0$, and $\eta$ on $T=c$. The second private prime remains type $G$ and excludes $\eta$ from both $e,0$. Its $\mu,U$ readings remain nonzero by the same two-prime reciprocity calculation. The new symbol with $c$ is still zero. Hence all the rank and cut assertions of §§4–6 persist in this variant. At the type $P$ prime a lower test with first coordinate zero requires its second coordinate on the $M_0=c+U$ line: the branch plane is spanned by $(c,0)$ and $(U,c)$ and thus has zero second coordinate when its first vanishes. Therefore $(0,\eta)$ is excluded there. This is the variant proposed by C07 for a companion comparison.


**Additional Frobenius condition for common probes.** Suppose $N$ is a fixed primitive with $dN=(u+U)\cup\gamma$ and its bad places are included among the old ones. At every private prime of a common $F_l$ and at the private prime of $\psi_1$ require $N=0$. These sites already have $u=U=\gamma=0$. Over $K$, take a commutator of elements whose respective readings on $(u+U,\gamma)$ are $(1,0)$ and $(0,1)$, possible by independence. Its reading on $N$ is a nonzero unit by the differential and its readings on all elementary sign and ordinary characters vanish. At these ordinary globalizations the other prescriptions are just these abelian readings and splitting in $K$. Multiplying a candidate Frobenius by a power of that commutator achieves the extra zero. The zero reading is independent of conjugacy when the two preceding entries vanish. Use distinct primes away from the ramification, as usual. All later primes at which $c$ ramifies are to have zero evaluation on the corrected $F_l$. This is part of the protected ordinary requirements on the subsequent auxiliary sites, the first-norm sites by correction, the final $P$ prime by reciprocity, and the Boolean sites by the $d_i$ reciprocity argument. At the fixed earlier ramification the raw probe and $\psi_1$ are both zero apart from the prescribed $h_1$ reading, which cancels. Thus the same corrected probes are suitable for the comparison proposed by C07.
