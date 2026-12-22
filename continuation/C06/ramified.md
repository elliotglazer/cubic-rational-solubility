# C06 O. Uniform obstruction to fixed $\gamma=\pm w$ in the ramified case

This is a limitation of the conic and two-norm method. It uses local Kummer conditions only, not any conjectural global input.

**Claim.** In the exchanged frame with $d=-2$, $h=0$, $U=[-9]$ over $\mathbb Q$, suppose $v_3(u)=2\bmod3$ and $w_3$ ramifies. In every preliminary extension of degree prime to three, neither $\gamma=w$ nor $\gamma=-w$ can satisfy even all the local primary conditions of reversebridge:target. This includes $u=U$. If also at some $q\ne3$ ramifying $w$ one has $u=U=0$ locally, then $\gamma=0$ fails too. In particular for $u=U$ this last hypothesis follows from local solubility as soon as there is ramification away from three. Thus the split-third-output forms of C08 and L–M are insufficient in this case. There is no resulting obstruction to a rational point or to varying $\gamma$.

Choose one completion of degree prime to three above three, then adjoin $\zeta$ if necessary. Write $F$ for the resulting field, $v$ its normalized valuation, $r=v(3)/2$. Thus $3\nmid r$. Identify the ordinary and sign labels with cube classes over $F$. Use $W(t)$ for the scalar CM Kummer space at label $t$. With $T,M=T+u,M_0=M+U$ as in reverseconic, the necessary conditions for either orientation of $\gamma=\pm w$ are
$$
   c\in W(T),\qquad w\in W(M_0),\qquad
   \gamma\pm c\in W(M\pm w),\qquad
   w\in W(c)\cap W(-c).
$$
For the last assertion the second branch projection annihilates the pure first branch space, which contains both $W(c),W(-c)$ by the CM embeddings in C07 §§2,4.1. Each of those scalar spaces is its own annihilator by local Tate duality. This argument does not require equality between the two CM conditions or any assumption on the full branch projection.

The depth of a unit class is the largest $n$ for which it has a representative in $1+\mathfrak m^n$, with the trivial class of infinite depth. At a positive grade $n<3r$ prime to three a nonzero first digit gives exactly that depth, by expanding cubes of principal units. Units of depth $>3r$ are cubes by the logarithm on depth $>r$. A ramified rational ordinary character has representative
$$
               a=\zeta^\epsilon(1+O(\mathfrak m^{3r})),\qquad
                           \epsilon=\pm1.
$$
Indeed the anti-invariant local unit classes at $\mathbb Q_3(\zeta)$ have basis $\zeta$ and $(1+3j)/(1-3j)$, the latter unramified, as computed in C07 §4.2; here $j=\sqrt{-3}$. The valuation of $a-1$ is exactly $r$.

## Two scalar observations

First, if $b$ is a nontrivial unit class in $W(t)$ and $v(t)\ne0\bmod3$, its depth is $<3r$ and congruent to $v(t)\bmod3$. Indeed it is not a torsion label. The tangent ratio $H$ of reverseconic satisfies $[H]=b$ and $[H(1+H)]=t$. A nonzero valuation of $H$ would force valuation zero modulo three for the label. Thus $H$ is a unit close to $-1$, and $v(1+H)>0$ is congruent to $v(t)$. It cannot exceed the cutoff since $b$ is nontrivial, nor equal it, proving the assertion.

Second, suppose $w\in W(t)$. Then $v(t)$ is either $0$ or $r$ modulo three. In the former case, **every nonzero depth below $3r$ of $t$ is congruent to $r$ modulo three**. The valuation assertion follows already from the first observation. For the depth assertion, the flex labels $t=\pm w$ have the required depth. Otherwise put $H=a y^3$, so $t$ is represented by
$$
                            f(y)=a(1+a y^3).
$$
If $v(y)<0$, replace $H$ by $1/H$ and $a$ by $1/a$, since the new product differs by the cube $H^{-3}$. Thus we may assume $y$ integral. When $l=v(1+y)>0$, write
$$
  1+a y^3=(1+y)^3+(a-1)y^3-3y(1+y).
$$
If $3l>r$, this has valuation $r$. If $3l<r$, division of $f(y)$ by $(1+y)^3$ leaves first nonzero digit at $r-3l$. Equality is impossible.

If $1+y$ is a unit, after the same division the digit at grade $r$ is the leading digit of $(a-1)(1+2 y^3)/(1+y)^3$. Unless $y\equiv1$ it is nonzero. For $y=1+z$ with $v(z)>0$, we may replace $a$ by $\zeta^\epsilon$ modulo $\mathfrak m^{3r}$. Then
$$
 f(y)-(-1+z)^3
   \equiv (\zeta^{2\epsilon}-1)(3z+z^3)
                +3(\zeta^{2\epsilon}+1)z^2\pmod{\mathfrak m^{3r}}.
$$
If $r+3v(z)<3r$ then $v(z)<2r/3$, and the first digit is at $r+3v(z)$. Otherwise every term has valuation at least $3r$. This proves the second observation.

## Applying the constraints

Both $c$ and $-c$ can have only valuation $0$ or $r$ modulo three, hence $c$ is a unit class. Suppose it is nonzero. Since $v(U)\equiv v(u)\equiv r\bmod3$, the two possibilities for $v(M_0)$ give:

* If $v(M_0)=r\bmod3$, then $v(M)=0$ and $v(T)=-r\bmod3$. The first observation at $c\in W(T)$ forces depth congruent to $-r$, whereas the second at $w\in W(c)$ gives $r$.
* If $v(M_0)=0\bmod3$, then $v(M)=-r$ and $v(T)=r\bmod3$. The first observation makes $c$ have depth congruent to $r$. The two unit classes $\gamma+c,\gamma-c$ have at least one nonzero class of depth $\min(r,\operatorname{depth}(c))$, since leading digits cannot cancel in both signs. That depth is congruent to $r$. But both paired labels have valuation $-r$, contradicting the first observation.

It remains to rule out $c=0$. The second branch projection is then the $\nu$ condition over $F$ by reverseeuler:branch, identifying the two signs by $\zeta$. The tangent function for $\nu$ is $y$ on
$$
                        J:\quad y^2+6xy-y=x^3,
$$
since the dual point is $(0,0)$. By norm and degree prime to three it suffices to check $F_0=\mathbb Q_3(\zeta)$. Here $r=1$. No such tangent class has a nonzero digit at depth one. For positive valuation of $y$ the equation gives a unit factor $y+6x-1$ congruent to $-1$ modulo the square of the maximal ideal, and for negative valuation use $1+(6x-1)/y$ as in N. For unit $y$ reducing to $1$, $x$ reduces to zero and $y-1=x^3/y-6x$ has depth at least three. For $y=-1+z$, $x=-1+v_0$ with $v_0,z$ in the maximal ideal, the equation becomes
$$
          9-9(z+v_0)+z^2+6zv_0+3v_0^2-v_0^3=0 .
$$
The square would be the unique term of least valuation if $v(z)=1$. The flex gives a cube. This excludes $w$ and hence $\gamma=\pm w$.

Finally at $q\ne3$ as in the extra hypothesis pass again to a completion of degree prime to three and adjoin $\zeta$. The constant branch has good reduction. If $\gamma=0$, $c$ must ramify or the branch would be unramified, and the two ordinary cochain constraints force $c$ proportional to $w$. The companion forces $T=\pm c$. Then one paired label is zero since $u=0$ locally, but its required class $\pm c$ is ramified. This is impossible by good reduction. The local $U$ assertion in the dependent case is the unit-axis test of C07 §4.3. The split-relative output in C08 requires $\gamma\in\{0,w,-w\}$ in any ordering, proving the stated method limitation.

## Additional reduction for **arbitrary** $\gamma$

In the same $3$-adic setting let $m=r=v(3)/2$. This supplements C27 `uniform.md` §3 and `split.md`, but does not assume the two CM scalar spaces coincide, nor that their sum exhausts either projection on the branch. The only branch condition used is $\gamma\in W(c)\cap W(-c)$, necessary by the same cross duality as before. Use the other scalar tests above with $\gamma$ replacing $w$ on $M_0$; the fixed class $w$ on the paired labels still has depth $m$.

**Conclusion.** A nontrivial $c$ must be a unit of depth $\delta>4m/3$. If $4m/3<\delta\le2m$, the class $\gamma$ is nonzero of depth $n$ and
$$
                   3m-\delta/2<n\le m+\delta.
$$
If $\delta\equiv m\bmod3$ then $n=m+\delta$. Otherwise $n=m+3d$ with a positive integer $d<\delta/3$. Here and throughout this proof depth is determined after reducing modulo cubes. This excludes all shallow and nonunit choices even for asymmetric local profiles.

For nonunit $c$ the test $c\in W(T)$ forces $v(T)\ne0\bmod3$ by the ratio formula. If $\gamma$ were nonunit then $v(M_0)\ne0$, and one paired class is nonunit, forcing $v(M)\ne0$ as well. But $T,M,M_0$ have the three distinct valuation residues. A nontrivial unit $\gamma$ is also impossible by the first scalar observation, as it would have depths congruent to both $v(c)$ and $-v(c)$. Therefore $\gamma=0$, and the paired tests give $v(M)=-m$, $v(T)=m$ modulo three. Since scalar Kummer spaces are vector spaces, take representatives $H,H'$ for the same choice of sign of $c$ of valuation $-m$ modulo three at the two labels $M\pm w$. Each valuation is positive, since a negative valuation would give label valuation $-2m$ instead. A flex value can equally be represented by such a ratio sufficiently close to zero. Thus $2w$ is represented by $(1+H)/(1+H')$. The valuation of $H-H'$ if at most $m$ must be $-m$ modulo three. Indeed either their valuations differ or $H'/H$ is a unit cube whose difference from one below depth $3m$ has valuation divisible by three. This contradicts depth $m$.

Now $c$ is a unit and we need only consider $0<\delta\le2m$. Write $C=1+\kappa$ of depth $\delta$. Each nonzero $\gamma$ in the intersection must be a unit. We recall a precise consequence of C27 `uniform.md` §3:
$$
   n\le2m \quad\Longrightarrow\quad
              n\ge\min(\delta,m),\qquad n\equiv\delta\bmod3.       \tag{1}
$$
Here are details. Write a ratio representing a class of depth $n$ as $H=V^3(1+s)$, $v(s)=n$. Use
$$
    H(1+H)/V^3-(1+V)^3
       =-3V(1+V)+(1+2V^3)s+V^3s^2.
$$
At negative valuation invert $H$, preserving the label, and apply the positive case. At positive valuation the label has depth $n$ for $n\le2m$. At a unit with residue $-1$, put $j_0=v(1+V)$. A unit label needs $3j_0<n$ and then its depth is $n-3j_0$. At any other residue except $1$ the depth for $n<2m$ is $n$. For residue $1$ the only possible leading grades below $2m$ are $2n$ and $n+3v(V-1)$, with distinct residues modulo three and the latter occurring only when the coefficient has valuation below $2m$. In particular if $n<\min(m,\delta)$ both ratios for $c,-c$ must have residue one. This is impossible by C27's product calculation, which works also when $\delta\le m$: write them $RV_*,R^{-1}V_*$ with $R=A^3$ of residue one and $V_*=V^3(1+s)$ representing the common class. Then $R+R^{-1}+V_*+V_*^{-1}$ is a cube. Subtracting $(A+A^{-1}+V+V^{-1})^3$ gives first grade $\min(2n,n+3v(V-1))<2m$ prime to three, impossible. If $n<m$ and $n\ge\delta$, only $n$ or $n-3j_0$ are possible as label depths $\le n$. If $m\le n\le 2m$ and $\delta<2m$, the same displayed equation permits only depths congruent to $n$ modulo three below $2m$. For $\delta=2m$, $m\le n<2m$ and $n\equiv m$, residue one is necessary and the term $-3V(1+V)$ must lead. The divided leading residue at grade $2m$ is then fixed and nonzero, impossible for the two inverse labels. At $n=m$ one must also include the term $V^3s^2$. Its leading residue is identical for the two ratios since both have residue one and their quotient is a cube, while the leading coefficient of $1+2V^3$ cannot have valuation $m$ since $3\nmid m$. Thus the same impossibility holds. This proves (1), with the flex cases immediate.

At least one of $\gamma\pm c$ has depth $\min(n,\delta)$, taking $n=\infty$ for $\gamma=0$. Its depth is congruent to $\delta$ by (1). The possible valuation residues for $T$ and $M$ are each $0$ or $\delta$ by the first scalar observation. Since $M=T+u$ and $v(u)=m$ modulo three, the possibilities are
$$
\begin{array}{c|ccc}
 \delta \bmod3&T&M&M_0\\ \hline
 m &0&m&-m\\
 -m&-m&0&m .
\end{array}
$$
Thus a nontrivial $\gamma$ has $n\equiv-\delta\bmod3$ and $n>2m$. Both paired classes have depth exactly $\delta$.

There is a useful lower bound on $n$ when finite. Take $G=1+z$ representing $\gamma$ with $v(z)=n$. Since $\gamma\in W(c)$ use $H=G A^3$ and put $\rho=A/(1+A)$. If $A=-1$, or $j_0=-v(\rho)>0$ with $3j_0>n$, the label is nonunit. Otherwise
$$
                   c=\big[G(1-3\rho(1-\rho)+z\rho^3)\big].
$$
If $\rho$ is integral then $\delta\ge2m$. Otherwise the two candidate grades of the parenthesis are $2m-2j_0,n-3j_0$. The latter cannot be strictly smaller since its residue is $n$ modulo three, distinct from $\delta$. Hence $j_0\le n-2m$ and
$$
              \delta\ge2m-2j_0\ge6m-2n .
$$
Equality at both inequalities would force $\delta\equiv n$ modulo three. Thus $n>3m-\delta/2$.

If $\delta\equiv m$, write $H_1,H_2$ for the paired representatives of $\gamma+c,\gamma-c$, and $X_i=1+H_i$. Both $X_i$ have valuation $\delta$ by the first scalar observation. The two $X_i$ have opposite leading digits since the product of the two $H_i$ represents $2\gamma$ of depth $>2m$, and $\delta$ is prime to three. Thus $D=H_1H_2-1$ has valuation $>\delta$. On taking the ratio of their labels one obtains
$$
             2w=-2\gamma-[1+D/X_1].
$$
But $1+D$ is $G^2$ times a cube. At grades at most $m+\delta<3m$, $D$ can first be nonzero only at grade $n$ or a multiple of three. Subtraction of $\delta$ from either gives a nonmultiple of three. Thus to give grade $m$ one must have $v(D)=n=m+\delta$, since $m+\delta$ is not divisible by three.

Finally suppose $\delta\equiv-m$. Use the same sign $c$ for the two paired ratios by inverting the second, so $H_i=C G^{\pm1} A_i^3$. For a flex label the same class can be obtained by taking the ratio sufficiently small or large. Put $\rho_i=A_i/(1+A_i)$ and $d=\max(0,-v\rho_1,-v\rho_2)$. The unit labels require $3d<\delta$. Up to the prefactors $CG^{\pm1}$, the labels are represented by
$$
     B(\rho_i)+C(G^{\pm1}-1)\rho_i^3,\qquad
                B(x)=1-3x(1-x)+\kappa x^3 .
$$
For the following estimate I use C27's difference identity:
$$
  B(y)-B(x)=3(y-x)(-1+x+y+\kappa xy)+\kappa(y-x)^3.
$$
If $h=v(\rho_2-\rho_1)$, the first term has valuation at least $2m+h-d$. When that bound is at most $m$, the second term has strictly smaller valuation since $h\le d-m$ and $4m-\delta-3d>0$. Hence any leading difference at grade at most $m$ from $B$ alone has grade $\delta+3h\equiv-m$ modulo three. This cannot give the required grade $m$. In particular $\gamma\ne0$ and $n-3d\le m$. If $n-3d<m$, the corrections have leading difference of grade $n-3d$ unless both $\rho_i$ have valuation $-d$ and opposite leading residues. In that exceptional case $h=-d$ and the $B$ difference has grade $\delta-3d<n-3d$, since $2m-2d>\delta-3d$. In the other cases the competing leading grades $n-3d$ and $\delta+3h$ are distinct modulo three, and neither is zero modulo three. Thus a grade below $m$ cannot disappear. This proves $n=m+3d<m+\delta$.

Combining the strict lower bound with $n\le m+\delta$ gives the asserted $\delta>4m/3$. The calculation does not exclude the resulting deeper classes. The earlier obstruction for $\gamma=\pm w$ applies in particular there.


## The scalar bound is sharp in the residue $\delta\equiv m\bmod3$

The following local construction shows why the scalar argument alone stops at $4m/3$. It also gives actual paired points in the conic family, with no offset assertions. It does **not** establish the full mixed branch test $(w,\gamma)\in W_B$.

Allow $m$ prime to three as above, and any integer
$$
                    4m/3<\delta<2m,\qquad \delta\equiv m\bmod3.
$$
Write $a$ for the norm-one representative of $w$ from above, $a=\zeta^\epsilon(1+O(\mathfrak m^{3m}))$. Take any $t$ of valuation $\delta$ representing $u$. Such a $t$ exists since $v(u)\equiv m$. In the nonsplit situation require also that $t$ belong to the ground field before adjoining $\zeta$, so $\delta$ must be even if that step ramifies. Write $B_*=a$ and $m_{\rm conic}=t$ in reverseconic:inverse. Then
$$
 H=(t^2-1)/(1+t a),\qquad H'=(t^2-1)/(1+t/a).
$$
Use $c=([H]+[H'])/2,\ \gamma=([H]-[H'])/2,\ M=c+[t]$. The same definitions work if already over the split quadratic algebra, treating the formulas as the two components. The two ratios give actual points with the required paired labels because
$$
 (1+H)(1+H')=t^2,\qquad H'(1+H)/(t H)=a.
$$
Thus $\gamma\pm c\in W(M\pm w)$ using the negative second point, and $T=M-u=c$ gives $c\in W(T)$ by the torsion line.

Explicitly,
$$
        c=[1-t],\qquad \gamma=[1-(a-1)t],\qquad n=m+\delta.
$$
Indeed $(1+ta)(1+t/a)$ can be replaced by $1-t+t^2=(1+t^3)/(1+t)$ in cube classes. The term $t^3$ has valuation $>3m$. This gives the formula for $c$ from $HH'$. Subtracting $c$ from $[H]$ gives $\gamma=[(1+t)/(1+ta)]$, as claimed because $2\delta+m>3m$. The two asserted depths are prime to three.

For the omitted axis note that $\pi=2\zeta+1$ has $\pi^4=9$, and $(a-1)/\pi$ differs from a sign by terms of valuation at least $m$ since $\zeta-1=-\pi\zeta^2$ and $\zeta^2-1=\pi\zeta$. Thus the class of $X_0=t(a-1)$ differs from $M_0=c+u+U$ by a unit of depth $\ge m$. Choose $X$ of class $M_0-\gamma$ with $X/X_0\equiv1$ to depth $m$. Then $[1-X]=\gamma$ since $n+m>3m$. The ratio $H_0=-1+X$ gives $\gamma\in W(M_0)$.

It remains to check $\gamma\in W(c)\cap W(-c)$. Here is a general local observation. Given $G=1+z$ of depth $2m<n<3m$, set $j=n-2m>0$ and suppose a label $C$ has depth $\delta'>6m-2n$. Suppose in addition $n>6m-2n$, automatic in this range. Seek $\rho$ solving
$$
                G(1-3\rho+3\rho^2+z\rho^3)=C .
$$
Put $\rho=3V/z$. After subtracting $C$ and dividing by $27G/z^2$, the equation becomes
$$
                V^2+V^3-(z/3)V+(G-C)z^2/(27G)=0.
$$
This is integral, with simple root $-1$ in the residue field. Thus $v(\rho)=-j<0$. Putting $A=\rho/(1-\rho)$ and $H=G A^3$ gives $[H]=[G]$ and $[H(1+H)]=[C]$ by the identity used above. In our example $n=m+\delta$ and $\delta>6m-2n$ is precisely $\delta>4m/3$. Apply the construction separately for $C=1-t$ and $C^{-1}$.

Hence every displayed scalar condition in this note is satisfied, for example with $m=6r+1$, $\delta$ the least integer above $4m/3$ congruent to $m$ modulo three (in the ramified nonsplit case choose the least such even integer). For large $r$ these ratios tend to $4/3$. These examples are genuine local extensions, obtained for the nonsplit case by taking an Eisenstein extension of $\mathbb Q_3$ of odd degree $m$ and adjoining $\zeta$. The uniform obstruction to $\gamma=\pm w$ is consistent with them since $\gamma$ has depth $m+\delta$.


## P. The full branch eliminates every remaining depth below $3m/2$

Continue with the same $F,m,\delta$ and simultaneous conditions for arbitrary $\gamma$. We now use the **mixed coordinate** of the local CM branch. No equality of the two scalar images, or of either with the pure first image, is assumed. Under the local calculations of C07 §2 and C27 `local-branches.md`, an admissible nontrivial $c$ has
$$
                              \delta>3m/2 .
$$
The equality case is impossible since a nonzero grade below $3m$ must be prime to three.

For the proof let $4m/3<\delta<3m/2$. We have already proved that $\gamma$ is nonzero of depth $n=2m+j$ with
$$
         m-\delta/2< j\le \delta-m,\qquad n\equiv-\delta\bmod3 .
$$
Introduce the integers
$$
 e=\delta+2j-2m,\qquad N=m+j,\qquad r=2\delta+3j-3m .
$$
Then $0<e<\delta/3$, $\delta/2<r<N\le\delta$, and $3\nmid(m-j)$ since $n\not\equiv0\bmod3$. The goal is to compare two local subspaces at grade $r$.

### 1. Gaps in the sum of the scalar spaces

For $C=1+\kappa$ of depth $\delta$ set $L=W(c)+W(-c)$. In the open interval $(\delta/2,\delta)$ the only possible depths in $L$ are
$$
                   \delta-3l,\qquad 2\delta-9l \quad(l>0).
                   \tag{P1}
$$
In particular $r$ does not occur. It is congruent to $-\delta$ modulo three and $r=2\delta-9l$ would require $m-j=3l$.

Here are the details including the possibility of cancelling the two leading digits. First consider the separate spaces. A nonzero depth $b<\delta$ in either one must come from $H=V^3(1+s)$ with $V\equiv1$ modulo the maximal ideal and $v(s)=b$, by (1) and its proof above. More directly, the other cases of the ratio calculation give a depth at most $b$ for the label. The minimum of $2b$ and $b+3v(V-1)$ must be $\delta$, since any smaller minimum would be prime to three, and the terms involving $3$ have valuation at least $2m>\delta$. The two candidates cannot tie below $2m$. Thus $b\ge\delta/2$. At $b=\delta/2$ the leading residue of $s$ must solve a fixed nonzero square equation, with opposite right sides for the two labels. Their possible nonzero solution lines are independent over $\mathbb F_3$ since no element of $\mathbb F_3$ squares to $-1$. For $b>\delta/2$ only $b=\delta-3l$ is possible, with $l=v(V-1)>0$.

For each such $l$, choose $B$ of valuation $l$, and write $V_\pm=1\pm B$. Define
$$
 D(V)=\frac{1+2V^3}{(1+V)^3},\qquad E(V)=\frac{V^3}{(1+V)^3},
 \qquad Q(V)=\frac{V}{(1+V)^2}.
$$
Take $s_\pm$ solving
$$
 D(V_\pm)s_\pm+E(V_\pm)s_\pm^2
               =C^{\pm1}-1+3Q(V_\pm).
 \tag{P2}
$$
This is exactly $H(1+H)=C^{\pm1}(V_\pm(1+V_\pm))^3$ with $H=V_\pm^3(1+s_\pm)$. Since $vD=3l$ and $\delta>6l$, division by a uniformizer power of grade $\delta$ after scaling $s_\pm$ to grade $b$ gives a nonzero linear residue equation. Hensel gives solutions with the same leading residue proportional to the inverse cube of the leading residue of $B$. Choose $B$ so its inverse leading residues range over an $\mathbb F_3$-basis of the residue field. These solutions give the full grade $b$ separately on each side.

Compare them by adding the equations. The estimate $v(D(V_+)+D(V_-))\ge\min(6l,2m)$ follows by reducing the cubic expressions modulo $3$ and adding the fractions in $B^3,-B^3$. Thus its product with $s_-$ has valuation at least $\delta+3l$, since $6l<\delta$. Also $C+C^{-1}-2$ has valuation $2\delta$ and the terms $3Q$ have valuation at least $2m$. Use the following two comparisons:
$$
 \begin{array}{ll}
 2b\ge\delta+3l &: \ 3l\le\delta/3,\quad\delta+3l\le4\delta/3<2m,\\
 2b<\delta+3l &: \ 2b<4\delta/3<2m .
 \end{array}
$$
Consequently if $2b\ge\delta+3l$, the matched difference $s_+-s_-$ vanishes to depth at least $\delta$. If $2b<\delta+3l$, the two square terms add with nonzero leading coefficient. Then $s_+-s_-$ has depth exactly $2b-3l=2\delta-9l$ with residue proportional to the inverse ninth power of the leading residue of $B$. The same depth and residue statements apply to $(1+s_+)/(1+s_-)-1$. The inverse ninth powers form a basis too, by Frobenius. These grades are distinct for different $l$ and distinct modulo three from the original grades $\delta-3l$.

Taking one copy of every separate basis and replacing the other by these matched differences now gives a family with independent nonzero leading residues at each grade below $\delta$. If a depth $\delta/2$ occurs, include one representative from each side on which it occurs, independent as noted above. This spans the image of $L$ modulo depth $\delta$ by elimination in the separate spaces. Therefore no further grades can occur, proving (P1).

### 2. The mixed product on the cubic extension

Let $\alpha^3=C$, $D_*=F(\alpha)$, $\xi=\alpha-1$ and use the integral valuation on $D_*$, normalized to triple the original one. Then $v_{D_*}(\xi)=\delta$. By C27 `uniform.md` §2, a class of depth $b<\delta$ in $F$ restricts to depth
$$
                       R(b)=6m+3b-2\delta.               \tag{P3}
$$
A class of depth at least $\delta$ restricts to depth at least $6m+\delta$. In particular every class in $F$ of depth greater than $r$ restricts to depth greater than $R(r)$. These estimates follow by expanding a unit in powers of $\kappa$ times cubes and using $\xi^3=\kappa-3\xi\alpha$ in the approximating cube, as in the cited proof.

Write $G=1+z$ of depth $n$ for $\gamma$ and use the two Hensel solutions above with labels $C_\pm=C^{\pm1}$. Put $q=z/3$, $\mu_\pm=(G-C_\pm)/G$, and write $u_\pm=1/\rho_\pm=q B_\pm$. Thus
$$
 B_\pm+1-q B_\pm^2+(\mu_\pm q^2/3)B_\pm^3=0,\qquad B_\pm\equiv-1 .
$$
Indeed $v(q)=j$ and $v(\mu_\pm q^2/3)=e>0$. The difference $B_+-B_-$ has exact valuation $e$ since substituting one solution in the other equation gives that valuation and their divided difference is a unit. Set
$$
 A_\pm=u_\pm/(u_\pm-1),\quad
 X_\pm=(C_\pm/G)A_\pm^3,\quad
 Z_\pm=-\alpha^{\pm1} A_\pm(A_\pm-1).
$$
These are points with $H_\pm=-1+X_\pm=G(A_\pm-1)^3$, $H_\pm(1+H_\pm)=-Z_\pm^3$ and scalar class $\gamma$. Their $Z$ coordinates divided by $\alpha^{\pm1}$ lie in $F$, as required. One has $vA_\pm=j$ and $v(A_+-A_-)=j+e$.

In the coordinates of C27 `local-branches.md`, $X f_R=1+\zeta^2 X-\pi Z$ with $\pi=2\zeta+1$. Dividing this expression for the two points by $(1+A_\pm)^3$ gives
$$
 V_\pm+\alpha^{\pm1}U_\pm,\qquad
 U_\pm=\pi\frac{A_\pm(A_\pm-1)}{(1+A_\pm)^3},\qquad
 V_\pm=1+(\zeta^2 C_\pm/G-1)\frac{A_\pm^3}{(1+A_\pm)^3}
                         -\frac{3A_\pm}{(1+A_\pm)^2}.
$$
Here $vU_\pm=N$, $v(U_+-U_-)=N+e$ and $v(V_\pm-1)\ge\min(m+3j,2m+j)>N+e$. For the last inequality use $e<2j$ and $e<m$. For the difference of the $U$'s the rational function multiplying $\pi$ has unit derivative at zero.

Their product is
$$
 (V_++U_+)(V_-+U_-)
       + \xi(U_+V_--U_-V_+)
       +(\xi^2/\alpha)U_-V_+ .
$$
The first term belongs to $F$ and is congruent to $1$ to depth $N>r$. Thus its class restricts to depth strictly above $R(r)$. The second has exact valuation $\delta+3N+3e=R(r)$ in $D_*$. The last has valuation $2\delta+3N>R(r)$ because $e<\delta/3$. Since $R(r)$ is prime to three and below the cutoff, the product has precisely that depth modulo cubes. Removing the two $X$ factors has no effect, as $[X_\pm]$ restricts to $-\gamma$ of input depth $n>r$.

Finally the mixed-coordinate calculation of C27 `local-branches.md` requires
$$
                  [f_R(P_+)f_R(P_-)]\in\operatorname{res}_{D_*}L
$$
whenever $\gamma$ occurs as second coordinate of a branch boundary. Only necessity is used. The middle displacements of a compatible pair cancel, and changing either point at fixed scalar value changes the restricted character by a class from its own scalar space. Thus the sum $L$ is appropriate also for unequal scalar spaces. But by (P1) and (P3) this sum has no restricted class of depth $R(r)$. This contradiction proves the strengthened assertion.


## Q. Excess over the two scalar spaces at intermediate depths

This part does not require any of the conic, the fixed character $w$ or the surface shifts $u,U$. Let $F$ contain $\zeta$, $v_F(3)=2m$, $3\nmid m$. In the nonsplit case $F/F_0$ is the quadratic extension obtained by adjoining $\zeta$, and $c$ belongs to $F_0^\times/F_0^{\times3}$. Write $X(c)$ and $Y(c)$ for the sign and ordinary scalar groups, identified with the invariant and anti-invariant parts of $W(c)$ respectively. In the split case both are $W(c)$. Write $P_X$ for the pure first sign space of the branch and $f$ for the absolute residue degree of $F_0$ or of $F$ in the split case.

**Claim.** Suppose $3m/2<\delta<2m$ and put $a=2m-\delta$. Make the finite list
$$
                 \mathcal J=\{j\in\mathbb Z:a/2<j<a,\ j\not\equiv m\bmod3\}.
$$
In the ramified quadratic case retain only odd $j$. Then
$$
                 \dim P_X/(X(c)+X(-c))\ \ge\ f\,|\mathcal J|.      \tag{Q1}
$$
In particular this quotient is nonzero whenever $a\ge4$, except possibly in the ramified quadratic case $a=6$, $m\equiv2\bmod3$. The rank claim only concerns this quotient. An additional discrepancy between $X(c)$ and $X(-c)$ is not included on its right side.

**Proof.** Fix $j$ on the list. Every class of depth $n=2m+j$ lies in both scalar spaces by the general Hensel argument of O, since $\delta>6m-2n$. In particular every ordinary class of this depth lies in $Y(c)\cap Y(-c)$. For the product calculation of P §2 take
$$
            e=\delta+2j-2m,\quad N=m+j,\quad r=2\delta+3j-3m.
$$
Then $0<e<a<\delta/3$ and
$$
               \delta/2<r<3m-\delta,\qquad r<N<3m-\delta<\delta.
$$
That calculation works verbatim for all such $j$ and gives the mixed product depth $R(r)$ over $D_*$. It made no assumptions on the leading residue of $G$.

The only detail to recheck is (P1) at $r$. For this range of $\delta$, truncate the sum of scalar groups at depth $3m-\delta$ instead of $\delta$. In the separate groups the same bases with $b=\delta-3l>\delta/2$ work up to this cutoff. For $b<m$, adding (P2) still gives a matched difference of exact depth $2b-3l=3b-\delta$ with the indicated independent residues. Indeed $2b<2m$, $3b-\delta<3m-\delta<\delta$. For $b\ge m$ the difference has depth at least $\min(\delta,2m-3l,2b-3l)\ge3m-\delta$. The possible grades below the cutoff are therefore still only $\delta/2$, $\delta-3l$ and $2\delta-9l$. These cannot equal $r$ because $j\not\equiv m\bmod3$. Thus every such ordinary class fails the mixed test.

For each retained $j$, the ordinary part of the grade $2m+j$ has dimension $f$. In the unramified quadratic case use a ground-field uniformizer and the trace-zero residue subspace. In the ramified quadratic case the involution on that grade is $(-1)^j$, using a uniformizer of trace zero. Since the involution has order prime to three, the projection onto the anti-invariant subspace lifts each residue basis to classes of the same depth. Taking all these lifts gives a subspace of dimension $f|\mathcal J|$ in the ordinary intersection. Every nonzero combination has one of the tested depths, hence the subspace meets the ordinary second projection trivially. The latter is the annihilator of $P_X$, and the ordinary intersection is the annihilator of $X(c)+X(-c)$, by cross duality. This proves (Q1).

For the last assertion, $a=4$ always permits $j=3$. For $a\ge5$ there are at least two consecutive integers before the oddness restriction. In the ramified quadratic case $a$ is even and for $a\ge8$ there are at least two consecutive odd integers, so the assertion follows. At $a=6$ only $j=5$ is odd in the interval, giving the stated exception.

**Further consequence for an actual $\gamma$.** With the conic hypotheses of O, if $3m/2<\delta<2m$ the forced depth $n=2m+j$ from O must satisfy $j\ge2m-\delta$ by the same proof, including the exceptional arithmetic ranges when a list is empty. Equivalently $n\ge4m-\delta$. When $\delta\equiv -m\bmod3$ this inequality is strict since $2m-\delta\equiv0$ and $j\equiv-m\bmod3$. The construction of O has $\delta\equiv m$ and $j=\delta-m>2m-\delta$, so this does not exclude it above $3m/2$.


## R. Every intermediate depth in a ramified quadratic completion has strict excess

Assume the residue degree $f$ is prime to three and the quadratic extension $F/F_0$ adjoining $\zeta$ is ramified. Continue with $3\nmid m$ and $3m/2<\delta<2m$. Then
$$
                            P_X\ne X(c)+X(-c).                \tag{R1}
$$
Together with P, this shows that a nonzero local conic solution at $\delta<2m$ in this setting necessarily has a strict excess over the sum of the two scalar groups. Here $m$ is odd, because restriction from $F_0$ doubles absolute valuations and $-3$ has odd valuation there. The depth $\delta$ of the invariant class $c$ is even, hence so is $a=2m-\delta$. If a representative is needed to that exact depth in $F_0$, project a representative in $F$ using the norm and square the result. On any nontrivial graded piece below the cutoff, the invariant sign part has dimension $f$ in even grades and vanishes in odd grades.

By Q we need only treat $a=2$ and $a=6$, $m\equiv2\bmod3$. At $a=2$ one necessarily has $m\equiv2$ as well, since otherwise $3\mid\delta$. In this case $\delta\equiv m\bmod3$.

### 1. The endpoint $a=2$

In fact whenever $m<\delta<2m$ and $\delta\equiv m\bmod3$, the image of $X(c)+X(-c)$ at depth $2m$, using the coefficient of $3$ to identify that grade with the residue field, belongs to the trace-zero subspace. Here and below a statement about the image at a grade means the intersection with the filtration step followed by projection to the graded piece.

To see this, determine bases through grade $2m$. In each separate group, only the possible square-root grade $\delta/2$ and the grades $b=\delta+3i$ are possible below or at $2m$. This follows from the scalar ratio calculation above, including for $b=2m$ since the required label has lower depth $\delta$. Only even $b$ matter, so $b=m$ cannot occur in either separate sign basis. At $\delta/2$ the two possible residue lines are independent as before.

For $b=\delta-3l\in(\delta/2,\delta)$ even, take $V_+=(1+B)/(1-B)$, $V_-=1/V_+$ in (P2), with $B\in F_0$ of valuation $l$, necessarily even. The basis argument is unchanged. This choice also gives $Q(V_+)=Q(V_-)$ and $D(V_+)+D(V_-)$ divisible by $3$. Adding (P2) shows that the matched difference has exact depth
$$
 \begin{cases}
                 3b-\delta & b<m,\\
                 2m-3l=b+2m-\delta & b>m .
 \end{cases}
$$
Indeed the first case has leading numerator the sum of the squares, and the second the sum of the $3Q$ terms. The denominator has valuation $3l$. Their leading residues range over bases by inverse ninth powers or inverse cubes respectively. These difference grades lie strictly below $2m$, belong to the residue class $-\delta\bmod3$, and the two rows do not overlap since one is below $3m-\delta$ and the other above it. No cancellation between any of them or the original grades is possible.

For $b=\delta+3l<2m$ with $l>0$, choose $T\in F_0$ of valuation $l$ and let $X(x)$ be the small solution of $X(1-X)=x$. It is a power series over $\mathbb Z_3$ starting with $x$. The two classes
$$
                  [1-X(T^3 C^{\pm1})]
$$
are in the separate groups, using the ratio $-1+X(T^3 C^{\pm1})$. For $V(x)=1-X(x)$ one has $V(T^3)/V(T)^3\equiv1$ to depth at least $2m+l$ by reduction of the power series modulo three. Therefore the indicated classes have opposite leading residues of grade $b$, ranging over all residues since the leading coefficient is proportional to that of $T^3$. Their sum vanishes above $2m$ since
$$
             V(T^3 C)V(T^3 C^{-1})/V(T^3)^2
                         \equiv1\pmod{\mathfrak m^{2\delta}},
$$
by the symmetric expansion in $C-1$. Here “vanishes above $2m$” means that the class admits a representative congruent to one to depth strictly greater than $2m$.

Finally the grade $b=\delta$ is spanned by $c$ itself and solutions of (P2) with $V_+$ of unit residue different from $\pm1$ and $V_-=1/V_+$. To verify this let $x=(1+\overline V_+)/(1-\overline V_+)$ in the residue field, with the bar denoting reduction only in this formula. Then $D(V_+)$ reduces to $x^{-3}$, so the leading residues are proportional to $x^3$. These $x$ run through the nonzero residues other than $\pm1$, supplied already by $c$. Choose a basis including $c$. At each matched pair the difference has depth at least $2m$. On dividing by $3$ its leading coefficient at that grade is
$$
                        2Q(V_+)/D(V_+)\equiv 2(x^3-x).
$$
In fact the square terms have higher valuation and $D(V_+)+D(V_-)$ is divisible by $3$. This residue has trace zero. For the representative $c$ use the same class on both sides. The preceding bases exhaust the two sign groups through grade $2m$ by elimination, proving the trace claim.

Now use the unramified ordinary test $y=[1-\pi^3]$ of C27 `uniform.md` §4. It lies in both scalar groups and is nonzero since $3\nmid f$. The mixed product on $D_*$ is represented by
$$
                     7+3(\alpha-1)^2/\alpha .
$$
The correction has valuation $6m+2\delta>8m$ on $D_*$. A class restricting to this depth-$8m$ value would have to have grade $2m$ in $F$, possibly after adjustment by $c$. Indeed (P3) and the restriction formula $R(b)=6m+b$ for $b>\delta$ in C27 §2 give this assertion, including injectivity on that grade. In particular its residue must agree with that of $7$, namely $2$ in the normalization just used. This has nonzero trace. Since the target is sign, a possible preimage in the full sum may first be projected to the sign component. The obstruction therefore excludes $y$ from the ordinary second projection and proves (R1).

### 2. The exception $a=6$, $m\equiv2\bmod3$

Here $m\ge17$ since $m$ is odd and $a<m/2$. Take $j=9$, $n=2m+9$, $N=m+9<\delta$. Every nonzero ordinary class of grade $n$ is common to the two scalars by the Hensel construction. In the product formula of P §2 one has $e=12$. The first, ground-field term now has exact depth $N$, because $U_\pm$ have the same nonzero leading coefficient there and $3\nmid N$. The other two terms have higher valuation than $R(N)$ in $D_*$, since
$$
          3N+\delta+3e-R(N)=6(j-a)>0,\qquad
          3N+2\delta-R(N)=4\delta-6m>0 .
$$
Thus this test contributes a mixed value of grade $N$ before restriction.

That grade is absent from the sign sum. Indeed $\delta/2=m-3$, and the only even separate grades strictly between $\delta/2$ and $N$ are $b=m-1,m+5$. The possible square-root grade has independent residue lines. The reciprocal choices in (P2) give matched differences of respective grades $m+3$ and $m+11$, by exactly the computation of §1. The former has independent leading residues and the latter lies above $N$. Neither separate space has grade $N$, which is in the wrong residue class. This proves the gap through $N$, hence (R1), here with quotient dimension at least $f$.


## S. The first coordinate excludes the entire residue $\delta\equiv m$

Assume the conic and branch hypotheses of O, together with the local CM description of C07 §2 and C27 `local-branches.md` including its tangent formulas. This argument works **without** any equality of the two scalar groups or control of the size of the pure first projection. It shows that
$$
                 3m/2<\delta<2m,\quad \delta\equiv m\bmod3
                    \quad\Longrightarrow\quad
                 (w,\gamma)\notin W_B .
$$
Here and below $\gamma$ must satisfy the scalar conditions of O. Thus the exclusion is for the required pair of branch coordinates, not for all possible second coordinates. Computation in a degree-fourteen completion with $m=7$, $\delta=13$ suggested the proof.

### 1. Depths and the third displacement

Put
$$
 a=2m-\delta,\quad j=m-a,\quad n=2m+j=m+\delta,\quad
 b_*=m-2a=2\delta-3m .
$$
We have $0<a<m/2$, $a\equiv m\bmod3$, and $0<b_*<\delta/2$. By O, $\gamma$ has exact depth $n$. Use representatives $C=1+\kappa$, $G=1+z$ of $c,\gamma$, respectively, of the stated depths. Write
$$
 D=F(\alpha),\quad M=F(g),\quad N=DM,\qquad
                     \alpha^3=C,\quad g^3=G .
$$
The classes are independent because their depths differ. Use integral valuations in all fields. By C27 `uniform.md` §2, for input depths $0<b<\delta$ restriction to $D$ has depth $R_D(b)=6m+3b-2\delta$. For $b>\delta$ the formula is $6m+b$. The class of $G$ has depth $9m-a$ in $D$. Thus a class in $D$ of depth $d<9m-a$ has depth $2a+3d$ after restriction to $N$. A deeper class than $d$ has strictly greater restricted depth, including the possible restriction kernel. We use the thresholds
$$
          d_0=6m-2\delta=2m+2a,\qquad
          d_*=R_D(b_*)=5m-4a=3j+\delta,\qquad
          D_*=2a+3d_*=15m-10a.
$$
In particular $d_0<d_*$, and a class in $F$ of depth $>b_*$ restricts to a class above $D_*$ in $N$. The grades $d_0,d_*,D_*,b_*,n,\delta$ are prime to three.

Choose points $P_\pm$ of scalar value $\gamma$ on the two twists, as in P §2. Over $D$ their coordinates are
$$
        H_\pm=G(A_\pm-1)^3,\qquad
        Z_\pm=-\alpha^{\pm1} A_\pm(A_\pm-1).
$$
The formulas of P give
$$
 v_F(A_\pm)=j,\qquad
 v_F(A_+-A_-)=j+e,\qquad e=\delta+2j-2m=2m-3a>0.
$$
The product $[f_R(P_+)f_R(P_-)]$ has depth at least $6m+\delta$ in $D$. In fact $N$ in the notation of P §2 was $m+j=\delta$ here, so the ground-field part has depth at least $\delta$ before restriction. The two other terms have valuations at least $4\delta+3e$ and $5\delta$, both strictly greater than $6m+\delta$ since $a<m/2$. The removed $X_\pm$ have class $-\gamma$ after restriction and do not affect this bound.

For clarity, the mixed first-coordinate test we will use is as follows. If $(w,\gamma)$ is Kummer on the branch, there are points $B_\pm$ on the respective scalar twists of classes $x_\pm$ such that
$$
 \begin{split}
 [f_R(P_+)f_R(P_-)]+\operatorname{res}_D(x_++x_-)&=0,\\
 \left[\frac{f_R(Q_+)}{f_R(Q_-)}\right]
       +\operatorname{res}_{N/D}\left[\frac{f_R(B_+)}{f_R(B_-)}\right]
                           &=\pm\operatorname{res}_{N/F}w
                                   \pmod{\langle\operatorname{res}_{N/F}[\zeta]\rangle}.
 \end{split}                                                     \tag{S1}
$$
In this display $Q_\pm$ are $\lambda$-inverses of $P_\pm$ over $N$. The first line forces $x_++x_-$ to have depth at least $\delta$ in $F$ by the strict growth of the restriction function below that point. For the second line, use C27's displacement description. A compatible pair of scalar points differs from $P_\pm$ by $\lambda B_\pm$. Over $D$ their middle shift is $x_++x_-$. Over $N$ one takes first divisions $Q_\pm+B_\pm$ and reads the bottom displacement using the second tangent of their $\lambda^2$ divisions. That tangent is additive modulo cubes by the Weil pairing description. The first coordinate is the difference of the two bottom entries. The only ambiguity in the chosen first divisions is adding a multiple of the kernel point $T=P_0$, with $f_R(T)=-\zeta$. This accounts for the indicated ambiguity, which has no effect at depths $\le D_*$. An overall sign or the simultaneous replacement of $(w,\gamma)$ by its negative is harmless.

### 2. The slope before corrections

Choose $q_\pm=g(1-A_\pm)$, so $q_\pm^3=-H_\pm$. Formula (C) of C27 `local-branches.md` gives
$$
                 f_R(Q_\pm)=
           \pi\,\frac{1-\alpha^{\pm1} A_\pm/g}{g(1-A_\pm)-1}.
$$
The denominator ratio is in $M$ and differs from $1$ to depth at least $3e$ in $M$, since $v_F(g-1)=n/3>j$ with valuation extended rationally. The restriction of a base class of depth $b_*$ to $M$ has depth $2a+3b_*=3m-4a$. This is less than $3e$ since $3m>5a$. Its subsequent restriction to $N$ has depth $D_*$ by the tower through $D$. Equivalently the depth of $C$ in $M$ is $6m-a$, so the restriction formula for smaller depths is $6m+2a+3d$. Thus the denominator ratio contributes strictly above $D_*$.

In the numerator ratio replace $g$ by $1$. The errors have valuation at least $9j+3n=18m-12a>D_*$ in $N$. The remaining ratio belongs to $D$. Its difference from $1$ has leading term
$$
                  -(\alpha-1)A_+ +(\alpha^{-1}-1)A_- .
$$
Indeed $A_+-A_-$ has $D$-valuation $3j+3e>3j+\delta$ since $e>\delta/3$, while the two displayed leading residues add and do not cancel. Hence its depth in $D$ is precisely $3j+\delta=d_*$, prime to three. It follows that
$$
                    \left[f_R(Q_+)/f_R(Q_-)\right]
                   \text{ has depth exactly }D_*\text{ in }N.       \tag{S2}
$$

### 3. A restriction on the two scalar corrections

Suppose $x_\pm\in W(\pm c)$ with $x_++x_-$ of depth at least $\delta$. Then either both classes have depth $>2j$, or both have depth $m$ with opposite leading digits.

To prove this, a depth below $\delta$ must coincide for the two corrections, with opposite leading digits. The square-root grade $\delta/2$ is impossible by the independence in P §1. The remaining possibilities are $b=\delta-3l$ with $b>\delta/2$. Use the bases from (P2) with reciprocal arguments $V_\pm=(1\pm B)/(1\mp B)$ as in R. For $b<m$ a matched difference has exact depth $3b-\delta<3m-\delta$. For $m<b<2j$ it has exact depth $b+a<\delta$. The leading coefficients for each such grade are independent by inverse ninth powers or inverse cubes. These grades are strictly increasing with $b$, are all congruent to $-\delta$ modulo three, and in particular differ from every original basis grade. At $b=m$ the matched difference has depth at least $3m-\delta$. For $b>2j$ it has depth at least $\delta$. Equality $b=2j$ is impossible since $3\mid j$.

For detail on the elimination, if the least common depth $b$ is below $m$, the leading nonzero matched difference at $3b-\delta$ cannot be cancelled by any other matched difference of higher input grade, including the $m$ row, or by an unmatched basis element. If the least depth exceeds $m$ and is less than $2j$, apply the same argument at $b+a$. One may organize this by replacing the minus basis by the matched differences, retaining the plus basis. The minimal original grade first forces the two coefficients to cancel in each residue-basis direction. The asserted dichotomy follows.

### 4. Tangents of the corrections

We need only the following estimates on $[f_R(B)]$ in $D$, where $B$ is on one of the two twists and $x$ is its scalar class.
* If $x$ has depth $>2j$, the tangent class has depth $>d_*$.
* In the depth-$m$ case of §3, the ratio $[f_R(B_+)/f_R(B_-)]$ has depth exactly $d_0$.

A class $x=0$ can first be removed from consideration since then $B=\lambda A$ and the tangent class is the restriction of a scalar class of $A$. Every nonzero scalar depth is at least $\delta/2>b_*$ by P §1. This argument also permits the use of any convenient representative of a fixed scalar class, and justifies replacing a flex by a nearby point. For example near the flex with value equal to the label take $H$ of arbitrarily large positive valuation by solving $H(1+H)=-C^{\pm1}Z_0^3$ with $Z_0$ small. The other flex follows by negation.

Write a ratio for $B$ as $H=V^3(1+s)$ with $v_F(s)=b=\operatorname{depth}(x)$ and put $X=1+H$, $Z=\alpha^\varepsilon Z_0$, $\varepsilon=\pm1$, $Z_0\in F$. We can assume $v_F(V)\ge0$ by negating the point, which replaces the ratio by its inverse. Use
$$
                  X f_R(B)=1+\zeta^2 X-\pi\alpha^\varepsilon Z_0.
$$
The denominator $X$ has class $-x$ over $D$, hence is harmless for the depths in question. Also $Z_0$ is integral.

For $b>2j>m$, when $V\not\equiv1$ the numerator with $\alpha^\varepsilon$ replaced by $1$ differs from the unit cube $(V-1)^3$ to depth at least $m$, since $1+\zeta^2 X\equiv 2+V^3$ to that depth. The error from $\alpha^\varepsilon$ is of $D$-valuation at least $3m+\delta>d_*$. When $V\equiv1$, the ratio calculation of P §1 forces $b+3l=\delta$ for $l=v_F(V-1)>0$. Indeed $2b>2m>\delta$ and the label has depth $\delta$. Then $3l<a$. The same comparison with $(V-1)^3$ now gives relative ground-field depth at least $m-3l>b_*$ and an error in $D$ of valuation at least $3m+\delta-9l>d_*$. This proves the first estimate.

Finally suppose the two scalar classes have depth $m$. For either one we must have $V_\pm\equiv1$ with $3v_F(V_\pm-1)=\delta-m=j$. Their leading $(V_\pm-1)^3$ residues at this grade are **equal**, since their scalar leading residues at depth $m$ are opposite and the labels have opposite leading residues at $\delta$. Indeed (P2), or the same leading digit computation with equality only modulo cubes, gives the leading term of the label as a common unit times $(V_\pm-1)^3 s_\pm$. If using (P2) directly, take its matched basis for the one prescribed leading residue on either side. Any point with that leading residue differs by one of larger scalar depth, which contributes above $d_0$ by the same estimates with $3l<j$.

Both $Z_{0,\pm}$ have the same nonzero residue since their cubes reduce to $-H_\pm X_\pm$ and $H_\pm\equiv1$. The numerator with $\alpha^\varepsilon$ replaced by $1$, divided by $(V_\pm-1)^3$, has base depth at least $m-j=a>0$. So this part has depth strictly above $d_0$ after restriction. The remaining relative corrections are
$$
                   \frac{-\pi(\alpha^{\pm1}-1)Z_{0,\pm}}
                              {(V_\pm-1)^3}
$$
at their leading grade $3m+\delta-3j=d_0$. The residues are opposite, hence subtracting in the tangent ratio gives a nonzero residue. This proves the second estimate.

By (S2) the first term in the second line of (S1) has depth $D_*$. The correction now has depth strictly greater than $D_*$, or exactly $2a+3d_0<D_*$. Neither permits the sum to have depth greater than $D_*$. But $w$ and $[\zeta]$ have depth $m>b_*$. This contradiction proves S.


## T. The other residue $\delta\equiv -m$ and the boundary

Under exactly the assumptions of S, **all** nonzero choices $c$ of depth $<2m$ are excluded. It suffices by P and S to treat
$$
         3m/2<\delta<2m,\qquad \delta\equiv -m\bmod3 .
$$
We include the preliminary calculation for the boundary $\delta=2m$. Write
$$
 a=2m-\delta,\qquad n=2m+j,\qquad b_*=j-a,\qquad N_0=m+j.
$$
Thus $a\ge0$ is a multiple of three. By O and Q, $a<j<m-a$ and $j\equiv-m\bmod3$, so $N_0<\delta$ is a multiple of three. The treatment at $\delta=2m$ uses O alone for these relations. As before $0<b_*<\delta/2$. We use the fields $D,M,N$, the points $P_\pm$ and (S1). The two depths to compare are
$$
                d_*=R_D(b_*)=3j+\delta,\qquad
                D_*=2(m-j)+3d_*.
$$
In fact $G$ has depth $6m+n=8m+j$ in $D$ and $d_*<8m+j$. A $D$-class of depth $d$ below this threshold has depth $2(m-j)+3d$ in $N$. In the other tower $C$ has depth $6m+3\delta-2n$ in $M$, and a base class of depth $b_*$ restricts to depth $R_M(b_*)=6m+3b_*-2n=2m+j-3a$ there.

### 1. The mixed and first terms for arbitrary $j$

In P §2 use $e=2j-a$. The ground-field term of the middle product has valuation at least $N_0$ after subtracting one. Its depth as a class is strictly greater than $N_0$, since $3\mid N_0$. The $\xi$ and $\xi^2$ terms have valuations strictly above $R_D(N_0)$ by the two differences $6(j-a)$ and $4\delta-6m$ as in R §2. Here $R_D(N_0)$ is just the linear expression $6m+3N_0-2\delta$, even though $N_0$ is not itself a grade. For the $\xi$ term it suffices to use $v_F(U_+V_--U_-V_+)\ge N_0+\min(e,m,2j)$, since $\min(e,m,2j)>a$. The $X$ terms are again harmless. Hence the first equation of (S1) forces
$$
                         \operatorname{depth}(x_++x_-)>N_0 .
                                                               \tag{T1}
$$

For the bottom slope use the same expression from S §2. In the denominator ratio, extract the base factor $A_-/A_+$, of depth at least $e>b_*$. Writing $h=(g-1)/g$, the remaining ratio is $(1-h/A_-)/(1-h/A_+)$. Its difference from one has $M$-valuation at least $n+3e-3j=2m+4j-3a$, greater than $R_M(b_*)$. Thus the denominator ratio again contributes strictly above $D_*$.

For the numerators now use
$$
  1-\alpha^{\pm1} A_\pm/g
          =(1-A_\pm/g)
              \left(1-(\alpha^{\pm1}-1) A_\pm/(g-A_\pm)\right).
$$
The ratio of the first factors has ground-field part $(1-A_+)/(1-A_-)$ of depth at least $j+e>b_*$. Its residual correction has $M$-valuation at least $n+3j+3e>R_M(b_*)$. In the second factors replace $g$ by $1$. This changes them only at valuation at least $3\delta+9j+3n>D_*$ in $N$. The two remaining perturbations have opposite leading coefficients of exact depth $\delta+3j=d_*$ in $D$, so the quotient keeps that depth. This proves (S2) with the new $D_*$, including at $a=0$.

### 2. Corrections for $a>0$

If both scalar corrections have depth at least $\delta$, their tangents each have depth above $d_*$ in $D$. In fact in the notation of S §4, $V\equiv1$ is impossible for such a class because $\delta<2m$ and the required label has depth $\delta$. For the other residues the comparison with the cube $(V-1)^3$ gives ground-field depth at least $m>b_*$ and $D$-error of valuation at least $3m+\delta>d_*$, including the flex convention of S.

Otherwise let $b<\delta$ be the least of the two depths. If $b>N_0$, it already exceeds $m+b_*=N_0-a$. If $b<N_0$, by (T1) the two leading scalar residues at $b$ must be opposite. As before the square-root grade $\delta/2$ cannot cancel. There is no depth $m$ in either group since $b\equiv\delta\bmod3$ is required at all the other grades below $\delta$. Depths $b<m$ are also impossible. Indeed the reciprocal matched difference at such a grade gives an independent leading residue at $3b-\delta<3m-\delta=m+a<N_0$. Its residue class modulo three is distinct from the individual grades. All higher matched differences either have larger such grade or, for input $b'>m$, start at $b'+a>m+a$. The elimination of S §3 therefore applies up to the requisite cutoff.

For **each** individual correction at $m<b<\delta$, the ratio has $V\equiv1$ with $3l=\delta-b$, $l=v_F(V-1)$. The leading correction to the tangent, after comparison to the cube $(V-1)^3$, now comes from the term involving $\alpha^{\pm1}-1$. Its $D$-valuation is
$$
                      3m+\delta-9l=R_D(b-m).
$$
Indeed the ground-field part has depth at least $m-3l=b-m+a>b-m$ and hence restricts strictly deeper. Thus if $b>N_0$ all such corrections are harmless. Otherwise the two leading residues of $(V_\pm-1)^3$ at grade $\delta-b$ are equal because both the scalar residues and the labels are opposite. The $Z_0$ residues are equal, so the two tangent perturbations have opposite residues and their difference keeps the displayed depth. Equality to $d_*$ would force $b=m+b_*=m+j-a$, a multiple of three and therefore not a possible grade. The case $b=N_0$ is likewise impossible. This proves the claimed exclusion for $a>0$, since the desired $w$ has depth $m>b_*$.


### 3. The boundary $a=0$ using first divisions

The grade-$2m$ label requires a separate comparison. Retain $j,n,N_0$ as above, now with $b_*=j$. We give the auxiliary calculation in a form that will also apply to deeper labels.

**First-division comparison.** Let $C$ have a class of depth $2m\le\delta<3m$, and consider a scalar point $B$ on one of the twists with label $\pm c$, of scalar depth $m<b<2m$. For $\delta>2m$, necessarily $b\equiv -m\bmod3$ by the scalar label calculation. In all cases $H=V^3(1+s)$ with $v(s)=b$ must have $V\equiv1$, by the scalar calculation in O. If $\delta=2m$, the term $-3V(1+V)$ in the label comparison can already give that grade for either residue of $b$, so **for this paragraph impose $b\equiv-m$ explicitly**. Then there is a base class $K_B$ of depth $b-m$, whose leading residue depends linearly and nontrivially on the residue of $s$, such that
$$
                         [f_R(B)]=\operatorname{res}_D K_B
                    \quad\text{modulo depth }>R_D(b-m).
                                                                  \tag{T2}
$$
For an arbitrary $m<b<2m$ without this congruence, the same computation gives exact $D$-depth $R_D(b-m)$ interpreted as $6m+3(b-m)-2\delta$ even if $3\mid b-m$.

To prove this let $g_s^3=1+s$ over $F$, $M_s=F(g_s)$, $\eta=g_s-1$, so $v_{M_s}\eta=b$. On $D M_s$, taking $q=-Vg_s$ in the explicit first inverse of C27 gives
$$
        [f_R(B)]=[H(Q_B)]
          =\left[\frac{Vg_s+\zeta}{1+\zeta Vg_s}\right].
$$
Indeed the first scalar vanishes there and the remaining $\lambda^2$ coefficient is the $\lambda$ displacement of that first division. The value with $g_s=1$ has base depth at least $m+v_F(V-1)>b-m$. Dividing by this value, the leading term after subtracting $1$ is
$$
                      \frac{1-\zeta}{1+\zeta}\eta=-\pi\eta
                   \quad\text{of }M_s\text{-grade }3m+b.
$$
This follows by taking the difference of the two fractions, since $V\equiv1$. The restriction to $D M_s$ is injective on this grade: the class of $C$ in $M_s$ has depth $6m+\delta$ if $\delta<3m$, which exceeds $3m+b$. The subsequent comparison of restriction degrees gives the claimed depth in $D$, since $1+s$ restricts to $D$ at depth $6m+3b-2\delta$ and
$$
 18m+3(3m+b)-2(6m+\delta)
      =18m+3(3m+3b-2\delta)-2(6m+3b-2\delta).
$$
The unramified or trivial case of $D/F$ is treated separately in U.

When $b\equiv-m\bmod3$ choose $d\in F^\times$ such that $6d^3s/(-\pi)$ has residue one. This is possible since $-m-b$ is divisible by three and the residue field is perfect. Put $K_B=[1+d^3s^2]$. In $M_s$, dividing by the cube $(1+d\eta^2)^3$ yields leading term $6d^3s\eta$ of grade $3m+b$ after subtracting $1$. Indeed $\eta^3=s-3\eta(1+\eta)$, $v_{M_s}(d\eta^2)=b-m$, and every other term has higher valuation. This proves (T2). The normalized leading digit of the representative of $K_B$ after subtracting one is that of $-\pi s/6$, as required.

We next rule out the apparent exceptional grades $b\equiv m\bmod3$ at the boundary **for a matched pair**. At $b\le m$, a class with unit label of depth $2m$ must have $b=m$ and $V\equiv1$, as in O. Its residue $s/\pi$ satisfies
$$
                      (s/\pi)^2\equiv1+(C_\pm-1)/3
$$
by the expansion in (P2), with the equation read in the residue field. For $b=m$ the coefficient of the term linear in $s$ cannot have valuation $m$, and if lower it would give a lower label grade. Opposite leading $s$ residues on the two sides cannot satisfy these equations since $(C-1)/3$ has nonzero residue. For $m<b<2m$ with $b\equiv m$, $V\equiv1$ is again necessary and the linear coefficient cannot have valuation $2m-b$, since the latter is not divisible by three. Thus the label must have $(C_\pm-1)/3\equiv-1$. The two inverse labels cannot both satisfy this. These are the same residue computations as in O, now applied to opposite leading digits rather than identical scalar classes.

By (T1), if either correction has depth $b<N_0=m+j$, both have this depth and have opposite leading digits. By the preceding restrictions $m<b<2m$ and $b\equiv-m$. Then (T2) proves that their tangent ratio has exact depth $R_D(b-m)$ since the two base leading digits are opposite. This is strictly below $d_*=R_D(j)$. If both depths exceed $N_0$, every correction of depth $<2m$ has tangent depth strictly above $d_*$ by the first-division calculation. Equality to $N_0$ cannot occur since this grade is divisible by three.

For completeness, a correction of depth $b\ge2m$ also has tangent depth above $d_*$. When $V\not\equiv1$, or the scalar is zero, use the direct estimate of S §4. In the remaining case $V\equiv1$ use the first-division formula just proved. The ground-field part has depth $>m>j$ and $3m+b>6m+3j-2b$, the depth of a base class of grade $j$ after restriction to $M_s$. The restriction to $D M_s$ preserves this strict inequality relative to such a class because its depth is below that of the adjoining radicand. If $b=2m$ and the two radicands have the same depth, the depth of $C$ in $M_s$ is at least $8m$ or the compositum is already $M_s$, which suffices. If $b=3m$, $M_s/F$ is unramified and the first-division ratio already has depth at least $m$ in $M_s$. The same comparison applies.

This finishes (S1) at the boundary. The correction cannot remove the exact depth $D_*$ from (S2), whereas $w$ and $[\zeta]$ both have deeper restrictions. Thus the only possibilities left by O–T are **$c=0$ or $\delta>2m$**.


## U. Every remaining profile has the fixed pure class

Let $F$ be as before and $c$ a unit label of depth $\delta>2m$, including the unramified grade or $c=0$. In this section no conic condition is assumed. Define $L=W(c)+W(-c)$, and let $P$ be the pure first space of the local CM branch over $F$. Then
$$
       \operatorname{pr}_2 W_B\subseteq U_{2m},\qquad
       U_{m+1}\subseteq P,\qquad [\zeta]\in P,                 \tag{U1}
$$
where $U_i$ means classes of units congruent to one to depth $i$. Consequently $w\in P$ for any ordinary character from $\mathbb Q_3$. In particular, combining O–T with (U1), at every completion of degree prime to three in the hard ramified setting, **the local condition forces $(w,0)\in W_B$**. This follows before adjoining $\zeta$ too by restriction and corestriction. It is a local necessity and does not on its own settle existence of a global pure class over a field also having other completions.

Indeed $W(\pm c)$ consists of units, all of depth at least $m$. A shallower class would have label of depth at most twice its depth by the scalar analysis in O. For $m\le b<2m$ any class of depth $b$ in $W(\pm c)$ must have a ratio $H=V^3(1+s)$ with $V\equiv1$, $v_F(s)=b$. For $b=m$ the leading coefficient of $s$ is $\pm\pi$ by comparison to grade $2m$. For $b>m$ the linear term in the label equation must have grade $2m$ to cancel the $3Q$ term, so $b\equiv-m$. These assertions use only that the label is trivial through depth $2m$.

Suppose such a class occurs in the second projection. Choose points $B_\pm$ of that common scalar value, using the same representative $1+s$ for both. The mixed product must belong to $\operatorname{res}_D L$, as in P. If $m<b<2m$, (T2) gives **the same** leading base class of depth $b-m$ for the two tangents. Their product therefore has restricted depth $R_D(b-m)$, too shallow to lie in the restriction of $L$. For unramified or trivial $D/F$ this same argument uses only $M_s$ from T §3. After restriction to $M_s$ both sides of (T2) have leading grade $3m+b$. Unramified base change preserves that grade, and the kernel of the ramified restriction from $D$ to $D M_s$ has higher input depth $b$.

For $b=m$, write $\varepsilon=\pm1$ for the sign with $s/\pi\equiv\varepsilon$. Use the base class $K_B=[s^\varepsilon]$ in place of $[1+d^3s^2]$ in (T2). In $M_s$ the quotient $s/\eta^3$ differs from one by $3\eta(1+\eta)/\eta^3$, and $\varepsilon\cdot3/s$ has the same leading coefficient as $-\pi$. This gives the required first-division value of depth $4m$ there. For $2m<\delta<3m$, restriction of a nonunit base class to $D$ has depth $6m-2\delta$ and every unit class restricts deeper. To check this, take the nonunit class to be a unit times $\kappa^\ell$, $\ell=1,2$, and use $\xi^3=\kappa-3\xi\alpha$ as in P. The depth $6m-2\delta$ on $D$ is below the kernel depth $6m+3b-2\delta$ for passage to $D M_s$, so the first-division value determines that leading term on $D$. For an unramified or trivial $D/F$, the restriction of $K_B$ is nonunit, and the same leading calculation through $M_s$ detects precisely its nonzero valuation residue. In either case both tangents have the leading class of the same nonunit and their product cannot be the restriction of any unit. This proves the first assertion in (U1).

By cross duality $P$ annihilates the second projection and is its full annihilator. Units of depths summing to more than $3m$ pair trivially. One direct proof uses the Steinberg identity
$$
             \{1+x,1+y\}
              =\{(1+x)/(1+x+xy),-x(1+y)\},
$$
where the first entry on the right is a cube under the indicated depth condition. This proves $U_{m+1}\subseteq P$. Finally the roots of $H^2+H+C=0$ are in $F$ since $1-4C=\pi^2-4(C-1)$ is $\pi^2$ times a principal unit. One of these roots differs from $\zeta$ by an element of valuation $>m$. Its class belongs to $W(c)\subseteq P$, proving the last assertion.


## V. The surviving depths when both characters are nonzero

Keep the local assumptions of O–U. If $c,\gamma$ are both nonzero, then necessarily
$$
   2m<\delta,n<3m,\qquad \delta\equiv -m,\quad n\equiv m\bmod3,
      \qquad n+\delta>5m .                                    \tag{V1}
$$
In particular a nonsplit completion with $m=1$ admits no such pair.

First $\delta>2m$ and $n\ge2m$ by T and U. The valuation residues of $T,M,M_0$ occur in that order cyclically, with step $m$. If $\delta=3m$ then $T$ has valuation zero, $M$ has valuation $m$, and $M_0$ has valuation $-m$. Thus $n<3m$ has residue $-m$, whereas the paired classes have the same depth with the wrong residue for $M\pm w$. The case $n=3m$ likewise forces $M_0$ of valuation zero, $T$ of valuation $m$, and $\delta\equiv m$ incompatible with $M$ of valuation $-m$.

If $T$ has valuation zero then $n\equiv-m$ and the paired classes require $\delta<n$ with $\delta\equiv m$. Use $H_1,H_2$ and $X_i=1+H_i$ as in O. Both $X_i$ have valuation $\delta$. The class of $1+D=H_1H_2$ has depth $n$. Thus $vD$ is either $n$ or a smaller multiple of three. Since the $X_i$ have opposite leading digits, $\delta<vD\le n$. The expression $2w=-2\gamma-[1+D/X_1]$ now has depth $vD-\delta<m$, prime to three, impossible. If $T$ has valuation $m$, then $\delta\equiv m$ and the paired classes require $n<\delta$ with $n\equiv-m$. Both $X_i$ now have valuation $n$ with equal leading digits. Use $1+D=H_1/H_2$ of depth $\delta$. Then $n<vD\le\delta$, with $vD=\delta$ or a multiple of three. The ratio $X_1/X_2$ has first grade $vD-n<m$ prime to three, again impossible since its class is $2w-2c$. This leaves $T$ of valuation $-m$, hence the claimed residues and strict lower bounds on $\delta,n$.

For the last inequality write $\delta=2m+k$, $n=2m+j$, so $k>0$ is a multiple of three and $j\equiv-m$. Suppose $j+k<m$, equality being impossible. In T §1 put $a=-k$ and $b_*=j+k<m$. The same calculation yields (T1) and (S2) with $N_0=m+j<\delta$, $d_*=R_D(b_*)=3j+\delta$ and $D_*=2(m-j)+3d_*$. Here $R_M(b_*)=2m+j+3k$, and the two denominator corrections in the proof of T are still strictly deeper. The lower bound $\min(e,m,2j)>a$ holds automatically.

Consider the two scalar corrections of (S1). If their least depth $b$ is less than $N_0$, (T1) forces opposite leading digits. At $b=m$ the comparison in U yields opposite nonunit valuation residues and their tangent ratio has depth $6m-2\delta<d_*$. At $m<b<N_0$ comparison (T2) instead gives the ratio exact depth $R_D(b-m)<d_*$. No smaller $b$ is possible. At $b\ge2m$ both individual contributions are deeper than $d_*$ by the argument at the end of T, using $b>m+b_*$. In this argument the restriction of $C$ to $M_s$ has depth at least $R_{M_s}(b_*)+1$ whenever the extension is nontrivial, by monotonicity and $\delta>b_*$.

For the only remaining case $N_0<b<2m$, transport the minus correction to the plus twist, keeping its $Z_0$ coordinate. Explicitly the original equation is $H_-(1+H_-)=-C^{-1}Z_0^3$. We need the transport only if this minus correction has scalar depth $b'<2m$. Then $H_-=V^3(1+s)$ with $V\equiv1$, $3l=2m-b'$ for $l=v_F(V-1)$ by the cancellation at grade $2m$. The derivative $1+2H_-$ has valuation $3l$. Hensel yields $\widetilde H$ solving the equation with $C$ in place of $C^{-1}$, differing from $H_-$ by a term of valuation $\delta-3l=b'+k>m+b_*$. The two tangent classes agree modulo depths $>d_*$. Indeed their ground-field numerators have valuation $3l$ and relative difference of valuation $b'+k-3l>b_*$. Their perturbations involving $\alpha^{\pm1}-1$ have relative $D$-valuation $3m+\delta-9l>d_*$ since $b'>m+j$. The denominators give deeper classes as well. A minus correction of depth at least $2m$ can simply be dropped.

After this transport the tangent ratio is therefore that of a single point on the plus curve up to depth $d_*$. Its scalar depth $b''$ is $>N_0$. If $b''\ge2m$ it contributes above $d_*$. Otherwise (T2) gives exact depth $R_D(b''-m)$ with $b''\equiv-m\bmod3$. It cannot equal $d_*$ because $m+b_*=m+j+k$ is a multiple of three. This finishes the contradiction to (S1) and proves (V1).
