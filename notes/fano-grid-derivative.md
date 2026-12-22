
# The split derivative separating the two grid marks

Proof for audit, 22 December 2026. Read after fano-grid-shared, fano-grid-finite, fano-derivative, fano-interpolation and fano-omitted-axis. We give the positive growth block and the third-neighbor obstruction in the scalar case of the third-digit column. The separate hypotheses on preparing the ordinary first and second neighbor pairings remain necessary.

## 1. Statement

Keep the notation of fano-grid-shared, including full rotations, independent sign and the full middle algebra, and replace its condition (1) by
$$
                        C_0=t I,\qquad t\in\mathbf F_3 .
$$
The argument includes $t=0$. On $G_K$ the first digits of the two odd lattices, in their respective bases $(u,E,v)$ and $(H_3,E,Z_3)$, satisfy
$$
 \begin{array}{lll}
  f_1 u=c u-a, &(f_1 m)_E=A m,& f_1 v=c v,\\
  f_3 H_3=c H_3, &(f_3 m)_E=A m,&
                      f_3 Z_3=c Z_3+t a+\theta_3 H_3
 \end{array}
$$
for $m\in E$. In particular the $\theta_3$ term is allowed. The second digit from $H_3$ to $E$ vanishes. Put $L=K(\text{lines})$, choose compatible integral bases as in those notes, and write
$$
             D(g)=\lambda^{-2}
              \left((R_{3,g} Z_3)_E+t(R_{1,g}u)_E\right)
                           \pmod\lambda .                            \tag{1}
$$
Here $R_i$ is the CM Tate action. The plus sign is intentional. The order-one terms cancel. On $G_L$, $D$ is additive of negative sign, trivial on the scalar gauge inertia and unchanged by scalar twisting. Indeed the middle columns of each first digit are separate from the plane there.
On all of $G_K$ the second-digit cross products of the indicated two columns still cancel:
$$
                A_g t a_h + t a_g c_h
                       +t\big(-A_g a_h-a_g c_h\big)=0.
$$
No off-line term of the $H_3$ column enters. With the involution-compatible lifts this also gives the asserted sign over $G_L$.

Suppose
$$
       D|_{G_L}\ne(A-cI)b\quad \text{for every fixed } b\in E .       \tag{2}
$$
In the growth case of fano-grid-shared one can make the same common single growth pair, with the same ordinary correction zero, so that for its positive class $G$ the following holds. Write $x=(Na,d u)$ on $J_1$. For every positive $J_3$ class $Y$ with $Z_3$-coordinate $d$ one has
$$
              C_{A_3}(Y,G)+t C_{A_1}(x,G)\ne0 .                     \tag{3}
$$
Here the primary pairings use the same middle coordinates, lattice polarization and normalization. Consequently a vanishing positive marked row gives the required exclusion in fano-grid-finite §1. This block does not require any particular relation between the first diagonal difference $\delta$ and the rotations, though the separate preliminary controls may do so.

## 2. The cancellation giving the local formula

Carry out the common inert tests before the last growth, including all parity and rank additions and the retained axes. Let $G$ be the new common pure positive middle class with zero old localizations, including at every earlier support prime, made in §3 below. At every private split site its values lie in $E$ only. As in fano-grid-shared §3 the middle coordinate of $Y$ is $-tNa+jG$. Subtract $jG$; this changes neither (3) nor the $Z_3$ coordinate. Write $Y=(-tNa,r H_3+d Z_3)$.

Work over $K$, dividing the result by its degree at the end. Use global two-layer cochain lifts of $x,Y$ with zero second coordinates in the constant coordinates. The middle parts of their differentials, in the indicated combination, are
$$
        A_g(-tNa_h)+t a_g d_h+
                  t\left(A_g Na_h-a_g d_h\right)=0 .
$$
All plane terms pair to zero with $G$ because the two odd lattices have the same middle and their planes are orthogonal to it. Thus the combined global correction cochain for (3) is literally zero. This includes the new scalar twist, which adds the same scalar to the $A$ blocks. There is no restriction on the earlier scalar $r$.

At the old places $G$ is zero, and unused unramified good places contribute zero. At a physical site $q$ of the growth, normalized to unit valuation and split in $L$, the terms involving $a$ are zero. The first-layer local Kummers have representatives $d(I_q)u/\lambda$ and $(r(I_q)H_3+d(I_q)Z_3)/\lambda$, since these have the given inertia residues under first division and the local Kummer graph is transverse to the unramified subspace. Use actual second divisions for the local lifts. The middle part of the discrepancy with the chosen global lifts is unramified; the first digits out of the plane vanish in the middle and the $H_3$-to-middle second digit vanishes too. The sum in (3) is therefore
$$
                c_0\sum_q m_{G,q}^t D(F_q)\,d(I_q),                \tag{4}
$$
where $c_0$ is one nonzero common factor, $F_q$ is transported Frobenius and $m_{G,q}$ is the inertia of $G$. This is the actual local calculation of fano-derivative §2 on the two lattices. The common factor follows because both calculations use the identical middle pairing. The transported inertia signs at the conjugate place agree in the resulting scalar product, as there.

## 3. The word and the growth pair

Use the joint ordinary word algebra of all three lattices in both grades, and the auxiliary scalar systems. The regular constants need only be scalar and the independent sign; the first-digit labels are actual elements of $G_L$. Their joint middle blocks are $A$, full on both signs separately. The plane blocks of $J_3$ are triangular with scalar diagonal, so the algebra is not assumed semisimple. For the triangular derivative evaluation put
$$
              [g]\longmapsto
                 \begin{pmatrix}A_g&D(g)\\0&c_g\end{pmatrix}
                            \qquad(g\in G_L)
$$
on $E_-\oplus\mathbf F_3(\chi)$, with the negative middle on the left and the positive $u$-line of $J_1$ on the right. Both signs here are negative as coefficient representations. Constants use their given evaluations with zero derivative.

We claim the joint ordinary kernel contains an expression $R$ with derivative $e_1$. The pure negative-middle projector exists as an actual central idempotent in the ordinary algebra. Indeed choose the projector in the semisimple quotient by the distinct full middle and scalar factors, and square a lift. The residual strictly triangular part on the plane has square zero and the middle blocks are disjoint, so the square has exactly the desired action and commutes with every generator. The distinction of the scalar and middle factors follows from the distinct dimensions of their simple modules and the independent sign distinguishes the two middle factors. If the derivative vanished on the ordinary kernel, this projector on the triangular module would split off its left term equivariantly. A complementary graph forces $D=(A-cI)b$, contrary to (2). Thus derivatives on the joint kernel give a nonzero subspace invariant under the entire left matrix algebra, hence give all of $E$. This proof works also when $\theta_3$ is dependent on the middle labels. All negative-sign label evaluations can be chosen with any prescribed protecting positive characters zero, by projection onto the negative-sign part of the simultaneous additive quotient.

Use just one copy of the block of fano-derivative §5,
$$
 T=\begin{pmatrix}1&0\\ R'&S\end{pmatrix},\qquad
                  R'=(R,0,0)^t,\qquad
             \mathcal P=\begin{pmatrix}0&T^*\\T&0\end{pmatrix}.
$$
On three copies of the negative middle $S$ has right and left kernels spanned by $b_0=(e_1,e_2,e_3)$ and otherwise has rank eight. Prescribe identity on all other evaluations, **including the full triangular plane**; use the pure projector above. Give the first position of the lower half of $\mathcal P$ the only input type $h$, chosen at an old inert axial inertia with $d(I)\ne0$. This is an inertia in the absolute line-and-sign kernel. All protecting ordinary characters needed here are zero on this inertia, since its prime was originally a good unramified prime. The gauge is as in the ordinary system.

In the ordinary evaluations $R'=0$. The lower position carrying $h$ thus has zero residue response, and the effective old output is identically zero. The sole new positive kernel coordinate is $(0,b_0)$ in the lower half, with the corresponding negative one in the upper half. This is the required common growth on all three lattices. Both have the three private middle readings and zero old classes. The old characters $d$ continue with prescribed old localizations, as do all ordinary or partially relaxed tests, and the analogous pure scalar systems have no growth. For the derivative (4), the upper positive $u$ vector of the first odd lattice is $(d(I),0,0,0)$ since the gauge $u$ reading vanishes. The $E$ component $Na$ has zero readings on all split labels and all input types. The $r$ character on the third lattice need not have zero values, but (4) only uses the $Z_3$ projection there, which equals the same $d$ character.

Reading (4) on physical primes now gives precisely $c_0 d(I)$ by fano-derivative §4. For clarity the derivative insertion uses **only the two ordinary evaluations** $E_-$ on the left and the scalar $u_+$ on the right, irrespective of the nilpotent on the third lattice. After scalar Schur linearization, the lower kernel row acts on the auxiliary positions by the left negative-middle inverse, while the upper scalar column acts by the right positive-scalar inverse. The insertion is the Leibniz sum on $T$. In the physical label pairs the $D$ readings of the test type cancel between the two signs; the two doubling stages multiply by $4=1$. Gauge and zero padding types have $D=0$, and the remaining padded responses of the new kernel class are zero. Thus the value is
$$
                c_0(0,b_0)^t(\partial T)(d(I),0,0,0)^t
                       =c_0 d(I)\ne0 .
$$
This proves (3).

## 4. Other simultaneous preparations

Use a direct sum of this block with the zero-output observations of fano-grid-shared §2. The pure positive class has zero response in the other blocks: its old input and total output both vanish, and the other blocks are invertible on it before the kernel coordinate above is chosen. The opposite new negative class is recorded by its own three corners, likewise with no readings on earlier classes in those coordinates. The scalar systems remain invertible. All calculations use the same ordinary word prescriptions; if a pure block other than the middle is needed, the projected diagonal actions must be implemented with the prescribed triangular evaluations as well.

Marked positive entries against $G$ on $J_1$ may now be set by the ordinary terminal commutator as in fano-grid-shared. This does not alter (3): the $E$-valued readings of $Y$ equal $-tNa$ after subtraction of $jG$, while the $G$ readings are common. Equivalently all terminal sites have zero $G$ readings and the old terms retain (4). Other negative adjustments and the later preparations whose normalized first entries are preserved leave the result unchanged. The omitted-axis operation, if required, uses fano-omitted-axis §11 to preserve the exclusion itself; one no longer needs to track the ordinary number (4).

**Boundary of the argument.** If $D=(A-cI)b$ on $G_L$, it is so on $G_K$ by its negative sign. One can change the lift $Z_3$ by $-\lambda b$ with the usual isotropic adjustment on $H_3$ of order two, fixing $H_3$ and taking the adjoint correction on the middle. This changes (1) by $-(A-cI)b$; the earlier bases change only in order at least two on $J_2$ and three on $J_1$, so their first and indicated leading mixed data persist. In particular the criterion (2) is a genuine non-inner condition. Its failure does not itself give the third-neighbor obstruction or a Kummer conclusion.
