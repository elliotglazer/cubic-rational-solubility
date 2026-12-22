# C25. Diagonal plane sections and an obstruction to a universal formula

This concerns a possible direct construction in the first cyclotomic row. The two norm conditions (89) of [squared.md](squared.md) lead to a simple diagonal cubic sufficient for a point. Neither choice of this diagonal cubic admits a point **over the geometric function field of the two norm covers**, even after a finite extension of degree prime to three. This rules out a symbolic construction of that kind. It gives no obstruction to points on individual arithmetic specializations or on the full surface.

## 1. Plane sections

Use [local.md](local.md) §2 and [crossratio.md](crossratio.md) with $Z=1$, $F=\mathbf Q(\zeta)$, $X^3+Y^3=H^3+1$ and
$$
 A=1-X^3,\qquad B=X^3-H^3=1-Y^3,\qquad
 \Delta=A-B,\qquad u=-Y^3 A/\Delta^2,\quad v=-X^3 B/\Delta^2 .
$$
The surface has the equation
$$
 N_D(w)=p z^3+z T^2+r T^3,\qquad T=\operatorname{Tr}_D(w)/3,
 \qquad p=-1/(27uv),\qquad r=1+u+v.
$$
Over $F$, take a cube radical $d$ for the cyclic cubic $D$. Putting $w=T+\sqrt[3]d\,w_1$ gives
$$
        d w_1^3=p z^3+zT^2+(r-1)T^3 .
$$
With $L=v/u$ and $z=-3u t$, the right hand side is
$$
          \frac{u}{L(1-L)}
                       \big((t-LT)^3-L(t-T)^3\big)
$$
by expansion. Since $L=X^3 B/(Y^3 A)$ and $1-L=\Delta H^3/(Y^3 A)$, one has $L(1-L)/u=-B(XH\Delta/(Y^3 A))^3$. Consequently a point on either diagonal cubic
$$
            \frac{U^3}{B}-\frac{V^3}{A}=d^\epsilon W^3,\qquad
                   \epsilon\in\{1,-1\}                              \tag{94}
$$
gives an $F$-point on the original surface, and hence a rational point by taking the secant with its conjugate. The other plane section uses a cube root of $d^{-1}$. If the conjugate points coincide they already descend. If their line is contained in the surface it is a rational line.

Assume (89) and $[F_{ik}]\notin\langle b\rangle$. Then up to inversion $d$ can be taken to be $F_{i+j,k+j}$ for some $j$, since shifting both indices adds $-jb$ to the class by (82). Thus the data of the diagonal cubic are completely specified by the geometric parameters and these three indices.

## 2. The universal diagonal cubic

Now work geometrically over $\mathbf C$, with $X,Y,H,Z$ on the cubic surface $S$ of (79), using its chart $Z=1$ for rational functions. Put $f_a(t)=f(\zeta^a t)$, $f(t)=(1-\zeta^2 t)/(1-\zeta t)$, and
$$
 P=\frac{f_i(H/X)}{f_{-i}(H/Y)},\qquad
 Q=\frac{f_k(Z/X)}{f_{-k}(Z/Y)},\qquad
 d=\frac{f_{i+j}(H/X)}{f_{k+j}(Z/X)}.
$$
Thus $P,Q$ specialize to the two rational norms in (89). For each $i,k,j,\epsilon$, the cubic (94) has **no point** over $\mathbf C(S)(\sqrt[3]P,\sqrt[3]Q)$.

Indeed adjoin also cube roots of $d^\epsilon B$ and $-d^\epsilon A$. These four radicals are independent over $\mathbf C(S)$. To see this use the lines $L_{ab},M_{ce}$ of [cyclotomic.md](cyclotomic.md) §2. The respective residues modulo three are
$$
\begin{array}{c|cc}
 &L_{ab}&M_{ce}\\ \hline
 P&i-a&e+i\\
 Q&b+k&k-c\\
 d&i+j-a&c-k-j\\
 B&1&0\\
 A&0&1 .
\end{array}
$$
The slopes in $b,e$ first kill the coefficients of $Q,P$ in any relation. The slopes in $a,c$ then kill the sum of the two remaining coefficients, and the constants kill both individually.

Write $T_4$ for a projective model of the fourfold radical extension. A point on (94) would yield a rational map from $T_4$ to the Fermat elliptic curve by dividing $U,V$ by the last two radicals. It cannot be constant since the two independent coordinate rotations have no common fixed point on the curve. Its pulled-back invariant differential is nonzero and transforms under the last two rotations by the inverse product of their characters. Indeed on the affine curve $u_1^3+v_1^3=1$ take $du_1/v_1^2$. By decomposing the finite-dimensional orbit span of the differential under the full abelian group, there is therefore a nonzero character component for one of
$$
             d^\epsilon (AB)^{-1}P^t Q^s,\qquad t,s\in\mathbf F_3.    \tag{95}
$$
The character means the action on a cube root. Here one uses $d^{-2\epsilon}\sim d^\epsilon$. Summing the translates of the map in the elliptic group over the kernel of this character gives a rational map from the corresponding **cyclic cubic** cover of $S$ to the elliptic curve. It is nonconstant since the derivative sum preserves that nonzero component multiplied by the kernel order. In §§3–4 we show no such map exists.

The same nonexistence holds after any extension of degree prime to three of the geometric field with the first two radicals. A point would give a divisor of degree prime to three by trace. Combining it with a hyperplane divisor on the smooth plane cubic gives a divisor of degree one and hence a rational point by Riemann–Roch.

## 3. Divisors of the cyclic covers

Use $\mathcal H=-K_S$ for the hyperplane class. On each grid of nine lines the residue function of (95) is affine linear in its two indices. The same is true on reversing all signs, which will account for the other nonidentity eigensheaf. Choose the representatives $0,1,2$. Write $D_L,D_M$ for one third of the respective weighted sums as divisor classes. They are integral classes since the residues are sums of a row function and a column function, and each row or column sums to a hyperplane. Explicitly the sums of each affine function of one index are zero modulo three. The divisor of (95) has no other residues, and the Picard group is torsion-free by the plane model of [hesse.md](hesse.md). Thus the full dividing class is $D=D_L+D_M$.

There are three possibilities on a grid.

* A constant residue $c$ gives $c\mathcal H$. For $c=2$ all six row and column Eckardt points are triples of weight two.
* If exactly one coefficient is nonzero the class is $\mathcal H$, with precisely one triple of weight two.
* When both coefficients are nonzero call the class $R$. The lines of weight one form a skew triple and the lines of weight two another, each line of one meeting two of the other. Thus $R^2=1$, $R\mathcal H=3$. It is a plane line class, with no triples of equal nonzero weight.

Here is a direct verification of the last plane description. In the $L$ grid the weights in this case are functions of $a+b$ or $a-b$. For the sum, the weight-two triple and the three $M$ lines with sum giving weight zero are six skew lines. Multiplying $X,Y$ by cube roots of unity and reversing all indices if needed identifies these with the six exceptional lines in hesse.md §1. Reversing indices may use conjugation of all defining equations of the plane construction. For the difference, exchange $Y,Z$ with signs, taking $(Y,Z)$ to $(-Z,-Y)$, which negates the second index. The $M$ grid is treated by swapping $H,Z$. The class $R$ meets all six exceptional lines in zero by the weight counts and the sum rule. Its square and positive hyperplane degree therefore identify it with the plane line class.

On both grids together the slopes in (95) are
$$
      (-\epsilon-t,\ s),\qquad (\epsilon-s,\ t).
$$
Consequently a constant grid can occur only together with a plane line class. If both are plane line classes, at least one residue depends on the difference of indices, since dependence on the sum in both would give $s+t=-\epsilon=\epsilon$. The three weighted row sums **along fixed index sum** on that difference grid are then each three. Each line of the opposite grid meets exactly the three lines of its matching sum. Therefore $D_LD_M=3$ when both are plane line classes.

Blow up every Eckardt point with three equal nonzero weights. There is no ramification residue on these exceptional curves. All remaining branch crossings are ordinary two-line crossings. At a blown-up point with triple weight $r_e\in\{1,2\}$ the new dividing class is adjusted by $-r_e E_e$. Thus on the blowup $\pi:S'\to S$ use
$$
 D'=\pi^*D-\sum r_e E_e .
$$
The normalization of the cubic cover on $S'$ has structure sheaf with eigensheaves $\mathcal O$, $\mathcal O(-D')$ and the analogous sheaf for the reversed weights. To check this, in each character a rational function times the corresponding radical power is regular exactly when its order is nonnegative at every prime divisor. Rounding the radical orders down gives these two line bundles, also at crossings by normality. All exceptional curves over singularities of this normalization are rational by the two local resolutions of cyclotomic.md §2.

## 4. Vanishing of irregularity

Let $m$ count the triples of weight two. By Riemann–Roch and duality,
$$
 \begin{aligned}
 \chi(\mathcal O(-D'))&=1+(D^2-D\mathcal H)/2-m,\\
 h^2(\mathcal O(-D'))&=h^0(S,\mathcal I_m(D-\mathcal H)),
 \end{aligned}
$$
where $\mathcal I_m$ imposes one simple condition at each of the $m$ points. Also $h^0(\mathcal O(-D'))=0$ by hyperplane degree. The following are all cases, with $R,R'$ plane line classes. The final column gives both displayed numbers.

| Grid classes | $m$ | Common value |
| --- | ---: | ---: |
| $\mathcal H,\mathcal H$ from two one-coordinate residues | 2 | 2 |
| $R,0$ | 0 | 0 |
| $R,\mathcal H$ from a constant one | 0 | 3 |
| $R,\mathcal H$ from one coordinate | 1 | 2 |
| $R,2\mathcal H$ | 6 | 3 |
| $R,R'$ | 0 | 2 |

For two one-coordinate residues the two points are distinct and separated by hyperplanes. For $R,0$ the class $R-\mathcal H$ is nonzero of hyperplane degree zero, and $|R|$ itself is a basepoint-free net. For $R,R'$ take the plane basis $R,E_1,\ldots,E_6$. Then $(R'-\mathcal H)R=0$ by the cross-intersection calculation, and $(R'-\mathcal H)^2=-2$, $(R'-\mathcal H)\mathcal H=0$. Thus $R'-\mathcal H=E_i-E_j$ for distinct $i,j$, and $R+E_i-E_j$ has fixed $E_i$ and the pencil of lines through the $j$th point.

For $R,2\mathcal H$ the system $|R+\mathcal H|$ consists of plane quartics through the six blowup centres, giving nine sections. The centres impose six independent conditions since there is no conic through all six. The six Eckardt points of the constant grid lie three each on two skew lines in ambient projective three-space. On each triple their plane images under $|R|$ are distinct. For example, for a constant $M$ grid at $X=Z=0$ or $Y=H=0$, such a point lies only on lines of that grid among the 27 lines, and two points of the same triple share no such line. Hence no two are identified by the plane contraction. Products of hyperplanes with sections of $R$ now give arbitrary values at the six points. Indeed hyperplanes prescribe independent linear forms on the two skew lines. On either line one can kill one member of the triple by that linear form, kill a second by a section of $R$, and retain a nonzero value at the third. This proves independence as claimed.

Thus $H^1$ vanishes on both nonidentity eigensheaves, and on $\mathcal O$ of the rational surface as well. The normalized cyclic cover has $H^1(\mathcal O)=0$. It has no nonconstant rational map to an elliptic curve. Indeed after resolving singularities and indeterminacy all exceptional fibres are connected unions of rational curves, hence map to points. The map descends by taking its graph, which is proper quasi-finite birational over the normal surface. A nonconstant morphism would inject $H^1(\mathcal O)$ of the elliptic curve into that of the surface, as follows by restricting to a smooth projective curve mapping onto the elliptic curve and using the trace in characteristic zero. This proves the assertion in §2.

The [grid check](diagonal.py) and [log](diagonal.txt) independently count all 972 choices including the two eigensheaves. They check the possible grid types, the cross-intersections, triple counts and numerical Euler characteristics.
