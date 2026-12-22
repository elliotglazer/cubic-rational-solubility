# Equal indices one in the ordered rational case

This is the numerical and degree schedule for the proposed variant with
$d_E=d_B=1$ and $H=(y+b,-f\beta+k'g\beta)$. The definitions of the
two indices are those of [excess.md](excess.md). All references to
old places below use the signed model of aone:action. The schedule
works equally for $b$ replaced by $b+c\rho$. It leaves the first graph,
the local membership of $H$ on the original summands, and the higher
pairings as separate inputs.

## One explicit supplementary field above three

Let $K=\mathbf Q_3(\zeta_3)$ and let $l$ be any sufficiently large odd
multiple of three. Put
$$
 D_0=\mathbf Q_3(\sqrt[3]2,\sqrt[3]3,\zeta_9+\zeta_9^{-1})
                  \mathbf Q_3^{\mathrm{ur},l},\qquad H_0=D_0K ,
$$
using compatible cube roots. Then $D_0$ has ramification index $27$
and residue degree $l$. Indeed over $K$ the three classes of $3,2,\zeta_3$
are independent. The first has valuation two, the second is a unit of
first nonzero depth two up to its sign, and the third has depth one.
None of their nonzero combinations is in the unramified line at depth
three. Their Kummer compositum has degree $27$ and is totally ramified,
since a nontrivial unramified quotient would give an unramified cubic
subextension. The first three generators of $D_0$ have degrees at most
three each and generate this compositum after adjoining $\zeta_3$.
This gives the degree and the disjointness assertion over $\mathbf Q_3$.

The restriction of $K^\times/K^{\times3}$ to $H_0$ is zero. The
three classes used above together with the unramified line exhaust
the four dimensions and the last line dies by $3\mid l$. This kills
every label difference, every required coefficient constant and all
the old elementary characters $\rho,b,\alpha,\beta$, after sign
restriction. The characters already vanish on $D_0$ by restriction
and norm. In particular the degree-nine line action splits there.
The local degree of $D_0$ over its original line field is divisible
by three, so any constant fourth invariant over that field dies too.

Take the local scalar $t=1$. All the hypotheses on the supplementary
field in alocal:donors (paper/alocal.tex, lines 566–690) now hold,
including $27=3\bmod4$. In every ordered geometry the full condition
on $H_0$ is $e\mathscr D(0)\oplus F\mathscr D(0)$. The covered
geometries are the two orientations of the integral close pairs,
including depth three, the pole after rescaling, and the isolated
integral pair. In the last case the square roots and traces used in
that proof are over auxiliary quadratic étale algebras only.
The descent and the value of the elliptic index give
$$
  d_{D_0}(E)=14l,\qquad d_{D_0}(P)=41l,\qquad
  \Delta_{D_0}=0,\qquad d_{D_0}(E)-[D_0:\mathbf Q_3]/2=l/2.
$$
Thus both grades have their full pure scalar plane. There is no
projected input modulo that plane, and no missing direction. Use
$y=\gamma=0$ on this summand and zero comparison. In particular
$H=0$ there, with no need to alter any marked higher value.
The same coefficient on copies of $H_0$ gives direct plane and
zero adjusted indices.

## Original retained summands

Use the product of the direction and sign algebras in middlestart:sum
with total degree $4a$ over each old rational prime, $3\nmid a$.
These are sign-split, so each has zero excess and zero adjusted
elliptic index. When a condition is first proved over a nonsplit
field, use its sign field with the full condition, before projecting
onto either sign. For the first-plane hypotheses the following is
the scope of the schedule.

* For ramified $\alpha$ at three use the coefficient and marked
  comparison of alocal:deepfull, [C29/independence.md](../C29/independence.md)
  and [C15/wild.md](../C15/wild.md). On the sign field the $g$ space
  equals the scalar space $D$. The inner spaces $D_+,D_-$ have
  intersection $I\subset D$ by the local tests there. Thus the
  projected $f$ space contains $D$, since $D_++D_-=I^\perp$,
  and the pure $f$ space $I$ lies in $D$. There may be extra
  projected inputs on $f$, but no missing scalar direction and
  no pure input outside $D$.
* For nonzero unramified $\alpha$ at three use the two depth-three
  comparisons of [C29/border.md](../C29/border.md) §§2–3. The first
  condition is a direct sum of its middle and the pure plane $FD$.
* For $\alpha=\beta=0$ at three use §4 there. At an isolated
  integral pair one may replace a $K(i)$ completion by two $K$
  completions with the coefficient of [C14/isolated.md](../C14/isolated.md)
  §§2–3. This preserves the degree. Any constant fourth term
  scales by degree in the zero-mark case.
* For $\alpha=0,\beta\ne0$ at three, if the old fourth invariant is
  not required, use §4 of C29/border.md. For the two deep pairs
  the choice $C=0$ gives $D^3$. In the isolated case use the two
  $K$ copies just specified. If fourth invariants are required, this
  last replacement needs separate verification. In the ordinary case
  of [C14/ordinary.md](../C14/ordinary.md) §2 the internal-$g$
  calculation of C29/border.md §§5–8 treats that separate input.
* Away from three the first conditions are those of scalaraway:all
  and the desired old choices of the tame comparison. In particular
  an active rank-one place may contribute a projected input with
  two nonzero plane entries. Its sign is split and its excess is zero.

These assertions invoke the indicated local results only. No assertion
that a new local comparison preserves an unstated higher test is needed
for the index calculation.

## One common degree and scalar

At any other old finite prime choose an odd-degree local extension
splitting the lines, the characters $b,\rho$ and the untwisted
three-torsion actions on the sign field as in tamebalance:indices.
For the extra two characters include their cubic radicals and conjugates
before taking a Sylow two-subgroup fixed field. The sign is the only
possible prime-to-three quotient involved. One can further enlarge
the odd degree by a factor of three for the constant fourth invariant.
Denote the degree by $m_v$. Use a uniformizer twist on this filler.
It gives direct plane, zero marked data and zero excess. On a nonsplit
completion the two finite indices are $-1,-1$, and on a split one
they are both zero.

Choose $l$ after the bounded number of tame places has been fixed.
Choose a sufficiently large odd $M$ divisible by $27l$ and all the
$m_v$, and put $N=4a+M$. At three use one $D_0$ and
$(M/(27l)-1)/2$ copies of $H_0$. At a nonsplit tame prime use one
odd filler and fill the remaining even multiple of $m_v$ by copies
of the sign extension of that filler. At an already split prime use
$M/m_v$ copies of the filler. Extra fixed pairs may be built into
$4a$ beforehand. The degree $N$ is odd and prime to three. Use
one real place, and impose these étale algebras by polynomial
approximation with a totally ramified place outside the old data
unramified in the fixed disjointness field.

Write $s$ for the number of nonsplit tame fillers counted once.
The archimedean contribution to the adjusted elliptic index is
$-1/2$. Including the common global kernel difference one, the
two provisional indices are therefore
$$
                     1+(l-1)/2-s .
$$
Choose $l$ large enough that this exceeds one by any required
bounded number. At good negative line-split primes use exactly
$(l-1)/2-s$ equal decrements. Unramified odd characters vanish
there, so $H=0$ with $y=0$. Good positive direct sites of the
graph, prescribed before the approximation to the scalar, have
zero index cost. At a direct site with $b=c\rho$ and
$\alpha=\beta=0$ one possible first choice is $y=c\tau$,
so $y+b=c(\tau+\rho)$ lies on the middle line.

One final positive prime in the ray-class argument of
paper/tamebalance.tex, lines 461–484, can be required to kill $b,\rho$
as well as the lines. Indeed their classes on the positive subgroup
are odd, so conjugating by a negative element negates their values.
The maximal exponent-three abelian quotient of the joint elementary
extension still consists only of the additive line characters
$\alpha,\beta$. The outside ideal has zero projection there by local
scalar solubility and reciprocity, as in the cited proof. Thus the
extra splitting requirement is compatible with the ray prescription.
This establishes $d_E=d_B=1$ for a single initial scalar and no new
plane deficits. Subsequent switches must separately preserve both
indices, the required first spaces and the indicated higher tests.
