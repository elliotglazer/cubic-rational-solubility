# C12. Splitting field and all pairwise cube conditions for a moving two-output family

This strengthens the two-output version of [fixed.md](fixed.md) §3. The field of the marked roots will be elementary over $K$. A second specified field makes every pairwise ratio needed in a local evaluation a cube. Its elementary characters can be listed exactly. The construction is for **full rotations** and both exchange signs. All the field data before the final moving step may be used to choose defect primes before doing that step.

## 1. Seed and preliminary fields

Write $K=k(\zeta)$, $j^2=-3$, $\zeta=(-1+j)/2$, with a bar for conjugation. Start with a seed of [support.md](support.md), possibly followed by a [moving specialization](../C25/moving.md) preserving the specified local data. Use the notation (3), (4) of [result.md](result.md), renaming the chart constant $B_{\rm par}$ to distinguish it from the mixed derivative matrix. The three outputs in $K^\times$ are
$$
 (f_1,f_2,f_3)=
 \begin{cases}
 (F,G,H) &\epsilon=+1,\\
 (D_1,\bar D_1,L) &\epsilon=-1,\quad D_1=U+\bar V,\ L=N(U)-N(V).
 \end{cases}
$$
Use the elementary field $C/K$ defined by a finite conjugation-stable space of cube classes fixed before the seed. Include $b_0,\psi,\gamma$, all fixed first derivatives, the chart constants $A,B_{\rm par},2j,\zeta,1-\zeta$ and their conjugates. We may also use a Galois field $F_0/k$ containing $C$, fixed before the seed, with $\operatorname{Gal}(F_0/K)$ of exponent three. “Fixed before the seed” allows base change of all these fields to the seed field. For example this includes the **untwisted** mixed representation through $\lambda^3$. Indeed it is trivial modulo $\lambda$ on $G_K$ and $(1+\lambda N)^3=1\bmod\lambda^3$ since $3$ has valuation two. One can include all elementary characters of $F_0/K$ in $C$. Do not at this stage include moving $f_i$, the seed scalar, or the seed common elliptic label.

Require the following good auxiliary places for the seed, split completely in the fixed fields. At three places over $K$, the valuations of $(f_1,f_2,f_3)$ modulo three are respectively the three unit vectors. At a fourth place they are $(1,1,1)$. Take the last place with all rotations trivial. This list is possible by finite local prescriptions on the seed. Here are details. Work at distinct large places split in the fixed data, in the split quadratic algebra. At a specified component the four entries $U,\bar U,V,\bar V$ can be prescribed independently on open subsets of nonzero cubes since the chart constants are cubes. For the first chart the equations for vanishing are respectively $U=\bar U,\ V=\bar V,\ V\bar U=\bar V U$. Each has many smooth points with the other two excluded, for example by choosing the two ratios of entries among cubes. At the common point with all entries one, prescribe distinct nonzero first-order differences for the two pairs. For the second chart use $U=-\bar V,\ \bar U=-V,\ U\bar U=V\bar V$. The same argument works with the ratios $U/(-\bar V),\bar U/(-V)$, whose product equals one on the third divisor. At their common value one use nonzero first-order increments with nonzero sum. The cube map is étale at these units. Take $l$ a unit in (4). The resulting values are realized by making the initial affine origin close to these choices and all the local polynomial roots close to that origin as in [support.md](support.md) §4, or by retaining the split local branches in subsequent steps. In particular the common-output probe is permitted even though the three divisors intersect. It belongs to the prescribed local set where no simple-root condition is imposed.

## 2. The two angular generators

Scale both $q,s$ by $w=1+(\delta+j)z$, with generic $\delta\in k$. Then $U,V$ are multiplied by $w^3$, and $f_3$ by $N(w)^3$. The six simple distinct roots $a_i$ of the two moving outputs are determined by $w/\bar w=\rho$, with
$$
 \rho\in\{\zeta^h\beta_1,\zeta^h\beta_2:0\le h<3\},\quad
 \beta_1^3=R_1,\quad\beta_2^3=R_2,\qquad
 (R_1,R_2)=
 \begin{cases}
 (\bar U/U,\bar V/V)&\epsilon=+1,\\
 (-\bar V/U,-\bar U/V)&\epsilon=-1.
 \end{cases}
$$
Nonvanishing of the outputs rules out $\rho=1$ and coincident angular orbits. No root is zero or infinite for generic $\delta$, and
$$
                         a_i^{-1}=j\frac{1+\rho_i}{\rho_i-1}-\delta .
$$
The classes of $R_1,R_2$ are fixed before the seed, since the moving $q,s$ contribute only cubes. They are independent by the full rotation hypothesis and the two nonzero slopes in [C25/moving.md](../C25/moving.md) (31). Use **these exact elements** as the first two radicands of a basis for $C$. Their conjugates are exactly their inverses in the positive chart and each other's inverses in the negative chart. Take a conjugation-stable complement and complete to a basis with representatives fixed or inverted by conjugation. Such representatives are obtained by inverse norm or inverse conjugate quotient, since two is invertible modulo three. Write $C=K(\beta_1,\ldots,\beta_m)$ with these radicands $\beta_i^3$ in $K^\times$.

## 3. The larger field and its additive quotient

Put $\sigma_1=\beta_1,\sigma_2=\beta_2,\sigma_3=\beta_2/\beta_1$, and set
$$
 C^+= C\left(\sqrt[3]{\beta_i},\
              \sqrt[3]{\zeta^h\sigma_\ell-1}:
               1\le i\le m,\ 1\le\ell\le3,\ 0\le h<3\right).
                                                               \tag{51}
$$
This is Galois over $k$. In fact $\zeta$ is a cube in $C$, and for any nonzero $x\ne1$, $[x^{-1}-1]=[x-1]-[x]$. Conjugation permutes or inverts the angular orbits up to powers of $\zeta$, preserving the combined span of the indicated radicands. The same applies to the remaining generators.

Let $\mathcal A(L)\subset H^1(K,\mathbf F_3)$ denote the characters factoring through a Galois extension $L/K$. With the identification by $\zeta$ one has
$$
 \boxed{\quad\mathcal A(F_0 C^+)=\mathcal A(F_0)
                         +\langle [f_1],[f_2],[f_3]\rangle.\quad} \tag{52}
$$
In particular this holds with $F_0=C$.

First let $U_{\rm rad}$ be the span of $[\beta_i]$ over $F_0$. Choose $s_i^3=\beta_i$ and a primitive ninth root $\zeta_9$ with $\zeta_9^3=\zeta$ in $C$. For $g\in G_K$, write $g(s_i)=\zeta_9^{d_i(g)}s_i$. Since the ninth cyclotomic character $\chi_9(g)$ is one modulo three,
$$
 1+\chi_9(g)+\chi_9(g)^2=3\bmod9,\qquad
                        g^3(s_i)=\zeta^{d_i(g)}s_i .
$$
The tuples $d_i(g)\bmod3$ run over all of $\mathbf F_3^m$ by independence of the Kummer generators of $C$. All $g^3$ fix $F_0$ by the exponent hypothesis. Thus $U_{\rm rad}$ has dimension $m$ and contains **no** nonzero restriction of a $K$-class, since such a character vanishes on all $g^3$.

The other nine generators in (51) form three orbits under $H_0=\operatorname{Gal}(F_0/K)$. The three products over each orbit are
$$
 N_\ell=\sigma_\ell^3-1,\qquad
 (N_1,N_2,N_3)=
 \begin{cases}
 (-2j F/U,-2j G/V,-2j H/(V\bar U))&\epsilon=+1,\\
 (-D_1/U,-\bar D_1/V,L/(V\bar V))&\epsilon=-1 .
 \end{cases}
$$
Their classes over $F_0$ equal those of the three outputs. These are independent by the separate unit-vector probes of §1, so remain independent modulo $U_{\rm rad}$. Now map the abstract direct sum of three transitive permutation modules on three letters into $F_0^\times/F_0^{\times3}$ modulo $U_{\rm rad}$ by these generators. Every nonzero kernel would contain a nonzero invariant under the finite three-group $H_0$, by counting orbits on its elements. The invariant vectors of the abstract sum are precisely the three orbit sums and their combinations. This proves injectivity. The resulting space of radicands is a direct sum of these permutation modules and $U_{\rm rad}$, the latter $H_0$-trivial since $\zeta$ is a cube. A $K$-class killed in $F_0 C^+$ therefore restricts over $F_0$ to an invariant in this direct sum. Subtracting the corresponding $K$-classes $[N_\ell]$ leaves a restriction in $U_{\rm rad}$, which must vanish by the preceding paragraph. The reverse inclusion follows from the products, giving (52).

For a scalar coordinate in (52) which is unramified at the fourth probe, its three output coefficients must sum to zero. Their plane is spanned by $(1,1,1)$ and $(1,-1,0)$. These are exactly the coefficients of the seed scalar derivative $\tau$ and the common first label $c=-x_+-x_-$ up to nonzero units and fixed characters. Indeed (3), (4) give these coefficients and $x_+-x_-=b_0$ is fixed. At that probe $T$ has order zero or three and the mixed factor has good reduction after removing a cube. Thus every coordinate of a mixed first Selmer class or a projected local test is unramified there. For such coordinates the right side of (52) reduces to
$$
                         \mathcal A(F_0)+\langle c,\tau\rangle .   \tag{53}
$$
This only addresses classes in the indicated additive quotient. Extra fields adjoined for primitives require separate control.


## 4. A deformation with all individual cube markings

Let $G=\operatorname{Gal}(C/k)$, $n=|G|$, and take an integer $M>m$. Use a small parameter $d$ and the polynomials
$$
 \alpha(d)=\zeta+\sum_{\ell=1}^m d^{3\ell}\beta_\ell,\qquad
 \alpha_g=g\alpha(d),\qquad Q(u)=\prod_g(u-\alpha_g),\qquad
 P(u)=d^{3M}u\sum_g\frac{Q(u)}{(u-\alpha_g)g(2j)}.
$$
Here $g$ acts on coefficients. Both polynomials descend to $k[d]$. For $g\ne h$ the order of $\alpha_g-\alpha_h$ at $d=0$ is $0$ if $g,h$ differ on $\zeta$, and $3\ell$ otherwise, where $\ell$ is the first index at which they differ on $\beta_\ell$. There is such an index since the $\beta_\ell$ generate $C/K$.

At the generic parameter the degree of $P/Q$ is $n$. Indeed all $\alpha_g$ are distinct nonzero values and $P(\alpha_g)\ne0$, and $Q$ is monic of degree $n$. For each of the six $a_i$ of §2 mark roots of $P-a_i Q$ by
$$
   r_{i,g}=\alpha_g+d^{3M}v_{i,g}.
$$
The equation to use for the marked variable $v=v_{i,g}$ is
$$
 a_i=\frac{\alpha_g+d^{3M}v}{g(2j)v}
       +d^{3M}(\alpha_g+d^{3M}v)
          \sum_{h\ne g}
           \frac{1}{h(2j)(\alpha_g-\alpha_h+d^{3M}v)}.
$$
Cancel the powers of $d$ in the second term. It becomes regular and zero at $d=0$ around the simple root
$$
                   v_{i,g}(0)=\frac{g\zeta}{g(2j)a_i}.
$$
Use the same permutation descent as [fixed.md](fixed.md) §1, with $h(i,g)=(hi,hg)$, to obtain a curve étale over the $d$-line at this $k$-point. Equivalently mark $v_{i,1}$ as an element of the restriction of scalars from $C$ for each $i$, recovering $v_{i,g}=g(v_{g^{-1}i,1})$. At the generic point all $6n$ preimages are distinct by these expansions. All are finite and nonzero, with $P(0)=0,\ Q(0)\ne0$.

For two different labels $I=(i,g)$, $J=(i',h)$ consider
$$
              h_J(r_I)=1-r_{i,g}/r_{i',h}.
$$
Its order is $3l$, where $l=0$ for opposite actions on $\zeta$, $l$ is the first different generator index for distinct $g,h$ agreeing on $\zeta$, and $l=M$ for $g=h$. The leading values of $d^{-3l}h_J(r_I)$ in these three cases are respectively
$$
        1-g\zeta/h\zeta,\qquad
        (h\beta_l-g\beta_l)/h\zeta,\qquad
        (a_{i'}^{-1}-a_i^{-1})/g(2j).
$$
They are all cubes in $C^+$. For the first two use that $\zeta,1-\zeta$ are cubes in $C$, $\beta_l$ is a cube in $C^+$, and the two actions in the second case agree on $K$. In the third case use
$$
   \frac{a_{i'}^{-1}-a_i^{-1}}{2j}
       =\frac{\rho_i-\rho_{i'}}{(\rho_i-1)(\rho_{i'}-1)} .
$$
Each denominator factor is a cube by (51). The numerator is a product up to sign of an angular root and one of $1-\zeta^{\pm1}$ or $1-\zeta^h\beta_2/\beta_1$, also cubes by (51).

For each ordered pair adjoin a cube root of this **normalized** unit as a variable in the restriction of scalars from $C^+$. Its equation is étale at the specified $k$-point, since the initial value is a nonzero cube there in $C^+$. It is harmless to impose all equations independently, with no conjugation compatibility requested between their roots. Thus the simultaneous marked curve still has a smooth rational point over $d=0$. Apply [fixed.md](fixed.md) §2 to move into the open where $d\ne0$ and all the generic conditions above hold. The result is a field $k_*/k$ of arbitrarily large prime degree, split at every prescribed old place, disjoint from any already fixed finite Galois data including $C^+$, and a rational map $z=P(u)/Q(u)$ over $k_*$. It satisfies
$$
 \boxed{\quad k_*(r_I)=C k_*\text{ for every }I,\qquad
          1-r_I/r_J\in(C^+k_*)^{\times3}\text{ for all }I\ne J.\quad} \tag{54}
$$
The first assertion uses freeness of the index $g$ and distinctness of the roots. The second uses that the canceled powers were multiples of three. We can take all the marked points arbitrarily close to the original degeneration at each specified completion. In particular if a defect prime split in $C^+$ was selected before the deformation, all $r_I$ are units there and all pairwise ratios in (54) are local cubes. Some ratios may be nonunits. Their valuations are then multiples of three.

## 5. Consequence for local parameter choices

At any defect prime as just described fix one index $I$, choose $u$ sufficiently close to $r_I$, and write $h_J(u)=1-u/r_J$. Every $h_J(u)$ for $J\ne I$ remains a local cube by (54) and openness of the cube subgroup. The class of $h_I(u)$ is arbitrary, since any nonzero local class has representatives of arbitrarily high positive valuation. The scalar change is a nonzero power of this class, and the label change is the assigned slope times the scalar change. This holds at a split prime including both $K$-components with their respective signs. At other finite places choosing $u$ sufficiently close to zero preserves every old finite-precision condition.

At good unintended output primes one must still arrange splitting in $C^+$ if individual local cubes are required there. The common root field $C$ alone only implies splitting in $C$. The final polynomial interpolation step of the defect method addresses this additional requirement.
