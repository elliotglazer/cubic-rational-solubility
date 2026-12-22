# C16 — What the lower comparison forces on the fivefold

Snapshot 8983a79. All source notes are in [notes](../../notes). This concerns the generic additive reflection at $v_3(a)=2$, with the true elliptic axes and sign normalization of `fano-additive-slopes.md` §1. I use local solubility and the marked-lattice hypotheses of that note. The statements below concern a single scalar twist at a time. The existence of a prescribed global lift, the perturbations preserving it, and any finiteness of Sha needed in the last steps are separate assumptions.

## 1. Projection and precision

Write $J' = E_1\times E_2\times C$ for the first neighbor and $Y=E_1^2\times E_2\times F$ for the second. Use $e_1=w/\lambda,e_2=w'/\lambda,Q=e_1+e_2+e,y=e-e_2\pmod Q$, $\beta_1=B/\lambda,t=\lambda b^*+\beta_1$. Here $w,w',B$ are orthogonal norm-three axes, $\bar\lambda=-\lambda$ and $\lambda^2=-3$. On $Y$ write $+$ for the additive first kernel and $-$ for its cyclotomic twist. The first positive digits relative to the common scalar $\tau$ are $0,-d,0,0,d$ on $e_1,e_2,\beta_1,t,e$, respectively. The normalization of $\eta$ in $J[\lambda]$ has zero $h$ and middle $d(b+b^*)+\theta y$.

Suppose $X_n$ is a Selmer lift on $J$ through length $n\ge2$ with literal first representative $\eta$. With $p_i$ the coefficient along $e_i$, put $s=p_1 X_n\bmod\lambda$. The projection table is
$$
\begin{array}{c|c|c}
\text{map}&\text{upper class}&\text{available length}\\ \hline
 B^\dagger &d\text{ on }E_1^-&n\\
 \lambda:J\to Y^\chi &d(t-\beta_1)\text{ on }F^-\times E_1^-&n\\
 -w^\dagger/\lambda &s\text{ on }E_1^+&n-1\\
 -(w')^\dagger/\lambda &s-\theta\text{ on }E_2^+&n-1 .
\end{array}
$$
In particular the $\ell$ of `fano-additive-slopes.md` §4 is $-s$ for the adjoint which is conjugate-linear in the axis. Dividing the last two entries is a shortening on this class, not an integral homomorphism on all of $J$.

Indeed the leading numerator belongs to the intersection of the first two lattices, since the $h$ component is zero. Its first projection to $J'$ is $d(b+b^*)+\theta(e-e_2)+sQ$. Errors from the excluded lattice at length $n$ change this projection only at length $n-1$. The two integral adjoints have coefficient $-\lambda$ on their own unit axes and vanish on the other summands. Their upper representatives vanish and the shorter cocycles are locally Kummer by using the same cobounding points. For $Y$, the term $\lambda b^*=t-\beta_1$ survives, whereas $\lambda B$ and the contributions from the three unit axes vanish at the first layer. Also $B^\dagger b^*=1$. This proves the table. A correction $X_2\mapsto X_2+\lambda W$ changes **both** scalar projections by the same $W_h$ with $Q=\lambda h$ in the first neighbor. Thus an $h$-zero witness cannot change either projection.

There are two distinct possible omitted axes. On the residual kernel of the complementary fourfold $A=\ker w^\dagger$ the necessary scalar is $s=0$. On $A'=\ker(w')^\dagger$ it is $s=\theta$. Neither projection condition by itself asserts Kummer membership on the corresponding fourfold.

## 2. The local sign and the omitted axis

In `fano-old-lower.md` write $\delta=\pm1$ for the reference $\tau=\delta d$. The torsion and point terms contribute $-\delta\theta e+\delta\theta e_f$, with $f=2$ for the negative and $f=1$ for the positive choice. Consequently $s=0$ on the negative reference cochain, $s=\theta$ on the positive. The terms through $w_i,B,\lambda F$ do not affect these first projections. In the notation of its local recipe, the difference **local minus global** divided by $\lambda$ gives
$$
 U_h=U_{b^*}=0,\qquad U_y=c_2-\beta,\qquad U_y-r_0=c_1-c_2,\qquad P=U_b=u_B+u_{F,t}-u_B^0 .
$$
Indeed $e_2-e_1=y, e-e_1=-y$ modulo $Q$, and $\lambda t=B+\lambda^2b^*$.

Here is my sign check, independently matching C09. On the positive group write $gB=R_B B$, $gb^*=uB+vb^*+we$. The true-axis pairing gives $v+3u=R_B$, hence $gt=vt+\lambda we$. Since $u=O(\lambda)$ and $w=-\lambda\theta+O(\lambda^2)$, the first two torsion digits on $t$ are $(\tau t,H_Bt-\theta e)$, with $H_B$ the second scalar digit of $B$. Take the two-layer alternating form lower times upper minus upper times lower, normalizing the surface so $t$ has coefficient 1 and $e$ coefficient $-1$. Subtract the global scalar cup against $(d-\delta L,u_B^0)$ from the local scalar and surface cups. The $H_B$ and action terms cancel because $c_B+\alpha=d-\delta L$ and the $t$ digit agrees with the scalar. The residue is $\theta\cup\beta-\tau\cup P$. Local orthogonality and global reciprocity give
$$
 S_\delta=\sum_v\operatorname{inv}_v(d\cup P_v)
 =\delta\sum_v\operatorname{inv}_v(\theta\cup\beta_v)
 =-\delta\sum_v\operatorname{inv}_v(\theta\cup(c_{1,v}+c_{2,v})).
$$
In particular $S_-=-\operatorname{inv}_3(\theta\cup r_0)$ with the old choices. See `../C09/result.md` for the full local realization, including the independent toric sign computation and the unrestricted local corrections. It gives
$$
 S_-=\operatorname{inv}_3(L\cup\mu)\ne0,\qquad
 S_+=\sum_{p\ne3,\ \theta\ \mathrm{ramified}}\operatorname{inv}_p(d\cup\mu)
$$
where $\mu=(1-\chi_{3^\infty}\omega^{-1})/6\bmod 3$. Thus the positive comparison in the source, which assumes no tame ramification of $\theta$, has **zero** invariant.

Suppose the working field has degree prime to three and the final twist has the indicated old profile wherever $d\ne0$ in the fixed old set, with any additional ramification restricted to $d=0$ sites. A global lift with vanishing omitted projection makes $U_h=0$ in its comparison with the reference. Then $U_b-U_{b^*}$ is a global additive character. This functional kills both the scalar-change error proportional to $\eta$ and the reference error along $z$. Homogeneous local Kummer changes with $h=0$ contribute zero to its cup with $d$, by pairing with $d b$ and the local class with middle $d(b+b^*)$ constructed in C09. Reciprocity forces $[k:\mathbf Q]S_\delta=0$. In particular on the negative profile **no** correction, even one allowing a changed $h$, can produce $s=0$. At a negative wild place the additive $E_1$ condition over $\mathbf Q_3$ is zero while $\theta\ne0$. A completion of local degree prime to three detects this by restriction and norm. Hence $s,\theta$ are independent. This also rules out $s=\theta$. On the positive profile the analogous exclusion of $s=\theta$ requires the nonzero positive sum or a separate argument. This argument does not automatically cover mixed old profiles.

## 3. Rank consequences and the lost layer

Gauge the odd torsion at an inert scalar inertia where $d=\theta=0$ and $\tau\ne0$. Assume the scalar support makes this the full torsion gauge, as in `fano-additive-fourfold.md` §8. In particular $d$ and $dt$ survive it and there is no additive torsion. Assume $s$ and $\theta$ are independent, either by §2 or from the retained scalar inertia centres in `fano-additive-slopes.md` §4. Under the second argument nonconstant $h$-readings on inertias where $\theta=0$ suffice. Write $R_j$ for the first classes lifting through length $j+1$ modulo torsion. Thus $R_1$ is the primary radical, and $R_2$ is the radical of the secondary pairing on $R_1$. The projection table gives the following lower bounds.
$$
\begin{array}{c|cc|cc|c}
 &E_1^-&E_1^+&E_2^-&E_2^+&F^-\\ \hline
 X_2,\ R_1 &d&&&&dt\\
 X_3,\ R_1 &d&s&&s-\theta&dt\\
 X_3,\ R_2 &d&&&&dt\\
 X_4,\ R_2 &d&s&&s-\theta&dt
\end{array}
$$
These are inclusions. They assert neither that the bounds are attained nor that $d$ belongs to the odd first space of $E_2$. On the all-negative profile the latter inclusion holds when its old local condition contains the torsion line $d$ and all further scalar sites have $d=0$. An extra tame $d$-ramified, $\theta=0,\tau=d$ profile excludes it. To keep the lower invariant one can insert three identical such completions as in C09. In a parity construction use six if even multiplicity is also required.

Two difficulties with a direct transplant follow.

* The primary ranks on $E_1$ in the fourfold witness case, with only $d$, are impossible after $X_3$. An earlier choice making the row of $\ell$ nonzero against the fresh $\gamma_j$ in `fano-additive-slopes.md` §4 cannot be preserved through this step. The row on the final twist is zero against **every** additive test, by the projected length-two lift. This does not preclude a switch changing that row. When the canonical row is zero, its value already agrees with zero and separation need only concern the remaining inflated rows.
* If the two elliptic gauged dimensions are both odd as in the fourfold witness case, then $\dim R_1(E_1)\ge3$, because each primary form is alternating in its sign. If equality holds and $X_4$ exists, the secondary pairing on this three-dimensional space vanishes. Indeed it pairs opposite signs, and the two independent vectors $d,s$ already lie in its radical. The remaining quotient has dimension at most one and a pairing between opposite signs there is zero. Thus the proof in §9 of that note killing the two supplementary classes by a nonzero secondary pairing cannot be used with these ranks. If the two elliptic parities are even instead, the lower bounds for $R_1$ from $X_3$ are two on **each** elliptic. The surface lower bound remains one under its odd parity hypothesis. This is conditional on the parity hypotheses in `fano-additive-vanishing.md` §4, which require their own field and profile choices.

In fact on the negative profile a Kummer conclusion for $\eta$ entails two independent non-torsion first Kummer classes on the same elliptic system across its signs. Take compatible global Kummer lifts through all lengths, fixing the representative $\eta$ by a coboundary lifted compatibly. Then $d$ and the resulting $s$ are first Kummers by actual projection, with $s\ne0$ by §2. In the two signs taken together the torsion-free completed Mordell–Weil module is free over the coefficient DVR, with the two signs interchanged by $\lambda$. Its quotient by $\lambda$ therefore has dimension at least two. In particular a proposed proof forcing total free rank one on $E_1$ is incompatible with this old profile. This assertion concerns the common elliptic system, not the sum over its two copies in $Y$.

## 4. Terminal pairing

Assume finiteness of the three-primary Sha groups on both signs of the working twist. Write $G_V$ for their direct sum with the orthogonal alternating Cassels–Tate forms. Since $\lambda^\dagger=-\lambda$, the annihilator of $\lambda^jG_V$ is $G_V[\lambda^j]$. The pairing $(x,y)\mapsto\langle\lambda^j x,y\rangle$ on the quotient by this kernel is perfect. For even $j$ it is alternating. For odd $j$ it pairs the two signs perfectly with zero restrictions to each. In either case $|\lambda^jG_V|$ is a square. The image of $R_j$ in the finite groups is exactly $G_V[\lambda]\cap\lambda^j G_V$, of even dimension by taking the ratio of the two consecutive square orders. This equality is the successive Kummer sequences, allowing arbitrary representatives of the longer Sha classes.

For the actual fourfold terminal pattern of `fano-additive-fourfold.md` §10, the argument works. If $\lambda G_{E_1}=\lambda G_F=0$ and $\lambda G_{E_2}$ is generated by the two residual classes $d,\alpha$, the maps $f=\lambda:J\to Y^\chi$ and $g=\lambda:Y\to J^\chi$ give
$$
 \lambda^3G_J=g\lambda f G_J\subseteq\langle dz,\alpha z\rangle .
$$
The first class vanishes by the coboundary of $y$, since $N_d y=-z$. Thus the right side has order at most three, and the square-order test proves $\lambda^3G_J=0$. A length-four lift suffices. This calculation uses $E_2$, which occurs once and maps to $z$.

On the fivefold the relevant issue is $E_1$, which occurs **twice** and maps to $z,b$. Even if its primary radical is exactly $d,s$, the even-dimension test on the finite image allows both to survive. Suppose provisionally that the other two groups are killed by $\lambda$. Then $B d$ has zero Sha image by $dt$ on $F$ and $w s$ has zero Sha image by $(s-\theta)$ on $E_2$ and the coboundary $\theta z$ of $-b^*$. These vanishings concern first classes. They do not settle the terminal pairing involving the higher lift of $d$. In particular one cannot deduce from the first-primary bound that $\lambda^2G_{E_1}=0$.

### A finite test of the inference

Here is an algebraic model with arbitrarily long paired chains. It tests exactly the projection maps on the finite groups, their adjoints, the omitted-axis exclusion and the symmetric terminal test. It is not an example of a cubic surface or a realization of the global Selmer conditions.

Fix $q=3^m$, $m\ge2$, and use $E^-=E^+=(\mathbf Z/q)^2$ with pairing $\det/q$ on each sign. Let
$$
 \lambda_- =\operatorname{diag}(1,3),\qquad
 \lambda_+ =-\operatorname{diag}(3,1),\qquad
 d=(q/3)e_2\in E^-,\quad s=(q/3)e_1\in E^+.
$$
These satisfy $\lambda^2=-3$, $\lambda^\dagger=-\lambda$. Both indicated classes generate their signed first kernels and lift through length $2m$. Set $H=E^\chi\oplus E$, where the first summand reverses the signs. Put $w=\lambda$ into the first summand and $B=\operatorname{diag}(1,3)$ into the second. Their adjoints are $-\lambda$ and $\operatorname{diag}(3,1)$ on the corresponding summands. They commute with $\lambda$, are orthogonal, and satisfy
$$
 w^\dagger w=B^\dagger B=3,\qquad ww^\dagger+BB^\dagger=3I_H .
$$
In particular the two-neighbor factorization also holds on these groups via $f=(-w^\dagger,-B^\dagger)$, $g=(w,B)$, with the common target sign chosen accordingly. The other factors may have zero finite group.

Take $\eta_H=(s,d)\in H^-$. Then $B^\dagger\eta_H=d$, $w^\dagger\eta_H=0$, $w d=w s=B d=0$. For **every** $x_2$ with $\lambda x_2=\eta_H$, one has $w^\dagger x_2=-s$. Thus the omitted-axis exclusion holds even under arbitrary first-kernel corrections. Take
$$
 x_2=(q/3)(e_1,-e_2),\qquad x_{2m}=(-1)^{m-1}(e_1,-e_2)\in H^+ .
$$
Then $\lambda^{2m-2}x_{2m}=x_2$ and $\lambda^{2m-1}x_{2m}=\eta_H$. At the terminal order the canonical test of `fano-additive-slopes.md` §2 for $P=wB^\dagger+Bw^\dagger$ is $P x_2$ up to overall sign. Its two terms are
$$
 wB^\dagger x_2=(q/3)(e_2,0),\qquad
 Bw^\dagger x_2=(q/3)(0,-e_1).
$$
Their pairings against $x_{2m}$ are $(-1)^{m-1}/3$ and $-(-1)^{m-1}/3$. The canonical pairing is zero, although $\eta_H$ is nonzero and cannot lift further. The $ww^\dagger$ test is zero as well. Hence the symmetric cross test alone does not remove the terminal obstruction. A separate argument for one summand, or a genuinely different arithmetic restriction, is needed.

### Check of the model and a torsion caveat

`check.py` verifies the signed adjoints and both compositions on bases, every first-kernel correction of the displayed second lift, and the two terminal numerators, for $m=2,3,4,5,10,24$. For instance at $m=2$ one gets $6,3\pmod9$. The formulas above prove the identities for every $m$.

There is a tempting way to try to exclude the model, but it fails at the torsion gauge. Assume the hoped-for primary radicals on the factors are $d,s$ on $E_1$, $s-\theta$ alone on $E_2$, and $dt$ alone on $F$. Assume $X_4$ exists. If $d$ has nonzero finite image, the even-dimension test on $R_3(E_1)$ forces $s$ to have a nonzero image too and to lie in $\lambda^3G_{E_1}$. Take $u\in G_{E_1}^-$ with $\lambda^3u=s$. Then $v=wu$ is killed by $\lambda^3$ since $ws=w'(s-\theta)=0$, and $B^\dagger v=0$. On the other hand $\lambda w^\dagger v=-s\ne0$.

In a length-three Selmer representative of $v$ the first $h$ projection must vanish. It is the same scalar on the two elliptics by the true adjoints. It lies in the spans of $\tau,d$ and of $\tau-d$, respectively, and its image on $E_1$ in the finite group is zero since $\lambda^2w^\dagger v=0$. Thus it lies in both torsion lines, whose intersection is zero. But the first $b^*$ coefficient can be $\beta\tau$, as $B^\dagger v=0$ is only a statement in Sha. Write $r$ for the first $y$ coefficient and $a s$ for the shortened projection to $E_1^+$. The other shortened projections give
$$
    a s-r=c(s-\theta),\qquad a s+r+\beta\theta=0.
$$
The last term arises on subtracting $\beta$ times the proper $F$-torsion lift with lower $e$ coefficient $-\theta$ before shortening. The right side is zero since $R_1(F^+)=0$. These equations force $c=-a,\beta=a$, allowing $a=1$. This is realized directly at the level of lifts. Take four-layer representatives $U,V$ with first classes $s,s-\theta$, respectively, with $U$ representing $u$ and $V$ a genuine Kummer. The first entry of $wU-w'V$ is $\theta z$, so add the differential of a lift of $b^*$ and shorten by one layer. Its $b^*$ coefficient is exactly $\tau$. In particular the torsion term cannot be removed by simply choosing a gauge for each projected system separately.

For a mixed profile with rational completions of **both** signs at three, the independence of $s,\theta$ also follows directly. The negative one forces $s=0$ there by the first elliptic. On the positive one compare the projection to $C$ in the first neighbor with the positive reference. Their difference is $(s-\theta)e$. The pure additive $e$ local condition is zero by the full opposite $F$ condition and the refined rule 5 of `fano-additive-vanishing.md` §1. Thus $s=\theta$ at this completion, where $\theta\ne0$. This argument excludes either omitted axis for every possible global correction. It does not assert the existence of the mixed first lift, for which see C09.

## 5. A possible arithmetic input from a norm plane

Here is a stronger elementary compatibility test for the norm route. It also applies to the odd first letter with its corresponding cubic permutation action. I do not assume that either the terminal continuation or the prime existence theorem has been proved by the following argument.

Suppose the additive elliptic first letter $s$ has a global two-layer Selmer lift for the scalar $T$ with character $\tau$. Let $L_s/k$ be its cubic field and $P=\operatorname{Ind}_{G_{L_s}}^{G_k}\mu_3$, with the diagonal $D=\mu_3$. In the ordered norm model of `paper/middlelocal.tex` near (middlelocal:kernel), the three local Kummer readings $X_j$ have sum $\tau$ and first moment $U=\sum jX_j$, with differential $-s\cup\tau$ in its orientation. They describe precisely the quotient $P/D$, since the common kernel of the sum and first moment in three coordinates is the diagonal. The global two-layer lift gives a global class $C\in H^1(k,P/D)$ via this same sum and moment. Its first moment is the suitably oriented second letter plus the pointwise product correction. Use the local ordered-division identity in that source, which identifies the first moment on the kernel of $s$ after passing to the sign field.

In particular $C_v$ is the image of the local ordered norm class at each place. Indeed a discrepancy in the moment on the positive subgroup of the completion vanishing on $\ker s$ is a multiple of $s$, a coboundary in $P/D$ by shifting the sum coordinate of a zero-cochain. Restriction to the sign field detects the cohomology class since the degree divides two. Hence the obstruction to lifting $C$ lies in the locally trivial subgroup of $H^2(k,D)$, which vanishes by the Brauer local-global injection. Shapiro and Kummer theory now give a **single** $w\in L_s^\times$ lifting $C$.

At every place the difference of its class and the chosen local plane class is in the image of $H^1(k_v,D)$. Rescale the local plane vector by a base scalar so that it agrees with $w$ modulo local cubes in $L_s$. This leaves the norm class and the ordered ratios unchanged. Fix a finite Galois extension $M/L_s$ for Frobenius tests. Enlarge the old set to include the support of $w$ and all ramified places, using the same prescription at additional places. If $J$ is the ideal of the prescribed local vectors, then $J=(w)A^3$ for a fractional ideal $A$ supported over that set. For any approximating element $r$ in the norm-prime product criterion, $r/w$ is a local cube there. The global principal idele of $r/w$, or the product formula for characters, therefore gives
$$
  \operatorname{Art}_{M/L_s}((r)J^{-1})=0
   \quad\text{in the maximal elementary abelian three-quotient.}
$$
Primes outside the prescribed set are unramified, so only their valuations occur in this calculation. The assertion covers **all** characters of order three over $L_s$, including those not lifted from $k$. It says nothing about order nine or the quadratic sign, which require separate checks. A completely split auxiliary place with a prescribed additional scalar change is harmless for this assertion on $M$ if it splits completely in that extension. New characters ramified there have to be checked separately, for example by the norm product formula for a base additive source as in `paper/frozensplit.tex`.
