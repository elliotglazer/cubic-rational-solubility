# The obstruction to preserving the external axis

Suppose the ordered rational model has two close pairs at three, with
$v_K(y)=v_K(x-1)>3$, $v_K(\lambda)=1$, $K=\mathbf Q_3(\zeta_3)$,
and $g$ external. Suppose also that the opposition $\rho$ is unramified
at every sign-nonsplit rational prime different from three. Keep the local
marked and scalar first conditions of scalaraway:all and the signed
threefold of aone:action. In this setting there is an obstruction to
a proposed negative index adjustment. It applies to every finite ground
field extension and every common scalar, including choices not splitting
the line field.

Write $U_v$ for the local additive cohomology, $D_v\subset U_v$ for
the scalar additive first condition, $L_v$ for the threefold grade $B$
condition, and $\Pi_v$ for its plane projection. Set
$$
 D_{g,v}=\{a\in U_v:ga\in\Pi_v\},\quad
 x_{g,v}=\dim D_{g,v}/(D_{g,v}\cap D_v),\quad
 z_{g,v}=\dim D_v/(D_{g,v}\cap D_v).
$$
With $d_B,d_E$ the differences of the two global first Selmer dimensions
in the directions of tamebalance:indices, one has
$$
                 d_B-d_E=\sum_{v\mid3}(x_{g,v}-z_{g,v}).       \tag{1}
$$
In particular $d_E=1,d_B=0$ requires **at least one missing local
scalar direction on $g$**, even if arbitrary errors on $f$ are allowed.
The unit example of [unit.md](unit.md) is optimal in this sense.
This does not preclude correcting the missing direction globally.

## Proof at three

At a nonsplit completion $F$ write $H=F(\zeta_3)$, $d=[F:\mathbf Q_3]$.
The local scalar coefficient $C$ is invariant. The two-pair computation
of scalarkummer:ramified, first three paragraphs of the proof, gives
over $H$
$$
 L_H=(e+f)\mathscr D(C+h)\oplus(e-f)\mathscr D(C-h)
                    \oplus g\mathscr D(-C),
 \qquad h=[y],
$$
up to interchanging the two inner signs. Here $\mathscr D$ is the full
elliptic first condition. Only the strict depth inequality is needed,
and it is preserved under all extensions. Indeed $[x]=[1-y]=0$ and
$[x-1]=-[y]$. In each inner disk use the integral parameter with
the two labels at zero and one. The two complementary factors are
constant modulo cubes. Differences of the evaluations give the indicated
axis, and the elliptic coefficient follows by taking the parameter
close to zero and one. Inverting the parameter takes care of poles.
For $T=1/u$ with $u$ integral and $1-u$ a unit, $cT^2(T-1)^2$
is a cube precisely when $c^{-1}u(u-1)$ is a cube, and the evaluation
on $g$ is a unit multiple of $[1-u]$. Its coefficient is also available
by division of the $g$-kernel point. Interchange and inversion give
the other evaluations. These three subspaces already have dimension
$3(d+1)$ by the local square relation. This argument allows $h=0$
and does not restrict the valuation of $C$.

In grade $B$ the involution exchanges the two inner summands, since
it fixes the middle coordinate and negates both plane coordinates in
cube classes. Their descended dimension is exactly $d+1$, regardless
of $h$. The last summand descends to $gD_{g,v}$, with
$D_{g,v}=\mathscr D(-C)^-$ and $D_v=\mathscr D(C)^-$.
Consequently the adjusted local difference is
$$
 (d+1+\dim D_{g,v}-2)-(\dim D_v-1)-d=x_{g,v}-z_{g,v}.
$$
At a split-sign completion of degree $d$, the corresponding three
elliptic subspaces all have dimension $1+d/2$. Both sides of the
same equality are zero by the same decomposition.

## Other places

Away from three split-sign finite places have zero difference by local
duality and the square relation. At a nonsplit finite place $v\nmid3$,
every constant additive character is unramified since the residue size
is $-1\bmod3$. In particular $\alpha(I)=0$, and $\rho(I)=0$ by
hypothesis. The normalized inertia operator $R$ after removing the
scalar has $R-1=0\bmod\lambda^2$. As in scalaraway:all, the only
possible nontrivial action is unipotent with square-zero difference,
whose rational image is an isotropic line. The saturated line is
Frobenius-stable even though Frobenius is semilinear. Its reduction
would be an isotropic line stable under the two distinct signs on
$e$ and the plane. This is impossible since the middle norm is
nonzero and the plane anisotropic. Thus normalized inertia is trivial.

If $\tau=0$, the full first conditions are unramified. The two
indices are both zero. If $\tau\ne0$, scalar duality forces $D_v=0$,
so $\alpha_v=0$. The opposite torsion rows give the full odd plane,
forcing $\Pi_v=0$, while the middle torsion row $(\tau+\rho,0)$
gives the entire grade $B$ middle. In fact odd unramified cohomology
is zero at this place, so $\rho_v=0$. Both indices are now $-1$.
This proves vanishing of all finite differences away from three.

The archimedean terms and equal global kernel differences combine as
in tamebalance:indices, giving (1). If an inert prime with ramified
$\rho$ is available, [balance.md](balance.md) gives an actual negative
contribution there and the displayed hypothesis is essential. The
argument does not include an isolated pair, a pole, or the exact
borderline depth three.
