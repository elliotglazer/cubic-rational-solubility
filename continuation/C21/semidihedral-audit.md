# Audit of the semidihedral count and a dyadic local obstruction

Reference draft C17/semidihedral.tex with the earlier uniform construction in [the hyperplane paper](../C17/hyperplanes.tex). The parity argument with its stated local condition checks out. The dyadic condition is substantive. The example below gives an actual smooth section for which the exceptional local contribution has odd dimension in the selected eigenspace. It does not disprove a stronger global rank bound.

## 1. The two parity arguments

The negative eigenspace B for $a=t^4$ on the three-adic completion of the Mordell–Weil group is torsion-free because a acts trivially on three-torsion. Its rank under the two small-dimension assumptions is four, entirely from the geometric root space. Over $\mathbf Q_3$ the other summands have action through sign. Thus $B^J=0$, and $B/(g-1)B$ has order nine by the two cyclotomic factors. The normalizer action on cyclic cohomology is a genuine action, so $bu=au b$ for $u=t^2$ interchanges the two b eigenspaces on the negative part. This proves the order-three assertion on their selected intersection. No saturation or globally chosen integral splitting of the Mordell–Weil lattice is needed.

On $T^-=\Sha(E/L)[3^\infty]^-$ the divisible part vanishes since the involution acts trivially on its rational Tate module. The finite group left has perfect alternating pairing. Both $u$ and $g-g^{-1}$ are skew adjoint. They commute and each anticommutes with b. Therefore $u(g-g^{-1})$ preserves the starred summand and is self-adjoint there. The pairing against this operator is alternating by odd order. Its kernel is exactly the starred part of the J invariants because $g-g^{-1}=g(1-g)$. This gives the square value of the order of that part with no assumption on the exponents of T.

I checked the [generalized Cassels–Tate dual exact sequence, Main Theorem](https://arxiv.org/pdf/math/0608587#page=2) directly. Its kernel term in the dual of localization is the inverse limit of Selmer groups, including for completions and without finiteness. In the negative summand this vanishes because the three-adic completion of $E(K)$ is zero there and the three-primary Sha part is finite there. Exact projection by the two commuting involutions is valid throughout. Thus the preimage $Y^*$ has square order times three by inflation–restriction, but square order by localization if the local summand has square order.

For the local calculation, when an orbit has stabilizer omitting a its size is divisible by eight, and the negative part has half the orbit dimension. If the stabilizer contains a and has order at most four, its index is divisible by four. For order eight the stabilizer contains a square root of a, giving an even-dimensional negative part locally, before induction of index two. For full stabilizer and nontrivial J, the local group contains $R=J\rtimes P$. At residue characteristic greater than three the commutator/centralizer argument in C17 excludes this subgroup of a tame quotient. At two or three negative j-valuation gives the injection into $H^2(J,\mathbf Z)$ after at most quadratic extension, hence dimension at most one and no negative part. The order bound at each step is on the whole negative orbit, whose b eigenspaces are interchanged by u.

For the uniform hyperplane construction of hp1d, the same local tangent choices can be imposed at both two and three. In each desired open choose P off lines and Hessian. Its tangent section is nodal, and the nearby smooth planes through P have arbitrarily negative j-valuation because the j-function has a pole at that nodal section. Moving to small balls preserves smoothness, a point in the original open and negative j-valuation. For the earlier Brauer-class construction, the same tangent sections have constant evaluations after every completion of the cyclic fixed field by the normalization argument, including the node by degree-two transfer. Compactness then preserves constancy. All congruences and the two split primes for large torsion image may be imposed at mutually disjoint places. No new local conflict was found.

## 2. A genuine exceptional local contribution at two

Consider over $\mathbf Q_2$
$$
    X:\quad Y^2 Z-X^3+XZ^2+2W^3=0,\qquad
    E:\quad W=0,\quad y^2=x^3-x.
$$
The surface and section are smooth. Put $B=\mathbf Q_2(E[3])$. The three-division polynomial has roots with $x^2=1\pm 2/\sqrt3$. Their field is
$$
     B_x=\mathbf Q_2(\sqrt3,\sqrt{-3},\sqrt{1+2/\sqrt3})
$$
of degree eight. The first two square roots are independent. For the last, over $B_0=\mathbf Q_2(\sqrt{-3})$ an equality
$1+2/\sqrt3=(a+b\sqrt3)^2$
would give $a^2=(3\pm\sqrt{-3})/6$; the right hand side has norm $1/3$ to $\mathbf Q_2$, a nonsquare. The field of x-coordinates gives the projective representation. Its order eight is a Sylow two-group in $\mathrm{PGL}_2(\mathbf F_3)\cong S_4$. It contains order-four elements. Every element of order four in $\mathrm{GL}_2(\mathbf F_3)$ squares to $-I$, so the projective action cannot lift isomorphically. Therefore the full image has order sixteen, a semidihedral Sylow subgroup P. For example the group on $\mathbf F_9$ generated by multiplication by a primitive element and by Frobenius has presentation $t^8=b^2=1,\ btb=t^3$.

The inertia of B is exactly the quaternion subgroup of order eight. It is contained in the determinant kernel by the Weil pairing and the unramified cyclotomic extension. The cyclic residue quotient of P has order at most two by its abelianization. This also shows the residue field of B is $\mathbf F_4$.

The line field is exactly $L_2=B(\sqrt[3]2)$. At any finite flex $(x,y)$ substitute its nonvertical tangent into $Y^2-X^3+X$. The result is $-(X-x)^3$, by the triple contact and the leading coefficient. At the flex at infinity the tangent $Z=0$ similarly gives $-X^3$. The resulting three lines over each of the nine flexes give all 27 lines. Conversely the lines recover their intersections with $W=0$, and the lines at infinity supply the cube root. Thus the cubic step is totally ramified by $v_B(2)=8$, and
$$
        \Gal(L_2/\mathbf Q_2)=C_3\rtimes P,
$$
with P acting by determinant. The order-three subgroup J acts through the deck automorphism. Its invariant geometric Picard space is the pullback of the rational Picard space of the quotient plane, by pushforward followed by pullback, so it has no invariant vector in V.

The direct enumeration in [semidihedral_check.py](semidihedral_check.py) gives $|N_W(J)|=1296$, and 80 order-three elements with root trace $-3$. Since $2|W|/1296=80$, all such J are conjugate. The semidihedral group is a Sylow two-subgroup of this normalizer. Hence the actual group is conjugate to R in C17. We also obtain $|N_W(R)|=48$. In a full W extension realizing this local decomposition group the number of P-fixed places of K with nontrivial local J over two is therefore exactly one: the counted places are in bijection with the R-fixed cosets in $W/R$, numbering $|N_W(R)|/|R|$.

Finally $E(L_2)[3^\infty]=E[3]$. If rational nine-torsion of exact order nine occurred, the image under multiplication by three of $E[9](L_2)$ would be a nonzero invariant subspace of the irreducible $E[3]$. Hence all nine-torsion would be rational, contrary to the absence of $\mu_9$ in a field of residue cardinality four. The quotient of $E(L_2)$ by its finite three-primary part is uniquely three-divisible, using the formal group of residue characteristic two. Thus
$$
             H^1(J,E(L_2))=\operatorname{Hom}(J,E[3]).
$$
The central involution a acts as $-I$ on $E[3]$ and trivially on J. Consequently the local negative space has dimension two. Its selected b eigenspace has dimension one since u interchanges the two eigenspaces. Other P-orbits over two have even starred dimension by the general argument. The dyadic term is odd.

The example can also be imposed on a globally full W surface by a sufficiently close dyadic perturbation and Hilbert irreducibility with approximation in the full coefficient space. The simultaneous finite étale line and torsion representations remain conjugate locally, and their diagonal relation on $E[3]$ remains the same. One may separately impose negative j-valuation at three, for example by perturbing any embedded nodal-plane family with a smooth ambient surface. Thus the exceptional local term is relevant even with unrestricted global monodromy. An argument dropping the local assumption would need further input.
