# C12. Explicit mixed target and exact global lower comparison

Continue result.md and support.md on **one fixed final field** $k$, its quadratic cyclotomic extension $K$, and the single resulting scalar twist. No new twist is made below. Unless signs are discussed, work on $G_K$, where $\lambda$ is an endomorphism. Checking that the original mark is Kummer over $K$ suffices over $k$ by transfer. I use $T,T'$ for the two lattices, $J,J'$ for their varieties. This note gives an exact criterion. I have not proved its rank conditions for all surfaces.

## 1. The mixed target has only two coordinates

The threefold factor $W_*$ on the neighboring lattice is a principally polarized factor at 3 (up to a prime-to-three isogeny). Its residual orthogonal basis is
$$
   e=Q-e_+-e_-,\qquad r=(1,-1,0),\qquad t=(0,0,1).
$$
For $r,t$, take the unique lifts from the old middle into $Q^\perp$ perpendicular to both elliptic directions. Indeed the two pairings agree before adjustment since both vectors are perpendicular to $y_0$, and adding $Q$ changes each pairing by one. Their norms in the order $e,r,t$ are $1,-1,1$. Their conjugation signs are $-\epsilon,+1,\epsilon\delta$, respectively, by the signed permutation calculation of support.md §1. If $x_\pm$ are the two actual elliptic labels, put $c=-x_+-x_-$. The full upper neighbor and its mixed component are
$$
 X=x_+ e_+ +x_- e_- +X_W,\qquad
 \boxed{X_W=c e+\psi r}.                                               \tag{10}
$$
Indeed $Q\cdot X=0$ gives the coefficient of $e$, and pairing the old middle $(-v_1,v_2,0)$ with $r,t$ gives $-\psi,0$. The class $c$ has sign $-\epsilon$, and $\psi=v_1+v_2$ is additive. In particular, the nonzero constant character on $r$ has not been eliminated by producing the elliptic points.

Let $\tau$ be the mean of the two first torsion digits on the elliptic factors. In this basis their digits are $\tau+\psi,\tau-\psi$, by the difference formula in result.md §3. For the mixed digit one has
$$
                       D_W e=\tau e-b_0 r-\gamma t.                    \tag{11}
$$
Indeed $DQ$ projects to $-v$ in the old middle, and has zero pairing with $Q$ by using $Q=\lambda h$. Its elliptic coordinates are the two digits. Pairing with $r$ gives $b_0=v_2-v_1$, and with $t$ gives $-v_3=-\gamma$. In particular this is an unconditional determination of one column of the genuine mixed first digit.

On the CRT twists of support.md §4, $X_W$ is **not** the Kummer of any torsion point. There is a fresh place above a prime of $f_1$ and one above a prime of $f_3$, each of order one on the corresponding output (after the common homogeneous rescaling). To verify this, the resultant has valuation one at its designated prime. The polynomial $P$ is primitive there, since a common coefficient factor would have contributed at least $\deg g_i\ge2$. Over a local splitting field write its homogeneous form as a scalar times a product of primitive linear forms. The scalar is a unit by the Gauss norm. The resultant valuation is then the sum over places of the root field of the nonnegative orders of $g_i$ evaluated on primitive local representatives, weighted by residue degrees. This sum equals one, and distinct outputs have disjoint new primes. Passing to the cyclotomic field adds no ramification there. For $f_1=D$ this assertion uses the prime over the split component specified by $D$. For $b=0$ take any one $h_i$ as third output. It follows that $c$ has nonzero inertia at the first prime and zero at the third, by (7)–(8) and the fact that $x_+-x_-$ is unramified. At both places $\tau$ has nonzero inertia. At the third prime every first torsion Kummer on $W_*$ has nonzero inertia unless zero, since the divided difference of scalar inertia is invertible. Globally, primary torsion is killed by $\lambda$ for the same reason. This proves the assertion.

In particular $X_W$ being Kummer forces positive Mordell–Weil rank over $K$ and on the relevant sign over $k$. An all-torsion solution of the remaining mixed problem cannot work for this construction.

## 2. A scalar lower criterion

Write $\mathcal K(B)\subset H^1(K,B[\lambda])$ for the **actual global** first Kummer image, and $\mathcal K_2(B)$ for the image at length two. We take actual cocycles at length two, allowing all choices of division. Put $H=H^1(K,\mathbf F_3)$, and use the fixed first kernels over $K$ to write
$$
 \mathcal D=Q\cdot\mathcal K(J')
     =\mathcal K(E_+)+\mathcal K(E_-)+e\cdot\mathcal K(W_*)\ \subset H .
$$
All equalities use the localized factors at 3, so no assumption on integrality of the projectors away from 3 is needed.

For $R\in Z^1(K,T'/\lambda^2T')$ with $R\bmod\lambda$ valued in $Q^\perp$, define $pR$ by using representatives in $T_0=T'\cap T$ and reducing them in $T/\lambda T$. This is well defined because $\lambda^2T'\subset\lambda T$. The image lies in $z^\perp$. The map is the map on torsion of the isogeny $J'\to J$ given by multiplication by $\lambda$ on lattices: on the indicated subgroup of $J'[\lambda^2]$ it lands in $J[\lambda]$. Its restriction to the bottom kernel is
$$
                             p(\lambda m)=(Q\cdot m)z.                 \tag{12}
$$
Indeed both linear forms kill $Q^\perp=T_0/\lambda T'$ and take value one at $e_+$. This construction avoids choosing a splitting of the two digits of the Tate lattice.

Here is a necessary and sufficient test for the **original** $\eta$ to be Kummer on the fixed twist:
$$
\begin{gathered}
 \text{there is }a\in H\text{ such that }\
 x_++a\in\mathcal K(E_+),\quad x_-+a\in\mathcal K(E_-),\quad
 X_W+a e\in\mathcal K(W_*),\\
 \text{and, for any actual length-two lift }R_a\text{ of }X+aQ,\qquad
                (\eta-pR_a)/z\ \in\ \mathcal D.                      \tag{13}
\end{gathered}
$$
The numerator in the last line is valued in $Z$, since $pR_a$ and $\eta$ have the same middle. Its scalar coefficient is an ordinary character over $K$. The three upper conditions imply the existence of the lift, by dividing an actual point once more. The class modulo $\mathcal D$ is independent of all choices, since the difference of two such lifts is a bottom inclusion $\lambda m$ and is globally Kummer at length two exactly when $m$ is globally Kummer at length one. This last equivalence follows by mapping into $H^1(K,J')$; it covers changes by coboundaries as well.

For sufficiency subtract or add the indicated bottom inclusion to achieve $\eta=pR_a$, which is Kummer by the isogeny. Conversely suppose $\eta=dP$ as a cocycle into $J$ for a geometric point $P$. Lift $P$ through $J'\to J$ to $P'$. Its coboundary is killed by $\lambda^2$, because the composition of this isogeny with the reverse map $J\to J'$ given by $\lambda$ is $-3$ and the reverse map kills $z^\perp$ on the first kernel: for a representative in $T_0$, its image in $T'/\lambda T'$ is zero after multiplication by $\lambda$. The cocycle $R=dP'$ is thus a length-two Kummer. The condition that its image land in $J[\lambda]$ puts its representatives in $T_0$, so $pR=\eta$. The upper class has the same middle as $X$ and differs from $X$ by $aQ$, yielding (13).

This gives the exact additional freedom in the two elliptic labels. Fixing them as in the support argument gives a sufficient test with $a=0$; it is not necessary to fix them in advance. The sufficiency of (13) and its converse use no finiteness of Sha.

## 3. A sufficient stopping test with no unknown elliptic ranks

Define the scalar Selmer space $S_\Sigma\subset H$ by imposing at every place
$$
       \mathcal D_w=\mathcal K_w(E_+)+\mathcal K_w(E_-)
                                  +e\cdot\mathcal K_w(W_*).
$$
The subscript $w$ means local points. These are the unramified conditions at all but finitely many places. If $X_W$ is globally Kummer, take $a=0$ and $R_0$ in (13). Then $d=(\eta-pR_0)/z$ belongs to $S_\Sigma$. To check this, take the local common Kummer on $N$ with cocycle $(\eta,X)$ and a geometric cobounding point in the common variety. Lift that point through $J'\to B$ given by $\lambda T'\subset T_0$, where $B$ denotes the common variety. Its coboundary is a length-two Kummer on $J'$ because the composite with the inclusion $B\to J'$ equals $\lambda$, and the original common cocycle is killed by $\lambda$. Its upper is $X$, and its $p$-image is $\eta$. The difference from the fixed global lift is therefore a bottom local Kummer as required. Conversely the same argument with (12) realizes the common local comparison whenever these scalar local conditions hold.

A known subspace of $\mathcal D$, requiring no computation of ranks, is
$$
                 D_0=\langle \tau,v_1,v_2,\gamma,c\rangle .
$$
In fact the two elliptic torsion Kummers give $\tau,\psi$, the two actual points give $b_0,c$, and the mixed torsion Kummer of the $t$-vector has $e$-coordinate $-\gamma$ by (11) and symmetry of the first derivative. This symmetry follows by differentiating the polarization relation modulo $\lambda^2$, since the similitude is $1\bmod3$, the constant action on the first kernel is trivial, and $\bar\lambda=-\lambda$. Thus $\mathcal D$ contains $D_0$, and $D_0$ has dimension $2+\dim\langle v_1,v_2,v_3\rangle$ on the selected CRT twists, by the two independent inertial readings in §1.

One only needs the $\epsilon$-part of this scalar comparison. Indeed all constructions are equivariant with their appropriate signs: the length-two lattice here is the signed $T'/\lambda^2$ of mastersetup.tex, so $p$ and reduction respect conjugation. The global $R_0$ may be averaged with its conjugate, using an involution lifting conjugation on the coefficients or working at the cohomology level modulo coboundaries. More explicitly $d$ modulo $\mathcal D$ is fixed in the $Z$-valued group by the independence of the lift. Its scalar coefficient therefore belongs to the $\epsilon$-part modulo $\mathcal D$. Both $D_0$ and $\mathcal D$ are stable subspaces.

Let $R_W$ denote the radical of the primary Cassels–Tate pairing on $\operatorname{Sel}_{\lambda}(W_*/K)$, and $U_W$ its torsion Kummer subspace. Here the pairing is the pullback of the pairing on $\mathrm{Sha}(W_*/K)[\lambda]$, using the self-dual polarization at three. A sufficient stopping criterion on the single constructed twist is
$$
 \boxed{\quad X_W\in R_W,\qquad \dim R_W/U_W\le1,\qquad
                    (S_\Sigma)^\epsilon=D_0^\epsilon.\quad}           \tag{14}
$$
Assume the three-primary Sha of $W_*/K$ is finite, equivalently those for the two signs over $k$ are finite by restriction and transfer. Then the first two conditions make $X_W$ globally Kummer. To recall the parity proof from paper/negativerank.tex, subsection “Turning the ranks into a Kummer assertion”, the positive and negative parts of the finite primary group $G$ over $K$ are orthogonal under its perfect alternating pairing. The maps $\lambda$ between them are adjoint up to sign and have equal image order. Hence $G[\lambda]$ has square order, and the radical of the alternating restriction to it has even dimension. This radical is the image of $R_W$, so is zero under (14). The first two conditions thus suffice, and the third condition handles $d$ by (13). There is no assumption here on the elliptic Sha groups. A condition on a single sign of the mixed radical without the other is insufficient for this proof.

In fact if $\dim R_W/U_W=1$ and the first condition holds, the selected $X_W$ supplies the entire free rank over $\mathbf Z[\zeta]$ modulo $\lambda$, since it is nontorsion by §1. Thus the difficult arithmetic goal can be stated as attaining a specific primary radical line and excluding scalar lower classes outside the stated span, or proving the weaker exact test (13). Neither follows from local solubility alone.

## 4. Common-field audit and tests

Use a preliminary cyclotomic pair $K_0/k_0$, then the single quadratic field $k_1/k_0$ realizing the direction algebras, disjoint from the fixed finite data. All input functions on the direction cover and all unramified symbols are defined **before** this specialization. The local values at $k_1$ use the two directions, with each local field counted separately when split. The correction places and the affine line are chosen over $k_1$. Polynomial evaluation uses root fields of the output polynomials over $k_1$, but these are auxiliary only. The actual final field is $k=k_1(\theta)$ of prime degree $n>12$ over $k_1$, with $K=K_0 k$; all selected output primes and all old comparison data are used on this same $k$. Taking $n$ larger than the fixed finite splitting degree preserves that quotient, and $k_1/k_0$ and $k/k_1$ both have degree prime to three. No separate field for either elliptic factor is used beyond the common quadratic coefficient extension $K/k$. The support construction does not guarantee any bound on the new Selmer spaces over this last field.

The exact field and split-algebra tests in check.py give respectively $85,88$ and $82,86$ nondegenerate forward/inverse tests for the two signs. The 27 rotation rows satisfying (5) out of 81 agree exactly with the middle criterion (6). These checks test the parametrization and finite signs, not the geometry or analytic inputs. The next direct test is a simultaneous computation of the three quantities in (14) for one concrete nonsplit example, including any new classes over $k$.
