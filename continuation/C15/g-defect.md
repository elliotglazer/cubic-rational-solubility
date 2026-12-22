# Ordered odd point with one missing pure $g$ coordinate

This is a conditional extension of positive.md to the donor of donor.md (or any donor with the same raw defect). It uses aone:criterion's order on $y$, not an order on $\alpha$. The sole missing local coordinate makes the primary form on grade $A$ nonsingular modulo torsion. The same scalar shift which corrects that coordinate respects the fourth tests. No secondary adjustment on a private odd row is needed.

## 1. Inputs

Use aone:action, aone:compare, the graph, sign, norm-plane prime theorem, local compatibility, three-primary finiteness and final descent hypotheses of positive.md. Use the actual first spaces, costs, private supports and independence of C14 ordered-graphs.md §1 with $d_E=1,d_B=0$. In particular
$$
 A_E=\langle\alpha,\beta,\gamma\rangle,\qquad B_E=\langle\tau,y\rangle,
$$
and, writing $d=2-q\in\{0,1\}$, $j=1+d$, the threefold first spaces **before** inserting new private pairs are
$$
\begin{split}
 A_P &= \langle t_f,t_g,\ v_*=(0,gy),\ X=(0,g\xi),\
              r_{CDE}=(C\alpha+D\beta,f E y),\ (\mu_i^0,0)\rangle,\\
 B_P &= \langle t_e,\ G_\alpha,G_\beta,G_\gamma,\
                                 (n_i^0,0)_{1\le i\le j}\rangle .
\end{split}
$$
There are $s\le j$ independent triples and $j-s$ private additive rows independent modulo $A_E$. This is exactly the indicated graph after eliminating $f\tau$ by $t_f$. In particular no $F$ is required here. Keep the middle tests, gauges, pivots and primitive independence of positive.md §§1–2, with the private pair condition $\mathscr L|_{\mathscr S}$ injective in its dependent version. Keep the same hypothesis $\mathcal U\cap A_E=\langle\alpha,\beta\rangle$ and the local annihilation by $\mathcal U$ of $\beta$ when $\alpha=y=0$ at split sites. The old $\xi$ is independent modulo the constrained odd characters as in C14, so that it can be kept zero at every switch representative requiring that zero.

There is one distinguished donor $v_0$. There $\alpha=\beta=\gamma=y=0$, the lines are split, and
$$
 L=e E_0\oplus fD\oplus gD',\qquad D'\subset D,\quad\dim D/D'=1.
$$
The pure row $g\xi$ on the opposite grade annihilates $gD$ everywhere else and detects $D/D'$. At the donor choose $z_*\in D$ detected by $\xi$. The label $z_*$ denotes an additive cohomology class here. Choose locally
$$
    Y=W=m=0,\qquad Z=z_*,\qquad H=\lambda^2 f z_*,
          \qquad P_3=(0,\lambda^2 f z_*).
$$
This is a legitimate scalar and threefold choice, since $fD$ is pure. Each projection is a last-letter local Kummer and can be continued. In particular the scalar two-letter point over the zero odd character with $Z=z_*$ is obtained by multiplying by $\lambda$ a local scalar point giving $z_*$. The first two letters of the scalar $\alpha$ are prescribed zero, with any local continuation over those zeros usable modulo the defect to be corrected below.

At all ordinary sites impose the pure first inclusions and the corrected local hypotheses of positive.md. Specifically for $\delta=\beta,\gamma$ take local Kummer trials
$$
       (\lambda k_{\delta,v},g(\delta+\lambda Y_{\delta,v})),\qquad
       k_{\delta,v}\in E_{0,v}^\perp
$$
with the relaxation for $k_\gamma$ of positive.md §6 if needed. At $v_0$ take both trials zero. At ordinary sites impose the corrected two-letter Kummer trial
$$
       \mathcal V_2=(\lambda\nu,\ g(y+\lambda Z)+\lambda f\delta_1),
             \qquad \delta_1\in\langle\alpha,\beta\rangle
$$
as in positive.md §1, requiring $\nu_{v_0}=0$. At the donor this expression still satisfies the cochain equations but **fails** to be Kummer by exactly $g z_*$ at its last letter. There is no requirement of a two-letter lift of this prescribed shape at $v_0$.

Require the fixed fourth tests of positive.md for $\beta,\gamma$, including its §6 correction if used. For the third tests require $N_\beta=N_\gamma=0$ on the ordinary places only. Here $N_\delta$ is the sum of $\operatorname{inv}_v(\delta\cup c_v)$ where $c_v$ is the third $g$-difference between an actual local continuation of the displayed $\mathcal V_2$ and the scalar continuation of $y+\lambda Z$. It is a cocycle since the first digit has no couplings into $g$, and the normalized second $gg$ digit is zero. The scalar and threefold first orthogonality conditions make the value independent of the continuations. The donor is excluded by definition, since no local continuation is available there.

The temporary selection of $\gamma$ in result.md §3 and positive.md §1 works with the donor by prescribing all candidates zero there. The third test on the remaining sites is still one linear functional. In the fourth test include the donor's constant $\Lambda_\gamma$ contribution, which is linear on a fixed simultaneous choice of primitives. The local comparison term there is zero: the only possibly nonzero component of $x_\gamma$ is bottom $f$, while the $f$ component of the top of $X_v$ is zero. For $\beta$ take $a_\beta=-\beta^2$. At the completion of donor.md the fixed primitive is already closed after passing to the cubic field of $\beta$, since $x_\beta$ is zero there. The remaining restriction has degree divisible by three even if $\alpha$ was still nonzero on that intermediate field. This kills its invariant. In all cases the actual original fourth test on $\beta$, with the tangent or other local comparison data as used, is an input.

## 2. Prescriptions and scalar realization

Use the auxiliary switch paying the $\beta$ gauge and the extra $\gamma$ control of positive.md §§2,6 before the new private pairs. The latter control is needed only in the relaxed $k_\gamma$ version. Keep $\xi$ literally fixed by killing its readings. Add $j$ private pairs by aone:privatepair, denoting the new pure rows by $(\mu_i,0)$ and $(n_i,0)$. Use disjoint supports from all the old private rows and take $\xi=0$ there too. For each triple fix a different new $\mu_i$ and choose a unit pairing by the private differences of a primitive of
$$
       -C\rho\cup\alpha-D b\cup\alpha+(E-D)\alpha\cup y .
$$
Prescribe zero values on the other new private rows. This is exactly the second-middle calculation of positive.md §3. In detail the required trial is $CY+Dm+R$, since its differential must be $-(\tau'+\rho)\cup(C\alpha+D\beta)+E\alpha\cup y$. The primitives already exist before all private insertions by local subtraction and degree-two injection. The subtraction uses the local $Y,m$ at every place, both zero at the donor. The coefficient tensors are independent by the hypotheses above.

Make **one** terminal ordered norm choice for $y$ as in aone:criterion, requiring its scalar $Z$ at $v_0$ to be $z_*$. This is an ordinary prescription of a first division on the elliptic curve. The frame change is zero there on the prescribed letters because $\alpha=y=\beta=0$ in local cohomology. Use the compatible signed identifications over a nonsplit place. Kill $\xi$, the old and new pure middle rows and the independent effective cost $\nu$ or $\nu'=\nu+t y$ on the terminal representatives as in positive.md. Prescribe the scalar primary
$$
       (\alpha,\beta)=(\alpha,\gamma)=0,\qquad
                           (\beta,\gamma)=1
$$
and the $Y,m$ gauges of positive.md §2, using the old prescribed comparisons with $m_{v_0}=0$. Also prescribe the private-primary entries described in §4 below. These prescriptions are made in the finite quotient before the prime theorem. In particular none depends on the unresolved scalar third letter at $v_0$.

The scalar first kernel on $\mathrm{Sha}_B$ is zero by torsion and the ordered point. The scalar radical on $A_E$ has dimension one, so parity as in scalar-audit.md makes $\alpha$ genuine. Obtain actual global $Y,W$ and $y,Z$, using the two pivot adjustments and the $Y$-gauges of aone.tex lines 365–436. At the donor $Y=0$ and $Z=z_*$ exactly in compatible coordinates. The actual $W_{v_0}$ is in $D$, by dividing the difference of the two scalar lifts with their lower two letters identical. It need not be in $D'$.

## 3. A single scalar correction and the middle equation

Choose the unique $a\in\mathbb F_3$ such that
$$
                          -W_{v_0}+a z_*\in D'.
$$
Formally use the scalar projection and threefold trial
$$
\begin{split}
 H_a &= H+a\lambda g(y+\lambda Z)+a\lambda^2 f\delta_1,\\
 P_{3,a} &=\big(\lambda\beta+\lambda^2(m+a\nu),\
                           H_a-\lambda^2G^{-1}\eta_d\big).
\end{split}
$$
The $f\delta_1$ is presently just a first Selmer class at the last letter. Its removal in §5 will leave only genuine scalar classes. At the donor the plane lies in $fD+gD'$ by construction and the initial middle target is zero. At all ordinary sites start with the given comparison transported by its scalar frame, adjust the last $g$ digit to the actual $W$ using $gD$, and add $a\lambda\mathcal V_2$. This is locally Kummer and has last middle target $m_v+a\nu_v$. Therefore the discrepancy to be solved at all sites is still exactly $m-m_v$ modulo $E_{0,v}$. At the new sites the first letters vanish and direct torsion division works as in aone:criterion. The coefficient $a$ has thus canceled from every discrepancy.

Indeed $dm=C_0-\tau'\cup\beta$ is unchanged, since $d\nu=0$ and the shift of the second plane letter is on $g$ with $f^tg=0$. All plane equations hold by the graph or by the cochain equation of $\mathcal V_2$. For the $\alpha$ test of the middle equation use the **already adjusted** two-letter trial, the truncation of $P_{3,a}$. This is locally Kummer everywhere. The obstruction of this lift against $t_f$ vanishes by torsion. Since all prescribed plane entries now agree, the only discrepancies are middle letters, so the obstruction is precisely that test. All other $\mathcal U$ tests are unchanged from aone:criterion, since they use the initial $m_v,Y_v,Z_v$ and the unmodified global scalar $Y,Z$ in the cochain aone:gauge, and the actual differences are the same as in that computation. The $\beta$ gauge was paid in the first auxiliary switch. Poitou–Tate therefore supplies $m$ and $P_{3,a}$ in the length-three Selmer group. This argument never assumes local Kummer membership of the uncorrected threefold at the donor.

## 4. Primary forms

The modified mark has the same first letter $-G_\alpha$, now in the primary radical. By the local trial subtraction in positive.md §3 the $G_\beta,G_\gamma$ block is nonsingular and orthogonal to all $n_i,n_i^0$. In the relaxed $k_\gamma$ case use disjointness on the supports of these rows. Give the $2j$ pure odd rows a nonsingular alternating form using the terminal odd commutators. This leaves exactly the mark in the $B_P$ radical modulo torsion.

For $v_*$, the global two-letter trial $\mathcal V_2$ is locally Kummer everywhere except $v_0$. There take the actual continuation over zero to be zero. The ordinary primary formula gives
$$
 \mathcal C_A(v_*,X)
        =\pm G_{gg}\operatorname{inv}_{v_0}(\xi\cup z_*)\ne0
$$
up to the common metric convention. The same computation gives zero between $v_*$ and every triple or private additive row, whose first letters have no $g$ component. The torsion $g\tau$ annihilates $z_*\in D$. Thus this hyperbolic pair splits off without changing the form on the other rows, even if $X$ has nonzero entries against them.

Pair the $s$ triples with their dedicated $s$ private rows by the prescribed primitive differences. At those private supports $Y=0$ and $m$ lies on the annihilated middle line, exactly as in §2. Complete the remaining $2(j-s)$ old and new private additive rows to a nonsingular alternating block, zero against the dedicated private rows. These variations use additive commutators on private duals zero on $A_E$ and the odd data. They preserve all $Y,m$ gauges, which have an additive factor $\alpha,\beta$ or only odd factors. The odd variations in the preceding paragraph use duals killing $y$ and the additive data. Thus the prescriptions coexist with all earlier controls. The resulting radical on $A_P$ modulo torsion is zero.

By gen:radproof the marked first class is genuine. The actual radicals on the first kernels in both threefold $\mathrm{Sha}$ groups are consequently zero. Both groups are killed by $\lambda$: if a nonzero image of $\lambda_i$ existed, repeated applications of the alternating $\lambda_i$'s to such an image would yield a nonzero last image killed by the next $\lambda$, contrary to zero radical. Termination follows from finiteness and $\lambda^2=-3$. In particular the image of the specific $P_{3,a}$ is in the first kernel.

## 5. Fourth tests and genuine matching

Use the fourth comparison formula aone:four and middlefour:function directly on the **adjusted** lift. A global fourth continuation of $H_a$ as a cocycle exists: use the genuine continuations of the original scalar points and any global second scalar cochain over $\delta_1$, obtainable by local solubility and degree-two injection. The latter need not be locally Kummer. In local pairing computations one may replace this second cochain by an actual local one, since their difference at the fourth letter is on $f$ alone and pairs trivially with the top $-g\delta$ of $x_\delta$. In particular the global scalar trial has zero differential defect, as required in middlefour:function.

At the donor $x_\delta$ is zero or has only bottom $f$, whereas the adjusted $X_v$ has zero top $f$; hence the fourth invariant is still just the fixed primitive. At every ordinary site changing the unmodified local comparison to the actual higher letters contributes only the middle correction in positive.md §§4,6, namely a fixed multiple of $k_{\delta,v}\cup(m-m_v)$. This is zero or paid by the auxiliary $\gamma$ control exactly as there. The shift by $a\lambda\mathcal V_2$ adds $a\nu$ to the middle and $a g y$ to the top of $X_v$. The $g$ part of the bottom change is $-aG_{gg}c_v$ with the preceding definition of $c_v$. In pairing against $x_\delta$, the middle test is zero. The action terms from the middle and added top entering the bottom are on $f$, because $r=\alpha f$ and $Dg=-f\beta$. The only further term is a multiple of $\delta\cup y$ from the bottom of $x_\delta$, zero by local scalar orthogonality. The total change is thus a fixed unit times $aN_\delta=0$. The common frame change acts on the unmodified comparison by adding a multiple of $\eta$ and on the added term by parallel scalar and threefold transport, so this calculation is independent of the common frame. The new sites have $\delta=0$ and zero top $f$ wherever an old primitive can be nonzero, by the same auxiliary and terminal choices of positive.md §§2,6.

It follows that the image of $P_{3,a}$ is orthogonal to $G_\beta,G_\gamma$. Since the whole threefold group on this grade is the first kernel and the mark is genuine, this image is in the span of the $2j$ pure odd middle classes. Subtract the corresponding last-letter $\lambda^2$ times those classes to obtain a genuine threefold lift. Their middle coordinates are free in the graph. Omit the term $a\lambda^2 f\delta_1$ from the scalar projection. In the residual marked class this changes the bottom by a multiple of $f\delta_1$, a coboundary, since the middle basis vector has coboundary $\alpha f$ and the top $g$ vector has coboundary $-\beta f$ with no middle component. This uses aone:action and diagonality of $G$. The remaining scalar projection $H+a\lambda g(y+\lambda Z)$ is genuine. The original graph recombination and descent now apply.

This proves the conditional matching for the stated first and local data. The argument handles a single **raw** missing $g$ coordinate. A higher-dimensional raw defect with a one-dimensional graph cokernel would not suffice for §3. The required corrected ordinary trials and $N_\beta=0$ are still separate arithmetic inputs. The scalar inference under audit in aone:mixed is not used.
