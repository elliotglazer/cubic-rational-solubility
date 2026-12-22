# Positive index excess and the resulting extra test

Use the original sign-split summands of [equal-one.md](equal-one.md),
and the notation of [excess.md](excess.md). This is the arithmetic
schedule for
$$
                          d_E=1,\qquad d_B=2.
$$
It also locates a restriction on an attempted threefold graph and
its fourth comparison when the outer axis is $g$.

## 1. The local choice

In §1 of [auxiliary.md](auxiliary.md) replace the negative place
by one of the following positive places, reversing only that choice.
The coefficient $C$ below is written multiplicatively except for
the isolated-pair row, where $C=0$ denotes the trivial class.

| Geometry | $C$ | degree $m$ | $j=d_F(E)$ | $d_F(P)$ |
|---|---|---:|---:|---:|
| Two close pairs | $1+\pi^4$ | 27 | 8 | 36 |
| Pole | $(1+\pi^4)^{-1}$ | 27 | 9 | 37 |
| One isolated integral pair | $0$ | 9 | 1 | 11 |

For the first two rows use $l=9$ and the respective fields of
[unit.md](unit.md), including the adjustment for depth three.
For the first row the scalar additive dimension is nine and the
opposite coefficient has additive dimension ten. Its space contains
the scalar one. The grade $B$ middle has dimension $28-9=19$, and
the two plane axes have dimensions nine and ten. Subtracting the
kernel dimension two gives $36$. The larger plane space is on the
external axis. At the pole the two plane axes both have the full
ten-dimensional scalar condition and the middle still has dimension
nineteen. For the last row apply the final table of
[donor.md](donor.md), where both plane directions are again the full
scalar condition. Thus in each case
$$
                 \Delta_F=d_F(P)-j-m=1
$$
and no scalar direction is missing. The only new projected input
modulo the scalar plane, when present, is pure on the external axis.
The old $\alpha,\beta$ vanish on all three choices and one takes
zero local comparison there, also $y=0$. The same degree arguments
as for the negative places kill the fixed fourth term.

Keep the two neutral places of ramification index $27$ and arbitrarily
large odd residue degree $l$ divisible by three. Split copies of
the sign field of the positive place with trivial coefficient for
the close pairs and the pole, or either direct-plane choice of
donor.md for the isolated pair, suffice for the remaining degrees.
All remaining choices are exactly §1 of auxiliary.md, including
the odd supplementary degree $M$ divisible by $m$, the degree
$4a+M$ prime to three and the disjointness condition. With $s$
negative tame fillers the preliminary indices are
$$
             d_E=1+l+j-(m+1)/2-s,\qquad d_B=d_E+1 .
$$
The same $l+j-(m+1)/2-s$ equal decrements as there give the
asserted pair. The further auxiliary scalar of that note is not
used in this calculation.

## 2. A forced extra pure row when $g$ is external

Take the close-pair row above, with external $g$, at a place $w$.
Suppose the scalar first spaces after all switches are
$$
   A_E=\langle\alpha,\beta,\gamma\rangle,\qquad
   B_E=\langle\tau,y\rangle,\qquad y_w=0.
$$
Write $D$ for the additive local conditions, and $D'$ for the
same system except at $w$, where it is the additive condition
of the inverse coefficient, equal to the pure $g$ input there.
Then $D'_w/D_w$ is a line. The class $\tau_w$ annihilates $D'_w$
since $-\tau_w$ is the opposite torsion digit. Hence both
$\tau,y$ lie in the dual Selmer group for $D'$, which is already
contained in $B_E$. Poitou–Tate for the inclusion $D\subset D'$
therefore gives
$$
       A(D')/A_E \ \xrightarrow{\ \sim\ }\ D'_w/D_w.
                                                               \tag{1}
$$
This is valid even if other conditions do not arise from an
inverse scalar. It uses just the local enlargement at $w$.

Suppose $gD$ is pure away from $w$ and a single active summand
$v_*$, with $D_{v_*}=\langle\beta_{v_*}\rangle$ an unramified
line. Choose $\xi$ lifting a generator in (1) and subtract a
multiple of $\beta$ so that $\xi_{v_*}=0$. Then
$$
                      G_\xi=(0,g\xi)\in B_P
$$
is independent of all rows with plane in $FA_E$. In particular,
the proposed graph cannot simply omit this extra row. It is
immaterial whether the graph realization can prescribe the old
values of $\xi$. Its existence follows after the scalar spaces
are fixed.

More generally, let $D'$ prescribe pure $g$ at the varying wild
places and agree with $D$ elsewhere. No inclusion is needed.
The Selmer dimension formula, or two applications of Poitou–Tate
through $D\cap D'$, gives
$$
 \dim A(D')-\dim A_E
 =\sum_{v\mid3}(\dim D'_v-\dim D_v)
     +\dim B((D')^\perp)-\dim B_E.                              \tag{2}
$$
If both $\tau,y$ still annihilate these pure inputs and the sum
is one, the left side is at least one. In applying (2) with
missing $g$ directions require $\beta\in A(D')$ to perform the
same active correction. The equality between pure and projected
$g$ at the varying places is essential to invoke the index
calculation of excess.md. It holds for the external $g$ deep
pairs there. Thus adding neutral pairs of positive and negative
places preserving these hypotheses does not remove the row.

## 3. Why this fourth test differs from the usual one

Consider the scalar comparison
$\alpha+\lambda Y+\lambda^2 W+\lambda^3 U$ in the convention of
[C14/fifth.md](../C14/fifth.md), with both lower entries zero locally
at $w$. In compatible local frames $W_w$ is in $D_w$, and the
allowed scalar continuations over the fixed three letters differ
by $D_w^\perp$. For the threefold fourth comparison against
$G_\xi$ the scalar fourth coefficient in the $g$ coordinate is
paired with $\xi_w$. The functional
$$
   D_w^\perp\longrightarrow\mathbf F_3,\qquad
                z\longmapsto\operatorname{inv}_w(\xi_w\cup z)
$$
is surjective, by (1) and perfect local duality. On the threefold
side the analogous fourth changes in this coordinate pair
trivially by local isotropy with $G_\xi$. The usual cancellation
for $G_\gamma$ consequently does not follow for $G_\xi$ from
scalar local isotropy. This is a statement about the local
comparison, not a proof that a global fourth letter can vary
freely. Replacing a global fourth lift by a global character has
zero *total* pairing with $\xi$ by reciprocity. A separate global
identity, or some further permitted adjustment, is needed to
evaluate or pay this test.
