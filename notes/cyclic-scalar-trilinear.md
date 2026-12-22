
# The scalar cyclic equation via a second Hesse construction

This is a reduction and an identity. The needed simultaneous arithmetic remains open.

Suppose $k$ contains $\zeta_3$ and $p^3=w$, $q^3=1/A$ define independent cubic extensions $L,C$. Work in $D=LC$ and use $u_i,v_j$ for conjugates under $p\mapsto\zeta p$, $q\mapsto\zeta q$ respectively, numbered from zero. Write $\operatorname{tr}$ for sum of three conjugates and $N$ for their product. The three-axis scalar case as in the manuscript is
\[
A(\operatorname{tr}(Y^3)-3\delta N(Y))+(1-\delta^3)T^3=0.
\]
Put $s=\operatorname{tr}(Y)$, $U_i=3(s+(\delta-1)Y_i)/(2+\delta)$ and $V_j=s+(1-\delta)T\zeta^j q$. For $\delta\ne-2$ this gives an invertible linear change and the system
\[
NU=P NV,\quad\operatorname{tr}U=\operatorname{tr}V,\quad
\sum_j\zeta^j V_j=0,\qquad P=\frac{9(1+\delta+\delta^2)}{(2+\delta)^3}.
\]
In particular $1-P=\kappa^3$ with $\kappa=(\delta-1)/(2+\delta)$.

Choose $u\in L^\times,v\in C^\times$ satisfying the first two equations alone. For *any* $D_h$ conjugate trace-zero triple in the third cubic field $k(q/p)$, set
\[
 s_i=u_{i+1}-u_{i-1},\quad t_j=v_{j+1}-v_{j-1},\quad
 Z_{ij}=D_{j-i}+s_i-t_j,\quad
 U_i=u_i\prod_j Z_{ij},\quad V_j=v_j\prod_i Z_{ij}.
\]

The first two equations remain valid. The norm assertion is immediate. The difference of the traces is a trilinear polynomial in the three $D_h$, with top term zero. Each quadratic coefficient vanishes by $\sum u_i s_i=\sum v_jt_j=0$ and the cancellation of the two mixed sums. For a linear coefficient, write $j=i+h$, $R_s=\sum s_i^2/2$, $R_t=\sum t_j^2/2$, $\mu=\sum u_i$. It equals
\[
 \sum_i(u_i-v_j)(s_i^2+s_it_j+t_j^2)+\mu(R_s-R_t).
\]
This is independent of $h$. Indeed $s_i^2=-3u_i^2+2\mu u_i+$constant, $u_i s_i=\mu s_i-(u_{i+1}^2-u_{i-1}^2)$ and similarly for $v$. The operator $H:u\mapsto s$ commutes with cyclic shifts and satisfies $H^\top H=3I-{\bf1}{\bf1}^\top$, so the $h$-dependent terms cancel. Now use $\sum_h D_h=0$. Finally the constant term vanishes since $\sum u_i s_i^3=\mu\prod s_i$ by the trace-zero cubic of $s$, and similarly for $v$.

Assume $v$ is reciprocal to a binary parameter, equivalently
\[
 u_i=m+U\zeta^i+U'\zeta^{-i},\quad
 v_j=m+V\zeta^j+V'\zeta^{-j},\qquad V^2=m V',\quad V'\ne0.
\]
To avoid overloading notation, the four Fourier coefficients $U,U',V,V'$ in the rest of this note are lowercase-$u,v$ data, distinct from output coordinates $U_i,V_j$. Set

\[
 \pi=\zeta-\zeta^{-1},\quad n=-\pi V',\quad
 S=-U/V',\quad T=U'/V',\quad\alpha=V/V',\quad J=1-\alpha^3.
\]
Thus $S\in pq\,k$, $T\in q/p\,k$, $\alpha\in q^{-1}k$ and
\[
 S^3-T^3-3\alpha^2ST=\alpha^6-PJ^2. \tag{1}
\]
On writing $D_h/n=x\zeta^h+y\zeta^{-h}$ and $X=x+T\alpha^2$, $Y=y+S\alpha$ with $X\in(pq)^{-1}k$, $Y\in pk$, the last equation on $(U_i,V_j)$ becomes
\[
 X^3+Y^3+3J(S+\alpha T^2)X+J^2(2T^3-1-\alpha^3-PJ)=0. \tag{2}
\]
Indeed, if $z=\zeta^j$, then $\prod_i Z_{ij}/n^3$ is the Hesse cubic $a^3+b^3+c^3-3abc$ on
\[
 a=\alpha z-z^{-1},\quad b=X+T(z^{-1}-\alpha^2),\quad
 c=Y+S(z-\alpha).
\]
The weights $z v_j/(3V')$ sum to one, with weighted means $\overline z=\alpha$, $\overline{z^{-1}}=\alpha^2$. Expansion gives (2) after (1). Therefore the missing fibre is equianharmonic. This construction is sufficient over any extension of degree prime to three, as $D$ stays a field, so the norm products are nonzero provided $Z_{00}\ne0$ (automatic for $n\ne0$ by Fourier weights).


Define $x_0=(ST+\alpha)/J\in q^{-1}k,\ p_0=(S+\alpha T^2)/J\in pq\,k,\ r=(T^3-1)/J\in k$. An immediate multiplication using (1) gives
\[
 p_0T=x_0+\alpha r,\qquad p_0^3=x_0^3-r(r+\kappa^3).
\]
Consequently the cubic in $X$ in (2) has discriminant
\[
 -27J^6\left(\kappa^6+4x_0^3\right)
\]
before converting $X\in(pq)^{-1}k$ to $k$-coordinates. The change in discriminant on that conversion is a square. The remaining constraint for the base is
\[
 (x_0^3-\kappa^3 r)\alpha^3+3x_0 r\alpha^2+3x_0^2\alpha
 +(1+r)(r+\kappa^3)-x_0^3=0,
\]
whose discriminant likewise is
\[
 -27p_0^6[(x_0^3-\kappa^3(1+r))^2+4x_0^3(1+r)].
\]
This exhibits the two cubic lifting problems and their common elliptic parameter. Their simultaneous solvability has not been proved. The base problem alone can also be presented as a $(2,3)$ intersection. After trace-normalization $v_j=1+h\zeta^j+h^2\zeta^{-j}$ with $h\in qk$, $Nu=P(1-h^3)^2$ and $\sum u_i=3$. Set $B_i=u_{i+1}u_{i-1}/(1-h^3)$. Then $\sum B_i B_{i+1}=3P$ and $NB=P^2(1-h^3)$, and conversely $u_i=B_{i+1}B_{i-1}/P$.
