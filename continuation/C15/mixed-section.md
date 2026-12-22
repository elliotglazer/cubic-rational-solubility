# A restriction on converting a coordinate-plane point into a mixed divisor

Use C09/mixed-obstruction.md. Its example $a=1/3$ has a divisor with
the desired mixed readings at $v=0,\ x=-3/a$. It also has a point
of the coordinate section $X=0$ of the normalized Hesse cubic.
A rational transformation of the latter points to the former
would have to be sensitive to further arithmetic. Here is one precise
limitation.

## Statement

Let $a$ be indeterminate, $k=\mathbf Q(\zeta)(a)$,
$H=a^2+27,\ D=2aH,\ h_0=(a^2-9)/H$, and let
$$
                    C:\quad D^2 Y^3+Z^3=h_0 V^3 .
$$
At the fixed boundary parameter $v=0,\ x=-3/a$ the scalar may be
normalized to $T=D^2$, and
$$
                 U_0=-2(a^2-9)/a^2,\qquad W_0=(3-a)/(3+a).
$$
A solution of the mixed test
$$
 ([U_0],-[W_0])\in I(T)+\mathcal K(T)\times(\mathcal K(T)+\mathcal K(T/D))
$$
over $k(C)$, even after a finite extension of degree prime to
three, implies one over $k$. Here $I(T)$ denotes the joint
image of $F_T$ and $\mathcal K$ the first elliptic image. This is
impossible by the valuation-two theorem of C09/mixed-obstruction.md.

## Proof

First trace the points from the finite extension, multiplying
afterwards by an integer inverse to the degree modulo three.
First Kummer maps commute with trace and corestriction. This
removes the extension.

The Jacobian of the diagonal plane cubic $C$ is geometrically a
constant elliptic curve of $j=0$. On the other hand the Jacobian
$F_T$ is geometrically isogenous to the square of an elliptic curve
of nonconstant $j$. Indeed with $r_1=(1+a/3)^3,\ r_2=(1-a/3)^3$
and $d=4r_2/(r_1-r_2)$, C09/elliptic-input.tex gives the quotient
$$
             E_a:\qquad y^2=u^3+(d-3u)^2.
$$
Over the splitting field the two quotient maps related by the deck
rotation together give an isogeny. The coefficients yield
$c_4=1296+288d,\ \Delta=-432d^3(d+4)$, so $j=c_4^3/\Delta$
is nonconstant. A nonzero homomorphism from a constant elliptic curve
to $E_a$ would be an isogeny. Its kernel would be constant over
the algebraic closure of the constant field, being a subgroup of
the torsion of a fixed order, whence the quotient would have
constant $j$. Thus every rational map $C\to F_T$ is constant.

The two elliptic corrections also give constant maps, as can
be seen directly from inertia at $a=3$. Pass to the strict
henselian field there. The coefficients $D,D^2$ are units,
so their cube roots lie in this field and the two elliptics are
constant. The curve $C$ becomes constant after additionally
adjoining a cube root of $h_0$, of valuation $1/3$. The
inertia generator on the constant diagonal model multiplies
the third coordinate by $\zeta$. On the chart $V=1$
this multiplies both affine coordinates by $\zeta^{-1}$,
so it multiplies the regular differential $dy/z^2$ by
$\zeta$. Thus it acts nontrivially on the Jacobian.
A homomorphism of the resulting constant elliptic curves over
any algebraic extension is defined over the algebraically closed
constants. Indeed for a nonzero homomorphism its finite kernel
is constant, and the isomorphism from the quotient preserving
the origin is also constant, by the finiteness of the scheme
of elliptic isomorphisms. Hence descent to the original field
would require this homomorphism to equal its composition with a
nonidentity order-three automorphism on the source, which
forces zero. This proves
$$
           \operatorname{Hom}_k(\operatorname{Jac}C,E(D^2))
          =\operatorname{Hom}_k(\operatorname{Jac}C,E(D))=0.
$$

Each of the proposed points over $k(C)$ therefore comes from $k$.
A rational map of a smooth projective curve to an abelian variety
extends everywhere and induces a morphism on the Jacobian. Zero
induced morphism makes it constant over the algebraic closure, and
geometric integrality forces that constant to be $k$-rational.
The desired cube-class identities descend to $k$ as well, since
the extension $k(C)/k$ is regular.

Finally specialize the data over $k$ at rational $a$ of valuation
two outside the finitely many bad values of the rational formulas.
The class comparisons specialize by the finite étale first division
maps, or by restricting representatives of the rational functions
and their cube roots. This contradicts C09/mixed-obstruction.md, whose
open set includes $v=0,x=-3/a$. The argument does not exclude a
formula over an auxiliary curve where $a$ varies in a restricted
family, a change in the tangent parameter after a nonconstant
extension, or a construction depending on arithmetic data of a
given numerical coordinate section.

## Allowing the parameter to vary

The same conclusion holds with any good choice of $x,v$ rational
over $k(C)$, made before taking the finite extension. Indeed the
tangent curve over $k$ is a cyclic degree-three cover of a projective
line with six distinct simple branch points and hence has genus four.
Riemann–Hurwitz excludes a nonconstant morphism from $C$. Therefore
$x,v$ belong to $k$. At the valuation $a=3$, the polynomial
$$
                H_3(x)/3=x^3+9x^2-9x-9
$$
is irreducible over $\mathbf Q$ by the rational-root test and
remains so over $\mathbf Q(\zeta)$. Consequently $H_a(x)$
has valuation zero for integral $x$ and three times the
valuation of $x$ otherwise. Thus $T\sim D^2 a^2 H_a(x)$ and
$T/D$ have trivial cubic inertia here. The same proof applies:
$F_T$ has the same geometric isogeny type for all these twists
and the two elliptics are constant over the strict henselian field.

One may first pass from $k$ to any number function field
$k'/k$ of degree prime to three. Choose a place above $a=3$
whose ramification index and residue degree are both prime to
three, which exists by the degree formula. The residue field still
has no root of $H_3$, and the valuation of $h_0$ is still
prime to three, giving the same inertia argument. Finally choose
a rational specialization of valuation two in the good finite
étale locus for $k'/k$ and all the resulting data. Its fibre
has a point of degree prime to three over $\mathbf Q(\zeta)$
by the degree formula. This again contradicts the theorem of C09.

It remains important that the new parameter be defined before
any nonconstant finite extension of $k'(C)$. Trace cannot sum
points on elliptic curves with genuinely different scalars.
