# No single Picard point plus branch torsion, for any generic scalar twist

This strengthens §5 of fano-scalar-monodromy.md. It is elementary and independent of the parabolic monodromy computation there.

## 1. Statement and notation

Take $k=\overline{\mathbf C(h)}$ for transcendental $h$, and $L=k(B)$ where $B$ is the smooth projective model of
\[
                   s^3=(1-h)u/((u-1)(u-h)).
\]
This is a genus-two curve. Put $x=h/(h-u), y=1/(1-u)$. The Picard family is
\[
              W^3=c\,t(t-1)(t-x)(t-y),\qquad c\in L^\times .
\]
Write $P_i$ for its branch point at $i=x,y,0,1,\infty$. Let $J$ be its Jacobian, $\lambda=\zeta-\zeta^2$ acting by the deck transformation, and test the first Kummer class by the three ratios associated to $e,e_1,e_2$ of paper/scalarzero.tex:
\[
  \frac{(t-x)(t-y)}{t(t-1)},\qquad \frac{t-x}{t-y},\qquad \frac t{t-1}.
\]
Thus we test for zero middle and the indicated two last entries, with a common inversion convention allowed. Denote classes modulo cubes by brackets. Write $U_j=[u-j]$ for $j=0,1,h$. Then
\[
        U_0=U_1+U_h,\qquad p=[x/y]=U_1-U_h,\quad
                    q=[x/(x-1)]=-U_0 .
\]
The classes $U_1,U_h$ are unramified and independent over $L$. Indeed adjoining $s$ to $k(u)$ imposes exactly the displayed relation among the three independent rational-function classes by Kummer theory. Their divisors become divisible by three on $B$.

**Proposition.** For every $c$, no class $[R-P_\infty]+D$ with $R$ an $L$-point of the Picard curve and $D\in J[\lambda]$ has zero middle and last two entries $\pm(q,p)$, the alternating transform of the movement $(-p,q)$ up to sign.

The conclusion concerns single points with arbitrary first-kernel corrections. Classes requiring higher-degree divisors have not been excluded.

## 2. An unramified target forces a branch baseline

For convenience evaluate the four functions $t-i$ for $i=x,y,0,1$ on degree-zero divisors, using leading terms at common zeros or poles since the divisors of the functions are multiples of three. Denote the four outputs by $l_i$. Their sum is zero, so the three tests determine all four. The test in the proposition amounts to
\[
                (l_x,l_y,l_0,l_1)=\pm(-q,q,-p,p).
\]
Write $D=\sum d_i[P_i-P_\infty]$ in the unique normalization $\sum d_i=0$ modulo three. For $i\ne j$ the evaluation of $t-i$ on $[P_j-P_\infty]$ is $[j-i]+[c]$ by the leading term at infinity. The diagonal is determined by the sum relation. On the sum-zero space this yields the pairing matrix in §2 of fano-scalar-monodromy. If $R$ itself is a branch point, the whole class is branch torsion. Its last row is in the span of $(-p,q)$ and the two axes times a single scalar class $[c]-[xy(x-1)(y-1)]$. No skew row can occur because the difference of a nonzero skew $2\times2$ matrix and a scalar is invertible over $\mathbf F_3$.

Now assume $R$ nonbranch and write $t=z/(z-u)$ at $R$. All differences of the four branch labels have orders divisible by three everywhere on $B$. At any point let $\nu$ denote order modulo three, $a_i=\nu(t-i)$ and $C=\nu c$. We have
\[
            C=-\sum a_i,\qquad 0=\nu l_i=a_i+C-Cd_i .
\]
Indeed the first relation is the defining equation and the second uses the unramified target. Off-diagonal torsion evaluations have residue $C$ and the diagonal has residue zero by the sum relation.

Use the moving projective coordinate $z$ and consider the four fixed labels $h,1,0,\infty$ in this order. Let $n_i$ be contact orders of $z$ with them, modulo three, zero away from each label. Let $m$ be the contact order with the moving label $u$ modulo three. Directly from $t=z/(z-u)$,
\[
                         a_i=n_i-m.
\]
For example the ratios for the first two labels are
$t-x=u(h-z)/((h-u)(z-u))$ and
$t-y=u(1-z)/((1-u)(z-u))$. The statement in homogeneous coordinates follows since all orders of poles of $u$ are multiples of three.

At most one $n_i$ is nonzero. If $m$ and that $n_i$ are both nonzero, then their integer contact orders are equal, either one or two. In fact $u$ has contact exactly three with any of the four fixed labels it meets, so the ultrametric inequality gives this assertion, also at infinity. In that case $C=m-\sum n_i=0$, impossible because then all $a_i$ must vanish. Thus when $C\ne0$ one of the following holds.
* Only $m$ is nonzero. Then $d_i=0$ for all $i$.
* Only one $n_j$ is nonzero. Then $d_j=0$ and the other three coefficients are one. This is $D=-[P_j-P_\infty]$.

There exists a place with $C\ne0$. Otherwise every $a_i=0$ everywhere, whence all $n_i$ and $m$ vanish modulo three. A constant $z$ away from the fixed labels meets $u=z$ simply, impossible. For nonconstant $z$, all fibres of its map to the projective line over the four fixed labels have multiplicities divisible by three. Riemann--Hurwitz gives $2+2\deg z\ge8\deg z/3$, forcing degree three with exactly four totally ramified points. Thus $z$ is a cyclic trigonal quotient, since all branch permutations are three-cycles. The unique order-three subgroup of $\operatorname{Aut}(B)$ is the one acting on $s$ over $u$. Indeed the hyperelliptic $s$ projection has six branch points in two triples with varying ratio by its sextic
\[
        s^6+2(1+h)(1-h)^{-1}s^3+1 .
\]
Its reduced automorphism group contains the dihedral group generated by $\zeta s,1/s$. Any larger dihedral group would require a regular hexagon, while a polyhedral group permits only finitely many six-point sets up to projective equivalence because all stabilizers must be nontrivial. The varying cross-ratio of two points from each triple excludes these cases. The hyperelliptic involution is central, giving the asserted uniqueness upstairs. Hence $z$ is a Möbius transformation of $u$ preserving $0,1,h,\infty$. For generic $h$ the stabilizer is the Klein four group. The identity gives the excluded point $t=\infty$ and every other member has two simple fixed points outside these labels, contradicting the required orders of $m$.

Consequently the class is $[R-P_i]$ for a single branch baseline.

## 3. Neither baseline works

For $i=\infty$, the zero middle condition is
$[(z-1)(z-h)/z]=0$. Thus $z$ lifts to a self-map of $B$, constant or an automorphism by Riemann--Hurwitz. The last two entries are
\[
          \left(p+[(z-h)/(z-1)],\ q+[z]\right).
\]
For constant $z$ this is $(p,q)$. An automorphism descends to the Klein four by the preceding uniqueness. The three nonidentity options $h/u,(u-h)/(u-1),h(u-1)/(u-h)$ give respectively $(-p,-q),(p-q,-p+q),(p+q,p+q)$. This excludes both skew signs.

For a finite label it suffices to take $i=0$. Indeed the double transpositions act transitively on these four labels and preserve the setup. The first generator $(12)(34)$ sends $(x,y,t)$ to $(1-y,1-x,1-t)$ and negates the last two entries as well as $p,q$. The other generator $(13)(24)$ sends them to
\[
        \left(\frac{x}{x-y},\frac{x-1}{x-y},\frac{x-t}{x-y}\right)
\]
and exchanges the entries as well as $p,q$. Both preserve $h$. The new $s^3$ is $s^3$ or $1/s^3$ and the new $u$ is a Möbius transform of $u$. The coefficient $c$ was arbitrary.

Take $R-P_0$. Three evaluations at different labels give
\[
 l_x=U_0+[z-h]-[z-u],\quad
 l_y=U_0+[z-1]-[z-u],\quad
 l_1=U_0-[z-u].
\]
Consequently
\[
 [z-1]=\epsilon U_1,\quad [z-h]=-\epsilon U_h,\quad
 [z-u]=\begin{cases}
          -U_h&\epsilon=1,\\
          -U_1&\epsilon=-1
        \end{cases}
 \qquad(\epsilon=\pm1).                                      \tag{1}
\]

Adjoin $r_j^3=u-j$, $j=0,1,h$, to $k(u)$, writing $\widetilde B$ for the covering curve. Its group in these coordinates consists of all triples $(t_0,t_1,t_h)$ scaling $r_j$ by $\zeta^{t_j}$, and the subgroup over $B$ satisfies $t_0=t_1+t_h$. The first two equations in (1) give a nonconstant map
\[
     \widetilde B\longrightarrow E:\ A^3-D^3=1,\qquad
     A^3=(z-1)/(h-1),\quad D^3=(z-h)/(h-1).
\]
The pullback of $dA/D^2$ has subgroup character $\epsilon(t_1-t_h)$. Only one extension of that character to the full group can occur on holomorphic differentials. For $\epsilon=1$ the possibilities in order $0,1,h$ are
\[
                 (0,1,-1),\quad (1,0,1),\quad (-1,-1,0).
\]
For each take the quotient by its kernel. The first quotient is rational, since it takes a cube root of $(u-1)/(u-h)$. The next is the elliptic curve $R^3=u(u-h)$, with differential $du/R^2$ of precisely the specified character. The last quotient is $R^3=u(u-1)$, with differential of the opposite character to that specified. This proves uniqueness, since invariant differentials descend to a finite quotient. Likewise for $\epsilon=-1$ the only possible extension is $(1,1,0)$.

In the positive case the subgroup moving $r_1$ alone consequently preserves the pulled back differential. Its action on the map to $E$ can only add a constant by subtraction of maps to an elliptic curve. It has fixed points over $u=1$, so even the constant is zero. Thus the map factors through the elliptic curve with coordinates
\[
                 (r_0/\sqrt[3]h,r_h/\sqrt[3]h).
\]
In the negative case it factors through the elliptic curve $(r_0,r_1)$ by the same argument at $u=h$. Both are constant Fermat curves, and the resulting map of elliptic curves is defined over $\mathbf C$. Indeed it is a homomorphism plus a constant in the group law. The homomorphism is defined over the algebraically closed constant field by rigidity. A point fixed by scaling the first coordinate on the source maps to a fixed point of a nontrivial target rotation by equivariance under $t_0=t_1+t_h$. These finite fixed sets are constant, so the translation is also constant. The subgroup projects surjectively onto the two scaling coordinates of the source, and the target cubed coordinate is invariant under it. Therefore
\[
       (z-1)/(h-1)=f(w),\qquad f\in\mathbf C(w),\qquad
       w=\begin{cases}u/h&\epsilon=1,\\u&\epsilon=-1,\end{cases}
\]
with $f$ nonconstant.

If $\epsilon=1$, then $z-u=1-f(w)+h(f(w)-w)$. The identity $f(w)=w$ would give $[z-1]=U_0\ne U_1$. If $(f-1)/(f-w)$ is constant, then $f$ is nonconstant affine with a simple zero outside $0,1,\infty$. This zero is also outside $1/h$, contradicting the first of (1) at an unramified point. Otherwise solve $(f-1)/(f-w)=h$. As $h$ is transcendental over the coefficients, the solutions are simple and avoid the finite constant exceptional set of zeros and poles of $f-w$ and $0,1,\infty$. They avoid $1/h$ as well, since the rational function is not identically $1/w$. Thus $z-u$ has a simple zero at an unramified point outside the four labels, contrary to (1).

For $\epsilon=-1$ solve $1+(w-1)/f(w)=h$. The left side is not identically $w$ since $f$ is nonconstant. If it is nonconstant, the same argument finds a simple zero of $z-u$ away from the labels. If it is constant then $f$ is a multiple of $w-1$, giving $[z-1]=U_1\ne-U_1$. This proves the proposition.
