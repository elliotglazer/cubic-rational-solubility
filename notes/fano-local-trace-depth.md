# Local trace and the density of unit Kummer classes

Lemma, 22 December 2026. Fix a finite extension $K/\mathbf Q_3$ containing $\mu_3$, with $v_K(3)=2d$ in integral units. Put $L=K(\sqrt[3]a)$, $a$ noncube. For $t\in K^\times$ write $\ell_t(F)$ for the image of the standard $\lambda$ Kummer map on $Y^2=X^3+t^2$ over $F$ containing $K$, so we may use $Y+t$ or its inverse. We ask for some $t$ with
\[
                         a \in N_{L/K}\ell_t(L).
\]
Classes throughout are modulo cubes.

* For $v_K(a)\ne0\bmod3$ this is impossible.
* For unit $a$ of maximal depth $\delta<3d/2$ it is impossible.
* For $\delta>2d$ it is possible. The unramified case is included.

These conclusions persist over extensions of degree prime to three. The intermediate range is not settled here.

## 1. Shallow obstruction

If $a$ has nonzero valuation modulo three, $L/K$ is totally ramified and $v_L(t)$ is a multiple of three. Scaling the parameter by a cube gives a unit. The Kummer images then all have unit representatives, by $(Y+t)(Y-t)=X^3$ when $Y$ is integral and $2v_L(Y)=3v_L(X)$ otherwise. The exceptional values are represented by $2t$ and its inverse. Norms of units are units.

For unit $a=1+\eta$ with $v_K\eta=\delta<3d$, $3\nmid\delta$, write $T=3d-\delta$. Set $\theta^3=a$ and $\beta=\theta-1$, so $v_L(\beta)=\delta$. The ramification break of $L/K$ is $T$, as is seen on a uniformizer $\beta^i\varpi_K^j$ with $i\delta+3j=1$. For an element of valuation $h$ in $L$ the trace therefore has valuation at least $\lfloor(h+2T+2)/3\rfloor$ in $K$, by the local different formula. In particular the norm sends $U_L^T$ to $U_K^T$. This last assertion follows by expanding $N(1+w)$ and using the trace bound on $w,w^2$.

Every $t\in K^\times$ becomes a cube times $1+B$ of $L$-depth at least $2T$. Indeed $\eta/\beta^3=1+3(1+\beta)/\beta^2$ has that depth, and the coprime exponents $\delta,3$ handle all valuations. For units take successive digits $c_n^3\varpi_K^{n-i\delta}\eta^i$, $i\in\{0,1,2\}$ chosen with $3\mid n-i\delta$, with Teichmüller coefficients. Replace $\eta^i$ by $\beta^{3i}$ and sum the resulting cube roots. The change in a digit of index $n$ has depth $\ge3n+2T$ in $L$ and the cross terms have depth $\ge6d$.

For $B$ as above the Kummer image over $L$ is contained in $U_L^T$ modulo cubes. Indeed for $v_L(Y)\ge T$ this is immediate. Otherwise write $X=-1+Z$ in the integral case, and $Z=X+1$ in the nonintegral case. From
\[
       Y^2= Z^3-3Z^2+3Z+2B+B^2
\]
the term $Z^3$ dominates, and $Z=w^2$ with $w\in L$ by Hensel. In the integral case $Y=\pm w^3+O_L(T)$, with $O_L(h)$ denoting valuation at least $h$. One may choose the sign of the point so $Y+1+B$ is a unit, and then divide by $(1+w)^3$ after choosing the compatible sign of $w$. For $v_L(Y)<0$ the relative approximation of $Y$ by $w^3$ has depth at least $2T$ and the same division works. Thus the norm is contained in $U_K^T$ and $\delta<T$ is impossible. Since $\delta$ is prime to three its maximal depth remains the scaled depth under every extension of degree prime to three.

## 2. Deep construction

For $2d<\delta<3d$, take $t=\eta$. First $a\in\ell_t(K)$ because $a(a-2\eta)=1-\eta^2$ is a cube. Every nonzero unit class of $\ell_t(K)$ has depth $j\equiv\delta\bmod3$. Indeed for $v_KY<v_Kt$ the ratio of $Y+t$ to $Y-t$ has this depth if it is less than $3d$, since $3\mid v_K Y$. Other valuations give nonunit classes or are impossible. The top depth $3d$ is excluded as it is either larger than this leading depth or cannot equal the displayed residue. Norm compatibility of Kummer maps gives $N\ell_t(L)\subset\ell_t(K)$.

For every $\delta\le j<3d$ in that residue put $m=2T-j<0$, divisible by three. Choose $w\in K$ with $v_L w=m$ and arbitrary leading residue. Normalize $t_L=1+B$ by dividing by $\beta^3$ as in §1. One has
\[
                       \operatorname{Tr} B=27a/\eta^2
\]
of $K$-valuation $2T$, by expanding the reciprocal roots of $\beta^3+3\beta^2+3\beta-\eta=0$. Take $X=w^2-1$, $Y_0=(X^3+1)^{1/2}\in K$ near $w^3$, $v_KY_0=m$, and $Y$ near $Y_0$ with $Y^2=X^3+(1+B)^2$. Then
\[
             \frac{Y+1+B}{Y_0+1}=1+B/Y_0+O_L(4T-6m).
\]
Its norm agrees through depth $j$ with $1+\operatorname{Tr}(B)/Y_0$ by the trace bound of §1 applied also to the quadratic terms. All leading residues occur, since cubing is bijective on the residue field. This proves the desired norm assertion by ascending the available grades.

If the extension is unramified use $t=1$. All classes at the critical depth $3d$ over $L$ occur already by choosing $X=w^2$ with $v_L w=-d$ and $Y=w^3\sqrt{1+w^{-6}}$, since $Y+1$ is then $1+w^{-3}+O_L(6d)$ modulo cubes. Norms fill the critical grade over $K$ by the surjectivity of residue trace.
