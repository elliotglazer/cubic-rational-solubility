# A sharp six-prime theorem for finite descent on every smooth cubic surface

This is the final form of the support result for the **transferred first class**. The earlier notes [six-primes.md](six-primes.md), [eckardt-descent.md](eckardt-descent.md) and [swap.md](swap.md) give the supporting arguments. This note removes the extra primes in the two exceptional Eckardt configurations. Its proof is independent of Tate–Shafarevich finiteness for abelian varieties.

**Theorem.** Let $X/k$ be a smooth locally soluble cubic surface over a number field, $U_X$ the complement of the 27 lines, and $\tau\in H^1(U_X,D)$ the unit Kummer class of [line-brauer.md](line-brauer.md), §2. Here $D=V\otimes\mu_3$ has order $3^6$. A change of origin translates $\tau$ by a constant. Fix any finite Galois extension of $k$ of degree prime to three. For a sufficiently large finite set $S$ as in the earlier notes, prescribe $Y_v\in U_X(k_v)$ for $v\in S$. The following are equivalent.

* These points, completed arbitrarily outside $S$, have zero Brauer–Manin sums for the three-primary classes on $X$.
* There is a single $b\in H^1(k,D)$ with $b_v=\tau(Y_v)$ at the prescribed places and actual $Y_v\in U_X(k_v)$ giving the same equality at every other place. Outside $S$ its only nonzero residues occur at six distinct new primes, each the column $r_{L_i}$ of a Frobenius-fixed line. The six labels form a basis.

All six primes may be required to split in the specified prime-to-three extension and in $k(\mu_3)$. Their line Frobenius elements have order one or three, and at least two can be taken trivial on all lines. At each of the six primes the local point may reduce to a general point of the indicated line with transverse valuation one. The lower bound of [six-primes.md](six-primes.md), §6, shows that six cannot be improved uniformly for prescribed old data with one line per new prime. Without prescribed old classes, the nonemptiness assertion is equivalent to nonemptiness of the full Brauer–Manin set by the tangent residual-point argument of [eckardt-descent.md](eckardt-descent.md), §6.

This does not give a global point on the twisted finite cover, a single geometric direction over the base, or a higher Selmer lift. The finite étale group and the bound on the number of new primes do not impose a bound on their sizes.

## 1. What needs proving

Use $P=\mathbb Z^{\mathcal L}$, $A=\operatorname{Pic}(\bar X)$, $H=-K_X$, $R=H^\perp$, $s:P\to A$, $N=\ker s$, $i:R\to P$ and a multiplicative Galois-equivariant choice $u_n$ of units with divisor $n\in N$, as in [absolute.md](absolute.md). The columns are the images of the lines in $V=A/(3A+\mathbb ZH)$. For each line $L$, let $E_L\subset V^\vee$ be the span of $M-N'$ over Eckardt triples $L,M,N'$, evaluated by intersections. In particular $E_L$ kills $r_L$.

By [eckardt-descent.md](eckardt-descent.md), the geometric space of alternating forms
$$
          \mathcal A=\{\Omega:\Omega(r_L,-)\in E_L\text{ for every }L\}
$$
has dimension zero except with nine or eighteen geometric Eckardt points, when the dimensions are one and three. Arithmetic forms satisfy $\Omega(gx,gy)=\chi(g)\Omega(x,y)$, giving $\mathcal A_k$. For such a form the residue of $\tfrac12\Omega(\tau\cup\tau)$ along a line is constant and equals the specialization of $\tau$ against the row $\Omega(r_L,-)$, interpreted on $D$ with the first scalar slot untwisted. Thus the 27 residues constitute a class
$$
             c(\Omega)\in H^1(k,P/3)
$$
by Shapiro.

There are two tasks. We show $c(\Omega)$ belongs to the image of $H^1(k,V^\vee)$ under the evaluation map, so that the six initial linear readings suffice also for the alternating tests. We also remove the seventh redundant column from the signed-invariance argument in [swap.md](swap.md). Together these give the theorem.

## 2. The cyclic deck automorphisms

First work geometrically. Each reflection-closed nine-point configuration has the following realization on its actual surface. In the Fermat graph labelling of [strict_check.py](strict_check.py), the representative is the set of nine triples obtained by cycling the phase of coordinate zero on each line. This follows by the single orbit of nine-point sets checked in [eckardt_circuit.py](eckardt_circuit.py). The three other coordinates are denoted $1,2,3$. The Eckardt reflections in this configuration are the transpositions of any two of those three coordinates with inverse phase multipliers, as is seen on the Fermat model from the corresponding centres $x_i=-\zeta^b x_j$. The permutation on lines is intrinsic to each triple, so the same products act on every surface carrying the configuration.

In particular these reflections generate the order-three permutation acting by a phase on coordinate zero in the labelling. Indeed a phased transposition followed by the plain one scales its pair by opposite phases. Combining the phases $(-1,1,0)$ and $(0,1,-1)$ on coordinates $1,2,3$ gives $(-1,-1,-1)$ modulo three, equivalent projectively to a phase on coordinate zero. The corresponding product of the actual reflections is therefore a projective automorphism $\sigma$ of $X$. The action on the lines is faithful: an automorphism fixing them individually descends under a sixer contraction to one fixing six points of the plane in general position, and is the identity on a dense open. Thus $\sigma$ has order three. It cycles every triple of the nine-point set and fixes its nine centres, with no invariant surface line.

An order-three projectivity with those properties must have eigenspaces of dimensions three and one. In any other nontrivial partition its projective fixed space consists of at most two projective lines, or a line and at most two isolated points, meeting $X$ in at most six points since no fixed line is contained. Hence $\sigma$ has a fixed plane and a centre. In coordinates it acts by $(x,w)\mapsto(x,\zeta w)$. The restriction of $F$ to the plane is nonzero, so the lift preserves $F$ and
$$
                      F=f(x)+c w^3,\qquad c\ne0 .
$$
The centre is off $X$, and $f=0$ is a smooth plane cubic by smoothness of $X$. Its flexes are precisely the nine centres of the indicated line triples. In particular each $L$ belongs to the triple $L,\sigma L,\sigma^2 L$.

The cyclic subgroup is intrinsic to the nine-point set. A permutation preserving each of its nine triples and rotating them is determined by its permutation on a single triple, since two disjoint tritangent triples are linked by a perfect matching of meeting lines. This matching follows from the hyperplane intersection of each line with the other triple. Thus the subgroup of order three just constructed is unique. Over a field containing $\mu_3$ and fixing that nine-set, the centre and fixed plane descend and the generator with specified eigenvalue ratio $\zeta$ is itself defined.

The form
$$
                  \Omega_\sigma(r_L,r_M)=(\sigma L-\sigma^2 L)\cdot M
                              \pmod3
$$
is well defined on $V$, alternating by the adjoint identity for $\sigma$, and belongs to $\mathcal A$. It is nonzero on a triple. With nine points this gives the entire space. In the eighteen-point configuration there are exactly four nine-point subsets of the indicated kind. In the Fermat labelling they correspond to the four coordinate phases. The four forms span dimension three, with any three independent, checked also in [joint_six.py](joint_six.py). This calculation does not depend on the direction chosen for a generator since inversion just negates the form.

Pass if necessary to an extension $K/k$ of degree prime to three containing $\mu_3$ and reducing the permutation action on those four subsets to a three-group. For the nine-point case adjoining $\mu_3$ suffices. For eighteen points the action either fixes all four or fixes one and cycles the other three. The generators above are permuted without signs by the eigenvalue convention. In the latter case the three cycled forms are a basis and the invariant line is spanned by the fourth form. Thus every arithmetic $\Omega$ over the original field becomes a linear combination over $\mathbb F_3$ of forms from **individually defined** cyclic deck automorphisms over $K$.

## 3. The residues of one deck form

Work over such $K$, with $\sigma:(x,w)\mapsto(x,\zeta w)$. For each flex $p$ choose its tangent form $\ell_p(x)$ over its field of definition, compatibly on conjugates. On $\ell_p=0$ write $L$ as $w=\alpha_L(x)$ with $\alpha_L$ linear there. Put $\alpha_{\sigma L}=\zeta\alpha_L$. Choose the basis volume of each line by
$$
       \det(a_1,a_2,-,-)=\ell_p\wedge(w-\alpha_L).
$$
The linear extension of $\alpha_L$ off $\ell_p=0$ does not affect this formula. The conic-pencil quintic $d_L$ of [bracket-lift.md](bracket-lift.md), §1, is independent of the remaining determinant-one basis choice. These quintics are Galois equivariant and $d_{\sigma L}(\sigma Y)=d_L(Y)$. Indeed the normalized exterior volume is taken to the next one under $\sigma$, since the ambient determinant $\zeta$ cancels the inverse scaling on the $w$-coordinate.

Write $L_b=\sigma^b L$ and $\alpha=\alpha_L$. The restriction to $L$ after cancelling the common tritangent factor is
$$
              \left.\frac{d_{\sigma L}}{d_{\sigma^2 L}}\right|_L
                               =\zeta^2 .
$$
Here are details of the constant. Choose an extension of $\alpha$ and write
$$
             F=c(w^3-\alpha^3)+\ell_p B(x)
$$
with $B(p)\ne0$ by smoothness of the plane cubic. To first order in $\ell_p(Y)$ the quintic $d_{L_b}(Y)$ is
$$
 C_p\,\zeta^{2b}\ell_p(Y)
                        (w(Y)-\zeta^b\alpha(Y))^4\bmod\ell_p(Y)^2 ,
$$
where $C_p\ne0$ is independent of $b$. Indeed take the first basis vector at $p$ and the second with projected $\alpha$-value one and $w$-value $\zeta^b$. The scaling to the prescribed exterior volume is independent of $b$, by comparing the coefficient involving the $w$-covector. At $\ell_p(Y)=0$ the ternary conic has zero row in the first direction. Its remaining binary part, with variables $v,s$, is
$$
       c\,m\big(3z^2+3s m z+s^2m^2\big),\qquad
       m=w(Y)-\zeta^b\alpha(Y),\quad z=\zeta^b v+s\zeta^b\alpha(Y).
$$
Its determinant is $3c^2\zeta^{2b}m^4/4$. The varying first diagonal entry is $\ell_p(Y) B(p)$, giving the formula by expansion. The restriction ratio is therefore
$\zeta^{-2}((1-\zeta)/(1-\zeta^2))^4=\zeta^2$.

For $m=\sum_L m_L[L]\in P$ put $d_m=\prod_L d_L^{m_L}$, and use $\delta=\sigma-\sigma^2$ additively on lattices. Set
$$
 n(m)=i(s(\delta m))+6\delta m\in N,\qquad
 C(m)=\zeta^{\,2\sum m_L}\frac{u_{n(m)}}{d_{\delta m}}.
$$
The two functions in the ratio have the same divisor by the five-plane formula for $d_L$. Thus $C:P\to\bar k^\times$ is a multiplicative, $G_K$-equivariant homomorphism into constants. Its character at $[L]$ is **exactly** the desired residue of the deck form along $L$: the row is $\sigma L-\sigma^2 L$ and its unit evaluation is $u_{n([L])}$, whose restriction to $L$ equals $C([L])$ by the preceding ratio.

## 4. The entire residue tuple comes from a linear character

Let $P_H=s^{-1}(\mathbb ZH)$. We prove that $C|_{P_H}$ has a Galois-equivariant multiplicative cube root. For $m\in P_H$ write $s m=aH$ so $\sum m_L=3a$. Choose a $\sigma$-invariant hyperplane form $l$ defined over $K$, with section $H_l$. Let $v_m$ be any geometric function with divisor $m-aH_l$, viewing the permutation vector as a line divisor. Since the divisor of $d_m$ is $6m+a\sum_L L$, one has
$$
             d_m=\text{constant}\cdot r^a l^{6a} v_m^6
$$
as rational sections, where $r$ is the ninth-degree resultant of [conductor.md](conductor.md). The latter is invariant under $\sigma$ since its frame determinant occurs to the sixth power and $F$ is invariant. Thus $d_{\delta m}=((\sigma v_m)/(\sigma^2v_m))^6$ in the usual action on functions. Also $\delta m\in N$ and $n(m)=6\delta m$. Consequently a cube root is
$$
        \gamma(m)=
        \left(\frac{u_{\delta m}}{(\sigma v_m)/(\sigma^2 v_m)}\right)^2 .
$$
Both factors inside the quotient have divisor $\delta m$. The quotient is constant and independent of the arbitrary scalar in $v_m$. This proves equivariance and multiplicativity of $\gamma$.

Since $P/P_H=A/\mathbb ZH$ is free, extend $\gamma$ to a multiplicative cube root $\alpha$ of $C$ on $P$, without an equivariance requirement. Its Galois coboundary now lies in
$$
          Z^1(K,\operatorname{Hom}(A/\mathbb ZH,\mu_3))
                   = Z^1(K,V^\vee)
$$
using the chosen root of unity. Evaluation of this coboundary on each $[L]$ on its stabilizer gives the Kummer character of $C([L])$. This proves $c(\Omega_\sigma)$ lies in the image of the linear residue map. Section 2 and additivity prove it over $K$ for any arithmetic $\Omega$ from $k$. Restriction followed by transfer, of degree prime to three, proves the same statement over $k$.

Choose a linear correcting class $y_\Omega\in H^1(k,V^\vee)$ for each basis form and include its ramification in the original exclusions. Thus every residue reading of an alternating test is already the reading of a linear class. The difference between the two Brauer tests extends across the lines and is annihilated by the prescribed three-primary Brauer sums. Therefore the reference-prime construction of [swap.md](swap.md), §1, needs **no additional positions** beyond the six linear ones.

## 5. Six labels also force signed invariance

The only remaining use of seven labels in [swap.md](swap.md) was to infer signed invariance of an annihilating alternating form from the off-diagonal double-coset conditions. The strengthened finite verification [joint_six.py](joint_six.py) chooses six labels simultaneously satisfying the three conditions of §1 of that note, with the following additional property in the nine- and eighteen-point cases:
$$
 \text{For every geometric line }L,\quad
   0\ne z\in E_L\ \Longrightarrow\
        \#\{i:z(r_{L_i})\ne0\}\ge2 .
$$
The check is on every line, including those outside the chosen basis. Each row space has dimension at most two, so its projective points are the two basis rows and their sum and difference when the dimension is two. All 3,756 invariant subgroup-configuration pairs pass the tests. The script also verifies the four nine-point subsets and the independence assertion of §2. The counts by Eckardt number $0,1,2,3,4,6,9,10,18$ are $50,162,297,546,945,948,242,351,215$.

Indeed let $\Omega\in\mathcal A$ arise from an edge annihilator in [swap.md](swap.md), §4. For each $g\in\Gamma$ put
$$
                 B_g(x,y)=\Omega(gx,gy)-\chi(g)\Omega(x,y).
$$
This again belongs to the geometric row space $\mathcal A$. The off-diagonal equations give $B_g(g^{-1}r_{L_i},r_{L_j})=0$ when $i\ne j$. For fixed $j$, the row $x\mapsto B_g(g^{-1}x,r_{L_j})$ belongs to $E_{gL_j}$, by the equivariance of the row family. It is zero on at least five of the six labels. Hence it vanishes by the additional property, and the basis property gives $B_g=0$. When $\mathcal A=0$ no extra check is needed. This proves the required signed invariance.

Apply [swap.md](swap.md), §§2–4, with these six labels and the reference readings supplied by §4 above. The six selected primes replace the references, the off-diagonal choices annihilate all remaining local defects, and the local companion realizations and unramified realizations give the required points at every place. The six-line lower bound and converse were proved in [six-primes.md](six-primes.md), §§4 and 6. This completes the result.
