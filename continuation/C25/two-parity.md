# C25. The prime two in the cubic character argument

This supplements [C24/allodd.tex](../C24/allodd.tex). The local comparison there can also be made at the prime two **if the varying place splits in the CM extension**. The order-three part of the character gives both a common quadratic refinement and the even local dimensions. No finiteness of a Tate–Shafarevich group is assumed.

## 1. The comparison to prove

Let $B$ be totally real, $H/B$ CM quadratic, $C/B$ an elliptic curve, and $\chi$ a cubic character of $G_H$ of exact order three inverted by conjugation. Let $\xi=\chi\delta$ with $\delta$ a finite-order character of two-power order inverted by conjugation. Assume that
$$
                 \delta|_{G_{H_w}}=1
       \quad\text{at every nonsplit finite place of }B.             \tag{199}
$$
Enlarge coefficients as needed for the character values. Then
$$
   h(\chi)\equiv h(\xi)\pmod2,\qquad
            h(\theta)=\dim H^1_f(H,V_2(C)\otimes\theta).             \tag{200}
$$
The dimension is over the coefficient field. We do not require a reduction condition at two.

In the notation of C24/allodd.tex take a single varying place $\mathfrak P$ above two split in $H/B$. For a character $\xi$ agreeing with $\chi$ on the torsion of the anticyclotomic ring class group, the ratio factors through a free $\mathbf Z_2$-module. The entire local torus modulo base scalars at every nonsplit place has finite image, since it is compact there and lies away from $\mathfrak P$. Thus (199) holds, stronger than unramifiedness. We return to this application in §6.

## 2. The two integral twists

For either $\theta=\chi,\xi$ let $3\cdot 2^n$ be its exact order, and write
$$
  E=\mathbf Q(\zeta),\quad \zeta=\zeta_{3\cdot2^n},\quad
  F=E^+,\quad R=\mathcal O_F,\quad D=\mathcal O_E.
$$
Use compatible identifications of the fixed cube roots of unity in the two coefficient fields. Denote cyclotomic conjugation by a bar. At two the completion of $E$ is the compositum of the totally ramified two-power cyclotomic field and the unramified quadratic field. The decomposition group is the entire Galois group and conjugation induces the nonidentity residue automorphism. Hence $F$ has a unique dyadic place, totally ramified with residue field $\mathbf F_2$, and $E/F$ is unramified quadratic there. Put
$$
  \pi=2\ \ (n=0),\qquad
  \pi=1+\zeta+\zeta^{-1}\ \ (n\ge1).
$$
This generates the prime of $R$ over two. Indeed in the second case $\pi=\zeta^{-1}(1-\zeta^3)/(1-\zeta)$, with denominator a unit and numerator of absolute norm four in $E$ by the cyclotomic polynomials. Thus $|N_{F/\mathbf Q}\pi|=2$. In particular $2/\pi\in R$.

Fix a complex conjugation $c\in G_B$ at a real place. Let $D(\theta)$ be the free integral lattice $D$ with $G_H$ acting by multiplication by $\theta$ and $c$ by the bar. This defines a finite-image $G_B$ action. Set
$$
                           A_\theta=C\otimes_{\mathbf Z}D(\theta).
$$
Concretely take the product of copies of $C$ in a $\mathbf Z$-basis and descend using the indicated integral matrices. Integer multiplication by elements of $R$ on the lattice gives endomorphisms over $B$. Multiplication by the fixed primitive cube root $\omega$ gives an automorphism $j$ of order three over $H$, conjugated to its inverse by $c$.

On extending coefficients from $F_\pi$ to the dyadic completion of $E$, the rational Tate module over $F_\pi$ identifies with $V_2(C)\otimes\operatorname{Ind}_H^B\theta$. Indeed the two embeddings of $E/F$ give the two inverse characters, exchanged by $c$. By Shapiro with finite local conditions and the Bloch–Kato description for abelian varieties, $h(\theta)$ is the $R_\pi$-corank of the two-primary Selmer group of $A_\theta/B$. This also follows by taking idempotents in the usual descent sequence over a common finite splitting field in characteristic zero. The integral action gives canonical identifications
$$
    M=C[2]\otimes_{\mathbf F_2}\mathbf F_4
          \ \xrightarrow{\ \sim\ }\ A_\theta[\pi],
      \qquad P\otimes\bar a\longmapsto P\otimes (2/\pi)a ,           \tag{201}
$$
where $\bar a$ in the source here means the residue in $D/\pi D$. Indeed the kernel of multiplication by $\pi$ on $D/2D$ is $(2/\pi)D/2D$, and $A_\theta[\pi]\subset A_\theta[2]$. The action on $\mathbf F_4$ is multiplication by the reduction of $\chi$ on $G_H$ and Frobenius on $c$, independent of $\theta$. In these identifications $j$ is the same scalar $\omega$ in the two constructions.

## 3. Integral symmetric forms and corank

Choose a totally positive $s\in F$ in the inverse different of $F/\mathbf Q$ generating it locally at two. Such an element exists by approximation, for example by choosing a nonzero residue in the fractional ideal modulo $\pi$ times that ideal and adding a sufficiently large totally positive rational integer in the latter. For $i\ge0$ use the symmetric integral form
$$
              b_i(a,b)=\operatorname{Tr}_{E/\mathbf Q}
                                  (s\pi^i a\bar b)\qquad(a,b\in D).
$$
It is invariant under the descent action and under $j$. The form $b_0$ is perfect at two since the relative extension is unramified there and $s$ generates the inverse different of $F$ there. Let $\lambda_i:A_\theta\to A_\theta^\vee$ be the associated symmetric isogenies, using the principal polarization of $C$ on each coordinate over the splitting field. Thus $\lambda_i=\lambda_0\pi^i$ and $\lambda_0$ has odd degree.

We record why every $\lambda_i$ comes from a symmetric line bundle **over $B$**. On the split power of $C$, a row $u$ gives a sum map $m_u$ to $C$. Send the integral matrix $u^{\mathsf t}u$ to the class of $m_u^*\mathcal O_C(0)$. This extends additively to all integral symmetric matrices, functorially for integral changes of coordinates. In detail the theorem of the cube gives biadditivity of the cross-effect of the displayed rule on rows. Symmetry and the square formula give the diagonal coefficient $u_a^2$ and cross coefficients $u_a u_b$ in the basis of diagonal matrices and symmetric off-diagonal pairs. This proves independence of the presentation by rank-one matrices. The associated homomorphism is the given matrix under the product polarization. An invariant matrix therefore gives an invariant line bundle class. Rigidify at zero. Isomorphisms between representatives respecting the rigidification are unique, so the descent isomorphisms satisfy the cocycle identity. This gives the required symmetric bundle $\mathcal L_i$, also preserved by $j$.

By [Poonen–Stoll, Theorem 5](https://arxiv.org/pdf/math/9911267#page=13), the Cassels–Tate pairing using $\lambda_i$ is alternating for every $i$. The obstruction there vanishes by the actual line bundle. The theorem applies to the Néron–Severi class, with no need for $\lambda_i$ to be a principal polarization. Write $G$ for the two-primary Tate–Shafarevich group modulo its maximal divisible subgroup. It is finite by the usual Selmer descent and has a perfect pairing via $\lambda_0$ since this is an odd-degree isogeny. Multiplication by $\pi$ is self-adjoint. Each
$$
            \frac{G[\pi^a]}
              {G[\pi^{a-1}]+\pi G[\pi^{a+1}]}\quad (a\ge1)
$$
has a perfect alternating pairing given by $(x,y)\mapsto \langle x,\pi^{a-1}y\rangle_{\lambda_0}$. Indeed the annihilator of $G[\pi^a]$ in $G$ is $\pi^a G$, so the radical before taking the quotient consists exactly of the indicated denominator. Its values are killed by two since $2/\pi$ is integral. The quotient dimension is the multiplicity of the length-$a$ elementary divisor and is even. Hence $\dim_{\mathbf F_2}G[\pi]$ is even. This step needs alternation for the powers as well as for $\lambda_0$.

The divisible part has $\pi$-torsion dimension equal to its $R_\pi$-corank, and taking $\pi$-torsion is exact on quotienting by it because it is $\pi$-divisible. The Mordell–Weil contribution to $A_\theta(B)/\pi A_\theta(B)$ is its $R$-rank plus $\dim_{\mathbf F_2}A_\theta(B)[\pi]$, by the structure theorem over $R_\pi$. Consequently
$$
        h(\theta)\equiv\dim_{\mathbf F_2}\operatorname{Sel}_{\pi}(A_\theta/B)
                        -\dim_{\mathbf F_2}M^{G_B}\pmod2 .           \tag{202}
$$
In particular any rational residual torsion contributes the same term on the two sides.

## 4. A single quadratic structure for the two descents

Use the theta group of $\mathcal L_1$ restricted to $M=A_\theta[\pi]\subset A_\theta[\lambda_1]$. It gives a central extension by $\mathbf G_m$. We use [Poonen–Rains, §4.1, Proposition 4.5, Corollary 4.6 and Propositions 4.8, 4.10](https://arxiv.org/pdf/1009.0287#page=15). In particular the commutator is the Weil pairing of the symmetric isogeny. Its connecting map on $H^1(M)$ gives a Brauer-valued quadratic form, whose polar form is cup product with this pairing up to sign. At each place $v$, the $\pi$-Kummer image
$$
           W_{\theta,v}\subset H^1(B_v,M)
$$
is its own orthogonal complement and the quadratic form vanishes there. Indeed $M$ is the full two-primary subgroup of $A_\theta[\lambda_1]$, orthogonal to the odd part. In the Kummer diagram the target map from the $\pi$ descent to the $\lambda_1$ descent is $\lambda_0$, invertible up to an odd integer. Thus $W_{\theta,v}$ is exactly the two-primary part of the latter Kummer image.

**The commutator.** On (201) it is the product of the usual mod-two Weil form on $C[2]$ and the unique nonzero alternating form on $\mathbf F_4$ viewed as a two-dimensional $\mathbf F_2$-space. For the calculation pull back the line bundle by $C^2\to A_\theta$ with columns $(2/\pi)a,(2/\pi)b$ over the splitting field. Its matrix is twice an integral symmetric matrix with half off-diagonal entry
$$
              \operatorname{Tr}_{E/\mathbf Q}((2/\pi)s a\bar b).
$$
The commutator on the two coordinate copies of $C[2]$ is therefore the ordinary Weil pairing to this exponent, by the compatibility of the commutator with pullback and the multiplication-by-two Weil pairing. Equivalently for a symmetric homomorphism $D_*$ on a split power, the pairing for $2D_*$ restricted to the two-torsion is $e_2(x,D_* y)$. Modulo two the displayed trace form factors through $D/\pi D$, with radical zero by perfectness of $b_0$ at two. Its diagonal is zero because $\operatorname{Tr}_{E/F}(a\bar a)=2a\bar a$ and $s$ is in the inverse different of $F$. The asserted uniqueness now follows since the residual field for the forms is $\mathbf F_2$.

**The extension.** Over an algebraic closure the two restricted central extensions are isomorphic over $M$ and identically on the center, because their commutators coincide. Their difference is an abelian extension of the constant finite group by a divisible group, hence splits. The set of such isomorphisms is a torsor under $\operatorname{Hom}(M,\mu_2)$. The order-three symmetry $j$ acts on each theta group by functoriality, since the corresponding line bundle is invariant. Scalar changes of a bundle isomorphism act trivially on the theta group. The two order-three actions therefore give an action on the isomorphism torsor. There is exactly one fixed isomorphism, by averaging and the absence of nonzero $j$-invariants in $\operatorname{Hom}(M,\mu_2)$. Every element of $G_B$ normalizes the simultaneous order-three action, carrying $j$ either to $j$ or to $j^{-1}$ on both sides. Uniqueness proves that the fixed isomorphism is Galois equivariant. Thus the quadratic forms coincide over $B$ and all its completions.

**The values.** The quadratic form has values in the two-torsion of the Brauer group. In fact on $M$ there is a Galois-invariant quadratic refinement of the commutator, the determinant of a two-by-two tensor matrix in bases of $C[2]$ and $\mathbf F_4$. It is independent of bases since every invertible matrix over $\mathbf F_2$ has determinant one. Its polar form is exactly the tensor product above. For any cocycle $z$ the differential of $g\mapsto\det z(g)$ is the self-cup of $z$ via the commutator. Hence that self-cup vanishes in cohomology. Polarizing the connecting map on $(z,z)$ now shows its double is zero.

Consequently the local invariant maps give one system of $\mathbf F_2$-valued quadratic forms, unramified outside a finite set by good reduction and the local Kummer description. The sum of their evaluations on a global class is zero by Brauer reciprocity. Thus the two sets of local conditions are Lagrangians for a common global metabolic structure.

## 5. The local dimensions and parity

The parity formula is
$$
 \dim\operatorname{Sel}_{\pi}(A_\chi/B)
       -\dim\operatorname{Sel}_{\pi}(A_\xi/B)
 \equiv\sum_v\dim_{\mathbf F_2}
       W_{\chi,v}/(W_{\chi,v}\cap W_{\xi,v})\pmod2 .                 \tag{203}
$$
Here $\pi$ in each Selmer symbol is its own uniformizer from §2. To avoid any restriction on the residual dimension, use the proof of [Klagsbrun–Mazur–Rubin, Theorem 3.9 and Corollary 2.5](https://annals.math.princeton.edu/wp-content/uploads/annals-v178-n1-p05-p.pdf#page=8) directly. In the orthogonal sum of local spaces at a finite set containing all exceptions, infinity and the dyadic places, take the two products of the $W$'s and the local image of global classes unramified elsewhere. This third subspace is its own orthogonal complement by Poitou–Tate and is quadratic-isotropic by reciprocity. In a split quadratic space the three pairwise intersection codimensions of three Lagrangians sum to zero modulo two. The two Selmer dimensions are the two intersection dimensions with the third space, plus the common dimension of the strict kernel. This gives (203).

At a split place $j$ is defined over $B_v$. The two local images and their intersection are therefore stable under this common scalar. Since $j^2+j+1=0$ on $M$, the quotient is an $\mathbf F_4$-space and has even $\mathbf F_2$-dimension.

At a nonsplit finite place the two images actually coincide. Write $D_0=\mathbf Z[\omega]$ and use $D,R,\pi$ for $\xi$. Let $s_v\in G_{B_v}$ induce the nontrivial automorphism of $H_w/B_v$, and set
$$
             d_v=\delta(s_v c^{-1}),\qquad
                 u=\omega+d_v\bar\omega .
$$
The expression $s_v c^{-1}$ belongs to $G_H$ after fixing a prolongation. The element $u$ satisfies $u=d_v\bar u$ and is one modulo $\pi$ since $d_v$ has two-power order. Multiplication by $u$ gives an injection
$$
     D_0(\chi)\otimes_{\mathbf Z}R\longrightarrow D(\xi)
$$
of local Galois lattices. It is equivariant over $H_w$ by (199), and for $s_v$ by precisely the identity on $u$. It has odd index. Indeed $D_0\otimes R\to D$ is an isomorphism at two by unramified quadratic base change and $u$ is a unit there. Hence the corresponding local isogeny $A_\chi\otimes R\to A_\xi$ has odd degree and is an isomorphism on the $\pi$ kernels and Kummer images. It induces the identity in (201).

Finally, the $\pi$-Kummer image of $A_\chi\otimes R$ is the ordinary two-Kummer image of $A_\chi$ under that identification. The tensor product here uses the constant integral lattice $R$, so its local points modulo $\pi$ are generated by $P\otimes1$ for $P\in A_\chi(B_v)$ since $R/\pi=\mathbf F_2$. If $2Q=P$, a $\pi$-division is $Q\otimes(2/\pi)$, giving the same residual cocycle by (201). This proves the equality of images without an assumption about the reduction of $C$.

At a real place the action on the $\mathbf F_4$ factor of $M$ is multiplication by a nonzero cube root times Frobenius. This is a nonidentity involution, so the factor is a free module for the order-two group over $\mathbf F_2$. Tensoring with $C[2]$ with diagonal action is still free. Thus the local $H^1$ is zero. Every summand in (203) is now even. Combining with (202) proves (200).

## 6. Consequence for the additive Hesse criterion

Apply the character argument of C24/allodd.tex with $p=2$ at a split varying place. The quotient of the ring class group by torsion is pro-two, and only (199) is required for the local comparison in place of the odd-prime formula. The proof of constancy of the root sign still holds, since only local split characters can vary. For the two nonvanishing steps the required inputs allow the residue characteristic two.

* For odd sign, [Nekovář, Growth, §§1.2–1.5.1 through (1.5.1.4)](https://webusers.imj-prg.fr/~jan.nekovar/pu/gr.pdf#page=5) applies as an argument beginning with the sign condition (1.1.3.1) for the single split place. One uses no change of weight and no ordinary Iwasawa comparison. The level there is the local conductor exponent. [Aflalo–Nekovář, §§2.4.1, 4.2.1, Theorem 4.3.1 and Corollary 4.3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/ntcm.pdf#page=34) supply the nonzero character component under these choices, with rank one and finite corresponding Tate–Shafarevich component. [Nekovář, Euler system, §§3.1–3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf#page=19) requires exclusion of the indicated CM, which holds by open image. These results on the projected CM points impose no oddness condition on the varying prime. Thus some such $\xi$ has $h(\xi)=1$.
* For even sign the compact torus projection and independent norm fibers of C24/allodd.tex §2 use [Cornut–Vatsal, §§2.1.1, 2.2.2–3, Corollary 2.10](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf#page=10). The hypotheses permit an empty set of reduction primes for a totally definite quaternion algebra and a split quaternion algebra at the varying place over two. No division in residue characteristic is involved in the finite Fourier argument. [Nekovář, Level raising, §2.2.2 and Theorem A](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf) then gives $h(\xi)=0$. The image condition uses complex conjugation with eigenvalues $1,-1$ over $\mathbf Q_2$, modified by an element arbitrarily close to the identity with eigenvalues $1,u$, $u^2\ne1$, over $H$. The basis diagonalizing conjugation need only be rational over $\mathbf Q_2$. Open image suffices also at two.

In both cases (200) proves $(-1)^{h(\chi)}=w(\chi)$. By the permutation identity this gives the two-primary root-number comparison for the pure cubic increase. In the base construction of C24/allodd.tex §3 include two in the listed inert primes. Every listed inert prime has an unramified even-degree completion of the totally real field $K$, so this completion contains $\zeta_3$. Any completion of $R$ above it also contains $\zeta_3$. Hence the split-place hypothesis holds for each use of (200). Applying that note and [C24/ordinary.tex](../C24/ordinary.tex) §§2–3 therefore extends the simultaneous-exception counts for **both curves to every prime**, with the same degrees and discriminant exponents, subject to their geometric and counting inputs. The prime testing even corank may now be any prime for either curve and each field separately. This does not establish the required rank increase itself.
