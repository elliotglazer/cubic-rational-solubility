# A common two-parameter family with controlled linear factors

This is a proposed route to the last independent-label case in [result.md](result.md). Its geometric identities are unconditional. For the analytic part take the inputs and all compatibility hypotheses of paper/reverseprimes.tex, in particular the Frobenius compatibilities on the product progressions. This note alone does not establish those compatibilities or the necessary lower and higher pairings. The point is that the unknown number of fresh inert primes of the third cubic in the fixed-$\gamma$ family is removed. The ordinary class $\gamma$ now varies, with *one common value* for the whole array.

## 1. The three polynomials

Write $K=k(j)$, $j^2=-3$, $k$ not containing $j$, $\operatorname{Im}(a+jb)=b$, $\operatorname{Re}(a+jb)=a$. Use additive notation for cube classes and identify ordinary characters with the anti-invariant cube classes upon restriction to $K$. Choose a norm-one square $B\in K$ of class $w$. For example the quotient of a representative by its conjugate has class $2w$, and its square has class $w$. Let $t_i,s_l$ be two finite lists of nonzero elements of $K$, with $s_l$ squares. They need not have norm one. Set
$$
 R=N F,\quad \Phi=RF,\quad f=[\Phi],\qquad
 A_i=B\,t_i^3\Phi,\quad
 A'_l=\bar B\,\bar s_l^3\bar\Phi^2,\quad C_{il}=A_i A'_l.
$$
Here $F\in K$ is the only moving input. Then $N\Phi=R^3$, so $f$ is anti-invariant. The classes are
$$
       \gamma=-f,\quad [A_i]=w-\gamma,\quad
       [A'_l]=-w+2\gamma,\quad [C_{il}]=\gamma .
$$
Define $H_i=\operatorname{Im} A_i,\ P_l=\operatorname{Im}A'_l,\ G_{il}=\operatorname{Im} C_{il}$. The following identities are exact with $Z_l=\sqrt B(\sqrt{s_l})^3F$:
$$
\begin{split}
 H_i&=R\,\operatorname{Im}(B t_i^3 F),\\
 P_l&=-2R^2\,\operatorname{Re}(Z_l)\operatorname{Im}(Z_l),\\
 G_{il}&=R^4\,\operatorname{Im}((t_i\bar s_l)^3\bar F).
\end{split}                                                     \tag{1}
$$
Indeed $\Phi\bar\Phi^2=R^4\bar F$. Let $L_i,L_l^+,L_l^-,L_{il}$ denote the four scalar linear forms in order, with the factor $-2$ omitted. In any finite collection the forms are pairwise nonproportional for parameters off a proper closed set. Within one list this follows by varying an index occurring in just one form. The two forms at the same $l$ are independent by multiplication by a nonzero scalar on $K$. A cross comparison between a product index and a single index has another free index. Unwanted pairs in this argument may be avoided simultaneously in any collection of nonempty local open boxes by weak approximation. For norm-one parameters the same argument applies on the norm-one torus by its rational parametrization, including a squaring parametrization when required.

Take the labels of [C08/result.md](../C08/result.md) with these choices:
$$
 c_{il}=[H_i/P_l],\qquad M_{il}=[H_i P_l G_{il}],\qquad
 T_{il}=M_{il}-u,\qquad (M_0)_{il}=M_{il}+U .
$$
These formulas are valid without choosing global cube roots of any moving unit. In fact
$$
 G_{il}A_i-H_i C_{il}=N(A_i)P_l,\qquad
 h_{il}=\frac{H_i C_{il}}{N(A_i)P_l},\quad
 1+h_{il}=\frac{G_{il}A_i}{N(A_i)P_l}.
$$
The norm $N(A_i)$ is a cube. Thus
$$
 [h_{il}]=c_{il}+\gamma,\qquad
 [h_{il}(1+h_{il})]=w+M_{il}.
$$
This gives actual paired points as in reverseconic, using the negative conjugate for the second point. The necessary projective $Z$ coordinate is obtained from the cube in this last equality. Literal coefficients for the frame may be matched by the corresponding $K$-isomorphisms, retaining the root choices in any lower comparison.

The crucial class relations on the array are
$$
 \begin{split}
 c_{il}&=c_{00}+x_i+y_l,\qquad
 x_i=[L_i/L_0],\qquad
 y_l=[L_0^+L_0^-/(L_l^+L_l^-)],\\
 M_{il}&=[-2R L_i L_l^+L_l^-L_{il}].
 \end{split}                                                     \tag{2}
$$
The first equation is literal after a consistent choice of cube roots of the linear factors. No $R$ enters either increment. The second equation is a class identity because $1+2+4\equiv1\bmod3$.

## 2. Fresh supports

The four scalar forms in each cell can all be required to have one fresh inert prime, of valuation one and split in $w$, whenever the product progressions permit this. For a finite array the same prescription is made **once for each distinct form**. The remaining exceptional input is the single $K$-prime in $F$ apart from fixed factors and a cube multiplier. At that input require $u=U=w=0$ locally, or the more general compatibility of [C27/power.md](../C27/power.md). The scalar primes are all distinct and separate from the norm prime. As usual, discard degrees greater than one and the exceptional determinant primes. All statements in this paragraph concern the requested outputs of the analytic theorem. They are conditional on its hypotheses and do not claim compatibility for an arbitrary set of old local balls.

At a fresh scalar prime away from $R$, a primitive input for the four linear forms gives the following table. The cubic coefficient classes of $B t_i^3$, $B s_l^3$ are both $w$. At a root of $H_i$, $A_i$ reduces to a scalar cube because $N(A_i)$ is a cube, hence $f=-w$. At a root of $P_l$ the same argument gives $f=w$. At a root of $G_{il}$ one obtains $f=0$. The reductions of the product identity then give the indicated labels.
$$
\begin{array}{c|cc}
  &\gamma & c_{il}\\ \hline
 L_i& w&M_{il}\\
 L_l^\pm&-w&-M_{il}\\
 L_{il}&0&0 .
\end{array}
$$
For the second row use $G_{il}/H_i$ a cube and for the third use $G_{il}=0$ modulo the prime in the product identity. At inert primes every unramified sign is zero. Inert primes splitting $w$ therefore give trivial local ordinary tops on all cells. At an active linear prime of $L_i,L_l^\pm$ the two lower sign entries have the entire local sign line available. At an inactive one all unramified sign classes vanish. The active $L_{il}$ changes the two other scalar indices and leaves the branch unramified.

At a split fresh prime under $F$ orient the components so $v(F_1)=1,\ v(F_2)=0$. Then the three stripped outputs $H_i/R,P_l/R^2,G_{il}/R^4$ are units, with reductions
$$
 -B_2t_{i,2}^3 F_2/(2j),\qquad
 B_2s_{l,2}^3 F_2^2/(2j),\qquad
 (t_{i,1}s_{l,2})^3F_2/(2j)
$$
respectively. Thus $c_{il}=-\gamma,\ M_{il}=\gamma+w$ on the oriented component. In particular **all the increments $x_i,y_l$ are trivial in local classes there**, even at the common varying norm prime. At additional good primes of the cube multiplier of $F$, the order of $R$ is divisible by three. Outside all designated supports the classes are unramified by (1). This conclusion uses the primitive-input and exceptional-divisor conditions of reverseprimes, or the corresponding elementary exclusions for the given family.

The local old-lift and ray preparations are being studied in [C27/power.md](../C27/power.md). The preceding calculation is about first classes. Second entries include root offsets, and the assertion that the increments have trivial local first class at the common norm prime does not by itself evaluate those offsets.

## 3. The mixed comparison that remains

The advantage of (2) is an actual rectangle of changes in the sign class at fixed $\gamma$, for each single specializing value of $F$. In the branch obstruction notation of [C08/spin.md](../C08/spin.md) the differential of the relevant second change is $d\pi_x=x\cup\gamma$, and similarly for $y$. The mixed ordinary cochain can be taken with differential
$$
 (xy)\cup\gamma-x\cup\pi_y-y\cup\pi_x .                         \tag{3}
$$
Here $xy$ denotes the pointwise product of cocycles. Any normalization using extra multiples of $x,y$ must also be included. To use (3), the second changes have to fit the actual earlier local lifts and give an additive rectangle of Selmer changes. Even when they do, (3) leaves a nontrivial mixed reading. Unlike the fixed-$\gamma$ norm construction, the terminal primes in (2) are all chosen simultaneously.

There is a useful simplification. Over $K$ write
$$
      z_i=A_i/\bar A_i,\qquad z'_l=A'_l/\bar A'_l .
$$
One has $[z_i]=-(w-\gamma)$, $[z'_l]=-(-w+2\gamma)=w+\gamma$. Furthermore
$$
 \left[\frac{1-z_i}{1-z_0}\right]=x_i,\qquad
 \left[\frac{1-z'_0}{1-z'_l}\right]=y_l ,
$$
since the omitted factors are cubes. The Steinberg primitives for $z,1-z$, subtracted in the two indicated orders, therefore give explicit primitives for $x_i\cup(\gamma-w)$ and $y_l\cup(\gamma+w)$, up to the elementary cup-order correction. Consequently the two remaining primitives for the mixed comparison have **one fixed ordinary input $w$**, with opposite signs. On the fresh supports the local $w$ is required to vanish. At the old places $x_i,y_l$ may be required trivial by local approximation. The fixed-$w$ cups are then globally trivial in cohomology by local duality and restriction/corestriction, separate from the explicit primitives. No assertion about the distribution of the resulting varying ideal symbols follows just from these identities.
