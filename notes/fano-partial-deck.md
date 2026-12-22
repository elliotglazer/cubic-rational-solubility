# The partial deck action for the repeated Heisenberg pair

Calculation, 22 December 2026. This gives constraints and a reduction, not a stopping theorem. Notation is that of paper/definitepair.tex. Work over the positive Sylow field k, so that $\mu_3\subset k$. Let $J$ be principally polarized, let $\sigma$ be its deck, and let $M=J[\lambda]$. Write $A$ for its marked torsor, based geometrically at the point labelled $\ell_{12}(0,0)$, so arithmetic descent in these coordinates is $x\mapsto s x+\eta_s$ and the deck is linear. Assume $S=H_3$ on the lines and a scalar CM pair, with

\[
      j:E^2\hookrightarrow J,\quad C=j(E^2),\quad
      W=C^\perp,\quad f=j^\dagger,\quad H=fj .
\]

The primitive pair of the repeated case gives such a $j$ over $k$. More precisely the full $\mathbf Z[\zeta]$ Hom lattice with common finite character axes recovers the abelian surface over the algebraic closure, and twisting the source to absorb the common character descends the isomorphism. We choose the two first kernels to map to $z,u$ in this order. Write $D=C[\lambda]=\langle z,u\rangle$. We may choose a common source kernel generator. Then $f$ on $M$ is the two linear functionals $(\cdot,z)_d,(\cdot,u)_d$ times the same nonzero scalar, by adjunction on first kernels. In particular $W[\lambda]=D^\perp$. Throughout this note $\pi=\sigma-1$, an associate of $\lambda$.

## 1. No principal lattice repair of the projector

In any principally polarized lattice with saturated, deck-stable, definite CM plane $C$, the intersection $C\cap W$ is its polarization kernel. Indeed $J\to C^\vee$ is the dual of the inclusion followed on the source by the principal isomorphism, so its kernel is connected and equals $W$. Its restriction to $C$ is the polarization. Therefore the transformation $G$ which is $\sigma$ on $C$ and identity on $W$ is integral if and only if $\pi$ kills $C\cap W$. Necessity follows on the intersection itself, and sufficiency by descent through the addition isogeny.

If $D$ is totally isotropic, every entry of $H$ lies in $(\lambda)$. The elementary divisors at $\lambda$ are either both of length one, or both of length at least two. This follows on noting that the diagonal entries are multiples of three, and that $H/\lambda$ reduces to an alternating matrix. In the length-one case
\[
                \det H/3\equiv -N(H_{12}/\lambda)\equiv-1\bmod3.
\]
Positivity now forces an away-from-three prime factor of the polarization kernel. Indeed some rational prime $q\equiv2\bmod3$ has odd exponent in $\det H$. In the deeper case already the $3$-part is not killed by $\pi$. This excludes the projector repair also **after any prime-to-three isogeny**, as long as the replacement has principal polarization, deck-stable CM plane of one tangent type and isotropic first kernels. For the repeated $H_3$ action the last holds again if the marked linear action is unchanged, since its fixed space is the isotropic plane in the rotation model. This argument uses no invariance of the original polarization under the isogeny.

## 2. Removing the away-from-three gluing without principal polarization

For the rest assume both lengths one. Put $J^*=(C\times W)/D$ with the anti-diagonal embedding in the sum. Then $J^*\to J$ is a prime-to-three isogeny, by the computation of the intersection. Identify first kernels, the marked cocycle and all first-kernel Galois actions by it. In particular membership in the Kummer subgroup for the mark, on any common twist, is unchanged. One can see this by composing the isogeny with an inverse up to multiplication by its degree, which is invertible on the first kernel. We use the pullback polarization on $J^*$, which is unimodular at three. The partial deck $G$ is now integral. Write $A^*$ for the torsor under $J^*$ with the same mark.

There is a **free** affine lift $g$ of $G$ to $A^*$ commuting with its deck. To check this write $R=G-1$. On rational Tate modules
\[
                         R=j(\pi H^{-1})f .
\]
Modulo $\lambda$ the middle matrix is a nonzero skew matrix. Thus for some $c\in\mathbf F_3^\times$
\[
                    R\eta_s=(s-1)v,\qquad v=c(e_1-e_2)\in M .
\]
Indeed apart from the common scalar take
$B=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$.
The two functionals on $\eta$ give $(0,a-b)$ on $r_{(a,b,-a-b)}$ and $(-1,0)$ on $p$. Multiplication by $B$ and mapping into $D$ give $-(a-b)z$ and $-u$, exactly the differences of $e_1-e_2$ under the rotation and $p$. This proves the identity on generators and hence on the group.

Now $g(x)=Gx+v$ is defined over $k$. It commutes with the deck since $v\in M$. It has order three since $v\in D^\perp=W[\lambda]$, $Gv=v$ and $3v=0$. It is free since $v\notin C$, whereas $(G-1)J^*\subset C$. Moreover every other commuting affine lift differs by translation by an element in $M^{H_3}=D$, hence is also free. In particular passing to a nonprincipal lattice does not produce an extra fixed elliptic locus for this transformation.

## 3. The complementary action and its obstruction character

The element $h=\sigma g^{-1}$ acts as the identity on the $C$ direction and has translation $-v$. Its geometric fixed locus is the union of three translates of $C$. Indeed in sum coordinates the equation is $\pi w=v$ in $W$, since $W$ embeds into $J^*$. Its solutions are a translate of $W[\lambda]$, and two give the same component exactly when they differ by $D$.

Write $q:J^*\to W'=W/D$ for the quotient by $C$ and $\bar v=qv$. This nonzero rational point generates the line $W[\lambda]/D$, fixed pointwise. Choose $w_0$ with $\pi w_0=v$. In coordinates on $W'$ the component labels are $q w_0+\mathbf F_3\bar v$. On twisting the whole construction by descent $\sigma^{\kappa_s}s$ with $\kappa$ any cubic character, the permutation character $\epsilon_\kappa$ of these three labels satisfies
\[
  \epsilon_\kappa(s)\bar v=
       \sigma^{\kappa_s}s(qw_0)-qw_0+q\eta_s,\qquad
                  \epsilon_\kappa=\epsilon_0+\kappa .
\]
The first equality follows from the descent of $h$. The second uses $\pi s(qw_0)=\bar v$ and $\sigma\bar v=\bar v$. Thus exactly **one** twist over $k$ has rational fixed-component labels for this action. The images of all three labels are rational points on its projected torsor.

On every twist the same equality also gives
\[
  [q\eta]=[\epsilon_\kappa\bar v]\quad\text{in }H^1(k,W'_\kappa)
\]
after passing to the Weil--Châtelet group. In first-kernel cohomology the difference is a torsion Kummer class, up to sign, for $\bar v$. This isolates a central character on the mixed factor. It does not remove the two independent projected elliptic classes. Moreover the three fixed components on the distinguished twist are permuted cyclically by $\sigma$, since $\pi w_0=v$. One cannot treat a single one as a deck-stable elliptic surface and retwist it freely.

## 4. An identity that persists if the polarization is deeper

For any length with $D$ totally isotropic, let $B$ be the skew matrix above, with sign and common scalar adjusted. On the original $J$ one still has
\[
             jBf\eta_s=(s-1)v .
\]
Put $W_0=J/C$, $q_0:J\to W_0$. The point $q_0v\in W_0[\lambda](k)$ is nonzero. Its connecting image for $0\to E^2\to J\to W_0\to0$ is $[B f\eta]$ in $H^1(k,E^2)$. All statements persist under cubic twists. This gives an actual rational source of the relation $j_*[B f\eta]=0$, even when the partial deck is not integral at three. It does not imply $[B f\eta]=0$.

There is no second independent matrix giving the same identity by a first-kernel correction. In fact suppose $jB'f\eta_s=(s-1)v'$ with $v'\in M$. The rotations force the $h$ component of $v'$ to vanish because the images of their middle components would otherwise span a plane, whereas $f\eta$ has rank one on rotations. For the remaining middle component $x$, they force $x$ to be a scalar multiple of $e_1-e_2$ modulo $\langle u\rangle$, and the permutation then fixes the other column of $B'$ as above. Hence $B'$ is proportional to $B$ modulo $\lambda$.
