# C23. One twist, repeated components and the last two columns

Snapshot 8983a79. References below are to the [repository root](../../). I use `paper/mastersetup.tex` for signs, `paper/finalpacket.tex` for the preparation and Schur matrix, `paper/properprecision.tex` for the comparison of continued cochains, and the stable-image calculation of C03 §§3–4. All geometric lift, packet-recording and path-extraction inputs remain hypotheses. The following is a finite argument with one stopping step. Compare the more general limiting criterion of `notes/fano-three-stage.md` §§1,7–9. No finiteness assumption is used for the concentration statement.

## 1. Allow multiplicity, even parity and several dependent projected columns

Take the ordinary signed notation of the papers, $F=\mathbf Q_3(\zeta)$, $\mathcal O=\mathbf Z_3[\zeta]$, $\bar\lambda=-\lambda$, $\lambda^2=-3$, $K=k(\mu_3)\ne k$. Use a split model
$$
 T^\circ=\bigoplus_i D_i^{m_i},\qquad
 A[1/3]=\prod_i \operatorname{End}_F(D_i[1/3])
$$
where the algebra acts diagonally on the $m_i$ copies and independently **between** different $i$. Require the $D_i$ to have perfect Hermitian pairings and the ordinary signed Selmer and Kummer presentations used in `properprecision.tex`. Copies may carry a fixed shift of sign, in which case use the corresponding opposite column throughout. It is enough to have integral equivariant maps $f:T\to T^\circ$, $g:T^\circ\to T$ respecting Kummer and commuting with the deck action and satisfying $gf=\lambda^{q-1}$ for an odd $q$. They may have the common sign shift as in `properprecision:lattices`. We do not require $f$ to be an isometry nor the residual systems to be inequivalent or semisimple. Retain a scalar inertia with the usual first-kernel torsion gauge on every lattice.

Use one packet family on the **distinct** systems $D_i$. The additional copies do not require independent couplings, and do not enter the loss bound separately. For the distinguished mark $X_n$ on $T$, denote by $Z_{ia}$ the $a$-th projection of $fX_n$ on $D_i$ for $1\le a\le m_i$. One can construct a single switched twist with the following properties for each $i$.

* There is a free signed coordinate space $U_i$ of rank $h_i\le m_i$ containing, through length $q$, all the $Z_{ia}$ modulo torsion Kummers and coboundaries. Here and below the columns realizing these identities are continued cochains on the switched twist.
* Write $\epsilon_i\in\{0,1\}$ for the two-sign Selmer parity modulo torsion, and $k_i$ for the least integer at least $h_i$ of parity $\epsilon_i$. After enlarging $U_i$ by at most one coordinate to rank $k_i$, every sufficiently long solution is in this enlarged span through length $q$ modulo torsion and coboundaries.
* If the joined stable residual image modulo torsion has dimension at least $k_i-1$ **on that twist** for each $i$ with $h_i>0$, then every $Z_{ia}$ is stably liftable through $q$ there. Thus $[\eta]\in \mathrm{Sha}(J_t/k)[3^\infty]_{\rm div}$. Finiteness on this last fivefold suffices for the Kummer conclusion. An independently established Mordell–Weil rank lower bound $k_i-1$ suffices for the stable lower bound. If the actual free ranks are at least $k_i$ one can conclude Kummer directly, without any finiteness assumption.

In particular $h_i=2$ with even parity requires just **one** nontorsion point on that resulting simple factor. No prescribed first Kummer image of the point is needed. If $h_i=1$ with odd parity, or $h_i=0$, the stable lower bound is automatic. A sufficient uniform choice for any multiplicity is the lower bound $m_i$ rounded up to parity $\epsilon_i$, minus one, on the family of terminal assignments. It suffices to have the bounds on **one common assignment attaining the desired Schur values**, not merely on the twist preceding the final extraction.

## 2. Proof and finite precision

Follow `properprecision:records` for the distinct $D_i$. The Galois order may have arbitrarily large conductor. At a common sufficiently large odd $b$ we have
$$
 \lambda^{b-1}\prod_i \operatorname{End}_{\mathcal O}(D_i)\subset A .
$$
The half-sum and half-difference with the semilinear coset therefore realize independent leading off-diagonal packet couplings on both signs of every distinct factor. Their evaluations on repeated copies are equal after the fixed sign conventions. In the Fourier argument of `properprecision:attain` the target is just one form group per distinct factor. A baseline identity inverse coupling and the tuples replacing one slot by $I+E_{ab}$ span all required differences. Indeed $I+E_{aa}$ is invertible at three too. No restriction on one factor's residual functionals being the same as another's enters that proof. The common codimension bound $c$ is obtained by summing the individual bounds after restricting to mutually dual multiplicity directions. The number of factors and multiplicities is fixed before $b,c$, the height before the number of packet copies, and the latter before the extraction path-copy counts.

Put $R=q+4$ and use the gaps $[\ell-R,\ell+2R]$, $\ell=2p-b$, of `properprecision:gap`, with $n>\ell_c+4R+q$. Work on each $D_i$ modulo genuine torsion columns. Represent **all** $Z_{ia}$ at once in the original zero-assignment congruence coordinates. Every projection is a solution through $n$. A removed coordinate of order $l<\ell-R$ is zero through $n-l$ layers. Consequently the high projections alone agree through $q$ and through two layers with the actual columns, modulo fixed torsion Kummers and coboundaries. The comparison does not require repeatedly dividing a potentially dependent family of cocycles.

Lift this high-coordinate matrix arbitrarily to a matrix of homogeneous columns over $\mathcal O$, preserving their signs. For one homogeneous matrix entry the sign rule permits the integer powers of $\lambda$ of a single parity. Let $U_i$ be the intersection of its $F$-span with the integral high lattice $H_i$. It is saturated, free of rank $h_i\le m_i$, and stable under the signed involution. Its quotient is free. Saturation is essential. For instance $e_1,e_1+\lambda e_2$ in two opposite signs of basis give a pair of same-sign columns with only one residual image but two independent directions through length two. Counting just the rank of the residual projection would be insufficient. The arbitrary lifts cannot change the required through-$q$ identities. If desired one may instead use homogeneous Smith elimination and omit the directions with Smith exponent $\ge q$, since no such direction contributes to those identities. All statements apply to this smaller choice as well.

The residual subspace $U_i/\lambda U_i\subset H_i/\lambda H_i$ and the weight-one subspace of inflated classes admit a simultaneous homogeneous adapted basis. In each sign take a basis of their intersection, then extend in the two spaces and finally in the whole space. Lift the $U_i$ vectors in $U_i$ and the others in $H_i$, projecting to homogeneous lifts by averaging with the signed involution. They give bases by Nakayama. Replace the weight-one representatives by literal inflations, incorporating the necessary exact torsion and coboundary changes into the identities. Use the actual resulting first corrections, including all positive-order changes of basis. The high space has dimension of parity $\epsilon_i$ because each removed pivot has even joined rank. Thus it contains at least $k_i$ basis coordinates. If necessary adjoin one coordinate outside $U_i$ and call the resulting coordinate space $U_i'$.

Keep the finite collection of through-$q$ cochain identities between the projected $Z_{ia}$ and these basis columns by `properprecision:comparison`. More explicitly, take elements separating the old unrestricted residual cocycles including coboundaries, lifted to annihilate the new residual regular sources. Include the evaluations of both sides, with the actual torsion and coboundary terms, among the lower outputs before path extraction. Their support through $q$ is strictly below $2p+1$. On each assignment both sides are true Selmer cocycles through $q$. A first differing digit would satisfy the new graphs and vanish on the separating elements. Removing the new sources leaves an old cocycle vanishing on those elements, hence zero. With zero old input the new graphs have unique zero solution. This argument works for arbitrarily many fixed projection relations, including zero projected columns.

The proof of `properprecision:cross` and `properprecision:attain` now prescribes the divided Schur form independently on each $H_i$ in one scalar family. Prescribe zero rows and columns on $U_i'$. On the remaining even number of effective signed coordinates use ordinary alternating blocks on each same-sign pair. If both sign counts are odd, reserve a pair of opposite signs and give that symmetric cross block both off-diagonal entries $\lambda$. These are exactly the permitted symmetries and the inverse on the complement loses at most one layer. In the weighted equation
$$
 D_w^\dagger F_H D_w y\equiv0\pmod{\lambda^R}
$$
remove the left weight, invert on the complement, and remove the right weight. The complement coordinates vanish through $R-3>q$ layers. The earlier pivots and packet coordinates vanish through $q$ as in `properprecision:eliminate`. This proves concentration on $U_i'$.

The stable residual image modulo torsion on the selected twist has dimension $r_i\le k_i$ and parity $\epsilon_i$. Indeed the nested residual images stabilize, with even rank losses from the true Hermitian presentations applied afresh at this twist. Hence $r_i\ge k_i-1$ implies $r_i=k_i$. Take compatible lifts of a homogeneous stable residual basis modulo torsion, using compactness of the finite Selmer sets. Their through-$q$ coefficient matrix in $U_i'$ is invertible modulo $\lambda$ by the residual independence of the continued coordinates. It has a homogeneous inverse over $\mathcal O/\lambda^q$. Thus the continued basis of $U_i'$ consists of stably liftable classes through $q$ modulo compatible torsion and coboundaries. This is also why a single lower bound on the **sum over distinct factors** need not suffice. The copied coordinates use one basis of stable solutions on $D_i$, with independent linear combinations allowed on the different copies.

Combine the projected lifts, apply $g$, and use $gf X_q=\lambda^{q-1}X_q$. This is the bottom inclusion of $\eta$. Projection from lengths $q+2j$ to $q$ multiplies the Weil–Châtelet images by $(-3)^j$. Thus the original image lies in the divisible part on this very twist. If the entire basis came from actual Kummers, its combination is already Kummer. This proves the assertions.

## 3. Why two active columns are forced by scalar centres

There is a sharp lattice test in the spanning-frame situation. Assume the columns on one repeated factor are independent after extension to the rational coefficient field as maps $T[1/3]\to D_i[1/3]$. Let $a$ be large enough that every integral combination $P$ of the projections with a primitive coefficient vector has $P(T)\not\subset\lambda^{a+1}D_i$. Such a bound exists by Smith form applied to the map from coefficients to the matrix space. If a homogeneous combination through length $q\ge a+2$ vanishes modulo torsion and coboundaries, evaluate it on two old scalar inertias of equal scalar $\sigma$, subtract, and use $X_2(\delta_l)=-\lambda w_l$. A coboundary and any actual torsion division cochain have identical readings on these two inertias. Hence
$$
 P\left( (X_n(\delta_l)-X_n(\delta_j))/\lambda \right)
       \equiv0\pmod{\lambda^{q-1}} .
$$
The divided differences span $T$ since they span $T/\lambda T$ by the frame hypothesis. Thus a primitive combination is impossible at this precision. The same argument applies at the high zero-assignment lifts before switching. Consequently the saturated rank is all $m_i$ when precision is chosen this large. A nonhomogeneous dependence separates into its signed parts, with a primitive coefficient retained in at least one part. This argument only requires a spanning set of centres. Retaining that set while seeking a rank-one stable image on a repeated factor of multiplicity two is incompatible with the stated precision.

In C16's normalization a still shorter test works. One projection of $X_n$ onto the repeated elliptic system has first class $d$, the other starts in order one with first class $s$ after division. They have opposite signs after division. With the scalar gauge in C16 §3 both are independent modulo torsion. The homogeneous Smith exponents are then $0,1$. With $q=3$ for the two-neighbor maps the two directions both have to be retained. No alternating-form prescription over the repeated rational order alone forces a nonzero stable image on an even two-dimensional final span. The paired-chain example of C16 §4 applies. An actual nontorsion point or an independent bound on that final twist would remove this particular two-dimensional ambiguity.

## 4. Remaining arithmetic issue

The rank lower bound cannot simply be taken on a preliminary twist and asserted to persist under packet switches. The binary choices change the rational cubic twist. The norm construction for $d$ in `notes/fano-negative-pilot.md` §3 realizes a nontorsion point in an elliptic system with scalar inertia and $d$ independent from the torsion direction. If used after the Schur selection, the two new primes also change the other Kummer conditions and the higher obstruction matrices. No assertion that they preserve these data follows from matching Frobenius on a fixed old finite field. The next test is to replace the long transferred precision on this repeated example by a low-order criterion on the original fivefold that can use a terminal actual point.

## 5. A finite transfer test needing only the first pairings and one short lift

This is independent of §§1–3. It is suited to the C16 diagram $J\leftrightarrows Y=E_1^2\times E_2\times F$. It operates on the **terminal** twist and so can also use a point just constructed by a norm. Assume finite three-primary Tate–Shafarevich groups, both signs, for this diagram. More generally pass to finite quotients by divisible subgroups when all conclusions below are interpreted modulo divisibility. Write $A,H$ for these groups on $J,Y$ joined over the two signs, and $S_J,S_Y$ for their first Selmer groups modulo actual torsion Kummers. Use $R_J,R_Y$ for the radicals of their primary Cassels–Tate pairings. Write $K_J,K_Y$ for actual first Kummers modulo torsion. In signed maps and formulas a superscript $+$ means the original sign on the variety in question and $-$ its opposite. Thus $A^+=\mathrm{Sha}(J)[3^\infty]$, and $H^-$ corresponds to the odd system on C16's $Y$. Suppose
$$
 f:A\to H,\qquad g:H\to A,\qquad f^\dagger=-g,
 \qquad gf=fg=\lambda^2=-3
$$
with both maps switching signs, commuting with $\lambda$ and coming from the actual integral neighbor maps. For the next test it suffices that $\lambda H=0$. This follows if $R_Y=K_Y$ on the two signs together. Indeed $R_Y/K_Y=H[\lambda]\cap\lambda H$ by perfect duality, nonzero whenever $\lambda H\ne0$ by nilpotence.

Let $C\subseteq g S_Y^-\cap R_J^+$ be any subspace known to consist of Kummers, for example $g K_Y^-$. Set
$$
 D=\dim(g S_Y^-\cap R_J^+)-\dim C
   =\dim(g S_Y^-) -\dim C
       -\dim\left((f S_J^+ +R_Y^-)/R_Y^-\right).                 \tag{1}
$$
Here $S_J^+$ means the first Selmer of $J[\lambda]$, and the maps in (1) are on actual first Selmers modulo torsion. In computing the right side no pairing on $J$ is needed. Indeed the pairing map from $gS_Y^-$ to $(S_J^+)^*$ has transpose, up to sign, the pairing of $fS_J^+$ with $S_Y^-$. This proves (1), as well as
$$
        g S_Y^-\cap R_J^+=g\big((fS_J^+)^\perp\big).
$$
Residual coboundaries and torsion must be removed when computing the image ranks in (1).

**If $D\le1$, every first class on $J$ with a length-three Selmer lift is Kummer.** Indeed $\lambda^2 A^+\subseteq gH^-\cap A^+[\lambda]\cap\lambda A^-$ because $\lambda H=0$. Every member of $H^-$ is represented by $S_Y^-$ under this hypothesis. As the last two factors on the right are the image of $R_J^+$, its intersection with $gH^-$ is represented by $g S_Y^-\cap R_J^+$. This uses $K_J^+\subset R_J^+$ and injectivity after passing to the quotient by $K_J^+$. Thus $\dim_{\mathbf F_3}\lambda^2 A^+\le D$. This dimension is even. The pairing $(x,y)\mapsto \langle 3x,y\rangle$ induces a perfect alternating pairing on $A^+/A^+[3]$, which is elementary because $\lambda^3 A=0$. Therefore $\lambda^2 A^+=0$. A length-three lift has Weil–Châtelet image in $A^+$ whose multiple by $-3$ is the first image, as required.

**A length-two version.** Suppose $D\le1$ and $X_2$ is a length-two Selmer lift of $\eta$. Its image $x_2\in A^-$ has $\lambda x_2=[\eta]$. It suffices that $x_2$ pair to zero with $R_J^-$. Indeed the image of that radical equals $A^-[\lambda]\cap\lambda A^+$. Its perpendicular is $\lambda A^+ + A^-[\lambda]$ by adjunction. This sum maps to zero under $\lambda$ since $\lambda^2A^+=0$. In particular $x_2$ need not annihilate all the opposite first classes.

Here is a useful way of obtaining those vanishings without requiring that a projected tester itself be Selmer on its scalar curve. Let $P:T_J\to T_E$ be a signed integral map of the actual systems, surjective on reduction, for instance the true $B^\dagger$ of C16. Suppose a generator of the opposite radical modulo known Kummers is represented by $P^\dagger c$ with $c$ any first cocycle on $E$ in the required sign. Require:

1. There is a global length-three cocycle $V_3$ lifting $P X_2$ literally on the scalar system. An actual point with the specified two-layer representative suffices.
2. At the old exceptional set, there are local length-three Kummer lifts $X_{3,v}$ of $X_2$ such that $(V_3-PX_{3,v})/\lambda^2$ has zero local cup invariant against $c_v$. Literal coincidence suffices. Elsewhere one needs only the same vanishing. At good unused places it follows from unramified choices, and at terminal sites with $c_v=0$ as a class it is automatic.

Then $\langle x_2,P^\dagger c\rangle=0$. Take an arbitrary global cochain lifting $X_2$ through three layers and correct its last digit to have projection $V_3$, possible by the stated surjectivity. Its differential divided by $\lambda^2$ has projection zero. Thus its global relative cup against $P^\dagger c$ is literally zero by moving $P$ to the error slot. Its local defects have the projected values in item 2 up to sign, so their invariants vanish too. This is the relative obstruction formula of `paper/mastersetup.tex`, or the lifting pairing used in `notes/fano-additive-fourfold.md` §9. One may use separate cochains to evaluate separate testers. A generator already known to be Kummer has zero value automatically.

For $P=B^\dagger$ and $c=\theta$, this treats the inflated $b\theta$ even when $\theta$ fails the first additive condition on $E_1$. To check literal equality in item 1 from a terminal actual point, one may first require exact upper representative $d$, by the local division choices of `notes/fano-negative-pilot.md` §7. The division of the discrepancy at length two by $\lambda$ then gives an additive global character in the first Selmer. It is zero if it vanishes at old places detecting that space, for example a reference with nonzero $s$ when the space is precisely $\langle s\rangle$. This is a separate condition from the third coordinates in item 2. The test does not require a third global lift on the surface $F$.

### Numerical shape in the repeated example

In the C16 frame assume $K_Y^-$ modulo torsion is spanned by the two copies of $d$ on $E_1$ and $dt$ on $F$. The first-map formulas give
$$
 g(a_1,a_2,c,u t+v e)=z(a_1+a_2+v)+b(c+u),\qquad
 f(x)=x_h Q+x_{b^*}(t-\beta_1)
$$
on these signs (with the chosen $e_i,\beta_1,t,e$). Then $g K_Y^-$ is the line of $db$ because $dz$ is a coboundary. This line is nonzero modulo torsion whenever $d\ne0$ and the usual scalar inertia is retained. On the positive subgroup a pure $db$ coboundary could only have $b$-coordinate proportional to $\theta$, impossible by independence. The scalar inertia detects nonzero torsion. Also $fS_J^+\cap K_Y^-$ is exactly the line of $d(t-\beta_1)$ if $\eta$ is Selmer. The $e_2,e$ coordinates preclude any nonzero $Q$ coefficient, and all evaluations are taken modulo torsion by the same scalar gauge. Here the gauge can be a scalar inertia at which $d=\theta=0$, so the subspace of combinations of $Q,t-\beta_1$ in cohomology can be read on subtracting the $Y$ torsions. More explicitly if an image is congruent to a combination of the displayed Kummers modulo the $Y$ torsions, the $e_1,e_2,e$ entries force $x_h$ to lie simultaneously in $\langle\tau,d\rangle$, $\langle\tau-d\rangle$, and $\langle\tau+d\rangle$. Thus $x_h=0$. The $t,\beta_1$ torsion freedoms leave only the claimed line. Consequently, with $C=gK_Y^-$ and the other hypotheses above, (1) reduces to
$$
                 D=\dim gS_Y^- - \dim fS_J^+ .
$$
There is no need for the residual Selmer groups themselves to be small. This reduces the test to an image-rank difference. Establishing $D\le1$ and control of the opposite radical, or realizing $X_3$ directly, still requires arithmetic input on one terminal assignment.

## 6. Signed rank accounting and a test that uses only one primary radical

Continue in §5 and let $k_X^s=\dim K_X^s$ for the first Kummer spaces modulo torsion. Put $a_s=\dim f K_J^s$, $b_s=\dim g K_Y^s$. These are dimensions on the **free Kummer modules reduced modulo $\lambda$**, not dimensions on the full first Selmers. Then
$$
 k_J^- = k_Y^- - a_+ - b_- + a_- + b_+ .                        \tag{2}
$$
Indeed the two signed free Mordell–Weil completions joined by $\lambda$ are free $\mathcal O$-lattices, and their reductions are the indicated first Kummer spaces with the conventional common shift of signs. Take homogeneous Smith bases for $f$, by successively choosing an entry of least valuation and clearing its row and column with homogeneous operations. There are only exponents $0,1,2$ since $gf=\lambda^2$. In a column of exponent $j$ the corresponding $Y$ basis sign is $(-1)^{j+1}$ times the $J$ sign. Exponent zero counts the image of $f$ on reduction, exponent two the image of $g$ on reduction. Exponent one leaves the sign unchanged. This gives (2). The same argument applies to stable Kummer images upon adjoining the free Tate module of the divisible groups.

For example suppose the following Kummer pattern is known, modulo torsion and in C16's conventions:
$$
 K_Y^-=\langle d e_1,d\beta_1,d t\rangle,\qquad
 K_Y^+=\langle s e_1,s\beta_1,(s-\theta)e_2\rangle ,
$$
where $s,\theta$ are independent additive characters, $d\ne0$ is odd, and $\tau$ independent of $d$. These hypotheses follow from the corresponding minimal primary radicals, a true nontorsion point on $E_1$ and the rank parities of §1. Explicitly take even elliptic parity on $E_1$, odd on $E_2$ and $F$, with exactly these six primary directions in total on $Y$. The resulting lower bound on the sum of ranks is $2\cdot2+1+1=6$. On $Y$, the primary radicals then equal the Kummer spaces as required.

Here $a_-=0$ by the absence of additive $t,e$ coordinates and $b_-=1$ as above. Also $b_+=2$ because $\theta z$ is a coboundary, and $s z,s b$ are independent modulo coboundaries and torsion. The latter follows by taking the restriction to the line kernel and the absence of any additive torsion Kummer on $Y$. For $J^-$ the torsion Kummers have dimension $\dim M^{G_k}=0$ under the C16 assumptions. Finally $a_+\le1$ by §5. Consequently
$$
                       k_J^-=4-a_+\ge3 .                          \tag{3}
$$
If $\dim R_J^-\le3$, then $R_J^-=K_J^-$ and $a_+=1$. Therefore (1) with $D\le1$ and $X_2$ already suffice for $\eta$ Kummer, with no matching of third digits. The rank test $\dim R_J^-\le3$ only uses the **opposite** primary pairing. A sufficient alternative without (1) is the sum of the two radical dimensions at most seven, since the joined Kummer dimension on $J$ is six and the primary radical loss is even. These alternatives require an actual simultaneous construction, still open here.

## 7. Individual parity without a prime-to-three polarization

This part extends §1 beyond the perfect integral pairing hypothesis. The calculation uses the global duality formula of `paper/prymparity.tex` and the finite quotient and stable-image facts in C03 §§3–4. It does not require finiteness of any Tate–Shafarevich group.

Let $A/k$ be one factor with the signed $\mathcal O$ action from the setup, $\chi$ the negative character, and $p:A\to A^\vee$ a $k$-polarization for which the scalar $\zeta$ acts isometrically. Write $\alpha=\lambda_A:A\to A^\chi$, and $p^\chi$ for the corresponding polarization of $A^\chi$. Use lengths over $\mathbf Z_3$ everywhere. For any isogeny $a:X\to Y$ set
$$
 s_a=\ell\operatorname{Sel}_a(X)[3^\infty],\quad
 h_a=\ell\ker a(k)[3^\infty],\quad
 d_a=\sum_v\big(\ell(Y(k_v)/aX(k_v))[3^\infty]-\ell\ker a(k_v)[3^\infty]\big),
$$
where the brackets select the three-primary group before taking length. Put $r_3(A)=\operatorname{rank} A(k)+\operatorname{corank}_{\mathbf Z_3}\mathrm{Sha}(A/k)[3^\infty]$. The following congruence includes both contributions of the polarization defect:
$$
 \boxed{\displaystyle r_3(A)\equiv d_\alpha + s_p-h_p-s_{p^\chi}+h_{p^\chi}\pmod2 .}       \tag{4}
$$
To prove this, put $G_X=\mathrm{Sha}(X/k)[3^\infty]/\mathrm{div}$ and $t_X=\ell X(k)[3^\infty]$. Write $m_a$ for the length of the cokernel on completed free rational points plus the length of the cokernel on the Tate modules of the divisible groups. These indices add on composition. The divisible groups map surjectively by any isogeny, and their kernel lengths are the second indices by Smith form. Hence the Kummer sequence gives
$$
        s_a-h_a=m_a+t_Y-t_X+\ell G_X[a].
$$
By perfect Cassels–Tate duality on finite quotients the kernel length difference for $a,\hat a$ is $\ell G_X-\ell G_Y$. Applying Greenberg–Wiles to the dual local Kummer conditions gives
$$
 d_a=m_a-m_{\hat a}+t_Y-t_X-t_{X^\vee}+t_{Y^\vee}+\ell G_X-\ell G_Y .
$$
Here the same formula works for a degree having a prime-to-three factor, taking the three-primary parts. The alternating pairing pulled back by $p$ has radical $G_A[p]$, so $\ell G_A\equiv s_p-h_p-m_p-t_{A^\vee}+t_A$ modulo two. Apply this also on $A^\chi$. Finally put $\beta=\lambda_{A^\vee}:A^\vee\to (A^\chi)^\vee$ with the dual action taken by inverse transpose. Then $\hat\alpha\beta=[3]$ and $\beta p=p^\chi\alpha$. It follows that $m_{\hat\alpha}+m_\beta=r_3(A)$ and $m_\beta+m_p=m_{p^\chi}+m_\alpha$. Substitution cancels the torsion terms modulo two and proves (4).

One may change $A$ isogenously so that $D=\ker p[3^\infty]$ is killed by $\lambda$. Indeed if the maximum $\lambda$-length is $e\ge2$, take $N=\lambda^{e-1}D$. It is Galois and scalar stable, and isotropic for the polarization commutator pairing because $\lambda^\dagger=-\lambda$ and $2e-2\ge e$. The quotient $A/N$ carries the transported polarization with three-primary kernel $N^\perp/N$. To see integrality directly, on $T_3 A$ the finite discriminant module of the transported alternating form is $D$ with its pairing. The intermediate lattice defined by $N$ is integral exactly by isotropy, and its dual is the preimage of $N^\perp$. Other primes are unchanged. A rational homomorphism integral on every Tate lattice is a homomorphism, since after clearing a denominator $n$ the resulting integral map kills the full $n$-torsion and factors through $[n]$. Positivity follows by pullback. Iterating strictly decreases $\#D$. The quotient is compatible with scalar twisting since $N$ is scalar stable. This procedure preserves $r_3$, and is needed only for computing parity. The packet argument may keep its original lattice.

For this reduced $D$, every scalar twist has canonically the same $D$ and alternating pairing, since $\zeta$ acts trivially on $D$. The same holds for $D^\chi$. Let scalar twists 0 and 1 coincide locally at all old exceptional places (include places above three and infinity). Choose a finite set containing those places and all new support. Write $L_{iv}$ for the local $p_i$-Kummer space on $D$ at $v$, and $L_{iv}^\chi$ for its counterpart on $D^\chi$. Then
$$
 s_{p_1}-s_{p_0}\equiv\sum_v\dim L_{0v}/(L_{0v}\cap L_{1v})\pmod2 .                   \tag{5}
$$
The symbols in (5) are ordinary $\mathbf F_3$ dimensions as $D$ is killed by $\lambda$. Indeed local Tate cup with the alternating pairing is symmetric, and the local Kummer spaces are maximal isotropic by duality. The image of global cohomology unramified outside the finite set in the sum of these local spaces of cohomology is self-annihilating by Poitou–Tate, since the unramified conditions away from the set are self-dual. Its kernel is independent of the scalar twist. Thus (5) follows from the parity identity for three maximal isotropics in a split symmetric space. For an elementary proof, an isometry carrying $U$ to $V$ has determinant $(-1)^{\dim U/(U\cap V)}$. In a hyperbolic basis adapted to the two subspaces it suffices to swap that many hyperbolic pairs, and the stabilizer of $U$ has determinant one. Compose two such isometries to get the identity. The same proof gives (5) with $\chi$.

In particular **every scalar change supported at split places of $\chi$ away from the old set preserves each $r_3(A)$ modulo two**. At such places the two terms of (5) for $p,p^\chi$ agree, and $d_\alpha$ is unchanged since $\lambda$ is a local self-isogeny of degree prime to the residue characteristic, with unit tangent determinant. The fixed kernel lengths $h_p,h_{p^\chi}$ cancel between twists. At all other good unchanged places the spaces are unramified and the index zero, while at the old places local isomorphisms suffice. This proves the assertion by (4). Only the parity computation on the reduced polarization uses (5). No unimodular lattice has been postulated on the original factor.

### Good inert primes and absolute reference parities

At **every** good inert place $v\nmid3$ newly ramified by the scalar twist the total change in $r_3(A)$ in (4)–(5) is $\dim A\bmod2$. This includes nonsemisimple residual Frobenius. To see this let $M=A[\lambda]$, $M'=A^\vee[\lambda]$ on the reduced model, and $W=pM$. These are unramified and unchanged as residual modules. Write $F$ for their Frobenius. Before the switch the local spaces for $D,D^\chi$ are unramified and the $\alpha$-index is zero. Afterwards inertia contains a scalar $\zeta$ and acts through the scalar group. Thus the rational three-primary torsions locally on source, target of $p$ are precisely $M^F,(M')^F$. Local Kummers at a non-three place come from torsion since the open formal subgroup is pro-residue-characteristic. For $x\in(M')^F$, its $p$-Kummer has zero inertia if and only if $x\in W^F$. Indeed the cocycle on inertia is $(\zeta-1)y$ on a scalar generator, with $p y=x$ and $y$ chosen three-primary. This vanishes exactly when $y\in M$, since $\zeta-1$ is a unit times $\lambda$. The freedom in $y$ lies in $D$ and does not affect the test. Consequently the local cost in (5) is $\dim(M')^F-\dim W^F$. Use $-F$ instead of $F$ for the other sign. The local cost from $d_\alpha$ is $\dim M^{-F}-\dim M^F$.

Cartier duality for $\alpha$ gives $M'\simeq M^*$ with ordinary linear dual since the two copies of $\chi$ cancel. Thus the $M,M'$ terms cancel in parity. Furthermore $W=M/D$ carries a perfect symmetric invariant form. It is obtained from $M\times M'\to\mathbf F_3$ by inserting $p$ in the second slot. Symmetry follows from skew-adjunction of $\lambda$ against the alternating three-pairing. Explicitly on geometric points lift $x,y\in M$ to $x',y'\in A[3]$ with $\lambda x'=x,\lambda y'=y$; then up to a common choice of sign the form is $E_p(\lambda x',y')=E_p(\lambda y',x')$. Its kernel is $D$. The skew-adjoint endomorphism $F-F^{-1}$ of $W$ has even rank and kernel $W^F\oplus W^{-F}$. Hence the remaining parity is $\dim W\equiv\dim M=\dim A\bmod2$, since $D$ is symplectic and even-dimensional. This proves the claim.

If $D\simeq D^\chi$ by a Galois-equivariant similitude, there is also an absolute old-place formula. In (4) the two $h$ terms cancel and one can apply (5) **directly** between the systems of $p$ and $p^\chi$ under this identification. Thus when every old local term is repeated twice as in `properprecision:odd`, all old contributions cancel. The good unramified terms vanish and each new inert place contributes $\dim A$ in parity by the preceding calculation. This includes all two-dimensional $D$ with $D\simeq D^\chi$, since any linear isomorphism then scales the alternating form. Without an identification the relative parity formula still holds, but the initial $s_p-s_{p^\chi}$ must be accounted for separately. In particular the relative parity of two odd-dimensional factors cannot be changed just by adding good support.

## 8. Common gaps and nonperfect integral lattices

Let each distinct factor $A_i$ of §1 have an integral polarized lattice $L_i$ with perfect dual lattice $L_i^\#$, allowing $i_i:L_i\to L_i^\#$ noninvertible at three. Use the actual dual Selmer presentations and recording hypotheses of `notes/fano-nonunimodular.md` §§1–2,4–5 on every factor. It is unnecessary here to infer the parity on one lattice by subtracting other factors from the total. In a sufficiently wide chosen gap,
$$
                         \dim H_{L_i}\equiv r_3(A_i)\pmod2          \tag{6}
$$
for **each** factor, with no finiteness assumption.

Here is the gap argument. For an arbitrary one of the lattices use the two-sided homogeneous Smith decomposition of its dual testing matrix after actual torsion is discarded. At length $2j$ look at a single fixed sign, so the ordinary Selmer is that for $3^j$ on a fixed $A_0$ equal to $A$ or $A^\chi$. Across a gap of integers $2j$ the length of the Selmer modulo torsion Kummers has constant first difference $h=\dim H_L$. Each long homogeneous column contributes $j$, whichever its sign. A short pivot of order $a$ contributes the homogeneous part of $\lambda^{2j-a}\mathcal O/\lambda^{2j}$, of constant length. The columns count true classes by the torsion-division argument in the source §3, also `notes/fano-three-stage.md` §8. The same length by the Kummer sequence is
$$
                         j\,r_3(A_0)+\ell G_{A_0}[3^j].
$$
For a finite abelian three-group $G$ write $n_j(G)=\ell G[3^j]-\ell G[3^{j-1}]$, the number of elementary lengths at least $j$. It follows that $n_j(G_{A_0})=h-r_3(A_0)$ across the inner gap.

The polarization pairing on this finite group has radical $K=\ker(p:G_{A_0}\to G_{A_0^\vee})$ killed by $3^e$ for a fixed integer $e$ bounded by a denominator of the inverse polarization. Its quotient has perfect alternating pairing. Thus $n_j(G_{A_0}/K)$ is even. For instance, a maximal-order element pairs primitively with another such element and the resulting hyperbolic pair splits off orthogonally, proving paired elementary lengths by induction. The surjections $G_{A_0}\to G_{A_0}/K\to 3^eG_{A_0}$ yield
$$
       n_j(G_{A_0})\ \ge\ n_j(G_{A_0}/K)\ \ge\ n_{j+e}(G_{A_0}).
$$
Indeed $n_j$ is the dimension of $3^{j-1}G/3^jG$. Choose the gap wide enough for $j,j+e$ in its interior. The two ends coincide, giving (6), because $r_3(A_0)=r_3(A)$ by isogeny.

Consequently the single stopping construction of §§1–3 applies also to **multiple distinct nonunimodular factors** with any multiplicities. For precision, enlarge the constant $d_1$ of the source §2 to bound all lattice losses and all $2e+2$ above. Use common $u=10(d_1+R+1)$, $b>10u$ odd with the required order saturation, $B=b+5u$, $p>b+20u$, and simultaneous gaps $[\ell-4u,\ell+4u]$ on all paired presentations. There are only boundedly many nonpacket pivots. The rational operator tuples now prescribe independent invertibles $L_i^\#\to L_i$ on reduction after division by the same recording power. Each old and switched packet inclusion is compared through $u$ on every distinct pair, and all marked projection identities through $q$ are compared at the same time. Use the dual rows on $L_i^\#$ to remove low pivots and the additional high rows on $L_i$ to constrain actual solutions. In particular, with the notation of the source §§4–5, the packet equation controls **$i_{i,P}y_P$** to precision $p-b+R$, and the opposite cross in the additional rows has right factor $i_{i,P}$. Hence the effective form on the high space has the ordinary skew-Hermitian target after the displayed weight division, with no denominator loss in its first $R$ digits. Apply the same simultaneous character calculation as in §2 to those targets. The individual parity at the origin is (6) and is retained on all terminal assignments by §7, since the terminal switches are split. The proof uses no identification of residual dual lattices. The arithmetic lower bound of §1 is still needed whenever $k_i\ge2$.

## 9. Finite checks and sharpness

`check.py` checks (2) on all 46,656 signed exponent patterns of rank six. It tests the inert parity formula on 15,984 upper triangular Frobenius extensions with two-dimensional symplectic $D$ of multiplier $-1$ and orthogonal quotient of dimension one or two. In 7,056 sign-tests the local inertia comparison has a strict intersection effect. It also checks the following two abstract boundary examples for §5. Write $J(x,y)=x_1y_2-x_2y_1$.

* Take $H=0$, $A^\pm=\mathbf F_3^2$ with pairings $J/3$, $\lambda_+(x)=(x_1,0)$ and $\lambda_-(x)=(0,-x_2)$. They are negative adjoints and both compositions are zero. Here $D=0$ on the finite quotients, yet a nonzero $\eta$ admits a length-two lift, with opposite finite primary radical of dimension one.
* Take $A^+=(\mathbf Z/9)^2$ with $J/9$, $A^-=H^-=\mathbf F_3^2$ with $J/3$, $H^+=0$. Use reduction and multiplication by $-3$ for $\lambda_+,\lambda_-$ and for $f_+,g_-$, respectively. All other maps to and from $H$ and its $\lambda$ are zero. The negative adjoints and the two compositions have the required values. The opposite primary radical in the finite group is zero, but $D=2$ and nonzero $\lambda^2 x_3$ occurs.

These are finite-group tests of implications, not realizations of the local Selmer diagrams.

## 10. Terminal low-dimensional case of C24

Use the C16 frame from §§5–6. Assume on the **same terminal twist** the dimensions and actual spaces of C24/grassmann.md (1), a length-two lift $X_2$ of $\eta$, and the genuine $d$ on $E_1^-$ from the norm input. Use three-primary finiteness as in §5. Write $A_i,B_i$ for the additive and odd first Selmers including torsion, and $D_i,K_i$ for their local conditions. Here $A_1=\langle s\rangle$, $B_1=\langle\tau,d\rangle$, $B_2=\langle\tau-d\rangle$, $A_F=0$ and $B_F=\langle\tau t,dt,(\tau+d)e\rangle$, with $A_2$ containing $s-\theta$. Assume the scalar inertia detecting torsion throughout.

Then $H^-[\lambda]=0$. On the repeated elliptic curve $d$ is actual, so the odd first group has no finite image. Its additive first group modulo torsion has dimension one, so it too has no finite image, by evenness of the combined finite first-kernel dimension. On the second elliptic the entire odd first group is torsion Kummer. The surface has one remaining odd direction and zero additive directions, so its finite first kernel is zero by the same evenness. The evenness follows from adjunction of the two $\lambda$ maps on the finite groups, whose image orders agree while each entire group has square order.

Assume also that $s-\theta$ is genuine on $E_2$. This is automatic if $\dim A_2=1$ and follows likewise if its primary radical is the indicated line. For $\dim A_2=5$ it is **not** enough that $H^-[\lambda]=0$ or that the indicated letter simply lie in the primary radical. For example the two $A$ groups of the second countermodel in §9 viewed on $E_2$ have zero odd first kernel but nonzero $\lambda H$.

Under these assumptions $f x_2=0$ for the image $x_2\in A^-$ of $X_2$. Indeed the surface and the two first elliptics have zero finite groups. On $E_2$, the projected two-letter cochain is $\lambda(s-\theta)$ by the C16 table (up to the fixed sign). Moreover $f S_J^-=0$ even on full first Selmers, since $A_F=0$ forces both scalar additive coefficients of $Q,R$ to be zero. Here $R=t-\beta_1$. Thus the whole conclusion follows as soon as the obstruction of $X_2$ kills $R_J^-$. To check this, the argument in §5 shows $x_2$ is in $\lambda A^++A^-[\lambda]$, so write $x_2=\lambda x_3+a$ with $a$ in the second summand. Then $f a=0$, hence $\lambda f x_3=0$, so $f x_3=0$ by $H^-[\lambda]=0$. Consequently $[\eta]=\lambda x_2=\lambda^2 x_3=g f x_3=0$. This uses neither a specified extension of $X_2$ nor any bound on the size of $R_J^-$.

### The odd coefficient of every opposite tester

Use the notation of `notes/fano-neighbor.md` §1 for the simultaneous neighbor $U=\langle z,b\rangle$, $V=\langle Q,R\rangle$. Thus $D=J/U=Y/V$, the quotient maps are $u,v$, and the map $j:D\to D^{\vee\chi}$ is induced by $\lambda$. On the signed Tate lattices $T_J,T_Y$ it uses $\lambda(T_J+T_Y)\subseteq T_J\cap T_Y$. In particular
$$
 \lambda_J=\hat u^\chi j u,\qquad
 \lambda_Y=\hat v^\chi j v,\qquad
 f=\hat v^\chi j u ,
$$
also after twisting. The kernels of $ju,jv$ are $U^\perp,V^\perp$ on the corresponding first groups. The two quotients by $U,V$ are identified via the middle line generated by $y=e-e_2$ modulo $Q,R$.

Since $f S_J^-=0$, every opposite first class has a cocycle representative
$$
                     W=y r+b q+z c,
$$
where $r$ is odd, $q$ additive and $c$ may have differential $d\cup r$. Its literal $h,b^*$ entries vanish because the $F$ projection via $f$ takes values in the constant first module with zero Selmer, where even coboundaries vanish. At each place $W$ is locally Kummer for $(ju)^\chi$ since its coefficients lie in that kernel and its image in the local Weil–Châtelet group is zero. Thus $r$ is locally Kummer for $j^\chi$. Every such local Kummer lifts to one for $(jv)^\chi$, by taking the same local point in $D^\vee$ and a geometric preimage. In particular there are local classes satisfying
$$
       a_1,p\in K_1,\qquad a_1-r\in K_2,\qquad
                    (p,a_1+r)\in K_F .                           \tag{7}
$$
Indeed a preimage of $r y$ has the form $a_1 Q+p R+r(e-e_2)$. The sign of $\beta_1$ is immaterial in (7). The statement uses local Kummer functoriality only, so it applies also at nonsplit and newly chosen places. It asserts local existence of $a_1,p$, not global existence.

Suppose the odd scalar Selmer for the local projected conditions (7) is contained in $\langle\tau,d\rangle$. One sufficient (stronger) criterion is that the additive scalar Selmer for $D_1+D_2$ equals $A_1+A_2$. Indeed (7) gives $r\in K_1+K_2$ locally, and the excess dimension of the odd Selmer for these sums over $B_1+B_2$ equals the corresponding excess for the additive sums. This follows by adding the Greenberg–Wiles formulas for sum and intersection and subtracting those for the two original local systems; the local dimensions and invariant terms cancel. One can instead impose the smaller conditions (7) directly as in C24.

The $d$ component of $r$ can be removed by the coboundary of $h$, which changes $q,c$ as well. The $\tau$ component can be removed by a **genuine Kummer**. Take a compatible completed Kummer $D_*$ of a genuine point with first letter $d$ on $E_1^-$, and the actual axis map $w:E_1^-\to J^+$. The class of its first image $zd$ is zero by the coboundary of $y$. On cocycles adjust the first representative by that coboundary, lifted using any $\widetilde y$, and divide by $\lambda$. The resulting $W_0$ is a genuine opposite Kummer. On points this is exactly divisibility of the image point by $\lambda$ from the first Kummer sequence, and the cochain division with any chosen lift has the same property up to a torsion Kummer. At a retained scalar inertia generator with $d=\theta=0$, the $wD_*$ contribution after division lies in the $z$ direction, whereas the coboundary contributes a nonzero multiple of $y$, because $(\zeta^i-1)/\lambda$ is a unit for $i=\pm1$. Thus the $r$ component of $W_0$ has nonzero $\tau$ coefficient under the stated bound. It follows that to test $R_J^-$ it is enough to test **pure additive** representatives $q b+c z$. This conclusion requires no separate inertia or place restrictions on the comparison at (7).

### Extra constraint specific to the radical

Here is a refinement from the two-letter suggestion by C24. For $W=q b+c z\in R_J^-$ choose a length-two lift $W_2$ with this literal upper digit. The first digit of $fW_2$ is zero. Its shortening to $Y^-$ is a first Selmer cocycle of the form $a Q+p R$. Indeed use $qB+c w$ as the integral lift of the first digit. Multiplication by $\lambda$ sends that lift into $\lambda^2 T_Y$, leaving just the $h,b^*$ entries of the correction in $Q,R$. Now $a$ belongs to $\langle\tau-d\rangle\cap\langle\tau+d\rangle=0$, and $p\in\langle\tau,d\rangle$. Remove its $d$ component by adding a multiple of $\lambda\eta$ to $W_2$. Remove its $\tau$ component by a coboundary of a lift of $b^*$. In fact $f b^*=R$ with a suitable integral lift, and the first torsion digit on $R$ is exactly $\tau R$. This operation changes $W$ only by a multiple of $\theta z$ as a cocycle. We can choose the cochains literally as stated since for the odd scalar first kernel every residual coboundary is a multiple of $\chi-1$, and any remaining $R$ coboundary after shortening is removed by the coboundary of a multiple of $\lambda b^*$. The same holds for $Q$ using $\lambda h$.

Now $W_2$ takes values in $\lambda T_Y/\lambda^2 T_J=\ker f$ in the length-two realization. In particular its image
$$
      C=(W_2/\lambda)\bmod (\lambda T_J+\lambda T_Y)
                      \in M_Y/V
$$
is an additive cocycle. This is the quotient $\ker f/\ker u=\ker(\hat v^\chi j)$; the full $\ker f$ is larger and one must take this quotient. Write
$$
                      C=c e_1+q\beta_1+r' y\pmod{Q,R}.
$$
Indeed the remaining correction to $W_2$ has $h,b^*$ entries zero after the preceding adjustments and the $z,b$ entries vanish on this projection. Its $y$ entry is $r'$. The cocycle is locally Kummer for $\hat v^\chi j$ by projection from $\ker f$, and hence lifts locally to a first Kummer on $Y^+$ via $v$. In particular at every place there are local additive classes $x,u'$ with
$$
      c+x\in D_1,\qquad x-r'\in D_2,\qquad
      q-u'\in D_1,\qquad (u',x+r')\in D_F.                         \tag{8}
$$
This establishes a test on just three **global scalar** classes $c,q,r'$, with the local witnesses in (8) allowed to vary independently. It does not assert there is a global lift to $Y^+$, which would require an additional dual Selmer obstruction. A sufficient further restriction is that every triple in (8) have $c\in A_1+A_2$ and $q\in A_1+\langle\theta\rangle$, together with the third-digit match against $\theta$ from §5. In that case the $c$ part pairs to zero by the genuine $s,s-\theta$ contributions via adjunction along $w,w'$, the $A_1$ part of $q$ via $B$, and the remaining part by §5.

## 11. Subsequent results and tests

The first integrated wild comparison, including correction of the earlier two-prime exchange, is audited in `wild-audit.md`, `wild-integrated.md` and `norm-audit.md`, with finite tests in `wild-check.py` and `wild-integrated-check.py`. The order-nine diagonal branch led to the obstruction of `ordered.md`, a fourth-test calculation in `triple.md`, `phi.md`, `fermat.md`, and the ordered extension method `artin.md` paired with C14/branch-field.md. The toric equality in `fermat.md` determines the residual tame contribution but does not cancel the remaining opposition sum of C29/reciprocal.md. The paired extension method is conditional on two ordinary Schinzel prime steps, graph and local hypotheses, and the indicated finiteness assumptions.

A separate two-additive-character family in `additive.md` has a degree-eighteen polynomial over the working field, with one ordinary Schinzel prime. It preserves both ordered scalar directions simultaneously. The local algebraic formulas were checked on 3,276 admissible finite-field triples (`additive-check.py`). C05 uses this in the scalar ordering analysis.

For an extra independent scalar quadratic sign the direct method of `nu.md` retains that sign and uses the existing nonnormal cubic norm prime theorem. It supplies two independent relaxed localization choices, the ordered norm signs, and controls the primary, secondary and fourth tests under the exact input hypotheses there. §§9–10 include C13's extra primary trick for missing projected directions, and the full symmetric case. `nu-check.py` verifies both elementary retention systems and 2,160 tests of the signed group, product, conjugation and commutator formulas. The local graph and index applications are separate and provisional in C13/direct.md and the C20 positive-index work.

The expanded wild proof has a separate profile and input audit in `additive-audit.md`, including 27 representative schedules and 5,346 witness and cancellation checks by `profile-check.py`. The later all-negative secondary comparison and cyclotomic nonvanishing require their own arguments.

For the cyclic quartic rotation, `c4.md` gives a simultaneous order and terminal transfer conditional on one ordinary Schinzel prime and the stated local, graph and finiteness inputs. The companion local choices are C20/positive-c4.md §§6–9. The transfer forces vanishing of the central Frobenius reading at the unprescribed prime by global reciprocity. See `c4-check.py` for finite algebra checks.

For the H₃ case with scalar lengths $2,2b$, $b\ge2$, C28/packet.md gives a self-dual four-dimensional auxiliary lattice and exact matching criterion. In `packet.md` §§1–7 the common scalar ordering, graph, primary, secondary and fourth calculations use only its two moving directions. Section 8 handles a missing scalar quotient even when it forces extra pure first rows. The crucial input is the nonzero local second-letter comparison $\varphi$ in (15), supplied by the torus in C28/packet.md. Section 9 gives the two single-twist schedules for the compact and active negative-short cases subject to those local inputs, C13/packet.md and the indicated finiteness and analytic assumptions. Finite graph and coefficient tests are in `packet-check.py`. C28 has also checked the graph counts and primary transfer.

The positive-short local argument in `positive.md` §§1–4 separates potentially toric or ordinary reduction. The label arguments use the specified principalization hypotheses. For the compact all-cube case §5 proves the induction of the integral Frobenius involution along the packet isogenies, including the cubic self-test from C13/formal.md. The initial good model, exact torsor-coordinate comparison, and local first and higher Kummer assertions still require the companion local work. The next test is to control compact ramified movement at three, where the same unramified torsion argument is unavailable. None of these local lemmas by itself proves the full H₃ case.
