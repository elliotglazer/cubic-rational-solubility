# The scalar of a cubic pencil and the degree-six exception

Use $E_t:Y^2=X^3+t^2$, $T=(0,t)$ and $\lambda=\zeta^2-\zeta$.
Let $k$ be a number field without $\zeta=\zeta_3$ and $K=k(\zeta)$.
Suppose $t\in k(z)^\times$ has exactly nine geometric branches
modulo cubes and admits a signed pair with independent constant
first characters as in [nine-branch.md](nine-branch.md).
The two characters on $G_K$ identify the branches with the
affine plane over $\mathbf F_3$, up to affine labeling. For
a partition into three parallel triples use the span of their
three binary cubics as in [pencils.md](pencils.md).
Call the partition a pencil if their span has dimension two.

For every pencil $I$ there is a scalar class $t_I$ over $K$.
Choose cubic forms $A_i$ with roots the three triples, such that
$\sum_i A_i=0$ and Galois over $K$ permutes the forms exactly
as their triples. This is possible by taking monic polynomials
in a chart with no branch at infinity and descending the line
of relations on them. Explicitly a nonzero relation averaged
over the finite splitting group after multiplying it by a
suitable field element is nonzero by trace duality. All three
coefficients are nonzero since the roots are disjoint. Put
$$
                    t_I=-\frac12\prod_i A_i
                        \quad\text{modulo cubes}.
$$
The common scaling ambiguity is over $K$. For a partition
preserved by the full Galois group one can do this over $k$.

**Theorem.** Assume there are exactly two pencils $I,J$.
Write $x,y$ for their nonzero translation characters on $G_K$,
up to signs. Then the following hold.

1. In $K^\times/K^{\times3}$, using the character interpretation,
   $$
                 [t_I/t]\in\langle x\rangle,\qquad
                 [t_J/t]\in\langle y\rangle.                   \tag{1}
   $$
   The two inclusions specify at most one scalar class for
   the branch divisor. They are necessary conditions.
2. Suppose the class $x$ is realized on $E_t$ by a point over
   $K(z)$ whose ordered division, as a map on the geometric
   cubic cover, has degree at most six. If $t_I\ne t$ modulo
   cubes, the degree is six. After a $k$-projective change of
   parameter, the branches and scalar must be
   $$
     z_{ij}=\frac{\theta\zeta^{-i}}{Y_j},\quad
     \theta^3=3,\quad Y_j^3-3Y_j-1=0,\qquad
     t=-\frac92 F(z),\quad F(z)=(z^3-3)^3+81 z^6,               \tag{2}
   $$
   where the scalar is given modulo cubes. The rows are $I$,
   the columns $J$, and the first character of $I$ is odd.
   Here $3$ must be a noncube in $k$, and the polynomial of
   $Y_j$ must be irreducible over $k$.
3. This exception occurs, for instance over $\mathbf Q$.
   There are explicit signed divisions of degrees six and
   three in (2), and $[t_I/t]=[1/3]$ is nontrivial. In
   particular the geometric normalization of a two-pencil
   array does not always provide two degree-three ordered
   divisions on the given twist.

No rank bound on a number field specialization follows.

## 1. Equivariant maps and the scalar test

By [all-exponents.md](all-exponents.md) the nine branch orders
are one modulo three, so all ratios in (1) are constants up
to cubes by the degree-zero Picard group of the parameter line.

For an ordered division $R$ on $E_t$ use the ordered triple
$w_i=2t/X(R+iT)$ as in [paired-family.tex](paired-family.tex),
§2. Its sum is zero and its product is $-2t$. Conversely every
such nonconstant ordered triple recovers the point, away from
the finitely many exceptional values of the triple coordinates.
The map $R\mapsto [w_0:w_1:w_2]$ on the elliptic curve is the
degree-three quotient by $\zeta$. After passing to $s^3=t$
and the constant elliptic curve $E=E_1$, the triple is $w_i/s$.
Its label at a branch is $-i$ if its vanishing component is $i$,
since $R+iT$ then specializes to the origin on $E$, while the
two other translates specialize to nonzero kernel points.
Equivalently the three fixed values on the projective triple
line are given by a zero in the corresponding coordinate.

For a positive equivariant map of degree $d$ on the cover, the
induced map between quotient lines likewise has degree $d$.
Each of the nine branch points maps to one of the three fixed
values. In degree three these have exactly three distinct
preimages apiece, all among the nine branches. Thus the
partition by its labels is a pencil of binary cubics, even if
those labels are nonlinear in the original affine coordinates.
Conversely a trace-zero triple of cubic forms with these zeros
gives a degree-three map on the corresponding geometric cover
by the ordered-triple construction. The map is unique modulo
kernel translation, sign and powers of $\zeta$ for a fixed
partition. Indeed a permutation of the three entries is
realized by translation and sign, the trace relation is unique
up to scaling, and the fixed product leaves only cube roots
of unity for that scaling.

Applying this to $A_i$ gives a degree-three division on $E_{t_I}$
with first character $x$, choosing the ordering. Apply the
single-character assertion of [multiplier.md](multiplier.md)
to the given class $x$ on $E_t$ and this pencil. This proves
the first inclusion of (1), and the other follows identically.
Independence of $x,y$ proves uniqueness. In particular any
degree-three division of first character $x$ on the given
twist forces $t=t_I$ modulo cubes. Its ordered triple on that
twist must be the above $A_i$ times a common rational factor
over $K(z)$, since it has the same permutation action.

## 2. A different scalar in degree six forces nonlinear pencils

Let $f$ be a division of first character $x$ on the given twist,
and let $u$ be the degree-three map from $I$, both now regarded
as maps on $s^3=t$ to $E$. For the latter trivialize the other
twist also using a constant cube root of $t_I/t$ after removing
cubes. Their Galois equations over $K$ are
$$
                 g f=f+x(g)T_1,\qquad
                 g u=\zeta^{\kappa(g)}u+x(g)T_1,
$$
where $T_1=(0,1)$ and $\kappa$ is the character of $t_I/t$.
Equalize the labels by a kernel translation, possible by
transitivity. Suppose $\kappa\ne0$. The Hermitian degree
pairing of $f,u$ is zero by Galois invariance over $K$ and
the nontrivial rotation of $u$. The degree of $f$ is divisible
by three by the fibre count of nine-branch.md §2. In the
stipulated range it must be six by §1 here.

The étale division criterion in multiplier.md §1 gives
$$
                   m=(f-u)/\lambda,\qquad \deg m=3.
$$
In affine coordinates $i,j$ on the branches, with the two
pencils as rows and columns, the label of $m$ has the form
$$
                      a i^2+b i+c j+d,\qquad a\ne0.
$$
Indeed its first difference by $g$ is a nonzero fixed scalar
times $\kappa(g)i$ up to constants by the equations for $f,u$,
and $\kappa$ is proportional to the row translation. Subtracting
the appropriate multiple of $i^2$ leaves a function with all
first differences constant. The coefficient $c$ is nonzero
since a genuine quadratic of $i$ alone cannot take each value
three times. By §1 and all the translations, for some fixed
$\epsilon=\pm1$ and for every $r\in\mathbf F_3$ the triples
$$
                         j=h+\epsilon(i-r)^2
               \quad(h=0,1,2)                                  \tag{3}
$$
are a cubic pencil.

## 3. Determining the branch coordinates from (3)

Use [pencils.md](pencils.md) §3. Write $z_{ij}=X_i/Y_j$,
$\sum_iX_i=\sum_jY_j=0$, all entries nonzero. We do not
need equality of the products. Take $a_j=1/Y_j$ and cyclically
order the columns so that $\epsilon=1$. For fixed $r$ write
$x_0=X_r,\ u_0=X_{r+1},\ v_0=X_{r+2}$. With $a=a_j$,
$b=a_{j+1}$ and $c=a_{j+2}$ the three coefficients below the
leading one of the monic cubics of (3) are
$$
        -x_0(a-b),\quad u_0v_0 b^2-x_0^2 ab,\quad
                      -x_0u_0v_0 ab^2.
$$
The first column and the constant vector are independent since
$a-b$ is nonconstant. Put $s_0=\sum a_j$, $p=\prod a_j$.
The functional $D(W)=\sum_j(s_0-3c)W_j$ kills those two columns,
by cyclic subtraction. It is nonzero. Since $\sum ab=0$,
$D(ab)=-9p\ne0$. Thus
$$
       u_0v_0 D(b^2)=x_0^2D(ab),\qquad D(ab^2)=0.             \tag{4}
$$
Using the first equation for all $r$ proves that $X_i^3$ is
constant. It follows that $u_0v_0=x_0^2$. Moreover $s_0\ne0$,
since otherwise the $a_j$ would also be a root-of-unity triple
and the nine ratios would repeat.

The second equation in (4) gives $\sum ab^2=3p$.
As $\sum cb^2+\sum ab^2=-3p$ by expanding $s_0\sum b^2$,
we have $\sum cb^2=-6p$. Now $D(b^2)=D(ab)$ gives
$s_0^3+27p=0$. Scaling the $Y_j$ by $-s_0/3$ normalizes
$\sum 1/Y_j=-3$, $\prod Y_j=1$, proving that the $Y_j$ are
the roots of $Y^3-3Y-1$. The cyclic order is the one with
$Y_{j-1}=-1-1/Y_j$. Indeed this order gives $\sum ab^2=3$ in
the normalized coordinates, and the other order gives $-6$.

The normalizations so far can be made over $k$ in this case.
Here are the descent details. In the singular plane model in
pencils.md §3 the two coordinate pencils are the vertical and
horizontal lines on an affine plane, with the singular point as
origin. The construction is intrinsic: the common cubic of the
two pencil spaces is unique up to scale. Dividing independent
members of each pencil by it gives the two coordinates, initially
up to separate affine changes, and centering the singular point
leaves only scaling. The equation of the plane image has the
form $c_1\prod(x-x_i)=c_2\prod(y-y_j)$ with nonzero constants.
Consequently the property that the three reciprocal coordinates
are a root-of-unity triple is intrinsic to that pencil.
Exactly one has this property. Hence neither pencil can be
exchanged by Galois. We may take a $k$-basis for their common
line and a $k$-rational complementary vector for each pencil
space. The plane, its unique singularity, and the projection
coordinate $z=y/x$ are then over $k$. In particular $s_0$
used in the normalization is in $k$, and the adjustment of $z$
is over $k$ as well.

We now have $X_i=\theta\zeta^{-i}$ with $d_0=\theta^3\in k$,
after relabeling the rows. Galois transitivity over $K$ forces
$d_0$ noncubic and the polynomial of $Y_j$ irreducible. The
row character is odd and the column character additive. The
latter follows also from the cyclic permutation of the $Y_j$
given by the fractional linear transformation above. In (1)
$t_J,t$ are both defined over $k$, so their ratio has odd
Kummer character over $K$. Thus $t=t_J$ modulo cubes over
$K$, hence also over $k$ by the norm.

## 4. Three concrete triples and the remaining constant

For the above array set
$$
 \begin{split}
 F(z)&=(z^3-d_0)^3+27d_0 z^6,\qquad h_j=1/Y_j,\\
 A_i&=X_i(z^3+3X_i z^2-d_0),\\
 B_j&=(Y_{j+2}-Y_{j+1})Y_j^3(z^3-d_0h_j^3),\\
 P_j&=(z-\theta h_j)
               (z^2+\theta h_{j+1}z+\theta^2 h_{j+1}^2).
 \end{split}                                                   \tag{5}
$$
The row and column triples $A,B$ have trace zero and respective
products $d_0 F,9 F$. This follows from $Y_j^3=3Y_j+1$ and
the cyclic order just determined. The monic $P_j$ constitute
the pencil $j-i^2$ in (3). They have product $F$ and
$\sum Y_{j+1}P_j=0$. Indeed replace $z$ by $\theta Z$, divide
each $P_j$ by $d_0$, and use
$$
 h=h_0,\quad h_1=-1-3h-h^2,\quad h_2=h^2+2h-2,\qquad
              h^3+3h^2-1=0,\quad Y_j=h_j^2+3h_j .
$$
In particular (1) now says $[d_0/9]\ne0$ is a multiple of
$[d_0]$, so either $[3]=0$ or $[3]=[d_0]$. We exclude the
first alternative.

Use $t=-9F/2$ and the ordered division $M$ defined over
geometric constants by the triple
$$
                       w_j=rY_{j+1} P_j,\qquad r^3=9 .
$$
Its degree is three. By the uniqueness in §1, $m$ from §2
is one of these maps, up to a unit, translation and change
of the distinguished row in (3). That change amounts to
replacing $\theta$ by a conjugate. Choose it accordingly.
In what follows let $A$ also denote the source automorphism
$(z,s)\mapsto(\zeta z,s)$ of $s^3=t$, distinguished from the
forms $A_i$ by the lack of an index.

There is no $A$-invariant component in the differential of
$M$. To see this, set $\bar P_j(Z)=P_j(\theta Z)/d_0$.
The Wronskian of the first two entries is
$$
     \bar P'_0\bar P_1-\bar P_0\bar P'_1
                    =3Y_0(1+2Z-4Z^3+Z^4).                    \tag{6}
$$
This follows by the same cubic reduction. For a trace-zero
triple $w_j/s$ with product $-2$, take $v=-w_0/w_1$. Then
$(w_1/s)^3=2/(v(v-1))$, so $(w_1/s)^2\,dv$ is a holomorphic
differential on the constant elliptic curve, nonzero by
inspection on that cubic quotient. Its pullback is the
Wronskian times $dz/s^2$ up to a constant. A term $z^i dz/s^2$
has eigenvalue $\zeta^{i+1}$ under $A$. Thus (6) has only
eigenvalues $\zeta,\zeta^2$.

If $[3]=0$, take $r\in k$. Choose $g$ fixing $K$ and all the
$Y_j$ and sending $\theta$ to $\zeta\theta$, possible by the
independent translations. The triple for $M$ shows
$g M=M\circ A^{-1}$ exactly, and $g$ commutes with $A$.
Consequently $M+gM+g^2M$ is constant, by its zero differential.
The same holds for $m$, and for $u$ by the nontrivial
rotation $\kappa(g)$ since $[t_I/t]=[d_0]$. But $f=\lambda m+u$
would then have constant trace under these three elements,
while $g f=f+x(g)T_1$ gives trace $3f$. This is impossible.
Thus $[3]=[d_0]$. Scaling $\theta$ and the parameter together
over $k$ gives exactly (2), changing $F$ only by a cube factor.

## 5. Explicit realization of the exception

Use (2), with $3$ noncubic and the cubic of $Y_j$ irreducible
over $k$. In particular $k=\mathbf Q$ works. The fields of
$\theta$ and the $Y_j$ over $K$ are disjoint since their
nontrivial order-three characters have opposite signs.
Choose generators $g,\delta,\iota$ fixing the parameter, where
$g\theta=\zeta\theta$ and $g$ fixes $K$ and the $Y_j$,
$\delta Y_j=Y_{j+1}$ and $\delta$ fixes $K(\theta)$, and
$\iota$ fixes $\theta,Y_j$ and inverts $\zeta$.

Take $V$ on $E_t$ from the ordered triple $B_j$ and $M$ from
$w_j=\theta^2Y_{j+1}P_j$ in (5). Thus
$$
    gV=V,\quad \delta V=V+T,\quad \iota V=V,\qquad
    \delta M=M+T,\quad \iota M=M,\quad gM=\zeta M\circ A^{-1}.
                                                               \tag{7}
$$
The last identity holds because the factor $\theta^2$ gains
$\zeta^2$ and multiplication by $\zeta$ on $E_t$ multiplies
each triple entry by $\zeta^2$. Here and below $A$ on
$E_t$-valued functions means substitution $z\mapsto\zeta z$,
compatible with the lift to the cover since $t(\zeta z)=t(z)$.
Define
$$
                     Q=T-\zeta^2(gM-\zeta^2 M).
$$
Then
$$
                    gQ=Q+T,\qquad \delta Q=Q,\qquad
                                 \iota Q=-Q.                   \tag{8}
$$
For the first equality modulo constants, (6)–(7) give
$(g-1)(g-\zeta^2)M=0$ modulo constants since
$g^jM=\zeta^j M\circ A^{-j}$ and the two eigenvalues in
(6) are $\zeta,\zeta^2$. The second equality is immediate.
Using $\iota g\iota=g^2$ and $\iota M=M$, the same identity
gives $\iota Q=-Q$ modulo constants. Explicitly for
$U=gM-\zeta^2M$ one has
$\iota U=g^2M-\zeta M=-\zeta U$ modulo constants, and the
factor $\zeta^2$ in $Q$ gives the negative sign.

All constants here, after trivialization, are in $E[\lambda]$
by equivariance. At the branch $z_{ij}$ the labels of $V,M$
are respectively $-j,-j+i^2$. Applying $g$ replaces $i$ by
$i+1$ in a label, and $\iota$ replaces it by $-i$. The label
of $Q$ is therefore
$1-((i+1)^2-i^2)=i$ in $\mathbf F_3$. This determines all
the constants and proves (8). The two points $\lambda Q$ and
$\lambda V$ give the required signed classes.

Finally $Q$ has degree six. Both $gM-\zeta^2 M$ and $gM-M$
are nonconstant by their labels. On the cover the two components
of $M$ in the $\zeta,\zeta^2$ eigenspaces of $A$ are orthogonal
for the degree pairing, which is invariant under $A$.
By (7) each of the two differences uses just one component
with multiplier of norm three. Their degrees therefore sum
to $3\deg M=9$. Both are divisible by three from the label
counts. Degree three for $Q$ is excluded by the scalar mismatch
$[t_I/t]=[1/3]$. This also gives $H(Q,V)=0$ since $V$ is
$A$-invariant. In particular the division pair has degree
matrix $\mathrm{diag}(6,3)$.

[check_cubic_pencils.py](check_cubic_pencils.py) verifies the
coefficient identities of (5)–(6) in the exact cubic field.
The theorem leaves open scalar mismatches when the least
available division in that pencil direction has degree above
six. It gives no assertion about the existence of prime values
in (2).
