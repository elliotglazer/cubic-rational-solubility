# A second neighbor, an exponent bound, and a third-layer variation

Proof for audit. Read with fano-middle-interpolation, fano-symmetric-row, fano-neighbor, fano-secondary and fano-interpolation. We treat the rotation group $V=\mathbf F_3^3$ with independent sign $\chi\ne1$ and the first neighbor $J'$ with
$$
       M'=J'[\lambda]= E\oplus\chi\langle u,v\rangle,\quad
       f'_g u=-a_g+c_g u,\quad f'_g v=c_g v,\quad
       f'_g m=A_gm-(a_g,m)v .
$$
These use the sign convention $(u,v)=1$ and apply to the first digit over $K=k(\mu_3)$. In other words, $B=\theta=0$ in the neighboring analysis, so the isotropic line $v$ is stable even modulo $\lambda^2$. Indeed stability over $G_K$ suffices by the gauge of fano-neighbor §1, or the semilinear formula on the full group. Retain the availability of all middle matrices over $L=k(\mu_3,\text{lines})$, the initial Brauer–Manin and local inputs, and finite three-primary Tate–Shafarevich groups for the varieties used. All results below are under these assumptions.

The method here permits arbitrary primary radical dimensions. It reduces the residual obstruction to one secondary self-adjoint test. It does not assume that test vanishes.

## 1. The exponent bound

On $J'$ take a second neighbor, using **the line $v$**. Write
$$
                  J'\xrightarrow{q}D_2\xleftarrow{r} J'' .
$$
Thus $q$ has kernel $\chi v$, the lattice of $J''$ replaces $v,u$ by $\lambda^{-1}v,\lambda u$, and $q\widehat q=r\widehat r$. The argument of fano-neighbor §1 gives Galois stability and self-duality. For clarity, one chooses the hyperbolic lifts with first digit on $v$ preserving its line, and the second-order off-line coefficient toward $u$ then vanishes by the norm condition. The two outer lines in the neighbor reduction become trivial characters. The middle is already trivial. Hence **all five coordinates of $J''[\lambda]$ have trivial Galois action**.

At a fresh good prime of negative sign with scalar ramification, the first positive condition on $J''[\lambda]$ is zero. One can see this from the absence of locally rational $\lambda$-torsion on the target $J''^\chi$, since scalar inertia makes all locally rational primary torsion lie in the first layer. Previously this was the unramified condition. Thus identity-line inert pairs followed by inert axial pairs kill the whole positive Selmer of $J''$. Identity-line tests first reduce to inflations from the rotation space as in fano-independent §3, and the three axes then kill every such class. These are the same primes already used for the other scalar systems. We require
$$
                  \operatorname{Sel}_\lambda(J'')=0.                 \tag{1}
$$
At subsequent active split sites this particular zero requires care, as discussed in §2.

**Necessary qualification.** The vanishing in (1) only implies injectivity of $\lambda$ on the positive three-primary Tate–Shafarevich group. It does not by itself imply vanishing of that group. For the following argument assume the additional conclusion
$$
                         \Sha(J'')[3^\infty]=0 .                  \tag{2}
$$
For example, together with (1) it suffices that the opposite primary pairing on $J''^\chi$ have radical modulo torsion of dimension at most one. Indeed on the paired finite groups $A'',B''$ the map $\lambda:A''\to B''$ is then injective, and the image of $A''[3]$ lies in the radical of the pairing on $\ker(\lambda:B''\to A'')$. This radical is the intersection of that kernel with the image of the opposite map. Since the dimension of $A''[3]$ is even by the alternating perfect pairing, it must be zero. We must obtain (2) on the **final** twist. This is still a separate input.

Let $A,B$ be the three-primary Tate–Shafarevich groups of $J',J'^\chi$, write $f:A\to B$ and $g:B\to A$ for the opposite CM maps, choosing the sign so $gf=fg=3$. They are adjoints. Put $H=\ker(q:A\to\Sha(D_2))$. By (2) we have
$$
 q\widehat q=r\widehat r=0,\qquad
           H^\perp=\operatorname{im}\widehat q\subset H,\qquad
                         3A\subset H,\quad 9A=0.
$$
Here $H$ is killed by three since the isogeny kernel is, and hence $3A$ is orthogonal to $H$. This uses the underlying isogeny relations on the actual finite groups.

Require also that the negative primary pairing on $\ker g$ be nonsingular. Then
$$
 B=\ker g\oplus f A,\qquad f(3A)\subset\ker g\cap fA=0,
 \qquad \operatorname{rad}\big(\ker f\big)=\ker f\cap gB=3A .
                                                               \tag{3}
$$
Consequently every class in the positive primary radical is represented by a pure $e v$ cocycle with $e\in H^1(k,\mu_3)$. Indeed the radical maps into $H$, so it comes from the isogeny kernel of $q$. As a cocycle in $J'[\lambda]$ it must itself be a first Selmer class, since its image in $H^1(k,J')$ is locally zero. A first Kummer class on $J'$ with pure $v$ values that must always be accounted for is $c v$, the torsion Kummer of $v$.

## 2. Ordinary hypotheses and simultaneous bookkeeping

Take an initial marked twist with positive representative
$$
            x=(N a,d u)\in H^1(k,M'),\qquad
               N=\operatorname{diag}(-1,1,0),
$$
as in fano-symmetric-row and fano-middle-interpolation. Require the original bottom-line Selmer to map to zero in $H^1(k,J)$, to transfer a positive Kummer conclusion for $x$ to the original mark. Require the positive primary row of $x$ zero, the negative primary pairing on the gauge complement nonsingular, (1) and (2). In the variation it is sufficient to assume (2) for the resulting family of twists for which the prescribed first pairings are retained. The primary conditions on $J'$ and the original scalar test are the usual outputs of the middle proof up to the last rank completion on the positive side. No nonsingularity is required on any submatrix of the positive complement.

In ensuring (1) avoid effective singular growth in the common E system after its last inert cuts, since such growth could create new classes on $J''$. No such growth is necessary for the primary objectives on $J'$ here. Identity-line inert parity sites change the negative dimension by three: choose two-power Frobenius on all ordinary first data and the ray data. Old positive classes remain, and independent positive U residues are supplied by the scalar twist of the site itself. The Euler difference changes by minus one. The negative U-only group is zero after the inert tests in fano-middle-interpolation §9. Thus the negative form can be adjusted on the gauge complement using middle observations alone. Likewise for the positive marked row one first uses the fixed-row proof on the classes with inflated E projection and then private E readings on its complement. Effective zero-output triangular observations have identities on their block diagonals and auxiliary blocks padded to be invertible also on $M''=J''[\lambda]$, as in fano-grid-middle §4. The terminal ordinary commutator change of fano-middle-interpolation §7 also keeps (1): its first digit on $M''$ is additive on $G_K$, hence vanishes on commutators, and at the gauge it equals the identity. This discussion concerns (1) and the ordinary controls, not the stronger (2).

Use a gauge $\delta$ at an inert identity-line site with scalar first digit one, with zero marked reading $d(\delta)=0$. Require at least one ramified inert prime on each axis. The torsion Kummers identify with the full possible gauge inertia readings, namely $U=\langle u,v\rangle$ and E in the two respective grades. Keep fixed representatives of the two gauge complements, zero on $\delta$. These suffice for all ordinary pairing tests.

## 3. The row to be prescribed

Write $A_+,A_-$ for the two ordinary gauge complements of $J'$. Let
$$
          F=\{ e: e v\in \operatorname{rad}(A_+)\}.
$$
These are actual characters over $K$ of negative sign, zero on the gauge. Under (2), their classes on the positive finite group span $3A$ by (3), since subtracting a multiple of the Kummer $c v$ preserves the pure direction and gives the gauge normalization.

Take one Selmer lift $X$ of $x$ to $J'^\chi[3]$ and linearly chosen such lifts $Y_e$ of $e v$ for $e\in F$. They exist by the primary radical condition, using the ordinary Cassels–Tate formula or perfect duality followed by correction by global Kummers. Normalize all of them to vanish on the gauge by adjusting coboundaries. More explicitly the value on the gauge already lies in the kernel layer, and coboundaries of lifts of any constant vector change that layer arbitrarily. Positive residual representatives on the sign field are unchanged. For fixed representatives on the base field one can first choose the two-layer cochains with those literal reductions and then adjust the gauge. This changes the residual representative by a coboundary only off the sign field; use these representatives throughout.

Under (2)–(3), it suffices to obtain on the final twist
$$
 \operatorname{CT}_{B}(X,\lambda z)=0\quad(z\in A_-),\qquad
 \operatorname{CT}_{B}(X,Y_e)=0\quad(e\in F).                     \tag{4}
$$
Here $\lambda z$ denotes inclusion into the kernel layer. Indeed the first condition kills $\ker g$ under the perfect pairing. The images under $g$ of the second set of tests span $3A=gB$, so together these classes span $B$. Thus $X$ represents zero in $B$ and $x$ represents zero in $A$. The original mark then follows by the isogeny comparison in fano-middle-interpolation §6.

## 4. Affine twist families

Use $T=\chi T_3(J')$ and the sign convention $T/\lambda^2=J'^\chi[3]$. Write $\rho$ for the action on $M'=T/\lambda$. Enlarge the finite Galois field $L_1/k$ to split the lines, sign, the residual modules and the **positive** representative $x$ and $e v$ for all $e\in F$, including the chosen equivalent representatives. Do not adjoin all negative ordinary representatives here. They will be included in separate finite Chebotarev data. This field is fixed by the gauge inertia $\delta$. No requirement that $\delta$ fix the Tate action through two or more layers is made. Set $\Gamma=\operatorname{Gal}(L_1/k)$, $V_1=\mathbf F_3[\Gamma]$, $e_g$ its standard vectors and $\epsilon(e_g)=\chi(g)$. For a residual cocycle $x$ define
$$
                          p_x(e_g)=-\chi(g)x(g).
$$
For $y=e v$ define $p_y$ likewise. The identities
$$
 \epsilon(gb)=\chi(g)\epsilon(b),\quad
          p_x(gb)=\chi(g)\rho(g)p_x(b)-\epsilon(gb)x(g)
$$
hold by the cocycle law.

Choose regular cocycle directions $b_i$ as in fano-secondary §2 over $L_1$. At their private primes Frobenius on all fixed old data reads $\delta$, and can be changed to $\delta s$ by the commutators in §6 below. In particular include the higher lifts $X,Y_e$ in the finite old data and allow their values to be zero there just as on $\delta$. For a sum $b$ of selected directions let $t=\epsilon b$ and twist the linear action by $T_t=\zeta^{-t}$ in the normalization $T_t=1+\lambda t\bmod\lambda^2$. A continued cocycle is
$$
 X_b(g)=T_{t(g)}X(g)+\lambda p_x(b(g))
              \pmod{\lambda^2}.                                 \tag{5}
$$

The same formula applies to $Y_e$. For $\lambda z$ the residual cocycle is zero and the original literal cocycle $\lambda z$ works. Formula (5) follows by the affine cocycle identity, just as in fano-secondary §3. In more detail on the semidirect product $V_1\rtimes G_k$ it is the translation part of the representation with linear part $T_{\epsilon b}R(g)$ and translation $T_{\epsilon b}X(g)+\lambda p_x(b)$, where $b$ is now the first coordinate. At an old place $b$ is a coboundary so the new cocycle is the old one transported by a scalar change of frame and changed by a coboundary, hence is Kummer. At each private prime $b=e_1 l$ with scalar character $l$, so $p_x(b)=0$ and the new cocycle is literally zero on the local group. All other conditions are unramified.

The simultaneous selection in fano-secondary §2 preserves the ordinary dimensions on the two neighboring lattices and the original bottom scalar test. Their first digits at the actual sites are the identity, and one uses the same effective $P^0=0$, repeated a multiple of three times. The old gauge complements persist literally. Thus their primary forms are unchanged: in the first-layer variation formula the contribution is the total of unramified primitive readings over the new sites, all equal on each given old quotient and with total repetition divisible by three. Include the old primitives in the finite data. The same applies to every subset of directions. In particular $F$ is unchanged. For use of (4), it remains necessary to know (2) on those candidate twists. One may impose the unchanged opposite primary form for $J''^\chi$ by including its entire gauge complement among the finite residual data. This is possible because all five possible opposite inertia readings on $J''^\chi$ come from its torsion Kummers at the gauge place. Thus if the criterion after (2) holds initially, it continues to hold.

## 5. The cubic variation of the second pairing

Use the finite cochain formula for the Cassels–Tate pairing on $J'^\chi[3]$ via $J'^\chi[9]=T/\lambda^4$. The output $\operatorname{CT}(X_b,Y_b)$ is a polynomial in the binary choices of directions of squarefree degree at most three. Its coefficient on three distinct directions $b_i,b_j,b_l$ is, up to the same nonzero normalization, the compact-support invariant of
$$
                        \mathcal N(b_i\cup b_j\cup b_l),\qquad
     \mathcal N(u_1,u_2,u_3)=\sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)
         \epsilon(u_{\sigma1})\,
         \beta\big(p_x(u_{\sigma2}),p_y(u_{\sigma3})\big).           \tag{6}
$$
The tensor is equivariant with scalar target $\mathbf F_3(\chi)$ because the cross terms from the affine translation in either $p$ have a repeated $\epsilon$. It vanishes if the second input cocycle is a first-layer test $\lambda z$. A correction to a lift by a first-layer test therefore cannot alter the cubic degree.

Here is a proof avoiding division by three in the polarization. For any $m$ directions put $P_m=V_1^m\rtimes G_k$ and take $b$ to be the sum of the first $m$ coordinates. The semilinear representation and the two affine cocycles in (5) are defined on this entire product. Choose a lift $\widetilde X_b$ to $T/\lambda^4$ of the form
$$
                     \widetilde X+\lambda\sum_{j=1}^m Z_j .
$$
Here each $Z_j$ is a lift of $p_x(b_j)+\epsilon(b_j)x$, chosen zero when that direction is zero. Use the global three-cocycle
$$
   \Omega=E_3\big( (\lambda^{-2}d_b\widetilde X_b)\cup_b Y_b \big)
$$
with differential and cup in the twisted modules, $E_3$ the ordinary alternating polarization on the two-layer module, and $\lambda^{-2}$ denoting division of a cochain whose terms are divisible by $\lambda^2$. At each old place take a local Kummer lift of $X_b$ for comparison. At private places take zero as the local lift. This is the usual relative pairing formula, since $\lambda^2=-3$.

Let $\Delta_m$ be the product over all $i$ of one minus pullback by setting $b_i=0$ on $P_m$. This idempotent extracts the full mixed part. The coefficient system of $\Omega$ has trivial $V_1^m$ action. The restriction map on this mixed subcomplex gives an injection
$$
       \Delta_m H^3(P_m,\mathbf F_3(\chi))
                  \longrightarrow \Delta_m H^3(V_1^m,\mathbf F_3(\chi))
                 \quad(m\ge3).
$$
Indeed in the extension spectral sequence the mixed part of $H^j(V_1^m)$ vanishes for $j<m$ by Künneth, since positive degree in each factor is required. The idempotent commutes with the spectral sequence. For $m>3$ this leaves nothing. For $m=3$ only the edge term survives. This argument uses continuous cochains, or one can inflate from any finite quotient containing the indicated fixed data.

Restricted to the elementary group $V_1^3$, (5) has value $\lambda p_x$ and its lift is a sum of $\lambda$ times lifts of additive functions. An integral carry in such a sum is divisible by $3\lambda=-\lambda^3$, so
$$
           (\lambda^{-2}d_b\widetilde X_b)(u,u')\bmod\lambda
                                =\epsilon(u)p_x(u')
$$
on this group, using the sum of coordinates as argument. The other pairing factor is $\lambda p_y$, unchanged by the extra scalar multiplication in the cup since calculation here is modulo $\lambda^2$. The pairing of the two layers is a fixed nonzero multiple of $\beta$. Thus the full mixed restriction is cohomologous to (6) by permuting the three degree-one slots with their graded signs. The preceding injection proves the desired equality in global cohomology on $P_3$.

For precision about the **relative** cochains, at each old place take $b_j=dr_j$. The two local sections of $P_m$ with first coordinates zero and $(b_j)$ are conjugate via $(r_j)$, hence related by the ordinary prism cochain homotopy. In the action groupoid with these two vertices, transport the local Kummer lift at zero across the connecting arrow. One may choose any lift of the translation term on this arrow, using the actual twisting scalar on the linear part. This gives a cocycle lifting (5) on the whole two-vertex groupoid, and the lift at the other end is Kummer because it is an isomorphic transport plus a coboundary. Pair the difference between the global lift and this local lift, divided by $\lambda^2$, with $Y_b$. Its differential is precisely the restriction of $\Omega$. The prism identity therefore computes the difference of the two local trivializations, modulo coboundaries, by the prism of $\Omega$ itself. Taking mixed differences commutes with this prism, setting the corresponding coordinate of $r$ to zero as well.

Consequently a change by the differential of a mixed global two-cochain changes the old trivializations by that same local two-cochain modulo coboundaries. At private places only one direction is nonzero, so the mixed cochain is zero there and the local comparisons have no mixed terms of order at least two. At other good places all cochains can be taken unramified and the same assertion on invariants follows. To ensure unramifiedness, choose the mixed comparison cochain universally on $P_m$ before selecting the directions, or absorb the finitely many extra places by the unramified cohomology of the procyclic quotient. For (6) the prism can be taken with the last direction switched on first and with that direction furnishing the relative factor when switching on the last nonzero input. More explicitly, join the zero section to the final one by changing one coordinate at a time, changing the last direction last. All preceding prisms have the last factor zero. In the last prism only the summand with the connecting arrow in the last cup slot contributes, giving the relative product with the chosen $r_l$ there, up to the same convention of signs. This proves the relative statement. The identical argument works for mixtures with a first-layer test.

There is also a direct degree bound that avoids any issue of introducing new ramified places by auxiliary comparison cochains. In $\widetilde X+\lambda\sum_j Z_j$, switching on a direction introduces a factor $\lambda$ for every new variable in the lift, and the action on a cochain value introduces a product of scalars each congruent to one modulo $\lambda$. Before dividing the differential by $\lambda^2$, a difference involving $m$ distinct directions therefore has order at least $m$. After division, the cup uses only terms of total order below two since the two-layer form kills any pair with sum of orders at least two. Thus $\Delta_m\Omega=0$ literally for $m>3$, and $\Delta_3\Omega$ uses only the coefficients of order one in the new lift terms, the residual coefficients of the old cocycles and the residual action. It is inflated from the corresponding finite quotient. Hence the universal comparison in degree three introduces no extra ramification when that quotient is used from the outset.

## 6. Exceptional direction and lower outputs

Put $i_g=\chi(g)e_g$. Formula (6) gives for $y=e v$
$$
           \mathcal N(i_g,i_h,e_1)
                      = \pm\big(d(g)e(h)-d(h)e(g)\big)             \tag{7}
$$
when $g,h$ have positive sign. Hence these cubic readings separate $F$ modulo the possible single direction $e=d$. For that direction choose a lift $Y$ and put
$$
             P=v\otimes v^\flat,\qquad
                   Y=P X+\lambda Z .
$$
Indeed $P$ is self-adjoint and equivariant on the two-layer module since the line is preserved there and the scalar multiplier on $v$ has norm one modulo $\lambda^2$. In the fixed hyperbolic lifts $P X$ has residue $d v$ over $K$. If necessary change an off-sign residual representative by a coboundary to arrange the same literal equality on the whole group. Inertia normalizations are unaffected. The opposite first-layer cocycle $Z$ need not be Selmer. Formula (5) now gives $Y_b=P X_b+\lambda Z$ literally.

The mixed quadratic variation on this test agrees with the one for $\lambda Z$, also if $P X$ is not everywhere locally Kummer. To see it, lift $P$ to a self-adjoint CM-linear $\Pi$ on four layers. With twisted notation suppressed, put $C(g)=R(g)\Pi R(g)^{-1}-\Pi$. This cocycle is divisible by $\lambda^2$ and is independent of the scalar twist. In coefficients $\mu_9$ the part of the universal three-cocycle contributed by $P X_b$ is, up to a fixed sign,
$$
 E_9(d\widetilde X_b\cup \Pi\widetilde X_b).
$$
Modulo a differential this equals
$$
                  \tfrac12 E_9(\widetilde X_b\cup C\cup\widetilde X_b)
$$
with the same proviso on signs. Indeed differentiate $\frac12 E_9(\widetilde X_b\cup\Pi\widetilde X_b)$ and exchange the two derivative terms by the cup homotopy. This exchange uses only modulo-$\lambda^2$ cocycles in the terms where one factor is a derivative, since $d\widetilde X_b$ has order at least two. The homotopy therefore has no extra differential terms. The displayed expression has zero mixed part in two or more directions because $C$ already has order two and every variation adds at least one to the order. Apply the old-place prism argument to the **combined** cochain, splitting the mixed cochains by linearity. The exact part has zero relative invariant: at old places its local primitive is reproduced by the prism up to a coboundary and at private places any mixed primitive is zero. Inclusion of $\mu_3$ in $\mu_9$ preserves the local invariants, so the conclusion also holds for the given three-torsion pairing. No local Kummer lift of $P X_b$ was used here.

For any test $\lambda z$, with $z$ a negative first-layer cocycle vanishing on the gauge, the quadratic reading available on a pair of directions is therefore that in fano-secondary §§3–5 with $v_y=0$:
$$
                   \mathcal H_z(i_g,e_1)(h)
                          =\pm \beta\big(x(g),z(h)\big),
                        \qquad h\in G_{L_1}.                        \tag{8}
$$
One can also see this from the two-direction affine lift in that note: the quadratic defect of the first lift is the tensor $\epsilon\wedge p_x$. It cups with the unchanged cocycle $z$, and the local comparison for a mixed pair uses precisely the transport on the prism. This calculation is valid for the correction $Z$ without a Selmer assumption on $Z$ itself, since it applies to the mixed invariants of the combined test.

The quadratic readings are injective as tests of the negative ordinary gauge complement, when each nonzero member has private middle readings attaining arbitrary vectors of $E$ in $G_{L_1}$. This is the zero-output E observation, before the terminal ordinary commutators; the negative marker inertias keep their readings in that switch. They kill the marked and all positive cocycles, in particular the positive pure tests. In (8) one can then use a $g$ with $Na_g\ne0$. For the exceptional test, an easy sufficient condition for joint independence is that the $v$-coordinate of $Z$ evaluate nontrivially on an element of $G_{L_1}$ where those of all negative tests vanish. Indeed $d(g)\ne0,a_g=0$ on a suitable axial inertia, and (8) then reads only that coordinate. If $Y=P X$ is already Selmer and its initial pairing vanishes, the exceptional output is at most linear with zero constant and no further freedom is needed for it.

Here is the combined selection argument. In (7), place two earlier directions on the two private inertias with translates $i_g,i_h$ and prescribe the final Frobenius in a third direction by their commutator. For (8), take one earlier translated inertia and an element $h\in G_{L_1}$ as above. Use their commutator to change Frobenius in a second direction. The elements act trivially on earlier directions as required, and every such commutator is trivial on fixed old data because the private inertias are. The evaluation, via a global primitive after leaving the last input slot free, is exactly that of fano-secondary §5. In the quadratic evaluation $z(\delta)=0$ ensures the local vanishing needed there. The common old place set can be enlarged for the class group of $L_1$ before constructing the directions.

Use the three-block extraction of fano-secondary §6: prescribe many disjoint diagonal pairs for a basis of the available quadratic coordinates in the first two blocks, then disjoint diagonal triples using all three blocks for a basis of (7). All other corresponding mixed cross coefficients can be zero. With independent binary choices, a Fourier character using any cubic coordinate has mean tending to zero by three Cauchy–Schwarz differences, conditional lower-degree contributions canceling. A character with no cubic coordinate but a nonzero quadratic one is treated by two differences after fixing the third block. The remaining outputs, if any, must be linear with zero constant. The probability that they all vanish is bounded below independently of the number of directions by the nonzero-polynomial bound on the binary cube applied to the product of $1-\ell_i^2$. These arguments are unchanged by unknown repeated-index terms. Fourier inversion gives a simultaneous choice attaining (4).

Thus the method controls every nonexceptional direction, and also the exceptional one if (8) is independent modulo the ordinary lower tests, or if a dependent combination with zero quadratic readings has separately been reduced to a linear output with zero constant. Remaining issues for an unconditional application are (2), the exceptional test when present, the common preparation of any further requirements, and the geometric inputs shared with the other notes.
