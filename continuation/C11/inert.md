# C11 · Inert primes and the degree-five signed elliptic case

22 December 2026, provisional. See `result.md` for the sign at three and the rational specialization filter. Here $p\equiv2\pmod3$, $p\ge5$. We use a local graph calculation and give its finite test. No assumption on a Tate–Shafarevich group is used.

## 1. Hypotheses and consequences

Suppose $\Gamma/\mathbf Q$ has genus one, a rational point, and satisfies (signedmodel:rat) with $d=\deg(s)=5$ and with $Y$ defining a geometrically connected unramified cyclic cubic cover. Keep the marked source $E$, its target and $A,B,\Delta_0=A^3-27B$ of `result.md`, scaled there. Since $3\nmid d$, the source cover has a rational point and the Kummer comparison uses no constant twist. Assume $p\mid \Delta_0$.

* If $p\mid A$, **$p=5$ is necessary.** The surviving reduction has $t=-1$, where $t=(1-s^2)/(sZ)$. This does not assert liftability.
* If $p\nmid A$, the two rational residual maps constructed below obey $d_0+e d_1\le5$, $m_0+e m_1\le14$ for their respective $s,t$ degrees, where $e=1$ for $v_p(\Delta_0)$ even and $e=2$ for odd valuation. Both $d_i$ are positive. For $p>5$ a map with $d_i=1$ must have $m_i\ge8$ by the graph calculation below.

The global bound $\deg t\le14$ uses `paper/signeddegrees.tex`, §4. Its estimates $2I_*\le5d$ and $3\deg t=2I_*+4d-2(e_0+h_O)-b'$ apply without positive branch count whenever $t$ is nonconstant. The separate estimate $b'\ge6n$ gives no improvement here. The degree is even by the negative-real-fibre argument in `notes/fano-signed-bisections.md`. Alternatively its norm identity gives the same parity. A rational constant $t$ either gives a curve of genus at least two or the split $t=1$, as in `paper/signedbidegree.tex`.

## 2. Residue maps

Work over the unramified quadratic extension $K=\mathbf Q_p(\lambda)$, normalized by $v(p)=1$, with residue field $k=\mathbf F_{p^2}$. Write the target in the shifted coordinates of `result.md`
$$
 X'=x+A^2/3,\qquad L'=\lambda(AX'/2-\Delta_0/18),\qquad
 y^2=X'^3+L'^2,\qquad F=y+L'.
$$
Thus $Y=Fg^3$ after choosing the generator, and $F\overline F=X'^3$. Conjugation here is the automorphism of constants sending $\lambda$ to $-\lambda$.

We use valuations on $K(\Gamma)$ invariant under this conjugation, with residue field $k(h)$, value group $\frac1e\mathbf Z$, and the following property. The valuation of $F$ can be removed by a cube, after which its residue has just two orders nonzero modulo three on the geometric $h$-line. We call these two points marked.

**The case $p\mid A$.** Put $n=v_p(\Delta_0)=v_p(B)\in\{1,2\}$. Take $y/p^n$ Gauss, with residue $h$. The cubic in $X'$ gives $v(X')=2n/3$, because the other terms are above its Newton segment, using $v(A)>n/3$. The powers $1,X',X'^2$ have distinct valuation cosets, so $e=3$, and the residue field is unchanged. Put $l=\overline{-\lambda\Delta_0/(18p^n)}$ in the residue field. Then $X'^3/p^{2n}$ reduces to $h^2-l^2$ and $F/(p^n/X')^3$ reduces to $(h+l)^2(h-l)$.

**The case $p\nmid A$.** Put $n=v_p(\Delta_0)>0$. First take the identity component of the nodal reduction with parameter $h=y/X'$ in the residue field. This valuation has $e=1$ and $F$ reduces to
$$
             (h-\lambda A/2)(h+\lambda A/2)^2.
$$
Indeed $X'=h^2+3A^2/4$ residually, giving a simple nonzero root after dividing the equation by $X'^2$ with parameter $y/X'$ Gauss.

For a second valuation take $F$ Gauss of value $3n/2$ and set $a_0=\Delta_0/(9A)$. The equation
$$
                X'=a_0+(F^2-X'^3)/(\lambda A F)
$$
has a unique solution near $a_0$ with $v(X'-a_0)\ge3n/2$. Indeed its right side preserves that ball and contracts by at least $n/2$ in valuation. This constructs a valuation in the completed Gauss field without further value or residue extension. If $n$ is even, $e=1$ and $h$ is the residue of $F/p^{3n/2}$. If $n$ is odd, $e=2$ and $h$ is the residue of $F^2/p^{3n}$. In either case the Gauss residue field is $k(h)$ by comparing monomial values. Conjugation replaces $F$ by $X'^3/F$, so acts on $h$ by nonzero constant times inversion and preserves this valuation by uniqueness on the indicated ball. The cube-adjusted residue class is $h$ for even $n$ and $h^{-1}$ for odd $n$, using $F/(F/p^n)^3$ in the latter case. This second valuation differs from the identity valuation since $v(X')=n$.

**Passage to the signed model.** At each valuation above $s$ has nonconstant residue. To check this, if $s$ had a pole, the pole calculation of `paper/signeddegrees.tex`, branch locations, would make the reduced class of $Y$ a cube. Explicitly use $X/s^4=(Z/s)^3$, $Y/s^6$. For a unit $X/s^4$ the limiting two roots are cubes over an extension of degree at most two by taking two numbers of sum one and product $-X/s^4$. In all the valuation arguments, when the product of the roots has positive valuation and the trace is a unit cube in reduction, one root reduces to that cube, and the norm determines the other class. For negative valuation of the product with trace of valuation at least a third that of the product, the two root valuations coincide. Each is divisible by three in the value group, and after clearing cubes its leading term squared is a cube, so its class is trivial. These arguments work in residue characteristic $p\ge5$.

If $s$ had constant finite residue $s_0$, then $s_0^p=-s_0$ by conjugation. In particular $s_0^6\ne1$, since a sixth root has $p$-power its inverse and cannot have square $-1$. Now $D=1-s^2$ is a unit. The same valuation arguments exclude $X$ of nonzero valuation, so both $X$ and $Y$ are units. Their residues would give a rational map from the residue line to the smooth elliptic curve at $s_0$, hence a constant map (remove inseparability first). This contradicts the two marked orders of $Y$. Thus $s$ is a unit with nonconstant residue. Again $D$ is a unit, and the same argument gives $X,Y,Z,t$ all units. We obtain the signed equations over $k(h)$, with $s$ and $Z$ negated, $Y$ exchanged with the other root and $t$ fixed under conjugation. The two marked points must have $s=\pm1$ with $Z/D$ a unit and $t^3=9$, by the characteristic-zero branch-location proof, which uses only valuations and division by units at $p\ge5$. They are conjugate in the constructions above (at the middle valuation $0$ and $\infty$ are interchanged), so their signs are opposite.

Write $d_i,m_i$ for the respective residual degrees, with zero allowed for a constant $t$. By the fundamental inequality for valuations, the sum of $e_i d_i$ over the displayed valuations is at most $d$, and the sum of $e_i m_i$ is at most $\deg(t)$. In fact for a nonconstant residue the restriction to the parameter field is its usual Gauss valuation and the residual extension degree is the map degree, including possible inseparability. In particular $p\mid A$ forces $d_i=1$, $m_i\le4$.

## 3. A graph lemma

Suppose one of these maps has $d_i=1$ and $m=m_i$. Write $r=1/s$ on the rational residue line. Then $t\in\mathbf F_p(r)$ is even, and $m=2b$. If $b\le3$, the only possibility is $p=5$, $b=0$, $t=-1$.

First, for the elliptic quotient
$$
    Y^2-3(s^2+2)XY+D^3 Y=X^3
$$
write $P=(0,0)$ and let $Q(s)$ be our section. Over the algebraic closure of the constants all rational points over the parameter field in $s^2$ are generated by $P$. To see this, replace $X,Y$ by $D^2 x_1,D^3 y_1$ and use the parameter $k_1=3(s^2+2)/D$. The affine total space where $x_1y_1\ne0$ is the two-dimensional torus with $k_1=(y_1^2+y_1-x_1^3)/(x_1 y_1)$. Its generic fibre there has factorial coordinate ring by localization, so the projective fibre has its divisor class group generated by the omitted $O,P,-P$. The tangent at $P$ proves $3P=0$. Hence $Q(-s)=-Q(s)+jP$. Adding $P$ to a point $(X,Y)$ changes its abscissa to $-D^3Y/X^2$ by the chord rule. Adding $-P$ uses the opposite ordinate. Since $X(s)/s$ and $X(-s)/(-s)$ are cubes but $Y$ is not, necessarily $j=0$. Thus $X$ is even, and $Z$ odd since the involution squares to one. In particular $t$ is even. The signed conjugation sends $s$ to $-s$ and $Q$ to its inverse, so all these section coefficients in variable $s$ lie in $\mathbf F_p$.

Set $R=1-r^2$ and $\beta=-t^3Y/D^3$ with $\beta'=\beta(-r)$. Then
$$
 \beta+\beta'=t^3-3-6r^2,\qquad \beta\beta'=R^3/t^3 .
$$
Write $t=P_0/Q_0$ in lowest terms with $Q_0$ monic. At $r=\pm1$ the value is finite and nonzero. At any finite zero of $t$, the trace is regular and both $\beta,\beta'$ have the same pole order by their product. Hence $P_0=C^2$ over the algebraic closure. The expressions $C^3 Q_0^3\beta,C^3 Q_0^3\beta'$ are polynomials, with sum and product
$$
 C^9-(3+6r^2)C^3Q_0^3,\qquad R^3 Q_0^9.
$$
At each root of $Q_0$ their sum is a unit, so exactly one factor absorbs the corresponding ninth power. At the two marked roots $r=\pm1$, their orders are one and two because they are nonzero modulo three, and exchange at the two roots. Thus after interchanging the expressions if necessary, $Q_0=UV$ with $U,V$ coprime monic, prime to $R$, $U,V\in\mathbf F_p[r]$ because the original factors are polynomials over the prime field up to constants. They are interchanged under $r\mapsto-r$, so $\deg U=\deg V=b$, $V=(-1)^b U(-r)$. If $a=\deg C>b$, the sum has degree $9a>9b+3$, impossible. Otherwise its degree is $3a+2+6b\le9b+2$. Cancelling the highest terms of degree $9b+3$ forces the two multiplicative constants equal, and their product is one. Changing the sign of $C$ if needed gives
$$
 C^9-(3+6r^2)C^3(UV)^3
  =(1-r^2)\big((1+r)U^9+(1-r)V^9\big).                       \tag{G}
$$
It follows that $C^3$, hence $C$, is over $\mathbf F_p$ and $C(-r)=(-1)^b C(r)$. Thus $m=2b$. The denominator $Q_0$ is a unit at zero. For odd $b$ the coefficient of $r$ in (G) forces $9U'(0)=-U(0)$.

## 4. A bound on the prime for a graph

On the regular minimal elliptic surface over $s$ the singular fibres are $I_9,I_9$ at $\pm1$, $I_2$ at infinity, and four $I_1$ elsewhere, as in `paper/signeddegrees.tex`. The equation has discriminant $-243D^9(1+s^2+s^4)$ and the chart at infinity divides $X,Y$ by $s^4,s^6$. These charts are nodal with the stated thicknesses also in the present characteristics. In particular resolving a thickness $l$ inserts the $l-1$ components of $A_{l-1}$. The fundamental line bundle has degree two. For clarity, $ds\wedge dX/(2Y-3(s^2+2)X+D^3)$ is a nowhere-vanishing two-form, including at infinity by the scaling and across the resolved multiplicative fibres by the local model $uv=t$. The relative dualizing bundle is therefore the pullback of $\mathcal O(2)$. Connected fibres and relative duality give $\chi(\mathcal O)=2$. The image of $\Omega^1_{S/\mathbf P^1}$ inside the relative dualizing bundle consists of forms vanishing at the nodes and the map is injective, by $v\,du+u\,dv=0$ at a node. A base polynomial of degree two vanishing at each singular fibre is zero. Hence $H^0(\Omega^1_S)=0$. By Serre duality also $H^2(\Omega^1_S)=0$, and Noether and Riemann–Roch give $c_2=24$, $h^1(\Omega^1_S)=20$.

Consequently the intersection matrix of any 21 divisor classes has determinant zero modulo $p$. Indeed $c_1$ from $d\log$ is a class in $H^1(\Omega^1_S)$ and its cup-product pairing followed by trace is intersection number modulo $p$. For the smooth curves used here this follows directly by representing $c_1(C)$ as the boundary of one in the residue sequence for logarithmic forms along $C$. Pairing with $c_1(L)$ then gives the trace of $c_1(L|_C)$ on the curve, its degree via the residue of a local equation of each point. Linearity deals with all combinations.

Use the 19 classes $O$, a smooth fibre, and components not met by $O$. Their matrix has absolute determinant $9^2\cdot2$, prime to $p$. Take the negative intersection form on the perpendicular projections of two more sections, $Q$ and
$$
  R_0:\quad X=D^3/s^2,\qquad Y=D^3(s+1)^3/s^3 .
$$
On any section $P_0$ its projected square is
$$
  h(P_0)=4+2(P_0\cdot O)-\sum_{I_l} i(l-i)/l,
$$
where $i$ is a component number. This follows by subtracting $O$, adjusting by the fibre, and inverting the negative chain matrices. The pairing subtracts $\min(i,j)(l-\max(i,j))/l$ in a common fibre. In local node parameters $uv=t^l$ the two orders give the numbers $i,l-i$ when passing through the node, which follows by successive blowups.

Here $h(R_0)=3/2$. This section meets $O$ once over $s=0$, has component distance three at both $I_9$ and meets the nonidentity component at $I_2$. For $Q$, at $s=\pm1$ the critical abscissa of the completed-square cubic is $D^3/(3(s^2+2))+O(D^6)$, with ratio to $D^3$ tending to $1/9$. For $R_0$ the abscissa has ratio tending to one. For $Q$ the abscissa has ratio tending to $1/9$, so both node parameters have order at least four and the component distance is four. Indeed after shifting to the critical abscissa the quadratic term is a unit and the critical value has order nine, giving the two local factors. At infinity write $j\in\{0,1\}$ for its component. For odd $b$ necessarily $j=0$ since $C(0)=0$ gives a pole of $X/s^4$. Finally $Q\cdot O=1+3b$. Each zero of $C$ contributes three times its multiplicity by $X=D^3/(s^2t^3)$, including $r=0$ using $X/s^4$. At $s=0$ the contribution is $1+3(b-a)$ and there are no others. Thus
$$
          h(Q)=6b+14/9-j/2 .
$$
Write $k_1=6\langle R_0,Q\rangle\in\mathbf Z$. Its parity is $j$. It is nonzero modulo three because at the two $I_9$ fibres the relative component choices for the two sections agree under $s\mapsto-s$, which negates both. The two contributions are therefore both $4/3$ or both $5/3$.

By the 21-class determinant test, and by the Hodge index theorem for positivity of the projected form,
$$
     N=36\big(h(R_0)h(Q)-\langle R_0,Q\rangle^2\big)
       =324b+84-27j-k_1^2 >0,\qquad p\mid N .                   \tag{H}
$$
Zero is impossible even modulo nine since $324b+84-27j\equiv3\pmod9$. This bounds the candidate primes without using a classification of supersingular surfaces.

## 5. Exact checks

The script `height.py` factors the integers (H) for $0\le k_1<\sqrt{324b+84-27j}$ with the stated parity and congruence constraints. The candidate lists for $b=0,1,2,3$ are respectively
$$
 \{5,17\},\quad\{11,53,101\},\quad
 \{5,11,17,41,83,167,179\},\quad
 \{5,11,17,41,239,263\}.
$$
The script `graph_height.py` uses ordinary polynomial arithmetic modulo $p$. It enumerates every monic $U$ of degree $b$ subject only to the coefficient condition for odd $b$. Given $U$ and $V=(-1)^bU(-r)$, the degree of the right side of (G) specifies $a$. If admissible, the top coefficient on the left is $-6C_a^3$. This determines $C_a$ uniquely, since cubing is bijective on the prime field. Descending to the coefficient indexed $j$ below the top, the new unknown $C_{a-j}$ has coefficient $-18C_a^2$, invertible. The wrong-parity coefficients are simply set to zero. The script checks (G) exactly and imposes the coprimalities. The sole survivor is
$$
             p=5,\quad b=0,\quad C=3,\quad U=V=1.
$$
The complete transcript is `graph_height.txt`. An earlier independent check `graph.c` over the quadratic field, without evenness, agrees where the ranges overlap, as recorded in `graph.txt`. This proves the graph lemma and the additive conclusion for degree five.

The mixed-characteristic argument uses only the geometric branch places of the reduced Kummer representative. The original global cover remains unramified. This distinction is essential.

## 6. Extending the graph test to $b=4$

This also has no survivors. Write
$$
 U=r^4+xr^3+yr^2+zr+w,\qquad V=U(-r),\qquad C=a r^4+c r^2+d .
$$
Here $w\ne0$, and $a$ is now the leading slot, allowed to vanish. Put $\delta=d/w$. Evaluation of (G) at zero gives $\delta^9-3\delta^3=2$, so $\delta^3=-1$ or $2$. The first corresponds to $j=1$ and the second to $j=0$, since $t(0)^3=\delta^6$ and the node at infinity has scaled abscissa $-1$. The prime lists from (H) are
$$
 j=0:\quad 5,11,47,89,149,281,\qquad
 j=1:\quad 11,83.
$$
Comparing the coefficients of $r^{38}$ and $r^{36}$ gives
$$
 9x=3a^3-1,\qquad
 18a^2 c=a^9-9a^3+18a^3x^2+72x^2+168x^3+(6+36x)y+18z.
$$
For $a=0$ the second identity determines $z$ once $y$ is chosen. Use every $w\ne0$ and verify (G) by the preceding method. For $a\ne0$ the value of $c$ is an affine linear function of $y,z$ for fixed $a$. The coefficient of $r^2$ gives the following alternatives.
$$
 \begin{array}{ll}
 j=1:&z/w\in\{2/9,-4/9\},\\
 j=0:&27\delta^2 c w-10w^2-54yw-54z^2-18wz=0 .
 \end{array}
$$
Thus one can enumerate every $a,w$, either taking the two $z$ and all $y$, or taking every $z$ and solving the linear equation in $y$, keeping all $y$ if both sides vanish. As a first filter use $C(1)\ne0$, $C(1)^2=\sqrt[3]{9}\,U(1)V(1)$ and evaluate (G) at $r=2,3,4$. No assumption is needed about whether these test points are poles of $t$, as (G) is polynomial.

Run `cc -std=c11 -O3 graph4.c -o graph4` then `python3 -B graph4.py` in this directory. The first stage implements exactly the preceding reduction. The second uses the full coefficient test of `graph_height.py`, recovering $C$ anew, so also tests every lower-degree case $a=0$. See `graph4.txt` for the counts. In particular at $p=281$ the first filter sends 78,680 tuples to full checking. None survives.

## 7. Excluding odd multiplicative exponents above five

**In degree five every inert prime $p>5$ dividing $\Delta_0$ has $p\nmid A$ and $v_p(\Delta_0)$ even.** The first assertion is §2 with the graph lemma. Suppose the valuation were odd. Then the second graph in §2 has $d_1\le2$ and $m_1\le7$, so $d_1=2$ by §§3–5. This forces $d_0=1$ and equality $d_0+2d_1=5$.

We need the first graph to satisfy $b=m_0/2\le4$ to use §6. We show $I_*\ge3b$, where $I_*=I+I_++I_-$ on the characteristic-zero signed model, bounded above by $5d/2$ as in §1. Here are the specialization details.

After a finite extension of the constants, both displayed valuations have explicitly parametrized residue lines away from their two marked points. At the identity use the smooth points of the nodal reduction, including its origin, with the normalization parameter of §2. At the middle use $F/p^{3n/2}$ after adjoining a square root of $p$. Its cube-adjusted parameter $h$ from §2 is the square of this new variable. Over each nonzero finite residue of the new variable the contraction in §2 gives a smooth disc, or equivalently use the implicit equation for $(X'-a_0)/p^{3n/2}$ whose derivative in that variable is a unit. The discs from these two lines are disjoint: $v(X')=n$ on the middle discs while $X'$ on the unmarked identity discs is a unit or near its pole at the origin.

For a meromorphic function of Gauss value zero on one of the two lines, its reduced order in an unmarked direction is the sum of its orders in the corresponding geometric residue disc. This follows in the smooth completed local ring from writing the function as a quotient of two series, cancelling vertical factors and applying Weierstrass preparation to each. In particular every residual zero contributes at least its order of zeros, and likewise for poles. Each of the marked points has reduced $s=\pm1$. Since the degrees of $s$ on the two lines after the extension are $1,4$, the five zeros and the five poles of $s$ are already fully accounted for by their unmarked directions. There can be no extra zero or pole in an unmarked direction where the reduced $s$ is a nonzero finite unit. In the unmarked direction of a pole of reduced $s$ there is no zero of $s$.

On the first line, $r=1/s$ is itself a coordinate. The function $Z/s$ reduces to
$$
                     (r^2-1)UV/C^2.
$$
The $2b$ zeros contributed by $UV$ are finite, away from $0,\pm1$. Hence their discs keep $s$ a unit with $s\ne\pm1$ even in reduction. Each lifted zero of $Z/s$ counts toward $I_++I_-$ with its order, by the smooth local parameters at $Z=0$. The $a=\deg C$ finite zeros of $C$ contribute $2a$ poles of $Z/s$ with multiplicity. This includes $r=0$ if $C(0)=0$, where there are no zeros of $s$ and the scaled chart at infinity uses $Z/s$ itself. Each such lifted pole contributes half its order to $I$, since $O$ is the order-two pole on the hyperelliptic chart. In the remaining unmarked direction $r=\infty$, $s$ has a simple zero and no pole, and the reduced $Z/s$ has pole order $2+2(b-a)$.

For the last disc a pole of $Z/s$ away from the zero of $s$ still contributes half its order to $I$. At the simple zero of $s$, $Z$ is either regular or has a pole of odd order $2j+1$ and the intersection with $O$ is $j$. Indeed the chart after $s=\rho^3$ uses the fibre coordinate $\rho Z$, with a parameter at infinity of order minus half its order, and divides that parameter by $\rho$ on the exceptional chart of `paper/signeddegrees.tex`, §1. If $Z$ has a pole of order $k$, the order upstairs of this divided parameter is $(3k-1)/2-1=3(k-1)/2$. A regular $Z$ contributes at most a simple pole of $Z/s$. Thus the pole order of $Z/s$ at that zero is always at most twice its contribution to $I$ plus two. The last disc therefore contributes at least $b-a$ to $I$. Together $I_*\ge2b+a+(b-a)=3b$. This proves $b\le4$ and contradicts the graph calculation. The degree exhaustion was needed to prevent cancellation by extra zeros of $s$ in these discs.

For the pole count at $r=0$ when a pole of reduced $s$ is present, one can use the integral local ring argument as follows. The reciprocal $1/s$ has a zero and no pole in that disc, hence is regular and in the maximal ideal at its centre after removal of vertical factors. Thus throughout the disc $s$ stays near infinity, as required by the scaled chart. The same argument with a unit applies at each finite nonzero unmarked centre.

## 8. A uniform bound in arbitrary degree

Under the same hypotheses except for arbitrary positive $d=\deg s$, every prime $p\ge5$, $p\equiv2\pmod3$, dividing $\Delta_0$ satisfies
$$
             p\le\frac{189}{8}d^2 .                            \tag{U}
$$
In the case $p\mid A$ or $v_p(\Delta_0)$ odd, the factor $189/8$ can be replaced by $21/2$. This does not require a rational point on the source cover, only one on $\Gamma$. Indeed the twist $\alpha$ of `result.md` has trivial inertia at an inert $p$ (a cyclic cubic is necessarily unramified there). Over $K$, its Kummer representative has valuation divisible by three, so it does not change the geometric branch places in §2.

It suffices to prove the bounds with $p>d$, so all the maps from the residue lines to the $s$-line are separable. Let $P$ denote the signed elliptic quotient point on
$$
       \mathfrak E:\quad Y^2-3(s^2+2)XY+D^3Y=X^3,
$$
over the function field of $\Gamma$. Write $P_i$ for the respective points over $k(h)$ on the residue lines of §2. Use the negative projected intersection form on each base after minimal resolution, and write $h(P)$ or $h(P_i)$ for its square as in §4.

### Trace and the determinant

Over the algebraic closure of the residue constants take $Q_i=\operatorname{Tr}_{k(h)/k(s)}P_i$; this notation means the group sum of the $d_i$ conjugates. Its Kummer class on the $s$-line is nonzero at both $s=1,-1$. In fact the class given by $Y$ on $\mathfrak E$ is the evaluation homomorphism for $3[(0,0)]-3[O]$, as in `paper/signeddegrees.tex`. It commutes with trace and norm, directly by multiplying the evaluations over the conjugates on degree-zero divisors and using Weil reciprocity. The orders of the norm modulo three are the sums of the orders over each geometric fibre. Exactly one marked point occurs above each sign, by §2.

Translate $Q_i$ by a multiple of $(0,0)$ so that its image under $s\mapsto-s$ is its inverse. This is possible by the factorial open in §3 and does not change its height or Kummer class. At an $I_9$ fibre, a nonzero order of $Y$ modulo three requires component distance $1,2$ or $4$. Indeed if $v(X)=1,2$, the abscissa shifted by the critical point has that order. For $v(X)=3$ the trace must cancel in its leading term, giving distance four as in §4. All other cases give orders divisible by three. The two distances are equal by the involution. Thus for $r_0\in\{8,14,20\}$, $j\in\{0,1\}$ and integer $I=Q_i\cdot O\ge0$,
$$
   D_i=54h(Q_i)=216+108I-12r_0-27j,\qquad
   N_i=D_i-k_i^2>0,\quad p\mid N_i,\quad k_i=6\langle Q_i,R_0\rangle .
$$
Here $k_i$ is integral, $k_i\equiv j\pmod2$, $3\nmid k_i$, by the same paired components as in §4. For distance one the possible paired contributions at the two $I_9$ are both $1/3$ or both $2/3$, and for distance two both $2/3$ or both $4/3$. The determinant argument works verbatim, since $D_i\equiv3\pmod9$ for all three choices of $r_0$. Moreover $4\mid N_i$ by the parity. In particular
$$
                  4p\le54h(Q_i)\le54d_i h(P_i).               \tag{T}
$$
For the last step pass to a common Galois extension and use Cauchy–Schwarz on the $d_i$ conjugate vectors. The height scales by the field extension degree. These height properties also follow directly from projection: addition is linear on the quotient by vertical divisors and $O$ by divisor restriction to the generic fibre. The degree of the rational function $X([n]P)$ differs from $n^2 h(P)$ by a bounded quantity independent of $n$. Indeed $2([n]P\cdot O)$ counts the poles of the minimal abscissa with multiplicity, the change at infinity costs at most $4d$, and the component contributions are bounded on a fixed surface. The same proof works after base change, using $4\deg s$ instead of four in the square formula of §4.

### Specialization and the global height

One has
$$
                     \sum_i e_i h(P_i)\le h(P)\le7d .          \tag{S}
$$
For the first inequality apply the fundamental inequality for valuations to $X([n]P)$: whenever the reduced function $X([n]P_i)$ is nonconstant the restriction to the field of that function is Gauss. These reductions commute with multiplication by $n$ by good reduction at the generic residue parameter, and $P_i$ is nontorsion by (T). Divide degrees by $n^2$ and pass to the limit.

Here are details for the upper bound which uses the characteristic-zero tangency bound in `paper/signeddegrees.tex`, §4. In its notation let $I,I_*,e_0,h_O,b'$ denote intersections on the regular genus-four model. On the elliptic quotient write $I_{\rm ell}=P\cdot O_{\rm ell}$ after base change. Then $2I_{\rm ell}\le6I+2h_O$. Away from $s=0$ use $X=sZ^3$ and the scaled coordinates at infinity. At $s=0$, let the lowercase component symbols denote local orders there and $h_+,h_-$ those of $H_+,H_-$. From the signed divisor of $Z$ and $v(s)=3e_0+h_O+h_++h_-$ one obtains
$$
 -v(X)=6I+2h_O-h_+-h_- -3(I_++I_-),
$$
with all intersections local, proving the upper bound after taking positive parts. At each place over $s=\pm1$, put $l=v(D)$ and $z=v(Z)$. Its contribution to $b'$ is $z_0=\min(l,\max(0,z))$ by the join charts. The component correction in the elliptic height is at least $2z_0$: for $0<z<l$ the distance to the identity component is $3z$, giving $3z-z^2/l$, and for $z\ge l$ the distance is at least $3l$, giving at least $2l$. Thus
$$
 h(P)\le4d+6I+2h_O-2b'=2I_*+2d-2e_0\le7d .
$$
Combining (S) and (T) and applying Cauchy–Schwarz again gives
$$
 7d\ \ge\ \frac{2p}{27}\sum_i\frac{e_i}{d_i}
        \ \ge\ \frac{2p}{27}\frac{(\sum_i e_i)^2}{d}.
$$
The sum of the displayed indices is three in the additive or odd case, and two in the even multiplicative case. This proves (U). No estimate of the heights of the coefficients of the original signed curve was used.

### Degree-five finite refinement

For $d=5$, (S) improves to $h(P)\le34$ by integrality of $I_*$. For the residual points we have
$$
 h(P_i)\le 2d_i+3m_i-4/9 .
$$
Here the pole order of the minimal abscissa from $X=D^3/(s^2t^3)$ is at most $2\deg(s)+3\deg(t)$ in total. At an $I_{9l}$ over $s=\pm1$, subtract at least $2l$ between savings in this pole bound and component corrections. Indeed for $v(t)\le0$ the correction is at least $2l$; for $v(t)>0$, putting $z=\max(0,l-v(t))$ gives the saving $3(l-z)$ and correction at least $2z$. At either marked point the component distance is at least $3l+1$ by the critical abscissa, improving $2l$ to at least $2l+2/9$.

Each $m_i$ is even. In the residue field the nontrivial conjugation $\tau$ on the constants satisfies $\tau(t)=t$. The class $t$ is a norm: from §3, with $r=1/s$, the formula $\beta\tau(\beta)=R^3/t^3$ and $R=(1+r)(1-r)$ show that $t=N((1+r)^3/(t\beta))$. At any point fixed under this semilinear action its order is even, and the other points are paired, giving even total degree. For $p>5$ one has $m_i>0$. Otherwise $t^3=9$ by the marked points, and $\beta=R(3\pm\sqrt{80+r^2}/3)$. This gives a map to the smooth conic with parameter $r$ and $\sqrt{80+r^2}$, of degree $d_i/2\le2$. On the conic both points over each of $r=\pm1$ have orders of $\beta$ equal to one or two. They survive as at least four marked points, a contradiction.

The first run of `bound.py`, logged in `bound.txt`, allows all $d_0+d_1\le5$, positive even $m_0+m_1\le14$. It tests $D_i\le54d_i(2d_i+3m_i-4/9)$, $D_0/d_0+D_1/d_1\le54\cdot34$, and the congruences above. For $d_i=1$ it uses (H) with $b=m_i/2$, excluding $b\le4$ by the graph test. The pair of degrees $1,4$ also drops out by the same exhausted-degree argument as §7: both valuations now have index one and the degree-one graph is again on a line with smooth unmarked discs. Its bound $I_*\ge3b$ is unchanged. The second run includes extra optional matching tests on the traces when the full degree is exhausted; its final prime list agrees, so these extra tests are unnecessary for the stated result.

The first run retains exactly the 50 inert primes $11\le p\le521$. Any remaining degree-one map would have $m=10$, $p\in\{17,23,29,41\}$. This follows by inspecting the same pair test for $d_i=1$, or the `allowed` function with its last argument set to false. The direct computation `cc -std=c11 -O3 graph5.c -o graph5` and running `./graph5` excludes these cases too. It takes every monic quintic $U$ with constant term $-9U'(0)$, drops the ones with roots at $0,1,-1$, and uses the exact recursion (G). See `graph5.txt`. Thus the only possible residual degree pairs, up to order, are $(2,2)$ and $(2,3)$. This leaves a residual classification problem; the list of primes is a necessary condition, not a list of actual curves.
