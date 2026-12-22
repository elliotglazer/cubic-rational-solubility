# Shared local directions over the cubic field at three

Use C07/affine.md §1, with $C=1$, $c=\gamma=0$ locally. Here
$$
 F_0=\mathbf Q_3(\pi),\quad \pi^3=3,\quad
 E=F_0(\zeta),\quad j=\sqrt{-3},\quad \theta=j/\pi,\quad
 \theta^2=-\pi,\quad j=-\theta^3.
$$
Assume $w$ restricts from a ramified rational ordinary character. Its class in $E$ has norm-one representative
$$
 D=\zeta^\sigma\beta^r,\qquad \sigma=\pm1,\quad r=0,1,2,
 \qquad \zeta=(-1+j)/2,\quad \beta=(1+3j)/(1-3j).
$$
The class of a rational $u\ne0$ here is $[4]^e$ in multiplicative notation, $e=0,1,-1$. Also $U=[-9]$ is trivial. We want one direction $v$ that works for all a finite list of $t_i$. Normalize locally
$$
 D t_i^3=a_i+jh,\qquad \bar D v^3=b+jh,\qquad
 M_i=[a_i+b],\qquad \mu_H=[-2h/3].
$$
As usual $t_i$ may be multiplied by separate $F_0$ scalars after identifying local labels. When the original $C,D$ are replaced by $1,D$ the local cube roots and their conjugates must be used consistently. The following statement concerns the resulting local geometric points.

## 1. Two common choices

* If $e\ne-1$, take $h=-1/2$, so $\mu_H=0$. Prescribe the $[3]$-classes of the points $(N(t_i),a_i)$ on $Y^2=X^3-3h^2$ to be that of the small point in the first row of (1) below. Take $b$ equal to minus the unit representative in this same row. Then $M_i=[4]^{-1}$ for all $i$.
* If $e\ne1$, take $h=-8$, so $\mu_H=[4]^{-1}$. Here no $[3]$-prescription on $(N(t_i),a_i)$ is needed. Use an even multiple congruent to one modulo three of each initial point. Take $b$ equal to minus the small representative in the second row of (1). Then $M_i=[4]$ for all $i$.

In both choices $X(M_i+U)=X(M_i-u)=\langle[4]\rangle$ has dimension one. The ordinary $H$ boundary $-[D]$ is realized by the defining points themselves. The dimensions of $X(\mu_H)$ are respectively two and one. All the paired lower discrepancies can be removed using the pure sign first branch group, with zero secondary entry. The choices of $b$ each give an open set of admissible $v$ by continuity, since there are only finitely many $t_i$.

## 2. Arithmetic of the points

The following table lists representatives $a$ satisfying $a+jh\in D E^{\times 3}$. Every unit solution is as in the unit column, and the first small column means all the solutions with $a/3\equiv\sigma\bmod\pi$ in that row. In the second row all nonunit solutions are in the displayed small column.
$$
\begin{array}{c|l|l}
 h & a_{\rm unit}\bmod\pi^5 & a_{\rm small}\bmod\pi^7\\ \hline
 -1/2 &-\sigma+(r-\sigma)\pi^3+r\pi^4 &
          \sigma\pi^3+(\sigma+r)\pi^6\\
 -8   &-\sigma+r\pi^3+(r+\sigma)\pi^4 &
          \sigma\pi^5+r\pi^6 .
\end{array}                                                       \tag{1}
$$
Coefficients of digits are taken modulo three before forming these representatives (relevant in the small column at the last digit). In particular each entry specifies an entire nonempty ball. Opposite points are obtained by $a\mapsto-a$, since $-a+jh=-(a-jh)$. This gives $\bar D$ for the $b$-point.

Here are finite verification details, with executable checks in mwshare.py and mwshare.txt, using mwt.py and cubic3.py. An $E$ unit is a cube iff its truncation modulo $\theta^{10}$ is among the cubes of the $2\cdot3^4$ units with digits at exponents zero through four. Indeed higher variations of a cube have valuation at least ten by expansion, and all principal units of depth ten are cubes by logarithm and exponential since $v_\theta(3)=6$. Taking digits in $\{-1,0,1\}$ and carrying $3=-\theta^6$ gives 18 distinct cube residues. The maximum depth of $D$ times a unit cube minus one is seven for each $\sigma,r$ by this check. Thus no negative valuation of $a$ can occur. It would have to be a multiple of three, giving $(a+jh)/(a-jh)=1+O(\theta^9)$, whereas its class is $D^2$ of depth seven. A positive $\pi$ valuation one is excluded by the valuation of $a+jh$. For the remaining $a$ enumerate seven $\pi$ digits and write $Z=a+jh$. If $v_\theta(Z)=0$ or $3$, test whether $\bar D Z/\theta^{v_\theta(Z)}$ lies in the set of 18 residues. The unit case has nine solutions differing freely in the last two digits. The small case has two solutions at $h=-1/2$, exactly one with $a/3\equiv\sigma$, and one solution at $h=-8$. The script verifies (1) for all six labels.

Since $(1+\pi)^3\equiv1+\pi^3+\pi^4\bmod\pi^5$ and all deeper units are cubes, taking the difference of the two columns of (1) gives the asserted classes $M_i$. The enumeration of donor6.md §1 at labels $0,4,4^{-1}$ gives
$$
 X(0)=\{[u_0]:u_0\in 1+\pi^2\mathcal O_{F_0}\},
 \qquad X(4)=X(4^{-1})=\langle[4]\rangle.
$$
The script checks these identities as well. This proves the claimed scalar dimensions.

To see which points belong to a chosen ball write $X=\pi+\pi^2 X'$, $Y=3Y'$ in the point equation. It becomes
$$
 Y'^2=X'^3+\pi^2 X'^2+\pi X'+(1-h^2)/3.
$$
At $h=-1/2$ the constant is $1/4$. The singular point in the reduction has $X'=-1,Y'=0$, and substitution $X'=-1$ makes the constant of valuation exactly one. No point can reduce to that singular point by the equation. The nonsingular reduction group is additive of order three. Thus reduction is unchanged on each class modulo $[3]$. The selected small point reduces to $(0,\sigma)$ as $v_\pi(X)=1$ and $X/\pi\equiv1$ by its equation. This forces the same small branch at every point of its $[3]$-class. At $h=-8$ the constant is $-21$ and the only nonunit branch in (1) reduces to the singular point $(0,0)$ with $v_\pi(Y')=2$. Doubling there has tangent slope $(3X'^2+2\pi^2X'+\pi)/(2Y')$ of valuation $-1$, so the double reduces to the origin. All points of the unit branch already reduce to the origin. Hence an even multiple congruent to one modulo three has the original first boundary and is on the unit branch.

## 3. Lower comparison and scope

For the first paired ratio and its second mate in the inverse convention of C27/donor7.md §4 one has
$$
 H_+=\frac{b+jh}{a_i-jh},\qquad 1+H_+=\frac{a_i+b}{a_i-jh},
 \qquad H_-=\frac1{\bar H_+}.
$$
These give actual paired points, since $H_+$ is a cube and $[1+H_+]=M_i+w$. The companion ratio for $c=0$ is the zero Kummer class. The two directions $a_i,b$ here have different valuations, so do not give a zero $G$ or a coincident pair. As $c=0$ choose $q^3=-H_+$ in $E$, with $1/\bar q$ on the other point. Up to the harmless common sign convention the second paired entry is the class of
$$
      A(q)/A(\bar q),\qquad A(q)=(q-\zeta)/(\zeta q-1).
$$
This is the lower calculation of C27/donor7.md §4 with the scalar top already zero. Now $v_\theta(q)=1$ or $-1$ by (1). In the first case $A(q)/\zeta=1+O(\theta^4)$, and in the second use $A(1/q)=1/A(q)$. In both cases $A(q)/A(\bar q)$ is invariant under conjugation and belongs to $1+\pi^2\mathcal O_{F_0}$, including after every coherent change of the root. Its class lies in $X(0)$. By donor.md the local branch class $(-w,0)$ admits the triple with $p=q'=0$, and the opposite first sign correction can use all of $X(0)$ with zero second entry. This proves the required local lower adjustment. The rational classes $M_i,\mu_H$ pair trivially with the rational $w$ by restriction of degree three.

The first choice still needs one prescribed local $[3]$-class of the original ordinary point in a global construction. The second only requires its first boundary. These calculations do not give simultaneous ray preparations or global scalar ranks, and they concern the cubic nonsplit completion, not arbitrary points over its split quadratic extension.

## 4. Sharing the neutral split sextic completion

There is a useful companion to C06/sextic.md and neutral_check.py. Suppose now the working completion is $E$ itself. The quadratic algebra splits, conjugation of the two components means swapping them, and the two components of $A_i$ are $a_i\pm j h$ where $a_i$ may belong to $E$ rather than $F_0$. In particular (1) cannot be applied to every $a_i$.

Take $h=-1/2$ and write $D=A_D+jB_D$ in $\mathbf Q_3(j)$. Then $A_D=-1/2\bmod9$ and $B_D=\sigma/2\bmod3$. Put $\lambda=-1/(2A_D)$, a rational cube. The reference pair
$$
         (A_1,A_2)=(\lambda jD,-\lambda j\bar D)
$$
has $a_*=-3\lambda B_D$, and $A_1/A_2=-D^2$ as required for the parameter called $b$ in C06/sextic.md. Its point has $X=\pi\lambda^{2/3}$ using the rational cube root of $\lambda$. On the translated model of §2 its reduction is $X'=0,Y'=\sigma$.

Over $E$ one still has $[3]E_h(E)$ contained in the kernel of nonsingular reduction. Indeed nonsingular reduction gives an additive group of order three. If a point reduces to the singular point, write $X'=-1+\theta u$. Its equation gives $Y'^2=\theta^2\bmod\theta^3$. The doubling slope has valuation one, and $X'(2P)-X'(P)$ has valuation two from the slope square, the other terms having valuation at least four. Hence $Y'(2P)=-Y'(P)\bmod\theta^2$. The addition slope for $P+2P$ has valuation $-1$, proving the assertion in this case as well.

Therefore for every point with this same class modulo $[3]$ we have $X'=x\equiv0\bmod\theta$ and the same $Y'$ residue. Now
$$
         x^3+\pi x+\pi^2x^2=x(x^2-\theta^2)+\theta^4x^2
                          \equiv0\bmod\theta^4
$$
by the residue field of order three. Subtracting the reference equation gives
$$
       v_\theta(a_i-a_*)\ge10,\qquad
       v_\theta(A_{ik}/A_k-1)\ge7\quad(k=1,2).                   \tag{2}
$$
Fix $v$ as in the neutral sextic profile, writing $A'=a'+jP$. The paired ratios are
$$
 H_1=h A'_1/(A_2 P),\qquad H_2=h A'_2/(A_1 P),\qquad
 1+H_k=G/(A_{3-k}P),\qquad G=a_*P+a'h.
$$
Their valuations are $-3$, and $v_\theta(A_k)=3$. Thus $G/P$ is a unit. With $a_i$ in place of $a_*$ we get $G_i/G\in1+\theta^{10}\mathcal O_E$, so every $M_i$ agrees with the reference, while the branch label $c$ is already fixed by $h,P$. Each $H_k$ changes by a cube in $1+\theta^7\mathcal O_E$ by (2). Every corresponding root quotient is $1\bmod\theta^3$, since a cube root closer to one by a positive depth below three would give a cube of depth at most six.

Finally $v_\theta(q)=-1$ for each of the paired roots. The exact formula
$$
        A(q')/A(q)-1=(\zeta^2-1)(q'-q)/((\zeta q'-1)(q-\zeta))
$$
for the function in §3 gives variation of valuation at least seven. Over $E(\sqrt[3]{c})$ this is integral depth at least 21. The difference of the paired lower cochains is a class from $E$, as the top labels and differential agree. By the restriction calculation of C06/sextic.md the possible nonzero restricted depths are $8,11,14,20,25,26,27$, and the last three belong to the restriction of $U_5$. Thus this variation preserves the lower construction there. This is a stability statement conditional on the neutral profile of C06 and on the single prescribed local class modulo $[3]$. It does not require the points themselves to lie over $F_0$.
