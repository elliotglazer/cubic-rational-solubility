# Negative pilot and a moving neighbor lift

Proof draft, 22 December 2026. This is for the sign case where the positive action is the rotation plane A and the negative involution acts by minus on its rotation parameters. I use fano-neighbor.md, fano-grid.md §3 including the local cochain conventions, and the **relative two-prime theorem** in fano-two-primes.md. The point of the method is to avoid the assumption that first Selmers on the original lattice are small. That assumption fails badly when line inertia occurs at many split primes.

The argument below is conditional on the explicit geometric and representation interface in §1, the two-prime theorem and finite primary Tate--Shafarevich groups. In particular §1 includes an independence hypothesis on a first digit. I give the exact leftover test in §8 if that digit is dependent.

## 1. Interface

Let \(k\) be a number field with \(\chi\ne1\), the quadratic character of \(k(\zeta_3)\). Use Tate lattices twisted by \(\chi\) as in fano-neighbor.md. Keep all of the signs or make disjoint prime-to-three base changes that keep them. The scalar twist in this note is the twist of the cyclic threefold. Work with

* \(T\) for \(J\), the Fano Albanese, \(z\subset M=T/\lambda T\) a fixed additive isotropic line,
* \(T'\) for the principal neighbor at \(z\), \(T_0=T\cap T'\) for \(D^\vee\), and \(T_1=T+T'\) for \(D\). The quotients \(T'/T_0,T/T_0\) both have length one. In particular \(\hat v:D^\vee\to J'\) has kernel \(z\), with trivial character.
* \(M'=T'/\lambda T'\) is entirely of sign \(\chi\), with basis
\[
 e_1,e_2,b,b^*,e,\quad e_1^2=e_2^2=e^2=b\cdot b^*=1,
\]
all other pairings zero. Write \(Q=e_1+e_2+e,\ y=e-e_2\), so \(Q^2=Q\cdot y=0,\ y^2=-1\). This is the marking for which \(T_0\subset T'\) cuts out \(Q^\perp\bmod\lambda\). The common middle is
\[
                 z^\perp/z=Q^\perp/Q=\langle y,b,b^*\rangle.
\]
The length-two action on \(T'\) in a constant orthogonal splitting over \(\mathbf F_3[\lambda]/\lambda^2\) is given by a symmetric matrix of \(\chi\)-characters
\[
 D=\tau I+D^\circ,\quad D^\circ e_1=0,\quad D^\circ e_2=-d e_2,
 \quad D^\circ b=0,\quad D^\circ b^*=L b-\theta e,\quad
 D^\circ e=-\theta b+d e.
 \tag{1}
\]
Here a lift \(n_v\) through two layers of a one-cocycle \(X\) on \(M'\) has lower coordinate satisfying \(\partial n_v=-D\cup X\). In particular \(D^\circ Q=d y-\theta b\). We require \(d,\theta\) independent in \(H^1(k,\chi)\), cutting out the rotation parameters. In the main assertion require also \(L\notin\langle d,\theta\rangle\). All constant characters can be represented by cocycles zero on a fixed pro-two lift of the negative sign.
* \(J'\) is a product of its two elliptic summands \(e_1,e_2\) and a last principally polarized threefold with residual basis \(b,b^*,e\), at least up to isogenies and polarization scalings prime to three. The first summand has kernel \(\chi\). Contraction by \(b\) is an actual homomorphism onto an elliptic of the same character, identified with the first elliptic on two layers, and sends \(X\) to the \(b^*\)-coefficient. Choose an orthogonal lift so that this contraction is not deformed by an order-\(\lambda\) term. This is possible using the actual lifted \(b\) and adjusting its partner, since its norm is divisible by three. We use the usual scalar model \(E:y(y+\tau_{\rm mod})=x^3\) for the **target** of the first elliptic Kummer. Its kernel in the source has character \(\chi\). Thus \(\tau=\pm\kappa(\tau_{\rm mod})\) in (1), with one fixed nonzero scale. Every nonzero scalar parameter is available.
* The affine mark \(\eta\in Z^1(k,M)\) takes values in \(z^\perp\), projecting to \(d b^*+\theta y\) in the middle. The original line field admits the geometric twist preparation at every bad place as in fano-ambient.md §5. At a fresh place of good reduction with negative Frobenius the line action is conjugate to the marking involution, and the mark is a local coboundary. This uses that both line parameters are odd. The additional middle test \(\theta b^*\) has a line-inflated lift on \(M\) to which the marked Brauer comparison of fano-grid.md §3 applies. Indeed in the rotation model a linear middle test lifts when its contraction with the displacement of the top is symmetric. Here this contraction is a multiple of \(\theta\otimes\theta\), and its contraction with the mark itself is zero. All line stabilizers have order prime to three. The comparison with the geometric local lifts only needs the explicit cochain expression in that note and holds also if the test does not itself satisfy a Selmer condition. Fix the geometric old places sufficiently large for this one comparison.

Throughout, when the arithmetic character \(\tau\) changes, (1) changes by adding its difference times the identity. In the non-orthonormal basis in (1), symmetry always means symmetry for the displayed Gram form.

## 2. Lifting at the old places

Write \(N=T_0/\lambda T_0\). The two natural maps identify it with
\[
             z^\perp\times_{z^\perp/z}Q^\perp .
 \tag{2}
\]
Indeed the common kernel before reduction is exactly \(\lambda T_0\), and the dimension on either side is five. We seek the simultaneous cocycle
\[
          (\eta,X),\qquad X=sQ+\theta y+d b^*,\quad s\in H^1(k,\chi).
 \tag{3}
\]
At a geometric old place take the actual local Albanese element \(P_v\) relative to the marked line, with \(\partial P_v=\eta\) as in the Brauer computation. Its lift through \(D^\vee\to J\) has differential in \(N\): the inverse image of \(z^\perp\subset J[\lambda]\) is \(N\), by orders and (2). Thus it gives (3) locally for some \(s_v\). In (3) impose the classes of these \(s_v\). Changing lifts adjusts coboundaries. If necessary enlarge the set of old places first (including bad, infinity and all places over three).

Keep the local two-layer lifts on \(J'\) coming from dividing this common Albanese element by \(\lambda\). Their projection by \(b\) is a local two-layer lift of \(d\) on the first elliptic. We will prescribe **these** particular local lifts in the terminal norm construction.

At an additional scalar ramification place of initially good reduction with trivial residual positive data and scalar inertia, use the following local rule. In sign \(\chi\) at an inert place every local odd scalar class belongs to the odd Kummer condition and the additive condition is zero. At a split place with trivial entire pre-twist first digit the Kummer condition is the scalar inertia line in every coordinate. These follow by passing to the unramified sign extension, where the three-primary rational torsion equals the first kernel since scalar inertia has \((\sigma-1)/\lambda\) invertible. Its connecting maps give the inertia coordinates, hence the statements by sign descent. The same calculation on \(T_0\) shows that on the inert places we may lift any scalar \(s_v\) in (3) after subtracting the local coboundary of \(\eta\), with no restriction on its odd coordinate. Indeed on \(N\) the coefficient of \(Q\) has character \(\chi\), so a torsion Kummer supplies that inertia, with additive coordinate zero on inertia. Use a constant splitting at such a place with the involution acting diagonally. Equivalently its image in \(J'\) is the Kummer of the vector \(Q\), and in \(J\) zero. For the latter assertion the point of the twisted first kernel represented by \(Q\) maps to zero in \(J^\chi\), so by Kummer functoriality its class in \(J[\lambda]\) is zero. To get zero as a cocycle if necessary, use \(H^0(M)\) locally: the connecting ambiguity from its top maps to the projected rotation coboundary, which vanishes because the rotation parameters are zero as local cochains. In the explicit lift \(Q=\lambda h\) with \(h\in T\), the derivative in \(M\) is just the coboundary of \(h\). Take \(h\) fixed there modulo \(\lambda\). We will require the zero class at the one new split place. At all other places of good reduction all the simultaneous classes are unramified.

## 3. Pilot and terminal preparation

The scalar twisting polynomial supplied by fano-ambient.md §5 may require some additional positive split primes to meet the initial class-field condition. In the present sign case we may use only inert primes there. Indeed every element of negative sign fixes a line, and any additive character vanishing on every negative Frobenius is zero. This argument remains valid on excluding finitely many primes. Further prescribed scalar multipliers at finite places are obtained in the same way.

Let \(S\) initially include all specified old and bad places, in particular all the ramification of \(d,\theta,L\) and any necessary old twist data. Take a fresh split prime \(p\) trivial on the entire pre-twist first digit and the line data. Choose a scalar twist ramified there to order one and trivial at \(S\), and a nonzero additive character \(\gamma\) ramified there, trivial at \(S\), unramified elsewhere. To justify these simultaneous choices, take \(p\) splitting in the finite fields of all scalar classes of either sign unramified off \(S\). Prescribing a nonzero residue for each sign at \(p\), zero classes at \(S\), and unramified classes elsewhere is then unobstructed by Poitou--Tate. The only tests are the opposite classes unramified off \(S\): at \(p\) the variable unramified component in each sign forces the opposite test to be unramified there as well. If the starting \(\tau\) has other support, kill it and its pre-existing local test data on \(\gamma\) too by putting its support in \(S\). Thus the new scalar graph at \(p\) is orthogonal to \(\gamma\) by global reciprocity.

Consider the additive scalar group with no conditions at \(S\), the annihilator of this graph at \(p\), zero at any additional inert support, and unramified everywhere else. Cut it down to \(\langle\gamma\rangle\) using inert support trivial on \(\gamma\). For each nonproportional class choose a negative Frobenius trivial on \(\gamma\) detecting that class and a second one opposite on the entire additive ray quotient. A multiplier of valuation one at both and locally a cube at all existing support and \(S\) exists by the same reciprocity criterion. The additive local condition at each of them becomes zero. In prescribing negative Frobenius we may take zero values of the odd line characters: a pro-two lift of the sign vanishes on our chosen odd representatives and additive characters can be varied independently of them, by the two sign idempotents on the common splitting kernel. All newly chosen primes may avoid any fixed finite set. This cuts strictly at each step.

Choose \(\xi\in H^1(k,\chi)\) with the prescribed \(s_v\) at \(S\), zero at \(p\), and unramified off these and the inert support. This is possible by Poitou--Tate since the only remaining test \(\gamma\) is trivial at \(S\). More explicitly one can use the stricter requirement zero at \(p\) by first also cutting down the group with unrestricted additive condition at \(p\) to \(\langle\gamma\rangle\). This last choice is what we make.

Write \(U\) for the relaxed odd scalar space, with unrestricted conditions at the old and inert sites, the scalar graph line at \(p\) and unramified elsewhere. It contains \(\xi,d,\theta,L\); include the current \(\tau_0\) as well. Let \(V\) be the current Selmer space on \(M'\). It lies in \(M'\otimes U\), and contains
\[
                       X_0=\xi Q+\theta y+d b^*.
\]
This follows from §2.

Add one more inert prime \(q\), trivial on \(\gamma\) and on the entire additive ray data for trivializing a scalar multiplier at all earlier specified places. Take its Frobenius to be the fixed negative lift on the odd characters in \(U\); this means their cocycles evaluate to zero, not that the sign is positive. A scalar multiplier ramified to order one there and locally trivial at all earlier places supplies \(\beta\), with \(\tau_0\) changing to \(\tau_0+\beta\). Normalize signs by choosing the corresponding nonzero valuation modulo three. The active space becomes exactly
\[
                   V+M'\beta ,
\]
a direct sum: every new class can have its inertia removed by this explicit pure summand and is then unramified and zero at \(q\). Take \(X=X_0+Q\beta\), i.e. \(s=\xi+\beta\).

### The terminal norm

Realize \(d\) by a global point on the first elliptic, prescribing at the old places the local two-layer lifts chosen in §2 (zero at the pilot and auxiliary places when the local mark is zero). At the additional inert places \(d=0\) locally, and all local two-layer Kummer lifts of this zero class are zero in cohomology on the lower layer because the opposite additive condition is zero. In cochain notation use the representative \(d\) that vanishes literally at these places. The same is true at the split pilot with the chosen zero lifting.

For clarity, choose a representative \(d_0\) of \(d\) in the multiplicative group, allowing the common inversion in the descent function. A local point with Kummer \(d\) on \(y(y+\tau_{\rm mod})=x^3\) gives
\[
          y=-d_0 A^3,\quad y+\tau_{\rm mod}=B^3/d_0,
     \qquad \tau_{\rm mod}=d_0 A^3+B^3/d_0 .
\]
Avoid torsion denominators by small perturbations. With \(l=\sqrt[3]{d_0}\) the parameter is the norm of \(l A+B/l\), a plane in \(k(l)\); the point has \(x=-AB\). Apply fano-two-primes.md to this plane with the local elements so chosen. Preserve their classes to sufficient local precision. Continuous local Kummer maps into finite groups then give the same two-layer choices. For the additive lower coordinate there is no extra ambiguity from changing cocycle representatives of the upper odd class in the presence of local first-kernel invariants: in a split completion, changing a division shifts a lower representative by a multiple of the scalar torsion Kummer. One may prescribe the actual lifting divisions locally after the upper representative is fixed, as detailed in §7.

Take the two terminal primes inert, with \(\gamma\)-values \(1,-1\), vanishing on the representatives of all odd characters in \(U+\langle\beta\rangle\). Here and below all test fields are finite. To check the prescription, in the test quotient \(G\) let \(H\) be the stabilizer of \(l\), so \(d=0\) there, with both signs present. The norm Artin product on the abelianization of \(H\) has trivial value on every additive character from \(k\), since the prescribed old norms are the fixed global scalar up to cubes at all old places and this scalar is a unit elsewhere. Its sign can be made positive by scaling a local plane element by a base element, which changes the norm by a cube and gives the desired parity at a suitable inert place. Choose the first negative lift killing the odd representatives and taking value one on \(\gamma\). The second is any lift of the remaining Artin product; kill the remaining odd readings using commutators with the sign inside \(H\). Indeed, on the positive kernel of \(d\), the odd characters modulo \(d\) are independent, and the sign inverts them. Thus these requirements do not affect the Artin class. The extra test fields for the cochain manipulations below may be taken three-by-sign. The same argument works with fixed larger fields by taking the full Artin product as prescribed in the relative theorem, then making only commutator corrections.

At the two terminal primes all old active classes persist and all additive opposite classes vanish: the only possible older ones had every coordinate a multiple of \(\gamma\). This also kills \(\operatorname{Sel}_{\hat v}\), since its local additive conditions outside \(S\) are contained in the conditions used above. Indeed \(\lambda:J'^\chi\to J'\) factors through \(\hat v\), giving the projection of the local opposite condition. The new active Selmer is the old active space \(V+M'\beta\) plus exactly the new torsion Kummers. Indeed each coordinate has one linear relation on its two new inertia readings by reciprocity against \(\gamma\) with that coordinate. The new torsion classes fill precisely these slots, by scalar inertia, and removing them leaves the old active space. The torsion classes pair to zero in Cassels--Tate.

## 4. The two linear variations

Fix any presentation of \(V\) and \(U\) at the stage preceding \(q\), and write a test as \(Y'=Y+m\beta,\ Y\in V,\ m\in M'\), suppressing the common odd sign on the coefficient vectors. For vectors of scalar characters use the polarized wedge \(X\wedge Y\), i.e. take the ordinary exterior products of characters with contraction of the coefficient vectors by the Gram form. Define
\[
 \begin{split}
 \Psi(Y,m)&=(X_0+Q\beta)\wedge(Y+m\beta)
                  \pmod{d\wedge (U+\langle\beta\rangle)},\\
 \Phi(Y,m)&=D^\circ Q\wedge Y-m\cdot(D^\circ\wedge X_0)+m\cdot(D^\circ\wedge D^\circ Q)
                      \ \in\bigwedge^2 U .
 \end{split}                                                    \tag{4}
\]
The second expression uses the character-valued matrix in (1). Treat \(\beta\) as one extra independent formal letter in \(\Psi\).

**Variation claim.** On the test space \(V\oplus M'\) the terminal choices can vary the primary marked row by every functional on \(\operatorname{im}\Psi\). On the kernel of \(\Psi\), the choice of \(q\) before the terminal theorem can vary it by every functional on the image of \(\Phi\) on that kernel. In particular it suffices to prove vanishing on their joint kernel.

Here are details; in particular the second assertion is made on the kernel of the first, so it does not assume independence of unknown residue symbols between the two final primes.

Use \(\partial\) for the inhomogeneous differential, \(n_v\) for the lower coordinate of a local Kummer lift of \(X\) and choose a global two-cochain \(P\) with
\[
        \partial P=(D\cup X)\cup Y'.
\]
Up to one harmless overall scalar, sum the invariants of
\[
                    P+n_v\cup Y' .                              \tag{5}
\]
This is the cochain formula of fano-grid.md §3. The scalar cup \(X\cup Y'\), with trivial target, admits a global primitive by the local duality of the two primary conditions after adjoining \(\mu_3\), or equivalently by the local duality with the twisted class there and the Brauer invariant theorem. Restriction and corestriction remove the quadratic extension. Thus for the two terminal places the usual twist variation uses a primitive of \(X\cup Y'\) exactly as in that note. The old liftings and all prescribed local data remain fixed. On elements \(g,h\) in the positive kernel of \(d\) the primitive reads on the commutator as the polarized alternating product of the \(g,h\) readings, up to a common sign. Multiplying a terminal lift by such a commutator does not affect the Artin product, any odd reading or any additive reading. Every pair of linear functionals on \(U+\langle\beta\rangle\) vanishing on \(d\) occurs on that positive kernel by Kummer theory. Products of commutators give the entire dual of the exterior space in \(\Psi\). The common nonzero inertia scalar is invertible. This proves the first assertion.

For the second, suppose \(\Psi=0\), so \(X\wedge Y'=d\wedge\nu\) with a scalar character \(\nu\in U+\langle\beta\rangle\). Write
\[
                X\cup Y'=d\cup\nu+\partial f
\]
using the usual quadratic cochain \(f\) for a symmetric tensor. More precisely for a symmetric matrix of coefficients use minus one half the corresponding quadratic polynomial evaluated on the character vector. Let \(R\) be the lower additive coordinate from the actual terminal point on the first elliptic, with
\(\partial R=-\tau\cup d\).
The scalar part of \(P\) in (5) may therefore be taken as
\[
                   -R\cup\nu-\tau\cup f .                       \tag{6}
\]
Its data on the old places, including the specified cochain lift, are fixed. At the two terminal sites all the odd characters of \(U+\langle\beta\rangle\) vanish as local cocycles. There are no terms left there from (6) or the local lift. This also applies at all good unused sites by unramifiedness, enlarging finite exclusions as necessary.

For the nonscalar part expand
\[
 \begin{split}
 (D^\circ\cup X)\cup Y'
  ={}&(D^\circ\cup X_0)\cup Y
       +(D^\circ Q\cup\beta)\cup Y\\
     &+(m\cdot (D^\circ\cup X_0))\cup\beta
       +(m\cdot D^\circ Q)\cup\beta\cup\beta .
 \end{split}                                                    \tag{7}
\]
Commute the middle \(\beta\) and \(Y\) in the second term. The correction to a primitive is a product of \(D^\circ Q\) with the quadratic cochain for \(\beta,Y\). The last term likewise uses a quadratic cochain for \(\beta,\beta\). These terms vanish at \(q\) since \(D^\circ\) is zero on the chosen local representatives, and at old places since \(\beta\) is locally trivial, with the choice-of-representative convention in §7. The coefficient of the remaining linear occurrence of \(\beta\) is
\[
        A=m\cdot(D^\circ\cup X_0)-D^\circ Q\cup Y.
\]
It is a global coboundary. Indeed the same expression for \(D_0=\tau_0 I+D^\circ\) in place of \(D^\circ\) is locally a coboundary by the local Kummer lifting of both old classes and hence globally one by the same quadratic restriction argument. The difference is \(\tau_0\cup(m\cdot X_0-Q\cdot Y)\), which is a multiple of \(\tau_0\cup d\) by the \(\beta\)-component of \(\Psi=0\) and vanishes by the first elliptic local Kummer condition on \(d\) before \(q\).

Take \(\partial a=A\) and add \(a\cup\beta\) to the primitive in (7), using fixed primitives for the first term. At \(q\), \(a\) is an unramified additive character, so its contribution is, up to a common nonzero scalar, \(a(\mathrm{Fr}_q)\). The local residue of \(\beta\) is fixed. At that site \(X=Q\beta,\ Y'=m\beta,\ \tau=\beta\) as local cocycles. The chosen lift on \(Q\) may be taken to be the torsion Kummer with lower coordinate \(Q\beta^2/2\) after normalizing the sign convention for the twisting character, with a possible linear term from the next digit of the original representation; the changing unramified component from that digit is computed in §7. In (6) the restriction of \(R\) is zero, since \(d=0\) there and the opposite additive elliptic Kummer is zero. The quadratic \(\beta\) terms left from (6) and the local summand of (5) contribute at most the fixed cyclic Bockstein term of \(\beta\). Its invariant is fixed by the congruence on the norm of \(q\) modulo nine. We always fix the ninth roots of unity in prescribing the Frobenius data.

Thus commutators of positive elements of the old field vary the reading of \(a\) by minus the exterior functional on \(A\). Together with the second-digit term in §7 this is exactly \(\Phi\), up to one common sign. They preserve the entire additive ray projection, odd readings and pilot prescription. The old odd readings on the positive subgroup range independently over \(U^*\). Use all the finitely many primitives on a basis of the test space before choosing this prime. This proves the claim, subject to the explicit cochain and torsion-lift checks in §7.

## 5. The joint kernel

Set
\[
 Y=(a,c,k,r,w),\qquad m=(A,C,K,R,W)
\]
in the basis of §1. Set \(l=a+c+w,\ u=w-c,\ l_m=A+C+W,\ u_m=W-C\). The equation \(\Psi=0\) says exactly
\[
 l=l_m\xi+u_m\theta+S d,\qquad
 u=u_m\xi+V_0\theta+T d                                     \tag{8}
\]
for some scalars \(S,V_0,T\). Indeed take the \(\beta\)-component first, then the remaining wedge with \(\theta\). The equation \(\Phi=0\) now says
\[
       (V_0+u_m+R)d\wedge\theta+R\,d\wedge L
                     -\theta\wedge(r-R\xi)=0 .                \tag{9}
\]
For example \(D^\circ\wedge D^\circ Q=(d\wedge\theta)b\), and the second digit in (4) only affects the coefficient of \(R\). Independence forces \(R=0\) and
\[
                    r=-(V_0+u_m)d+B\theta.
\]

The first summand of \(X\), the second summand of \(X\), and \(X\) itself are valid tests in the old space extended by \(\beta\). They pair to zero by alternation on the respective orthogonal factors and the whole group. Their triples \((l_m,u_m,V_0)\) are \((1,0,0),(1,-1,1),(0,0,-1)\); subtract them to kill these three entries. Next subtract \(S d e_1\), a valid test pairing to zero by the terminal point. This leaves \(l=0,u=T d,r=B\theta\). The actual final torsion Kummer of \(Q\) is \(\tau Q+d y-\theta b\); subtract a multiple to remove \(u\). This step is taken in the final Selmer space, where \(\tau\) may have terminal ramification. Thus it remains to test
\[
                        a'Q+k'b+B\theta b^*.                    \tag{10}
\]
Here \(a',k'\) are arbitrary scalar classes making the full expression Selmer. They need not be separately Selmer. That is why the specific old lifting of \(d\) by the terminal point was needed.

## 6. The remaining test

For (10) choose actual local lifts of \(X\) through two layers coming from common points as in §2. Keep the cochain of \(d\) from the terminal point. At the original sites the chosen local lifts project to this cochain in the lower \(b^*\)-coordinate. At the inert support they can be taken to do so as well. The local \(d\) vanishes literally, and both projected choices have the zero additive Kummer component. At the split pilot all upper classes vanish and we chose the zero lifting. At unused good places we only need unramifiedness in (5).

One may see the comparison directly on the lattices. The two-layer representatives live on \(T/\lambda^2T,T'/\lambda^2T'\) with the signs appropriate to the lifts. Represent the global cochain lifting \(\eta\) in \(T_0\), with image modulo \(\lambda T'\) equal to \(X\); this is possible by (2). Its differential lives in \(\lambda T_0\). Arrange its lower coordinate on \(b^*\) in \(T'\) to equal the projected cochain of \(d\) from the terminal point by adding a cochain in \(\lambda T_0\), possible since the image of \(T_0\) in \(M'\) is \(Q^\perp\) and contains \(b^*\). Do the same comparison with the local lifts from the divisions of the common local points, which by construction already have the required projected cochain. Differences between the global lift and the local ones belong to \(\lambda T_0\).

Dividing these differences and the global differential by \(\lambda\), their images in \(M'\) pair trivially with \(Q\), since they lie in \(Q^\perp\). They pair trivially with \(b\) by the prescribed equality and the global cocycle of the elliptic lifting. Thus in the global cup for a primitive and in every local correction the first two terms of (10) contribute zero. For the last term, pairing the image of any element of \(T_0\) with \(\theta b^*\) on the neighbor is identical to pairing its image in \(M\) with the line inflation \(X_\theta\) having this middle coordinate. Both pairings factor through the common middle and the extra bottom on \(X_\theta\) is invisible. If necessary choose the unipotent lifts so the middle mark and the middle test have the displayed representatives. Consequently the expression (5) is just \(B\) times the original geometric cochain computation in fano-grid.md §3 against \(X_\theta\). It vanishes by the Brauer--Manin preparation. The local lifts of \(\eta\) at original places here are precisely the geometric ones. At the additional scalar places use coboundaries from the local line representation. The original comparison is independent of all the auxiliary cochains in the global lift, by global reciprocity. This proves vanishing on (10).

After the two variations the entire marked row is therefore zero. By the death of the additive Selmer group, \(\Sha(J'^\chi)[\lambda]=0\), hence its entire three-primary part is zero. Thus \(\Sha(J')[3^\infty]\) is killed by \(\lambda\), and the primary pairing modulo Kummers is perfect under the assumed finiteness. The class \(X\) is Kummer on \(J'\). The simultaneous class (3) is Selmer on \(D^\vee\) by §2. Since \(\operatorname{Sel}_{\hat v}=0\), the map \(\Sha(D^\vee)\to\Sha(J')\) is injective on its kernel of interest, in fact on the entire group. Hence (3) maps to zero in \(\Sha(D^\vee)\). Mapping to \(J\) gives the desired vanishing of the image of \(\eta\).

## 7. Cochain details of the variations

Here are details about literal choices and the possible second-digit term.

1. On the first elliptic let \(T=(0,0)\) in the model of §3. The descent function \(y\) has divisor \(3(T)-3(O)\), and its pullback under the isogeny has a cube root \(g\) over the base field. Indeed the pullback of \(T-O\) is principal, by the dual isogeny, with a rational function descending by Hilbert 90. The scalar in the cube identity can be fixed over the base by the leading terms at the origin using an ordinary Weierstrass parameter, where the leading coefficient of \(y\) is a cube. Translation on the covering curve by the order-three kernel acts on \(g\) by a faithful cube-root character. Thus choosing the upper division with \(g=-lA\) selects a genuine division, not just its class. Having chosen the sign once in the expression for \(d\), a specified local division with that upper cocycle has \(g/(-l)\) rational in the local field, so that it is reached by the local \(A,B\). This includes independently choosing among the three divisions at every split place. After the norm prescription, continuous variation in this covering keeps the lower additive cocycle for a further division unchanged under the local twist identification. Specifically the upper representatives are fixed, so the changes due to choices of this further division are coboundaries of the (additive) lower kernel, hence zero. This supplies \(R\) with the required local normalization in (6).

2. Local identifications at places where an added scalar multiplier is a cube may be made with literal zero local Kummer cocycle for the multiplier. One way to implement this for odd characters is to choose the local embeddings in the simultaneous finite fields independently at each of the finitely many places. A multiplier with private new inertia is independent over the preceding fields. At a nonsplit place conjugation by a power of this inertia adjusts the chosen cube root to the local root since the character is odd. At a split place all cube roots are rational and the choice can be made to agree with the desired twist identification. Make the embedding choices for \(\beta\) first, then for the terminal multiplier. They do not change earlier fixed cochains. Equivalently all these changes are local identifications by the corresponding deck transformations. In using the preceding item choose \(A,B\) with these identifications. At \(q\) take the negative lift on the preceding characters with trivial readings as specified; inert terminal sites likewise. Its order on the cochain fields need not be two. It suffices that the one-cocycles of the scalar characters are literally zero there. Thus at an inert scalar site with \(d=0\) the lower projection \(R\) of a local elliptic lifting is genuinely zero: the local opposite Kummer is zero and there is no additive coboundary ambiguity. In the global use of the summation formulas, all other good unmentioned sites have unramified cochains and contribute zero.

3. At \(q\), under the sign convention in (1), the lift of the torsion Kummer of \(Q\) comes from taking the rational kernel point represented by \(Q\) in \(J'^\chi\) and dividing it by \(\lambda^2\). It has upper coordinate \(Q\beta\) and lower coordinate
\[
           Q\beta^2/2+Z_q,\qquad Z_q\text{ additive unramified}.
\]
Here \(\partial(\beta^2/2)=-\beta\cup\beta\) in the left-cochain convention. This follows on inertia by expanding the scalar power of \(\sigma\) to second order: for \(\lambda=\sigma^2-\sigma\),
\[
          \sigma=(-1-\lambda)/2
           =1+\lambda+\lambda^2/2\bmod\lambda^3.
\]
The overall Kummer scale is fixed by requiring the upper coordinate \(Q\beta\). At an inert place an additive cocycle is unramified, so the particular choice of uniformizer does not introduce a second free digit. The part of (6) involving only \(\beta\), together with the quadratic correction of the local lift, depends only on the common scalar and the cyclic cup convention. We can and do prescribe \(Nq\equiv-1\bmod 9\). In particular the corresponding cyclic Bockstein is then zero, by lifting the tame character to order nine with the same sign action.

The change in \(Z_q(\mathrm{Fr}_q)\) is computed on the pre-twist lattice modulo \(\lambda^3\). On the positive sign kernel its first digit is \(D_0\), so a commutator of \(g,h\) changes the second digit by
\[
        D_0(g)D_0(h)-D_0(h)D_0(g)
       =D^\circ(g)D^\circ(h)-D^\circ(h)D^\circ(g).
\]
Take a lift of \(Q\) fixed by the sign on the twisted target (use the sign idempotent). The pro-two representative acts by conjugation on coefficients in this basis. Multiplication of its Frobenius by the commutator therefore changes \(Z_q\) by precisely this matrix on \(Q\). With the same residue multiplier as for \(a\cup\beta\), this contributes \(m\cdot(D^\circ\wedge D^\circ Q)\) in (4). The effect is zero when \(R=0\), so the independence test in (9) also works without computing its sign. Keeping the ninth roots fixed imposes no restriction on the commutators.

## 8. Exact additional test if \(L\) is dependent

If \(L=L_1 d+L_2\theta\), equations (8) and (9) admit in addition the coefficient \(R\). After the same removals as in §5 the remaining tests have the form
\[
      a'Q+k'b+b^*(B\theta+R(s-(1+L_2)d)).
\]
The \(B\)-part is still covered. The \(R\)-part is a genuine additional condition in this calculation; in particular an argument for its absence must use more than the elementary exterior variation. This is why the arithmetic independence in §1 matters.

## 9. Killing the additional test, without assuming independence

Here is a separate argument for the remaining coefficient in §8. It uses **two positive scalar places added to S before the pilot**. In particular it makes no arithmetic assumption on \(L=L_1 d+L_2\theta\).

Work throughout in the orthogonal splitting of (1), using lifts of the basis fixed under the pro-two sign on the target twist. One can choose the lift of \(Q\) orthogonal to \(b\) and on the image of \(\lambda T\), and a lift of \(b\) on the actual elliptic axis. Write \(\mathcal B_g\) for the coefficient of \(\lambda^2\) after the first digit \(D_g\) in the actual matrices modulo \(\lambda^3\), having removed residual sign and conjugation. In this formula the entries of \(D_g\) may use any ordinary integer representatives, since the ambiguity is divisible by \(3\lambda\). Multiplication gives
\[
          \partial\mathcal B=-D\cup D.
\]
Indeed the residual sign is a genuine sign on the integral lifts, and no carry from the first digit contributes to the second. Put
\[
        B(g)=(\mathcal B_g Q)_b,\qquad
        B^0(g)=B(g)+\tau(g)\theta(g).
\]
Then
\[
       \partial B=\tau\cup\theta+\theta\cup\tau+\theta\cup d,
                \qquad \partial B^0=\theta\cup d.              \tag{11}
\]
Moreover \(B^0\) is independent of the scalar twist: multiplication by a scalar of first digit \(\alpha\) changes \(B\) by \(-\alpha\theta\) pointwise, and the scalar second digit multiplies \(Q_b=0\). In particular the field needed for \(B^0\) may be fixed at the outset.

Use \(r_*=s-(1+L_2)d\). Formula (10) now has the additional term \(b^*r_*\) up to scaling. Let \(Z_v\) be the \(b\)-coordinate of the lower local cochain \(n_v\) for \(X\), with the common geometric choices as in §6. Then
\[
 \partial Z_v= - L\cup d+\theta\cup(s+\theta)
      =\theta\cup r_*+\theta\cup d+\theta\cup\theta-L_1d\cup d .
\]
Thus
\[
      Z'_v=Z_v-B^0+\theta^2/2-L_1d^2/2,\qquad
                   \partial Z'_v=\theta\cup r_*,
\]
where squares without cup symbols are pointwise. The corresponding part of (5) is the sum of the invariants of the cocycles
\[
                 Z'_v\cup r_*-\theta\cup r_*^2/2 .              \tag{12}
\]
Indeed subtracting the non-\(Z_v\) terms gives a global primitive of \((D\cup X)\cup b^*r_*\), as follows by taking the differential. No assertion is needed that the term \(b^*r_*\) by itself is Selmer. The other summands are handled using these same local lifts, as before.

At the original geometric places this contribution is fixed by the geometric choices and the terminal point matching. Fix those contributions before selecting additional scalar support. Outside the initial places and all additional scalar support the local expression has zero invariant by unramifiedness. At an additional inert support place use representatives with \(d=\theta=0\) there, and \(s=a\tau\) on the local group for a scalar \(a\). Both odd characters are determined by tame residues up to a coboundary. The simultaneous local Kummer in §2 comes from \(aQ\) in the twisted target first kernel. At a positive scalar site trivial on the original first digit we may make exactly the same choice if we prescribe \(s=a\tau\) locally. In either situation the local lower coordinate is
\[
                           Z_v=a B^0 .
\]
In fact this is the second digit of the torsion Kummer of \(aQ\), as in §7. The direct scalar quadratic carries no \(b\)-component. The projected elliptic \(d\) lift there is zero, using the orthogonal lift of \(Q\). The summand in (12) is consequently
\[
                     a(a-1)\operatorname{inv}_v(B^0\cup\tau).
                                                               \tag{13}
\]
At the pilot \(a=0\); at the moving inert prime \(q\) we use \(a=1\); and at the two terminal primes \(a=0\). Thus all three types contribute zero, whatever the relevant primitive readings. At the auxiliary inert sites in §3 used to cut down the additive space arrange also \(B^0(\mathrm{Fr})=0\), which costs nothing. On the positive subgroup the commutator of two elements with independent \(d,\theta\) readings has nonzero \(B^0\)-value by (11), kills all abelian ray data and has zero \(d,\theta\) readings. It corrects any already specified Frobenius, without changing the odd readings or the additive evaluations.

Finally insert two positive sites before the pilot, chosen with precisely such a commutator as Frobenius. Each is a good split place with \(d=\theta=0\) and original \(\tau=0\), hence trivial on the first-digit data, with \(B^0(\mathrm{Fr})\ne0\). Taking the commutators in a fixed extension also containing the old scalar and additive tests imposes no further restriction. At each site make a scalar multiplier ramifying to order one modulo three there, locally a cube at all the earlier sites, and unramified elsewhere. This uses the commutator ray condition. The nonzero invariant in (13) can be made the same at both sites by using inverses of multipliers if necessary. At each prescribe \(a=0\) or \(a=-1\). These two independent choices suffice to cancel any fixed element of \(\mathbf F_3\) in (12). Enlarge \(S\) to include these sites with this local data. The pilot construction and the choice of \(\xi\) apply unchanged, since the new \(\gamma\) is trivial on the enlarged \(S\). At these added sites the lift on \(J\) is the zero relative class coming from the simultaneous torsion on \(N\). The geometric comparison in §6 is unaffected: the original line cocycles and their fixed symmetric-cup primitive vanish there, and the original fixed global cochain data are unramified there. This proves vanishing on the additional test.

### Independence of the representative at inert sites

For clarity, choose the embeddings for every subsequent character with private ramification after the earlier embeddings have been fixed. At a new inert place the restriction of \(s-a\tau\) is a coboundary. One may choose the embedding so this difference is literally zero, since \(s=\xi+\beta\) and the final \(\tau\) has independent private inertia. An alternative that does not even need independent choices of \(s\) and \(\tau\) is to use the cochain representing the required coboundary of a multiple of \(Q\). Its differential has only a \(Q\)-coordinate in the upper module. A lower lift of this coboundary has \(b\)-coordinate zero because \(D Q=\tau Q\) locally, with no \(b\)-component. Thus \(Z'_v\) is unchanged, and changing \(r_*\) by the corresponding coboundary has no effect on (12) there, since \(\theta=0\) and \(Z'_v\) is closed. The same adjustment does not disturb the lower \(b^*\)-projection.

## 10. A middle-coordinate normalization

In applying this proof the actual line cocycle may have middle
\[
                   d b^*+\theta y+c\, d b.
\]
In the usual rotation frame with \(b=(1,1,1)\), \(y=e_2-e_1\), \(b^*=b+e_3\), \(x=\theta b-dy\), the middle is \((-x_1,x_2,0)\) and \(c=1\). The choice of orientation may change the common signs. Subtract \(c\,b d\) for (3). This is permitted **both** on the simultaneous lattice and on \(T\), because the vector \(b\) is an actual elliptic embedding on \(T_0\) and \(d\) is a genuine elliptic Kummer at the end and a local one throughout. Its lower lift uses the same elliptic cochain \(R\) fixed in §3. The contraction by \(b\) of this correction vanishes through the two layers, since the norm of \(b\) is divisible by three. In §6 take the original line inflation with middle
\[
                         \theta(b^*-c b).
\]
Its marked contraction is zero even for the original mark, and its contraction with the rotation displacement is still symmetric. The extra \(b\)-component does not matter by the common-cocycle comparison there. When comparing the original geometric mark to the corrected mark, subtract the **global** two-layer cocycle of \(c\,b d\) from both the global and prescribed local cochains. The differential and local corrections are unchanged, so the Brauer calculation still applies. In (12) use the resulting corrected \(Z_v\); its original geometric values remain fixed, and the added sites have zero projected elliptic lift. Finally add this genuine Kummer back on \(J\) after the argument.


## 11. Verification of the interface for the residual radical with negative rotation action

Here are the lattice details for applying §1. Use the rotation model with \(\Gamma=A\rtimes\{\pm1\}\), where the negative element acts by minus on \(E_0=\mathbf F_3^3\), and fixes \(h,z\). Its fixed labels include a line of the \(12\) grid which we choose as the initial label. On positive rotations put \(d=x_2-x_1,\theta=x_3\); extend both as odd characters with value zero on the negative element. We assume the following specific conclusion from the repeated radical reduction: the pure lattice has orthogonal elliptic vectors \(w,b,w'\) of norm 3, whose reductions are \(z,u,z\) respectively, with \(u=(1,1,1)\), and \((w'-w)/\lambda\) integral. The positive action on \(w,b\) is scalar. Assume the axes are stable over \(k\), the singleton ratio for \(w'\) has first digit \(-d\), and the reduction of the divided difference has middle \(y=( -1,1,0)\). These are the normalized D=1 radical data. To see the choice of \(y\), the coordinate differences of a vector in \(A\setminus I\) have three distinct entries. Permute coordinates so its zero is the third one and the other entries are \(-1,1\), choosing the initial line after this change. The signs of \(w,w'\) and \(b\) can be fixed by their respective reductions. The first two pure generators over \(z,u\) are the orthogonal norm-three generators in the D=1 reduction; in particular they are not being chosen arbitrarily inside an abstract mod-three plane.

We use \(H\) linear in the first variable, restricting on the middle to ordinary dot product and with \(H(h,z)=-1\) on reduction. Let \(T_0\) be the inverse image of \(z^\perp\) in \(T\); put
\[
       T'=T_0+\mathcal O\,w/\lambda,\qquad
       e_1=w/\lambda,\qquad e_2=w'/\lambda .
\]
This is integral and self-dual by the norm condition and the two indices, and it is stable since the axis is stable. It contains \(e_2\) since the divided difference lies in \(T_0\). The two unit orthogonal generators split it. They give genuine elliptic factors on \(J'\): the rational projectors are defined over the base, integral at three, and after clearing denominators prime to three give an isogeny of degree prime to three respecting the three-adic polarized splitting. The same observation applies to the usual map from the elliptic axis \(b\) into the remaining threefold and the map obtained by its adjoint. Here an invertible factor at three may be removed from the maps on the finite layers. The image of \(b\) in \(T'\) is primitive since it has nonzero middle.

Lift \(h\) to \(T\) and put \(Q=\overline{\lambda h}\) in \(M'\), independent of the lift. Then \(Q\cdot e_1=Q\cdot e_2=1\), since the two powers of \(\lambda\) in the Hermitian product give opposite signs. Moreover \(Q^2=Q\cdot b=0\). Set
\[
        e=Q-e_1-e_2,\quad e^2=1,\quad e\cdot b=0 .
\]
Now \(Q^\perp/Q\) has the basis \(y,b,b^*\) of §10. Indeed \(e-e_2=Q+e_2-e_1\), so this new representative of \(y\) is the old divided difference modulo \(Q\). There is a unique lift of the middle \(b^*\) to \(Q^\perp\) perpendicular to \(e_1,e_2\), since it pairs trivially with \(e_2-e_1\) and both pairings change by the same amount upon adding \(Q\). It is perpendicular also to \(e\).

All of \(M'\) has sign \(\chi\). This follows at once on \(e_1,e_2,Q\) and \(b\), and on \(b^*\) by its uniqueness and the middle action. For the lifts use the order-two subgroup in the compact Galois image on the Tate lattice, acting by the appropriate sign on the generators. Existence follows from the pro-three reduction kernel and the order-two complement in the finite image. On a stable elliptic line, changing its generator by a unit congruent to one modulo \(\lambda\) normalizes this involution without changing the norm: if the factor after division by its residual sign is \(a\), then \(a\bar a=1\), \(a\equiv1\), and the square root of \(a\) in the pro-three units is such a change. One may equivalently use the sign idempotents. For the other generators take lifts with the same residual sign, in the appropriate orthogonal summands. Their pairings are integral rational three-adic integers, so their reductions modulo \(\lambda^2\) already equal the constant Gram matrix. This includes the true lift of \(b\), of norm three. We may lift \(Q\) as the sum of the two elliptic generators with the chosen lift of \(e\); in the remaining threefold choose that lift perpendicular to \(b\), by adjusting the \(b^*\)-coordinate. This last adjustment may be made divisible by three since the pairing before adjustment is integral rational and zero modulo \(\lambda\). This lift of \(Q\) also belongs to \(\lambda T\). Indeed its difference from a sign-compatible lift \(\lambda h\) belongs to \(\lambda T'\), and \(\lambda T'/\lambda T_0\) has trivial sign, so the difference belongs to \(\lambda T_0\). Orthogonality through the two layers is all that is needed for the projection of the lift of \(d\). For (11) and (13) use the basis with \(Q=e_1+e_2+e\) and no \(b,b^*\)-component.

To determine (1), remove the common scalar of \(e_1,b\). These are the same on the positive subgroup by assumption and on the order-two lift by the sign normalization. Thus \(D^\circ e_1=D^\circ b=0,\ D^\circ e_2=-d e_2\). On \(Q\), the middle of the first digit is that of the rotation displacement of \(h\):
\[
                    -x=-\theta b+d y.
\]
Indeed \(\lambda h\) is a representative of \(Q\) and dividing its displacement by \(\lambda\) gives that of \(h\) modulo the common extreme lines. Any correction to its representative by \(\lambda T'\) has zero displacement at this digit on the positive subgroup. There is no extra multiple of \(Q\) in \(D^\circ Q\), by pairing with \(e_1\). The remaining entries now follow by symmetry. Thus (1) holds for some odd \(L\), with no condition on it. The first elliptic and the elliptic source for \(b\) are forms of the same deck elliptic with equal residual sign and first digit. They are isomorphic over \(k\). Indeed their relative twist is a cocycle in \(\mu_6\) and the action of \(\mu_6\) on the two layers is faithful, with \(\mu_6\to(\mathcal O/\lambda^2)^\times\) an isomorphism. The indicated basis identifications on the two layers can also be implemented this way. The target of the first elliptic Kummer has a rational point of order three in the deck kernel and hence the usual model in §3.

Finally, the line formula gives the middle in §10. For the extra test \(t=\theta(b^*-b)\), the obstruction to lifting to \(z^\perp\) is represented by the scalar cup of the rotation displacement against \(t\), up to sign. Its tensor is symmetric, equal up to sign to \(\theta\otimes\theta\). A half-square provides the bottom coordinate of a lift, normalized at the involution. The contraction of the middle mark with \(t\) is identically zero, as a tensor, so the primitive in fano-grid.md §3 may be taken to be zero. Its required equality on any line stabilizer holds because the stabilizer has order prime to three: on it the discrepancy is an additive character by the matching differentials. All positive nonidentity rotations in \(A\) move every line, by the line-label formula. At each new negative place we use the specified Frobenius representative with vanishing \(d,\theta\), so the sign itself fixes the initial label. Thus the choice of zero for the \(J\)-side geometric lifting there is compatible with this comparison. This verifies the interface, including (after §10) the extra terms when the middle of the original mark has the \(b\)-component.

The preceding proof uses only the assumed finiteness and arithmetic inputs already listed at the start, **without any independence hypothesis on the first digit \(L\)**.
