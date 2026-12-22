# C11 · The geometrically branched case in degree five

Provisional, 22 December 2026. Let the signed rational form be defined on a smooth geometrically integral curve $\Gamma/\mathbf Q$ of genus at most one, with $d=\deg s=5$ and **geometrically branched** character. This argument does not require a rational point. I obtain $k=I_*+5-e\ge6$ and at most 940 residual combinations of intersection data and Jacobian vector across 44 different vectors up to sign. This is an exclusion of low $k$, not yet of the full branched case.

## 1. Changes to the numerical test

Use the notation of `five.md`. The degree-five image is still birational, since the branch points require degree at least three over $s$ by `paper/signeddegrees.tex`, Theorem (signeddegrees:main). The same argument with the generic degree-five divisor applies. There are three branch points above each sign. At $s=1$ the three conjugate chains now each have one intermediate intersection. Indeed at least one is necessary, and each chain has the same total, at most one by degree. Write $\theta=2$ for intersection with the first intermediate component from $A_+$, and $\theta=1$ for the other choice. Such an intersection costs one in the fibre degree, so it is transverse at a smooth point of the chain. At the other sign the picture is interchanged.

Encode the contacts with $A_+,A_-$ at one by
$$
              a=A-\theta,\qquad b=B-(3-\theta).
$$
The script uses $(k,e,h,v,i,j,q,w,A,B,\theta)$. Then $\beta=A+B$ is the total inner intersection at a sign. The potentials computed on $A_\pm$ and the section tests of `five.md` apply with $A,B$ in place of $a,b$. Indeed the unit contact on each length-three chain transfers $\theta/3$ and $(3-\theta)/3$ to its endpoints, by eliminating the two interior vertices. Each inverse two-by-two chain has diagonal $2/3$, so this adds $2$ per sign to the energy beyond using $A,B$, or $24$ in the sixfold correction $C$. We now allow $p_a=0$, hence add twelve back into the bound on $H_L$. Altogether subtract twelve from the bound of `five.py` for the transferred pair. This gives the same tests with upper bound 448 and box $(8,8,6,4)$.

For the integral vertical correction use $s_0=D_0.A_+-A,\ t_0=D_0.A_--B$. The endpoint coefficients $p_\pm$ are as in `five.md`. At the first intermediate vertex, linear interpolation is diminished by $\theta/3$ because the target contact is positive. Thus $p_--p_+\equiv\theta\bmod3$, or $s_0-t_0+3\theta\equiv0\bmod9$. These alterations are in `five_branch.py`. No tested section meets an intermediate component, so (2)–(3) of `five.md` continue to hold as written.

The outer restriction at $\beta=5$ again forces $l_3=l_4=0$. After that restriction the integral list contains 6,212 combinations. The same 21 evaluation tests as before leave 1,931.

## 2. The central elliptic component at zero

More generally, for the signed lattice class in any degree,
$$
         \mathcal O_S(\Gamma)|_{E_0}\simeq\mathcal O_{E_0}(e\,O_0),
             \qquad O_0=E_0\cap H_O.
$$
Indeed the divisor of $Z$ gives $\mathcal O_{E_0}(E_0)\simeq\mathcal O_{E_0}(-O_0)$ as no marked horizontal section meets $E_0$. The two other attachment points on $E_0$ sum to $2O_0$ up to linear equivalence by the zero-fibre formula, or by the elliptic involution. The two vertical coefficients at $H_\pm$ are equal and the signed horizontal representatives avoid $E_0$. This proves the assertion by degree.

In particular $e=1$ forces $\Gamma$ through $O_0$ by uniqueness of degree-one representatives on an elliptic curve. Therefore $h\ge1$ and $u$ has a zero of multiplicity at least four. This also shortens the additive unramified argument, where such a zero is already impossible by `directions.md`.

## 3. Explicit reducible subspaces

In 207 cases the bound on the dimension from the 21 tests is filled by functions with a fixed reducible horizontal divisor. To verify, allow the row shifts of `five.md` and also the option to subtract two copies of the first row and use instead the horizontal divisor $G$ of degree three above the elliptic point $[2]R$. Adding a suitable nonnegative multiple $mO$ to the signed representatives makes the total degree five. Only representatives with $m\ge0$ are used here.

For the extra option write $t_0=s^2$ for this paragraph. The doubling formula gives
$$
 X_{2R}=\frac{D^3(1-3t_0+9t_0^2)}{4t_0(1+3t_0)^2},\qquad
 W_{2R}=\frac{D^3(1+12t_0-36t_0^2+27t_0^3)}{4s^3(1+3t_0)^3}.
$$
Hence $G$ meets $O$ twice, once over each root of $1+3t_0$ where $Z^3=X_{2R}/s$ has a double pole. At zero all three sheets meet $H_O$, away from $O$ since $\theta_{\rm loc}=W/Z^5$ has order two with nonzero leading term there. At $1$ all meet $A_+$, since $X_{2R}/D^3\to7/64$ and $W_{2R}/D^3\to1/64$. At $-1$ all meet $A_-$. At infinity $X_{2R}/s^4\to-1/4$, on the smooth central component.

Let $D'$ be one such effective alternative representative and $\mathcal V'$ its vertical correction, defined by matching the proposed intersection data. This is possible under the hypothesis that $\Gamma$ exists, since the generic class is the same. On each of the four fibres $0,1,-1,\infty$ take the minimum coefficient $c_s$ of $\mathcal V'$ **only over components met by the 21 testing sections**. They all have multiplicity one. Then the space passing the characteristic-zero restrictions has a reducible subspace of dimension at least
$$
                    \max(0,1+\textstyle\sum c_s).
$$
In fact start from the function giving $D'+\mathcal V'$ in place of $\Gamma$ and multiply by any base function $b$ with $\operatorname{div} b+\sum c_s[s]\ge0$. All 21 restrictions still have effective divisor after the indicated scalings. These functions are independent under restriction to the three marked values because of weight four. There is no requirement that the untested vertical coefficients become effective. If this dimension fills the test bound, every possible member has the given reducible horizontal support. The formula is implemented in `five_bfix.py`. This use of necessary tests allows one to discard a proposed irreducible class even when some of the displayed reducible functions do not give global sections.

## 4. Fixed reduced quintics

For general $i,e,h$ the norm formula and pole bound in `five_small.md`, §2 become
$$
 M=(-1)^{L_0}4^m s^{e+h-m}(A_{\rm num}^2-FB_{\rm num}^2)/D_Z,\qquad
             \deg_s M\le 2i+5+e+h .
$$
The leading coefficient is $s^{e+h}C(s)^2$ using the polynomial $C$ of (2) in `five.md`. The pushforward to the base of the pole bound is $2\operatorname{div}_0 C+(e+h)[0]+5[\infty]$ where the zero divisor of $C$ is taken as a degree-$i$ section, including infinity. This gives the degree bound and the same leading-term verification as before. At 24 samples a primitive restriction vector determines a nonzero integral reduction of this form. Indeed the stated degree bound is less than 24, and some sample has nonzero evaluation since the marked polynomial degrees are smaller still. The norm cannot vanish there since the sampled degree-nine $F$ is not a square.

In 539 more cases the reduced test kernel has only one generic direction, i.e. all its evaluation triples are proportional over $\mathbf F_p(s)$. Use (1) of `five_small.md` with the preceding exponents on a basis, keeping the cross terms too. Interpolate coefficients separately in $s$. The script verifies that all quadratic terms are proportional over $\mathbf F_p(s)$ to one primitive binary quintic. Since any factor changes the discriminant by an eighth power, the odd-part test of `five_small.md` applies to that fixed quintic. Each of the 539 gives odd part of degree greater than ten. The smallest is eleven.

The exact check is `python3 -B verify_brank.py` after compiling `five_signed.cpp` and `five_poly.cpp` as for `verify_five.py`. The log is `verify_brank.txt`. These two eliminations leave 1,185 rank-two systems, and §2 leaves 940, with $k$ between 6 and 17. The next test is to impose the actual coefficient valuations along the elliptic component and solve the low-dimensional residual pencils.
