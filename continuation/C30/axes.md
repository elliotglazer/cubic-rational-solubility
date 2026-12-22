# Geometric realization of the contact model

Use the rational product equation (10) of `parameter.md`. Assume $h\in\mathbf Q^\times$, the sign of $(1-8H)D$ is independent of $\chi$, and the two classes $2s-1,D$ are independent in $K^\times/K^{\times3}$ for $K=\mathbf Q(s,\zeta)$. Keep $H=h^3,\ D=9-8H,\ R=HD,\ A=(8H^2-7H+1)D,\ B=9-7H$ and $t=D(3-8H)^2/81$. The threefold may use any common twist. This note gives actual axes on its Albanese, using the Fano identifications and the degree-six and degree-nine pencils of `row.md` and `nine.md`. In particular the geometric inputs below can be checked from the equation.

## 1. Lines and smoothness

Write $F_m(T)=T^3-3RT-Rm$, and denote the roots of $F_A,F_B,F_{R+1}$ by $T_i,V_j,\rho_k$, respectively. With $\omega_i=\zeta^i\sqrt[3]{2s-1},\ d_j=\zeta^j\sqrt[3]D$, these are
$$
 T_i=h(s+1)\omega_i+\frac{R}{h(s+1)\omega_i},\qquad
 V_j=h^2 d_j+h d_j^2,\qquad \rho_j=h d_j+h^2 d_j^2 .
$$
The row field over K is $K(\omega_0)$, the other two fields are $K(d_0)$. The discriminant signs of the first two triples over $\mathbf Q$ are $\chi\delta,\chi$ where $\delta$ is the sign of $(1-8H)D$. Indeed
$$
 A^2-4R=D(1-H)^2(3-8H)^2(1-8H),\qquad B^2-4R=81(1-H)^2 .
$$
All three triples are disjoint and separable since $A-B=-64H(1-H)^2$, $R+1-B=-8(1-H)^2$, $R+1-A=-8(1-H)^2(1-8H)$, and $R=1$ would give $H=1$ or $1/8$. The section $C:\deg P\le2$ is smooth by the Hesse identities in `local_contact.md`, as all the required constants are nonzero over the rationals.

Let $Z_i=P(T_i)/F_A'(T_i)$, $V'_j=P(V_j)/F_B'(V_j)$. The six evaluations have exactly the two relations
$\sum Z_i=\sum V'_j,\ \sum T_i Z_i=\sum V_j V'_j$.
The surface equation becomes
$$
                 \prod Z_i=\frac{R+1-B}{R+1-A}\prod V'_j.
$$
At a point with both products zero, singularity would require two zeros in each triple, impossible because every four evaluations are independent. Away from these products a singularity would require $Z_i,V'_j$ proportional to $1/(\rho-T_i),1/(\rho-V_j)$ with the same constant, by differentiating and using the two relations. The constant-coordinate alternative $\rho=\infty$ fails the product identity. For finite $\rho$ the product identity forces $F_{R+1}(\rho)=0$, while the sum relation forces $F_{R+1}'(\rho)=0$, impossible. This proves smoothness.

The nine grid lines impose $Z_i=V'_j=0$. The other eighteen have the equations
$$
     (\rho_k-T_i) Z_i=(\rho_k-V_{\pi i}) V'_{\pi i}\quad(i=0,1,2),             \tag{1}
$$
with $\pi$ an arbitrary permutation. These three equations have rank at most two by the relations, and at least two since no plane lies on the smooth surface. No such line lies in the grid. For example if all its points had some $Z_i=0$, the remaining two common values in (1) would vary independently, whereas the sum relation has nonzero coefficient on each. For fixed k two distinct permutations cannot define the same line, since their common values would be equal in a pair, while the one relation among the three has all coefficients nonzero. For distinct k with the same permutation, subtracting (1) gives $Z_i=V'_{\pi i}$, hence all zero. In general the grid lines met by (1) determine its permutation, since at a grid intersection $P\ne0$ one cannot have two zero entries in both triples. Thus all 27 lines are accounted for.

The Galois group over K has order nine and acts freely on the lines. On the grid this follows from independence. On (1) the column character translates the $\rho_k$ while pure row rotation changes the permutation. This also proves the full line field over K. There are **no geometric Eckardt points**. Here are details of the exclusion.

* A row or column tritangent cannot have its three lines concurrent, since this would require four vanishing evaluations.
* Through a grid line $(i,j)$, the other three tritangent planes are $(\rho_k-T_i)Z_i=(\rho_k-V_j)V'_j$. Each contains the two lines (1) with $\pi i=j$. For concurrence the other two common values in (1) would have to agree, so
  $$
               \sum_{l\ne i}(\rho_k-T_l)^{-1}
                     =\sum_{m\ne j}(\rho_k-V_m)^{-1}.
  $$
  Pure row rotation fixes the right side and changes the left side, a contradiction.
* In a tritangent consisting only of lines (1), the three permutations have the same parity. Indeed two lines with opposite permutations share a matched pair. At distinct parameters they can meet only in the common grid line by subtracting the equations of that pair, and at the same parameter their plane already contains that line. For different parameters the other matches are crossed. More directly, each line (1) meets exactly three grid lines and the three opposite-parity lines at its own parameter, giving six incidences. We justify the remaining four as follows. For a given opposite-parity permutation and a shared matched pair, the two lines at different parameters meet the common grid line at different points. On a grid point $(T-T_i)(T-V_j)(aT+b)$ the matched equations from the remaining pairs single out a point of this grid line. Equality of two such points would give a tritangent with this grid line or an Eckardt point. Indeed two meeting lines on a smooth cubic and a third through the same point lie in the tangent plane. This is impossible by the five tritangents already listed through the grid line. For the same parity and same parameter, distinct permutations force all three common values equal, contradicting $F_A'(\rho_k)/F_A(\rho_k)\ne F_B'(\rho_k)/F_B(\rho_k)$. At distinct parameters equal permutations do not meet as above. Hence the three parameters are distinct and the three permutations are distinct of the same parity, as claimed.

  Their matches consequently form a Latin square of parameters $\rho_{ij}=\rho_{a i+b j+c}$, $a,b=\pm1$, after indexing the triples over $\mathbf F_3$. A common point would have no vanishing evaluation, and would force the matrix $(\rho_{ij}-V_j)/(\rho_{ij}-T_i)$ to have rank one. Take different i and $i'$, and different j and $j'$, with $\rho_{ij'}=\rho_{i'j}$, so $\rho_{ij}\ne\rho_{i'j'}$. The determinant identity equates the cross ratios of the two matrices of numerators and denominators. The row transposition interchanging $T_i,T_{i'}$ while fixing the two other triples exists by independence and the two independent signs. Indeed the splitting field of the row triple is an $S_3$-extension with quadratic character $\chi\delta$, whereas the other triples lie in the splitting field of $d_0^3=D$, of sign $\chi$. Two such $S_3$-extensions have trivial intersection. Applying this transposition fixes the numerator ratio and the two off-diagonal denominator factors as a product. For the diagonal product to agree one must have $(T_i-T_{i'})(\rho_{ij}-\rho_{i'j'})=0$, a contradiction.

Thus the surface is geometrically noncyclic, since the tangent over a flex of a smooth branch cubic gives three concurrent lines on a cyclic cubic.

## 2. The plane maps extend up to isogeny

Use `fano-grid-converse.md` Part 1, with the notation $i:\widetilde C\hookrightarrow\mathcal S\to J$ for the contact curve on the Fano surface, based at one of its fixed lines. Its image is a fibre of a primitive majority map $f^\dagger$, where the inclusion f has norm three. The equation $W^3=n$ in `nine.md` differs from the equation there by a scalar in K, since $n/\prod\ell_i$ is constant and invariant under the row rotation. Choose the common scalar twist of the threefold over K accordingly. This does not change the geometric conclusions or ratios of positive Hom characters.

Write the raw polynomial at a point of C as $P(T)=q_2T^2+x_0T+z_0$. The restrictions of the majority one-forms from J to $\widetilde C$ are precisely the span of the following three quadrics in the canonical bundle $\mathcal O_{\widetilde C}(2)$:
$$
                      q_2^2,\qquad q_2 z_0-x_0^2,\qquad x_0 z_0 .              \tag{2}
$$
Indeed the tangent direction maps to a point on the line $\langle(P,0),(TP,W)\rangle$ by the tangent bundle theorem. In the normal-boundary identification this assertion also follows from the normal sequence in the same note. Its boundary has kernel exactly the linear forms vanishing identically on the line, by $H^0(\mathcal O(-1)^3)=0$ and the perfect exterior pairing there. The differential extracting the quadratic coefficient annihilates the tangent by the converse. Its vanishing on the line gives the point $q_2(TP,W)-x_0(P,0)$, since $q_2=x_0=0$ would force $t=1$. The coordinates are the three quadrics in (2) up to signs and $q_2W$ for the minority. These have no common zero. Two presentations of this projective map by sections of the same canonical bundle with no common zero differ by a constant scalar. This proves (2) in the actual restriction space, not only pointwise.

Write $g,y$ for the degree-six and degree-nine maps of `nine.md`. Their invariant differentials pull back, up to nonzero constants, to
$$
 \begin{split}
  \mathcal G&= R D(10-9H)q_2^2+D(q_2 z_0-x_0^2)+x_0 z_0,\\
  \mathcal Y&= R (27-126H+196H^2-96H^3)q_2^2
          + R(q_2 z_0-x_0^2)+(4H-3)x_0 z_0 .                    \tag{3}
 \end{split}
$$
An exact polynomial verification is in §4. Thus both induced homomorphisms on the Jacobian of $\widetilde C$ kill the identity component of $\ker i_*$, since their differentials factor through $di_*$. They factor rationally through $i_*$, with no assertion yet of integral factorization.

Here and below adjoints use the canonical principal polarizations. Let $I=i_*:\operatorname{Jac}\widetilde C\to J$. The minimal-class calculation in `axisquotient:gram` gives
$$
            I I^\dagger=3\,\operatorname{id}_J-ff^\dagger .
$$
Indeed the curve class in J is $\Theta^3 f^{\dagger *}(0)/3!$. Pairing it with two invariant one-forms gives the stated operator, by using a polarized orthonormal basis with first axis f, just as in the determinant calculation of the cited section. In particular the image of $I^\dagger$ is the rational orthogonal complement to the kernel of I. Both $g^*,y^*$ have image in this complement, on which $I^\dagger I=3$. Therefore
$$
                   G=I g^*,\qquad Y_0=I y^*
$$
are mutually orthogonal majority homomorphisms perpendicular to f of respective norms 18 and 27. Here $g_*y^*=0$ as proved in `nine.md`. We also have $G^\dagger I=3g_*,\,Y_0^\dagger I=3y_*$.

## 3. Integral division and the group alternatives

In this section write $\lambda_d$ for the deck difference on the abelian varieties, with square $-3$. Both G and $Y_0$ kill the first kernel on their source. Indeed $I\pi^*=0$ by the deck action. In `nine.md` §3 this proves the assertion for $Y_0$; for G the remaining class $\widetilde\Delta_1-\widetilde\Delta_0$ maps to zero since the lines in each row form a tritangent plane and the Albanese sum is the same for all plane sections. Divide the source maps by $\lambda_d$ and put
$$
                x=G/\lambda_d,\qquad f'=Y_0/\lambda_d .
$$
These are integral, orthogonal axes of norms 6 and 9, with $x^\dagger I=\lambda_d g_*,\ f'{}^\dagger I=\lambda_d y_*$. Hence their adjoints give zero differences on the whole grid. All divisions here are over the geometric Eisenstein Hom lattice.

For precision on marking, the isotropic lines of the first kernel form one Weyl orbit. This follows from the reduction used in `axis:quotient`. Mark the first kernel of f by z in `definitepair:model`, choosing the 12-grid among the three fibres by a cyclic permutation. Then the span of the differences of the nine grid labels is $\langle e_1,e_2,z\rangle$, so the orthogonal is $\langle e_3,z\rangle$, whose only isotropic line is z. A primitive axis of norm divisible by three annihilating these differences must therefore reduce to z up to scalar.

Neither a norm-one nor a norm-two majority generator exists. The first would split a principal factor, the second would give an Eckardt point by the geometric test used in `negativehesse.tex`. The vector x is primitive since any nonunit divisor would leave norm at most two. If $f'$ were divisible by $\lambda_d$, the quotient would have norm three and still annihilate all grid differences on reduction since y sends all nine labels to zero. It would reduce to the line z. After choosing a unit to match f, the difference divided by $\lambda_d$ would have norm two by orthogonality. This excludes the divisibility. It also excludes any nonunit divisor of $f'$, whose norm must divide nine. Normalize x and $f'$ to the same residue as f, and form
$$
               g_0=(x-f)/\lambda_d,\qquad y_0=(f'-f)/\lambda_d .
$$
Their norms are 3 and 4. The plane generated by $f,g_0$ has determinant 6 and is saturated. Indeed an enlargement would have index an Eisenstein norm dividing 6, hence three, and determinant two. Binary Hermitian reduction against a shortest vector of norm n gives determinant at least $2n^2/3$, impossible. The reduction of $y_0$ belongs to $\langle e_3,z\rangle$ with nonzero $e_3$-coordinate since its norm is 4 and its restriction to the grid is zero.

The Sylow line group is A. In the classification `definitepair:sylow` it is elementary abelian of order nine with all orbits of length nine, excluding both coordinate and repeated-coordinate planes. This identification can be made in the marking above. In fact the stabilizer of the line z acts on $Z^\perp/Z$ by signed permutations with kernel the rotations, as in `repeatedmixed:group`. The preserved 12-grid excludes a three-cycle, so the Sylow lies in the rotations. Free action on each of the three grids means the defining equation of the plane has full support. Independent negative conjugations normalize it to $\sum x_i=0$, preserving the chosen grid. The determinant sign on Z is $\delta$ since conjugation on the Sylow has determinant equal to the product of the two grid slopes, or by the signed permutation calculation in `repeatedmixed:group`.

Over the positive field K the three elliptic directions $f,x,f'$ are stable. For f this follows from the contact fibre; for x and $f'$ it follows from the two explicit maps, since target translations disappear on Jacobians. The two latter positive characters differ by the nontrivial cube-root character of D. The common change of scalar in §2 cancels in the ratio. The characters on f and $f'$ differ as well. Otherwise on the pro-three Sylow the reduction of $y_0$ would be fixed, contrary to $M^A=\langle z,u\rangle$. The reduction argument applies equally if the two characters agree only on this Sylow.

These three axes imply $m\le2$. In the case $m=1$ use the geometric noncyclic conclusion in `cmfour:main`. For $m=2$ the three axes exhaust the pure space rationally. There are two arithmetic possibilities.

* If the three Sylow characters are distinct on restriction to $G_K$, the three eigenspaces are permuted by full Galois, since K is Galois and the positive Sylow here is normal (its residual quotient has order nine over K). Equivalently use the three distinct characters on $G_K$ itself. Their primitive norms 3, 6 and 9 prevent permutations. Thus `cmaxes:qcases` applies with its arithmetic hypotheses.
* If the characters on f and x agree on the Sylow, the repeated plane has determinant 6, the singleton norm is 9, and the divided difference has nonzero $e_3$-coordinate and no other middle coordinate. This is exactly the nonradical case of `repeatedthree:shape` and `repeatedmixed:group`. In particular the positive action on the repeated plane is scalar. The varying sign is the one in `compressed.md`. The restriction of $g_0^\dagger,y_0^\dagger$ to the contact fibre gives the maps g and y up to units and target translation. Thus the divisor and local data needed in `compressed.md` are available directly from the equation. For the origin of y take the common grid value. One may change the repeated vector $g_0$ to the invariant lift of the complementary residual direction, since adding a multiple of f vanishes on the fibre and unit changes just relabel the map.

In either case the original geometric inputs, the relevant marked interpolation and stopping theorems, their dual-lattice versions where used and their signed three-primary finiteness assumptions still apply. These arguments supply a conditional point construction for the whole indicated one-parameter family. They are independent of the reverse implication in `parameter.md`.

## 4. Checking (3)

Here use the normalized chord variables and letters of `nine.md`. The symbol x below denotes a plane coordinate. Put $J_1=1+Y^{-3},\ X_*=sY$, $m_0=s(2s-1)(1+s)/2$. For the two scalars $\alpha_0,\beta_0$ given by $\alpha,\beta$ in `row.md` write
$$
  X'=\frac{a X_*^2 x+b X_* y}{m_0},\qquad
  Z'=\frac{\alpha_0 a X_*^2 x+\beta_0 b X_* y}{m_0}-Z.
$$
These equal $x_0/q_0,z_0/q_0$ respectively, and $q_2/q_0=Z/R$. Write $\mathcal G',\mathcal Y'$ for (3) divided by $q_0^2$.

In the chart $Z=1$ the derivative along the base cubic is
$$
        \partial=(b y^2-Zx)\partial_x-(a x^2-Z y)\partial_y
$$
with the displayed homogeneous lift. The canonical trivialization on the cover is the differential dual to this derivative divided by $W^2$, up to a constant, by adjunction. On the target curve $X_0X_1X_2=m Z_0^3$, $X_0+X_1+X_2=0$, an invariant differential is proportional to $d(X_1/X_0)/(Z_0/X_0)^2$. For forms of the same degree put $[A,B]=A\partial B-B\partial A$. Put
$$
        P_j=L_j\ell'_j,\quad
        Q=C_1(L_0+a_0 C_0)+b_0 C_0 C_2,\quad
        Q'=C_2(L_0+a_0^\sharp C_0)+b_0^\sharp C_0 C_1 .
$$
The desired proportionalities on the plane cubic, with nonzero scalar factors, are
$$
 \begin{split}
 C_0C_1[P_0,P_1]+P_0P_1[C_1,C_0]
            &\ \sim\ Z\mathcal G' C_0^2 C_1^2 ,\\
 3[Q',Q]L_1 L_2 C_1 C_2+
 QQ'\big([L_2,L_1]C_1 C_2+[C_1,C_2]L_1 L_2\big)
            &\ \sim\ Z\mathcal Y' C_0L_0 L_1 L_2 C_1 C_2 .
 \end{split}
$$
Indeed the first clears the denominator of the derivative expression for g. For y take $X_1/X_0$ to be the ratio of the two summands of (2) in `nine.md`, up to constant. Its logarithmic derivative uses the ratio $L_1 C_2 Q^3/(L_2 C_1 Q'^3)$. The remaining multiplier is proportional to $Q Q'/(C_0 L_0)$ by (3) of that note. The extra Z on each right side homogenizes the derivative identity.

The exact check `python3 check_forms.py 600`, with output in `check_forms.txt`, uses the same six-dimensional algebra and weight bounds as `nine.md` §4. It reduces both sides by the normalized Hesse equation and tests proportionality of their coefficient vectors. Here are sufficient bounds. The entries $P_j$ have bounds $(18,12)$, and $Q,Q'$ have bounds $(20,19)$. A derivative costs at most $(4,3)$. Both left sides therefore have common numerators and denominators bounded by $(55,50)$ or, allowing separate denominators for the two sharps, by $(70,60)$ since the common tangent and derivative denominator is $6s(s^2-1)$. On the right, $X',Z'$ admit a common denominator from $6s(s^2-1), (2-s)^2,m_0,2s(s^2+2s+4)(4s^2+2s+1)$ with bounds $(25,15)$. Using $H=(2s-1)(2-s)/(8s),D=2(s+1)^2/s$, both quadratic forms admit bounds $(70,50)$. Thus the right sides before reduction have bounds at most $(82,59)$. Four rounds reducing Z suffice in degree nine, adding at most 16 to each bound. All two-column determinants therefore clear with degree less than 220. A fixed nonzero leading entry at the samples allows checking one row of minors as in `nine.md`. The identities hold generically and then at every allowed specialization by all minors. The target maps are nonconstant in characteristic zero, so the left sides are nonzero sections. The right sides are nonzero since no nonzero quadric contains the smooth cubic.
