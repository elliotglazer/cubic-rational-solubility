# Arithmetic of the moving conic

This is a route in progress, independent of C30/compressed.md. Use [moving.md](moving.md) and C21/pencil.tex §§2–3 as reference.

## A simultaneous change of parameter

Here is a closed-point lemma of wider applicability. Let k be a number field, $R\subset\mathbf P^1_k$ a finite étale subscheme away from 0, and P an irreducible separable polynomial of degree e with $P(0)\ne0$. Choose any additional open conditions on degree-e rational maps with $\phi(0)=0$, and optionally require disjointness from fixed finite extensions of k. One can enforce that, above every point of R, the étale fibre is the base change of the same degree-e algebra $k[T]/P$, at the cost of a field extension of degree prime to three.

Indeed use the affine space of pairs of degree-e binary forms $F,G$ satisfying $F(0)=0$, without initially imposing absence of common zeros. For every $r\in R$ restrict to the open on which $F-rG$ has e simple roots, interpreting infinity as G. This open contains the proportional pair $(0,P)$. Above it, take the finite étale scheme of identifications of each root set with $P=0$, using the Weil restriction from the residue field of each r. At the proportional pair there is the rational identity labelling. The component through that point is smooth and geometrically integral and dominates the original affine space. A nonempty open of actual maps is therefore available there. To retain additional finite irreducibility conditions, take a smooth geometrically integral curve through the rational point preserving the geometric covers by successive general hyperplane sections. A high multiple of its rational point, of degree prime to three, gives on the smooth projective model a finite map to the line of that degree by Riemann–Roch. Apply Hilbert irreducibility to this map, including the additional covers and any required constant fields in its total extension. This gives a point in the wanted open, preserving the extension degrees and disjointness. For irreducibility tests one must first check on the selected component that the required covers have the indicated degrees. With no additional covers an open smooth curve through the rational point already suffices.

In the concrete application $e=3$, k initially contains $\sqrt\delta$ and has nontrivial cyclotomic sign $\chi$. The coordinate $u$ is free, $v=(\ell u)^{-1}$, and $u=0$ is interpreted by the substitution $y\mapsto uy,\ p\mapsto up$ of [moving.md](moving.md). This limiting fibre is the contact section. The polynomial P is the column cubic. The four expected cubic orbits of triangle parameters r have characters equal up to signs to row, row, row+column, row−column after adjoining $\zeta$. Thus the column field is disjoint from the field of every such r over $k(\zeta)$, and the resulting four degree-nine fibres all acquire the full line field. The endpoint stays rational. This construction allows independent permutations of root labels between different r, important in taking residues in parameter space.

## The arithmetic plan and current obstacles

In the Hesse equation set
$$
 A=A_1,\quad B=u^3B_1,\quad D=u^3D_1,\quad J=u^2\Gamma,\quad
 H=ABD+J^3,\qquad a=H/J^3.
$$
These are polynomials of degrees $3,3,6,4,12$, respectively, and the Jacobian has the model $E_a^\chi$ of pencil.tex. The class of the fibre is $w=[A/B]$ in $V=\mu_3$, with dual $V^*=\mathbf F_3$. The torsion class is $[1-a]=[ABD]$. The polynomial H cuts out the tritangent members. In the finite examples its factor patterns agree with the two row triples and two mixed triples coming from the two grids other than the fixed one. Reduction at a simple root of H gives a triangle. At A,B,D one has a nodal member. Poles at J are harmless after rescaling. The computations in moving_checks.py test 61,880 substitutions and tabulate these splitting patterns. Degenerations and the actual fields should be justified from the geometry, not inferred from those patterns.

The ordinary Schinzel approach over a working field k as in pencil.tex would impose the old local choices at the contact endpoint. The remaining H-prime controls preserve solubility only when the corresponding triangle splits, which forces the whole rotation group to vanish. Thus both row and column are potentially unremovable primary characters. Can force a simple terminal H-prime to have negative cyclotomic sign by quadratic reciprocity and preliminary primes with the same negative sign, giving no Selmer change. G-prime controls at A or B can cut arbitrary unwanted dual lines, because a cyclic dual line is independent of their Kummer classes when $\chi\ne1$. Terminal A,B,D primes add at most three primary dimensions. Two are accounted for by w and the torsion class. The possible third has A- or B-valuation. A terminal D polynomial may split into two cubics, needing another argument in that case. If any one of these section coefficients has a zero of degree prime to three there is a point already.

After the simultaneous degree-three substitution above, the first obstruction to lifting a candidate primary class z is $[a(\phi)]\cup z$. It vanishes identically if z is a row or column class in the endpoint Selmer group, or w. Indeed its only possible moving residues are the H roots, where the relevant cube classes vanish after pullback. At a nodal parameter $a=1$, and at poles of J the pole order is divisible by three. The resulting constant Brauer class vanishes at the endpoint by the Kummer condition. Here one can first work over the sign field containing $\zeta$ and use transfer. This gives a lift through the three-torsion over the function field. Its local specialization at a nodal root when the cyclotomic sign remains nontrivial there has no noncanonical scalar residue. The difference from the local canonical lift would be a scalar inertia reading of sign $\chi$, necessarily zero. This needs a precise specialization argument.

One promising objective is to pair every extra surviving primary character with its own private primary character at a suitable fresh nodal prime, leaving w as the only possible radical modulo torsion. The endpoint pairings between w, row and column should all vanish by the explicit degree-three row point of C30 and the opposite signs of row and column over the initial field. The new switches would require independence of the scalar readings of the three-torsion lifts at the nodal parameters. Varying the degree-three substitution is useful here. Along the degeneration where F and G acquire a common simple root, one labelled point in every inverse triangle fibre and one inverse nodal parameter collide. The valuation of a scalar reading can be varied by permuting the three labels at each inverse triangle fibre. These variations should read exactly the restrictions of the relevant classes to the corresponding triangle residue fields. The same calculation needs to show that these readings are independent of the relaxed characters appearing in Poitou–Tate.

A remaining issue is the extra terminal class. Over primes splitting the full line field in the finite examples, all twelve values $[A(r)]$ agree modulo cubes. This suggests they differ from a single base class by line-field characters. If the residual extra class is locally inadmissible one can try a dual character prescribed at the old places and ramified at a private split triangle prime. The resulting reciprocity row on the terminal A,B,D readings should remove it. If admissible, its residues at the four triangle fields are needed for the independence argument above. Because w and the row are odd under the original $\delta$-involution while the column and $[AB]$ are even, the only possible missing row is an even combination of $[AB]$, the column and a constant. It may require a different calculation using the underlying geometry.

This does not yet establish a direct arithmetic theorem, and does not replace the conditional compressed argument.

## Exact extra-class calculation

The normalizing constant really exists. Put
$$
 c_*=\frac{(3-8H)(63-120H+64H^2)}
            {3(9-8H)(1-8H)},\qquad z=[AB/c_*].
$$
At every simple triangle root r with the factors nonzero, z restricts to zero over its residue field. In particular its triangle residues cannot furnish an independent row in the proposed switch above.

Here is a reproducible polynomial certificate. Write
$F=s^2+2s+4,\ G=4s^2+2s+1,\ E=s^2-s+1,\ J_0=2s^2+3s+2,\ Z=2s(2s-1)(2-s)$, so $8Hs=(2s-1)(2-s)$, and put
$$
      x=9EJ_0u/G,\qquad
      P_1=(s-1)x^3+Z(2-s)F,\qquad
      P_2=(2s-1)G x^3-(s-1)Z^2 .
$$
After multiplying $AB/c_*$ by the cube of $3EJ_0(2s-1)(2-s)x/u$ the result is
$$
 R=-(s+1)^2J_0(2s-1)^2(2-s)^2P_1P_2.
$$
The explicit polynomials $N_0,N_1$ in [root_short.txt](root_short.txt) satisfy
$N_0^3+RN_1^3=0$ modulo the degree-twelve triangle polynomial in $\mathbf Q(s)[x]$. In the coefficient table after the first line, the first seven rows give the coefficients of $x^0,\ldots,x^6$ in $N_0$, and the last seven rows those in $N_1$. Each row is in increasing powers of s. Their construction used interpolation at finite primes. The [exact verification](extra_certificate.py) clears denominators, takes an integer polynomial pseudoremainder and gives zero. The denominator $N_1$ is prime to the triangle polynomial generically, as witnessed at the finite specializations recorded in [extra_certificate.txt](extra_certificate.txt). Any simple specialized triangle root lifts uniquely over the power series ring over its residue field. The cube root $-N_0/N_1$ upstairs has order zero there since its cube is a unit. Hence it specializes even where both forms vanish in the original quotient.

At the contact endpoint $u=0$ the class specializes to $[a\ell/c_*]$, where a now denotes the scalar $\alpha/(\alpha-\beta)$ in moving.md. Its difference from the conjugate is the contact flex class $[a/b']$. Its sum with the conjugate is $[a b'\ell^2/c_*^2]$, which equals
$$
          [-1/((1-8H)(9-8H)(1-H))]+[\mathcal U]
$$
modulo cubes when $H=h^3$, where $\mathcal U=1-64(1-H)^2/(1-8H)$ is the contact torsion parameter. Thus the even part of this additional character, modulo torsion and possible addition of the column class $[D]$, reduces up to sign to
$$
                     [\, (1-8H)(1-H)\,] .
$$

At every prime q with $n=v_q(1-H)>0$ outside seven, the endpoint value $a_0=64(1-H)^2/(1-8H)$ has positive valuation. At three it has valuation $2n\ge4$ by $H=h^3$. Hence the split plane model $z_0z_1z_2=(a_0/27)(z_0+z_1+z_2)^3$ reduces to a split triangle, and the three flexes stay smooth on distinct components. By the Tate uniformization argument of pencil.tex §2 the primary Kummer image vanishes after adjoining the signs. This also works at three, since the quotient by the component subgroup is induced by the identity on the multiplicative coordinate. At such q the column parameter D is a unit, congruent to 1, and is a local cube, including at three because $D=1+8(1-H)$. Therefore admissibility of the extra character at the old endpoint forces $3\mid n$. The same divisibility holds automatically at any denominator prime. Thus if it survives, necessarily
$$
           1-h^3=7^j y^3,\qquad j\in\{1,2\}
$$
for some rational y, using Fermat's theorem at exponent three and the nondegenerate parameter assumptions to exclude $j=0$. This narrows that additional difficulty to two fixed cubics.

## Removing the only invisible extra class

For the actual independence test the preceding necessary condition is already enough. Work first over $k_0=\mathbf Q(\sqrt\delta)$ with $\delta=(1-8H)D$. Write $z_0$ for the pure specialization $[a\ell/c_*]$, **without** adding the column. The endpoint Selmer conditions on $\mu_3$ are invariant as a space under the involution of $k_0/\mathbf Q$, since the parameter $a_0$ is rational. Thus admissibility of $z_0$ implies that of its sum with its conjugate. Subtract the torsion class and change sign to get
$$
                       [D(1-8H)(1-H)] .
$$
This equality is also immediate from
$$
  a b'\ell=\mathcal U,\qquad
  \frac{\ell}{c_*^2}
    =\frac{729(1-H)^2D^2(1-8H)^2}
        {H(63-120H+64H^2)^3}.
$$

At every $q\ge5$ with $v_q(D)>0$, the parameter $H$ equals $9/8$ modulo q, so $1-H$ and $1-8H$ are both units. The endpoint $a_0$ is $-1/8$ modulo q and $1-a_0$ is $9/8$ modulo q, giving good reduction. Hence the local Kummer subgroup is unramified, forcing $3\mid v_q(D)$. The ramification indices in the sign extension are prime to three. At a denominator prime of D outside two its order is automatically divisible by three.

On the other hand the necessary Fermat equation above shows that h is a three-adic unit. In primitive integers write $Z^3-X^3=7^jY^3$, $h=X/Z$. If exactly one of X and Z were divisible by three, the left side would be $\pm1$ modulo nine, the right side $\pm2$ or $\pm4$ modulo nine. They cannot both be divisible by three by primitivity. Thus D is a three-adic unit too, congruent to $\pm1$ modulo nine. We have shown $D=2^i d^3$ for $i=0,1,2$ and $d\in\mathbf Q^\times$. The last congruence forces $i=0$. This contradicts the assumed nontrivial column class $[D]$.

This exclusion survives **every** further extension of degree prime to three, since at an offending place at least one local degree is prime to three and restriction is injective on the failure of the Kummer condition. One may therefore fix old balls at the endpoint on which pure z is excluded. Any adjusted combination of z with a row or column character that survives all old conditions has nonzero triangle-field readings if those constant characters have independent restrictions jointly. Only the pure invisible direction needed to be excluded. In particular there is no need to solve either of the two Fermat curves.
