# Recovering algebraic Brauer tests from individual power readings

The assertions below do not assume that the separate global witnesses for different functions satisfy any relations, or that witnesses for different powers are compatible. They explain what would follow from extending the moving-function theorem to a fixed prime, and give sharper projection criteria over $\mathbf Q$. The system in [moving.md](moving.md) has a lower prime bound depending on the function. It does **not** supply the fixed-prime hypothesis below.

## 1. Turning a matched two-cochain into a global Brauer class

Let $E/k$ be a finite Galois extension of number fields with group $G$. Fix a rational prime $p$ and put $h=v_p(|G|)$, $r=v_p(|\mu(E)|)$. At each finite place $v$ ramifying in $E$ choose $w\mid v$. Write $r_0$ for the maximum of the $v_p(|\mu(E_w)|)$ over these places and 0. Set
$$
 n=\max(1,h+r_0),\qquad N=n+h+r+\mathbf 1_{p=2}.
$$
At each place $v$ suppose given a two-cocycle $b_v$ of $G$ in $(E\otimes_k k_v)^\times$. Its class $\beta_v$ in $\operatorname{Br}(k_v)$ is obtained by restricting to a decomposition group and the selected local field. Suppose for every pair $\sigma,\tau\in G$ there is one $a_{\sigma,\tau}\in E^\times$ with
$$
       b_v(\sigma,\tau)/a_{\sigma,\tau}
            \ \in\ ((E\otimes_k k_v)^\times)^{p^N}
                    \qquad\text{for every }v.                        \tag{1}
$$
Then there exists a global class $\beta\in\operatorname{Br}(k)$ with
$$
                       \beta|_{k_v}[p^\infty]
                            =\beta_v[p^\infty] .                     \tag{2}
$$
Here brackets on an element denote its primary projection. Equation (2) holds at all places for odd $p$. For $p=2$ it holds everywhere except possibly real places becoming complex in $E$, where the extra sign hypothesis of §2 suffices. When (2) holds everywhere, these readings have finite support and zero invariant sum.

**Power detection.** An element of $E^\times$ that is a $p^N$-th power in every finite completion is a global $p^N$-th power when $p$ is odd. Indeed the Kummer cocycle vanishes on all cyclic subgroups of a finite Galois group splitting the roots of the polynomial, by Chebotarev. It vanishes on the kernel of the cyclotomic action since restriction there is a homomorphism. It thus descends to the cyclotomic image, which is cyclic, where it is again zero by lifting a generator. This works at $p=2$ if $i\in E$, since the units congruent to one modulo four are cyclic at a fixed finite level. Otherwise apply it over $E(i)$, take norms and obtain $a=\pm b^{2^{N-1}}$ in $E^\times$. For $N\ge2$ the negative sign is impossible at a finite place inert in $E(i)$, where $-1$ is not a square. This proves the detection needed with a loss of at most one exponent at 2.

**Correction.** Write multiplicative coefficient groups additively just in this calculation. Let $a$ be the global two-cochain from (1). Each entry of $da$ is locally divisible by $p^N$ everywhere since the local $b_v$ are cocycles. By power detection write
$$
                 da=p^{n+h+r}u,\qquad u\in C^3(G,E^\times).
$$
Then $p^r u$ is closed since $p^{n+h+r}du=0$. In $H^3(G,E^\times)$ its class is killed by both $p^{n+h}$ and $|G|$, hence by $p^h$. Thus $p^{h+r}u=de$ for a global two-cochain $e$. Now $a'=a-p^n e$ is a genuine global two-cocycle, still agreeing with every $b_v$ entrywise modulo $p^n$-th powers. Its relative Brauer class is the required $\beta$.

To check (2), at each finite ramified completion the difference cocycle on the decomposition group has the form $p^n y$, where $p^{r_0}y$ is closed by the local roots-of-unity bound. The remaining $p^{n-r_0}$ kills the $p$-primary part since the group order divides $|G|$. At an unramified completion the decomposition group is cyclic and the valuation map identifies the relative Brauer group with the valuation quotient modulo the local degree. Indeed in the cyclic norm description units are norms, by surjective finite-field norm and successive lifting with the surjective trace on residue fields. Thus entrywise divisibility of valuations by $p^n$ kills the $p$-part there as well. At a real place with complex extension the only possible issue is $p=2$. Cover this case by the following refinement of (1)–(2) below.

At an archimedean place with $E_w=\mathbf C,\ k_v=\mathbf R$, any complex number has every root. Therefore (1) alone carries no information on a two-primary sign. For $p=3$, used below, there is no exception.

## 2. Real signs via an invariant cochain entry

Suppose also given the separate power matches **over fields of definition**. For an archimedean decomposition group $\langle s\rangle$ of order two, choose normalized two-cocycles throughout. Their entry $b_v(s,s)$ is $s$-invariant, taking the sign that gives the relative Brauer class. If the corresponding global input function is fixed by $s$, require $a_{s,s}$ in (1) to be chosen in $E^{\langle s\rangle}$ by matching that function over this subfield at all places, before extension to $E$. This is possible simultaneously for all involutions because distinct involutions use distinct pairs of indices.

For the correction step use normalized cochains and observe that $da(s,s,s)=(s-1)a_{s,s}=0$. In the choice of $u$ take $u(s,s,s)=0$. The equality $de=p^{h+r}u$ therefore gives $s e(s,s)=e(s,s)$. Thus the adjustment of $a_{s,s}$ is by a $p^n$-th power in the fixed field itself and preserves the sign. The archimedean exception is now removed. This argument also shows why over $\mathbf C$ alone a power-reading test would miss these signs.

## 3. Application to rational functions

Let $V/k$ be smooth and geometrically integral. Suppose a tuple of local points is given. For each $v$ use a multiplicative evaluation at $P_v$ on rational functions over any finite extension, commuting with the field action, with ordinary evaluation on functions regular and invertible at the point. At a point generic over $\bar k$ ordinary evaluation already suffices. On a smooth curve choose a nonzero local tangent vector and take the leading coefficient in a parameter normalized by this vector. This permits arbitrary zeros and poles. In higher dimension take local parameters defined over $k_v$ and use leading coefficients successively in the associated iterated Laurent series field.

Let $\alpha\in\operatorname{Br}_1(V)$ be split by $E$. It is represented generically by a normalized two-cocycle of $G$ in $E(V)^\times$. Apply the selected evaluations to its finitely many entries. We obtain the $b_v$ of §1 representing exactly $\alpha(P_v)$. To justify this even at zeros and poles, extend the local field to the iterated Laurent series field of the parameters. The image of $\alpha$ equals the constant specialization there, since it comes from the complete regular local ring and its Brauer group is that of the residue field. Both classes split over the constant extension by $E_w$. The injection of relative two-cohomology into the Brauer group by Hilbert 90 gives equality of their cocycle classes over the Laurent field. Successive leading coefficients are equivariant multiplicative maps which are identity on constants, giving the assertion. In the curve case only the henselian discrete valuation ring $k_v[[t]]$ is needed.

Therefore matching the separate entries modulo $p^N$-th powers globally over their constant fields forces zero invariant sum on the $p$-part of $\alpha$. For $p=2$ use §2, since the normalized cocycle entry at $(s,s)$ is itself $s$-fixed by the cocycle identity. In particular if all rational functions over finite extensions are matched at every $p$-power, the tuple is orthogonal to every algebraic $p$-primary Brauer class. For each individual test the finite list of functions and the necessary matching precision were explicit once a splitting field and a cocycle were supplied. One need not require the global power classes of the different functions to have been chosen compatibly.

## 4. Projections of cubic surfaces over the rationals

Use a tuple $P_v$ on a cubic surface in $\mathbf P^3_{\mathbf Q}$, and take ratios $x_i=\ell_i/\ell_0$ of independent rational linear forms, nonzero and finite at all the chosen points. Suppose for each ratio that the number of places with valuation nonzero modulo $m$ stays bounded along a cofinal divisibility sequence, and that for each such $m$ one rational number matches the ratio at every finite completion modulo $m$-th powers. Then at **all finite places** the ratio is identically one rational number $t_i$. Indeed as in [cm.md](cm.md), §1, the valuations have finite support. Divide the global representatives by rational $m$-th powers to have those exact valuations. Only two signs remain, and a cofinal subsequence has fixed sign, simultaneously for all the ratios. The intersection of the local power subgroups along that subsequence is trivial. There is no assertion of exact equality at infinity.

**Two ratios.** With two ratios the points at every finite place lie on one rational line, the intersection of $\ell_i=t_i\ell_0$ for $i=1,2$. A line on the surface gives rational points. Otherwise a degree-three scheme on a rational line with points at all finite places has a rational point, by the three-cycle argument of [cm.md](cm.md), §4. This proves a necessary and sufficient criterion with no finiteness hypothesis. For necessity take a rational diagonal point. A finite union of charts suffices. Among the six forms $x_0+jx_1+j^2x_2+j^3x_3$, $0\le j\le5$, at least three are nonzero at any projective point and any three are independent. Thus at most twenty charts are needed. This is an all-orders test. [coordinates.md](coordinates.md) gives a different test at the single prime 3 using three ratios.

**One ratio.** With one ratio the finite local tuple lies on one rational plane section $C$. A plane contained in the surface gives rational points. A singular plane cubic with points at every finite place also has a rational point. If geometrically integral, its unique singular point is rational. A reducible cubic has a rational line unless it is a transitive triple of lines, in which case a three-cycle forces a common point, rational by uniqueness. A nonreduced cubic has a rational line by multiplicities. For smooth $C$, complete the finite tuple by any real point, which exists by odd degree.

Suppose for this smooth fibre that for every finite extension $E/\mathbf Q$, every $f\in E(C)^\times$, and every $n\ge1$, the evaluations of $f$ at our finite tuple using chosen nonzero local tangents agree with one element of $E^\times$ modulo $3^n$-th powers at all places of $E$ above them. The tangents are fixed for the functions and powers. At the archimedean places the matching condition at odd powers is automatic. Then
$$
                         [C]\in\bigcap_{n\ge1}
                            3^n\mathrm{Sha}(\mathbf Q,\operatorname{Jac}C).
$$
Indeed $C$ is a locally soluble torsor under its Jacobian. If $[C]$ were not divisible by $3^n$, [Creutz, Proposition 18](https://arxiv.org/pdf/1711.01541#page=9) gives a locally constant Brauer class killed by $3^n$ with nonzero invariant sum on every adelic point. This contradicts §3. As $[C]$ is killed by three, it suffices to assume that this class is not a nonzero divisible element. In particular finiteness of $\mathrm{Sha}(\mathbf Q,\operatorname{Jac} C)[3^\infty]$ suffices. This hypothesis concerns only the selected fibre. Conversely a rational point provides a diagonal tuple, and when the fibre is smooth one can take a common rational tangent vector. Five Vandermonde forms suffice to include a nonvanishing independent pair.

Equivalently in the smooth case, it is enough to require the fixed-prime function matches on the **ambient surface** with formal parameters first transverse to $C$, then tangential, at the finite local points. Every rational function on $C_E$ lifts through the local ring of $X_E$ at the generic point of the fibre. For a lift of a nonzero function its generic order along $C$ is zero, so the successive leading coefficient first restricts to that function and then takes its tangential reading. This needs smoothness of the surface at the points, automatic for a smooth plane section of a hypersurface.

These are logical criteria and do not bound the locations of the support or the sizes of the rational $t_i$. In the one-ratio version the second test uses unrestricted function readings at a **fixed** prime. The variable threshold in [moving.md](moving.md) gives no such implication at 3.
