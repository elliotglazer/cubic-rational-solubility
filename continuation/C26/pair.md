# The exchanged pair and the two odd ranks on a single twist

Here is a strengthening of C26/tworanks.md. Work under all the residual and geometric identifications there, including the order-108 line group $H_3\rtimes(C_2\times C_2)$, the arithmetic parameter of C10, and the signed first-kernel projections of notes/h3-descent. Keep the notation
$$
 D^2=12u^3-3,\quad q=(1-3u^3)^{-1},\quad P=(1-D)/(1+D),\quad
 b=qP,\quad \bar b=q/P.
$$
The two independent signs $\chi,\sigma$ belong respectively to $\zeta,D$. Use the common initial normalization $\nu$ of C26/discriminant.md, then the further twist $T$. We assume the local tests of C10 §9 and the residual restrictions of C10 §11. In particular $v_3(u)>0$ or $v_3(u)\le-2$ with $1-4u^3$ square at three. Write $W,E_1,B$ for the normalized mixed surface, distinguished elliptic curve and exchanged pair.

**Result.** Over a number field $k$ of degree prime to three, disjoint from any prescribed finite extension of the rationals, there is a **single** twist with the following properties.

1. The actual mark is in the first Selmer group of $J_{\nu T}$.
2. Its projection on the exchanged pair, on the product lattice given by the primitive axis adjoints, is globally Kummer. There are actual nontorsion points with both prescribed first readings, and $B_T(k)$ has positive rank.
3. The sums of the local isogeny indices for $W_T$ and $E_{1,T}$ are both odd. In particular both ranks over $k$ are odd assuming three-primary Tate–Shafarevich finiteness over $k$ for these factors and their cyclotomic sign twists. Under the corresponding finiteness for $B_T$ and its sign twist its rank is at least two by C10 §11.

The field may be chosen with degree $2nd$, where $d\in\{8,20\}$ and $n$ is an arbitrarily large prime. The argument uses a single degree-nine norm and the polynomial specialization idea of C12/support.md §4. The optional parity control uses the even-order idea of C25/result.md. Neither requires prime estimates in varying fields.

## 1. A cubic with an Eckardt point

Let $k_0$ be a number field disjoint from the lines and the signs, to be specified below. For $Z\in k_0(D)$ write $Z=\Re Z+D\Im Z$ with $\Re Z,\Im Z\in k_0$, and use the notation also over split local algebras. On the surface
$$
                          \Im(bY^3-X^3)=0
$$
set $T=bY^3-X^3$. Indeed $T$ is fixed by the bar. On the open where the expressions are nonzero the curve
$$
             y(y+bT)=x_E^3
$$
has the point $(x_E,y)=(bXY,bX^3)$, with reading $[b]$ by the tangent function. Its bar conjugate has reading $[\bar b]$. These are precisely the required unordered pair of lines of first readings by notes/h3-descent §1, allowing negation to correct a generator. All formulas remain valid after extending the ground field while keeping $D$ nonsplit.

Project from the Eckardt point $(X,Y)=(1,0)$. Use $X=x+sD$, $U=\Re(bY^3)$, $V=\Im(bY^3)$, and $c=D^2$. Away from $s=0$ the two residual points have
$$
             x^2=R=\frac{V-cs^3}{3s},\qquad
             T=U-x(R+3cs^2),\qquad T'=U+x(R+3cs^2).
$$
In particular
$$
 G(s,Y)=(3s)^3TT'=(3s)^3 U^2-(V-cs^3)(V+8cs^3)^2.             \tag{1}
$$
It is a homogeneous form of degree nine in the three ground coordinates $s,\Re Y,\Im Y$.

Over the splitting field choose $\beta_i^3=b$ and $\gamma_j^3=\bar b$ for $i,j\in\mathbf Z/3$. The nine distinct geometric factors of (1) are, up to constants,
$$
                  2sD-\beta_iY+\gamma_j\bar Y.
$$
Indeed on such a hyperplane take $x=(\beta_iY+\gamma_j\bar Y)/2$, giving $T=0$. The degree and nonvanishing prove the identity up to constant. The group $H_3$ acts on the nine factors through all translations of its abelianization since $[b],[\bar b]$ are independent and the line field contains their cube roots over $k_0(D,\zeta)$. The stabilizer in the line group of any factor has order twelve, with kernel the center of order three and quotient the two signs. Its abelianization is exactly that quotient. In fact the action on the two independent exponent characters of $q,P$ has signs $\chi,\chi\sigma$, so on the center by the commutator it has sign $\sigma$. Hence the commutator subgroup contains the center and the quotient is abelian. A Sylow two-subgroup maps isomorphically onto the two signs. Thus **every abelian coset has a representative of order at most two**, which necessarily fixes some geometric line of the original surface.

## 2. The local field and local pairs

Choose $k_0$ totally imaginary, of degree $d$, disjoint from the prescribed finite Galois data including the lines, by the method of tworanks.md. At infinity use a polynomial with no real roots. At three use these local algebras.

* For $v_3(u)>0$, use $K_0\times K_0\times\mathbf Q_3(\zeta)$ as in tworanks.md, §One local pair, taking the local field $M=K_0(\zeta)$ splitting all lines. Here $m=[K_0:\mathbf Q_3]$ is three or nine by nontriviality of $\psi=[\zeta]$ and vanishing of $\alpha=[q]$. Use $d=2m+2$.
* For a denominator at three use $D'\times\mathbf Q_3(\zeta)$ with $D'$ the degree-eighteen field in the final section of tworanks.md, and $d=20$.

At the other old finite primes $p$ use $d/2$ copies of the étale cyclotomic algebra $\mathbf Q_p\otimes\mathbf Q(\zeta)$. Include every prime of bad reduction of the factors or fivefold, line ramification, numerator primes, poles of $q$, primes of nonintegrality or nonunit coefficients $b,D$, and every prime of residue characteristic at most eleven. At one extra large good prime use the special split prescription in §3. A further fresh totally ramified prime can be imposed to ensure disjointness. This latter place is used only for the field and need not be put in the old set.

At every old completion choose $(s,Y)$ so that $s\ne0$, $R$ is a nonzero square, both $T,T'$ are nonzero, and both are locally admissible for the actual mark. We require their mixed indices summed over all the old pairs to be odd. The prescriptions follow. When a displayed solution initially has $s=0$, we perturb it slightly on the surface to achieve the open conditions. In detail, at every displayed point with $X\ne0$ or $Y\ne0$ this surface is smooth over the completion by its diagonal equation after base change. Its local points near that point are Zariski dense by the implicit function theorem. We may avoid $s x Y\bar Y X\bar X TT'=0$, keeping all prescribed nonzero scalar classes since they are open. At a solution with $sx\ne0$ the formulas are stable on an open neighborhood of $(s,Y)$ by the square-root equation. The polynomial $T'=U+x(x^2+3cs^2)$ is defined also at $s=0$.

* At any ordinary place requiring the trivial class choose $X=1,Y=0$, giving $(-1,1)$. This works at the split poles too by rm.md. At a numerator place where $[P]\ne0$ and the base completion contains $\zeta$, the ordering algebra is split and the two coordinates of $b$ have classes $[\zeta],[\zeta^2]$ after ordering. Take $X=(0,1)$, $bY^3=(\zeta,-\zeta^2)$. Then $T=\zeta,T'=-\zeta^2$, both admissible by rm.md. At the extra cyclotomic denominator place take $X=0,bY^3=q$, possible since $[P]=0$, giving twice $[q]$. All these cyclotomic places contribute even mixed indices.
* At the first copy of $K_0$ in the numerator case the ordering extension is $M$, containing $\zeta_9$ since $[P]=[\zeta]$ up to sign and the lines split there. Both $b$ and $\zeta$ are cubes in $M$. Take $X^3=\zeta$, $bY^3=1+\zeta=-\zeta^2$, giving $T=1,T'=0$. Vary $X$ by a small element of $K_0$, maintaining $bY^3=1+X^3$. Then $T'=1+\operatorname{Tr}_{M/K_0}(X^3)$ varies over a neighborhood of zero because $\operatorname{Tr}(X^2)\ne0$. Indeed otherwise $(X/\bar X)^4=1$, whereas its cube has order three. Choose a nonzero uniformizer class in that neighborhood. Both scalars work since the mark vanishes on $K_0$, and the two mixed indices have opposite parity by tworanks.md. At the second copy use two trivial classes.
* At $D'$ in the denominator case take $X=-1,bY^3=1/2$, possible as $[P]=0$ and $[2]=-[q]$ over the ordering completion. This gives $T=3/2=\pi^3$ and $T'=-1/2$ of class $[q]$. At $v_3(u)=-2$ the trivial class works over $D'$ because the rational class $[18]$ of denom.md becomes zero. At deeper denominators it works already by rm.md. The class $[q]$ works by explicit.md. Its mixed index over $D'$ is odd by tworanks.md. For the trivial class the same comparison gives identical central parameters $q/2,q/2$, hence even index.

This gives the required odd sum without a rank assumption. No real-place contributions will occur, and complex mixed indices are even.

## 3. One optional prime and a general affine line

Choose a large good rational prime $p_*$ with Frobenius an involution of signs $(\chi,\sigma)=(-,+)$ in the line field. Require $k_0$ split completely there. Fix one place $v_*$ above it. The ordering algebra is split, both coefficients $b,\bar b$ are unit cubes, and a geometric line is defined over the local field. We give two local input choices at $v_*$.

Use $X=(1,2)$ and $bY^3=(-8,-1)$, so $T=-9,T'=0$. Changing both coordinates of $bY^3$ by $p_*^2$ gives units still cubes, $T$ a unit and $T'$ of exact order two. For the alternative use a common unit change chosen to avoid the finitely many nonunit coordinates and outputs modulo $p_*$. It gives two unit twists. In both cases $s,x$ are units. The value of $G$ has order two or zero, respectively. At other places over $p_*$ take a fixed pair of units.

Write $a=(s,\Re Y,\Im Y)$. Choose a single affine line $a(z)=a_0+za_1$ over $k_0$, in both constructions, so that $z=0$ gives all fixed old approximations, and $z=0,1$ at $v_*$ give respectively the all-unit and the order-two choices. The local two-point interpolation is invertible. Take
$$
                         g(z)=G(a(z)).
$$
Require degree nine with distinct roots and no common root with $s$ or the numerator of $R$. These are nonempty Zariski open conditions on the line. Indeed the nine distinct hyperplanes meet a general line in nine separate finite points. On each factor the general point has $s\ne0$ and $R=x^2\ne0$ by the explicit formula for $x$ above. The action on the roots is precisely the action on the nine factors, so $g$ is irreducible, and for any root $\theta_0$ its field $L_0=k_0(\theta_0)$ is the fixed field of the corresponding stabilizer in the line field $M_0/k_0$.

We can take the coefficients integral outside the old finite set $S$, with $g$ primitive there. Indeed first choose $a_0$ with nonzero values of $s,G$, respecting all local inputs including those at $v_*$. At the finitely many new primes where either value is a nonunit, choose $a_1$ making both $s(a_1),G(a_1)$ units. This is possible by the polynomial zero bound since the product has degree ten and the coefficient of $s^9$ in $G$ is $64c^3$ a unit there. The congruence choices form a translated full lattice and allow the generic open conditions. Here $a_0$ itself may be taken generic to allow such $a_1$, by the same density before fixing it. Thus both $s(z)$ and $g(z)$ are primitive at every prime outside $S$.

Enlarge $S$ by primes of nonunit leading coefficient or discriminant of $g$, the two resultants used above and any denominators of polynomial interpolation below. At each added prime choose integral $z_v$ with $s(z_v),g(z_v)$ units by the same bound. There $x$ is integral in the quadratic algebra and both outputs are units by (1). We need no splitting for that algebra at these added primes. On the original set use $z_v=0$ except for the option $z_{v_*}=1$.

## 4. Specialization with clean support

Take a prime $n>9$ large enough to exceed the degree of all fixed Galois data over $k_0$ from which disjointness is desired. At each $v\in S$ prescribe a monic polynomial $F_v$ of degree $n$ split with distinct roots arbitrarily near $z_v$. Add one good prime outside the set for a monic Eisenstein prescription, avoiding $s(0)g(0)=0$ on reduction. All roots there are integral with reduction zero, giving two unit outputs after the quadratic step. Use the same prescriptions in both searches outside $v_*$.

We seek a polynomial $F$ of degree $n$ close to these prescriptions with
$$
        F(\theta_0)=r,\qquad
        (r)=J\mathfrak P
$$
over $L_0$, where $J$ records precisely the valuations of $F_v(\theta_0)$ over the prescribed finite places and is trivial elsewhere. We require $r$ close to the same local elements. Take $\mathfrak P$ an absolute-degree-one prime off this set with Frobenius on $M_0/L_0$ of order at most two. This is possible by ray-class Chebotarev. In detail, take $r_0\in L_0^\times$ approximating the local elements and choose the ray class of $(r_0)J^{-1}$ with sufficiently deep modulus on the set. Its Frobenius restriction on the intersection of the ray field and $M_0$ factors through the abelianization computed in §1. Every such restriction extends to an order-at-most-two element by the Sylow two-subgroup there. Use Chebotarev in the compositum and exclude primes of absolute degree greater than one, a set of density zero. Multiplying $r_0$ by the appropriate ray generator now gives $r$. The prescribed values $F_v(\theta_0)$ are nonzero by taking the roots sufficiently near $z_v$ where $g\ne0$. This construction is valid separately for both choices at $v_*$.

Interpolate $r$ in the power basis of $\theta_0$. Its degree-below-nine representative is integral outside $S$, by the choice of discarded primes. Add an arbitrary multiple of the monic normalization of $g$, approximating the desired local quotients with coefficients integral outside the prescribed set. This gives $F$ as requested, with leading coefficient near one at these places, free elsewhere. By the Eisenstein condition $F$ is irreducible. Put $k_1=k_0(\theta)$ for a root of $F$. The prescribed original places split into $n$ copies with the indicated local data.

Set $k=k_1(\sqrt{R(a(\theta))})$. This can be required to be genuinely quadratic and disjoint over $k_1$ from all fixed data. Here is an explicit additional local prescription to ensure that. Include, before choosing the affine line, a sufficiently large good prime of $k_0$ split in all fixed data, distinct from the other places. In the split ordering algebra prescribe $s=1$ and choose the two coordinates of $bY^3$ so that $V=c$ on reduction and $U\ne0$. Such choices exist. For instance choose nonzero residues $y_1,y_2$ with
$$
                     b y_1^3-\bar b y_2^3=2Dc.
$$
The smooth projective Fermat cubic has at least $Q+1-2\sqrt Q$ residue points for residue cardinality $Q$, while excluding the two vanishing coordinates, infinity and $U=0$ removes boundedly many. Vary one lift to make $V-c$ have order one. Thus $R$ has order one and $G$ is a unit. Use this at $z=0$ and prescribe the $n$ roots there as above. The resulting quadratic extension is ramified at that split prime and all the old good outputs there are units. Together with the degree choice for $k_1$ and disjointness for $k_0$, this proves the disjointness assertion.

We check support carefully. At places of $k_1$ outside the prescribed set take primitive local homogeneous representatives $(Z_0,Z_1)$ of $(\theta:1)$. Replacing $a(\theta)$ by $Z_0a_1+Z_1a_0$ scales $R$ by a square and the two outputs by cubes. The only prime of $k_0$ outside the set where the resultant of $F,g$ is a nonunit is the prime under $\mathfrak P$, with order one by the norm identity and the leading coefficient of $g$ being a unit. The order of the resultant at any such prime equals
$$
       9\operatorname{ord}(\operatorname{content}F)
           +\sum_{w\mid v} f_{w/v}\,v_w\big(G(Z_0a_1+Z_1a_0)\big)
$$
with normalized valuations. Indeed the primitive homogeneous factorization over a splitting field has unit scalar by multiplicativity of content, and each local conjugate of a factor contributes its normalized valuation divided by the ramification index. All terms are nonnegative. Hence there is precisely one place $w$ with nonunit output, of residue degree one and order one on $G$. There $s$ and $R$ are units by the resultant exclusions (the common root is finite). The quadratic algebra splits since a unit nonsquare would give an unramified quadratic field in which the norm $TT'$ could not have odd valuation. At exactly one of the two places the scalar has valuation one. A line is defined over the base completion at this prime because its Frobenius in the line field has order at most two by the choice of the absolute-degree-one prime $\mathfrak P$.

At all other places with $G$ a unit and $s$ a unit the two outputs are units. If $s$ is a nonunit then $V$ is a unit by (1), and $x^2=R$ has negative valuation. Thus $X=x+sD$ has negative valuation, and $T=bY^3-X^3$ has valuation divisible by three. These assertions use the primitive homogeneous representatives. This proves the required support statement even for nonintegral $\theta$. At all untouched good places the mark is unramified and Kummer. At the designated output prime and the optional prime it vanishes because there is a line. The original pairs were chosen to work; this proves item 1.

## 5. Rank and projection checks

At the designated output prime the original factors have good reduction, and the scalar is ramified. The primary torsion fixed by inertia on each new factor is exactly the first kernel, since the inertia generator acts by a nontrivial cube root of unity. In particular, on either exchanged elliptic axis over $k(D,\zeta)$, the full rational three-primary torsion is the first kernel. The class $[b]$ is independent of the torsion reading $[bT]$ since it is nonzero by disjointness, $b$ is a unit at this prime and $T$ has valuation one, still nonzero modulo three over the sign extensions. The same holds on the other axis. Thus the points in §1 are nontorsion. On the split axes over $k(D,\zeta)$ their first readings give the projection of the mark up to the choices of generators. After choosing signs of the points the projected mark is therefore globally Kummer over that field. Since the projection onto the product by the primitive adjoints descends with permutation of the two factors, restriction and corestriction through degree four show the same assertion over $k$. Its residual image is nontorsion modulo torsion Kummers already after extension, hence also over $k$. This implies positive rank on $B_T$ over $k$, since the two signs are isogenous via $\lambda$. This proves item 2.

On $W_T$ the mixed-index sum of §2 is repeated $n$ times, still odd. All old places at which the scalar is unramified and both factors have good reduction contribute zero. At either of the optional and designated scalar ramification places, the line Frobenius has order at most two. When $\chi$ is positive the local indices are zero away from three. Otherwise the local cyclotomic quadratic extension splits the lines and both signs. The first kernels on $W$ and $E_1$ are rational there. The local length formula of C10/result.md §11 therefore gives even parity for the mixed index and odd parity for the distinguished elliptic index on nontrivial scalar ramification. At infinity all completions are complex, and their number $nd$ is even.

The cyclotomic sign of the designated output prime is **the same in both choices** of §3. Indeed on $M_0/L_0$ this sign is the pullback of the cyclotomic quadratic character over $k_0$. Its conductor is supported on the old places and we have taken the ray modulus sufficiently deep. The Artin symbols for the two ray choices differ only by a contribution from $v_*$, unramified on that character, of exponent
$$
       v_*\left(
          N_{L_0/k_0}\big(F_{v_*,1}(\theta_0)/F_{v_*,0}(\theta_0)\big)
                         \right)
         = n\big(v_*g(1)-v_*g(0)\big)=2n .
$$
This is even. Here the norm denotes the product over the completed algebra, and the equality follows by the monic factorization with roots close to the stated values. Since the prime upstairs has absolute degree one this fixes the cyclotomic sign downstairs as well. Hence the contributions away from $v_*$ have identical parity in the two searches, including the designated output. At $v_*$ the two choices differ by $n$ nontrivially ramified scalar places with negative cyclotomic sign, one from each split quadratic pair. Thus one search has odd distinguished elliptic index sum. This proves item 3 by prymparity:index and finishes the construction.

## 6. Scope of this step

This solves a simultaneous first-projection and rank problem. It does **not** give a global Kummer mark on the fivefold. In particular the later switches of paper/properprecision.tex change the scalar. The two honest elliptic points on the chosen scalar have not been shown to persist under those changes. Nor does this specialization control the full Selmer groups over the new field. One still needs a stopping argument on this same twist or a modification preserving the exchanged points through the last switch.

## 7. Reducing the number of active completions

The specialization need not repeat every old local place. In particular at any active rational pole $p\ne3$ of $q$, take $k_0\otimes\mathbf Q_p$ to be a **single** unramified field of degree $d$ rather than the split product. Here $p\equiv1\bmod3$ and the ordering algebra splits since $D^2\equiv1\bmod p$. At this place take the polynomial $F_v$ in §4 to be irreducible of degree $n$ with all roots very near zero, e.g. $z^n-\varpi^{ln+1}$ for a large integer $l$ and a uniformizer $\varpi$. Irreducibility persists under sufficiently small perturbation by the same Newton polygon. Its evaluation at the roots of $g$ is nonzero as before. These modifications are identical in both searches and require no change in the ray argument. The mixed and distinguished local indices vanish at this pole in either version since the cyclotomic character is split.

Order the coordinates so that the classes of $b,\bar b$ are $-\alpha,0$ in that order, with $\alpha=[q]$ of nonzero valuation modulo three. Prescribe $X=(0,1)$ and $bY^3=(t,1+t)$ in the split algebra, where $t$ represents $-\alpha$ with positive valuation. These choices exist by Hensel, and give $T=t,T'=1+t$ of classes $-\alpha,0$, respectively. Both choices are admissible by C10/stopping.md. The pair splits, so the final field has exactly **one** completion of each kind over $p$. The local degrees $nd$ are prime to three.

This is optimal for this projection from the Eckardt point. In any completion where $[T]=-\alpha$, in the first coordinate the valuation of $X^3$ is strictly greater than that of $T$, since otherwise the first equation $T+X^3=bY^3$ forces a multiple of three to equal a nonmultiple. In the other coordinate the valuation of $\bar X^3$ is strictly smaller than that of $T$, since the second coefficient is a cube. Hence $T'=T+X^3+\bar X^3$ has trivial cube class by dominance. In particular such a pair cannot come from a nonsplit quadratic algebra. At least one trivial-class place over every active pole is unavoidable in this construction, even if the number of completions is minimized.

The extra cyclotomic place at three can also use an irreducible degree-$n$ prescription with all roots sufficiently near zero. Each of its two branches then has degree $n$ over $\mathbf Q_3(\zeta)$, with the same old scalar class. Both branches have even mixed index, and the change in the distinguished sum is even. This reduces the number of such places to two; it does not assert that the dimension calculation of C10/wild.md over the original quadratic completion stays unchanged.
