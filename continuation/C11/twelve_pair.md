# C11 · Exclusion of the four fixed signed pairs in degree twelve

Provisional continuation of `degree12.md`, 22 December 2026. Under the hypotheses of that memo, all four residual families
$$
             \Delta=D+B,\qquad
   D=S_{01}+S_{02}\quad\text{or}\quad S_{+,j}+S_{-,-j}
$$
are impossible. The main tool is the first normal displacement of each signed section. A single attachment to the moving pair can supply at most two orders of pole. A signed section needs at least three. The argument below retains possible vertical components at infinity, including a doubled component.

## 1. Specialization and the attachment graph

Complete the maximal unramified base at the chosen ramified prime. Its valuation ring $R_0$ has algebraically closed residue field $k$. Work over $R=R_0[\pi]$, $\pi^3=p$, which supplies the ramified cubic character since $p\ge61$. Normalize $v(\pi)=1$. Write $\tau$ for a generator with $\tau\pi=\zeta\pi$ under the chosen embedding. We may invert the deck generator of the cover $q:T\to S$.

Use one lift of $\Gamma$, its closure $\mathscr C$ in the smooth family $\mathcal T$ of covering surfaces, and the normalization $\mathscr Y$ of that closure. Write $C_*$ for the special divisor on $T_k$ and $Y_0$ for the reduced special curve of $\mathscr Y$. The model over this **cubic** ring suffices. In particular the arithmetic genus of $Y_0$ is at most one. Here is a direct verification of this bound over $R$.

The normal proper flat model $\mathscr Y$ has $H^0(\mathcal O)=R$ by normality of the base and geometric connectedness of the generic curve. It has a section since the generic normalization has a point over this field. Its special fibre has a component of multiplicity one, as is also apparent from each horizontal signed section. Here is an elementary proof that $H^1(\mathscr Y,\mathcal O)$ has no torsion. A global function on the special fibre is constant on its reduction by connectedness, and we subtract this constant. Lift it locally to functions $f_i$ on open sets of $\mathscr Y$. For each component $C$ of the special fibre of multiplicity $n_C$, put
$$
           r_C=\min(1,v_C(f_i)/n_C).
$$
This number is well defined because the lifts differ by multiples of $\pi$. If $r=\min_C r_C<1$, then $0<r<1$. Write $r=a/b$ in lowest terms. The local functions $f_i^b/\pi^a$ are regular by normality. On overlaps their differences vanish on the reduced special fibre, by the strict inequality $r<1$. They therefore give a global function there, nonzero on the components attaining the minimum and zero on a multiplicity-one component. This is impossible. Thus every $r_C=1$, and normality gives divisibility by $\pi$ locally. This proves the lifting of global functions modulo $\pi$ and hence absence of torsion in $H^1$. Connectedness used here is the connected-fibre statement of Stein factorization applied to the normal base. By properness, the cohomology sequence and vanishing of $H^2$ for this relative curve over an affine base, the first cohomology of its special fibre has dimension the generic genus. Passing to the reduction gives a quotient on first cohomology, proving the bound.

Deck-corrected inertia on $Y_0$ has a fixed point from the rational point on the original normalization. It acts through a group of order three, as in `all_constant.md`. Use the incidence graph of components and singular points with an edge for each normalized branch. Its first Betti number is at most one. If there is a circuit it is fixed pointwise as a graph by the fixed vertex and the odd order. No nonfixed vertex or edge can lie on a circuit. Moreover at a nonfixed singular point one must have $\delta=r-1$ for $r$ local branches, since an excess would occur at all three translates. In particular a nonfixed two-branch singularity is an ordinary node. When referring to an attachment of components we mean branches through a common singular vertex on $Y_0$, allowing more than two branches. Mere intersection of their images on $T_k$ need not give such an attachment.

The characteristic-zero curve misses the branch chains by `degree12.md`, §5. Consequently
$$
                 3C_*=q^*\Gamma_* .
$$
Indeed this identity holds for the sum of the three lifts in characteristic zero and they specialize identically. The components over each signed section in $D$ are three disjoint copies since its Kummer evaluation splits. All six such curves on $T_k$ are smooth rational, of self-intersection $-3$, and disjoint from one another. Each arises from a unique component of $Y_0$ mapped with degree one, of multiplicity one in the special fibre. The preimage of $B$ consists of one or three irreducible curves, again of multiplicity one and with unique degree-one antecedents since $q$ is generically étale over $B$. The identity for special cycles under normalization follows by pushforward of the fundamental cycle of the divisor of $\pi$. Over signed horizontal sections, inertia permutes each triple of components cyclically.

There is at most one direct attached branch over $B$ for each lifted signed section. More generally a connected collection of nonfixed vertices disjoint from the vertices over $B$ cannot provide two routes to $B$ through distinct branches. For a single component over $B$ it is fixed, and two routes would create a circuit through nonfixed edges. For three components, delete the fixed vertices of the graph. Each remaining connected component is part of a nontrivial orbit. Otherwise this invariant tree would have a fixed vertex, since its order-three action cannot interchange two endpoints of a central edge. Thus each such tree contains at most one of the three vertices over $B$. The same circuit argument now applies. Equivalently two different attachments to the same $B$ vertex through a single singular vertex would already give parallel edges and a circuit.

## 2. Normal displacement and its poles

Let $J$ be one of the six signed sections on $T_k$, or later one of the inserted components or zero arms lifted to $T_k$. In each application its special component in $\mathscr Y$ maps with degree one and has multiplicity one. Each such $J$ has a fixed lift to a smooth relative curve on $\mathcal T$, by the explicit charts and étale splitting over a rational curve. Denote a local defining function for this lift by $w$. At the generic point of its special antecedent on $\mathscr Y$ put
$$
            k_J=v_J(w)>0,\qquad \psi_J=\overline{w/\pi^{k_J}}.
$$
The order is finite since the integral generic curve is distinct from the fixed lift. The reductions form a nonzero meromorphic normal displacement on $J$, a section of its normal bundle of degree $J^2$. Indeed the local coordinates change by units, giving the coordinates of a normal vector. Its total pole order is at least $-J^2$.

We record two local facts.

* The poles can occur only at attachments. Their order at a point is bounded by the intersections with $J$ of the **other** image branches at that point of $\mathscr Y$, counting their cycles with multiplicity. To verify this, take completed local rings at the image in $\mathcal T$ and at the chosen preimage in $\mathscr Y$. The image of the latter has a principal equation $f$ in the regular completed ring of $\mathcal T$. Indeed the finite normalization, after completion, gives the product of the normal completed rings over the point. These are normal by excellence, and the completed finite map is birational on each irreducible factor since a nonzero conductor element remains a nonzerodivisor by flatness of completion. The special divisor of the factor $f$ is the pushforward of the special divisor on that factor of the normalization. In coordinates $u,w$, with $u$ a coordinate along $J$, write $\bar f=wG$. Then $G(u,0)$ is nonzero since the multiplicity along $J$ is one. The implicit equation at the generic point gives
$$
        \psi_J=-\frac{\overline{\pi^{-k_J} f(u,0)}}{G(u,0)}
$$
up to the chosen local units, and $f(u,0)$ has Gauss valuation $k_J$. The numerator is regular, proving the asserted bound. In particular another branch at the same target point but separated on the normalization contributes nothing.
* At a node of $Y_0$ with two branches of multiplicity one, the completed model has local equation $xy=\pi^\ell$ for some integer $\ell>0$. Indeed the fibre is reduced there by the multiplicities and normality of the total space, since the special divisor has no embedded points. Lift its nodal presentation by flatness and complete the quadratic form in the two coordinates, absorbing the unit in one variable. The smoothing constant is nonzero by smoothness of the generic normalization. Write $J$ on the $x$-branch, and let the other branch meet the fixed $J$ to order $m'$ at the image. Expand the pulled back coordinate $w$ as
$$
            \sum_{n\ge0} a_n x^n+\sum_{n\ge1} b_n y^n .
$$
The coefficient $b_{m'}$ is a unit. At the generic $x$-branch the terms with negative powers $x^{-n}$ have valuations $v(b_n)+n\ell$, all at least $k_J$, by Laurent expansion. Thus $k_J\le m'\ell$, and a pole of order $m'$ forces equality. In particular if $3\nmid k_J$ and $m'\le3$ then the pole order is at most two.

## 3. The first nontrivial valuation along the signed sections

For a lifted signed section $J$ in $D$ we claim $3\nmid k_J$. Also, around an intersection of $J$ with the moving pair, an equation of the **whole** closure $\mathscr C$ has the form
$$
          f=f_0+\pi^{k_J}c,\qquad f_0\text{ defined over }R_0,
          \quad f_0|_{J}=0,
          \quad v_{\rm Gauss}(c|_{J})=0 .                        \tag{1}
$$
In the middle assertion $J$ denotes the fixed lift. Use coordinates and completed local charts over $R_0$.

To see this, let $\mathcal L=\mathcal O(\mathscr C)$ over $\mathcal T$. Its isomorphism class is fixed by $\sigma$ and $\tau$, by the common special cycles and $H^1$ argument of `degree9.md`, §1. Choose a fixed point section of $\sigma$ over $R_0$ on one of the smooth branch loci, and trivialize the fibre of $\mathcal L$ there. Normalizing the isomorphisms to preserve this trivialization gives commuting actions of order three, since a global unit is constant on the projective surface fibres. A section $f$ cutting out $\mathscr C$ satisfies $\tau f=a\sigma^\epsilon f$ with $a$ a unit of $R$ and $\epsilon=\pm1$. Write $f_j$ for its character projections for $\sigma$, zero ones omitted, and $k_j$ for their valuations along the special surface. Since $\tau$ acts trivially after reduction in the chosen rigidification, reduction of $\pi^{-k_j} f_j$ gives
$$
                  \zeta^{k_j}=\bar a\,\zeta^{\epsilon j}.
$$
Indeed a residual action over the identity preserving the rigidification is the identity. The valuations have distinct residues modulo three, and exactly one is zero. Denote its component by $f_0$ after relabelling.

On the generic fibre of the $s$-map the reduced character sections have horizontal divisors pulled back from degree-four classes on the signed quotient. They differ by $\pm3H$ according to the character, both in characteristic zero and after reduction. This follows by descent for the free cyclic action on that fibre, or by taking ratios and dividing out the corresponding power of $\sqrt[3]Y$. The degree-four base class of the component of valuation zero specializes to $[D+2O]$, since its reduced divisor is $q^*(D+B)$ there. It is $[D+2O]$ also in characteristic zero. Indeed the three possible classes $[D+2O]+3zH$ remain distinct on reduction. Thus $f_0$ vanishes along the fixed $J$ in characteristic zero, since every divisor of $|D+2O|$ contains $D$.

Neither of the other two residual character classes can contain one of the signed sections of $D$. Removing it would give a degree-three representative for the class represented in degree four by the **other** signed section plus $3\widehat{\pm P}$. This degree-four divisor misses $O$ and has no opposite pair, so it is unique. It cannot be represented by a degree-three divisor plus $O$. Hence each nontrivial projection, after dividing by the appropriate power of $\pi$, is generically a unit on each such $J$. At least one is present since the generic curve is not invariant under the deck transformation. The smaller nonzero valuation (or the unique one present) is therefore exactly $k_J$ by the generic implicit equation of §2, proving the nondivisibility. Locally the ideal of $f_0$ is $\tau$-invariant. A local equation is a unit times its $\tau$-translate and the unit reduces to one since the reduction of $f_0$ is nonzero in the regular local surface ring. Averaging over $\tau$ thus gives an invariant generator. Multiplying the entire equation by the same unit proves (1).

## 4. The order-four contact

We need the following local refinement. Suppose the reduced special image near a point is exactly $J$ and a second smooth branch, meeting with multiplicity four. Suppose these branches are attached, so the special normalization of the total family has an ordinary node there. Then the pole order of $\psi_J$ is at most two.

Take a parameter $u$ along $J$ so both branches are graphs in $w$. By (1) and Weierstrass preparation in $w$ the equation can be made quadratic, with invariant part $w(w-h(u))$ for $h\in R_0[[u]]$ of reduction order four. Its discriminant $g$ satisfies
$$
       g=h^2+\pi^k c_1,\qquad k=k_J.
$$
If the pole has order $J_0\ge3$, then $\operatorname{ord}\bar c_1=4-J_0$. Indeed the coefficient of the constant term of the prepared quadratic at order $k$ restricts to $c|_J$ up to a unit, whereas the other first-order contribution to the discriminant is multiplied by $h$. Use the formula of §2. Dividing by the square of an invariant unit and translating $u$ by an invariant scalar in the maximal ideal, we may take
$$
            h=u^4+C u^2+D_1 u+E_1,\qquad C,D_1,E_1\in R_0
$$
with all three coefficients reducing to zero.

The square class of $g$ over the power-series ring is a monic quadratic reducing to $u^2$. Indeed remove all square factors from the distinguished polynomial of $g$ and take the square root of the unit. The double cover for the remaining squarefree polynomial is normal since 2 is invertible and the branch divisor is reduced with no vertical part. This can also be checked at height one, using the hypersurface condition for depth. Its special equation is $y^2=u^n$ where $n$ is the remaining degree. A node on this normalization forces $n=2$. This gives
$$
               g=((u-b)^2-4A)H(u)^2,
         \qquad b,A\in\pi R,\quad A\ne0 .
$$
On the $\pi$-adically completed Laurent ring choose the square root $G$ of $g$ reducing to $\bar h$. Since $G+h$ has nonzero reduction, $G-h$ has valuation $k$ with leading reduction of initial exponent $-J_0$. Substitute
$$
                u=b+x+A/x .
$$
This preserves that valuation and initial exponent, since $u$ reduces to $x$. The series $G$ becomes $\pm(x-A/x)H(b+x+A/x)$. In this expression the coefficients of powers $-i$ are minus $A^i$ times those at $i>0$, and the constant term vanishes. These identities follow first for polynomials then by coefficientwise convergence, since $b,A$ lie in the maximal ideal. For $h$ the coefficient identities hold with plus signs. If $h_i$ denotes the coefficient of $x^i$ after substitution and $\ell=v(A)$, we obtain
$$
           v(h_0)\ge k,\qquad v(h_i)+i\ell\ge k\quad(i>0),
                    \qquad v(h_{J_0})+J_0\ell=k .               \tag{2}
$$
For the equality use the nonzero leading term at $x^{-J_0}$ of $G-h$, noting that the coefficient difference at positive $J_0$ has valuation at least $k$. Explicitly
$$
\begin{aligned}
 h_4&=1,\quad h_3=4b,\quad h_2=C+6b^2+4A,\\
 h_1&=D_1+2Cb+4b^3+12Ab,\\
 h_0&=E_1+D_1b+C(b^2+2A)+b^4+12Ab^2+6A^2 .
\end{aligned}
$$
If $J_0=4$, then $k=4\ell$ and $v(b)\ge\ell$. The inequality for $h_2$ forces $v(C)=\ell$, impossible since $3\nmid k$ but the valuations from $R_0$ are multiples of three.

For $J_0=3$ put $t=v(b)$. Then $k=3\ell+t$, $3\nmid t$ and $t\le\ell$. If $t=\ell$ the preceding contradiction still applies. For $t<\ell$ the inequality for $h_2$ requires $v(h_2)\ge\ell+t$.
If $2t<\ell$ this forces $v(C)=2t$, impossible. If $2t>\ell$ it gives $C\sim-4A$ in leading terms, so $3\mid\ell$. The leading term of $h_1-D_1$ is now $4Ab$ and $v(D_1)=\ell+t$, impossible. Finally for $2t=\ell$ one has $v(C)>2t$ and $A\sim-3b^2/2$. The inequality for $h_1$ gives $D_1\sim14b^3$. Thus the leading term of $h_0-E_1$ is $(21/2)b^4$ and $v(E_1)=4t$, impossible. All constants used here are units in our characteristics. This proves the refinement.

## 5. Contact bounds with the moving pair

Put $r=1/s$ and write $t=P/Q$ on $B$, as in `nine_zero.md`. We have $b=\deg t\le4-r_0$. For $r_0=0$, $\deg P=b$ and $\deg Q\le b-1$. For $r_0=1$, $\deg Q=b$ and $\deg P\le b$. For each horizontal section $S$ in $D$ put
$$
       t_S=\zeta^{-j}\quad(S=S_{0j}),\qquad
       t_S=\zeta^{-j}(1\mp r)\quad(S=S_{\pm,j}).
$$
The polynomial $P-t_S Q$ is not identically zero by irreducibility of $B$. It has degree at most $b$ in the first row and at most $b+r_0$ in the signed rows. With these degrees for homogenization, its zeros bound the intersections $B.S$, including multiplicity. Here are the chart details.

At finite nonzero $s$ off the signs the graph $Z=(1-s^2)/(st)$ gives the hyperelliptic pair. Its intersection with a section is bounded by evaluation of the graph equation on the section, including when both points of the pair meet there. At a sign the pair is inner and has finite nonzero $t$ by the inner chart. A section passing through the outer region misses it. In the inner region use $1/t=sZ/(1-s^2)$, and the signed sections there miss the intermediate chains and their attachment points. At $s=0$, comparison with $S_{0j}$ can occur only on $H_O$ where $sZ$ is finite nonzero for the section. The scaled $s^3W$ is nonzero there and $s,sZ$ give local coordinates. Thus the homogeneous comparison in degree $b$ suffices. For a signed row $S_{\pm,j}$ comparison at zero can occur only for $r_0=0$, on $H_\pm$ with finite nonzero $Z$. There the difference of the $Z$ coordinates equals a unit times $s^b(P-t_SQ)$ near a coincidence, by $Z=(1-s^2)Q/(sP)$. Finally at $s=\infty$, use $r,Z/s,W/s^6$. The section is at a node before resolution and on the inserted component after resolution. The resolved chart divides the difference of $Z/s$ from its nodal value by $r$, and likewise divides $W/s^6$ by $r$. The latter coordinate of each section is nonzero there, directly by the section formulas. Thus a coincidence costs at least **one more** order in $P-t_SQ$ than the intersection on the resolved surface.

Consequently $B.S\le4$, and every contact at infinity has order at most three. A contact of order four with a **single normalized branch** of $B$ must be with a smooth branch of the image in the applications below. We detail the possible issue of a cusp. Away from the resolved boundary, a singular branch of the pair is over $W=0$. At the point of a signed section, $W_S$ vanishes simply by its formula, and the fibre derivative in $Z$ is a unit there. Indeed a nonzero multiple root could occur only at $s^6=1$, and the roots of $3s^2+1$ or $3s^2\pm3s+1$ have sixth power $-1/27$ in these characteristics. In coordinates $u=s-s_0,W$ the pair has equation $W^2=g_B(u)$. A singular single branch requires odd order at least three, giving intersection order exactly two with $W=W_S(u)$. A second branch through the point would also leave order at most three on any one branch, since $B.S\le4$. At the signs and zero the coordinates or scaled ordinates just used are nonzero at the relevant signed-section points, so the branch there is smooth. Thus the order-four single-branch case does fall under §4 provided no other component passes through the image point.

The only possible vertical components meeting the six signed lifts are over the zero arm $H_O$ and the inserted components $G_j$ at infinity. Indeed the chains in the sign fibres miss the signed sections. The possibilities below follow either from the formulas of §5 of `degree12.md` or from the displayed rows in `twelve_pair.txt`. We give the formulas to keep track of multiplicities on $T$.

* For $D=S_{01}+S_{02}$ the only possible zero correction is $3H_O$ for $e=3$, giving multiplicity one on each lift. Its presence forces $r_0=1$ and $b\le3$. At infinity the intersections of $\Gamma$ in columns 1 and 2 are three each. A lift of $G_j$ for $j=1,2$ occurs with multiplicity at most one, only when $B$ has both inserted contacts in that column. Thus at most one of those columns has such a correction.
* For $D=S_{+,j}+S_{-,-j}$ there is no zero correction. For $j\ne0$ the same inserted-component rule applies. For $j=0$ a lift of $G_0$ occurs with multiplicity at most two. The multiplicity is two only if both contacts of $B$ are there and $\Gamma.G_0=0$.

In detail, if a column has $n_j$ sections in $D$ and $w_j$ contacts of $B$, the multiplicity of each lift of that inserted component is
$$
                  (3n_j+3w_j-\Gamma.G_j)/6 .
$$
The denominator uses $G_j^2=-2$ and $3C_*=q^*\Gamma_*$. Each such lift is a rational curve of square $-2$, since the cover is étale there. The lifts of an arm at zero are rational of square $-3$. All these vertical curves are disjoint from each other and meet the signed sections transversely. In particular the total vertical intersection at each signed lift is at most two. Also no possible vertical component meets a signed lift at a single-branch order-four contact with $B$, by the order bounds and the condition $b\le3$ when $H_O$ occurs.

## 6. The resulting graph contradiction

Each of the six signed lifts $J$ needs at least three orders of pole by §2. If no branch over $B$ is attached to $J$, at most two are available from the vertical components by §5, including their multiplicities. Thus each $J$ has one such attachment, unique by §1. If $J$ has no vertical attachment, its only possible pole is at a two-branch node with $B$. Both multiplicities are one. A branch intersection of order at most three supplies at most two orders of pole by §§2–3. A branch intersection of order four supplies at most two by §§4–5, where no other image component is present. This is impossible. Hence **each signed lift also needs a vertical attachment**.

We spell out how the disjoint vertical curves constrain this last requirement. All vertices dominating these vertical curves are nonfixed since the three copies of each target curve are permuted transitively. A connected cluster of vertices over a given vertical lift, with the singular vertices joining them, can attach to only one signed lift, at one point. Otherwise the two signed lifts' routes to $B$ would either give a circuit through nonfixed vertices or join two distinct conjugate $B$ vertices by a path of nonfixed vertices. Both alternatives were excluded in §1. This applies also to two separate attachment points on a single signed lift. Distinct signed lifts have disjoint target images, so cannot attach at the same singular vertex. The vertical cluster cannot have a further attachment to $B$ except at the **same** singular vertex as its signed lift's attachment to $B$. In particular, if $B$ does not pass through that target intersection, no such extra attachment is possible.

First take $D=S_{01}+S_{02}$. At least one of the two columns has no inserted correction, so its signed lifts require a zero-arm attachment. Each lifted $H_O$ has multiplicity one. Its component has no other attachment unless a branch over $B$ occurs at that very point as well. At a coincidence, $B$ meets $H_O$ transversely there by the scaled chart at zero, with only one branch, because $s^3W$ is nonzero at the signed-section point. Thus the pole bound for the displacement along the lifted $H_O$ is at most two, one from each of the signed section and the possible moving branch. This contradicts self-intersection $-3$.

For the signed pair with $j\ne0$ one column has no vertical correction of either type. This contradicts the necessary vertical attachment directly. Finally take the pair in column zero. Its six lifted sections must attach to six different clusters over the three lifts of $G_0$. Since the multiplicity of each target curve is at most two, there can be at most six dominating vertices altogether. Equality is necessary. Hence each such cluster consists of a single degree-one component of multiplicity one. Each lifted inserted component has just one allowed attachment to a signed lift for each of its two antecedents, possibly with a branch over $B$ at the very same point. But $B$ cannot pass through the signed-section points of **both** rows on $G_0$. Their slopes in $Z/s$ with respect to $r$ are opposite, and the pair is a single graph in that coordinate before resolution. Thus for at least one row a vertical antecedent is attached just to its signed section, with transverse intersection. Its displacement can have only one order of pole although its normal bundle has degree $-2$, again impossible. In this last application the first assertion of §2 uses only the other branches at the chosen point of the normalization, even though a different antecedent maps to the same inserted curve. More precisely the generic coordinate $w$ for the fixed inserted curve vanishes on both antecedents; the local equation factor used in §2 contains just one near each point because the two clusters have no common attachment. This suffices for the same displacement bound.

This excludes every family with the residual fixed signed pair. The remaining constant-character problem in degree twelve is $\Delta\in|4O|$.
