# A Brauer correction for a symmetric second digit

Proof for audit, 21 December 2026. This continues **fano-middle-interpolation.md** §9. Neither this nor its companion proves irreducibility of the middle algebra for every surface.

## 1. Goal

Use the hypotheses of the companion for $V\times\langle\chi\rangle$, retaining its middle generation hypothesis, with
$$
         b=B a,\qquad B=B^t .
$$
The transpose is in the three coordinate axes, with equal norms. We shall obtain a zero marked row on the invisible test space left by the commutator method. In particular when $B$ is **not diagonal** the rational-point conclusion of the companion follows. For diagonal $B$ this note addresses the row but does not supply the missing hyperbolic partners. We take finiteness of the relevant three-primary Tate–Shafarevich groups as in the companion.

Use $k$ here for the base before the disjoint quadratic extension $k'/k$ of the initial twist construction. We write $K=k(\mu_3)$, $K'=k'K$. The joint rotation and sign quotient has order $54$. The calculations with the residual neighbor split take place over $K$ or $K'$, respectively. Restriction to $K'$ multiplies the Cassels–Tate pairing over $k'$ by two and is injective on three-torsion. Over the original field the rotation vectors $a$ have trivial coefficients, whereas the scalar characters of the $u,v$ entries have sign coefficients. The set of simultaneous old data in **fano-ambient.md** §5 may be enlarged with any fixed finite set of constant fields, cochains and algebras used below.

Use the notation of the companion. Choose the normalizations
$$
 \beta(e_i,e_j)=\delta_{ij},\qquad \beta(h,z)=1,\qquad
                    \beta(u,v)=-1 .
$$
Thus the original rotation acts by
$$
  (l,x,s)\longmapsto
       (l,\ x-l a,\ s+a^t x-l\,a^t a/2)
$$
on the $h,E,z$ coordinates. Take $N=\operatorname{diag}(-1,1,0)$ and the original marked cocycle
$$
                    \eta=(0,N a,a^t N a/2).
$$
It is the line-difference cocycle in the internal coordinates, or equivalently one can correct the chosen line representative by a fixed residual vector to have this exact representative.

Over $K'$ consider a neighbor Selmer cocycle in the desired direction and one of the potentially immovable tests:
$$
     x=(N a, d,0),\qquad y=(X a,r,q d),\qquad
               X=D-q B N ,
         \tag{1}
$$
with entries ordered $E,u,v$. Here $q\in\mathbf F_3$ and $D$ is diagonal. These are precisely the possible remaining tests. In fact if the $v$ character of $y$ is a multiple $q d$, the inert axial conditions (14) of the companion force (1), and $N X$ is symmetric. The multiple case includes $q=0$. The plan is to choose $d$ using the actual tangent-direction points, while the unknown character $r$ of a test must disappear from the calculation.

## 2. Two constant cochains from the neighbor

Use the neighbor basis for $T'=T_3(J')\otimes\chi$ from **fano-neighbour.md**. On $G_K$ let $f$ be its first digit for the initial model, written with columns
$$
  f u=-a+c u,\qquad f v=B a+c v+\theta u,\qquad
  f e=A e-(B a)^t e\,u+a^t e\,v .
                                                              \tag{2}
$$
A scalar twist with character $t$ adds $t$ times the identity, so $A=A_1+t\,1$, $c=c_1+t$. Here and below the notation $t$ inside cochain expressions denotes the character, in the normalization $\sigma^{-1}=1+\lambda+\lambda^2/2\bmod\lambda^3$. We also use (2) for the twisted model with these entries.

Write $g=1+\lambda f_g+\lambda^2 J_g$ modulo $\lambda^3$, using integral rational lifts of the entries of $f_g$. The second digit $J_g$ is independent of those lifts. There is a character
$$
       \xi(g)=(J_g)_{uu}-\tfrac12\big(c_g^2+a_g^t B a_g\big) .
                                                               \tag{3}
$$
Indeed $(f_g f_h)_{uu}=c_gc_h+a_g^t B^t a_h$, which is symmetric. This proves additivity, and scalar twisting leaves (3) unchanged. The character extends from $G_K$ to $G_k$. Here are details of invariance under the negative sign. In the neighbor coordinates conjugate by any lift of this sign with zero rotation. In the semilinear expression for the lift, its residual matrix is $R=\operatorname{diag}(1_E,-1_U)$. The first digit of the conjugate is $-R f_g R^{-1}$. The second digit is $R J_g R^{-1}$ plus a commutator of $-R f_g R^{-1}$ with a fixed first-digit matrix. In its $u,u$ entry that commutator is linear in $a_g,Ba_g$. Indeed the $v,u$ entry of the fixed first-digit matrix might contribute against $\theta_g$, but that entry is zero: the $u$ column projected to $v$ is zero in the first digit for all signs, as follows from $u=\lambda h$, $v=\lambda^{-1}z$ and integrality of the $h$ column in the original lattice. Consequently the change of (3) is in the span of the $a_i$, which is a trivial module of the sign group. Since the transformation is an involution on characters, the change must vanish. Extension now follows by averaging or by transfer. This proof of invariance works before any ramified parameter is selected.

Use inhomogeneous group cochains with differential $\partial$. Over $K$ all the residual coefficients split. Juxtaposition of cochains below denotes cup product, with row-column contraction where needed. For a symmetric matrix $S$ and any scalar character $d$ put
$$
 Q_S(g)=-a_g^t S a_g/2,\qquad Q[d](g)=-d_g^2/2,\qquad
                  P_{d,X}(g)=-d_g X a_g .
$$
Thus $\partial Q_S=a^t S a$, $\partial Q[d]=d d$,
$\partial P_{d,X}=d(Xa)+(Xa)d$ as cup identities. For each $D,q$ in (1) fix a constant continuous two-cochain $R_1$ with
$$
                   \partial R_1=(A_1(Na))^t(Xa) .
$$
The right side is the contracted triple cup. Such a primitive exists by the vanishing of degree three cohomology over the number field $K$. For the twisted model the corresponding primitive is
$$
                           R_0=R_1-t Q_{NX} .                   \tag{4}
$$
This works precisely because $NX$ is symmetric.

## 3. Local and universal comparison

On a tangent-direction point use the actual threefold line $L_{P,w}$ of **fano-ambient.md**. Its parameter is $t=F(w)$ in multiplicative notation. Use the fixed marked line $L_0$ and set
$$
                        Q=\operatorname{alb}(L_0-L_{P,w}).
$$
In particular $\partial Q=\eta$. If the marked cocycle is corrected by a residual coboundary, correct $Q$ by the same vector. Lift $Q$ to $Q_0$ under $\hat p:D^\vee\to J$. Then
$$
           \partial Q_0=(\eta,d u)
                   \quad\text{in }D^\vee[\lambda]=Z^\perp\oplus\chi u.
$$
Indeed the projection of this first kernel onto $J$ contains $Z^\perp$ and also the kernel of $\hat p$ lies in this first kernel. This construction supplies a scalar cohomology class $d$ with sign coefficients even before adjoining $\mu_3$. The projected neighbor point $\hat\nu Q_0$ gives the literal local Kummer representative $x$ in (1).

Divide $Q_0$ by $\lambda$ once in the geometric points of the covering variety and project the resulting point to the neighbor. The differential $n$ of that projected point is in $J'^\chi[3]$. Use the two-layer coordinates over $K$ to write
$$
                         n=x-\lambda P .
$$
With the conventions of (2), this yields
$$
  \partial P_E=A(Na)-a d,\qquad
  \partial P_u=c d-(Ba)^t(Na),\qquad P_v=Q_N .                \tag{5}
$$
The first two equations follow by cocycle multiplication. The last one is an **equality of cochains**, stronger than its differential. Indeed the division was chosen on $D^\vee$, whose lattice has basis $u,E,z$. The bottom coordinate of the original differential there is $a^tNa/2$. In the neighbor $z=\lambda v$, so this coordinate is exactly the $v$ coordinate of the second layer of $n$. The minus sign in $n=x-\lambda P$ proves (5).

The following cocycle uses only the data available at the tangent-direction point:
$$
 \mathcal B_{D,q}
   =R_0+Q_D d+a^t P_{d,X}+q c Q[d]-P_E^t(Xa)+q P_u d .       \tag{6}
$$
There is no $r$ in it. To check this, lift $x$ by putting zero in its upper layer, so its defect is $\partial P$. The cup of this defect with $y$ via $\beta$ has primitive
$$
                  R_0+Q_D d+a^t P_{d,X}+q c Q[d]-Q_N r .
$$
Indeed the terms $-a^t d(Xa)+q(Ba)^t(Na)d$ reduce to $a^t D a\, d+\partial(a^t P_{d,X})$, using $X+q B^tN=D$. The cubic term in $d$ is $-q c d d=\partial(q c Q[d])$. Subtracting $\beta(P\cup y)$ cancels $Q_N r$ by (5), leaving exactly (6). This proves the cocycle identity and, by the same finite-isogeny Cassels–Tate formula as in **fano-interpolation.md** §10, gives the local contribution whenever $x,y$ are the designated Selmer classes. The formula is also a cocycle over the direction function field without any specified $r$, by setting $r=0$ there.

The class is well-defined over the direction field. Indeed changing a final division by a residual vector does not change $n$ over $K$. Changing $Q_0$ by a constant $s u$ leaves $d$ fixed there and changes $P$ by $-s f u$. This changes (6) by a multiple of
$$
                     a^t(Xa)+q c d=\partial(Q_D+q P_u),
$$
using symmetry and (5). Rescaling $w$ and choosing a compatible cube root of the parameter identify the same data, while changing the cube root acts through a deck operator $1+\lambda j$ on two layers. This changes $P$ by a multiple of $x$, whose cup with $y$ is a coboundary because $NX$ is symmetric and the remaining product is $d d$ up to a scalar. Adding a multiple of the point vector to $w$ changes neither the parameter nor the line. The resulting class, identified with its Brauer class using $\zeta$, evaluates by (6) on a common dense open: one may spread out the finite characters, the constant primitive cochains, and the finite division covers to that open and use a common finite Galois refinement there.

## 4. Residue of the universal cocycle

At a divisorial valuation over a codimension-one point of $X$, work over $K$. Normalize the direction integrally so its reduction is primitive modulo the point vector. If $F(w)$ is a unit there is no ramification: the family and finite division covers extend over the local ring, and all constant cochains are unramified. Otherwise the reduction gives a line $L_*$ on the surface, defined over the residue field. Pass to the henselian field; that fixed line lifts since the constant line scheme is étale. After adjoining the cube root the point $Q$ reduces to the constant residual point
$$
                         m=(l,m_E,m_z)=L_0-L_* .
$$
The formal-group difference has unique divisions reducing to zero for the isogenies being used, equivariantly for the twisted action. Thus one can calculate all the preceding cochains by using this constant $m$ and compatible lifts of it. The same calculation applies at good fresh local places with a fixed line, by using this $m$ directly as witness.

Over the decomposition group we have $(g-1)m=\eta(g)$, hence
$$
           (N+l\,1)a_g=0,\qquad m_E^t a_g=0 .                  \tag{7}
$$
Thus a nontrivial line action here is confined to a single axis with $l=-N_i$. In general each of the three values of $l$ is supplied by the lines on the corresponding axis: a nontrivial axial rotation fixes geometric lines, and (7) applied to its stabilizer forces that value. When the line action is trivial all three choices are available.

In the neighbor coordinates take $Q'$ represented by $\lambda^{-2}(l u+\lambda m_E)$ and its division by $\lambda^{-3}(l u+\lambda m_E)$. These are the projections of the indicated lifts of $m$ on $D^\vee$, since $z=\lambda v$. In particular
$$
                 d=l c,\qquad P_u(g)=-l(J_g)_{uu}+(Ba_g)^t m_E .
                                                               \tag{8}
$$
The second equality follows by expanding the division to the second digit. The choices of integral lifts of the coordinates cannot affect the digit in question.

Let $\tau$ be normalized tame inertia with $t(\tau)=\epsilon$. The case $\epsilon=0$ is unramified. Otherwise one may adjust a lift $g$ of a residue Galois element by inertia so $t(g)=0$. In this finite calculation inertia factors through the scalar order-three group, central over $K$, so the residue is the evaluation difference in orders $(\tau,g)$ and $(g,\tau)$, up to the uniform residue convention. We have
$$
 c(\tau)=\epsilon,\quad P_E(\tau)=-\epsilon m_E,\quad
                     P_u(\tau)=-l\epsilon^2/2.
$$
Use normalized constant cochains. With $a=a_g$, the terms $-tQ_{NX}$ and $Q_D d$ give $\epsilon a^t(NX+lD)a/2$ in this difference. The $P_{d,X}$ term contributes zero. The remaining terms give
$$
  q\epsilon\bigl(-l^2 c_g^2/2+l^2\epsilon c_g/2\bigr)
  +\epsilon m_E^t X a
  +q\epsilon\bigl(-l^2\epsilon c_g/2+l^2(J_g)_{uu}
                                  -l(Ba)^t m_E\bigr).
$$
By (7) and diagonality,
$$
 a^t(NX+l D)a=-q l^2 a^t B a,\qquad
              m_E^t X a=q l(Ba)^t m_E .
$$
Consequently **the entire residue is**
$$
                              q l^2\epsilon\,\xi(g).           \tag{9}
$$
Neither $D$ nor the individual choice of line within its orbit enters. At an inert prime of $k'$ the same formula after adjoining $\mu_3$ reads twice the value at Frobenius downstairs, since the extension there is unramified quadratic. At a split prime the sum over the two places likewise gives the same factor of two when the matching choices descend.

## 5. Globalizing the canonical $d$ with the scalar parameter

The following three cup classes over the direction field over $K$ have zero residues above every codimension-one point of $X$:
$$
                            (d+N_i t)\cup a_i,\quad i=1,2,3 .   \tag{10}
$$
At a line this follows immediately from (7)–(8); elsewhere the data are unramified. Push each class down to $X$ by the direction field norm and then from $K$ to $k$. Residue compatibility and purity show that these are Brauer classes on $X$. If the direction cover splits, use both components.

Choose the adelic family and disjoint quadratic extension $k'/k$ of **fano-ambient.md** §5. Include all fixed comparison classes and cochains from the outset and their bad places, and use both directions with equal multiplicity in the local assignments. Thus at the protected places of $k'$ we have not only the prescribed scalar values $t_w$ but also the local characters $d_w$ from §3. Corestriction on the finite étale locus computes the corresponding evaluation sums by specialization. In (10) the resulting sum over $K'$ is twice the local invariant sum over $k'$ because both $d_w,t_w$ are scalar Kummer characters downstairs and $a_i$ are constant positive characters. The Brauer–Manin assumption therefore gives
$$
                    \sum_w \operatorname{inv}_w
                           \big((d_w+N_i t_w)\cup a_i\big)=0
                    \quad\text{for all }i.                      \tag{11}
$$
Here and in the summations below we sum over the chosen protected set, taking it sufficiently large beforehand. The classes pushed down to $X$ have zero evaluation outside it. All choices can be made on the common dense open by local constancy and smoothness.

Use the elementary ray quotient $R$ of **fano-ambient.md** §5 over $k'$, with characters identified with the order-dividing-three characters unramified away from the protected set. Include the conductors of $a_i,\xi$. By the Kummer description, $d_w$ is also given by a scalar cube class.

At fresh auxiliary primes require negative sign, and ramify $t$ to valuation one. The following ray pairs for the two parameters $t,d$ are available, writing $a(s)$ for evaluation of the three characters on $s\in R$:
$$
         (s,l s),\qquad
 \begin{cases}
    a(s)=0 & \text{and } l\in\mathbf F_3\text{ arbitrary},\\
    a(s)\text{ supported on axis }i &\text{and } l=-N_i .
 \end{cases}                                                    \tag{12}
$$
Indeed $s$ already fixes the rotation values, and the negative sign can be chosen independently of this exponent-three quotient. Every desired occurrence can be realized at its own unused prime by Chebotarev. There $X$ has a fixed line with top coordinate $l$ as in §4. The restriction of the local sign character is determined by the tame value since the place is inert and away from three. Thus the prescribed valuation of $d$ in (12) makes the local character exactly that supplied by this line and (8).

The span of (12) contains the required two ray corrections. In fact the pairs for $a(s)=0$ span $\ker a\oplus\ker a$. Modulo that space the span is exactly the graph of $-N$ between two copies of V. Condition (11) is exactly membership in this graph. This constructs $t,d$ globally with the prescribed local classes, zero valuations modulo cubes away from the listed places and the indicated fresh assignments. The class $x$ of (1) is then Selmer by the actual local lifts and the unramified conditions at all other good places. We impose one more relation on this choice in the next section.

## 6. Making the fixed row zero

Make the primitive $R_1$ linear in $(D,q)$ by choosing it on a basis. The cocycle (6) is then linear in these parameters. The contribution of the $D$ part to the protected evaluation sum is always zero by (9) with $q=0$, followed by the same norm and Brauer–Manin argument as for (10). There are two possibilities for the remaining $q$ term.

**Case A.** If $\xi=\sum_j b_j a_j$ is a character of the rotation group, put $\xi_N=\sum_j b_j N_j^2 a_j$. By (7) and (9) the modified cocycle
$$
                       \mathcal B_{D,q}-q\,t\cup\xi_N
$$
has zero residues above every divisor of $X$. Push down as before. The sum of its protected evaluations is zero. At any fresh prime of (12) the contribution from (6) is also exactly that from the subtracted term by (9); all terms are unramified away from the protected and fresh places. The subtracted term is a single global cup class for the chosen $t$ and hence has zero total invariant. This proves the required zero total for (6).

**Case B.** If $\xi$ is independent of the $a_i$, choose $s\in R$ with $a(s)=0$, $\xi(s)\ne0$. The disjoint quadratic extension preserves this independence. Add three copies of (12) with this same $s$, using $l=0,1,-1$, respectively. These have zero effect on either of the two ray prescriptions, but change the total fresh evaluation of (6) over $K'$ by
$$
                      2q\,\xi(s)(0^2+1^2+(-1)^2) \ne 0
                         \quad(q\ne0)
$$
in the common residue convention. Thus we can cancel any prescribed value for the remaining $q$ coefficient without changing the local data at the protected places. Also include such a triple with nonzero $\xi(s)$ if no correction was needed, by using three triples. This ensures at least one protected ramified inert place with trivial line action and $\xi$-value nonzero after this initialization.

The calculated total is understood whenever a test $y$ of type (1) exists. All its dependence on the other scalar character $r$ was canceled in (6). At any unused good unramified place the local lift of $x$ may be taken unramified. To apply the cancellation of $r$ there, one can use the lift through the first kernel of $D^\vee$: $(\eta,d u)$ is unramified and the Kummer image at good reduction equals the unramified group. This gives (5) for the chosen cochains, with unramified local representatives. At the protected and fresh sites the same equality came from the actual chosen points. All cochain representatives can be taken literally after restriction to $K'$, since residual coboundaries vanish there. Thus the calculation does concern the Cassels–Tate value rather than just an obstruction constructed independently.

## 7. Maintaining the calculation

For clarity, make the remaining choices in **fano-middle-interpolation.md** in the following order.

* Use a split scalar base prime of trivial ray class, with trivial $\xi$, and choose $d$ unramified and locally zero there. Such a place can be imposed beforehand by prescribing trivial reading on $d$, with the new scalar locally cubic at protected sites and prescribing this prime's Frobenius on all the finite data. The top-zero line gives (8) with $l=0$.
* Perform the inert identity-line and axial tests of §2 of that note and keep the corresponding $S_Z,S_u^-$ and negative U conditions. For each actual inverse pair on the axis $i$ set the increment of $d$ to $-N_i$ times the scalar character of that pair's twisting parameter. At an identity-line pair take the increment zero. These prescriptions preserve the old local data exactly. At the new inert places they give the required line reading (8). Their net change to (9) is zero since the two Frobenius elements in the pair give opposite values of $\xi$ with the same $l$. The same rule applies to the extra pairs creating U-readings in the nonparallel-axis construction. Any single inert places for parity have prime-to-three Frobenius in the relevant data and can be assigned $l=0$. Keep one such inert identity place of top value zero as the gauge.
* In the split growth and observation steps of §3 there, require every actual prime to have $\xi=0$. Over $L$ this is automatic in Case A. In Case B, for a first-digit generator one may choose a defining evaluation in the kernel of $\xi$. Indeed on $G_L$ the first digits are of negative sign, since $a=b=0$ and all their remaining blocks are between equal signs. The same holds for all negative E-readings. For positive E-readings there is no further loss. A scalar coordinate of such a reading is a character of the base field. If a linear combination restricts over $L$ to a multiple of $\xi$, then it equals that multiple of $\xi$ plus a rotation character over the base. It must vanish at the selected ramified identity-line place with nonzero $\xi$ in Case B: by (7) of the companion both off-diagonal columns are zero there. Hence the multiple is zero. Thus restriction to the kernel of $\xi$ still suffices for all the required middle diagnostics. Choose the old types accordingly, with the gauge inertia of zero $\xi$ reading. All actual columns are then of this type by linearity. Include the constant characters among the old data before each selection.
* In the positive system the marked class continues with **only** a change in its $u$-component at the new sites. Its restrictions over $L$ are in $u$, and on this subspace the auxiliary matrices are invertible and preserve it, as in §9 of the companion. Its E projection $Na$ is fixed. At a new line-split site the local condition thus reads $d=l c$ for the scalar $l$ determined by its new inertia. The action on the lines there is trivial, so a line with that $l$ exists. All new contributions (9) are zero. The continued class keeps its earlier localizations; earlier choices of local lifts may be transported under the local cube identifications. For the purposes of (6) they give identical local contributions: one can choose the cube root at each old place compatibly over $K'$, and then all the characters and cochains in the formula there agree.

The marked class used here belongs to the gauge complement because its top-zero gauge reading is zero. We have proved that its primary row vanishes against every available test (1), including tests that appear only after growth. In (15) of the companion, when $B$ is symmetric the annihilator of mark-row variations is precisely these tests: an element of that annihilator has $e=q d$ and (14) gives $X=D-q BN$ by the three axes; conversely $N X$ is symmetric. Therefore set the entire hidden row to zero by the terminal commutators, and complete the rest of §9 of the companion whenever there is a nonparallel axis. This gives the asserted result for nondiagonal symmetric $B$.

The present certificate alone leaves the partner problem when $B$ is diagonal. Its residue calculation does not use existence of a nonparallel axis; that hypothesis is used at the final pairing-completion step.
