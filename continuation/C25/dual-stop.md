# C25. A second projected pair when the internal skew entry vanishes

Continue [projected-stop.md](projected-stop.md), including its geometric and compatible seed assumptions, the same one-polynomial prime-value conjecture and finite mixed three-primary Sha on the final twist only. We no longer assume the survival of $R=LX$ or the internal skew nonvanishing in (152). We still use
$$
      [P,\rho]\equiv0\bmod\lambda^3,\qquad
                       C_2=P N_2\ \text{second Selmer},\qquad
       (k_d,k_r)\ne(0,0)\quad\text{on }\Gamma=\ker(b,\psi,\gamma).   \tag{163}
$$
The signed orthogonal basis may be adjusted as in [C12/third.md](../C12/third.md) §1 before applying (163). This note gives additional sufficient cases of conditional stopping. In §§1–2 the prime-value conjecture is used at most twice successively. In §§3–5 it is used at most four times successively. No elliptic Sha hypothesis is needed.

## 1. When $R$ fails

Suppose $R$ is not first Selmer. Then (163) suffices.

Use the preparatory variation of C12/third.md §3, with the same $T$ on $t$ or $r$ depending on the nonzero entry, to attain $\langle[N_2],[C_2]\rangle=0$. There is no inherited negative test to protect. The proof there uses $U\ne\gamma$ only for such an additional test. Specifically take the two slopes at the same fixed reading and opposite scalar assignments. Both $T,PT$ are first Selmer and their primary pairing is zero by the split-block calculation through level three. The difference $\Phi_C(T)-\Phi_N(PT)$ reads the chosen nonzero entry of (217) by (218). The replacement $N_2\mapsto N_2+\lambda sT$, $C_2\mapsto P N_2$ therefore attains the desired zero. It is in the allowed lower plane. The local failure of $R$ is preserved.

Use the target (208) of [C12/secondary.md](../C12/secondary.md), namely $X,Q_w$ positive and one $D_0$ test $Z$ negative modulo torsions. Prepare $Z$ on both basis triples and a paired slope reading against (217), as in C12/third.md §4, using $m=d$ or $r$ according to the nonzero entry. There is a new possibility compared with that argument: on the two sets of triples the opposite sign partner $L Z$ passes the coefficient tests, since the negative commutant exists.

To remove this possibility take three identical split copies of a completion witnessing the failure of $R$, and an untouched fourth. If necessary use the positive completion as a split component after a constant extension, as in [C12/extra.md](../C12/extra.md) §3. On the three copies prescribe
$$
                    Z=X-Q_w=-cd+\psi r
$$
in the selected positive completion, with the negative sign imposed at the conjugate. This is locally Selmer since both $X,Q_w$ are. The three identical assignments cost zero against all scalar labels and each other in the required summed pairings. The fourth assignment is zero. A proposed nonzero coefficient of $L Z$ in a fixed test would give $R$ locally by subtracting the fourth copy, which is impossible, even in combination with other fixed labels. The triples also cancel the cost in (218), using identical local data. The inherited $R$ is already absent. This proves the claimed fixed list.

Take $n=3$. In the uncoupled count the block dimensions including torsions are $(2,0),(2,2)$, and the complementary-subspace count after (119) applies. In the coupled case split copies make the proper-support deficit arbitrarily large, with bounded label dimensions, so (106) again gives the list exactly. The nonzero primary commutant possibility has thus been removed by one explicit local assignment. Now $\Phi_C(Z)\ne0$ by (218), and $\Phi_N(Z)=0$ can be prescribed by (126) using the fresh $r$-coordinate differences. The prescribed second-level zero is preserved by (201). The argument of C12/secondary.md §5 gives $X$ and $N_2$ actual.

## 2. A joint version of the collision

Suppose $R$ is first Selmer and $j=J_{dr}$ vanishes on $\Gamma$, after scalar removal. On the rotation kernel all skew second entries now vanish. Use the scalar normalization with first scalar digit zero before twisting as in [second.md](second.md). On $\Gamma'=\Gamma\cap G_{K(\mu_9)}$ we have
$$
                   \rho=1+\lambda^3 B_3\bmod\lambda^4 .
$$
Indeed the remaining scalar second part vanishes by the polarization identity and the cyclotomic condition. The third coefficient $B_3$ there is additive and self-adjoint, since $\overline\lambda^3=-\lambda^3$ and the action on $\mu_9$ is trivial. Define two linear readings on this group:
$$
                      a=(B_3 e)_r,\qquad b'=(B_3 P e)_r .           \tag{164}
$$
All notation here is independent of the earlier input $b$.

We can vary the two costs
$$
                        \big(\Phi_N(R),\Phi_C(R)\big)
$$
by any vector in the span of the joint readings (164), up to the prime-to-three degree multiplier on the two old costs. For this use [collision.md](collision.md) with the following replacement for its Frobenius choice.

Given a fixed element in $\Gamma'$, adjust $\tau,c$ to zero without changing the fixed actions by the independent old probes. The three upper Kummers vanish there, so the two elliptic and mixed second torsors give a tuple of additive bottom translations satisfying the one linear equation of the $p$-comparison with $\eta=0$. This four-dimensional space of translations can be removed without touching (164). Choose $h$ killing the fixed torsion data, $\tau$ and all rotations, with $c(h)=1$. The commutators $[g,h]$ act trivially on all those fixed data and on $\tau,c$, and read the simultaneous second bottom translations
$$
                    (\tau+\psi,\tau-\psi,\tau e-b r-\gamma t)(g).
$$
This follows by taking the first action on the upper at $h$, the first action of $h$ itself being zero. By full rotations and independent scalar these span the entire four-dimensional kernel, as in [C12/tower.md](../C12/tower.md) §2. Thus the prescribed fixed element can be taken to kill all seed torsors required in collision.md. The same check applies to their signed conjugates since we take signed representatives and the paired elliptic points. Choose good split primes with these Frobenius elements.

For the $N$ cost use (140) as written. For the $C$ cost replace $W_r,Z_r$ there by the corresponding digits of a third lift of $C_2$, leaving $Z_e,c$ from $N_2$ unchanged. The cocycle identities for these two $r$ digits are identical since the upper $r$ coordinate again vanishes locally. In (141) the sole change in the third torsion comparison is that the term $a_i K_r$ becomes $a_i(B_3 P e)_r$, as the upper of the projected second is $a_i\tau P e$. At zero and the selected copies $C_2$ is unramified, as in (143). The same calculation gives (142) with this second reading. The common scale on the two costs is the same by the common $R$ test and pairing orientation. Use the line approximation of (136) at all required primes simultaneously, splitting them all in the constant extension and selecting the number of copies independently. This proves the joint assertion.

In particular if (164) has rank two we can enforce
$$
                         \Phi_N(R)=0,\qquad \Phi_C(R)\ne0 .           \tag{165}
$$
The following conclusion also applies whenever (165) has been attained by any means. Make the same preparatory change as §1, retaining the two costs. Indeed $[L,J]e=0$ on both slope probes by the assumption on $j$, so both $T$ and $PT$ have zero primary pairing with $R$ by (153). At every fresh support $X=0$ and the first scalar graph is preserved by $L$. The same holds at retained inert sites. Thus (165) still holds and the second-level pairing of $N_2,C_2$ is zero. Use the minimal terminal list $X,Q_w$ positive and $R$ negative as in §2 of projected-stop.md. This proves conditional stopping under (165) without needing a specified second lift of $R$.

## 3. An additional negative second lift

In the rest of the note assume $R$ is first Selmer, $j$ vanishes on $\Gamma$, and
$$
                        R_2=L N_2\text{ is second Selmer},
                    \qquad \Phi_N(R)=0 .                             \tag{166}
$$
Here $L$ is the exchange with minus sign on $d,r$ and zero on $w$ in the lifted basis, through length two. It commutes at this length. The second condition can be arranged by §2 whenever $a\ne0$: the altered seed still has the first condition of (166). Indeed at each good new scalar branch the old action splits through length three, so applying $L$ to its second torsion Kummer again gives a second torsion Kummer. On selected copies at the collision itself all classes are unramified, while on the protected copies the old conditions persist. This reasoning need not assume $L$ commutes through length three globally.

To describe the remaining criterion, the internal commutator is
$$
                   [L,J]=\operatorname{diag}(0,-j_0,j_0),
                               \qquad j_0=\kappa_0\gamma             \tag{167}
$$
with the signs in the ordered basis $w,d,r$. In fact $[L,J]$ is additive by commutation with the first digit. On the $D_0$ block the second digit is the sum of a term commuting with $L$ and an antisymmetric off-diagonal matrix. To see this, polarization determines its symmetric part by the scalar similitude, the first digit and its square. The first block is separated through length three. In a signed orthogonal lift the integral diagonal Hermitian norms are all equal modulo $\lambda^2$ since they are rational three-adic units with the same residue, so there is no extra first-order norm term in the calculation. The scalar root-of-unity similitude on the positive group has no first digit. Thus its noncommuting part is precisely as stated, and the commutator entry is a negative additive character vanishing on $\Gamma$, hence a multiple of $\gamma$. This also shows (167) agrees with $j$ on $\Gamma$ before assuming vanishing.

Besides (163) and (166), suppose either $\kappa_0\ne0$ or
$$
 \kappa_0=0,\qquad
    m\longmapsto\beta([L,B_3]e,m)
    \text{ is nonzero on }D_0\text{ for some element of }\Gamma'.    \tag{168}
$$
We prove the stopping conclusion under these assumptions. In particular if $k_r$ is nonzero on the rotation kernel, (168) always suffices in the commuting alternative. More precisely the same formula for the third commutator works on $\Gamma$ without the cyclotomic condition when $\kappa_0=0$, since the scalar second term commutes and the scalar similitude contributes no off-diagonal term. In that formula one can use the third digit in the fixed signed basis after first scalar removal. Alternatively for $k_r$ one can already restrict to $\Gamma'$: $k_r$ has positive sign, and if it is solely the cyclotomic character modulo nine this last restriction could be zero. In that event use the version on $\Gamma$ just described. The precise computation on $\Gamma$ is given below.

Make the preparatory variation of §1. The new $R_2$ remains second Selmer, since $LT$ is first Selmer on the scalar supports of the variation. The local costs of $R$ against $T,PT$ vanish as in §2. Thus both $\Phi_N(R)$ and $\Phi_C(R)$ are preserved up to degree. We have
$$
                     \langle[N_2],[C_2]\rangle=0 .
$$
If (165) holds, stop by §2. Hence assume $\Phi_C(R)=0$ as well.

For $\kappa_0=0$, $L$ commutes at length three and we can use $R_3=L N_3$ as a third cohomology lift. The comparison (218) applies now with $L$ instead of $P$ at scalar slope probes. On $\Gamma$ denote the third coefficient by $B_3$ as above, removing the scalar first digit. Even with a scalar second term the third coefficient is symmetric off the diagonal. This follows from the polarization relation since there is no first term, and the order-three term of an integral scalar similitude vanishes in the rational-digit convention. The off-diagonal $w,d$ and $w,r$ entries of $B_3$ are $k_d,k_r$. A direct computation gives
$$
      [P,B_3]e=k_d t+k_r r,\qquad
      [L,B_3]e=k_r t+(k_d+(B_3)_{dd}-(B_3)_{rr})r.                 \tag{169}
$$
The second expression is unchanged by a scalar third term. Thus we allow (168) with $\Gamma$ in place of $\Gamma'$. The $d$ component in the second expression is $k_r$, proving the claim when that character is nonzero. For $\kappa_0\ne0$ we will instead use an independent fresh secondary reading.

## 4. Producing a nonsingular pair of secondary rows

On the next switch use (156) of projected-stop.md with a different primary specification. Prepare $Y=u d+v r$ positive and $S=L Y$ negative on the same two sets of basis triples. Use further paired slope probes with opposite vectors $\tau m,-\tau m$ for $Y$, $m\in D_0$, at the same fixed Frobenius on each pair. The test $S$ takes $L$ of these vectors. We choose the pairs below. All scalar costs and the fixed-label calculation are as in §1 of projected-stop.md. Use $n=3$ to attain exactly
$$
            X,\ Q_w,\ Y\quad(+),\qquad R,\ S\quad(-)                 \tag{170}
$$
modulo torsion, with the block dimensions $(2,0)$ and $(3,3)$ including torsions. The new switches are scalar and have $X=R=0$, so (166) persists: on the complete branches $N_2$ is a coboundary, and $L$ commutes through length two. At a fresh ramified scalar prime its bottom is on the scalar line, also preserved by $L$. All five primary rows are now zero by alternation, signed orthogonality and the specified second lifts of $X,Q_w,R$. In particular $Y$ has a second Selmer lift $Y_2$.

In implementing this switch arrange
$$
                    \Phi_N(S)=0,\quad \Phi_C(S)\ne0,\quad
                                  \Phi_{R_2}(Y)\ne0 .               \tag{171}
$$
For the middle term $P S=0$. The paired slope contributions are the linear functional
$$
                        \sum_i \beta([P,B_{3,i}]e,Lm_i)
$$
up to a common nonzero orientation, by (218). The remaining old triple contributions cancel, and the switches and retained inert sites have $X=0$. At the latter sites $Y$ itself can lie in the scalar line and the projection formula still applies. This functional is nonzero by (163). For $\kappa_0=0$ the third cost minus the first is likewise the functional
$$
                        \sum_i \beta([L,B_{3,i}]e,m_i).
$$
Indeed $L$ is self-adjoint on the first module and its local difference is given by (169). This is nonzero by (168). On the direct sum of the possible paired assignments, two nonzero linear functionals can be made simultaneously nonzero since two proper hyperplanes do not cover that space. It suffices to use pairs for finitely many fixed Frobenius elements. In particular when $k_r\ne0$ use $m=d$ with a single suitable pair. These two differences are not affected by the subsequent Frobenius prescriptions at the new scalar switches.

For $\kappa_0\ne0$ take global third cohomology lifts over this split family. Their difference at the bottom has the form
$$
    R_3-L N_3=\lambda^2\bigl((\kappa_0 N_t+H_d)d+H_r r\bigr),\qquad
        dH_d=-\kappa_0 b\cup\psi,\qquad dH_r=\kappa_0\gamma\cup\psi.  \tag{172}
$$
Indeed the differential of the bottom difference is $[L,J]\cup X$, equal by (167) to $\kappa_0\gamma\cup c$ on $d$ and $\kappa_0\gamma\cup\psi$ on $r$. Use $dN_t=\gamma\cup c+b\cup\psi$. There is no $w$ component needed. The primitives may be taken from the seed: any discrepancy is an additive bottom change of $R_3$. The complete-boundary obstruction vanishes for $R_2$ since it is a coboundary there. The simultaneous third lifts use (174) as usual. On the branch groups $N_t=0$ and $L$ commutes through length three there by (167), so the regularized difference is exactly $(H_d,H_r)$ on $D_0$.

These two readings are independent modulo restrictions of additive characters over the positive ground field. On the elementary evaluation space use the two commutators on $b,\psi$ and on $\gamma,\psi$, correcting the $N_t$ commutator cost of the first by one on $\gamma,c$. The latter does not affect either primitive. Thus they give independent characters over $F$ with the asserted independence on restriction, as in (203). The no-cyclic-subextension and separated comparisons of C12/split.md retain both at the final root. At a main nonzero coefficient of $u$ or $v$, prescribe one of these two readings to make $\Phi_{R_2}(Y)-\Phi_N(S)$ nonzero by the reciprocity formula (127), including all fixed old contributions. One can arrange the seed $N_3,R_3$ locally actual at the retained inert places, by bottom approximation, before fixing the primitives; a possible additive $w$ difference is immaterial against $Y$. This variation does not change $\Phi_C(S)$.

In either case the $r$ regularization of $N_3$ can finally set $\Phi_N(S)=0$ by (126)–(127), using the nonzero main differences of $u$. All prior prescriptions are independent of this last reading. This proves (171).

## 5. Two further switches

We now have second lifts $N_2,C_2,Y_2,R_2$. In the secondary matrix on (170), $\Phi_{Y_2}(R)$ is $\Phi_{R_2}(Y)$ up to a common unit, by the adjointness of $\lambda$ in the CT pairing and alternation. It is nonzero. Thus by (171) and $\Phi_C(R)=0$ the two rows of $C_2,Y_2$ on $R,S$ are independent. The row of $N_2$ is zero.

We also require $\langle[N_2],[Y_2]\rangle=0$. Apply exactly the intervening construction of §§3–4 of projected-stop.md with $P Y_2=\lambda H w$ and (149)–(151), omitting $Z_1$ and using just $T=y r$ on a spare scalar site where $X=Y=0$. The same independence test for $H$ and the absence of extra forced labels use only the first spaces (170), not the primary value of $(R,S)$. Require $\Phi_{Y_2}(T)\ne0$ by (151). The argument of (157) gives zero primary pairings of $T$ with $R,S$ and $\Phi_C(T)=0$. In particular $L Y_2$ is available for the first cohomological comparison against $T$ on the $S$ row, without requiring it to be everywhere Selmer. At the retained inert places use the original untwisted splitting as in (157). By (175) all old secondary entries against $R,S$ persist during this switch; by (201) the earlier zero between $N_2,C_2$ persists. Replace $N_2$ by $N_2+\lambda s T$ as there, setting the remaining second-level pairing to zero. The lower comparison is unaltered and all the stated secondary entries persist.

Finally omit $y$, retaining the scalar labels $u,v,H$ and the extended second Selmer lifts $N_2,C_2,Y_2$. Use the family of projective-reading.md §3 again to retain the two second-level pairings by (201) and the six secondary entries by (175). The conditions on all earlier marked first labels are unchanged, so the incidence proof for (170) with $n=3$ gives exactly those five classes again. No new partner is required. The signed parity argument gives an actual class by the odd total dimension five. Independence of the rows of $C_2,Y_2$ excludes every negative class and every positive linear combination outside $X$, since the primary pairing vanishes. Therefore $X$ is actual. The image of $N_2$ is now in the span of the two negative first images and pairs to zero with $[C_2],[Y_2]$. It is zero, so the lower comparison follows from the actual second Kummer. This proves the additional sufficient cases.
