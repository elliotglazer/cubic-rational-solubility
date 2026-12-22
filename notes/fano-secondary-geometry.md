
# Universal secondary cocycle on the tangent-direction surface

Note, 21 December 2026. This supplies the geometric descent requested for fano-secondary. It applies to any 3-primary precision in the stated congruence range, and does not use the freeness of the action on the 27 lines. The actual identification with exceptional Cassels–Tate entries is a separate arithmetic comparison.

## 1. Torsion and hypothesis

Let $k$ be a number field. Use $X$, $W_t$, $U_t$, $\widehat U_t$, $Q$ and $p_t,q$ of fano-brauer §1. Let $\omega_0$ be the Albanese image in $Y_t=\operatorname{Alb}^1(U_t)$ of the same marked geometric line on $X$ for every $t$. Thus
$$
                  g\omega_0-\omega_0=\eta(g)\in M=J_t[\lambda].
$$
All differences of line points lie in $M$, with the same classes under scalar twisting since the deck action fixes these points.

Fix $r\ge1$, $s=2r-1$, and put $D_t=J_t^\chi[3^r]$. The map $\pi=\lambda^s:D_t\to M$ is equivariant and surjective with kernel $\lambda D_t$. In this formula an odd power of the uniformizer switches the signs. The choices agree with the CM lattice convention $T=\chi T_3(J)$ in fano-secondary. Write $e$ additively for the level $3^r$ alternating Weil pairing induced by the principal polarization, with values in $\mu_{3^r}$. In particular
$$
         e(\lambda D_t,\lambda^s D_t)=0,\qquad
         e(D_t,\lambda^s D_t)\subset\mu_3,
$$
since the adjoint of $\lambda$ is $-\lambda$ and $\lambda^{2r}$ kills $D_t$.

Use an $\mathcal O$-linear endomorphism $P$ of $D_1$, transported to the twists by any geometric choice of scalar identification. It is enough that
$$
              (\partial P)(g):=gPg^{-1}-P \ \in\
                     \lambda^s\operatorname{End}_{\mathcal O}(D_1)
                           \quad(g\in G_k).                             \tag{1}
$$
For the intended secondary application $s=3$, and $P$ may be taken self-adjoint; self-adjointness is not needed for descent. The action on $\operatorname{End}_{\mathcal O}$ is well defined under semilinear Galois action. Transport is independent of the scalar choice, and $\partial P$ is unchanged on twists since the deck scalars commute with every $\mathcal O$-linear map. In particular $\partial P$ kills $\lambda D_t$ and takes values in maps from $M$ to $\lambda^s D_t$. The action on each of these two end modules, and the pairing between them induced by $e$, are independent of $t$. These statements also hold for a scalar twist over a function field of $k$.

## 2. A cocycle and its independence of choices

Over any extension $K/k$, take a point $y\in Y_t(K)$ for some $t\in K^\times$. For example use the Albanese image of a line of $W_t$. Choose $w\in J_t^\chi(\bar K)$ such that
$$
                         \lambda^s w=\omega_0-y ,
                    \qquad m(g)=gw-w .
$$
Then $m$ is a 1-cocycle with values in $D_t$ and $\pi m=\eta$ **literally**. Its product with $\lambda^s$ is the prescribed differential, so the asserted torsion follows since $\eta$ takes values in $J_t[\lambda]$. Equivalently one can divide $\lambda(\omega_0-y)$ by $(-3)^r$ and then impose the stated residual normalization.

Use the additive inhomogeneous differential and equivariant cup products. Put
$$
                      F(m)=\tfrac12 e(m\cup Pm).
$$
It satisfies
$$
         \partial F(m)=-\tfrac12 e\big(m\cup((\partial P)\cup m)\big)
                       =\operatorname{res}_{K/k}\Gamma .                 \tag{2}
$$
Here the second equality follows from (1) and the two annihilations just noted: the outer occurrence of $m$ is needed only modulo $\lambda$, the inner occurrence only after projection by $\pi$. Both are $\eta$. Thus $\Gamma$ is a fixed $\mu_3$-valued 3-cocycle over $k$. One may also define it directly by contracting $\eta\cup((\partial P)\cup\eta)$ via the constant coefficient modules, so no argument by restriction for the cocycle identity is needed. Fix a continuous 2-cochain $C$ of $G_k$ with $\partial C=\Gamma$; this uses $\mathrm{cd}_3(k)=2$. Take normalized cochains throughout.

Then
$$
              \Theta(y)=\big[F(m)-\operatorname{res}_{K/k}C\big]
                  \in H^2(K,\mu_{3^r})=\mathrm{Br}(K)[3^r]              \tag{3}
$$
is well defined. Indeed a change of $w$ changes $m$ to $m+\partial t_0$ with $t_0\in\lambda D_t$. On that submodule $P$ is equivariant. The difference of $F$ is precisely the differential of
$$
 \tfrac12\left\{e(t_0\cup Pm)-e(m\cup P t_0)
                              +e(t_0\cup P\partial t_0)\right\}.
$$
In the first term $e(t_0\cup\partial(Pm))=0$ by (1). Changing the initial primitive $C$ changes (3) by a constant Brauer class. All constructions are functorial for scalar identifications which carry one Fano point to another and keep the 27 lines fixed, including deck transformations after passing to a field where such a chosen transformation is defined.

## 3. Direct descent without a stack

Take $K=k(Q)$ on the generic tangent-direction surface. A general direction is a pair $(x,\ell)$ with the restriction of the cubic $F_X$ to $\ell$ equal to a nonzero scalar times the cube of a linear form vanishing at $x$. Choose a primitive generator $w_1$ modulo $x$ of the vector plane of $\ell$, and write $t=F_X(w_1)$. Lift $\ell$ to the line of $W_t$ spanned by $(x,0)$ and $(w_1,1)$. This gives $y$ as above. Adding a point vector to $w_1$ or scaling it changes nothing in (3): the former leaves the line and $t$ unchanged, the latter identifies the lines and twists by a rational scaling of the last coordinate. Thus (3) defines **one class on the function field of $Q$**, written $\Theta_Q$. On pulling back to $\widehat U_t$ for any fixed $t$, at a generic point one can use the line generator with last coordinate 1, proving exact agreement with (3) there. This argument avoids any descent assumption about the invariant part of geometric Brauer groups.

On the open away from the 27 branch curves $D_L$, the same construction may be made étale locally with a nowhere vanishing regular parameter $t$ by trivializing the generator line. The scalar twist is then unramified. The point extends and the geometric division choices are finite étale after adjoining the constant line field. All coefficient data and cochains can therefore be computed on a common finite étale refinement, proving unramifiedness there and showing that specialization gives (3). Alternatively use each henselian local ring, on which abelian points and all divisions have unramified choices. Finite constant cochain data are unramified at all valuations trivial on $k$.

## 4. The branch valuations

At the generic point of a branch curve $D_L$ work over the henselian discrete valuation field $K$ of $Q$. The reduction of the projected line is the geometric line $L$ defined over the residue field, so it lifts uniquely to a constant line over $K$ by finite étaleness of the line scheme. Its Albanese image $\omega_L$ is $K$-rational. After adjoining a cube root of the parameter to identify the twists, the universal line reduces to this same line, as follows from its two spanning vectors: the last coordinate on the second vector in the untwisted model is $t^{1/3}$ and $t$ has positive valuation. Hence $\omega_L-y$ lies in the formal neighborhood of zero. Its division by $\lambda^s$ there exists uniquely by étaleness and Hensel's lemma in residue characteristic zero, and is equivariant for the twisted action by uniqueness. Consequently it contributes zero to $m$.

We may therefore calculate $m$ using a lift $v_L\in D_t$ of the constant residual vector $m_L=\omega_0-\omega_L\in M$. Indeed $\pi v_L=m_L$, and
$$
                        m=\partial v_L .
$$
By the cup derivative rule,
$$
 F(\partial v_L)=
 \tfrac12\partial e(v_L\cup Pm)
                       -\tfrac12 e(v_L\cup((\partial P)\cup m)).       \tag{4}
$$
The last cochain uses only $m_L,\partial P,\eta$ in the constant modules of §1. In particular it is unramified, even though neither $D_t$ nor $v_L$ need be unramified. Subtracting the constant correction $C$ gives an unramified representative of (3). This proves unramifiedness along every branch curve, with no auxiliary assumption on its line stabilizer.

By [Colliot-Thélène–Skorobogatov, Theorem 3.7.2 and Corollary 3.7.3](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf#page=94), $\Theta_Q$ extends uniquely to $\mathrm{Br}(Q)[3^r]$. The smoothness and the list of branch divisors used here were proved in fano-brauer §1. Points on exceptional loci of $Q\to X$ do not require a further residue calculation.

## 5. Consequence for tangent pairs

The corestriction under $q:Q\to X$ gives a class in $\mathrm{Br}(X)$ by the compatibility of residues with the field norm and purity (or using properness of $Q$ to test all geometric valuations). On the finite étale locus evaluation at $x$ is the sum of the corestrictions of (3) for the two tangent directions, including the quadratic nonsplit case. One may apply this also with any necessary fixed field extension followed by corestriction. For a Brauer–Manin family on $X$, the protected local sums for those two directions therefore vanish once a sufficiently large finite set has been protected.

At a new good local place away from three with a rational line $L$ and all constant data unramified, one may take exactly $y=\omega_L$ for any scalar twist. Then (4) shows directly that (3) is unramified and hence zero locally. This argument does not require the local twist itself to be unramified. At good unramified places one may instead use any integral Fano point and obtain unramified division data. Thus the normalized total of the local (3)-values in the tangent-pair construction is zero provided all local witnesses really are the prescribed lines or the chosen tangent points there. The identification of this total with a secondary obstruction, and the existence of global lifts agreeing with all required local witnesses modulo the stipulated precision, are arithmetic requirements not implied by the geometric descent.
