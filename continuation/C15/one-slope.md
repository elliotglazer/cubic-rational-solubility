# A locally soluble parameter with no tame restrictions

This applies [the second pairing](second-pair.md) and the parameter identities of [C09, actual-mark](../C09/actual-mark.md), [actual-general](../C09/actual-general.md), [tangent](../C09/tangent.md), [mixed obstruction](../C09/mixed-obstruction.md). Write $K=\mathbf Q(\zeta)$, $\ell^2=-3$, $\zeta=(-1+\ell)/2$. The terms mark, first reading, $t,e$ coordinates and twist refer to these notes and V2.

**Proposition.** Set
$$
              a=-45/14,\quad \omega=(3-a)/(3+a)=-29,\quad
              H=a^2+27,\quad D=2aH,\quad h_0=(a^2-9)/H.
$$
Let $k/\mathbf Q$ be a number field of degree prime to three without $\zeta$, and $L=k(\zeta)$. Suppose every ramification index over three is prime to three and every place of $k$ over three is nonsplit in $L$. At any good $k$-parameter of the degree-seven tangent curve, the actual V2 mark is not Kummer over $L$. There are no assumptions at tame primes. The nonsplit condition can be replaced, at an individual split place, by $v_3(x)<-3/2$, with $v_3(3)=1$.

This includes all rational parameters, and all tangent parameters over odd-degree fields with a single place over three. In particular every rational specialization in the degree-seven pencil with sufficiently negative order at three giving denominator seven for the root valuations has this obstruction. No condition on the other primes of the specialization is needed.

## Arithmetic of this parameter

One has
$$
 \begin{split}
 H&=27\cdot271/196,\qquad h_0=29/813,\qquad
 D=-329265/1372=(3+a)^3(2\cdot3^2\cdot5\cdot271),\\
 \Theta&=(a+3\ell)/(a-3\ell),\qquad
 3^{90}\equiv(-29)^{90}\equiv1\pmod{271}.
 \end{split}
$$
In particular $D/9$ is not a cube, and $D,\Theta$ are independent over $K$ by the valuations over five and 271. The displayed Hesse surface
$$
 D x_0^3+D^2 y_0^3+U_0^3-h_0 V_0^3+
          \tfrac D4 ((a^2-9)V_0-(a^2+3)U_0)x_0 y_0=0
$$
is smooth and everywhere locally soluble. For smoothness scale the first two variables over an algebraic closure to make the mixed term $XY(A V_0+B U_0)$, with $A=(a^2-9)/4,\ B=-(a^2+3)/4$, and their pure terms $X^3+Y^3$. A singularity must have $XY\ne0$, $X^3=Y^3$. Normalize $X=1,\ Y=\xi\in\mu_3$. The quantities $\xi U_0,\xi V_0$ then have nonzero rational squares and a nontrivial rational linear combination equal to $-3$. Their ratio would be rational, but its square in one order is $H/(a^2+3)$, of odd order at 271.

At two and five $h_0$ is a unit cube. At 271, $D^2/h_0$ is a cube, since its class is that of 3 by substituting $a^2\equiv-27$ after removing $H^3$. At three take $x_0=1,\ y_0=0,\ U_0=-9,\ V_0=9t$. The required cube $t^3=D/(729 h_0)-1/h_0$ is a unit congruent to $-1\bmod9$. At 29 one has $D\equiv216$, a unit cube, so set $y_0=V_0=0$. At every other finite place $D$ has order divisible by three and $h_0$ is a unit. Use the diagonal plane cubic at $x_0=0$ after scaling to unit coefficients. Its smooth reduction has a point by the finite-field genus-one bound, lifting by Hensel. The real assertion follows from odd degree.

## The two comparisons

Use the notation
$$
\begin{gathered}
 A_0=ax+3,\quad A_1=(a+3)x-3(a-1),\quad A_2=(3-a)x-3(a+1),\\
 p=(a^2-9)^3/D^2,\quad p^2v^3=A_0A_1A_2/(x^2-1),\\
 H_a=ax(x^2-9)+27(x^2-1),\quad T\sim D^2a^2 H_a,\quad
 w=(x-1)/(x+1),\quad U=2(x^2-1),\quad W=A_2/(A_1 w).
\end{gathered}
$$
We work on the good open with the same regularized extension at $v=0,\ x=-3/a$ as in C09. Suppose the mark is genuine. All of §§1–2 of [the second pairing](second-pair.md) work without any change. In particular the two global pairings are
$$
        (s,A-A')\ \text{against }(\theta,m)\ \text{on }E(D),\qquad
        (r,B)\ \text{against }(\theta,m+n)\ \text{on }E(T).
$$
Here $m$ comes from $Q_0$ on $E(D)$, $n$ from the tangent point of the same upper $\theta$ on $E(T/D)$, and the two determinants have the same normalization. Write $\mathcal P$ for the tame places with $3\mid v(D)$, $3\nmid v(T)$, and $\mathcal T$ for the places over 29 with $3\mid v(T)$.

At three, $\tau=-d$, $s=0$, $r\in\langle d\rangle$ by the original valuation-two argument. Thus the two respective values are
$$
   -\epsilon\nu\,\operatorname{inv}(\theta\cup\kappa(W)),\qquad
   -\epsilon\,\operatorname{inv}(\theta\cup\kappa(U))                 \tag{2}
$$
by (4) of the second pairing. No estimate on $U$ was needed in that formula. At nonsplit places $r=0$, since it is additive and $d$ has the opposite sign. At a split place with the alternative bound, $w$ is a cube by its depth. In either case both ordinary symbols with $w$ vanish at these places.

We will show that the totals of the two symbols on the right of (2), before their prefactors, coincide. The first total is nonzero by C09.

## The small-parameter primes 2 and 5

Here $v(1-\omega)=v(30)=e$, the absolute ramification index. Both $D$ and $1-\omega$ represent the class of the rational prime up to powers, and in fact
$$
                D\sim1-\omega,\qquad \Theta\sim1,
$$
since $D=(3+a)^3(1-\omega^3)$, $1+\omega+\omega^2$ reduces to 3, and all rational units are cubes at two and five. Choose $u^3=\Theta$ with $u$ reducing to $-1$. The elliptic first condition gives $r$ orthogonal to $D,T$ since both are genuine on $E(T)$, and $s$ likewise. If $D$ is ramified the two elliptic lines force $s=0$ when they differ. In the remaining case $T\sim D^2$, the two-unit-root surface argument in C09 forces $s=0$ too.

We give a direct check that both Weil invariants and both ordinary symbols of $w$ vanish here. The ratio
$$
       G(u)=\frac{\zeta u+\zeta^2}{\zeta^2 u+\zeta}
$$
reads $m$ up to fixed sign and a multiple of $d$ by the ordered division calculation in C09. It is a cube here. The corresponding ratio for $n$ is $G(u\rho)$ up to sign and the line of $T/D$, where $\rho=(x-\ell)/(x+\ell)$. Indeed in the Cardano formula use $P=-\overline\Lambda,Q=-\Lambda$ in place of $a+3\ell,a-3\ell$. The scalar equals $PQ(P+Q)$, the point $(-PQ,-P^2Q)$ is the chosen tangent point up to sign, and $P/Q=\Theta\rho^3$. Either orientation suffices at these two primes.

Put $\alpha=\zeta^2u+\zeta,\ \beta=\zeta u+\zeta^2,\ \gamma=u+1$. Then $\alpha,\beta$ are units opposite in residue, $v(\gamma)=e$, and
$$
 \begin{split}
 G(u\rho)&=\frac{\alpha+\gamma w}{\gamma+\beta w},\\
 T/D&\sim (\beta+\alpha w)(\alpha+\gamma w)(\gamma+\beta w).
 \end{split}                                                       \tag{3}
$$
The second identity follows by factoring $2H_a=(a-3\ell)((x+\ell)^3+\Theta(x-\ell)^3)$, using $D=\Theta(1+\Theta)(a-3\ell)^3$, $2a=(1+\Theta)(a-3\ell)$. The rotation of $x$ sends $w$ to $(w-1)/w$, preserves $T,U$ modulo cubes, and multiplies $\rho$ by a third root of unity. This changes $G(u\rho)$ only by a power of $T/D$, by the product of the three factors. The value of $w$ changes by the class of $U$.

If $w,1-w$ are units, all factors in (3) are units. The parameter formula
$$
 p^2v^3=(a+3)^3\,
 \frac{(1-\omega w)(\omega+(1-\omega)w)(w-1+\omega)}{w(1-w)}
$$
implies $3\mid v(D)$ in this case, so $T,D$ and both first elliptic readings are unramified. Otherwise rotate so $j=v(w)>0$. Now $U\sim w$, and (3) shows that $G(u\rho)\sim (T/D)^{-1}$, since $(\alpha+\gamma w)^2(\beta+\alpha w)$ reduces to a cube. This makes the second Weil invariant zero. The first is zero by good reduction when $D,T$ are unramified, by $s=0$ for ramified $D$, and by $m=0$ when $d=0$. A nontrivial unramified $D$ forces unramified $T$ by $D\in K(T)$.

For the ordinary symbols note $W\sim D^2$ in this disc by the parameter formula. If $j<e$, $T/D\sim w$ in (3). If $j>e$, $W\sim -(1-\omega)/w$ gives $w\in\langle D\rangle$ modulo cubes. When $j=e$ and $D$ is ramified, $W\sim D^2$ forces cancellation in $w-1+\omega$, so $w\sim1-\omega\sim D$. When $j=e$ and $D$ is unramified, $w$ is unramified as well. If $T/D$ is ramified, (3) then forces $w\sim-\gamma/\beta$. This last class is rational locally since $\gamma=u+1=(1+\Theta)/(u^2-u+1)$ and $\beta$ reduces to $-\ell$. At five the leading ratio of $-\gamma/\beta$ to $1-\omega$ is $1/9$, and at two it is a unit reducing to one. Thus $w\sim D$ also in this case. This proves the two ordinary vanishings, including before rotation since $U\sim w$ after rotation.

## The prime 271

Here both $3$ and $\omega$ are cubes. When $3\nmid v(D)$, the usual six distinct residues force $x$ close to a pole or a zero, $T\sim D^2$, and $s=0,\ r\in\langle d\rangle$. The two Weil invariants vanish as in the second pairing, using torsion reversal. Also $w,U,W$ all belong to $\langle D\rangle$ as classes. At the zero $x=-3/a$ these are $1/\omega,\ -D h_0/a^3,\ \omega$ respectively and $h_0\sim D^2$. At infinity their classes are $1,\ D\cdot(-D h_0/a^3),\ \omega$ by the leading terms and the parameter equation. The rotations preserve the assertion. Since $\theta$ lies on the same line as $d$, all required ordinary symbols vanish.

If $3\mid v(D)$, then $d,\theta$ are unramified. The three classes $w,U,W$ are unramified by the disjoint residues and parameter equation, so $\theta$ pairs trivially with $U,W$. At $3\mid v(T)$ all the other contributions vanish. In the ramified case the triple-root calculation in C09 applies.

## Remaining places and the contradiction

Elsewhere away from three, $\theta$ is unramified. Outside 29 the orders of $U,W,w$ are multiples of three by the parameter equation, including coalescences of the $A_i$ and the normalized calculation after dividing by $a$ at seven. At 29 the orders of $U,W$ agree modulo three by the positive-slope calculation in C09. Hence $\theta$ has the same total pairing with $U,W$ at all tame places, proving the claimed equality of the wild totals by reciprocity. Their common value is nonzero.

Where $3\mid v(T)$ the elliptic comparisons are unramified. At the remaining places of $\mathcal P$, including those over 271 and 29 if present, $d=\theta=0$ and $m$ is the same fixed nonzero multiple of $\kappa(w)$ by the central calculation of C09. Here $D\in K(T)$ also proves $d=0$ even if $s=0$. The genuine lower $n$ pairs trivially with $r$ by shortening on $E(T/D)$. Thus (2) and the two Weil sums give
$$
                   [w,s]_{\mathcal P}\ne0,\qquad
                   [w,r-\nu s]_{\mathcal P}=0 .
$$
The possible terms of $\mathcal P$ at two and five were shown zero separately. By the ordinary vanishings, reciprocity moves these two assertions to $\mathcal T$. At $\mathcal T$, however, $s=-\nu r$ wherever $3\nmid v(w)$. Indeed $3\nmid v(U)$ there, $T$ is a cube and the small root is $r_2$, exactly as in C16. Else $s,r$ are unramified and do not contribute. Therefore
$$
              0=[w,r-\nu s]_{\mathcal T}
                =-2\nu[w,s]_{\mathcal T}\ne0.
$$
This contradiction proves the proposition.

## Rational values of the degree-seven pencil

There is an explicit form with no assumptions on the number field or its completions. For $c\in\mathbf Q^\times$, take any good root of
$$
 A_0 A_1 A_2 (x^2-1)^2=p^2 c^3,\qquad v=c/(x^2-1)
$$
and write $m=v_3(c)$. If $m\le1$ or $m\ge6$, the mark is impossible over $\mathbf Q(x,\zeta)$ provided $[\mathbf Q(x):\mathbf Q]$ is prime to three and $\mathbf Q(x)$ does not contain $\zeta$. In particular this applies to every irreducible degree-seven specialization in these ranges.

Here is the calculation. Write $b_i$ for the rational root of $A_i$, so $v_3(b_0)=-1$, $v_3(b_1+1)=v_3(b_2-1)=1$. The leading coefficient on the left has order four and the right side has order $3m-8$. When $m\le1$, every root has order
$$
                            (3m-12)/7<-1 .
$$
Indeed all seven linear factors, counted with multiplicity, have order at least $-1$ if $v_3(x)\ge-1$. Equality of the two sides then gives an immediate contradiction. If the displayed order is fractional, the local degree is seven, so the sign is nonsplit and the index prime to three. Otherwise the order is at most $-2$. Rescaling by that power of three leaves a seventh power equal to a unit modulo three. The reduced roots are simple, hence all the corresponding fields are unramified, and the alternative size bound applies.

When $m\ge6$, there is one rational local root in each disc about $b_i$, of approach orders $3m-6,3m-13,3m-13$ respectively. There are two roots at each of $1,-1$ with approach order $(3m-12)/2$. Indeed the orders of the nonvanishing factors together with the leading coefficient are $-2,5,5$ at the three simple roots and $4,4$ at the two double roots. After scaling by the displayed approach orders, the other factors are units times their original constant terms after division by the indicated powers of three. This gives a simple linear or simple quadratic residue equation. More precisely at a double root $\varepsilon$ write the left side as $(x-\varepsilon)^2J(x)$. Over the field generated by a square root of $p^2 c^3/J(\varepsilon)$, the two scaled roots reduce to $1,-1$. Hensel lifting proves the asserted count and that every local degree divides two. In particular all ramification indices are prime to three.

In the last two discs rotate to $y$ of order $-(3m-12)/2<-3/2$. Although $x$ itself is integral, the alternative size test in the proposition still works. Indeed $\kappa(U)$ is perpendicular to $r$ at every place over three under the genuine-mark hypothesis. In the proof of (4) of the second pairing, $C_b$ is the difference of a reading in $K(D)$ and one in $K(T)$, and $r$ lies on the line common to both. The ambiguity in $C_b$ is on that same line. Thus changing $w$ by a power of $U$ does not change its local pairing with $r$, and $w(y)$ is a cube.

For comparison, $m=5$ gives approach order $3/2$ at the last two discs. Their quadratic fields have opposite unit signs because $J(1)=-J(-1)$, so one completion is the sign field $\mathbf Q_3(\zeta)$. At that depth the argument cannot assert that $w(y)$ is a cube. For $m=2,3,4$ the full degree-seven pencil has wild indices divisible by three. For $m=2,3$ six roots have order $(3m-11)/6$, by the segment between the constant and sixth coefficients after subtracting $p^2c^3$. For $m=4$ there are three roots of approach order $1/3$ at each of $1,-1$, by the analogous segments in the two translated coordinates. These four orders of $c$ are left open by this particular argument.

### A density consequence

Order nonzero rational $c=A/B$ by $\max(|A|,B)$ in relatively prime coordinates with $B>0$. The lower density of parameters giving an irreducible degree-seven specialization with the actual mark impossible is at least $223/243$.

Indeed for $j\ge1$ the proportion with $v_3(c)\ge j$ tends to
$$
             \frac{3^{-j}(1-1/3)}{1-1/9}=\frac1{4\cdot3^{j-1}}.
$$
This follows by counting pairs in the specified residue classes and imposing coprimality at all other primes by inclusion-exclusion. Equivalently one can sieve by any fixed finite set of primes and bound the omitted proportion by a constant times the tail of $\sum p^{-2}$. Thus the four unhandled orders have total density $1/12-1/972=20/243$.

Outside a fixed finite set of primes, any prime dividing $B$ exactly once forces every root to have order $-3/7$ by the leading term, so the specialization is irreducible. The exceptional denominators have the form $d u^2 v^3$ with $d$ squarefree supported on that finite set: every exponent other than one is a sum of a multiple of two and a multiple of three. Up to height $H_0$ their number is $O(\sqrt{H_0})$, by summing $\sqrt{H_0/(d v^3)}$ over $v,d$. They give zero density even before imposing coprimality. The excluded closed subset of the parameter curve has only finitely many images in the pencil. This proves the bound.

This is a density statement for failure of this specific marking construction on its arithmetic specializations. It does not assert failure of rational solubility of the Hesse surface.

## Further wild orders and a stronger density bound

The preceding argument extends to orders $m=3,4$, and to $m=2$ when the sixfold ramified completion does not contain $\zeta$. In the $m=2$ statement this means $c/9\equiv1\bmod3$. These extensions give lower density
$$
                        1-\frac1{36}-\frac1{486}=\frac{943}{972}.
$$
The omitted cases here are one sign at order two and order five. The earlier density bound uses none of the arguments in this section.

We supply the local proof. There is still a single simple rational root near $b_0$, of approach order $3m-6$, by the same rescaling. Its place is as in the original proposition. For the other roots let $y=x$ at $m=2,3$, and at $m=4$ rotate $x$ to $y$ of order $-1/3$. Let $F$ be the completion of $k$, $J=F(\zeta)$ inside a fixed algebraic closure. The rotation has no effect on $T,U$ modulo cubes; we do not change the actual cochains. It will suffice to prove (2) and vanishing of the two ordinary symbols with $w$ at each place of $J$.

In what follows, unit grades are integral valuations in the indicated local field, and $U_i$ denotes classes represented by principal units of grade at least $i$. Over $J$ with $v_J(3)=6$, units of depths adding to more than nine annihilate one another by the unit-symbol lemma in C09. The first group $K_J(B)$ on an elliptic of unit coefficient $B$ consists of unit classes. Indeed $Y(Y+B)=X^3$ forces $3\mid v_J(Y)$ when this valuation is nonzero. We use first-image self-duality throughout.

### Orders three and four

Here $e(F/\mathbf Q_3)=3$ and the residue field $\mathbf f$ has degree one or two. At order four each of the two clusters over $1,-1$ has three roots, all of approach order $1/3$. At order three the six roots have order $-1/3$, and the residue of $3y^3$ satisfies a quadratic $Z^2=\pm1$ over the prime field. In fact the right side is the residue of $p^2c^3/3$, from the leading term $27y^6$. Each residue occurs three times, by scaling $y$ by a cube root of three and reducing the six-root segment. If the two residues are rational, the two triples are Galois stable and have degree three each. Otherwise the residue degree is at least two and the ramification index at least three, proving the assertion as well. In the latter case $\mathbf f=\mathbf F_9$, and the residue of $3y^3$ has order four.

Put $z=1/y$, a uniformizer of $F$, and write $a=9b$. In $J$, $v_J(z)=2$ since the sign extension is ramified quadratic. We have
$$
 \begin{split}
 D^2&\sim p^2\sim1+3b y\pmod{U_8},\\
 TD&\in U_8,\qquad 3\sim D^2 .
 \end{split}                                                        \tag{4}
$$
The first congruence uses the parameter equation in the form
$$
 p^2v^3=27(1+3b y)
 \left(1+3b\frac{y-3}{y+1}\right)
 \left(1-3b\frac{y+3}{y-1}\right).
$$
The product of the two parentheses is one modulo $U_8$. For the second use $H_a(y)/(a y^3)=1+27(1-z^2)/(ay)-9z^2$. The last assertion follows since $D/3^5$ is a rational cube locally, being $1\bmod9$.

In particular $T$ has a representative of the form $B=1+\delta z^2+O(z^3)$ over $F$, where $\bar\delta=\overline{3b y^3}\ne0$. We claim that $K_J(T)+K_J(1/T)$ contains the images of all units of $F$. To see this set $t=Y/B$ on $E(B)$, so
$$
           t(t+1)=B h^3,\qquad (2t+1)^2=1+4B h^3
$$
after scaling $X$. The classes of $t$ are first readings up to the torsion class $B$. For $h=-1$ the right side has leading term $-4\delta z^2$. When $-\bar\delta$ is a square it gives a point over $F$ and a first unit reading of grade one in $F$, on the line $\mathbf F_3\sqrt{-\bar\delta}$. The factor $-1/2$ in $t$ has no grade-one term. Vary $h$ by $d z$ with arbitrary residue $\bar d$. The change in the square is $4\bar d^3 z^3$ to leading order, so the ratios of the $t$'s give every grade-two digit. Varying $h$ from $-1$ by $d z^2$ instead changes the square by $12B d z^2$ to leading order, of grade five in $F$. Thus the ratios give every grade-four digit. Grade three is removable by cubes and grades greater than four are cubes by the logarithm. If $\mathbf f=\mathbf F_3$ one of $B,B^{-1}$ gives the required square. If $\mathbf f=\mathbf F_9$, $\bar\delta$ has order four, so both signs are squares and their two square-root lines are independent. This proves the claim.

For $r$, the elliptic and the $t$ projection in V5 give $r\in K_J(T)\cap K_J(1/T)$. For $s$, one has $s\in K_J(T)\cap K_J(T/D)$, and the preceding unit argument uses only the leading terms $\bar\delta,-\bar\delta$. By (4), $T/D$ has the same leading term as $1/T$. Thus in either case the character annihilates every unit of $F$. Both characters are additive over $F$, so their pairings with the other sign of units of $J$ vanish by conjugation. Hence $s,r$ are unramified.

This gives a local contradiction. Pass to the unramified cubic extension of $J$, killing $r,s$. The two genuine lowers $R,B$ then become first readings on $1/T,T$ respectively, by shortening and V5. Since these coefficients are unit classes, both lower classes are units. But $C_b=R-B$ equals $\epsilon\kappa(U)$ up to the unit lines $d,\tau$. By rotation $U\sim 2(y^2-1)$, which has integral order $-4$ in $J$, unchanged by unramified extension. This is impossible.

### Order two with nonsplit sixfold completion

Here $v_3(x)=-5/6$ in the unique degree-six completion $F$, and $q=3b x$ is a uniformizer. In particular $q^6/3$ reduces to $c/9\bmod3$. Indeed the leading equation is $27x^6\sim p^2c^3$ in the sense of equality of leading units, and $q^6/3$ has leading residue $b^6(3^4p)^2(c/9)^3$. Thus $F$ contains the sign field exactly when $c/9\equiv-1\bmod3$. From now on take $c/9\equiv1\bmod3$, so $J/F$ is unramified quadratic.

The parameter equation in (4) now gives $D^2\sim 1+q$ exactly since the product of the last two factors differs from one by depth at least $11/6$. Also $T\sim D^2$ by $H_a(x)/(ax^3)$ at the same depth. These identities allow the following trace argument for (2), without any assumption on the individual $s,r$. Identify all the factors with their scalar models of parameter $T_0=D^2$ or $T_0/D=D$. For the elliptics align the Tate generators by signs and deck powers. The surface twist identification is the common scalar deck change. Its possible lower changes by multiples of $r,s$ do not affect the trace argument: their corestrictions on the sign field vanish, since the original upper readings are additive and the traced first intersections described below contain no nonzero additive character. Equivalently choose the scalar frame transported by a rational cube root of $T/T_0$ in $F$.

Trace the five actual local two-layer Kummers over $J$ down to $\mathbf Q_3(\zeta)$. The traced first characters are additive there since $J=F(\zeta)$ with the sign not split. By the first images on the two elliptics and V5 the traced $s$ vanishes and the traced $r$ is a multiple of $d$. The latter too vanishes by its sign. Thus the traced lowers are genuine first readings. The two Weil invariant values in (2) are computed by projection against constant two-layer classes. For the first comparison $Z_0$ is already constant. For the second comparison, $n-m$ is a genuine first reading on $E(D)$, which pairs trivially with $r\in K_J(1/T)=K_J(D)$; hence $m+n$ can be replaced by $-m$ under the pairing. The projection formula for each of (2) now gives the original two formulas for the wild values using the traced lowers, and then (2) itself by the ordinary projection formula. This use of trace does not divide by the degree.

It remains to show that $r,s$ annihilate $w$. Both are perpendicular to $K_J(T)+K_J(D)$. We claim that the image of every unit of $F$ of grade at least five is in this sum. Use $B_+=1+q,\ B_-=(1+q)^{-1}$. For $B=B_\pm$ and $i=1,2$, take the small $u$ solving $u(1+u)=Bq^{3i}$. The class of $1+u$ lies in $K_J(B)$ by the elliptic equation and torsion. For $i=1$, divide the two units by $(1+q)^3$. Their expansions through grade five are
$$
                        1+q^4,\qquad 1-q^4+q^5 .
$$
Their product supplies grade five. For $i=2$, divide by $(1+q^2)^3$. Since $3/q^6\equiv1\bmod q$, the expansions through grade eight are
$$
                        1+q^7-q^8,\qquad 1-q^7 .
$$
They give both grades seven and eight. Grade six can be removed by a cube, and so can grade nine since $z^3+z$ is surjective on the residue field $\mathbf F_3$ in the cube expansion of $1+zq^3$. Higher grades are cubes by the logarithm. This proves the claim. In particular $w=(x-1)/(x+1)$ lies in the claimed group, which finishes the proof for this sign at order two.

The density correction uses the equal distribution of the two possible leading units at order two, following by the same residue counting argument. Order two has density $1/18$, order five density $1/486$. Thus the two unhandled cases have total density $1/36+1/486=29/972$.

## A further bound using the auxiliary toric function

One can combine the arguments with [C16's auxiliary function](../C16/tangent-910.md). This leaves only a small subset of the two open valuation cases. Specifically at either open case assume
$$
               v_{13}(c),v_{67}(c)\le0,\qquad v_{271}(c)\le1 .          \tag{6}
$$
Then the actual mark is impossible. The lower density for the full rational pencil is consequently at least
$$
 1-\frac{29}{972}\left(1-\frac{13}{14}\frac{67}{68}
                    \left(1-\frac1{271\cdot272}\right)\right)
      =\frac{68035782181}{68208956928}>0.99746 .                         \tag{7}
$$
Indeed the coprime-pair residue densities at these distinct primes are independent by the Chinese remainder theorem and the same tail bound. The numerator $29/972$ accounts for one sign at order two and both at order five.

### The first comparison at three

Here only the first Weil comparison and the ordinary symbols with $w,s$ are needed. At order five the first comparison still gives (2) by the original prime-to-three index proof, and $s=0$ locally over three.

At order two in the split case, the first formula of (2) still holds. Over each copy of the sixfold completion $J$ we have $T\sim D^2$. Corestrict the two-layer Kummers from $J$ to the sign field $\mathbf Q_3(\zeta)$, using the same constant models as above. Even without a sign condition the traced $s$ lies in the intersection of the two elliptic spaces and $K(1)$, hence is zero. The traced $r$ lies on the line $d$. Subtracting the corresponding $t$ torsion Kummer changes the lower $e$ coordinate only by a multiple of $\theta$. This proves the first formula of (2) by projection against $Z_0$. The traced coefficient $C_z$ can be computed directly in the transported basis. A common deck change adds only multiples of $s$ to the lower $e$ coordinate, whose trace is zero.

The ordinary symbol $w\cup s$ still vanishes. In the split completion the residue field is $\mathbf F_3$ and $v_J(3)=6$. As above put $q=3b x$, so $T,D$ have classes $B_+=1+q,B_-=(1+q)^{-1}$. One has
$$
     s\in K_J(B_+)\cap K_J(B_-)\cap K_J(1)\subset U_7 .
$$
To check this, each of the first two spaces has dimension four by self-duality. It has the torsion generator of grade one, the two classes of grades four and seven supplied by the small solutions at $q^3,q^6$ in the previous calculation, and the unramified line of grade nine (all first readings are units). These are independent. The two normalized grade-four readings are $1+q^4$ and $1-q^4+q^5$ modulo grade six. Their spans are distinct modulo grade six and have zero intersection there, since neither grade four nor grade five is removable by cubes. The grade-one generator cannot occur in $K_J(1)$: in the equation $t(t+1)=h^3$ a nonunit among the factors forces orders divisible by three, and if both are units their residues must be one. In the latter case $(2t+1)^2=1+4h^3$ has order at least three, so $2t+1$ has order at least two. Thus every reading lies in grade at least two. This proves the intersection bound. Since $w\in U_5$ the ordinary symbol vanishes as claimed.

The tame checks of the proposition now imply
$$
                            [w,s]_{\mathcal T}\ne0                       \tag{8}
$$
even for these two open orders, independently of (6).

### The auxiliary symbol with $r$

Set $f=A_1/(6a(x+1))$ and apply ordinary reciprocity to $f\cup r$. The following checks use (6).

* Over three rotate to $y$ with $v_3(y)\le-5/6$. In both open cases $T\sim D^2$ and $r\in K_J(T)$, which contains every rational three-adic class by restriction from the sign completion. In this coordinate,
$$
           f(y)=\frac{a+3}{6a}\left(1-\frac{4a}{(a+3)(y+1)}\right).
$$
The correction has depth at least $11/6$. Also $W(y)\sim\omega$ by the formula in C09. Since $f(\sigma x)/f(x)=W(x)$ and $W(\sigma x)/W(x)\sim D^2$, the original $f$ is rational modulo cubes as well.
* At two and five $f=(a+3)(\omega+(1-\omega)w)/(6a)$. This is rational modulo cubes for integral $w$. At large $w$ one rotates to the small disc as before, using that $W$ lies on the line of $D$ throughout these three discs. Every rational radical belongs to the line of $D$ at these primes, since all rational units are cubes and $D$ has valuation prime to three over the rational field. Hence $r$ annihilates $f$.
* At 271 the right side of $A_0A_1A_2(x^2-1)^2=p^2c^3$ has negative order by (6), so $x$ has negative order. The residue of $f$ is $(a+3)/(6a)$, a cube: $a\equiv\pm3\ell$, and both $3$ and $\zeta$ are cubes in the residue field. The two common-root primes are 13 and 67 since $a^2+3=3\cdot13\cdot67/196$. The common reduced zero is excluded by (6) at each of them, since $p$ and $x^2-1$ would be units and the three $A_i$ would all have positive order.
* At all remaining ordinary tame places with unramified scalar, the order of $f$ is zero modulo three. This follows from the disjoint zeros and poles, normalizing the forms by dividing by $a$ at seven. At the remaining ramified scalar places the residue calculation on $H_a=0$ gives
$$
                  f\sim \frac{-1}{27U}
$$
in residue, hence a cube by C09. At seven, where $a$ has negative order, the reduced roots are $0,\pm3$ and $D\sim2$ is a cube whenever $T$ is ramified, since $D\in K(T)$. The corresponding residues of $f$ up to cubes are $-1/2$ at zero, $1/2$ at $-3$, and $-1/54$ at $3$, using the parameter equation to replace $A_1/a$ at the last root. All are cubes.
* On $\mathcal T$ above 29 one has $v(f)\equiv v(w)\bmod3$. Indeed the constant factor in the expression at two and five is a unit here, $\omega$ is small, and for small $w$ the parameter equation gives the congruence directly. For $w$ large or a unit the summand $(1-\omega)w$ dominates. Where $v(w)$ is nonzero modulo three the surface gives $r=-\nu s$.

Consequently reciprocity yields $-\nu[w,s]_{\mathcal T}=0$, contradicting (8). This proves (7). The method still leaves the case where one of the two exceptional orders at three is accompanied by an excluded numerator divisibility in (6).
