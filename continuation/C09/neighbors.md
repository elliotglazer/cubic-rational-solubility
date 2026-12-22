# Isogenous parameters for the rational additive pencil

We work over the sign field $K=\mathbf Q(\zeta)$, using V2--4, A6 and the quotient in E1 of [the elliptic criterion](elliptic-input.tex). Write
\[
 \ell^2=-3,\quad \zeta=(-1+\ell)/2,\quad D=2a(a^2+27),\quad
 \Theta=(a+3\ell)/(a-3\ell),\quad h_0=(a^2-9)/(a^2+27).
\]
Take $a\in\mathbf Q^\times\smallsetminus\{\pm3\}$ in the non-elementary range with $D,\Theta$ independent over $K$. Write
\[
  \omega=(3-a)/(3+a),\quad r_1=(1+a/3)^3,\quad r_2=(1-a/3)^3,
        \qquad c=4r_2/(r_1-r_2)=4\omega^3/(1-\omega^3).
\]
The elliptic quotient of interest is
\[
                   C_c:\quad v^2=u^3+(c-3u)^2,\qquad P=(0,c).
\]

**Transfer.** Let $L/K$ be any finite extension of degree prime to three. Suppose $f:C_c\to C'$ is an $L$-isogeny of degree $N\equiv1\bmod3$, with $j(C')\notin\{0,54000\}$. There exists a parameter $a'\in L$ such that
\[
                     D'\sim D,\qquad \Theta'\sim\Theta,\qquad
                               h_0'\sim h_0 .
\]
Here $\sim$ means equality modulo cubes over $L$. The two genus-two factors $F_T,F'_T$ are isogenous by a deck-compatible map of degree $N^2$, and the two original fivefolds admit a deck-compatible isogeny of degree prime to three. For *every* scalar $T$ their line marks are Kummer simultaneously. These conclusions persist over any further extension of $L$. The quadratic involution need not fix $a'$.

There are such isogenies for every prime $N\equiv1\bmod3$ over extensions of degree at most $N+1$ and prime to three, provided $j(C_c)$ is not an algebraic integer. In particular one may try $N=7$ over a field of degree at most eight over $K$. The construction gives additional arithmetic specializations to test. We also give a limitation on generic multisections.

## Two flex readings

Translate the coordinates on $C'$ to put the flex $P'=f(P)$ over abscissa zero in a Weierstrass model with no linear ordinate term. Its ordinate cannot vanish since it has order three. Triple contact of the tangent writes its equation as
\[
                         v^2=u^3+(b+su)^2.
\]
If $s=0$ then $j=0$, excluded. Rescaling by $-s/3$ gives the form $C_{c'}$ and $P'=(0,c')$. Both $c'$ and $c'+4$ are nonzero by smoothness.

We have $c'\sim c$. In fact the function $v+3u-c$ has divisor $3(P)-3(O)$ and evaluates on $(-P)-(O)$ to $-2c$ up to cubes. Its leading coefficient at $O$ is a cube. Pull the corresponding function on $C'$ back by $f$. The divisor divided by three has class $f^\dagger P'=NP$, so the quotient of this pullback by the $N$th power of the original function is a constant times a cube. Evaluating on $(-P)-(O)$ gives $-2c'\sim(-2c)^N$. This argument can be made after moving the tested divisor. At a zero or pole of order divisible by three, dividing by the corresponding power of a local parameter produces the same class independently of the differential factor.

We likewise have $c'+4\sim c+4$. The explicit quotient by $P$ has equation
\[
 \begin{split}
        U&=u-12c/u+4c^2/u^2,\qquad V=v(1+12c/u^2-8c^2/u^3),\\
        V^2&=U^3+9U^2+54cU+432c-27c^2 .
 \end{split}
\]
Direct substitution verifies the formula. The poles give kernel $\langle P\rangle$. Put $U=-3u_1-12,\ V=\ell^3 v_1$ to obtain $C_{-4-c}$. Its distinguished flex pair generates the dual kernel. Indeed the other three-torsion abscissae satisfy
\[
                u^3+12u^2-12cu+4c^2=0
\]
by the tangent formula, and so have $U=-12$. The induced isogeny on these quotients has degree $N$ and carries the dual kernel isomorphically onto the target dual kernel. Adjust its sign if needed and repeat the first reading with parameters $-4-c,-4-c'$.

Consequently $\omega'^3=c'/(c'+4)$ has a solution $\omega'\in L$. Each of the three choices gives
\[
          a'=3(1-\omega')/(1+\omega'),\qquad
          D'=(3+a')^3(1-\omega'^3)\sim D.
\]
The exceptional case $\omega'=-1$ cannot occur, since this would give $c'=-2$ and $j(C_{-2})=54000$. The same exclusion rules out $a'^2+3=0$ because that too would have $\omega'^3=-1$.

## The quotient of a square and the deck

We use a convenient description of the polarization map of E1. Over a field where $s^3=(r_1-r_2)/T$ is solved, its curve coordinates are
\[
 w=X/s,\qquad H=(z-r_1r_2/z)/(r_1-r_2),\qquad
             H^2=w^6+2(1+c/2)w^3+1 .
\]
Let $p$ be the induced elliptic projection given by $u=cw/(w+1)^2$, $v=cH/(w+1)^3$, and let $\rho$ be multiplication of $w$ by $\zeta$. By E1 the map
\[
                q^\dagger=(p^\dagger,\rho^{-1}p^\dagger):
                       C_c^2\longrightarrow F_T
\]
has degree three. Its kernel is exactly $\langle(P,-P)\rangle$. In fact the preimages of $P$ are the two branch points at $r_1,\infty$, and those of $-P$ are the two at $r_2,0$. Thus $p^\dagger(2P)$ and hence $p^\dagger P$ are fixed by $\rho$. This gives the claimed kernel by its order.

The action of $\rho$ on the two source copies is the same integral matrix for every parameter. It sends the first column to minus the sum of the two columns and the second to the first, using $1+\rho+\rho^2=0$. Changing $s$ by $\zeta$ changes the map by a corresponding deck power. Since $D'\sim D$, we can and do choose the two $s$ values in fixed base-field ratio. Therefore $f\times f$ descends through the two kernels and the common Galois action to an $L$-map $F_T\to F'_T$ of degree $N^2$ commuting with the deck. The argument also applies to split cubic algebras. Use its dual in the direction from the primed model to the unprimed one.

## Normalizing the remaining two classes

Take the signs of V2, and denote by $d,\theta,\tau$ the first letters for $D,\Theta,T$, and by $\mathscr L$ the letter for $h_0$ with its prescribed minus sign. Use the same fixed conventions on the primed pencil. These finite-level identities are available first on the generic rational pencil over $K$ and then on any smooth parameter by restriction at the good fibre as in V3--4. In particular the comparison uses the geometric pencil, with no sign action on the parameter. The first diagonal digits on $F$ are $\tau,\tau+d$ on $t,e$ and are the same on $F'$.

The isogeny on $F$ is a unit at three. Its reduction is diagonal because $d\ne0$. After changing the overall sign write the reduction as $\operatorname{diag}(1,k)$ with $k=\pm1$. Through the next digit its matrix is
\[
             \begin{pmatrix}
              1+\lambda u&\lambda m\\
                \lambda l&k+\lambda v
             \end{pmatrix}+O(\lambda^2).
\]
Both off-diagonal action entries at order two are $-\theta$ as in [the rotation note](rotation.md). Comparing the $e,t$ and $t,e$ entries through this order gives
\[
              -\theta+ld=-k\theta',\qquad
                      -k\theta=md-\theta'.
\]
Thus $\theta'=k\theta+md$ and $l=-km$. Rotating $\omega'$ by a power of $\zeta$ adds any desired multiple of $d$ to $\theta'$. Replacing $a'$ by $-a'$ reverses $\theta'$ and swaps the two branch constants of the genus-two curve, which leaves its equation intact. These operations preserve $D'\sim D$ and the existence of the isogeny of the surface factor. We can therefore arrange $\theta'=\theta$. Independence now forces $k=1$, $l=m=0$ in the resulting matrix.

The third digit of the $t,t$ action gives $\mathscr L'=\mathscr L$. Indeed by V2 this diagonal entry equals the first elliptic action plus $\lambda^3\mathscr L$ through order three. The two actual elliptic actions agree after the cube scaling. Since both off-diagonal terms of the isogeny are now $O(\lambda^2)$ and those of the action are $O(\lambda^2)$, comparing the $t,t$ entries through degree three proves the assertion. Thus the three cube conditions of the transfer hold simultaneously.

## The fivefold map

After this alignment the lattice computation is particularly simple. Identify the first and second elliptics on the two sides by the scalar isomorphisms. Their generators can be matched through $\lambda^2$ by a deck unit and a sign as in V2. On the repeated first copy take the multiplier $1+\lambda u$, on the second elliptic take $1-\lambda v$, using ordinary integer lifts. With the identity on the first elliptic these give a map on the product neighbor, say $P_Y:Y'\to Y$, by using the above surface isogeny on the last factor.

With $h=(e_1+e_2+e)/\lambda$ and $b^*=(t-\beta_1)/\lambda$ the images of the primed generators are
\[
 h'=h+v(e-e_2)+O(\lambda\Lambda_Y),\qquad
             (b^*)'=b^*+u(t-\beta_1)+O(\lambda\Lambda_Y).
\]
They lie in the original lattice. The other three generators do as well. Thus $gP_Y f'$ kills $J'[3]$, and division by $-3$ gives a true isogeny from $J'$ to $J$ as in the rotation note. Its reduction is triangular with diagonal entries one. The degree is therefore prime to three. On the marked generators it sends $b',z'$ to $b,z$ modulo $\lambda$, sends $y'$ to $y$ plus a multiple of $z$, and sends $(b^*)'$ to $b^*$ plus a combination of $b,z$. Consequently the two marks differ just by a multiple of $db$ and a coboundary, since $dz$ and $\theta z$ are coboundaries.

The remaining multiple of $db$ can be removed in the actual map. Replace the multiplier on $\beta_1$ by $1+\lambda u+\lambda^2 u_2$. This leaves all the stated integrality checks unchanged, fixes the reductions of $b',y',z'$, and subtracts $u_2 b$ from the reduction of $(b^*)'$. Thus choose $u_2$ modulo three to identify the marked cohomology classes exactly. The same last adjustment works on the two rotations. Since the isogeny is invertible on three-primary cohomology, genuineness transfers in both directions. Equivalently the images in $H^1(J)[3]$ vanish simultaneously. This proves the stated scalar-by-scalar equivalence.

## Available degrees and a specialization obstruction

Suppose $j(C_c)$ is not integral. Good reduction after a finite extension is preserved by isogenies by the Néron--Ogg--Shafarevich criterion. Equivalently one may use the monic modular polynomial to see that an isogenous elliptic curve cannot have integral $j$. Thus the exceptional cases $j=0,54000$ do not occur. For a prime $N\equiv1\bmod3$ there are $N+1$ subgroups of order $N$. At least one orbit has size prime to three. Over its field of definition take the cyclic quotient. This supplies the required $f$.

For example at $v_3(a)=2$, nonintegrality of $j$ holds without further assumptions. Write $\omega=X/Y$ in lowest terms. Then
\[
       j(C_c)=-27\frac{(9Y^3-X^3)^3(Y^3-X^3)}{X^9Y^3}.
\]
A prime other than three dividing $XY$ occurs in the denominator. At valuation two both $X,Y$ are prime to three and $\omega\ne\pm1$, as required.

For the same valuation, the impossibility of the actual line mark at $T=D^2$ proved in C16, [the rank note](../C16/tangent-rank.md), now applies to every such parameter $a'$ over every extension of degree prime to three. The degree-seven curve for $a'$ has the smooth point $v=0,\ x=-3/a'$, and the scalar there is $D'^2\sim D^2$. Both tangent lines have this scalar at parameter zero, as does their quintic matching curve. In the latter case the two functions $R_1(u),R_2(v)$ have nonzero derivatives at zero. Thus their equality has a smooth germ there, also visible on the normalized model of the cyclic cubic over the ratio $v/u$.

It follows that on none of these parameter curves can a finite multisection of degree prime to three give the actual line mark generically. Indeed first use corestriction to descend its image in $H^1(J)[3]$ over the function field. The original twists have good reduction in the parameter direction at the specified point, and genuineness of the mark specializes by properness and finite étale division torsors. This contradicts the obstruction on the scalar $D^2$. One can equally make the generic comparison on the original model with the neighboring scalar, so there is no need for the parameter curve itself to have a rational form over $\mathbf Q$. This limits generic multisections and leaves isolated specializations open.

## Wild inertia at valuation two

Here take $a=9b$, $b\in\mathbf Q_3^\times$ a unit. Write $K_3=\mathbf Q_3(\zeta)$, $w(3)=1$. Let $P_*$ be any completion over three of the field of definition over $K$ of a subgroup of order prime to three used in the isogeny above. We mean its minimal field of definition. The extra coordinates $c',a'$ and the choices of rotation already lie there. The following dichotomy is useful before any further extension for choosing a point on the new parameter curve.

The absolute ramification index of $P_*$ is two or six. In the first case $w(a')=2$, and $a'/9$ has the same residue as $b$ after the alignment above. In the second case $D$ and $\Theta$ have representatives of depths at least $4/3$ and $7/6$ respectively. Both conditions persist in every further extension. In this last case the valuation statement about $a'$ will be supplied separately by the isogeny argument on the two $j$-invariants.

To prove the dichotomy use
\[
           w(c)=-2,\quad c\sim4/D,\quad
                         D\sim9b ,
\]
the last identity by $2(1+3b^2)\equiv-1\bmod9$. Take $\gamma^3=c$ and on $C_c$ change coordinates by
\[
          u=\gamma^2(\ell U-1),\qquad v=c\sqrt{\ell^3}\,V .
\]
We obtain a good model
\[
 V^2=U^3-(3/\ell)U^2-U+
        \frac{(1-(3/\gamma)(\ell U-1))^2-1}{\ell^3}.
\]
The last term has coefficients of strictly positive order since $w(3/\gamma)=5/3$. Thus the reduction is $V^2=U^3-U$. The inertia subgroup fixing $\gamma$ acts on this model modulo the maximal ideal by the identity or negation, according as it fixes or negates $\sqrt{\ell^3}$. Reduction on torsion of order prime to three is injective by the formal group. Hence this inertia subgroup fixes every subgroup of that torsion. The remaining inertia quotient has order three since $c$ has valuation $-2$. This proves the two possibilities for the ramification index by the inertia orbit on the specified subgroup.

At absolute index two the valuation of $D$ in integral units is $10$, nonzero modulo three. If $w(a')<3/2$ then $w(D')=3w(a')$ is impossible. If $w(a')=3/2$ write $a'=3\ell u$ with $u$ a unit. Then
\[
      D'=(3\ell)^3\,2u(u^2-1),\qquad \Theta'=(u+1)/(u-1).
\]
At most one of $u\pm1$ is a nonunit. The nonzero order of $D'$ modulo three would therefore force nonzero order of $\Theta'$ modulo three, impossible. If $w(a')>3/2$, then $-\Theta'$ has depth $w(a')-3/2$. It represents the same class as $-\Theta$, whose leading depth is $1/2$. No cube over this field can have leading depth $1/2$, so $w(a')=2$. Comparing the first terms in
$-\Theta'=(1-(a'/9)\ell)/(1+(a'/9)\ell)$ gives the residue statement.

At absolute index six the stabilizer inside inertia is exactly the subgroup fixing $\gamma$. Thus adjoining $\gamma$ to $P_*$ is unramified, possibly trivial. More explicitly, over the maximal unramified extension of $K_3$ the fixed-field inclusion supplied by inertia puts $\gamma$ in the compositum of $P_*$ with that extension. The cube class $c$ over $P_*$ is therefore represented by a unit of depth at least $3/2$. To see this directly, the polynomial
\[
             ((1+\ell X)^3-1)/\ell^3-z
\]
reduces to $X^3-X-\bar z$. Choose $\bar z$ of nonzero trace to the prime field. Its root generates the unramified cubic, and the associated unit is $1+\ell^3z$. The classes giving that extension are its two nonzero powers modulo cubes.

It follows that $D\sim4$ up to a unit of depth at least $3/2$. In particular $3$ is represented by a rational unit times such a deep unit, by $D\sim9b$. Thus choose $\xi\in P_*$ with $w(\xi)=1/3$ such that $3/\xi^3$ agrees with a rational unit to depth at least $3/2$. After changing sign it agrees with one to depth at least one. Every rational principal unit $1+3u$ has a representative of depth at least $4/3$, by dividing by $(1+v\xi)^3$ with $v^3\equiv u\bmod3$. This gives the assertion on $D$. For $-\Theta$ write its rational expansion $1+z_1\ell+z_2\ell^2+O(\ell^3)$ and put $\pi=\ell/\xi$. Then $w(\pi)=1/6$ and $\pi^3=-\ell(3/\xi^3)$. Dividing by $(1+v_1\pi+v_2\pi^2)^3$ with $v_1^3\equiv-z_1$ and $v_2^3\equiv z_2\bmod3$ raises the depth to at least $7/6$, as claimed.

In fact $D$ stays nonzero in cube classes here. After an unramified extension we may suppose $\gamma$ present. The compositum of $P_*$ with the maximal unramified extension of $K_3$ is exactly the cubic extension obtained by adjoining $\gamma$, by equality of inertia subgroups. The classes $D,c$ remain independent over that maximal unramified field. Indeed $Dc\sim4$ has nonzero depth-one class at absolute index two, while $D$ has valuation prime to three. The Kummer kernel on adjoining $\gamma$ is just the line of $c$.
