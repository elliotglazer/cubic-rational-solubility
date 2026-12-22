# C25. Partners with controlled lower projection in the first commuting row

Continue [incidence.md](incidence.md), using in particular the prime-values hypothesis of §2 and the compatible seed, full rotation and local probe hypotheses there. Write $D_0=\langle d_0,r\rangle$, $\epsilon_w=1_{cw\in\mathcal L}$ and $\epsilon_L=1_{LX\in\mathcal L}$. This note uses the stronger half of (109)
$$
      D_2\ne0\quad\text{on the kernel of }b,\psi,\gamma                  \tag{113}
$$
in the fixed preseed data of [second.md](second.md) §2. It proves both the mixed rank bound and the lower comparison (146) of [C12/compare.md](../C12/compare.md) whenever
$$
                 \delta>0\quad\text{or}\quad\epsilon_L=1 .              \tag{114}
$$
Here $\delta$ is the coupling deficit (105). The case of both flags zero does not use (113). The lower comparison gives solubility for the marked class under finite mixed three-primary Sha, with all the other hypotheses of that comparison.

## 1. Repeated probes and the one extra character

Retain the detecting probes of (103), independently of all further probes chosen here. Take a pair of split scalar probes at a fixed Frobenius in (113) with slopes $1,0$ as in [second.md](second.md) §1, and take additional copies as needed. At these probes $b=\psi=\gamma=0$, $c=a\tau$ with $a=1,0$ respectively, and $\tau$ has the same nonzero inertia in the chosen orientation. In particular the Hilbert pairing of $\tau$ with the unramified second character below is the same nonzero quantity at the two places. One can use copies split over the same initial prime for this comparison, or use the tame normalization of inertia at split primes with the same Frobenius. Require also separate split $\gamma$-axis copies, where $b=\psi=c=0$ and $\gamma$ is unramified nonzero. All these are old probes before the final switch.

Only for $(\epsilon_w,\epsilon_L)=(0,1)$ we need the following extra marking. In a signed lifted basis $w,d_0,r$, let $j$ be the $w,d_0$ entry of the second action digit. Such lifts are obtained by averaging each basis lift in its involution sign. The entry is a genuine additive character over $K$. Indeed the entire first action preserves $w$ and $D_0$, so the cross entry of the action vanishes modulo $\lambda^2$ and its coefficient modulo $\lambda^3$ adds under products. It is unaffected by scalar twisting and has positive sign because $w,d_0$ have the same sign and $\bar\lambda^2\equiv\lambda^2\bmod\lambda^3$. On the kernel of the rotations it equals $-D_2$ in the chosen skew matrix conventions: $Jd_0=-D_2 w+(A_2-C_2)r$ up to the scalar diagonal. The value there is independent of the lifts. Thus $j$ is independent of $b,\psi$.

In that case include $j$ in the elementary data $F_0$ of [C12/split.md](../C12/split.md) §1 and at the initial inert primes require its vanishing, by splitting the fixed preseed data there. The argument of (155) is unchanged: the displayed commutator detecting $N_t$ kills all additive characters, and the two retained slopes still detect $\tau,c$ independently modulo preseed data. The changes of $\psi$ and sign over each old boundary value in §3 of that note remain available by restriction from the enlarged Galois field. Consequently (101) holds with $Q=\langle b,\psi,j\rangle$ in place of $\langle b,\psi\rangle$. In (103) retain one further untouched scalar probe at the same Frobenius as (113). The other old labels have only multiples of $\tau$ or zero there, whereas $j$ is unramified nonzero. This forces the coefficient of $j$ in every coordinate to vanish, including on either block projection. Thus (103) and (104) are unchanged. The rank estimates allow a bounded increase of the label dimensions. The case selection can also be avoided by preparing this extra marking in all cases under (113).

## 2. The scalar tuples

Choose two scalar tuples $y,z\in V$ as follows. On the slope pair take both equal to $\tau,-\tau$ in order. On a separate $\gamma$-axis pair put $y=\pm(\tau-\gamma)$, $z=0$, and on another put $z=\pm(\tau+\gamma)$, $y=0$. Use opposite signs on each pair, with the same old readings and inertia orientation on the two copies. Set both zero elsewhere. These choices yield
$$
            y w,\ z d_0,\ z r\in\mathcal L,\qquad
                         y,z\in Q^\perp .                              \tag{115}
$$
Indeed $b,\psi$ vanish on the supports, and any $j$ costs cancel on paired copies. At a $\gamma$-axis place the $w$ graph has line $\tau-\gamma$, distinct from the common $D_0$ line $\tau+\gamma$.

Enlarge the incidence label space $P$ by the indicated subset of $y,z$, keeping $Q$ unchanged. No new marking of the root field is used for this enlargement. In the enlarged fixed spaces the only changes are
$$
   \begin{array}{c|cc}
     \text{added scalar}&A&B\\ \hline
       y&y w&0\\
       z&z d_0&z r
   \end{array}                                                       \tag{116}
$$
with independent entries. For the proof first restrict to the untouched detecting probes. The old-label contributions are constrained exactly as in (103). At the dedicated $\gamma$-axis copies those old tuples are individually on their graph lines, even if they fail the old test elsewhere. Thus the distinct graph lines force the $y$ coefficient in the $D_0$ block and the $z$ coefficient on $w$ to vanish. Every remaining added tuple separately passes the local tests by (115), leaving exactly the original fixed-space conditions on the old labels. Independence follows from the same untouched and dedicated probes.

## 3. Primary entries

Whenever the corresponding exceptional test occurs, its primary row is the local functional of (110). In particular the entries
$$
       (cw,y w)_{\rm prim},\qquad(cw,z d_0)_{\rm prim},\qquad
                     (LX,z r)_{\rm prim}                               \tag{117}
$$
are nonzero whenever used. Only the slope-one member contributes. The slope-zero and $\gamma$-axis probes have $X=0$ and the first Kummer graph is preserved by $P_w,L$. At slope one the two $w,d_0$ coefficients of $-D_2e$ in (110) are both nonzero, as is the $r$ coefficient $D_2$ of the other row. Retaining paired copies for costs imposes no cancellation on (117).

For $(\epsilon_w,\epsilon_L)=(0,1)$ the additional entry needed is
$$
                         (z d_0,y w)_{\rm prim}\ne0 .                  \tag{118}
$$
Here and in (117) a tuple denotes the genuine global class provided by (101)–(102). A global cohomological second lift of $z d_0$ exists since the local connecting classes vanish everywhere and the constant bottom module over $K$ has injective localization in degree two by the Brauer theorem. The mixed length-two module splits into $w,D_0$ over $K$, by the block form of the first digit. Project this lift to the $D_0$ block. Hence the pairing against $y w$ sees only the $w$ component of local actual second lifts, up to the overall pairing sign.

At the two scalar probes $z d_0=\pm\tau d_0$ has a local actual second lift by torsion division whose $w$ component is $\pm j$. The two products with $y=\pm\tau$ therefore add to twice the same nonzero Hilbert value. Elsewhere on $S$ at least one tuple is zero. At every other split scalar switch the local first graph is scalar and $j=0$ by the extra marking. A local multiple of the scalar torsion on $d_0$ again gives zero $w$ component. The same holds at the retained inert primes. At good unramified places use unramified lifts, whose pairings with unramified classes are zero. Conjugate components contribute equally by the common sign of the two classes and invariance of the polarization pairing. This proves (118).

## 4. Attaining both fixed spaces

The following choices give the enlarged dimensions $a',b_*'$ and target difference $d$. As in [imbalance.md](imbalance.md) this requires $n=d+1$ retained inert places.
$$
 \begin{array}{cc|c|ccc}
 \epsilon_w&\epsilon_L&\text{adjoin to }P&a'&b_*'&d\\\hline
 0&0&\varnothing&3&1&2\\
 1&0&y&5&1&4\\
 1&1&z&5&3&2\\
 0&1&y,z&5&3&2
 \end{array}                                                         \tag{119}
$$
For $\delta>0$ the end of [incidence.md](incidence.md) §6 applies verbatim to the enlarged spaces with dimensions (119). In particular both fixed spaces are attained simultaneously by one $G$.

If $\delta=0$ under (114) then both flags are one. The two Lagrangians $\mathcal L_w,\mathcal L_{D_0}$ are independent direct summands. The fixed dimensions on $w$ are $a_w'=2,b_w'=0$ and on $D_0$ they are $a_{D_0}'=b_{D_0}'=3$. For clarity the following probability argument applies to any bounded enlargement for which these block differences equal $d,0$, respectively.

Write $P',Q'$ for the enlarged scalar labels, of dimensions $p',q'$. In $V'= (Q')^\perp/P'$ the image
$$
      L_0=((\mathcal L_w\cap (Q')^\perp)+P')/P'
$$
has dimension $N-q'+b_w'-a_w'=N-q'-d$, where the $w$ factor is suppressed. This is complementary to the dimension $g'=N+d-p'$ of $G'=G/P'$. The $w$ block is minimal on both sides precisely when $G'\cap L_0=0$ by orthogonality. Counting complements gives probability
$$
  \frac{\prod_{i=1}^{g'}(1-3^{-i})}
       {\prod_{i=\dim V'-g'+1}^{\dim V'}(1-3^{-i})}
     \ \ge\ \prod_{i\ge1}(1-3^{-i})
     \ \ge\ \frac{16}{27}\left(1-\frac1{18}\right)>\frac12.
$$
On $D_0$ apply the one-quadratic full-support count in (107)–(108) directly to the Lagrangian $\mathcal L_{D_0}$. Its normalized expected excess is at most $3^{b_{D_0}'-a_{D_0}'}(1+o(1))=1+o(1)$. The two proper axis contributions are $o(1)$ by repeated $b$-axis probes. Hence this block is minimal on both sides with probability at least $1/2-o(1)$. The two good events intersect. This proves simultaneous attainment also in the uncoupled case of (114).

## 5. Consequence

Torsions and $X$ lie in the primary radical. The two signs pair orthogonally. In the second row of (119) the additional positive pair is the first of (117). In the third row the two additional pairs are the last two of (117). In the fourth row use (118) and the last of (117). Thus in every case the radical modulo torsion is exactly the line of $X$.

The negative first Selmer is spanned by $Dr$, with at most $LX,z r$ added. Its $e$ coordinate is contained in $\langle b,\psi\rangle$, since $Dr=b d_0+(\tau+\gamma)r$ and $LX=-\psi d_0+c r$. Localized scalar coordinates identify global characters injectively by (101). This proves (146), giving the claimed lower comparison under finite mixed three-primary Sha.

The remaining uncoupled case $\delta=0,\epsilon_L=0$ always has $\epsilon_w=1$. There a $w$-only positive partner gives unequal block differences even when the total dimension is correct. The second row of (119) does not apply in that case.

For the remaining uncoupled case under (113), see [defect-partner.md](defect-partner.md).
