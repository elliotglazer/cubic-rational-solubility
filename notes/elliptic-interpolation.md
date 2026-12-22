# Simultaneous first-isogeny Selmer interpolation by cubic twists

Working argument, 21 December 2026. The claim concerns finitely many cubic twists over **one field**. It includes the case containing the cube roots of unity and the case of two distinct isogeny-kernel characters. It controls first isogeny Selmers, without asserting a Mordell–Weil rank or the disappearance of Tate–Shafarevich groups.

## 1. Data and claim

Let $k$ be a number field, $\chi$ the mod-three cyclotomic character, and $\epsilon$ a quadratic character nontrivial on $\ker\chi$. Put $L_+=\mathbf F_3(\epsilon)$ and $L_-=\mathbf F_3(\epsilon\chi)$. Fix an equianharmonic curve $E$ whose CM isogeny $\lambda$ has kernel $L_+$ and opposite kernel $L_-$. For finitely many **distinct** twisting classes $\alpha$ in $H^1(k,\chi)$ consider $E_\alpha$ with this common orientation of the two arrows. At a desired twist $b\in k^\times/k^{\times3}$ these curves become $E_{\alpha+b}$. The coefficient modules remain identified. Include the zero class among the $\alpha$ if desired.

Fix a sufficiently large set $S$ containing infinite places, those above three, the bad places of the curves and the ramification of all the data. Write
$$
 J_\pm=H^1(G_{k,S},L_\pm),\qquad H_\pm=\prod_{v\in S}H^1(k_v,L_\pm)
$$
and prescribe subspaces $X_\pm\subset J_\pm$. The $\lambda$ Selmers before twisting are $A_{\alpha,\pm}\subset J_\pm$. Put
$$
 d_{\alpha,\pm}=\dim(A_{\alpha,\pm}\cap X_\pm),\qquad
 \Delta_\alpha=\dim A_{\alpha,+}-\dim A_{\alpha,-}.
$$
When $\chi=1$ use the same space in both signs, including $X_+=X_-$. The two arrows then have the same local conditions. We may enlarge $S$ to kill the ideal class group modulo three over the field of the signs.

**Claim.** A single twist $b$ locally a cube at $S$ obtains, simultaneously for every $\alpha$,
$$
 \begin{split}
   \dim A'_{\alpha,+}&=\max(d_{\alpha,+},d_{\alpha,-}+\Delta_\alpha),\\
   \dim A'_{\alpha,-}&=\max(d_{\alpha,-},d_{\alpha,+}-\Delta_\alpha).
 \end{split}
$$
It retains every prescribed old class in $X_\pm\cap A_{\alpha,\pm}$. Moreover in each sign any relation
$$
               \sum_{\alpha} z_\alpha\in J_\pm,
               \qquad z_\alpha\in A'_{\alpha,\pm},
$$
implies that every $z_\alpha$ is in its own prescribed old intersection. This means the non-forced classes are independent across the curves modulo **all** old classes. The displayed dimensions are minimal with the retained intersections and given Euler differences. One may enlarge the old set to avoid any finite set of new primes.

The new support uses primes split in both signs and one auxiliary prime split on $\chi$ and negative on $\epsilon$. At split primes require zero evaluation of $X_\pm$. The following optional marking can be imposed as well.

Suppose a finite linear quotient $\mathcal G$ contains the sign data and all the affine rotation characters $\alpha$, and contains a central involution of negative $\epsilon$ and positive $\chi$. Assume the latter acts by minus on a representation $M$, and that $\theta\in Z^1(k,M)$ has full translation image over the kernel of $\mathcal G$. Require $X_\pm$ to contain the classes $f\theta$ for every equivariant map $f:M\to L_\pm$. Assume the elements of $\mathcal G$ of positive $\chi$ and negative $\epsilon$ act without fixed vectors on $M$, as holds for a negative sign times a three-group. One may then require $\theta$ locally trivial at all new sites, with the evaluation literally zero in a suitable choice of Frobenius. Without the marking use the quotient of the signs and the $\alpha$.

## 2. A linear description with new residues

Restriction injects $J_\pm$ into $H_\pm$. Indeed on passage to the field of the signs, of degree prime to three, the kernel consists of everywhere unramified classes trivial above $S$, hence zero by the class group choice. By Poitou–Tate the two images are exact annihilators under local duality. Here and below it suffices to use the compact-support triangle of [Lim, Theorem 4.2.6](https://arxiv.org/pdf/1104.1484#page=32) and its evaluation pairing. Choose splittings
$$
 H_+=J_+\oplus J_-^*,\qquad H_-=J_-\oplus J_+^*
$$
with pairing
$$
             [(x,\lambda),(y,\mu)]=\mu(x)-\lambda(y).
$$
Stars now mean ordinary linear duals. For $\chi=1$ use a common Lagrangian complement, possible because the degree-one scalar cup is alternating.

Select good split primes $q_1,\ldots,q_s$. Use Frobenius and normalized tame generators in a common sign identification. The local pairs $(u,m)$ are the Frobenius and residue coordinates with pairing $u m'-m u'$, up to a common sign absorbed in the identifications. Denote evaluation on $J_\pm$ at these primes by matrices $R_\pm$. A class with arbitrary prescribed new residue vector $m$ exists globally, unramified off $S$ and these sites. For an individual residue this follows by changing unramified to unrestricted with unrestricted old conditions. The opposite tests are strict at $S$ and hence vanish by the same class group choice. Normalize each such source by making the $J_\pm$ component of its old restriction zero, by subtracting old classes. It is then unique. In particular sources for one site can be chosen before introducing later sites and remain the same after adding those sites with zero residues there.

The entire global image on the old and new sites now has coordinates
$$
 \begin{array}{c|c|c}
 &\text{old}&\text{new}\\ \hline
 +&(x,-R_-^t m)&(R_+ x+C m,\;m)\\
 -&(y,-R_+^t m')&(R_- y+C^t m',\;m').
 \end{array}
$$
Indeed orthogonality of a source to the opposite old global classes gives its old second component. Pairing a source with an opposite source gives the transpose condition on the two Frobenius matrices. For $\chi=1$ we have $R_+=R_-$ and $C$ symmetric.

At $q_i$ ramify the common cubic twist with valuation one. The new Kummer condition of either arrow for $E_{\alpha+b}$ is the graph
$$
                       u_i=(c_i+\ell_i(\alpha))m_i .
$$
Here $\ell_i$ is the evaluation of $\alpha$ at the chosen Frobenius, after the same normalization of the tame generator, and $c_i$ is a common scalar independent of $\alpha$. To verify this formula, inertia on the CM lattice is a nontrivial cubic scalar, so its fixed three-primary torsion is exactly the $\lambda$ kernel. At a split prime these points are rational. Divide a generator for $\lambda$ in the $\lambda^2$ kernel. The Kummer coordinates are proportional to the linear coefficients of the inertia and Frobenius actions in $\lambda$. The former is the same nonzero unit for every $\alpha$. The latter receives the added unramified character of $\alpha$ and the freely chosen unit component of $b$. This proves the graph formula, also for the opposite grade by local identification. One may incorporate an overall nonzero constant in $\ell_i$.

Writing $D_\alpha=\operatorname{diag}(c_i+\ell_i(\alpha))$, suppose $M_\alpha=D_\alpha-C$ is invertible. The global classes satisfying the new local conditions are parametrized by $x\in J_+$ and $y\in J_-$, with
$$
 m=M_\alpha^{-1}R_+x,\quad
 m'=(M_\alpha^t)^{-1}R_-y .
$$
Their old images are the graphs of
$$
              B_\alpha=-R_-^t M_\alpha^{-1}R_+,\qquad
              B_\alpha^t=-R_+^t (M_\alpha^t)^{-1}R_- .
$$
A further place with positive $\chi$ and negative $\epsilon$ contributes nothing to either system by acyclicity of both residual modules there.

## 3. Prime choices

The following choices are simultaneous:

* Any rows of $R_\pm$ annihilating $X_\pm$, with the two matrices equal when $\chi=1$.
* Any linear forms $\ell_i$ on the span of the twisting classes $\alpha$.
* Any off-diagonal entries of $C$, subject only to symmetry in the common-sign case.
* Any diagonal constants of $M_\alpha$ after subtracting the $\ell_i(\alpha)$.

For the first two, the restrictions of the span of $\alpha$ to the kernel of both signs are independent additive characters for independent classes by inflation-restriction past a group of order prime to three. Thus take any desired rotation reading. When using the marking, over the kernel of the linear group $\mathcal G$ the evaluations of all the old $J_\pm$ are additive and separate on independent classes of each sign. This follows from $H^1(\mathcal G,L_\pm)=0$ by the central involution, and the two distinct signs, if distinct, give independent summands. Over the further kernel of the translation $\theta$, the only lost measurements in either sign are classes factoring through $\theta$. Indeed a class zero on this kernel gives an equivariant linear function on the translation space. Subtract it applied to $\theta$ and use the same vanishing of inflation. Choose a Frobenius with the prescribed rotation and zero translation first. The classes lost to this further kernel have automatically zero evaluation there. All the remaining values can be set independently. This also explains why the forced subspace in §1 is sufficient.

Inductively on adding $q_i$, also prescribe the values at its Frobenius of the sources at earlier sites. These values are independent of the old data by their private inertia values, which have one nonzero entry and vanish on all the original data. In different signs use sign separation on the kernel, or conjugate an inertia by the negative $\chi$ involution to separate the two components. These readings give both off-diagonal entries of each pair by the transpose calculation in §2. Choose the prime by Chebotarev. There is no need for the still unknown self-reading $C_{ii}$.

Finally choose a single scalar with all the required local valuations, unit readings and old cube conditions. First take $b_0$ with these local conditions by weak approximation, using units at $S$. Factor
$$
                        (b_0)=\left(\prod_i q_i\right)\mathfrak d ,
$$
where $\mathfrak d$ is prime to the prescribed set. Choose one further good prime $q_*$ with the class of $\mathfrak d$ in the quotient modulo cubes of a sufficiently deep ray class group for that set and with $\chi=+1,\epsilon=-1$. The ray quotient has exponent three, so both signs can be prescribed independently of it. Thus $q_*\mathfrak d^{-1}=(a)\mathfrak j^3$ with $a$ arbitrarily close to one at the prescribed places in the sense of the fixed modulus. The scalar $b=b_0 a$ has the desired support modulo three. This adjusts the diagonal of $M_\alpha$ without knowing the self-readings in advance and without assuming independence of rotations from the ray field. The marking is locally zero at $q_*$ by acyclicity, with the Frobenius evaluation made literally zero by conjugation using a translation if necessary.

## 4. Matrix interpolation and residue separation

We can realize **arbitrary** maps $B_\alpha:J_+/X_+\to(J_-/X_-)^*$ simultaneously by the displayed graphs. For $\chi=1$ the maps must be symmetric, which suffices. We may always use symmetric $M_\alpha$ even in the two-sign case.

Choose coordinates for the finite space of twisting classes. Every scalar function on it is a polynomial, by products of the indicators $1-(x-a)^2$ for the individual coordinates. Use one block per monomial and per component of the desired maps. A monomial $f=f_1\cdots f_l$ in linear functions is the $(1,l+1)$ entry of $T^{-1}$ for the unit upper bidiagonal matrix $T$ with entries $-f_j$ immediately above the diagonal. For a constant use $l=0$. Take the symmetric pencil
$$
                 M=\begin{pmatrix}0&T^t\\ T&0\end{pmatrix}.
$$
This is invertible at every specialization and the $(1,2l+2)$ entry of its inverse is exactly $f$. Each variable entry of $M$ occurs as a symmetric off-diagonal pair. These pairs are on disjoint coordinates, even if a variable is repeated. A fixed change of basis by the sum and difference in each pair puts every variable part on the diagonal simultaneously. This is a congruence, so applying the corresponding left transformations to the rows of $R_\pm$ leaves the resulting maps unchanged. The transformed pencils and rows are exactly of the kind available in §3.

Use input and output rows on the two specified coordinates to obtain any $f\,u\otimes v$ in $-R_-^tM^{-1}R_+$. In the common-sign case this gives symmetric sums of $u\otimes v$ and $v\otimes u$ on using the same pair of rows on both sides. Two is invertible. Taking direct sums adds all desired contributions.

We can simultaneously read off any particular input coordinate of $x$ in $J_+/X_+$ from the new residues, multiplied by the indicator of any one desired $\alpha$. For this take the same blocks but put one input row on the last coordinate and leave the other rows zero. In particular the contribution to the map is zero since each diagonal half of $M^{-1}$ is zero. Take the same choice for both signs in the common-sign case, or leave the minus rows zero and add separate reversed blocks for minus in the distinct-sign case. Reading the first coordinate of the residue and adding over the indicator polynomial gives the assertion. These readings are linear functions of the actual residues after the invertible coordinate change. Thus for each sign a sum of new classes with no new residues must arise term by term from $X_\pm$.

## 5. Selecting the graphs

Write $\mathcal L_\pm$ for the old local Kummer subspaces of one curve, so they are exact annihilators and $A_\pm=J_\pm\cap\mathcal L_\pm$. Put
$$
                  r=\min(\dim A_+-d_+,\dim A_--d_-).
$$
Choose $r$ functionals on $J_+$ vanishing on $X_+$ and independent on $A_+$, and likewise on the minus side. Pair them in order to give a map $B:J_+\to J_-^*$ of rank $r$, using the same functionals twice when the signs coincide. For a vector $(x,Bx)$ to lie in $\mathcal L_+$, $Bx$ must vanish on $A_-$ by local duality. By independence this forces $Bx=0$, whence $x\in A_+\cap\ker B$. Conversely this condition suffices. The new dimension is therefore $\dim A_+-r$, and the same holds on the minus side. These are exactly the minima claimed. Apply §4 simultaneously. The extra residue readings there show that any relation modulo old classes has every $x$ in its respective $X_\pm$, and then its graph and residues are zero. This proves §1.

One may instead prescribe any common drop $0\le r'\le r$ by the same proof. In particular one is free to leave unforced generators on individual curves independent modulo old data, without an assumption on the position of the original intersections. The extra prime and all split primes use only the two indicated sign types. This form of the argument does not treat a cubic extension with common twists restricted from a smaller base, where conjugate local coordinates need a separate analysis. Nor does low first Selmer dimension by itself remove an even-length single Tate–Shafarevich summand when the two signs coincide.
