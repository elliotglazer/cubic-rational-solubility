# C22. Audit of the marked interpolation

Snapshot 8983a79 of the cubic project. Scope is the implication from a fixed length-$m$ solution to the marked induction in `paper/prism.tex`, including its use of `tower.tex` and `affineswitch.tex`. Sections 1–4 audit the marked part. Sections 5–7 give conditional consequences. The arithmetic setup, local Kummer identifications, reciprocity, the availability of the initial classes and the source primes are inputs. No finiteness of a Tate–Shafarevich group enters this implication. It produces a single changed scalar twist through the next fixed length, preserving the prescribed comparisons and line centres. It need not preserve the original higher digits or a single twist for an unbounded sequence of lengths.

**Assessment.** I found no surviving defect in the three leading marked variations under the assumptions above. Section 3 below gives an explicit group quotient filling the short equivariance argument in the source. Section 2 gives nonsplit examples where the first unrestricted coboundary test alone leaves a genuine obstruction. The extra two-ended path test eliminates it. The four companion inserts give split local control, the maximal Kummer image, the signs in each independent factor and a Zariski dense pointed return to the Albanese torsor. The last three use the additional stopping arguments of the draft. No claim about an arbitrary cubic follows from this audit.

## 1. Low order and the possible carry

Write $C_g(u,v)=d\mathbb B_g(u,\lambda^m v)$, identifying all top scalar outputs with $\mu_3$. Let $E=C\cup\eta,\; dz=-E,\;N_g=z_g-C_g(\eta_g,-)$ and $\Delta_g(a,w)=C_g(w,-)+aN_g$. On vectors, the target $U_m^*$ has action $\chi^{m+1}\rho$, using $\beta$ to remove the dual. The matrix symmetry is $(-1)^{m+1}$, by moving $\lambda^m$ across an alternating form. The formula
$$
N_{gh}=N_g+gN_h-(gC_h)(\eta_g,-)
$$
is exactly the cocycle condition with the **affine** action on the source $V$. Dropping the affine correction breaks this identity.

For $m=2$, put $C=C_{01}, Z=z_{01}, v=\eta_{12}, w=\eta_{23}$. Transport the two successive affine increments $(q,l),(r,n)$ by the old linear and sign actions, suppressing the affine shift. Their composite on 13 is $(q+r,l+n+rv)$. Put $B=l-qv,B'=n-rw$. In the five terms of `prism.tex:268–285`, the first contributes $-C(B,B')/2$. In the second, moving the direct and dual transports across each other leaves $-q(Z+C(v,-))(B')$. The third is $-qC(w,B+B'-qw)/2$. The constant terms contribute $q^2(C(v,w)+Z(w))/2$. In particular the contributions to $C(v,w)$ from the first two constant terms of lines 264–266 are both $q^2/4$, while the terms involving $C(w,w)$ vanish. Doubling the sum and collecting gives
$$
-C(l,n)+(q+r)C(l,w)-qC(v+w,n)+qr C(v,w)
+(2qr+q^2)Z(w)-2qZ(n).
$$
Directly applying the four faces to $P_{012}=-q(Z+C(v,-))(l-qv)$ gives the sum
$$
r(Z+C(v+w,-))(n-rw)
-(q+r)(Z+C(v+w,-))(l+n-qv-(q+r)w)
+q(Z+C(v,-))(l-qv).
$$
Subtracting the previous display from this one leaves precisely
$C(l,n)+rC(l,v)+qZ(n)+qrZ(v)-rZ(l)$, which is $\Omega\cup U\cup U$ with the full affine transport. Thus the minus sign and the factor $1/2$ in `master:quadratic` are correct. In this calculation $\sigma^i=1+\lambda i+\lambda^2i^2/2\bmod\lambda^3$, since $\sigma=(-1-\lambda)/2$. Changing the integer representative of the exponent by three starts in order three. The apparent freedom in the second digit of a translated edge drops out because $db+C\cup\eta$ kills $U_2$. No division by three or third-order scalar expansion occurs.

The odd part at depth two deserves separate treatment as in `prism.tex:349–365`. On vertices of $D\rtimes H$, with horizontal quotient $H$ carrying the old finite data, let $Q=H_0Z_1$ be the prism from zero to the actual vertical coordinates of the odd three-cocycle. Then $dQ=Z_1$. Let $K_{012}(u)$ be the evaluation of $Q$ with a common vertical value $u$ on every vertex. Since a common translation makes $Z_1$ zero, $dK=0$. Linearity yields translation invariance of $Q-K_{012}(u_2)$, and the identity
$d[K_{012}(u_2)]=K_{012}(u_3-u_2)$
supplies the required cup. Both the correction and $K$ vanish over the splitting subgroup, where $a=b=0$, the inputs are $\lambda$-divisible and $d\mathbb B$ has level at most two. This treats the scalar coordinate, as well as the translation coordinate, of the affine input.

## 2. Joint annihilator and a finite example where the extra step is essential

Use $\chi$ for the cyclotomic sign. For the two-slot expression $\Delta\cup U\cup Z$, the regular primitive on the second slot, before taking the cup with the two sources, is
$$
P(u,e_g)=-\Delta_g(u)(\chi^{m-1}(g)\rho_g a).
$$
Indeed translating by $h$ changes the displayed discrepancy to $h\Delta_{h^{-1}g}=\Delta_g-\Delta_h$. The sign on $u\in D=V\chi$ cancels the output sign. The coefficient at $e_1$ is zero, so inertia on this second slot gives zero. The other order of the two local readings uses
$$
-\Delta_{g^{-1}}(r_j)(\chi(g)^{m-1}\rho_g^{-1}a_i)
=\Delta_g(g r_j)(a_i).
$$
This last equality uses $\chi^{m-1}=\chi^{m+1}$, the exponent on $U_m^*$. Thus the coefficients on the paired diagonal are $h_{ij,g}=\chi(g) C^{\rm raw}_{ij,g}$, with the common trace sign, as in `prism.tex:374–421`. For two translations use the two orders divided by two, or move between them by the differential of the pointwise tensor. With two affine inputs at depth two, reversing the sites cancels the minus of inversion against alternation and the sign of the raw exchange against the output sign. The two contributions agree, removing the half in §1.

Write $T_g=\chi^{m+1}(g)\rho_g$. The hub template tests the orthogonal complement of both
$$
 \sum_{j,g}h_{ij,g}g r_j=0,\qquad
 \sum_{i,g}h_{ij,g}T_g^{-1}a_i=0 .
$$
For a joint annihilator the other retained outputs here are zero in full degree. The incoming vector at the hub is $\sum_i p_i a_i$. The second equation kills its reverse coupling because $p_i^tu_i=1$, and $p_i$ has zero type sum. Thus its full-order answer is balanced. In the reverse traversal the constant first answer at the hub is killed by all the $p_i$. Tensor duality therefore gives
$$
 \Delta_g(g r_j)(a_i)=\alpha_i(g r_j)+b_j(T_g^{-1}a_i).
$$
At $g=1$ both spanning lists force $\alpha_i(x)=-S(x)(a_i)$, $b_j(y)=S(r_j)(y)$ for one bilinear $S$. Hence $\Delta=dS$ in the **unrestricted** module.

To preserve all the old equations in full degree, one can allow arbitrary covectors at each designated reference. Terms at other pointed places vanish because the maximal source comes with its local regular witness. Strict terms vanish because that source is a cocycle. The unramified answer at a designated reference is exactly the sum on its type, in the chosen distinguished embedding, so testing with arbitrary old linear combinations is subsumed by these free covectors.

For $n=m-1$, write $a=(1-C_{M\chi^n})^{-1}p u$. The sum of $h_{ij,g}\Delta_g(g r_j)(a_i)$ is
$$
 \sum_j S(r_j)(a_j-p_j u)-\sum_i S(r_i-r_i^0)(a_i).
$$
Here the first term uses the signed transpose. Absorb the resulting $\sum S(r_i^0)(a_i)$ into the old covectors. For ordinary endpoints the remaining expressions have the form
$$
 \beta(d_A,e_B-S_1d_B)+(-1)^{n-1}\beta(d_B,e_A-S_1d_A),
$$
with $S_1$ the matrix part. The internal scalar products are units common to either direction. Vanishing for all endpoint pairs forces $e-S_1d=P d$ and $P^\dagger=(-1)^nP$, by a linear relation among $d$'s against a spanning list on the other side. The difference and transport endpoints give respectively $v_i=(P+S_1)w_i+c$ and $(P+S_1)(g*w_i)+c=T_gv_i$. The map $(a,w)\mapsto(P+S_1)w+ac$ is therefore equivariant. Subtracting it from $S$ yields a primitive with sign $(-1)^{m+1}$. At depth two both spanning lists consist of affine columns, and one antisymmetrizes the ordinary bilinear primitive by division by two.

**Test.** The script `checks.py` uses exact arithmetic over $\mathbf F_3$ and is self-contained. Its first module is $M=\mathbf F_3^3$, $G=M\rtimes C_2$, $\rho$ acting by $\operatorname{diag}(-1,-1,1)$ on the involution and trivially on translations. The cocycle $\eta$ is the translation coordinate, so $V$ is nonsplit. The second example uses $S_3$, the orthogonal sum of its characteristic-three permutation module and its sign, with $\eta$ on the sign summand. In both cases $\beta$ is the dot product. Group cocycles are calculated by solving every left-generator Cayley edge subject to matrix symmetry. The hub rank comes from the joint matrix of the constraints on $h$ and all evaluations of the resulting cocycles, using $r_j=(1,0),(1,e_i)$. The ordinary-path rank is calculated with completely free old readings at those references. All their transports are tested. These finite examples test the algebraic assertions, without claiming that these groups occur on cubic surfaces.

| group | $m$ | $\dim Z^1(\mathcal R_m)$ | hub annihilator | joint annihilator | signed coboundaries |
|---|---:|---:|---:|---:|---:|
| $M\rtimes C_2$ | 3 | 13 | 9 | 8 | 8 |
| $M\rtimes C_2$ | 4 | 6 | 6 | 4 | 4 |
| $S_3$ | 3 | 11 | 11 | 11 | 11 |
| $S_3$ | 4 | 7 | 7 | 7 | 7 |

The depth-two alternating annihilators have dimensions 4 and 7 respectively, equal to the signed coboundaries. In the first example, at $m=4$ **every** inflated discrepancy passes the hub test. An explicit survivor is $S_1=E_{13}+E_{31}$, $S(1,0)=0$. It intertwines $\rho$ and $\chi\rho$, so $dS$ has zero matrix part. If $dS$ had a skew primitive, the difference of the primitives would be equivariant. Every equivariant map has zero matrix part because translation elements fix the target and the values of $\eta$ on them span $M$. This contradicts the symmetric nonzero matrix $S_1$. The same argument at $m=3$ uses $E_{12}-E_{21}$. Thus the extra symmetry argument in `prism.tex:776–843` is essential in this level of generality.

## 3. An explicit group calculation for the three disjoint slots

The following supplies a direct verification of the equivariance assertion in `prism.tex:495–537`. It avoids any assumption that a lift of an affine sum is additive at higher orders.

Let $J=\{1,2,3\}$, $s_i\ge1$, $\sum s_i=m$. These three labels designate three maximal inputs with disjoint bit supports. In this paragraph each input has one activation $\epsilon_i\in\{0,1\}$. Put $s(I)=\sum_{i\in I}s_i$, $T_m=T/\lambda^m$. Over the old section $g\mapsto(R_g,X_g)$ consider the group of functions on the three-bit cube of the form
$$
 \epsilon\mapsto(\sigma^{\sum_i\epsilon_i\alpha_i},u(\epsilon)),
 \qquad u=\sum_{\emptyset\ne I\subset J}\epsilon_I u_I,\qquad
 u_I\in\lambda^{s(I)}T_m,
$$
where $\alpha_i=0$ when $s_i>1$. Multiplication is pointwise affine multiplication. Closure follows by expanding each scalar as $\prod_i(1+\epsilon_i(\sigma^{\alpha_i}-1))$. The inverse has the same property. Quotient by the normal subgroup with zero scalar and every translation coefficient one order deeper. Normality follows by multiplying such a translation by a scalar and using the same expansion. Conjugation by the old section preserves this filtration, since its effect is
$$
 (\sigma^a,u)\longmapsto
 (\sigma^{\chi_g a}, R_g u+(1-\sigma^{\chi_g a})X_g).
$$
Write $x_i,x_{ij}$ for the leading translation coefficients in this quotient, omitting $\lambda^{s(I)}$. The triple coefficient is zero because $s(J)=m$. In a product, $x_i''=x_i+x_i'$, and
$$
 x_{ij}''=x_{ij}+x_{ij}'+\alpha_i x_j'+\alpha_j x_i'.
$$
For $i<j$ define $t_{ij}=x_{ij}-\alpha_i x_j$. Then
$$
 \boxed{\ t_{ij}''=t_{ij}+t_{ij}'+\alpha_j x_i'-\alpha_i' x_j.\ }
$$
Under old conjugation the singleton transforms by $x_i\mapsto\chi_g^{s_i}\rho_g x_i-\chi_g\alpha_i\eta_g$, giving $D$ with $x_i=-p_i$ at order one. For the raw $x_{ij}$ the extra term is $-\chi_g^2\alpha_i\alpha_j\eta_g$. This cancels from $t_{ij}$, which consequently transforms by $\chi_g^{s_i+s_j}\rho_g$. These formulas include two affine inputs, even at $m=3$.

Each singleton can be projected from a free regular module $R_i$. For the ordered pair use $R_i\otimes R_j$ with central multiplication adding the tensor $v'_i\otimes v_j$. Map this tensor to $\alpha_j x'_i-\alpha'_i x_j$. The extra $\eta_g$ terms cancel, so this defines an equivariant homomorphism from the free class-two group in `master:anchor` to the cube quotient just calculated. Surjectivity onto all central translations is unnecessary.

To construct the relevant cochain, take the coefficient of $\epsilon_1\epsilon_2\epsilon_3$ in $D^\flat$ on the unquotiented group with the old section. It descends to the quotient because every appearance of a changed $u_I$ has at least one surplus order. Division by $\lambda$ never enters this cochain operation. The terms involving all three inputs cost at least $m+1$ in this difference, hence vanish. All-label translations of order $m$ alone are already invisible by $dz=-E$. Coefficient extraction commutes with the group differential because the action on the scalar target is unchanged by vertical affine elements. Consequently this cochain is closed on the quotient. At full cost $m$, it uses only the leading actions, $\eta,C,z$, and one occurrence of each label, a tensor counting as two. For inflated pairs it factors over the finite $G$, and vanishes on vertical vertices since $C=z=0$ there. This proves the hypotheses of the orientation lemma by an actual group quotient.

Projection to one orientation per singleton and the corresponding tensor coordinates is a homomorphism of the vertical group. After projection the homogeneous cocycle stays closed and invariant under simultaneous left vertical translation. Freeze all horizontal coordinates at the chosen orientation of the first label and take the prism to the identity. Its differential is the projected cocycle. Summing the prisms over orientation tuples restores horizontal equivariance and recovers the full cocycle, since each label occurs once. On vertical tuples over $1$ the coefficient with anchor $1$ is zero by degeneracy. This uses neither semisimplicity nor a division by $|G|$.

### Comparison with the projected inverse

The differential of a normalized order-$j$ coefficient using $2j-2$ bits comes only from a scalar times a preceding maximal coefficient, or from two affine first changes when $j=2$. In the latter case, the product term $(A_iA_l)\cup\eta$ in `affineswitch:bracket` is compulsory. Writing $L_i=A_i\eta-p_i$, one gets
$$
 A_i\cup L_l+A_l\cup L_i+(A_iA_l)\cup\eta+d(A_l L_i)
 =-[U_i\cup U_l].
$$
This follows from $dL_i=-A_i\cup\eta$ and $dA_l=0$. The change from $x_{ij}$ to $t_{ij}$ above is the corresponding pointwise correction for the ordered convention.

For any two disjoint maximal inputs in this calculation, the weights in each old type and coordinate sum to zero. The regular cups vanish locally upstairs by this balance at old places, zero cross readings at fresh places and unramifiedness elsewhere. Each diagonal orbit of the free tensor is a regular summand. The scalar degree-two injection over $L$ and Shapiro supply the central cochains before projection, unramified outside the old places and the two involved blocks. Thus all these differential inputs are genuine coboundaries. The projected inverse solves their actual differentials, even off the zero set of lower old errors. A lower global differential error cannot contribute in this support because its bound is smaller before the current inverse.

Subtracting the corresponding ordered second coefficients leaves an ordinary residual cocycle. At every unused block its inertia is zero by the inactive equations in each subset of the difference. Removing its used-block residues by sources leaves an old cocycle. Against the complementary maximal input the source part gives zero by the zero cross matrices. For the old cocycle, put the complementary regular slot last, exchanging cups by the pointwise product if necessary. The leading discrepancy cupped with the old cocycle restricts to zero over $L$. Pullback to the dual regular module gives a primitive over the old quotient by Shapiro. Its distinguished component over $L$ is a character, removed by subtracting the associated Shapiro cocycle. This kills its evaluation against fresh inertia. At the old comparison endpoint the complementary regular slot is killed by its chosen regular primitive. The other frame can take any value. This argument also handles the portion of a pair frame outside the image of the ordered tensor.

At an old pointed comparison with all three singleton inputs killed, any surviving central coordinate still needs a singleton in a trilinear monomial. The primitive therefore restricts to zero there. At a new place just one singleton can be nonzero. Its complementary central coordinate is unramified, and the local multiplication on this pair of coordinates is additive. A normalized bilinear two-cochain on these coordinates has symmetric part the differential of a pointwise half-product with the appropriate sign. The invariant uses just the singleton inertia and the complementary central Frobenius. Summing gives the balanced triple symbols, since we split the arrays by type and projected coordinate **before** applying the orientation projection. The only programmed orientations are simultaneously equal. Distinguished inertia forces that common orientation to be $1$, where the anchored coefficient vanishes. This proves the cancellation of the entire three-input contribution together with the paired corrections. It would be invalid to assert that each of those terms is closed in isolation.

## 4. Remaining coefficients and simultaneous retention

**Single translation and the mixed coefficient.** For $m\ge3$, vary $W$ by a translation $Z$ of order $m-1$. Subtracting the differential of $\mathbb B_0(W_{01},Z_{01})/2$ in the part linear in $Z$ gives
$$
 \mathbb B_0(W_{01},Z_{12})+b_{01}(Z_{12})
 -\tfrac12\mathbb C_{01}((W-a)_{12},Z_{12}).
$$
The last term depends on the global $X_m$ and the leading $Z$, and its local restrictions are subtracted at the same time. At a comparison endpoint it vanishes if either varied slot is zero. Differentiating the rest leaves $(\mathbb C\cup W+db)\cup Z$. In its coefficient, transport back to vertex one. Its change against a second input $U_h=(\alpha_h,p_h)$ is
$$
 \widehat C_g(p_h-\alpha_h\eta_h,-)
 -\alpha_h(z_h-g^{-1}z_{gh})
 =\widehat C_g(p_h,-)+\alpha_h\widehat z_g
 =(g^{-1}\Delta_g)(U_h).
$$
The first sign uses $\lambda^\dagger=-\lambda$, the second the inverse scalar on a dual cochain. This gives the claimed $\Delta\cup U\cup Z$. For two translations of orders $i,j\ge2$ with $i+j=m$, the corresponding two terms in twice the mixed coefficient are $(-1)^i C(x_i,y_j)$ and $(-1)^j C(x_j,y_i)$, where $x,y$ are the two successive input edges.

For the single translation, $\mathbb C\cup W+db$ at order $m-1$ is an old two-cocycle since $W$ is closed through length two. With inflated discrepancy it restricts to zero over $L$ because $W$ there is divisible by $\lambda$, $\mathbb C$ has level at most $m$ there, and we may lift $b=0$ there. Use the distinguished-zero Shapiro primitive of §3. At a reference where the last input is unbalanced the only old value of the source is an unramified character in that distinguished coordinate. The primitive pairs to zero there. This proves the single-slot cancellation including the only unbalanced case. For earlier pure tests take $C_{\rm top}=z=0$ and apply the same argument. For the depth-two single affine movement use §1.

**Support.** In the filtered additive groups a positive term of order $j$ in the primal cochain has support at most $2j-1$. The first-order input is the whole affine increment. For $j\ge2$ the last term reaching this bound is a source produced by the variable part of the fresh inverse. Indeed a differential weight $l$ gives at most $l$ new bits and the inverse adds one. Equality from a positive previous order needs $l=1$. Starting on the residual mark gives $j+1=2j-1$ only at $j=2$, already accounted for by the bracket. The positive-cost graph change adds just its own bit also after inversion. The lifted projections are additive before any digit extraction. At a pointed place choose each maximal frame coefficient from the regular representative with matching scalar, leaving any subsequently created discrepancy among the retained errors. At an old ordinary scalar place the centre obtained by division of the inertia reading has support through order $i$ at most $2i$ for $i\le m-2$, since the maximal fresh source has no inertia there. Higher lifts of this centre can keep the same support. The form term is a local coboundary, leaving the fixed $b$ term of support at most $2m-4$. For normalized tests use a pointwise lift of $z$ taking zero to zero. It vanishes at every new site where the normalized reading vanishes. Unramified cochains at good sites can be discarded by choosing the extended trace zero on the purely local unramified subcomplex. This is consistent because the intersection with the cocycles consists of sums of local unramified two-cocycles, of zero invariant.

In $D^\flat$ each distinct scalar bit in a transport costs one order. The sum of the positive costs is at most $m$, and a lone translation of order $m$ has already disappeared by descent. Thus $2m-2$ requires two disjoint maximal slots. To reach $2m-3$ one has the single slot of order $m-1$, two maximal slots sharing one bit, a next-to-maximal and a maximal slot on disjoint supports, or three disjoint maximal slots. Section 3 accounts for the last two cases together. This also applies to the simplices of the old comparison prism. With one lower level for $\mathbb C$ the only candidate in support $2m-3$ is the single slot, giving the earlier pure bound $2m-4$.

**First stage.** Disjoint pairs of maximal slots for inflated tests contribute zero by the vanishing cross matrices. For the surviving overlapped pair, the last blocks must coincide, hence are the shared bit. The only nonzero paired matrices are on endpoints. Type-constant inputs there produce their type constants plus sums of the isotropic row indicators $u_i$, by nilpotence of the raw operator. Such answers are all orthogonal to the $u_i$, so an edge between two of them gives zero. A nonconstant pre-inverse input at an endpoint has to travel from the opposite end. The scalar must be on a scalar block because the inverse-block probes have zero sum. A type constant at an interior inverse gives zero probe reading, and repeated labels reduce the support. Thus $m-2$ links must be used, leaving exactly one first-order seed and the endpoint's first-order affine answer. This proves the required balance before the terminal order and the absence of full-degree terms joining distinct copies. The computation of §2 now applies.

**Second stage.** For arbitrary normalized discrepancy, use a primitive of $\Delta$ contracted against the regular first slot. Upstairs this is possible by the zero old localization of the balanced source and the zero discrepancy on the new decomposition groups. The latter follows from the Frobenius specifications at the designated references and the fact that inertia at the fresh sites is new. Cup with the complementary balanced source. At the old comparison endpoint the latter is zero, so the prism cancels the old term even if the primitive itself need not trivialize there. At fresh places only the complementary block gives an invariant, precisely the prescribed pair symbol. The isolated additional block has no triple entering it. To get a nonzero pair, one slot has to give a nonconstant reading at the last probe. That requires all $m-2$ links from the first seed, or the seed itself for $m=2$. The other slot is therefore the isolated block's first-order column. The coefficient is a unit times $\Delta_h(r_l)(\lambda^m d)$. Spanning in both arguments detects exactly the restriction to $\Gamma_L$.

**Third stage.** Write $z'=z+\sum a_jY_j$ by the invertible continuation, and lift the $Y_j$ separately taking zero to zero. The part added to $D^\flat$ is
$$
 (db')\cup\widetilde X=d(b'\cup\widetilde X)+b'\cup d\widetilde X,
$$
where $b'$ here denotes only the lifted moving sum with the added scalar action. The scalar on its first edge cancels against the transport of the second factor. Lift $\widetilde X$ additively with support at most $2m-3$. The first term has at most $2m-2$ bits. In the second, degree $2m-1$ requires the residual $Y_j$ paired with the order-$m$, degree-$(2m-2)$ input in $d\widetilde X$, precisely $A_i\cup Z$ or the full bracket at $m=2$. At a fresh place the centre has support at most $2m-3$ and both the activation and the moving lift use only its own bit. At old comparisons the prism can be computed with the independent residual coordinates $Y_j$, trivialized at the opposite face. Taking a primitive of the second factor and cupping it with $Y_j$ therefore cancels the comparison. At the fresh places its only surviving reading is on the block of $Y_j$. The resulting $m-1$ alternating triples reverse with sign $(-1)^{m-1}$. The terminal residues are precisely $P_t^{-1}(z(\delta_q))$. This gives the stated endpoint expression for $n=m$, whose annihilator satisfies `master:affinerem`. In `tower.tex:270–307` the sign $\Pi\equiv-P$ gives the cancelling reading $-Pw_i-c$, using $X_2(\delta_i)=-\lambda w_i$. The invisible-pair correction is needed on genuine solutions only.

**Simultaneous extraction.** For each collection start afresh on its actual old solution. All candidate primitives of $-E$ before local restrictions must be included in the old finite data. Their difference space consists of old residual cocycles. Removing the fresh residues from a new primitive gives an old one since $E$ vanishes when either argument is a fresh inertia or one of its conjugates. The residual inverse forces the prescribed continuation, balanced by type, and preserves the old local conditions. On the normalized subgroup continuation is the identity. At the initial direct insertion $m=2$, only the subgroup of inflated discrepancies is identified. Ordinary dimensions are recomputed afterwards. This distinction is essential.

Record whole finite additive error groups and trace values on generators, using exponent bounds, and extend the trace additively off the common zero set of earlier equations. The top coefficient vectors have order dividing three. A character annihilating their span at the first stage has initial value zero by §2 and `master:deltazero`, at the second by inflation, at the third by the invisible-pair correction. This proves membership of the initial error in that span. For any other character repeat a detecting path on disjoint copies. Every summand meeting every position has the full degree and therefore belongs to one copy, as above. The Fourier estimate in `affineswitch.tex:1617–1653` applies. In the quotient by the top span the common zero indicator has bounded polynomial degree over $\mathbf F_3$ even for higher exponents, by taking the coefficients of $Z^{3^l}$ in the product of $(1+Z)^{u_j}$. It is nonzero at the origin, hence has density bounded below. A character detecting a path has mean bounded by $(1-3\cdot 2^{-d-1})^{R/2^d}$ for $R$ copies of arity $d$. Thus one bit assignment meets **all** the equations at once. Lower-degree equations with bounded total coefficient group fit here even if they share the same primes. Equal-degree controls need the joint span or a separate vanishing argument.

At this point `master:duality` applies on one twist. At $\mathbb B=0$ it tests precisely the compact obstruction modulo allowed local changes. The homogeneous variations at the lifted level change the pure trace by the compact functional of $E$, with local term $E\cup r_v$ at pointed sites, including invariant $r_v$. Vanishing against all compact changes first gives $dz=-E$. Orthogonality of the two global localization images gives exactly the necessary correction of $z$ into all local dual conditions. Hence the projected pairs annihilate exactly the space of attainable pure variations. Finite group duality gives a single homogeneous correction. No rational Galois-order hypothesis enters this stage.

**Independent numerical check.** `mixed.py` computes $2dF^\flat$ from its four faces on single simplices over $(\mathbf Z/3^7)[\lambda]/(\lambda^2+3)$, taking $B_0=0,B_1=C,C_{12}=0$ and an arbitrary lower correction in $db$. This suffices to test the identities using an arbitrary top alternating form of rank two and arbitrary residual $z$. It verifies the depth-two formula including arbitrary lifts in the dropped digit, the affine and translation polarizations, both versions of the moving-$z$ contraction, and the group law and semilinear conjugation of §3. It uses a fixed seed, 150 trials at each $m=2,\ldots,9$, and 840 cube trials. All passed. The trials are checks of the displayed algebra, not an arithmetic realization over a number field.

## 5. Consequences and limits

[split-control.tex](split-control.tex) proves the following strengthening of the marked induction. At a fixed finite list of old places splitting in $L$, the mark can have prescribed literal full local Kummer representatives extending the current $X_m$, modulo any fixed final precision, assuming the initial pure conditions with those representatives. Zero local cocycle becomes the zero local cohomology condition there because the action on $U_m$ is trivial. Take unrestricted dual primitives at these places. Keep the list fixed until the whole step is complete, since imposing new strict conditions in the middle could enlarge the dual groups already treated. Old frozen Frobenius actions need not be scalar at the higher precisions. This permits arbitrary compatible higher unramified Frobenius readings at additional old good split places. It does not itself extend those higher readings through the subsequent change of twist in `finalpacket.tex`.

[kummer-image.tex](kummer-image.tex) uses the second application of the radical bound in `finalpacket.tex:1397–1413`. Conditional on the matrix calculation there, in the nonzero marked case every surviving lift through $\ell+5$ has the prescribed second digit at $\delta_i\delta_j^{-1}$. Indeed the displayed argument with $D_w y/\lambda$ proves that the weight-zero components vanish modulo $\lambda^2$. The other weight-one components vanish modulo $\lambda$ and are inflated residually. The lower pivots have a margin of at least seven orders, and the updates of the eliminated unit coefficients start at order $p$. Torsion and coboundaries vanish on the full Tate kernel. The marked affine start preserves the designated readings. Consequently the image of a compatible lifted cocycle on $\Gamma_L\cap\ker R_t$ is $\lambda T$, by the spanning line differences and scalar conjugation.

This gives the exact finite-level image over $K_N=k(A_{1-N}[\lambda^N])$ because the translation stabilizer of the set of 27 line centres is stable under the full Weyl group and is zero by `mastergeo.tex:113–116`. No finiteness input is needed for the statement about Selmer cocycles. With the stated three-primary finiteness for this final twist, a point $P\in A_1(k)$ representing $\eta$ has a $\lambda^N$-preimage extension of degree $3^{5(N-1)}$ over $K_N$. Among good places splitting completely in $K_N$ the relative density of local $\lambda^N$-divisibility of $P$ is $3^{-5(N-1)}$. This conclusion concerns the marked generator on the constructed twist. It does not state independence of division fields of different points.

## 6. Exact projected lengths and signs

[factor-signs.tex](factor-signs.tex) gives a proof for the independent components in `properprecision.tex`. Compare the earlier activity observation in `notes/fano-proper-precision.md` §2, C03 §4 in the $4+1$ case, and the repeated-factor argument in C23 §3. The following refinement gives the exact relations for a saturated lattice of projections, even on repeated factors.

Fix one target $D$ and the two signs, with the scalar frame $\delta_i$ acting by $\sigma$ on $T,D$, trivial on $L$, and $X_2(\delta_i)=-\lambda w_i$. Assume the differences of the $w_i$ span $T/\lambda$. In $\operatorname{Hom}_F(T[1/3],D[1/3])$ take the $F$-span of $m$ independent signed projections to the same $D$ and intersect with $\operatorname{Hom}_{\mathcal O}(T,D)$. Denote this saturated free rank-$m$ lattice by $\mathscr P$. Conjugation by a negative-sign element acts on it as a semilinear involution, well-defined since the rows are equivariant for the positive-sign subgroup. Decompose rows into their two signs using $1/2$. Reduction embeds $\overline{\mathscr P}$ into $\operatorname{Hom}_{\mathbf F_3}(T/\lambda,D/\lambda)$. Use the joined cohomology of both signs, with multiplication by $\lambda$ reversing sign. For the following Selmer applications assume these integral signed maps preserve local Kummer conditions, as when compositions into the isogenous lattice are available in `properprecision:lattices`.

Let $q\ge1$ and let a mark $X_{\max(2,q)}$ with the stated readings be given. The map
$$
 \mathscr P/\lambda^q\mathscr P\longrightarrow
 \bigoplus_s H^1(k,D_s/\lambda^q)/\{\text{actual torsion Kummers}\},
 \quad P\longmapsto [P X_q],
$$
sending each homogeneous row to its own sign, has kernel exactly
$$
  \lambda^{q-1}\ker\left(\overline{\mathscr P}\longrightarrow
       \bigoplus_s H^1(k,D_s/\lambda),\quad B\mapsto [B\eta]\right).
$$
Here the prefactor denotes bottom inclusion of the residual **row lattice**. No injectivity of bottom inclusion in cohomology is assumed.

Indeed test a homogeneous kernel row on $h_{ij}=\delta_i\delta_j^{-1}$. Every torsion Kummer plus coboundary is $d(v)$ with $v\in\lambda^{-1}D$ by `mastersetup.tex:104–108` and the first-kernel property. It vanishes on $h_{ij}$. For $q\ge2$, the vectors $X_q(h_{ij})/\lambda$ span $T/\lambda^{q-1}$, since they reduce to the spanning differences. Hence $P(T)\subseteq \lambda^{q-1}D$. For $q=1$ this containment is automatic. Saturation gives $P=\lambda^{q-1}Q$ for an integral row $Q$. Now $P X_q(\delta_i)=0$, so $(\sigma-1)v\equiv 0\bmod\lambda^q$. This forces $v\in\lambda^{q-1}D$. Dividing the equality by $\lambda^{q-1}$ gives $\bar Q\eta$ an ordinary residual coboundary. Conversely any such coboundary gives zero after multiplication by $\lambda^{q-1}$. Splitting by signs proves the formula.

Write $n_s=\dim\overline{\mathscr P}_s$ and $u_s$ for the rank of $B\mapsto [B\eta]$ on sign $s$. Choose a homogeneous residual basis adapted to this kernel and lift by averaging signs. This is an integral basis by Nakayama. The exact lengths of the image for its sign-$s$ rows are $q$ repeated $u_s$ times and $q-1$ repeated $n_s-u_s$ times, with zero lengths omitted. For the first set the class is inflated, weight one in sign $s$, and nonzero modulo torsion by the scalar inertia. For the second set subtract a residual coboundary lifted to the whole lattice, then divide by $\lambda$ once, starting at height at least $q+1$ if length $q$ will be needed after division. The new columns have sign $-s$. Their residual readings on the $h_{ij}$ are $B(w_j-w_i)$, independent as families and independent modulo every inflation and torsion by the embedding of the row lattice. Thus these are weight zero. The resulting ordinary sign $s$ multiplicity is $u_s+n_{-s}-u_{-s}$, while the effective sign $-s$ multiplicity is $n_s$. In particular there is no further saturation step after this one division. Any original projected column is an integral combination. To use these columns in a last packet family, retain the corresponding fixed finite relations on the distinguishing elements of `properprecision:comparison`; the same first-difference proof applies.

For one copy of each of $h$ independent factors, let $\nu_\alpha$ be the minimum nonnegative exponent making the projection integral from $T$ to $D_\alpha$. The map so normalized has nonzero reduction, including at exponent zero by self-duality. Its image length is $q-j_\alpha$, where $j_\alpha=1$ exactly in the residual kernel above. In `properprecision:identity` this gives exponent $r-\nu_\alpha+j_\alpha$, strictly below $q=2r+1$ when $r\ge1$. The effective sign is $\chi^{\nu_\alpha+1}$. Under the hypotheses of `properprecision:main` apart from finiteness, the stable residual dimension modulo torsion is exactly one per factor, in ordinary sign $\chi^{\nu_\alpha+j_\alpha}$. Finiteness gives rank $h$ on the resulting twist. The insertion also replaces $q=2r+1$ throughout by $2r+d$ for any fixed $d\ge2$, before any other numerical choices. Stable liftability of $gfX_q$ implies stable liftability of $X_d$ by division after matching cochains by a coboundary. Hence a compatible family agreeing with $X_2$ has the maximal image of §5, even before finiteness. The corresponding point after finiteness must realize this $X_2$, since the sharper assertion for every representative of $\eta$ alone has only been established under the full-order hypotheses of §5.

## 7. A pointed return and density

[pointed-return.tex](pointed-return.tex) treats the following consequence of §6, including the case of a full rational order by taking one factor. Write $d=2u+1$ for any fixed $u\ge1$. In the last family preserve the original length-$d$ marked cochain at each of the geometric pointed places by retaining its transported evaluations on a finite set distinguishing local cocycles. At grade $j<d$ these outputs have support $\le2j+1<2p+1$ and the number of copies can be chosen last. No factor is required to carry a geometric mark. Under finiteness for the resulting $J_t$, choose $b$ with $db=X_d$ literally, in the abelian variety $J_t$. Set $o=a(L_0)$ and $y=o-(-3)^u b$, a rational point of the Albanese torsor since $(-3)^u X_d=\eta$. At each geometric pointed place the division cochain of the given $y_v$, after the prescribed identification, differs by a coboundary of a vector killed by $\lambda^{d-1}$. Thus $y-y_v\in 3^u J_t(k_v)$ simultaneously. Plain equality in cohomology would not justify cancelling this vector.

The point $P=\lambda(o-y)$ realizes $X_2$ and has the full image of §5. If a nonzero multiple belonged to a proper abelian subvariety over $k$, its ordinary $3$-power division cocycle on the full Tate kernel would land in that smaller Tate lattice, impossible by rank. Apply this to the identity component of the Zariski closure of $\mathbf Z P$, which is Galois stable. Since $3(y-o)=\lambda P$, an arithmetic progression through $y$ gives a Zariski dense set preserving all the congruences. This is on the Albanese torsor over the working field on a single twist depending on $u$. It gives no weak approximation assertion on $X$.

**Tests and next test.** The new `lengths.py` checks §6 on two rows with a rank-two unipotent target. It enumerates every pair of coefficients and all torsion-plus-coboundary numerators at each of lengths one through five. The kernel sizes for residual ranks zero, one and two are respectively nine, three and one in every case, including at length one. This is an abstract check on generator readings. Run `python3 checks.py`, `python3 mixed.py`, `python3 lengths.py` and `python3 verify.py` from this directory. Outputs are in [test.txt](test.txt) and [texcheck.txt](texcheck.txt). The four proposed inserts were checked for source labels and compiled to auxiliary output in a reduced wrapper with the project's theorem and operator declarations, the same page width and substituted cached fonts. The local TeX cache does not contain `array.sty` or all fonts for the full project. No claim is made about a full build. The exact relation calculation does not imply a positive stable lower bound on a repeated factor of even parity. A next arithmetic test is whether a terminal nonzero lower bound can be certified for the two-copy example of C23 §3. All sign and rank conclusions require one common terminal assignment.
