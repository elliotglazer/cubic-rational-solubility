# A proposed decision criterion for all rational diagonal cubic surfaces

21 December 2026. Research draft for scrutiny. This combines the primary pairing argument of [diagonal-independent.md](diagonal-independent.md), the [single-prime lemma](diagonal-grid.md), and the [secondary pairing proof](secondary.md). The latter is a new proposed argument and needs independent mathematical audit. The result concerns smooth diagonal surfaces. It does not settle arbitrary smooth cubic surfaces.

**Arithmetic input.** We use finiteness of the 3-primary Tate–Shafarevich groups of $D_m:y^2=x^3+16m^2$ over $k=\mathbf Q(\sqrt{73})$. The [19 December 2026 preprint](https://github.com/openai/math/tree/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026) announces much more, namely finiteness for abelian varieties over number fields. See also [independent Lean export checks and the explanation of their scope](https://math.mit.edu/~drew/openai-bsd/). No independent verification of that manuscript is part of this draft. We state the arithmetic input explicitly.

## 1. Arrangement of the four coefficients

Consider a smooth diagonal surface
$$
a_1 X_1^3+a_2 X_2^3=a_3 X_3^3+a_4 X_4^3,\qquad a_i\in\mathbf Q^\times.
$$
Use additive notation on $k^\times/k^{\times3}$ and its rational and local analogues. Signs are cubes. Any two equal rational coefficient classes give a rational point immediately. Otherwise put
$$
a=[a_2/a_1],\qquad b=[a_4/a_3],\qquad R=[a_1a_2/(a_3a_4)].
$$
After reordering the coefficients, one of the following two situations holds.

1. The classes $a,b$ are independent, and $a,R$ are independent.
2. The classes $a,b$ are equal and nonzero, and $a,R$ are independent.

Indeed translate the four classes by a common class. If their affine span has dimension three, any arrangement satisfies 1. If three are collinear, list the classes as $0,u,-u,v$ with $u,v$ independent. Then $a=u,\ b=v+u,\ R=-b$, giving 1. The remaining case has four distinct points in an affine plane over $\mathbf F_3$ with no three collinear. Of the twelve ordered nonzero differences at least two agree since the plane has eight nonzero vectors. The equal differences have disjoint endpoints, because repeated endpoints give equality of points or three collinear points. This gives the arrangement $0,u,v,u+v$, whence $a=b=u$ and $R=v$, giving 2. A line cannot contain four different points. All independence statements persist over $k$ and $K=k(\zeta_3)$ by restriction-corestriction of degree prime to 3.

For a class $x$ with a chosen representative write
$$
T(m,x)\colon xX^3+x^{-1}Y^3=mZ^3.
$$
It depends up to isomorphism only on the classes involved. We seek simultaneous solubility of
$$
T(m,a),\quad T(m',b),\qquad [m]-[m']=R. \tag{1}
$$
If the common value of the two original binary forms is $B$, the parameters are $a_1a_2B,a_3a_4B$. Indeed multiplication of a binary form by the product of its coefficients gives the left side of the corresponding $T$ after scaling the two variables by their respective coefficients. Since $a,b$ are noncubes, $B$ cannot vanish for a projective point and the two torsors have no points at infinity. Conversely, the class relation allows representatives with the same $B$, so a solution of (1) yields a point. It suffices to solve (1) over $k$: the line joining a point to its quadratic conjugate is rational and yields a third rational point by the cubic intersection, or the entire line lies on the surface. A point fixed by conjugation already descends.

## 2. Primary pairing facts used in the test

Let $E_m:y^2=x^3-432m^2$, also the Fermat cubic $X^3+Y^3=mZ^3$. Write $\phi:E_m\to D_m$ for the 3-isogeny with kernel $\mu_3$, and $\psi$ for its dual with constant kernel $\mathbf F_3$. The local Kummer image $W_v(m)$ for $\phi$ consists of all classes $x$ giving a locally soluble $T(m,x)$. For the torsor identification, over a cube-root extension the coordinate change $(X,Y)\mapsto (\sqrt[3]x\,X,Y/\sqrt[3]x)$ identifies the torsor with the Fermat cubic. Its Galois discrepancy is the translation $(X,Y)\mapsto(\zeta_3X,\zeta_3^{-1}Y)$ by a kernel point. This automorphism has no fixed point and takes the origin $(1:-1:0)$ to another point at infinity, fixed by the CM automorphism scaling $Z$. This identifies the Kummer class up to a fixed sign, harmless below.

At finite $v\nmid 3$ the image is the unit space if the valuation of $m$ is zero modulo three, and the line of $m$ otherwise. In the first case exclude a nonunit by distinct valuations, and use smooth reduction and the existence of finite-field points on a smooth genus-one curve for units. In the second case $m$ itself is soluble, so first subtract a multiple of $m$ to make the class a unit. Then any solution forces the two terms on the left to cancel to positive order after rescaling, giving a cube unit. At places above 3 compute by testing each of the finitely many local classes, using Hensel lifting and compactness on primitive projective representatives. Both completions above 3 are $\mathbf Q_3$, and neither contains $\zeta_3$. At a split place (meaning split in $K/k$) the image always has dimension one. At an inert prime away from 3 all units are cubes.

Let $S_m$ be the global subgroup satisfying these local conditions at every place. The primary alternating pairing $C_m$ on $S_m$ is the Cassels–Tate pairing from
$$
0\to\mathbf F_3\longrightarrow D_m[3]\longrightarrow\mu_3\to0.
$$
Its radical is the image of $\operatorname{Sel}_3(D_m)$, and the map onto that radical is injective if the dual $\psi$-Selmer group is zero. The twist class $[m]$ belongs to the radical because $T(m,m)$ has a point. See [Koymans–Smith, §1.3 and §4](https://arxiv.org/pdf/2405.09311), [Morgan–Smith, Theorem 1.3, Definition 3.2 and §6.1](https://arxiv.org/pdf/2103.08530) and [Morgan–Smith, Corollary 4.9(3)](https://arxiv.org/pdf/2206.13403#page=14). The algebraic isogeny and twist identities apply over $k$, and restriction and corestriction respect local Kummer images by point norms.

For $u,v\in S_m$, write $a_u,a_v$ for the $\mu_3$-valued Kummer cocycles using real roots. Their cup in $H^2(k,\mathbf F_3)$, via $\mu_3^{\otimes2}\simeq\mathbf F_3$, vanishes. At split places use the common line and alternating cup, elsewhere local duality gives zero. Restrict to $K$ and use the Brauer reciprocity sequence, then corestrict. We can choose
$$
dg_{uv}=a_u\cup a_v,\qquad g_{uv}:G_k\to\mathbf F_3
$$
unramified over $K$ outside 3 and the supports of the two arguments, also for any other pair with locally trivial cup. The reason is that $k$ has class number one, and $\operatorname{Cl}(K)[3]=0$. For the first, the Minkowski bound requires norms only 2, 3, 4 and the first two are supplied by $(9+\sqrt{73})/2$ and $17+2\sqrt{73}$ of norms $2,-3$. The quadratic subfields of $K$ have class numbers $1,1,4$ (see [the field of discriminant −219](https://www.lmfdb.org/NumberField/2.0.219.1)). Norming a 3-class to each forces each nonidentity involution to act by $-1$, which is impossible on a nonzero 3-class since the product of two is the third. Thus prescribed extra inertia corrections are ordinary Kummer characters over $K$, by realizing the desired valuations modulo cubes using the class group. Average the correction under conjugation and extend to $k$, since the cochain's inertia values at the extra primes are conjugation invariant by its differential. This is the normalization argument of [the primary cochain proof](diagonal.md).

We use the following comparison over $K$. Suppose $u,v\in S_m\cap S_l$, $[m/l]=0$ locally at a set $Z$ containing $2,3$ and the supports of $u,v$, and at each other place supporting $m$ or $l$ both $u,v$ are local cubes. Supports mean nonzero valuations modulo three. Then
$$
2(C_m-C_l)(u,v)
 =c\sum_{w\not\mid Z,\ w\mid ml}\operatorname{inv}_w(a_{m/l}\cup g_{uv}), \qquad c\in\mathbf F_3^\times . \tag{2}
$$
The union of the two supports is intended on the right. To recall the proof, the additive splitting of $D_m[3]\to\mu_3$ has extension cocycle a fixed nonzero scalar times $a_m$ over $K$. The Weil pairing identification is independent of the twist, by the CM coordinates in [Koymans–Smith (4.1)–(4.4)](https://arxiv.org/pdf/2405.09311#page=28). Thus the obstruction cochain in Morgan–Smith Definition 3.2 is a fixed nonzero scalar times $a_m\cup a_u\cup a_v$. Take the primitive $-c\,a_m\cup g_{uv}$. At $Z$ the actual local curve identification uses a local cube root of the quotient, so all terms agree. At the remaining bad places both arguments vanish over $K$, so the local lift terms vanish. At good places choose unramified lifts. This gives (2), with the factor two from restriction. At a split support prime with $u,v$ cubes the two conjugate local terms agree, and a uniformizer against the unramified character $g_{uv}$ yields its Frobenius value up to a common unit. The same argument applies whenever one argument is zero locally: if it is the second, the local lift term vanishes, and if the first, take its lift zero.

## 3. The finite test

Let $S_{\mathbf Q}$ consist of $2,3,73$ and the primes supporting the coefficient ratios. Let $S$ be all places of $k$ above these. Enumerate all rational local pairs $m_v^*,{m'_v}^*$ at $S_{\mathbf Q}$ with class difference $R$ satisfying $a\in W_v(m_v^*)$, $b\in W_v({m'_v}^*)$. Extend each pair of lists to $k$ and call the old conditions $W_1,W_2$.

For each pattern form auxiliary global twists $m,m'$ agreeing with those lists, with class difference $R$, and with all common new supporting primes splitting $a,b$ as cubes locally. Their existence is proved below. The two required primary classes then lie in the corresponding Selmer groups. If $a$ also satisfies all old conditions $W_2$ and $b$ also satisfies all old conditions $W_1$, impose the test
$$
(C_m-C_{m'})(a,b)=0. \tag{3}
$$
Otherwise impose no extra test. When $a=b$ this is automatic by alternation.

**Necessity and well-definedness.** At every new supporting prime of any two genuine parameters the two required classes are units satisfying a ramified line condition, so they are both local cubes. The genuine parameters and the auxiliary ones differ by the same twist on the two sides. In the cross-membership case compare them separately using (2) with $Z=S$. The right sides agree and cancel upon subtraction, since all the new supports are common across the two sides. Hence (3) is independent of the auxiliary parameters. For a rational solution the genuine two terms vanish by solubility of the first argument on one side and the second argument on the other. This proves necessity.

**Effectivity.** All global finite cochains can be found by enumerating finite Galois extensions of $k$ and testing the differential, ramification and character identities. Existence is given above. To compute the two primary values over $K$, use the indicated primitive in the Cassels–Tate formula and compute the finitely many local lifts. Local Kummer points in a prescribed nonempty class can be found by enumerating points algebraic over $k$ in the chosen completion: their density follows by étale coordinates and Hensel lifting, and a local Kummer class is open. The division cocycles are finite algebraic data, adjustable by coboundaries to match representatives. At the finitely many relevant completions of $K$, compare each resulting 2-cocycle with the three multiples of a uniformizer cupped with an unramified generator. Equality up to a coboundary can be found by finite-extension enumeration over the henselization, running the three searches in parallel. Here the cocycles and these three representatives are $\mu_3$-valued, so the comparison may be made in $H^2(K_w,\mu_3)$, which is the 3-torsion of the local Brauer group by Hilbert 90. Finite extensions and finite cocycles are witnessed on finite quotients. This supplies an algorithm without any efficiency claim.

The proposed criterion is that **at least one finite pattern passes**. The rest proves sufficiency.


## 4. Common old spaces and the single split prime

Fix a passing pattern. Append a set $Q$ of primes inert in $K/k$, outside $S$, always with valuation one for both twists. Let $P$ consist of all classes supported on $S\cup Q$ and $L_i\subset P$ of those satisfying $W_i$ at $S$. We can make the localization of $P$ onto the full direct sum of the old local cube-class spaces surjective. First use old generators for valuations. For units take as many inert generators with specified old unit classes as needed. Indeed prescribe unit congruences deep enough to fix the classes, choose signs above the two primes over 3 to make the norm $-1\bmod3$ (signs are cubes), and require total positivity. A prime in the corresponding narrow principal ray class then has a generator with exactly these congruences, and its norm ensures inertness. We can add more inert generators with trivial old classes.

If $I_i$ counts the inert primes away from 3 with twist valuation nonzero modulo three, including $Q$, then
$$
\dim L_i= I_i+\sum_{v\mid3}\dim W_i(v)-1. \tag{4}
$$
Indeed $P$ has a basis consisting of the finite prime generators and one fundamental unit. Each old split prime and each old inert unramified prime away from 3 contributes one generator and one condition. Ramified inert primes away from 3 give no condition. Above 3 there are two generators and $4-\sum_{v\mid3}\dim W_i(v)$ conditions. Surjectivity makes these counts exact. Both dimensions have the same parity: the old inert primes away from 3 occur in pairs over rational primes with matching conditions (a rational prime inert in $k$ has square norm and 73 splits in $K/k$), and the two places over 3 have identical conditions. Add enough primes to $Q$ to make both dimensions even and at least six, including distinct generators $t_0,t$ with trivial old classes. The choice of $t$ will be refined in §5. Write $J_0=L_1\cap L_2$.

For any functional $\lambda:P\to\mathbf F_3$ killing $a,b$, choose a split prime generator $s$, of valuation one in both new twists, whose Kummer residue functional on $P$ is $\lambda$ at one of its two places over $K$. Prescribe the old congruences of $s$ so that $m,m'$ have the required old classes. Concretely start with $m$ a product of old generators of the required valuations and all $Q$ generators, times $s$, and take $m'=m/R$ using a representative of $R$. The needed conditions on $s$ are unit congruences, with signs adjusted above 3 for splitting and at infinity for positivity. The corresponding ray class extension enlarged by $K$ is abelian over $k$. The Kummer extension over $K$ from the cube roots of $P$ has exponent three and conjugation acts by inversion, so its intersection with this ray extension is exactly $K$. Chebotarev therefore realizes both prescriptions simultaneously. This also gives the auxiliary choices used in the finite test, including when $\lambda=0$.

For each such choice put $U_i=L_i\cap\ker\lambda$, $J=U_1\cap U_2$. Then
$$
S_m=U_1\oplus\langle m\rangle,\qquad
S_{m'}=U_2\oplus\langle m'\rangle. \tag{5}
$$
Indeed subtract a multiple of the soluble twist class to eliminate the $s$-valuation. What remains is supported on $P$ and must be a cube at $s$, precisely the functional constraint. The converse follows from the inert conditions at $Q$ and the old conditions. When $\lambda$ is nonzero on both $L_i$, both $U_i$ are odd-dimensional and both dual Selmer groups vanish. For the latter apply the Greenberg–Wiles formula for the isogeny. The global ratio factor is $1/3$, the ramified inert primes contribute 3 each, the places over 3 contribute $3^{\dim W_i(v)}$ each, and the remaining local factors are 1, including the real places. Hence the logarithm base three of the ratio of the primary to the dual Selmer sizes is (4), exactly the primary dimension in this case.

Write $\Delta=(C_m-C_{m'})|_J$. With $\lambda$ fixed, varying $s$ can add the restrictions of any single alternating form on $P$ simultaneously to the pairings on $U_1,U_2$. Indeed take a basis of $J$ and extend it separately in $U_1$ and $U_2$, obtaining an independent union in $P$. Choose $g_{uv}$ for each pair of distinct basis vectors in the same $U_i$, once only for pairs common to both. The local cup vanishes by membership in $S_m$ or $S_{m'}$. Formula (2) applied to two choices of $s$ now expresses the pairing shifts as a common nonzero multiple of the shifts of $g_{uv}$ on the Frobenius over $K$ at $s$. For this comparison take $Z=S$. At the appended inert primes the quotient of twists is a unit cube, so they may also be included in $Z$. The argument classes are cubes at the two exchanged split primes.

To see independence of the shifts, on $G_K$ the value of $g_{uv}$ on a commutator is the negative determinant of the two Kummer characters on its entries. The Kummer character map for the union of the bases is onto by independence. Products of commutators therefore give arbitrary shifts simultaneously on all the indicated coordinates. They fix the ray and Kummer extensions and change the prescribed $g_{uv}$ values additively by the cochain identity. Use Chebotarev in the common finite Galois extension. In particular any prescribed pair of forms whose restrictions differ by $\Delta$ on $J$ can be arranged: the shifts agree on $J$, so extend them to one form on $P$ by filling in the remaining entries arbitrarily.

Only the restrictions to $U_1,U_2$ have been prescribed. There is no requirement that $S_m\cap S_{m'}=J$. In particular no condition $\lambda(R)\ne0$ is used.

## 5. Producing the desired radicals

We construct $\lambda$ nonzero on both $L_i$ and primary forms $F_i$ on $U_i$ with
$$
F_1|_J-F_2|_J=\Delta,\qquad
a\in\operatorname{rad} F_1,\qquad \operatorname{rad} F_2=\langle b\rangle . \tag{6}
$$
The crucial freedom is that $\operatorname{rad} F_1$ may have any odd dimension. It will be handled by the secondary argument.

### Case 1. Independent $a,b$ and independent $a,R$

Take $\lambda$ killing $a,b,t$ with $\lambda(t_0)=1$. The two latter generators are independent of the ratio classes by their new valuations. The membership of $a$ in $J$ is now fixed by its old cross-condition, as is the membership of $b$. If $a\in J$, choose $t$ to ensure
$$
\Delta(a,t)\ne0. \tag{7}
$$
Here is a proof of the freedom in (7). The Kummer cup of $R,a$ is locally zero. At an old split place where $a$ is nonzero, the two local lines agree because they contain $a$, and contain both twists and hence their difference $R$. At all other split places the two classes are units, or $a$ is zero. At nonsplit places use local duality. Choose $dg_{Ra}=a_R\cup a_a$ before the final inert prime $t$ is selected, unramified over $K$ outside $S$.

For the pair $(a,t)$ in both Selmer groups we have over $K$
$$
2\Delta(a,t)=c\sum_{w\mid S}\operatorname{inv}_w(a_R\cup g_{at})
=c\sum_{w\mid t}\operatorname{inv}_w(a_t\cup g_{Ra}). \tag{8}
$$
For the first equality use the primary formula before taking the difference, with the same $g_{at}$ on both sides. At $S$ the second argument is locally zero, at all appended inert primes the first is zero, and at $s$ both are zero. The local lift terms vanish, $R$ is a cube at appended inert primes and the cup at $s$ is unramified. For the second equality use reciprocity on $g_{Ra}\cup a_t+a_R\cup g_{at}$. At $S$ the first term is zero, at $t$ the second term is zero and the surviving factors are characters whose cup can be reversed with sign. All other terms are unramified. Thus (8) is a nonzero multiple of the value of $g_{Ra}$ on Frobenius over $K$ at the inert prime.

Fix the inert ray class for $t$ as in §4. Choose a compatible Frobenius lift $\sigma$ over $k$ on the finite cochain and ray fields. The Frobenius over $K$ is represented by $\sigma^2$. If $h$ is a product of commutators of $G_K$, then
$$
g_{Ra}((h\sigma)^2)=g_{Ra}(\sigma^2)+2g_{Ra}(h)
$$
because both Kummer characters vanish on $h$ and the target is trivial on $G_k$. By independence of $R,a$ the determinant rule allows all such shifts without affecting the ray class. This proves (7), choosing $t$ before $\lambda$ and $s$. The old membership condition deciding if (7) is needed was already known. If $a\notin J$, there is no need to prescribe (7).

Choose a nonsingular alternating form on the even space $U_2/\langle b\rangle$ and pull back to $F_2$. If $a\in J$, require
$$
F_2(a,-)|_J=-\Delta(a,-).
$$
This is consistent with the quotient by $b$: if $b\in J$ use the passing test (3). It is nonzero by (7), and kills $a$ by alternation. Its extension to a nonzero functional on the quotient killing the image of $a$ is the prescribed row of a nonsingular alternating form: pick a vector on which it is one to pair with $a$, and make a complement to $a$ in its kernel symplectic. The class of $a$ is nonzero in the quotient because $a,b$ are independent. Now take $F_1|_J=F_2|_J+\Delta$ and extend it to $U_1$ killing $a$. This is possible whether or not $a\in J$, proving (6).

### Case 2. Equal nonzero $a=b$

First take an auxiliary split prime $s_0$ with the zero functional. Its dual Selmer groups need not vanish. Compute $\Delta_0$ as the difference of the two primary pairings on $J_0$, which is contained in both primary groups for this choice. If $\Delta_0(a,-)$ is nonzero on $J_0$, choose $\lambda$ extending this functional to $P$. Otherwise choose $\lambda(a)=0$ and $\lambda(t_0)=1$. Both choices kill $a=b$ and are nonzero on each $L_i$.

Choose the actual $s$ with this $\lambda$. On $J=J_0\cap\ker\lambda$ one has $\Delta=\Delta_0|_J$, by applying (2) on the two sides to compare $s_0$ and $s$. At each of the two exchanged primes every argument in $J$ is a local cube. Thus $\Delta(a,-)=0$ on $J$. Choose any nonsingular alternating form on $U_2/\langle a\rangle$, pull it back to $F_2$, and extend $F_2|_J+\Delta$ to $U_1$ killing $a$. This proves (6).

In this second case alone one can even avoid the secondary argument. Choose random simultaneous adjustments to these two forms from alternating forms on $P/\langle a\rangle$. Each restriction to $U_i/\langle a\rangle$ is uniformly distributed and the difference on $J$ is unchanged. On a space of dimension $2r$ over $\mathbf F_3$ a uniform alternating form is nonsingular with probability $\prod_{j=1}^r(1-3^{1-2j})>1/2$ by successively pairing a basis vector. Thus some adjustment gives both nonsingular, yielding both primary radicals minimal.

## 6. The secondary argument and conclusion

Choose $s$ realizing (6) by the prescription in §4. Set $V=\operatorname{rad}F_1$. It has odd dimension since $U_1$ has odd dimension, and contains $a$. The full primary radicals are $V\oplus\langle m\rangle$ and $\langle b,m'\rangle$. All the hypotheses of [secondary.md](secondary.md) hold, with the old marked primes including $S,Q,s$ and the archimedean places. In particular $s$ has valuation one in each twist, all $U_i$ classes are cubes there, and the dual Selmer groups vanish. If $\dim V=1$, both 3-Selmer dimensions are two and no variation is needed. Otherwise apply the variation assertion of that note in dimension $\dim V$ to choose a common product of additional split primes, multiplying both twists and preserving their difference and the primary data. Prescribe an alternating form on $V$ of rank $\dim V-1$ with radical exactly $\langle a\rangle$.

For clarity, after this change $\operatorname{Sel}_3(D_m)$ has dimension $\dim V+1$. Its secondary alternating pairing has radical of dimension at most two by the prescribed rank. The 3-torsion of $D_m(k)$ has dimension one since $\mu_3(k)$ is trivial. Finiteness of the 3-primary Tate–Shafarevich group implies even dimension of its 3-torsion. The rational point image in this even-dimensional Selmer group therefore has even dimension at least two, and is contained in the secondary radical, hence equals it. The primary twist direction has a rational lift and is orthogonal to all classes, so the lift of $a$ is in the full radical and comes from a point. On the second side the entire two-dimensional 3-Selmer group comes from points by the same parity argument. Projection therefore makes both classes in (1) soluble, proving the criterion.

An algorithm tests the finite patterns in §3. It need not generate the immense secondary grid. If a pattern passes, one can enumerate rational points to find a witness; if none passes, necessity excludes a point. The same criterion decides a diagonal affine equation obtained by setting one coordinate to one on this smooth surface: the absence of a rational point is immediate in the negative case, and a smooth cubic surface with a rational point over an infinite field of characteristic zero is unirational and hence has a Zariski-dense set of rational points. The criterion concerns diagonal surfaces or explicitly identified rational linear transforms of them. General smooth cubic surfaces need further ideas.


**Comparison convention.** In §4 and in the zero-functional comparison in §5 take $Z=S\cup Q$ in (2), since the basis vectors there can be supported at $Q$. The quotient of the two parameters is a unit cube at each of these appended inert primes. In §3 the choice $Z=S$ is correct for the two original coefficient ratios, which are supported on $S$. In §1 the first binary form uses $X=a_1 X_1,\ Y=a_2 X_2$ after multiplication by $a_1a_2$, and likewise for the second. 

