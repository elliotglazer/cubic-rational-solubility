# C11 · Excluding the small hyperplane degrees

Provisional, 22 December 2026. Under the hypotheses of `five.md`, I obtain
$$
 k\in\{11,12,13,14\}\quad\text{in the split multiplicative case at three},
 \qquad
 k\in\{10,11,12,13,14,15\}\quad\text{in the additive case}.
$$
Here $k=i+2j+5-e$ is a third of the degree of the projective Fermat hyperplane on the cubic source. This result concerns $\deg s=5$ only. Higher $k$ have not been excluded by the argument below.

## 1. The list

By `hyperplane.md` and `additive_hyperplane.md` it suffices to exclude $k\le6$. In the additive case $e=1$ requires $v=1$. Indeed an intersection with $E_0$ costs a zero of $u$ of order at least three. By `directions.md` only distribution I is then possible, and the whole outer zero count is spent there. Each of the two simple zeros in the directions $T=-1$ lies in a disc with no pole of $u$. On such a disc $w-w_c$ in the notation of `half.md` has no zero, by the good elliptic chart of §4 there since its starting residue is $-1$. Its initial slope is zero, so it has no pole either. Thus $z$ cannot have a pole at either simple zero, by $w=9uz^3/D^2$. In the zero fibre a simple zero meeting $H_O$ forces a pole of $Z$. So the two zeros meet the other two exceptional components, proving the claim.

Of the 24 nonzero evaluation kernels with $k\le6$ in `five_signed.txt`, this restriction, the split exclusion of $k=6$ and the outer elliptic restriction of `five.md`, §5 leave just the following seven. Each pair of possibilities in the first column is used separately.
$$
\begin{array}{c|c|c|c}
(k,e,h,v)&(i,j,q,w,a,b)& l &\text{dimension bound}\\ \hline
(4,1,0,1),(5,0,1,2)&(0,0,0,1,0,3)&(0,1,-1,0)&2\\
(5,1,0,1),(6,0,1,2)&(1,0,1,0,0,4)&(1,1,0,-1)&1\\
(5,1,0,1),(6,0,1,2)&(1,0,1,0,4,0)&(1,1,-1,-1)&1\\
(6,1,0,1)&(0,1,1,1,2,0)&(1,-1,1,0)&1
\end{array}
$$
The checks in `five_small.py` recompute this list using `five_poly.cpp` for $s=2,\ldots,25$.

The middle two rows are reducible. For the second row use signed coefficients $(1,1,1,0,-1,0,0,0,-1)$ and for the third use $(-1,-1,-1,0,0,1,0,1,0)$. The latter differs from the tabulated class by the row shift $(-2,1,1)$, which is zero in the Jacobian. In both cases $D_0$ is effective with five signed sections, the sign-fibre vertical corrections vanish, $N=1,H=-1$, and the inserted coefficients at infinity are $1,2,2$. The zero-fibre central coefficient is $-2-e$. Hence $\mathcal V+F_0-F_\infty$ is effective. This gives a reducible member of the complete linear system, whose dimension of sections is at most one. It excludes an irreducible member.

## 2. The norm polynomial

For the two remaining rows $i=0,\ e+h=1$. Use `five.md`, (2), with nonzero constant $C$. The binary quintic for the image in $(s,Z)$ can be normalized to a polynomial $M(s,Z)$ of degree at most six in $s$ and leading $Z^5$ coefficient $sC^2$. Indeed the poles of $Z$ are bounded by $2O+F_\infty+E_0+H_O$ restricted to $\Gamma$ by `paper/signeddegrees.tex`, (1). Push this bound to the base, giving $5[\infty]+[0]$. Each symmetric function of the five values of $Z$ has poles bounded by this pushforward, by summing valuations across all sheets. Multiplication of the monic polynomial by $sC^2$ therefore suffices.

In the notation of `five.md`, §4, the formula is
$$
          M=(-1)^{L_0}4^m s^{1-m}(A^2-FB^2)/D_Z .            \tag{1}
$$
The numerator is divisible by $D_Z$ from the jets, and has the desired roots after this division on the generic fibre. To check its leading term, for $L_0$ even the top coefficient of the numerator is the square of the leading $A$ coefficient, and for odd it is $-4s^3$ times the square of the leading $B$ coefficient. In either case use $f_O=s^{2m} C$ and the leading-term formula of `five.md`. This proves (1), also at samples where the restriction maps have the asserted rank by regular evaluation.

The discriminant $\Delta(s)=\operatorname{disc}_Z M$ is nonzero and has at most ten odd-multiplicity roots on the projective line. Indeed a simple loop about a parameter acts on the square root of the discriminant by the sign of the root permutation. Thus an odd order requires positive ramification, whose total is ten by Riemann–Hurwitz. Equivalently one may compute the discriminant square class in the completed local fields. Multiplying $M$ by a scalar function does not change this parity. Moreover, if $M$ has integral coefficients at a prime of odd residue characteristic and $\Delta$ has nonzero reduction, the reduced discriminant also has at most ten odd roots. Factor the characteristic-zero polynomial as a scalar times a square times a polynomial of degree at most ten, choosing both polynomial factors primitive locally. Gauss's lemma makes the scalar a unit.

For the last row of the table the unique modular line in (2) has basis
$$
 (461538466,\ 153846155,1,\ 846153854,1)\pmod {1000000009}.
$$
At 24 samples the jet inversion gives (1) up to the common square of a nonzero scalar. Interpolating in $s$ recovers the integral reduction, since the degree bound is six and the samples are distinct modulo $p$. The discriminant is $(s^2-1)^2$ times a squarefree polynomial of degree 22 prime to $s^2-1$. This contradicts the upper bound ten. See `five_small.log` for the exact coefficients and `five_disc.py` for the finite-field polynomial operations.

## 3. One pencil for the first row

Here $m=1,\ H=-1,\ p_\pm=0$. Write $f_\pm=s\,a_\pm$ and set $a_+=1,\ a_-=\tau$ by scaling. Put $\delta=D/s$. Then
$$
 D_Z=(Z^2+\delta Z+\delta^2)((Z+s)^2-1),\quad
 B=(\tau-1)/(2s),\quad A(0)=-D^3(1+\tau)/(2s),\quad C=2(\tau-1).
$$
This follows from the two $P$ evaluations, as $B$ is constant in $Z$. The four opposite-section jets determine the remaining coefficients of $A$ of degree at most four. In particular $\tau=0,1,\infty$ are all impossible by the three nonvanishing marked restrictions.

The norm (1) has the expression $M=M_0+2\tau M_1+\tau^2 M_2$. Its small integer coefficient arrays, in increasing $Z$ and then increasing $s$ degree, are `PEN` in `five_pen.py`. To verify this short representation independently, write
$$
 A=B W_0+(Z^2+\delta Z+\delta^2)(c_0+c_1Z+c_2 Z^2),
 \quad W_0=2\delta^3(3s^2+1).
$$
Use $A(0)$ for $c_0$ and $A(-s\mp1)=-B(s\pm1)^3(3s^2\pm3s+1)$ for $c_1,c_2$. The check `check_table` in `five_pen_exact.py` substitutes these equations in $M D_Z=-4(A^2-FB^2)$ at $s=2,\ldots,8$, $Z=0,\ldots,9$ and $(a_+,a_-)=(1,0),(0,1),(1,1)$. This suffices by degree nine in $Z$, homogeneity two in the pair, and the degree-six bound on $M$ in $s$ for any putative curve.

## 4. Two exact minors

In $\mathbf Z[s,\tau]$ one gets
$$
                  \Delta=(s^2-1)^6 R,\qquad
                  \deg_s R\le16,\quad \deg_\tau R\le16 .
$$
The determinant calculation `five_pen_exact.py` verifies the division and bounds by interpolating $\Delta$ of bidegree at most $(48,16)$ on the corresponding integer grid. It uses the binary quintic discriminant, with value the quartic discriminant times the square of its leading coefficient if the quintic leading term vanishes. The factor removed has even orders. The projective degree-sixteen form associated to $R$ therefore has at most ten odd roots, including at infinity. The number of distinct roots is at most $(16+10)/2=13$, hence the binary forms $R$ and $R_s$ have common divisor of degree at least three. The same holds in the chart $s=2+1/x$ for $x^{16}R(2+1/x,\tau)$ and its $x$ derivative.

In either chart use the 27 rows of the map
$$
 (U,V)\longmapsto UR+VR_s,\quad
    \deg U\le12,\quad\deg V\le13.
$$
These are rows of binary degree 28, projecting to the first 27 coefficients in descending order. A common factor of degree at least three puts all outputs in dimension at most $29-3=26$, so the determinant must vanish. This homogeneous argument also covers leading-term drops.

Each determinant is integral of degree at most $27\cdot16=432$ in $\tau$. The exact integer interpolation in `five_pen_exact.py` uses $\tau=-216,\ldots,216$. Both determinants have degree 418 and are divisible over $\mathbf Z$ by $\tau^{14}(\tau-1)^{18}$. After this division the two degree-386 polynomials have unit leading coefficients at $p=1000000009$ and gcd one modulo $p$, hence gcd one in characteristic zero. These are the checks in `five_pen_exact.log`. Thus the two minors have no possible common parameter besides the excluded values. This handles the first row and completes the small-degree test.
