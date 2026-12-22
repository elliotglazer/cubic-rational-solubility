# C10. No generic solution on the nine dependent twists

Use the generic ordered family and period, sign and gluing inputs in result.md §§1–2, notes/h3-mixed-terminal §§1,4 and notes/h3-branch-neighbor §1. Write
$$
 k=\mathbf Q(\zeta)(a,D),\quad D^2=12a^3-3,\quad
 X=\frac{\lambda+D}{\lambda-D},\quad P=\frac{1-D}{1+D},\quad
 q=\frac1{1-3a^3}=\frac{(1+P)^2}{P}.
$$
The variable $a$ is transcendental. Write $\alpha=[q],\psi=[P]$ in cube classes and
$$
             m=t+\alpha,\qquad m_1=t-\alpha,\qquad m_\pm=m\pm\psi
$$
for the digits of one common scalar as in six.md. We have
$$
          a^3=\frac X{(1+X)^2}=f(P)=\frac{P^2+P+1}{3(1+P)^2}.
$$
The two characters are independent by the valuations over $P=0,\infty$, where the cover defined by $a$ is unramified.

**Claim.** For every $t\in\langle\alpha,\psi\rangle$ the marked first class on the original fivefold is not Kummer over $k$, nor does it become Kummer over a finite extension of degree prime to three. This claim is conditional on the indicated geometric and lattice identifications. It does not use finiteness of Tate–Shafarevich groups. It is a function-field obstruction, not a conclusion about a rational specialization. The elliptic rank calculation below also shows that (1) of six.md has generic index three.

## 1. A common rank-zero field for all nine mixed twists

After extending the constants to the complex numbers, form the cover of the $X$-line given by
$$
         a^3=X/(1+X)^2,\qquad b^3=q,\qquad c^3=P.
$$
It has degree 27, with ramification index three at precisely $0,\infty,-1,-\zeta,-\zeta^2$. Indeed $q=(1+X)^3/(1+X^3)$ and $P$ has its simple zero and pole at the last two points, with the two valuation pairs for $(q,P)$ independent modulo three. Tame inertia at every branch point is cyclic. Riemann–Hurwitz gives genus 19 on the smooth complete base curve.

The cover trivializes all nine scalar twists over the normalized mixed surface. By the tangent forms of paper/cmaxesell.tex and paper/cmaxesdeep.tex the latter is isogenous to the product of two three-isogenous elliptic curves. Scaling the first by $1+X$ gives
$$
       y^2+3xy+\frac{1}{1+X^3}y=x^3.
$$
Its discriminant is $27 X^3/(1+X^3)^4$, and the coefficient $c_4=81-72/(1+X^3)$ is a unit at zero and infinity. The fibers there are multiplicative of types $I_3,I_9$. Above each simple pole of $1/(1+X^3)$ take a local parameter $s$ on the cover, so this coefficient has valuation $-3$. After multiplying the coefficients of weights one and three by $s,s^3$ the equation is integral with discriminant a unit. Thus after base change the only singular fibers are nine of type $I_9$ and nine of type $I_{27}$.

For the elliptic surface with section, the Euler number is $324$, hence $\chi(\mathcal O)=27$. Its Hodge number $h^{1,1}=10\cdot27+2\cdot19=308$ bounds its Picard number. The trivial divisors alone give $2+9(9-1)+9(27-1)=308$. By the Shioda–Tate formula the Mordell–Weil rank is zero. See [Schütt–Shioda, §§5.2, 6.10–6.11, Corollary 6.13](https://arxiv.org/pdf/0907.0298#page=29). This proves geometric generic rank zero of every one of the nine mixed twists.

## 2. Two pure rank computations over the stated constant field

Put $E_d:y(y+d)=s^3$ and $E_*=E_1$. Both $E_P$ and $E_q$ have rank zero over $k$.

For the proof, trivialize $E_d$ by adjoining $\delta^3=d$ for $d=P$ or $q$. A section over $k$ gives a map from the smooth complete curve of $a^3=f(P),\ \delta^3=d$ to $E_*$ by $(s,y)\mapsto(s/\delta^2,y/d)$. The action $\delta\mapsto\zeta\delta$ on the source is taken to $(s',y')\mapsto(\zeta s',y')$ on the target. A constant equivariant map lands in the first kernel. A nonconstant map would yield a nonzero equivariant homomorphism of Jacobians to $E_*$.

The source Jacobian up to isogeny over $\mathbf Q(\zeta)$ is the product of the four cyclic-quotient Jacobians for $a$ alone and for the curves
$$
              C_{d,j}:\quad w^3=d f(P)^j,\qquad 0\le j\le2.
$$
Indeed the group is $C_3^2$ by independence at $P=0$, and in first cohomology every nontrivial character occurs in the invariant space for exactly one of its order-three subgroups. The joint invariant space is zero by the rational quotient. The sum of pullbacks therefore induces an isogeny. On the quotient for $a$ the indicated deck action is trivial and gives no equivariant homomorphism. For $j=0,d=P$ the quotient is rational. For $j=0,d=q$, writing $z_0=P/(1+P)$, the equation becomes $(1/w)^3=z_0(1-z_0)$. Thus the curve is $E_*$ by taking $y'=-z_0,s'=-1/w$, but the deck action multiplies $s'$ by $\zeta^{-1}$. The endomorphism algebra of a complex elliptic curve is commutative, so an equivariant homomorphism to the opposite orientation is zero.

For the four cases $j=1,2$, use good reduction at seven, which splits in $\mathbf Q(\zeta)$. All branch points remain distinct, and the tame covers are smooth after normalization, as seen locally by extracting cube roots of units étale locally. Up to cubes one can use $f=(P^2+P+1)(1+P)/3$, and $q f=(P^2+P+1)P^2/3$. For $C_{q,1}$ there are four branch points and genus two. The others have five and genus three. In each of the following counts the point at infinity contributes one. Every finite argument contributes one at a root, three at a nonzero cube and zero otherwise.
$$
\begin{array}{c|rrr}
 &\mathbf F_7 &\mathbf F_{49}&\mathbf F_{343}\\ \hline
 C_{P,1},\ C_{P,2},\ C_{q,2}&5&29&392\\
 C_{q,1}&7&37&304\\
 E_*&9&63&324
\end{array}
$$
The small standard-library verification genericrank.py constructs these fields directly and checks the resulting characteristic polynomials by Newton identities and the functional equation. In the order of rows the Frobenius characteristic polynomials are
$$
\begin{split}
 L_3(x)&=x^6-3x^5-6x^4+43x^3-42x^2-147x+343,\\
 L_2(x)&=x^4-x^3-6x^2-7x+49,\\
 L_*(x)&=x^2+x+7.
\end{split}
$$
The coefficients of $L_i(1+x)$, ordered by increasing powers, are
$$
       (189,-135,36,9,-6,3,1),\quad
       (36,-18,-3,3,1),\quad (9,3,1).
$$
The first two have Newton slopes $-1/2$ only at three, the last has slope $-1$ only. Thus there is no common eigenvalue. A nonzero homomorphism over the constant field would induce a nonzero Frobenius-equivariant map of rational Tate modules, impossible by these polynomials. This argument even works over constant extensions of degree prime to three, by choosing a place of residue degree prime to three, since the valuations of the differences from one are then unchanged on powering.

This proves the two asserted ranks. In particular on $E_q$ the first Kummer image consists of the torsion line $\langle\alpha\rangle$ alone, since a further rational three-power point lifting a nonzero first-kernel point would contradict the nonzero torsion reading. This excludes $\psi$, proving the assertion about (1) of six.md.

## 3. Applying the projections

The mixed projection $\lambda^3\operatorname{pr}_W$ of six.md requires $(0,\psi)$. When both $m,m_1$ are nonzero, the only three-power torsion on the normalized mixed lattice lies in the first kernel. Indeed a lift through $\lambda$ of a nonzero vector there would be annihilated in the Kummer image by the diagonal first digit $\operatorname{diag}(m,m_1)$, which has no constant kernel vector. By §1 the full first Kummer image is therefore just the span of the two torsion readings. Necessarily $m_1=\pm\psi$, hence $t=\alpha\pm\psi$.

If $m=0$ then $t=-\alpha$ and $m_1=\alpha$. The required first pure projection is $\psi$ on $E_q$, excluded in §2. If $m_1=0$, the same projection would require $\psi$ on the constant $E_*$. But $\psi$ is ramified at $P=0$, where the constant curve and the degree-three isogeny extend with good reduction and étale kernel. Properness and étaleness give unramified Kummer images there.

## 4. The two remaining dependent twists

Take $t=\alpha+\psi$. The other case follows by changing the ordering. The three pure coefficients have classes
$$
                m_1=\psi,\qquad m_+=-\alpha-\psi,\qquad m_-=-\alpha .
$$
All three pure projections are Kummer. The first two are torsion readings. The last asks for $\psi-\alpha$ on $E_{1/q}$, and the line $\psi$ is obtained by the explicit identity at the end of six.md. The normalized mixed projection $(0,\psi)$ is torsion as well.

Pass to the first principal neighbor of notes/h3-branch-neighbor.md §1. In the order $x_2,x_3,Z,E,Y$ the target is
$$
      (\psi+\alpha,\psi-\alpha,0,-\alpha,\psi)
$$
up to common scaling, since the plane has coordinates $(b+c,b-c,0,-c,b)$. The last three form a direct factor whose first digit after the scalar addition is
$$
         D_3=\begin{pmatrix}
              \psi&-\psi&-\alpha\\
              0&\psi-\alpha&-\psi\\
              0&0&\psi
             \end{pmatrix}.
$$
The ternary target differs from $D_3(1,1,1)^t$ by precisely $\alpha Z$. It is not itself a torsion reading. Indeed the last two equations force $Y=E=1$, after which the first requires $\psi(Z-1)=\alpha$. Also $D_3$ has no constant kernel vector, so no higher rational three-power torsion occurs. This factor is isogenous to $E_P\times W_t$, both of rank zero by §§1–2, proving the failure of the neighbor condition. The switch $D\mapsto-D$ interchanges $P,1/P$, preserving the argument.

Finally failure of a fixed first class to be Kummer persists after every finite extension of degree prime to three by restriction and corestriction on its image in the Weil–Châtelet group. This completes the claim.

## 5. What remains in arithmetic

At specializations in number fields the ranks can increase, so the generic calculation does not exclude the two distinguished twists there. For $t=\alpha+\psi$, the neighbor calculation always reduces its ternary projection to the single class $\alpha Z$. A point on $E_P$ with first reading $\alpha$, or a normalized mixed point with readings $(0,\alpha)$ via $e_2=3Y-Z$, suffices for that projection by the respective inclusions of lattices. Either route still leaves the correction layers of notes/h3-mixed-terminal §5. Independent twists using fresh primes are outside the scope of the rank-zero obstruction.
