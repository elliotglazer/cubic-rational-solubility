# The proper three-primary classes have zero signed evaluations at three

Use $K=\mathbf Q_3(\zeta)$, $\delta=\zeta-\zeta^2$, $\delta^2=-3$ and $v(\delta)=1$. Put $U=u^3,S=s^3$ and use the open chart
$$
 w^3=\frac{(U-S)(US-1)}{U(1+S)^2},\qquad
 1+w^3=\frac{S(1+U)^2}{U(1+S)^2}.
$$
Let $\mathcal A$ be an order-dividing-three class on the smooth proper model over $K$, invariant under the rotations of $u,s,w$ separately and under inversion of $s$, anti-invariant under inversion of $u$. These are identities of classes, including their constants.

**Claim.** Evaluation is zero on every point with $u\bar u=1,\ s,w\in\mathbf Q_3$. Combined with compact-exact.md §§4–6, this proves that the entire three-primary Brauer group modulo constants of the signed proper surface evaluates constantly at every rational completion. Restriction to $K$ is injective on rational local three-torsion. The claim concerns the proper model, with no assertion about the additional classes of an open surface.

It suffices by density to work on the open where $us(U^2-1)(S^2-1)(U-S)(US-1)\ne0$. A proper class pulls back to each smooth generic chart used below. Indeed it is unramified at all divisorial valuations by properness, so use purity on the chart, as in [Colliot-Thélène–Skorobogatov, Theorem 3.7.2](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf). Thus identities of classes under changes of coordinates extend wherever the changes are regular. Fixed points of an anti-invariance have zero value. A rational curve stable under one of those anti-invariances also has zero evaluation, because restriction extends to the projective line and is constant.

## 1. Local symbol estimates

The method starts as in C22/brauer-obstruction.md §4. In a smooth chart over the integers of $K$, or of $K(\pi)$ with $\pi^2=\delta$, pass to a large enough unramified extension of degree prime to three. Use the henselization $B$ of the local ring at the chosen special point. By Kummer and [Lüders–Morrow, Theorem 1.3](https://arxiv.org/pdf/2101.01092), the class on $B[1/3]$ is a sum of symbols $\{a,b\}$ in units of that ring. Here $B$ is local, 3-henselian and ind-smooth over a complete DVR, and the residue extension suffices for the bound there at degree two. The slots are powers of the uniformizer times units of $B$. Their unit factors can be expanded in the completed local ring, a two-variable power series ring over the integers.

Measure depths with the local uniformizer, using threshold $N=3$ for $\delta$, $N=6$ for $\pi$. Units of depth $>N$ are cubes by logarithms. Two principal units of depths $i,j>0$ pair trivially if $i+j>N$. This follows by expanding Steinberg for $x(1+y)/(1+x)$, using that $1-xy$ is a cube when $x,y$ have those depths. At $i+j=N$, the same expansion gives
$$
                  \{1+y,1+x\}=\{x,1-xy\}.                         \tag{1}
$$
In (1) the unit part of $x$ contributes zero, by the strict inequality just proved and the fact that residue representatives of prime-to-three order are cubes.

For parameters $R,T$ of positive depths $i,j$ at the centre, consider the mixed difference of evaluations
$$
 D(R,T)=\mathcal A(R,T)-\mathcal A(R,0)-\mathcal A(0,T)+\mathcal A(0,0).
$$
Each unit in a slot factors as its constant, two single-variable ratios $H_R(R),H_T(T)$ with constant one, and a factor $1+RT\,h(R,T)$. The terms left in the mixed difference have either a mixed factor or two opposite single-variable factors. It follows that
* $D=0$ if $i+j>N$.
* If $i+j=N$, simultaneous negation of both parameters up to errors of strictly greater depth preserves $D$. The mixed factor stays the same modulo cubes, and the single-variable ratios invert to leading order.
* In calculating $D$, a change in $T$ of depth $>N-i$ leaves it unchanged. This follows by the same factorization, including the pairing of a mixed factor against the change in a single-variable factor.

We will also use the following case with $N=3,\ i=j=1$. If $D$ is symmetric and $v(R+T)\ge2$, it has the same value at $R'=-T+O(\delta^3),T'=-R+O(\delta^3)$. Indeed $R'T'=RT+O(\delta^4)$, the individual parameters agree to depth two, and the mixed factors stay the same modulo cubes. Their pairings with changes in other factors vanish by the depth bound. Average the remaining cross terms with their transposes, permissible since two is invertible. In
$$
             \{H(R),G(T)\}+\{H(T),G(R)\}
$$
both $H$-slot changes have the same ratio $1-H'(0)(R+T)$ modulo $\delta^3$. This pairs trivially with $G(R)G(T)$ of depth at least two. The same holds for the $G$-slot changes, and products of changes do not contribute. This proves the assertion.

## 2. Valuations and three elementary charts

Invert $s$ if necessary to have $v(s)\ge0$. Multiplying $u$ by a suitable cube root of unity gives $u=\epsilon+O(\delta^3)$ with $\epsilon=\pm1$. Indeed rotation first clears the digit of depth one, then the first nonzero order is odd by conjugation. Thus $d=v(u-\epsilon)$ is odd and at least three, and $v(U-\epsilon)=d+2$. For $s$ a unit let $\eta=\pm1$ be its residue sign and $e=v(s-\eta)$ even and at least two, so that $v(S-\eta)=e+2$. Put
$$
                         F(X)=X^3+\delta X^2-X,
 \qquad 1+(-1+\delta X)^3=\delta^3 F(X).
$$
Whenever $w$ reduces to $-1$, rationality gives $W=(w+1)/\delta$ of positive depth.

**Positive $v(s)$.** Set $s=\delta R,\ u=\epsilon+T,\ w=-1+\delta W$. Then
$$
              F(W)=R^3(1+U)^2/[U(1+S)^2].
$$
This is smooth with parameters $R,T$ at the zero solution, with $vR\ge1,vT\ge3$. The first axis has $u=\epsilon$ fixed by inversion, the other lies on the rational curve $s=0,w=-1$. Hence §1 gives zero.

**$\epsilon=1,\ \eta=-1$.** Here $v(w)=-2(e+2)/3$, so $e+2$ is a multiple of three at least six. Take $T=u-1,\ R=(1+S)w/\delta,\ s=-1+\delta X$. Then
$$
                R^3=F(X)(U-S)(US-1)/U.
$$
Solve smoothly for $X$ near zero. The depths of $R,T$ are $(e+2)/3-1\ge1,\ d\ge3$. One axis has $u=1$ and the other is the rational branch over $s=-1$, preserved by inversion of $u$. Again §1 gives zero.

**$\epsilon=-1,\ \eta=1$.** Put $u=-1+\delta T,\ s=1+R$ and $w=-1+\delta W$. The equation
$$
                      F(W)=\delta^3 S F(T)^2/[U(1+S)^2]
$$
is smooth with $vR,vT\ge2$. The axis $T=0$ has zero value. On $R=0$ the smooth proper curve is the elliptic cubic
$$
           V^3=4(u^3-1),\qquad V=(u^3-1)/(uw).
$$
Take the flex $P_1=(1,0)$ as origin and let $a$ send $V$ to $\zeta V$. The restricted class is invariant under $a$ by the $w$-rotation. Its image by Hochschild–Serre in $H^1(K,\operatorname{Pic}^0)$ is therefore killed by pullback along $1-a$, since the degree part splits and $H^1(K,\mathbf Z)=0$. Translation acts trivially there. Pulling back by a translate of $1-a$ thus gives a constant class.

The function $f=(u-1)/(u-\zeta)$ has divisor $3(P_1-P_\zeta)$. Its Kummer cover, scaled to split at $P_*=(-1,-2)$, is a translate of $1-a$. Indeed the unramified cover is connected since its divisor third is nonprincipal. Giving it a rational origin above $P_*$ makes the map followed by translation by $-P_*$ a degree-three isogeny. Its dual kills the class of $P_1-P_\zeta$, the full kernel of $1-a$, and $1-a$ and its dual $1-a^2$ are associates. At $u=-1+O(\delta^3)$, $f(u)/f(-1)=1+O(\delta^4)$ since the numerator of the difference has the factor $1-\zeta$. This is a cube, so the axis evaluation equals that at $P_*$, zero by inversion of $u$. The mixed estimate finishes this chart.

## 3. The positive crossing

Suppose $\epsilon=\eta=1$. The opposite parities give
$$
       h=v(U-S)=v(US-1)=2+\min(d,e),\qquad 3\mid h,\quad h\ge6.
$$
Use the smooth chart of C22/brauer-obstruction.md §§2–3,
$$
 r=\frac{U-S}{(1+S)uw},\qquad t=\frac{US-1}{(1+S)uw},\qquad
 R=r/\delta,\quad T=t/\delta.
$$
The inverse is $uw=rt,\ U=1+rt(r+t),\ S=(1+rt^2)/(1+r^2t)$. Thus with $u=1+\delta x,\ s=1+\delta y$ the last two equations read
$$
          x^3-\delta x^2-x=RT(R+T),\qquad
          y^3-\delta y^2-y=RT(T-R)/(1+\delta^3R^2T).
$$
The axes $u=s=1$ are rational and meet at the origin. Inversion of $s$ interchanges $R,T$, and inversion of $u$ takes them to $(-T/u,-R/u)$. The origin has zero evaluation and so do both axes. Each depth is $h/3-1$, giving zero directly if $h\ge9$. If $h=6$, necessarily $e=4,\ d\ge5$, and $R+T=(U-1)/(\delta u w)$ has depth at least two. The symmetric estimate at the end of §1 shows that inversion of $u$ preserves the value. It also negates it, proving zero.

## 4. The negative crossing with $d<e$

Suppose $\epsilon=\eta=-1,\ d<e$. Then $e-d=3j$ with $j$ a positive odd integer by the valuation of $w$. Set
$$
 R=(u+1)/\delta,\quad Z=(1+S)/(1+U),\quad T=Zw,\quad s=-1+\delta X .
$$
The equations
$$
              F(X)=Z F(R),\qquad T^3=Z(1-Z)(S-Z)/U
$$
solve smoothly for $X,Z$ near zero. The depths of $R,T$ are $d-1\ge2$ and $j\ge1$. The axis $T=0$ is on the rational branch $s=-1$. Simultaneous inversion of $u,s$ sends $(R,T)$ to $(R/u,UT/S)$ and fixes the axis $R=0$ pointwise. Thus both axes have value zero. When the depth sum exceeds three we are done. At equality, inversion of $u$ alone acts by $(R,T)\mapsto(R/u,UT)$, negating both leading digits, so §1 gives equality and anti-invariance gives zero.

## 5. A variation lemma over a quadratic extension

We record the one extra estimate needed when $d>e$. Work over $K(\pi)$ with $\pi^2=\delta$, allowing unramified extensions as above. Use a chart smooth and étale in parameters $s,T$ near a special point with $T=0$. Denote evaluation of the class by $B(s,T)$, using the lift with specified reduction. In this section depths are in $\pi$.

Let $s_0$ be the Teichmüller lift of the residue of $s$ at that point. For $X=\pi^4 a,\ T=\pi b$, let
$$
 D(X,T)=B(s_0+X,T)-B(s_0,T)-B(s_0+X,0)+B(s_0,0).
$$
Suppose $a,b$ are integral and agree with their residue representatives modulo $\pi^2$, as holds for elements of an unramified extension of $K$ inside this field. With invariants in $\mathbf F_3$, there is a regular coefficient $c$ on an étale neighbourhood of the special curve $T=0$ such that
$$
 \operatorname{inv}\big(D(X,T)-D(X,-T)\big)
          =\operatorname{Tr}_{k/\mathbf F_3}\big(c\,\bar a\,\bar b\big).   \tag{2}
$$
Here the formula holds at every closed point of the neighbourhood, using its residue field $k$ and the corresponding unramified extension. The trace follows the same normalization at all those points. The neighbourhood can be taken on a single irreducible component through the initial point.

To see this, first spread the finite symbol expression of §1 to an étale neighbourhood of the original closed point. Its slots and their unit properties descend by finite presentation. Equality on the generic fibre also descends after shrinking, by continuity of étale cohomology with $\mu_3$ coefficients, or by equality at the fraction field of the henselization and injectivity on a smooth generic chart. Thus the expression applies to all lifts in the neighbourhood. Expand each unit in the two increments $X,T$ about $(s_0,0)$. The coefficients needed modulo $\pi^2$ are regular functions in the residue point, in the two components $c_0+c_1\pi$ of that ring. Indeed the coefficient ring modulo $\pi^2$ is the dual numbers over the residue field. Setting $s$ equal to its residue and $T=0$ has a unique lift of the étale branch to these dual numbers. Taylor coefficients are obtained likewise from the lifts to the truncated increment rings, so both components vary regularly.

As $4+1=5$ and the threshold is six, only terms linear in both increments are needed for the odd difference in (2). More explicitly, a mixed factor is $1+CXT+C'XT^2$ modulo depth seven. The even term disappears on taking the difference, as does its counterpart from pairing $1+CXT$ with a single $T$-ratio. For a cross term $\{1+A X+\cdots,1+B T+\cdots\}$ the first slot can be cut after degree one. The odd quotient of the second slot is $1+2BT+2B^2T^2$ modulo depth three. Equivalently, its half in the group of principal units is $1+BT+B^2T^2/2$ modulo depth three. Here $1/2$ is the ordinary 3-adic unit. The following argument accounts for this quadratic correction.

Under $\pi\mapsto-\pi$ over the unramified extension of $K$, invariants of symbols are unchanged, since the automorphism fixes $\zeta$. If all coefficients of a term are residue representatives then $X$ is fixed and $T$ negated to the precision in use. Thus the odd difference of that term vanishes. This includes a slot $\pi^m$, since $-1$ is a cube. For general coefficients, remove these leading terms by bilinearity. In the odd difference the only remaining contributions are:
* A mixed factor of depth six $1+C_1\bar a\bar b\,\pi^6$ paired with a uniformizer power.
* A mixed factor of depth five paired with a unit of depth one.
* Opposite single-variable factors of depths $5,1$ or $4,2$, from one coefficient correction in $\pi$.

In the last case the depth-two correction in the $T$-slot is proportional to $B_1\bar b$, since the quadratic expression involving $B_0^2$ was already removed with the leading term. Changes in a coefficient past its first correction cannot contribute. By (1) all entries reduce to uniformizer symbols with units $1+\pi^6 z$, where $\bar z$ is a regular coefficient times $\bar a\bar b$. Finally
$$
                (1+\pi^2 Y)^3=1+\pi^6(Y^3-Y-\pi^2Y^2).
$$
Hence the Kummer character is unramified with Frobenius reading a fixed nonzero multiple of $\operatorname{Tr}_{k/\mathbf F_3}(\bar z)$, by the Artin–Schreier equation. Pairing with the uniformizer gives precisely (2) after absorbing the common sign and normalization into $c$.

## 6. The negative crossing with $d>e$

Here $v(1+w^3)=2(d-e)$. Since $w$ is rational and reduces to $-1$, this valuation is at least four, so $d-e\ge3$ by parity. Over $K(\pi)$ take
$$
 u=-1+\pi(1+S)T,\qquad w=-1+\delta W,\qquad
 G=(u^2-u+1)/\pi^2.
$$
The polynomial $G$ is integral since $u^2-u+1=3-3(u+1)+(u+1)^2$. The equation becomes
$$
                          F(W)=S T^2 G^2/U.                    \tag{3}
$$
This is smooth and étale over $s,T$ at $s=-1,\ T=W=0$ on the special fibre. The signed points under consideration have
$$
             v_\pi(s+1)=2e\ge4,\qquad v_\pi(T)=2(d-e-2)-1\ge1.
$$
The axis $T=0$ has $u=-1$ and $W=0$, so its value is zero. Simultaneous inversion of $u,s$ acts by $(s,T)\mapsto(1/s,ST/u)$ and fixes $s=-1$ pointwise in this chart. That axis too has value zero.

Apply (2) to (3). We show that the coefficient $c$ vanishes identically. At any closed point of the special curve in the étale neighbourhood with $1+s_0^3$ a unit, use the two functions
$$
                   T_\pm(s)=\frac{1-\zeta^{\pm1}}{\pi(1+s^3)} .
$$
They give $u=-\zeta^{\pm1}$ and $W=0$. Their evaluations are zero by rotation from $u=-1$. At $s_0$ they have depth one, and $T_+(s_0)/\pi$ has nonzero residue and belongs to the unramified extension of $K$. Their sum has depth three. For $X=\pi^4 a$ the change of either $T_\pm$ between $s_0$ and $s_0+X$ has depth at least nine, since $v_\pi(3)=4$. Thus each mixed difference with $T=T_\pm(s_0)$ vanishes by the ordinary depth bound. In the latter one we can replace $T_-(s_0)$ by $-T_+(s_0)$, by the last mixed estimate in §1 since $4+3>6$. Formula (2) now forces $c=0$ at this residue point by allowing $\bar a$ to be arbitrary and using the nondegeneracy of the finite-field trace pairing. These points are dense on the étale curve, so $c=0$ at the original point over $s_0=-1$ as well.

For the signed point itself, $a=(s+1)/\pi^4$ and $b=T/\pi$ belong to $K$, as required in (2). Hence the mixed difference is unchanged under $T\mapsto-T$. Inversion of $u$ sends $T$ to $T/u$, differing from $-T$ by depth greater than six because $v_\pi(u+1)=2d\ge10$. Since the axes have value zero, the evaluation equals its own negative, hence is zero. Restriction back through the extensions of degree prime to three proves the claim.

The two genuinely small depth tests in this calculation are the symmetric estimate at $h=6$ in §3 and the odd mixed estimate at $e=2,d=5$ in §6. A strict depth inequality alone would omit those signed charts.
