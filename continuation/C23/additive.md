# C23. Two ordered additive directions on a common scalar

Here the two prescribed scalar characters are **both additive**. The common twist is a product of nine quadratic factors over the line quotient field. A one-variable specialization gives one ordinary Schinzel prime, of controlled negative sign. This is distinct from C18/two-points.md, whose pair consists of an odd point and an additive difference. The hypotheses on the ultimate first spaces and the threefold pairing remain separate.

## 1. The simultaneous surface and its explicit parameter

Let $k$ be a number field not containing $\zeta=\zeta_3$, let $\lambda=\zeta-\zeta^{-1}$, and let $\alpha,\beta$ be independent additive characters to $\mathbf F_3$. Write $J_a$ for the corresponding cyclic cubic and $M=J_\alpha J_\beta$. Work over the degree-eighteen splitting field $M(\zeta)$ with involution denoted by bar fixing $M$. For $g\in\operatorname{Gal}(M(\zeta)/k(\zeta))$ put $a=\alpha(g),b=\beta(g)$, and $\delta=\beta-\alpha$. The two trace-zero ordered vectors $u_j,v_l$ have the convention $gu_j=u_{j+a}$ and $gv_l=v_{l+b}$. Suppose the scalar first projections admit simultaneous local points in the sense of normprimes.tex:595–621, so that over each completion there are such trace-zero triples with equal nonzero norm. It suffices that this hold at the finite prescribed set and at all other places by good unramified scalar membership. One may choose the pairs generically by independently translating their local first divisions by sufficiently divisible points. This preserves any fixed finite precision and removes the exceptional loci below. Indeed the two ordered maps on a fixed nonzero scalar give independent nonconstant one-dimensional families of triples by the elliptic formulas there. Their products are dense on the open simultaneous surface after projectivizing: a generic projective pair has exactly three common scales of the given norm over an algebraic closure.

Use indices modulo three. The surface $N(u)=N(v)$ of projective pairs has parameters $t_i$ with
$$
 \prod t_i=1,\qquad gt_i=\zeta^{a+b}t_{i+b-a},\qquad \bar t_i=t_i^{-1}.
                                                               \tag{1}
$$
The formulas, including the fixed sign on the cyclic orders, are
$$
 u_j=\lambda\prod_{i=0}^2(\zeta^{i-j}t_i-1),\qquad
 v_l=\lambda\prod_{i=0}^2(\zeta^{-i-l}t_i-1),\qquad
 N(u)=N(v)=\lambda^3\prod_i(t_i^3-1).                         \tag{2}
$$
In each product the three terms before subtracting 1 have product 1. Thus the product expands as the sum of these terms minus the sum of their inverses. This proves trace zero and invariance under the bar after multiplication by $\lambda$. Substitution in (1) gives the claimed two cyclic orders. Multiplication in $j$ or in $l$ proves the norm formula.

Conversely decompose $u_j=\zeta^j x+\zeta^{-j}x'$, $v_l=\zeta^l y+\zeta^{-l}y'$ by Fourier inversion, so $x^3+(x')^3=y^3+(y')^3$. Then
$$
                         t_i=\frac{x-\zeta^i y}{y'-\zeta^i x'} .    \tag{3}
$$
This has product one, with the prescribed transformation rules, since bar swaps the two Fourier entries of each vector. On the open where the three equations (3) have rank three as homogeneous equations in $x,y,x',y'$, they recover the pair up to common scale. For verification (2) has
$$
 x=-\lambda\sum_i\zeta^{-i}/t_i,\quad x'=\lambda\sum_i\zeta^it_i,
 \quad y=-\lambda\sum_i\zeta^i/t_i,\quad y'=\lambda\sum_i\zeta^{-i}t_i .
$$
Substituting uses $1/t_i=t_{i+1}t_{i+2}$. The columns $1,\zeta^i,t_i$ are independent generically, proving the rank assertion. The proportionality scalar is in the base field by equivariance. The same verification works in the split or partially split local algebras by taking all embeddings at once.

## 2. Solubility and local approximation

A global solution of (1) exists from the stated local solutions. Put $K=k(\zeta)$ and $F=J_\delta$. Choose $c\in M(\zeta)^\times$ transforming by $g c=\zeta^{a+b}c$, for instance by a nonzero eigenprojection on the regular representation. Over $K$ the variables $t_i/c$ form the three conjugates of a variable $w\in FK$, whose norm to $K$ must be $c^{-3}\in K$. This cyclic norm equation has points at all places by (3), hence a global solution by the cyclic Hasse norm theorem (equivalently the cyclic algebra for $c^{-3}$ is everywhere split, hence split by Brauer injection). Call the result $u_i^*$ before imposing the bar condition. Then $t_i^0=\bar u_i^*/u_i^*$ has product one and transforms as required, since $-2=1\bmod3$.

Every local solution is obtained by multiplying $t_i^0$ by $b_{i+1}/b_{i+2}$ where $b_i$ are the three conjugates of $b\in FK$ in the local algebra and $b\bar b=1$. Indeed the ratios to $t_i^0$ have product one and are a conjugate triple of $FK/K$. Hilbert 90 gives the stated expression first with $c_i$ in place of $b_i$. Then $c_i\bar c_i$ is a common $d\in k^\times$ locally. Since $d^3$ is the norm down the quadratic algebra of $\prod c_i$, the element $d$ itself is a norm, by dividing by the norm of $d$. Rescale by a common element of the quadratic algebra to obtain $b\bar b=1$. A second Hilbert 90 gives $b=g/\bar g$ with $g\in FK$. Thus all local choices can be approximated simultaneously by one variable in the six-dimensional $k$-space $FK$.

Write $g_i$ for its conjugates over $K$ with $\delta$-index, and put
$$
 N_i=g_{i+1}\bar g_{i+2},\qquad D_i=\bar g_{i+1}g_{i+2},\qquad
 t_i=t_i^0 N_i/D_i .
$$
Multiply both vectors of (2) by $\prod_iD_i=N_{FK/k}(g)$. Their common norm becomes the following homogeneous polynomial over $k$ of degree eighteen:
$$
             \mathcal F(g)=\lambda^3\prod_i((t_i^0N_i)^3-D_i^3).
                                                               \tag{4}
$$
The scalar parameter is $-D_0^{\rm ell}\mathcal F/2$ with $D_0^{\rm ell}$ as in normprimes.tex. The displayed multiplication is only a compatible common scaling. Thus (4) permits simultaneous approximation of arbitrary prescribed ordered first divisions for both characters on the same scalar, through the precision of middleaxis:ordered. The global further choices can add the multiples of the scalar torsion at the third letters described there, separately on the two axes.

## 3. One irreducible polynomial and its sign

Apply the scalar switch hypotheses of C18/one-prime.md §1, including the removable good negative place $r$ and the positive place $p$ chosen there. Use $\alpha=\beta=0$ and fully divisible old comparisons at $r,p$, and assume both characters have simultaneous old actual scalar comparisons at the remaining sites. All further added good places retain the old scalar. We now show that (4) supplies a single new negative prime outside these controls using **ordinary Schinzel**.

First take $t^0$ generic so $\mathcal F(1)\ne0$, by the parametrization of §2. Record all bad coefficients, all support of $\mathcal F(1)$, the fixed scalar constants and the old twist, and all the finite arithmetic controls. Use complete rational fibres. Good sites added to this set have unramified scalar conditions. If needed the positive prime $p$ of C18 may be chosen after the fixed coefficient places. The place $p$ is required to split the lines in the Heisenberg application. As in middleprobe.tex, the positive element with the needed character values can have its central line reading adjusted by a commutator of two positive elements dual to $\alpha,\beta$.

Use a fresh finite place $v_*$ of residue size greater than five splitting $M(\zeta)$ with good coefficients, with $\mathcal F(1)$ a unit, and splitting the cube roots of its ratio (including the scalar factor) to the old scalar. This is possible by Chebotarev. Fix a small ball of constant vectors $g_0$ near 1 there. For each such choice the old scalar condition holds and all nine geometric quadratic factors of $\mathcal F$ at $g_0$ are units. These factors are
$$
                     t_i^0 N_i-\zeta^jD_i,\qquad i,j\in\mathbf F_3.
$$
Under bar each goes to a proportional polynomial. Under the positive elements the indices change by $(b-a,-a-b)$ up to the common choice of sign on the second index. Thus after normalizing the constant term on the affine line $g_0+n g_1$, the nine factors are over $M$ and form one orbit. They use different forms already on the full parameter space: each is an irreducible rank-four quadratic over the algebraic closure, with different support or different coefficient ratio.

Prescribe $g_1$ arbitrarily small at $v_*$ with one of these quadratics irreducible there. Indeed, after constant scaling its form is
$$
              c(1+xT)(1+yT)-(1+zT)(1+wT),\qquad c,1-c\text{ units},
$$
where the four slopes are independent because the local algebra is split and the four coordinates of $g_0$ are units. Set $y=0,z=w=1$. The discriminant is $(cx-2)^2+4(c-1)$, which can have nonsquare residue by variation of $x$. For a nonzero $d$ the equation $s^2-t^2=d$ has exactly $q-1$ solutions over the odd field of order $q$, by using $s-t,s+t$. Thus not every $t^2+d$ is a square. A common small nonzero rescaling of the slopes preserves nonsquareness and allows arbitrary smallness. The irreducibility persists on an open ball.

For any fixed $g_0$ off the zero divisor one can additionally choose $g_1$ generically so that all the roots over all $[k:\mathbf Q]$ embeddings are distinct. For two different quadratic hypersurfaces of the indicated type, their intersection has codimension two, and the lines through $g_0$ meeting it form a proper closed subset of directions after taking projective closure. Over different embeddings the coordinates are on disjoint summands of $FK\otimes_{\mathbf Q}\overline{\mathbf Q}$, so the same argument applies. Also avoid leading-coefficient zeros. The local irreducibility already ensures distinct roots within each factor by transitivity. Consequently the absolute norm of (4) along this line is irreducible over $\mathbf Q$ up to a constant, of degree $18[k:\mathbf Q]$.

For the sign use a further fresh good negative site $v_-$ splitting the lines, so in particular $\alpha=\beta=0$. Take its residue size sufficiently large. The $t_i$ are independently units of norm one in the unramified quadratic extension there subject to product one. Choose $t_1$ with reduction outside the three cube roots of unity, and $t_0$ near 1 with valuation of $t_0-1$ either 3 or 6. Both are possible since $(1+\pi^h\lambda)/(1-\pi^h\lambda)$ has that valuation of the difference from 1 for $h=3,6$. Then $t_2$ has reduction outside the cube roots as well. These parameters can be realized by unit coordinates $g_i$, using §2 and multiplying by base uniformizer powers separately on the three split components. They give valuation of $\mathcal F$ equal to 3 or 6. The prescribed scalar is unchanged modulo cubes, since the residue size is $-1\bmod3$ and the scalar was good. Both ordered divisions are allowed on this site with zero first marks and split lines. If a local third-letter comparison is needed, differences from the zero comparison are unramified elliptic Kummers on each axis. The sign field is nonsplit, so the second letters over zero are unramified odd characters and vanish in cohomology. The difference of the two absolute orders is $3f_{v_-}$, giving opposite residues modulo three after division by controlled prime powers. This step is necessary since homogeneous rescaling of (4) has even degree.

Finally take integral $g_0,g_1$ meeting the choices at all the controlled places, with a common fixed denominator if necessary, and clear any fixed denominators of polynomial coefficients. Use weak approximation for $g_0$ followed by the integral lattice congruences for $g_1$. At each additional rational prime dividing the absolute norm value at $g_0$ require $g_0+g_1\equiv1$ there, giving a unit by the standing inclusion of the support of $\mathcal F(1)$. At the controlled primes take $g_1$ sufficiently small that every value for integral $n$ stays in the chosen balls, with the attained norm powers dividing every coefficient. Keep a fixed real cone for $g_1$, for example near the direction 1, so the raw leading sign is fixed. These congruences and cones are compatible with the open condition at $v_*$ and avoidance of the finite union of proper algebraic exceptional loci. After dividing out controlled prime powers there is no fixed prime divisor, by the valuation conditions and by the choices at $n=0,1$. Make the leading sign positive and select the alternative at $v_-$ giving residue $-1$ modulo three, holding the controlled balls above three fixed throughout. Ordinary Schinzel gives a sufficiently large prime value. Outside the controls there is a single new prime $q$ of $k$ with order one in (4), of absolute degree one and negative sign. The two simultaneous actual ordered scalar points have now been obtained with the prescribed terminal scalar profile.

## 4. Transfer, central reading and scope

By C18/one-prime.md §1 applied to scalar lines, additive characters zero at the removable negative site $r$ remain zero at $q$. In particular $\alpha(q)=\beta(q)=0$. This conclusion uses no threefold local condition at $q$. Suppose the line group is Heisenberg as in middlestart.tex, with $d z_{\alpha\beta}=\alpha\cup\beta$ through the lines, and assume the old sum of the invariants of
$$
              Y_\alpha\cup\beta-\tau\cup z_{\alpha\beta}
$$
is zero as in middlestart:sum. The old ordered comparisons keep this sum. Indeed the second scalar letter $Y_\alpha$ is matched by the ordered first division, up to the permitted common changes of frame of middlestart:Brauer. At $p,r,v_-$ the lines split. At other added good places all terms are unramified in cohomology using unramified local representatives. For the global genuine $\alpha$ point the formula is closed. Hence reciprocity forces its invariant at $q$ to vanish. This invariant is a nonzero scalar times $z_{\alpha\beta}(\mathrm{Frob}_q)$ since $\beta_q=0$ and $\tau$ is ramified at $q$. The reading detects the entire remaining center, because on the central commutator of lifts of the two coordinate elements its value is a unit by the differential. Thus **the lines split at $q$**. With the ordinary direct scalar comparisons there, C18/one-prime.md §1 now applies also to the threefold first conditions when their fresh local lines have the indicated form.

In either of the following two terminal scalar first spaces every first class is genuine, assuming the finite three-primary groups and the perfect alternating pairings of middleprobe.tex:
$$
 \begin{array}{c|c}
 A_E & B_E\\ \hline
 \langle\alpha,\beta\rangle&\langle\tau,y\rangle\\
 \langle\alpha,\beta,\gamma\rangle&\langle\tau\rangle .
 \end{array}
$$
In the first row the $A$ obstruction kernel is zero, in the second the $B$ obstruction kernel is zero. The opposite kernel has dimension at most one and equals the full three-torsion of its obstruction group by composition. Alternating parity gives zero. The sign convention is that of middleprobe.tex. In both rows the two third-letter gauges on the chosen pair have only the individual torsion ambiguities of middleaxis:ordered. This does not prescribe other primary or secondary pairings on the threefold. In particular no arbitrary commutator between private additive characters at $q$ is supplied here.
