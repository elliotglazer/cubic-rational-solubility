# C10. A cubic-field test for the elliptic input to the Picard projection

Let $k=\mathbf Q(D)$, $P=(1-D)/(1+D)$, $q=(1+P)^2/P$, and assume $D,\zeta$ define independent quadratic characters, $\alpha=[q],\psi=[P]$ independent in cube classes. Put $E_b:y(y+b)=x^3$, $E_*=E_1$. Write $\kappa_b$ for the first isogeny Kummer given by $[y]$, with the usual leading-coefficient interpretation at the branches. The image of the elliptic test is the line $\alpha$ modulo the line $\psi$ on $E_P(k)$. Since the latter is torsion, this is equivalent to asking whether $\alpha$ belongs to the image. It is a sufficient input for the class $\alpha Z$ in generic.md §5 at the scalar $t=\alpha+\psi$. The conclusions here are unconditional arithmetic of this elliptic input. They are not necessary conditions on a rational point of the original cubic surface.

Choose $\delta^3=P$, $M=k(\zeta,\delta)$, and
$$
          L=\mathbf Q(\xi),\qquad \xi=\delta+1/\delta,
                    \qquad \xi^3-3\xi=q-2 .
$$
One has $[M:\mathbf Q]=12$, $[L:\mathbf Q]=3$. Let $r$ multiply $\delta$ by $\zeta$ over $k(\zeta)$. Let $s$ invert $\zeta$ fixing $D,\delta$, and let $u$ negate $D$ and invert $\delta$ fixing $\zeta$. The two involutions commute and each inverts $r$. The element $\xi$ has three distinct translates under $r$, so $L=M^{\langle s,u\rangle}$.

## 1. Rank and Kummer comparison

There is a rank identity
$$
                  \operatorname{rank} E_P(k)=\operatorname{rank} E_*(L).
$$
Moreover if $\alpha\in\kappa_P(E_P(k))$, some $Q\in E_*(L)$ satisfies
$$
                    \operatorname{Tr}_{L/\mathbf Q}Q=0,\qquad
                    \kappa_1(Q)=\alpha.                              \tag{1}
$$
Conversely (1) suffices provided
$$
             \kappa_P(E_P(k))\subseteq \langle\alpha,\psi\rangle.       \tag{2}
$$

For the proof identify $E_P(k)$ with the points $R\in E_*(M)$ satisfying $sR=R,\ rR=[\zeta]R$, by sending $B=(x,y)$ to $R=(x/\delta^2,y/P)$. Then $Q=R+uR$ lies in $E_*(L)$ and has trace zero by the two opposite eigenvalues for $r$. Its Kummer class over $M$ is the norm to $\mathbf Q$ of $\kappa_P(B)$, by functoriality and the elliptic equation. When the latter is $\alpha$ the norm class is $-\alpha$. Restriction from $L$ to $M$ is injective in cube classes by degree four, so negating gives (1).

Over the rationals tensored with the point groups the inverse map on trace-zero points is
$$
               R=\frac{rQ-[\zeta^2]Q}{\lambda},
                     \qquad \lambda=\zeta-\zeta^2.
$$
Indeed $1+r+r^2$ kills $Q$, so the numerator has $r$-eigenvalue $\zeta$ and changes sign under $s$. Adding the expression to its $u$-conjugate gives $Q$. The trace condition costs no rank as $E_*(\mathbf Q)$ has rank zero by the isogeny from the Fermat cubic and the exponent-three Fermat theorem.

For the integral converse assume (1). The numerator has zero first Kummer over $M$ since $\alpha$ is rational and $\kappa_1([\zeta^2]Q)=\kappa_1(Q)$. A $\lambda$-division $R\in E_*(M)$ therefore exists. Now $sR-R\in E_*[\lambda]$ and $s$ acts trivially on that group, forcing $sR=R$ by order two. Also $C=rR-[\zeta]R\in E_*[\lambda]$. Applying $s$ to this equality gives $C=r^{-1}R-[\zeta^{-1}]R=-C$, so $C=0$. Thus $R$ comes from $B\in E_P(k)$. The difference $Q-R-uR$ is in $E_*[\lambda]$, with zero first Kummer since the parameter is one. Hence the norm of $\kappa_P(B)$ equals $\alpha$ in $M$. Under (2) the coefficient of $\alpha$ in $\kappa_P(B)$ is therefore nonzero: $\alpha$ remains nonzero in $M$ by independence from $\psi$. Subtract the appropriate torsion Kummer and change sign to give $\alpha$ as desired.

## 2. A rational line test

Condition (1) is equivalent to the existence of a rational line cutting out exactly the cubic field $L$ on
$$
            C:\qquad qY^3+Z^3=q^{-1}V^3 .                             \tag{3}
$$
Here and below the equality of fields means isomorphism of the cubic intersection algebra with $L$. In fact the map
$$
             C\longrightarrow E_*,\qquad
                  y=qY^3/Z^3,\qquad x=YV/Z^2
$$
is degree three. The points over infinity are the line $Z=0$. Its associated isogeny has kernel $\mu_3$, since the geometric cover transformations multiply $Y,V$ by $\zeta,\zeta^{-1}$, act freely and hence are translations. In particular the kernel has no nonzero rational point. For $Q$ as in (1), it is not a branch point of the first Kummer map, and by the displayed equations there is a point of $C(L)$ over it. This point has degree three since $Q$ is not rational: a rational trace-zero point would be three-torsion with zero first reading, while $\alpha\ne0$ over $L$. The trace divisor of the point of $C$ minus the hyperplane divisor maps to zero on $E_*$, so it is principal by the rational-kernel assertion. The complete degree-three system cuts out lines. Conversely a line section of the stated type maps to a trace-zero point with first reading $\alpha$, since $q$ is not a cube in $L$ and the coordinates on (3) are then nonzero.

Equivalently one may ask for three rational binary linear forms $A,B,C_0$, spanning the two-dimensional space, and $c\in\mathbf Q^\times$, such that
$$
          q A^3+B^3-q^{-1} C_0^3
                    =c(V^3-3U^2V+(2-q)U^3).
$$
Indeed a cubic point on the line can be moved to the coordinate $\xi$ by a rational linear fractional map. For any generator $\eta$ of the same cubic field, the four elements $1,\xi,\eta,\xi\eta$ are dependent; rearranging gives the required fractional map and its determinant is nonzero since both elements generate the field. This test reformulates the arithmetic, without guaranteeing a solution.

## 3. Two explicit instances of (2)

For $a=-72/163$ and $-513/325$ one has $q=1/(1-3a^3)$, with respectively $p=5450491,6864769$ the only primes of valuation not divisible by three. Each $p$ is prime by trial division and $v_p(q)=-1$; in the second example the extra denominator factor of $q$ is $2^6$. Both orderings at $p$ are rational. The two valuation rows there on $\alpha,\psi$ are independent. At every other place valuations of $q,P$ are divisible by three, by the identity for $q$.

For any $B\in E_P(k)$, at a place where $v(P)$ is divisible by three scale to a unit coefficient. The equation then forces $v(y)$ to be divisible by three, including at three. At each ordering place over $p$ the Kummer image is a line containing $\psi$ since the local cyclic kernel has order three and the isogeny has unit derivative. This line is also the line of $\alpha$ by the limiting formula for $q$ in terms of $P$. Subtracting a combination of $\alpha,\psi$ cancels both valuations modulo three. The result is thus trivial locally at both orderings and has all valuations divisible by three elsewhere. Such a class belongs to the three-torsion of the ideal class group via $(\beta)=\mathfrak a^3$, with no unit ambiguity since $k$ is imaginary quadratic, distinct from $\mathbf Q(\zeta)$.

The file class_numbers.py checks that neither class group has a nontrivial such class trivial at $p$. The fundamental discriminants $\Delta$, reduced representatives $(a_0,b_0,c_0)$ for the unique inverse pair of nontrivial three-torsion ideals, and generators of their cubes $(u+v\sqrt\Delta)/2$ are
$$
\begin{array}{r|rrr|rr}
 \Delta&a_0&b_0&c_0&u&v\\ \hline
 -2847808371&20017&-361&35569&2915299&91\\
 -22399685607&32682&-1989&171376&10274355&39 .
\end{array}
$$
For one choice of the square root of $\Delta$ modulo $p$ the generators raised to $(p-1)/3$ give respectively $3342794$ and $2700705$, both different from one.

Here are details making the enumeration reproducible. For an odd negative fundamental discriminant take a reduced primitive ideal $I=(a_0,(-b_0+\sqrt\Delta)/2)$, so $a_0\le\sqrt{|\Delta|/3}$. If $I^3$ is principal, then
$$
               u^2+|\Delta|v^2=4a_0^3.
$$
For nontrivial three-torsion one may take both $u,v>0$ after inversion and change of generator sign; a zero would give a self-conjugate ideal. For each $a_0$ enumerate positive $v$ within this bound and test for square $u^2$. At any prime of $a_0$ not dividing $\Delta$, the ideal is supported on only one of the two split primes, by primitivity. Hence that prime cannot divide $v$ since it would divide the generator rationally. Ramified primes occur only to exponent one in $a_0$, again by primitivity. Put $g=\gcd(v,a_0)$. Thus $g\mid\Delta$ and $g$ is coprime to $a_0/g$. To recover $b_0$ use $u+b_0v\equiv0\bmod 2a_0$ and $b_0\equiv0\bmod g$, which uniquely fix its odd class modulo $2a_0$. Retain only reduced forms. Conversely the norm and support checks give the correct valuations at the selected split primes and the unique ramified primes, hence the ideal cube. The two listed rows are the complete outputs up to inversion. The independent class-number enumeration gives $10296$ and $117936$ respectively. This proves (2) in both examples.

The line test remains a Diophantine problem on these examples. Solving the elliptic input alone still leaves the correction layers for the original marked point.
