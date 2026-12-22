# A scalar multiplier test from the branch labels

Here is a complement to [C15/linear-norm.md](../C15/linear-norm.md)
§8 which applies also to the binary parameter. Let $K$ be a
number field containing $\zeta$ and take nonzero, independent
constant characters $x_1,x_2:G_K\to\mathbf F_3$. Write
$E_t:Y^2=X^3+t^2$, $\lambda=\zeta^2-\zeta$, $T_t=(0,t)$.
Suppose $t\in K(u)^\times$ has nonempty branch locus modulo
cubes and the smooth projective model $C$ of $s^3=t$ has
exactly nine geometric ramification points.

**Proposition.** Suppose both $E_t$ and $E_{ct}$ for
$c\in K^\times$ have two rational points over $K(u)$ with
first $\lambda$-Kummer characters $x_1,x_2$ respectively.
Then $c\in K^{\times3}$. It suffices that both pairs span
the same two-dimensional space of constant first characters.
If the scalars are over $k$ with $[K:k]\le2$, the same
conclusion holds over $k$.

In fact a single common first character $x$ already forces
the cubic character of $c$ to be proportional to $x$ under
these hypotheses on the first pair and the nine branches.
More generally the single-character assertion applies whenever
the action on the ramification points is transitive and abelian.

## 1. A division test on the geometric cover

Let $D$ denote the deck transformation $s\mapsto\zeta s$.
For any two maps $f,g:C_{\bar K}\to E_1$ satisfying
$fD=\zeta f$, $gD=\zeta g$ call the values on the ramification
points their labels, in $\langle T_1\rangle$. Suppose the
labels agree. Then
$$
                 g-f=\lambda h,\qquad hD=\zeta h              \tag{1}
$$
for a geometric morphism $h:C_{\bar K}\to E_1$.

Indeed pull back $\lambda:E_1\to E_1$ by $g-f$. The result
is an étale degree-three torsor over the curve with the action
$(P,R)\mapsto(DP,\zeta R)$. It commutes with kernel translation.
Over each ramification point all three points in the fibre are
fixed. The quotient is thus an étale degree-three torsor over
$C/\langle D\rangle=\mathbf P^1$. To check étaleness at a fixed
fibre use the three completed local rings. Each is the completed
local ring of the base curve with the same action, so each
invariant ring is the local ring of the quotient after completion.
Elsewhere descent is through a free action. The quotient torsor
is trivial over geometric constants by Riemann–Hurwitz. A
component selecting one sheet gives the equivariant lift in
(1), equivalently by pulling back the trivialization. The same
argument permits a constant difference of labels after translating
one map by a kernel point.

## 2. A second finite difference

Fix $r^3=c$ and write $\sigma r/r=\zeta^{\kappa(\sigma)}$.
For one of the common first characters $x$ take ordered divisions
$Q,Q'$ on $E_t,E_{ct}$ with translation $x T_t,x T_{ct}$
respectively. Their first Kummer characters are constant, so
both divisions are defined over $\bar K(u)$. Trivialize by $s$
and $rs$ respectively and call the resulting maps $f,g$.
With the constant action extended by fixing $u,s$ we have
$$
          \sigma f=f+x(\sigma)T_1,\qquad
          \sigma g=\zeta^{\kappa(\sigma)}g+x(\sigma)T_1.       \tag{2}
$$
Both are equivariant for $D$ and $\zeta$. On branch labels
the extra rotation is invisible, so the label difference is
constant on each Galois orbit. In the nine-branch situation
the simultaneous labels for the first pair give a single orbit
of nine points: they translate by all of $\mathbf F_3^2$.
Translate $g$ by one kernel point to equalize the labels.

Apply (1) and then (2). For
$m_\sigma=(\zeta^{\kappa(\sigma)}-1)/\lambda\in\mathcal O$
one obtains
$$
            \sigma h-h=m_\sigma g+c_\sigma T_1 .
$$
Modulo $\lambda$, $m_\sigma$ is a fixed nonzero scalar
$d$ times $\kappa(\sigma)$ since $\zeta-1$ is associated to
$\lambda$. If $L,B$ are the label functions of $h,g$, this says
$$
        (\sigma-1)L=d\,\kappa(\sigma) B+c_\sigma,\qquad
        (\sigma-1)B=x(\sigma).
$$
The actions on label functions are permutations by inverse
Galois elements, and the action on the nine points factors
through the abelian translation group. The two successive
differences therefore commute, so
$$
                    \kappa(\sigma)x(\tau)
                   =\kappa(\tau)x(\sigma).                    \tag{3}
$$
Using (3) for both $x_1$ and $x_2$ forces $\kappa=0$.
Different bases can first be brought into agreement by
integer linear combinations of the points. Finally restriction
on cube classes to an extension of degree at most two is
injective by the norm.
