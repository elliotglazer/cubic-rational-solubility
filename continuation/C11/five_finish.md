# C11 · Completing the branch test for degree five

Provisional research result, 22 December 2026. The curve $\Gamma/\mathbf Q$ is smooth projective, geometrically integral and of genus at most one. The signed rational chart of `paper/signedmodel.tex`, §8 is defined at its generic point. Write $E=\mathbf Q(\zeta)$ and suppose $s=\lambda u$ has degree five. Under the surface and lattice statements of `paper/signeddegrees.tex`, the character defined by $Y$ **cannot be geometrically branched**. No point on $\Gamma$ is assumed. This addresses the signed chart only, and does not decide rational solubility of an arbitrary cubic.

This is the last step after `five_branch.md`, `five_b7.md`, `five_b8.md` and `five_seven.md`, which leave 538 numerical systems. The finite verification command is `python3 -Bu verify_signed5.py` in this directory. The tables below give the sufficient tests and the notation used to reproduce them.

## 1. The outer component and the two marked values

Use the notation of `five.md`, especially (2), and the transferred contacts of `five_branch.md`, §1. Write the two integral vertical coefficients on $A_+,A_-$ at $s=1$ as $u_0,v_0$, so $v_0-u_0\equiv\theta\pmod3$ and $\theta\in\{1,2\}$. Write
$$
  a=A-\theta,\qquad b=B-(3-\theta),\qquad \beta=A+B.
$$
At $s=-1$ the roles of the two components interchange.

In `five.md`, §5, the restrictions to the outer elliptic component at one use the two attachment points $T,-T$ of order three. In case $l_3=l_4=0$, its Picard class after subtracting the degree times $O$ is exactly $(u_0-v_0)T$ up to the choice of sign of $T$. Indeed no row-zero signed section meets the outer component, the coefficient on the outer component is normalized to zero, and only the two inner endpoints are adjacent. The class is nonzero. By the earlier outer argument, $\beta=5$ already implies $l_3=l_4=0$, and now is impossible since a missing component would have trivial restriction. This removes 22 systems from the list.

When $\beta=4$ with $l_3=l_4=0$, the one outer contact is therefore at an attachment point. It consumes at least one inner contact at the node, hence the whole inner contact $a+b=1$. Neither $\widehat{P}$ nor $\widehat{-P}$ at the signs can then meet $\Gamma$, since those sections pass through smooth points of the inner components off the attachments. The same holds when $\beta=3$ since $a=b=0$. In particular in these pure row-zero cases all four $C_\pm(\pm1)$ are nonzero. In general if $a=0$ or $b=0$, then $C_+(1),C_-(-1)$ or respectively $C_-(1),C_+(-1)$ are nonzero.

Normalize as in `five_b8.md`, §1 when $(l_3,l_4)=(-1,-1)$. The class changes to the vector $(2-l_1,2-l_2,0,-1)$ after the row shift, involution and conjugating the coefficients at fixed $s$. The transferred pair $A,B$ interchanges and $\theta$ becomes $3-\theta$. This operation acts on the calculation over $E$ and preserves both sign bounds. Group by this vector and the transferred $(A,B,\theta)$, obtaining 50 families, three removed by the preceding paragraph. Use
$$
   X=s^{4-j} C_+,\qquad Y_1=s^{4-j} C_-,\qquad
   \mu=(s+1)/(s-1),\qquad
   \eta=f_-/f_+=\mu^{v_0-u_0}Y_1/X.                              \tag{1}
$$
Every remaining profile has $j\le4$. The polynomial pair has both entries nonzero. The new symbol $Y_1$ is unrelated to the cyclic class $Y$.

## 2. The common linear test

Write $D_Z,A_{\rm num},B_{\rm num},p_0,m,H$ as in the preceding memos. For the norm calculations use
$$
     f'=s^{4-j+H} f=(A'+B'W)/D_Z.
$$
At $\widehat P,\widehat{-P}$ its values are respectively
$$
             (s-1)^{-u_0}(s+1)^{-v_0}X,\qquad
             (s-1)^{-v_0}(s+1)^{-u_0}Y_1 .
$$
These determine the numerator linearly. More explicitly take $\deg_Z A'\le\lfloor(p_0+5)/2\rfloor$ and $\deg_Z B'\le\lfloor(p_0-4)/2\rfloor$. For a signed representative with coefficient $c_n$, impose vanishing to order $|c_n|$ on the opposite sheet over $Z_n$. These are the first $|c_n|$ Taylor coefficients at $Z_n$ with starting ordinate $-\operatorname{sign}(c_n)W_n$. The higher coefficients of $W$ are obtained by squaring the series. Add the two marked value equations. The resulting square linear matrix is verified invertible on each sample $s=2,\ldots,25$ over $E$ by `sampleK` in `universal.py`. In particular $X,Y_1$ are valid coordinates there even if their reductions later have common roots.

For each numerator coefficient in $Z^t$ with $W$ exponent $w=0,1$ use §1 of `five_b7.md`. Its $s$-orders in $A',B'$ lie in the range
$$
 \begin{split}
 L&=4-j+H+\max\left\{t+3w-p_0,\ -N_0-H,\
             \left\lceil(t-p_0-2N_0-2H+e)/3\right\rceil\right\},\\
 U&=4-j+H+i+5-6w-t,
 \end{split}                                                     \tag{2}
$$
where $N_0$ is the row-zero absolute multiplicity. Take the minimum lower and maximum upper bound over each family. Requiring the samples after division by $s^L$ to have finite differences of order $U-L+1$ zero gives a kernel in the ten coefficients of $X,Y_1$. This enlarged necessary space is computed over $E$.

For the actual norm, up to the nonzero constant in §4 of `five_branch.md`, the polynomial
$$
 M'=s^{8-2j}M=
 s^{e+h-m-2H}(A'^2-FB'^2)/D_Z
              \qquad\text{has }\deg_s M'\le d_0=8+2(i-j)+5+e+h.         \tag{3}
$$
Here $h$ is the intersection with $H_O$. Both exponents $e+h-m-2H$ and $d_0$ agree across any one family. Use the first $d_0+1$ samples for ordinary interpolation of every coefficient in $Z$ and every quadratic basis term, polarizing by $(A'_1A'_2-F B'_1B'_2)/D_Z$ and retaining a common factor two if convenient. The true norm is recovered by this interpolation for every putative curve. There is no need for all members of the enlarged kernel to have norms of that degree.

## 3. Residue enumeration

For a split prime $p$ specialize at $\zeta=2\bmod7$ or $\zeta=3\bmod13$. Clear denominators of each kernel basis row. In case its reductions are dependent, replace a row by a dependence combination with that row's coefficient one, divided by the prime generator $2-\zeta$ in the case $p=7$. Repeat until independent. At 13 no replacement is needed. Thus a primitive marked pair has an integral vector of coordinates in this basis, since a unit minor can be inverted. Use the quadratic norm matrices of (3), clearing a common scalar so all coefficients are integral. The discriminant of the resulting binary quintic must either vanish identically in residue or have finite odd-part degree at most ten. This uses §1 of `five_seven.md`, with no assumption that a curve having zero reduced discriminant is reducible.

The 41 families with nonzero last pair were tested at seven, totaling 1,740,416 projective points across dimensions of vector spaces $2,\ldots,8$. Of those families, 37 with 316 profiles have no survivor. In the other four, containing 107 profiles, the following are all surviving ratios. The row labels in the third column are the group numbers in the log.

| $l$ | $(A,B,\theta)$ | group | survivors | $\bar\eta$ |
|---|---|---:|---:|---|
| $(2,0,0,-1)$ | $(2,2,1)$ | 8 | 400 | $1$ |
| $(2,0,-1,0)$ | $(2,2,1)$ | 32 | 400 | $1$ |
| $(1,2,0,-1)$ | $(2,2,2)$ | 19 | 57 | $\mu^3$ |
| $(1,2,-1,0)$ | $(2,2,2)$ | 28 | 57 | $\mu^3$ |

For the six remaining pure row-zero families use 13. Each space has dimension six and 402,234 representatives. The only reduced ratios are
$$
                1,\qquad
   \Lambda=-\mu^3\,\frac{3s^2-3s+1}{3s^2+3s+1}.                   \tag{4}
$$
The counts are 2,380 and one when $\kappa=v_0-u_0=1$, or 183 and 14 when $\kappa=2$. The families are
$$
 \begin{array}{c|cc|c}
 l&\kappa=1&\kappa=2&\text{profiles}\\ \hline
 (0,2,0,0)&14&13&40\\
 (1,2,0,0)&31&29&31\\
 (2,1,0,0)&39&38&22 .
 \end{array}
$$

The direct interpolation code is `direct.py`, `direct.cpp`, `direct.h` and their `direct13` counterparts. A projective tuple is enumerated by making its first nonzero coordinate one. The degree bound for the discriminant is $8d_0\le144$. Evaluate at 57 cubic orbits for $p=7$ using $T^3-2$ and 73 quadratic orbits for $p=13$ using $T^2-2$, inverting the corresponding full interpolation matrices over the prime field. At each sample the code tries expressing all polar norm forms via two linear evaluations of $X,Y_1$. It checks this identity on each basis pair before using the precomputed discriminants of those binary forms. If the check fails it evaluates directly on the full vector. The binary discriminant of a degree-four affine specialization is its leading coefficient squared times its quartic discriminant, and lower degrees give zero. The accumulated interpolation bytes are reduced before overflow in blocks of 40 or 20. The odd-part test is as in §4 of `five_seven.md`.

## 4. A common discriminant for each remaining class

For each of the four mixed classes and three pure classes, we now use a single discriminant up to squares in the function field. Here is a reproducible specification, independent of the enumeration in §3.

For the marked pair $(X,Y_1)$ viewed as indeterminates, use §2 on the samples $s=2,\ldots,33$. Calculate the three quadratic coefficients and six $Z$ coefficients of (3) on those fibres. In each of the mixed cases use its own profile, and in each of the pure cases use groups $14,29,39$ respectively. Write $D'=d_0-8$. Find a common polynomial denominator $H_*$ of degree $h_*$ such that each of the 18 entries multiplied by $H_*$ is interpolated by a polynomial of degree at most $D'+h_*$. These are linear equations using finite differences. The code `fit` in `universal.py` finds the denominator, and `normTable` in `verify_finish.py` independently checks all 32 evaluations, the degree bound and the nonvanishing of $H_*$ at the samples. The denominators have degrees 4 in the mixed cases and 8 in the pure cases. Divide by $H_*$ only after specializing, or omit this common factor in the discriminant.

For the other pure profile of the same class, increase the degrees of the two forms in (1) by one by inserting the corresponding sign factors to give the same values of $f'_\pm$ for the chosen profile. Explicitly, from 13 to 14 or 38 to 39 multiply $X,Y_1$ by $s-1,s+1$, respectively. From 31 to 29 multiply by $s+1,s-1$. Equation (3) has the same exponent of $s$. The substituted table, after clearing $H_*$, equals the actual $H_*M'$ up to a constant. Indeed the 32 values agree and both degrees are bounded by $D'+h_*+10<32$. This verification uses no claim about how a hypothetical curve specializes to other fibres.

Take the binary quintic discriminant of the table after clearing integer denominators, homogeneous of degree 16 in $X,Y_1$. This is exact interpolation in the parameter $Y_1/X$ from $-8$ through $8$ and in $s$ through degree eight times the largest degree of the table entries. The coefficient determinant formula is the Sylvester resultant divided by the leading coefficient, with the degree-four convention of §3. Substitute $Y_1/X=\mu^{-\kappa}\eta$ by clearing denominators homogeneously. Write $R(s;\eta)$ for this polynomial in $\eta$, up to factors of even order. Thus $R(s;\eta(s))$ has at most ten odd-order places on the $s$-line. The norm of a genuine curve has nonzero discriminant since $Z$ generates a separable degree-five field. We use this statement also when the naive reduction of the discriminant is identically zero.

For clarity, the local test in `init` is as follows. In a chosen parameter $t$ (obtained by scaling or translating $\eta$), write the polynomial as $\sum_j R_j(s)t^j$ after clearing a common scalar. Put $z=s-\sigma$ at a finite centre, $z=1/s$ at infinity with homogeneous reversal in $s$. For an integer $r$, compute
$$
   n=\min_j\{\operatorname{ord}_{z=0}R_j+rj\},\qquad
   T(y)=\sum_j \overline{[z^{n-rj}]R_j}\, y^j.                    \tag{5}
$$
All relevant $n$ are even, $T\ne0$, and all expansion coefficients are integral at the prime used. The reversal at infinity is through an even degree. Whenever the new coordinate $y=t/z^r$ has Gauss norm one and nonconstant reduction on a smaller disc inside this residue direction, the discriminant up to squares reduces there to $T(\bar y)$. This follows by dividing by $z^n$, which is a square, and retaining the initial terms since $|z|<1$. For negative $r$ one can first work with Laurent polynomials.

We apply the crossing argument of `five_seven.md`, §1. If the rational coordinate $y$ has original reduction a constant $c$ and takes a value outside the open residue disc of $c$ somewhere in the direction, follow the nested discs centred at that point to the first crossing of $|y-c|=1$ in Gauss norm. The crossing disc is strictly inside the direction, the incoming reduction is $c$ and the reduction of $y$ is nonconstant. When $m_T\ge4$ is the number of odd-order values of $T$ on the projective line, the number of odd directions on this smaller disc, excluding the incoming one, is at least
$$
                     m_T-\big(\operatorname{ord}_c T\bmod 2\big).    \tag{6}
$$
This counts actual odd-order places inside the original open direction by factorization into linear forms. It allows centres other than $\sigma$. A finite extension of the valued field suffices to choose all centres and scales. In characteristic $p$ the Frobenius part of the reduced rational map does not change parity.

## 5. Mixed profiles

For 8 and 32 take $t=\eta$. In these two cases $\kappa=1,\ b=0$, hence $\eta$ has a pole at $1$ and a zero at $-1$. For 19 and 28 take $t=\eta/\mu^3$. Here $\kappa=2,\ a=0$, so $t$ has a zero at $1$ and a pole at $-1$. Thus in every case $\bar t=1$ on the original unit disc and there is a crossing in each sign direction. Formula (5) with $r=0$ has $n=22$ at each sign for the chosen normalization. The checks of $(m_T,\operatorname{ord}_1 T)$ are

| group | $1$ | $-1$ | lower bound by (6) |
|---:|---:|---:|---:|
| 8 | $(8,1)$ | $(6,2)$ | 13 |
| 32 | $(8,1)$ | $(8,1)$ | 14 |
| 19 | $(8,1)$ | $(4,0)$ | 11 |
| 28 | $(8,1)$ | $(8,1)$ | 14 |

This excludes all 107 mixed profiles of §3.

## 6. Pure profiles

Now $p=13$. By §1, $\operatorname{ord}_{1}\eta=-\kappa,\ \operatorname{ord}_{-1}\eta=\kappa$ with $\kappa=1,2$. For the second residue in (4), $t=\eta/\Lambda$ has a zero and a pole at the two signs, and for the first residue $t=\eta$ has a pole and a zero. The incoming value is one. With $r=0$, the three entries $(n,m_T,\operatorname{ord}_1 T)$ of (5) are the same at both signs.

| $l$ | $\bar\eta=\Lambda$ | $\bar\eta=1$ |
|---|---:|---:|
| $(0,2,0,0)$ | $(20,8,1)$ | $(12,4,2)$ |
| $(1,2,0,0)$ | $(12,6,0)$ | $(20,6,2)$ |
| $(2,1,0,0)$ | $(20,8,0)$ | $(12,6,1)$ |

In particular the second residue never lifts, and the middle row is finished. For the first and third rows only $\bar\eta=1$ is left. This gives at least four, respectively five, odd-order places inside **each** sign direction.

**Secondary scales in the two sign directions.** At $1$ write $z=s-1$ and take $t=\eta$, and at $-1$ write $z=s+1$ and take $t=1/\eta$. Reversing the homogeneous discriminant in the latter case preserves its parity. The preceding lower bounds are unchanged, since inversion fixes one. We claim $zt$ has no pole in its open sign direction. Otherwise choose such a pole as centre. On the path from the original Gauss point, first cross $|t-1|=1$. At this crossing $|zt|<1$. Further along the same path first cross $|zt|=1$, now with incoming value zero for $zt$. Formula (5) with $r=-1$ has $n=6$. In the first row the two polynomials are
$$
                  y^6(12+11y^3),\qquad y^6(12+2y^3).
$$
In the third row they are $y^6(1+2y^3), y^6(1+11y^3)$. Each has four odd values including infinity, with zero of even order. Hence the second crossing gives four odd places. Of the four or five directions used at the first crossing at most one contains the second crossing disc. Counting only the others gives at least $(4-1)+4$ here, and at least four in the other sign direction. This exceeds ten and proves the claim.

Consequently $\kappa=1$. The only pole of $\eta$ inside the positive sign direction is the simple pole at $1$, and the only zero inside the negative sign direction is the simple zero at $-1$. Since $\bar\eta=1$ on the original Gauss disc, the numbers of geometric poles and zeros with multiplicities in any one direction agree. Thus there are exactly two poles in the union of the two sign directions.

**Scales away from the signs.** Write $t=\eta-1$ and $\sigma_0=-(1+2\zeta)/3$. The two points $\pm\sigma_0$ are the roots of $3s^2+1$ and reduce to $\pm2$ in some order. The next table gives $(n,m_T,\operatorname{ord}_0 T)$ at the indicated scales. At infinity the reversal of $R(s;1+t)$ has degree 108.

| centre | $r$ | first row | third row |
|---|---:|---:|---:|
| $0$ | 3 | $(52,4,2)$ | $(52,8,1)$ |
| $\pm\sigma_0$ | 1 | $(20,6,2)$ | $(18,10,1)$ |
| $\infty$ | 0 | $(0,10,4)$ | $(0,6,2)$ |

The rational function $t/z^r$ has original Gauss norm less than one. If it has any pole in the chosen open direction, (6) gives at least four odd places there in addition to at least eight at the signs. This is impossible. Thus $\eta$ has no poles in any of these four directions, and
$$
                \operatorname{ord}_0(\eta-1)\ge3,\qquad
                \operatorname{ord}_{\pm\sigma_0}(\eta-1)\ge1 .       \tag{7}
$$

Finally any other pole must reduce to a root of $\bar X$. In fact the original primitive polynomial pair has neither entry zero in residue because $\bar\eta=1$. By (1), $\bar X$ is divisible by $(s+1)^\kappa$, so the residue of such a pole has degree at most three. There are 814 possible irreducible monic residue polynomials, namely eight of degree one after excluding $0,\pm1,\pm2$, 78 quadratics and 728 cubics. For a root $\xi$ of each, set $P(t)=\overline R(\xi;t)$ using $t=\eta$. Each is nonzero and the bound
$$
   \deg P-2\deg\gcd(P,P')+(\deg P\bmod2)
$$
on its odd-order values is at least six for the first row and ten for the third. This elementary lower bound follows by summing over root multiplicities and then adding infinity. The counts, tested by reduction modulo each irreducible in `ordinary.py`, are in the log. Thus a crossing for $\eta$ at a pole here would add at least five more odd places, also impossible.

The only two poles of $\eta$ are therefore those counted in the sign directions. Its degree is two, whereas (7) gives at least five zeros of the nonzero rational function $\eta-1$. This contradiction completes the exclusion.

The new proof concerns only branch profiles of degree five and uses neither a rational point nor a finiteness conjecture. Its numerical input and all the preceding geometric reductions are subject to independent review.
