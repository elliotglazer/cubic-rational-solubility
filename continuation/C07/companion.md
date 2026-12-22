# The two extra companion signs in the single quadratic completion profile

Use [power.md](power.md), [C27/power.md](../C27/power.md) and the proposed one-place variant of [C06/power.md](../C06/power.md). This is a conditional comparison at the **primary companion** step. It produces no higher sign pairing on the branch. The hypotheses about old fields, simultaneous Frobenius tests, upper Selmer spaces and the lower comparison need their separate verifications.

## 1. Setup and claim

Write $X_T,Y_T$ for the sign and ordinary first Selmer groups on the companion, with $T=M-u$. Assume in all searches
$$
   X_T=\langle T,c,a_1,a_2\rangle,\qquad
   Y_T=\langle\gamma,\eta\rangle                                      \tag{1}
$$
with the listed bases. Here $T\ne0$ is the torsion boundary, the moving triples are given by the same fixed exceptional input modulo cubes, and $a_1,a_2,\eta$ are fixed. At three there is one nonsplit completion $F_3=\mathbf Q_3(\sqrt3)$, with $M=-U,\ c=\gamma=0$. There is also an old inert site of type $G$ with $w\ne0,\ c=\gamma=0$ and $M$ ramified. Each $a_i$ may be supported locally on these sites and its own private split $G$ prime with $u=U=w=\gamma=0$, and zero at every other old site. Here 'supported locally' concerns the prescribed old local values. At good primes outside the chosen old set the classes are unramified. The $a_i$ are independent, and independent of $u$ by their private ramification. The private $G$ primes can have $M$ on the line of the corresponding $a_i$. Require both $a_i$ zero at the three split scalar primes $H,P_1,P_2$ and at the split prime $R$ of the exceptional input. At the moving inert $G$ prime their vanishing is automatic.

The split scalar primes are taken with $u=U=w=0$, and $u=U=w=0$ is used also at $R$. All old actual local data are sufficiently close across searches for the near-point identifications of paper/reverselower.tex to apply. The only changes at other good places are the prescribed moving supports. We can enlarge the finite list of congruence places for any fixed comparison cochains, retaining old local data there. No auxiliary *valuation* on those added good sites is necessary.

Under these assumptions the three values
$$
 \operatorname{CT}_{X_T}(c,a_1),\quad
 \operatorname{CT}_{X_T}(c,a_2),\quad
 \operatorname{CT}_{X_T}(a_1,a_2)                                 \tag{2}
$$
have independent variations at a single split $H$ prime invisible on the rays over $L_w$ of paper/reverselower.tex. They may be set to $0,0,1$ in consistent units. This is conditional on the prime theorem providing the prescribed Frobenius classes. There is no additional class to impose at the moving exceptional prime.

If the ordinary pairing $\operatorname{CT}_{Y_T}(\gamma,\eta)$ is made nonzero simultaneously, then $c$ is Kummer under the elliptic $3$-primary finiteness assumption. In fact the ordinary isogeny kernel on the Tate–Shafarevich group has dimension two. The sign isogeny kernel has dimension at least two by (2) and at most three by the torsion boundary. Their difference is even by adjunction and the square orders of the two finite groups, hence the sign dimension is two. The pairing on that kernel is nondegenerate since it is nonzero. The preimage of its radical in (1) is precisely the span of $T,c$, proving the claim.

## 2. Fixed primitives

There are ordinary cochains $D_1,D_2,D_{12}$ with
$$
 dD_i=a_i\cup u,\qquad dD_{12}=a_1\cup a_2 .                      \tag{3}
$$
At the nonsplit places the target $H^2(k_v,\mathbf F_3)$ vanishes by local duality since $\mu_3(k_v)=1$. At the private split sites the other input of each symbol vanishes. At the other places the symbols vanish by the old zero requirements or unramifiedness. For the global assertion restrict to $K$, use the Brauer invariant theorem, and corestrict. The cochains may be chosen before all moving inputs. Add their ramification to the congruence set, with unramified local conditions at any new good places.

For two searches with the same exceptional input let $\tau_H,\tau_{P_1},\tau_{P_2},\tau_G$ denote the sign classes of the ratios of their stripped linear outputs. The ratios of norm factors are cubes. Thus the changes in the two first variables are
$$
 \tau_c=\tau_H-\tau_{P_1}-\tau_{P_2},\qquad
 \tau_T=\tau_H+\tau_{P_1}+\tau_{P_2}+\tau_G .                      \tag{4}
$$
Use the same $\gamma$, also at the level of cocycles, and consistent roots in (4). Close local classes can be compared over $K$ with roots whose offsets are $j_c,j_T\in\mathbf F_3$ at each old localization. The comparisons of total invariants over $K$ differ from those over $k$ by the factor two throughout.

## 3. A cancellation by the actual paired points

Use the coordinates of paper/reversebridge.tex, especially Equation (reversebridge:axiscochains), and the same CM orientation on the companion. Let the actual second cochains of the paired points be $b_+,b_-$. Put
$$
       k_*=b_++b_-,\qquad l_*=b_+-b_- .
$$
Then
$$
 dk_*=M\cup\gamma+w\cup c,\qquad
 dl_*=M\cup c+w\cup\gamma .
$$
The second equation follows by subtracting the negatives of $(M\pm w)\cup(\gamma\pm c)$ and using $-2=1$. The cochain $l_*$ has ordinary coefficient because the conjugation interchanging the two components acts by the extra sign on their second coordinates.

For the sign input $c$ on the companion choose a global second cochain $b_c$ with $db_c=-T\cup c$. This exists by local Kummer membership and the same Brauer argument as for (3). Thus
$$
         n_c=b_c+l_*,\qquad dn_c=u\cup c+w\cup\gamma .             \tag{5}
$$
Use actual local second lifts $b_{c,v}$ for $c$, and set $n_{c,v}=b_{c,v}+l_*|_v$. The ordinary cochains subtracted in the primary formula are still exactly $n_c-n_{c,v}$. In particular there is no need to compare the varying first labels at a moving prime via arbitrary root choices there.

Write $\Delta$ for second search minus first. At old places the identifications in paper/reverselower.tex give
$$
 \begin{split}
 \Delta b_{c,v}&=-j_T c+j_c T,\\
 \Delta l_*&=-j_T\big((\gamma+c)-(\gamma-c)\big)
                  +j_c\big((M+w)+(M-w)\big)=j_T c-j_c M .
 \end{split}
$$
Indeed the branch change of the tangent-ratio root on the plus and minus components is $j_c,-j_c$; multiplying a root by $\zeta$ translates the division by the chosen first-kernel generator, as in the calculation for $k_*$. The same rule on the companion gives the term $j_c T$ for the first cocycle $c$. Differences of sufficiently close points lift near the identity and give no additional class. Thus
$$
                      \Delta n_{c,v}=-j_c u.                      \tag{6}
$$
Its cup with $a_i$ has zero local invariant by (3). We can also use this argument on every comparison completion after restriction to $K$, since the restriction of each local cup in (3) is zero. At every good unramified place the changes can be taken unramified, using good reduction and the unramified division covers. At the other moving places the $a_i$ vanish by hypothesis. In particular the known paired second cochains have not introduced any additional ramified correction.

Now the global degree-two cochain
$$
                  a_i\cup\Delta n_c+D_i\cup\tau_c
$$
is closed by (3) and (5). In the pairing sum subtract its invariants. At the old places $\tau_c$ vanishes after restriction to $K$, and (6) applies. At good places where both terms are unramified their invariants vanish. At a moving place with $a_i=0$, $D_i$ is a character, unramified by the congruence preparation. Only $D_i\cup\tau_c$ remains, up to sign. It contributes its Frobenius value times the local valuation of $\tau_c$, in the same units at all split primes. One may use literal zero first cochains at such places over $K$, because the coefficient action is then trivial. This proves the first two changes in (2).

For the last, start with a global cochain $b_2$ for the sign input $a_2$, so $db_2=-T\cup a_2$. The difference cochain $\Delta b_2-\tau_T a_2$ with pointwise product has differential $a_2\cup\tau_T$. Its local actual change at the old places, with $\tau_T=0$ over $K$, is $-j_T a_2$. This has zero pairing with $a_1$. Repeat the same calculation with $D_{12}$ in place of $D_i$ and $\tau_T$ in place of $\tau_c$. Thus the change of the last pairing is the sum of Frobenius readings of $D_{12}$ with the valuations of $\tau_T$, up to a fixed unit. At an inert prime the ordinary Frobenius is squared on restriction to $K$, again giving the factor two.

## 4. Independent prescriptions

In $G_K$ choose elements $g_0,g_1,g_2$ with sign readings on $u,a_1,a_2$ the three coordinate vectors. They can be taken trivial on every specified ordinary character, in particular on $w$, by the separate conjugation eigenspaces. Their commutators on (3) have the three independent alternating determinants as readings, up to sign. These commutators are invisible to every ray over $L_w$, since both entries lie in $G_{L_w}$. They are also invisible on the fixed first-level splitting fields and on central tests of two ordinary characters. At the moving split $H$ prime all relevant first readings are zero. Thus the three central values are well defined on conjugacy classes, and multiplication by the commutators allows arbitrary translations of the three readings. Formula (4) has coefficient one on $\tau_H$ in both changes, proving the independence claim. In particular this argument is compatible with the relative norms over $L_w$ used to vary the lower entries. It does not assert independence of arbitrary rays over larger intermediate fields containing the commutators.

## 5. The ordinary companion row

This part is the cochain comparison of [lower.md](lower.md) §5 adapted to the variable $\gamma$ but fixed exceptional input. Suppose $\eta$ vanishes at all the terminal primes and $w\cup\eta$ is locally zero everywhere, as for an ordinary probe supported at its private places with $w=0$ and trivial elsewhere on the old set. Take a fixed ordinary primitive $d\mathcal E=w\cup\eta$. The global lift $b_\gamma$ with $db_\gamma=-T\cup\gamma$ now gives
$$
          d(b_\gamma+k_*)=u\cup\gamma+w\cup c .
$$
At old places the actual local change of this sum is $-j_c w$, with vanishing cup against $\eta$. Indeed the companion term changes by $-j_T\gamma$ and the two paired terms together by $j_T\gamma-j_c w$. For $n=b_\gamma+k_*$ the difference cochain $\Delta n+w\tau_c$ has differential $-\tau_c\cup w$, using the pointwise product in the added term. Thus
$$
            (\Delta n+w\tau_c)\cup\eta-\tau_c\cup\mathcal E
$$
is closed. Reciprocity gives the change of the ordinary pairing by the central comparison on $w,\eta$ with multiplier $\tau_c$, just as in paper/reverselower.tex. The disjointness from the lower rows still requires the exclusion (reverselower:extra) or its counterpart for the actual lower space. No condition on $\eta$ at the two sign tests beyond the stated local assumptions is used in §4.
