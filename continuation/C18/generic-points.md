# All generic points of the paired family

Let $k$ be a number field without a primitive cube root of unity
$\zeta$, $K=k(\zeta)$, $\chi$ the quadratic character and
$\mathcal O=\mathbf Z[\zeta]$. Fix $\lambda=\zeta^2-\zeta$, so
$\lambda^2=-3$. Use the paired parameter of
[paired-family.tex](paired-family.tex), equations
$\texttt{pair:order}$ and $\texttt{pair:polynomial}$. Here $K$
is denoted $K_0$ in that source. Assume the nonzero constant
first characters $y,\delta$ are independent on the positive
group and have zero cup, and use the corresponding $q_*$ and
one choice of its torus lift. Write
$$
  B=\mathbf P_k(L),\qquad
  t=t(a)=-F(a)/2,\qquad E_t:\ Y^2=X^3+t^2,\qquad T_t=(0,t).
$$
Use an affine chart of $B$ to define $t$ as a rational function.
Changing this representative scales the cubic twist by a cube.
Write $P_*,P$ for the two scalar points and $Q,R$ for their
ordered divisions, all viewed on the same geometric curve:
$$
 \lambda Q=P_*,\quad \lambda R=P,\qquad
 hQ=\chi(h)(Q+y(h)T_t),\quad hR=R+\delta(h)T_t.                \tag{1}
$$
The two signed groups in the statement below are viewed in
$E_t(K(B))$, the second with the anti-invariant sign.

**Theorem.** In the above notation the full generic point
groups are the following internal direct sums.
$$
\begin{split}
 E_t(\bar k(B))&=\mathcal O Q\oplus\mathcal O R\oplus\langle T_t\rangle,\\
 E_t(K(B))&=\mathcal O P_*\oplus\mathcal O P\oplus\langle T_t\rangle,\\
 E_t(k(B))&=\mathbf Z P_*\oplus\mathbf Z\lambda P\oplus\langle T_t\rangle,\\
 E_t^\chi(k(B))&=\mathbf Z\lambda P_*\oplus\mathbf Z P .
\end{split}                                                     \tag{2}
$$
In particular the two ordered points generate the free part
over $\mathcal O$ after passing to $K$, with no additional
finite-index enlargement. This is a generic statement only.

## 1. The covering surface is birational to the product

Form the cubic extension with $s^3=t(a)$ of $\bar k(B)$. It
has degree three because the polynomial has nine distinct
geometric factors of multiplicity one. Let $D$ denote any model
of this function field. For $c\ne0$ let
$$
         [c]_{\rm sc}:E_v\longrightarrow E_{c^3v},
                     \qquad (X,Y)\longmapsto(c^2X,c^3Y).
$$
The map
$$
   D\dashrightarrow E_1^2,\qquad
   (a,s)\longmapsto (Q_0,R_0)
           =\big([s^{-1}]_{\rm sc}Q,[s^{-1}]_{\rm sc}R\big)
                                                               \tag{3}
$$
is birational over $\bar k$. The generator $s\mapsto\zeta s$
acts by $(Q_0,R_0)\mapsto(\zeta Q_0,\zeta R_0)$.

Here is the full inverse. On the open set with distinct nonzero
entries use the two triples
$$
      w_i^0=\frac{2}{X(Q_0+iT_1)},\qquad
     (w_i^0)'=\frac{2}{X(Q_0+\lambda R_0+iT_1)} .
$$
They have trace zero and product $-2$. The ordered-triple inverse
of paired-family.tex identifies each with its point. In particular
the ordering distinguishes the two ordinates. Put
$q_i=(w_i^0)'/w_i^0$. The two trace equations imply
$$
   w_i^0=c\bar w_i,\qquad
   \bar w_i=\lambda(q_{i+1}-q_{i+2}),\qquad
   \bar t=-\prod_i\bar w_i/2,\qquad c^3\bar t=1.
$$
The scalar $c$ is given by any nonzero entry ratio. Transport
$R_0$ by $[c^{-1}]_{\rm sc}$ to $E_{\bar t}$. By the fixed
torsor isomorphism $\texttt{pair:torsor}$, this point selects
one particular lift $\tilde q$ of $q$ for
$$
   \Phi:(\operatorname{Res}_{L/k}\mathbf G_m)/\mathbf G_m
                 \longrightarrow R^1_{L/k}\mathbf G_m,\quad
                           [a]\longmapsto a^3/N(a).
$$
Take $[a]=\tilde q/\tilde q_*$ and use the original affine
chart representative. Finally take $s=N(a)/c$. Indeed the
unscaled triples of the paired polynomial are $N(a)\bar w_i$
and $N(a)q_i\bar w_i$, so $s^3=t(a)$. The first ordered
triple recovers $Q_0$ and the chosen torus lift recovers $R_0$.
Conversely this recovers the input $[a],s$ of (3). All
constructions are rational on the indicated open. In particular
the three choices of the torus lift are distinguished by $R_0$,
and no degree-three quotient remains in (3).

## 2. Generic sections and the two signs

Under (3) each geometric generic point is an equivariant
rational map $E_1^2\dashrightarrow E_1$, and conversely,
by the trivialization above. Any such rational map is a
morphism. Indeed after resolving its base points all exceptional
fibres are connected unions of rational curves, mapping to
points. The projection of the closed graph is therefore finite
birational onto a normal surface. A morphism is a translation
plus a group homomorphism. Over $\mathbf C$ this follows by
lifting to the universal covering spaces, where the derivatives
are periodic and bounded, hence constant. The period lattice
of $E_1$ is homothetic to $\mathcal O$, since it is stable by
$\zeta$ and $\mathcal O$ is Euclidean. Thus the two coefficients
of the homomorphism are in $\mathcal O$ and all such coefficients
are algebraic endomorphisms. The equivariance under simultaneous
$\zeta$ now restricts just the constant term, which has to lie
in $\langle T_1\rangle$. This proves the first line of (2).

On the positive group the coefficients are fixed. By (1) the
section $A Q+B_0R+cT_t$ is fixed precisely when
$\bar A y+\bar B_0\delta=0$, where bars in this one equation
mean reduction modulo $\lambda$. Independence forces both
coefficients into $(\lambda)$, proving the second line. The
involution of $K/k$ fixes $P_*,T_t$ and negates $P$, conjugating
the coefficients. The two integral eigenspaces of $\mathcal O$
are $\mathbf Z$ and $\mathbf Z\lambda$. This proves the final
two lines, since the torsion has order three. The same calculations
hold with any additional independent rational parameters, since
the generic fibre in each new parameter is a rational curve.

The first Kummer images over $k(B)$ thus have additive span
$\langle\delta\rangle$ and odd span $\langle y,\tau\rangle$,
where $\tau$ is the division character of $T_t$. The latter
is independent of the constant $y$ since the variable twist
has order one on the nine geometric lines. Equivalently division
of $T_1$ is constant after extending the constants, while the
deck action on such a division changes it by a nonzero kernel
element. These are images of actual generic points. There is
no claim here concerning the whole Selmer groups over a number
field specialization.

## 3. All rational self-maps preserving the scalar class

There is a concrete description also for the possible nonlinear
returns to the same family. Consider dominant rational maps
$f:B\dashrightarrow B$ over $k$ satisfying
$$
                          t\circ f/t\in k(B)^{\times3}.         \tag{4}
$$
They correspond bijectively to the following affine maps in
the coordinates (3):
$$
 \begin{pmatrix}Q_0\\R_0\end{pmatrix}
   \longmapsto
   A\begin{pmatrix}Q_0\\R_0\end{pmatrix}
          +\begin{pmatrix}0\\jT_1\end{pmatrix},\qquad
 A=\begin{pmatrix}a&\lambda b\\ \lambda c&d\end{pmatrix},
$$
$$
       a,b,c,d\in\mathbf Z,\quad a\equiv d\equiv1\bmod3,
       \qquad j\in\mathbf F_3.                                 \tag{5}
$$
The degree on the plane is $(ad+3bc)^2$. In particular the
birational group preserving this scalar is
$\Gamma_1(3)\times\mathbf Z/3$, using
$A\mapsto\left(\begin{smallmatrix}a&b\\-3c&d\end{smallmatrix}\right)$
for the matrix factor.

To prove this, a map satisfying (4) has a unique lift over $k$
of the form $(a_0,s)\mapsto(f(a_0),m(a_0)s)$, where $m^3=t\circ f/t$.
Indeed $k(B)$ contains no nontrivial cube root of unity. This
lift commutes with the geometric deck action. Conversely a lift
defined over $k$ commuting with the geometric deck action descends
to a rational map of $B$, and the quotient of its new $s$ by the
old $s$ is a deck-invariant function over $k$, hence belongs to
$k(B)^\times$. By §2 any geometric lift commuting with the deck
action is an affine map $Z\mapsto A Z+v$ on $E_1^2$, with
$A\in M_2(\mathcal O)$ and $v\in E_1[\lambda]^2$.

For descent extend each constant-field automorphism $h$ by
fixing the geometric parameter and $s$. In these coordinates
$$
   hZ=D_h Z+b_h,\quad D_h=\operatorname{diag}(\chi(h),1),\qquad
   b_h=(\chi(h)y(h)T_1,\delta(h)T_1)^t .
$$
Thus the two equations for the affine map are
$$
       h(A)D_h=D_h A,\qquad h(A)b_h+v=D_hv+b_h .
$$
For positive $h$ the second says $A\equiv I\bmod\lambda$ by
independence of the two characters. For negative $h$ the first
then gives exactly the diagonal and off-diagonal eigenspaces
in (5), and the second requires that the first translation
coordinate be zero. Conversely (5) satisfies both equations.
The determinant $ad+3bc$ is one modulo three, so the map is
dominant. Its degree on the product equals the real lattice
index $|{\det A}|^2$ and descent through a generically degree-three
map on both sides preserves the degree. In the birational case
the determinant is therefore one, since minus one is excluded
by reduction. The matrix factor acts trivially on the translations
by its reduction modulo $\lambda$, giving the asserted direct
product. All degrees here are function-field degrees, not the
common degree of a homogeneous coordinate presentation.

For example there is no dominant return of degree two or three
preserving the scalar class, and the first possible degree above
one is four, achieved by $a=-2,d=1,b=c=0$. This concerns
self-maps satisfying (4). A new scalar parameter or a family
over a different function field need not arise this way.

## 4. Checks and next question

[check_generic_points.py](check_generic_points.py) compares all
regular ordered pairs over the split reductions at $31,37,43,67,73$.
It checks injectivity of the ordered triples, equality of fibre
sizes for $\Phi$ and elliptic division, the recovered entry scaling,
and the value of $s^3$. There were $12\,132$ regular pairs, of which
$3\,780$ had the three rational lifts. Equality of fibre sizes in
these examples alone would not identify the torsors. The proof
uses the fixed isomorphism in paired-family.tex.

The next issue is whether a generically finite family of the
paired points whose scalar is given by a different norm field
can improve the prime conditions. Formula (5) controls changes
returning to the original scalar class only. It does not force an
arbitrary new parameter to satisfy (4).
