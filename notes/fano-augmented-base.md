# The initial affine construction with every pure higher observable

22 December 2026. This is a proposed proof for the base of the induction in fano-quadratic-tower, read after fano-universal-jet §§7–10. In this construction **no ninth-power changes are needed**, since the first extra equations use only a linear change on the affine coordinates.

## 1. A linear prism

Use the notation $V,D,B_0,U,W$ from those notes, so that $D=V\chi$ has columns $(1,w_l)$ and $U$ describes changes to a scalar and the next layer of a lift. To avoid confusion with the form in §7 of fano-quadratic-tower use $\mathcal X$ for the old fixed solution of $d B_0=C$ as a scalar twist with two-layer cocycle, no Kummer conditions. Given a fixed integer $N$ consider all scalar-invariant alternating forms $\mathbb B$ on $T$ to $\mathscr M$ of level $\le N+2$ whose $\mathbb C=d\mathbb B$ has level at most two. We seek not only a two-layer global solution but vanishing for all
$$
              F^\circ(W)=\tfrac12 \mathbb B_0(W_{01},W_{12}),\qquad
              D^\circ(X)=\tfrac12 \mathbb C_{01}(X_{12},X_{23})
$$
in the sense of (4) of fano-quadratic-tower. Here $X=\mathcal X+_{\rm aff} U$ is the new solution and $W$ the designated local lift to all needed layers, with changes of frame permitted. All forms and required primitives of bounded cochains may be taken in advance over the original ground field by disjointness. Specifically, fix the finite Galois matrix data through precision $N+2$ and include it in the disjointness requirement for the direction extension, so the groups of such forms do not change.


As in fano-scalar-inflated §2 use vertices $(g,r)$ of the semidirect product $D\rtimes G_k$. An edge from $(g,r)$ to $(h,s)$ has affine action on $T/\lambda^2$ equal to the old affine action at $g^{-1}h$ multiplied on the left by the scalar and last-column correction represented by $g^{-1}(s-r)$ (upper-left first digit the first coordinate, upper-right first digit the negative second coordinate). The action is a representation by the affine multiplication rule. The homogeneous $3$-cocycle
$$
                 Z=D^\circ(X)-D^\circ(\mathcal X)
$$
is linear in the $r$'s, invariant by simultaneous translation. Indeed any change in a transport or an input has order at least one in $\lambda$, and $\mathbb C$ has level two. In particular it depends only on the residual data, on the leading coefficient of $\mathbb C$ and on these translations. Use $H$ for the prism homotopy from projection to $(g,0)$ to the identity, and $\Sigma$ for evaluation of a linear homogeneous cochain on a common $r$-input in all slots. Then
$$
 E=\Sigma HZ\in Z^2(k,D^*),\qquad
 J=HZ-E_{012}(r_2),\qquad
 Z=dJ+E\cup U.                                                       \tag{1}
$$
Indeed $\partial HZ=Z$, $\Sigma$ commutes with the differential, $\Sigma Z=0$, and the last-vertex evaluation has differential $E_{012}(r_3-r_2)$. Subtraction makes $J$ invariant by translations. Both $E$ and $J$ can be taken linear in the leading coefficient of $\mathbb C$. On the line-and-sign field $L$ the residual mark vanishes, so $Z$ is zero identically there even with arbitrary translation inputs. Hence $E$ and $J$ vanish there. They also vanish on all groups where $\mathbb C$ vanishes.


Choose a global primitive $d a_{\mathbb B}=D^\circ(\mathcal X)$ over $k$. The unshifted relative local value may now be replaced by
$$
          \Gamma(W)=F^\circ(W)-J(U)-a_{\mathbb B},
                \qquad \partial\Gamma=E\cup U .                   \tag{2}
$$
Here and below the expressions are additive in $\mathbb B$ with the indicated choice of primitives. Additive lifts need not be made to cochains over the base: any difference of global primitives is a global class, whose local sum is zero. All primitive choices can be made before the finite choice of the direction extension.

For the dependence on a change of frame, use the profinite group of triples $(g,\sigma^i,w)$ with $w\in T/\lambda^{N+2}$ reducing to $\eta(g)$, with the affine product. It maps to $D\rtimes G_k$ by the change of the two-layer action from $\mathcal X$. Equation (2) holds as an identity there. Changing the choice of divisions or scalar acts by conjugation in the kernel. If $U$ changes to $U+d r$ by such a conjugation, the value of $\Gamma$ changes by $E\cup r$ modulo a coboundary. In fact the prism between the two homomorphisms projects to the constant prism on $G_k$ and the vertical edge gives $r$. Applied to $E\cup U$ the only surviving term has that edge in the $U$ slot, as $E$ is normalized and unchanged. One can lift any change of frame by $r\in D$ to this kernel. In particular changes visible only on the higher layers, with $r=0$, do not affect the local value.


## 2. Exact tests and choice of the first supports

When $E=d e$ on the base field, (2) gives the $2$-cocycle
$$
             \mathcal J_{\mathbb B,e}=\Gamma(W)-e\cup U
$$
on the group of triples itself. Consequently it is a Brauer evaluation on the open tangent cover $Q$ independent of frames. Away from its 27 branch lines this follows from the étale system of the deck and division choices. At a line $l$, let $H_l$ be its arithmetic stabilizer. Restrict to the local division section $W=(1-R)\widetilde w_l$ over $\mu_3\rtimes H_l$, with arbitrary fixed lift of the centre. The class is a sum of a base class and a term given by an ordinary $\mathbf Z/3$ character of $H_l$ cupped with the scalar. Indeed split off the inflated class using the zero-scalar section. Restriction to $\mu_3$ vanishes since $H^2(\mu_3,\mathscr M)=0$. The remaining edge map injects to $H^1(H_l,\operatorname{Hom}(\mu_3,\mathscr M))$, and the cup provides its section. This character is the residue on $Q$ up to the common choice of sign, by the specialization of the tautological cover to the line. It is also the invariant read at an otherwise unramified good support of scalar valuation one, since the base class is unramified there. The same statements apply to arbitrary sums with the linear and alternating classes of fano-universal-jet §8.

The residue is independent of the lift of the centre. Conjugate by its difference in $\lambda T$ to change between such choices, which acts trivially on cohomology. For a sum having all these residues zero, corestrict to the original cubic surface and apply its Brauer--Manin adelic input on both tangent directions. Thus the original invariant sum is zero.


Fix over $k$ the finite fields of all original data, classes $B_0$ and all primitives of those $E$ which are globally exact. Choose the quadratic direction extension $K$ disjoint from a finite normal extension containing them. No $E$ becomes exact on $K$ unless already exact, by restriction-corestriction and odd coefficients. For an arbitrary sum of an exact test with a linear and quadratic class, simultaneous vanishing of all residue characters forces the linear character to factor through the fixed quotient, using the spanning columns as in fano-universal-jet §8. Thus all simultaneous annihilators over the direction extension still descend. This works also with the finite abelian group of forms of bounded level rather than just a vector space: the invariant sums of exact tests have exponent dividing three (take three times, all residues vanish and apply descent). There is no issue with choices of primitives if one works modulo global base terms with the fixed field large enough to include all relations among these finitely many choices.

Now take the first support $Q_0$ exactly as in fano-universal-jet §9, using the additional residue characters of the exact tests in that same linear system. Include sufficient integral models and fields in the choice of old sets so all the nontrivial original contributions were prescribed by the tangent directions. Choose geometric local lifts at $S$ with those directions, and at $Q_0$ with the prescribed line centres and an arbitrary local scalar of the required valuation. All exact tests vanish by construction. Use Poitou--Tate for $U^0$ with prescribed old classes and the prescribed residues at $Q_0$, ignoring the extra tests (which have already entered in selecting the first support).


## 3. Adjustment by compact classes

For each test (even with $E$ nonexact), make the following provisional evaluation on $U^0$. Let $S$ denote the old set over $K$, enlarged as needed for the linear constructions. Choose cochains unramified outside $S$. At additional old good places the assigned class may be any unramified one with a compatible unramified lift, since the exact evaluations are then zero. At $w\in S$ choose $r_w$ with $U^0=U_w+d r_w$ locally. Use local value $\Gamma(W_w)+E\cup r_w$ as in §1. At $q\in Q_0$ the actual difference $U^0-U_q$ is an unramified cocycle, since the residues agree literally. Use $\Gamma(W_q)$ plus an unramified primitive of $E\cup(U^0-U_q)$. Subtract a global primitive $P$ of $E\cup U^0$ and sum the invariants. This gives $\mathcal I^0_{\mathbb B}$ independent of primitive choices made with the indicated ramification. Indeed a global difference of primitives sums to zero and a difference of unramified local primitives has zero invariant. For exact $E$ the result is exactly the prescribed zero sum, by taking $P=e\cup U^0$. This also shows the evaluation factors through the finite span of the classes of $E$ in $H^2(G_{K,S},D^*)$, since all absolute relations of the original data have already been included before choosing $S$.

Now change $(U^0,(r_w))$ by any compact cocycle $(T,(t_w))$ with $T$ unramified outside $S$ and $T=d t_w$ on $S$. The change in $\mathcal I^0$ is exactly the compact-support duality pairing with $E$: its terms are $E\cup t_w$ at $S$, the unramified trivializations at $Q_0$, and a primitive of $E\cup T$. This is perfect on $H^2(G_{K,S},D^*)$. Hence choose the change to kill all provisional evaluations at once.


## 4. Last corrections

Use the split sites of fano-universal-jet §§9–10 to repair the unramified deficits at $Q_0$, with the new $U^0$. In particular the Frobenius at these sites is trivial on the entire *original* finite data since it can be chosen equal to an inertia over $Q_0$ on that data and the old scalar characters. At the newly added sites one has locally $E=J=\mathbb C=0$ as cochains, $a_{\mathbb B}$ unramified and the geometric line-section lift a coboundary. Thus its $\Gamma$ has zero invariant by integration by parts. At the first support, corrections to the local comparisons which are unramified have zero extra contribution relative to the provisional evaluation. They can be chosen as frame changes when the old and corrected classes are cohomologous. At $S$ retain the compact frame adjustments of §3 with the further coboundaries arising from corestriction.

It remains to check that an induced additional correction $T=\operatorname{cor}_{L/K}(b r_l)$ (with $L$ now composited with $K$) has zero pairing contribution. Here $b$ is the designated scalar source upstairs. Use an induced module with distinguished input sent to $r_l$ and denote by $E'$ the dual image of $E$. Since $E$ as cochain restricts to zero on the splitting kernel, $E'$ has a primitive factoring through the *original finite quotient*: restriction and projection to the distinguished component is already zero there, so apply Shapiro on that finite quotient. Take such a normalized primitive $e'$ and the actual induced cocycle $b'$ representing the Shapiro inverse of $b$. Then $e'\cup b'$ is the required global primitive of $E\cup T$. It contributes exactly the comparison coboundary at $S$ because $b'$ is locally a coboundary there; use its actual primitive when choosing the frames. At $Q_0$ it is unramified and at the new sites $e'=0$. Thus the entire contribution is zero. No division by a splitting degree occurs.

