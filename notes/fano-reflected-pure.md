# The reflected scalar graph when the coupled rows lose one rank

Continuation of fano-reflected-scalar.md. This conditional
calculation addresses missing rows on either side of that graph,
using secondary tests only on the private pure middle representatives.
The original local plane and opposition hypotheses are unchanged.
The missing-rank hypotheses here are sufficient, not purported necessary.

## 1. Two further configurations

Retain all the assumptions of Section 1 there except item 4.
Put $r=(u,v)$ with $u$ odd, $v$ additive. Replace item 4 by either
of the two configurations below. At a place with $r\ne0$ require
the local positive line image to be cyclic, so that $\delta$ on
the sign field is proportional to the common nonzero character.
The two coordinates below are taken after restriction to that field.

* **First configuration.** At every old place $u=0$ or $v=0$ locally.
  There are coupled copies of both pure directions, and on the copies
  the three rows $u,u^2/\tau,v^2/\tau$ are independent.
* **Second configuration.** At every old place $u=\pm v$ locally.
  There are mixed coupled copies on which $u,u^2/\tau$ are independent
  and $v,uv/\tau$ are independent.

In particular, a nonzero local character in the second configuration
occurs only at a split place. The conclusion remains that one can make
the mark genuine on the fivefold. The comparison below uses the
cochain identities in middlefour.tex. The fourth test is needed in
the first configuration. In the second the third letter suffices.

Let $S$ be the symmetric matrix with off-diagonals one and zero
diagonal in the first configuration, and $\operatorname{diag}(1,-1)$
in the second. The pure row $(0,Sr)$ is in the grade $A$ or $B$
respectively. Indeed locally $Sr=kJ_0r$ for $k=\pm1$ where $r\ne0$,
and one can restrict to the sign field and descend by degree two.
The old graph selection works unchanged with **even** $b,a=b-d_B$.
All rank hypotheses in the complement construction still hold:
$u,\tau+\rho$ are independent modulo $E_B$ and $v$ is nonzero
modulo $E_A$. The ranks of $(\gamma_A,\gamma_B)$ on the three
plane rows are $(1,3)$ and $(2,2)$ respectively. The extra pure
direction in each case is exactly the specified $S$. The first scalar
groups and their genuine points are obtained as before.

## 2. The trial for the extra row and a compatibility point

Write $\delta_S=-r^tSr/2$, so $d\delta_S=r^tS\cup r$.
Initially take the trial with plane $Sr+\lambda SY$ and middle
$\lambda\delta_S$. It can be made locally Kummer by a global
middle correction $\lambda\gamma$. Here and below $Y$ denotes the
specified old lower letters after the preliminary switch, with the
permitted shifts. The construction of the correction uses the old
relaxed graph *before* choosing the terminal norm pair.

In detail, where $r\ne0$ on the sign field compare with $k$ times
the marked trial. The remaining bottom plane lies in the opposite
scalar conditions since $(S-kJ_0)r=0$ there. Its middle may be
chosen in the projection $G_{\rm opp}$ by the plane inclusions.
Moreover the existing middle difference is already in that space:
$\delta_S=0$ on these directions and $\delta$ is a multiple of
the local line character. The two plane torsion rows put both
local line characters in the common $G$ over a split field.
At $r=0$ the plane difference is again scalar Kummer. Average over
the sign field if necessary. Thus the requested local change belongs
to $G_{\rm opp}$ modulo pure middle $E_{\rm opp}$. It can be made
globally since the corresponding global intersection with $T_{\rm opp}$
surjects onto $G_{\rm opp}/E_{\rm opp}$. At direct sum auxiliary sites
the opposite scalar middle condition suffices. The change by a common
split shift in $Y$ is harmless since $Sr$ is itself pure, and the
fresh shifts are dealt with by the local direct sum. In the second
configuration the corrected additive $\gamma$ vanishes at both
terminal primes.

In the first configuration $\gamma$ is odd. At $p$ it may read
$c(\tau+\rho)(p)$ with $c\ne0$. Subtract $c$ times the entire
opposite torsion row $(\tau+\rho,-G^{-1}r)$ from the second
letter, **including the plane part**. This gives an old middle
correction $\gamma'=\gamma-c(\tau+\rho)$ vanishing at $p,q$.
Here $c$ is already known by using the fixed tagged complement at
the second-kind sites, whose other characters are killed at $p$.
The new second plane is $SY+cG^{-1}r$. It is still the bottom of a
scalar Kummer lift on restriction to the sign field. The extra term
is a genuine first plane class and vanishes on all new sites. Denote
the corrected middle by $\Delta_S=\delta_S+\gamma'$ (or use
$\gamma$ in the second configuration). In particular $\Delta_S$
does not depend on the terminal switch. The preceding modification
is important because a nonzero unramified middle letter by itself
would fail the terminal condition.

In the first configuration take the primary radical on $A$ modulo
torsion to be the mark and the extra $S$, and on $B$ one private
pure middle test $\nu$. In the second take it on $B$ to be $S$
and on $A$ the mark and one private pure middle test $\nu$.
The indicated rows other than $\nu$ have the global two-letter
lifts above and therefore pair to zero. The other rows have
independent middle readings off the fixed characters, so the
primary choices are made by the same two sets of commutators.
The counts work since $a,b$ are even. Keep the private test $\nu$
supported on its own second-kind sites.

## 3. Primitives for the mark and the secondary test

For the mark, keep the full list of tests in Section 6 of
fano-reflected-scalar.md, including the primitive choices there.
When both pure coupled directions occur, the two independent
global adjustments of $L_u,L_v$ come directly from those copies.
In the all-mixed case the following compatibility replaces the
second independent adjustment.

The three conditions on the pair $L_u,L_v$ are, as before, the local
vanishing for the right side of
\[
             dV_J=\mu\cup\delta+L_*^t J_0\cup r,
             \qquad dL_*=\mu\cup r,
\]
the choices cancelling free shifts at the private sites, and the
three global reciprocity tests against $u,\tau,v$. Here $\mu$ is
odd. The local changes needed for the first condition can be made
as in the first note. At every site with $r\ne0$, in the all-mixed
case,
\[
              \mu\cup\Delta_S+L_*^t S\cup r
\]
then also vanishes in local cohomology. Indeed subtract $k$ times
the marked condition. The remaining pairing is that of $\mu\in G_B$
against $\Delta_S-k\delta\in G_A$. At $r=0$ the same conclusion
holds since the corrected middle lies in $G_A$. This expression is
globally closed before the proposed local modifications, so the
two global tests of the modifications against $u$ and $v$ agree by
reciprocity. A single mixed copy changes them by the same nonzero
amount since $u=\pm v$. The remaining test against $\tau$ is free
at the pivot. This proves the simultaneous compatibility for the
mark.

We also need the secondary pairing of the corrected $S$ trial against
$\nu$. Use
\[
              dL_*=\nu\cup r,\qquad
              dV_S=\nu\cup\Delta_S+L_*^t S\cup r .
\]
In the first configuration this is one of the same $L_*$'s as for
the mark. The second right side vanishes in local cohomology wherever
the marked one does: where $r\ne0$, $\nu$ vanishes, and where
$r=0$ the middle term pairs trivially with the pure local middle
test. In the second configuration $\nu$ is additive. Its $L_u$ is
odd and $L_v$ additive. At the private sites impose the two
cancellation conditions as in middleprobe:choice and elsewhere
require $L_*$ to be in the scalar lines, initially. For global
adjustment the tests are again $u,\tau,v$ with the additive and
odd components exchanged. More explicitly the two non-pivot tests
are $L_u$ against $v$ and $L_v$ against $u$. At each mixed active
place the local equation is
$\operatorname{inv}(\Delta L_u\cup u-\Delta L_v\cup v)=0$.
The two global tests therefore vary together. They agree initially
by reciprocity on
\[
                    \nu\cup\delta+L_*^tJ_0\cup r .
\]
Indeed after the desired local changes this vanishes in cohomology
everywhere: on nonprivate sites both $L_*$ and $r$ are in the
scalar lines on the sign field, and on private sites $r,\delta$
are zero. The pivot is available for the remaining condition,
since $L_v$ pairs $Y_v$ in the diagonal trial, and $Y_v$ is fixed
exactly there. This proves solubility.

Use middleprobe:theta for these primitives. If the first
configuration involved the extra plane correction $cG^{-1}r$,
the new term is a fixed old term in $C_0$ and is included there.
The primary and secondary tests have the same fixed old invariants
as in the first note. At $p,q$ kill $L_v$ in the first configuration
and $L_u$ for the extra test in the second. The latter readings are
independently adjusted by $[g_u,h_\nu]$ over $L$, with $h_\nu$
additive dual to $\nu$ and killing the odd data and $v$. This
preserves all old order controls. The marked $L_v$ prescriptions
are retained. The vanishing of the necessary readings is precisely
what is needed because the ordered $Y_v$ has zero inertia.

The extra secondary value can now be made nonzero. In the first
configuration use $[g_u,[g_v,h_\nu]]$, in the second use
$[g_u,[g_u,h_\nu]]$, with $h_\nu$ of the corresponding sign
and dual to $\nu$ among the relevant private and middle tests.
Both are commutators over $L$. In either case the inner commutator
has trivial line action and its prescribed $L_*$ value in the
indicated coordinate gives the nonzero coefficient
$S_{vu}$ or $S_{uu}$ respectively. For the first calculation
$h_\nu$ may have a central line reading; this does not change the
calculation since $\nu(g_u)=0$ and the inner commutator is trivial
on lines. Restore all marked readings using $[[g_v,g_u],h]$ as
in the first note. These changes do not affect the extra test,
since $S$ is symmetric, the correction is a character, and
$r([g_v,g_u])=0$. All lower data are preserved.
Thus the marked three-letter comparison is soluble, and the
secondary pairing on the two exceptional directions is perfect.

## 4. The extra row in the opposite grade

For both configurations the usual alternating group argument of
middleprobe.tex now gives the mark genuine and
$\lambda^2\Sha(P_i)[3^\infty]=0$ in both grades. Indeed the sole
survivor beyond the paired directions is the marked line, and odd
rank parity makes it genuine. The first kernels intersected with the
images of $\lambda^2$ are therefore zero; iterating $\lambda$ shows
the asserted exponent.

In the second configuration the image of a matched length-two
truncation, viewed in the opposite Tate–Shafarevich group, belongs
to its first kernel intersected with the image of $\lambda$. This
is spanned by the pure row $S$. It can be removed **without a
fourth test**. Subtract the appropriate multiple of $\lambda$
times the two-letter trial of $S$ from the three-letter solution.
The middle at the second letter is unaffected since $S$ is pure.
On the scalar side subtract the same multiple of
$\lambda J_0^{-1}S(r+\lambda Y)$. This is a genuine scalar
continuation: $J_0^{-1}S$ exchanges the two scalar grades and
multiplication by $\lambda$ exchanges them back. The free third
middle absorbs $\Delta_S$. This preserves the entire specified
comparison and makes the two-letter truncation genuine. As in
the first note the plane discrepancy at the bottom of a genuine
continuation belongs to $R_A$ and can be absorbed using the
genuine scalar points.

## 5. The extra row in the marked grade

In the first configuration the analogous correction in Section 4
would change the second middle coordinate, which is not free.
Instead use the fourth test against $S$ of middlefour.tex.
We verify the arithmetic changes for the two different signs.
Write $D_g$ for the upper-right block of the line action in that
paper, with $D+D^t=-rr^t$. We need a cocycle and a primitive
\[
 x_S=(d_S,\Delta_S,Sr),\qquad
 dd_S=-r\cup\Delta_S-D\cup Sr,\qquad dP_S=[x_S\cup\eta].
\]
Here $d_S$ has signs $(+,-)$ and $P_S$ is additive.

The first condition is locally soluble. At a place with $r=0$
there is no obstruction. At $r\ne0$ subtract $k\eta$ on restriction
to the sign field. It remains to solve
$dd'=-r\cup(\Delta_S-k\delta)$, soluble since the middle difference
belongs to $G_B$ and the coordinates of $r$ belong locally to
$G_A$. This uses the plane torsion rows and scalar annihilation
over the sign field. By degree-two injection the first condition
can be solved globally.

At a split place with $r\ne0$, vary the two local entries of $d_S$
so the second right side vanishes in local cohomology. This is
possible by pairing with $J_0r$. At a split place where $r=0$
the pairing reduces to the middle $\Delta_S$ against $\delta$,
which is zero. Indeed both belong to the common middle projection
with plane in the scalar lines, and this projection annihilates
itself in split coordinates. For $\delta$ this follows from the
local lower comparison at the zero top. At nonsplit places additive
degree two vanishes. At a free site where $Y$ changes require
$x_S$ locally Kummer on the fivefold, exactly as in middlefour.tex:
$\Delta_S$ lies on the scalar middle line and one chooses the dual
plane terms by division of the middle point, with both scalar
lines still free by division of dual plane points.

For these local adjustments the global tests are $u,\tau$ on the
first entry and $v$ on the second. The coupled pure-$u$ copy leaves
the first entry free since its projection on $J_0r$ vanishes. The
pure-$v$ copy leaves the second free. This takes care of $u,v$.
At the pivot only $Y_u$ can vary. Its plane contribution is in the
second coordinate of $J_0Y$, so the first dual coordinate of $d_S$
is free and takes care of $\tau$. These choices give the desired
global solution by duality and degree-two injection.

Apply the fourth formula of middlefour.tex to $x_S,P_S$. The
identity there with $\Theta_0-[(x_S\tau')\cup\eta]+\tau'\cup P_S
-[x_S\cup X_w]$ is unchanged since it is formulated on the graph
using the sign action. In the verification of independence of the
old higher choices use the scalar second plane
$SY+cG^{-1}r$ in the subtraction if the adjustment in Section 2
was made. This is a local scalar Kummer lift. Its extra term cancels
on both sides of that subtraction and the remaining formula still
uses precisely $x_S$. Common shifts are harmless since $Sr$ is
pure. At a free place the first-kernel Kummer change pairs to zero
by the choice of $x_S$. At the pivot a change is on the second
plane coordinate only, and the omitted first dual coordinate thus
has no effect.

At $p,q$ we have $\Delta_S=0$ and we require the second coordinate
of $d_S$ to vanish. This suffices for the third and fourth local
terms since the inertia of $Y_v$ is zero. On $G_L$ that coordinate
is an odd character. Indeed $v=0$ there and the bottom entry of
$D_gSr$ vanishes since $D_{22}=0$. Thus there is no Artin total
to be repaired. Put $z=[g_v,g_u]$ and $N_v=[g_v,z]$. We have
\[
                  x_S(N_v)=(-D_z S e_v,0,0),
\]
where $e_v$ is the second coordinate vector, by the same direct
calculation as middlefour:N. Its second dual entry is nonzero.
Commuting $N_v$ once more with the negative element changes just
this odd entry by a factor $-2$ and permits its adjustment separately
at both representatives within $[G_L,G_L]$. The additive triple
readings are unchanged because $N_v$ has zero first and second
readings. Alternatively make this choice before the triple readings.
The subsequent brackets involving the dual private elements,
as well as the brackets used for the other third-letter tests,
act trivially on $x_S$: a bracket with an element killing $r$
has zero plane and zero middle there, and its line image is
trivial. For $[z,h]$ both plane components vanish and the action
of $z$ is by a plane-to-dual map.

Finally $[g_u,N_v]$ is a commutator over $L$. It leaves all lower
choices untouched, and changes the $P_S$ reading by the nonzero
unit $(-D_z S e_v)^t J_0 e_u$. This makes the fourth invariant
zero. The reading is independent of conjugacy over $L$ since
the second dual entry has been killed. By adjointness this test
forces the length-two truncation to be genuine, as in middlefour.tex:
if $x_3$ is the image of the matched lift then $\lambda x_3=0$
if and only if $x_3$ annihilates the image of $\lambda$ on the
opposite finite group. That image is spanned by the extra row $S$.
Absorb the remaining plane discrepancy in the genuine scalar lifts
as before.

These two calculations do not handle a single pure direction
with no other coupled direction supplying the required ranks.
They also retain the full local inclusion hypotheses of the
preceding note.
