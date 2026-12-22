# Elliptic high-letter spin on disjoint twist supports

Calculation, 22 December 2026. This reduces the obstruction
to a cubic residue character in a field of fixed degree, together
with lower symbols. It does not prove the analytic estimate or
the initial local hypotheses.

## 1. Scalar conventions

Use arithmetic Frobenius and normalized tame residue one. Multiplication
of cochains in this note denotes cup, except for parentheses around
two scalar letters such as $(st)$, denoting pointwise multiplication.
The ground field is $k$, $\chi$ the nontrivial cyclotomic sign.
Scalar cochains are called additive or odd if the coefficients are
respectively $\mathbf F_3$ or $\mathbf F_3(\chi)$.
Use a finite old set $S$ containing the bad places, three, infinity
and enough primes to kill the strict degree-one kernel of either
scalar. Then $H^2$ injects into the local sum for either scalar, and
$H^3=0$ for the restricted group. Write $H_0,H_1$ for the additive
and odd degree-one groups unramified off $S$.

Fix the old scalar curve with positive first projection and digit
$\tau$, so the positive and opposite first Selmer groups are
$A\subset H_0$, $B\subset H_1$. Let $r=\beta\in A$, and fix
$b\in B$ in a complement to $\tau$, a nonzero old torsion digit.
Suppose $r$ admits a length-two Selmer lift with second letter $Y_0$,
so $dY_0=-\tau r$. With $A=\langle\alpha,\beta\rangle$ this is
automatic if the primary entry against $\alpha$ vanishes.
For instance the availability of an old Selmer lift of $\alpha$
suffices by alternation.

Use finitely many new split primes $i$ at which all $H_0$ vanish
and where the chosen complement to $\tau$ in $B$ vanishes.
Take $s_i$ odd with zero old localization, residue one at $i$ and
unramified elsewhere, by Poitou--Tate applied with unrestricted
unramified coordinate at $i$. A common nonzero residue other than
one merely rescales $s_i$ and the formulas below. Strict injectivity
ensures uniqueness as a class. For a split prime killing $H_1$ as
well we likewise have an additive $a_i$ with those local properties.
Identify odd local and additive coordinates coherently using the
representative of Frobenius.

In cochain formulas fix literal $s_i$ and identify the curves on
old decomposition groups by the chosen local scalar cube roots.
When the odd sign is locally nontrivial, an old-zero $s_i$ restricts
to a coboundary, which need not be literally zero. One may work
throughout over the fixed quadratic field $k(\zeta)$ and take the
appropriate sign projections, summing the local invariants and
dividing by two. This makes all old zeros literal. At the end,
invariant classes descend by restriction and transfer. For choices
of primitives below one may choose on the original group $G_k$
by using Poitou--Tate and testing annihilation after this restriction.
In particular there are no additional auxiliary primes from the
quadratic field. The coefficient $r$ is invariant over it and
$s_i,b$ are anti-invariant. In a fixed linear combination of the
tests take $b$ to be the corresponding linear combination of the
old complement. This $b$ will always denote a single nonzero
character.

## 2. Fixed data required of a variable prime

For each $i$ take $U_i$ odd with
$$
                   dU_i=-s_i r
$$
unramified on inertia at $i$, unramified off $S,i$, and locally
Kummer in the opposite scalar at $S$ after the sign restriction.
The right side is locally trivial. A primitive exists by the
restricted $H^2$ injection and can be made unramified at $i$ by
subtracting a multiple of $s_i$. To attain the old cosets modulo
the opposite local conditions by adjusting with $H_1$ the tests
are exactly $A$. For $x\in A$ take an additive primitive $z$
with $dz=xr$, possible by the local annihilation at split places
and vanishing of the additive $H^2$ at negative places.
The cochain $x U_i+(x s_i)r-s_i z$ is closed, since
$d(x U_i)=x s_i r$, $d(x s_i)=-x s_i-s_i x$.
Thus it suffices to require $z(i)=0$. When $A$ is spanned by
$\alpha,\beta$ these are the conditions on the Heisenberg center
and the diagonal square. At old negative places $s_i=dm$ locally,
so $U_i+m r$ is closed there. The correction is locally Kummer
after passing to the sign field. The preceding invariant tests
over that field, divided by two, therefore apply literally.

Call $j$ a pivot for the polarization if it kills $H_1$ and the
finitely many old degree-two readings for $b$ against $B$. More
precisely, take additive primitives $z_y$ with $dz_y=yb$ for
$y\in B$. Require $z_y(j)=0$ on a basis. Then choose an additive
$W_j$, unramified on inertia at $j$, with
$$
                   dW_j=-b s_j ,
$$
locally additive Kummer at the old places after sign restriction.
Indeed choose any primitive off $S,j$ and subtract a multiple of
$a_j$ to kill its residue at $j$. The old adjustment now costs the
tests $y\in B$, and $y W_j-z_y s_j$ is closed. At a negative old
place with $s_j=dm$, $W_j-bm$ is a cocycle and the correction
is again locally Kummer over the sign field.
All applications of local annihilation here use that over the
sign field the additive and odd scalar images identify with the same
Lagrangian, since the two isogenies identify there up to an
automorphism. The combined split and primitive conditions can in
particular be obtained by requiring splitting in a finite fixed
extension.

For a nonpivot $i$ choose $W_i$ with $dW_i=-b s_i$ unramified
off $S,i$ with no old prescriptions or assertion about its
residue at $i$. If necessary keep its residue as an additional
univariate datum. Throughout, the primitives are normalized cochains.

## 3. Which lower readings occur

Write $\xi=\sum_i s_i$. Suppose the final first Selmer groups are
$A$ and $(B/\langle\tau\rangle)\oplus\langle\tau+\xi\rangle$
via the fixed complement, and that the second letters can be made
locally Kummer. The two-prime freezing lemma is one source of such
data. A candidate second letter is necessarily
$$
   Y=Y_0+y+\sum_i U_i+\sum_i m_i s_i,\qquad y\in B.
$$
Indeed the difference is an odd cocycle, and subtracting the
indicated residues leaves an old opposite Selmer class. At old
places the second letter is obtained from the old local data and
the univariate restrictions $U_i$, with the scalar identifications
just described. In particular one may test any desired old gauge
prescriptions at this stage. At $j$ the first letter vanishes, and
the exact condition on $Y$ is that its local class be $m_j$
times $\tau+\xi$. Thus
$$
 (Y_0+y)(j)+\sum_i U_i(j)+\sum_{i\ne j}m_i s_i(j)
          =m_j\big(\tau(j)+\sum_{i\ne j}s_i(j)\big).
$$
The Frobenius lift at $j$ is immaterial, and $U_j(j)$ is an
arbitrary univariate datum for this purpose.

No choice in this scalar linear system uses the degree-three
symbol computed below. One can fix the $m_i,y$ on each stratum
of the finite lower data. This remains true if the local comparison
at old places uses the actual point in the other component
$\alpha$, as long as those low local letters are prescribed by
the ordered norm-plane inputs.

## 4. Polarization of the obstruction

In the equation $dZ=C_{\xi,Y}$ for the next letter over $(r,Y)$,
the varying part of the right side is
$$
  -(\tau+\xi)Y-\big((\tau\xi)+\tfrac12(\xi^2)\big)r .
$$
Indeed a scalar cubic twist acts by
$1+\lambda\xi+\tfrac12\lambda^2\xi^2$ through the first three
digits. The carry from lifting $r$ is fixed, and a change of
second letter has no additive carry at this precision since
$\lambda^2=-3$. The global obstruction paired with $b$ is measured,
up to an overall unit, by the local invariants of
$\Theta+b Z_v$ with $d\Theta=b C_{\xi,Y}$ and local Kummer
continuations $Z_v$. This is the cochain primitive formula for
the Cassels--Tate obstruction with the residual test in the first
argument. Its value depends on the chosen length-two lift, even
when $b$ does not survive the primary pairing.

First omit the terms $m_i s_i$ in $Y$. Constant and univariate
terms on the right use scalar primitives unramified off the
corresponding old set or old set plus one new prime. This follows
from cohomological dimension two applied to their product with
$b$. The separate terms are closed by subtracting the expressions
for one twist and the old twist and using the same $y$ throughout.
The old local continuations contribute only fixed local data
on the selected stratum. At all new primes $b$ vanishes, so no
local $Z_v$ there enters. At other places one can use unramified
local lifts.

Take two distinct indices $i,j$ with $j$ a pivot.
Write $s=s_i,t=s_j,U=U_i,V=U_j,W=W_j$. The mixed right side is
$$
     C=-s V-t U-(st)r .
$$
Choose $Q_j$ additive with
$$
                  dQ_j=b V+W r .
$$
The right side is closed. Its local class vanishes by the old
Kummer conditions after sign restriction, and at $j$ by $b=r=0$.
Thus the primitive exists unramified off $S,j$. Subtract a multiple
of $a_j$ to make it unramified on inertia at $j$ as well.

The exact identity is
$$
 b C=d\big(W U+(bs)V+(Ws)r-s Q_j\big).
$$
In fact $d(W U)=-b t U+W s r$, $d((bs)V)=-b s V-s b V+(bs)t r$
and $d(Ws)=-W s-s W-(bs)t-b(st)$. Substitution proves the formula.
At old places the only term left over the sign field is $W U$,
of invariant zero. At $i,j$ both $W,U$ are unramified cocycles
and $b=r=0$. The only variable contribution is therefore
$$
                -\operatorname{inv}_i(s_i Q_j),
$$
equal to $Q_j(i)$ in the convention in which an unramified
additive character cupped with a unit-residue odd character
evaluates to its arithmetic Frobenius value.

Restore the terms $m_i s_i$. Their contributions to the scalar
primitive use $m_i W_\tau s_i$ with $dW_\tau=-b\tau$ and
$m_i W_h s_i$ for all $h$. The first primitive exists by the old
Kummer conditions. The case $h=i$ is univariate, and for
distinct indices one may choose the pivot orientation with the
appropriate sign by reciprocity, as follows.

## 5. Reversing all lower symbols

For a pivot $j$ choose an additive $V_j$ with
$dV_j=r a_j$, unramified off $S,j$ and with zero residue at $j$
by adjustment with $a_j$. This exists by disjointness of the
local supports. For each $i\ne j$ the following are closed scalar
two-cochains:
$$
 \begin{gathered}
    s_i a_j,\qquad U_i a_j-s_i V_j,\qquad
    W_i s_j+W_j s_i+b(s_i s_j).
 \end{gathered}
$$
At the old places the terms vanish after the sign restriction.
At $i,j$ the third term $b(s_i s_j)$ vanishes. Hence
$$
 s_i(j)=a_j(i),\qquad U_i(j)=-V_j(i),\qquad
 \sum_v\operatorname{inv}_v(W_i s_j)=-W_j(i).
$$
The last equality gives $W_i(j)=-W_j(i)$ when $W_i$ also has
zero residue, and accounts for the correction if it does not.
The same closed identity with $i=j$ gives $W_j(j)=0$ for a pivot.
Along with the direct readings $s_j(i),U_j(i),W_j(i)$, these
express every lower mixed symbol against a pivot by a cochain
depending only on that pivot.

## 6. Genuine ramification of the resulting symbol

Work over a fixed finite Galois extension $M$ containing the
cyclotomic sign field and splitting $b,r$, and, if desired,
any further fixed data split at the moving primes. On $G_M$ all of
$$
                 s_j,\ a_j,\ U_j,\ V_j,\ W_j,\ Q_j
$$
are additive and hence cubic residue characters. In a family of
pivots with distinct underlying rational primes, consider any
nonzero combination of $Q_j$ and add arbitrary linear combinations
of all the lower characters.

For an active $j$ take positive inertia $x$ at $j$ with $s_j(x)=1$.
Choose positive $g,h$ dual respectively to $r,b$ in these two
coordinates. This is possible by independence, since on restriction
to the sign field $r$ and $b$ have opposite signs and are nonzero.
All fixed data are unramified at $j$. Then $[g,[h,x]]$ is a product
of conjugates of inertia, lies in $G_M$, and annihilates the lower
characters. Indeed they all factor on the positive group through
class-two groups. But $W_j([h,x])=1$, $U_j([h,x])=0$, and
$$
                         Q_j([g,[h,x]])=1
$$
with $[g,h]=ghg^{-1}h^{-1}$. The last formula follows by comparing
the two products using $dQ_j=b U_j+W_j r$. Every other $Q$ in the
sum vanishes on this iterated commutator. Thus some prime of $M$
above $j$ ramifies, independently of all lower-symbol coefficients.
The same argument works simultaneously for all nonzero
combinations of a fixed basis of $b$'s. A change of Frobenius lift
over the smaller field acts on the depth-three reading by adding
lower readings if the change preserves the split sign orientation, as is seen by expanding the same cochain formulas.

For use in a bilinear estimate, split the new primes into two
blocks with all indices in the second block pivots. Pairs internal
to a block, including pairs with two nonpivots, depend only on
that block once the finite lower colors and $m_i,y$ are fixed.
With $b$ nonzero the interaction of the two blocks in the
obstruction phase is
$$
         \sum_{i\ {\rm first}}\sum_{j\ {\rm second}} Q_j(i)
$$
up to a common unit and lower symbols. Any finite constraints or
weights on the mixed lower symbols can be expanded in their finite
Fourier basis. The proof above shows that none of those Fourier
coefficients cancels the ramification associated to an active
pivot. This is the algebraic reduction only. In particular it
does not justify replacing a sparse norm-plane family by an
unconstrained set of prime ideals.

