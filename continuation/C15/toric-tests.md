# The common-root prime in the degree-seven argument

This is a limitation of one method for extending [C09, actual-mark](../C09/actual-mark.md) to many places over both toric primes. It concerns ordinary global symbols with a rational function on the parameter curve as the first argument. It places no restriction on using further two-layer comparisons or on a method special to a particular number field.

Fix $a=9/10,\ K=\mathbf Q(\zeta_3)$ and use the notation
$$
\begin{gathered}
 H=a^2+27,\quad D=2aH,\quad \Theta=(a+3\ell)/(a-3\ell),\quad
 \ell^2=-3,\quad p=(a^2-9)^3/D^2,\\
 A_0=ax+3,\quad A_1=(a+3)x-3(a-1),\quad A_2=(3-a)x-3(a+1),\\
 C:\quad p^2v^3=A_0A_1A_2/(x^2-1),\\
 H_a=ax(x^2-9)+27(x^2-1),\qquad T=D^2a^2H_a,\\
 U=2(x^2-1),\quad w=(x-1)/(x+1),\quad
 W=A_2/(A_1 w),\qquad f=A_1/(6a(x+1)).
\end{gathered}
$$
Here $C$ denotes the smooth projective model. Write additive characters on the two genuine elliptics as $r,s$ in the notation of C09. Up to fixed signs their joint reading on the Jacobian $F_T$ is given by the two raw coordinates $z,(z-r_1)/(z-r_2)$ on
$$
        T X^3=(z-r_1)(z-r_2)/z,\qquad r_{1,2}=(1\pm a/3)^3.
$$

**Claim.** Let $B/K$ be any finite extension of degree prime to three. Suppose $M,N\in B(C)^\times$ have divisor orders divisible by three away from $H_a=0$. Suppose the local symbol
$$
                   M\cup r+N\cup s                                      \tag{1}
$$
has zero invariant on every good local parameter at the primes over $7,13,127$, for every pair of first readings allowed by the two elliptics and $F_T$. It suffices to require this at one prime of ramification index prime to three over each rational prime, and just for unramified first readings. Then
$$
            M,N\in B^\times\langle T,U,W\rangle B(C)^{\times3}.
$$
In particular these tests cannot give the required ordered reading $w$ at $H_a=0$. The conclusion also applies to sums of ordinary tests, after multiplying their two coefficient functions.

## 1. The horizontal constraint

Over $B$, the divisor $H_a=0$ is a single reduced orbit of degree nine. Indeed
$$
 2H_a=(a-3\ell)(x+\ell)^3+(a+3\ell)(x-\ell)^3,\qquad
 p^2 v^3+216=(9-a^2)H_a/(x^2-1).
$$
Its residue field is $B(\sqrt[3]{\Theta},\sqrt[3]D)$ since $p\sim D$ modulo cubes. Independence already holds over $K$ from the valuations at 2 and the two primes over 103, and persists by taking norms. Thus dividing by a power of $T$ leaves each coefficient function with divisor triple, including infinity, where $T$ has pole order nine.

For any such function $J$, the class of $\operatorname{div}(J)/3$ in the geometric Jacobian of $C$ is three-torsion fixed by the deck transformation $v\mapsto\zeta_3v$. To see this choose a place of $B$ over 103 whose ramification index is prime to three. All six branch points are distinct modulo this place, and the model with the factor $p^2$ removed has good reduction. Indeed outside the branch sections the cover is étale, and near any one branch section the equation is a cube equal to a uniform coordinate times a unit, after inversion at poles. The prime-to-residue-characteristic torsion on its Jacobian is unramified. Twisting back acts on inertia by a generator of the deck group because $v_{103}(p)=-2$.

Every geometric deck-fixed degree-zero divisor class is represented by a divisor supported on the six branch points. For a representative $D_0$ and deck generator $\sigma$, write $\sigma D_0-D_0=\operatorname{div}(g)$. The norm of $g$ is constant and can be made one by constant scaling. Hilbert 90 allows subtraction of a principal divisor from $D_0$ to make it invariant. Each free orbit is a full fibre linearly equivalent to three copies of the point at infinity. Since the branch points are rational, the resulting principal difference descends to $B$ by Hilbert 90. The branch differences to infinity are divided divisors of $A_i,x-1,x+1$. The one relation modulo cubes and constants is the defining equation of $C$. For the converse, if a rational function in $x$ is a cube in $\bar B(C)$, its cube root is a deck eigenfunction, hence of the form $v^iR(x)$. We obtain the four independent generators
$$
                      U,\ w,\ W,\ f.
$$

## 2. The obstruction at 127

Here $a^2+3=3\cdot127/100$, and the three finite zeros of $A_i$ coalesce. They are distinct from $1,-1$ in residue. Each pair has distance of valuation $e=v(127)$, as follows by taking the differences of their roots. The scalars $D,p$ are units. Consider a place with $3\nmid e$.

* For $x$ sufficiently close to 1, the approach order can be any sufficiently large multiple of three with the leading unit chosen for $v$ to exist. The orders of all four generators vanish modulo three.
* Take $x=-3/a+\pi^n u$, with $n>e,\ n\equiv e\bmod3$ and $u$ a unit. The orders of $A_0,A_1,A_2$ are $n,e,e$, and again the leading unit can make the right side a cube by Hensel's lemma. Here the four orders modulo three are $0,0,0,e$.

In both tests $T$ is a unit, using $a^2H_a(-3/a)=216$ for the second. The two elliptics and the Jacobian have good reduction, with full rational first kernels. Their first local Kummer images are the full unramified spaces. Thus $r,s$ can be taken independently unramified. The difference of the two tests in (1) kills the exponent of $f$ in each coefficient function.

More generally, at any place over 127 the valuation of $f$ modulo three equals $\min(v(A_0),e)$ when $x$ reduces to the common root, and is zero elsewhere. For in the cluster the two smallest orders agree, and the sum is a multiple of three, so all three agree modulo three. Outside it the poles of the parameter equation have approach orders divisible by three. In particular for the degree-seven specialization $v(x^2-1)=c\in\mathbf Q^\times$, the condition $v_{127}(c)\le0$ excludes the cluster altogether.

## 3. The two toric tests

At seven and thirteen, $D$ is a cube since its residue at $a=\pm3$ is $\pm216$. At either place choose $x$ close to $+1$ and then $-1$ with the same approach order $j>e$, $j\equiv e\bmod3$, where $e$ is the absolute ramification index. Exactly one $A_i$ has order $e$, and all others are units. Since $3\mid v(p)$, one can choose the leading unit separately in both discs for the parameter equation to hold. The scalar $T$ is a cube since $H_a(\pm1)=\mp8a$. Directly from the forms,
$$
\begin{array}{c|ccc}
      &v(U)&v(w)&v(W)\\ \hline
7     & j & \pm j & j\\
13    & j & \pm j &-j
\end{array}\qquad(\bmod 3).
$$

At seven the second raw surface reading is the negative of the first. Indeed $r_2$ is small and $r_1$ a unit cube. In the residue field of any closed point avoiding zeros and poles write $q_z=(z-r_1)/(z-r_2)$. For $v(z)\le0$, $zq_z=TX^3/(1-r_2/z)^2$ is a cube. For $v(z)>0$ use $zq_z=(z-r_1)^2/(TX^3)$. Move divisors off the exceptional points and take norms. At thirteen the roles swap, reversing the sign. Both lines are attained in full because the local first image has dimension two. Indeed the first kernel has nine rational elements (the two independent branch classes), and the isogeny is an automorphism on a sufficiently small open subgroup at a tame prime. Its kernel and cokernel have equal cardinality on the resulting finite quotient. The local cube-class group has dimension two. Consequently one can take any unramified $s$ and $r=\epsilon s$ at seven, $r=-\epsilon s$ at thirteen, with a single $\epsilon=\pm1$ depending on the coordinate orientations. Both elliptic images contain these readings by good reduction.

Comparing the two discs therefore gives $\epsilon M_w+N_w=0$ and $-\epsilon M_w+N_w=0$, where the subscripts are exponents of $w$. Here $2j\ne0\bmod3$ at the chosen places. This proves the claim.

## 4. Why the desired central class is lost

On the residue field $L_0=B(\sqrt[3]{\Theta},\sqrt[3]D)$ at $H_a=0$, one has $W=((x+3)/(x-3))^3$ and $U\sim D$, by substitution of $a=-27(x^2-1)/(x(x^2-9))$. Hence $U,W$ are cubes. Powers of $T$ are discarded on the ramified scalar line. But $w$ is not constant modulo cubes in $L_0$. Namely a generator $\sigma$ over $B(\sqrt[3]D)$ acts by $x\mapsto (x-3)/(x+1)$, so $\sigma w/w=(w-1)/w^2\sim U$ over $B(x)$. If $w=c b^3$ with $c\in B^\times,b\in L_0^\times$, then $\sigma b/b$ would be a cube root of $\sigma w/w$ and hence moved by a generator $\delta$ over $B(x)$, since $D$ is not a cube there. But $\delta b/b\in\mu_3$ and $\sigma,\delta$ commute. This is a contradiction.

The extra function $f$ identifies the exact obstacle in this argument. At the central divisor it is a cube by
$$
 A_1=\frac{3(x+1)(x-3)^2}{x(x+3)},\qquad
 f\sim \frac1{2a x(x^2-9)}=\frac{-1}{27U}.
$$
Its toric orders are $v(w)$ at seven and $v(U)-v(w)$ at thirteen, modulo three. Thus a test with $f\cup r$ could supply exactly the sign change needed between the two toric places. The extra vertical term at 127 is real and cannot be removed universally by changing the ordinary rational functions while preserving this sign change. There may still be cancellations involving special global readings, higher comparisons, or additional congruence hypotheses.

## 5. Signed two-layer tests on the same elliptic

A similar rigidity applies to a comparison
$$
              \langle Z,Z_*\rangle_{\rm Weil} + M\cup r+ N\cup s,
                  \qquad Z=(s,A-A')
$$
in the notation of C09. Take $B=K$ for clarity. Suppose $Z_*$ is a cocycle on $E(D)[\lambda^2]$ over $K(C)$, unramified away from the central divisor $H_a=0$. Suppose its first character $\chi$ is additive, meaning invariant as an $\mathbf F_3$-valued character under conjugation. Under Kummer theory the radical of $\chi$ is then anti-invariant. All the nonconstant generators in §1, including $T$, are invariant as radicals, so $\chi$ is constant. If its upper restriction vanishes on $L_0$, as required to leave a pure lower comparison at the central divisor, it follows that $\chi=c\theta$. Here $\theta=\kappa(\Theta)$ up to sign, and only this line in $\langle \kappa(D),\kappa(\Theta)\rangle$ is additive.

Now subtract $cZ_0$, where $Z_0$ is the constant two-layer Kummer in C09 from $(-H,-H(a-3\ell))$, oriented with upper $\theta$. The remainder has zero upper, hence is a single character on the lower line, unramified off the central divisor. Its cup with $Z$ adds just an ordinary term to $N\cup s$. At the local tests of §§2–3, $T,D$ are units and all genuine elliptic cochains used in $Z,Z_0$ are unramified. Therefore if the comparison vanishes for those inputs the remaining ordinary tests have exactly the rigidity proved above. In particular its central reading has nonconstant part $c$ times the one from $Z_0$, with the same multiple of the original wild contribution when $s=r=0$.

Such wild input actually occurs locally. For $v=0,x=-3/a$ over $\mathbf Q_3$ one has $T\sim D^2$, $W=7/13$. The ordinary first image of $E(T)$ contains all rational radicals. Indeed it contains the torsion line $T$ with nontrivial valuation modulo three and a nonzero rational unit line. To see the latter choose a rational representative of $T$ of order one and take $X=1$ in $Y(Y+T)=X^3$. The solution reducing to one satisfies $Y\equiv 1-T/2\bmod9$. Thus with $s=r=0$ one may take the requested two lowers on the two $E(T)$ factors and zero on the remaining factors. The pairing on $W$ is nonzero by the wild calculation in C09. Equivalently, over $\mathbf Q_3(\zeta_3)$ the unit grades of $\Theta,W$ are one and two and their graded pairing is perfect. Under these hypotheses a two-layer test on this one fixed elliptic cannot preserve the central reading while eliminating its wild value by a pointwise universal argument.
