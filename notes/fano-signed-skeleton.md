# A characteristic-three obstruction on the tame skeleton of the signed surface

Research note, 22 December 2026. This strengthens the 3-adic test on families of points in fano-signed-three.md. The new input is a sharp Frobenius-Wronskian argument for the nine-line arrangement of type $B_3$.

## 1. A rational-function lemma

Let $k$ be algebraically closed of characteristic three and let
\[
 Q(x,y,z)=xyz(x^2-y^2)(y^2-z^2)(z^2-x^2).
\]
Then there are no $x,y,z,h\in k(t)$ with $h\ne0$ satisfying
\[
                     Q(x,y,z)=t^l h^3,\qquad 3\nmid l.             \tag{1}
\]
This is projective since $Q$ has degree nine.

Choose a counterexample $f=(x:y:z)$ of least degree $d$, represented by three degree-$d$ homogeneous forms with no common zero on the projective line. The degree is positive. Let $M$ be the sum of the multiplicities at the coordinate vertices, i.e., the sum, over all points above them, of the minimum order of two vanishing coordinates. The quadratic transformation $(x:y:z)\mapsto(yz:zx:xy)$ preserves (1), since $Q(yz,zx,xy)=-(xyz)^3Q(x,y,z)$. Its degree on the line is $2d-M$, so $M\le d$.

Put $W=\det(f,f^{(3)},df)$, using the coordinatewise cube. This is a section of $\Omega^1_{\mathbf P^1}(5d)$. The nine lines of $Q$ have fourfold points precisely at the coordinate vertices, triple points where all three coordinates are nonzero and equal up to signs, and double points elsewhere on the pairwise intersections. All such points are $\mathbb F_3$-rational.

Suppose $W\ne0$. At a point $v$ let $r$ be the order of $Q(f)$ and $m_4$ the contribution to $M$. We have
\[
       \operatorname{ord}_v W\ \ge\ \tfrac23r-m_4-\tfrac23\mathbf 1_{v=0,\infty}.
                                                               \tag{2}
\]
Here are the local details.

* At an ordinary point of one line, take that line as first coordinate by a projective change over $\mathbb F_3$. The lower bound is $r-1$, which suffices as $3\mid r$ away from $0,\infty$.
* At an intersection of $j$ lines use coordinates with the vertex $(0:0:1)$. Among the lines take two vanishing to minimum and maximum orders $m\le n$. All but at most one of the $j$ have order $m$, so $r=(j-1)m+n$. For local coordinates $x,y$ of orders $m,n$, $W$ is up to sign $(x-x^3)dy-(y-y^3)dx$, of order at least $m+n-1$, improved to $m+n$ if $n\equiv m\bmod3$.
* For $j=2$ this gives (2) by $r\ge3$ away from the exceptions. For $j=3$, $n\equiv m$ away from the exceptions and $m+n\ge 2r/3$. At an exception $n>m$ gives the permissible loss $2/3$. For $j=4$, $m_4=m$ and $m+n-1\ge 2r/3-m$ whenever $n\ge3$, always true away from the exceptions since $r=3m+n$.

Summing gives $5d-2\ge6d-M-4/3\ge5d-4/3$, impossible. Thus $W=0$.

For clarity the case of a curve whose tangent line contains the Frobenius image also gives a contradiction. The vectors $f,f^{(3)}$ are generically independent since $f$ is not constant. Write
\[
                     df=\gamma f+\beta f^{(3)}
\]
in any local frame. On changing frame, $\beta$ scales by the inverse square of the scalar change. By summing the logarithmic derivatives of the nine lines we find
\[
       l\,dt/t=d\log Q(f)=-(x^2+y^2+z^2)\beta .                  \tag{3}
\]
Indeed the sum of the squares of $x,y,z,x\pm y,y\pm z,z\pm x$ has coefficient $5=-1$ at each square. In particular $x^2+y^2+z^2$ is not identically zero.

For any coordinate $x$ vanishing at $v\notin\{0,\infty\}$, work in a frame where an invertible coordinate, say $z$, is one. Then $dx/x=(x^2-1)\beta$, so $\beta$ has at most a simple pole. If $\beta$ has a pole then $f$ and $f^{(3)}$ are dependent at $v$, i.e., $f(v)\in\mathbf P^2(\mathbb F_3)$. By (3) it lies on $x^2+y^2+z^2=0$, impossible for a point over $\mathbb F_3$ with a vanishing coordinate. Hence $\beta$ is regular and $3\mid\operatorname{ord}_v x$. The same applies to the other two coordinates.

In the affine $t$-chart it follows that $f_i=t^{m_i}g_i^3$ for $m_i\in\mathbb F_3$ and suitable rational $g_i$. Thus
\[
        (m_i-m_j)\,dt/t = (f_i^2-f_j^2)\beta.
\]
By $Q(f)\ne0$, all three $m_i$ are distinct. Summing over $i$ now gives $0=(x^2+y^2+z^2)\beta$, contradicting (3). This proves the lemma.

## 2. Consequence on tame skeleta

Consider the double Fermat surface
\[
 T_0:\quad x_1^3+x_2^3+x_3^3+x_4^3=0,\qquad b^2=x_1x_2x_3x_4
\]
in weighted projective coordinates. Fix a finite tamely ramified extension of $\mathbf Q_3$, uniformizer $\pi$, ramification index $e$, $v(3)=1$. Use the Gauss valuation $v(t)=r$ at a radius in a disc or annulus, with coefficients in that extension. We allow quotients of convergent analytic functions at this Gauss valuation, and may pass to the completion. **At every such valuation every point of $T_0$ reduces into the six lines given by the three opposite-pair partitions, each with two choices of sign of $b$.**

Indeed normalize the four coordinates to be integral with a unit among them. In the residue field their sum is zero. Suppose
\[
 U=\bar x_1+\bar x_2,\quad V=\bar x_1+\bar x_3,\quad
 W=\bar x_2+\bar x_3
\]
are all nonzero. Put $L=\sum x_i$. Then
\[
 L^3=3(x_1+x_2)(x_1+x_3)(x_2+x_3)+3(x_1+x_2+x_3)x_4L,
\]
so $v(L)=1/3$. For irrational $r$ this is impossible by the value group. For $r=h/(ek)$ in lowest terms with $\gcd(h,k)=1$ the residue field is the rational-function field with variable $T=t^k/\pi^h$. We have $3\mid k$ and $v(\pi^a t^c)=1/3$ for some integers $a,c$ with $3ak+3ch=ek$. Consequently
\[
       UVW=T^\ell g^3,\qquad \ell=3c/k,\qquad \ell h\equiv e\bmod3
\]
for nonzero rational $g$ after extending the residue constants to an algebraic closure.

If one coordinate of the reduction vanishes, the three others are all nonzero and sum to zero. Up to a cube $UVW$ is their product. Thus $R(R+1)=T^\ell g_1^3$ for a rational $R$, which is impossible: its logarithmic derivative would be $\ell\,dT/T$ but the logarithmic derivative vanishes at any point with $R=1$. A constant $R$ is also impossible.

Otherwise the square identity
\[
         16\prod\bar x_i=(U^2+V^2-W^2)^2-4U^2V^2
\]
gives a rational $Z$ with $Z+Z^{-1}=(U^2+V^2-W^2)/(UV)$ and $Z\ne\pm1$. Then $H=(U-ZV)/W$ has inverse $(U-V/Z)/W$. Thus
\[
          U/W=(Z^2-H^2)/(H(Z^2-1)),\qquad
          V/W=Z(1-H^2)/(H(Z^2-1)).
\]
It follows that $Q(H,Z,1)=-H^3(Z^2-1)^3UV/W^2$ contradicts §1. This proves the assertion.

In particular, if the elliptic source of fano-signed-three.md §2 has split multiplicative reduction, the map to $T_0$ in fano-signed-fano.md §1 takes the entire Tate skeleton into this opposite-pair locus under reduction. Here one uses the Tate coordinate after taking a local origin on the elliptic source, which exists by the splitting test. The order-three translation of the source shifts this circle by a third of its length and cyclically permutes the three partitions. The lemma does not show that the reduced image remains on a single line, since the lines of different partitions meet. It does, however, force any side branch escaping these lines to require wild ramification in its Gauss centre.


## 3. Central component at the exceptional additive source

Suppose now that the source elliptic curve in fano-signed-three.md §2 has $(a,b)=(1,2)$. For the order-three translation by $(0,0)$ and its central-component valuation, the reduction of the map to the double Fermat is **exactly the line $x_4=0$ with degree one**. In particular this necessary condition distinguishes the additive case from the rational functions of §1. It does not imply that $x_4$ is identically zero in characteristic zero.

Here are details. Put $A=3A_0,B=9B_0$ with both normalized coefficients units, and use the valuation $v(3)=1$ obtained by taking $\mu=y/B$ to have Gauss valuation zero. Our elliptic equation is
\[
         x^3=B^2\mu(\mu+1)+AB\mu x .
\]
Thus the extension of the valuation has $v(x)=4/3$, is totally ramified of degree three, and has residue field $\mathbb F_3(\mu)$. With $\varpi=x/3$ we have $\overline{\varpi^3/3}=\mu(\mu+1)$ since $B_0^2\equiv1$. Translation by $(0,0)$ sends $x$ to $-By/x^2$ and $y$ to $-B^2y/x^3$ by the chord law. It therefore preserves the valuation and acts residually as
\[
    \rho:\mu\mapsto-1/(\mu+1),\qquad z=\mu-1\mapsto z/(1-z),
        \qquad t=1/z\mapsto t-1.
\]
We may choose the cyclic order of the $x_i$ compatibly, by switching generators if necessary.

The generic reduction has $UVW\ne0$, since otherwise the cyclic permutation forces $U=V=W=0$, impossible. As in §2,
\[
              UVW=\mu(\mu+1)g^3=(z^2-1)g^3.                 \tag{4}
\]
At the fixed point $z=0$ the reduced rational map to projective space must take the value $(1:1:1:0)$, by the permutation and the sum relation. Normalize the residue vector by $x_1=1$ and omit the bars. Write
\[
   x_2=1+cz+dz^2+O(z^3),\qquad
   x_3=x_2\rho(x_2)=1-cz+(-d+c+c^2)z^2+O(z^3).
\]
Then $UVW=-1-cz^2+O(z^3)$, so (4) forces $c=-1$. Now $x_4=-(1+x_2+x_3)=O(z^3)$. If $x_4$ is nonzero in the residue field, its order $m$ is even by the square condition, and $m\equiv-1\bmod3$ by $\rho(x_4)/x_4=1/x_2$. In particular $m\ge8$.

Use $Z,H$ of §2. At $z=0$, both equal $-1$ and $Z+1$ has order $n=m/2$ by the discriminant formula and $Z+Z^{-1}+2=(Z+1)^2/Z$. Also $H+1$ has order $n$, by $W(H+1)=U+V+W-(Z+1)V$ and $U+V+W=-2x_4$. The projective vector
\[
                    f=(1:-Z:-H)
\]
is permuted cyclically under $\rho$, possibly in the reverse order. Indeed both it and its coordinatewise reciprocal annihilate $(U,V,W)$, and these are the only two projective solutions with nonzero entries, by the quadratic formula above. The order-three operation on these two choices is necessarily trivial after correcting by the matching coordinate permutation.

Represent $f$ by coprime polynomials of maximal degree $d_0$ in $t$. They are all of degree $d_0$ with equal leading coefficient since the value at infinity is $(1:1:1)$. They must be translates of a polynomial $F$ by $0,1,-1$, since a common scalar from the transformation rule is one. Then $F(t+1)-F(t)$ has degree $d_0-n$. Since $n\ge4$, $3\mid d_0$. But the difference of any polynomial is a linear combination of $1,t$ over $\overline{\mathbb F}_3[t^3-t]$. Its degree cannot be congruent to two modulo three, contradicting $n\equiv1\bmod3$.

Thus $x_4=0$ residually. Set $R=x_2$ after the same normalization. From (4) we obtain $R(R+1)=\mu(\mu+1)g^3$. In particular $R$ is separable, by logarithmic differentiation. Above the three values $0,-1,\infty$, every point other than the three marked source points $0,-1,\infty$ has ramification index a multiple of three. For degree $d_1=\deg R$, the contribution to the different over these three values is at least $2d_1-2$, since there are at most $3+(3d_1-3)/3$ preimages. Equality by Riemann--Hurwitz excludes any wild indices, and all three marked points must have index one. Hence $d_1=1$, proving the asserted restriction.

