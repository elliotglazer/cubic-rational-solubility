# A Plücker calculation of the first nonconstant Fano digit

Research note, 21 December 2026. This gives explicit arithmetic tests for the input $\mathscr F$ of fano-interpolation.md. The tests are sufficient conditions, not claims of automatic nonvanishing. Use $M=R/3\Lambda$ for the residual module, $B$ for the positive intersection form modulo three, and the notation of fano-ambient.md for the Albanese of the Fano surface.

## The formula

Let $K$ split the lines and contain $\mu_3$. Let $L,L',N,N'$ be lines on $X$ such that each of the first two lines is skew to each of the last two. For any two skew lines use the bracket $[L,N]$ for the determinant of concatenated bases of their two-dimensional vector spaces inside $K^4$. Then for $x=N-N'$, $y=L-L'$ in $M$ the cubic Kummer character
$$
                  B(y,f(-)x):G_K\longrightarrow\mathbf F_3
$$
is, up to one common unit, the character of
$$
              \frac{[L,N][L',N']}{[L,N'][L',N]} .                 \tag{1}
$$
Each bracket is nonzero. All choices of bases cancel. There is no $t$ in (1), in agreement with $B(y,x)=0$ and the scalar change of $f$ upon twisting.

## Proof by the incidence divisor

For a line $L$ in $X$, project a line of $W$ from the point $[0:0:0:0:1]$ to $\mathbf P^3$. This is defined on every line since the point is not on $W$. The bracket against $L$ gives a Plücker section $a_L$ on the Fano surface $S$. For a general surface use $D_L$ for the incidence divisor, defined by the restriction to $\{L\}\times S$ of divisorial incidence. For an exceptional fibre use the relative extension described below. Then
$$
                        \operatorname{div}(a_L)=3D_L.             \tag{2}
$$
First take a general smooth cubic surface without Eckardt points. The plane $\widehat L$ spanned by $L$ and the projection centre meets $W$ in the triple line $3L$, scheme theoretically. Indeed substitution in the equation gives $t z^3=0$. The universal line $q:\mathcal U\to W$ is finite flat over a neighbourhood of $L$. To see finiteness, the possible lines through a point of $L$ are cut out on the tangent plane of directions by a quadratic and a cubic. A common line component would yield a plane in $W$, impossible by smoothness. A quadratic dividing the cubic would give a reducible tangent section with a plane component, also impossible. The quadratic cannot vanish since its restriction in $X$ is the nonzero second fundamental form. Thus there are only finitely many lines and flatness follows from regularity of source and target and the equal dimensions.

The incidence condition with $\widehat L$ on the universal line is given by the two linear equations defining the plane. Away from the single Fano point $L$, their restriction to the moving line has a nonzero entry, so elimination of the line coordinate gives the determinant equation with its full multiplicity. Its pushforward to $S$ is therefore exactly $\operatorname{div}(a_L)$. By flatness its source cycle is $3q^*[L]$. The pushforward of $q^*[L]$ is precisely the incidence cycle with $L$, as is also seen in the universal incidence on a neighbourhood of $\{L\}\times S$ by the same argument taking the first marked line variable and using flat base change. This proves (2) away from a finite set, which suffices for divisors.

For special smooth cubics one need not identify any special incidence multiplicities. Work over the smooth connected family of marked surfaces. The divisors $\operatorname{div}(a_L)$ on the relative Fano surface have no vertical components since in each fibre one can evaluate at a line of $X$ skew to $L$. Hence their coefficients are all divisible by three by the generic case. Dividing by three on this smooth total space defines Cartier divisors extending the generic incidence divisors and gives (2) on every fibre. The extensions depend only on the indicated line, by uniqueness in (2). Their differences lie in $\operatorname{Pic}^0$ on the generic fibre and therefore on all fibres by properness of the relative identity component.

The class of $D_L-D_{L'}$ in $\operatorname{Pic}^0(S)=J^\vee$ under the principal polarization equals a single nonzero scalar times the Albanese of $[L]-[L']$ on all such triples. Indeed the incidence correspondence induces a homomorphism on the Albanese on the generic fibre, by its universal property. The restrictions to $M$ are transported in the finite étale local system by connectedness, using (2), and the divisor classes are fixed by the deck action. Therefore this is a Weyl-equivariant endomorphism of $M$ after polarization. Commutation with the root reflections implies it is scalar, by comparing adjacent simple roots. If the scalar were zero, all the geometric $D_L$ would have the same class on every surface. Such a class is invariant over the field of definition of the cubic. The Riemann–Roch calculation of fano-ambient.md gives $\chi(\mathcal O(D_L))=1$, so its descent obstruction vanishes. Then $D_L^2=5$ produces a degree-five cycle on every cubic surface. The local counterexample in that note contradicts this. This proof avoids choosing a sign for the incidence polarization.

Finally, for a rational torsion divisor class of order dividing three on $S$, the class of a function defining its triple, evaluated against a degree-zero cycle modulo cubes, gives the Tate pairing of that torsion class with the Albanese of the cycle. Explicitly the extracted cube root defines the $\mu_3$-torsor attached to the divisor. Its class differs by a constant from the pullback via the Albanese map of the character-pushout of $[3]:J\to J$. The character is the Weil character of the divisor since pullback on $\operatorname{Pic}^0$ is the canonical identification. This argument uses a rational base point on $S$ over $K$, available from any line of $X$. The constant cancels on a degree-zero cycle. Apply it to $a_L/a_{L'}$ at $[N]-[N']$. Pairing with a lift under $[3]$ and using $\lambda^2=-3$ yields exactly the first-digit Kummer pairing up to the common unit, proving (1).

## A single test for the bottom line

Use the labels of Weyl-prime-to-three.md. Fix a cyclic triple $(i,j,k)$ and two distinct phases $a,d\in\mathbf F_3$. Take
$$
       L_b=(\zeta_d^a e_i-\zeta_d^b e_j)/\lambda_d,\qquad
       N_c=(\zeta_d^c e_k-\zeta_d^d e_i)/\lambda_d
                  \qquad (b,c\in\mathbf F_3).
$$
The subscript $d$ on the internal root of unity denotes the internal copy, independently of the phase $d$. Every $L_b$ is skew to every $N_c$ by the trace pairing. Use the degree-zero cycles $L_1+L_2-2L_0$ and $N_1+N_2-2N_0$. Since $3\Lambda$ is zero on the residual root space, the first cycle reduces to $-z$, with $z=\lambda_d e_i$, and the second to $z$. Multiplying (1) gives the explicit formula
$$
          B(z,f(-)z)\quad\leftrightarrow\quad
                  \Delta=\prod_{b,c}[L_b,N_c]\in K^\times/K^{\times3}
$$
up to inversion. Independence of the bases holds since each scaling now occurs to exponent three. If $\Delta$ is not a cube, the algebra generated by the line action and all first digits contains an operator taking $z$ outside $z^\perp$. For the line groups $V,P,C_9,B$ this implies that the algebra is $\operatorname{End}(M)$.

Here are details for that last implication. For $V$ or $P$ the rotations applied to any vector with a nonzero pole give all middle directions modulo $z$. Squaring a nontrivial coordinate rotation minus the identity gives a nonzero multiple of $z\otimes z^\flat$. For $C_9$ or $B$ use the generator $g=r_1p$. Its successive differences on a vector of nonzero pole give, modulo $z$, a vector in the middle of nonzero augmentation followed by its successive differences under $p$. Those span the three-dimensional middle, and one further difference gives a nonzero multiple of $z$. Thus $(g-1)^4$ is a nonzero multiple of $z\otimes z^\flat$. In all four cases $z$ now generates $M$ under the indicated algebra. Since that algebra is closed under adjoints, multiplying the rank-one operator on both sides gives every rank-one matrix.

The converse is not asserted. In particular, if a middle component of $f(z)$ is nonzero, a second operator can still take that component outside $z^\perp$. Nor can a nonzero value of the character be deduced solely from a pure 3-group of line actions and independent cyclotomic sign. In that case the character on $G_K$ transforms by $\chi$ since $z$ is invariant. It extends to a class of $H^1(k,\mu_3)$: the obstruction in $H^2(S\times\langle\chi\rangle,\mu_3)$ vanishes by the central negative involution. If nonzero, adjoining the cube root of a representative in $k$ kills the character while retaining the line action and cyclotomic sign, since its cubic splitting field has sign action by inversion, unlike every cubic quotient of $S\times\langle\chi\rangle$. This extension is of degree three and is not a permissible reduction of the point problem. It shows the distinction between a direct numerical test and an automatic group-theoretic one.

## Recovering the entire trace-free digit

Formula (1) actually determines the first digit modulo scalar without calculating any monodromy around a divisor of a moduli space. Take $N,N'$ to be disjoint lines. Complete them to six disjoint lines by Weyl conjugation, and label them $E_1,\ldots,E_6$ in a plane blow-up with plane class $H$. The remaining four are skew to both, as is the joining line of points 3 and 4. Their differences give
$$
 E_3-E_4,\quad E_4-E_5,\quad E_5-E_6,\quad H-E_3-E_4-E_5 .
$$
These four classes are independent in $M$. Indeed in the Picard lattice modulo three the only additional relation from $3\Lambda$ is the anticanonical class, which has a nonzero $E_1$ coefficient. The four displayed vectors are independent already modulo three in the Picard lattice. They lie in, and hence span, $(E_1-E_2)^\perp$.

If two operators yield identical readings in (1), their difference therefore sends every such root to its own line. All roots occur in this way by Weyl conjugation. Two adjacent simple roots have a sum which is also a root, so their eigenvalues are equal. The simple roots span $M$, proving the difference scalar. Since $5$ is invertible modulo three this recovers the trace-free first digit, up to the common scalar convention. Thus the entire algebra test may also be performed using only linear equations and cube tests on bracket ratios of the actual lines.
