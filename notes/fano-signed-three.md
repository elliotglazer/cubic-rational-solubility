# A 3-adic test on an unramified elliptic signed character

This note strengthens the local test of signeddegrees.tex to all unramified extensions and bounds the image over certain ramified quadratic extensions. It excludes all potentially good elliptic sources except one class of additive reduction at three.

Use $D=1+3u^2$, $B=3-D$, $x=9uz^3$, $\lambda^2=-3$. The two conjugate roots have
\[
        Y+\bar Y=-D^3-3Bx,\qquad Y\bar Y=x^3 .
\]
The cyclic cubic torsor is represented by $Y$ over the quadratic extension adjoining $\lambda$.

## 1. The splitting test

Let $K/\mathbb Q_3$ be unramified of degree $f$. Every signed point over $K$ with $x\ne0$ has trivial cubic class. In addition suppose $f$ is odd, $\rho^2=3$, $F=K(\rho)$, $i=\lambda/\rho$. Then the image of *all* signed points over $F$ in the Kummer quotient of $F(i)$ has representatives
\[
       1+3t,\qquad t\bmod\rho=i\alpha,\qquad
       \alpha\in\mathbb F_{3^f},\quad
       \alpha^2+\beta^2=1\quad\text{for some }\beta\in\mathbb F_{3^f}.
       \tag{1}
\]

Proof. Denote either ground field by $k$, normalize its valuation to $\mathbb Z$, and set $e=v(3)$, $a=v(u)$, $d=v(D)=\min(0,e+2a)$ and $m=v(x)$. At equality in the minimum formula in the second field, $-1$ is nonsquare in the residue field, so cancellation is impossible. In both cases $k(\lambda)$ is a field and $d\le0$. If $m>2d$, the valuation of the trace would be $3d<3m/2$, impossible. If $m<2d$ use the resolvent
\[
              f(T)=T^3+D^3-3x(T-B).
\]
A root gives $Y$ a cube after a prime-to-three extension: take roots of $r^2-Tr+x=0$, whose cubes have exactly the two given symmetric functions. Substitute $T=B+(3D^2/x)R$ and divide by $9D^2$. The constant is $(D^2-3D+3)/D^2$, the linear coefficient is $(B^2-x)/x$, and the quadratic and cubic coefficients have strictly positive valuations since $d>m$. The reduction is $1-R$, proving the assertion by Hensel's lemma.

Suppose $m=2d$, and set
\[
        w=x/D^2,\qquad T=Y/D^3,\qquad
        \mathrm N(T-1)=(w-1)^2(w+2)+9w/D,\qquad
        \mathrm{Tr}(T-1)=3(w-1)-9w/D .
\]
If $w\not\equiv1$ in the residue field there is again a resolvent root: substituting $D(3R-1)$ into $f$ and dividing by $9D^3$ gives
\[
                  3R^3-3R^2+(1-w)R+w/D.
\]
Now assume $w\equiv1$. If $d<0$, put $\delta=1/(3u^2)$. Then $v(\delta)=-d\ge e$ and
$w=(z/u)^3/(1+\delta)^2$, where $z/u$ has residue one. Thus $w\equiv1-2\delta$ modulo valuation $e+1$. Divide the last display by three. The reduction is
\[
             R^3-R^2+2\epsilon R+\epsilon=(R-1)(R^2+2\epsilon),
                 \qquad \epsilon=\overline{\delta/3}.
\]
It has a simple root, namely $1$ unless $\epsilon=1$, in which case use $-1$.

Only $d=0$ remains. For $e=1$ the norm of $T-1$ has valuation two but the trace has valuation at least two. Thus $(T-1)/3$ would be a unit with vanishing residue trace in a ramified quadratic extension, impossible. For $e=2$ we may exclude $v(w-1)=1$ because it would give norm valuation three in the unramified quadratic extension. Consequently $v(w-1)\ge2$ and $t=(T-1)/3$ is a unit with residue trace zero and residue norm $1/\overline D$. Write its residue as $i\alpha$. As $\overline D=1+\overline{(\rho u)}^2$, take $\beta=\alpha\overline{\rho u}$. The split class takes $\alpha=0$.

## 2. Elliptic consequence

Let $\Gamma/\mathbb Q$ be of genus one with a rational point, satisfying the signed model, with $Y$ defining a geometrically connected unramified cover $\mathcal C\to\Gamma$. The Jacobian map is a rational cyclic isogeny $\phi:E\to E'$ with kernel the constant group of order three. Write $E$ in the normal form $y^2+Axy+By=x^3$ with nonzero kernel point $(0,0)$, scaled at three so $a=v_3(A),b=v_3(B)\ge0$ and $a=0$ or $b\le2$. Here $a=\infty$ is allowed. Then
\[
              \boxed{a=0<b\quad\text{or}\quad (a,b)=(1,2).}      \tag{2}
\]
The first case has split multiplicative reduction. The second is the exceptional additive case with source $\mathrm{IV}^*$ and target $\mathrm{II}^*$.

By local continuity §1 shows that over every finite unramified extension $K/\mathbb Q_3$ the cover has a point and $\phi:E(K)\to E'(K)$ is surjective. The omission of finitely many points of $\Gamma(K)$ in the rational chart is harmless. With $F$ as above its local Kummer image on $E'(F)$ lies in the minus eigenspace of $\iota\in\mathrm{Gal}(F/K)$ since the norm descends to $K$. Choose the lift fixing $\lambda$, so $\iota(\rho)=-\rho$, $\iota(i)=-i$. For classes satisfying (1) the coefficient $\alpha$ determines the class in that eigenspace. Indeed cubes congruent to one have order at least three in the filtration of principal units, so the second digit is well-defined. In the kernel only $1+\rho^3\mathcal O$ remains, and $1+\rho^4\mathcal O$ consists of cubes by the logarithm. On the third layer, first take the minus eigenspace for $F(i)/F$, necessary for every cubic character of $F$. Its coefficients are in $i\mathbb F_{3^f}$, on which multiplication by $\rho^3$ makes the action of $\iota$ positive. This also works in subquotients since two is invertible. Denote $q=3^f$. The norm-one equation of (1) has $q+1$ pairs, only two with $\beta=0$. Hence
\[
               \# E'(F)/\phi E(F)\le (q+3)/2<q\qquad(f\ge3\text{ odd}).
               \tag{3}
\]

## 3. Local equation check

For clarity the reduction calculation establishing (2) follows. Use the normalized Vélu quotient
\[
             y^2+Axy+By=x^3-5ABx-B(A^3+7B)
\]
(compare https://www.impan.pl/shop/en/publication/transaction/download/product/83542#page=2), with differential pullback one on these models. This may also be verified directly: in completed-square coordinates the $x$-map is $x+AB/x+B^2/x^2$ and the $y$-map is $y$ times its derivative. The completed-square coefficients $(a_2,a_4,a_6)$ are
\[
 (A^2/4,AB/2,B^2/4),\qquad
 (A^2/4,-9AB/2,-B(A^3+27B/4)).
\]
We use the usual Tate algorithm, with odd residue characteristic, and the local isogeny index
\[
          \#\operatorname{coker}\phi=3(c'/c)\,|\alpha_\phi|^{-1}
\]
where $c,c'$ are Tamagawa numbers, $\phi^*\omega'=\alpha_\phi\omega$ on minimal forms and the absolute value is normalized by the local residue field. This follows by comparing Haar measures and the index of the kernel; see also https://arxiv.org/abs/1208.5519. In particular $\alpha_\phi$ is integral.

For $a=0$ the case $b=0$ is good, so surjectivity is impossible. The other case has split multiplicative reduction by the two tangents at zero. For $a>0$, $b=0$, the source has additive reduction. Indeed after translating by $x\mapsto x-1$ the singular point reduces to $(0,0)$ and the $x^2$ coefficient has valuation one, proving minimality and preventing a triple root in the starred phase of Tate's algorithm. In particular among the additive cases only type $\mathrm{IV}$ could have $3\mid c$. Replace $(A,B)$ by $(-A,-B)$ to have $B\equiv1\bmod3$. For type $\mathrm{IV}$, the translated coefficients
\[
       3-A^2/2+AB/2,\qquad ((B-A)^2-4)/4
\]
must both be divisible by nine. Thus $A=3C$ with $C\equiv1\bmod3$ and $B\equiv1\bmod9$. Translate the target by $x\mapsto x-3$. Its first two coefficients are $9(C^2/4-1)$ and $27(1-(C^2+CB)/2)$, of valuations at least two and four. Its constant coefficient divided by 27 is
\[
       -1+3C^2/4+3CB/2-BC^3-B^2/4\equiv0\bmod27
\]
by substituting $C=1+3r$, $B=1+9t$. Thus the normalized target is nonminimal and $3\mid\alpha_\phi$, contradicting surjectivity.

For $a>0,b=1$ the source has type $\mathrm{IV}$ with $c=3$. If $a=1$ the target has valuations $(2,4,4)$ and type $\mathrm{IV}^*$, so $c'=3$ after an unramified extension. This contradicts surjectivity. If $a\ge2$, use the field $F$ with $f\ge3$ odd. Here the source has completed-square valuations $(\ge8,\ge6,4)$, type $\mathrm{IV}^*$ and $c=3$. The target has $(\ge8,\ge10,10)$, and is nonminimal. Therefore the index is at least $q$, contrary to (3).

For $a>0,b=2$ the source has type $\mathrm{IV}^*$ and $c=3$. If $a\ge2$ the target is nonminimal, again impossible. If $a=1$ the target has valuations $(2,5,5)$, type $\mathrm{II}^*$ as claimed. In all these valuations the corresponding square test on the source is automatic since the constant term before translation is $B^2/4$.

These local conditions do not treat a geometrically disconnected constant cubic cover, or the case of geometric ramification.

