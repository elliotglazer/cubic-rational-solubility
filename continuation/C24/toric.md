# The toric valuation at three

Use the notation of C24/n1.md and C16/additive.md §9. Assume $v_3(a)=1$, local solubility, $\theta,d\ne0$, and $d,L$ independent. Discard the elementary one-slope case with $\theta$ unramified away from three by the point of C16/additive.md §9. Use the local lifts and first interpolation of that note and C09/universal.tex. This is a dimension and reachability argument. Its branch with an extra odd class $\xi$ is conditional on an additional arithmetic input, as detailed below.

## 1. Three nonsplit wild extensions

All the wild places have $T=1,\ d=0$. At a wild place of local degree $b$, write $\varepsilon=1$ if it contains $\zeta_3$, zero otherwise. The additive and odd scalar spaces have dimension $b+1+\varepsilon$. The two elliptic conditions agree. The surface is the full diagonal $x(t+k_3e)$ in either sign by C16/additive.md §9. In particular
$$
                  k_F=b+1+\varepsilon .
$$
The use of $\theta_3(3)=0$ here is important. It gives $a/3\equiv\pm1\bmod9$ and the smaller normalized root has valuation at least six. At depth exactly three the two-cube comparison in the diagonal argument would meet the critical unit grade.

Use the positive real roots of powers of 3 below only as abstract generators of the local fields. Each field in the following table is nonsplit. Indeed the odd cubic field has no quadratic subfield and the sextic field contains $\sqrt3$ and is of odd degree over $\mathbf Q_3(\sqrt3)$, which does not contain $\zeta_3$. The columns give the dimension $k$ of the odd elliptic image $K(1)$, the dimension of the odd surface image and the difference $k-b/2$.
$$
\begin{array}{c|r|rr|r}
 &b&k&k_F&k-b/2\\\hline
 C_2=\mathbf Q_3(\sqrt3)&2&0&3&-1\\
 C_3=\mathbf Q_3(\sqrt[3]3)&3&2&4&1/2\\
 C_6=\mathbf Q_3(\sqrt[6]3)&6&4&7&1
\end{array}                                                        \tag{1}
$$
Use the model $Y(Y+1)=X^3$. For $C_3$ see C16/additive.md §8.1. Here is a verification of the other two entries. Put $\pi^b=3$, $v(\pi)=1$, and write $U_j=1+\pi^j\mathcal O$. The nonzero unit grades in the quotient by cubes are exactly the positive $j<3b/2$ not divisible by three, each with one-dimensional residue. This follows by expanding $(1+\pi^j x)^3$. At $j=b/2$ the resulting map on leading coefficients is $x\mapsto x+x^3$, bijective over $\mathbf F_3$, and higher grades are covered by the logarithm.

For $C_2$ any reading with a nonunit factor is trivial. Indeed each nonzero valuation of a factor is divisible by three, and $U_3$ consists of cubes. If both factors are units then $Y\equiv1\bmod\pi$. Write $u=2Y+1$. The condition $1-u^2\sim4=1+\pi^2$ is impossible in grade two since $-1$ is not a square in $\mathbf F_3$. This proves the first entry.

For $C_6$ the nonzero grades are $1,2,4,5,7,8$. If $v(Y)>0$ then $v(Y)=3v(X)$ and
$$
 Y=X^3-X^6\bmod \pi^9,\qquad
 1+Y\equiv (1+X-X^2)^3\bmod\pi^7 .
$$
Thus the class of $Y$, the inverse of that of $1+Y$, has grade at least seven. Canonical small roots for $X=\pi,\pi^2$ exist by Hensel and give nonzero classes of grades seven and eight. Indeed after dividing $1+Y$ by $(1+X-X^2)^3$ the first discrepancy in these two cases is $-3X$. Interchanging $Y,Y+1$ up to sign treats the other positive valuation. If $v(Y)<0$ write $Y=\pi^{-3m}v_0$ with $v_0$ a unit. Then $v_0(v_0+\pi^{3m})$ is a cube. Reduction modulo $\pi^3$ gives $v_0=\pm1\bmod\pi^3$. In fact for $m=1$ the same equation modulo $\pi^6$ gives $v_0=\epsilon_0+c\pi^3\bmod\pi^6$, with $\epsilon_0=\pm1,\ c\in\{0,1,-1\}$, since cubes of units have only constant and cubic terms in this quotient and $2\epsilon_0$ is invertible. Consequently $1+1/Y$ is a product of a cube and an element of $U_7$, by removing its terms of degrees three and six with cubes. The same conclusion for $m\ge2$ follows directly by removing the term of degree six if present. Thus $Y^2(1+1/Y)$ being a cube again puts the reading in grades seven and eight.

For the unit pair on $C_6$, put $u=2Y+1$. Then $v(u)>0$ and
$$
            1-u^2\sim 4,\qquad
                 \frac{4}{(1+\pi^2)^3}=1-\pi^8\bmod \pi^9 .
$$
Grades one or two of $u$ are impossible. If $v(u)=3$ its degree-four coefficient is zero, since the degree-seven term of $1-u^2$ would otherwise be nonzero after removing the term of degree six by a cube. Removing the degree-three term of $1-u$ therefore gives a digit of grade at least five. The factor $-1/2$ in $Y=-(1-u)/2$ has grade at least eight because the class of $4$ does. If $v(u)=4$, every $u=\pi^4(1+c\pi)$ works by the displayed congruence and $U_9\subset (C_6^\times)^3$. These readings supply grades four and five. Greater depth is impossible. This proves exactly the last entry in (1).

On all these nonsplit fields the actual two-layer axis lift of $\theta y$ exists by restriction from $\mathbf Q_3$ and has $s=-\theta$. In particular no linear sign relation is being inferred just from the first image.

## 2. Field, local conditions and indices

Use a prime-to-three **even** degree $N$, with prescribed signature. The field does not contain $\zeta_3$ since it has a nonsplit place. More generally use the Eisenstein disjointness prime of C24/c24dim.tex. The interpolation, movement, common scalar and closed-point descent arguments use disjointness and degree prime to three. A sign involution on the finite quotient need only exist for a three-group kernel and does not require a real embedding.

At three add arbitrarily many copies of the split degree-twelve extension $P=\mathbf Q_3(\zeta_9,i)$ from C16/additive.md §9. They have $\theta=0,\ k_1=k_2=7,\ k_F=14$. Use the nonzero $s$ mark there and reserve many unmarked copies. All nonzero $s$ shifts on these split marked copies are actual lower Kummers $W$. Thus $[s\cup v]=0$ there for $zv$ a local opposite Kummer, by pairing $W$ with $zv$ on the split field. There is no split wild place with $\theta\ne0$.

Use both signs at many split tame copies of one ramification of $d$. Such a ramification exists since $d\ne0$ and $d_3=0$. A nonsplit rational prime can be made split by the unramified quadratic extension without losing ramification. If $\theta$ is tamely ramified use such a common ramification of $d,\theta$. Mark any tame toric slope other than $k_3$ on copies killing $\theta$. Include the split auxiliary exclusions of $L$ of C24/n1.md §1. Except as specified below take **all** tame sites of the initial profile split, including places used to fill the prescribed total degree. This can be done by completing the degree with an unramified even-degree extension at each chosen rational prime, since the replacements consume even total degree at each prime. At rational primes already split use even numbers of the prescribed copies. The prime-to-three congruence and signature do not depend on the growing multiplicities, because only the copies of $P$ enlarge the total degree. Increasing these numbers sufficiently first, or prescribing finitely many tame copies and then increasing the number of $P$'s, realizes all prescribed data.

The fixed surface intersection $R_F=A^2\cap D_F$, for $A=\langle s,\theta\rangle$, has dimension $r\le1$ by C16/additive.md §9. More explicitly $s$ is independent from $\theta$ at the marked copy of $P$, and the remaining nonsplit wild copies retain nonzero $\theta$ at least at $C_2$. Thus $R_F$ lies on the common slope $k_3$ on both coefficients. A negative tame copy at a common ramification excludes the $\theta$ term since $s=0$ and the $e$ line is unramified. A marked opposite toric slope excludes the $s$ term. In the absence of both exclusions the elementary point applies. If only the $\theta$ term remains, test it at the remaining local places. A nonzero $\theta$ at an opposite-slope tame place excludes it. Whether this occurs can be fixed before choosing the nonsplit data by using the same prescribed tame places and making any extra unramified degree completions in fixed residue classes modulo six. More directly the test depends on restrictions of $\theta$ at the chosen split places, so one may use one fixed split quadratic copy over every nonsplit rational prime and one rational copy over every split rational prime, repeated twice if needed. Every remaining restriction to an unramified even-degree extension factors through one of these and cannot exclude a row not already excluded. At the optional nonsplit tame places below $\theta=0$. Thus the value of $r$ is noncircular.

If there is a sign-inert rational tame ramification of $d$, use one such prime $p$ to make $k_1-k_2=1$. For $r=0$ use one positive and one negative rational copy at $p$. For $r=1$ use one positive rational copy and one degree-three nonsplit copy killing $d$, for instance the extension by its cube root. On the last copy use the negative reference with trivial scalar, with both elliptic images and the surface odd image zero. Indeed $\theta=0$ here, and this is a non-toric tame place with unramified axes, by the near-pair or good reduction formula. The positive rational copy has dimensions $(1,0,2)$ on $E_1,E_2,F$, and the negative copy $(1,1,1)$. These follow from the ramified torsion lines and zero odd unramified spaces at a nonsplit tame place. The remaining degree at $p$ can again be filled by a split extension of even degree.

Write $l$ for the finite split count of the recording set and $h=1+r_2+l$, with $r_2$ the number of complex places. Use this table, where the last column is the prescribed number $R=N-2r_2$ of real places.
$$
\begin{array}{c|c|l|c|r|r|r}
\text{inert ramification}&r&\text{nonsplit wild copies}&N\bmod12&
 k_1-l-N/2 & k_F-2l-N & R\\\hline
 \text{yes}&0&2C_2&4&0&5&0\\
 \text{yes}&1&C_2&2&0&3&0\\
 \text{no}&0&2C_2+C_6&10&-1&3&2\\
 \text{no}&1&2C_3+C_2&8&0&3&0
\end{array}                                                        \tag{2}
$$
In fact a split wild copy contributes zero to both middle differences, a nonsplit wild copy contributes the last column of (1) and one, respectively, and a nonsplit tame copy contributes $k_1,k_F$. Thus all the rows of (2) give
$$
         k_1-h=-1,\qquad
         k_2-h=\begin{cases}-2&\text{inert},\\-1&\text{otherwise},
                         \end{cases}\qquad k_F-2h=3-2r .
$$
The number of split tame copies can grow freely at a fixed prime by replacing one large degree completion. Later good split common scalar or unramified places, and unramified good nonsplit places, have zero contributions to the differences. The total degree is always prime to three.

## 3. The common graph, witnesses and reachability

The fixed odd rows with $B_0=\langle\tau,d,L\rangle$ are those of C24/n1.md (2). Both signs at a split tame ramification give the opposite exclusions and the auxiliary $L$ site excludes it coordinatewise. Use $B=B_0$ in the inert case. Otherwise add the odd vector $\xi$ of C24/n1.md §7, with opposite nonzero unramified readings on a pair of identical positive tame split copies and zeros elsewhere, and set $B=B_0+\langle\xi\rangle$ just for the target graph. In this case only $B_2$ gains a direction. We have $A\subset D_1$, while $A\cap D_2$ is either $\langle s-\theta\rangle$ if $\theta$ is tamely ramified, or $A$ otherwise. In the latter case $\theta$ vanishes at all tame ramification of $d$ by the unramified and proportionality tests, and the two elliptics agree at all remaining places.

Put $v=n-h-\dim B,\ w=h-2,\ n=\dim U$. The reduced odd elliptic inputs to the graph have dimensions $w-1$ and either $w-2$ or $w-1$, respectively. Indeed
$$
 \dim L_i=k_i-2+\dim(A\cap D_i)-\dim(B\cap K_i)
              =w+\dim(A\cap D_i)-3
$$
by (2). Thus a random graph missing a fixed $w$-plane containing $L_1$ costs less than $1/6$ in the second elliptic avoidance. The reduced additive surface space $M$ has dimension $2v+r$, by the same calculation as in C24/n1.md. The following estimates use unmarked copies so the localizations of $A$ there are zero whenever used for coordinate projections at wild places.

* For rank-one directions relative to $n-k_1=v+1+\dim B$, each unmarked copy of $P$ saves seven on either axis and on the opposite diagonal and costs seven on the diagonal of slope $k_3$. Every negative tame split copy at a ramification of $d$ saves one on each diagonal, since its two surface lines are distinct, and has zero cost on the axes. Every positive split tame copy there has zero cost on each axis and no cost on either diagonal. Thus all four rank-one bounds can be made at most $v-30$. The residual tame completions number only a bounded amount and all other fixed costs are bounded. To arrange the growing counts, take many copies of $P$ and at one tame place use more than seven times their number of negative split copies. A rational split ramification has $N$ possible such copies, while an inert ramification has $N/2$. The latter gives only six times the number of $P$'s. The inert case with this shortage is addressed separately below.
* Projection of any nonzero combination of a pair of surface coordinates into $D_1+D_2$ loses at least one dimension on each negative tame split copy if the $e$ coefficient is nonzero. This uses $D_1=D_2$ equal to the ramified line, while the $e$ line is unramified. A pure $t$ coefficient loses seven on every unmarked copy of $P$. Since $\dim A\le2$, restriction by the tests of $B^2$ and quotienting by the old rows can restore at most $2\dim B-3+r\le6$ dimensions.
* Positive tame split copies give separation of the extra elliptic directions modulo $A$, by the estimate of C24/n1.md §5.

With these savings the proof of C24/negative.md §3 at $r\le1$ gives simultaneous avoidance. In particular both additive elliptic dimensions are three and the additive surface dimension is $2r$, with its extra pair $\delta$ when present independent in both coordinates modulo the sum of the two additive elliptic spaces. The hyperplane can have value one on the two elliptic extras when $\theta$ belongs to both elliptics. On a surface witness use readings $(1,0)$ for $\theta(t+k_3e)$, and $(0,1)$ for $s(t+k_3e)$. When $\theta$ is excluded from the second elliptic only the first elliptic extra needs nonzero reading.

The $M_z$ movement and pivot inequalities follow from the many negative tame split copies, which each save one and annihilate $M_z^\perp$ locally. Here $n-2h=R+\#\{\text{nonsplit finite sites}\}-2\ge-1$. On the target $U_z=0$, since the two odd elliptic spaces meet just in $\langle\tau-d\rangle$ and a negative tame split copy excludes that line from the odd $e$ projection. At any intermediate assignment $\tau\notin U_z+\langle d,L\rangle$ by the two opposite tame signs and the auxiliary exclusion of $L$. With $\xi$ present only these old movements using $B_0$ are asserted.

## 4. Checking multiplicities at a single ramification

Write $J$ for the number of copies of $P$, so $N=12J+O(1)$. At a split rational ramification of $d$, take $8J+O(1)$ negative copies and $J+O(1)$ positive copies, with even numbers. The diagonal deficit at the wild slope then grows by $J+O(1)$, and all other bounds only improve. If there is no split rational ramification, $\theta$ is tamely unramified, since its tame ramification would be a split common ramification. Consequently the non-elementary case has an opposite toric slope at some other rational prime by C16/additive.md §9. At the inert ramification take $5J+O(1)$ negative and $J/2+O(1)$ positive copies over the unramified quadratic extension, fitting even with the bounded nonsplit exceptions of (2). At that distinct toric prime take $3J+O(1)$ unmarked split copies of the opposite slope, killing $\theta$ if necessary as discussed next. Each saves one on the wild slope and costs one on the other. The total savings on the two diagonals are at least $J+O(1)$ and $9J+O(1)$ respectively. For this **rank-one** estimate no killing of $\theta$ on those unmarked toric copies is needed. Use ordinary split copies of degree at most two for the growing count and $s=-\theta$ if $\theta\ne0$. Only the bounded number of marked copies need have $\theta=0$, by passing to extensions of degree at most six. Thus the growing toric count fits even at an inert rational prime. The projection estimates in §3 use the wild copies and the negative ramification copies, independent of this extra toric count.

The variant with no sign-inert ramification has a split rational ramification and only requires the first count. In that variant realization of the extra odd $E_2$ direction by a genuine point, or its separate elimination, remains an input. The two-dimensional first space of that sign before torsion removal does not itself prove this realization.
