# A graph lattice for the two prescribed rows when there is no permutation

Proposed proof for independent checking, 21 December 2026. This supplements [neighbor-no-permutation.md](neighbor-no-permutation.md) for the **full rank-three** rotation group with no cyclic permutation, under simultaneous inversion aligned with $\chi$. It addresses the case $\gamma\in B$. It uses the relative lifting argument of [jet.md](jet.md) and does not purport to solve the larger Prym or cubic problem.

## 1. Data and plan

Use $M_0=M$, $M_1=M^\chi$, $E$, $A,B,C_l,D_l$ as in the companion note. Assume its §1 hypotheses, in particular the initial Euler differences, all the indicated ordinary classes and exclusions, full semidirect translation data for $\theta=(c,b)$, and finiteness of the relevant 3-primary Tate–Shafarevich groups. We need one old protected $\Gamma_2$ place as in [neighbor-skew.md](neighbor-skew.md) §4 except that the line action is a rotation $n_a$ with all $a_j\ne0$ and no permutation. Thus $\chi=\epsilon=+1$, $c$ ramifies, the lines are unramified and the external Jacobian has a ramified CM scalar of order three. Such a place excludes $c$ from all $D_l$ by the different slopes. We do **not** assume that $\gamma=t(b)$ misses $B$. For this note suppose $\gamma\in B$.

As in the companion note, pump the $N$ primes and separate with $Q$ primes until
$$
 B=C_l=\langle\gamma\rangle,\qquad
 \dim A=\dim D_l=m+1
$$
with $m$ arbitrarily large and **even**. Do not use the final $P$ prime there. Keep the pairwise intersection bounds modulo $c$, including for $A$, and the extra $Q$ tests of §6. Make both primary rows of $\theta$ and $c$ vanish as in §6. This part uses only $X=\langle c\rangle$ and not the assumption $B=0$. At this point we do not seek nonsingular primary forms on the other spaces.

Write $\Sigma$ for the protected set at this stage. Include all primes over three, archimedean places, bad primes, ramification, earlier twists and later any finitely many needed primes of good reduction. As usual the auxiliary multiplier classes will be local cubes on this set. The further old-place target for the sixfold can be chosen here from the lift in §2. A qualification about externally specified exact old targets is given at the end.

The aim is to add a single special $N$ prime $q$ and an extra scalar class $\xi$, then use silent primes to achieve
$$
 B=C_l=\langle\gamma\rangle,\quad
 \operatorname{rad} C_A=\langle c,\xi\rangle,\quad
 \operatorname{rad} C_{D_l}=0,\quad
 H_E(c,\gamma)=0,\quad H_E(\xi,\gamma)\ne0 .
$$
The notation $C_A,C_{D_l}$ here denotes the primary alternating pairings, and $H_E$ is the secondary pairing of [neighbor.md](neighbor.md). The last two requirements will be obtained through a graph lattice, not by presuming independent variation of the elliptic and sixfold entries.

## 2. The graph and its first class

On normalized CM Tate lattices write $D_M$ and $D_E$ for the lattices whose first layer is $F=M_0[\lambda]$ and $\epsilon=E[\lambda]$ respectively. A quotient of length $r$ has the source twist prescribed in jet.md §8. The root lattice is $R_0$, the weight lattice $\Lambda$, the weight $\ell=(1,-1,0)/\lambda_d$, and the external $i$-coordinate of $F$ is the coefficient of $\lambda\ell$. Define
$$
        \mathcal L=\{(u,v)\in D_M\oplus D_E:\ i(\bar u)=\bar v\}.
$$
These are CM sublattices of finite 3-power index, interpreted as isogenies of abelian varieties or on their 3-primary parts. Denote the resulting variety with projections to $M_0,E$ by $J_0$, its opposite twist by $J_1$ and the two projections by $\pi_M,\pi_E$. The graph lattice is generated over the external CM ring by $(R_0,0)$, $(\lambda\ell,1)$ and $(0,\lambda)$. Reduction modulo $\lambda\mathcal L$ gives
$$
       \widehat F=\epsilon\oplus\epsilon\chi\widehat R,\qquad
       \widehat R=R_0/3R_0 .
$$
Indeed $(0,\lambda)$ is identified with $(3\ell,0)$, which is in $R_0$, and $\lambda(g-1)\ell$ is in $\lambda R_0$. This is a **non-principal** lattice. In jet.md use the evaluation pairing between $\widehat F$ and $\widehat F^*$, with separate dual coefficient objects. All exceptional maps are now bilinear forms on $\widehat F$ with the indicated character. The commutator proof uses only perfect evaluation. In the last Cassels–Tate step use the natural pairing with the dual variety. A morphism to that dual is self-adjoint or skew-adjoint relative to biduality.

The two vanishing primary rows give ordinary length-two Selmer lifts $X_2$ of $\theta$ and $V_2$ of $c$, by the radical and lifting argument in neighbor.md. Their pair, after choosing representatives with equal projected first cocycles on the $i$-axis, takes values in
$$
       \mathcal L/\lambda^2(D_M\oplus D_E).
$$
Project onto $\mathcal L/\lambda\mathcal L$ to obtain $\widehat\theta$. It is a Selmer class. To check locally, choose the points giving $X_2,V_2$ on the target grades. The boundary for the index-three inclusion $\mathcal L\subset D_M\oplus D_E$ is their first Kummer difference on $i$, which vanishes in cohomology. Thus the points have a local lift through the inclusion. The resulting length-one Kummer on the graph is the projection just used, up to the images of local kernel points. More explicitly, if a coboundary is needed to align a local representative with the global one, the element producing that coboundary in $(D_M\oplus D_E)/\lambda^2$ has invariant image in $(D_M\oplus D_E)/\mathcal L$. Its boundary in $\mathcal L/\lambda\mathcal L$ is precisely a Kummer of a point of the inclusion kernel. Correct the lift by that point. Hence choose a local graph point giving $\widehat\theta$ whose projection to $M_1$ gives the old target of $X_2$.

The translation image of $\widehat\theta$ is full. Under the rotation action the coordinates of $\widehat R$ are a pole $t$, a middle triple $x$, and a bottom class $u$ of a triple modulo $\langle\mathbf e\rangle$. In coordinates normalized as in neighbor-skew.md, the formula is
$$
 (t,x,u)\mapsto (t,\ x+a t,\ u-a\odot x+a\odot a\,t)
$$
with componentwise multiplication $\odot$. The bottom is taken modulo the common triple because $\lambda_d\mathbf e\in3R_0$. A top vector generates all middle and bottom directions by one and two rotation differences. Together with the full marked image on $F$ this gives the claim. It remains true on imposing triviality on the external scalar length-two line action: its extra additive character is of type $\chi$, independent by the negative $\epsilon$ sign.

## 3. Exceptional maps of the graph

In the relative jet calculation, the skew exceptions at even steps are spanned by $t\wedge i$ and $t\wedge x_j$. Indeed simultaneous conjugation permits only cross terms between $(i,x)$ and $(t,u)$. Invariance against $u$ and the middle differences forces all $u,x$ terms zero. Invariance against $i$ and the bottom differences forces the $u,i$ terms zero. The four remaining forms come by pullback from $M$ and lift by neighbor-skew.md §3, using the absence of permutation.

At odd steps the invariant symmetric forms are spanned by
$$
           i^2,\quad t^2,\quad
           Q_r=\sum_{j=1}^3 r_j(x_j^2+2tu_j),\quad \sum_j r_j=0 .
$$
For example pair the fixed bottom vectors against the images of all rotation differences to eliminate the bottom-bottom terms, and do the same with $i$. Invariance under the three individual rotations now forces the middle matrix to be diagonal with entries the coefficients of the $t,u_j$ terms. The sum must vanish for well-definition on the bottom quotient.

The first form lifts via $\pi_E$. The second lifts through $\pi_M$ by $3\operatorname{diag}(1,0,0)$, as in neighbor-skew.md §7. The third for constant $r$ lifts as a linear combination of the polarization pullbacks from $M,E$. A nonconstant $r$ is excluded at the protected $\Gamma_2$ place. Indeed $a_j^2=1$ for all $j$, hence $x=a$ is a fixed vector of the enlarged residual module since its bottom change is a common triple. The actual root lift with coordinates $a$ has discrepancy in $3R_0$, so division by external $\lambda$ gives no residual term. The local Kummer with this inertia residue thus has Frobenius equal to the scalar slope times the residue. Conversely for $\widehat\theta$ the correction to the middle scalar slope from the $i$ residue is a nonzero multiple of
$$
              c_I\,(a_1,-a_2,0).
$$
This follows from $(g-1)\ell$ as in neighbor-skew.md §4, since any fixed root lift has discrepancy in $3R_0$. Pairing the first Kummer with $Q_r\widehat\theta$ now gives a nonzero multiple of $c_I(r_1-r_2)$, nonzero for every nonconstant $r$ with sum zero. All local 3-primary torsion is killed by $\lambda$, since the lattice action on inertia is unramified and the external scalar is primitive cubic. The allowed changes of the local relative cochains therefore require the dual test to be ordinary Kummer at this place, as in jet.md §8. That is impossible for this form. All the remaining exceptional forms lift to actual morphisms of the indicated adjoint parity, so their obstruction entries vanish by the same adjunction calculation as in jet.md.

## 4. The scalar projection through length two

Let $D_\gamma$ be the normalized Tate lattice of $E^\chi$ with first layer $\epsilon\chi$. Up to sign and unit normalization let
$$
       P:D_M\longrightarrow D_\gamma,\qquad P(v)=(\lambda_d e_1,v)
$$
using the internal trace form. On the first layer it is the top projection $t$. It is equivariant through length two, since $\lambda_d e_1$ is fixed by simultaneous negative conjugation and
$$
 (n_a-1)\lambda_d e_1=(\zeta_d^{a_1}-1)\lambda_d e_1\in3R_0.
$$
Define the residual defect
$$
        \beta(g)=\lambda^{-2}(gP g^{-1}-P)\bmod\lambda.
$$
It is a cocycle in $\operatorname{Hom}(F,\epsilon\chi)$, since the sign of $\lambda^2$ is trivial. It does not change under a common cubic twist. Put $D=\beta\cup\theta$. Thus for any length-three sixfold lift $X_3$ of $\theta$ the scalar cochain $PX_3$ has differential $\lambda^2D$. This convention views the differential of a 1-cochain as $g f(h)-f(gh)+f(g)$.

At this point $B=\langle\gamma\rangle$ is one-dimensional and its primary form is zero. Choose a scalar length-two Selmer lift $Y_2$ of $\gamma$. On comparing with $PX_2$ we have, in cohomology,
$$
             PX_2-Y_2=\lambda z,\qquad z\in H^1(k,\epsilon).
$$
Here $\lambda$ denotes the inclusion of the second layer. The class $z$ is unambiguous modulo $A$. Indeed the residual invariants are zero globally and the preimage of the ordinary local length-two Kummer condition in the last layer is exactly the length-one Kummer condition. The latter also follows by factoring through the cohomology of the abelian variety. If $z\in A$ take $z=0$ after changing $Y_2$.

Relative to a CM basis the action on $D_\gamma$ through length two is the semilinear action with its residual sign and the scalar $1+\lambda\eta(g)$. Here $\eta$ is a cocycle of type $\chi$. With $z$ lifted into the lower layer of length three using the basis and coefficients $0,\pm1$, the differential of that included lift equals $\lambda^2\eta\cup z$: ordinary carries have a factor $3\lambda$ and vanish. It follows that
$$
                    W=D-\eta\cup z
$$
is locally zero in cohomology, since the local $X_2,Y_2$ admit length-three Kummer lifts. It is globally zero in cohomology by restriction to the field splitting $\epsilon$, Brauer reciprocity and the prime-to-three index. Choose a primitive $g_0$ with $d g_0=W$. Enlarge $\Sigma$ to include its ramification and the initial data above, and ensure class group generators as in jet.md by adding good primes. Where new choices of local graph targets are needed use the original $X_2,V_2$ points as in §2.

## 5. One inert prime with a prescribed primitive

Choose a last $N$ prime $q$ with $\epsilon=\chi=-1$ and internal element $\tau$, so the local rotation is exactly zero. Require all old cocycles unramified, and Frobenius of order two on their data, except for a possible perturbation of the primitive described below. Include the fields of all characters in $H^1(G_{k,\Sigma},\epsilon\chi)$, the affine cocycles, the length-two data of §4 and the 3-primary ray field. Such an order-two lift exists over the chosen sign and internal element, since one adds successively extensions by 3-groups. Normalize the residual cocycles at that lift. In particular they vanish on it and $g_0$ vanishes there if both its defining cup terms vanish literally. For $z=0$ we require in addition
$$
                         g_0(\mathrm{Fr}_q)\ne0 .
$$
This prescription concerns a value of a local character after normalizing $\theta$ to vanish there. It is possible while fixing all the other data just listed.

Here is the calculation. Choose elements $n_j$ above the three individual internal rotations, trivial on both signs and with $\eta(n_j)=0$. The external length-two scalar can be killed independently because at the protected place it is ramified and the rotations are unramified. Choose an element $h$ with trivial linear data and $\eta(h)=0$ with $\theta(h)$ having top $1$ and $i$ coordinate zero. The extra scalar condition does not affect these affine readings by the sign independence. Put
$$
           w=\prod_{j=1}^3 [n_j,[n_j,h]].
$$
The element $w$ fixes all the first-layer affine data, including $\widehat\theta$, since the sum of the three bottom second differences is the common triple. It also fixes the length-two sixfold data. In lattice coordinates the value of $X_2(h)$ belongs to $R_0+\lambda R_0$ modulo $\lambda^2\mathcal M$ because its $i$ coordinate is zero. The sum of the three second differences on the first piece belongs to $3R_0$ (on the pole it gives a common bottom triple). On the second it belongs to $3\lambda R_0$. Thus it is zero there. The scalar length-two data, unrestricted residual scalar characters and 3-primary ray characters are fixed by the commutator. All of these calculations use only the chosen subgroup, on which the scalar length-two action and signs are trivial.

For $z=0$ the pair $(\theta,g_0)$ is an additive crossed homomorphism for the extended linear action
$$
 (v,s)\longmapsto \big(\rho_F(g)v,\ (\epsilon\chi)(g)s-\beta(g)\rho_F(g)v\big).
$$
On the rotation subgroup the extra coordinate of the second difference at index $j$ on $\theta(h)$ is
$$
        -\beta(n_j)\rho_F(n_j)(\rho_F(n_j)-1)\theta(h).
$$
This vanishes for $j=2,3$ and is nonzero for $j=1$: the vector representing $\beta(n_1)$ has nonzero first middle coordinate while $(\rho_F(n_1)-1)\theta(h)$ has nonzero first middle coordinate and zero pole. This follows directly by dividing $(\zeta_d-1)\lambda_d e_1$ by $\lambda^2$. Thus $w$ shifts the primitive by a nonzero scalar. Chebotarev using a chosen place now gives the assertion. The argument only fixes the explicitly listed data. An additional auxiliary 3-extension would require its own compatibility check.

At $q$ we can prescribe a nonzero residue of a scalar class
$$
    \xi\in H^1(k,\epsilon)
$$
with zero local class on $\Sigma$ and unramified elsewhere. Indeed the dual classes unramified off $\Sigma$ have zero local class at $q$ by the order-two prescription, unchanged by $w$. Use the Poitou–Tate comparison with zero conditions at $\Sigma$, unramified conditions elsewhere and relaxation at $q$. The local space at $q$ is a single ramification line since $\epsilon=\chi=-1$. This proves the claim.

Ramify the twist once at $q$, a cube on $\Sigma$, by the ray condition. All small scalar groups stay $\langle\gamma\rangle$ because their evaluations are zero. All $A,D_l$ gain precisely the independent class $\xi$, since all their new local conditions are the entire one-dimensional space, and their dimensions increase by one. In particular every $A,D_l$ now has even dimension $m+2$. All old pairwise intersection bounds hold up to one additional dimension. The old graph class is locally zero at $q$, so use the zero local point there. From now on protect $q$ also.

## 6. The scalar secondary test

Suppose subsequent silent twists give a length-three graph Selmer lift with the chosen old targets of §2 (allowed scalar changes as in jet.md) and zero target at $q$. Use the projection to $M$ to obtain $X_3$ and write $\eta'$ for the scalar in §4 after all changes. Then
$$
              Y=PX_3-\lambda\widetilde z
$$
reduces to a length-two Selmer lift of $\gamma$ on the scalar curve. Indeed this is the old scalar lift in local cohomology on $\Sigma$, up to the permitted scalar changes. Multiplication by $\zeta^j$ changes a length-two class by the included last layer applied to a multiple of its residual class. For $\gamma$ this is locally Kummer at the places where those scalar changes are made, since $\chi$ splits there and $\gamma$ is itself ordinary. At $q$ both terms give zero locally: $z$ has trivial unramified class and $P$ is exactly equivariant on the local decomposition group since the only internal element there is $\tau$. At new silent primes local cohomology vanishes. Elsewhere everything is unramified and of good reduction. The same argument applies at the level of local Kummer lifts through all needed lengths for the original graph class.

The differential of $Y$ is $\lambda^2 W'$ with $W'=D-\eta'\cup z$. Let $g'$ be a global primitive of $W'$, with ramification confined to the relevant places after the usual class group adjustment. If $\xi$ is in the primary radical on $A$, the secondary pairing $H_E(\xi,\gamma)$ is, up to a fixed unit,
$$
                         g'(\mathrm{Fr}_q)\ \xi_I .                    \tag{6.1}
$$
For the verification use the scalar length-two Selmer lift of $\gamma$ just obtained. Its obstruction through length three, tested on $\xi$, is the primary Cassels–Tate evaluation of that lift against $\xi$, hence the stated secondary entry. Use the global lift $Y$ and primitive $g'\cup\xi$. At $\Sigma$ the difference between the local and global primitives pairs a closed local character with $\xi$, whose local class is zero. The same holds at silent primes. At other good primes the local data are unramified. At $q$ use representatives with $\theta,z$ literally zero on the decomposition group; this is possible by the initial order-two normalization and preservation under $w$. The local cochain $Y$ is a coboundary as $P$ is exactly equivariant and $X_3$ has zero local target. The only contribution is the primitive, an unramified character there since $\epsilon\chi$ is trivial and $q$ is inert on $\chi$. This proves (6.1). In particular, if $z=0$ the nonzero value of §5 works independently of all further silent twists.

If $z\notin A$ at the pre-$q$ stage, its class remains independent of the enlarged $A$ since the additional class ramifies at $q$ while $z$ does not. The value in (6.1) can be shifted by further first-order silent changes. Here is the exact variation. For a silent change of scalar $J$, the primitive difference can be taken to satisfy $dG=-J\cup z$. Also take $d g_{z,\xi}=z\cup\xi$. These primitives exist because every local cup here vanishes in cohomology: $\xi$ is locally zero at the old places and $z$ is locally zero at $q$. Use the usual class group adjustment, including good primes in $\Sigma$ in advance, to take no further ramification. Reciprocity for the closed degree-two cochain
$$
                    G\cup\xi-J\cup g_{z,\xi}
$$
shows that the change of (6.1) is a fixed nonzero multiple of the ordinary primary increment for the two characters $z,\xi$ at the silent primes. To see the local terms without sign ambiguities, restrict to the extension splitting $\chi,\epsilon$. At the old places and $q$, $J$ is locally zero literally, and $\xi$ is zero at all those places except $q$. At each new silent prime $z,\xi$ are literally zero over the splitting field, leaving only the valuation of $J$ paired with the Frobenius of $g_{z,\xi}$. The remaining places give zero by unramifiedness. The prime-to-three restriction simply multiplies total local invariant sums by a unit. In particular an elementary commutator of two residual evaluation vectors gives the exterior-product increment on $z,\xi$ of neighbor.md §3, irrespective of whether $z$ itself belongs to a Selmer group.

## 7. Joint prescription

First solve the graph lifting problem through length two, using jet.md with the exact choices up to the allowed local CM powers. The two exceptional calculations of §3 apply. The projected scalar $c$ is now in the radical on $A$. For subsequent silent first-order variations we keep this possible by requiring the commutators to have **both** arguments in the kernel of $\widehat\theta$. Indeed they then act trivially on all the first-obstruction primitives for the graph, so the argument of jet.md §5 still supplies the lift through length two with its permitted old targets. Equivalently the added first obstruction on the quotient by the old transport freedom is zero. A single order-two lift on all the required finite data and the products of the commutators may be used.

Arbitrary alternating additions on the space of scalar $\epsilon$-characters modulo $c$ are available in this way. The only common $\epsilon$ quotient of the affine translations is $i$ since the three rotations generate all middle and bottom differences. Thus restrictions of independent $\epsilon$ classes modulo $c$ to the indicated kernel are independent. In the case $z\notin A$, include $z$ in this space even though it is not a Selmer class.

Choose the row of the auxiliary scalar $\xi$ on $A$ to vanish. Simultaneously make the value of (6.1) nonzero: it is already so when $z=0$, and otherwise use the independent entry on $\xi,z$ as above. On each $D_l$ require the resulting $\xi$ row **not** to vanish. This is possible since each $D_l$ has dimension $m-O(1)$ modulo $A+\langle z\rangle$ by the old intersection bounds. A uniformly chosen extension of the functional already prescribed on $A+\langle z\rangle$ fails a given test with probability $O(3^{-m})$.

It remains to choose the unrestricted alternating form on the quotient of the scalar space by $\langle c,\xi\rangle$. Apply §4 of neighbor-no-permutation.md to $A/\langle c,\xi\rangle$ and the images of
$$
        \ker(C_{D_l}(\xi,-))/\langle\xi\rangle
$$
using the now fixed rows on $D_l$. These embed since $c\notin D_l$, have even dimension $m$ and bounded pairwise intersections. The simultaneous nondegeneracy there is exactly the required radical on $A$ and nondegeneracy of every $D_l$, by removing one hyperbolic plane on each $D_l$.

For all graph lifts from length two onward include the scalar primary representatives and primary primitives in the protected finite data, as well as $g_{z,\xi}$ if needed. The upper commutators in jet.md §6 involve an inertia element at an earlier fresh prime and therefore do not change these data. At an order-two lift all the corresponding increments vanish. Hence the primary prescriptions and the nonzero value in (6.1) persist. In particular one obtains the length-three lift used in §6 and can go to any fixed further precision. This argument uses elementary commutators only at the first level; the higher commutators are not required to vanish on the original affine group unless that is explicitly part of the fixed data.

## 8. Extraction

Projection of the length-three graph lift to the scalar curve shows $H_E(c,\gamma)=0$. On that curve the two primary radicals have dimensions two and one. The nonzero pairing $H_E(\xi,\gamma)$ consumes a dimension on each side in the graded piece $K_2/K_3$ of second-skew.md. Thus $K_3$ has dimensions at most one and zero, so vanishes by the parity of all successive graded pieces. The image of $c$ lies in this zero space. Also the scalar 3-primary groups are killed by three: a nonzero image of $\lambda^2$ would contain a nonzero element killed by $\lambda$ since this endomorphism on the two finite grades is nilpotent. It would give a nonzero $K_3$.

The arithmetic of $C_l,D_l$ in §5 of neighbor-no-permutation.md gives $\Sha(T_1)[3^\infty]=0$. The dual groups on $T_0$ are killed by $\lambda$ on the two grades since their images on the other side vanish. Thus both sixfold grades have bounded exponent via the two lattice inclusions: $3$ factors through the opposite $T$ grade, so $3^2$ kills either group. Both graph grades have bounded exponent too since the graph inclusion is an isogeny through which multiplication by $3$ factors in either direction. One may take $3^3$ on the graph. These exponents are unaffected by the subsequent higher changes just described. The finite extraction at the end of jet.md now applies. In particular the two projections of the graph point realize the compatible scalar and sixfold Kummer requirements.

## 9. Limits requiring care

There is a refinement of §1 allowing prescribed old sixfold Kummer lifts. Use the first step of jet.md for $\theta$ in place of its ordinary primary row. Allow the old transport powers of $\zeta$ where $\chi$ splits. In testing the top obstruction modulo those powers, a shared nonzero relation with the scalar primary row of $c$ would still give
$
                      y=i z+L\theta
$
up to scaling on $i$, with $z\in A$ and $L$ equivariant self-adjoint, by the same exterior-product argument as in neighbor-no-permutation.md §6. Although $y$ is now tested among more general global classes, at the final auxiliary $Q$ primes it must still be ordinary Kummer. This follows from jet.md §8: the inertia action there is a primitive cubic CM scalar, all local 3-primary torsion is killed by $\lambda$, and $\chi$ splits. At such a prime $\theta$ is locally zero and a pure $i$-axis Kummer must vanish by the choice of $Q$. The prescribed tests therefore force $z\in\langle c\rangle$, so the scalar row contributes zero. The remaining self-adjoint entries lift or are excluded at the protected $\Gamma_2$ place as in neighbor-skew.md §7. This is exactly the compatibility needed for §2 with specified old points through length two. For subsequent graph steps choose the actual old sixfold points, up to the allowed powers, when lifting the local pair in §2. Distinct lift choices there differ by the inclusion kernel and do not change either projection.

This refinement concerns the precision of the old targets. It does not produce the geometric inputs ensuring those targets lie in any separately required image subgroup. The construction also requires an audit if additional nonabelian auxiliary fields are imposed, particularly at the prime of §5, since the prescribed commutator must preserve any such conditions. No assumption is made that this subgroup captures every surface, or that the old marking, compatible local targets and separate Prym inputs have already been constructed. A full independent audit of the simultaneous steps remains necessary.
