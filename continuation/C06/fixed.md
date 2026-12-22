# C06 L. Fixed character at conductor three

Use snapshot 8983a79, C07 §§2 and 4, C08 §1 (“A direct two-parameter construction”), and additive characters throughout. This is a continuation of C06 K. It needs the same geometric, cohomological, prime comparison and finiteness inputs as K, including the signed central comparison in C07 §4.5. In addition assume the simultaneous two-norm with relative linear outputs estimate of `notes/reverse-twonorm.md` §§1–3 with the fixed governing fields below, including arbitrary finite lists of searches. The finiteness used is that of the 3-primary Tate–Shafarevich groups of the elliptic curves and principally polarized abelian surfaces involved. The numerical and analytic estimates of the draft are inputs here. No claim of unconditional solubility is made.

**Claim.** Let $d=-2,\ U=[-9]\ne0,\ h=u=0$ over $\mathbb Q$, in the exchanged frame. Assume everywhere local solubility and $w\ne0$ unramified at $3$. Under the inputs just specified the surface has a rational point. Together with K this covers both behaviors at three in this case.

The key difference from using a varying $\gamma$ is that now $\gamma=-w$ globally. This allows the common CM scalar groups to have dimension one on **both** sides even if $w$ vanishes at three. The price is that changing a relative linear output can test $r_2-r_1$ only. We handle the lost diagonal by a fourth scalar pair and a fixed primitive.

## 1. Parameters and local choices

At any $q\ne3$ ramifying $w$, the valuation argument of C07 §4.3 gives $U=0$ locally, since here $u=0$. At every other $q\ne3$ the cup of $U,w$ vanishes by unramifiedness. Reciprocity and the nonzero valuation of $U$ at three then force the unramified $w_3$ to be zero. In particular $U\cup w$ is globally zero as a cohomology class. Fix a continuous cochain $J$ over $\mathbb Q$ with
$$
                          dJ=-U\cup w .
$$
It has sign coefficients. Include its ramification in the fixed set of places. All the characters, cochains, and extensions used for preliminary prescriptions are fixed independently of the final prime search.

Use an imaginary quadratic working field $k$ as in C07 §4.2, split at three and at the ramified primes of $w$, and with completions containing $\zeta$ at any other sufficiently small rational primes different from three. Write $K=k(\zeta)$, $j=\sqrt{-3}$, $\operatorname{Im}(x+jy)=y$ and $L/k$ for the cyclic extension of $w$. All nonzero constants retain their orders since $[k:\mathbb Q]=2$, and $K/k$ is quadratic.

Take $C\in K^\times$ of norm one and class $-w$, by replacing any representative $B$ of $w$ by $B/\bar B$. For $s,d'\in K$ use
$$
 \begin{gathered}
 B=Cs^3,\qquad A=C(d')^3,\qquad G=\operatorname{Im} B,\quad H=\operatorname{Im} A,\\
 R_i=\operatorname{Im}(\zeta^i s\bar d'),\qquad
 R=\operatorname{Im}(B\bar A)=-12R_0R_1R_2,\\
 T=[GHR],\qquad M_0=T+U,\qquad c=[H/R],\qquad \gamma=-w.
 \end{gathered}
$$
The $R_i$ here are scalar linear forms in $s\bar d'$, unrelated to a torsion basis. The identities are literal since $N(C)=1$. Both cubic forms have root field $L$. C08 gives the actual paired tangent ratios
$$
                     h_+=BH/R,\qquad 1/\bar h_+,\qquad
                     1+h_+=AG/R
$$
and the coordinate $Z=-sd'/R$ for the first point at coefficient $C^2GHR$. In particular $[h_+]=\gamma+c$. Conversely one can realize any such local ratios off the vanishing loci, using the local inverse of C08. A small perturbation preserving classes and points modulo three suffices on the vanishing loci. Changes of $s$ by cube roots of unity allow the required local point choice when needed. The first root choices will be specified in §6.

Use $m=6,12$ at the two copies of $\mathbb Q_3$ as in C07 §4.2. One can take the two ratios from that construction with its norm-one coefficient close to $1$ but nonreal. They have $T=[3]$, $M_0=0$, $c$ a noncube unit and $\gamma=0$, as required. At any ramified place of $w$ away from three use the **last** choice of C07 §4.3, in both copies. Thus $T=w$, $c=\gamma=-w$ in the chosen component, and $h_+,\bar h_+$ are near infinity of classes $w,0$ respectively. This has the necessary actual local lower compatibility by that subsection. At all other old places use unramified data, taking $G,H,R_i$ units wherever the coefficients are units. At a split place use one component of $s$ small and the other a unit. With $d'$ a unit in both components, this keeps $G,R_i$ units, and one chooses $d'$ to keep $H$ a unit. Even over the residue field of order four this last assertion holds when $w\ne0$, since a projective zero of $H$ would split $w$. If $w=0$, first absorb the local cube $C$ into both inputs. One may take $s,d'$ reducing to opposite coordinate axes in the split algebra, which keeps all the forms units. When $w\ne0$ is unramified the valuations of $C$ are zero modulo three after choosing a unit representative locally, achieved by absorbing cubes into both inputs. Use norm-one cube roots for this rescaling, so that $R_i$ are unchanged. At nonsplit places away from three the residue field can be assumed sufficiently large whenever such a choice is needed. Avoid the finitely many forbidden directions. At these unramified choices the upper and lower data are unramified, including the actual points. Good reduction, or the unramified calculation of the draft, applies. The constant CM curves have good reduction also at two, by the integral models of C07 §2.

At added split good places take $w=0$. Absorb a norm-one cube root of $C$ in $s,d'$, and write $S,D$ for the ratios first component divided by second component of the two resulting units. The following choices will be used.

* In type $H$ take $D$ close to $1$, $S$ avoiding $\mu_3$. Only $H$ has a zero, $c=T$ and the paired ratios before negating the conjugate are both near $0$.
* In type $G$ take $S$ close to $1$, $D$ avoiding $\mu_3$. Only $G$ has a zero, $c=0$ and the two ratios before negation are near $-1$.
* In type $R$ take $S/D$ near $1$, $D$ avoiding $\mu_3$. Only $R_0$ has a zero, $c=-T$ and the ratios before negation are near infinity.

These assertions follow by reducing $B,A$ or $B/A$ to a scalar cube, as in C08. In each case the ramified class $T$ is arbitrary by adjusting the vanishing factor; the zero is simple. The first Kummer conditions hold since $\gamma=w=0$ and $c=0,\pm T$. For the lower equality at $G$, the paired points are near the origin. Their chosen lower entries sum to a multiple of $T$, removable by the unramified projected branch and the line $T+U$. At $H,R$ the two points before negation are near the same flex on the common local model. Thus their difference is zero modulo three, and first-division offsets change their summed lower entry only by multiples of $T$. These are available in the projected branch. This applies also when $U=0$. The same arguments after quadratic restriction and corestriction give the good terminal calculations. In particular at an inert $G$ prime the unramified $U$ is zero and the sign scalar condition contains $T$.

At either $H$ or $G$ the three unit classes $[R_i]$ can be set arbitrarily **before** tuning the ramified $T$. Indeed the three residue linear forms have sum zero and give an isomorphism of a two-dimensional space with this plane. At $H$ vary the two components of $s$ with $d'$ scalar in the normalized coordinates, and at $G$ vary $d'$ instead. The equations $a_0z_0^3+a_1z_1^3+a_2z_2^3=0$ for any three prescribed classes have a point off the finitely many forbidden lines for sufficiently large residue field, by the Hasse bound and the smooth diagonal cubic. Exclude as well the zeros of the other nonsmall form and of the components. This leaves $D$ reducing to $1$ in the $H$ case. This elementary freedom is useful for all the terminal rays.

## 2. The four scalar pairs

Write $X,Y$ for sign and ordinary CM scalar groups at $T$, and $X_0,Y_0$ at $M_0$. By C07 §4.1 the pure first sign and ordinary branch conditions $X_1,Y_1$ are the same as the respective scalar conditions for **both** CM curves at $\pm c$. For this assertion we use only noncube units at the two $3$-adic places, the common ramified line of $c$ at split nonzero $c$-valuation, and the unramified conditions elsewhere. The branch second projections are contained in the same groups. Its two local sign torsion columns are $(c,0),(U,c)$.

Let $Y_d$ have local condition $\{y:(y,y)\in\mathcal D_v\}$ with $\mathcal D_v$ as in reverselower:test. Let $X_d$ have the local Tate annihilators. At either $3$-adic place the first projection of the ordinary branch condition is full. Indeed the sign columns span a plane and their first entries are independent, so the sign plane has zero intersection with the pure second axis. Also $Y_{0,v}$ is full. Hence $Y_{d,v}$ is full and $X_{d,v}=0$. At ordinary unramified sites $Y_{d,v}$ is unramified; the same holds at type $G$ since the branch is unramified there and one can take $t=y$ in reverselower:test. At any split ramified $c$ with $U=0$ the condition is the line of $c$. At a split good ramified $c$ with $U\ne0$ unramified it is
$$
              H:\ \langle U-c\rangle ,\qquad
              R:\ \langle U\rangle .
$$
Indeed after identifying signs the ordinary branch plane is spanned by $(c,0),(U,c)$. Writing $y=a c+bU$, necessarily $t=b c$, so $(a-b)c+bU$ must lie on $\langle T+U\rangle$. The two cases give $a=2b$ and $a=0$ respectively. At all these split sites the sign annihilator is the same line.

Before the seven terminal primes the indices $\dim X_*-\dim Y_*$ are
$$
        (1,\ 0\text{ axis},\ {\rm companion},\ d):
                     \quad 0,\ -2,\ 2,\ -2 ,
$$
where the first entry refers to the branch scalar pair, not to the companion. Indeed the global and complex terms total $-2$ over our quadratic field. Each $3$-adic place adds $1,0,2,0$ respectively by C07 §4.1 and the preceding calculation. The only changes away from three before the terminal primes are at split sites of local dimension one, or unramified. Two inert terminal $G$ primes will add $2$ to the second and third indices only.

## 3. Protected classes

All private supports are split good primes, with $w=0$, and sufficiently large. Use the generator and Poitou–Tate prescriptions of reverseupper:probes. At each new set of places require all prior protected classes to vanish unless specified otherwise; new characters vanish at the earlier places except for the explicitly prescribed restrictions. In particular $J$ is unramified outside the initial places and every new ordinary character is zero there. An ordinary class supported at two new primes with opposite nonzero inertias and zero earlier restrictions is obtained by taking identical readings on all sign classes unramified off the previous set, then applying the localization criterion of reverseupper. This does not prescribe its unramified parts at its support. Tune $T$ after those parts are known.

First use five successive common sign generators $\delta_i$ at five private type $H$ sites with $U=0$, as in reverseupper:probes. At the first four take also the single-prime ordinary characters $\psi_i$ of that construction. Reciprocity makes the ramified lines coincide. Put $T=c=\delta_i$ and
$$
                   \Delta=\langle\delta_1,\ldots,\delta_5\rangle,
                        \qquad P=\langle\psi_1,\ldots,\psi_4\rangle .
$$
At the first three sites prescribe the three $R_i$ evaluations against $\psi_i$ to give the respective unit rows of a $3$-by-$3$ identity in the order $R_0,R_1,R_2$ after reciprocity. At the fourth make them all zero. The freedom in §1 applies also after fixing $\delta_i$. At the fifth no ordinary character is needed.

Introduce four sign generators $\alpha_1,\ldots,\alpha_4$ at private type $G$ sites with $U\ne0$, and take $T=\alpha_i$. Each belongs to the companion only. The others vanish at each such site, so the pairwise cups needed for the signed central tests are trivial.

Introduce the following ordinary characters, all with $U\ne0$ at their supporting primes.

* $\psi_{01}$ uses an $H,G$ pair of sites with $M_0=\psi_{01}$; $\psi_{02}$ uses a $G,G$ pair with $M_0=\psi_{02}$. Only the omitted-axis group admits these. At the latter pair choose $[R_i]=0$ for all three forms. The first character has a nonzero old sum of pairings with $c$, by the single site $H$ where $c=\psi_{01}-U$.
* $\beta$ uses a $G,G$ pair with $T=\beta$. Only the companion group admits it. Take $[R_i]=0$.
* For $\xi_1,\xi_2,\xi_3$ use three separate $H,H$ pairs with $c=T=U-\xi_i$. Only the diagonal group admits each. Choose $[R_i]=0$ for all three forms at these pairs. At the first two pairs require in addition $J(\operatorname{Frob})=0$, with the Frobenius lifts specified before choosing local embeddings. This is possible even after all the abelian prescriptions over $K$. Indeed $U,w$ restrict to independent characters over $K$ by their opposite involution signs, and on $G_K$ a commutator has $J$ value the determinant of the readings on $U,w$ up to sign. Its powers alter no abelian reading, including the two-prime data. At these sites $w=0$ and $J$ is then the zero local cochain. In §6 we use the cube root of $C$ induced by these same embeddings to impose $D$ close to $1$.
* Add one type $R$ test with $\xi_3\ne0$, $U\ne0$ and the other protected classes zero. The unramified $\xi_3$ lies on $\langle U\rangle$ here. Thus the old sum with $c$ for $\xi_3$ is nonzero: the two preceding $H$ contributions sum to zero by reciprocity on $\xi_3,U$, and the new $R$ site contributes nontrivially. This is possible since $\xi_3$ has private support.

One final private pair provides a sign class $\delta$ for the diagonal group and an ordinary class $\eta$ for the companion. At a fresh $H$ prime $v$ with $U\ne0$ take $\delta$ a generator trivial at the preceding places and put $c=T=U-\delta$. The sign class is admitted in $X_d$ alone. Require $\eta_v=c$ in the chosen split component and $\eta$ zero at preceding places. One more supporting prime $v'$ of type $G$ suffices. In detail prescribe nonzero inertia of $\eta$ there and choose its readings on the space of sign classes unramified off the preceding set together with $v$ to cancel
$$
                       b\longmapsto\operatorname{inv}_v(c\cup b).
$$
The evaluation is a nonzero multiple of the desired reading at $v'$. It gives $U\ne0$ and $\delta\ne0$ there, since both pairings at $v$ are nonzero. Previously protected readings are zero and $w$ is required zero independently. Poitou–Tate gives $\eta$ with the stated local restrictions. Use $T=\eta$ at $v'$. Take all $[R_i]=0$ at $v,v'$. Thus $\eta$ is admitted by $Y$ only, and the old sums against both $T$ and $c$ vanish. The unramified $\delta$ at $v'$ remains admitted by $X_d$.

At any later site changing a local condition require all protected classes to vanish. The opposite signs of ordinary and sign classes over $K$, and the private supports, give all the indicated simultaneous Chebotarev choices as in reverseupper. The constant $U$ is excluded from all four sign groups by the two places over three for $X_1,X_0,X_d$ and by any type $H$ with $U\ne0$ for $X$. The ordinary constant $w$ is admitted in all four, by the original choices.

## 4. Cuts, rays and terminal ranks

The preterminal targets are
$$
\begin{array}{c|ll}
             &\text{sign}&\text{ordinary}\\ \hline
 1 &\Delta&\langle w,P\rangle\\
 d &\Delta+\langle\delta\rangle&\langle w,P,\xi_1,\xi_2,\xi_3\rangle\\
 0 &\Delta&\langle w,P,\psi_{01},\psi_{02}\rangle\\
 T &\Delta+\langle\alpha_1,\ldots,\alpha_4\rangle&
                           \langle w,P,\eta,\beta\rangle .
\end{array}
$$
First cut pairs $1,d$ simultaneously by type $H$ with $U=w=0$. On each side the intersection of the prohibited evaluation span with a group is exactly its protected target, by the private exclusions in §3. For an oversized pair the index implies both sides are oversized. Thus simultaneous nonzero readings on every oversized side are possible by avoiding at most two proper subspaces in each sign. The transverse-line argument of reverseupper shrinks the pair by one on both sides. For a pair already at target, zero evaluations leave at most one forbidden ramified line to avoid growth. These changes preserve the other targets. Next cut pairs $0,T$ simultaneously by type $G$ with $U=w=0$, using the same argument. This preserves the first two pairs since their conditions stay unramified.

We need two **inert** $G$ outputs, two **split** $H$ outputs and three **split** linear $R_i$ outputs. Here split and inert refer to $K/k$. All must split $L/k$. We verify compatibility of the fixed rays.

For each $R_i$ the sum of old local symbols against $w$ must vanish. At the ramified places of $w$ we can arrange $R_1$ and $R_2$ to have the same cube class. In fact
$$
 (S/D)^3=h_+(1+\bar h_+)/\big(\bar h_+(1+h_+)\big)
$$
for the component ratios of the unnormalized $s,d'$. The right side is close to $1$. Choose the ratio near $1$ using cube roots of unity, so $R_1/R_2$ is near $-1$. This choice does not obstruct matching the actual paired points: multiply the relevant components of $s,d'$ by reciprocal roots of unity, preserving $sd'$ and changing $S/D$ by an arbitrary cube root of unity. The new representative of $R$ is unchanged. At other sites with $w\ne0$ all $R_i$ are units and $w$ is unramified. The three total symbols therefore have the second equal to the third. Their sum is zero, since $R=-12R_0R_1R_2$, $[R]=[H]-c$, $H$ is a fixed constant times a norm from $L$, and $w\cup c$ vanishes at every old place. Include the support of all fixed constants in the old set here and below. Thus all three totals agree. Scaling $s$ by a local scalar at a single ramified place shifts the three sums equally and arbitrarily without changing the classes or the actual paired points; take them all zero. Such a place exists since $w\ne0$ over $\mathbb Q$ and $w_3=0$.

Any required changes to the five quadratic products on $G,H,R_0,R_1,R_2$ can be made separately at large good inert sites with $w=0$. Absorb the norm-one cube root of $C$ locally. Each of the five polynomials can be made of valuation three with the other four units by reducing to an individual simple zero ($G,H$ each split in this setting) and varying transversely. Indeed for $G$ use $s$ near a scalar, for $H$ use $d'$ near a scalar, and for $R_i$ use $\zeta^i s\bar d'$ near a scalar, avoiding the other finitely many directions. Inert units are cubes. All conditions stay unramified and these sites do not alter the ordinary cubic products. Further unit conditions anywhere of good type can be imposed before the searches.

Order the seven output primes as
$$
                        H_1,H_2,R_0,R_1,R_2,G_1,G_2.
$$
On the first five require $U,\delta,\alpha_i$ zero and the evaluations on $\Delta$ invertible. Sign readings at inert primes vanish. Require $w=0$ everywhere. For ordinary readings take
$$
\begin{array}{c|cc|ccc|cc}
 &H_1&H_2&R_0&R_1&R_2&G_1&G_2\\ \hline
 \psi_1&1&0&1&0&0&1&0\\
 \psi_2&1&0&0&1&0&1&0\\
 \psi_3&1&0&0&0&1&1&0\\
 \psi_4&1&-1&0&0&0&0&0\\
 \psi_{02},\ \beta&0&0&0&0&0&1&-1\\
 \xi_1,\ \xi_2,\ \eta&0&0&0&0&0&0&0 .
\end{array}
$$
The rows $\psi_{01},\xi_3$ have nonzero dot product with $(1,1,-1,-1,-1,0,0)$ by §3. To verify the table, the three linear entries are determined by their old symbols. The sum of the two $H$ readings equals the sum of the three $R_i$ readings whenever the old sum against $c$ vanishes. The same is true of the $G$ sum when both old $T$ and $c$ sums vanish, since $T=[GHR]$ and $-2=1$ in $\mathbb F_3$. These observations prove the required sums except possibly those for $\psi_{02}$ and $\xi_1,\xi_2$. At the two $G$ sites of $\psi_{02}$ the sums with $c$ vanish separately and that with $T=M_0-U$ vanishes by reciprocity with $U$. At the pairs for $\xi_1,\xi_2$ one has $T=c=U-\xi_i$ and the same reciprocity applies.

Here are details on the product constraints beyond the table. For both norm inputs the root field is $L$. The field used for ordinary prescriptions can be taken abelian over $L$: it includes the ordinary characters unramified off the old set, the ray fields over $L$ needed in §6 and the primitive of $w\cup\eta$ there. The full abelian product **over $L$** is imposed in each search. For each of the two pairs choose the readings on its first prime by lifting an element with the desired ordinary evaluations, and on the second by completing the required product in the field over $L$. The ordinary characters explicitly listed other than $w$ are independent modulo $w$ by their private restrictions, so the first lifts exist. The remaining ordinary readings and any central readings are taken as furnished by these lifts, then held fixed. The quadratic and inverted sign extension is disjoint from the ordinary $3$-group as in C07 §4.5, including the central sign tests there. Its abelianization over $L$ is quadratic, by the inversion action and the commutator calculation in that subsection. Hence fixing the sign readings or these central readings at the two norm primes imposes no additional product constraint beyond the checked quadratic one. For the linear outputs the abelian data over $k$ are exactly the fixed ray requirements, leaving the inverted sign choices and the lift changes of §6. All additional ordinary evaluations on the linear primes are taken as determined by the rays. This uses precisely the relative-output prime estimate specified above, with its full fixed-set congruences, and the extension of the prime comparison to the sign tests. The auxiliary ray and unit-detecting places of §6 are of good unramified type. All fields for the searches, including every needed central field, are fixed in advance.

The terminal numbers of slots and old evaluation ranks, in the order sign, ordinary, are
$$
\begin{array}{c|cc}
 &\text{slots}&\text{ranks}\\\hline
 1 &(5,5)&(5,4)\\
 d &(5,5)&(5,5)\\
 0 &(5,7)&(5,6)\\
 T &(5,7)&(5,5).
\end{array}
$$
The inert $G$ primes leave $1,d$ unchanged. At a split terminal prime the new lines are all transverse to the unramified ones. The dimensions of new valuations are bounded by the numbers of slots minus the opposite ranks, by the same reciprocity argument as reverseupper:end. Equality follows from the exhibited surviving classes and torsion boundaries. Consequently
$$
\begin{array}{c|ll}
 &\text{sign}&\text{ordinary}\\ \hline
 1 &\langle c\rangle &\langle w\rangle\\
 d &\langle\delta\rangle &\langle w,\xi_1,\xi_2\rangle\\
 0 &\langle M_0\rangle&\langle w\rangle\\
 T &\langle T,c,\alpha_1,\ldots,\alpha_4\rangle&
                                     \langle w,\eta\rangle .
\end{array}
$$
In the companion the two new sign directions are independent since $c$ has zero valuation at $G$ and $T$ does not. The full branch groups are bounded by twice the dimensions of the corresponding scalar groups in row $1$. Both bounds are sharp:
$$
             X_B=\langle(c,0),(U,c)\rangle,\qquad
             Y_B=\langle(w,0),z\rangle,\qquad z=(-w,w).
$$

## 5. The diagonal and the extra companion row

With $S$ the fixed set after the cuts, $\mathcal D\subset A_S^2$, $A_S=H^1(k,\mathbb F_3)$ unramified off $S$. Both coordinates vanish at all five split outputs. Indeed the common sign probes $\Delta$ pair to zero separately against each coordinate at all old places. At the private sites of $\Delta$ the three conditions are the same ramified line on both branch coordinates and on the scalar, and elsewhere this follows from vanishing or unramifiedness. At inert $G$ an ordinary character cannot ramify. Reciprocity and the invertible five sign evaluations force zero valuations at the five split outputs, hence zero restrictions there since all the new lines coincide. Conversely at inert $G$ both ordinary entries of an unramified test are free through the branch. Thus $\mathcal D$ is fixed by the preliminary choices and abelian output data. Its diagonal is exactly $Y_d$.

Moreover
$$
                   \eta\notin\{r_2-r_1:(r_1,r_2)\in\mathcal D\}.
$$
In fact for a putative difference $\eta$ the first coordinate lies locally in $Y_d$ wherever $\eta=0$. Away from the two private sites $v,v'$ of $\eta$, the other possible places have all data unramified, or are inert $G$ sites where the first coordinate is unramified, or are split terminal sites where both coordinates vanish. Thus the first coordinate pairs trivially with $\delta$ at all these places. At $v'$ it is again unramified and so is $\delta$. At $v$ the difference is $c$. Write $r_1=a c+bU$; then $t=b c$ and $(a+1-b)c+bU$ must lie on $\langle c+U\rangle$. Thus $r_1\equiv-c\bmod\langle U-c\rangle$. Its pairing with $\delta=U-c$ is nonzero, contradicting reciprocity. This proves the exclusion, also modulo $w$ since $(0,w)\in\mathcal D$.

In the notation of reverselower:functional we can choose $p+q'=J$ globally, because the differential of this sum is $-U\cup w$. Thus for a diagonal test $y$ the functional is
$$
              \mathcal P(y,y)=
                 \sum_v\operatorname{inv}_v
                        \big(y\cup (J-p_v-q'_v)\big).
$$
The row for $w$ vanishes by alternation, using $z=(-w,w)$ and $(0,\gamma)=(0,-w)$. We now verify that the rows of $\xi_1,\xi_2$ also vanish, including the first-division offsets.

Take a fixed cube root $a$ of $C$ with conjugate inverse. More precisely, take a lift $\tau$ of the nontrivial automorphism of $K/k$ fixing $L_w$. Then $w(\tau)=0$ and $\tau(a)=a^{-1}$ since $C\bar C=1$ and $\tau$ has order two on $K(a)=K L_w$. At every split place use embeddings paired by this same lift. On $\ker w$ the equation $dJ=-U\cup w$ makes $J$ a sign cocycle. Since the local groups in question have $w=0$ and trivial $\chi$, $J$ vanishes on the conjugate group whenever it vanishes on the first. This justifies the calculation on both components over $K$ before dividing the sum of invariants by two.

Use the product root
$$
                        a^2\,s/\bar s
$$
of $h_+/\bar h_+$ for the two tangent ratios. This is possible over the algebraic closure and fixes only the sum of the two first-division offsets. At either private $H$ site of $\xi_1,\xi_2$, take the embedding prescribed in §3 and identify both models with the common label $GHR$ by scaling $Z$ with $a^{\pm2}$. In these coordinates let $\tilde s=as$, $\tilde d=ad'$, so $(\tilde d)_1/(\tilde d)_2$ is near $1$. For the two points **before** negation, $Z_1/Z_2=(\tilde s)_1(\tilde d)_1/((\tilde s)_2(\tilde d)_2)$. Natural flex-adapted roots of their ratios have quotient close to $Z_1/Z_2$. Indeed $h(1+h)=-GHR\,Z^3$, both $h$ are near zero, and one takes the same root of $-GHR$ and the roots of $1+h$ near one. These are synchronized lifts of the same flex: on the division cover at $P_0$ the function $\sqrt[3]h/Z$ specializes to a root of $-GHR$, and the three first divisions are distinguished by those three values (reverseconic, and the root action in reverselower). Equivalently one can vary in the formal neighborhood of $P_0$ with that fixed root. The formal differences are uniquely divisible by $3$ at these primes. Hence before negation the corresponding second entries agree, and after negation they sum to zero. Their chosen root quotient is exactly the global product root above: it is near $(\tilde s)_1/(\tilde s)_2=a^2s/\bar s$ and differs from it by a cube root of unity, so must agree. The root for the negative point is the inverse, since the tangent ratios are reciprocal under negation and the distinguished root at the origin is $-1$. Opposite residual offsets have no effect on the sum because both twists coincide. Thus one can use $p_v=q'_v=b_{0,v}=0$ for the local comparison. Here $z=\gamma=0$ and $J=0$ by the prescribed Frobenius. These statements are about the local cochain classes; changing a lower coboundary has no effect.

At all other old nontrivial places $\xi_1,\xi_2$ vanish. Elsewhere they are unramified and the comparison is unramified, or the split terminal restrictions vanish. At inert $G$, even if the paired first roots have offsets at the origin, take $p_v=q'_v=0$ and absorb the multiple of $T$ in the omitted scalar line. This proves $\mathcal P=0$ on the entire diagonal for every search with the prescribed data.

## 6. Simultaneous comparisons and actual points

For two searches let
$$
                f=(H'/H)/(R'/R),\qquad \tau=[f]=\Delta c .
$$
The differentials of the changes of $p,q'$ are $\tau\cup w,-\tau\cup w$ respectively. Use the weighted norm primitive of reverselower:rays. The $H$ term is already a norm with a suitable lift: writing $H$ as a fixed constant times the norm of a linear factor over $L$, the ratio of the two evaluated factors is near one at the old places and supported outside those places only at lifts of the moving $H$ primes. Raise it to the common exponent $e\equiv1\bmod3$ of that lemma. For each $R_i$ take the lifts of the lemma, using an auxiliary tuple only for $R_0$. This is valid since every linear output splits $L$, and one can change its lift by a relative commutator in the ray field over $L$ without changing its abelian data over $k$. The additional $H,G$ prescriptions are fixed in that field. The unit correction of the lemma applies unchanged to each ratio. Dividing the $H$ lift by the product of the three linear lifts gives an $\alpha$ of norm $f^e$. Use $V_\alpha-w\tau$ for the first coordinate change and its negative for the second. This preserves $p+q'=J$.

For clarity, at the old places the output values are close in the two searches but the chosen cube root of $f$ can have offset $j_0$ from the near-one root. In the two paired roots the offsets are $j_0,-j_0$ because $h'_+/h_+=(s'/s)^3 f$ and the product root is the one prescribed in §5. If the corresponding root change in $T$ has offset $j_T$, the sum of the two paired lower entries changes by $j_T\gamma-j_0w$. The unpaired scalar entry changes by $-j_T\gamma$. The compensating local change of the branch entries is $(j_0w,j_0\gamma)=(j_0w,-j_0w)$ by the cyclic reindexing calculation immediately before reverselower:offsets. This matches the global norm primitives, whose offsets are the same by reverselower:rays. At split terminal sites both tests vanish. At inert $G$ the branch changes and primitives are unramified. At remaining good places use unramifiedness, apart from the controlled auxiliary divisors. Therefore, up to a fixed nonzero factor, the change of the lower functional is
$$
        \Delta\mathcal P(r_1,r_2)=
           \sum_{\rm aux}\operatorname{inv}_v
             \big((r_2-r_1)\cup[N_{L/k}\beta_v]\big).
$$
The auxiliary places split $K,L$ and are good unramified places for all the fixed data. Choose enough of them to give a dual basis on $A_S/\langle w\rangle$, exactly as in reverselower:variation, then vary the power of a uniformizer in one component. Since the diagonal is already killed, and $(0,w)$ is killed by alternation, these changes span all needed rows.

The ordinary companion pairing $\operatorname{CT}_Y(w,\eta)$ varies by the same expression with $\eta$ in place of $r_2-r_1$, up to a unit. Indeed $w\cup\eta$ vanishes locally: the ramified supports are disjoint with the other character zero there, and elsewhere use unramifiedness. A fixed primitive restricts to a character over $L$. Include its conductor and keep its central readings at the $H,G$ lifts fixed as in §4. The ordinary pairing variation of reverseupper:central uses $\Delta T$, whose only moving central contribution is from the changed $R_0$ lift. On this divisor the multiplier is $+1$. The conjugation formula and reciprocity over $L$ in reverselower:variation give precisely the asserted expression. The exclusion in §5 makes this an independent row. Thus we can set $\mathcal P=0$ and this pairing nonzero simultaneously.

For the sign companion use the half-difference $D_*$ of the actual paired lower entries as in C07 §4.5. Here
$$
          dD_*=-j_1(T\cup c-w\cup w),\qquad
          d(w^2/2)=-w\cup w
$$
with pointwise square. Hence $D_*+j_1w^2/2$ is a global lower entry above $c$. For each $\alpha_i$ its pairing against this lift is already zero. At its private $G$ site $w=u=0$ so the half-difference itself is an actual local lift on the common model. At all other nontrivial old places the probe vanishes, at every terminal site it vanishes, and elsewhere the comparison is unramified. The remaining six entries on the four $\alpha_i$ can be prescribed using the sign central tests of C07 §4.5 at one split linear output where all $\alpha_i$ vanish. Their frequencies are independent by private support, and independent of the ordinary fields as explained there. Prescribe a nondegenerate alternating block. The finite product of all the required searches can be listed before any result of a search is known. One uses the comparisons to select **one** member of this list.

The final sign companion radical is $\langle T,c\rangle$ and the ordinary companion pairing is nondegenerate. The square-order argument of C07 §4.6 now gives $c$ actual Kummer. On $E_0$ the opposite group is torsion and the ordinary dimension one, giving $\gamma$ actual Kummer. Each of the two CM curves $E(\pm c)$ has the same two scalar dimensions one with torsion on the sign side. Thus their $3$-primary Sha groups vanish by that same parity argument and composition with the dual. The degree-nine CM isogeny of C07 §2 has kernel killed by three, so $\mathrm{Sha}(B)[3^\infty]$ is killed by three. The opposite branch kernel is zero on Sha by the two torsion columns, hence the ordinary kernel is the full $3$-primary group. Its primary pairing vanishes since $\mathcal P$ kills the $z$ row in dimension two. Perfection gives $z$ actual Kummer. Finally reverselower:obstruction supplies compatible global **actual** lifts with the given paired points. The class $c$ is nonzero by a split $H$ output. Apply reversebridge:target on that same specialization and the draft's prime-to-three descent along $k/\mathbb Q$.

**Scope of the check.** The novel parts needing independent review are the diagonal restrictions and offset matching in §§5–6, and the simultaneous fixed governing-field application in §4. No analytic estimate, general bridge theorem, or finiteness statement is reproved here.
