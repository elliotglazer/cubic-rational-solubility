# C08 • Choosing a sparse set of unchanged slopes in the common-product construction

The input is the sharp order of magnitude in [C07/marked.md](../C07/marked.md) §§1–4, including the prime and rough estimates it invokes. The extension in this note uses triangular arrays of rotations and ordinary sieve estimates for at most twelve forms. The local choices and the weighted Cauchy argument are independent. There is a restriction on which data the selection criterion can use. See §7.

## 1. The setup

Use the three cubics of rough.md §6 over the fixed totally imaginary field $k$. The two binary norm planes have inputs $v,t\in K=k(\zeta)$. Their outputs are $P(v),H(t)$. The third output $G(s)$ has $s=vt$. The fields and original requirements on the four norm primes are fixed. Add $m$ large split good primes $p_i$ where $w,\gamma,u,U$ vanish, unramified for all fixed Frobenius data. These are the selector sites. The parameters below are ordered so that $m$ and all these primes are fixed before increasing the scale $N$. We use $m=M^2$ and take $M$ sufficiently large. Additional local data **on the two inputs** at the selector sites will not change the fields of the fresh prime requirements. The fixed fields may be as large as desired initially.

Use three vertex indices $a,b,c$ with independent labels
$$
              A,B,C\in\{1,\ldots,M\}^m
$$
uniform in that product. Each vertex also has independent additional indices described in §4. Use multipliers in $K$ and common divided variables $\rho,\tau$ for the two inputs, so that
$$
    v_{ab}=\rho D_1 d_a d_b,\qquad
    t_{bc}=\tau D_2 d_c/d_b,\qquad
    s_{ac}=\rho\tau D_1D_2 d_a d_c.                              \tag{1}
$$
We use these names for the indices only within this note. At a selector the desired local label is that of the companion $T$ or omitted twist $M_0$. They are equal here. In the good-prime normalization of result.md, with additive cube classes, this label is
$$
                   [G(s)]-[H(t)] .
$$
Indeed $G$ has a simple zero, $H,P$ are units and $P/H$ is a local cube by $C s^3$ reducing to a scalar cube at that place. The $C$ in the cubic formula denotes the fixed coefficient representing $\gamma$.

Fix any ramified line $\lambda_i$ in the local cube group at each $p_i$. The construction gives a simple $G$-zero at every $p_i$ and realizes exactly the following set of indices where the new ramified line equals $\lambda_i$:
$$
 E_{ac}=\{i:A_i=C_i\},\qquad T_b=\{i:B_i=1\},\qquad
 I_{abc}=E_{ac}\cap T_b.                                        \tag{2}
$$
The two nonbaseline slopes are both transverse to $\lambda_i$ and are not distinguished by this criterion.

A permitted acceptance criterion is any family
$$
          \mathcal F_{ac,\rho,\tau}\subseteq\mathcal P(E_{ac}).
$$
This family may depend arbitrarily on the two indicated vertices, including their additional indices, and on both divided variables, hence on the full factorization and all symbols at the moving primes of $G(s_{ac})$. It cannot depend further on $b$. For fixed $a,c,\rho,\tau$ put
$$
         p_{ac,\rho,\tau}=\Pr_{B}\{E_{ac}\cap T_b\in\mathcal F_{ac,\rho,\tau}\}.
$$
This is just independent retention of each eligible coordinate with probability $1/M$.

**Claim.** In the prime searches of C07/marked.md, one can replace the indicator of acceptance by $p_{ac,\rho,\tau}$ with error arbitrarily small relative to the lower bound in (1) of that note, by taking $M$ sufficiently large. Here the average is over all labels, extra rotation indices and divided boxes in (1). The probability replacement can be made for any such criterion, even one depending on $N$. It follows, for example, that if the weighted successful mass with $p_{ac,\rho,\tau}\ge c_0>0$ is at least a fixed positive fraction of the lower bound, some successful search satisfies the actual criterion. The constants in this formulation must be fixed before $M$, or the error bounds below must be checked directly. A fixed number of independent blocks of sites also works.

The proof requires uniformity of the leading **constant** in the marked lower bound only for additional unit congruences and marking at good primes, with the original fields fixed. We explain this normalization in §5. There is no assertion of uniformity when the degrees of the fields prescribing prime classes increase with the number of sites.

## 2. Realizing (2)

At $p_i$ use the additive unit class group $\mathbf F_3$ and represent the target line by its element of valuation one modulo three. Write the $G$-class as that element plus a unit $e_i$, and the $H$-class as $g_i$. Prescribe
$$
 e_i=1\text{ if } A_i=C_i,\quad e_i=2\text{ otherwise},\qquad
 g_i=1\text{ if } B_i=1,\quad g_i=0\text{ otherwise}.
$$
This gives (2). First fix $s$ mod $p_i$ on a unit projective root of $G$, possible since $\gamma=0$ locally. Take $d_a,d_c$ congruent to one modulo $p_i$ with the next digits of their angular components free. The leading $G$ unit varies as a nonzero scalar times a sum $h_{A_i}+h'_{C_i}$, because the root is simple and the two factors multiply. The fixed term can be absorbed in one list.

Here is an elementary existence proof for these lists for $q=Np_i$ large enough in terms of $M$. On the additive group of $\mathbf F_q$, each nonzero cubic residue class has density $(q-1)/(3q)$ and its indicator has every nonconstant normalized Fourier coefficient $O(q^{-1/2})$. This follows by the two cubic character expansion and the elementary Gauss sum identity. For a nontrivial additive character and multiplicative character, squaring the absolute value of their sum and writing the two nonzero inputs as $x=ty,y$ gives $q$ by additive and multiplicative orthogonality. Thus the density of any prescribed classes on the $M^2$ sums is the product density up to $O(M^2q^{-1/2})$. Replace one constraint at a time by its mean, fixing every variable except the two endpoints of this constraint. All remaining factors separate into bounded functions of the individual endpoints and a constant. Fourier inversion and Cauchy give the stated error per replacement. The result is positive for sufficiently large $q$.

For $H$, its two split coefficients can be absorbed by a cube in $t$ since $w-\gamma=0$ locally. Both desired unit labels of a nonzero difference of two nonzero cubes are available, for example by the Hasse estimate on a smooth diagonal plane cubic as in branch.md. Thus the angular values of $d_b$ can realize $g_i$, since $d_c$ is fixed modulo $p_i$. We have $H,P$ units throughout. At the finitely many original sites make all multipliers sufficiently close to one and use fixed balls for $\rho,\tau$. The new unit tests have no effect on the abelian compatibility over the norm fields because they are outside the conductors. None of the calculations here prescribes any further division-point offsets at these places.

## 3. The cancellation to be proved

Use normalized counting probability on all indices and on fixed lattice boxes for $\rho,\tau$ subject to the finite congruences below. Let $X_{ab},Y_{bc},Z_{ac}$ be the indicators of the two norm successes and the rough third output, divided by their respective one-form sieve survival products $V_P,V_H,V_G$ outside the fixed and marked primes. The exact normalization is in §5. Bad events of power-saving density may be deleted after the comparison. Each of these weights may also include any factor bounded in absolute value by one, with arbitrary dependence on the indicated vertices and the divided variables. Let $x,y,z$ be the nonnegative upper sieve majorants of these three normalized weights. We need only the following estimates.

* The averages of $z_{ac}$, $x_{ab_0}x_{ab_1}$, and $y_{b_0c}y_{b_1c}$ are bounded. We will also use analogous products appearing in the Cauchy steps.
* For any fixed coarse label $B$, put
$$
 W_B= \mathbb E_{b\mid B}\prod_{i=0}^1 x_{a_i b} y_{b c_i},
 \qquad Z_*=\prod_{i,j=0}^1 z_{a_i c_j}.
$$
Then for arbitrary fixed $\eta>0$ the construction achieves
$$
     \mathbb E Z_*\le 1+\eta,\qquad
     \mathbb E Z_*|W_B-1|^2\le\eta .                              \tag{3}
$$
The expectations in (3) include the divided variables and the four free vertices. The estimates follow from the one-, four-, eight- and twelve-form averages in §6. Any box or edge variable not free is averaged independently in its own occurrence.

Set $\Phi_{abc}=1_{I_{abc}\in\mathcal F_{ac,\rho,\tau}}-p_{ac,\rho,\tau}$. We claim
$$
 |\mathbb E X_{ab}Y_{bc}Z_{ac}\Phi_{abc}|^8
                    \ll M^{-1}+\eta^{1/2}.                         \tag{4}
$$
First remove $Z_{ac}$ by weighted Cauchy, duplicating $b$. The resulting expression is at most a bounded factor times
$$
   \mathbb E z_{ac} X_{ab_0}\overline X_{ab_1}
                    Y_{b_0c}\overline Y_{b_1c}
                    \Phi_{ab_0c}\Phi_{ab_1c}.
$$
Remove the two $X$ factors by weighted Cauchy, duplicating $c$. Then remove the four $Y$ factors by weighted Cauchy, duplicating $a$. For clarity the last of the bounded initial costs is the average of $\prod_{j,k} y_{b_j c_k}$. The resulting upper bound is a fixed constant times
$$
                \mathbb E Z_*
                   \left|\mathbb E_b
                    \prod_i x_{a_i b} y_{b c_i}
                    \prod_{i,j}\Phi_{a_i b c_j}
                   \right|^2 .                                    \tag{5}
$$
For fixed other variables the $\Phi$ terms depend on the coarse label $B$ alone. Thus one may replace the inner average by $\mathbb E_B \prod_{i,j}\Phi_{a_i b c_j}$ with squared error in the $Z_*$ measure at most $\eta$ by Jensen and (3).

For this last average the four sets $E_{a_i c_j}$ are fixed. Replace the independent retention coins at sites belonging to two or more of the four sets by separate independent copies for each occurrence. This makes the four centered indicators independent with mean zero. The chance of altering a value is at most
$$
              \frac{C}{M}\sum_{(i,j)<(i',j')}
                  |E_{a_i c_j}\cap E_{a_{i'}c_{j'}}|
$$
by a union bound. This argument is uniform in all four families. Each overlap has expectation $m/M^2=1$ before the $Z_*$ weighting, even for sets sharing a vertex. The bound $\mathbb E[Z_*\mid A_0,A_1,C_0,C_1]\le 1+\eta$ from §6 permits the same argument in (5). As the centered product is bounded by one, this proves (4), even with $O(\eta)$ in the inner squared-error term.

In particular if $|E_{ac}|\in[M/2,2M]$ and at least $c M^r$ subsets of size a fixed $r$ are permitted, the replacement probability is bounded below by a positive constant depending only on $c,r$. The size condition holds for almost all $a,c$ and the analogous weighted statement follows by the upper bound conditional on the coarse labels. The number $r$ may vary with $a,c,\rho,\tau$ in any fixed finite set.

## 4. Multipliers and the order of choices

The following details ensure the majorant averages have constants independent of $M$. The divided variables have box scales $N$ (or fixed powers of $N$), all norm-plane inputs have their respective scales times $\exp(O((\log N)^\theta))$, $0<\theta<1/2$, and the implicit constants in this scale bound can depend on every fixed choice. Write $L=\log N$ and $U=\lfloor L^\theta\rfloor$.

First fix a large cutoff $Q_0$, and include all primes up to it as additional fixed congruences with all three forms units, away from the original set. Initially the normalized survival products omit all these primes. The selector primes can be taken larger. Each of the three vertex families has a separate collection of $l$ fixed good split prime ideals of $K$ over distinct primes of $k$ away from this set and the selectors. Let $\beta_1,\ldots,\beta_l$ generate positive powers of these prime ideals and be congruent to one at the preceding fixed places, including all selector precisions. For the component of the multiplier using these primes take
$$
                  d(\mathbf j)=\varepsilon_{\mathbf j}
                              \prod_{\ell=1}^l\beta_\ell^{j_\ell},
               \quad 1\le j_\ell\le U ,
$$
where $\varepsilon_{\mathbf j}$ is a unit congruent to one there. Retain a positive proportion of exponent vectors for which the normalized archimedean components, after this unit, are in a fixed tiny neighborhood of one. Indeed divide elements by the positive scalar given by the $(2n)$-th root of their absolute norm. Their images lie in a compact group modulo the allowed units by the logarithmic unit lattice. In the closure of the subgroup generated by the normalized $\beta_\ell$, finitely many translates of any fixed neighborhood of one cover that closure. A bounded set of integer shifts thus sends every exponent vector into the permitted set, and boundary loss is negligible. This proves a positive proportion, allowed to depend on the fixed primes. The units can be chosen so that the logs of their sizes are fixed linear functions of $\mathbf j$ plus bounded errors. Consequently the height of $d(\mathbf j)/d(\mathbf j')$ is at most $\exp(C(1+\|\mathbf j-\mathbf j'\|))$. Distinct exponents give distinct projective ratios because of the private ideal divisors. Choose $l$ a sufficiently large fixed constant.

Next choose $Q_1$ sufficiently large, depending on these generators and the preceding choices. In each vertex add an independent uniform label in the product of the unit projective direction groups
$$
             U_p=(\mathcal O_K/p)^\times/(\mathcal O_k/p)^\times
         \qquad (Q_0<Np\le Q_1)
$$
outside the already fixed and marked primes. For every combination of this label and the coarse label $A,B$ or $C$, choose a single additional element $\beta$ in $K$ realizing the indicated projective residues and the corresponding selector digits. At other original places and places up to $Q_0$ take residues one. It can be a prime generator, at an entirely new split place of norm $>Q_1$, with normalized archimedean components close to one, by the prime-element theorem with fixed modulus in $K$. All such new base primes may be distinct. Their number and their heights are fixed before $N$ increases. Multiply $d(\mathbf j)$ by this element to get the indicated vertex multiplier in (1). Each vertex has an independent exponent vector and the two independent finite labels.

Let $W$ consist of all the additional prime supports of these multipliers, with just one component over every split prime. Choose $D_1,D_2$ supported on those same components so that every input multiplier $D_1d_ad_b,D_2d_c/d_b$ has positive valuation on each chosen component. For example take large powers of the product of the fixed generators. We can require both $D_j$ congruent to one at the old places, including all selector precisions, and close to one upon archimedean normalization. Indeed take a power multiple killing the finite conditions, then an exponent in $[C U,2C U]$ for fixed sufficiently large $C$, using the same compact-group return argument and a correcting unit. Thus at each marked prime both inputs are on the same axis. Require the divided variables to be units on the complementary component there. These are just the homogeneous marked and primitive-line conditions of rotations.md on the actual norm inputs, allowing higher valuation in the vanishing component. The third form is automatically a unit at $W$. The auxiliary prime powers have norm $N^{o(1)}$. All the old local balls and the input boxes in the divided variables can now be fixed independent of the vertices. Narrower boxes of a fixed positive relative size will suffice for the lower bound, uniformly over the normalized multipliers.

## 5. Normalization of counts

Let $S_*$ include the original places, the good places up to $Q_0$, the selectors and $W$. For each of the three forms $F$ use
$$
             V_F=\prod_{p\notin S_*,\,Np\le N^\xi}
                               (1-\rho_{F,p}/Np),                     \tag{6}
$$
where $\rho_{F,p}$ is its number of projective roots. The small positive exponent $\xi$ will be the upper sieve exponent below, smaller than the fixed roughness and prime-factor exponents in the lower bound. The two actual norm weights and the third rough indicator are normalized by division by these probabilities. For each choice of the fixed data they have joint main scale $\asymp \xi^3$ or larger with a lower constant independent of the added good congruences, by C07/marked.md. In this statement the constants may depend on the original fields and prime data and the positive small exponent of roughness used for $G$. The exponent in the lower test can be fixed first, independently of extra good unit constraints.

Here is the bookkeeping for the asserted uniformity. At any new prime $p$ of norm $q$ where the norm output is a unit and the two plane coordinates have a fixed residue to precision $p^e$, set
$$
               \sigma_p=\prod_{\mathfrak l\mid p}(1-1/N\mathfrak l)
$$
in the cubic field of that plane. In the rough lower bound the first prime variable is automatically a unit. Multiplication by it takes the second plane lattice onto the norm plane integrally. Thus the prescribed residue costs $q^{-2e}$ before the rough normalization. It already implies the second factor is a unit, so the local rough normalization provides the additional factor $\sigma_p^{-1}$. The same holds for a marked line to exponent $e$, with additive cost $q^{-e}(1-1/q)$ before that normalization. These costs are exactly the proportions accounted for by the divided lattice volumes and finite residue restrictions. The remaining factor $\sigma_p^{-1}$ is $(1-\rho_{F,p}/q)^{-1}(1+O(q^{-2}))$. The product of all such relative errors is bounded above and below absolutely at the good places. One keeps the original first prime weight unaltered at the new unit sites and imposes the corresponding product congruence on the second variable. The comparison proofs work termwise with these extra fixed congruences since the fields stay fixed. Cauchy comparison and tail errors may have arbitrary constants depending on all the added primes, since $N$ tends to infinity last. This deals also with the narrower finite balls at each selector.

At the remaining primes omitted from (6), survival on $G$ is guaranteed by the selector, unit and marking prescriptions. Removing these primes from the small and large sifts of rough.md factors out exactly the reciprocal local survival products there, up to bounded products of $1+O(q^{-2})$. In C07/marked.md §4 the first-order single-input lower product in (4) of that note is therefore the product over the retained primes. The nonunit loss in that argument is bounded uniformly by applying the single-form upper sieve off the same set, since the normalizations cancel. Mertens in each fixed cubic field compares the full product to $1/(\xi L)$ with constants independent of the additional fixed congruences. The achievable cutoff for the true $G$ roughness is fixed by the exponent and block choices in rough.md, which use the bounded local root counts and bounded ratios of upper and lower small-polynomial masses. The latter ratios are uniform since all added fixed congruences give the same factors on both sides. In particular the number of fresh $G$ primes stays bounded independently of $M$. These arguments transfer the positive lower mass to the marked construction with any prescribed finite set above. Uncontrolled enlargement of the auxiliary Frobenius fields would be a different issue.

The ideal norm or real volume scale in C07/marked.md is read separately for each vertex choice. Since the input multipliers are archimedean-balanced within a fixed compact patch, dividing the plane volume by their ideal norms leaves the common divided volume within fixed factors independent of $M$. One uses the divided variables at their common scales. Changes of the individual logarithms by $O(L^\theta)$ do not affect any of the fixed power separations. Original lower estimates on a compact family of archimedean patches follow by using finitely many smaller patches in advance. This justifies using the same normalization on all three sides in (4).

## 6. Joint upper sieve averages

Here we verify (3) and the other bounded averages. It suffices that the expectation of any subproduct, using each edge at most once, of
$$
       \prod_{i,j=0}^1 x_{a_i b_j}\,y_{b_i c_j}\,z_{a_i c_j}
$$
be $1+O(\eta)$, uniformly even with all the coarse labels fixed. Independent additional indices are used on each vertex. We can adjust $\eta$ by an absolute factor when using this statement.

For each edge take the even Bonferroni upper block product from normprimes:eq6, applied to divisibility of its form at the retained primes up to $N^\xi$, normalized by $V_F$. The orders in block $j$ are $2K_0(j+1)$ (blocks of geometrically decreasing logarithmic lengths). This is a nonnegative upper bound for the normalized indicator. With up to twelve edges, all monomials have level at most $N^{C K_0\xi}$. Choose $\xi=c_*/K_0$ for a sufficiently small fixed $c_*$ so that every combined level and count of moduli is within the elementary lattice-counting range in the divided boxes. The lattice congruences at marked primes here are fixed, since the varying exponents were moved into the multipliers. For a given new squarefree level, ordinary box counting in residues has relative error $O_{S_*}(N^{-c})$ for some fixed $c>0$. The sum of absolute coefficients times independent residue probabilities is bounded by a fixed power of $L$: in each prime's expansion there are at most $2^{12}-1$ nonempty choices, each with probability $O(1/q)$, so the unrestricted positive expansion suffices. Thus all joint polynomial averages have the corresponding independent finite-prime expectations up to $o(1)$, uniformly in the vertices.

Within one block the sum of all individual forbidden densities is bounded. Combined survival in a block has probability at least a uniform positive constant by Mertens and by taking $Q_0$ large. The expected error from replacing the product of the twelve upper polynomials in a block by true joint survival is $\ll \exp(-c_1 K_0(j+1)\log(K_0(j+1)))$ for large $K_0$. Indeed each upper differs from the indicator by at most $\binom{D}{h}$, where $D$ counts all forbidden incidences in the block and $h=2K_0(j+1)+1$. Expand the product of $(1+\binom{D}{h})$ for the error, only on $D\ge h$. We have $D\le12D_0$ where $D_0$ counts distinct primes with at least one incidence. By independence across primes and the bounded sum of their probabilities, $\Pr(D_0\ge r)\le C^r/r!$. Even the bound $2^{12D}$ on the product gives the asserted estimate. Summing relative errors over blocks proves that the joint polynomial expectation equals joint survival times $1+O(\exp(-c_2 K_0\log K_0))$.

At a good remaining prime the probability for each individual form is $\rho_{F,p}/q+O(q^{-2})$, including the third form by the unit-direction argument of C07/marked.md §5. Distinct single-input families have overlap $O(q^{-2})$ with one another and with $G$. Within each of the three families, this bound holds except when one multiplication carries one projective root to another mod $p$. In the exceptional case use $O(1/q)$. Consequently after (6) the survival expectation is bounded below by $1-O(1/Q_0)$ and above by
$$
             (1+O(1/Q_0))\prod_{p\ {\rm exceptional}}(1+C_3/q).
                                                                    \tag{7}
$$
Here and below the constant is absolute for the fixed fields and twelve edges.

For $q\le Q_1$ in (7), at least one vertex entering two distinct edges in the same family differs. Its additional direction label varies uniformly on $U_p$ and independently across these primes. Given all the other data except these direction labels, the ratio in a root collision has at most nine possible directions. Thus the expected product over this range is $1+O(1/Q_0)$. For $q>Q_1$ use the exponent vectors, conditioning on every finite label. The probability that the exponents at the two copies of any vertex agree is $O(U^{-l})$. The total normalized polynomial expectation on this exceptional event is $O_{S_*}(L^{12} U^{-l})$ by the joint survival bound, negligible on choosing $l>13/\theta$. Away from these equalities, colliding projective ratios in the same family are nonconstant over $k$ by the private valuations. A root carried to another in characteristic zero would give a projective permutation of all three roots by irreducibility, hence an element of finite projective order, impossible by those valuations. All relevant resultants therefore have norm at most $\exp(O(U))$ and are nonzero.

For a fixed prime and fixed other vertices, vary the exponent vector at a vertex where the two edges differ. For each one of the at most nine target projective ratios any two distinct such exponent vectors differ in norm by $\gg\log q$, by the height estimate of §4 applied to the quotient of their multipliers and the fact that this quotient is not in $k$. The extra generator for the fixed labels cancels in this quotient. Packing gives probability $\ll(\log q)^{-l}$, since $q\le\exp(O(U))$. More precisely, the height constant in the last cutoff can be taken independent of the later finite generators for all sufficiently large $N$, as their heights are fixed. The implied packing constants and the positive proportion for the exponent vectors depend on the initially chosen generators but not on $Q_1$ or the later finite labels. Expanding by the largest exceptional prime, as in C07/marked.md §5, gives for the expected product over $q>Q_1$ an excess bounded by
$$
                  C_4\sum_{Np>Q_1}\frac{(\log Np)^{C_5-l}}{Np}.
$$
Choose $l$ also larger than $C_5+2$. This bound tends to zero as $Q_1$ increases, uniformly in all finite labels. Multiplying by the small-prime estimate for (7) proves the desired joint averages.

To see the parameter order explicitly, first choose $K_0$ large so the block error is negligible compared with any required fixed power of $\xi=c_*/K_0$. Choose the tolerance $\eta$ that small, then $Q_0$ and $M$ sufficiently large, and make the remaining fixed choices in §4. Finally increase $N$. The error in (4) can therefore be made arbitrarily small relative to the lower mass $\gg \xi^3$ in §5. This proves §1 under the stated inputs.

## 7. Scope and next issue

Suppose as a model there are $m$ old sign generators $x_i$ and ordinary generators $y_i$ with diagonal ramified readings on the $m$ selectors. Relative to the baseline lines, a slope change costs one old dimension on each side, with no new classes by the transverse-switch argument. The surviving coordinate indices are then $I_{abc}$. If $r$ is the required number of surviving coordinates and the two evaluation matrices at the fresh slots have many simultaneous invertible $r$-column restrictions in $E_{ac}$, then the criterion of §3 would choose these. This application is valid directly only when the criterion is determined by the $ac$ data. The four prime factors of $P,H$ occur on the other two edges, and allowing arbitrary *joint* dependence on their readings would not be justified by (4). Factors depending separately on one edge are allowed as bounded multipliers of $X,Y,Z$. Arbitrary per-coordinate alphabets at all $m$ places cannot be frozen at this stage without an additional argument. Uniformly positive probabilities in the upper and lower hypotheses must also be retained. This is a remaining rank issue. No conclusion on an actual lower Kummer lift follows from the analytic statement alone.

## 8. A sparse change with baseline ramification on all three scalar pairs

A modification suggested by C07 allows the candidate rank tests on the four prime factors of $H,P$ to use a bounded list of fixed characters, even when the number of selector sites per character grows. The local operation is now a sparse **change** instead of sparse retention. In this section replace the gate in (2) by
$$
        E_a=\{i:A_i=1\},\qquad I_{abc}=\{i\in E_a:B_i=C_i\}.
$$
All parameters and labels have the original sizes.

For fixed $a,c$ each eligible coordinate is still retained independently with probability $1/M$. The only change in the proof of (4) is the argument for making the four copies independent. At coordinate $i$ collect all eligible requests for an equality $B_i=C_{j,i}$. For two requests with the same requested value the discrepancy from independent coins costs $O(1/M)$. For distinct requested values the events are mutually exclusive, so the discrepancy costs $O(1/M^2)$ by comparison of the four marginal probabilities, probability of two successes and probability of no success. This gives a bound on the total variation error by summing over pairs of eligible requests, first accounting for coincidences of the requested value. Two different $a$ vertices both eligible at a coordinate cost $1/M^2$ in probability. For the same $a$ but distinct $c$ the probability of simultaneous eligibility is $1/M$, with an extra $1/M$ for coincidence of the requested value. Thus after summing over $m=M^2$ the total error is $O(1/M)$ as before. The conditional upper bounds from §6 apply without change.

At a good split site where $w=\gamma=u=U=0$ represent the desired ramified line $\lambda$ by $[\pi]$ with $\pi$ a uniformizer. Take inputs that are units on both quadratic components, near the two relevant simple unit projective roots of $G,H$. Write $g=v_p(G)$ and $h=v_p(H)$. Require leading coefficients of $G/\pi^g,H/\pi^h$ to be cubes. As $B=C_{\rm coeff}s^3$ and $A=D_{\rm coeff}t^3$ in the conic notation reduce to scalar cubes, the identity
$$
         N(t)^3P=R=\operatorname{Re}(A)\,G-\operatorname{Re}(B)\,H
$$
shows for $g<h$ that $P$ has valuation $g$ with leading unit a cube. Consequently $c=T=M_0=M=(h-g)[\pi]$. Use the choices
$$
                 g=\begin{cases}3&A_i=1\\1&A_i\ne1,\end{cases}
        \qquad   h=\begin{cases}6&B_i=C_i\\5&B_i\ne C_i.\end{cases}
$$
They give the ramified line $\lambda$ except when $i\in I_{abc}$, in which case all four labels are zero and the local scalar conditions are unramified.

Here is the angular construction, taking account of the multiplier shared by the two inputs in (1). Start on both local roots. The $a$ multiplier changes the $G$ angle at depth one or three with prescribed first nonzero digit. Both $b,c$ change their angles only starting at depth five. Thus the $c$ multiplier cannot affect that first $G$ digit. To produce $H$, choose $M$ distinct residue elements so that all pairwise differences are cubes after a fixed rescaling. Indeed $-1$ is a cube and the complete graph on the residue elements is colored by the three cubic classes of differences. The finite Ramsey bound follows directly by successively taking a vertex and keeping its largest monochromatic remaining neighborhood until at least $3M$ vertices have been taken. There are then $M$ vertices with the same chosen color. Rescale to compensate for the derivative at the simple root. Give $b,c$ the same list of digits at depth five (the quotient of the two multipliers enters the angle of $t$), with matching lifts to the next digit. Add a fixed nonzero sixth digit on one side so that the leading unit on a coincidence is also a cube. This gives exactly the required valuations. All choices occur on fixed input balls after the labels are fixed. Both actual tangent ratios before negation reduce to zero, giving the ordinary type $H$ local comparison when the line ramifies. This does not fix all global division-point offsets.

The actual norm values now have prescribed positive valuations at these auxiliary sites. The normalization of §5 remains valid. In the product-prime construction take the first fractional ideal fixed and put the entire new prescribed ideal in the second factor. Let $J_2=(d)J_2^0$ with $J_2^0$ in a fixed set of ideal class representatives supported away from the selectors, and $d$ balanced by units. Work in the fixed lattices on $b/d$ instead of $b$. The archimedean scale of $b$ is divided by $|N_{L_{\rm cub}/\mathbf Q}d|^{1/(3n)}$ in this weight, using a compact family of patches for its bounded normalized component ratios. At the old places the possible normalized local generator classes lie in finitely many fixed balls. The Frobenius choices must be compatible with every additional prescribed divisor over the cubic field, as always in normprimes:product. For a prescribed generator condition on $b$ modulo $p^e$ with fixed valuation $j$ in one split cubic component and $e>j$, the relative probability in the generator measure is
$$
                     q^{-3e+j}/\sigma_p .
$$
Its extra $q^j$ cancels the factor $q^{-j}$ from the lattice volume scaling of the second variable. Thus in additive coordinates on the original $b$ lattice one still uses the density $\sigma_p^{-1}$ on the specified residues. The lower model has the same density by construction. The first variable is automatically a unit there. The prescribed nonzero primitive residues follow by multiplication in the plane as in §5. This proves the same leading normalization for any number of the indicated additional fixed local orders. Comparison and progression errors can still depend on all these new fixed primes. It is essential to keep the Frobenius fields fixed and to check the product compatibility. In particular if the new primes split completely in the original required fields their added ideals do not alter those initial constraints.

When a criterion uses a bounded alphabet of readings from either of the $ab,bc$ edges, expand on these finitely many alphabet values and apply (4) with their indicators as the two additional edge weights. The centered sparse law then holds conditional on those readings in the sense of weighted averages. The number of alphabet values must be bounded independently of the block length, since the error is multiplied by that number. The next note, switches.md, explains this use for simultaneous scalar ranks.

**Restriction.** The tempting second choice $g=1,4$ on a change of $A_i,C_i$ at depth one and $h=5,2$ on a choice of $B_i$ does not work in (1). The $c$ multiplier would affect $H$ at depth one as well. A change from the common ramified line to branch-unramified while leaving the other two scalar lines ramified requires further work.
