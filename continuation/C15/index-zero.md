# C15. Pure plane rows at index zero, with either value of the third test

**STATUS CORRECTION, Dec 22.** This calculation now assumes **separately** that the scalar classes $\alpha,\beta$ are genuine and have the indicated actual continuations on the final twist. The inference at aone.tex 1057–59 used below does not establish this. Thus all claims of genuine matching based only on the formerly stated assumptions are withdrawn. See scalar-audit.md for the precise obstruction. The pairing calculations may still be used conditionally.

Snapshot 8983a79. This argument supersedes the positive-index construction in result.md §§3–5 where its hypotheses apply. References aone:* are to paper/aone.tex (§102). The other inputs are the scalar, prime, pairing and parity arguments there, the first-space construction of C14 §2 and the tangent calculation in result.md §1. None of these deductions includes an unconditional finiteness assertion for Tate–Shafarevich groups.

**Conclusion.** In the pure case it is enough to realize the index-zero first spaces below. There is no condition on the *value* of aone:vthird for β, no third additive character γ, no need to exclude the second $f$-plane row, and no need for two different coupled slopes. The nonzero and zero cases of aone:vthird use different numbers of supplementary pairs. The hypotheses on the *local Kummer trials* remain essential here.

## 1. Input and notation

Keep the graph, line action, sign, local Kummer comparisons with the indicated four-letter continuations, and conventions of aone:action through aone:differentials. Retain the prime theorem, finiteness and descent assumptions of aone:criterion. Put $\sigma=\tau+\rho$. Use the following initial first spaces with independent displayed rows, prior to auxiliary switches:
$$
\begin{split}
 A_E&=\langle\alpha,\beta\rangle,\qquad B_E=\langle\tau,y\rangle,\\
 A_P&=\langle t_f,t_g,u_*,v_*,s_a=(a,0):a\in\mathcal A\rangle,\\
 B_P&=\langle t_e,G_\alpha,G_\beta,F,n_1^0,\ldots,n_d^0\rangle,\\
 G_\delta&=(0,g\delta),\qquad F=(h,f\delta_0),\qquad
                  \delta_0=\beta+c\alpha .
\end{split}
$$
Here $\mathcal A$ is a basis of a subspace of $\langle\alpha,\beta\rangle$ of dimension $d=0,1,2$, the $n_i^0$ are pure odd middle rows and $c\in\mathbf F_3$. The other letters are as in aone:groups. Thus $d_E=d_B=0$. Require $\tau,\rho,y,b,n_i^0$ independent, and either $h=0$ or $h$ independent of this list. A multiple of $\sigma$ in $h$ can first be removed with $t_e$, also changing the $f$-projection by a multiple of $\alpha$, and pure $n_i^0$ parts can be removed too.

Require $(0,gD_v)\subset L_v$, the pure local two-letter trials over $g\alpha,g\beta,gy$ with the same scalar letters as in §102, and the split pivot and detection hypotheses there with $\gamma$ deleted. Require the four-letter test aone:four only for $\delta=\beta$, with $a_\beta=-\beta^2$. This follows from the tangent schedule in result.md §1 when its hypotheses on the actual comparisons hold. The two first $A_P$-rows with middle $-\alpha,\beta$ ensure that $\alpha,\beta\in\mathcal U$ where $\mathcal U$ is the middle test space in aone:groups. No assumption $\mathcal U=\langle\alpha,\beta\rangle$ is made.

The rank parameter in the no-defect graph of C14 is $d=2-q$, where $q$ is the joint rank of the $f\tau,fy$ readings on the extra plane image $P=\Pi/FD$. In fact each relation $c_1 f\tau+c_2 fy$ annihilating that image is a pure plane first row on the opposite grade. Subtract this row from $c_1t_f+c_2u_*$ to get the pure middle $-c_1\alpha+c_2\beta$. This explains the exact form of the extra rows used above. The present proof starts with the displayed actual first spaces.

## 2. Frozen switches and the initial fixed tests

First pay the gauge aone:beta by the $d_{\rm switch}=1$ auxiliary switch in aone:mixed. Specifically at its distinguished $p$ take $\tau(p)=y(p)=1$, $\rho(p)=b(p)=h(p)=n_i^0(p)=0$ and all old additive readings zero. The $\beta,\alpha$ commutator varies the required primitive. This leaves $h,n_i^0$ fixed and gives $y'=y+\xi$, with exactly the torsion trials on the new sites described in aone:mixed. The four-letter condition on $\beta$ is unchanged since $x_\beta=0$ on the new sites and compatible identifications preserve it at old sites. Literal vanishing of an odd coboundary can throughout be checked on the sign field with normalized restriction, using the same frame for all projections. Relabel the result as the initial data. Choose later good pivots and detectors with vanishing new private characters as necessary.

Write
$$
                 N_\beta=\sum_v\operatorname{inv}_v(\beta\cup c_v)
$$
in the notation of aone:vthird. This is determined now. All subsequent new sites have $\beta=0$, and on old sites the synchronized second letters preserve the indicated differences. Let $j=1+d$ if $N_\beta\ne0$, and $j=2+d$ otherwise.

We shall insert $j$ successive pairs by aone:privatepair, adding $(\mu_i,0)$ in grade $A$ and $(n_i,0)$ in grade $B$. Write the odd middle characters as rows when the notation is unambiguous. At each pair take both positive representatives zero on the whole old additive space, and with identical old odd readings
$$
 \ell(\tau)=\ell(\rho)=1,\quad
 \ell(y)=\ell(b)=\ell(h)=\ell(n_i^0)=\ell(n_{\rm previous})=0.
$$
The links and first-space computation are exactly those of aone:privatepair. In particular each new $\mu_i,n_i$ has old localizations zero, all earlier private characters vanish at later pairs, and $h,y,n_i^0$ continue literally. At each pair the comparisons over $\alpha,\beta,y$ can be taken zero. The new torsion character is independent of the odd list by the equal residues in the switch versus the opposite residues in $n_i$, and the old independence by restriction. The resulting $\mu_i$ are independent modulo $\alpha,\beta$. The two already imposed tests do not change: $\beta=x_\beta=0$ at all new sites, the fixed primitives unramified there, and $y$ unchanged. Retain these sites among the old ones in the final norm-plane operation.

## 3. Prescribing the private readings

All primitives in the following list can be chosen before inserting the pairs. Set
$$
\begin{array}{ll}
 dK_\alpha=-b\cup\alpha, & dK_\beta=-b\cup\beta,\\
 dK_y=-b\cup y,\qquad & dL=\alpha\cup\beta,\\
 dR_a=-c_a\rho\cup\alpha-d_a b\cup\alpha-d_a\alpha\cup y,
 & a=c_a\alpha+d_a\beta\ \ (a\in\mathcal A).
\end{array}
$$
The first three exist by the local third-middle equations of the three pure trials and degree-two injection, as in aone:private. The fourth follows by split scalar isotropy and nonsplit additive degree-two vanishing. For the last one, locally take a second middle over $s_a$, with differential $-\sigma\cup a$, and subtract $c_aY+d_a m$ from aone:differentials. This gives the displayed right hand side. Thus it too has a global primitive. It is important that this argument needs neither $\alpha$ nor $\beta$ to be separately pure middle classes. All differentials are independent of the later scalar changes.

At each pair the differences of the two readings of
$$
                K_\alpha,\quad (R_a)_{a\in\mathcal A},
                   \quad K_\beta,\quad K_y,\quad L
$$
are independently prescribable. Indeed on the positive group a primitive of $a\cup b$ reads minus the alternating tensor on a commutator. For the first $1+d$ entries use the three independent directions $b\wedge\alpha,\rho\wedge\alpha,\alpha\wedge y$. After subtracting the first direction, the remaining coefficient rows are precisely the rows of $(c_a,d_a)$, independent by the basis choice. The last three tensors $b\wedge\beta,b\wedge y,\alpha\wedge\beta$ are independent of these and one another. All dual vectors exist by the two signs and the stated independence. The adjustments preserve all single character readings including the two private links, just as in aone:privatepair. Choose representatives in fixed embeddings. For these prescriptions one may vary the second representative by the indicated commutators after the first prime has been chosen.

We explain what each reading buys, assuming the terminal scalar gauges of §4. Multiplication by a fixed unit or a fixed sign in a row of the calculations below has no effect and is absorbed in the prescribed entries.

* The primary entries $(u_*,\mu_i)$ are the differences for $K_\alpha$. Indeed the matched truncation $-G_{\alpha,2}+\lambda u_*$ has a third letter, and the obstruction of $G_{\alpha,2}$ against $\mu_i$ is the middle primitive tested on the two private sites as in aone:private. The scalar $Y$ has been gauged to zero there.
* The primary entries $(s_a,\mu_i)$ are the differences for $R_a$. A global second-middle trial over $s_a$ is $c_aY+d_a m+R_a$. Its differential is $-\sigma'\cup a$ on the final twist by construction. Any residual plane defect pairs trivially with $\mu_i$. At the two testing sites the first letter is zero, so use zero local continuations. Here $Y=0$ and $m\in E_{0,v}$ by the middle matching. Thus only $R_a$ contributes. All other sites have $\mu_i=0$.
* The next obstruction of $G_{\beta,2}$ against $\mu_i$ is the difference for $K_\beta$. The actual global scalar second letter $Y_\beta$ need **not** have been gauged to zero. Its local value above zero belongs to the scalar line $\langle\tau'\rangle$. To continue the local two-letter trial take $\lambda$ times the corresponding multiple of the divided $g$-kernel point. Its third middle is zero because $b$ vanishes at the pair. The global third middle $K_\beta$ has the correct differential irrespective of $Y_\beta$ since the normalized first middle-from-$g$ entry is zero. Only its two readings remain. Once $\mu_i$ is in the primary radical, this entry is the secondary pairing.
* The next obstruction of $V_2$ against $n_i$ is the difference for $K_y$, by the same computation with the ordered $Z$ fixed at zero there. When $h=0$, the primary entry $(F,n_i)$ is the difference for $L$. Indeed the second middle over $F=(0,f\delta_0)$ has differential $\alpha\cup\delta_0$, so use $L-c\alpha^2/2$, with the square primitive having zero readings at these places.

Prescribe the first $1+d$ columns, against $u_*,s_a$, to form a nonsingular square matrix on $\mu_1,\ldots,\mu_{1+d}$. In the case $N_\beta=0$, denote the extra $\mu_j$ by $\mu_*$. Give it zero entries against these rows, and a nonzero $K_\beta$ reading difference. Set the $K_y$ difference at the first pair nonzero. The choices for $L$ will be given below.

## 4. Lower data on one terminal twist

Use the ordered point of aone:criterion and the terminal argument of aone:mixed with $\gamma$ deleted. At $p$ kill the entire additive character space and require $\rho,y,h,n_i^0,n_i$ zero, with $\tau(p)\ne0$; use the standard conditions on $o,q,X_o,Y_o$. The frozen split computation applies to all first rows and the middle tests. Set the scalar primary entry $(\alpha,\beta)=0$ with the positive commutator on the indicated two additive characters. Both scalar classes are genuine by the ordered $y$, scalar torsion and finiteness as in aone:mixed. Thus $G_{\beta,2}$ is a global Selmer lift: the pure local trial is preserved for every choice of $Y_\beta$ by $gD_v$ at split sites, and more generally when its possible second-letter changes $gD_v^\perp$ are in the opposite first condition. **Use that latter inclusion on all nonsplit sites as an input**. It holds on direct sums of the corresponding scalar conditions, including the zero-defect index-zero donors and the standard split-line fillers. At the terminal new places the direct lines give it as well.

Apply the $Y$ gauges and the middle tests aone:gauge exactly as in aone:criterion with $\gamma$ deleted. At places with $\alpha=y=0$ the local assertion needed for the middle tests follows from $u_*$ as there. The two dependent tests $\alpha,\beta$ cost respectively torsion and the gauge already paid. In particular the actual $Y$ may be fixed to zero on every private pair, with $Z=0$ there, and one obtains $P_3$ in the length-three Selmer group. Only common changes of frame are used, which have zero effect at those pairs. The ordered $V_2$, the two $G_{\delta,2}$ for $\delta=\alpha,\beta$, and all torsion rows therefore belong to their respective primary radicals at the first level.

For later use, the obstruction of the *particular* $V_2$ against $F$ has a fixed value $N_F$ independent of the as-yet unchosen terminal commutators. In extending the actual scalar trial on $g$, use third middle $K_y$ and third $f$-coordinate $K_f$ with $d(G_{ff}K_f)=-\beta\cup y$ by the off-diagonal entry of aone:action. This primitive exists by local scalar duality. The global $g$ equation through the third letter is the scalar equation. If $l_v,f_v$ are the corresponding actual third local letters, the quantity is, up to the common normalization,
$$
 N_F=\sum_v\operatorname{inv}_v\big(
       h\cup(l_v-K_y)+G_{ff}\delta_0\cup(f_v-K_f)\big).
$$
Both discrepancies start at the third letter, so common frame changes disappear. The old value is determined before the terminal operation and new sites have $h=\delta_0=0$. The same calculation fixes all $N_i$ against $n_i,n_i^0$, with $N_1\ne0$ for the first added pair. This statement concerns one chosen lift, and does not require the individual rows being tested to be in the primary radical.

## 5. Completing the two primary forms simultaneously

Choose the primary form on all $\mu_i$ to be zero. The additive commutators dual to $\mu_i,\mu_j$, zero on $\alpha,\beta$ and odd data, give these entries by gen:change. They preserve lower gauges, every one of which contains a factor from $\langle\alpha,\beta\rangle$ or the odd data. Together with §3 the primary radical modulo known torsion in grade $A$ is $\langle v_*\rangle$ or $\langle v_*,\mu_*\rangle$, respectively. The unknown block among $u_*,s_a$ cannot affect this conclusion by invertibility of the opposite square block.

Let $N$ be the span of *all* odd middle rows $n_i,n_i^0$, of dimension $m=j+d$. On grade $B$, after the two $G$-rows the only block left is $F\oplus N$. The alternating restriction on $N$ can be prescribed freely using positive commutators dual to its odd basis, zero on $y$, the other independent odd data and the additive characters. These lie over the ordered cubic field since both elements kill $y$. They preserve the lower gauges: the only odd-odd products there have a factor $y$. If $h\ne0$ the same operations using $h,n_i$ freely prescribe each entry $\ell_i=(F,n_i)$, and likewise on $n_i^0$. If $h=0$, use the $L$ readings of §3 on the new pairs instead. Any values on the original $n_i^0$ in that case can be left alone. In particular all the following choices are simultaneous. The pairing $N_1$ above is attached to the chosen lift and does not change when these primary entries are adjusted.

If $N_\beta\ne0$, then $m=1+2d$ is odd. Take $\ell_1\ne0$ and choose the alternating restriction on $N$ to have radical $n_1$ and nondegenerate complement. The full $F\oplus N$ block is nondegenerate. The grade-$B$ radical modulo torsion is exactly $\langle G_\alpha,G_\beta\rangle$.

If $N_\beta=0$, then $m=2+2d$ is even. Take $\ell_1=0,\ell_2\ne0$. Select $a\in\mathbf F_3^\times$ so that
$$
                          N_F+aN_1\ne0.
$$
There are two candidate nonzero values and at most one forbidden value. Choose a nondegenerate alternating form on $N$ with first row $-\ell/a$. This is possible since that row kills $n_1$ and is nonzero on $n_2$; pair these two and complete on the kernel of the row modulo $n_1$. Then the radical of $F\oplus N$ is generated by
$$
                           W=F+a n_1 .
$$
Indeed $(W,N)=0$ and $(W,F)=-a\ell_1=0$. Thus the grade-$B$ radical modulo torsion is $\langle G_\alpha,G_\beta,W\rangle$. This is why the value of the fixed entry against the pure $f$-row causes no difficulty.

## 6. Secondary rank and genuine matching

In either case the marked first row $-G_\alpha$ has its three-letter Selmer lift and so its secondary column is zero. In the nonzero case the remaining one-by-one secondary matrix is nonzero by $N_\beta$. In the zero case the remaining matrix (rows $v_*,\mu_*$, columns $G_\beta,W$) has the form
$$
                 \begin{pmatrix}0&*\\ *&?\end{pmatrix},
                  \qquad *\ne0,
$$
by the prescribed $K_\beta$ reading and $N_F+aN_1\ne0$. Thus the right survivor space in grade $A$ is zero and the grade-$B$ survivors are exactly the marked line modulo torsion. The parity and adjointness argument at the end of middleprobe.tex shows that this first mark is genuine and $\lambda^2\mathrm{Sha}_i[3^\infty]=0$ for both grades, using the stated finiteness. In particular the image of $\lambda\mathrm{Sha}_A$ in the first kernel of grade $B$ is generated by the remaining secondary columns.

Write $x$ for the image of the specified $P_3$ in grade $B$. If $N_\beta\ne0$, adding a multiple of $\lambda V_2$ kills its test against $G_\beta$. If $N_\beta=0$, the test against $G_\beta$ already vanishes by aone:four as in the original fourth-letter calculation, and the same addition preserves it while killing the test against $W$. The accompanying scalar addition is genuine because it is the ordered point. Hence $x$ annihilates $\lambda\mathrm{Sha}_A$ and is in the first kernel by adjointness. Subtract the corresponding first Selmer row at the last letter. Every plane projection belongs to $f\langle\alpha,\beta\rangle+g\langle\alpha,\beta\rangle$ and so can be matched on the genuine scalar side. The last middle is free. This gives the genuine three-letter comparison on the same terminal twist and hence the conditional conclusion of aone:criterion.

In particular the four-letter condition was needed only in the zero case and only for $\beta$. No assumption about the numerical outcome of the wild third test was used. The remaining substantial hypotheses are existence of the index-zero initial spaces with the displayed independence, the actual local pure trials and their comparison with the tangent choices, and the original prime, graph and finiteness inputs.

## 7. Extension with corrected local trials

Here is a stronger version using C14 §§5, 7, 9. This section replaces the pure **second** trial requirements of §1 at the indicated places. It still requires purity of the **first** rows $gD_v$ and $gD_v^\perp$ in the two corresponding grades, the actual marked local comparisons, and the remaining hypotheses on the scalar, prime, graph and descent inputs. Throughout $b,\rho,y$ are independent as before.

Write $d=2-q$ as before. Keep the $B_P$ of §1, and on $A_P$ use $t_f,t_g,v_*$, the rows
$$
                r_{cde}=(c\alpha+d'\beta, f e y)
$$
for a basis of a subspace of coefficient triples $(c,d',e)$, and optionally a pure additional row $(\mu_0,0)$ independent modulo the additive scalar characters. Here the subscript $cde$ abbreviates $(c,d',e)$ and $d'$ is unrelated to the dimension $d$. There are $1+d$ rows in these last two lists together. The extra forms in C14 §9 have exactly this shape: eliminate any $f\tau$ in them with $t_f$. Require $\alpha,\beta\in\mathcal U$, and at split sites with $\alpha=y=0$ require that every $\mu\in\mathcal U$ annihilate $\beta$ locally, as in aone:mixed. The latter is automatic if the marked comparison can be reduced by the pure $gD$ row there: divide its first-zero truncation by $\lambda$ to see the pure middle $\beta$.

**No local two-letter requirement is imposed on $g\alpha$.** It was used in §§1–6 for $u_*$, its primary entry and a convenient proof of membership in $\mathcal U$; all are replaced here. The marked first row belongs to the primary radical by the actual $P_3$, independently of this trial.

For $g\beta$ use a local trial
$$
        (\lambda k_{\beta,v},g(\beta+\lambda Y_{\beta,v})),
             \qquad k_{\beta,v}\in E_{0,v}^{\perp}
$$
instead of a pure one. Require an actual corrected two-letter lift after scalar realization of the form
$$
 \mathcal G_2=(\lambda a,\ g(\beta+\lambda Y_\beta)+\lambda f e_0 y)
$$
with $a,e_0$ known initially, $a$ an additive character and $e_0$ constant. The requirement is just that $(a-k_{\beta,v},f e_0 y)$ belong to the local opposite first condition. By subtraction of $t_f$ this includes corrections with $f\tau$, and one can subtract the optional $\mu_0$ to arrange either $a\in\langle\alpha,\beta\rangle$ or $a$ independent modulo $\alpha,\beta,\mu_0$. The construction of these data under a local cost hypothesis is given in C14 §9. On new switches $a=0$ and $y$ is zero or a multiple of the direct scalar line.

For $gy$ use the corrected lift from C14 §5
$$
 \mathcal V_2=(\lambda\nu,\ g(y+\lambda Z)+\lambda f\delta),
      \qquad \delta\in\langle\alpha,\beta\rangle.
$$
Require that the prescribed local $Z_v$ give this lift locally. Here $\nu$ is zero or an odd character independent of $\tau,\rho,b,h,y,n_i^0$, omitting zero rows. Require $\nu_v,h_v,(n_i^0)_v\in G_v$, the middle projection of rows with plane in $FD_v$, as in C14. Indeed, for a prescribed second-middle cost $k_y\in G$ for the pure plane trial, first reduce it modulo $E_0+\langle\sigma,C(f\beta)\rangle$ with a scalar $f\delta$; if its class is still independent, include an independent lift of that remaining class as an additional annihilator in the supplementary-coordinate construction of C14. For clarity one needs the actual resulting independence, not just the number of coordinates. All switch evaluations on $\nu$ are taken zero, including at private pairs. The $\beta$-gauge switch with $y'=y+\xi$ preserves this correction: on the new sites $\nu=\delta=0$ and one uses the usual pure torsion trial, and the corrected $\mathcal G_2$ there has just the allowed $\lambda f e_0y'$ when the scalar trial above zero is taken zero. Continue with the relabelled $y$.

The proof of §§2–6 now has the following modifications.

**Primary rows on grade A.** For $r_{cde}$ take the trial second middle $cY+d'm+R_{cde}$ where
$$
 dR_{cde}=-c\rho\cup\alpha-d'b\cup\alpha+(e-d')\alpha\cup y .
$$
Indeed the uncorrected target differential is $-\sigma'\cup(c\alpha+d'\beta)+e\alpha\cup y$. Local lifts show the primitive exists, by the same subtraction and degree-two injection. At each private pair the primary entries against $\mu_i$ are precisely the differences of these primitive readings, because $Y=0$ there and $m$ is on the annihilated middle line. The three coefficients $(-c,-d',e-d')$ give an invertible transformation of the triples, so the readings are again independent. Prescribe a nonsingular block on as many private rows as there are triples, and zero entries on the remaining private rows. If $\mu_0$ occurs, pair it with the one remaining nonreserved private row by a terminal $(\mu_0,\mu_i)$ commutator. Set its entries against the other new private rows zero and the new private-private block zero. The remaining unknown entries do not affect the radical calculation. In particular the reserved $\mu_*$ in the zero case remains radical.

**Secondary entry against the reserved $\mu_*$.** When $a=c\alpha+d'\beta$, take third middle in $\mathcal G_2$ equal to $cY+d'm+R$ with
$$
 dR=-b\cup\beta-c\rho\cup\alpha-d'b\cup\alpha
                                     +(e_0-d')\alpha\cup y.
$$
Its total differential is $-b\cup\beta-\sigma'\cup a+e_0\alpha\cup y$. This primitive exists by local continuation, and the private $b\wedge\beta$ coordinate remains free of all the grade-$A$ primary readings. More explicitly, its existence can be checked before introducing the pairs: on each old completion substitute the prescribed local $Y,m$ and the corrected trial over the local scalar $Y_\beta$. The extra second $f$-coordinate and $a$ vanish at the private pairs. The local continuation over the possible nonzero $Y_\beta$ still has zero third middle there because $b=0$. Thus the proof of §3 applies.

When $a$ is independent modulo $\alpha,\beta,\mu_0$, its independence persists after adding the pairs by their private ramification. Instead use the variable third-middle trial $K$ with
$$
             dK=-b\cup\beta-\sigma\cup a+e_0\alpha\cup y
$$
before the terminal switch, and the analogous $K'$ on the switched twist. Local solubility as above supplies both. For $\xi=\tau'-\tau$ and a primitive $dz=\mu_*\cup a$ one has the closed cochain
$$
      \mu_*\cup(K'-K-(\xi a))+z\cup\xi .
$$
The pointwise correction gives $d(K'-K-(\xi a))=a\cup\xi$. Here the primitive exists because $a$ vanishes on the support of $\mu_*$ in the recorded set. By reciprocity the variation of the private test is a unit times the two terminal readings of $z$. At the old places the actual local third middle contributes zero on the private support as before. At every other old place $\mu_*=0$, and at new places only $z\cup\xi$ contributes. Use a terminal commutator dual to $\mu_*,a$, zero on the other private rows, $\alpha,\beta,\mu_0$ and all odd characters, to make this test nonzero. All lower gauges involve $\alpha,\beta$ or odd data, and the primary entries already prescribed involve neither this new pair of factors nor their linear combination. Thus the adjustment is independent. The readings are well defined over the ordered cubic field because both additive factors vanish at the terminal representatives.

**The entries for $\mathcal V_2$.** Use $N_\beta$ defined from the third $g$-difference of this corrected trial. It is still determined before the private pairs. The first digit has no middle-to-$g$ or $f$-to-$g$ coupling, so this third coordinate has exactly the scalar differential. In the trial on $f$ use also the second letter of the genuine scalar lift over $\delta$. The remaining third-middle and $f$ equations are
$$
 dK_y=-b\cup y+\alpha\cup\delta-\sigma\cup\nu,
 \qquad d(G_{ff}K_f)=-\beta\cup y+\alpha\cup\nu .
$$
These follow by multiplying out middleprobe:digits, with the lower left first digit $-G^{-1}f\alpha$ and the $f,g$ correction $+G_{ff}^{-1}\beta$. Local lifts give the primitives. The difference between a prescribed scalar second letter above $\delta$ and the actual one pairs trivially with $\delta_0$ by local scalar duality. A simultaneous frame change at the old sites adds a multiple of $\nu$ to the third middle, annihilated by $h$ and each of the original middle rows by the $G$ condition. At a split place this follows by lifting both rows with plane in $FD$ and using isotropy there; at a nonsplit place two odd classes have zero cup over the initial completion after restriction. The third differences on the two plane axes compare synchronized scalar and threefold letters, so the common frame has no further effect.

If $\nu=0$, the prescribed $K_y$ difference on the first new pair is still available by the $b\wedge y$ commutator independently of $L$. If $\nu$ is independent, set the primary block as in §5, choosing any nonzero $a_1$ for $W=F+a_1 n_1$ in the zero case. Then use a terminal commutator on $\nu,n_1$ to set the secondary entry against $W$ nonzero. Indeed the same closed-cochain calculation as just given now uses $d z=(h+a_1 n_1)\cup\nu$ and the varying $K_y$. The local vanishing needed to construct $z$ follows from the $G$ condition and $\nu=0$ at the private pairs. The $K_f$ equation is fixed. This operation preserves all primary entries and gauges since $h$ and $y$ can both be killed on the two elements. The nonzero $N_\beta$ branch needs no such extra choice.

**Fourth test.** Only the branch $N_\beta=0$ needs it. Use the original $x_\beta$, not a new global test cocycle. The derivation of the obstruction by middlefour:function uses the first row $-g\beta$ alone. For independence of higher local choices one pairs the divided local differences against the *local* corrected trial with middle $k_{\beta,v}$. The only additional term in the coefficient of $\lambda$ is a unit times $k_{\beta,v}\cup\partial m_v$, zero because the prescribed middle letters match modulo $E_{0,v}$. One uses here the stipulated $gD_v$ purity, so that changes in the last scalar $g$-letter do not require a new middle change; the ordered $Z$ is fixed up to common frame. Thus aone:four for $\beta$ still gives zero. The final adjustment by $\lambda\mathcal V_2$ adds $\lambda^2\nu$ on the free middle and the genuine scalar combination $\lambda g(y+\lambda Z)+\lambda^2 f\delta$ on the plane. All subsequent steps of §6 follow.

In particular at a tame coupled place the middle-only corrections in C14 §4 are ramified on the scalar line. They lie in the required local spaces, with $E_{0,v}=0$. Thus the simultaneous vanishing conditions on the tame slopes from demanding completely pure *second* trials are unnecessary for this extension. One still needs the original marked comparison and the local correction conditions at the other places, and the global first-space and independence conditions just stated.
