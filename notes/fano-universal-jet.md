# A possible general jet argument for the Fano fivefold

Research notebook. Critical parts are conjectural and are distinguished below. Starting point: the working papers general.tex and jet.tex, and the work on the secondary obstruction in fano-secondary.md. This is independent of the published status of the finiteness assertion on Sha.

## 1. Desired variation

At a split prime with scalar inertia $\delta$ of first digit one and no linear part besides this scalar, an integral cocycle returning residual zero on $\delta$ can be normalized to vanish there in every precision by a coboundary. For the Selmer lifting a marked $\eta$ this normalization can be made at any one such prime. More generally all relevant residual classes may have a simultaneous gauge (as in fano-random in the independent sign case). We want to keep them fixed modulo the lower equations but change the last obstruction.

For a choice of old lattice $T$ write $U$ for any full stable sublattice containing $\lambda T$, for example the preimage of the span of the values of $\eta$. A lift $X$ of the normalized mark takes values in $U$, automatically, one precision lower. A goal of pointing the first lift is to make its values generate $U$; for that purpose it suffices to have at split primes scalar inertia about the centres of the 27 lines. Indeed their differences span $M=T/\lambda T$, so their inertia differences give all of $\lambda T/\lambda^2 T$. For spans of the orbit already equal to $M$, this is unnecessary. This replacement is potentially useful because a cup increment against a test in the dual of $U$ can then be nonzero on every direction in the dual. All changes of lattice here need local conditions, and the CT and Brauer comparisons carried through on the new lattice.

## 2. The word with two nonempty legs


In the weight $n$ squarefree formal calculation suppose $n\ge3$. There are $n-1$ directions before the final prime selection via primitive readings. Partition them into two nonempty sets $I,J$. Let $h,h'$ be arbitrary elements of $G_{k(\mu_3)}$ (no linear restriction). Put
$$
  l_I=[\tau_1,[\tau_2,\ldots[\tau_{|I|},h]]],\qquad
  l'_J=[\tau_{|I|+1},[\ldots,\,[\tau_{n-1},h']]],\qquad c=[l_I,l'_J].
$$
Here $\tau_j$ are normalized private inertias with only the new scalar action $1+z_j$ for the positive systems in square-zero variables. Both $l$'s act linearly as identity on the systems, even if the $h$'s do not, since that action commutes with the homotheties. For an individual cocycle $X$,
$$
       X([\tau,h])= z_\tau X(h)+(1-R(h))X(\tau)
$$
where $R$ is full formal linear action. If the inner $\tau$ is such that $X(\tau)=0$ through first degree in its own variable in isolation, with zero constant term and no terms using other variables alone, then the contribution to the coefficient of its own variables is the monomial times $x(h)$. In higher degree the outer commutators multiply by $z_\tau$ exactly. For the inverse twist the sign is $(-1)^{|I|}$ on that initial term. If both test systems have this property the primitive value on $c$ is, up to one common sign,
$$
      -\beta(x(h),y(h'))+(-1)^{n-1}\beta(x(h'),y(h)).
$$
All the lower readings vanish. This tests *actual values*, including inflated cocycles. The condition on private inertias has to be established for the graph continuation. At cost zero not every system is unramified. One must therefore work either with transported formal conditions or with the higher-degree paths from the analytic argument.


## 3. Fourier duality and hidden tests (research program)

Try to eliminate through length $N$ in the *dual* of the full finite obstruction group, as in jet.tex, retaining every lower condition. A character with nonzero highest digit restricting to $y$ need only be separated from the origin by some polynomial layer; it need not be separated by the very highest degree. Geometrically trivial characters are precisely those with a Cassels–Tate comparison to the pullback to the surface of a Brauer class. In the secondary layer these arise from an equivariant Hermitian form. A candidate description in all precisions is as follows.

Work with the affine group of scalar changes in a splitting over which the class has been lifted. Its translation ideal is $\lambda T$. Write $\alpha(g)=(R(g),X(g))$ for the action. The scalar elements about centres are $(\zeta,(\zeta-1)w)$. Differences with the same linear part generate $\lambda T$ if the centre differences span $M$. Suppose a test through precision $m$ survives variations ignoring all last self-pairings. Pairing on translations then gives a Hermitian (or anti-Hermitian, according to parity) form on $\lambda T$, and the test is the linear image of $X$ on all translations. Relations of the scalar with the translations force the same test on the scalar, up to a Kummer torsion term. Relations with the old action now force the Hermitian form to extend equivariantly, accounting for successive Tate matrix digits. At every precision there is one further digit discrepancy cocycle. The hope is to detect this either with new scalar types (cf. fano-secondary-digit) or with a word at an old Frobenius acting nontrivially on the lines. The latter must be allowed because simultaneous cohomology of the finite line action need not vanish.


## 4. Free reference sites and the affine inverse

Work in the following model at a finite precision. Choose *old* split scalar support sites $p_j$ with inertia $\delta_j$ returning first digit one. A packet of such sites with zero old input, self graph $P=0$ in the diagonal directions and invertibility on the complementary directions can be attached by the free growth part of the interpolation argument. This gives an actual free module of residues at a distinguished member of each packet, independently in both grades. The base surface mark $\eta$ is unchanged and still zero there. Important property: the old obstruction map of the columns $h_{\delta_j}$ is **injective**. Indeed these columns are unramified outputs at $p_j$, and pairing them with dual Selmer classes reads all residues independently. This is unaffected by imposing more stringent pointed conditions on the old sites.

New directions are the balanced blocks of fano-secondary §2, one reference index for each block, selecting any subset by binary variables. At weight zero, in graph coordinates as in matrix.tex, a correction $z$ in the old cochains and $m$ at the fresh scalar sources have equations
$$
              D z+ Z m=d,\qquad P(a)m-a R z=r .
$$
Here $a$ turns on a whole fresh block, $Z$ is the array of old $h_\delta$ outputs repeated on copies, $R$ the inertia evaluations $\delta$ repeated on copies when applied to old cocycles. On old *cochains* the $R$ readings are the actual fresh Frobenius evaluations instead. On the diagonal directions the inverse graph for the active choice is identity and $P(0)=1$. The sum of the $Z$ columns times the respective readings for every old *cocycle* is zero by divisibility of the copy counts by three. The same statement need not hold for arbitrary cochains. 


Take any complement to old boundaries in the residual output containing the $Z$ columns. The old pre-adjustment $z$ solving the selected old equations is now independent of $a$ (at the residual level), since the source outputs are entirely in that complement. In particular the residual right inverse on cochains is *affine* in the binary toggles. There is no $aR H Z a$ term. At higher order the terminal old obstruction must include the outputs of $Z$, and on those tests the inverse contributes an extra toggle at the very end. For our marked lift through weight one $X_2$ choose its fresh transport explicitly as in fano-secondary §3. In the notation of that section $w_j$ at each $p_j$ may be chosen arbitrarily because of the free residue packets. Use the same affine correction per direction. The degree at weight one for this transported lift is one. In weights $l\ge 2$ a lift or terminal obstruction is allowed degree at most $2l-1$, by taking one more differential and one more inverse at each step. In particular the final extra toggle is accounted for. The dimension of the obstruction space is fixed independent of the number of fresh sites. For the precise complex one must check local and global cocycle compatibility, including the extra $H^2$ classes on relaxing the ramification at the fresh primes.

At the endpoint of a path of triples in this degree, inertia differences give
$$
   m=w_i-w_j,\qquad n=y(\delta_i)-y(\delta_j)
$$
under a common choice of the $h_\delta$ types. Allowing conjugate types too gives the full affine orbits in the readings. The intermediate path indices can all be taken to have one and the same signed reference type. Reciprocity gives alternating triple symbols with group translates. By using zero-sum intermediate vectors as in fano-jet §7 one expects a single pair of endpoints to test
$$
       \beta(m,n')\ \pm\ \beta(m',n).
$$
The next subsection checks the formal algebra.


## 5. Arbitrary support types via retaining unsolved aggregate moments

An even simpler device removes the free-site hypothesis if paid for by bounded additional constraints. Solve none of the old local equations in the iteration, retain them as outputs. For the global coboundary equation choose a complement to global $1$-cocycles only, leaving global $H^2$ defects. The source inverse over $k$ then costs one toggle at any current packet and has no old returns. For arbitrary old scalar columns $h$, one may require the sum $Z m$ in the old *upstairs* scalar local space to vanish separately in every lower grade, with a bounded number of equations independent of the number of fresh primes. At the terminal grade sum the local errors without requiring $Z m=0$. This costs no additional degree. When computing the source inverse (involving the $RZ/2$ term) likewise retain the half-return as a separate aggregate lower equation. At the terminal grade the actual inverse costs one toggle plus products of bounded lower moments. This principle is only viable if the lower moments vanish at the origin, and when testing low-degree exceptional entries their dependencies cannot mask the new mixed terms. It is especially useful when all terminal tests are detected at the top degree.


## 6. Alternative approach via rigidity on affine centres

This section begins an independent construction. Use the global affine action
$$
       (R_t(g), X(g)),\qquad X\bmod\lambda=\eta
$$
up to length $N$. Away from the old set allow split primes whose inertia acts by a *homothety* $(\sigma, (1-\sigma)w_i)$ around an integral centre $w_i$ in $T$, considered modulo $\lambda^{N-1}$. The Frobenius at such a prime must fix that same centre modulo $\lambda^N$ in the Kummer graph. The first equation beyond $\eta$ is linear: the pair (scalar, first correction to $X$) is an affine cochain with residual *linearized* coefficient module on the six columns $(1,w)$, the Galois action on $w$ being $\rho(g)w+\eta(g)$, with an overall cyclotomic sign. At the fresh primes the residues are arbitrary nonzero multiples of $(1,w_i)$ and these span the whole linearized coefficient space. They can be introduced in independently grouped copies, by class field theory upstairs. Cross symbols of two sites change the local Frobenius defect at $i$ by the vector $w_j-w_i$ and at $j$ by its opposite (use translated frames too).

This is the rigidity matrix of the **complete graph** on the centres. Its annihilator is exactly the infinitesimal affine isometries $v(w)=P w+c$, $P$ skew-adjoint. Indeed the relation is $(v_i-v_j)(w_i-w_j)=0$ and affine spanning suffices, by checking a frame and its distances from every other point. In translated coordinates the condition forces equivariance up to the sign twist in the pairing. These are candidates for the quadratic Brauer classes. Thus no irreducibility assumption is needed for this step. Need check: aggregate local prescriptions, unknown self symbols, signed reciprocity, and the evaluation of such rigid tests on the surface.


## 7. Precise primary model

Write $G$ for the line and sign quotient, $L$ the splitting field, $\rho$ on $M$, and set $V=\Lambda/3\Lambda$ with columns $r_l=(1,w_l)$ indexed by lines. Thus $w_l$ is $a(l)-\omega_0$ identified with an element of $M$; $g w$ in affine notation is $\rho_g w+\eta_g$. Set $D=V(\chi)$ so $D^*=V^\vee$ with the ordinary dual action. Normalize $\lambda$ so a twisting generator is $1+\lambda\bmod\lambda^2$. Use a linear splitting with
$$
        R_t(g)=(1+\lambda(f_g+\phi_g I))\rho_g
$$
on $T/\lambda^2$ with semilinearity $\chi$, $\phi$ a normalized cubic Kummer cocycle. Then a two-layer cocycle $X=\eta+\lambda\xi$ on the twisted representation is the same as
$$
        B=(\phi,\phi\eta-\xi),\qquad
        dB(g,h)=(0,f_g\rho_g\eta_h)=C(g,h)
$$
in $D$. Indeed the transport on the second coordinate in $D$ is $\chi_g(\rho_g m+\phi\eta_g)$. The cochain $C$ is independent of the twist. Every geometric lift over a field as in fano-secondary-geometry §2 through length two gives a $B$, well-defined up to $D$-coboundaries. A change of cube root conjugates by the scalar and contributes precisely the coboundary of $(a,0)$ with sign as in the cocycle convention. At a place with a line $l$ fixed, the local lift from this line has
$$
      B_l(g)+\phi_g r_l,\qquad
       B_l(g)=(0,f_g\rho_g w_l).
$$
This follows by taking $X=(1-R_t(g))\widetilde w_l$ with constant lift $\widetilde w_l$. It uses $g w_l=w_l$ in affine notation.


## 8. The linear and quadratic global tests

Let $k$ be the ground field, $Q$ the double tangent cover, and assume a Brauer--Manin family on $X$. On the complement of its branch lines $Q$ has a universal solution $B_{\rm geom}$ of $dB=C$ coming from the tautological Fano line and a division, via the global scalar twisting class as above. At a divisorial valuation of a line $l$, over the henselization this solution is cohomologous to $B_l+\phi r_l$ with the tautological scalar $\phi$. Indeed the twisted Fano point reduces after taking the local cubic cover to the line point, so their difference admits unique division in the reduction kernel. The choice is Galois compatible since the line is defined over this henselization. Away from the lines the unramified property follows from good reduction. At a valuation on $X$ where necessary push forward by $Q\to X$.

First there is a global $B_0$ **over $k$** with $dB_0=C$. To see this, $C$ is locally exact since it is so over a local direction extension of degree one or two. Its obstruction pairs with $y\in\Sha^1(k,V^\vee)$, through the sum of invariants of $\langle B_v\cup y\rangle-b$, where $db=\langle C\cup y\rangle$ and $B_v$ is any local solution. This follows from Poitou--Tate, or from its compact-support version. The result is independent of the local solution since $y$ is locally zero. The identical expression with $B_{\rm geom}$ is unramified on $Q$: localization of $y$ on each line stabilizer evaluated at $r_l$ is an ordinary everywhere locally trivial character of the field of the line, hence zero. Evaluating the corestriction on the original adelic family multiplies the obstruction by two, hence it is zero. This proves existence of $B_0$.



Put $U=B-B_0$ for any solution, so $U$ is a $D$-cocycle. For a Galois invariant alternating pairing $\Omega:D\times D\to\mu_3$ and arbitrary $y\in H^1(k,V^\vee)$ put
$$
 \mathcal B_{\Omega,y}(U)=\tfrac12\Omega(U\cup U)+\langle U\cup y\rangle .
$$
For a line $l$ this has residue on $U_{\rm geom}$ given by the following ordinary character of the line stabilizer:
$$
          a_{\Omega,y,l}(g)=
          \Omega(r_l,B_l(g)-B_0(g))+y(g)(r_l) .
$$
Here the $r_l$ in the first slot uses $D(-1)=V$, pairing into the trivial line by removing the sign. This is the residue formula with a common normalization, since the terms quadratic in $\phi r_l$ vanish. Thus when all these characters vanish, the class is unramified and the sum of its invariants on the two direction points over every local point, added over the places, vanishes by Brauer--Manin.

Choose a finite normal extension through which the data $G,\rho_T\bmod\lambda^2,B_0$ factor. On its kernel a $y$ with all these characters zero vanishes by spanning of the $r_l$. Thus all such pairs are defined through this finite quotient. Choose the quadratic direction field $K/k$ disjoint from it, as in general.tex, with the local directions at the old places chosen simultaneously. Then every pair satisfying this algebraic vanishing over $K$ already descends. This is why the absolute solution $B_0$ was obtained in advance. At all old places of $K$ prescribe the class $U_w$ of the local geometric solution. Take the old set from downstairs containing the ramification of the indicated finite data, the archimedean places, bad reduction and primes over three. If enlargements are necessary after $K$ is chosen, prescribe $U_w=0$ at the additional good places. For each descending pair the sum over the original old places equals the global sum since the other local evaluations of the corestriction are zero by spreading out.


## 9. Introducing the first support and correcting it

Let $S$ be the resulting old set over $K$. For all $\Omega$ as above and all $y\in H^1(G_{K,S},V^\vee)$ prescribe the sum of $\mathcal B_{\Omega,y}(U_w)$ at $S$. This is a linear functional of the pair. It vanishes on the common kernel of the $a_{\Omega,y,l}(g)$, by the preceding argument. By finite linear algebra write its negative as a sum of the latter evaluations with coefficients $e_q=\pm1$. Realize them at distinct new places $q$ with Frobenius $g$ and with local line $l$, using Chebotarev in the fields of all the finite data. Use the normalization identifying a uniformizer with the specified scalar residue (or absorb a common sign in $e_q$). Let $Q_0$ be this first support. At each of these places take the local class
$$
           U_q=B_l-B_0+\phi_q r_l
$$
where $\phi_q$ is any local scalar of valuation $e_q$. The invariant there equals exactly the desired multiple of $a_{\Omega,y,l}(g)$, as the remaining classes are unramified. Thus the sum over $S\cup Q_0$ is zero for all the chosen pairs.

At $\Omega=0$ these are precisely the linear conditions for finding a global cocycle $U^0$ with the prescribed old classes, the prescribed **residues only** at $Q_0$, and unramified elsewhere. Indeed the orthogonal complement of the unramified subgroup at each $q$ is the unramified subgroup. Poitou--Tate over the enlarged set therefore tests exactly $H^1(G_{K,S},V^\vee)$. This applies also when $q$ has nontrivial line or cyclotomic Frobenius. At each $q$ the deficit $U_q-U^0_q$ is unramified.


Correct these deficits using additional split sites. Write $L$ now for the compositum with $K$. Enlarge the auxiliary old set of good places if needed as in matrix.tex. At each $q$ fix a place above it in $L$. The unramified corestriction from this completion sends a vector in $D$ to its class modulo Frobenius minus identity, so is surjective. This follows by decomposing the transfer over the cosets of an unramified cyclic quotient, with exactly one crossing of the last coset. Thus each required output is a sum of transfers of scalar unramified columns times individual $r_l$, since the $r_l$ span. Choose one new site $i$ for each column, labelled by that $l_i$, with Frobenius on the old scalar characters given by reciprocity from the old column supported at the place above $q$. This Frobenius is trivial on all the original data ($G,f,B_0$) since the column is unramified at $q$ and the original data were unramified there. More explicitly take a power of that old inertia at $q$ on the compositum of the old data and old scalar characters over $L$, and project to the prescribed finite quotient. The fresh site splits completely on $L/K$. Require the scalar source $b_i$ upstairs to have precisely that old column and a unit residue at a chosen place above $i$, and to be unramified at the other new places. Its existence is the scalar source argument of matrix.tex. Include extra zero columns for every line label, using at least two new sites with each label. The cocycle
$$
                U=U^0+\sum_i \operatorname{cor}_{L/K}(b_i r_{l_i})
$$
has the prescribed classes at $S$ and $Q_0$, residue $r_{l_i}$ at $i$, and is unramified elsewhere. The use of old **unramified** columns also gives the ordinary signed exchange rule on the cross-symbols, without a further correction term.


## 10. Correcting the second support by rigidity

The remaining requirement is $U(F_i)\in\mathbf F_3 r_{l_i}$ at each $i$, since there $B_0(F_i)=0=f(F_i)$ and its line splits. This does not depend on the lift of $F_i$ because of the inertia residue. Consider the defect space
$$
             \bigoplus_i V/\mathbf F_3 r_{l_i}.
$$
A cross-symbol between $i$ and $j$ at a group element $g\in\operatorname{Gal}(L/K)$ changes the two components by
$$
              (g r_{l_j},\;\chi(g) g^{-1} r_{l_i})
$$
up to a nonzero scalar. Here the action is on $V$, not on $D$. Indeed with the normalizations of matrix.tex, evaluating a transported scalar source and then corestricting gives the $D$ action in one direction and its signed adjoint in the other. Extract the common $\chi(g)$ sign from the two changes to obtain the displayed formula. All cross-symbols at distinct physical primes are freely specifiable with this reciprocity rule. The diagonal symbols are fixed modulo the scalar identity by the individual source choices. Apply the simultaneous finite coloring argument in matrix.tex so that all cross choices are available for the same list of diagonal colors. More explicitly, for each required type use a large pool with the same old column, label and old Frobenius specifications. Prescribe edge colors between pools by a finite pattern realizing every desired list on any fixed positive-density subpools. Select primes in order by Chebotarev. The old fields can include $U^0$ since it ramifies only at old sites. Some diagonal color occurs on such a subpool for each pool. Work with these colors; any choice of one site per pool with the desired mutual edges suffices. No unselected site participates in the sum.


The annihilator of the displayed changes consists exactly of the tuples $d_i=\Omega(r_{l_i},-)$, where $\Omega$ runs over the invariant alternating pairings $D\times D\to\mu_3$. For $g=1$ the conditions are $d_i(r_{l_j})=-d_j(r_{l_i})$ for distinct indices, and $d_i(r_{l_i})=0$ by definition of the defect space. Any relation among columns gives the same relation among functionals by testing on the spanning columns. Thus there is one alternating form giving all of them. Using $g$ arbitrary gives
$$
        \Omega(r_{l_i},g r_{l_j})=\chi(g)\Omega(g^{-1}r_{l_i},r_{l_j}).
$$
As labels are duplicated this holds for every pair of labels, hence gives the stated equivariance. The converse is immediate.

For every such form the value on the defects is already zero. It is, up to a common sign, the sum of the invariants of $\tfrac12\Omega(U\cup U)$ at the fresh sites, by computing the local invariant with the unit residue. This sum vanishes by reciprocity for the global $U$ and the vanishing at the prescribed sites obtained with $(\Omega,0)$ in §9. All other sites are unramified. Therefore a choice of cross-symbols kills every defect. In particular this argument does not require any rank hypothesis on $f$.

Conclusion, subject to checking §§7–10: for every smooth cubic surface with a Brauer--Manin family there is a degree-at-most-two extension and a cyclic Fano twist with an actual pointed lift of $\eta$ to the ordinary $3$-Selmer group of $J_t^\chi$. At the original bad places the geometric cocycles agree through this precision, up to the allowable change of deck identification and of divisions. Every new scalar support has a local line, giving the comparison through this precision by an actual fixed point. There are arbitrarily many split support primes for each label, independently chosen in the construction. This does not yet show that the image of $\eta$ is zero in $\Sha(J_t)$.


## 11. General strategy for a second lift

Take $B_0$ as above. Put $u=B-B_0$ and fix signs as in §7. Write $R_X$ for the affine representation on the two layers and use lifts through one more. Set $p(a,m)=-m$, $\epsilon(a,m)=a$. Section 3 of fano-secondary gives for its defect
$$
            K(u)=K_0+D_1\cup u+\tfrac12 T_2(u\cup u),
$$
where $D_1$ is a $1$-cocycle in $\operatorname{Hom}(D,M)$ and $T_2$ is the alternating bracket. The formula comes from the group of changes of scalar and affine origin, so it holds also for the tautological $u$ on the semidirect product $D\rtimes G_k$. Interest is in a test of the form
$$
                         y=Y_0+Q u ,
$$
where $Y_0$ is an $M\chi$-valued cocycle and $Q:D\to M\chi$ is equivariant. The test must be locally Kummer on each chosen solution. For the moment consider just these *affine tests* with $Y_0$ factoring through the fixed old quotient of the data of §8. Require local Kummer at all old places and at all possible good line supports, testable on the finite quotient. The latter means, on each line stabilizer, that
$$
       Y_0(g)+ Q(B_l(g)-B_0(g)) - f_g Q r_l
$$
is a local coboundary at Frobenius $g$ on $M\chi$. This expression uses $Q$ with the appropriate untwisting at an inertia input. At a scalar support it is exactly the discrepancy from the torsion Kummer with inertia $Q r_l$. The globalized transport of a test on a lift is automatic.


First work with the affine tests for which the cubic tensor $N$ of fano-secondary §4 is zero. This is equivalent to symmetry of the matrix $Q(0,-)$. We aim to replace
$$
        \beta(K(u)\cup y)
            \quad\text{by}\quad
        c_0+E\cup u+\tfrac12 H(u\cup u)
$$
up to a **universal** coboundary $dJ(u)$, with $E\in Z^2(D^*)$, $H\in Z^1(\operatorname{Hom}(\wedge^2D,\mu_3))$ and $c_0$ a $3$-cocycle on the ground field. Terms of degree at most two are as in (3) of fano-secondary, using the alternating part of the quadratic term. To discard the pure cubic term in characteristic three one must check a tensor identity rather than divide by six. With $p=-m$ and $Q=a c+P m$, the tensor up to sign is
$$
       (a_x m_y-a_y m_x)\cdot(a_z c+P m_z)
         = a_x F(y,z)-a_y F(x,z),
$$
where $F$ is a symmetric form on the six columns, determined up to a multiple of $a\otimes a$ by $F((0,m),z)=m\cdot Q z$. On the additive group $D$ this is the differential of
$$
          a_x F(y,y)+a_x F(x,y).
$$
Indeed the first term gives $2a_x F(y,z)$, the second $-a_x F(y,z)-a_y F(x,z)$. This primitive is equivariant **if** $F$ is. In general $gF-F=d_g a\otimes a$ with $d$ an additive character. On the full group we thus have the extra term $d$ cupped with a multiple of $a_x a_y(a_x+a_y)$, a Bockstein. This needs to be handled separately.


## 12. Absorbing the cubic Bockstein

Enlarge the linear coefficient once, to $\widehat D=D\times_{\mu_3}\mu_9$. Its exterior square is unchanged. Also lift the scalar part of $B_0$ by an ordinary ninth Kummer cocycle (this always exists). Use the normalization $a\mapsto a^3\bmod 9$ for the additive section from $\mathbf F_3$ to $\mathbf Z/9$. Its addition defect divided by three is, up to sign, $a_x a_y(a_x+a_y)$. Thus on $\widehat D\rtimes G_k$ the Bockstein just obtained is congruent modulo a coboundary to a linear cup, using the cocycle $(\chi_9\chi^{-1}-1)/3$ (the difference between the semilinear signs on this section). The contribution to the defect $d\cup \mathrm{Bock}(a)$ therefore reduces to a term of $E\cup u$. Keep the primitive as part of $J$. Its dependence on changing the ninth Kummer lift by $3\alpha$ is a fixed unit times $d\cup\alpha$.

The descent must be adjusted because $F(v)$ is canonical only modulo cubes. Let $t=F(v)$ for a global rational frame on $Q$. On $Q$,
$$
         \operatorname{div} t=\sum_l D_l+3Z
$$
with $Z$ an integral divisor, by the local equation on $Q$. The pushforward of $\sum D_l$ to $X$ is $\sum l\sim9H$. Thus $q_* Z\sim -3H$, using torsion-free Picard, and there is a ground-field rational function $f$ on $X$ with $\operatorname{div} f=q_* Z+3H_0$ for a hyperplane section $H_0$. Consequently a corestricted Brauer evaluation with residue $c\cdot d$ times the order of $Z$ away from the lines can be made unramified there by subtracting $c\,d\cup(f)$. At any line stabilizer $d$ vanishes identically by applying $gF-F$ to its fixed column twice.


Indeed replace $t$ once and for all by $t f(P)^{-6}$; it is the same modulo cubes. The pushforward of the new $Z$ is $q_*Z-4\operatorname{div}f$, divisible by three as a divisor. This works for *all* the relevant characters simultaneously, including linear $\widehat D^*$ tests. Move the original local points to avoid zeros or poles. The lift of $B_{\rm geom}$ to $\widehat D$ can then be used in invariant sums by corestricting to $X$. Every $\hat r_l=(r_l,1)$ defines an inertia homomorphism from $\mu_9$ on its line stabilizer, and the $\hat r_l$ generate $\widehat D$.

The linear and quadratic construction should be applied with $\widehat V=\widehat D(-1)$, $y\in H^1(\widehat D^*)$, and $\Omega$ still factoring through $D$. Use the same arguments with ninth Kummer characters and the normalized $t$. The residue map $a_l$ then takes values in $\mathbf Z/9$; use integer coefficients at $Q_0$. For coefficient $e$ divisible by three only the extra coordinate can be ramified and the original Kummer condition there is automatic. For all other coefficients retain the prescription only on the $D$ coordinate and on the ninth Kummer residue. At the split auxiliary primes use scalar sources over the joint splitting field including $\mu_9$, at level nine. The same corestriction, colors and reciprocity arguments apply, or reduce the chosen edges modulo three when enforcing the last defects, since we do not require anything about the unramified ninth Kummer part at the new sites. The computed cochain evaluation of the Bockstein adjustment only pairs this extra coordinate with $d$, which vanishes at every line stabilizer.

