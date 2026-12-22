# A common-section obstruction for the five-output scalar

Use the ground and ordering fields $k,K$ of quadratic.md, with the two signs independent, and put $F=K(\mu_3)$. Extend the ordering involution $\iota$ by fixing $\mu_3$. Let $b\in K^\times$ with $b/\bar b\notin K^{\times3}$, and $c\in k^\times$. The curves considered here have equation $E_a:y(y+a)=x^3$. In the level-nine application $b=qP$, $c=1/q$, and the distinguished first reading has ordering sign minus. This note concerns sections over a function field; ranks may increase at an arithmetic specialization.

## 1. Any one quadratic pair

Suppose a scalar $T\in k(\mathbf P^1)^\times$ has all its branch points (valuations prime to three) defined over $K$, with at most one pair exchanged by $\iota$. If $E_{bT}$ has a nontorsion section over $F(\mathbf P^1)$, the **anti-invariant** part of $E_{cT}(F(\mathbf P^1))$ under $\iota$ has rank zero. In particular this rules out an independent generic point on the distinguished signed curve with the five-output branch pattern, even if its first label were allowed to be different from $\psi$.

Here are details. Choose a coordinate $z$ with infinity away from the branches. Set $\epsilon_i=\operatorname{ord}_i(T)\bmod3$. For a nontorsion section of $E_{aT}$ write
$$
             h_i=\epsilon_i^{-1}\operatorname{ord}_i(y)\bmod3.
$$
Outside the branches $\operatorname{ord}(y)$ is divisible by three. At a branch $i$, the residue of $y/(aT)^{h_i}$ after cancelling a cube power of the parameter is a cube in $F^\times$. Indeed write $s=y/(aT)$. Then $s(s+1)=x^3/(aT)^2$. When $s$ reduces to zero, $-1$, or infinity the labels are $2,1,0$, respectively. In the first case use $y/(aT)^2=(x/(aT))^3/(1+s)$; in the third use $y^2(1+1/s)=x^3$. This is the branch test of C19/arrangements.md §1.

As in that test, a nontorsion section can be chosen with nonconstant label. In fact if the label is constant then $y/(aT)^{h}$ is a cube times a constant by factorization. The constant is a cube by evaluation at any branch. The ordinary first descent by $y$ permits subtraction of first-kernel torsion and division by $\lambda=\zeta-\zeta^2$. Over the cyclic curve $w^3=T$ the resulting sections give nonconstant maps to the constant elliptic curve, whose positive degrees would divide by three at each successive division. A constant map would have deck-fixed image and correspond to torsion.

For the anti-invariant section the same argument works **within the anti-invariant subgroup**. Its conjugate ordinate is $-y-cT$, so the label satisfies $h_{\bar i}=-h_i$, using $y(y+cT)=x^3$. A constant label is therefore zero. No torsion subtraction is needed. If $\lambda Q=P$ and $\iota P=-P$, the section $Q+\iota Q$ belongs to the first kernel, which is fixed by $\iota$. Choose a point $R$ in that kernel with $2R=Q+\iota Q$. Then $Q-R$ is an anti-invariant division point, since $\iota$ fixes $\lambda$.

Choose a nonconstant label $h$ for the section of $E_{bT}$, with conjugate $\bar h$. The rows $1,h,\bar h$ are independent, as in C19/arrangements.md §1. For a direct check, a relation $\bar h=A h+B$ with $A\ne0$ makes the class of $\bar y/(y^A T^B)$ constant. Its value at each branch is $\bar b^{Ah_i+B} b^{-Ah_i}$, contradicting the noncube ratio and nonconstancy. Thus $h-\bar h\ne0$, and with just one conjugate pair this spans the whole anti-invariant label space.

Now suppose there were a nontorsion anti-invariant section of $E_{cT}$, and let its ordinate after the divisions above be $y_1$. Choose $e\in\{1,-1\}$ so that the labels of $y_1^e$ are $h-\bar h$. Then
$$
              y_1^e\bar y/y
$$
has cube divisor and hence constant class. Its value in cube classes at branch $i$ is
$$
                    (c/b)^{h_i}(\bar b/c)^{\bar h_i}.
$$
Since $1,h,\bar h$ are independent, both constants $c/b,\bar b/c$ must be cubes. For example subtract the value of one branch from all others in additive notation, and use two independent difference vectors. This contradicts the noncube assumption, proving the claim.

The same proof in any dimension works for collections of branch hyperplanes over $K$ with just one conjugate pair, since a hyperplane has constant field $F$, and one can use a generic line in the degree argument. With more pairs the proof gives an independence test. The anti-invariant label directions used by a section of $E_{cT}$ and the antisymmetrized section of $E_{bT}$ cannot coincide.

## 2. The precise ordinary conic has only its two ordered elliptic directions

For the scalar of quadratic.md write $z=a/d$, so
$$
           T=(z^2-1)(z^2-D^2)/(16z^2),\qquad D^2=12u^3-3.
$$
Assume the rational residual hypotheses, in particular $1-4u^3>0$ is a nonsquare and a square at three. Assume also that the independent classes $\alpha=[q],\psi=[P]$ stay independent over $F$, as for the prime-to-three ground fields of the construction. Then every nonzero rational homomorphism up to isogeny from the Jacobian of $w^3=T$ to a cubic twist of a $j=0$ elliptic curve over $F$ comes from the two known ordered elliptic factors. In particular
$$
                  \operatorname{rank} E_{T/q}(F(z))=0.
$$
This statement also excludes the invariant eigenspace.

Indeed the smooth cyclic curve has genus four by its six simple branches modulo three. The group generated by $z\mapsto-z$ and $z\mapsto D/z$, both fixing $w$, is a four-group with fixed field $F(w)$. The three involution quotients therefore give a Jacobian decomposition up to isogeny. One can check this by pullback on regular differentials, whose invariant part under the whole four-group is zero and whose three nontrivial character spaces are exactly the pullbacks. The involutions $z\mapsto\pm D/z$ give the elliptic quotients
$$
                     (z\pm D/z)^2=16w^3+(1\pm D)^2.
$$
These supply the known two directions, as may also be seen without identifying their constants. The two sections for $E_b,E_{\bar b}$ after untwisting over the cyclic curve give nonconstant maps onto nonisogenous elliptic curves over $F$. Nonisogeny follows because all endomorphisms of the reference $j=0$ curve are defined over $F$ and the relative cubic twist is nontrivial. The same argument excludes maps from these curves to $E_{1/q}$ since $[bq]=2\alpha+\psi$ and $[\bar bq]=2\alpha-\psi$ are nonzero.

For the last involution $z\mapsto-z$, solve for $z^2$ to get the genus-two quotient
$$
                  v^2=(16w^3+(1+D)^2)(16w^3+(1-D)^2).
$$
Over the algebraic closure put $16w^3=(1-D^2)x^3$ by scaling and divide the ordinate by $1-D^2$. The equation becomes
$$
                  y^2=x^6+C x^3+1,\qquad C=q-2.
$$
Its two elliptic quotients use $(x,y)\mapsto(1/x,\pm y/x^3)$. Their product gives the Jacobian up to isogeny since their difference is the hyperelliptic involution. For the plus sign take $U=x+1/x, V=y(x+1)/x^2$, giving
$$
               V^2=(U+2)(U^3-3U+C).
$$
Writing $A=C-2=q-4$, then $X=A/(U+2),Y=AV/(U+2)^2$, gives
$$
                 Y^2=X^3+9X^2-6AX+A^2.
$$
Here $c_4=144(2q+1)$, $\Delta=-432(q-4)^3q$, so
$$
                  j=-6912(2q+1)^3/((q-4)^3q).
$$
The other sign replaces $C$ by $-C$, equivalently $q$ by $4-q$, via $x\mapsto-x$.

There is a prime $p\ge5$ with $v_p(D^2)$ odd. Otherwise the positive nonsquare $1-4u^3$, a square at three, would have to be twice a square, also impossible at three. At this prime either $q=4/(1-D^2)$ or $4-q$ has positive valuation and the other is a unit congruent to four. Both displayed $j$-invariants have negative valuation, since the numerators involve only the residues one and nine and constants with factors two and three. Neither elliptic quotient is geometrically isogenous to a $j=0$ curve. Indeed a chain of prime-degree isogenies starting at an integral $j$ preserves integrality by the monic integral modular polynomial. See [Sutherland, Definition 19.15 and Theorem 19.17](https://math.mit.edu/classes/18.783/2023/LectureNotes19.pdf#page=8) and [Theorem 20.3](https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/771db89d54782bdfab8ae93c2315931e_MIT18_783S21_notes20.pdf#page=2). Hence the two ordered maps exhaust the possible elliptic factors of this isogeny type. This proves the second assertion.

Neither argument excludes specializations with additional arithmetic points. In particular the first minima of five.md already force a marked distinguished point on the successful arithmetic twists under their stated hypotheses. The restriction is on producing that point by one function-field formula.
