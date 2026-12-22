# All positive copies with an active cyclotomic digit

Work in C09/equal-index.md's positive setting. Assume $d=0$ at three, every tame ramification of $d$ is a ramification of $\theta$, and at least one such prime has $\mu\ne0$, where $\mu$ is the additive cyclotomic digit of that note. The two valuations of interest are $n_0=v_3(a)=1$ and $n_0\ge6,\ 3\mid n_0$. Keep the usual non-elementary assumptions, including independence of $d,L$. The local profiles below use the true $s=\theta$ lifts in the restricted interpolation of C22/universal.md §4. At a place with $\tau=d,\ \theta=c d$ the prescribed odd additive-projection discrepancy $p$ has unramified value $c\mu$ up to one fixed sign, by C09. This note gives the graph estimates and indicates the needed primary data. It does not by itself solve the terminal norm comparison with $U_z\ne0$.

## 1. Common data

Let $A=\langle\theta\rangle,\ B_0=\langle\tau,d,L\rangle$. Keep all ramified $d$ places positive. At the other tame places take the unramified, toric or common scalar conditions of C16/additive.md. In particular reserve a good split prime where $L\ne0,\ d=\theta=0,\ T$ ramifies, excluding $L$ from all the first axes. Use even total field degree prime to three and make all initially prescribed tame copies split, with all unallocated degree there filled by one unramified extension of even degree. If a toric prime is inert, its basic split copies have degree two. Extra copies killing $\theta$ can use degree at most six. Include at least one fixed split copy, rational at each split rational prime, and unramified quadratic at each inert one, doubling as necessary for the parity of the remaining degree. The further unramified completions then cannot exclude a fixed row previously locally admissible there.

At a ramified place the two odd elliptic lines are the ramified line $\langle d\rangle$ and the unramified line, respectively. The two odd surface lines are both $\langle d\rangle$. Thus $A\subset D_1$ while $A\cap D_2=0$. The intersection $B_0\cap K_1$ is $\langle\tau,d\rangle$, the intersection $B_0\cap K_2$ is $\langle\tau-d\rangle$ and $B_0^2\cap K_F$ comprises all four pure $\tau,d$ directions. For the latter, torsion supplies $\tau t,(\tau+d)e$, projection supplies $dt$, and all positive tame copies and the wild places with $d=0$ admit $de$. The two odd directions $\tau,d$ are independent by the ramified scalar at the $L$-exclusion place.

Use the prescribed $p$ at all tame $d$-ramified copies. In the following profiles $p$ is also permitted to have the private wild component in §2. At unramified places with $d\ne0$ or at diagonal places using a true local lift, take the corresponding local projected $p$ as required by the ordered comparison, with admissible adjustments of the lower letter. The dimension assertions require only that $p\in K_2$, $p$ vanishes at the private copies of the other marks, and that $p\perp\theta$. This last follows from the prescribed local entries since at ramification the sum is up to sign
$$
                \sum_{d\ \mathrm{ramified}}\operatorname{inv}_v(d\cup\mu)=0
$$
by reciprocity and $d_3=0$, and elsewhere $\theta\in D_2$. Let $q$ have opposite nonzero unramified readings on a pair of identical positive copies at the active prime and zero elsewhere. Then $q\in K_2\cap A^\perp$. Reserve at least a third active copy with zero $q$. Thus $p,q$ have independent unramified patterns on the ramified set, and no combination can be absorbed by the two common odd rows there. The exclusion site for $L$ can first be used to remove all coefficients of $L$, since the other rows there are zero or on the common graph.

Use
$$
                k_1=k_2=h+1,\qquad r_2=k_1-l-2 ,                  \tag{1}
$$
where $r_2$ counts complex places and $l$ finite split places. The desired elliptic first spaces are
$$
\begin{array}{c|cc}
 &\text{odd}&\text{additive}\\\hline
 E_1 &\langle\tau,d\rangle&\langle\theta\rangle\\
 E_2 &\langle\tau-d,p,q\rangle& A_2,\quad \dim A_2=2,\quad A_2\cap A=0 .
\end{array}                                                        \tag{2}
$$
For the graph impose an additional odd subspace $B\supseteq B_0+\langle p,q\rangle$ as specified below. In $E=A^\perp/B$ use $v=n-h-\dim B,\ w=h-1$, where $n=\dim U$. Provided the fixed intersections on $K_1,K_2$ with $B$ are those in (2), the odd elliptic inputs have dimensions $w,w-2$, respectively, since the restrictions to $A^\perp$ cost zero and one. Take a random complement $Z$ to the entire first $w$-plane. The probability of meeting the second input nontrivially is less than $1/18$. Write $H$ for the corresponding additive space. As before a nonzero odd line costs at most $3^{-w}$, and any $i$ independent additive rows modulo $A$ cost at most $3^{-iv}$. The new $B$ is imposed at the target only, reached using C22/three-prime.tex on the original $B_0$.

## 2. The near-root branch $n_0\ge6$

All wild places have $d=\theta=0$. Use two rational $T=1$ places and the degree-27 fillers of C24/c24dim.tex. Put $R_F=D_F\cap A^2$ and $r=\dim R_F\in\{0,1,2\}$. The only restrictions on $A^2$ beyond the direct conditions are the toric slopes where $\theta\ne0$. Thus for $r=1$ the row is $\theta(t+k e)$ with $k=\pm1$. For $r=2$ there is no such toric restriction. The target has odd dimension five and additive dimension $2r$. It requires $k_F-2h=5-2r$, equivalently
$$
                     k_F-2k_1=3-2r .
$$
Set the number of $\pi^2$ copies minus that of $\pi$ copies equal to this difference. Increase both together to large counts. Pad by $T=1$ copies to make the total filler count a multiple of six and increase further by multiples of six to obtain signature (1). This is feasible by the contribution of 13 against degree 27 of a $T=1$ filler. The degree remains $2\bmod6$.

Fix an odd pair $\Gamma=(u,b)\in K_F$ by the following nonzero readings, zero elsewhere.
1. At one active positive tame copy take $u=0,\ b=d$. Thus the functional of C09/equal-index.md on $de,\Gamma$ is nonzero.
2. On a first $\pi$ filler take $u\in K(1/T)\setminus K(T)$ and $b=0$.
3. On a second $\pi$ filler take $b\in K(T)\setminus K(1/T)$ and $u=0$.
4. On a split tame toric copy killing $\theta$ take $u$ ramified, $b=k u$, on its actual diagonal.

These entries annihilate $\theta$ coordinatewise. The two distinct wild axes exist by the grade calculation of C09/c09local.tex. Set $B=B_0+\langle p,q,u,b\rangle$, of dimension seven. The toric and first wild entries force any $u,b$ combination in $K_i$ to be zero. The independent unramified patterns of $p,q$ exclude them from $K_1$ and both surface axes. For a prospective pair
$$
                (\alpha u+\beta b,\gamma u+\delta b)
$$
modulo the four pure $\tau,d$ rows, the two private wild copies first give $\gamma=0,\ \beta=0$, and the toric diagonal then gives $\alpha=\delta$. Hence $B^2\cap K_F=\langle\tau t,dt,\tau e,de,\Gamma\rangle$. The second wild copy is essential in this argument with just one toric slope.

The reduced additive surface input
$$
          M=((D_F\cap(B^\perp)^2)+A^2)/A^2
$$
has dimension $2n-k_F-(2\dim B-5)-r=2v+r$. Use the estimates of C24/negative.md §3 with the two surface axes on the $\pi,\pi^2$ copies interchanged. Explicitly, each unmarked split toric copy saves one on either axis and costs one on one diagonal. Each balanced pair of unmarked wild $\pi,\pi^2$ copies has zero net cost on the axes and saves at least 26 on each diagonal. Each nondiagonal invertible transformation of an input pair preserving the allowed surface conditions forces one coordinate zero at each unmarked $\pi$ place, saving at least 13. A nonscalar diagonal transformation moves the toric line. Requiring any combination of scalar coordinates of one or two pairs to lie in $D_1+D_2$ saves at least 13 per $\pi$ copy if a $t$ coefficient occurs, and at least one per toric copy for a pure $e$ coefficient. Use copies with $\theta=0$ throughout these counts. The restriction and quotient losses are at most $2\dim B-5+r\le11$ per pair. All savings can thus exceed 40 after these losses. The estimates survive the imposition of one extra linear equation below.

For $r=2$ one can ensure a nonzero primary test on the pure $\theta t$ row via a private component of $p$. On a **third** $\pi$ copy prescribe
$$
        p_*\in K(T)\setminus K(1/T),\qquad p|_*=p_* .
$$
Because $d=\theta=0$, the two elliptics agree locally and the integral axis $e_2-e_1$ exists. A true local choice is $X_3=\lambda(e_2-e_1)P_2$ for a two-layer Kummer lifting $p_*$. Its $f$ projection has last entry $(-p_*,p_*,0)$ on $e_1,e_2,e$. In particular this imposes the required second elliptic letter and a first elliptic comparison with $-p_*$. Consider the functional
$$
      \Lambda(x,y)=\operatorname{inv}_*(p_*\cup x_*) .
$$
It vanishes on $A^2$ and is nonzero on $M$. Otherwise the odd pair supported by $p_*t$ only at this copy lies in $K_F+B^2$. The auxiliary exclusion removes $L$, and at the active positive ramification the independent unramified patterns force all $p,q$ coefficients to vanish. Then the private copy sees only the local $\tau$ line, contained in $K(1/T)$, a contradiction. Exactly the same nonvanishing proof works for $\Lambda$ plus any functional supported off this private place whose odd representatives at the active ramification are in the pure ramified lines.

For a fixed $r=2$ target apply the avoidance argument to $\ker\Lambda\subset M$, of dimension $2v+r-1$, to obtain intersection dimension exactly $r-1$. The incidence estimates use the margin just established, with $r-1$ in place of $r$ for the expected projective count. Since $M$ itself has intersection dimension at least $r$, it has dimension exactly $r$ and $\Lambda$ is nonzero there. The rank-two, rank-three and full coordinate independence exclusions are still imposed on all of $M$ with the larger margin. For $r=0,1$ apply the same argument directly to $M$. As in C24/negative.md, the total loss including the elliptic $1/18$ is less than one. Thus the $2r$ coordinates of the additional surface rows are independent modulo the two additive elliptic spaces. A spare scalar direction for identity movements can be retained since $h$ may be made arbitrarily large with $r$ fixed.

In the intended primary application the global first elliptic lower letter is $\kappa_1=\xi_y-d\theta+p$. Where this equals the local lower letter, it compares with the first surface axis on $\theta t$. On the private place its comparison with zero on that axis is exactly $-p_*$. On another place with $d=\theta=0$, zero lift and zero $p$, there is no further discrepancy. At a place of tame active ramification the torsion lifts of $\theta$ on the first elliptic and of $\theta t$ on the surface have equal scalar second digits, up to the off-axis term in the ramified line. This term pairs trivially with the two ramified test coordinates. The assertion that the whole comparison is represented by this private functional, or with harmless contributions as just stated, needs the local lift and transport assertions of C09 and C16. The incidence argument does not supply such a comparison.

## 3. The toric branch $n_0=1$

Use a rational $T=9$ place and one cubic $C_3$ place on the restricted $T=9$ profile. At the former $s=\theta$ is obtained from the $s=-\theta$ axis by subtracting the $W$ of C16/additive.md §10.1, using $2=-1$ in $\mathbf F_3$. Add $J$ copies of $P=\mathbf Q_3(\zeta_9,i)$ of degree twelve with $T=1,\theta=0$. The total degree is $N=4+12J$. From C24/equal.md the contributions to $k_1-l$ are $1,2,6J$. Thus (1) gives $r_2=1+6J$, leaving precisely two real places. At the split active tame prime take $9J+O(1)$ positive rational copies, with bounded additional replacements at the finitely many fixed places. At all other tame primes keep the numbers of diagonal places bounded. This can be done by a single unramified high-degree completion in addition to the bounded fixed copies. If the number of such completions must be adjusted for parity, use the same adjustment for every $J$.

Write $k=k_3$ for the wild slope and use the local conditions
$$
                     D_F=C(t+k e)\oplus P_0(t-k e).
$$
At all ordinary direct copies $C=P_0=D_1$. At a tame toric copy of slope $k$, $C$ is the entire local additive space and $P_0=0$, interchanged at the opposite slope. At the wild rational place $C=\langle\theta\rangle=D_1,\ P_0=0$. At the cubic and split wild places $C$ is full, $P_0=0$. This uses the profiles of C24/equal.md, with $d_3=0$. In the odd spaces orthogonality uses the metric $(-1,1)$, so
$$
                     K_F=P_0^\perp(t+k e)\oplus C^\perp(t-k e).
$$
Put $j=\dim C-\dim D_1,\ \rho=\dim D_1-\dim P_0$. If $m$ is the number of tame diagonal copies of slope $k$ minus the number of those of slope $-k$, then
$$
               j=2+7J+m,\qquad \rho=3+7J+m=j+1 .
$$
Indeed the two wild nonsplit copies contribute $0,2$ to $j$ and $1,2$ to $\rho$. The tame copies are split. Choose $J$ sufficiently large with $j$ odd. Then $\rho$ is even. The significant conclusion is that the number of diagonal surface rows may be large. The following graph keeps all of these rows and forces every additional row to be diagonal.

Take an odd row $b$ at a single active positive copy with $b=d$, and on one reserved split wild copy with $b\notin K_1$. Elsewhere set $b=0$. Use a split wild copy with $p=0$. This row annihilates $\theta$, belongs to $P_0^\perp$, and $b(t+k e)$ has nonzero $de$ functional by the formula of C09/equal-index.md. Set $B=B_0+\langle p,q,b\rangle$, of dimension six. As before $p,q$ are excluded from $K_1,P_0^\perp,C^\perp$ by their independent positive unramified patterns. The private wild copy excludes $b$ from $K_1,K_2,C^\perp$, and the good auxiliary site excludes $L$ throughout. Thus the elliptic fixed intersections are (2) and
$$
             B\cap C^\perp=\langle\tau,d\rangle,\qquad
             B\cap P_0^\perp=\langle\tau,d,b\rangle .
$$

For the same random complement as §1 require the following.
1. $H\cap P_0=0$. Here $P_0\cap A=0$ by the rational wild copy. The input in $E^\vee$ has dimension at most $n-k_1-\rho=v+5-\rho$. Its projective failure probability is at most $3^{5-\rho}/2$.
2. $H^\perp\cap C^\perp=\langle\tau,d\rangle$. The odd quotient input has dimension at most $k_1-j-2=w-j$. Its projective failure probability is at most $3^{-j}/2$.
3. $H\cap D_2$ meets $H\cap C+A$ trivially. In fact the possible offending rows before restriction and quotient lie in $D_2\cap(C+A)$. At each active positive split copy the first and second additive lines are distinct and $C=D_1$. Thus their dimension is at most $n-k_1-9J+O(1)=v-9J+O(1)$, and every offending row has nonzero image modulo $A$. The failure probability tends to zero.

Together with the elliptic $1/18$ these probabilities sum to less than one. It follows by scalar duality that the entire additive surface space is
$$
                   (H\cap C)(t+k e),\qquad \dim(H\cap C)=1+j.
$$
In the odd space the opposite diagonal has exactly $\langle\tau,d\rangle$; the common diagonal has
$$
                 H^\perp\cap P_0^\perp,\qquad
                   \dim(H^\perp\cap P_0^\perp)=1+\rho .
$$
The latter contains $\tau,d,b$; its other $\rho-2$ directions are independent of $p,q,L,\tau,d,b$. This follows from the stated intersections with $B$. The dimension $1+j$ and the extra count $\rho-2$ are both even. The common additive diagonal either contains $\theta$, or meets $A$ trivially, depending on the opposite-slope local tests. Its remaining directions are independent of the second elliptic additive rows modulo $A$ by requirement 3. A spare scalar direction exists for the identity movements. Indeed $h=1+r_2+l$ grows with coefficient at least $6+1+9=16$ in $J$, whereas the number of required additive scalar directions is $7J+O(1)$. All counts apply also when there is no tame opposite slope. No splitting of the two signs by an additional field extension is used.

The last requirements are arithmetic. C09/identity.tex proposes the additive and odd identity movements to set the alternating entries on the diagonal directions via the difference of the two scalar first digits. Retention of the $de$ test, of the prescribed projected $p$, and of the terminal frozen tests must be checked there. In particular $\tau-d\in U_z$ throughout this all-positive profile, so the original zero-$U_z$ version of the terminal argument is unavailable.
