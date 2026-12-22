# Descent of the nonradical Hecke replacement

Work in the nonradical case (i) of repeatedgenus:list, with
$b=1,\ D=6,15$, and $m'/3$ an Eisenstein norm.
The repeated determinant is denoted $d_0$.
Use the period, gluing, group and arithmetic reconstruction inputs
of repeatedawaygenus.tex, repeatedmixed.tex and repeatedhecke.tex.
The quadratic-field solution by rational maps and the number-field
norm--trace theorem is treated in C30/hecke.md. Here we ask when
one can retain the original rational field in the arithmetic input.

## 1. Removing the additional primes

In the notation of repeatedaway:goal we have $l=1$, no cusps
and the following bounds before imposing extra levels.
$$
\begin{array}{c|ccc}
 D& 2 A_D/3 & e& F\\ \hline
 6&2/3&4&2\\
 15&8/3&4&2
\end{array}
$$
The order-three bound is $2R_D$. For $D=6$ only the
CM type of discriminant $-3$ occurs by repeatedgenus.tex.
For $D=15$ use the sign saving at five in the fixed-point
paragraph of repeatedaway:nonradical. Throughout this section
we remove a case only by the strict area inequality of that
proposition, giving geometric finiteness by its cited period
argument. This by itself gives no point.

At a split prime in the gluing fix the local conjugators at
three and at the division prime $p=D/3$. The three-component
determines the singleton cube root of each order-three test as
in repeatedaway:nonradical. The component at $p$ determines
its repeated cube root, since that discriminant component is
nonzero and distinct cube roots stay distinct even at two.
The fixed-point tests similarly have a prescribed sign on
$\pm\lambda$ by the three-component and the common sign of
the two pure actions. Thus, at a split prime $q$, a single
nonzero elementary divisor prescribes both a preserved line
and its eigenvalue on one split component. Explicitly the
order-$q$ part of the dual modulo the lattice gives the radical
line by multiplying by $q$, using $q^{-1}K_q/K_q$.
If both elementary divisors are nonzero, the whole component
is either scalar or has a prescribed eigenspace decomposition,
by the same multiplication with $q$. A scalar is impossible,
since both types of test have distinct eigenvalues at $q$.
A prescribed eigenline with prescribed eigenvalue costs a factor
$1/(q+1)\le1/8$ by local conjugation in
$\operatorname{SL}_2(\mathbf F_q)$. Thus even for $D=6$
we have $(2e/3+F)/8\le7/12<2/3$. This refinement of the
Borel count was pointed out by C30.
An odd inert prime not dividing $D$ similarly multiplies
both counts by at most $2/(p(p-1))\le1/10$, by the
nonsplit-torus and mixed-module tests of repeatedawaygenus.tex.
For the mixed condition with equal nonzero lengths one may
use preservation of the two discriminant lines modulo the
prime. The two character summands are orthogonal and nondegenerate.
The subgroup preserving this decomposition is a nonsplit torus,
and a fixed-point element has distinct eigenvalues.

For $D=15$ consider gluing at two. A mixed module gives
$e\le2,F\le1$ by the mixed-module test, exclusion of CM
type $-12$ and sign saving at five. With scalar gluing and
both elementary divisors nontrivial the order-three test
fails by scalar reduction and $F\le2$ already suffices.
Otherwise the single nonzero length at two is even and
at least two. The level condition in repeatedaway:inert
then forces the off-diagonal coefficient to be even.
For a fixed-point lift $h$ with trace zero and norm three,
the prescribed scalar is $\pm\lambda$, congruent to one
modulo two. Thus $h\equiv1\bmod2$ in the maximal order
and $(1+h)/2$ belongs to that order, excluding CM type
$-12$. This gives $F\le1$. For the order-three test
we must prescribe a single element in the torus at two to
obtain $e\le2$. For singleton gluing this is determined by
the discriminant at three. For repeated gluing it is determined
by the component at five. Indeed a repeated component at five
is necessary, since the singleton length there is even while
the total length is odd. Hold the conjugator at five and
three fixed. If the gluing test at five is possible it
specifies a single repeated cube root by its action on that
nonzero component, and these roots are distinct modulo five.
The two-adic fraction is then at most $1/(2(2-1))=1/2$.
Thus $2e/3+F\le7/3<8/3$ in the remaining case as well.
The independent local averages use precisely the strong
approximation comparison of repeatedawaygenus.tex.

After these eliminations, with $D=3p$, one has
$$
           d_0=3p^{2a+1},\qquad m'=3p^{2b_0},
                    \qquad p=2\ \text{or}\ 5 .
$$
Indeed at $p$ the total length is odd by the local norm
criterion and the singleton length is even. The exponents
here are nonnegative. At $D=15$ one can further exclude
higher lengths by the division-prime count, but this is
unnecessary for the next argument.

## 2. A binary form over the rationals

Write $R=\mathbf Z[\zeta]$, $\lambda^2=-3$.
On the repeated geometric Hom lattice $L_0$ let
$C=\delta(c)c$, where $c$ denotes complex conjugation
and $\delta$ is the sign on the radical line $Z$.
The source elliptic is the rational majority source of
repeatedmixed:group with constant first kernel. Thus $C$
is an antilinear isometry with $C^2=1$, acting on the
residual plane by $+1$ on $Z$ and $-1$ on the
complementary sign line. Put
$$
              V=L_0^C,\qquad Q=H|_V/3 .
$$
This is an integral positive binary form. All norms in
$L_0$ are divisible by three by total residual isotropy,
and the pairings on $V$ are rational integers divisible
by $\lambda$. Away from three the map
$R\otimes V\to L_0$ is an isomorphism by étale descent
for the semilinear involution, including at two. At three
choose a basis $f,g$ of $L_0\otimes\mathbf Z_3$ of signs
$+1,-1$, respectively, by averaging suitable lifts.
Then $V_3$ has basis $f,\lambda g$; here subscripts
on lattices denote completion. In this basis
$$
 \operatorname{Gram}(H|_{L_0})=
        \begin{pmatrix}3A&\lambda B\\-\lambda B&3C_0\end{pmatrix},
 \qquad \operatorname{Gram}(Q|_V)=
        \begin{pmatrix}A&-B\\-B&3C_0\end{pmatrix},
$$
with $B$ a unit and the conjugate-first convention.
The integral index of $R\otimes V$ in $L_0$ is three.
Taking determinants gives $\det Q=d_0/3=p^{2a+1}$.

In particular, $Q$ represents one rationally at $D=6$.
To see this, diagonalize over $\Q$ as
$q_0\langle1,p\rangle$. For $p=2$, at each odd prime
the integral form is unimodular and represents one by the
finite-field norm calculation and Hensel lifting. At infinity
it represents one by positivity. Hence the norm symbol
of $1/q_0$ for $\Q(\sqrt{-2})$ is trivial everywhere
by reciprocity, including at two. The conic principle gives
the assertion. At $p=5$ the same argument reduces the
question to the single local test at five. Equivalently,
in a diagonalization over $\mathbf Z_5$, strip off the even
power of five from the coefficient of even valuation.
The remaining unit must be a square modulo five. Indeed
the other coefficient has odd valuation, so their values
cannot cancel at equal valuation over $\Q_5$.

## 3. Rational replacement when the binary form represents one

Assume this test succeeds. Choose $s\in V_\Q$ of $Q$-norm
one that is integral at three with nonzero image in $Z$.
In fact at three one can take $s=f+t\lambda g$, since
$A-2tB+3t^2 C_0=1$ has a simple root modulo three.
The rational conic with a rational point has weak approximation
by the line parametrization. Choose $v\in V_\Q$ perpendicular
to $s$ with $Q(v)=p$, possible by the determinant. It
generates the complementary line of the integral binary
form at three because $\det Q$ and both norms are units
there. Its image in $Z$ is nonzero since $\lambda g$
has vanishing norm modulo three. After a sign change it
has the same image as $s$. Then
$$
                   s_2=(v-s)/\lambda,\qquad
 \operatorname{Gram}_H(s,s_2)=
                      \begin{pmatrix}3&\lambda\\-\lambda&p+1\end{pmatrix}.
$$
Both vectors are integral at three and form a basis there
by the determinant. They have $C$-signs $+1,-1$.
On the singleton use $s'=w'/p^{b_0}$, of norm three,
choosing a unit so its reduction is that of $s$.
The line lattice is stable by conjugation. The full gluing
at three is unchanged.

At the unique other prime $p$, the old minority discriminant
is the orthogonal sum of its two character components $G_i$,
each stable for the full group. In each use the characteristic
isotropic subgroup
$$
                   B_i=\sum_{j\ge1}p^jG_i[p^{2j}] .
$$
On a cyclic summand of length $l$ it is the multiple by
$p^{\lceil l/2\rceil}$, since this is the minimum of
$j+\max(0,l-2j)$ with the usual convention for the zero
subgroup. Orthogonal diagonalization over the unramified
quadratic ring gives the same assertion for the full
discriminant pairing. Thus enlarging the minority lattice
by $B_i$ removes the singleton part and leaves exactly
one residue dimension from the repeated part. There is a
single odd elementary length there since its rank is at
most two and its total length is odd. The new repeated
lattice also has one residue dimension.

For clarity, the surviving anti-isometry of the old gluing
identifies this minority residue module with the negative
of the corresponding reduction of the old repeated module,
equivariantly. We need only compare that repeated residue
module to the new one. Their positive characters agree,
and after factoring out the same source Tate line and
$\delta(c)$, conjugation is the involution on the Hom
module used above. At two, both residue lines have
semilinear conjugation over $\mathbf F_4$ and a unique
nonzero fixed vector, of the same norm since
$\mathbf F_2^\times=1$. At five diagonalize the rational
fixed lattice $V_5$ over $\mathbf Z_5$ with $Q$
coefficients $5^{2j}u,5^{2k+1}u'$. The even unit $u$
is a square and the determinant gives $u'$ a square
as well. The induced residual discriminant of the odd
summand for $H=3Q$ has fixed-line norm class $3u'$
or its inverse according to the generator. For the new
lattice the same calculation uses $Q(s)=1,Q(v)=5$.
The fixed norms thus agree modulo squares and the
isometry carrying fixed generators after a rational
rescaling intertwines conjugation. This proves full
Galois compatibility at $p$, including the negative coset.

Use the unchanged lattices at three and these gluings at $p$.
At every prime away from $3p$ take the indicated rational
repeated basis and singleton together with the old minority lattice. The new pure lattice there is
unimodular by its determinant and Galois stable by the
chosen signs. The isogeny, recovery, reflection and transfer
arguments of repeatedmixed:hecke now work over $\Q$.
The replacement has a rational trihedral line since the
projective span of $s,s'$ is rational and is the line of
the three reflected directions. The Hecke transfer of
Brauer--Manin nonemptiness uses C30/hecke.md, applying
the same polarized isogeny over the two function fields.
Thus the ordinary rational-field norm--trace hypotheses
suffice here. This descent does not cover the failed local
binary test at five.
