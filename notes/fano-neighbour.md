# An exact neighbour and the marked class for the rotation subgroups

Note, 21 December 2026. This is a reduction, not a claim that the marked class is Kummer. Use fano-ambient and fano-independent. Throughout this note $k$ does not contain $\mu_3$, the sign is independent of the action on the lines, and the latter action is a subgroup $V_0$ of the three commuting rotations $V$. Thus $G=V_0\times\langle\chi\rangle$ is the joint finite image. Write $K=k(\mu_3)$ and let $L$ split this joint image.

## 1. Lattice calculation

Write $\mathcal O=\mathbf Z_3[\zeta]$, with $\lambda=\zeta-\zeta^{-1}$, so $\bar\lambda=-\lambda$ and $\lambda^2=-3$. Use the covariant Tate lattice with a change of sign
$$
                    T=T_3(J_t)\otimes\chi.
$$
Consequently $T/\lambda T=M=J_t[\lambda]$ via division by $\lambda$: the sign above cancels the sign of $\lambda^{-1}$. Put $E=\langle e_1,e_2,e_3\rangle$, $Z=\langle z\rangle$ in the coordinates of fano-independent. We normalize $h$ by a multiple of $z$ so that $h,z$ form a hyperbolic pair, $\beta(h,z)=1$. The residual rotations fix $z$, fix $E$ modulo $Z$, and take $h$ to $h-a(g)$ modulo $Z$ for the vector $a(g)\in E$ of rotation exponents. The mark $\eta$ has a representative in $Z^\perp$ with middle coordinate
$$
                  N a,\qquad N=\operatorname{diag}(-1,1,0).
$$

The principal polarization provides a unimodular Hermitian form $H$ on $T$, with reduction a nonzero multiple of $\beta$ (normalize that multiple to one). Concretely the trace pairing using the inverse different $\lambda^{-1}\mathcal O$ translates the alternating Weil form to this Hermitian form by taking $\operatorname{Tr}(H/\lambda)$, after fixing a compatible choice of roots of unity for the Weil form. The adjoint of the deck operator is its inverse. Thus the Hermitian multiplier of $g$, including its semilinearity, is the product of the 3-adic cyclotomic character and $\chi(g)$, and is $1$ modulo $\lambda^2$. The lattice for this form is self-dual precisely when it is so for the Weil form. These assertions also follow directly from the two pairings with an element and its product by $\lambda$.

Assume
$$
                  f(g) Z\subset Z\quad(g\in G_L),\qquad
          f(g)=(g-1)/\lambda\bmod\lambda\quad\text{on }T.              \tag{1}
$$
This condition is independent of the scalar twist. Choose a lift $\tilde z$ in $T$. The class of $(g\tilde z-\tilde z)/\lambda$ modulo $\lambda$ and $Z$ is a cocycle in $(M/Z)\chi$ vanishing on $G_L$. It inflates from $G$ and is a coboundary there: the central element of order two acts as $-1$. Replacing the lift by $\tilde z+\lambda t$ therefore gives
$$
                   g\tilde z=(1+\lambda c_g)\tilde z
                                      \pmod{\lambda^2T}.                 \tag{2}
$$
We can choose a hyperbolic pair of lifts $\tilde h,\tilde z$ extending this one without changing $\tilde z$ modulo $\lambda^2T$. Indeed $H(\tilde z,\tilde z)$ lies in $3\mathbf Z_3$, so the ordinary Hensel equation varying it along a lift of $h$ has unit derivative. Then normalize the pairing and add a multiple of $\tilde z$ to the lift of $h$. Complete by lifts of the middle space orthogonal to this pair. In the rest of the calculation write the same letters for lifts.

Define the two new lattices in $T\otimes\mathbf Q_3$ by
$$
 T_0=\{t:\ t\in T,\quad t\bmod\lambda\in Z^\perp\},\qquad
 T'=T_0+\mathcal O\lambda^{-1}z.
$$
The first has basis $u=\lambda h,e_i,z$, and the second has basis $u,e_i,v=\lambda^{-1}z$. Both are Galois stable by (2). The latter is unimodular with $H(u,v)=-1$. Under (2) the action on the first reduction has the decomposition
$$
            T_0/\lambda T_0= Z^\perp\oplus\chi u.                        \tag{3}
$$
Indeed the coefficient of $h$ in $g e_i$ vanishes modulo $\lambda^2$ by pairing against $g z$, and similarly for $g z$ by (2). Also $g u=\chi(g)u$ modulo $\lambda T_0$. Consequently on the neighbour the entire action factors through the sign:
$$
             M'=T'/\lambda T'= E\oplus\chi\langle u,v\rangle.            \tag{4}
$$
Here $e_i$ is fixed since $z$ dies, and the action on $v$ follows by orthogonality to $E$, preservation of the pairing with $u$, and isotropy. Both (3) and (4) refer to the actual $\lambda$-kernels, owing to the convention for $T$.

These are lattices of isogenous abelian varieties $J_0,J'$ after untwisting $T$ by $\chi$. More explicitly, multiply the lattices by an overall rational power of three if needed and use the usual Galois-stable finite subgroups of the geometric 3-primary torsion to pass to isogenous varieties, transporting the original rational Tate space. The inclusions give isogenies
$$
                    J \ \xleftarrow{\ \psi\ }\ J_0\
                     \xrightarrow{\ \nu\ }\ J',\qquad
                    \ker\psi=\chi u,\quad\ker\nu=Z.
$$
The rational polarization on $J'$ obtained by transport is integral and principal: away from three the lattices are unchanged and at three this is exactly self-duality. Equivalently the polarization on $J_0$ pulled back by $\psi$ has kernel the order-nine group represented by $T_0^\#/T_0$ (untwist by $\chi$); $\ker\nu$ is maximal isotropic in it, so the polarization descends. Under the principal polarization of $J$, $\ker\psi^\vee$ is the subgroup $Z\subset M$ since $T_0^\#=T+\mathcal O\lambda^{-1}z$. The operator $\lambda$ on the rational space preserves the lattices, so the two isogenies commute with $\lambda$ to the respective opposite twists. On (3) the maps to $M$ and $M'$ are projection away from $u$ and away from $z$ respectively. All these descriptions are unchanged on a further scalar twist.

## 2. An exact Kummer reduction

Let
$$
 A=\operatorname{Sel}_\lambda(J),\qquad
 A_Z=A\cap\operatorname{im}\big(H^1(k,Z)\to H^1(k,M)\big),
$$
and suppose $\eta\in A$. We use the sufficient hypothesis
$$
                               A_Z=0.                                  \tag{5}
$$
A weaker sufficient condition is $\Sha(J)[\psi^\vee]=0$. Indeed the latter is the image in $\Sha(J)$ of $A_Z$ by the exact sequence for $\psi^\vee$ and the inclusion of kernels $Z\subset M$.

Assume finiteness of the relevant 3-primary Tate–Shafarevich groups. Then (5) implies that there exists $d\in H^1(k,\mathbf F_3\chi)$ giving a locally Kummer class
$$
                  \eta'=(N a,d u,0v)\in\operatorname{Sel}_\lambda(J').   \tag{6}
$$
To see this, denote by $\alpha$ the image of $\eta$ in $\Sha(J)$. By perfect Cassels–Tate duality and functoriality it is in the image $\psi\Sha(J_0)$ because $\Sha(J)[\psi^\vee]=0$. Lift it there. Compare that lift with the image of the explicit cocycle $(\eta,0)\in H^1(k,Z^\perp\oplus\chi u)$ in $H^1(k,J_0)$. Their difference comes from $H^1(k,\chi u)$ by the isogeny sequence. This defines $d$, and applying $\nu$ gives (6).

Moreover under (5) we have the equivalence
$$
 \eta\text{ is globally Kummer on }J
   \quad\Longleftrightarrow\quad
 \text{some }(Na,d u,0v)\text{ is globally Kummer on }J'.                \tag{7}
$$
The forward direction uses exactly the comparison just made with the zero lift, and needs no finiteness. For the reverse direction the class of $(\eta,d u)$ in $H^1(k,J_0)$ maps to zero under $\nu$, hence comes from $H^1(k,Z)$. Projecting by $\psi$ shows $\alpha\in\Sha(J)[\psi^\vee]$, hence zero. This direction needs no finiteness either. In fact the reverse implication concludes $\alpha\in\Sha(J)[\psi^\vee]$ even without (5).

When $V_0=V$ or $\mathrm{Rep}$, (5) is ensured by the inert elimination of fano-independent §3. Indeed the resulting $A$ consists of admissible inflations. An admissible inflation in $A_Z$ restricts to zero on $G_L$ even as a $Z$-valued cocycle, since this kernel acts trivially and $Z\hookrightarrow M$ is injective. The resulting linear form on $V_0$ with values in $Z$ is a coboundary in $M$, because the action differences on the middle space give every such linear form by the nondegenerate ambient dot product restricted in its second variable to $V_0$. This fact applies to every rotation subgroup.

The analogous construction works for *all* actual $x\in A$ having representatives with values in $Z^\perp$. For $V_0=V$, after inert elimination these are diagonal representatives as in fano-independent. The lifts (6) obtained by the comparison with $\Sha(J_0)$ preserve the entire matrix of primary Cassels–Tate entries among them, by $\psi^*\lambda_J=\nu^*\lambda_{J'}$ for the polarizations. Here $\lambda_J,\lambda_{J'}$ denote polarizations, not the skew CM operator. Arbitrary $d$ satisfying just local solvability of the image on $J'$ need not preserve those entries unless $(\eta,d u)$ is itself locally trivial in $H^1(k,J_0)$.

## 3. How strong is the first digit at the neighbour?

Assume now $V_0=V$. The reduction (4) is split over $K$, so on $G_K$ write $f'(g)=(g-1)/\lambda\bmod\lambda$ on $T'$. In the above coordinates,
$$
 \begin{aligned}
  f'_g u &= -a_g+c_g u,\\
  f'_g v &= b_g+c_g v+\theta_g u,\\
  f'_g e &= A_g e-\beta(e,b_g) u+\beta(e,a_g)v \qquad(e\in E),
 \end{aligned}                                                         \tag{8}
$$
where $A_g$ is self-adjoint. Indeed use $u=\lambda h$ in the old lattice, (2), and self-adjointness in the new lattice, with $H(u,v)=-1$. The vectors $a_g$ span $E$. In particular a change of lattice converts the nontrivial unipotent action of the original line group into coefficients of the first digit over the quadratic field. The new coordinates $b_g,\theta_g$ involve higher terms of the original lattice.

The algebra of the new first digit and the sign acts absolutely irreducibly unless one of the following explicit possibilities occurs, and each listed possibility makes it reducible.
* $\theta=0$, and either $b=0$ or the $b_g$ span an isotropic line preserved by all $A_g$.
* $\theta=0$, and there is an orthogonal involution $\Pi$ on $E$ (allowing $\pm1$) with $b_g=\Pi a_g$ for all $g$, commuting with all $A_g$.

To verify this over the algebraic closure, every invariant subspace splits into an $E$-part and a plane part by the sign. If it contains $u$ it is the whole space by (8). A nonzero invariant subspace cannot lie inside $E$ since the $a_g$ span. Thus a proper nonzero one has plane part a line $v+s u$ and $\theta=0$; apply also to its orthogonal complement, whose plane part is $v-s u$. Writing $D$ for the $E$-part gives
$$
  b_g-s a_g\in D,\qquad b_g+s a_g\in D^\perp,\qquad A_gD\subset D .
$$
If $s=0$ this yields the first possibility since $D\cap D^\perp$ is totally isotropic of dimension at most one. Conversely the line $v$ alone works if $b=0$, and adjoining the indicated isotropic line works in the other case. If $s\ne0$, the displayed inclusions imply $D\oplus D^\perp=E$ because the $a_g$ span, and $b_g=C a_g$ where $C$ acts as $-s$ on $D$ and $s$ on $D^\perp$. In particular $C$ is defined over $\mathbf F_3$, so its two possible eigenvalues cannot be conjugate over a proper quadratic field in odd dimension three (and a single eigenvalue is already rational). Hence $s=\pm1$ and $C$ is the required orthogonal involution. Conversely for such $C$ take $s=1$ and its negative eigenspace as $D$. This proves the test.

## 4. Two restrictions on applying an interpolation theorem

Unlike the original mark, (6) is **not an inflation from the linear field $K$ of the neighbour**. Selmer control over $J'$ that simply preserves inflations does not suffice. Concretely, at a fresh good split prime with original rotation $a_g$, twist by a scalar of valuation one, normalized so its inertia digit is $1$. On the neighbouring lattice the unramified and ramified coordinates of a local Kummer are
$$
                     ((f'_g+c\,1)m,\ m)
$$
for some $m\in M'$, where $c$ is the scalar unit correction from the twist. This follows by dividing the inertia-fixed $\lambda$-torsion once, as in fano-interpolation. The shape (6) forces $m=r u$, and hence
$$
                          N a_g=-r a_g.
$$
Therefore $a_g$ is zero or is supported at just one coordinate. For a nonzero such $a_g$, $r$ is the corresponding negative eigenvalue and the unramified $u$ coordinate must be $(c_g+c)r$. Distinct coordinates require distinct residues. The liberty to change $d$ in (7) is useful here, but a global $d$ must still exist with the requisite local readings.

Also (5), initially won by inert elimination, may be lost: at a split prime with nonzero support-one $a_g$ the unramified class of $z$ is already zero in $M_g$. The inertia value $z$ is allowed in the original twisted local Kummer group, since the first digit on a lift of $z$ lies in the $z$-direction by (2), also zero in $M_g$. Thus both coordinates on $H^1(k_q,Z)$ are allowed there. Any further argument invoking (7) must either preserve the original vanishing or independently eliminate the possible image of the $Z$-classes in $\Sha(J)$.
