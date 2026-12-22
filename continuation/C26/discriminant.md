# The compact discriminant and the absolute normalization

Write $G_u$ for the exact cubic in C10/compact.py. Use the positive deck scalar $\zeta$ on the majority axes as in paper/prymparity.tex, and write $Y_t$ in the convention $G_u=t z^3$. For a cubic form $G$ in four variables set
$$
                    D(G)=3^{-32}\operatorname{Res}(\partial_i G),
$$
with resultant of the four coordinate squares equal to one. This normalization gives $D(x_1^3+\cdots+x_4^3)=1$.

**Discriminant identity.** One has
$$
 D(G_u)=6^{24}u^{14}(1-3u^3)^{24}
                  (1-4u^3)^{19}(1+3u^2-4u^3)^{14}.
$$
Consequently this model is smooth at every finite rational $u\ne0,1$, and singular at those two values. The remaining quadratic factor of $1+3u^2-4u^3=(1-u)(4u^2+u+1)$ has negative discriminant.

**Verification.** Use `python3 -B resdisc.py`. This gives exact equalities for $u=-1,\ldots,-201$ by the Macaulay formula, also used in notes/fano-grid-characters §2. For the 56 quintic monomials $M$ use the row of coefficients of $(M/X_i^2)\partial_i G$ for the least index $i$ with $X_i^2\mid M$. Divide this determinant by the principal minor indexed by the monomials with at least two eligible indices, and divide by $3^{32}$. A fixed upper triangular coordinate change of determinant one avoids vanishing minors. Both determinants are computed by exact fraction-free elimination after clearing the one common denominator of the cubic coefficients. The degree bound is 200. Indeed the resultant in the coefficients of $G$ is homogeneous of degree 32 and transforms under a four-variable coordinate change by the 24th power of its determinant. Hence every coefficient monomial has weight 24 in each variable by diagonal scaling. In the original compact form the coefficient of $X^iY^j R^k W^l$ has parameter degree at most $1+i+3j+3l$, giving $32+24(1+3+3)=200$. The proposed product has degree 185.

## Absolute scalar

Assume the arithmetic and deck identification of the level-nine model used by C10 and notes/h3-descent. For $q=(1-3u^3)^{-1}$ the initial scalar normalization giving majority parameters $q^{-1},qP,q/P$ and the mixed involution of cmaxesell is
$$
         [\nu]=[(qD(G_u))^{-1}]
          =\left[\frac{u(1-3u^3)(1+3u^2-4u^3)}{1-4u^3}\right].
$$
Thus $T$ in C26/rm.md corresponds to the literal equation $G_u=\nu T z^3$. For a rescaling of the form by $c$, multiply $\nu$ by $c$. Rational coordinate changes in the four variables do not change its cube class.

Here are details fixing the arithmetic constant and sign of the determinant approach in notes/fano-grid-characters §2. Over the cyclotomic field let $d(G)$ be the exponent character of the determinant of the Eisenstein three-adic Tate representation of the Fano Albanese of $G=z^3$, reduced modulo three with the factor of order two removed. We identify $\zeta^{c_a}$ with $[a]$, where $g(\sqrt[3]a)=\zeta^{c_a(g)}\sqrt[3]a$. In the family of all smooth cubic forms, $d$ comes from a Kummer class on the open complement of the discriminant, since the smooth family has its first cohomology local system and its deck action there. Equivalently one uses the Tate modules of the duals of the connected Picard varieties of the smooth Fano surfaces. The open is factorial with trivial Picard group. Its units are constants times powers of the irreducible discriminant, by the incidence variety of forms with a marked singular point. The discriminant is reduced at a generic ordinary node (the moving critical point is smooth and its critical value gives a transverse parameter). In particular $d$ is a constant plus a multiple of $[D]$.

At the Fermat form the constant vanishes. Indeed after negating the last coordinate the threefold is the sum of five cubes. The hyperplane $x_1+x_2=0$ cuts a cone over the Fermat plane cubic. Its ruling lines give a nonconstant curve on the Fano surface and hence a nonzero map on Albanese varieties by the Fano Albanese embedding used in paper/fano.tex. The Fermat cubic is isogenous to $E_*:y^2+y=x^3$ by the nonconstant map $(s,t)\mapsto(-st,-s^3)$ on $s^3+t^3=1$, with any necessary translation of origins. The images of this elliptic curve under the diagonal and permutation automorphisms span the Albanese. Indeed on the tangent representation, up to the determinant scalar and duality, the action is the monomial action on the five variables by the degree-one residue description of the cubic threefold, as used in notes/fano-binary-pencil. This is irreducible since the diagonal automorphisms have distinct weight lines permuted transitively. These automorphisms and the ruling are defined over the cyclotomic field, so the Albanese is isogenous there to $E_*^5$. On the rational Tate space of this product, the Galois action on the two CM constituents is by $\rho_3,\bar\rho_3$, both congruent to one modulo three since $E_*[3]$ is rational. The deck commutes with the simultaneous CM scalars (all endomorphisms of the product are matrices over the CM field), so the same congruence holds for the determinant on a deck eigenspace. The determinant is independent of the integral lattice. This proves the constant assertion.

Identifying $G=t z^3$ with $G=z^3$ by $z\mapsto\sqrt[3]t z$ multiplies the transported Galois action by the deck scalar $\zeta^{-c_t}$. On the rank-five determinant the exponent change is therefore $-5[t]=[t]$. Thus $d(cG)-d(G)=-[c]$, which agrees with $[D(cG)]-[D(G)]=32[c]=-[c]$. Hence $d(G)=[D(G)]$. On the normalized fivefold over $F=\mathbf Q(\zeta,D)$, the mixed determinant is the cyclotomic multiplier by cmaxesell, trivial modulo three. On the three pure axes of notes/h3-descent the parameter $a$ has action $\rho_3\zeta^{-c_a}$; their determinant therefore gives $-[q]$. Equating $[D(G)]+[\nu]=-[q]$ proves the formula over $F$, then over the rationals by coprime degree. The Kummer normalization has a rational representative by the semilinearity argument of C26/rm.md.

As a check, `python3 -B tangentsign.py` computes norms of the two local tangent scalars at three at one point on each of the eight explicit examples in result.md with $v_3(u)>0$. The predicted product class $[\nu]^2$ agrees in every case, including after changing the primitive model. The test uses the Hessian binary quadratic on the tangent space to precision 100 and forms the two-value product by quadratic algebra. It provides a sign check independent of the determinant proof in the local cases where $q$ is a cube.
