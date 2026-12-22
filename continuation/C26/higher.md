# Raising the generic precision by one

Use the independent signs, residual quadratic space $M$, signed Tate lattice and line mark of C10/primary.md §1. Write $M_j$ for the signed lattice modulo $\lambda^j$, so that the successive kernels have signs $M\chi^{j-1}$ and $M_1=M$. Allow the lattice to vary by a scalar cubic twist over a rational parameter line $\mathbf P^1_k$. Take a number field $k$ retaining the full order-108 line group. Let the reduced scalar branch divisor $D$ have only simple zeros modulo cubes and let $U=\mathbf P^1-D$. Thus the scalar family is étale locally constant as a twist on $U$, including where trivializations contribute multiples of three to a valuation. Suppose there is a rational base value $o\in U(k)$.

**Generic step.** Let $x_n\in H^1(U,M_n)$ reduce to the constant mark, and suppose $x_n(o)$ is a length-$n$ Selmer lift for the actual abelian variety at $o$. After a base extension of degree prime to three retaining the two signs and the line field, and a rational reparameterization with a rational input over $o$, there exists a class $x_{n+1}$ over the new punctured parameter line reducing to the pullback of $x_n$. All ramification of the new family is still allowed only at the inverse images of $D$, which are simple. At a prescribed finite set of places the extension may be required to have the local algebras of C10/splitcurve.md §4, so any old odd index sums at the base value persist.

This assertion gives a generic **cohomology** lift. The new specialization at the base value need not be a Selmer lift. A second arithmetic step is needed before iterating.

## 1. No everywhere locally trivial constant obstruction

For both $N=M,M\chi$, the kernel of localization in $H^1(k,N)$ is zero. Indeed restriction to the line kernel is zero by Chebotarev, testing the finite simultaneous quotient of a cocycle and the line representation on elements in this kernel. The class is therefore inflated. As in notes/h3-twosigns §1, $H^1(G,M\chi)=0$, and any class in $H^1(G,M)$ has upper a scalar multiple of the marked upper, with remaining class represented by a lower linear map $a\mapsto La$ on the displacement plane. For a direct check, on the positive Heisenberg group the upper factors through the abelianization. Applying the order-three norm to one element gives $h(a)(a)a=0$, forcing a skew upper. After subtracting the marked class its middle is additive and can be killed by an upper coboundary. The remaining lower homomorphism factors through the displacement plane and is taken modulo scalar maps from middle coboundaries. All classes on the positive group have positive sign under $(-,+)$ in the untwisted module and negative sign after the cyclotomic twist. The sign complement has order prime to three, justifying invariants throughout.

Every nonzero upper is detected on some cyclic subgroup because a coboundary has zero upper there. For a positive element with displacement $a\ne0$ and arbitrary central parameter,
$$
                            (g-1)M\cap U_{\rm low}=\langle a\rangle
$$
where $U_{\rm low}$ is the lower plane. Indeed a pure lower difference forces $h(a)=0$, and its skew term $Ch$ then also lies on that line. A linear map sending every vector into its own line is scalar. This proves the assertion by another application of Chebotarev. By global duality the everywhere locally trivial subgroup of $H^2(k,N)$ is zero as well, since the Tate dual exchanges these two modules.

## 2. Removing each obstruction at a branch point

Complete at any point $b\in D$ with residue field $E$. The tame geometric inertia generator $c$ acts on the constant lattice by the scalar $\zeta$ or its inverse. The cocycle value of $x_n$ at $c$ lies in $\lambda M_n$ because the first mark is constant. It is therefore a coboundary on inertia since $\zeta-1$ is a unit times $\lambda$. Subtract such a coboundary. The remaining cocycle is inflated from inertia invariants
$$
                    M_n^{I}=\lambda^{n-1}M_n\simeq M\chi^{n-1}.
$$
Denote the resulting regularized class by $d_b\in H^1(E,M\chi^{n-1})$. The inflation-restriction sequence shows it is well defined, with the additive cocycle interpreted in this invariant module. Its value is independent of a choice of local parameter.

The original class admits a local length-$n+1$ lift **if and only if** $d_b=0$. The converse is immediate. For necessity any putative lift has zero first value on inertia as before, hence after a coboundary takes values in $\lambda^nM_{n+1}$, with zero reduction. A base change unramified in the parameter direction pulls back $d_b$ by restriction on its residue field.

For each closed branch point choose a finite extension of its field splitting $d_b$, for example the finite splitting field of the action and cocycle. We recall the necessary slightly more general form of the norm deformation in C10/splitcurve.md §§2–4. Set $o=\infty$, so the points have finite coordinates $\theta_i$. Put all their chosen residue extensions in one finite Galois field $L_0/k$. Let $P$ be the monic polynomial of a nonzero primitive of $L_0$. For each orbit impose
$$
            P(t)-s\theta_i t=N_{E'_i/E_i} C_i(t)
$$
where $C_i$ is monic of degree $[L_0:k]/[E'_i:E_i]$, and $E'_i/E_i$ is the chosen extension. At $s=0$ the roots of $P$ form a free set for $\operatorname{Gal}(L_0/E_i)$. Assign each orbit equivariantly to the embeddings of $E'_i$ over $E_i$, by assigning one representative to any embedding. They occur with equal multiplicities. This constructs the factorization over $E'_i$ at zero. In each block the norm derivative on the monic coefficients is an isomorphism by the Chinese remainder theorem because all conjugate factors are coprime. The product of the blocks over all original orbits is consequently smooth of dimension one at this rational point with étale local parameter $s$. Move as in C10/splitcurve.md §4. At a general resulting parameter, the rational map $P(t)/(st)$ has a rational pole at zero and is unramified over the boundary. Each inverse image of a boundary point has residue field containing the specified extension, by the distinct factorization. All associated regularized classes now vanish. One may impose disjointness from the line data throughout.

## 3. The connecting class on the punctured line

After this move the obstruction to lifting is
$$
       \delta x_n\in H^2(U,M\chi^n)
$$
for the new open parameter line, using the exact sequence through length $n+1$. The coefficient here is constant in the parameter. Its residues at the boundary vanish by §2. The localization sequence for the complement of finitely many closed points in a smooth curve identifies it as the restriction of a class in $H^2(\mathbf P^1,M\chi^n)$. The projective bundle formula writes this latter group as
$$
          H^2(k,M\chi^n)\oplus
          H^0(k,M\chi^{n+1})\,c_1(\mathcal O(1)).
$$
Here $k$ now denotes the enlarged field. Evaluation at the base value is the constant component. This component is everywhere locally trivial since the given specialized Selmer lift has compatible local Kummer lifts at every higher precision. Hence it vanishes by §1.

The second summand cannot simply be ignored for an open set: it might contribute a class trivial over the generic field. A further rational map of degree three pulls it back to zero. For example in a coordinate with the base point zero and infinity off the boundary use $w\mapsto w^3$, unramified over the boundary. The connecting obstruction is now zero and exactness supplies the required length-$n+1$ class on the new open set. Equivalently the calculation can be made on finite étale torsors using the usual identification of étale $H^1$ with continuous cocycles. The degree-three map here is a change of parameter, not a degree-three extension of the number field.

## 4. Compatibility with inflated dual tests

Write $A=M\chi^n$. At the base value choose local Kummer lifts $Y_v$ through length $n+1$ extending the given $x_n(o)$, and let $Y=x_{n+1}(o)$. The differences after matching literal length-$n$ representatives come from classes $a_v=(Y_v-Y)/\lambda^n$ on $A$. At every good unprotected place take unramified representatives. For every class inflated from $H^1(G,A^\vee(1))$ the sum of the local cups with these differences is zero.

For even $n$ this is automatic by §1. For odd $n$, the dual is $M$ and each inflated class is a linear combination of the mark and self-adjoint projections of the mark by the primitive axis products, as in notes/h3-twosigns §1. Such products are defined on the signed lattice by summing the exchanged products with equal coefficients and using the distinguished product separately. Write $P$ for one such self-adjoint operator, including the identity. At even length $n+1$ the two classes $Y,PY$ admit the ordinary Weil cup through multiplication by $3^{(n+1)/2}$. Global reciprocity makes its invariant sum zero. The local Kummer classes $Y_v,PY_v$ also have zero cups by local duality. Subtract the two identities. The term pairing two bottom corrections vanishes by divisibility. The two cross terms are equal by self-adjointness and symmetry of the degree-one cup with alternating Weil coefficients. Each is, up to a single unit, the first pairing of $a_v$ with $P\eta$, by the adjointness of $\lambda$ up to sign. Since two is invertible, the assertion follows.

In particular these local differences can be globalized by a class of $H^1(k,A)$ if arbitrary ramification is allowed at finitely many additional split-line places. Indeed the original unramified-outside-the-set dual tests are finite, and their evaluations on split-place Frobenius elements separate them modulo the inflated subspace by Chebotarev. Prescribe residues at those places to satisfy the remaining equations as in C10/primary.md §2 and apply Poitou–Tate. This only moves the local errors. It does not supply a global higher Selmer lift.
