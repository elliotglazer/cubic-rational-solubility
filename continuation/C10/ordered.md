# C10. The six linear factors after ordering the exchanged axes

These calculations concern notes/h3-mixed-terminal.md over a field $k$ containing $D$ and not containing $\zeta$. Put $K=k(\lambda)$, $\lambda=\zeta-\zeta^2$, and let the bar act on $K/k$. Write $v$ for the rational parameter of C10/result.md, to keep $u$ free below. Use the conventions
$$
 D^2=-3(1-4v^3),\quad P=(1-D)/(1+D),\quad q=1/(1-3v^3),
 \quad \psi=[P],\quad\alpha=[q],\quad X=(\lambda+D)/(\lambda-D).
$$
Brackets are additive classes modulo cubes. Put
$$
 u=\lambda(1+X)=\frac{\lambda+D}{2v^3},\qquad
 f_j(x)=\frac{\zeta^j x-\zeta^{-j}\bar x}{\lambda},\qquad
 F_j=f_j(\xi),\quad G_j=f_j(u\xi),\quad g_j=f_j(u),
$$
with $j\in\mathbf Z/3$. All the values of the six linear forms belong to $k$. The conventions give
$$
 (g_0,g_1,g_2)=v^{-3}(1,(D-1)/2,-(D+1)/2),\qquad
 [g_j]=j^2\alpha-j\psi.
$$
Use $\xi\in K^\times$, away from the six root lines. Let
$$
 U=\prod F_j,\quad V=\prod G_j,\quad m_1=[UV],\quad
 m=m_1-\alpha,\quad H=[V/U],\qquad J_*=\psi+\sum_j j([F_j]-[G_j]).
$$
Thus the scalar is $t=m_1+\alpha$ and the pure coefficients are $m_1,m+\psi,m-\psi$. The mixed point in the cited note has pure $e_1$ reading $H$ modulo the torsion $m$.

## 1. An auxiliary elliptic curve has two independent points

Write $E_b:y(y+b)=x^3$, with
$$
                        b=-g_0g_1g_2UV .
$$
Then $[b]=m$, the mixed $e_1$ first digit. This curve is auxiliary. It is generally none of the three pure axes. All three classes
$$
                              m,\ H,\ J_*
$$
are in the global first Kummer image on $E_b$.

Indeed fix $i\in\mathbf Z/3$, put $Y_j=F_jG_{i-j}$, and observe
$$
                Y_j-Y_{j+1}=-g_{i+j-1}N_{K/k}\xi .
$$
This follows by direct expansion using $\lambda=\zeta(1-\zeta)$. Hence
$$
 s_i=\frac{g_iY_0}{g_{i-1}Y_2},\qquad
 1+s_i=\frac{-g_{i+1}Y_1}{g_{i-1}Y_2},\qquad
 s_i(1+s_i)=\frac b{(g_{i-1}Y_2)^3}.
$$
The point has $x=b/(g_{i-1}Y_2),\ y=b s_i$. The first descent function is $y$ and the first torsion contributes $m$. The first reading modulo this line is obtained from
$$
 [s_i]=[g_i/g_{i-1}]+[F_0/F_2]+[G_i/G_{i+1}]
        =(1+i)m+iH-J_* .
$$
In particular the $i=0,1$ points and torsion supply the three asserted classes.

The three are independent provided each linear form has a private fresh prime of order prime to three, away from all the constants. Indeed their six residues in the root frames are respectively
$$
                 (1,1,1\,;\,1,1,1),\quad
                 (-1,-1,-1\,;\,1,1,1),\quad
                 (0,1,2\,;\,0,-1,-2).
$$
At any one of those primes the scalar inertia on three-primary torsion leaves only the first kernel. Thus the two points are independent modulo torsion, by the first Kummer criterion applied to the free group. If the signed first systems for this elliptic curve have difference two in this orientation, the rank is odd under the project's finiteness assumptions by signed parity. Its rank is then at least three. In particular the minimum compatible first dimensions are $(3,1)$, and if attained they are entirely Kummer. A target $(2,0)$ on this auxiliary curve is impossible.

## 2. The auxiliary curve at an active pole

Take $p\ne3$ split, $3\nmid v_p(q)$, and choose a degree-one place above $p$ in $k$. Choose a sign $\varepsilon$ with $\psi=\varepsilon\alpha$ here. The two cube classes $g_0,g_{-\varepsilon}$ are respectively $0,-\alpha$ by the formula above, and $g_\varepsilon$ has class zero. More explicitly $g_0$ is a unit cube and one of $g_{\pm1}$ has strictly positive valuation $h=-v_p(q)$, with the other congruent to $-g_0$. Denote the exceptional index by $l=-\varepsilon$.

The signs of the scalar are specified in additive cube classes. When $t=-\alpha$, the four scalar digits are $m_1=\alpha,\ m=0,\ m\pm\psi=\pm\psi$. One may prescribe at this place any collision between $F_i$ and $G_{i+l}$, with the two readings having arbitrary opposite unit components and valuations $h,h$. To verify the indexing, take $\xi=\zeta^{-i}(a+\lambda b)$. Then $F_i=2b$, the other $F$'s reduce to $a,-a$, and
$$
                     G_{i+l}=a g_l + b\,\operatorname{Tr}(\zeta^l u).
$$
For $b$ of valuation $h$ and $a=1$, the coefficient of $b$ is nonzero modulo $p$: the congruence $g_l=0$ in the residue field makes the two conjugate units equal there. The two other $G$'s reduce to $\pm g_0$. In particular by taking $2b=g_l x$ one gets
$$
 [F_i]=-\alpha+[x],\qquad
 [G_{i+l}]=-\alpha+[1+c x],\qquad c=\operatorname{Tr}(\zeta^l u)/2 ,
$$
with every other class zero. Choose any unit cube class $r$, and realize $[x]=r,\ [1+c x]=-r$. Over the residue field the projective diagonal cubic $1+c a X^3=b'Y^3$, for representatives $a,b'$ of these two classes, is smooth of genus one. At most nine points have any zero coordinate. The Hasse bound leaves another point for $p\ge547$, as guaranteed by C10/result.md §5. Lift any resulting nonzero $x$ to a unit. This proves the prescription and the identity $[UV]=-2\alpha=\alpha$.

At such a place, after a choice of tame Frobenius with $\alpha(F)=0$, an angular class
$$
            x=\sum c_j [F_j]+\sum d_j [G_j]+a_0\alpha+b_0\psi
$$
has Frobenius value $(c_i-d_{i+l})r(F)$. The ramified first conditions on all three pure axes require this to vanish. Taking the six collision types, with both orderings and a nonzero $r$ for each, forces all the coefficients $c_j,d_j$ equal, since the graph with edges $i\leftrightarrow i\pm1$ between the two triples is a six-cycle. On the auxiliary curve the condition is instead unramified. The class $J_*$ satisfies it automatically, by §1. Thus the same collision choices have quite different effects on the pure and the auxiliary curves.

These are local and global Kummer identities. They do not establish that the simultaneous terminal prime choices or the return from the neighbor can be made.

## 3. Simultaneous first dimensions in the denominator case

Here restrict to rational parameter $v=-1/B$ in the residual denominator branch. We use the local and geometric inputs of C10/denomeighteen.md and C26/odd.md, and the analytic input of paper/reverseprimes.tex with the extension of C26/quadratic.md. In particular no univariate prime-value conjecture is used in this section. All signed and analytic applications are subject to the corresponding hypotheses in those notes.

Let the ordered ground field $k\supset\mathbf Q(D)$ have degree prime to three over $\mathbf Q$, preserve the full remaining line group, and have all completions above three equal to $F=\mathbf Q_3(\zeta)$. Take both orderings of every active prime at sufficiently many degree-one places. At small nonactive primes other than three require residue size greater than six. This is possible by a degree $2^n$ extension of $\mathbf Q(D)$ using polynomial approximation at these places and irreducible unramified reduction at an auxiliary prime split in the line field, to preserve disjointness. Here the starting field already has degree two at three, split signs at each active prime and conjugate orderings. An active prime exists by C19/no-active.tex. The two classes $\alpha,\psi$ are independent. We use $\chi$ for the cyclotomic sign.

Use the notation $A_b,B_b$ for the first Selmer systems of the pure elliptic model $E_b$ on the coefficients $\mu_3,\mathbf F_3$, respectively, indexed by a cube class $[b]$. Include here the auxiliary model with digit $m$. We obtain on a common six-linear-factor scalar the dimensions
$$
 \begin{array}{c|cccc}
                 [b]&m_1&m+\psi&m-\psi&m\\ \hline
                  (\dim A_b,\dim B_b)&(2,0)&(2,0)&(2,0)&(3,1).
 \end{array}                                                     \tag{1}
$$
The marked spaces are generated, in order, by
$$
                (m_1,\psi),\quad (m+\psi,\psi+\alpha),\quad
                (m-\psi,\psi-\alpha),\quad (m,H,J_*).
$$
The existence of the last two nontorsion Kummers from §1 is unconditional on a specialization with the required private primes. Under the finiteness and parity assumptions all four pairs of first spaces in (1) are entirely Kummer.

We give in addition the following freedom for two additive classes $d,\rho$. At six negative scalar places, one per edge of the graph of §2, normalize $\alpha$ to be one on the tame inertia generator, zero on Frobenius, and impose $H(F)=1$ by §2. Write $D_{ij}\ne0$ for the value of the local invariant pairing of an unramified generator with $\alpha$ in these frames, where $i,j$ denote the colliding labels and $j=i-\varepsilon$. Use the same ordering of the two cohomology factors at every place. Prescribe
$$
 \begin{array}{c|cc}
     &D_{ij}\,x(F)&D_{ij}\,x(c)\\\hline
  d&1&0\\
  \rho&\varepsilon&r_{ij}.
 \end{array}                                                      \tag{2}
$$
Take $r_{ij}$ with row sums $R$ and column sums $-R$, where $R\in\mathbf F_3^\times$ is arbitrary. These sums are compatible since their totals are both zero, and the bipartite graph is connected. Alternatively take $r_{i,i+1}=iR,\ r_{i,i-1}=(1-i)R$. At the other old places require both classes to be zero. They will satisfy the common scalar graphs at all newly selected split primes and vanish at the six terminal outputs. The class $J_*$ will vanish at the selected split primes. In particular $d$ generates $B_m$. The form of (2) is motivated by C26's proposed secondary calculation. We only establish its simultaneous realization here.

### 3.1. The old local data

Take a sufficiently large finite set $S$ of finite places containing all coefficient and bad primes, three, and all primes of residue size at most six. Enlarge to kill the $S$-class group, and to make the two global spaces of classes unramified outside $S$, on $\mu_3,\mathbf F_3$, inject into the respective direct sums at $S$. For the latter assertion the $\mu_3$ case also follows by applying the class group condition over $K$ and taking sign parts. Include any fixed conductor exceptions required by the linear forms. Use the following local values of $\xi$.

* At the six designated places use the collisions of §2. At all other active places use $t=0$, including each ordering at least once. Take $\xi$ close to $1$, with $F_0$ sufficiently small and of class zero. Then $[U]=0,\ [V]=-\alpha,\ H=-\alpha,\ J_*=0$. All angular data are ramified-line classes at such a place.
* At places above three take $t=[18]=\alpha+[2]$. Again use $\xi$ close to $1$, with $[F_0]=\alpha+[2]$. Here $\psi=0,\ \alpha=[9]$, and the pure planes and the first-coordinate auxiliary plane are
$$
       L_{m_1}=A=\langle[2],u_0\rangle,\qquad
       L_{m+\psi}=L_{m-\psi}=L_m=B_0=\langle[2],\alpha\rangle
$$
by C10/denomeighteen.md. The notation $u_0$ denotes the unramified class. In particular $\alpha\notin A$, and $J_*=0$.
* At the remaining original places use unramified values for all six classes. Indeed away from three the original $F_j$ are primitive integral linear forms. In the coordinates $1,\lambda$ this is also true at two after changing to the integral basis $1,\zeta$. Each $G_j$ has content of valuation the minimum of the two coefficients among the $g_i$ obtained by evaluation on $1,\zeta$. These valuations are multiples of three at nonactive places. For $v=-1/B$ this follows directly from $g_0=v^{-3}$ and $(1-D)(1+D)/4=1/q$. If $D$ is integral at odd primes one of $1\pm D$ is a unit and the other has valuation $-v_p(q)$, and otherwise they have equal valuation. At two the two quantities to compare are $(1\pm D)/2$, with difference or sum a unit. If either is nonintegral they have equal valuation and the same use of their product applies. Dividing each linear form by its content and avoiding their at most six residue directions gives the assertion. Here and below use good unramified conditions, after the usual sign descent as in C10/lower.md §4.
* Reserve six further places nonsplit for $\chi$ and away from bad support. An order change $0$ to $3$ of just one assigned form, avoiding all the others, toggles its terminal output sign without changing any of the old cubic data. Indeed the ramification of $K/k$ is already in $S$, each such sign is given by the product formula on that form, and the residue units at these places are cubes. Take the three $F$-outputs positive and the three $G$-outputs negative. Below, selected primes all split for $\chi$. The same applies to the additional private place.

### 3.2. A private additive character

Include one further place $p_*$ split in the line field with a nonzero additive class $h_0$ ramified there and locally zero at the previous $S$, unramified elsewhere. Such a place and class exist by splitting the previous global $\mu_3$ classes and applying Poitou–Tate with the fixed unramified conditions elsewhere. Equivalently, take it among primes splitting the finite ray extension required for the private class construction of C26/five.md. Include $p_*$ in $S$. The previous injectivity conditions persist by localization.

At $p_*$ choose $\xi$ near a root, with the common local scalar line equal to the $h_0$ line in the split frame. This is possible by the simple root and the freedom of its valuation and leading unit. At an $F$-root the other five have mutually cube ratios. Indeed within one triple the two values agree up to sign, and the other three are proportional to the $g_j$ in the $F$-root case. For the private place and every selected place below we only use an $F_0$-root.

Write $a_c=\sum c_i[L_i]$ for the angular labels with $L_i$ ranging over all six linear forms, and impose $\sum c_i=0$. At the private place their readings are multiples of $h_0$. The six values of the local invariant against the single forms $[L_i]$ are consequently the same. Vary their common scale by multiplying $\xi$ by a local unit to make this common value nonzero. This leaves every angular label, and the common scalar, unchanged.

At a $G$-root the corresponding calculation uses $u^{-1}=\bar u/Nu$, with
$$
 u\bar u=\frac{D^2-\lambda^2}{4v^6}=\frac3{v^3}.
$$
This extra class $[3]$ causes no condition because all three $G$-outputs are nonsplit for $\chi$, where all units are cubes.

### 3.3. The finite dimensional target

Let $U_S=\bigoplus_{v\in S}H^1(k_v,\mu_3)$ and identify its dual with the corresponding additive local space by the sum of the local cup pairings. Write $a$ for the dimension of the global $\mu_3$-classes unramified off $S$ and $L_b\subset U_S$ for the product of the old first Kummer conditions, of common dimension $\ell$. There are no old nonsplit scalar ramification contributions. Hence
$$
                         \dim U_S=a+\ell+1.                       \tag{3}
$$
Indeed the initial signed Euler difference is $-1$. The invariant difference is $-1$, all away-from-three places have either split sign or unramified conditions, and the degree contribution at three cancels the complex places. Global reciprocity and Poitou–Tate identify the dimensions of the opposite local images as complementary. The old injections arranged above then give (3).

The following seven-dimensional space lies in $h_0^\perp$:
$$
             U_0=\langle\alpha,\psi,a_c:\textstyle\sum c_i=0\rangle_S .
$$
Its intersections with the four $L_b$'s have dimensions $2,2,2,3$ and precisely the bases of (1). To see this, at a negative edge the three pure conditions are ramified-line conditions. Their Frobenius equations force every angular coefficient equal as in §2. For a pure axis only $\langle m_1,\alpha,\psi\rangle$ remains. The two orderings at the negative edges and the old place above three make these three independent since $m_1=\alpha$ at each negative edge and $m_1=[2]$ at three. This proves the claimed dimension seven as well. For the distinguished condition remove $\alpha$ at three. For each of the two other axes there is exactly one independent constraint at the zero-scalar ordering with zero axis digit, since the opposite ordering has nonzero digit. All these constraints give the displayed pure bases.

For the auxiliary axis, write $c_i,d_j'$ for the coefficients of $[F_i],[G_j]$ and $a_0,b_0$ for those of $\alpha,\psi$. The negative-edge inertia equations give
$$
                          c_i+d_j'=a_0+\varepsilon b_0 .
$$
For fixed $a_0,b_0$ the homogeneous kernel on the connected bipartite graph has dimension one. Thus the total solution dimension is at most three. The three classes $m,H,J_*$ meet all the conditions by §1 and the local choices.

The two vectors (2) annihilate $U_0$. Indeed each annihilates the constant classes by summing over the six edges, and the pairing against each single linear form is independent of the form. For $d$ this is $-2$ in the indicated frame and for $\rho$ it is $-R$, by the row and column sums. On each pure $L_b$ their restrictions have rank two, by the ramified-line conditions for both orientations. On $L_m$ their rank is one since $d$ annihilates this whole space while $\rho$ is nonzero there.

Consider
$$
                    V=(h_0,d,\rho)^\perp/U_0 .
$$
The images in $V$ of $L_b\cap(d,\rho)^\perp$ all have dimension $\ell-4$. Indeed $L_b\subset h_0^\perp$, and the losses from pairing and taking the indicated quotient sum to four in all four cases. The last of the four spaces has the same dimension as the first three. We next address their simultaneous transversality explicitly.

**Linear lemma.** Four subspaces of equal dimension $n$ in a vector space over $\mathbf F_3$ have a common complement if two of them meet in codimension at least two.

Write the spaces as $A_1,A_2,C,D'$, the first two being the indicated pair. Intersect with hyperplanes which cut the dimensions down by one at each step. While $A_1\cap A_2\ne0$, ask that the form defining the hyperplane be nonzero on each of $A_1\cap A_2,C,D'$. Three proper subspaces cannot cover a vector space over $\mathbf F_3$, so this works and preserves the codimension of the intersection. Once the pair is disjoint, keep proceeding to dimension two, since the four forbidden spaces in the dual each have codimension at least two.

Now choose a line $a_i\subset A_i$ in each plane, and put $P=a_1+a_2$. If $C$ equals one of the first two planes, only three spaces need be treated and the elementary argument above suffices throughout. Otherwise among the sixteen pairs of lines we can choose $C\cap P=0$ and $D'\ne P$. Indeed each of the at most two lines of $C$ in $A_1$ or $A_2$ excludes four pairs, every other line in $C$ excludes at most one pair, and $D'=P$ excludes at most one more. On the quotient by $P$ we can find a form nonzero on the images of all four planes. Three proper subspaces in the dual miss at least $2/9$ of it, and the condition from $C$ excludes only $1/9$. Intersecting leaves the first two lines $a_i$ and a third line outside their span. A form nonzero on these independent lines can also be chosen nonzero on the fourth one, by varying the three signs or extending off their span. This proves the lemma.

In our setting the distinguished space and one other pure space meet in codimension at least two. Use the independent vectors $u_0$ at the different places over three, taking the initial field degree large enough that there are at least two. These lie in the distinguished space and are independent modulo the other pure space together with $U_0$, whose values there all lie in $B_0$. The lemma gives a common complement of dimension
$$
                       \dim V-(\ell-4)=a-5 .
$$
Lift it to a subspace $R_S\subset(h_0,d,\rho)^\perp$ of dimension $a-3$, including $\alpha,\psi$ and disjoint from the five-dimensional angular space. Consequently
$$
                  (R_S+U_0)\cap L_b=U_0\cap L_b                  \tag{4}
$$
for all four axes. Enlarge $R_S$ by three dimensions within $(h_0,d,\rho)^\perp$ to a space $P_S$ of dimension $a$.

### 3.4. Realizing the two nested subspaces

Use $n$ selected split primes $Q$, for arbitrarily large $n$. Choose the primes with trivial Frobenius on the line field. Impose that the references on old additive classes span their dual modulo $h_0$, with all evaluations on $h_0$ zero. Likewise take the old $\mu_3$ references spanning the entire dual modulo $\alpha,\psi$. These choices by Chebotarev are compatible. On the subgroup fixing $\zeta$ the abelianization of the positive line group has precisely the two inflated characters $\alpha,\psi$. The remaining involution acts on both by the negative sign since $D\in k$, whereas the additive classes have positive sign. At all these primes use an $F_0$-root of order one, with free local scalar unit. In particular $J_*=0$ there by the formula in §1.

Let $\mathcal X$ be the $\mu_3$-classes unramified outside $S\cup Q$. They have independent residues at $Q$, since the $S$-class group is killed, so their dimension is $a+n$. Their image at $S$ is exactly $h_0^\perp$ by the reference choices and global duality. Let $\mathcal X_S$ denote the old subspace. Choose a lift $P\subset\mathcal X$ of $P_S$ on which restriction to $S$ is injective, containing the two global constants and meeting $\mathcal X_S$ only in their span. This is possible since the kernel of restriction can be taken arbitrarily large, and is disjoint from $\mathcal X_S$. Let $R\subset P$ denote the inverse image of $R_S$.

Here is the precise matrix use in this lifting argument. Work initially with the formal source space $\mathcal X_S\oplus\mathbf F_3^n$, choosing for each source its old local column by Poitou–Tate from the prescribed additive references. Any actual choice can be changed by old global classes to realize that column. The fixed source restrictions and the old classes specify the restriction map used to choose $P,R$. The common scalar graphs at $Q$ are imposed by
$$
       x\ \longmapsto\ \big(x(F_q)-x(c_q)m_1(F_q)\big)_{q\in Q}.
$$
Here $c_q$ is the inertia generator normalized by $m_1(c_q)=1$; the expression is independent of the choice of Frobenius lift. On $\mathcal X_S$ its kernel is exactly $\langle\alpha,\psi\rangle$. On the $n$ source columns it can be chosen arbitrarily. For the off-diagonals use the two-sign specialization of C26/five.md §4, or the following direct argument. Alongside each earlier multiplicative source take the additive source with private residue at the same split prime, using the old local column prescribed by the multiplicative references. At the next split prime their readings are independently adjustable by the two signs and private inertia. The additive reading prescribes the reverse multiplicative entry by reciprocity, up to the fixed old columns. The diagonal entry is adjusted by the local scalar unit at its own simple root. Thus we may realize a surjective graph map $D_Q$ with kernel exactly $P$, by extending the prescribed injection of the old space modulo the two constants to an isomorphism $\mathcal X/P\to\mathbf F_3^n$.

By Poitou–Tate, the additive classes unramified outside $S\cup Q$ and satisfying the dual graph at $Q$ realize precisely $P_S^\perp$ at $S$. Take the two such classes with the specified restrictions $d,\rho$ in (2), and continue to denote them by those names. Their $Q$-residue vectors are independent. Otherwise a nonzero combination is an old additive class with zero readings at the selected primes, hence a multiple of $h_0$, impossible by (2).

### 3.5. Terminal outputs

At the three positive terminal outputs prescribe Frobenius rows on $\mathcal X$ which vanish on $\alpha,\psi$ and, together with $D_Q$, have common kernel $R$. These prescriptions exist by extending any three independent rows on $P/R$. Specify trivial line Frobenius there, and the order-two line Frobenius at the other three outputs. On the multiplicative classes at the latter places the unramified local cohomology is zero. The preceding positive rows are independent choices on the line-split subgroup by the same abelianization calculation as in §3.4.

Before the arithmetic specialization, vary the common local scales of $\xi$ at $Q$. For each of $h_0,d,\rho$, reciprocity with the six single linear forms makes its six additive Frobenius readings at the outputs equal. Indeed their differences are angular labels, orthogonal by the specified data at $S$, and they obey the scalar graph at $Q$. Each output form will have order one at its own prime. The common value for $h_0$ is nonzero by the private place. The common values for $d,\rho$ can both be set to zero, by varying these scales: a local unit scale pairs with their two independent $Q$-residue vectors. This leaves the graph maps unchanged. The adjustment can equivalently be made before specializing as a prescription on the local sum against a single form.

We briefly detail the analytic input. Take the six distinct linear forms on $K/k$ as the outputs of paper/reverseprimes.tex. Use the fixed extension from the line field and the $\mathcal X$-classes. Its three-Sylow subgroup is normal, with quotient of order two, so C26/quadratic.md §2 applies. The only abelian quotient needed for this extension is the sign, since on the positive abelianization all generators have negative sign. Alternatively include the old additive characters, whose output readings are already forced by reciprocity. Take the output ideals with exactly the prescribed old and selected valuations removed. The local orders and units on $\xi$ above are open congruence conditions. Additional fixed nonexceptional places can be given directions avoiding all six linear zeros. At infinity the field is totally imaginary. There is no condition on the unused prime input except its fixed local congruences and relative degree one; it can be furnished from the ordinary prime ideal theorem in a fixed ray class, with generators in a fixed archimedean box after multiplication by ray units. The cube multiplier in reverseprimes:main preserves all the finite congruences. Thus the six outputs can have exactly the new prime supports and Frobenius choices used above. This is a use of that analytic theorem; no mutual symbols between the resulting six primes have been prescribed.

For any marked-side Selmer class on one of the four axes, let $c_i$ be its residues at the six outputs. Pairing with $h_0$ shows $\sum c_i=0$, since the class satisfies the old and selected local conditions and all six additive readings of $h_0$ are a common nonzero value. Subtract $a_c$. It satisfies the graph at every selected and output place, by the mutual cube ratios at positive roots and the full ramified condition at negative ones. The residual class belongs to $\mathcal X$ and satisfies $D_Q=0$ and the three positive output equations. Hence it belongs to $R$. Conversely those conditions and membership in $L_b$ at $S$ suffice for a class of this form.

The space $R$ injects at $S$ and its image meets the angular space trivially. Equation (4) now proves the first dimensions and bases asserted in (1). Each nonsplit output contributes one to the signed Euler difference, the old difference being $-1$, so the opposite dimensions in (1) follow as well. The constructions of $d,\rho$ give the promised zero readings and scalar graphs. This completes the simultaneous first calculation.
