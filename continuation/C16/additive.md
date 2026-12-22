# C16. Extending the additive Hesse argument

This is an addition to the integrated proof C09/wild.tex, snapshot 8983a79. Use its notation, its precise prime-ideal product hypothesis and its finiteness hypothesis on the terminal twist. In this note $n=v_3(a)$. The first result concerns **every** smooth everywhere locally soluble Hesse specialization with $n\ge4$, $3\nmid n$ in the rational parameter. The same conclusion of rational solubility holds under those inputs. In the non-elementary cases we get one common scalar and the Kummer assertion of C09. This route does not add Schinzel. The other valuation classes are discussed separately below.

## 1. Geometry and independence

All the computations in C16/c16geometry.tex after identifying the two independent line characters, and the generic computation and specialization in C09/c09descent.tex, apply with no valuation restriction. In particular the rational shape and sign on the elliptics and the geometric surface model extend to these smooth fibers. Here and below the residual characters are
$$
 d=\epsilon\kappa(2a(a^2+27)),\qquad
 L=-\epsilon\kappa((a^2-9)/(a^2+27)),\qquad
 \theta\ \text{with radical }(a+3\ell)/(a-3\ell),\quad \ell^2=-3 .
$$
If $d=0$, cancel the first two pure cubes with $U=V=0$ over the positive field. If $L\in\langle d\rangle$, set $V=1$ and cancel the $h_0$ term with the appropriate one of the three other pure cubes. These substitutions kill the mixed term. Descent from the positive field suffices.

If $\theta=0$ and $d\ne0$, the same line equations give over the positive field a Galois-stable triple of skew lines. Namely take one slope and one $k$ in the non-grid family and all three intercepts. Translation by $d$ permutes the intercepts. The skew assertion is the equal-$k$ calculation in C16/c16geometry.tex. Contract this triple to a degree-six del Pezzo surface. Its Hasse principle gives a point over the positive field, and a point on a contracted center lifts by the exceptional projective line. Alternatively a rational point on the contraction cannot be one of the centers here, as the action on the triple is transitive. Again descend. Thus assume $d,\theta\ne0$ and $d,L$ independent. The two signs separate $\theta$ from the odd characters.

A useful implication also for other branches is $\theta_3(3)=0$ by reciprocity. At tame ramification of $\theta$ the local cube test of C09/c09first.tex makes 3 a cube, and at other tame places use unramifiedness. In particular $n=0,3$ are impossible. Up to multiplication by $-1$, a cube, the radical has first nonzero grade at depth $3/2$ at three in those two cases. Over $\mathbf Q_3(\zeta)$ with uniformizer $\ell$, the reduction of $((1+\ell x)^3-1)/\ell^3$ is $x^3-x$, proving that this gives a nonzero unramified character, contradicting the vanishing at 3. For $n\ge4$ the depth exceeds $3/2$, so $\theta_3=0$. A nonzero global $\theta$ therefore ramifies at a tame prime, necessarily a sign-split ramification of $d$ by the same tame test.

## 2. Initial lift, exclusions and graph

Write $D=2a(a^2+27)$. For $n\ge4$ the roots $(1\pm a/3)^3$ are unit cubes with difference of depth $n$. The proof of the split identity in C09/c09local.tex uses only depth greater than $3/2$. Every occurrence of 2 as the depth of the difference in its two square-root corrections becomes $n$. Therefore at every finite extension of $\mathbf Q_3$,
$$
 K_F^-(T)=K(1/T)t\oplus K(TD)e .
$$
For $3\nmid n$ one of $D,D^{-1}$ has valuation one modulo three and the other has valuation two. The first gives the full odd elliptic space over $\mathbf Q_3$, the second its own line, by the grade argument of C09. In particular for the negative reference $\tau=-d$ the two sums
$$
                  K_1+K_{F,t,\mathrm{pure}},\qquad
                  K_1+K_2+K_{F,e,\mathrm{pure}}
$$
are both full. For $n\equiv1$ use $K_{F,t}$ and $K_2$, respectively. For $n\equiv2$ use $K_1$ twice. For the positive reference $\tau=d$ the same assertion follows from $K_1$ if $n\equiv1$, or from the full $F$ if $n\equiv2$. Hence the two independent prescriptions $c_B+\alpha=x,\ c_1+c_2+\beta_0=-r_0$ of C09/c09first.tex are soluble for each reference with no assumption on $r_0$. The possible nonzero $\beta_0,c_2$ at three do not change the obstruction argument. In fact that argument uses the full torsion pairing identity and the fact that $c_2$ locally pairs trivially with the actual $\theta$ point on the negative reference. At three $\theta=0$. Thus use the negative global reference with the triple replacements below.

Either positive or negative tame copy at the chosen ramification of $\theta$ is available as in C09. Use both. To exclude $L$, take six identical copies of a good split prime with $d=\theta=0,\ L\ne0$, available by Chebotarev. Set $T$ ramified there and $X_2=0$, which is allowed since $\eta=0$. These are ordinary initial places in the recording set. The first conditions on all axes of $Y$ are scalar graphs, rejecting the unramified $L$ on every axis. Subsequent new sites used for changing $H$ still have $L=0$.

There is always a toric prime. Write $a=3^nu/v$ in lowest terms. Take a prime dividing $v+3^{n-1}u$ or $v-3^{n-1}u$, which cannot both have absolute value one. The prime is away from three. Odd divisors divide only one, and at two if both are even one has valuation one and the other higher. Hence, after common cube scaling, one root has valuation at least three and the other is a unit cube. As in C09/c09local.tex take arbitrarily many split copies killing $\theta,d$, so the surface condition is a diagonal. We reserve six such copies for the unramified $s\ne0$ Kummer on $h+k b^*$ from the saturated inertia kernel. This works also over the split field directly, without the final sign projection in the nonsplit proof. We take $X_2=\lambda W$, where $W$ is that first Kummer on the opposite system. The scalar remains trivial. This mark excludes $s e$. It is permitted **even at split sites with $\theta=0$** by the terminal correction of §5 below. At other split tame sites with $d=0$ and trivial scalar keep the prescriptions of C09. Also take the six wild marked nonsplit fillers of C09/c09local.tex to remove $s t$. The two first axes and the $F$ first image are as in that proof since $d$ dies on the degree-27 filler and the split identity holds over every extension.

Use C24/n1.md §§1–5 for the graph and indices. In its notation put $A=\langle s,\theta\rangle$, $r=0$ or $1$ according as $\theta t$ fails a local additive condition or survives them all. The globally retained odd spaces including torsion are
$$
       \langle \tau,d\rangle,\qquad
       \langle \tau-d\rangle,\qquad
       \langle\tau t,dt,(\tau+d)e\rangle .
$$
The additive spaces are
$$
 \begin{array}{c|l}
 E_1&A+\langle\gamma\rangle,\quad \gamma\notin A\\
 E_2&\langle s-\theta\rangle\ (n\equiv1),\quad
                \dim 3,\ A_2\cap A=\langle s-\theta\rangle\ (n\equiv2)\\
 F&0\ (r=0),\quad
 \langle\theta t,\delta_t t+\delta_e e\rangle\quad(r=1)
 \end{array}
$$
where $\delta_t\notin A$ if present. In every case $U_z=0$ on the target. Indeed it lies in the odd elliptic intersection and the negative wild copy excludes $\tau-d$ on the odd $e$ projection. At the split marked sites the pure $z$ condition still forces unramifiedness by the saturated image argument of C09/c09local.tex, so the local cup used in C16/c16row.tex still vanishes. The prescribed split prime excluding $L$ has $s=\theta=0$. No graph or primary calculation on the new sites changes there.

## 3. Simultaneous primary witnesses

Use the common last move in C24/n1.md §4. It suffices that the last hyperplane contains $A$ and misses $\gamma,\delta_t$ when the latter occurs. Such a linear functional exists even without independence between the two nonzero classes modulo $A$, since two proper hyperplanes cannot cover a vector space over $\mathbf F_3$. At the second site denote the normalized residues of the two tested rows by $1,j$ with $j\ne0$ if present. All retained additive rows vanish at both new sites. In particular the tested rows are zero at the first site.

Choose a single old odd absolute cochain $\kappa_1$ with
$$
                  \partial\kappa_1=-\tau\cup\theta
$$
on the positive subgroup. Local solubility follows from $\theta\in A_1$ and degree-two injection gives the asserted support. This is the lower cochain for $\theta$ on $E_1$, and $\kappa_1t$ is the lower cochain for $\theta t$ on $F$ when present, since the first surface digit is diagonal. For the notation of C16/c16move.tex, the new lower cochain is
$$
                 \kappa'_1=\kappa_1+\psi\theta-q,\qquad
                 \partial q=-\theta\cup\psi .
$$
The old change is a multiple of $\theta$ on positive local groups, up to coboundary. At a nonsplit place it is zero by its odd sign and at a split place it annihilates the fixed tested vector by local elliptic or surface isotropy. The first new site contributes zero. The second contributes, up to the choices of tame sign and polarization units,
$$
 \kappa_1(F_2)-\xi_y(F_2),\qquad
 j\big(\kappa_1(F_2)-\xi_y(F_2)\big),
$$
respectively. Indeed the upper is zero at site 2, the new lower graph defect is the old unramified reading minus $q(F_2)-t_2 q(I_2)$, and the latter is $\xi_y(F_2)$ by C16/c16move.tex. The $e$ component of the second test does not enter, because the lifted $\theta t$ has only a $t$ component.

As in C24/c24dim.tex take the old odd cochain $v_0$ restricting to $\xi_y$ on the positive line kernel $N$. It has differential
$$
               -\tau\cup\theta-d\cup s-\theta\cup d .
$$
Choose positive elements with readings on $(d,\tau,\theta,s)$ equal to
$$
                    (1,1,0,0),\qquad (0,0,1,0).
$$
These exist by independence inside each sign. Project their commutator into the odd eigenspace of the elementary abelianization of $N$. Ordinary global scalar characters and additive characters on $N$ vanish on the resulting element. The value of $v_0$ is $1+0-1=0$, and the value of $\kappa_1$ is $1$, by negative alternation of their differentials in the displayed order. Hence this adjustment of the second Frobenius preserves every condition of C16/c16move.tex, including the lower difference and $\xi_y$. The first site can still be chosen by the proof there. Each requested nonzero primary entry forbids one commutator coefficient. There are at most two forbidden elements of $\mathbf F_3$. Thus we obtain simultaneously
$$
   b_1(\theta,\gamma)\ne0,\qquad
   b_F(\theta t,\delta_t t+\delta_e e)\ne0\quad(r=1).
$$

## 4. Primary radicals

Use C16/c16row.tex, setting the pure-$z$ row to zero. The first elliptic and surface witness entries are unchanged. Indeed the varying part of the primary form on same-sign additive classes is the common alternating form on the scalar space modulo $\theta$, with coefficients contracted by the residual metric. The proof there for the elliptic applies to a vector pair $x,y$ on the surface by taking the primitive of $\beta(x\cup y)$, which exists by split isotropy, nonsplit degree-two vanishing, and the scalar injection. The scalar differential changes by $-\psi\cup x$, giving this same rule. Alternatively, the entry on $\theta t$ uses simply the primitive of $\theta\cup\delta_t$ and therefore vanishes on the permitted commutators.

On $E_1$ the radical is now $\langle s\rangle$, by its dimension three and first witness. On $E_2$, the row of $s-\theta$ is zero by the same adjoint identification. If its additive space has dimension three the two remaining dimensions inject into the scalar quotient modulo $s,\theta$, so their alternating entry may be chosen nonzero. On $F$ the additive radical is zero by the second witness or by the zero first space. The old odd first groups have dimension at most one after dividing out torsion, as in C09. This proves all the same primary assertions as in the original C16/c16end.tex. The entire additive first space of the surface may have dimension two. This distinction prevents inferring directly that a specified two-layer lift on $F$ is genuine. We use the stronger comparison below.

The same argument works for larger odd dimensions on both elliptics when $A_1$ contains $s,\theta$, $A_2\cap A=\langle s-\theta\rangle$ and the witness assertions hold. On the first quotient by $s$ remove the nonsingular pair of $\theta$ and its witness and use a complement inside the kernel of the $\theta$ row, excluding $\theta$. The restriction to this complement injects modulo $s,\theta$, and its nondegeneracy is sufficient, even if its pairing against the witness changes. On the other quotient by $s-\theta$ the same injection holds directly. Uniform variation of the remaining alternating form on the ambient quotient therefore gives a uniform alternating restriction on each individual complement. In dimension $2j$ this is nonsingular with probability
$$
   \prod_{i=1}^j(1-3^{1-2i})\ \ge\ 1-\sum_{i\ge1}3^{1-2i}=5/8 .
$$
For the product use a fixed vector, require its row nonzero and then pass to the quotient of its perpendicular by its own line, on which the induced form is uniform. The union bound gives simultaneous nondegeneracy without an independence assumption.

## 5. Terminal comparison with two true axes

Here are the extra requirements on the C09 ordered norm. This is the higher-coefficient construction of C22/terminal.md §§1–5, specialized to the present application. I spell out the dependencies because using the vanishing of all first additive surface classes in this step would be erroneous.

Keep the output of the single-prime row step. In particular choose old local Kummer lifts $X_{3,w}$ projecting to an actual two-layer **Selmer** lift of $s$ through $-w_1^\dagger/\lambda$. Use their projections $B^\dagger X_{3,w}$ in the C09 ordered plane prescription through three layers. For the new norm require the two additive scalar cochain changes for $x=s,\theta$
$$
            \partial Z_x=-\psi\cup x,\qquad
            Z_{x,w}=-c_w x\quad\text{at old positive groups}.          \tag{5.1}
$$
Here $c_w$ is the ordered scalar frame, fixed also at $d=0$ places. At the three new primes use the cosets of the scalar graph needed for the new Selmer lift of $s$, and for $q=\theta\psi-Z_\theta$ in the affine tensor of C09, respectively. At additional good places require unramifiedness. The upper inputs vanish at the fresh sites. The differential of $q$ is $-\theta\cup\psi$, and its old value on the positive groups is $c_w\theta$. Thus there is no independent old shift by $\theta y$.

For clarity we recall why these stronger prescriptions can be imposed on the very same norm. Fix the old set $S_0$ before adding primitive supports, and list the products $H=x\cup v$, for both $x$ and every global additive character $v$ unramified outside $S_0$. This finite list suffices by the proof of the three-site scalar continuation in C09. Absolute solutions $B_x$ exist by the scalar injection. Poitou–Tate pairs the remaining localization errors with precisely those additive characters, all of which vanish at the three new places. Thus one needs the simultaneous vanishing of
$$
              \sum_{w\ \mathrm{old}}\operatorname{inv}_w
                        \big(T_H+c_w H\big),\qquad T_H=B_x\cup v,
              \qquad\partial T_H=-\psi\cup H .
$$
The sum is independent of the choice of $T_H$ unramified outside these places and zero at new places, by reciprocity. We can therefore work linearly on the span of the products.

For combinations exact over $G^\dagger=G_{k(\zeta,\sqrt[3]D)}$ use C16/c16end.tex with $H$ here replacing its $H$, the cyclic relative Brauer formula and $\partial Z=H-d\cup h$. The closed cochain $T_H-\psi\cup Z+(P-\psi d)\cup h$ gives the desired vanishing, with the same old moment $P=c_wd$ and fresh $P=d=0$. Include all these primitives and C09's primary-pairing primitives in the old quotient, whose restriction to $G^\dagger$ has exponent three.

For a basis of the complementary combinations choose $N_*=3^a$ large and $W_H$ with values in $\mathbf Z/N_*$ and differential $(N_*/3)H$. The class dies locally by Tate duality since $N_*/3$ kills the finitely many relevant roots of unity. Global degree-two injectivity follows by duality from the local-global kernel for $H^1(k,\mu_{N_*})$ being zero. Indeed Chebotarev on the cyclotomic kernel shows that a locally trivial class factors through the cyclic cyclotomic group, and a Frobenius generator detects it. Choose all supports before the norm and impose unramified conditions on the old tests and the changes at extra good places. For the actual oriented Kummer lift $\widetilde\psi$ to $\mu_{N_*}$ of the norm ratio, the cochain $iT_H-\widetilde\psi\cup W_H$ is closed, where $i$ includes $\mu_3$ into $\mu_{N_*}$. The desired sum is therefore the old sum for $i(c_w H)+\widetilde\psi\cup W_H$ plus the fresh sum for $\widetilde\psi\cup W_H$. The first sum is fixed by approximation of the ratio and its ordered root. Changing representatives changes this expression by a coboundary using $\partial W_H=(N_*/3)H$. The second is a fixed linear combination of fresh Frobenius readings on $W_H$, with unit coefficient at $p$ up to the identification by $1/N_*$.

Choose $o$ split on the enlarged old data, include its private characters in the lower quotient, and first lift the C09 Frobenius prescriptions to the required total Artin class on the larger quotient over $L_d$. This is possible because the kernel maps onto the kernel on abelianizations, by lifting commutators. At this stage the sums are three-torsion, for instance by applying the prime-ideal product hypothesis to this preliminary prescription solely to see that its computed value is indeed the original three-torsion sum. To vary them, denote by $U'\to O$ the restriction of enlarged to lower quotient on $G^\dagger$. The readings $W_H$ on
$$
                      C'=\ker(U'\to O)\cap[U',U']
$$
span the entire required tuple space of order-three readings. Indeed a combination vanishing there restricts on the kernel to a character extending to $U'$ with values in $\mathbf Q_3/\mathbf Z_3$, by divisibility. Subtract this character after dividing the cochain by $N_*$. The result descends to $O$, with differential the given combination of products divided by three. Since $O$ has exponent three, summing the differential on $(g,g),(g^2,g)$ shows the descended cochain has order dividing three by bilinearity. This would make that combination exact over $G^\dagger$, contrary to the choice of basis. Hence changing the $p$-Frobenius by $C'$ can kill all sums simultaneously, preserving total Artin and every lower reading, including all primary pairings. Apply the product assertion with these final data. This is a single terminal scalar.

Solve the remaining additive $z$ equation of the tensor by absolute injection and Poitou–Tate. Its homogeneous old corrections are $K_z$, with no $\theta y$ shift. At fresh places the lower graph is scalar with the chosen upper fixed. The odd tests are exactly the continuation of $U_z=0$, by the three-site scalar calculation of C09. An odd coboundary in (5.1) at a nonsplit site is lifted inside the full second tensor pair, as a change of local representative. This gives simultaneous transport of $X_2$, the projected two-layer $s$ and the actual ordered norm point of $d$.

Now use the finite-group argument of C16/c16end.tex. It needs only the zero **primary radical** on the additive surface. The whole odd finite group on $Y$ vanishes, so $\lambda^2G^\circ=0$. In the opposite primary test $W$, the $b^*$ coordinate maps by $f$ to a pure $t$ class and lies in that zero radical because $W$ has a two-layer lift. The rest of the reduction there gives $W=vz+ub$ modulo genuine Kummers and coboundaries. Both $u,v$ vanish at the three new sites by the scalar continuation, using the common graph on the actual axes $w_1,B$.

Finally $\Pi=(-w_1^\dagger,B^\dagger)$ is surjective on reduction. Lift $X'_2$ to a global three-layer cochain with $\Pi$-projection equal to the two global cocycles $(\lambda S'_2,D'_3)$ just constructed, by adjusting the last cochain. Thus its differential pairs trivially with $W=\Pi^\dagger(-v,u)$. At old places the same projections of the chosen local Kummer lifts agree by the two comparisons, up to a last multiple of $\tau$ on the second axis. The latter annihilates $u$ by the local version of the torsion correction of C16/c16end.tex. The remaining lower $z$ shifts disappear since their composition with either projection is divisible by $\lambda^2$. Lower coboundaries on $y,z$ lift on $e-e_2,w_2$ perpendicular to both axes. There is no independent $\theta y$ shift. At the fresh places the test vanishes. The relative pairing thus gives zero against every opposite primary test. The perpendicular calculation in C16/c16end.tex proves $\eta$ Kummer, and C09 gives the indicated descent.

## 6. The opposite-root local model for $n<0$

The following model and quotient formulas were found independently in collaboration with C24. At three $D\sim2,\ h_0\sim1,\ \theta=0$. Replace both roots by their common cube rescaling $(3/a)^3$, so they are $(1+3/a)^3,(-1+3/a)^3$. They differ from $1,-1$, respectively, by depth greater than $3/2$. Over every finite extension of $\mathbf Q_3$ the actual first image equals the first image of
$$
                T X^3=z-z^{-1},\qquad v'=(z-1)/(z+1).
$$
Indeed away from both roots modulo the maximal ideal the three factors $z,z-r,z-s$ differ from their model counterparts by cubes. In either root disc translate $z$ by the change of the near root, keeping the near difference exactly fixed and the other two factors unchanged modulo cubes. This comparison goes both ways. For readings of divisor differences move off the finitely many exceptional positions in the two charts, then use trace on closed points. The argument preserves the class of each factor and the scalar $T$.

Put $Y=z+1/z$, so $Y^2=T^2X^6+4$. The two elliptic readings are
$$
 \begin{array}{ll}
 Z_t=(Y/X^3-T)/2=1/(zX^3),& Z_t(Z_t+T)=X^{-6},\\[2pt]
 Z_e=(Y-2)/T=X^3 v',& Z_e(Z_e+4/T)=X^6 .
 \end{array}
$$
The first takes the negative of the $z$ reading and the second the $v'$ reading. Therefore, using dimensions over the sign field and then trace, the exact odd condition over every such extension is
$$
                K_F^-(T)=K(T)t\oplus K(4/T)e .                      \tag{6.1}
$$
Over $\mathbf Q_3$ one has $K(1)=0$ and $K(2)=K(4)$ equal to the line of units modulo cubes. Indeed on an elliptic with unit parameter all readings have valuation divisible by three, and the torsion line gives equality in the latter two cases. Thus for $\tau=-d$ the odd dimensions of $E_1,E_2,F_t,F_e$ are $1,1,1,0$. For $\tau=d$ they are $1,0,1,1$.

Both signs admit genuine local $X_2$ by the direction construction of the snapshot, paper/basejoint.tex at the start of its local lift argument. More directly, $P=(0,0,\sqrt[3]{h_0},1)$ is rational at three. On the pure $x_0$ and $y_0$ directions through $P$ the cubic is precisely $D c^3,D^2 c^3$, respectively, in the line variable $c$. Thus the corresponding cyclic cubic threefold has a rational line in either case. Its difference from the chosen branch line supplies the division classes of the first mark at every precision, since multiplication by $\lambda$ kills the difference of two branch lines. The first elliptic twist is $T\sim t_0/h_0$ for the coefficient $t_0$ on $Z^3$, which follows also by scaling $G+t^3$ on the cone elliptic. This gives exactly the two signs. There is no need to assume the lower projected $s$ vanishes at this place. Its membership in the first elliptic condition and that of $s+\theta$ in the surface $e$ projection imply that $s$ belongs to both additive planes in (6.1).

Here and in further cases one may apply C09/universal.tex in place of comparing the two prescribed lower readings with the global reference. The latter exists for any of our valuations by the construction of C09/c09first.tex before its local replacements. Its only cohomological requirement $[d\cup L]=0$ follows from the tame tests and $H^2(\mathbf Q_3,\mathbf F_3)=0$. At all old places an actual two-layer Kummer has $[\tau\cup\theta]=0$. Indeed $s,s-\theta$ pair trivially with the respective torsion classes $\tau,\tau-d$, and $s$ pairs trivially with $d$ from the $B$ projection. Also $[d\cup\theta]=0$ by Steinberg. This gives the remaining linear test in C09/universal.tex.

For a tame place where both roots are units after common cube scaling and collide modulo the maximal ideal, one has
$$
                   K_F^-(T)=K(1/T)t\oplus K(TD)e .
$$
For the first reading $z$, either it is in the near-root disc so is a cube, or the two linear factors are equal modulo cubes. For the second reading $v'$, either $1-v'$ has positive valuation so $v'$ is a cube, or $r_1-r_2v'\sim r_2(1-v')$. The elliptic argument from C09/c09local.tex applies directly. This works at two as well, since units congruent to one are cubes there. If the three non-infinite branch positions remain distinct, use good reduction. Thus at every non-toric tame site of the marked profile the additive $t$ projection is contained in $D_1$. Indeed the two reciprocal parameters have the same first condition at a tame place, by the torsion line in the ramified case and unramifiedness otherwise. The $e$ projection is pure there.

## 7. A remaining single toric slope and a mixed primary row

Here is a primary calculation allowing the mixed fixed rows of C24. It is useful beyond the opposite-root case. Suppose all toric positions are of the same diagonal slope $k_0=\pm1$, and insert marked copies killing $d,\theta$ there with $s\ne0$. The toric prime exists also for $n<0$, now using the pair $u\pm3^{1-n}v$ for $a=3^nu/v$. If both slopes occur, mark both. At the tame ramification of $\theta$ use both signs as above. At all other tame sites use the previous prescriptions and the good prime excluding $L$. The wild fillers use (6.1) with $4$ a cube.

The only possible additional fixed additive surface row, besides $\theta t$, is
$$
                         x=s(t+k_0 e).
$$
At the negative tame ramification of $\theta$, where $s=0$, the pure unramified odd $e$-line excludes any $\theta e$ component. At the marked toric sites with $\theta=0$ the $s$ components must obey the slope, hence vanish if there are two slopes. In the one-slope case $x$ itself is locally admissible everywhere. At tame ramification with positive sign the two projections are torsion lines of $d$, at negative sign $s=0$, and at other non-toric places use the common lines or unramifiedness. At toric sites use the diagonal and the unramified $s$. At three use (6.1) and the actual $s$ projection, since $\theta=0$. Thus the possible fixed space is spanned by the subset of $\theta t,x$ individually allowed. Suppose the graph has retained this subset and exactly the same number of additional witnesses. Write $\delta=(a_0,b_0)$ for such a witness.

If $x$ is present, put $w=-a_0+k_0 b_0$. Then $zw$ is a first Kummer at every place. At toric sites $w=0$ by the common slope. Elsewhere the first component comes from the elliptic $D_1$, and the second from the pure $e$ direction, by the local splittings just proved. Both give opposite Kummers on $z$. In particular the single-prime operation used to kill $\mathcal L$ also fixes the value of the difference
$$
                     M(\delta)=b_F(x,\delta)-\mathcal L(w).          \tag{7.1}
$$
Use the signs in which the $F$ metric is $(-1,1)$ and $\mathcal L$ uses the first elliptic primary convention. The changes of the two terms under that operation are both the exterior row on $s$ tested at $w$.

We now compute (7.1) in the **last two-prime movement**, before the single-prime operation. Take an old absolute cochain $R$ with
$$
                           \partial R=-d\cup s ,
$$
possible by the old first elliptic pairings and the scalar injection. This primitive remains valid since $d,s$ do not change. On either scalar let $A_0$ be any absolute lower letter with differential $-\tau\cup s$, changing $\tau$ as needed. On $F$ a global absolute lower letter for $x$ is
$$
                      A_0 t+k_0(A_0+R)e .
$$
If $K_t,K_e$ are the local lower letters over $x$ and $A_w$ is the local lower letter from the projected continuation of $X_2$, the local contribution in (7.1) is
$$
                (K_t-A_w)\cup a_0+
                 \big(k_0 R+k_0 A_w-K_e\big)\cup b_0.               \tag{7.2}
$$
This follows by subtracting $(A_0-A_w)\cup(-a_0+k_0 b_0)$. At each old place transport $K_t,K_e$ by the same scalar frame as $X_2$. Their changes $-c_w s,-c_w k_0s$ cancel the change of $A_w$ in (7.2). As in C16/c16row.tex any extra $z$ shift contributes zero under the projection, and the $\theta y$ shift gives a multiple of $\theta\cup w$, zero by the same unramified argument or $w=0$ at toric places. The old contribution is therefore fixed by the old witness localizations even though the witness need not exist globally before this movement.

At both fresh places $s=\theta=d=0$ locally, and take $K_t=K_e=0$. We can take $A_w=0$ there as well. Indeed the upper mark is zero and $X_2/\lambda$ has first graph on $J^\chi$, with $h$ coefficient zero. Choose the torsion center from its inertia value, which lies in the span of $b,b^*,y,z$. Lift that center on $B,b^*,e-e_2,w_2$, all perpendicular to $w_1$. Its two-layer torsion Kummer, multiplied by $\lambda$, is a local three-layer continuation with the desired zero projection. The equality at the prescribed lower precision follows from the graph, since the inertia digit is scalar one. Consequently the sole varying fresh term in (7.2) is, up to the tame sign,
$$
                            k_0 R(F_2)b_0(I_2).                     \tag{7.3}
$$
The same test has zero residue at site 1.

In addition to the commutator of §3 use the odd projection of the commutator of elements with readings on $(d,\tau,\theta,s)$
$$
                   (1,0,0,0),\qquad(0,0,1,1).
$$
It preserves $\xi_y$ since $0+1-1=0$. The two commutators give the independent variations $(1,0),(0,1)$ on $(\kappa_1,R)$. Thus the first elliptic $\theta$ row and any $\theta t$ row vary through the first parameter, while (7.1) on witnesses with nonzero $e$ residue varies through the second one. As before the first-site choices accommodate every such assignment.

For two fixed rows take two witnesses whose four components are independent modulo $A+\langle\gamma\rangle$, using C24's graph. Choose one last hyperplane with functional one on $\gamma$, and with the two ordered pairs of witness readings $(1,0),(0,1)$. This is again a legal final movement since $\gamma\in M_z$. The pairing between the two fixed rows is unchanged in the primary calculation, as their upper readings vanish on the new sites and they are retained characters. If that pairing is zero, the two parameters just found act on the two diagonal entries of the matrix against the witnesses, with nonzero coefficients. The first parameter avoids the two forbidden values from the first elliptic witness and the first diagonal entry. The second now makes the determinant nonzero. After killing $\mathcal L$ this is exactly the required matrix. If the pairing between the two fixed rows is nonzero, use the free alternating form modulo $s,\theta$ to make the full four-dimensional Pfaffian nonzero. Its coefficient on the witness pair is the nonzero fixed pairing and that entry is free by independence of their four projections. The first parameter still supplies the first elliptic witness. In the one-row case the single corresponding witness is treated by (7.3) or §3. For simultaneous control with the other elliptic, each required nonsingular elliptic complement costs at most $3/8$ in the union bound of §4 and the one free surface entry costs $1/3$. In this use the first elliptic has dimension three with a witness, so it costs nothing at this stage.

**Conclusion for negative valuations.** Apply C24/negative.md §§2–4. This uses two negative and three positive rational completions, the two tame signs at a ramification of $\theta$, the indicated marks at each available toric slope, and balanced pairs of wild fillers with enough $T=1$ copies to set the signature. The elliptic additive dimensions are 3 and 5. The surface has twice the number of fixed rows, with independent witness coordinates modulo $A+\langle\gamma\rangle$. Thus §§3–5 and (7.1)–(7.3) above apply exactly, giving the same conditional solubility conclusion for **every $n<0$**. In this case $s$ at the wild places is whatever the actual two directions supply. The initial interpolation uses C09/universal.tex. This does not require an arithmetic input beyond the two stated at the start.

## 8. Positive multiples of three, noncube $D$ at three

Let $n\ge6$ be divisible by three and suppose $D$ is a noncube at three, hence a nontrivial unit class. Here $\theta=0$ locally at three and $L$ is the class of 3 up to orientation. The near-pair formula of §2 holds over every extension. The previous positive rational replacement need not be available. The following two profiles supply the index instead.

### 8.1. The cubic completion

Put $K=\mathbf Q_3(\pi)$, $\pi^3=3$. Over $K$ take the positive reference $\tau=d$. Both equations of C09/c09first.tex for the reference lift are soluble. Indeed $L=0$, so $x=d$ is a torsion elliptic reading. The old discrepancy $r_0$ is the restriction of an odd rational character. The rational local Kummer group is spanned by $3,D$, so $r_0$ lies in the same torsion line over $K$. Take $c_B=x,c_1=-r_0$ and other components zero. This is a genuine local $X_2$ with $s=0$.

We claim the odd elliptic dimensions over $K$ are
$$
                       \dim K(1)=2,\qquad
                       \dim K(2)=\dim K(4)=1 .
$$
Use the integer-valued valuation with $v(\pi)=1$. The nontrivial unit grades are $1,2,4$. Indeed cubes of units remove grade three and are trivial from depth five by the logarithm. The class of 2 has grade four with leading coefficient $+1$, since
$$
                           -2/(1-\pi)^3\equiv1+\pi^4\bmod\pi^5 .
$$
Thus 4 has coefficient $-1$. On $Y(Y+U)=X^3$, $U=1,2,4$, any non-unit case has reading in the span of grade four. If $v(Y)<0$, its value is divisible by three and $Y^2(1+U/Y)$ is a cube. If $v(Y)>0$, its value is again divisible by three and $Y\sim U^{-1}(1+Y/U)^{-1}$. If $Y+U$ alone has positive valuation use the same reasoning with the two factors interchanged. Each near-one factor has depth at least three, which suffices.

When both factors are units, put $u=(2Y+U)/U$. It lies in the maximal ideal since the residue field is $\mathbf F_3$, and
$$
                      1-u^2\sim4/U^2 .
$$
Grade one for $u$ is impossible, and grade two occurs exactly when the right side has grade-four coefficient $-1$. Indeed the left side then has that coefficient, and conversely equality there implies equality modulo cubes. This happens only for $U=1$. Such $u$ gives grade two in the reading modulo grade four. All deeper $u$'s give just grade four or zero. For $U=2,4$ the torsion line spans grade four. For $U=1$ a grade-four reading is obtained unconditionally from $Y(Y+1)=\pi^3$ at the small root $Y\equiv\pi^3\bmod\pi^6$. Its reading is the inverse of $1+Y$, whose class is that of $4=1+\pi^3$, nonzero. This proves the claim.

Consequently
$$
            k_{1,K}=1,\quad k_{2,K}=2,\quad k_{F,K}=2
$$
since $K_F=K(1/D)t\oplus K(D^2)e$. A **single** cubic copy gives $k_1-k_2=-1$ and $k_F-2k_1=0$.

### 8.2. The unramified quadratic completion

Take $K'=\mathbf Q_3(i)$, $i^2=-1$. By cube rescaling and interchange of the first two axes we may take $D=2$ in the polynomial. Indeed the other unit class $4$ is exchanged with 2 by sending $(x_0,y_0)$ for the model with coefficient 4 to $(y,x/2)$ for the model with coefficient 2. The elliptic labels $D,T/D$ in the arithmetic calculations are still those of the original form. At the limit $a=0$ in this rescaled polynomial,
$$
            2x^3+4y^3+U^3+V^3/3-\tfrac32(U+3V)xy ,
$$
the point $P=(2,1,1,3)$ has gradient $(9,-18,0,0)$. At the actual $a$, $h_0+1/3$ has valuation $2n-4$, so the polynomial at this point has valuation at least $2n-1$. Keeping $y,U,V$ fixed, Hensel gives a nearby point with $x-2$ of valuation at least $2n-3$. On the tangent vector $v=(r,0,u,1)$ the linear equation determines $r$ with coefficients of valuation at least $2n-5$ as an affine function of $u$. Indeed the last two partial derivatives differ from zero to depth at least $2n-3$, and the first still has valuation two. The quadratic equation divided by three is $u^2+1$ modulo three, as the mixed term is linear in $U,V$ and its other terms have the factor $r$. Choose $u\equiv i\bmod3$. The resulting tangent direction provides a true local line on the scalar $t_0=\Phi(v)$ and hence $X_2$ as in §6. The corresponding $T=t_0/h_0$ is a unit. In fact up to sign $T\equiv1-3i\bmod9$.

Here the unit parameters must be distinguished. Write $U=1+3t\bmod9$ after removing a Teichmüller cube. The unit Kummer reading is its first digit in $\mathbf F_9$, after division by its Teichmüller representative. For $H=Y/U$ of residue $r^3$ with $r\ne0,1,-1$, prescribe the first digit of $H$ so that $U^2H(H+1)$ is a cube. This is possible with a unique first digit since the derivative factor at this residue is $2r^3+1\ne0$. The Teichmüller carry of $[r^3]+1$, relative to $[r^3+1]$, is $-r/(r+1)^2$. Indeed cube $[r]+1$ modulo nine and compare with $[r+1]^3$. Thus if $Z$ is the first digit of $Y$, the condition is
$$
                  Z+\frac{r^3 Z+t}{r^3+1}-\frac r{(r+1)^2}=0,
                 \qquad Z=\frac{-t+r(r+1)}{1-r^3}.
$$
Non-unit factors contribute only the torsion line since their nonzero valuations are divisible by three. A residue $r=1$ would require $t=-1$, which does not occur in the three pairs of cases below. For $r\in\{\pm i,1\pm i,-1\pm i\}$ substitution gives
$$
 \begin{array}{c|c}
 t&\text{span of }t\text{ and the six digits }Z\\\hline
 \pm i&\mathbf F_9\\
 1\pm i&\mathbf F_9\\
 -1\pm i&\mathbf F_3 t .
 \end{array}
$$
Indeed the digits span $\langle t,i(t-1)\rangle$ by the six substitutions as in C24. Here the distinction between absolute and relative carry is essential. All first conditions are contained in the unit plane by valuation.

The digit for $D\sim2$ is $-1$, and for $D\sim4$ is $1$. The four parameters have digits $t,t-t_D,-t,t+t_D$. The respective dimensions on a single quadratic copy therefore are
$$
\begin{array}{c|cccc}
  &K_1&K_2&K_{F,t}&K_{F,e}\\\hline
 D\sim 2&2&2&2&1\\
 D\sim 4&2&1&2&2 .
\end{array}
$$
Use **two** such quadratic copies and one cubic copy. Their total degree is seven. The two index differences $k_1-k_2,\ k_F-2k_1$ are $(-1,-2)$ for $D\sim2$, or $(1,0)$ for $D\sim4$. Both actual lifts are compatible with C09/universal.tex, and arbitrary filler multiples can be added as in C24.

**Conclusion for positive multiples of three.** For $D$ a noncube at three use C24/n1.md §8 with this degree-seven start, the two tame signs at any ramification of $\theta$, and the marked and unmarked balanced filler pairs. The two tame signs suffice for both torsion exclusions. The first dimensions are as in §2 with the dimension of the second additive elliptic equal to one or three according as $D\sim2$ or 4 at three. Sections 3–5 apply unchanged.

For $D$ a cube at three and an available sign-inert tame ramification of $d$, take the rational copy with $T=1,X_2=0$ there since $d=\theta=0$. At the sign-inert ramification take three positive replacements in addition to the default. C24/n1.md §6, last two paragraphs, gives the indices and movement, with second additive elliptic dimension five. Again §§3–5 apply. This covers all $n\ge6,\ 3\mid n$ except the case of a local cube at three with no sign-inert tame ramification of $d$, subject as before to the two inputs. The remaining case has the first-space construction of C24/n1.md §7 but requires a separate terminal argument because of one extra odd direction on the second elliptic.

## 9. The toric place at three, $n=1$

Take $a=3A/B$ with $A,B$ coprime units at three and first orient the signs so $A\equiv B\bmod3$. Changing $a$ to $-a$ just negates $D$ and is absorbed by negating $x_0$, with the corresponding orientation change in the roots. One has
$$
     D=54A(A^2+3B^2)/B^3\sim1\quad\text{at three}.
$$
Indeed $2u(u^2+3)\equiv\pm1\bmod9$ for every unit $u$. The character $\theta_3$ has depth $1/2$ on the positive field and kills 3 by §1, so is cyclotomic up to sign. In fact for $u=A/B\equiv1\bmod3$, the radical at $u=1$ is $(1+\ell)/(1-\ell)=\zeta$, up to orientation. This cyclotomic character kills 3, since 3 is the norm of $1-\zeta_9$ to $\mathbf Q_3$. Changing $u$ by a term of valuation exactly one multiplies the radical by a unit nontrivial in grade $3/2$, by cross multiplication of the two fractions. This adds a nonzero unramified character by the calculation in §1, impossible. Thus $u\equiv1\bmod9$. It is the nonzero ramified line killing the uniformizer under local reciprocity.

Use $T=1$ on all wild copies, except where a different choice is explicitly required. Over a local extension the first surface condition on the positive field is the full diagonal
$$
                         (v,k_3 v),\qquad k_3=\pm1 .
$$
Indeed one root is a unit cube and one has depth at least three. Scale to $r_2=1$ after interchange if necessary. With $v_3(3)=1$, either $v_3(z)\le3/2$ and $1-r_1/z$ is a cube, or $v_3(z)>3/2$ and $z-1$ is a cube. The point equation then gives $(z-r_1)/(z-1)\sim z$. If equality of the root depth with three causes a boundary case, the actual depth is at least six by $u\equiv1\bmod9$ from the above cyclotomic comparison. Extend this argument to norms and use the dimension over the sign field to conclude equality. It descends on both signs.

At the default wild sites take $X_2$ using the actual axis $e_2-e_1=(w_2-w_1)/\lambda$, with first class $\theta y$ and $s=-\theta$. This integral axis exists since the two axes reduce to the same generator, and the elliptics have identical parameter locally since $d=0$. The required elliptic additive reading holds over $\mathbf Q_3$ since $K(1)=0$, hence also after every extension. On a split extension killing $\theta$, a second kind of mark is useful. Take
$$
                     K=\mathbf Q_3(\zeta_9,i).
$$
It is split of degree twelve, kills $\theta$, and the common elliptic first plane $A_0$ has dimension seven. In the proof of the wild mark lemma of C09/c09local.tex the first Kummers on $Y$ supported on $\langle Q,R\rangle$ are now
$$
                           A_0(Q+k_3R)
$$
by the full diagonal and the equal elliptic conditions. The same proof applies literally to this isotropic direction. The obstruction from the lower coefficient modulo $\langle Q,R\rangle^\perp$ is alternating on an odd-dimensional space, by the local two-layer Weil cup. A nonzero radical vector lifts and shortens to an opposite first Kummer $W$ with $(W_h,W_{b^*})=(s,k_3s)$, $s\ne0$. Use $X_2=\lambda W$. At such a split place the local support condition of C16/c16row.tex follows by pairing $W$ against $zv$. This also shows why the choice of split mark causes no difficulty for (7.1).

The two integers determining the tame toric slopes are $B+A,B-A$, with their common factor at two removed. A prime on the first gives slope opposite to $k_3$. If there is no such prime then $S=A+B$ is $\pm1$ or $\pm2$. Indeed it is prime to three, and the case of higher 2-adic valuation would give the opposite slope at two since the other member has valuation one. If in addition $\theta$ is unramified away from three then
$$
                       C=(A^2+3B^2)/S^2=c^3\in\mathbf Q^{\times3}.
$$
At an odd prime away from three dividing the numerator, the two factors $A\pm\ell B$ are coprime over the split field and the valuation must be divisible by three by the radical for $\theta$. At two the numerator has valuation two if both are odd and zero otherwise. The factor $S^2$ removes it. Three does not divide the numerator. In this case the point is elementary:
$$
 D=(2A/S)(3Sc/B)^3,\qquad h_0=(2A/S-1)/c^3,\qquad
       (x_0,y_0,U,V)=(B/(3Sc),0,-1,c).
$$
Thus the simultaneous two-dimensional fixed additive surface case can be discarded at $n=1$.

For the other cases mark the wild slope and every available different tame slope as in §2. If there is no tame toric place then $A+B$ and $A-B$ have no prime factors except the common two and the powers of three in $A-B$, so only the wild slope occurs. In this situation **use the repeated split wild slope itself** for all the unmarked diagonal copies and the additional mark. The first elliptic planes on such degree-twelve copies have dimension seven, providing the necessary off-elliptic directions for a toric projection. At a tame ramification of $\theta$ use both signs. The negative copy excludes $\theta e$, and the additive fixed surface space is zero if there is an opposite slope, or spanned by $s(t+k_3e)$ if there is none. If $\theta$ is unramified away from three, both slopes have just been arranged unless the point is elementary, and the fixed surface space is zero or $\langle\theta(t+k_3e)\rangle$, according to the other local tests. In all cases its dimension $r$ is at most one.

If $\theta$ is tamely unramified, a tame ramification of $d$ exists since $d$ is nonzero globally and trivial at three. Use both signs there. At such places $\theta=0$, because the positive restriction is both proportional to the ramified $d$ and unramified. In this case $\theta$ lies in the second additive elliptic first space as well as the first one. Its primary witness on the second elliptic has commutator coefficient
$$
                    (\tau-d)\wedge\theta=-d\wedge s
$$
on the variation space preserving $\xi_y$. It can therefore be set independently of the first elliptic witness. For an extra $\theta(t+k_3e)$ surface row use the first and second absolute lower cochains with differentials $-\tau\cup\theta,-(\tau+d)\cup\theta$, respectively, multiplying the latter by $k_3$. Their changes are $\psi\theta-q$ in each component before the multiplier. Old contributions are fixed by local surface isotropy as in §3. Use a hyperplane with witness residues $(1,0)$ on the surface and one on each of the elliptic witnesses. Thus the first parameter excludes the two possible forbidden values from the first elliptic and surface, and the second parameter excludes the one from the second elliptic. If instead there is a mixed $s(t+k_3 e)$ row, $\theta$ ramifies tamely and is excluded on the second elliptic. Use the second parameter for the mixed row with residues $(0,1)$ by §7. At wild places $w=-a_0+k_3b_0=0$ in that argument by the diagonal.

**Conclusion at $n=1$ with a tame inert ramification of $d$.** Use C24/toric.md §§1–4. The odd and additive dimensions there use the nonsplit completions $\mathbf Q_3(\sqrt3)$ and the split degree-twelve copies, hence a total degree prime to three that may be **even**. The global field is disjoint from the line and sign field by the separate totally ramified prime chosen unramified in that field. The sign calculations only use the order-two splitting in a finite quotient with positive three-group kernel. Descent from a point over this field requires degree prime to three. An odd total degree is unnecessary here. The degree of the integrated $n=2$ construction is unchanged.

The two additive elliptic dimensions are three and the surface additive dimension is $2r$. The prescribed marked rows have the witnesses just established. If both elliptics contain $\theta$, killing the pure $z$ row sets $s,s-\theta$ in their radicals and the two protected $\theta$ entries give rank two on each. In the other case use §4 on the second elliptic. The split marked wild places satisfy the scalar cup hypothesis by orthogonality as above, and at every split place with $d=0$ at which $\theta$ is nonzero the true $y$ lift works. Thus §5 gives conditional rational solubility. If there is no tame inert ramification the graph of C24/toric.md has one extra odd second elliptic direction. The current argument through primary control still applies there. Its final Kummer implication requires an additional step as in the last case of §8.

## 10. Equal indices when a ramification of $d$ has $\theta=0$

This section gives a new route in the remaining case $d_3=0$, all ramification of $d$ away from three split for the sign. Suppose there is **at least one** such ramification with $\theta=0$. The field of this proof has degree prime to three and is disjoint from the line and sign field. Use $s=0$ globally, the restricted first interpolation of C22/universal.md §4, and the three-prime movements of C22/three-prime.tex. We give all additional comparisons. The point is to impose a local choice of the lower projection before the restricted interpolation. Ordinary interpolation allowing the $h$ coboundary in the affine module would lose that choice.

### 10.1. Fixing the zero projection

The global negative reference has $s=0$. Take a true local two-layer Kummer $X_2=\eta+\lambda\xi$ with $s=0$, and lift locally through three layers. The third $e_1$ entry of $fX_3$, denoted by $A_{1,w}$, is an odd elliptic first Kummer in $K_1$, since the preceding two entries are zero. We require the literal two-layer representative to admit a three-layer continuation with
$$
                           A_{1,w}=0 .                              \tag{10.1}
$$
Here equality may first be up to the final scalar coboundary, which can be removed using the surjection onto the $h$ coordinate.

At any tame ramification of $d$ take the negative reference of C09. At the chosen ramification with $\theta=0$ use also positive copies, where $s=\theta=0$. There $K_1=\langle\tau\rangle$ on either reference. Change $X_2$ by a multiple of the local coboundary $\lambda\partial h$, taking the actual lift of $h=Q/\lambda$. On the last $e_1$ entry of $fX_3$ the change is the same multiple of $\tau$ up to the fixed orientation, since $f(\lambda h)=\lambda Q$. The first representative is unchanged and the new $h$ digit of $X_2$ is still zero. Thus (10.1) holds. This is a change of representative **before** the restricted affine localization problem.

At tame places where the scalar and all factors are unramified use an unramified lift. Then all unramified $h$ values occur among the last-layer Kummers if their scalar projection is possible. On the positive group this follows from $H^1_{\rm nr}(J[\lambda])=J[\lambda]/(F-1)$ since $h$ is a quotient, and at a nonsplit place use the sign projection. Consequently (10.1) can be imposed there. At tame sites with $d=0$, trivial scalar and nontrivial inertia on $F$, take the unramified $\theta y$ lift on the true elliptic axis and correct $s=-\theta$ to zero by an unramified opposite first Kummer. Such a lift of the $h$ coordinate exists by the inertia-kernel argument of C09/c09local.tex. Explicitly, the saturated image is zero or reduces to $b\pm z$, so its perpendicular has a lift of $h\pm b^*$ over the sign field. Applying Frobenius minus one inversely on that invariant Tate space gives the unramified Kummer, including a compatible higher lift. Project to the additive $h$ reading on the opposite sign by restriction and trace. The preceding $A_{1,w}$ is then unramified. At split places use the same argument in the original sign to remove it, and at nonsplit places the odd unramified class is zero. At an artificially ramified place excluding $L$ one has $\eta=0$ and takes zero. The same zero choice works on all wild fillers killing $d,\theta$, including the rational wild copy if $n\ge6$.

For $n=1$ there is another useful nonsplit wild choice. Use $T=9$ over $\mathbf Q_3$ and then restrict this choice to the completions needed below. The odd elliptic condition is $\langle\tau\rangle$ by the valuation rule. Its additive annihilator is $\langle\theta\rangle$, since $\theta_3\ne0$ kills 3. The additive surface first condition is precisely $\langle\theta(t+k_3 e)\rangle$. To check this, the two discs of §9 now give $v'/z\sim T$ or $1/T$ with the orientation where the small first root has slope one. Interchanging the roots negates the slope. This implies that the difference of the two scalar readings, with that slope, lies in $\langle\tau\rangle$. On the positive field each reading is also in $\tau^\perp$ by the two pure torsions $\tau t,\tau e$. These constraints together have dimension the one-coordinate local dimension, so are exactly the image by local duality. Descent gives the asserted one-dimensional additive diagonal on the nonsplit field. The same reasoning when $\tau=0$ gives the full diagonal, as before.

Start with the genuine lift of $\theta y$ with $s=-\theta$ from the true $e_2-e_1$ axis on $T=9$. On the second neighbor the additive first Kummers supported on $\langle Q,R\rangle$ are exactly the line
$$
                          \langle\theta(Q+k_3R)\rangle .
$$
The alternating obstruction of the mark lemma of C09/c09local.tex is zero on a line. This use of the lemma does not require $\theta_3=0$. The lattice inclusion and the lower annihilator are unchanged, and the first digit on $Y$ is scalar because $d_3=0$. Thus there is an opposite first Kummer $W$ with $W_h=\theta$. Adding $\lambda W$ gives $s=0$, and the adjustment by $\lambda\partial h$ gives (10.1) since $K_1=\langle\tau\rangle$. All these conditions persist under restriction, including to fields killing $\tau$.

At the prescribed old places the extra test for the restricted first interpolation is $\sum_w\inv_w(A_{1,w}\cup\theta)$, zero by (10.1). The universal tests vanish by C09/universal.tex. Apply C22/universal.md §4. A local coboundary in the restricted affine module on $r,y,b,b^*,z$ has only the scalar frame and lower changes by vectors with **no $h$ coordinate**. Therefore it preserves (10.1). Indeed the frame does not change this third letter since its two predecessors vanish. Each lower vector has an integral lift perpendicular to $w_1$, using $B,b^*,e-e_2,w_2$. Additional last-layer coboundaries can be absorbed in the same way as before. At the auxiliary sites the lift is from a torsion center with $h=0$, so lift it on these same perpendicular vectors and its projection is exactly zero. This proves that the resulting global $X_2$ has $s=0$ and retains (10.1) everywhere. In particular the global cochain $A=0$ gives the projected-letter matching required in §5.

Each subsequent three-prime movement of C22/three-prime.tex has old changes inside the still smaller tensor, consisting of a frame and a lower coboundary on $b+b^*,y,z$. The new sites have $X'_2=0$. Thus (10.1) persists throughout. No one-prime step to kill $\mathcal L$ is used.

### 10.2. Required ranks and the last witness

Use $A=\langle\theta\rangle$, with both tame signs at the chosen ramification having $\theta=0$. The target first spaces are
$$
 \begin{array}{c|cc}
 &\text{odd}&\text{additive}\\\hline
 E_1&\langle\tau,d\rangle&\langle\theta,\gamma\rangle\\
 E_2&\langle\tau-d\rangle&\langle\theta\rangle\\
 F&\langle\tau t,dt,(\tau+d)e\rangle&
                0\ \text{or }\langle x,\delta_t t+\delta_e e\rangle .
 \end{array}
$$
Here $x=\theta t$ when $n\ge6$, or $x=\theta(t+k_3e)$ when $n=1$, retaining only the locally allowed row if present. The fixed rows follow from the arguments in §§2,9, now with no $s$ component. The indices are $k_1-h=k_2-h=0,\ k_F-2h=3-2r$ with $r=0,1$. The simultaneous graph argument is recorded by C24. It allows the last hyperplane to take value one on $\gamma$ and, when needed, readings $(1,0)$ on the surface witness. The $\theta$ reading is zero.

Use the last move of C22/three-prime.tex with those readings. The switched two-layer representative is zero at the three new primes. In particular the counterpart of the witness computation in §3 has no slope term there, and gives exactly $\kappa_1(F_2)-\xi_y(F_2)$ at site 2, up to the fixed orientation. The other two new sites have zero witness. The old terms are fixed as in §3. Use the odd projection of the commutator with $(d,\tau,\theta)$ readings $(1,1,0),(0,0,1)$. The $\xi_y$ value is zero and the $\kappa_1$ value one. This computation uses no independence of a zero $s$. The available choices avoid both forbidden values if there is a surface test, or the one otherwise. Thus the additive radicals are $0,\langle\theta\rangle,0$, respectively. The odd primary and torsion assertions are unchanged.

Apply the ordered norm. Its frozen quotient only needs $U_z=0$, supplied by the negative tame copy and the two odd elliptic rows. Preserve all primary pairings by the procedure of C09/c09norm.tex. The projected matching at $s=0$ is already literal. The stronger tensor prescriptions of §5 may be used for $\theta$, preventing extra $\theta y$ shifts at old places. The Kummer and finite-group arguments there use the disjoint additive radicals $0,\langle\theta\rangle$ in place of $\langle s\rangle,\langle s-\theta\rangle$. The same genuine $d$ point exists, and every other assertion needed for the opposite tests is identical. In particular the torsion correction uses the zero class and a genuine $-\theta$. This proves the same conditional conclusion in this case.
