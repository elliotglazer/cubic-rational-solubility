# C06 M. The equal nonzero classes at conductor three

This supplements C06 L in `fixed.md`. All the same draft, prime-comparison, geometric and finiteness assumptions apply, now supplemented by the local computations of C08 `donor.md` (equations (1)–(2)). For the linear outputs only the ordinary $3$-group and the original inverted elementary sign group are needed. We do not use any signed central extension here.

**Claim.** In the exchanged frame over $\mathbb Q$, let $d=-2$, $U=[-9]\ne0$, $h=0$, $u=U$, $w\ne0$ unramified at three. Under the stated assumptions, everywhere local solubility implies a rational point.

Again $U=0$ at any $q\ne3$ ramifying $w$ by C07 §4.3, now because $u=U$ and $u,w$ cannot agree up to sign at such a place. Thus $w_3=0$ and $U\cup w$ vanishes globally, as in L. Choose the primitive $dJ=-U\cup w$ over $\mathbb Q$ so that its restriction to $\mathbb Q_3$ is zero. Indeed there it is a sign character since $w_3=0$, and we can subtract a global sign character by weak approximation. Include the resulting ramification in the initial set.

The common argument of L has a difficulty when $u=U$. At good split $H$ sites we can no longer choose $U\ne0$. We replace all private $H$ sites involving such $U$ by local data above three and by type $G$. The diagonal scalars now have extra dimensions, but admit direct control at three. The companion pairing is prescribed by a fixed primitive at old places instead of by a terminal central variation.

## Local data

Take a totally imaginary field $k$ of degree eight with completions above three
$$
             F,\quad F,\quad D,\qquad
     F=\mathbb Q_3(\pi),\quad\pi^3=3,\qquad D=\mathbb Q_3(\zeta).
$$
Use eight rational copies at $q\ne3$ ramifying $w$ and suitable completions at all other small places as in L. The polynomial approximation of reverseconic realizes these data. The extension is prime to three and $K=k(\zeta)$ is still quadratic by the $F$ factors. Use $C,G,H,R_i,R,c,\gamma,L$ of L, but now
$$
 M=[GHR],\qquad T=M-U,\qquad M_0=M+U,\qquad
 c=[H/R],\qquad\gamma=-w .
$$
The paired labels remain $M\pm w$, so the same actual ratios and point formula hold, now with a representative of $u C^2$ for the fixed coefficient when using $T$.

Use precisely the unramified and the ramified-$w$ choices of L away from three. All type $H,R$ sites, including every terminal site of these types, will have $U=w=0$, with $T=M=M_0$. At type $G$ we can still take $U\ne0$ and the ramified $T$ arbitrary since $c=\gamma=w=0$. The companion point is then zero at the top, and the paired points are near the origin. The contribution of first-division offsets to their sum is a multiple of $M$, removable by the line $M_0$ and the unramified projected branch.

At either $F$ take $c=w=U=\gamma=0$ and
$$
                        T=M=M_0=b=[1+\pi].
$$
The ratios can be taken near $-1$, with $1+h_+$ of class $b$, and the points near the origin after transporting to the fixed local models. The upper data and actual lower compatibility follow from C08 `donor.md`; the summed offsets are multiples of $M_0$, so $p_v=q'_v=0$ is available. For the scalar pair of **either** of the two curves $E(\pm c)$ write $X_e,Y_e$, reserving $X_1,Y_1$ for the pure first branch conditions. Then locally
$$
  X_1=X_e,\quad \dim X_e=\dim Y_e=2,\qquad
  Y_1=H^1(F,\mathbb F_3),\qquad
  X_0=X=\langle b\rangle .
$$
The second projections of the branch are $0$ on the sign side and $Y_e$ on the ordinary side. In particular the ordinary plane is the product of its two projections, since it admits the entire first coordinate.

Here $b\notin X_e$. For a direct check the sign tangent-ratio condition at label zero needs $[H]=b$ and $[H(1+H)]=0$ on the split cubic model over $F$; the flexes give zero. If the valuation of $H$ is nonzero it is a multiple of three. The unit part of $H(1+H)$ modulo $\pi^2$ then has a nonzero first unit digit, whether we factor off $H$ or $H^2$. If $H$ is a unit it equals $\pm(1+\pi)$ modulo $\pi^3$ because cubes of units are $\pm1$ modulo $\pi^3$. For the minus sign $1+H$ has valuation one, and for the plus sign $H(1+H)=2+\pi^2$ modulo $\pi^3$. Neither product is a cube. Thus $Y_e+Y_0$ is full by scalar duality. This proves $Y_d$ full and $X_d=0$ at each $F$ for the diagonal pair of L.

At $D$ use the rational $m=5$ choice of C07 §5.1 before extending scalars, with small perturbation of the ratios if needed. Write $a=[4]$ as a rational local class. Thus
$$
                c=a,\quad M=-a,\quad T=-a-U,\quad M_0=U-a .
$$
The representative $h_+=4$ gives $[h_+]=a$, $[h_+(1+h_+)]=-a$. Here $w=\gamma=0$. By the noncube-unit computation of C07 §4.1 the common CM scalar pair gives the exact first branch conditions $X_1=X_e$, $Y_1=Y_e$ over $D$, and the first branch projection on the opposite side is full by the two independent rational columns and their ordinary dual. In detail ordinary and sign spaces over $\mathbb Q_3$ add directly over $D$ by restriction and transfer. On the rational sign summand we have the two column generators $(a,0),(U,a)$, and on the rational ordinary summand one has all pairs $(r,t)$ with $t$ unramified and $r(a)+t(U)=0$. Here $r(a)$ denotes the local reciprocity pairing. Each first projection is full. Thus there is no lower restriction. All scalar conditions over $D$ have dimension two. Over $\mathbb Q_3$ the sign conditions at $c,M_0,T$ are respectively the lines $a,U-a$ and the full plane, and the ordinary ones are the annihilators.

The diagonal condition on the rational sign summand has line $U$. Indeed write $y=i a+jU$ and $t=j a$. Then $y-t\in\langle U-a\rangle$ gives $i=0$. On the ordinary summand $r-t$ annihilates $U-a$, and $t(U)=-r(a)$, $t(a)=0$, so $r(U)=0$. Denote by $\omega$ any nonzero element of this ordinary line; $\omega(a)\ne0$. The diagonal space is the sum of the lines $U,\omega$, both on the ordinary and sign side of the split identification, by self-annihilation. In particular $U\in X_d$ here, while $U\notin X_e$.

These data give the following preterminal indices, always sign minus ordinary:
$$
                   I_e=0,\qquad I_0=I_T=-2,\qquad I_d=-4.
$$
Indeed the common base term is $-1$, the split $D$ contributes zero and the two $F$ places contribute twice the local sign dimension minus $3/2$ each, as in C08 `donor.md`. At all split $H,R$ sites with ramified $c$, $U=0$ and all four pairs use that same ramified line. At any $G$ the branch and the diagonal are unramified. Thus $U$ is a global member of $X_d$ at every stage.

## Protected spaces and terminal rows

The four preterminal targets are
$$
\begin{array}{c|ll}
 &\text{sign}&\text{ordinary}\\ \hline
 e &\Delta&\langle w,P\rangle\\
 d &\langle\Delta,U\rangle&
         \langle w,P,\xi_1,\xi_2,\xi_3,\xi_4,\kappa\rangle\\
 0 &\Delta&\langle w,P,\psi_{01},\psi_{02}\rangle\\
 T &\Delta&\langle w,P,\eta,\beta\rangle .
\end{array}
$$
Here $\Delta$ has five generators and $P$ has four, with precisely the common type $H$ preparation and three linear rows of L. Use the same convention of zero earlier restrictions and earlier protected classes vanishing at subsequent nontrivial sites unless stated otherwise. The modifications follow.

1. Construct $\xi_1,\ldots,\xi_4$ with images at the two $F$ places forming a basis of
$$
      \bigoplus_{F,F} H^1(F,\mathbb F_3)/Y_{e,F}.
$$
Take them zero at all other initial places. Construct $\kappa$ with restriction $\omega$ at $D$ and zero at the other initial places. For each character use one more private $H$ prime with $w=U=0$ and tune $c=T$ to its ramified value. The supporting-prime criterion of reverseupper works because the prescribed sum with $U$ vanishes, by $U=0$ over $F$ and $\omega(U)=0$ over $D$. Earlier protected ordinary classes have zero restriction at each new supporting prime by independence from the sign prescriptions. Earlier protected sign classes here are trivial at the $3$-adic places. In this construction, order the five diagonal characters **before** introducing any other probes with nonzero $3$-adic restrictions. At each $\xi_i$ support prescribe additionally $J(\operatorname{Frob})=0$ by the commutator argument of L. Use the three free $R_j$ residues there to cancel the old symbols with $\xi_i$ from the two $F$ places on the respective linear outputs. The $H$ sum then vanishes since the old $c$ sum is zero. In contrast the $H$ sum minus the three linear readings on $\kappa$ is nonzero by $\omega(a)\ne0$.
2. The five diagonal characters are excluded in independent directions from $Y_e$, by their restrictions at $F,F,D$. To exclude their entire span also from $Y_0$ and $Y$, add one private type $G$ test for each at which it is unramified nonzero, all other protected classes are zero and $U=w=0$. This keeps the diagonal condition and its five split evaluations, since $H,R_i$ are units. Both other scalar conditions are ramified lines. These five tests impose no constraint on the needed $G$ evaluations of the diagonal characters.
3. At $D$ choose the restriction of $\psi_{01}$ to be a nonzero rational ordinary character annihilating $U-a$. Its value on $a$ and on $U$ is nonzero. Make the character zero at all earlier places apart from $D$, and use one additional type $G$ supporting prime. The required sign evaluation there on $U$ is nonzero by the local sum. Take $M_0=\psi_{01}$, so this class is admitted only in $Y_0$; the old sum with $c$ is nonzero at $D$ alone. The required orthogonality to $\Delta$ is immediate since $\Delta$ vanishes at $D$. Use a separate pair of type $G$ primes with $U\ne0$ for $\psi_{02}$, as in L, with $M_0=\psi_{02}$ and the three unit classes $[R_i]$ zero.
4. Use two separate pairs of type $G$ primes with $U\ne0$ for $\beta,\eta$, with opposite nonzero inertias within each pair, $T$ equal to the character and all three $[R_i]=0$. Each belongs only to $Y$. At the pair for $\eta$ prescribe $J(\operatorname{Frob})$ nonzero at the first and zero at the second. This is again possible by the commutator calculation of L since all the other prescribed Frobenius data for that pair are abelian over $K$. With the same embeddings used for $J$ impose $S$ close to $1$ in the normalized notation of L at the $\eta$ sites. The three linear residues remain free. The sum with $T$ vanishes separately at the two sites, and the sum with $U$ vanishes by reciprocity. Thus the sums on both pairs of norm outputs vanish for $\eta,\beta$. The same calculation uses $M_0$ instead of $T$ for $\psi_{02}$.

Now the simultaneous cuts of L apply to $e,d$ by type $H$, and then $0,T$ by type $G$, always with $w=U=0$. The private exclusions described give exactly the target intersections. On the sign side $U$ is excluded from $X_e$ by $D$, and from the other two non-diagonal groups by the added $G$ sites with $U\ne0$ and ramified $T$. On the ordinary side the newly specified tests distinguish all the private directions, including combinations. The displayed preterminal indices agree with the dimensions, so the same two-pair switch proof gives the targets.

Use **both** $G$ primes inert and all five $H,R$ primes split, with $w=0$ on all and $U=0$ on the split ones. The cubic and quadratic ray proof of L applies unchanged. At the added $3$-adic places $w=0$ and all good new sites likewise have $w=0$. Use an invertible evaluation of $\Delta$ on the five split primes. For the ordinary evaluations use exactly the table of L on $P,\psi_{02},\beta,\eta$. Each $\xi_i$ has all five split readings zero. The nonzero pairing with the vector of $c$-valuations for $\psi_{01},\kappa$ gives the two remaining rank increments. For both norm pairs the full product is imposed over $L$, as in L §4. The ordinary entries of the two individual primes can be chosen subject to their sums for the stated characters. No further Frobenius data on any prime of varying conductor is needed.

The slots and ranks for the four scalar pairs are precisely those of L §4. Thus
$$
\begin{array}{c|ll}
 &\text{sign}&\text{ordinary}\\ \hline
 e &\langle c\rangle&\langle w\rangle\\
 d &\langle U\rangle&\langle w,\xi_1,\xi_2,\xi_3,\xi_4\rangle\\
 0 &\langle M_0\rangle&\langle w\rangle\\
 T &\langle T,c\rangle&\langle w,\eta\rangle .
\end{array}
$$
For the branch, $X_1=X_e$ and the second projection of $X_B$ is contained in $X_e$. Therefore $X_B$ is exactly the two torsion columns. The ordinary branch group can be larger than in L. Its first condition was enlarged at the two cubic places and its second projection is contained in $Y_e$. We will use the full lower functional on all ordinary tests.

## Diagonal and the missing companion variation

The proof using $\Delta$ in L §5 still shows every test of $\mathcal D$ unramified outside the old set and zero at the five split outputs. Indeed the probes vanish at all three places above three. The diagonal is $Y_d$. Take $p+q'=J$. The $w$ row is killed by $z, (0,\gamma)$ and alternation. At the two $F$ places and at the private $H$ support of each $\xi_i$ the local choice $p_v=q'_v=0$ is available. At $F$ the paired points are near the origin, while at the private $H$ site they approach mutually opposite flexes. In both cases the offset multiple lies in $\langle M_0\rangle$ and is absorbed by the omitted axis, since $U=0$. The cochain $J$ vanishes at these places by construction. At the private $G$ test for $\xi_i$ one also has $U=0$ so the same origin calculation gives $p_v=q'_v=0$, and $J,\xi_i$ are unramified. All other nonzero restrictions of $\xi_i$ are unramified with unramified data, or inert $G$ outputs, where the same origin calculation applies. Thus every diagonal row vanishes. The relative linear variation of L §6 kills the entire remaining functional.

In this case $(0,\eta)\in\mathcal D$. To check it at a private $G$ site of $\eta$, the branch is unramified and one may take $t=\eta-M_0=U$ since $T=\eta$ and $M_0=T-U$. Elsewhere the assertion follows from vanishing of the probe or unramifiedness. Consequently the earlier independent variation of $\operatorname{CT}_Y(w,\eta)$ cannot be invoked. We calculate the fixed combination with $\mathcal P(0,\eta)$ instead.

Use a cube root $a_C$ of $C$ with conjugate inverse, and work over $K$ where necessary, dividing the final summed invariants by two. Choose the order-two element on the finite field of this root with $w=0$ and $a_C\mapsto a_C^{-1}$ to pair embeddings. For its lifts to the algebraic closure one can require $w=0$ as well. Write
$$
      \ell(v)=\frac{a_C v-a_C^{-1}\bar v}{2j}\in L,\qquad
                     \alpha=\ell(s)/\ell(d').
$$
This is an element of the cubic field because the indicated involution fixes it. The three conjugates replace $a_C$ by the three cube roots of $C$. Their product gives the identity $N_{L/k}\alpha=G/H$ since the same fixed factor occurs in numerator and denominator. Write $\mathcal N=V_\alpha-w[G/H]$ for the weighted primitive of reverselower:rays, with indexing by the generator on which $w=1$. Thus $d\mathcal N=[G/H]\cup w$.

Normalize the second-entry coordinate on the companion by the fixed nonzero $j_1$ of reverseupper:central so that the differential above $w$ is $-T\cup w$. On the branch $dp=(c-U)\cup w$. Since $T+c-U=[G/H]+U$, we can take the global lower entry on the companion to be
$$
                             b=p+J-\mathcal N .
$$
Indeed its differential is $(c-U-U-[G/H])\cup w=-T\cup w$. This gives one genuine cochain lift, with no primitivity assumption involving a moving character. The primary pairing of $w$ against $\eta$ is the sum of the local differences from actual companion lifts against $\eta$, up to a fixed unit, by reverseupper:central. Subtract the lower row $\mathcal P(0,\eta)$ in that normalization.

At either private $G$ site of $\eta$ one has $w=c=\gamma=0$. Choose the paired product root $a_C^2s/\bar s$ as in L. In the normalized component coordinates it equals $S$, hence it is near $1$. Both tangent ratios are near $-1$. The two roots near $-1$ thus have exactly the prescribed product and any residual offsets are opposite. The sum of the lower entries is zero, since the points are near the origin and the local models coincide. Take $p_v=q'_v=b_{0,v}=0$, and zero also for the actual local companion lift above $w$. Thus the local difference of the two rows is the pairing of $\eta$ with $J-\mathcal N$.

Here $\mathcal N=0$ in local cohomology. The small factor of the numerator is the conjugate indexed by zero, so it does not enter $V_\alpha$. The two others are opposite units up to factors near one, hence have the same cube class. For the denominator put $\tilde d=a_Cd'$, $\tilde s=a_Cs$. The three unit classes of $\operatorname{Im}(\zeta^i\tilde d)$ are all equal since $R_j=\operatorname{Im}(\zeta^j\tilde s\overline{\tilde d})$ has class zero for every $j$ and the two components of $\tilde s$ have ratio near one. Indeed modulo the maximal ideal one replaces $\tilde s$ by a single unit scalar and conjugation merely reverses the index and introduces a minus sign. Thus the two nonzero weights in $V_\alpha$ cancel. The offset term in $\mathcal N$ is zero since $w=0$. These calculations also hold on the conjugate components with the paired embeddings, so the two cup invariants agree.

At all other old nontrivial places $\eta$ is zero. At good unramified places $J,\mathcal N$ and the local comparisons are unramified since the three conjugate divisors are units off the support of $G,H$ and the old set. At all seven outputs $\eta$ has zero restriction. Therefore in the common normalization
$$
        \operatorname{CT}_Y(w,\eta)
          \ \doteq\
        \mathcal P(0,\eta)+
              \sum_{v\text{ private for }\eta}
                       \operatorname{inv}_v(\eta\cup J).
$$
The symbol $\doteq$ allows a common nonzero scalar in the primary pairing. The last sum is nonzero by the single nonzero prescribed unramified reading of $J$ and the nonzero inertia of $\eta$. In particular every search with $\mathcal P=0$ has the necessary nondegenerate ordinary companion pairing.

## Conclusion and scope

On this same twist the opposite companion group has dimension two including its torsion line. The ordinary primary pairing is nondegenerate of rank two. Thus the opposite Sha kernel is even of dimension at most one and vanishes, proving $c$ actual Kummer. The omitted axis and the two CM curves have the one-dimensional groups of L, giving $\gamma$ actual on the omitted axis and zero $3$-primary Sha on the CM factors by finiteness. The CM isogeny and the opposite torsion columns again imply that the entire finite $3$-primary Sha of $B$ is its ordinary isogeny kernel. Now $\mathcal P=0$ on **all** of $Y_B$, so $z$ pairs to zero with that entire group and is actual Kummer. Its possibly larger pure first space causes no problem. Invoke reverselower:obstruction, reversebridge:target and the degree-eight descent of the draft.

The direct computation of the missing companion pairing uses the actual norm $G/H$ and does not require Frobenius prescriptions in an extension depending on a terminal output. The argument still requires the simultaneous two-norm estimate and every working hypothesis stated at the beginning. It does not address ramified $w_3$ for $u=U$.
