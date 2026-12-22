# One Gaussian ratio and the sharp one-prime failure at finite order

This is independent of the full line-complement congruences. It combines the projection idea of [transfer.md](transfer.md), §4, with the fixed-unit argument of [cm.md](cm.md). The field $E=\mathbf Q(i)$ has finite unit group and is principal. A single ratio in $E$ can therefore record two rational ratios without two independent new primes.

## 1. The criterion

On any projective cubic surface over $\mathbf Q$, choose three independent rational linear forms $x,y,z$ and put
$$
                         f=(y+i z)/x .
$$
Consider a tuple of local points $P_p$ at the finite rational places where $x\ne0$ and $f(P_p)\in(E\otimes\mathbf Q_p)^\times$. Use all places of $E$ over each $p$. For each modulus $m$ in a cofinal divisibility sequence require **one** $c_m\in E^\times$ satisfying
$$
                    f(P_p)/c_m\in ((E\otimes\mathbf Q_p)^\times)^m
                                \qquad\text{for every }p.             \tag{1}
$$
Let $s_m$ count Gaussian primes where the valuation of the tuple is nonzero modulo $m$. Suppose $s_m$ stays bounded.

Then the surface has a rational point. Indeed the raw valuations have finite support, since a sufficiently divisible modulus detects every specified finite list of nonzero valuations. By principality, multiplying representatives by global $m$-th powers matches these exact valuations, leaving at most the four choices of a unit in $\mathbf Z[i]$. A cofinal subsequence fixes one value $c=a+i b$, with $a,b\in\mathbf Q$. The local power subgroups have trivial intersection along that subsequence, by valuations and finite unit quotients. Hence at every finite rational place the point lies on the rational line
$$
                           y=a x,\qquad z=b x .
$$
If the line is not contained in the surface the intersection has degree three. A degree-three scheme on a rational line without a rational point would be a single irreducible cubic orbit, excluded by Chebotarev at a three-cycle. Conversely a rational point gives the required tuple on some chart. As in [transfer.md](transfer.md), choosing three nonvanishing forms among six Vandermonde forms is enough to cover all possible rational points.

This criterion is unconditional but places no effective bound on the locations of the finite support.

## 2. One prime always suffices at finite order

On the [Cassels–Guy surface](https://arxiv.org/pdf/math/0612665#page=21)
$$
                    5x^3+9y^3+10z^3+12t^3=0                        \tag{2}
$$
there is no rational point. Use the ratio $f=(y+i z)/x$ just defined. For **every** positive integer $m$ there is a Gaussian prime $\pi$ over an arbitrarily large split rational prime such that
$$
       5+9Y^3+10Z^3+12t^3=0,\qquad Y+i Z=\pi(a+i b)^m                \tag{3}
$$
has an integral solution at every rational prime, with $a+i b$ a Gaussian local unit at every prime above it. Here $Y,Z$ denote the coefficients in the basis $1,i$, including at split primes. It also has a real solution. No rational solution exists because (3) would give one on (2). Thus for $m>1$ the mod-$m$ support consists of precisely **one** Gaussian prime, and also precisely one rational prime.

First observe that (2) with $x=1$ has integral witnesses everywhere with $y+i z$ a unit. At two take $y=1,\ z=t=0$, lift the unit $x$ and rescale. At three take $y=z=t=1$ and $x^3=-31/5\equiv1\bmod9$, then rescale. At five take $x=y=z=1,\ t=2$ modulo five and lift $y$. At seven use $x=1,\ y=z=-1,\ t=7$ in reduction and lift $x$, then rescale. At further primes $p\equiv2\bmod3$ take $x=y=z=1,\ t^3=-2$. At $p\equiv1\bmod3,\ p\ge13$, the four scaled nonzero cube sets add to the entire residue field by Cauchy–Davenport, since $4(p-1)/3-3\ge p$. After choosing the four cubes one can choose cube roots of $y^3,z^3$ avoiding $y^2+z^2=0$, since there are three ratios and at most two excluded. Lift and rescale.

Prescribe these local unit ratios at all primes up to
$$
                     L_m=\max\{181,(6m+2)^2\}.
$$
A Gaussian prime in the prescribed local classes modulo $m$-th powers exists by the prime ideal theorem in ray classes, equivalently Chebotarev in the ray class field. To see the generator condition, use CRT to choose an element $h$ in the prescribed open unit classes modulo sufficiently high prime powers, and choose a degree-one prime ideal in the ray class of $(h)$. It is $(h u)$ with $u\equiv1$ in those residues, so take $\pi=h u$. Degree-one primes of $E$ outside 2 lie over split rational primes. Any finite exclusions are allowed. At the old places the chosen ratios now give (3), and at infinity the $t$-coordinate is free to solve the real cubic.

## 3. A uniform bound at every other prime

More generally replace $\pi$ in (3) by any integral Gaussian coefficient $c$ that at $p>L_m$ is a unit at all places over $p$, or is a unit in one split component and nonunit in the other. Find a unit $u=a+i b$ in the residue algebra for which $Y+iZ=c u^m$ has
$$
                             G=9Y^3+10Z^3\ne0 .
$$
In the first case $(Y+iZ)/(Y-iZ)$ varies through a coset of $m$-th powers in a group of order $p-1$ for the split algebra, $p+1$ for the field. This follows by the ratio of the two components, or the surjectivity of $u\mapsto u^{1-p}$ onto the norm-one subgroup. More than three values occur, while $G=0$ excludes at most three by the invertible projective linear change of variables. In the second case $Y=\pm iZ\ne0$, and the obstruction $10\pm9i=0$ is excluded since its norm is 181.

Multiply $u$ by a rational residue unit $s$. It remains to solve
$$
                         5+G s^{3m}+12t^3=0
$$
in two nonzero residue variables. In the character expansion of this two-term diagonal equation with nonzero constant, the trivial term is $p-2$. All other Jacobi sums have magnitude at most $\sqrt p$, as proved in [coordinates.md](coordinates.md), §3. There are at most $3m\cdot3-1$ other terms. For the sharper bound $L_m$ above, the terms of size $\sqrt p$ require both characters nontrivial. There are at most $2(3m-1)$ of these. At most $(3m-1)+2$ terms have just one nontrivial character, each of size one. Thus the count is at least
$$
                   p-2-2(3m-1)\sqrt p-(3m+1)>0
$$
for $p>(6m+2)^2$. Lift with the nonzero $t$-derivative. This proves (3) at all other primes, uniformly even in the valuation of the exceptional split component.

## 4. Zero visible primes are impossible for $4\mid m$

This lower bound applies to arbitrary local points in the indicated chart, without assuming unit ratios or integral coordinates. If $s_m=0$, (1) and unique factorization give
$$
                     y+i z=\xi h_p^m,\qquad x=1,\qquad
                     \xi\in\{1,-1,i,-i\}                             \tag{4}
$$
with a common $\xi$.

At two write $h_2=(1+i)^k u$, with $u$ a unit. Since $(1+i)^4=-4$, the scalar from the first factor in $h_2^m$ is rational of valuation $km/2$. The unit $u^m$ has odd real coordinate and even imaginary coordinate, by squaring $u$. If $\xi=\pm i$, an integral $h_2$ gives $y$ even, $z$ integral, and the first three terms of (2) have unit sum. This cannot cancel $12t^3$, whose valuation is $2\bmod3$. If $k<0$, rescale projectively by the inverse rational scalar above. Now $x$ is even, $y$ even, $z$ odd, and the sum of the first three terms has valuation one, also impossible. Hence $\xi=\pm1$.

At three $h_3=3^k u$ with $u$ a Gaussian unit. The reduction of $u^m$ belongs to $\{\pm1\}\subset\mathbf F_9^\times$ since $4\mid m$. When $k\ge0$, $z$ is divisible by three and the sum of the first three terms is a unit, incompatible with the valuation $1\bmod3$ of $12t^3$. When $k<0$, rescale by $3^{-km}$. Then $x,z$ are divisible by three, $y$ is a unit, and that sum has valuation two, again impossible. In each case $t=0$ is also excluded by nonvanishing of the other sum. This proves sharpness.

## 5. Explicit covers and one compatible system

[gaussian.py](gaussian.py) verifies the following two examples independently of the ray-class existence argument:
$$
 \begin{array}{c|c|c|c}
 m&\pi&\operatorname{Norm}\pi&\#\{p\le L_m\}\\ \hline
 4&3+8i&73&122\\
 8&7+10i&149&367
 \end{array}
$$
For each listed small prime it searches modulo $p^{1+2v_p(3m)}$ and verifies a Gaussian unit and a partial derivative with strict Hensel inequality. Section 3 handles all larger primes.

Finally fix any $g(m)\to\infty$. One tuple on (2) can be chosen with compatible classes at all orders and $s_m\le g(m)$ eventually. At each step the coefficient $c$ is a product of powers of distinct Gaussian primes, with different split rational norms. Start with $c=1,\ D=1$, freezing a finite set of old witnesses as in §2. To jump to $D'=DA$, first enlarge the frozen set to include all primes up to $L_{D'}$ and the next place of an enumeration. Outside the previous set the current unit witnesses exist by §3 at modulus $D$. At every frozen prime the ratio $f(P_p)/c$ is the $D$-th power of a local unit. Use the ray argument of §2 to choose a fresh Gaussian prime $\pi$ representing those roots modulo $A$-th powers and replace $c$ by $c\pi^D$. At its rational norm use §3 at $D'$, with valuation $D$ in one component and zero in the other. Freeze that place too. Every step preserves the old readings at the earlier modulus and the old points exactly.

Choose successive $D_j$ divisible by all positive integers up to $B_j$, where $B_j$ increase and $g(m)\ge j+1$ for all $m>B_j$. Each jump costs one new Gaussian prime. For $B_j<m\le B_{j+1}$ all primes added after step $j+1$ are invisible modulo $m$, proving the desired bound. The visible support cannot stay bounded on any cofinal divisibility sequence by §1 and the insolubility of (2). Thus even one new prime per arbitrarily large jump is enough to distinguish the congruence statement from a rational point.
