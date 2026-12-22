# C10. Primary annihilation against every lower test on one common twist

Use the assumptions and arithmetic parameter of C26/pair.md, the signs and lattice of C10/twosign.md, and the local constructions below. The ordinary projected point on the exchanged pair is the one in pair.md §1. Denote its product Tate lattice by $T_P$, with inclusion $i:T_P\to T$ and adjoint $p:T\to T_P$ for the product polarization. Thus $p i=3$. The first inclusion identifies the first pair module with $U$, and the adjoint on the first layer is projection to the upper via its two evaluations.

**Conclusion.** In addition to the simultaneous mark, exchanged projection and ranks in C26/pair.md one can require
$$
                      B_A(A_U,\eta)=0.                           \tag{1}
$$
Here $B_A$ is the primary obstruction pairing on the first Selmer of the original fivefold with the sign carrying the mark, and $A_U$ uses the full inverse first local conditions at every place. The two signs remain independent. Only the rank conclusions use the finiteness assumptions there. No assertion of annihilation against all middle or upper tests is made.

## 1. Comparing the pair point with the mark

Let $Z$ be the global length-two pair Kummer of the actual point, with first cocycle literally $p\eta$. Locally let $Y_v$ be a length-two original Kummer with first cocycle literally $\eta$. Use representatives adjusted by lifted coboundaries to have these properties. The local classes
$$
          \delta_v=(Z-pY_v)/\lambda
                 \in L^0_{B,v}\pmod {pL_{B,v}}                 \tag{2}
$$
are well-defined modulo the projected opposite first local condition. Indeed the difference has zero first cocycle and is Kummer, so division gives a first Kummer by the bottom-layer property of the local sequence. This applies also to changes of $Y_v$ preserving its first cocycle. The ordinary opposite product condition $L^0_{B,v}$ contains the projected original condition $pL_{B,v}$.

For every $x\in A_U$ one has up to a fixed common sign
$$
       B_A(x,\eta)=\sum_v\operatorname{inv}_v
                            \langle x_v\cup \delta_v\rangle_P .  \tag{3}
$$
Here the cup is on the pair with its product polarization, under the first-layer identification. To verify the cochain statement take an arbitrary global cochain lift $X$ of $x$ on the pair through length two. Then $d(iX)/\lambda$ paired with $\eta$ is the pairing of $dX/\lambda$ with $p\eta$. Its global primitive can therefore be taken to be the length-two Weil cup of $X$ and $Z$, using the sign identifying the bottom-layer pairing with the first pairing. At each place choose an original Kummer lift $X_v$ matching $ix$ literally on reduction. The local correction is the length-two cup of $X_v-iX$ with $Y_v$ under the same convention. The contribution from $X_v,Y_v$ vanishes by local duality. The remainder is the cup of $X$ with $Z-pY_v$, proving (3). This also explains the quotient in (2), since the inverse and projected opposite local systems are exact orthogonals by adjunction. Consequently it suffices to find a class in the ordinary global opposite pair Selmer with local classes (2) modulo the stated subspaces. At any place where the inverse lower and ordinary pair conditions coincide, (2) is zero in this quotient.

## 2. Choice of representatives in local comparisons

The ordered points before correcting signs have coordinates $(bXY,bX^3)$ and their conjugates in the equations $y(y+bT)=x_E^3$. Their first readings use the tangent function $y$. We record why a comparison of two different local outputs can be made using the same first-division conventions.

Over the ordered cyclotomic field a choice of first division point for this isogeny is equivalently a choice of cube root of $y$. Indeed on $E_a:y(y+a)=x_E^3$ the divisor of $y$ is three times $(0,0)-O$, and the pullback of this latter degree-zero divisor along $\lambda$ is principal since the dual kernel contains $(0,0)$. Thus there is a function $g$ with $g^3=y\circ\lambda$, normalized by the leading coefficient at infinity for the parameter $x_E/y$, which gives leading term $1/(\lambda (x_E/y))$. Translation by the kernel acts by the nontrivial cube roots, since $y$ is not a cube on the curve. For the points in question the desired choice is
$$
                             \sqrt[3]{b}\, X .
$$
Use the same root of the fixed coefficient on all local outputs, for both coordinates with their respective coefficients. These choices extend at $X=0$ by the complementary cube root $\sqrt[3]{b^2}\,Y$ for $y+bT=b^2Y^3$, using the product relation. Changing the scale by $c$ multiplies the chosen cube root by $c$, compatibly with the curve isomorphism. Under a negative cyclotomic automorphism the sign of the division map changes, giving the corresponding negation of the division point. These statements also follow directly by the leading normalization of $g$.

Choose a sign complement in the line group containing the chosen lift of the simultaneous negative involution at three. Such an involution exists in the local line group since the positive part is a three-group. Enlarge to a Sylow two-subgroup globally. Represent the inflated mark by a cocycle vanishing on this complement, possible by coprimality. Choose roots of the two coefficients equivariantly for the complement, possible by averaging on their affine spaces over $\mathbf F_3$. The two coefficient roots are in the line field after the signs by the line characters. With the signs of the points chosen for their marked projections, these first divisions yield the literal cocycle $p\eta$: the restrictions agree on the sign kernel by the tangent calculation, and both vanish on the complement. Equivalently work first over the ordered cyclotomic field and descend the ordered pair by the signed permutation, averaging over the sign group. First-division choices differing by a kernel vector give exactly the corresponding first coboundary, so the compatible choice just made is available in this descent. Second divisions need no such choice since changing them adds only a bottom-layer coboundary.

In particular comparisons made at the same local point, or at two points related by the indicated simultaneous negative involution and scaling, hold also for the literal-first-cocycle convention in (2). They persist for points sufficiently close to the given ones. To check this last statement, identify the scalar curves in a local cube class by a continuously chosen scaling, and use the finite étale division maps. The chosen first division continues by the displayed roots. Nearby points differ by a sufficiently small point admitting division twice in the formal group, and the first divisions agree with that continuation. This proves local constancy of the required cohomology comparisons.

## 3. The numerator place $F=\mathbf Q_3(\zeta)$

Suppose $v_3(u)>0$. Use the ordering of wild.md, with $\psi=[\zeta]$, $\alpha=0$ and $L=\langle\psi,u_0\rangle$ where $u_0$ is the unramified line. Write $\iota$ for the chosen simultaneous negative involution. On this split completion identify the two signs using a fixed $\zeta$, and view the classes as exponent characters. Both $\psi$ and $u_0$ are invariant under conjugation of the argument by $\iota$: for $\psi$ this follows from the abelian ninth cyclotomic extension. By wild.md the quotient in (2) is
$$
                   (L\oplus L)/\langle(\psi,\psi)\rangle .
$$
We show that for suitable local inputs of the pair construction the two branches give the **same** class in this quotient.

Start with the two ordered values $X=(x,1)$ where $x\in\mathbf Q_3$ is sufficiently small, and
$$
    T=\zeta-x^3/2,\quad
    bY^3=(\zeta+x^3/2,-\zeta^2-x^3/2).
$$
The notation in the second formula uses the two ordered coefficients. The required cube roots exist since their classes are $\psi,-\psi$. The second point has $X'=(-1,-x)$, the same $Y$, and $T'=-\bar T$, where bar here means cyclotomic conjugation. Choose the two coordinates of $Y$ to be negative conjugates of each other. Thus after scaling by $-1$ the outputs are related by $\iota$, including ordering exchange. The first branch has class $t=\psi$ and the second $t'=-\psi$, so both are admissible. The opposite module has action by negative interchange under $\iota$. It follows from §2 that if the first discrepancy is $(d_2,d_3)$ then the second is $(-d_3,-d_2)$ in the quotient. It suffices to show
$$
                            d_2+d_3\in\langle\psi\rangle.          \tag{4}
$$

Here is the second-digit calculation, using the first neighbor and basis of wild.md §§2–3. Scale signs by a common unit so the first image of $\lambda Y_v$ there is $Q(\psi,0)$. In the basis $x_2,x_3,Z,E,Y$ its three coordinates $x_2,x_3,Y$ are, modulo $\lambda^2$, the negatives of the adjoint readings on $w_2,w_3,w_1$, respectively. Indeed for $a\in T$, if $\lambda a$ has these coordinates $a_2,a_3,a_Y$ and $Z$-coordinate $a_Z$, then
$$
  \langle a,w_2\rangle=-a_2,\quad
  \langle a,w_3\rangle=-a_3,\quad
  \langle a,w_1\rangle=-a_Y-3a_Z.
$$
Choose the Hermitian form linear in the first argument. Consequently
$$
          a_2+a_3+a_Y=\lambda\langle a,q_C\rangle\bmod\lambda^2 .
$$
For the local mark put $\gamma(g)=\langle\eta(g),q_C\rangle\bmod\lambda$. It is additive on $G_F$, since the displacement of $q_C$ is on $w_2-w_3$, annihilated by the equal upper readings there. It is anti-invariant under $\iota$ because the mark cocycle is equivariant and $q_C$ has middle sign $\sigma$. If the chosen lifts of the ordered Tate generators introduce lower terms into the action on $q_C$, anti-invariance still holds modulo $\langle\psi\rangle$, by the upper readings. This weaker conclusion suffices.

For the $Y$-coordinate, take the torsion lift on the ternary block with first reading $(0,0,\psi)$. It exists because its first digit is $\psi$ times an invertible triangular matrix. Its second $Y$-coefficient is $R+\psi^2/2$, where $R$ is the second digit of the reference elliptic curve as in wild.md §3. Indeed the $Y$-row agrees modulo $\lambda^3$ on this torsion computation with that of the first pure axis on the vector with first $Y$-entry one: the adjoint relation differs by $3a_Z$, and the first digit on the chosen lift has $Z$-entry zero. In more detail the pure projection of the torsion generator has coefficient $1+3a_Z$ up to sign, and multiplying by $(\rho\zeta^{-\psi}-1)/\lambda$ makes the extra term zero modulo $\lambda^2$. Any other local lift with the same first cocycle changes this second $Y$-coefficient by a multiple of $\psi$ by wild.md (2).

For the actual pair points in these same neighbor coordinates, specialize $x=0$ by §2. The first is first-kernel torsion on the axis of shift $-\psi$, so its second digit is $-R-\psi^2/2$ modulo $\langle\psi\rangle$. The other normalizes to a point of $E_*[3]$ with ordinate $\zeta^2$ before the sign choice, since $X_3=1$ and its coefficient times $T$ is a cube. Its second coefficient is a multiple of $S_0$ modulo $\langle\psi\rangle$, using the curve expansion in wild.md §3 and the first reading $\psi$. Here $S_0$ is anti-invariant, as its Kummer parameter is rational. The pointwise quadratic terms cancel in the sum. Thus up to common sign the sum of the two discrepancies is
$$
                  c S_0-\gamma\pmod{\langle\psi\rangle}
$$
for a scalar $c$. This is anti-invariant modulo $\langle\psi\rangle$, whereas the sum belongs to $L$, on which conjugation is trivial. This proves (4). The common class is represented by an opposite pair Kummer on both branches, and its negative-ordering component can be taken zero by (4).

## 4. The remaining local prescriptions

Use C26/matching.md §§1–3. Thus the initial totally imaginary field $k_0$ has degree eight, is disjoint from the line field, and has three-adic algebra
$$
                  K_0\times K_0\times F.
$$
The cubic $K_0$ is $\mathbf Q_3(\zeta_9)^+$ at a numerator and $\mathbf Q_3(\sqrt[3]{3/2})$ at a denominator. At every completion over the two cubic factors take exactly the neighborhoods in that note of $X=0,bY^3=T_0$, with $T_0=1$ or $q$, respectively. Use the same inputs over $F$ at a denominator, with split final branches. Over $F$ at a numerator use §3 with split final branches. In each case (2) is the restriction of a single local class $y_v$ over the respective completion of $k_0$. For the cubic completions and the denominator this follows by comparing both the actual pair point and the original local mark lift to the same limiting data as in §2 and matching.md §3. At a numerator over $F$ use (4) and choose the representative with negative-ordering coordinate zero. In all cases we can take $y_v$ in the ordinary opposite pair Kummer condition at the limiting scalar (either branch over $F$ in §3).

At active poles use the all-zero scalar prescriptions and equal readings of marking.md §1, over one unramified degree-eight completion of $k_0$ and a single local interpolation field of degree eight. The two final branches split. We obtain (2) by prescribing there the unramified value
$$
                    c R_v w_3,\qquad R_v=(\#\kappa_v-1)/3\bmod3
                                                                  \tag{5}
$$
over $k_{0,v}$, where $c$ is the common unit from marking.md. Indeed on the pair the first Kummer of the good axis is zero on the mark, and the projected opposite top consists precisely of the ramified second-axis line. A local original Kummer lift of the mark can be chosen with zero second unramified reading on the good axis. To check this, use the first-kernel torsion and coboundary construction in stopping.md at that pole. The invariant first-kernel vector chosen there has zero upper reading on the good axis, so its projected point on that axis is zero. The other pure axes project to zero there as well. Lifted coboundaries have zero Frobenius readings through length two since Frobenius is the identity to this precision. Thus (5) follows from the second readings of the actual pair point. At $p\equiv1\bmod9$, (5) is zero. The restriction of (5) to the interpolation field has the correct factor of its residue degree.

At all other original finite places outside three prescribe $y_v=0$. Here is why no nonzero correction is required there.

* At numerator primes away from three take a single unramified degree-eight completion of $k_0$ and the nonzero unramified scalar prescriptions of C26/matching.md §4. Both resulting scalars admit full unramified upper condition by stopping.md. This is the whole projected condition by the pair axes of good reduction. Thus the inverse lower and ordinary pair conditions agree. For the existence when $\psi=0$, one may also note that at most $(Q+1+2\sqrt Q)/3+3$ residue values $x$ make $1-x^3$ a cube including zero, by the Fermat cubic point count over the residue field of cardinality $Q=p^8$. The same holds for $1+x^3$, so the two bad sets do not cover the field.
* Away from three, the numerator and active poles, take unramified scalar classes on the original old set. After splitting both signs by an extension of degree prime to three, the pure axes have good reduction: $q$ has valuation divisible by three and so does $P$, by $q=(1+P)^2/P$. For the mixed factors $X=(\lambda+D)/(\lambda-D)$ is a unit. Indeed when $v_p(u)<0$ both numerator and denominator have the valuation of $D$, and at a unit use $\lambda^2-D^2=-12u^3$. At two with $u$ a unit the two factors each have valuation one by the dyadic check in result.md §11. In the normalized equations $y^2+3Yxy+y=x^3$ one has $Y^3=1+X^{\pm3}$, with discriminant $27X^{\pm3}$ a unit. The required cube roots are unramified: use
$$
      (\lambda+D)^3+(\lambda-D)^3=-24\lambda(1-3u^3).
$$
Their valuations are divisible by three and so is the valuation of the normalizing coefficient. Thus all rational Tate factors are unramified after the sign extension, and hence the whole lattice is. The inverse condition on $U$ is unramified since inertia acts trivially on the residual module. This gives the ordinary pair condition. The equality descends by restriction and corestriction.
* At any extra good scalar ramification site with involutive or trivial line Frobenius the inverse and ordinary pair conditions agree too. Pass to the unramified extension of degree at most two splitting the lines and signs. Scalar inertia has image of order three and fixes just the first-kernel torsion on the twisted three-primary torsion. The Kummer condition thus has injective inertia reading. The two pair axes give all lower inertia readings, and their graph supplies the full inverse lower condition because the residual full module is trivial over this completion. Descend as before.

At archimedean places the three-primary conditions are trivial.

## 5. Globalizing the prescribed correction

Apply marking.md §§2–3 over the initial field $k_0$, using the two summands $N_+,N_-$ defined there, and the old prescriptions of §§3–4 above. Include in the old set the optional parity prime, chosen split in $k_0$ with involutive line Frobenius of signs $(-,+)$, and prescribe zero there. One can choose this rational prime before choosing $k_0$. The following checks are needed in addition to marking.md.

For the two Poitou–Tate equations the only inflated tests are still $\alpha,\psi$, respectively, by disjointness. The active-pole contribution (2) there is multiplied by the common degree eight and by the common unit $c$, so is zero. At any numerator place over three, $\alpha=0$ and the negative-ordering coordinate of $y_v$ is zero over $F$; over $K_0$ the character $\psi$ is zero too. At a denominator, $\psi=0$ and the positive-ordering coordinate of $y_v$ is orthogonal to $\alpha$: indeed the projected marked first reading is $(\alpha,-\alpha)$ and $y_v$ is in the ordinary opposite pair condition. The two pair tests are exact duals for the product pairing. This proves the vanishing of both old terms on the inflated tests.

Choose one degree-one prime of $k_0$ of each of the two auxiliary kinds of marking.md §2. Absolute degree one is possible by Chebotarev over $k_0$, since the primes of higher absolute residue degree have density zero. The two primes can lie over different rational primes outside the original set. The steps in (1) of marking.md then give the two required global characters over $k_0$, with the positive one also vanishing at the negative auxiliary prime. The construction of degree-one local pairs in C26/auxiliary.md §2 uses only the single chosen completion for each, which is $\mathbf Q_p$. Use split interpolation roots and the same ramified scalar class on both final branches over every such root there. The other places over those rational primes may use ordinary unramified data and need no added condition on the characters. Impose negative ordering sign at the unique designated output prime by the change of order three at the positive-cyclotomic auxiliary prime, as in C26/auxiliary.md §3. The two characters vanish at the designated prime by the argument of marking.md §3. In detail, the only additional potentially nonzero terms in the reciprocity calculation for the positive-ordering character cupped with $[T]$ are above three. At the cubic numerator places $[T]=0$. At the remaining numerator places the character is in $L$ and $[T]=\pm\psi$, giving zero. At a denominator $[T]=\alpha$, already checked orthogonal.

Consequently the restriction of the two global characters to the final field lies in the ordinary opposite pair Selmer and has precisely (2) at every place in the indicated quotient. Equation (3) proves (1).

## 6. Simultaneity and scope

The local inputs can all be imposed before the final ray specialization. Use the degree-eight interpolation of C26/degrees.md. At three use exactly one nonsplit quadratic output over the sixteen interpolation roots over the cubic completions, as in C26/matching.md. The mixed parity is odd there and even in total elsewhere. All new auxiliary ramified classes come in equal pairs and therefore change neither parity. The order-three change to control the designated ordering sign leaves all these classes unchanged. The order-two option at the original parity prime changes the distinguished parity and neither designated sign. Choosing the required option gives the same rank conclusions as C26/pair.md, on the single scalar just used in (1). The field degree here is $128$.

The obstruction remaining after (1) is a functional on $A/A_U$. Control of the full primary lift still requires testing the zero-upper middle quotient and the actual projected upper image. Later lift and Kummer stopping questions remain even if this functional vanishes.

## 7. Consequence on the first principal neighbor

The proof gives a **global length-two Selmer lift of the image of the mark on the entire first principal neighbor**. This includes the ternary component $Y\psi-E\alpha$ up to the common normalization, and, on the product of the distinguished pure axis and the normalized mixed factor, the readings $\psi$ and $e_2\psi$ up to the prescribed signs. In particular the distinguished projection itself has a global length-two Selmer lift without any rank or finiteness assumption. The observation about the distinguished projection is due to C26.

Here is a direct proof controlling all components at once. Let $y$ be the global opposite pair class just constructed. The corrected pair lift
$$
                           Z'=Z-\lambda y
$$
is globally in the length-two Selmer system. At every place change the chosen local $Y_v$ by $\lambda$ times an opposite first local Kummer to achieve $pY_v=Z'$ through length two, initially up to a bottom-layer coboundary. This is possible by (2) and the construction of $y$. Make equality literal as well: the adjoint map on first coefficient spaces is onto, so the primitive of such a bottom-layer coboundary can be lifted to an original first vector. None of this changes the literal first cocycle $\eta$.

In the neighboring lattice $T'$ use the two axes $x_i=w_i/\lambda$ and the plane
$$
             Q=\{(b+c,b-c,0,-c,b)\}
$$
of wild.md. The isogeny to the neighbor is induced by $\lambda:T\to T'$, with the corresponding coefficient sign twist. Its first image is $Q$ and projection of $Q$ on $(x_2,x_3)$ is an isomorphism. For a fixed first value $a\in M$, the images in $T'/\lambda^2T'$ of all lifts in $T/\lambda^2T$ are thus a coset of $\lambda Q$. Their two pair coordinates determine the lift in that coset uniquely. By the coordinate computation in §3 these coordinates are the negative of the two adjoint readings, through length two.

For each Galois element take the unique such image for $a=\eta(g)$ with pair coordinates prescribed by $Z'(g)$. These images form a global cocycle by uniqueness, equivariance and the two given cocycle laws. They are locally the images of the adjusted $Y_v$, so are Kummer at every place. This proves the neighboring assertion. Project onto the ternary block and use the integral map to the distinguished and normalized mixed product of wild.md §2 (multiplication by $\lambda$ from $D'$ to $D_0$). On the first layer it kills $Z,E$ and sends $Y$ to $-(w_1/\lambda+e_2)$, proving the remaining assertions.

The correction by $\lambda y$ is a Selmer correction. It has not been proved to be a Kummer of a global point. The uncorrected pair itself remains globally Kummer on the same twist.
