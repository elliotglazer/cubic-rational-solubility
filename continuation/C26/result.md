# C26. Residual parameters and exact adelic test cases

Scope is the explicit cubic in C10/compact.py, with the unordered parameter denoted by $u=A/B$ in lowest terms, $B>0$. Its identification with a level-nine cubic uses C10's descent and the geometry of notes/h3-geodesic.md. The local certificates for the displayed equations are independent of that identification, of any Tate–Shafarevich hypothesis, and of the global decision argument. These are examples passing the tests. They are not counterexamples to the Hasse principle.

## Arithmetic consequences of the existing alternatives

Write $N=B^3-3A^3$ and $M=B^3-4A^3$. Impose the residual hypotheses in paper/cmaxesnine.tex, Proposition cmaxesnine:thin and exclusion of the dyadic case, and in paper/cmaxesdeep.tex, Proposition cmaxesdeep:main. In particular $1-4u^3$ has even valuation at every inert prime and is a square at three. For $v_3(u)>0$ the latter is automatic. For $v_3(u)<-1$ it follows from equality of the two signs. Then

* $1-4u^3>0$. Indeed divide out the power of three, which is even. Each inert prime occurs to even order and split primes are $1$ modulo three. The unit at three therefore has the sign of the rational number modulo three. Being a square makes this sign positive. Thus the ordering field $\mathbf Q(\sqrt{-3(1-4u^3)})$ is imaginary.
* Both $B$ and $M$ are norms of Eisenstein integers. For an inert prime dividing $B$, the valuation of $1-4u^3$ is $-3v_p(B)$, plus two at $p=2$. Thus these valuations of $B$ are even, and those of $M$ follow. Use unique factorization in the Eisenstein integers. In particular if $3\mid B$, then $v_3(B)$ is even and $A\equiv -1\pmod 3$, since $B/3^{v_3(B)}\equiv1\pmod3$ and $1-4u^3$ is a square at three.
* If $3\mid A$, the numerator condition at $p\ne3$ from C10 forces $A/3^{v_3(A)}\equiv\pm1\pmod9$. Each numerator prime with exponent nonzero modulo three is $\pm1$ modulo nine, and unit cubes are $\pm1$ modulo nine. Consequently the local condition $u/3^{v_3(u)}\equiv\pm1\pmod9$ at three forces $B\equiv1\pmod9$.

## Small parameters and local certificates

Sieve primitive pairs with $0<\max(|A|,B)\le250$ as follows. Exclude $A=0$, pairs with $A,B$ both odd, and $N$ a cube. Impose the preceding cmaxesnine and cmaxesdeep conditions, including $3\mid v_p(N)$ for $p\equiv2\pmod3$. For every split prime with $3\nmid v_p(N)$ require $4p=i^2+2187j^2$ as in C10 §5. Before the numerator and extra local-three test this leaves 132 pairs, including 22 with $3\mid B$. Including both extra tests leaves precisely
$$
             -57/64,\quad -24/73,\quad -72/163,\quad -192/73.
$$
These are the results of the stated arithmetic filters, without applying any exclusions for extra geometry. Use `python3 -B sift.py 250` then `python3 -B refine.py 250`. The two scripts use trial division by primes through $\lfloor\sqrt{5H^3}\rfloor$ for height $H$, which suffices for the relevant integers, and an exhaustive positive $j$ test. The sieve includes no probabilistic primality test. At height 500 the stronger filters leave 18 pairs, including eight with $3\mid B$.

**Proposition.** All four cubics from C10/compact.py above are smooth over $\mathbf Q$ and have points at every completion.

**Proof.** The following finite integer certificate is in `points.py`, using `certify.py`, `local.py` and `forms.py`. Run `python3 -B points.py` in this directory. Let $F$ be the primitive integer cubic after replacing $(X,Y,R,W)$ by $(Bx,B^3y,z,B^3w)$, and multiplying by $B$. Form the $56\times80$ matrix of all products of partial derivatives with monomials of degree three, in the degree-five monomial basis. Obtain one square minor from greedy independent columns modulo 10007 in each of the forward and reverse orders. Compute both determinants over the integers by fraction-free elimination. They are nonzero, proving smoothness in characteristic zero. For every prime outside the gcd of the two determinants all degree-five monomials are in the ideal of partial derivatives, so the reduction is smooth. Chevalley–Warning supplies a nontrivial residue zero there and Hensel's lemma lifts it.

For the gcd, strip the primes of $ABNM(B-A)(B^2+AB+4A^2)$, using trial division. For the four cubics respectively the remaining integers are $1,1,1,90902660659=19\cdot263^4$. Both extra primes in the fourth case have full rank in degree five. At every stripped prime the script produces and directly verifies a smooth residue zero, sometimes after an invertible rational coordinate change and removal of content. Only the verified witness is used. For example at $-57/64$, at three use $(x,y,z,w)=(3x',y',z',-y'+3w')$ and the residue vector $(1,0,1,0)$ for the primitive transform. At two use $(1,0,0,0)$ without changing variables. At $19$ use $(1,17,0,0)$ and at $p=11,157,1597,3361,817723$ use $(1,0,r,0)$ with $r=10,154,524,7,635323$ respectively. Smoothness of these zeros suffices. Real solubility follows by odd degree. ∎

The local search helper may return an undecided outcome in other examples. No negative conclusion here relies on that helper. The next checks concern the line image and Brauer group, and whether the extra polynomial $(B-A)(B^2+AB+4A^2)$ has arithmetic significance.

## The line group and the Brauer test

**Proposition.** For each of the four explicit smooth cubics, the image on the lines over $F=\mathbf Q(D,\zeta)$ with $D^2=12u^3-3$ is the Heisenberg group $H_3$ of order 27. The full rational line image has order 108. Every geometric line belongs to one orbit and $\operatorname{Br}(X)/\operatorname{Br}_0(X)=0$. Thus these are genuinely everywhere locally soluble examples with no Brauer–Manin obstruction. The result does not rely on period identification.

**Details of the grid certificate.** Put $z=(1-D)/2$, $t=(3+D)/(3-D)$, $d=6u/(3-D)$. Use
$$
 w=\zeta\frac{d-\zeta^2(t-1)}{d-\zeta(t-1)},\quad
 q_i=\zeta^i q_0,\qquad q_0^3=z(d/t)^3.
$$
Here $q_0$ labels a root, unrelated to the coordinate multiplier called $q_0$ in C10 §7. Write $m=1+w+1/w$, $f=(w+1)/(w^2+w+1)$, and
$$
 p_i=(1-q_i-1/q_i)/3,\qquad
 x_i^2=w^2(p_i-w f)/(p_i-f).
$$
The product of these three squares is $w^6$. Choose $b_i^6=x_i^2$ with $\prod b_i=w$ and take $x_i=b_i^3$. The C10 §7 change to $(a,x,y,o)$ and the substitution
$$
 T_i=y+\frac{x+(m+3)y-o}{m(r+1)}q_i+
       \frac{r(x+(m+3)y)+o}{m(r+1) q_i},\quad
 P_i=\frac{x_i}{w}\left(\frac{m+1}{w+1}-mp_i\right)(1+mp_i)T_i
$$
with $r=q_0^3$ give (1) of notes/h3-symmetric-grid.md up to the scalar of C10 §7. This comparison is checked directly in `exact.py`, which uses rational arithmetic in the tower adjoining $D,\zeta,q_0$, with $B_i=P_i/x_i$ and $h_i=x_i+1/x_i$. For example $h_i P_j P_k=w^3(1+1/x_i^2)B_jB_k$, so the symmetric equation requires no square root. All twenty evaluations with four nonnegative integer coordinates summing to three agree exactly. They determine a homogeneous cubic, since the simplex grid interpolates all polynomials of degree at most three on the affine hyperplane of sum three, by the falling factorial basis. The changes are invertible. The nonzero factors and $\prod x_i^2=w^6$ are checked exactly, and distinctness of the three $q_i$ makes the last Fourier matrix invertible.

For a cyclic triple $(i,j,k)$ with indices modulo three, set $H(s)=s+1/s$, $E(s)=s-1/s$, $t_i=2P_i+h_kP_j+h_jP_k$, and define
$$
\begin{aligned}
 d_0&=h_k-H(x_i/x_j),& f_0&=h_k-H(x_ix_j),\\
 d_0 U&=E(x_i)t_i-E(x_j)t_j-E(x_i/x_j)t_k,&
 f_0 V&=E(x_i)t_i+E(x_j)t_j-E(x_i x_j)t_k .
\end{aligned}
$$
For any $s,t'\in\mathbf F_3$ let $g=(b_i/b_j)\zeta^{s-t'}$, $h=b_i b_j\zeta^{s+t'}$. Our line $\ell_{ij}(s,t')$ has equations
$$
 a+\frac{t_k+U}{2g}+\frac{g(t_k-U)}2=0,
 \qquad
 a+\frac{t_k+V}{2h}+\frac{h(t_k-V)}2=0.
$$
These lie on the cubic by the product identity of notes/h3-symmetric-grid §§2–3. Explicitly, the product of the first three forms, indexed by $s-t'$, is
$$
 a^3-3a(t_k^2-U^2)/4+
 \big[H(x_i/x_j)(t_k^3+3t_kU^2)-E(x_i/x_j)(3t_k^2U+U^3)\big]/8.
$$
Subtracting $f_0$ times the analogous product of the second forms from $d_0$ times this one gives (1) multiplied by $E(x_i)E(x_j)$, by expansion.

The nonvanishings, ranks and incidences in these formulas have the following small finite certificates. Use `python3 -B grids.py`. Each row gives the reduction prime and the choices for $(\zeta,D,q_0,b_0,b_1,b_2)$.

| $u$ | prime | choices |
|---|---:|---|
| $-57/64$ | 6073 | 4230, 1659, 1773, 3376, 2691, 3450 |
| $-24/73$ | 1879 | 488, 1687, 921, 1361, 1686, 1063 |
| $-72/163$ | 12967 | 5717, 196, 9252, 8273, 702, 4571 |
| $-192/73$ | 2713 | 1501, 1508, 858, 2267, 1227, 2540 |

These choices lift by Hensel: choose the roots successively, with $b_2=w/(b_0 b_1)$. The matrix taking the $P_i$ to $t_i$ has determinant $-2(\sum h_i^2-h_1h_2h_3-4)\ne0$. With variables $(a,t_0,t_1,t_2)$, each pair of equations has rank two. On stacking the equations of two different lines one gets rank three for the predicted intersections and four otherwise. Within one chart the predicted intersections have both labels different. Between different charts they have equal labels at the common index. Hence all 27 lines are distinct in characteristic zero and all predicted skew pairs remain skew there. Since each line on a smooth cubic meets exactly ten others and there are only ten remaining possibilities here, all predicted intersections are actual intersections. This last count also follows from the line pairing in paper/definitepair.tex, Lemma definitepair:model. The graph therefore identifies our marking with that lemma's $\ell_{ij}(s,t')$. In particular the graph identification suffices for the action on the Picard lattice. Indeed the lines generate it and their relations are the kernel of their intersection matrix.

**Galois image.** On $G_F$ the $q_i$ are cyclically permuted. For the same cyclic permutation $\pi$, write
$$
 b_i\longmapsto \epsilon_i\zeta^{v_i} b_{\pi(i)},\qquad
 \epsilon_i\in\{1,-1\},\quad\prod\epsilon_i=1,\quad\sum v_i=0.
$$
Then $x_i,h_i,P_i,t_i$ transform with signs $\epsilon_i$ and the same permutation. In the chart $(i,j,k)$, $d_0,f_0,U,V$ all transform with sign $\epsilon_k$. Substitution in the line equations gives cyclic permutation of the charts and addition of $(v_i,v_j)$ to the two labels. This is a subgroup $S$ of the standard $H_3=\langle A,p\rangle$, where $A$ denotes sum-zero rotations and $p$ the cyclic permutation in definitepair:sylow. The chart permutation reads the Kummer character of $z$.

Here $D^2$ is negative and $M/B^3$ is nonsquare, by the factorizations above, so $F/\mathbf Q$ is biquadratic. The characters of $z,1-z$ over $F$ are independent. Indeed a prime dividing $N$ to the first power exists in every example. The two local branches there have $D\equiv\pm1$, so $z(1-z)=N/B^3$ gives the two valuation vectors $(1,0),(0,1)$. The kernel of the line action over $F$ is normal over $\mathbf Q$, hence the two characters, interchanged up to sign by conjugation, both factor through $S$. Thus $|S|\ge9$. If $|S|=9$, it is an index-three subgroup of $H_3$, hence contains its center $I$, the simultaneous scalar rotation. The kernel of the chart permutation on $S$ is exactly $I$. It must be stable under rational conjugation: its two nonidentity elements are the only elements of $S$ having no fixed vector on the rational root lattice. Indeed scalar rotation fixes none, whereas each other nonidentity element has a cyclic coordinate permutation with multipliers of product one. This contradicts independence of the two conjugate characters. Hence $S=H_3$. It acts regularly on the 27 lines. Its abelianization has the two displayed characters as a dual basis. The two rational signs act on that basis by simultaneous negation and interchange, faithfully. Thus the full image $G$ has order 108.

**Brauer group.** Let $\mathcal D=\operatorname{Pic}\bar X$, $H=-K_X$, $R=H^\perp$, $\Lambda=R^*$, $V=R/3\Lambda$. Use the intersection and action formulas in definitepair:model. Then $\mathcal D^S=\mathbf ZH$ by the scalar rotation, and
$$
 V^S=\langle e_1+e_2+e_3,\ z_d\rangle,\qquad z_d=\lambda_d e_1.
$$
On this fixed space the map $v\mapsto (g\mapsto (v,\eta(g))_d)$ identifies $V^S$ with $\operatorname{Hom}(S,\mathbf F_3)$, where $\eta(g)=g\ell-\ell$ for the projected first line. Indeed $\eta(p)=-h\bmod z_d$ pairs nontrivially with $z_d$ and the value on $r_{(1,-1,0)}$ pairs nontrivially with the sum of the three $e_i$ but trivially with $z_d$. The map is equivariant under the full normalizer, since changing the line changes the cocycle by a coboundary, annihilated in these pairings. The element over $D\mapsto D,\zeta\mapsto\zeta^{-1}$ therefore negates $V^S$, giving $V^G=0$.

A fixed class of $\mathcal D/3\mathcal D$ cannot have nonzero degree modulo three. Subtracting its integral degree times a line and projecting to $V$ would make that multiple of $\eta$ a coboundary on $S$, contrary to the displayed pairings. Degree zero modulo three is $R/3R$, by subtracting a multiple of three times a line. The kernel of its projection to $V$ is generated by $H\bmod3$, since $3\ell=3L-H$. Consequently $(\mathcal D/3\mathcal D)^G$ is just the reduction of $\mathcal D^G$, and the Bockstein gives $H^1(G,\mathcal D)[3]=0$. Inflation-restriction to $S$ gives an injection of $H^1(G,\mathcal D)$ into a three-primary group, as $H^1(G/S,\mathbf ZH)=0$. Thus $H^1(G,\mathcal D)=0$. The geometric Brauer group vanishes by geometric rationality, and the Hochschild–Serre edge injection proves the assertion. This part also applies to any smooth specialization satisfying the same marked-chart and independent-sign hypotheses with independent $[z],[1-z]$. ∎

## Correction to the dyadic alternative

The first paragraph on p-adic valuations in the proof of paper/cmaxesnine.tex, Proposition cmaxesnine:dyadic (lines 315–325), has an error. For a dyadic unit $u$, put $h=v_2(1-3u^3)>0$. With the paper's own definitions,
$$
 (\lambda+D)(\lambda-D)=\lambda^2-D^2=-12u^3,
 \qquad D^2=-3+12u^3,\qquad \lambda^2=-3.
$$
The valuation of the product is exactly two, whereas the proof uses $2+h$. Both factors have valuation one, since $D\in\mathbf Q_2$ is odd and $\lambda=1+2\zeta$. Thus $X=(\lambda+D)/(\lambda-D)$ is a unit, as is $s_0=27X^3$. Both elliptic invariants from paper/cmaxesell.tex are integral. It is the ratio $(1-D)/(1+D)$ that has valuation $\pm h$. The claimed multiplicative reduction and parity switch do not follow.

In fact the compact cubic is dyadically soluble for every odd unit $u$. Its coefficients are all even. In the model divided by two, if $u\equiv3\pmod4$ take $(1,0,1,0)$; if $u\equiv1\pmod4$ take $(1,0,0,1)$. Evaluation on the polynomial in compact.py gives zero modulo two with a nonzero partial derivative. This last statement uses $u\bmod4$ only. In particular a dyadic local obstruction does not repair the error.

Reinstating odd coprime pairs leaves the four examples at height 250 unchanged. The first two additional odd pairs are
$$
 -513/325,\qquad -171/919,
$$
with $N=2^6\cdot6864769$ and $2^6\cdot12361753$, respectively. Both have $h=6$. Run `python3 -B odd.py` to enumerate all candidates with odd numerator and denominator through height 919 and check the same smooth, adelic, line and Brauer certificates as above. The extra factors after stripping the two gcds are 7 and 49 respectively, with the corresponding matrices full rank modulo seven. The line certificates use primes 1123 and 1279, with choices $(1089,1015,318,446,151,837)$ and $(774,405,1199,118,679,1227)$. As before, these examples are not asserted insoluble over the rationals.

## A parity obstruction for every scalar twist over the ordering field

**Proposition.** Assume the arithmetic model and normalization of paper/cmaxesell.tex in the case $(H_3,3,9,1)$, including the unimodular surface $W^\circ$ with normalized eigencurves as in that paper, with its original untwisted form defined over $k=\mathbf Q(D)$ as in cmaxesnine:dyadic. Suppose
$$
 q=1/(1-3u^3),\quad D^2=-3(1-4u^3),\quad
 1-4u^3\in\mathbf Q_3^{\times2},\quad
 3\mid v_p(1-3u^3)\text{ for every }p\equiv2\pmod3.
$$
These apply in the residual range of cmaxesnine:thin and cmaxesdeep:main, without discarding dyadic units. Assume also $D^2<0$, as proved above for the residual case. Let $k'/k$ be any finite extension, and $T\in k'^\times$ be any cubic twist, the same on the entire surface. Then
$$
                  d_{k'_v}(W^\circ_T)\equiv0\pmod2
                    \qquad\text{at every place }v .
$$
In particular the combined first Selmer dimensions modulo torsion have even parity by the Greenberg–Wiles formula in paper/prymparity.tex, Lemma prymparity:index. Under that lemma's finiteness input for the three-primary Tate–Shafarevich groups of the surface and its sign twist over $k'$, the Mordell–Weil rank of the mixed surface is even, also on any isogenous lattice.

**Proof.** Write $L=k'_v$, $A=W^\circ_T$, and $d_L$ for the index of $\lambda:A^\chi\to A$ in prymparity:index. At a complex place it is $-2$, and there are no real places. At any finite place containing $\zeta$, the sign splits and one is computing the index of an endomorphism. Its square is $-3$, so the index is zero off three and $[L:\mathbf Q_3]$ at three by additivity under composition and the formal group index for multiplication by three in dimension two. The latter degree is even. Every place at three is of this type since $\sqrt{1-4u^3}\in\mathbf Q_3$ and $D\in L$.

In the remaining case $K=L(\zeta)$ is unramified quadratic, over $p\equiv2\pmod3$. If $v_p(u)>0$, then $1-4u^3$ is already square over $\mathbf Q_p$ (at two it is 1 modulo eight), impossible since $D\in L$. Hence $v_p(u)\le0$. We claim that $q$ is a cube in $\mathbf Q_p$, and
$$
       X=(\lambda+D)/(\lambda-D)\in\mathcal O_K^\times,
       \qquad Y=(1+X)/\sqrt[3]q\in\mathcal O_K.
$$
The cube statement follows from the valuation hypothesis since cubing is invertible on the rational unit group. For $v_p(u)=0$, at odd $p$ both $\lambda\pm D$ are units by their product and integrality, and at two both have valuation one by the correction above. In either case $1+X=2\lambda/(\lambda-D)$ is a unit and $v_p(q)\le0$. For $v_p(u)=-b<0$, the normalized valuation of $D$ is $v_p(2)-3b/2<0$; both $\lambda\pm D$ have this same valuation. Thus $v_p(1+X)=3b/2$, $v_p(q)=3b$, and $v_p(Y)=b/2$.

After the scalar normalization of cmaxesell.tex over $K$, including undoing $T$, the surface $A_0$ is isogenous by degree four to the product of the elliptic curves
$$
                  y^2+3wxy+y=x^3,\qquad w=Y,\ Y/X.
$$
Indeed $Y^3=1+X^3$, and the equations use the specified rational kernel generator in the tangent form, as in cmaxesell.tex after adjoining the cube root of $q$, which is already present locally. Both curves have good reduction: their discriminants are $27X^3,27/X^3$. They have full rational three-torsion over $K$, by the explicit points $(0,0)$ and $R$ in that paper or the two trivial unipotent characters. Consequently $A_0$ has unramified three-adic Tate module and $A_0[\lambda]$ is rational over $K$.

The difference between $A_K$ and $A_0$ is a scalar twist by a character in $\mu_6$. If it is unramified, the Tate module of $A$ over $L$ is unramified, since $K/L$ is unramified. Both $A,A^\chi$ have good reduction, so $d_L(A)=0$ by the unramified Kummer formula (or finite reduction of the isogenous pair). If the inertia image contains $-1$, there is no rational three-power torsion over $K$. Otherwise the nontrivial inertia image has order three, so the inertia-fixed three-power torsion is precisely $A_0[\lambda]$, since the difference from a nontrivial cube root to one is a unit times $\lambda$. The remaining scalar action on this kernel is either trivial or by a sign, giving respectively nine or one rational points. In all ramified cases
$$
 d_L(A)\equiv v_3\#A(K)[3^\infty]\equiv0\pmod2.
$$
For the first congruence compute the index on finite three-primary torsion since $p\ne3$. Its parity is the sum of the torsion lengths for $A(L)$ and $A^\chi(L)$, i.e. the length over $K$ by quadratic decomposition. This proves the proposition. ∎

Thus a proof by forcing odd rank on this mixed surface after splitting the two pure axes cannot work in the residual range, even with arbitrary local choices. The obstruction leaves open the options of forcing positive even rank or retaining the exchange throughout the Selmer construction.

## Sieve cross-check and a positive numerator

The sign range for $3\mid B$ in an early version accidentally skipped positive $A\equiv-1\pmod3$. The corrected `sift.py` takes both signs. The preliminary count of 132 above is after correction, with 134 before dropping odd pairs. I independently checked the complete sets of pairs at height 250 with `recheck.py`, by factoring the candidates directly and imposing the local conditions without either sign shortcut. This again gave the same four final pairs. All local and Galois certificates above were rerun. The farther example $8/279$ with $3\mid B$ passes all local and Brauer tests. Use `larger.py` for its line and smoothness checks. These counts concern exactly the listed filters, before dropping the cases of cmaxes:inert with ramified dyadic sign; a positive even valuation alone does not exclude that ramification.

## A rational family passing every local test

Here is a way to satisfy both of C10's norm conditions without a search for witnesses. For coprime odd integers $m,n$, $3\nmid m$, $m\equiv n\pmod5$, put
$$
 A=9n^3,\qquad B=\frac{m^3-54mn^2-27n^3}{10},\qquad
 u=\frac{90}{s^3-54s-27},\quad s=m/n.
$$
Use the same sign change on $A,B$ if necessary to make $B>0$.

**Proposition.** For every such parameter on the smooth open locus of C10 §9, $G_u$ has points at all completions. Infinitely many have order-108 line group and trivial Brauer quotient. The generic cubic over $\mathbf Q(s)$ has index three.

**Proof.** Integrality and $\gcd(A,B)=1$ follow from the congruences; in particular $5\nmid n$. The non-three numerator exponents are multiples of three and $B\equiv\pm1\pmod9$. For a split prime $p\mid B^3-3A^3$, work modulo $p$. The element $a=B/A$ satisfies $a^3=3$. In this cubic algebra the following is an exact identity:
$$
 \begin{aligned}
 z_*&=(3-2a)(3+3a+a^2)^3=27+9a+27a^2,\\
 18^3/z_*&=81a-27a^2,\\
 s^3-54s&=27+90a=z_*+18^3/z_* .
 \end{aligned}
$$
The first two equalities hold already over $\mathbf Q(\sqrt[3]3)$; the last uses the chosen parameter. Let $Z_*^3=z_*$ over the residue algebraic closure. The three roots of the displayed cubic in $s$ are
$\zeta^j Z_*+18/(\zeta^j Z_*)$. Hence one cube root of $z_*$ satisfies the quadratic $T^2-sT+18=0$ over the residue field. Its cubic cannot be irreducible, so $z_*$ is a cube. Since $N_{\mathbf Q(\sqrt[3]3)/\mathbf Q}(3+3a+a^2)=36$, the element $3-2a$ is a cube as well. By C10 §§4–5 this is the last necessary test, and by §9 it suffices in conjunction with the numerator tests. Notice that the argument enforces splitting even at split primes occurring to order divisible by three.

For the infinite Brauer assertion take $n=1$, $m=361+480k$, writing $B=4b$ so $b=(m^3-54m-27)/40$. Restrict further to $k=64+2\cdot547^2j$ with $j\ge0$. Then $b\equiv3\pmod8$ and
$$
 N=64b^3-2187\equiv312\cdot547\pmod{547^2}.
$$
Indeed the dependence of $b\bmod8$ on $k$ has period two, by expansion. Now $1-4u^3=(16b^3-729)/(16b^3)$ is positive with dyadic unit part $5\pmod8$, hence nonsquare. The prime 547 gives independent grid characters by the valuations in the line-group argument. The same line and Brauer calculation therefore applies away from finitely many chart exceptions. The nonvanishing, distinctness and skew-incidence conditions are open; changes of the auxiliary roots permute the labels. The earlier exact examples show these conditions are nonempty on the rational $u$-line. This proves the infinite assertion with no prime-value hypothesis.

At infinity on $\mathbf Q(s)$ one has $u=90s^{-3}+O(s^{-5})$. In C10 §8 coordinates the form is
$$
 N_{H/\mathbf Q}(U)+uG_1(U,W)+u^3G_3(u;U,W),\qquad
 H=\mathbf Q(\zeta_9)^+,\quad G_1(0,1)=-1.
$$
In any finite extension of degree prime to three choose a completion above infinity with local degree prime to three. Its residue field $l$ has degree prime to three, so the residue norm is still a cubic field norm. For a putative primitive point the three coordinates of $U$ vanish on reduction and $W$ is a unit. For a uniformizer $\pi$, write $s^{-1}=c\pi^e$, $c$ a unit. The norm valuation must be $3e$, hence $U$ has exact valuation $e$. The leading equation gives $90\in N_{Hl/l}((Hl)^\times)$, after absorbing $(\bar c \bar W)^3$. Taking norms to $\mathbf Q$ is impossible because two is inert in $H$ and $v_2(90^{[l:\mathbf Q]})=[l:\mathbf Q]$ is prime to three. Thus the generic index is divisible by three and equals three by the hyperplane degree. This last argument persists for **any nonconstant rational substitution** $s=s(t)$ having a pole with residue field of degree prime to three. It says nothing against points for individual rational values of $s$. ∎

### The stronger inert-prime and three-adic restrictions

The preceding infinite Brauer assertion alone does not ensure all hypotheses for the surviving arithmetic case in the compilation. The stronger tests really can coexist with the displayed parametrization, as witnessed by
$$
\begin{array}{c|r|r|r}
 (m,n)&u& B^3-3A^3 & (B^3-4A^3)/(4\cdot31)\\\hline
 (-391,9)&-6561/5808592 &195980390632444820131&1580487023507051263\\
 (-427,13)&-19773/7401700 &405503363354953128751&3270188476497041707 .
\end{array}
$$
Both entries of each of the last two columns are primes congruent to one modulo three. The denominators factor as $2^4\cdot363037$ and $2^2\cdot5^2\cdot74017$, with the displayed large factors split primes. Thus all inert valuation tests, including the dyadic test on the quadratic sign, hold: at two if $b$ is the odd part of the denominator, the unit part of $D^2$ is $3 A b\equiv1\pmod4$ up to squares. The sign is unramified. Both have $v_3(u)>0$, and their two signs and two grid characters are independent. `progression.py` verifies the prime claims by exhibiting an element of order exactly $p-1$ with full trial-division factorization of $p-1$ (the last cofactor below $10^{10}$ after stripping all primes through $10^5$ is prime). `larger.py` verifies smoothness at 5 and 7 respectively and the marking and line calculations, using reduction primes 991 and 1429. This certifies the explicit arithmetic facts, without asserting that no other exceptional argument in the compilation could apply.

**Conditional infinitude for the stronger tests.** On $n=1,m=361+480k$, omit the restriction modulo $547^2$. Assume Schinzel's Hypothesis H just for
$$
       b,\qquad 64b^3-2187,\qquad 16b^3-729 .
$$
These are integral polynomials in $k$, with positive leading coefficients and respective degrees $3,9,9$. To check irreducibility, put $f=m^3-54m-27$. The three polynomials $f,f^3-2187000,f^3-2916000$ are irreducible modulo seven, and $k\mapsto m$ is invertible there. The script checks for degree $d$ that $T^{7^d}=T$ in the residue algebra and the gcd with $T^{7^{d/3}}-T$ is one. For primes $2,3,5,7,11,13,17,19$ the choices $k=0,0,3,0,1,0,0,0$ respectively make the product nonzero modulo the prime. For primes above 21 the leading coefficient is a unit and the product has degree 21. Thus the polynomials are jointly admissible. On a large simultaneous prime value all three primes are $1\pmod3$, while $b\equiv3\pmod4$, so the only inert prime appearing in the two norm tests is two, with the proper even valuations and unramified sign. The distinct primes $b,16b^3-729$ give nonsquare $1-4u^3>0$ and the prime $64b^3-2187$ gives independent grid labels. This proves the conditional infinitude with all the displayed restrictions. It is not a claim of unconditional infinitude for those stronger restrictions, or a claim of global rational points.

The exploratory scripts `ell.py`, `pencil.py`, `triple.py` and `pencil_sift.py` led to this parametrization; only the exact identities and the indicated certificates above are needed for the assertions.

## Brauer strengthening and the first cubic extensions

In fact $H^1(H_3,\mathcal D)=0$ already. This strengthens the Brauer assertion to **every** finite extension of degree prime to three in the order-108 examples. It also identifies exactly where new Brauer classes can first enter when the positive field is enlarged by a cubic extension.

For the first claim the preceding degree argument works unchanged on $S=H_3$. Set $u_d=e_1+e_2+e_3$, $z_d=\lambda_d e_1$, $\ell=(e_1-e_2)/\lambda_d$, $\rho=r_{(1,-1,0)}$. The only invariant candidates in $V$ are the span of $u_d,z_d$. In $R/3R$ their lifting failures are
$$
 (p-1)z_d=3\ell,\qquad
 2(\rho-1)u_d=-3(e_1+e_2)-3\ell,\qquad
 (p-1)u_d=0,\qquad (\rho-1)z_d\in3R .
$$
They follow from $2\zeta_d=-1+\lambda_d$. The class $3\ell$ is nonzero modulo $3R$ and lies on the invariant line generated by $H$; modifying the lifts in this line changes none of the failures. Thus neither independent candidate survives and $(\mathcal D/3\mathcal D)^S=\mathbf F_3 H$. As $S$ is a three-group this proves the first claim by Bockstein. Any subgroup of index prime to three in the order-108 image contains the normal Sylow $S$. Inflation-restriction and $\mathcal D^S=\mathbf ZH$ prove the strengthening.

For comparison over the positive field with image $S$, each of the four index-three subgroups $A'\le S$ has $H^1(A',\mathcal D)\cong\mathbf Z/3$, and their common scalar subgroup $I$ has $H^1(I,\mathcal D)\cong(\mathbf Z/3)^2$. Here are direct checks. The restriction of the mark to $I$ is not a coboundary since $\eta(r_{u_d})$ pairs nontrivially with the fixed vector $e_1-e_2$ modulo $3\Lambda$. This excludes invariant classes of nonzero degree modulo three for all groups containing $I$. On $I$, the fixed vectors of $V$ are the plane of sum-zero middle coordinates plus $z_d$. In $R/3R$, the vectors $u_d,z_d$ lift as invariants, since $(\zeta_d-1)u_d\in3R$ and $(\zeta_d-1)z_d\in3R$. But $e_1-e_2$ fails by $2(\zeta_d-1)(e_1-e_2)\equiv-3\ell\bmod3R$. Therefore $I$ has two independent Brauer generators by Bockstein, and the group is killed by three by restriction to the identity. Each $A'$ adds one noncentral generator to $I$. On the two lifts its changes lie in $3\Lambda/3R$, since they are invariant under $S$ in $V$. The changes are linear functions on $S/I$, by triviality on this target, and their matrix on $p,\rho$ is nonsingular by the displayed identities. Exactly one independent combination therefore survives on $A'$, and it restricts to a nonzero element on $I$. Since the three-torsion injects on restriction into a group killed by three, the whole group is killed by three. In particular the images of the four cyclic groups in the two-dimensional scalar group are the four distinct projective lines. Over number fields these cohomology computations give the Brauer quotient by Hochschild–Serre and the vanishing of $H^3(k,\overline k^\times)$, as invoked in paper/cyclicsplit.tex.

## Further arithmetic results in this directory

These use the level-nine identification, the signed lattice and the residual hypotheses specified in each file.

* `discriminant.md` gives the exact discriminant of the compact equation and the rational scalar normalization, with `resdisc.py` as the exact interpolation certificate.
* `rm.md` gives a half-rank parity formula for a norm-one scalar and the mixed surface. It also determines the compulsory nontrivial scalar choices at the numerator places and verifies local choices at the poles and deep denominator.
* `denom.md` gives the exact three normalized local classes at denominator valuation two over the two base completions, and a valuation obstruction valid in arbitrary prime-to-three local degree. The checks are `denomcheck.py` and `denomore.py`.
* `explicit.md` gives two explicit conjugate global twists over the ordering field putting the mark in the first Selmer group without a finiteness hypothesis.
* `tworanks.md` shows that, on one further scalar over a totally real field of degree prime to three at most twenty, the mark can be made first Selmer and the mixed surface and distinguished elliptic factor can both have odd rank. Only the rank conclusions require three-primary Tate–Shafarevich finiteness. This supplies no positive rank yet for the exchanged pair and does not show the mark is globally Kummer.
* `pair.md` strengthens the preceding result by a simultaneous specialization with explicit nontorsion points giving the marked first readings on the exchanged pair. On one twist in degree $2nd$ with $d=8$ or $20$, $n$ a sufficiently large prime, all three rational factors have positive rank under the stated finiteness conditions and the mark is in the first Selmer group. The last section reduces the multiplicity of active local places. The actual global mark still requires a stopping argument on this same twist.
* `centers.md` moves the projection center in `pair.md` so that every active pole congruent to one modulo nine can use two nontrivial scalar classes. At active poles congruent to four or seven, a residue invariant fixes the reduction on the good exchanged axis at the remaining isolated trivial branch of this construction.
* `degrees.md` improves the preceding construction to total degree at most 320, still prime to three and disjoint from prescribed finite data. The denominator branch uses the closer three-adic comparison and total degree 128.
* `auxiliary.md` allows the two signs of the designated support prime to be selected independently, realizes prescribed ramified scalar pairs at extra ordering-inert primes, and gives equal second good-axis readings at all remaining active pole pairs.
* `matching.md` reduces the total degree to 128 uniformly. The final quadratic projection is nonsplit at exactly one of the sixteen auxiliary three-adic roots over the two cubic factors. Its mixed index is odd. On each cubic factor the local length-two differences for the exchanged pair are restrictions of one choice. This is only the local part of a primary correction.
* Section 5 of `matching.md` further reduces the degree to 64, using the final quadratic step also at the rational three-adic completion. For compatibility of the extra primary correction there one uses the calculation in C10/lower.md §3.
* `hessian.md` constructs a different version with a split nodal tangent section at the auxiliary marked point after a field extension of degree at most 1280. It retains all of `pair.md` on that field. The resulting parameter line has an admissible rational base value and one degree-nine scalar boundary orbit, for the central splitting construction in C10.
* `reparam-sign.md` proves the two independent output-sign adjustments in C10’s proposed single-orbit reparameterization, conditional on the root field retaining both signs and on the indicated unramified lift properties.
* `higher.md` gives a generic step from length n to n+1 after reparameterization and moving, if the original family has a length-n Selmer specialization. It proves vanishing of the constant and geometric lifting obstructions and the compatibility of old local corrections with the inflated dual tests. Local arithmetic for the new specialization remains separate.
* `clean.md` proves a root-field control lemma for the next precision, and `transfer.md` gives the conditional paired-prime specialization with an explicit residual angular test. `test.md` reduces this test at the first higher step to two operators. One obstruction vanishes by a divided self-pairing on the exchanged pair, and the other can be varied locally when there is an active pole congruent to four or seven modulo nine. All inputs of C10/primary.md, including the strengthened probe prescriptions, are assumed.
* `offdiag.md` constructs two cochain primitives and gives the simultaneous transfer problem for an extra first class when every active pole is one modulo nine. C10/companion.md treats the independence of the extra pairing test.
* `induction.md` combines the preceding arguments into an induction for every prescribed **finite** Selmer precision, conditional on the stated geometric and arithmetic inputs. This keeps both odd indices and the actual exchanged-pair points on a single twist for that precision. Neither field nor twist has been fixed independently of the requested depth. A stopping theorem is still required.
* `oneprime.md`, `simultaneous.md`, `mixedstop.md` and `mixedzero.md` concern simultaneous terminal switches of the separated factors on a single-orbit scalar family. The final prime-value input for that method is additional to the paper. `bounded.md` gives a bounded-excess alternative without that extra input.
* `quadratic.md` gives a different exchanged-pair point and scalar, using four linear prime outputs and a fifth obtained under the norm from the ordering field. It treats the resulting analytic conditions using the existing prime machinery, conditional on the inputs stated there.
* `five.md` gives the exact first dimensions for all three separated factors on one five-output scalar. Under the stated finiteness and parity assumptions this gives vanishing of all three separated three-primary Tate–Shafarevich groups. `fiveprimary.md` and `relations.md` impose a length-two Selmer lift of the original line mark on the very same specialization, treating both numerator and denominator, including the denominator branch with numerator minus one. These results use the active-place hypothesis, automatic for the residual denominator by C19/no-active.md. They do not yet identify the mark with a global point.
* `projected.md` adds selected first classes and an exact scalar calculation for the numerator case. With C19/ternary.md it gives a first Kummer on the principal neighbor, with three-primary Tate–Shafarevich groups killed by the first isogeny there. `secondlocal.md` proves a secondary lifting criterion on the original fivefold assuming the projected two-layer class on that neighbor is Kummer through both layers. `denomsecondary.md` gives the corresponding construction and comparison for a denominator with a prime dividing its numerator, using C10/denomternary.md.
* `odd.md` treats the residual denominator with numerator minus one by a different field and normalization from C10/denomeighteen.md. It gives the two-layer original lift with the mixed opposite primary rank two, already over the rationals for three or more active primes and otherwise over a quintic. The remaining obstruction on the original fivefold is not settled by these statements.
* `allzero.md` constructs a different pair of primary matrices for three active primes on the denominator with numerator minus one. The second putative upper class is excluded by an explicit ramified calculation. `rankeight.md` gives a finite symplectic countermodel to one inference of larger rank and gives the alternative for the justified rank-four version under the stated inputs. The length-three lift there is equivalent to vanishing of the opposite point dimension, and a four-dimensional terminal image remains even in that case.
* `reciprocal.md` proves a divergent reciprocal count of the monomial-exponent triples considered with C19. The growing degree of the field and the corresponding growth of the local tests are separate obstructions, discussed in C19/monomial-obstructions.md.
* `sections.md` excludes a simultaneous generic distinguished point on a scalar with one conjugate pair of branch forms supporting the exchanged-pair point. It also gives the full geometric obstruction for the ordinary five-output conic by computing its other two elliptic quotients. This imposes no upper bound on the rank after arithmetic specialization.
* `orderedmixed.md` treats the six-linear-form specialization over the ordering field of C10/ordered.md. Two prescribed additive classes give a nonzero mixed secondary pairing by a six-place formula. Under the stated first dimensions and primary condition both the mixed and the ternary factors have rank and three-primary Tate–Shafarevich groups determined through the second layer. The ternary mark is Kummer exactly when one coefficient of the second reading of an actual mixed point vanishes. Neither this last coefficient nor the return to the original fivefold is settled by that calculation.
