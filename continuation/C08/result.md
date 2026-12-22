# C08 • The split-output restriction on the reversed pencil

All references are to the cubic project snapshot 8983a79. The calculation is about the specific labels, orientation and first Kummer conditions in `paper/reversebridge.tex`, Proposition `reversebridge:target`. It makes no assertion of a counterexample to solubility or to Brauer–Manin. The negative result needs no analytic or finiteness assumption.

## Further results and tests

* [rough.md](rough.md) applies an angular character estimate to retain the two prescribed prime outputs per norm while forcing every fresh prime of the third irreducible cubic to be simple, of absolute degree one and larger than a fixed power of the height. Their number is now bounded, but their individual Frobenius classes are uncontrolled. This improves the last paragraph of the two successive prime-plane applications below.
* [branch.md](branch.md) proves the radical formula for the pure first classes, and gives a conditional four-prime criterion for the first branch class even when both pure first indices are large.
* [spin.md](spin.md) gives a mixed higher comparison for independently variable norm inputs and a fixed $\gamma$. The unrestricted third output is still a constraint.
* [donor.md](donor.md) gives a local cubic completion and applies it, subject to the draft inputs, to the conductor-three case $d=-2$, $v_3(u)=1\pmod3$, $[uU]_3=0$, $w_3$ ramified, with $u,U$ independent. Together with C07/result.md this leaves the ramified $v_3(u)=2\pmod3$ case in that approach. C27/uniform.md and C27/split.md explain the local limits of a common scalar condition in the latter case.
* [symbols.md](symbols.md) records degree-three tensor identities and an obstruction to removing their mixed terms by universal Steinberg pairs. [octahedron.md](octahedron.md) controls arbitrary pair weights on three linear forms in a single relation under the uniform analytic inputs described there. Extending this to the exceptional two-dimensional input and deriving the actual higher functional remain open.

The main finite checks are `checks.py`, `spin_checks.py`, `cubic3.py` and `symbols.py`, each run with `python3`. They do not test any global analytic theorem or finiteness hypothesis.

## A direct two-parameter construction

Write $K=k(j)$, $j^2=-3$, $\zeta=(-1+j)/2$, with $K/k$ quadratic. Use $\mathrm{Im}(a+bj)=b$ and additive notation for cube classes. Let $w\ne0$ be the ordinary character of the frame, $u,U$ the sign classes of the frame, and $\gamma$ any ordinary character. Choose $C,D\in K^\times$ with classes $\gamma,w-\gamma$, viewed as anti-invariant cube classes. Thus $N(C),N(D)$ are cubes in $k$. Take $A_*=uCD$, representing $u+w$.

For independent variables $s,d'\in K$ put
$$
 B=Cs^3,\quad A=D(d')^3,\quad
 G=\operatorname{Im}B,\quad H=\operatorname{Im}A,\quad
 R=\operatorname{Im}(B\bar A).
$$
Work where $GHR\ne0$. Since $AG-BH=R$, the two ratios
$$
             h_+=BH/R,\qquad 1+h_+=AG/R
$$
have the required difference. Put
$$
 c=[H/R],\quad M=[GHR],\quad T=[GHR/u],\quad M_0=M+U.
$$
Then $[h_+]=\gamma+c$, $[1+h_+]=w-\gamma+M-c$, and
$$
 h_+(1+h_+)=CD\,GHR\,(sd'/R)^3.
$$
The point $(l_0,l_1,l_2;Z)=(h_+,1,-1-h_+;-sd'/R)$ lies on the $E(M+w)$ model at literal coefficient $CDGHR=A_*GHR/u$. Its negative conjugate has class $\gamma-c$. These are actual points over $K$ with the required descent on the pair. No square-root extension or norming points down is needed. In particular this verifies the first labels in §4 of `notes/reverse-twonorm.md` directly. To see the precise change of variables there, for $\gamma=w$ take $C=A_*/u,D=1$, and given the old $s_o,d_o$ set $s=s_o$, $d'=s_o\bar d_o$. Then $G=G_o/u$, $H=R_o$, $R=N(s_o)^3 H_o/u$, giving the old $c,T$.

Conversely if a pair of actual ratios $h_+,\bar h_+$ has the required classes and labels, $[h_+]=\gamma+c$ and $[1+h_+]=w-\gamma+M-c$. Thus $h_+=B r$, $1+h_+=A t$ for some $r,t\in k^\times$ and some $s,d'$ as above. Unless $h_+\in k$, the vectors $A,B$ are independent over $k$ and necessarily $r=H/R,t=G/R$. The same assertion holds locally, including the split quadratic algebra, with the involution interchanging components. On that open, local ratio data with the given $\gamma$ therefore lift to $s,d'$ and weak approximation works on those two unrestricted inputs. At split places multiplying their components independently by cube roots of unity realizes each choice of $Z$ for those ratios. This does not give arbitrary old $\gamma$ for a fixed global $\gamma$.

For a coefficient $E$ of anti-invariant class $e$, the binary cubic $\mathrm{Im}(E v^3)$ has a $k$-rational projective zero precisely when $e=0$. A zero makes $E$ scalar times a cube, so $e$ is both invariant and anti-invariant, hence zero. Conversely for a cube coefficient the cubic becomes $3y(x-y)(x+y)$ after a linear change. The same proof works at split places because a nonzero zero then has both components nonzero. The three cubic labels on $s,d',s\bar d'$ are respectively $\gamma,w-\gamma,2\gamma-w$. A split third form in any ordering thus forces
$$
                        \gamma\in\{0,w,-w\}.
$$
If $\gamma,w$ are independent, the three are distinct cyclic cubic root fields in the common bicyclic extension. Indeed over $K$ the three roots of each equation are permuted by translating their cube-root exponents by the character of $\bar E/E$, and conjugation reverses both $\zeta$ and the quotient. A complementary change of independent variables $s=v d'$ makes $G=\operatorname{Im}(C(vd')^3)$ the relative output and $R=N(d')^3\operatorname{Im}(C\bar D v^3)$ the other independent input. The factor $N(d')^3$ is ignored in cube classes.

## Local obstruction even for a surface with a rational point

Take $k=\mathbb Q$, using $d$ for the frame parameter, and set
$$
 d=4,\quad U=63,\quad \alpha=1+2j,\quad D_0=-5683,\quad
 a=UD_0/13,\quad A_1=\alpha/a,\quad u=a^3/D_0.
$$
Then $N\alpha=13$, $uA_1\bar A_1=U$, $d^3-U=1$, so $h=0$. The classes $u,U$ are independent ($5683$ is prime), $w=[\bar\alpha/\alpha]\ne0$, $v_3(27U)=5$, and there is no denominator prime of $d$. These are outside the sufficient inequality of `paper/reverseconstant.tex`, Corollary `reverseconstant:denominator`. The surface equation in `reversebridge:notation` has the rational point
$$
       x_0=1,\quad x_1=13/A_1,\quad x_2=13/\bar A_1,\quad Z=a .
$$
For a direct check multiply its equation by $A_1\bar A_1$. The remaining equality is $U+13^3\operatorname{Tr}(\bar\alpha/\alpha)-3d\,13^2=D_0$, since the trace is $-22/13$. In particular the surface has a Brauer-orthogonal family.

Let $F/\mathbb Q_{13}$ have finite degree prime to three. It contains $\zeta$. Identify ordinary and sign coefficients by one component. Here $w$ ramifies since $\alpha$ has valuations $1,0$ in $K$ over $13$. The class $U$ is a noncube unit because $63^4\equiv3\pmod{13}$. Both properties persist over $F$, and $u=-U$ as local classes since $D_0\equiv U\pmod{13}$. The local cubic space has dimension two with basis $w,U$ and perfect alternating cup form. Equivalently the unramified cubic extension has norms of valuation divisible by three, showing $U\cup w\ne0$. The model of $J$ in `paper/reverseweak.tex`, $y^2-3dxy-y=x^3$, has unit discriminant $27U$.

Suppose the upper conditions of `reversebridge:target` hold over $F$ with the indicated paired labels. Necessarily $c$ ramifies, since otherwise the triple action is unramified, $B$ has good reduction by the sum-zero construction and prime-to-13 quotient, and its Kummer condition is unramified, excluding $z=(-w,-\gamma)$. The necessary local cochain identities in `reversebridge:cochains` give
$$
       c\cup\gamma=0,\qquad c\cup w+U\cup\gamma=0 .
$$
Hence $\gamma=t c$ and $c\cup(w-tU)=0$, giving $c=r(w-tU)$ with $r=\pm1$. The companion condition forces $T=\ell c$ with $\ell=\pm1$. Indeed an unramified twist has good reduction while for a ramified twist the local line is the torsion label by `paper/reverseupper.tex`, local linear algebra. If $t=0$, the two paired labels $\pm c$ would both have to lie on the lines of $M\pm w=T-U\pm w$. Neither is proportional to $c=r w$. Thus $t=\pm1$. On the axis indexed by $t$ the required class $2t c$ ramifies. Its label is $M+t w=(\ell+t r)c$, so $\ell+t r\ne0$, giving $\ell=t r$. In summary
$$
           c=r(w-tU),\qquad \gamma=t c,\qquad T=t w-U,
                    \qquad r,t\in\{\pm1\}.
$$
In particular **no choice $\gamma=0,w,-w$ works**, in either orientation. Every extension of $\mathbb Q$ of degree prime to three has at least one completion above 13 of degree prime to three. Thus no allowable global extension removes this obstruction. This also rules out solving the difficulty by only permuting which of the three cubics is split. It does not rule out other constructions with variable $\gamma$.

## Good fresh factors

Suppose a finite place is away from 3, of good reduction for the fixed data, with unit representatives $C,D,u,U$, and only one form vanishes with valuation prime to three, the other two being units. At $G$, the residue $B$ is an invertible scalar $b$, hence $\gamma=0$ and $b$ is a cube by the norm condition. There $R\equiv-bH$, so $c=0$. At $H$, $A$ reduces to a scalar cube and $R\equiv A G$, whence $w=\gamma$ and $c=M$. At $R$, $B/A$ reduces to a scalar cube, $G/H$ is a cube, and $\gamma=-w$, $c=-M$. The conclusions hold also using unit projective representatives, dividing out any cube factors from coordinate rescaling.

At $G$ the upper conditions need no restrictions on $w,u,U$. Both paired ratios reduce to $-1$ on the ramified twists, hence the actual points are zero modulo 3 by the reduction argument at type $s$ of `paper/reverseconic.tex`. The branch is unramified, so the local bottom also matches by its unramified $\pi$-boundary. At $H$ or $R$ the branch forces $w=\gamma=0$ and the companion forces $u=0$. This follows after quadratic restriction if necessary, since the ramified branch graph has no nonzero unramified vector. Conversely these conditions suffice here. The branch and omitted axis have zero prescribed class, $c=\pm T$, and the paired points become opposite torsion points modulo 3 on the same local twist, so opposite divisions give the lower compatibility. This argument concerns existence of compatible local divisions. It does not identify their changes in a global pairing.

Thus in the independent case only two of the three cubics need fixed splitting conditions for local compatibility. The remaining output $G$ may be rough, but its unknown factors change the scalar Selmer groups. The two-norm estimate as stated in `notes/reverse-twonorm.md` supplies no prescribed Frobenius for this irreducible third output.

## A local-to-global specialization with unrestricted third output

The following is conditional on `paper/normprimes.tex`, Corollary `normprimes:product`, and on the old geometric inputs of `paper/reverseconic.tex`. It gives simultaneous *local* compatibility, with actual global points on the exchanged pair, when the fixed split-output method is obstructed. It does not give the full Selmer conclusion.

Start with the degree-eight data of `reverseconic`, including both binary orientations and both choices of $m^2=N(1+h_+)$ above a Brauer-orthogonal family. Use the same prime-to-three base extension disjoint from the fixed frame field. One may include extra local scalar data where $w=\gamma=0$. Call the fixed finite set $S$. Use $B_0=\bar A_*/A_*$ for any fixed initial representative $A_*$ of $u+w$ and enlarge the initial set to include its support and that of $\operatorname{Im} B_0$. It has class $w$ and norm one. At $S$ the prescribed $\gamma_v,c_v$ are local for the moment. We have
$$
 \sum_{v\in S}\operatorname{inv}_v(\gamma_v,b)=0\quad(b=u,U),\qquad
 W(c)=W(m^2-1)=0,\quad
 W(x):=\sum_{v\in S}\operatorname{inv}_v(w,x_v).
$$
The first two sums and $W(c)$ cancel by the two orientations, after tracing from the $m$ algebra of constant degree two. The last equality is the input Brauer evaluation in `reverseconic:brauer` and the subsequent ray argument, with the same multiplicities. For all archimedean and finite places we can work off the zeros and poles of $h_+,1+h_+,\operatorname{Im}h_+$. At a scalar datum perturb the ratio by a sufficiently small nonreal element of the quadratic algebra. Cube classes, square classes and point classes modulo 3 are locally constant after identifying the nearby twists by near-one roots, so this preserves the required local data.

**Globalizing the character.** Choose a single ordinary $\gamma$ with these restrictions and precisely one further ramified prime $p_*$ outside $S$. Require $p_*$ split in $K$ and trivial on $u,U,w$. In detail, fix a nonzero inertia value in one component of a split prime. Its cup with the unramified sign evaluation is a nonzero multiple of that evaluation, independent of the prime under the same residue convention. On the entire finite space of sign characters unramified outside $S$ prescribe the evaluation cancelling the sum of the old symbols against the specified $\gamma_v$. It is zero on $u,U$ by the displayed equalities. Chebotarev realizes it, with $w$ zero independently since over $K$ the two character spaces have opposite eigensigns. Poitou–Tate exactness for local conditions zero on $S$, unramified elsewhere, now realizes the old restrictions and the specified inertia. This is exactly the localization argument in `reverseupper`, “Selecting evaluations”. In particular $\gamma,w$ are independent by the new ramification.

At $p_*$ use type $r$ of `reverseconic` with $c=T=-\gamma$, after identifying signs on the chosen component. For instance take a small $t$ with class $-\gamma$, and the two components $h_+=-1+t,\ h'_+=1/t$. Then $1+h_+=t$, $N(1+h_+)=1+t$ is a square, the required paired point classes are $0,T$, and the omitted axis has class $-T$. They reduce to the origin or opposite torsion as required. The branch vector is $(0,c)$, with the lift from the type $r$ calculation. This added place costs nothing in $W$ since $w=0$.

**The two cubic ray conditions.** Now fix global $C,D$ as in the direct construction. The representative $u C D$ and the initial $A_*$ differ by a cube, so working on the fixed paired models changes only their $Z$ scalings. Use the direct inverse at all old places to obtain local $s,d'$ retaining the actual paired points modulo 3, since multiplying $s$ by an available cube root of unity preserves all three forms and adjusts the chosen $Z$ on each split component, or on the whole quadratic-field component in the nonsplit case.

At each original place form
$$
 B_*={\bar h_+(1+h_+)\over m h_+},\qquad d_*=m^2-1.
$$
It has class $w$ and norm one. Since $h_+=d_* /(1+m B_*)$,
$$
 \operatorname{Im}h_+=-m\operatorname{Im}B_*\,{N h_+\over d_*}.
$$
Here $[N h_+]=2c$, $[m]=M-c$, and $[\operatorname{Im}h_+]=[GH/R]=M+[R]$. Therefore
$$
 [R]=[\operatorname{Im}B_*]+c-[d_*],\qquad
 [H]=[\operatorname{Im}B_*]-c-[d_*].
$$
The difference $[\operatorname{Im}B_*]-[\operatorname{Im}B_0]$ pairs trivially with $w$ **at each place**. Indeed $B_*=B_0 t^3$ in the local quadratic algebra. The form $\operatorname{Im}(B_0 t^3)$ is its leading coefficient $\operatorname{Im}B_0$ times a norm of a linear expression from the cyclic cubic field of $w$. For a direct check of the field, a projective root satisfies $(t/\bar t)^3=\bar B_0/B_0$ over $K$, giving translation by $w$ on the three roots. Inversion and conjugation of $\zeta$ cancel for the involution, and the affine translation character agrees with $w$ on $K$, hence on $k$ by restriction. Dividing by the leading coefficient gives the norm expression over $k$ and after every localization. The cyclic norm identity for the local cup proves the claim. Reciprocity on the fixed scalar $\operatorname{Im}B_0$ and the old equalities therefore give
$$
                         W(H)= W(R)=0.
$$
Any further good places needed by fixed representatives, coordinates or conductors can be added with all three outputs units modulo cubes. If a coefficient has valuations divisible by three, first absorb them into the variables by local cube rescaling. Then exclude the bounded number of forbidden projective directions successively, choosing $d'$ before $s$, and require invertibility in the quadratic algebra. The small residue fields were included initially. At such new places $w$ is unramified, so the sums remain zero. All local points and bottom comparisons there are unramified. In particular the same two sums hold on enlarging $S$ in this manner.

**Two successive applications of the prime-plane statement.** Choose $d'$ first with the old data so $H$ has just two fresh prime factors to first order, split on $w$ and trivial on $u$. The root field is $L_{w-\gamma}$. The two Frobenius conditions are compatible over this field: the restriction of the cyclic field of $w$ is independent of it, and $K(\sqrt[3]u)/k$ is an $S_3$ extension for nonzero $u$ (just $K$ for $u=0$). The product extension over the root field has abelianization the cyclic $w$ factor and the quadratic factor. The cyclic product condition is precisely $W(H)=0$, by functoriality of the Artin map under the norm and the fixed leading coefficient of the binary cubic. The quadratic product is whatever the old ideal ray requires. Choose one prime split in $K$, and choose the other parity to match. At a split prime prescribe identity also on the cubic sign coordinate. At an inert prime $u$ is automatically a cube since the residue field has size $2\bmod3$. This checks the full abelian product condition over the root field for these particular requirements. It does not authorize arbitrary further Frobenius specifications.

Fix this $d'$ and put $s=v d'$. The second independent polynomial is $R'=R/N(d')^3=\operatorname{Im}(C\bar D v^3)$, with root field $L_{2\gamma-w}$. At the two new $H$ primes require $R'$ to be a unit and $v$ invertible, which also makes $G$ a unit since $A$ reduces to an invertible scalar. At primes of $N(d')$ outside the old set, $d'$ is projectively primitive (else $H$ would have order at least three), vanishing on one component only. Require $v$ invertible and $R'$ a unit, which makes $G$ a unit too. These extra choices contribute zero to $W(R')$. Apply the same prime-plane result over the second root field, using $W(R')=W(R)=0$. The two fresh factors of $R'$ are distinct from the $H$ factors, split on $w$ and trivial on $u$. Their $G$ values are units by proportionality to $A$ in the residue algebra. Outside the enlarged set the inputs $v,d'$ are projectively primitive. At a remaining prime with $G$ of nonzero valuation modulo three, $A$ is invertible, $H,R'$ are units and $B$ cannot reduce to zero in the algebra (else $R'$ would vanish), so the good $G$ calculation applies. The resulting $c$ is nonzero by the $H$ valuations.

Consequently, conditional on the stated inputs, all local first Kummer conditions and the local lower adjustment hold with a *single* twist and actual global paired points, while $c$ has only **four** further primes beyond the chosen data and the one prescribed $\gamma$ prime. $T$ also has the uncontrolled $G$ support. The number and mutual Frobenius data of these factors are not supplied by this argument. No implication for the global lower functional or for the size of either scalar Selmer group is asserted.

## Fixed-character lower variation via two compatible ray changes

This part uses the cochain conventions of `paper/reverselower.tex`, especially `reverselower:functional` and `reverselower:rays`, and is conditional on the full Frobenius version of `normprimes:product`. There is no appeal to the proposed Gowers estimate or to a prime sieve here. The statement concerns the fixed tests, which may be smaller than the full test space.

Write $E=L_w L_\gamma$, an elementary bicyclic extension of $k$, and now use
$$
 H=\operatorname{Im}(D(d')^3),\quad
 P=\operatorname{Im}(C\bar D v^3),\quad
 G=\operatorname{Im}(C(v d')^3).
$$
Thus $P=R'$ above. Take literal representatives $c=H/P$, $M=GHP$, $T=M/u$. The two input fields for $H,P$ are $L_{w-\gamma}$ and $L_{w+\gamma}$ respectively. Fix a finite set $S$ including all old profile places, $p_*$ and the fixed coefficients, with ordinary character space $A_S$ unramified off $S$. Extra good primes for ray manipulations will not enlarge this space. At each of the four fresh $H,P$ primes impose $w=\gamma=u=U=0$, fixing the ordinary evaluations of $A_S$ and arbitrary compatible sign evaluations. Identity on $U$ is available by exactly the same inverted-sign argument as for $u$. These ordinary evaluations may be chosen initially subject to the two abelian product conditions, then held unchanged. If desired make all four primes split in $K$. The quadratic product for $H$ can be flipped by multiplying the input $d'$ locally by a uniformizer at an additional good inert prime, thereby multiplying $H$ and $G$ by cubes and preserving the ratios, points under local identifications and all primary data. Similarly scaling $v$ handles $P$. Before scaling take invertible inputs with all forms units there. Each of these changes is made **before** choosing the ray groups.

Let $\mathcal D_S=\mathcal D\cap A_S^2$ with $\mathcal D$ as in `reverselower:test`. Then $\mathcal D_S$ is the same throughout these searches. Indeed at each fresh $H,P$ prime both unramified coordinates must vanish, by $c=\pm T$ ramified, $U=h=0$ there (here we take $h=0$ globally). At $G$ primes the unramified branch admits both coordinates and the omitted-axis contribution can be zero. Other good places are unchanged. It is harmless to give $S$ additional good places of fixed unramified local type if needed for denominators.

**Claim.** The possible changes of $\mathcal P|_{\mathcal D_S}$ include every functional killing
$\mathcal D_S\cap\langle w,\gamma\rangle^2$.

Choose finitely many good auxiliary places split in $K,E$ realizing a basis of $(A_S/\langle w,\gamma\rangle)^*$ by Frobenius. This is possible by restriction to $G_{KE}$, since every ordinary character vanishing there is in the displayed span. The two sets of controls $\beta_{H,v},\beta_{P,v}\in(E\otimes k_v)^\times$ are independent. At an auxiliary place take one component a uniformizer to a power $0,1,2$, and all other components one. Fix elements $\sigma_H,\sigma_P\in\operatorname{Gal}(E/k)$ with
$$
       (w,\gamma)(\sigma_H)=(1,1),\qquad
       (w,\gamma)(\sigma_P)=(1,-1).
$$
For either $F=H,P$, write $F^{\rm new}/F^{\rm old}=f$. We obtain $\alpha_F\in E^\times$ with
$$
 N_{E/k}\alpha_F=f^e,\qquad e\equiv1\pmod3,
$$
near one at the old places, with valuations those of $\sigma_F\beta_{F,v}/\beta_{F,v}$ at auxiliary places, and elsewhere supported only on lifts of the corresponding changing prime factors.

Here are details on the product constraints. Enlarge the fixed ray modulus over $E$ to be invariant and take its 3-primary field, in compositum with the ordinary abelian data over $k$. Call this extension $M'/k$; it is a 3-extension, abelian over $E$. For each $F$, let $L$ be its input field above. The initially prescribed product over $L$ in $\operatorname{Gal}(M'/L)^{\rm ab}$ maps trivially to $\operatorname{Gal}(E/L)$ by $W(F)=0$. Hence it lifts to $\operatorname{Gal}(M'/E)$, giving two initial Frobenius choices there (one may be the identity). Their sign refinements use the separate inverted extension. For a variation, lift $\sigma_F$ to $\operatorname{Gal}(M'/L)$; this is possible precisely because $\sigma_F$ fixes $L$. Lift the 3-primary ray class of a $\beta$ approximating all $\beta_{F,v}$ and one at the other fixed places, with modulus factors removed, to an element over $E$. The commutator of these lifts is a permissible change of one prime, trivial on every ordinary abelian value over $k$ and trivial in the abelianization **over $L$**. On $E$ rays it is the desired difference $(\sigma_F-1)[\beta]$. Choose the sign part unchanged. The argument requires just one lift of each prime with the specified class, which conjugacy in `normprimes:product` supplies.

Take $e\equiv1\pmod3$ annihilating the prime-to-three ray part and use the $e^{-1}$-power on the 3-primary difference. The ratio of the lifted divisor products raised to $e$ therefore has a generator with the specified local approximations. Its norm differs from $f^e$ by a global unit. Use the unit-detecting places from `reverselower:rays` for units modulo $3^n$-th powers, with $n$ so large that $3^{n-2}$ kills the 3-power roots of unity at every nonarchimedean old place. At the detecting places use the same local input units in the two searches and prescribe the generator near one. The residual unit is a $3^n$-th power $u_0^{3^n}$. Correct the generator by $u_0^{\pm 3^{n-2}}\in k$, using $[E:k]=9$. As in that lemma the factor tends to one at old places with increasing precision, and changes no good valuations. These arrangements use fixed fields throughout. The $P$ search comes after $d'$; extra places avoiding $H$ and $N(d')$ are unramified for the fixed ray fields and contribute no change to the product constraint since the $P$ input is required to give a unit there. One can exclude coincidences between the variable primes in the finite list of searches in the same way.

To compare the cochains, for $a=w,\gamma$ use $\alpha_{F,a}=N_{E/L_a}\alpha_F$. Its norm to $k$ is $f^e$. The weighted-root primitive $V_{\alpha_{F,a}}-a[f^e]$ in `reverselower`, “The relative ray calculation”, has differential $[f]\cup a$. Here $a[f^e]$ is the pointwise product. At an old place its value is $j_F a$ for the chosen root offset of $f$, with the product root chosen to be the $e$-th power of that root. At an auxiliary place where $E$ splits, its ramified part is
$$
             -a(\sigma_F)[N_{E/k}\beta_{F,v}].
$$
Indeed taking the norm to $L_a$ replaces $\sigma_F$ by its projection, the $a(\sigma_F)$-th power of the fixed generator there. The weighted sum of differences of the three valuation coordinates is the negative of that exponent times the sum of the valuations.

Take the $H$ primitive minus the $P$ primitive for each of $p,q'$ using $a=w,\gamma$ respectively. The differentials are correct since $\Delta c=[f_H]-[f_P]$ and $\gamma$ is fixed. The old local offsets agree with the chosen local lifts. More explicitly
$$
 h_+=C(v/\bar d')^3 c,\qquad
 (\bar h_+)^{-1}=\bar C^{-1}(d'/\bar v)^3/c .
$$
Thus the tangent-ratio offsets are $j_c,-j_c$ with $j_c=j_H-j_P$. The old changes of $p_v,q'_v$ are $j_cw,j_c\gamma$ by reindexing. The omitted-axis change $-j_T\gamma$ and paired change $j_T\gamma-j_c w$ cancel the first offset as in `reverselower`, “A cochain correction for the moving conductor”. Only these original lifts are used; no flat correction is necessary with fixed $\gamma$.

At the changing $H,P$ supports the fixed tests vanish. At a $G$-only support use unramified local branch lifts. This is compatible with the global paired divisions: the actual paired points reduce to the origin after untwisting, and any offsets of the first divisions give lower terms that are multiples of their torsion labels. Their ramified part is absorbed by the omitted-axis torsion label $M_0$, leaving an unramified discrepancy absorbed by the opposite unramified branch. The global primitive changes are unramified there by the divisor prescription. All other good terms are unramified except at the chosen auxiliary places. Consequently, in the order of cups of `reverselower:functional`, restriction to $K$ and division by two give
$$
 \Delta\mathcal P(r,t)=-\sum_{v\ \mathrm{aux}}\operatorname{inv}_v
 \left((t+r)\cup[N\beta_{H,v}]+(r-t)\cup[N\beta_{P,v}]\right).
$$
The two character combinations form an invertible change of basis over $\mathbb F_3$. The auxiliary evaluations therefore prove the claim.

The same computation applies to any fixed ordinary pair of tests vanishing at the $H,P$ outputs when only the two branch primitives are compared. In particular at $h=0$ the variation of the Cassels–Tate row for $(\gamma,0)$ against a fixed branch element $(y_1,y_2)$ is up to sign given by $(r,t)=(y_2,0)$, by the cochain $(-q',0)$ in `paper/reverseweak.tex`. This does not show such a row independent of the other tests.

**Remaining gap.** At an uncontrolled split prime of $G$ a full test may have its second coordinate ramified, since $W_0$ is then a ramified line. The calculation on $\mathcal D_S$ gives no conclusion on that varying component. The scalar Selmer groups have the same support issue. Also, the argument does not decrease a positive first-axis branch index at $h=0$. In particular it does not replace the hypothesis of `reverseconstant:denominator`.
