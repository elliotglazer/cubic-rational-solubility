# The whole three-torsion field on split data and a finite-field congruence

This uses the exact pairing formula of [line-prym.md](line-prym.md), including the choice $w_i=a(M_i)-a(L)$. Let $k$ split the lines and contain a specified $\zeta\in\mu_3$ of order three. Use $\sigma:z\mapsto\zeta^{-1}z$, $\lambda=\sigma^2-\sigma$, as in the paper. Write $q_{ij}(t)\in k^\times/k^{\times3}$ for the symmetric matrix of cube classes in §4 of that note, with multiplicatively trivial entries between components. When a coordinate calculation uses a quadratic extension, recover the original class by squaring its norm. Indeed restriction followed by norm is multiplication by two on classes of exponent three, and the formula is the restriction of a pairing defined over $k$.

## 1. Sign and scalar calibration

Identify $T_3 J_t/\lambda$ with $M=J_t[\lambda]$ by the signed Tate convention over $k$, and use the basis $w_i$. The splitting hypothesis makes the residual action trivial. Put
$$
       H_t(g)=(\rho_t(g)-1)/\lambda\bmod\lambda .
$$
For $d\in k^\times$ let $\kappa_d(g)$ be defined by $g\sqrt[3]d=\zeta^{\kappa_d(g)}\sqrt[3]d$. Then in the displayed basis,
$$
 \boxed{\qquad (H_t(g))_{ij}=\kappa_{q_{ij}(t)}(g),\qquad
       k(J_t[3])=k(\sqrt[3]{q_{ij}(t)}:1\le i\le j\le5).\qquad}
$$

To prove it, choose $3B_j=w_j$. Then $-\lambda B_j$ is a lift of $w_j$ in $J_t[\lambda^2]$ under $\lambda$. Thus
$$
        H_t(g)w_j=-\lambda(g B_j-B_j).
$$
The ordinary three-Kummer pairing of $w_j$ against the $w_i$ evaluates the class of $gB_j-B_j$ via the principal form. Since $M$ is its own annihilator in $J_t[3]$ and $-\lambda$ identifies $J_t[3]/M$ with $M$, the matrix $K_t(g)=(\kappa_{q_{ij}(t)}(g))$ satisfies $K_t(g)=B H_t(g)$ for some invertible matrix $B$. It is independent of $t,g$, since the geometric identifications of twists preserve the polarization, $\lambda$ and the branch-line labels. This argument also absorbs a common Weil-pairing sign.

The map to $Y_1$ scaling $z$ by $\sqrt[3]t$ transports Galois action to $\sigma^{\kappa_t(g)}\rho_1(g)$. Therefore $H_t-H_1=\kappa_t I$, since $(\sigma-1)/\lambda=\sigma^{-1}\equiv1\bmod\lambda$. The explicit entries give $K_t-K_1=\kappa_t I$ as well, including on every vertical elliptic component. Choose one $t,g$ with $\kappa_t(g)\ne0$, to obtain $B=I$. Such a choice is available over any number field or finite field considered here. Finally $\lambda^2=-3$ gives the asserted splitting field. Its degree is three to the dimension of the span of the displayed cube classes. A coordinate change requiring a quadratic extension can thus be discarded after taking the norms as above.

The finite-field version applies in characteristic away from two and three at good reduction of the data. One can either specialize the identities of algebraic correspondences and the pairings, or compute the first digit at a Frobenius element of the split line field. For arbitrary split pencils with the stated distinctness and smoothness in characteristic $p>3$, the determinant and component constructions lift by choosing coefficient lifts over an unramified $p$-adic ring, respecting the common-root pattern by completing the square in the two line coordinates. In the split normal form below it is enough to lift the independent $a_i,C$ and the leading square choices for the two binary coordinates. The smooth double and triple covers with disjoint marked branches have good reduction directly by the local Kummer equations. A direct alternative proving just the main block uses the curve Jacobian alone, as follows.

In the main curve let $d_i=[Z_i-\iota Z_i]$. These are a basis of the residual negative part: they are the independent anti-invariant differences of the paired ramification points. More explicitly, among degree-zero divisors on the ramification points the only extra relation modulo three comes from the vector of branch weights, because a rational function supported there must be a deck eigenfunction, hence a rational function on the base times a power of $s$. The weight vector is invariant, and the number of pairs is the dimension of the negative part. Their function evaluations against one another in $\operatorname{Jac}D$ give the **squares** of the entries $q_{ij}$, by the very same calculation of [line-prym.md](line-prym.md), §4. Dividing by two on the exponent-three values again gives $K_t=B H_t$ with an invertible constant $B$ for this part. The restricted polarization has degree prime to three by the ramified double cover calculation. The twist calibration now proves the identical first-digit formula for the negative part directly in characteristic $p>3$, without lifting or choosing a cubic surface.

## 2. A characteristic polynomial from one-variable sums

Here $k=\mathbb F_q$, $q\equiv1\bmod3$, $\mathrm{char}(k)>3$. Use the split normal form
$$
 t s^3=h(x^2),\qquad
 h(u)=C u^{-b}\prod_{i=1}^{n}(u-a_i^2),
$$
with $b\in\{0,1\}$ and distinct nonzero $a_i^2\in k$, $a_i\in k$. Take $(n,b)=(5,1),(4,1),(4,0),(3,0)$ as in the line pencil. Let $K=(\log_\zeta(q_{ij}(t)^{(q-1)/3}))$ be the main $n$-by-$n$ matrix. For arithmetical Frobenius this is $H_t$ of Section 1. Write $\omega$ for a formal primitive cubic root of unity, $\lambda'=\omega^2-\omega$, $\chi(d)=\omega^{\log_\zeta(d^{(q-1)/3})}$ for the cubic character and $\epsilon$ for the quadratic character.

For a monic polynomial $f\in k[u]$ of degree $d$, let $v_i=(-1)^d f(a_i^2)$ and $v_0=(-1)^d f(0)$. Set
$$
 L_t(T)=\sum_{d=0}^{n} T^d
   \sum_{\substack{f\ \mathrm{monic}\\ \deg f=d\\ \prod_{i=0}^n v_i\ne0}}
       \epsilon(v_0)\chi\left((C/t)^d v_0^{-b}\prod_{i=1}^{n}v_i\right).
$$
Then
$$
 \boxed{\quad
 \frac{(1+\lambda' X)^n}{(\lambda')^n}
      L_t\!\left(\frac1{1+\lambda' X}\right)
        \quad\text{is integral at }\lambda'\quad\text{and equals }
        \det(XI+K)\pmod{\lambda'} .
 \quad}
$$
Moreover if $P_0=(1-\iota)\operatorname{Jac}D$, then
$$
 |P_0(k)|=N_{\mathbb Q(\omega)/\mathbb Q}L_t(1),\qquad
 v_3(|P_0(k)|)\ \ge\ 2n-\operatorname{rank}K ,
$$
with $v_3(|P_0(k)|)=n$ exactly when $K$ is invertible.

Here are the details. The monic summand is multiplicative. For $d>n$ all $n+1$ values vary independently and uniformly by interpolation, so the sum vanishes. Factoring the generating series into its monic Euler product therefore yields
$$
 \log L_t(T)=\sum_{r\ge1}S_r T^r/r,\qquad
 S_r=\sum_{u\in\mathbb F_{q^r}^\times}\epsilon_r(u)\chi_r(h(u)/t),
$$
where characters extend by norm and $\chi_r(0)=0$. For an irreducible of degree $d$, $v_i$ is the norm of $u-a_i^2$ for a root $u$, which verifies the formula term by term.

For $D\to B$ with $u=x^2$, the point-count difference at degree $r$ is $S_r+\overline{S_r}$. Indeed the difference in the number of square roots of $u$ versus one base point is $\epsilon_r(u)$, and the constant term of the cubic root count sums to zero against this character. At zero and infinity the fibres contribute equally since the degree-two cover is totally ramified over each corresponding point after normalization. The negative Tate trace of Frobenius $F^r$ over $\mathbb Q_3$ is the negative of this difference by the ordinary curve point-count formula.

Use $\mathbb Q_3(\omega)$ coefficients with $\sigma$ acting as multiplication by $\omega^{-1}$. Let $A_r$ be the resulting trace of $F^r$ over this field. To distinguish its two embeddings, replace $t$ by $t d$ over $\mathbb F_{q^r}$, with $\chi_r(d)=\omega^a$. This multiplies the trace $A_r$ by $\omega^{-a}$ by the geometric twist calculation, and $S_r$ by the same factor. Consequently
$$
       \omega^{-a}(A_r+S_r)+
       \omega^a(\overline{A_r}+\overline{S_r})=0
       \qquad(a=0,1,2).
$$
Hence $A_r=-S_r$, proving $L_t(T)=\det(1-TF)$ on the rank-$n$ Tate lattice in this convention. Now $\lambda=\sigma^2-\sigma$ acts as $-\lambda'$, so $(I-F)/\lambda'$ is integral and reduces to $K$. The characteristic polynomial congruence follows by taking determinants. The order formula follows by multiplying the two conjugates. Factoring one $\lambda'$ per row in $I-F$ and at least one further $\lambda'$ per residual null dimension gives the bound by elementary divisors.

## 3. Checks

[prym_checks.py](prym_checks.py), standard Python 3, enumerates the four $(n,b)$ shapes over $\mathbb F_{13}$, every unordered subset of $n$ distinct signed pairs, and representatives of the three scalar classes. It builds the Euler polynomial independently by monic summation, and the characteristic polynomial by principal minors of the Kummer matrix. All 168 comparisons passed coefficient by coefficient together with the order bound. The nonzero determinant residues agreed in 76 cases, with ratio one in every case. For the vertical elliptic formula the same script tested every $a,V_i\ne0$ and the three scalar representatives. All 95,904 point additions respected the reading, and its kernel equalled the image of the deck difference in each group. These checks test the formulas on examples. They do not substitute for the general comparison proof.
