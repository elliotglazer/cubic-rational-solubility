# Extending the line residue tests to every affine centre

C18 continuation. This proves a new consequence of the finite calculation in [result.md](result.md), using the cochain identities of `paper/basejoint.tex` at snapshot 8983a79. It concerns first interpolation, including exact pure tests of arbitrary working precision. It is independent of the higher tower and of finiteness of any Tate–Shafarevich group.

**Claim.** Take a sum of the tests `basejoint:quad` and `basejoint:exact`. For $r=(1,w)$ in the affine hyperplane of $V$, restrict it to
$$
 (i,g)\longmapsto (g,i,(1-\sigma^iR_g)\widetilde w),
 \qquad (i,g)\in\mu_3\rtimes H_r,\quad H_r=\operatorname{Stab}(r).
$$
This is a section because $w-\rho_g w=\eta_g$ on $H_r$. Define $\alpha_r$ by taking the scalar-first residue character as in `basejoint.tex:399–422`. It is an ordinary character of exponent three, independent of lift. If $\alpha_{r_\ell}=0$ for the 27 actual lines, **then $\alpha_r=0$ for all 243 affine centres**. Thus every evaluation at any fixed centre is a linear combination of evaluations at actual lines, on the finite parameter space of tests. There is no assertion of an extra branch divisor for a skew pair.

## A polynomial cocycle controlling the characters

Choose a line $A$, put $a=w_A$ and restrict to $H=H_A\cap\ker\chi$. Identify the space of centres with $M$ by writing $w=a+d$. We prove there are polynomials $q_g$ of degree at most two on $M$ over $\mathbf F_3$ such that
$$
 q_{gh}(d)=q_g(\rho_h d)+q_h(d),\qquad
 q_g(d)=\alpha_{(1,a+d)}(g)\ \text{if }\rho_gd=d.                 \tag{1}
$$
An ordinary scalar-first cup convention is used throughout. An overall change of residue sign simply negates all the polynomials.

On the group of triples of `basejoint.tex:361–372` over $H$, with its universal scalar $i$ and translation $W$, put
$$
 W_A=(1-\sigma^iR_g)\widetilde a,\qquad Z=W-W_A,\qquad
 u=(i,-Z/\lambda\bmod\lambda).
$$
Here and below use constant-coordinate lifts through level two. We have $Z\in\lambda T$ at the chosen precision. The cocycle $u$ and $g$ give a surjection to $N\rtimes H$, where $N=\mathbf F_3\oplus M$ with action $(i,b)\mapsto(i,\rho_g b)$. The isomorphism $\iota:N\to D|_H$ is $(i,b)\mapsto(i,b+ia)$. By the line formula $U=\iota u+\beta_g$ where $\beta_g=B_A(g)-B_0(g)$ is pulled back from $H$. On a fixed-centre section $a+d$ with $\rho_gd=d$, one has
$$
                 u=(i,\ i d+f_g d).
$$

For an ordinary test separate $\tfrac12\Omega(\iota u\cup\iota u)$. The remainder is affine linear in the two translation variables of an inhomogeneous two-cochain on $N\rtimes H$. The separated term has residue at every fixed $d$ given by
$$
 q^\Omega_g(d)=\Omega\big(\iota(1,\rho_gd),\iota(0,f_g\rho_gd)\big).
$$
The same expression for arbitrary $d$ is a polynomial satisfying (1) by equivariance and $f_{gh}=f_g+\rho_g f_h\rho_g^{-1}$.

For an exact pure term separate $F^\circ(Z)=\tfrac12\mathbb B_0(Z_{01},Z_{12})$. This is already a two-cocycle because $\mathbb C=d\mathbb B$ kills two $\lambda$-divisible inputs. Indeed deck-invariance gives $\lambda^\dagger=-\lambda$ and $\mathbb C$ has level at most two. Write $D_j$ for $\widetilde a$ transported to vertex $j$, so $W_{A,ij}=D_i-D_j$. The following identity holds modulo coboundaries on the group of triples.
$$
 2\big(F^\circ(W)-F^\circ(Z)\big)\equiv
 \mathbb C_{01}(D_1,W_{A,12})+
 \mathbb C_{01}(D_1+D_2,Z_{12}).                              \tag{2}
$$
For the first term take the differential of $\mathbb B_i(D_i,D_j)$. For the mixed terms the differentials of $\mathbb B_i(D_i,Z_{ij})$ and $\mathbb B_i(Z_{ij},D_j)$ are, respectively,
$$
 \mathbb C_{01}(D_1,Z_{12})-\mathbb B_0(W_{A,01},Z_{12}),\qquad
 \mathbb C_{01}(Z_{12},D_2)+\mathbb B_0(Z_{01},W_{A,12}).
$$
These prove (2) even if $\mathbb B$ itself has high order. The right side descends to $N\rtimes H$ and is affine linear in the translation variables. In the first term the common deck transport cancels, leaving just $\sigma^j=1+j\lambda\bmod\lambda^2$ for the second scalar $j$. In the second term $Z_{12}$ is already divisible by $\lambda$, so one can ignore all deck transports and only its first nonzero digit matters. The remaining terms $-J^{\rm lin}(U)-a_{\mathbb B}-e\cup U$ are affine linear as well by `basejoint:prism`. Thus the remainder of the exact test is cohomologous to an affine linear two-cocycle pulled back from $N\rtimes H$. Surjectivity gives the cocycle identity downstairs.

To compute the separated pure term on a section, replace $\widetilde a$ by $\widetilde d$ in the first-term calculation of (2). Now $Z=(1-\sigma^iR_g)\widetilde d$. At $(i,g),(j,h)$ with $g,h$ fixing $d$, twice the class is represented by
$$
 \mathbb C_g(R_g\widetilde d, R_g\widetilde d-\sigma^j R_{gh}\widetilde d).
$$
Modulo inflation this is $-j\mathbb C_g(R_g\widetilde d,\lambda R_g\widetilde d)$. Switching the cup slots gives the scalar-first polynomial
$$
 q^{\mathbb B}_g(d)=\tfrac12\mathbb C_g(R_g\widetilde d,\lambda R_g\widetilde d).
$$
It is a well-defined quadratic form for all $d$ since the displayed expression kills lift changes and lands in $\mu_3$. The identity $\mathbb C_{gh}=\mathbb C_g+g\mathbb C_h$ gives (1), since $H$ fixes $\mu_3$ and commutes with $\lambda$.

Finally any remaining normalized affine linear two-cocycle on $N\rtimes H$ can have its inflation from $H$ subtracted. It then takes values in $\mu_3$, as a linear expression in variables of exponent three. It vanishes on $N\times N$ by normalization and linearity, and on $H\times H$ by construction. The corresponding central extension has the given splittings of $N$ and $H$. Conjugation thus gives a linear functional $L_g$ on $N$ with
$$
 \widehat{g x}\ \widehat g=L_g(x)\,\widehat g\,\widehat x,\qquad
 L_{gh}(x)=L_g(hx)+L_h(x)
$$
where the hats on $x,gx$ use the $N$ splitting, and the central factor is written multiplicatively in the first display. For a fixed $x$ this is the scalar-first commutator. Evaluating at $x=(1,d)$ gives its contribution to (1). This completes the polynomial assertion for arbitrary sums.

## Two interpolation calculations and the norm

We use coordinates in the blowup basis $h,e_1,\ldots,e_6$ on the degree-one hyperplane of $\operatorname{Pic}(\bar X)/3$ modulo the anticanonical class. Write $x$ for the $h$ coefficient, subtract the $e_1$ coefficient from every exceptional coefficient and retain $b=(b_2,b_3,b_4,b_5)$. The $e_6$ coefficient follows from the degree condition. These are affine coordinates, so preserve polynomial degree.

The 27 lines determine every polynomial of degree at most two on this five-space. In fact, the exceptional lines have $x=0$ and $b=0$, the four unit vectors or $-\mathbf1$. The six conics have the same $b$ values at $x=-1$. Hence a polynomial vanishing at these labels has the form
$$
 t(x^2+x)+\sum_i u_i(b_i^2-b_i)+\sum_{i<j}v_{ij}b_i b_j .
$$
At $x=1$ the joining lines with $b=-e_i$ or $-e_i-e_j$ give $u_i=-t$, $v_{ij}=2t$. At $x=0$, $b=-\mathbf1$ one then gets $4t=0$. This proves uniqueness. In particular $q_g=0$ whenever $g\in H$ acts trivially on all lines, under the vanishing hypothesis of the claim.

Now let $g$ fix any skew-pair centre. Raising $g$ to an exponent prime to three we can assume its action on the lines and sign has three-power order. Vanishing at that power implies vanishing at $g$ by the character property. Thus $\chi_g=1$ and $g$ fixes the two skew lines separately. The pointwise stabilizer of a skew pair in the Weyl group acts faithfully as the symmetric group on the five common transversals. In a marking with the pair $e_1,e_2$, the two lines together with their five transversals span the Picard space over $\mathbf Q$. Permuting $e_3,\ldots,e_6$ permutes the four conics, and reflection in $h-e_3-e_4-e_5$ interchanges $h-e_1-e_2$ with the conic omitting $e_6$. This gives the full symmetric group. Such a marking exists by contracting the two disjoint exceptional curves and completing a marking, or by the elementary Weyl action on skew pairs.

The only remaining nonidentity three-power action is therefore a three-cycle. Choose the marking so this is $(123)$ and $A=e_6$ is one member of the fixed pair. The fixed affine space has coordinates $(x,b,c)$ where $b_2=b_3=0$, $b=b_4,c=b_5$. Here $A$ is the origin. The nine fixed lines are
$$
 x=0,-1\ \text{with } (b,c)=(0,0),(1,0),(0,1),\quad
 x=1\ \text{with }(b,c)=(-1,0),(0,-1),(-1,-1).
$$
Repeating the preceding polynomial calculation with two $b$ coordinates shows the only quadratics vanishing there are the multiples of
$$
                     P=x^2+x+b+c-(b-c)^2 .
$$
But $g^3$ acts trivially on the lines, so by (1)
$$
                q_g+q_g\circ\rho_g+q_g\circ\rho_g^2=q_{g^3}=0 .
$$
Taking the odd part under $d\mapsto-d$, the linear part of $q_g$ must kill every norm $(1+\rho_g+\rho_g^2)d$. The norm of $e_1-e_6$ has coordinates $(0,-1,-1)$ in the fixed space. The linear part of $P$ takes value $1$ there. Thus the restriction of $q_g$ to the fixed space vanishes. This proves the claim by the classification in [result.md](result.md).

## Consequence for first interpolation

In the setting and subject to the other inputs of `basejoint:main`, one may impose a fixed finite additional list of good pointed sites outside $S$ before selecting the line corrections $Q_0$. At each site require a Frobenius-fixed affine centre, choose the local scalar of valuation $\pm1$ and use its section. Its translation is a coboundary at every level, hence locally Kummer. Its contributions to the exact and ordinary tests are evaluations of $\pm\alpha_r$ up to the common sign. The restriction calculation for an unramified site uses precisely the split-extension argument of `basejoint.tex:399–422`, independently of branch geometry. Include these finitely many section decompositions in the auxiliary data, if needed, by including all 243 in advance.

The new functional on the tests still vanishes on the joint kernel of the 27 line restrictions. The same dual-span argument at `basejoint.tex:478–499` therefore cancels it with genuine line primes. For the remainder of the first approximation include the prescribed sites in $Q_0$. The proof there only needs unramified fixed data, prescribed local lifts, and a literal unramified difference after matching residues. The parity correction can still be chosen last before $U^0$. With the number of extra prescriptions fixed, the dimension bound remains independent of working precision.

At the later completely split scalar primes any finite multiplicities of arbitrary affine labels can also be imposed directly. Retain the repeated spanning columns of the 27 lines, add the requested columns with zero old data and use the same prescription of mutual symbols. The annihilator proof at `basejoint.tex:695–719` only uses spanning, equivariant action and repeated columns. Each new column still defines the map out of the induced module in the pure verification, and its lift is a coboundary. These extensions preserve the actual line references used in `tower.tex:270–308`. No extra geometric residue divisor, higher-tower vanishing or global Kummer membership is asserted.

**Verification and continuation.** Running `python3 -B check_residues.py` in this directory verified ranks 21 and 9, the transversal spanning and reflection calculations, and the nonzero value on the norm direction. Equation (2) uses $\mathbb C(\lambda T,\lambda T)=0$. The [universal argument](universal.md) proves the polynomial property for every actual continuous two-cocycle on full triples at arbitrary precision. The [classification](classification.md) explains the effective derivative bound. After freezing lower marks the ambient group can change and the all-centres implication can [fail](support.md).
