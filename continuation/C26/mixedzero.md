# A second active local choice and a first-layer mixed stop

This is a simpler variant of simultaneous.md suggested by C10. Keep its numerator hypotheses, including the prime-value assumption, the two independent signs and a retained active place with nonzero second good-axis reading. Add one further completion at an active rational pole with scalar $t=-\alpha$, in the notation of C10/stopping.md. It may lie above the same rational prime. We explain the compatibility with the tangent realization and lower corrections of C10/euler.md. With the changes below the target indices are
$$
                         (e_{E_1},e_B,e_W)=(1,1,0).
$$
They suffice for the full first-layer stop on all three separated factors, without the additional mixed pairing of mixedstop.md.

## 1. The extra branch

In C10/euler.md §3 split the initial local field at one active pole into at least two sufficiently large unramified completions, of total degree the unchanged initial degree. For example use two of degree 28 for total degree 56. Use the ordinary choice of §4 there on all but one of the completions. In particular preserve one nonzero good-axis reading when the only active rational prime is $1\bmod9$. The following alternative choice is used at the last completion.

Work in the coordinates of centers.md §1 with
$$
                  b_0 y^3-x^3=z^3-w^3=T,\qquad v(b_0)=1,2 .
$$
Here $[b_0]=-\alpha$. Take $w=y=1$, $x\ne0$ sufficiently small, $z$ near one solving the equation. The valuation parity and unit square class of $x$ can be chosen to make $b_0 x w y z$ square. The projected center thus has split branch directions, as does its companion $X'=(-w,-x)$. The scalars have respective classes $-\alpha,0$. The reductions on the cone cubic of C10/euler.md §4 are $B_0=(0:1:1)$ and $-e=(-1:0:1)$, in the order $(x:w:z)$. They are distinct, as is $e=(1:1:0)$. Perturb in the indicated open sets to avoid exceptional directions and lines. On the tangent normalization at each center take a parameter sufficiently near a branch, retaining all the local conditions.

Both scalars admit the first mark by C10/stopping.md. At $t=-\alpha$ the two exchanged axes are ramified, with opposite first conditions both the line of $\alpha$. The local divided difference (2) of C10/lower.md lies in this ordinary pair Kummer space. Indeed one compares a local original lift projected to the pair and the actual pair Kummer with identical first cocycle, then applies bottom exactness. Choose this whole divided difference as the prescription for the two correction characters. Both entries are multiples of $\alpha$, so their cups with the respective inflated tests $\alpha,\psi=\alpha$ vanish. Their cup with the scalar for the final positive-character reciprocity test vanishes as well.

At $t'=0$ the good-axis second reading is that of $f(-e)$ in the notation of C10/euler.md §4. The same first-division convention is used there and here. Thus the sum of the two new unramified good-axis readings is unchanged from the two old ones. For $4,7\bmod9$ the old sum is $2f(e)=-f(e)$ modulo three. For $1\bmod9$ the old sum and $f(e)$ are both zero. Since the ramified components contribute nothing to the inflated tests, the two Poitou equations are unchanged. Splitting the chosen initial completion also preserves the old contribution, by additivity of residue degrees in the unramified copies. The other active place with nonzero reading is retained independently. It still supplies the local modification in induction.md §5 at every even step, even if no rational active pole is $4,7\bmod9$.

## 2. The centered indices

Use the numerator field $K$ of degree 27 from C10/euler.md §2. Replace its single noncyclotomic $K'$ factor by $K''=K(\sqrt3)$, keeping $T=1$. The same center formulas of §3 there apply. By §2 the distinguished cube has centered index zero over $K''$, and the paired index remains zero. The torus calculation is unchanged, so the centered mixed index is $-1$. The other completions at three remain cyclotomic.

In the lower-character construction of C10/marking.md §2, keep $p_+$ of sign $(+,-)$ and take $p_-$ split completely in $L$ instead of of sign $(-,-)$. The dual coefficient is still trivial there. In (1) of that note the inflated test $\psi$ remains zero on the new Frobenius. The remaining evaluations are arbitrary on the line kernel and $y_+(p_-)=0$ can be imposed by its independent private inertia at $p_+$. The other character vanishes at $p_+$ by its ordering sign. Thus both characters are obtained by exactly the same Poitou equations. At $p_-$ choose the scalar class of the ramified negative-ordering character in the local Kummer basis, with sign giving valuation one modulo three. It is now essential to match the unit class as well. The simple-root argument in C10/euler.md §6 gives this choice. Both pure first graphs then contain the prescribed character after ordering.

Keep the single noncyclotomic $p_0$ of sign $(-,+)$, and the two independent sign toggles at $p_+,p_0$. The designated output prime still has sign $(+,-)$, and the two corrections vanish there for the same reasons as in C10/euler.md §6. The centered contributions in (2) of that note now sum to
$$
                (0,-1,1)+(0,0,-1)+(1,2,0)=(1,1,0).
$$
Preserve the later split and cyclotomic local prescriptions in §7 there. The two sign characters used above have independent private ramification, as before. The primary higher lifting argument here uses the nonzero active reading throughout, so it does not require the additional cross-pairing construction for the case of no active pole.

## 3. The first dimensions

At $t=-\alpha$ the pure pair inverse on each sign line is now $\langle\alpha\rangle$, the distinguished condition. For the mixed factor the first $e_2$ coordinate still has the same line, while the $e_1$ coordinate is unramified. This follows from the inertia projectors in C10/stopping.md, since the normalized mixed digits are $m_1=\alpha,\ m=0$. Thus the containment in simultaneous.md §1 still holds. The new place excludes $\alpha e_1$ even in the projection of the opposite mixed first condition, by its ramified valuation. On the other hand the torsion class $(t+\alpha)e_1$ remains present.

In simultaneous.md §2 the mixed inflated dimensions are now $1,0$ and the uniform dimensions $0,1$. Indeed the old active reading still excludes the sign-$1$ and sign-$\sigma$ uniform directions. In §3 of that note on the opposite mixed side subtract the torsion Kummer of the common sign-$\chi$ residue. The only remaining possibility on that coordinate is a multiple of $\alpha$ by inflation. The new $t=-\alpha$ projection condition forces that multiple to vanish, regardless of the other coordinate. This replaces the subtraction of the previous inflated $\alpha e_1$. Every other step in §§2–4 there is unchanged. The simultaneous dimensions are consequently
$$
              E_1:(1,0),\qquad B:(2,1),\qquad W:(1,1).
$$
The rank bounds and torsion dimensions exhaust these spaces under the stated finiteness hypotheses. Both first isogenies are therefore injective on three-primary Tate–Shafarevich groups, forcing their vanishing on every separated factor by composition. The return of mixedstop.md §5 now needs only length $2r+1$ on the original lattice.

The local and lower corrections of §§1–2 using the two active scalar choices also apply in the denominator branch **when an active pole exists**, with the corresponding degree and separate three-adic calculations. No inclusion of the denominator first conditions above three is asserted here.
