# Prescribing local points while bounding the remaining primes

This strengthens [bounded-support.md](bounded-support.md). Keep the notation there and increase $S$ by a computable absolute threshold. If $X(\mathbb Q)\ne\varnothing$, at **any finite set** $W$ of primes outside $S$ we can prescribe nonempty open subsets of $X(\mathbb Q_p)$. There is a rational point in those neighborhoods, off the lines and the degeneracy locus of the second fundamental form, whose tangent construction gives a quadratic field $H$ and $t\in\mathcal O_H$ with
$$
  S_t(H)\ne\varnothing,\qquad
  \Omega_{p\notin S\cup W}\big(|\operatorname{disc}(H)N_{H/\mathbb Q}(t)|\big)
  \le 4(120 b'+6)(b'+1),\qquad b'=60\cdot2560.
$$
The count uses rational prime factors with multiplicity. In particular any prescribed local tangent-direction data which occur on nonempty open sets can also be imposed, including ramified local data. One may enlarge $W$ at will without changing the bound. The restriction to primes outside $S$ is material. This does not assert weak approximation at every place.

## 1. A geometric lemma for two secants

Work over an algebraically closed field $C$ of characteristic zero or $>3$. For $z\in X$ write $i_z$ for the third-point involution, a birational map by projection from $z$. Let $f:U\to X$ be a dominant generically smooth map from a smooth integral variety. After shrinking $U$ suppose $f$ is smooth, with open image. Define
$$
 f_2(u,v)=s(f(u),f(v))
$$
on the nonvanishing open, in projective notation. Then $f_2$ is dominant and generically smooth, and **its geometric generic fibre is integral on the smooth open**.

Dominance and smoothness at a general pair follow by fixing the first point and using $i_{f(u)}$ on the second. To prove the assertion about the fibre, write $E=C(X)$ and take the relative algebraic closure $E_1$ of $E$ in $C(U)$. It is finite separable since $C(U)/E$ is a separably generated extension of finite type. The remaining extension $C(U)/E_1$ is regular. Let $L/E$ be the finite Galois closure of $E_1/E$ and let $B$ be a proper closed subset of $X$ containing the non-étale locus of its normalization. For a geometric generic point $z$ of a **separate** copy of $X$ extend constants to $C'=\overline{C(X_z)}$. Continue to write $X,E,L$ for the geometric base changes in the $x$-variable. Extending algebraically closed constants preserves these function fields and separability and regularity properties by geometric integrality.

We claim $L$ and $i_z^*L$ are linearly disjoint over $C'(X_x)$. For any fixed divisorial component $D$ of $B$, choose a generic $x\in D$ independent of $z$. The point $i_z(x)=i_x(z)$ is outside $B$ by birationality of $i_x$. Moreover $i_z$ is an isomorphism there near the generic point of $D$, because it and its inverse are defined on the generic pair and its image. Thus $i_z^*L$ is unramified at the generic point of $D$, even if $D$ is a line. At every other prime divisor $L$ is unramified. The intersection is consequently unramified at the generic point of every prime divisor of $X$, with separable residue extensions.

Here is the needed triviality of such an intersection. A smooth geometric cubic surface is the blowup of $\mathbb P^2$ at six points. Every divisor of $\mathbb P^2$ has a strict transform on $X$, so the normalization of $\mathbb P^2$ in this finite extension is étale away from at most finitely many points. Take a pencil through a point of the étale locus. Its generic line avoids the exceptional finite set. The pullback to this generic projective line is a connected finite étale cover. Indeed after blowing up the centre of the pencil the pullback of the normalization is still integral, being unchanged away from the centre and the blowup at the distinct étale points over the centre there. Localization at the generic parameter gives the assertion of connectedness. A finite étale cover of $\mathbb P^1$ over an algebraically closed field is trivial by Riemann–Hurwitz. Hence a connected finite étale cover of this generic projective line over $C'(t)$ comes from a finite separable constant extension. Its fibre at the centre of the pencil splits completely over $C'(t)$, forcing degree one. This proves the claim for the two Galois closures.

On the generic secant fibre at $z$, the open of triples of distinct points is parametrized by $x$, a lift of $x$ through $f$, and an independent lift of $i_z(x)$ through $f$. Over the generic point of $X_x$ the product of these two fibres is integral. Indeed their fields of algebraic constants inside their function fields are $E_1$ and $i_z^*E_1$ over the current constants. They are linearly disjoint by the claim, and the fibres over those fields are geometrically integral by regularity. The fibre product over $E$ therefore becomes a product of geometrically integral varieties over the field $E_1\otimes_E i_z^*E_1$. More precisely it is the fibre product over that field of the two base changes, hence integral. On a nonempty open of $X_x$ both maps are smooth, so all components there dominate the base. Thus the indicated open of the geometric generic secant fibre is integral.

To see that shrinking has lost no geometric component, take the nonempty open of pairs where the points and third point are distinct, the secant and inverse formulas are defined, and the first and second points belong to the original smooth image. These are conditions over the original function field of $z$. The original generic fibre is integral by dominance and integrality of the source. Over an algebraic closure all its components meet every such nonempty original open, since geometric components above an integral generic fibre are conjugate. Equivalently each generic point above the original field extension contracts to the original generic point under algebraic scalar extension. On the smooth locus reducedness is automatic. This proves the lemma.

For application in positive characteristic one may restrict to primes where a fixed choice of six skew lines in characteristic zero specializes to six skew lines. This removes a computable finite set, by explicit line coordinates and incidences over a splitting field. Contraction to a plane then gives the familiar blowup description. The only purpose is the codimension-one argument above.

## 2. Effective large-prime coverage

Apply the lemma to $Z_P$ of Section 1 of the preceding note over $\overline{\mathbb F}_p$. Use the separability bound $p>160^2$ there. Its first secant $Y_P$ is a vector of degree $c=640$ in $32$ variables. Pick a target affine chart and a nonzero Jacobian minor of two affine coordinate ratios in two source coordinates witnessing rank two. Multiplying the numerator of this minor by the denominator coordinate and the relevant nonzero partial derivative of $F$ gives a nonzero polynomial $J$ of degree at most $8c$, all over $\mathbb F_p$. On $U=\{J\ne0\}\subseteq\mathbb A^{32}$ the map $Y_P$ to $X$ is smooth.

The incidence $I=U\times_X U$ is geometrically integral of dimension $62$. In fact its map to $X$ is smooth with all components dominant, and its geometric generic fibre is a product of geometrically integral varieties by Section 1. Write it as a closed affine variety using the equation $\nu J(\mathbf u)J(\mathbf v)=1$ and three equations equating the affine coordinate ratios by cross multiplication. This uses $65$ variables and four equations of degree at most $d=16c+1$. Its degree is at most $d^4$.

By the [explicit affine Lang–Weil bound](https://arxiv.org/pdf/0808.2169#page=36), for $C_0=6\cdot2^4(4d+3)^{66}$,
$$
 |I(\mathbb F_p)|\le p^{62}(1+d^8/\sqrt p+C_0/p),\qquad
 |U(\mathbb F_p)|\ge p^{32}(1-8c/p).
$$
The latter follows by the elementary polynomial zero bound. Cauchy–Schwarz applied to the fibres gives
$$
 |B_p|:=|Y_P(U(\mathbb F_p))|
 \ge\frac{|U(\mathbb F_p)|^2}{|I(\mathbb F_p)|}>0.9p^2
$$
above a computable absolute threshold. The same affine estimate on a cubic chart with the plane-at-infinity error gives $|X(\mathbb F_p)|<1.1p^2$ there. For example increasing the cutoff to $(100(d^8+C_0+8c+10))^2$ suffices for both estimates and the inequalities below. These bounds hold uniformly as $P$ varies through all rational points with their primitive representatives, and the chart and minor may vary with $P,p$.

For $z\in X(\mathbb F_p)$ the involution $i_z$ permutes $(X\setminus T_zX)(\mathbb F_p)$, since $l_z(i_z(x))=l_z(x)^2$ on secant representatives. Delete additionally the points with $l_x(z)=0$ when choosing $x$, to avoid $i_z(x)=x$. These two exceptional loci have at most $9(p+1)$ points in total. They are proper curve sections of degrees at most three and six. The polar quadric is nonzero as the cubic is smooth and not a cone. To see the curve count, on an integral geometric component take a nonconstant ratio of two coordinate forms. Each of the $p$ finite values and the locus of zero denominator account for at most the degree of the component by Bézout. Summing over components gives the bound. Thus there is $x\in B_p$ with $y=i_z(x)\in B_p$ and all three points distinct. Indeed two sets of size $>0.9p^2-O(p)$ in a set of size $<1.1p^2$ have intersection larger than the exclusions. Taking lifts of $x,y$ in $U(\mathbb F_p)$, the final secant map
$$
 Y'_P=s\big(Y_P(\mathbf u),Y_P(\mathbf v)\big)
$$
has that pair as a smooth $\mathbb F_p$-preimage of $z$, since $i_x$ is an isomorphism near $y$ onto a neighborhood of $z$. This map is given by an integral vector of degree at most $2560$ in $64$ variables and is independent of $p$.

## 3. Approximation, ramification and the sieve

At such a prime each $\mathbb Q_p$-point of the projective smooth model reduces to an $\mathbb F_p$-point. The smooth preimage just constructed and Hensel's lemma lift it to integral parameters. In each specified local open choose a point with $G\ne0$, possible by smoothness and local density of a dense Zariski open. The corresponding parameter vectors have a $p$-adic neighborhood giving the desired approximation. Include one extra prime where $D$ is a nonsquare unit and $G\ne0$ to force $H$ quadratic. Such residue points exist by Section 3 of [bounded-support.md](bounded-support.md), and the new map covers them. At any extra primes used to enforce avoidance of particular fields, take $G$ a unit likewise.

Use CRT on the indicated parameter residues modulo sufficiently large powers of the prescribed primes. Apply the same elementary sieve outside $S\cup W$ and those extra primes to $G(Y'_P)$, now of degree at most $60\cdot2560$. The polynomial is nonzero modulo every prime there by dominance and good reduction, and the extra primes contribute no factors. The earlier proof thus gives the claimed bound. If desired choose a smaller open at each specified place so the valuation and unit class data of $D,t_\pm$ are fixed. Choice of local trivialization for the directions changes the $t$-coordinates only by local cubes.

For an example with deliberate ramification, let $p$ be outside the enlarged $S$ and let $X_{\mathbb F_p}$ have a rational line $L$. Choose a rational point of $L$ avoiding all intersections with other lines and the two critical points of its tangent-plane map. At most $28$ geometric points need be excluded. The two directions are then rational and distinct. On the sheet of $L$ the coefficient $c$ of the triple-contact equation in a local frame is a smooth parameter transverse to the line, as in Section 2 of the preceding note. On the other sheet it is a unit in a local frame. These statements hold on the smooth integral model by the same invertible differentials. Hensel's lemma lets the first coefficient take any sufficiently small nonzero value with any desired cube class in $\mathbb Q_p^\times/\mathbb Q_p^{\times3}$, while the other remains a unit. After shrinking to an open and applying the construction, $H$ splits at $p$, and one may prescribe either nonzero valuation class on one factor while the other has valuation zero modulo three. This works at arbitrarily many specified primes having rational lines, with the number of additional primes bounded independently of that list.

## Consequence

The same proof without the sieve gives weak approximation for $X$ away from a computable finite set once there is a rational point. The extra here is simultaneous control of the size of the *remaining support* of the direction field and cubic parameter. This still supplies no bound for the sizes of the remaining primes, and it says nothing about approximation at an excluded bad place.
