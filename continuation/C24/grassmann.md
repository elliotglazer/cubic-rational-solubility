# C24. Simultaneous first dimensions in the mixed wild case

The integrated version C24/c24dim.tex uses the terminal-compatible marks in §6 and the two-scalar avoidance proof, with no auxiliary R row. This note retains the stronger three-scalar calculation for C23.

Snapshot 8983a79. This is a second route independent of the higher path interpolation of C24/result.md. Use the generic additive marked reflection of that note, local solubility, $a\in\mathbf Q,\ v_3(a)=2$, the compatible signs and actual maps of C16/result.md §1. Write $D=2a(a^2+27),\ h_0=(a^2-9)/(a^2+27),\ d=\epsilon\kappa(D),\ L=-\epsilon\kappa(h_0),\ \tau=\epsilon\kappa(T)$, and $\theta$ as in C09/result.md. Assume the model and first Kummer descriptions of C09/result.md, C09/wild.md, notes/fano-rational-genus-two.md, the simultaneous first lifting construction C09/firstlift.md and the corrected two-site movement and pivot corollary of C16/c16move.tex. In the last input **arbitrary** new directions annihilating $\tau,d,L$ in the summed pairing must be allowed, with no local $\theta$ restriction. All assertions using those inputs are conditional on them. No rank or independence of the two repeated elliptic factors is assumed.

Let $m=1$ if $\theta$ ramifies at any tame prime and $m=5$ otherwise. In the second case discard $a=\pm9$, where $D=9(\pm6)^3$ and the elementary point of C30 suffices. On a single working field of odd degree prime to three and a single twist one can have $X_2=\eta+\lambda\xi$ locally Kummer with the following **first Selmer spaces**, including torsion, $s=\xi_h$.
$$
\begin{array}{c|cc}
 & \text{additive } A_i&\text{odd } B_i\\\hline
 E_1& \langle s\rangle&\langle\tau,d\rangle\\
 E_2& \dim m,\quad s-\theta\in A_2 &\langle\tau-d\rangle\\
 F &0&\langle\tau t,dt,(\tau+d)e\rangle .
\end{array}                                                    \tag{1}
$$
The odd $F$ notation uses $t,e$ in that order. For $m=5$, $A_2$ contains $s,\theta$ separately. Explicit independence is verified below. This also bounds the triples of odd scalar classes $y,p,r$ satisfying $y,p\in B_1,\ y-r\in B_2,\ (p,y+r)\in B_F$. All three entries are in $\langle\tau,d\rangle$.

Under the further frozen norm input C09/terminal.md the same dimensions hold on a terminal twist with a genuine $d$-point on $E_1$. Section 5 records the implications for finite groups, §6 supplies marks compatible with the terminal comparison, and §7 supplies the extra primary witness when $m=5$. Control of the opposite testers on $J$ remains a separate issue.

## 1. Local conditions and two toric signs

For each finite local field in the profile denote by $K_i$ its odd Kummer space and by $D_i$ its additive Kummer space. They are exact annihilators for the scalar local pairing, with the signed diagonal metric for $F$. We also use this notation for their sums. Write $n_v=\dim H^1(k_v,\mathbf F_3)$. Away from three this is $1+\mathbf1_{\zeta\in k_v}$, and above three add $[k_v:\mathbf Q_3]$. At a place containing $\zeta$ the two signs coincide, so the dimensions of $K_1,K_2,K_F$ are $n_v/2,n_v/2,n_v$. The elliptic odd conditions are $K(T),K(T/D)$ in the notation of C09/wild.md.

At three we use the negative choice $\tau=-d,s=0$ and the positive choice $\tau=d,s=\theta$ of C09. On rational copies the odd spaces are
$$
\begin{array}{c|ccc}
 &K_1&K_2&K_F\\\hline
 -&\text{full}&\langle d\rangle&\langle dt\rangle\\
 +&\langle d\rangle&0&\text{full}.
\end{array}
$$
The additive annihilator of $d$ there is $\langle\theta\rangle$. Here $d,L$ are independent over $\mathbf Q_3$. Indeed at an odd tame ramification of $\theta$ the valuation of $a^2+27$ is positive and prime to three, so **local solubility** gives that 3 is a local cube by paper/negativehesse.tex, negative:threetame. At two $\theta$ is unramified, as at any remaining tame place, so it kills the unit 3 there. Reciprocity gives $\theta(3)=0$ at three. For $a=9u$ the two classes $u=\pm1\bmod 9$ give the cyclotomic radical up to cube and inversion. Moving $u$ by $3$ modulo nine changes it by a nontrivial depth-$3/2$ unit in $\mathbf Q_3(\zeta)$, hence a nonzero unramified character by the Artin–Schreier reduction. This forces $u=\pm1\bmod9$ as in notes/fano-additive-vanishing.md §6. Thus $D\sim9,\ h_0\sim2/3$. On quadratic copies $P=\mathbf Q_3(\zeta)$ take the restrictions. Rational exclusions persist by trace and restriction. On a negative $P$ copy the two pure $F$ axes are planes with intersection of dimension one, the $t$-plane being the sum of the rational lines $d,\theta$ and the $e$-plane the full rational additive space. This follows by decomposing for the quadratic involution and using C09/wild.md. On either copy each axis is a plane.

At tame primes take the default negative profile. Both odd elliptic dimensions agree. At ramification of $d$ both parameters ramify, so both odd conditions are the same torsion line, by the split calculation and descent. Elsewhere both are unramified. At a tame ramification of $\theta$ reserve also positive copies. Such a prime is sign-split, $d$ ramifies, $\theta=c d\ne0$, and at a positive copy $K_2$ is unramified so $\theta\notin D_2$. At a negative copy $K_F$ contains the pure unramified $e$-line by C09/result.md, so no additive member with nonzero $e$-coordinate proportional to $\theta$ is possible.

Use additional sign-split toric copies, killing $d,\theta$, with $T=1$. A toric prime here means a nonzero valuation of $(3+a)/(3-a)$. At least one exists since this ratio is a 3-adic unit different from $\pm1$. Over sufficiently large finite local extensions the two elliptic conditions are unramified and the $F$-condition is
$$
                 \{(v,kv):v\in H^1(k_v,\mathbf F_3)\},\quad k=\pm1 .
$$
The sign reverses with the sign of that valuation. Indeed after normalizing the unit root to one, a point with $z$ of valuation one and arbitrary leading unit has second reading $(z-r_1)/(z-r_2)$ equal to $z$ or $1/z$ modulo cubes according as $r_1$ or $r_2$ vanishes to positive order. The equation $X^3=(z-r_1)(z-r_2)/z$ is soluble by reduction and Hensel since the vanishing root has valuation at least three. These readings span the graph, which exhausts the dimension. Fixed coordinate signs do not affect reversal.

If $\theta$ is tamely unramified, **both signs occur**. Write $a=9A/B$ with coprime $A,B$ prime to three. Every odd prime divisor of $3A^2+B^2$ is split and occurs there to a multiple of three, since at either choice of $\lambda$ one of $3A\pm B\lambda$ vanishes to exactly that order and the other is a unit. The two-adic order is two if both are odd, zero otherwise. Thus $3A^2+B^2=g^2 C^3$ with $g=2$ or $1$ respectively. Also $\gcd(B+3A,B-3A)=g$. Absence of one sign would imply $B\pm3A=\pm g$. Substitution gives
$$
                  C^3=3j^2\pm3j+1,\qquad j=2A/g .
$$
Replacing $j$ by $-j$ if necessary, this is $(j+1)^3-j^3$. Fermat's theorem for exponent three forces $j=0,-1$; the possibilities with $A\ne0$ have $|A|=1,\ g=2$ and $3A^2+B^2=4$, hence $a=\pm9$. This proves the claim.

On six copies of a toric sign impose $X_2=\lambda W$, where $W$ is a first unramified Kummer on $J^\chi$ with $W_h=1$ on Frobenius. Use both signs in the tame-unramified case. The argument in C24/result.md §2.1 is short. The saturated inertia image reduces on $F$ to $t+k e$ by its nonzero ramified Kummer readings. Its reduction on $J$ is $b+kz$, since multiplication of a primitive lift by $\lambda$ has this nonzero reduction. The saturated inertia kernel is its perpendicular by unitarity. Its reduction contains $h+k b^*$. Lift this vector to the invariant lattice and apply $({\rm Frob}-1)^{-1}$ in the invariant rational representation to the lift divided by $\lambda$. The inverse exists by finiteness of local torsion. The resulting divisible torsion point has first coboundary with the prescribed unramified value, giving $W$. Thus $s\ne0,\ \theta=0$ at these marked copies. Use as many further unmarked copies with $X_2=0$ as needed.

## 2. Wild fillers and the exact two indices

Use the odd local extension
$$
 K=\mathbf Q_3(\sqrt[3]3,\sqrt[3]4,\mathbf Q_3(\zeta_9)^+).
$$
After adjoining $\zeta=\zeta_3$, the three radicals $3,4,\zeta$ are independent by valuation and the unit grades two and one. None of their nonzero combinations defines the unramified line of grade three. Hence the compositum has degree 27 over $P=\mathbf Q_3(\zeta)$ and is totally ramified, so $K/\mathbf Q_3$ has degree and ramification index 27. The odd rational classes and $\theta$ vanish there. Write $\pi$ for a uniformizer, normalize $v(\pi)=1$, and use $X_2=0$. The odd dimensions and their discrepancy are
$$
\begin{array}{c|ccc|r}
 T&K_1&K_2&K_F&\dim K_F-2\dim K_1\\\hline
 \pi&15&15&29&-1\\
 \pi^2&14&14&29&1\\
 1&13&13&26&0 .
\end{array}                                                     \tag{2}
$$
In fact $K_F=K(1/T)t\oplus K(T)e$ by C09/wild.md. For a nonunit valuation class the independent grades of $K(T)$ after torsion are $0<j<81/2,\ j\equiv v(T)\bmod3$. Use the small $Y/T$ chart of C09/wild.md for inclusion. For equality restrict to $K(\zeta)$, where all the corresponding grades exhaust the dimension by duality. The odd subfield grades have doubled valuation there, so the same argument proves equality over $K$.

For $T=1$ write $V=2Y+1,\ x=\sqrt[3]4 X,\ w=x+1$. The equation is
$$
                 V^2=x^3+1=w^3-3w^2+3w .
$$
Since 2 is a cube the reading is $1-V$, up to sign and inversion for replacing $V$ by $-V$. Its entire image is the image of the units of depth $>3e/4,\ e=27$. For inclusion of these units, if $v(V)>3e/4$, solve $w=V^2/3+w^2-w^3/3$ by contraction on $v(w)>e/2$. Conversely $v(w)>e/2$ gives $v(V)>3e/4$. For $0<v(w)<e/2$, the ratio $V^2/w^3$ is one to depth $e-2v(w)>0$. Therefore $w$ is a square $r^2$ and one can choose the sign with $v(V-r^3)\ge e-v(w)/2>3e/4$. This makes $1-V$ equal to $(1-r)^3$ up to a unit of the asserted depth. When $v(w)=0$ choose the sign making $1-V$ a unit, and the same comparison works with depth $e$. When $v(w)<0$, the relative error in $V^2/w^3$ has depth at least $e-v(w)$, and the relative error in replacing $1-r^3$ by $(1-r)^3$ has depth at least $e-v(w)/2$. These also suffice. There is no equality case at $e/2$. The nontrivial graded pieces of the indicated unit image have $3e/4<j<3e/2,\ 3\nmid j$, each of dimension one, by expanding a cube and using the logarithm above $3e/2$. Their number is 13. This proves (2).

The three filling profiles in (2) can occur in **arbitrary relative counts** provided their total is divisible by three. This detail allows exact indices instead of congruences. In C09/firstlift.md at such a place $d=L=\theta=0,\ \eta=0,\ U=(\psi,\xi^0)$. All three initial linear tests vanish. The quadratic test $\frac12\Omega(U\cup U)+U\cup y_0$ has no dependence on $\psi$ in cohomology. Indeed its varying terms are
$$
 \tfrac12\left(\psi\cup\langle c,\xi^0\rangle
           -\langle c,\xi^0\rangle\cup\psi\right)
              -\psi\cup\langle c,\xi^0\rangle .
$$
Here $c=b^*$, and the scalar component of $y_0$ is $-\langle c,\xi^0\rangle$ because the upper mark vanishes. The middle character in this expression is closed as $c$ kills the possible $z$ differential. Graded commutativity gives the claim. The other two quadratic tests use genuine Kummers as in that proof. Thus one may begin with identical triples on these completions and change their scalar counts without changing the comparison sums.

Take $m$ negative rational copies at three, arbitrarily many positive copies over $P$ in multiples of six, arbitrarily many negative copies over $P$ in multiples of six, and a sufficiently large multiple of six copies of $K$ above. Let $N$ be the total degree, so $N\equiv m\bmod6$. At each initially specified tame prime take $m$ rational defaults, the additional bounded replacements of §1 in multiples of six, and the remaining degree filled by **three** identical default copies over an unramified extension of degree one third of the remaining degree. This extension has even degree, so the three places are sign-split. Using a large local degree here bounds the number of unintended toric places. At any required additional toric copies adjust the default degree in the same way. All comparisons are therefore those of C09/firstlift.md, by identical repetitions and the preceding calculation. All new ramification of the scalar in this first construction is at good split sites.

At a finite recording set $S$ let $k_i=\sum_{v\in S}\dim K_{i,v}$, and let $l$ count sign-split places of $S$. Include above three and all initial data. At further good places with no scalar ramification the increments of $k_1,k_2,k_F$ are exactly $1,1,2$ times the increment of $l$. The same holds at added good sign-split scalar places by duality. Hence the following choices can be made before the field and the lift are constructed. First $k_1-k_2=m$, from the rational wild copies alone. Let $c_0$ be the contribution to $k_F-2k_1$ from the tame rational defaults, bounded independently of the number of repetitions. Every sign-split copy contributes zero. Take the count of $T=\pi^2$ fillers minus the count of $T=\pi$ fillers equal to $1+3m-c_0$, using a bounded number of each. Then
$$
                       k_F-2k_1=1.
$$
Take all other wild fillers with $T=1$. Finally choose the signature to give
$$
                     r_2=k_1-l-2 .
$$
This is feasible. Each $T=1$ filler contributes 13 to $k_1-l$ against degree 27, each quadratic wild copy contributes one against degree two, and the tame sign-split copies contribute zero. All remaining terms are bounded. Thus $0\le r_2\le (N-1)/2$ upon taking enough fillers. Polynomial approximation with an auxiliary Eisenstein prime gives the field with these completions and signature. Choosing the prime unramified in any fixed disjointness data makes the working field disjoint from those data by total ramification. This construction allows arbitrary growth of the reserved toric copies followed by arbitrary growth of the negative quadratic wild copies and the $T=1$ fillers.

## 3. The scalar spaces and an additional odd condition

Include in $S$ all ramifications of the constructed first lift, all fixed bad data and enough good places for the absolute injections used in C16 and the scalar relaxed injections of grassmann:formula. The latter follow on killing the two relevant $S$-class groups modulo three. Put
$$
 U=\bigoplus_{v\in S}H^1(k_v,\mathbf F_3),\quad n=\dim U,\quad
 A=\langle s,\theta\rangle,\quad B=\langle\tau,d,L\rangle.
$$
The old relaxed images $H\subset U,\ H^\perp\subset U^*$ are exact annihilators by Poitou–Tate. Their dimensions are $h=1+r_2+l$ and $n-h$, since $n=N+\#S_{\rm fin}+l$ and the odd space has dimension $r_1+r_2-1+\#S_{\rm fin}$ by the $S$-unit calculation. Thus
$$
                k_1-h=1,\qquad k_2-h=1-m,\qquad k_F-2h=3.       \tag{3}
$$
Further split scalar switches outside $S$ impose a common scalar graph in all coordinates. Thus these same fixed local data compute all subsequent first dimensions inside the moving $H,H^\perp$ at $S$.

The characters in $A,B$ are independent within their own groups by the negative rational and positive quadratic wild copies. We have $A\subset H,\ B\subset H^\perp$. For applicability of C16/grassmann.md, the odd space $U_z$ there is in the intersection of the two elliptic conditions with the $F,e$ projection. At a rational negative wild site it vanishes, forcing the $L$ coefficient zero and fixing the $d$ coefficient if $\tau$ were in $U_z+\langle d,L\rangle$. At a positive quadratic wild place the rational restriction of $d$ is excluded from $K_2$, giving the opposite coefficient. Thus $\tau\notin U_z+\langle d,L\rangle$. Locally $\theta$ belongs to the sum of the two additive elliptic conditions by $s,s-\theta$, and $d\cup\tau=0$ by construction. At split places with $d=0,\ \theta\ne0$ the required additive $y$ correction is the local $(w'-w)/\lambda$ axis, as in rule 4 of notes/fano-additive-vanishing.md. All new positions have $d=\theta=0$, so the same hypotheses persist. The corrected two-site movement requires the functional to be nonzero on $H\cap M_z$, where $M_z=D_1+D_2+D_{F,e,\mathrm{pure}}$. This restriction supplies the vanishing old terms in the residue calculation for the last dual coordinate. The unrestricted version in C16/grassmann.md should be replaced by C16/c16move.tex. At each of the $N_P$ quadratic wild copies $M_z^\perp=0$, since the odd $e$ projection and one of the odd elliptic conditions are complementary rational planes. Thus $\dim M_z^\perp\le k_1-2N_P$, $h+\dim M_z-n\ge2N_P-1>2$, and $\dim(M_z\cap B^\perp)\ge n-h-4+2N_P>h$ by $n-2h=r_1+\#S_{\rm fin}-l-2\ge-1$. Any successful target $H_*$ below has $H_*+M_z=U$, since $H_*^\perp\cap M_z^\perp$ is contained in $B_1\cap B_2=\langle\tau-d\rangle$, excluded at the negative rational wild copy by its $e$ projection. Therefore the corrected pivot corollary of C16/c16move.tex reaches every target used here, preserving the first representative and $s$.

Include also an auxiliary odd scalar condition $K_R$, equal to $K_2$ at **negative wild rational and quadratic copies** and to $K_1$ elsewhere. Its dimension is $k_R=k_1-m$. Write $D_R=K_R^\perp$. The fixed intersections are
$$
\begin{array}{c|cc}
 &A\cap D_i&B\cap K_i\\\hline
 1&s&\tau,d\\
 2&s-\theta\ (m=1),\quad s,\theta\ (m=5)&\tau-d\\
 R&s,\theta&\tau,d\\
 F\ (\text{two copies of }A,B)&0&\tau t,dt,(\tau+d)e .
\end{array}                                                     \tag{4}
$$
Entries list spanning elements. For the first two rows use C16's projections, the negative wild exclusion of $\theta$ from $D_1$, and the positive tame exclusion from $D_2$ when $m=1$. The positive wild copy excludes $L$ from $K_1$ and the negative copy excludes $L$ from $K_2$, with the positive copy then imposing the relation on $d,\tau$. When $m=5$, at any tame ramification of $d$ one has $\theta=0$, and elsewhere $\theta$ is unramified at tame places. This verifies the remaining $D_2$ inclusion. For $R$, the negative wild conditions admit both additive characters and exclude $L$. At all other places $\theta\in D_1$ by the same tame assertions, the proportionality $\theta=c d$ at ramification in the $m=1$ case, and the positive wild choice. The odd $F$ row follows from the torsion readings and the projected $dt$, with all other combinations excluded by the negative rational wild copy. For the additive $F$ row the positive wild copy first forces the pair to be $(s-\theta)(a,b)$ for constants $a,b$. The marked toric copies impose $b=ka$. When $m=5$ both signs occur. When $m=1$ a negative tame ramification of $\theta$ forces $b=0$. This proves (4).

There is a useful application of $K_R$ suggested by C23. Suppose an odd scalar $r$ at each site has local witnesses
$$
               a_1\in K_1,\quad a_1-r\in K_2,\quad
                        (u,a_1+r)\in K_F .                         \tag{5}
$$
Then $r\in K_R$ everywhere. Where $K_1=K_2$ this is immediate. At a positive tame ramification of $d$ the $F$-space is the product of two $d$-lines by the two independent torsion readings, so $r\in K_1$. At a negative rational wild copy $a_1+r=0$, forcing $r\in K_2$. At a quadratic wild copy write $U_0,V_0$ for the rational odd and additive planes in the scalar cohomology. For a negative copy $a_1\in U_0,\ e'=a_1+r\in V_0,\ 2a_1-e'\in\langle d,\theta\rangle$. Hence $a_1\in\langle d\rangle,\ e'\in\langle\theta\rangle$ and $r\in K_2$. For a positive one $a_1\in\langle d,\theta\rangle,\ e'\in U_0,\ 2a_1-e'\in V_0$, giving $r\in K_1$. On the new graph sites all four conditions are the same scalar graph. We shall obtain
$$
                H^\perp\cap K_R=\langle\tau,d\rangle .              \tag{6}
$$
Thus (5) bounds $r$ globally even though the weaker test $r\in K_1+K_2$ need not. This implication uses only the stated local witnesses. The passage from a first class on $J^\chi$ to (5) is a separate lattice assertion.

## 4. Proof by a common random subspace

In choosing the fields above, take the number of reserved toric copies to infinity, **both** positive and negative quadratic wild counts to infinity in multiples of six, and the negative count larger than the number of all possible toric copies by an unbounded amount. At each tame prime the remaining degree is in three sign-split copies as in §2. All bounded exceptions must be controlled independently of the number of copies. Only one number field of sufficiently large finite degree is needed.

Put $E=A^\perp/B$ on the odd side and $E^\vee=B^\perp/A$ on the additive side. Their dimension is $v+w$ where
$$
                    v=n-h-3,\qquad w=h-2 .
$$
We seek $Z=H^\perp/B$ of dimension $v$ in $E$. The three scalar conditions in (4) reduce to avoiding
$$
               L_i=((K_i\cap A^\perp)+B)/B,\quad i=1,2,R.
$$
Their dimensions are $w-g_i$, with $g_1=0,\ g_2=0$ if $m=1$ and $3$ if $m=5$, and $g_R=m-1$. This follows by subtracting $2-\dim(A\cap D_i)$ and $\dim(B\cap K_i)$ from $k_i$. The pairwise codimensions of intersections in either summand tend to infinity. Indeed $K_1,K_R$ differ on all negative quadratic copies, $K_2,K_R$ on all positive quadratic copies, and $K_1,K_2$ on both. Taking fixed bounded codimensions and quotients does not affect divergence. The same conclusion holds on the three annihilators $L_i^\perp$.

Here is a finite joint avoidance bound. Write $E_i=L_i^\perp$, of dimension $v+g_i$. Require $v,w\ge6$ and
$$
                      \dim(E_i+E_j)-\dim E_i\ge30\qquad(i\ne j)
$$
for ordered pairs. It suffices to take both quadratic wild multiplicities at least 36. Indeed a codimension-two restriction by $A^\perp$ can lose at most two of the independent differences in either direction, and the quotient by $B$ at most three more. Passing to annihilators interchanges the two directions.

Choose $v$ independent uniform draws from $E$, allowing linear dependence, and call their span $Z$. Require full column rank in each of the three quotients $E/L_i$. This ensures dimension $v$ and the three avoidances. Set
$$
 p_5=\prod_{i=1,2,R}\prod_{j=g_i+1}^{g_i+5}(1-3^{-j}),\qquad
 R(\delta)=3\cdot3^{4-\delta+5}+3^{12-\delta+10}.
$$
The joint success probability is at least $p_5-3\cdot3^{-5}/2-R(30)$. To see this expose the first $v-5$ draws. In each quotient their failure of independence has probability at most $3^{-5}/2$ by a geometric sum. On independence in all three quotients, the remaining row spaces $T_i\subset E_i$ killing these draws have dimensions $5+g_i$. The unconditional probability that the three row spaces fail to be in direct sum is at most $R(30)$. In fact a rank-one relation requires a nonzero vector in a pairwise intersection of dimension at most $v+4-30$, killed by every draw so far. A rank-two relation $x_1+x_2+x_3=0,\ x_i\in E_i$ has at most $3^{2v+12-30}$ choices since the dimension of the sum of the three spaces is at least $v+30$. Each such relation survives with probability $3^{-2(v-5)}$. These union bounds give exactly $R(30)$. When the early conditions hold, the final five draws give independent uniform matrices on the three row spaces with simultaneous full column rank probability $p_5$. This proves the lower bound.

If the draws are restricted to any fixed codimension-two subspace of $E$, the probability of the three rank conditions is **at most** $p_5+R(28)$. Indeed the individual row dimensions on restriction lose at most two, with success impossible if any dimension falls below $v$. The pairwise differences are at least 28. Unless a direct-sum failure occurs, the final full-rank probability is at most $p_5$ since the individual dimensions have only decreased, and any earlier rank loss already forces failure.

For the remaining two-axis condition on the additive side let
$$
               M=((D_F\cap(B^\perp)^2)+A^2)/A^2\subset(E^\vee)^2 .
$$
Its dimension is $2n-k_F-3=2v$ by (3)–(4). A rank-two pair of rows in $M$ belongs to $(Z^\perp)^2$ with probability $3^{-2v}$ by independence of the draws. Conditional on this event the three scalar avoidances have probability at most $p_5+R(28)$ by the preceding restriction assertion. Count projective pairs, so this costs at most $(p_5+R(28))/2$ in the joint success probability. It remains to bound the rank-one pairs. For a fixed $(a,b)\ne(0,0)$ their row dimension is at most
$$
           4+\sum_{v'\in S}\dim\{x:(ax,bx)\in D_{F,v'}\}.          \tag{7}
$$
Indeed lift the rows to $D_F$, allowing an error in $A^2$, of dimension four. Each nonzero row occurs in $Z^\perp$ with probability $3^{-v}$. Thus it suffices that (7) be at most $v-6=n-k_1-8$ for all four projective directions.

Compare each summand with $n_{v'}-\dim K_{1,v'}$. At the reserved split toric copies both axes save one each, whereas any diagonal costs at most one. At the negative quadratic wild copies the two distinct planes of §1 save one on both diagonals and are neutral on the axes. At positive quadratic wild copies all directions are neutral. At $T=1$ fillers the two $F$ conditions agree with the elliptic one and all directions are neutral. The same holds at good places with unramified or common scalar graph conditions. The discrepancies on the other places are bounded in total. In particular the three residual defaults per fixed tame prime have scalar dimension only two each even over arbitrarily large unramified extensions. Let $C_0$ bound the sum of $n_{v'}$ over the bounded exceptional positions, including the nonsplit fillers of nonunit scalar. It is independent of the growing counts. Take at least $C_0+12$ reserved split toric places, and at least their count plus $C_0+12$ negative quadratic wild places. Rounding all these counts up to multiples of six is allowed, as is imposing the earlier lower bound 36 on the two quadratic counts. This saves at least 12 in every direction before the allowance of four in (7). The total projective rank-one cost is at most $2\cdot3^{-6}$. Consequently the joint success probability is at least
$$
 p_5-\tfrac32\,3^{-5}-R(30)-\tfrac12(p_5+R(28))-2\cdot3^{-6}>1/20 ,
$$
using $p_5>1/8$ from $\prod_{j=1}^5(1-3^{-j})>1/2$. This gives (4) on the odd first spaces and $A_F=0$ on one assignment. The additive elliptic dimensions now follow by $\dim B_i-\dim A_i=k_i-h$, and similarly $B_F$ from $\dim B_F-\dim A_F=k_F-2h$. This proves (1) and (6).

## 5. Terminal reading and remaining gap

Use the good split torsion gauges of C09. Under C09/terminal.md, all the groups in (1) and (6) have frozen continuations in the terminal norm switch. Indeed the first conditions outside the old data are common scalar graphs at the three new places, and the same frozen split calculation applies to $K_R$, which contains the torsion row $\tau$. At the old sites $\theta$ is in the required additive sum, the split $d=0$ correction is available, and the negative rational and positive quadratic wild copies give $\tau\notin U_z+\langle d\rangle$. The terminal $d$ is a genuine elliptic Kummer and its two-layer lift is $B^\dagger X_2$.

Under finiteness of the three-primary Tate–Shafarevich groups in both signs, the odd **first** groups of all three systems now consist of Kummers. For $E_1$ this is immediate from the point and torsion. For $E_2$ there is only torsion. For $F$ the entire joined first dimension modulo torsion is one, so the true primary form there vanishes and the even-dimension statement C16/result.md §4 makes the Sha image zero. Thus on $Y$ the odd first kernel in Sha is zero. For $m=1$ the same even-dimension test applies to $E_2$. On $E_1$ each signed gauged dimension is one, so the primary forms vanish and, with the odd row genuine, the additive row is genuine too. Thus for $m=1$ the joined group $H=\mathrm{Sha}(Y)[3^\infty]$ is zero by nilpotence of $\lambda$. More generally the same conclusion on the odd sign and $\lambda H=0$ follow for $m=5$ if the additive $E_2$ primary form has rank four. Indeed the primary radical modulo torsion there would have dimension one and map to zero by the same test. Under either hypothesis the diagram of C23/result.md §5 gives $\lambda^2\mathrm{Sha}(J)^+=0$ and a length-three Selmer lift on this terminal twist would suffice.

For $m=5$ the missing primary condition is a real issue in this inference. Vanishing of the odd **first kernel** of $\lambda$ alone does not imply vanishing of the full odd finite group. Take additive $(\mathbf Z/9)^2$, odd $(\mathbf Z/3)^2$, each with the determinant pairing divided by its exponent. Let $\lambda$ send the additive group by negative reduction and the odd group by multiplication by three into the additive group. Then $\lambda^\dagger=-\lambda,\ \lambda^2=-3$ and the odd first kernel is zero, but $\lambda H\ne0$. This example only tests the inference on finite paired modules. A separate primary variation or stronger comparison is needed.

No assertion here establishes a length-three lift after the norm construction. In particular, imposing nonzero $s$ at the marked toric places is part of this argument; compatibility with any proposed extra terminal digit requirements must be checked independently.

## 6. A terminal-compatible variant of the marks

Use the two final sections of C09/wild.md. They remove the difficulty just mentioned for C16/terminal.md (1). The changes to §§1–4 here are as follows.

* Instead of requiring marked split toric copies, take six marked nonsplit $K$-copies with $T=\pi$ in (2). Here the additive elliptic dimension is $28-15=13$, odd, and $D_{F,t}\cap D_1=0$ by complementary grades. The alternating local lift test of C09 gives nonzero $s\in D_1$ with zero lower $b^*$ component. These copies exclude the coefficient $a$ in $(s-\theta)(a,b)$ in (4).
* Use $s=-\theta$ by the true local $e_2-e_1$ axis at all split toric places with $d=0$. When $\theta=0$ take the zero lift. These changes at identical scalar do not affect the summed tests by C09/wild.md. The reserved sign-split toric copies killing $\theta$ remain available in unbounded numbers for (7), all unmarked. For $m=1$ the negative tame ramification of $\theta$ already excludes $b$. For $m=5$ use the single toric direction of C09/wild.md. In its split case $\theta\ne0$ and $s-\theta=\theta$ at a rational copy, excluding $b$. In its nonsplit case add six identical odd-degree toric copies killing $\theta$, with the marked unramified $W$ there. This also excludes $b$.
* Include the extra nonsplit toric copies in $c_0$ in §2. They do not change $k_1-k_2$. After fixing the required difference of counts of $\pi^2,\pi$, add six of **each** to supply the marked $\pi$ copies and compensate their index, leaving all other fillers with $T=1$. The variation of tests in §2 applies to the unmarked copies, the marked triples having zero total change separately. In §3 for $R$, $\theta$ still belongs to $D_1$ at every modified place. The special counts are bounded and do not affect the probabilistic estimates.

The new profile satisfies C16/terminal.md (1) at every $d=0$ place under its local projected condition (2). In fact at a split toric place $v+q$ is unramified there and $s=-\theta$, at other tame good sites use the common graphs, and the nonsplit places have zero $H^2(k_v,\mathbf F_3)$. At a split tame place with $d=0$ where both elliptics have good reduction and the surface has no toric ramification, the same argument follows from unramifiedness of all the projected coordinates, or one may take the true-axis choice there as well. This assertion concerns the local hypothesis only.

## 7. The $\theta$ witness in the last scalar change when $m=5$

This supplies the previously missing primary row against the individual $\theta$ on the second elliptic, preserving the first dimensions, the two-layer $X_2$ and the same old $s$. It works with either set of marks above. Denote the additive first primary form on $E_2$ by $b_2$. We can arrange
$$
                 b_2(\theta,\gamma)\ne0,\qquad
                 \gamma\in A_2\setminus\langle s,\theta\rangle.       \tag{8}
$$
No assertion is made here that the absolute lift of $\theta$ is everywhere locally Kummer at length two.

Choose a successful target scalar image $H_*$ in §4. Since $A_2$ has dimension five, choose $w\in H_*\cap D_2$ independent of $s,\theta$. Choose a hyperplane $H_0\subset H_*$ containing $s,\theta$ and excluding $w$. First reach $H=H_0+\langle x\rangle$, $x\in(M_z\cap B^\perp)\setminus H_*$, by the same transport. Indeed $w\in D_2\subset M_z$ gives $H+M_z=U$, and the last functional is nonzero on $x\in H\cap M_z$. Now take the **last** C16 change with functional having kernel $H_0$ on $H$ and new vector $w$. Extend $w$ by zero at all previous auxiliary graph places. Write $X$ for the additive character of that construction, with this localization, residue one at site 2 and zero class at site 1. Its new additive class is the desired $\gamma$. All preceding data, including $X_2$, are fixed before choosing site 2.

Take an absolute odd cochain $k_2$ lifting $\theta$ on the old $E_2$, so on positive elements
$$
                  \partial k_2=-(\tau-d)\cup\theta .
$$
This exists with old support by degree-two injection, since $\theta\in D_2$ and $\tau-d\in K_2$ locally. Use the scalar change $\psi$ and the tensor correction $q$ on the $y$ coordinate of C16/c16move.tex. Thus $\partial q=-\theta\cup\psi$ and
$$
                         k'_2=k_2+\psi\theta-q
$$
is an absolute lift on the switched elliptic. The product $\psi\theta$ is pointwise. Its differential is $-\psi\cup\theta-\theta\cup\psi$ on the positive subgroup, giving the asserted lift, and all signs are compatible.

Evaluate the new primary entry against $X$ by subtracting local Kummer lifts of $\theta$ from this absolute lift. At every old place $\psi=0$ on the positive subgroup, the old local elliptic conditions are unchanged in scalar frames, and $q$ is a multiple of $\theta$ there after restriction. Indeed the old frame subtracts the tensor coboundary of a zeroth coordinate, contributing only a multiple of $\theta$ on $y$, and the possible extra shifts are on $z$ and $\theta y$. At split places that multiple pairs trivially with $w\in D_2$ by local elliptic isotropy, since $\theta\in D_2$. At nonsplit places the $y$ cochain here is odd, so its being proportional to the additive $\theta$ upon restriction forces its class to be zero. Thus the summed old contribution is fixed independently of the new choices. The character $X$ vanishes at site 1. At site 2 the upper $\theta$ vanishes, and the local lower lift can be zero. With the notation $F_2,I_2,t_2=\tau'(F_2)$ of C16 and its normalized residues, the tested local reading is, up to the fixed tame sign,
$$
 k'_2(F_2)-t_2 k'_2(I_2)=k_2(F_2)-\xi_y(F_2).                     \tag{9}
$$
Indeed $k_2$ is unramified there, $\theta$ is zero, and the new graph equation is $q(F_2)-t_2 q(I_2)=\xi_y(F_2)$, since the first untwisted digit on $u=b+b^*$ has only the $z$ component and kills $y,z$. This formula absorbs the dependence on the later choice of the first site and the actual solution of the tensor correction.

Here is the independent adjustment of (9). On the positive line kernel the lower $\xi_y$ of $X_2$ is the restriction of the odd cochain $v$ with
$$
          \partial v=-\tau\cup\theta-d\cup s-\theta\cup d.
$$
This is C24/result.md (3). In the first neighbor the lower $e_2$-digit minus the lower $e$-digit is well defined, since changing the first excluded lift adds the same quantity to both. Their upper entries are $s-\theta,s+\theta$, with $b^*$ upper $d$ and digit $-\theta e$ from $b^*$. Hence the difference has differential
$$
            -(\tau-d)\cup(s-\theta)+(\tau+d)\cup(s+\theta)-\theta\cup d
$$
as asserted. When $d=\theta=0$ on a group element the upper mark vanishes, so that this lower difference reads exactly the coefficient of $y=e-e_2$ modulo $Q$.

Choose two positive elements with readings $(d,\tau,\theta,s)$ respectively $(1,-1,0,0)$ and $(0,0,1,-1)$. They exist by independence within the two signs. Write $C$ for their commutator in that order and $C^-$ for its odd projection in the elementary abelianization of the positive line kernel under the negative involution. The values of $k_2,v$ there are odd characters and are unchanged by this projection. On a commutator the primitive of a scalar cup reads the negative alternation of its differential. Consequently
$$
                   v(C^-)=(-1)+(-1)-1=0,\qquad
                   k_2(C^-)=-1-1\ne0 .
$$
All ordinary scalar characters vanish on $C^-$. All additive line-kernel characters, including the $b-b^*$ lower difference, vanish by the odd projection.

Multiply the prescribed second Frobenius by an arbitrary power of $C^-$ on the finite old line-kernel quotient. The required additive line-kernel evaluations, ordinary scalar evaluations and $b-b^*$ test in C16 remain unchanged. In particular the Poitou–Tate compatibility for $X$ is identical. The remaining first-site arguments in C16/c16move.tex apply to **each** such second choice. In those arguments only the additive line-kernel readings are required opposite, and the additional tests with second-site residues $(n_P,n_Q)$ are dealt with after choosing this site by $[g_d,I_2]$ and $[g_\theta,I_2]$ at the first site. Its adjustment does not enter (9). It follows that (9) varies through the field with fixed old contribution, proving (8).

Finally $b_2(s-\theta,\theta)=0$ on every such assignment. By primary adjunction this is, up to the unit sign, the length-three obstruction of $X_2$ against the test $\theta z$, which is the coboundary of $-b^*$. Equivalently use the shortened $w'^\dagger X_2$ on the true elliptic and move the adjoint across the pairing. If the ordinary common additive primary variation modulo $\theta$ is available preserving these first spaces, it can therefore make the radical **exactly** $\langle s-\theta\rangle$. Indeed complete $s-\theta,\theta,\gamma$ to a basis with the last two vectors in the annihilator of the fixed $\theta$ row. Prescribe zero row on $s-\theta$, retain the nonzero $\theta,\gamma$ entry and give the last two vectors a nondegenerate alternating block. The required difference descends modulo $\theta$. The first elliptic additive space is a line and the surface additive space is zero, so there is no simultaneous conflict. This last step uses a separate ordinary-variation input, in contrast to the witness (8), which uses just the last tensor movement.

## 8. Checks

The elementary checks in C24/firstcheck.py, with output firstcheck.txt, verify the grade counts, the index calculations for 1,206 signed examples, equation (5) over the two quadratic wild models, the commutator values in §7, alternating completions on the three-dimensional complement, and the rational probability bounds in §4. The respective lower bounds are larger than $0.078$ and $0.264$. These checks test the finite arithmetic of the argument only. The arithmetic transport and local Kummer statements are separate inputs.
