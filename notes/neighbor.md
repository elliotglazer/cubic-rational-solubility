# Resolving the sixfold torsor by two cubic twists and a three-neighbor

Research draft. The argument below isolates a sufficient arithmetic lemma from the remaining geometric and simultaneous Selmer hypotheses. The latter need separate verification. Use $E,\epsilon,\chi,\lambda$ from prym-affine.md. Assume all relevant 3-primary Tate–Shafarevich groups are finite.

## 1. Markings and two lattices

Assume the Weyl action on the $E_6$ root lattice preserves an unordered $A_2^3$ marking. Work locally at 3, using $\mathcal O_d=\mathbf Z_3[\zeta_d]$ with $\lambda_d=\zeta_d-\zeta_d^2$ to describe the *internal* root lattice. Suppose the action consists of independent rotations by powers of $\zeta_d$, cyclic permutations of the three coordinates, and simultaneous negative conjugation on the three coordinates, with the latter sign change occuring exactly when $\chi=-1$. For full Weyl image this subgroup can be reached by base change of degree prime to three: take the graph of the indicated sign in the joint image of Weyl and cyclotomic actions. The simultaneous three reflections have determinant $-1$ and thus have the right sign also when $\chi$ factors through the unique quadratic quotient of the Weyl group. The index is prime to three since the independent rotations and cyclic permutations form a Sylow group of order 81. In the orthogonal marking the root and weight lattices are
$$
R=\mathcal O_d^3+\lambda_d^{-1}\mathbf Z_3\,{\bf 1},\qquad
\Lambda=\{x\in\lambda_d^{-1}\mathcal O_d^3:\textstyle\sum x_i\in\mathcal O_d\}.
$$
Indeed the trace Hermitian pairing on three copies of the Eisenstein integers gives $A_2^3$. Adjoining the indicated common glue vector of norm 2 gives the even overlattice of index three, with the three $A_2$ simple systems extended by that vector. It is the $E_6$ lattice. The formula for the dual follows directly by pairing with the glue vector.


In this note $M$ denotes the **abelian variety** $B^\chi$, with 3-adic coefficient lattice $\chi(R+\lambda\Lambda)$ relative to $E$. A symbol $T$ used below for an abelian variety is unrelated to the kernel $J_D[3]$ of a Prym polarization. Identify $\zeta_d$ with the external $\zeta$ on the first eigenspace. On the second use its conjugate. The map
$$
  r+\lambda\ell\longmapsto (r+\lambda\ell,\overline r+\lambda\overline\ell)
$$
uses the bar on the internal coordinates alone. The external CM action commutes with it. The simultaneous negative conjugation on the internal coordinates at $\chi=-1$ leaves the pair with precisely the external semilinear rule after the twist by $\chi$. In particular it does not interchange the two triples. Internal rotations now act diagonally by mutually inverse cube roots of unity. Cyclic permutation acts in both triples.

For clarity write $r=a+\lambda_d b+\lambda_d^{-1} e{\bf1}$ and $\ell=d+\lambda_d^{-1} c$, where $a,b,c,d\in\mathbf Z_3^3$, $e\in\mathbf Z_3$, $\sum c_i=0\bmod3$. The half-sum and half-difference of the two triples run independently over
$$
 \mathcal O^3,\qquad
 \lambda^{-1}\mathcal O{\bf1}+\{z\in\mathcal O^3:\textstyle\sum z_i=0\bmod\lambda\}.
$$
Here $\mathcal O=\mathbf Z_3[\zeta]$. The Hermitian form becomes the product one by the internal trace. Thus the standard lattice $T$ is a neighbor of $M$ of index three in each direction. More explicitly $M\cap T$ has the sum condition on the half-difference but no pole, and $M+T$ allows the pole and no sum condition. In particular
$$
             \lambda M\subset T,\qquad \lambda T\subset M .
$$
The two inclusions must be interpreted with the target twisted by $\chi$. When the permutation action is transitive, $T$ is the Weil restriction of the two oppositely twisted one-dimensional factors from the cubic field corresponding to a coordinate. These assertions identify 3-primary modules even if denominators prime to 3 are needed to identify the global lattices.

**Exponent consequence.** If both pairs of elliptic factors over the cubic field, with and without quadratic twist, have trivial 3-primary Tate–Shafarevich groups, $3$ kills the 3-primary groups of $M$ and $M^\chi$. Indeed multiplication by $-3$ on the 3-primary parts factors through the intervening twisted $T$ by the two inclusions. The same reasoning works separately on each orbit if the permutations are intransitive.

The residual module is $F=M[\lambda]=\epsilon\oplus\epsilon\chi\mathcal R$, $\mathcal R=R/3\Lambda$. Write $\theta=(c,b)$ for the affine label, and $\gamma$ for the top coordinate of $b$ (the pole coefficient $e$). Under $\lambda:M\to T^\chi$ the image of $\theta$ in $T^\chi[\lambda]$ consists of the two constant triples with entries $\pm\gamma$. This follows by multiplying the displayed coordinate description by $\lambda$ and reducing modulo $\lambda T$. In particular both companion classes over the cubic field are prescribed by the geometry. See three-elliptic.md for the proposed simultaneous elliptic argument.

## 2. Two pairing targets

Write $M_i=M^{\chi^i}$ for $i=0,1$ and take all indices modulo two. Let $S_i$ be the Selmer group of $\lambda:M_i\to M_{i+1}$ and $C_i$ the primary pairing induced by the ordinary Cassels–Tate pairing on $M_i$ via its principal polarization. Put $K_i=\operatorname{rad}C_i$. Assume $\theta\in S_0$. The two conditions we seek are
$$
 C_0(\theta,S_0)=0,\qquad H(\theta,K_1)=0 .
$$
Here $H$ pairs opposite radicals by taking the Cassels–Tate pairing on $M_0$ of $\theta$ with a lift of $y\in K_1$ by $\lambda:M_0\to M_1$. Such a lift can be represented in the 3-Selmer group of $M_0$. Indeed the image of $K_1$ in the 3-primary Tate–Shafarevich group is exactly the intersection of $\ker\lambda$ and $\operatorname{im}\lambda$ by perfect duality, and the compatible 3-Selmer lift then follows by adjusting by a Kummer of a global point. All lifts give the same value on $K_0$. The pairing is symmetric across the two grades because $\lambda^\dagger=-\lambda$. By the exponent consequence and second-skew.md, the two conditions imply $\theta$ is a global Kummer class. No hypothesis on the dimensions of the primary radicals is needed.

Let $D$ be a geometric skew-adjoint map exchanging the grades, commuting with $\lambda$ and defined over the base in the graded sense. Then $D\theta\in K_1$ whenever $\theta\in K_0$, and $H(\theta,D\theta)=0$ by skew-adjointness and symmetry. One example is the difference of the two opposite simultaneous rotations $z-z^{-1}$. This observation is important because the varying part of $H$ below vanishes along **all** skew maps on the residual representation. One must check independently that the ones forced to be in $K_1$ are accounted for.


## 3. Residual hypotheses and variation of the primary row

The following additional hypotheses are used here.

* $\epsilon$ is independent of the cyclotomic and Weyl data. There is an element $\sigma$ with $\chi(\sigma)=1$ acting as minus the identity on $F$, and trivially on the internal lattice. Its order on these finite data is two. We can lift it with order two to any *finite* enlargement having a 3-group kernel, by the Sylow theorem. This does not require an involution in the absolute Galois group.
* The cocycle $x=\theta$ has full translation image $F$ on the common kernel $G^0$ of the residual actions (including the quadratic characters and the internal rotations and permutations). For example this holds for the generic independent affine marking.
* We have reached a twist $m$ as in §1, with $\theta$ locally Kummer. At every place where $m$ differs from the marked original twist $t_0$ modulo local cubes and where the difference ramifies, $\theta$ is zero in local cohomology. At the other old places take the difference to be a local cube. At remaining good unramified places the usual unramified conditions hold. Both elliptic switch conclusions must be preserved by twisting at good places with Frobenius as in the preceding bullet.

Normalize the Selmer representatives $x,y$ to vanish at an order-two lift of $\sigma$. Let $\beta$ denote the symmetric, nondegenerate invariant residual form on $F$ from the principal polarization and the skew CM uniformizer. It is the pairing of $F$ with $F^\chi$ after untwisting the value in $\mu_3$. For $x,y\in S_i$, the class $\beta(x\cup y)$ is zero in $H^2(k,\mathbf F_3)$. Over the cyclotomic quadratic extension this follows from local isotropy of the Kummer image for $\lambda$ with its dual, and Brauer reciprocity. Restriction is injective. Choose continuous cochains $g_{xy}$ with
$$
 d g_{xy}=\beta(x\cup y).
$$
All these data can be put into a finite quotient with a 3-group kernel over the residual action. Indeed on its kernel the cocycles are additive, and after fixing their values the primitives are additive on the common kernel as well. Because $x,y$ vanish at our lift, $g_{xy}$ vanishes there too.

Choose a new prime $q$ outside all old and ramified places. Require the indicated action of $\sigma$ on the residual data, and triviality on a finite abelian 3-extension prescribing that $q$ be generated modulo cubes of fractional ideals by an element with given local cube conditions at the old places. More explicitly use the 3-part of a ray class field of modulus deep enough at all old finite places; triviality makes $q$ a cube modulo the ray, and the ray generator is a local cube at those places. Any commutator preserves that condition. At such a prime $H^1(k_q,F_i)=0$ since both invariants and dual invariants vanish, by local Euler characteristic. This also applies to the elliptic factors at all places above $q$, so the indicated Selmer spaces and the elliptic conclusions persist after the new cubic twist.

For a twist with character $A$ supported in valuation at $q$ and locally zero at the marked places, the primary comparison is
$$
 C_i^{\rm new}(x,y)- C_i^{\rm old}(x,y)
 = u\, g_{xy}(\operatorname{Frob}_q), \qquad u\in\mathbf F_3^\times,
$$
when the chosen Frobenius annihilates the cocycles $x,y$ and $A$ has valuation one there. Indeed lift $x$ to a cochain in the length-two CM module. Twisting the differential changes its first higher layer by the nonzero multiple of $A\cup x$ from $\zeta^a=1+u'\lambda a\bmod\lambda^2$. After pairing with $y$ this change has primitive $-u'A\cup g_{xy}$. The two actual primitive choices differ from this by a global 2-cocycle, whose summed local invariants vanish. At old places use identical local lifts over $k(\zeta)$ via the prescribed cube roots. At $q$ the two residual cocycles vanish literally, so only the Frobenius evaluation from the primitive remains. At all other places use unramified local lifts. Restriction to the cyclotomic field doubles the pairing and gives two equal contributions at $q$, or one may use the graded cochain formula over $k$ itself. This is the cochain description of Cassels–Tate for an exact sequence of finite modules with Kummer conditions.

For elements $h,h'\in G^0$, multiplication of a Frobenius lift by $[h,h']$ leaves the cocycle values unchanged and shifts $g_{xy}$ by
$$
 -\beta(x(h),y(h'))+\beta(x(h'),y(h)).
$$
Thus the annihilator of the row variation with $x=\theta$ is precisely the space of $y=Lx$ for equivariant self-adjoint $L:F\to F$. In fact setting $x(h)=0$ first gives $y(h)=0$ since $x(G^0)=F$. This gives the map $L$, which is equivariant by conjugating $h$. The identity of cocycles on $G^0$ gives equality in cohomology, since the inflation kernel vanishes by the central scalar $-1$ on the residual module. The sign in the display then gives self-adjointness. Conversely all such classes in $S_0$ annihilate the variation.

For these latter $y$ the pairing is already zero. At all new ramified places on the passage from $t_0$ to $m$, both $x$ and $Lx$ are locally coboundaries. At the remaining places they satisfy the original Selmer conditions. On the original twist $x$ is globally Kummer by the marking. For $y=Lx$ use the pointwise primitive $g=-\frac12\beta(x,Lx)$. On a decomposition group where $x$ is a coboundary one must use the local coboundary adjustment also in the local lift term. Equivalently the comparison can be made using the zero representative locally, since the pointwise primitive is natural under that adjustment. A direct verification of this adjustment is given below. Thus all the self-adjoint entries remain zero, and varying by products of commutators gives $x\in K_0$.

**Local check.** Write $x=dv$ locally and let $f$ be the common cochain lift of $x$. Use $d_{\rm old}\widetilde v,d_{\rm new}\widetilde v$ for the two local Kummer lifts. Their difference in the kernel is $u'A\cup v$. With the convention that the local formula subtracts the chosen primitive, the change of the local summand is represented, up to the common unit, by
$$
 A\cup(g-\beta(v\cup Lx)).
$$
Here $(v\cup Lx)(s)$ is $v$ paired with $Lx(s)$ as usual. Since $\beta(sv,Lsv)=\beta(v,Lv)$ and $x(s)=sv-v$, one has $\beta(v,Lx(s))=-\frac12\beta(x(s),Lx(s))$. The local change is zero as asserted.


## 4. Two independent changes of twist

Here $x=\theta$ lies in $K_0$. Choose a basis of $K_1$ with representatives $y$ in $F^\chi$ and 3-Selmer lifts $Y_0$ in $M_0[3]$ mapping to $y$ by $\lambda$. Normalize $x$, all primary representatives and all $Y_0$ to vanish at an order-two lift of $\sigma$. In the last normalization one may adjust by a coboundary in the kernel since the projections are already normalized. Choose a finite set $\Sigma$ including the archimedean places, places above 3, all old and bad places, and all ramification of this data and the primary primitives. Enlarge it so the classes of places above it in $k(\zeta)$ generate the ideal class group modulo three.

For a new prime $q$ we want a Kummer cocycle $A$ of character $\chi$, rescaled once and for all so the twisting scalar is $1+\lambda A$ modulo $\lambda^2$. We ask simultaneously for cochains $r$ in $F^\chi$ and $p_y$ in $F$ with
$$
 dr=-A\cup x,\qquad dp_y=-A\cup y.
$$
We require $A$ to have fixed nonzero residue at $q$, and zero local class at $\Sigma$. The cochains $r,p_y$ must be unramified at $q$, and all must be unramified elsewhere off $\Sigma$. At $q$ the residual cocycles vanish by Frobenius choice.

These requirements are obtained in a **single** Poitou–Tate step. Let $X=(x,(y)_y)$ be a cocycle in $V=F\oplus\bigoplus_y F^\chi$. Use the finite module
$$
 U=(V\otimes\chi)\oplus\chi,\qquad
 h(v,z)=(h v+X(h)\otimes\chi(h)z,\chi(h)z).
$$
Seek a cocycle $(Z,A)$ in this module with zero cohomology class at $\Sigma$, unramified elsewhere except for the prescribed inertia $(0,1)$ at $q$. The single-prime obstruction is the pairing there against all dual classes unramified off $\Sigma$. This finite list is fixed before $q$ is chosen. Include their fields in the finite data on which Frobenius must have order two. Their local unramified classes are then zero, by cohomology of a group of order prime to three. The inertia vector is allowed since $q$ splits in the cyclotomic extension and $X$ vanishes at Frobenius. The Poitou–Tate comparison exact sequence therefore realizes the required inertia. The pointwise product $AX-Z$ has differential $-A\cup X$, giving the desired cochains. At $q$ it has zero inertia and is unramified, since $X$ vanishes on the whole local group. This argument uses no assumption on the class number.

At the marked places the restrictions of all these cochains vary over a fixed finite set, because the cocycle in $U$ there is a coboundary. Call a choice of all those restrictions a color. In each of two disjoint sets of primes choose only one color, possibly different for the two sets. On each axis a choice means the difference of the data at the chosen prime and at one fixed reference prime of that color. The reference choice thus gives zero. Each difference cochain is **literally** zero at $\Sigma$. The two axes give data denoted by
$$
 (A,r,p_y),\qquad (B,s,q_y).
$$
The rescaling of the characters includes the common nonzero CM constant. Twisting by their sum makes
$$
 Y=Y_0+\lambda(p_y+q_y)
$$
in length-two notation a valid 3-Selmer lift. Here the second summand denotes the inclusion of the kernel $F$ in $M_0[3]$. The cocycle equation follows from the two displayed differentials. At old places the cochains agree with the base lift, with the modules identified by the chosen cube roots. At every new prime the entire local cohomology in length one and two is zero since the two graded pieces have zero local $H^1$. Elsewhere the cocycles are unramified. Every primary pairing is unchanged by §3, because the fixed primary primitives vanish at the order-two lift on the fixed data. Normalizing the representative of $X$ at that lift before forming $U$ causes no circularity. In adjoining the dual cocycles the kernel is again a 3-group; one takes an order-two lift of the already chosen element.

## 5. The second difference formula

For the square of twists with characters $0,A,B,A+B$ compute the mixed difference $H_{11}-H_{10}-H_{01}+H_{00}$. Fix $y\in K_1$. In the length-two CM coordinates $M_0[3]$ the first argument is the inclusion of $x$, so its lift to $M_0[9]$ can be chosen as $\lambda\widetilde x$ in all four vertices (a common fixed unit is harmless). Choose the lift by a zero-preserving function of $x$. Take the second argument to be the corresponding vertex of $Y$ as in §4.

Use the graded coefficient ring $R'=\mathbf F_3[z,w]/(z^2,w^2)$ with $z,w$ of character $\chi$, and twist the action by
$$
 \Psi=(1+zA)(1+wB).
$$
Write a bar for changing the signs of both variables. Pair the two coefficient modules by $\beta$ extended to the ring, with the second action conjugated. Products below denote cochain cups with their indicated translated second factors. Multiplication by $z$ or $w$ switches grades. The residual action on $x$ is the original $F$ action, that on $y$ is the $F^\chi$ action. The mixed difference of the three-cochains for the Cassels–Tate formula, up to a common unit, is
$$
 \mathcal T=[d_\Psi x\cup\overline{(y+zp_y+wq_y)}]_{zw}.                 \tag{5.1}
$$
To check it, choose local linear coordinates in the free CM Tate lattice (only at 3). The differential of $\lambda\widetilde x$ for the reference action is divisible by $\lambda^2$ since $x$ is a cocycle. A single change of action has one factor $\lambda$ and a mixed change two, in addition to the initial $\lambda$ on the lifted vector. Divide by $3=-\lambda^2$ and use the Weil pairing on $M_0[3]$. In a mixed term there are just two possibilities. Both changes can occur in the differential, leaving one factor $\lambda$ after division. Or one occurs there and one in the translated second argument, leaving the same total of one. Both changes in the translated second argument give zero. A further factor of $\lambda$ in a mixed term therefore gives zero, either by length two or by isotropy of the kernel. Consequently only the residual action, the linear terms of the two twisting factors and their product, and the residual form enter. The skew-adjointness of $\lambda$ gives exactly the bar on the second factor. This calculation also holds on semilinear elements, since the sign on each $\lambda$ is precisely the graded action on the formal variables. No replacement of $\mathbf Z/9$ by a characteristic-three ring is involved.

Set $P=x+zr,\ Q=y+zp_y$. For the first axis these are cocycles, whence
$$
 G=[P\cup\overline Q]_z
$$
is a two-cocycle with **trivial** coefficient over the original field. At $\Sigma$ its linear term vanishes. At the primes of $A$, $x$ and $y$ vanish and again the linear term vanishes. Elsewhere it is unramified. Thus there is a cochain $g$ with $dg=G$ as in §3. We may take $g$ unramified outside $\Sigma$, including at the primes of $A$. In fact the ramified restrictions off $\Sigma$ are homomorphisms on inertia that are invariant, since $G$ factors through the unramified quotient locally. They are zero except at primes split in $k(\zeta)$. Over that field prescribe Kummer valuations to cancel them, using the class-group condition on $\Sigma$. Average to the invariant part of $H^1(k(\zeta),\mathbf F_3)$ and descend by the index-two restriction isomorphism onto invariants. This achieves the claim.

Add $zr$ to the first cochain in (5.1). Since the conjugated second factor is a cocycle through degree one, the change in (5.1) is just $d[zr\cup\overline{(y+zp_y+wq_y)}]_{zw}$. On the other hand $d_\Psi P=wB\cup P$, using first-axis translation in this cup. Hence
$$
 \mathcal T=B\cup G+dW,\qquad
 W=-[zr\cup\overline{(y+zp_y+wq_y)}]_{zw}.
$$
A primitive is $-B\cup g+W$. This primitive may replace the mixed sum of the actual primitives by reciprocity. At marked places the actual local lift terms agree and $W=0$. At every new prime $x=0$, so use the zero lift and the local lift terms vanish. Also $W$ is unramified since $y=0$ and $r,q_y$ are unramified. At all other places use unramified lifts as usual. The only remaining terms are the evaluations at the second-axis choice and its reference:
$$
 \Delta_{12}H(x,y)=v\big(g(\operatorname{Frob}_{q_B})-
                     g(\operatorname{Frob}_{q_{B,0}})\big),\qquad
 v\in\mathbf F_3^\times.                                                \tag{5.2}
$$
The common sign or unit depends on the ordering conventions alone. All these calculations can be performed on the graded modules over the original field. In particular the displayed primitive has coefficient $\mu_3$.


## 6. Prescribing the second row

Let $Z\subset K_1$ consist of the $y$ which are $Lx$ for an equivariant residual map $L:F\to F^\chi$ skew with respect to $\beta$ (so skewness is understood after choosing the common underlying vector space). Choose a complement $V'$ to $Z$ in $K_1$. For each nonreference first-axis prime $q_i$ let $g_{i,y}$ be the cochains of §5 for that difference, chosen linearly in $y$. We can prescribe all the functionals
$$
       y\mapsto g_{i,y}(\operatorname{Frob}_{q_B})\quad (y\in V')
$$
independently as we choose a second-axis prime.

Indeed fix a tame inertia generator $\tau_i$ at $q_i$, normalized to have $A_i(\tau_i)=1$ and all other $A_j(\tau_i)=0$. It fixes all fields used for the *fixed* Frobenius conditions at the beginning of §4, as those are unramified here. Let $h,h'$ belong to $G^0$ of §3 and put $l=[\tau_i,h]$. For first-axis data the residual cocycles and twisting characters vanish on $l$. Its two first-order coordinates in $P,Q$ are $x(h),y(h)$ on row $i$ and zero on the other rows. This follows by taking a commutator in the cocycle equations $dr_i=-A_i\cup x,\ dp_{i,y}=-A_i\cup y$, with the untwisted action trivial on these elements. On $[l,h']$ all coordinates through first order vanish, so multiplication of a Frobenius by this element adds the $g$ value literally. For accuracy one may compute the commutator in the central extension with multiplication term $-G$: the values contributed to $-G(l,h')+G(h',l)$ are unchanged on moving $l$ across $h'$ because $P(l),Q(l)$ have only a $z$-coordinate, fixed by $\Psi_{A_i}(h')$. We obtain
$$
 g_{i,y}([l,h'])=-\beta(x(h),y(h'))-\beta(x(h'),y(h)),
$$
up to a common choice of orientation, and zero in the other rows. No previously fixed Frobenius requirement changes, since the iterated commutator is trivial on all the fixed data. The annihilator of these increments is exactly $Z$, by the same argument as in §3 with the other sign. This proves the prescription via Chebotarev, with a chosen place giving the specific element.

Suppose that every class in $Z$ has identically zero pairing with $x$ at all these twists, for instance by the skew endomorphism lemma of §2. Then some such twist gives the entire second row zero. In fact let $Q=|(V')^\vee|$ and $B_0$ bound the number of colors in §4. If $Q=1$ there is nothing to do. Otherwise take $n$ first-axis nonreference choices of a common color and a reference of that color with
$$
                  Q^n/B_0-1>Q(Q-1)^n .
$$
Choose one second-axis prime for every possible array of $n$ functionals. At least $Q^n/B_0$ have a common color. Keep one as reference. On the remaining columns the actual row functional has the form $vM_j(i)+D(i)+E(j)$ by (5.2), where $M_j$ denotes the prescribed array and $D,E$ are arbitrary functions. If zero never occurs, for each value of $E(j)$ there are at most $(Q-1)^n$ possible arrays, a contradiction. This argument neither needs control of single-axis errors nor requires primes on the same axis to split one another.

## 7. Checking skew ambiguity at the order-nine place

For the full monomial Sylow and simultaneous conjugation, the expected two skew directions are the rotation difference $D$ and the exchange of the one-dimensional coordinate with the top and socle of $\mathcal R$. Here is an immediate obstruction to the latter. Write $\beta(i,i)=r$ on the external coordinate, and normalize the socle vector $u$ by $\beta(b,u)=s\,t(b)$ with $s\ne0$ and $t$ the top projection. The skew exchange sends $(c,b)$ to $(\gamma,-(r/s)c u)$. At an old place where $\chi=\epsilon=1$, $c$ is ramified and $\gamma=t(b)$ is nonzero unramified, the local pairing of $x$ with this exchange equals
$$
          r(c\cup\gamma-\gamma\cup c)=2r c\cup\gamma\ne0.
$$
The local Kummer subspaces annihilate each other, so this exchange cannot be in $S_1$, even modulo the rotated vector. The old place is unchanged throughout. This observation is due to the simultaneous Selmer calculation. A separate representation calculation and the existence of all marked local conditions are still required.

## 8. Scope

This is an argument about the six-dimensional abelian variety. It does not show that the original norm-fibre class on the full Prym is Kummer, or even that it becomes zero on the Jacobian. It presupposes the simultaneous elliptic switches, full translations, the skew test and the compatible local marking. It is a candidate proof for independent verification. The references for the cochain convention and the global duality comparison are the ones in secondary.md and diagonal-grid.md.

