
# Independent trace shifts from two kinds of collapsed flexes

This is a geometric extension of cyclic-induced §3. Work in its scalar case ($U$ a cube), so all flexes of the untwisted Hesse model are rational over $K=k(\zeta)$. No claim of local solubility of the companion or of a Selmer argument is made here.

Use its notation $w$, $L$, $J$, $Q$, $\nu:J'\to J$, $R\in\ker\nu$, and the ordered lift variety $V$ of triples summing to zero modulo diagonal translation by $\ker\nu$. Keep the orientation of the binary triple, so $V$ covers simple oriented sections with group
\[
 D=\mathbf F_3\oplus\mu_3.
\]
In geometric coordinates the generators are $C(Y)_i=Y_{i+1}$ and $D_1(Y)_i=Y_i+iR$. They commute modulo diagonal translation, and indeed act over $k$ as the indicated group scheme. We use precisely the two characters of this cover as $(c,d)$, choosing the orientations accordingly. The second agrees up to sign with the character denoted $\gamma$ in cyclic-induced. Write $(c_0,d_0)$ for the characters of any fixed simple oriented section over $k$. There is such a section consisting of the orbit of the flexes on the distinguished axis, with cyclic permutation by $w$.

Fix
\[
    \Delta=(\Delta_c,\Delta_d)\in H^1(k,D).
\]
Assume both components, after restriction to $K$ and Kummer identification by $\zeta$, are norms from $KL/K$. We can prescribe simultaneously
\[
           \operatorname{cor} c=c_0+\Delta_c,\qquad
           \operatorname{cor} d=d_0+\Delta_d                         \tag{1}
\]
on a new oriented section over a degree-16 vertex field, allowing first a base enlargement disjoint from any previously fixed finite data, of degree prime to three. In (1) restriction to the enlarged base is implicit.


Take two independent $A_4$ extensions with common cubic subfield $L$, independent also of any fixed auxiliary fields over $L$. For instance choose a pair of independent primes split over $L$, and for each use the quotient of an element by its cyclic conjugate, with valuations $(1,0,0)$ on the chosen triple before taking the quotient and zero on the other triple and at prescribed primes. The quadratic spans are the two independent augmentation planes. Thus the compositum has group $(C_2)^4\rtimes C_3$ acting on the sixteen points $\Omega$ of the translation group. The cyclic factor fixes the point $0$ and has five orbits of length three elsewhere. Let $k'/k$ be the fixed field of this cyclic factor.

Take the product indexed by $\Omega$ of the lift varieties, using permutation descent. Divide by the subgroup
\[
               H_0=\ker\left(D^\Omega\to D\right)
\]
of translations of sum zero, and prescribe the torsor of the remaining quotient by $(c_0,d_0)+\Delta$. This means the twist on which the displacement of the ordered lifts has the specified sum, with the sign of the twisting action chosen accordingly. Over the simple locus this is the finite cover imposing (1) on sections over $k'$, since the sum is precisely the Shapiro formula for corestriction.

The key point is the following calculation on the compact product. Pass temporarily to $k'K$. At a coincident triple on the untwisted $J$, take a flex $P$ and choose a lift $y$ with $\nu y=P$. Then $3y=aR$ for some $a\in\mathbf F_3$. Every $a$ is available: the homomorphism from $J[3]$ to $\ker\nu$ given by this formula has kernel $\nu(J'[3])=\langle Q\rangle$. Write
\[
                   Y_i=y+z_iR,\qquad \sum_i z_i=-a.
\]

Modulo diagonal translation these lifts are individually defined over $KL$ in the untwisted coordinates: changing $y$ by a multiple of $R$ has no effect. The difference $CY-Y$ has entries $(z_{i+1}-z_i)R$, whose linear coefficient is $z_2-2z_1+z_0=-a$. Thus the stabilizer of this point is the line $(1,a)\subset D$. In its tangent plane the generator acts with weights $1,-1$ because the linear part is cyclic permutation on the sum-zero plane. In particular one need not restrict to the flexes with $a=0$.

At vertex zero choose a lift of the initial simple section. At the remaining vertices use coincident triples, taking their conjugates within each cyclic orbit, with $a=0$ on at least one orbit and $a=1$ on all others. These are available by the preceding computation after splitting $L$, and their descent over a cyclic orbit is the actual descent of the lift variety. The sum of their individual stabilizers surjects onto $D$. The product therefore determines a rational point of the twisted quotient over $k'K$, because the discrepancy at zero and the specified twist can be absorbed by stabilizers.

Here are details ensuring that this point gives index prime to three on a smooth model. In the formal neighborhood use tangent eigenparameters $z_j,z'_j$ with opposite weights at each collapsed vertex, chosen by averaging and transported by the cyclic descent. The stabilizer in $H_0$ imposes separately zero sum of exponents at each of the two slopes. The formal germ of the quotient is the quotient by precisely this stabilizer, since distinct translates of the point give disjoint germs. First put $z'_j=0$. The invariant coordinates for each slope $a$ are
\[
          U_j=z_j^3,\qquad R_a=\prod_{j:a_j=a}z_j,\qquad
          R_a^3=\prod_{j:a_j=a}U_j.
\]

The remaining descent permutes the $U_j$ cyclically on each orbit. On $R_a$ it acts by the corresponding coordinate of $\Delta$ in the basis $(1,0),(1,1)$, up to an overall inversion. Indeed the translations needed to correct the twist sum to the corresponding displacement, and changing their placement has no effect on the invariant product. At the simple vertex the displacement is exactly the prescribed pair $(c_0,d_0)$, so cancels that part. Both resulting characters are norms by assumption. Choose nonzero values for the $U_j$ in conjugate triples, with product over each slope equal to the cube of a vector in the prescribed eigenline, using the norm from $KL$ and setting any excess triples to one. Multiplying the chosen $U_j$ by $s^3$ and the chosen $R_a$ by $s^{\#\{j:a_j=a\}}$ gives an arc through the point. Replace $z'_j=0$ by $z'_j=b_j z_j^2$ with free conjugate coefficients. This respects the weights and permits the generic point to avoid the collision locus, since a nonzero formal series remains nonzero for generic $b_j$. One can choose the coefficients simultaneously, by density in the restriction of scalars. At vertex zero retain the simple section. Thus the generic point lies on the free simple locus and the arc lifts by properness to a smooth projective model. Its centre has degree prime to three.

Finally the Bertini and Hilbert irreducibility step of cyclic-induced §3 applies. The section and its sixteen conjugates may retain the full geometric translations of sum zero on both coordinates on passing to the base enlargement, by the geometrically integral ordered product above the simple locus. Any fixed finite list of additional proper closed conditions on these sections can be avoided. The degree of the vertex field over the enlarged base remains sixteen.
