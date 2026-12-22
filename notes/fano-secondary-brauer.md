# Exceptional self-adjoint tests via the geometric Brauer pairing

Research argument, 21 December 2026. Read with fano-secondary §§1–7, fano-ambient and fano-brauer. The key extra hypothesis is that the residual exceptional map $P$ lifts through **three** $\lambda$-layers. A lift through four layers as an equivariant map is *not* required.

## 1. Convention and the geometric class

Write $X_{\rm surf}$ for the original cubic surface, $Y_t=\operatorname{Alb}^1 U_t$ for the Fano torsor, $J_t$ for its abelian variety. Use the old ground field $k$ carrying the original Brauer–Manin adelic points before making the tangent-direction extension of degree two. All later finite auxiliary extensions can be chosen disjoint from the fixed untwisted $\lambda^4$ torsion and line data, subject to the given local prescriptions: force a new prime ramified in the quadratic extension and unramified in the fixed data. Repeat after extending the fixed data by previous auxiliary fields. Thus the base field of a final twist will be written $k'/k$, and any CM-linear map commuting with the twisted Galois action modulo $\lambda^3$ over $k'$ already commutes with the untwisted action over $k$ at the same precision. The scalar changes of twist commute with that map.

Use $T=T_3(J)\otimes\chi$, so $T/\lambda^i$ has ordinary torsion interpretation $J^{\chi^{i-1}}[\lambda^i]$. Let $E_9$ be the alternating polarization pairing on $T/\lambda^4=J^\chi[9]$ with values in $\mu_9$ written additively. Multiplication of this pairing by three induces $E_3$ on $T/\lambda^2=J^\chi[3]$. The adjoint on CM-linear maps is the Hermitian adjoint, in particular $\lambda^\dagger=-\lambda$.

Suppose $\Pi$ is an integral self-adjoint CM-linear map on $T$, equivariant modulo $\lambda^3$ but not necessarily beyond that precision. One can equally use such a map modulo $\lambda^4$, lifting arbitrarily and averaging with its adjoint. Write $P$ for the induced equivariant self-adjoint map on $T/\lambda^2$. In every semilinear action $R$ on $T/\lambda^4$ obtained by twisting, the 1-cocycle
$$
       C(g)=R(g)\Pi R(g)^{-1}-\Pi
$$
has values in $\lambda^3\operatorname{End}(T)/\lambda^4$ and is independent of scalar twisting, since $R(g)\Pi R(g)^{-1}$ is CM-linear.

There is a canonical morphism $f:Y_t\to J_t^\chi$ with linear part $\lambda$ and value zero on the Albanese images of all the lines on $X_{\rm surf}$. Indeed origin at a chosen line makes all the other lines differences in $M=J[\lambda]$, and the affine Galois cocycle is $\eta$. Locally choose the sign convention for the tautological $\lambda^4$-Kummer cocycle $W$ of $f$ so that
$$
                        W\bmod\lambda=\eta
$$
as a literal cocycle. A simultaneous change of sign causes no change in the quadratic expression below. In a torsion cover this is done by first taking the tautological $\lambda$-division from the chosen line origin, then adjoining the further divisions. The construction is compatible with the deck scalar on the Fano family because the chosen line is fixed by it. In particular it works on the open part of the quotient $Q$ in fano-brauer: there the cyclic cover carries its $\mu_3$-torsor, hence the scalar twist of the constant $J$ and the tautological Fano point in that twist, and $W$ is formed on that abelian scheme. The residual line cocycle is unchanged by scalar twisting.

Define on that open part
$$
     \mathcal F(W)=\tfrac12 E_9(W\cup\Pi W),\qquad
     d\mathcal F(W)=-\tfrac12 E_9(W\cup C\cup W)=D_0 .            \tag{1}
$$
Because $C$ has order at least three in $\lambda$ and the pairing is adjoint to $\lambda\mapsto-\lambda$, both factors $W$ on the right use only the residual $\eta$. Thus $D_0$ is pulled back from $k$, independently of the twist. Its class expression uses $C$ and the two residual cocycles, so it is a 3-cocycle over $k$ itself. Choose a global 2-cochain $b_0$ with differential $D_0$, possible by cohomological dimension at three. The class
$$
                      \mathcal B_\Pi=\mathcal F(W)-b_0            \tag{2}
$$
is the one used here, viewed in the Brauer group. All expressions use actual finite coefficient systems, so this construction can equally be made over the function field of $Q$ with the generic scalar twist. A change of the further divisions, preserving the first division, amounts to adding a coboundary of a vector in $\lambda T/\lambda^4$ to $W$. It has no effect on the class since $C$ kills that vector and is orthogonal to it. Indeed integration by parts in each cup with a coboundary then has zero error.

Away from the branch every term comes from a finite étale system. At the henselian valuation of each generic branch curve pass to the cubic chart, where the abelian scheme has good reduction and the Fano point specializes to the corresponding line. The specialized value of $f$ is zero. Thus the covering of divisions has a unique point over the origin on the special fibre. This lift of the zero division is equivariant by uniqueness under the whole decomposition group, even allowing the deck scalar. Hence $W=du$ there, for some lift of the difference of the two line origins with sign determined by the convention above. Its reduction modulo $\lambda$ is defined by the choice of line difference over the residue field. Now $\Pi W=d(\Pi u)-C\cup u$, or more directly
$$
 E_9(du\cup\Pi W)=d E_9(u\cup\Pi W)-E_9(u\cup C\cup W).
$$
The last term only uses residual $u,\eta$ and the untwisted data, so has no deck-inertia dependence. The resulting 2-cocycle after subtracting $b_0$ comes by inflation from the residue field. This proves lack of residue, whence (2) is unramified on $Q$. Its pushforward to $X_{\rm surf}$ is unramified as in fano-brauer §4.


## 2. Arithmetic comparison

Let $X$ now denote the cocycle of fano-secondary, a global $\lambda^2$-Kummer-local lift of $\eta$ on the twist over $k'$. Assume also that $PX$ belongs to the same ordinary $3$-Selmer group. Suppose local points of the blown-up Fano surface at the protected places have been arranged over the full quadratic fibre of the original adelic points as in fano-brauer §4. At such a place require the following *pointed* condition: $W_v\bmod\lambda^2$ agrees with $X_v$ after a change by $d(\lambda t_v)$, with $t_v$ in the appropriate coefficient module. The reason for this precision is to permit a different higher division while preserving the first division specified by the line.

Take any global cochain lift $\widetilde X$ to $T/\lambda^4$, using a zero-preserving section of the finite quotient. Put
$$
                    d\widetilde X=-3K,\qquad
                  K\in Z^2(k',T/\lambda^2).
$$
At the protected places choose $W_v$ as above, now literally lifting $X_v$, and put
$$
                    W_v=\widetilde X+3\ell_v .
$$
Thus $d\ell_v=K_v$. The local $W_v$ are actual Kummer lifts to the 9-torsion. At other places we use the same convention for an arbitrary suitable Kummer lift $W_v$ of $X_v$; see §3. The local data $(K,\ell_v)$ are the standard relative obstruction to lifting $X$ through multiplication by three, up to the harmless sign in $\lambda^2=-3$.

Set $A=PX$. The direct cochain computation is
$$
\begin{split}
 d(\mathcal F(\widetilde X)-b_0)
   &=-\tfrac12\{E_3(K\cup A)-E_3(A\cup K)\},\\
 \mathcal F(W_v)-\mathcal F(\widetilde X)_v
   &=\tfrac12\{ E_3(\ell_v\cup A)+E_3(A\cup\ell_v)\}.
\end{split}                                                     \tag{3}
$$
The only term involving a commutator with $\Pi$ is $D_0$ in the first line. It is identical for $\widetilde X$ and the tautological $W$ since they have the same reduction. In the second line products of two corrections disappear modulo nine. All other terms involving $\Pi$ there only require self-adjointness and equivariance of $P$ on the 3-torsion.

It follows that the sum of invariants of $\mathcal F(W_v)-b_0$ is the relative cup invariant for the symmetrization in (3). This is just the ordinary pairing of $(K,\ell_v)$ with $A$ up to one common sign. Indeed the two orders of cup are equal after the displayed signs, by graded commutativity with compact support and skew-symmetry of $E_3$. In the second order the relative trivialization of $A\cup K$ is $-A\cup\ell_v$, explaining the plus sign in the local line. Since $A$ is Selmer, the invariant equals the Cassels–Tate pairing of the images of $X,PX$ for the principal polarization on $J_t^\chi$.

On the other hand the invariant sum is zero. At the protected places these are exactly the evaluations of (2) over both tangent directions. Their sum equals the pushforward Brauer evaluation at the original adelic points. Further disjoint extensions retaining the data multiply the sum by their degrees. At other places the contributions are zero as checked below. The finite list of all possible maps modulo $\lambda^4$ and chosen primitives is fixed before selecting the old data, so the relevant integral models and Brauer evaluations can be included in the finite protection. This proves vanishing of $\operatorname{CT}(X,PX)$ under the stated hypotheses.

## 3. Fresh local terms

Assume the old set includes all places of bad reduction of the original lattice, places above 3, ramification of the line field, ramification of $b_0$, and all places needed for the original adelic choice and the pushforwards. At all further good primes where the parameter is unramified modulo cubes the Kummer class $X$ is unramified, and we may take a Kummer lift $W_v$ also unramified. The residual projection is the literal $\eta$. Thus $\mathcal F(W_v)-b_0$ is unramified, of invariant zero.

Suppose every new ramified support prime sees trivial action on the lines. This holds in the $C_9$ case under the permitted-prime condition. The local Kummer group of $J_t^\chi[3]$ comes entirely from rational three-primary torsion because the residue characteristic is not three. All this torsion is in the $\lambda$-kernel by scalar inertia. The *given* Kummer class $X$ has trivial reduction on local cohomology, forcing this torsion point to be divisible by $\lambda$ **locally**. As the three-primary torsion has exponent $\lambda$, that point must be zero. Consequently $X_v=du$ in the module $T/\lambda^2$ and we can take $W_v=d\widetilde u$ lifting this coboundary, again reducing literally to $\eta=0$. By the same integration by parts as in §1 the only nonexact term of $\mathcal F(W_v)$ uses $W_v\bmod\lambda=0$. The correction $b_0$ is an unramified cocycle here. This proves the claim irrespective of the Frobenius action on the cyclotomic sign.


## 4. Obtaining the pointed lift for $C_9$

The following argument works over an independent-sign field $k'$ retaining $S=C_9$ as the actual line group. Start with the permitted initial twist and its local tangent points as above. Include a split prime of scalar ramification $p_0$ as in fano-interpolation if needed. At the originally protected places solve the first lifting problem for $\eta$ with prescribed $W_v\bmod\lambda^2$ **modulo coboundaries in the kernel layer** $M\chi$. At every other site use the ordinary residual Kummer freedom. Here is the precise formulation.

Lift $\eta$ arbitrarily as a global continuous cochain to $T/\lambda^2$, unramified off a finite set. Its defect lies in $M\chi$. At each place take the defect's trivialization by the difference from a local Kummer lift with the same residual cocycle. Such a lift exists since $\eta$ is locally Kummer and the local Kummer groups map onto one another. If necessary match representatives by a lifted coboundary. At the originally protected places take the specified geometric lift and allow only changes by kernel coboundaries. Elsewhere allow the full ordinary residual $\lambda$-Kummer freedom in $H^1(M\chi)$: this is exactly the difference space by the preimage argument in fano-secondary §1. At good unramified places make unramified choices. The global obstruction modulo this freedom is dual by Poitou–Tate to the positive residual Selmer group with the local tests **unrestricted** at the originally protected places and ordinary elsewhere. In particular at $p_0$ use ordinary freedom unless it was already a protected place with a fixed local target.

Shrink this relaxed positive Selmer to $\langle\eta\rangle$ using new inert primes with trivial line action as in fano-independent §3. Indeed any class not inflated from $S$ is detected on the kernel of sign and lines. Multiply a detecting element there by an order-two lift of the independent sign, which reads zero on the class. The resulting negative-sign Frobenius with trivial line action detects the class at a prime outside the current protected set. Pair the Frobenius and its inverse in the compositum with a large old ray field to realize the twist locally cubic at every previously used place. The ordinary positive local condition there becomes zero, with all other conditions unchanged. Iteration leaves only inflations, a one-dimensional space generated by the retained $\eta$. The retained condition at all new primes follows from the vanishing of the residual cocycle there. No compatibility of the higher global lift has been assumed in these steps.

The remaining relative test against $\eta$ is exactly the ordinary primary Cassels–Tate self-pairing since $\eta$ is ordinarily Selmer, so it vanishes by alternation. This proves existence of the required pointed lift $X$. For this last statement the prescribed $W_v$ at the protected places are genuine Kummer lifts, not arbitrary local cocycles. If an auxiliary twist is a local cube, transport both the local target and the local torsor point via the chosen scaling; the residual action of such a scaling on $M$ is trivial.

Finally the actual affine changes of the split-prime construction in fano-secondary §3 preserve these pointed conditions. In fact locally $b=dr$ there, and the new affine representation is conjugation by $1+\lambda L(r)$ in the two-layer module. Its upper left change is precisely the chosen scalar transport, and the upper right discrepancy is a kernel coboundary. Thus **every** resulting twist and lift obeys the same comparison. In particular if $Y_1$ in fano-secondary consists of $P$ admitting equivariant lifts modulo $\lambda^3$ as above, the required vanishing on $Y_1$ holds on every such twist.

## 5. Scope

This proves an annihilation criterion for the exceptional secondary tests. A residual self-adjoint map commuting through $\lambda^2$ need not a priori commute through $\lambda^3$. The preceding argument does not alone bound the exponent of the primary component of the final Tate–Shafarevich group.

