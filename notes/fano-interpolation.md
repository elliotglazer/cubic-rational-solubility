# Interpolating the old local conditions of the Fano fivefold

Working proof, 21 December 2026. All vector spaces below have scalar field $\mathbf F_3$. The first result allows arbitrary line group and **does not require semisimplicity or any hypothesis of independent depth-two Galois image**. What is obtained is an explicit algebra of allowable changes of the first-isogeny Selmer problem, not arbitrary changes of all its entries. The distinction is important for unipotent line groups.

## 1. Old data

Let $k$ be a number field, $L/k$ a Galois extension splitting the action on the lines and containing $\mu_3$, $G=\operatorname{Gal}(L/k)$ and $\chi$ its cyclotomic sign. Take the Fano fivefold $J=J_t$, its CM operator $\lambda=\sigma-\sigma^2$ and its two isogenies between the grades $J,J^\chi$. Use as input the identification
$$
               J[\lambda]=M=R_X/3\Lambda,\qquad
             J^\chi[\lambda]=M\chi
$$
with $G$-invariant nondegenerate symmetric coefficient pairing $\beta$ and action $\rho$. Write $\rho_+=\rho$ and $\rho_-=\chi\rho$. Twisting by a scalar adds its Kummer character in the first digit of the CM multiplier, up to a fixed unit. Normalize the residue generator once so this coefficient is one per valuation. Cartier duality interchanges the two signs.

Choose the initial parameter to ramify in its scalar twist at one good prime completely split in $L$, away from three, where the untwisted lattice was unramified. Call this prime $p_0$. The class $\eta$ is inflation from the line group, so its local class is zero there. Such an extra twist can also be introduced by a prime of trivial ray class modulo cubes for a sufficiently deep modulus at all earlier places, chosen split in $L$. This keeps local requirements on $\eta$ and does not change the Euler difference between grades.

Fix a finite set $S$ of old places, including $p_0$, the places over three, the archimedean places and all ramification and bad places. Enlarge it so that scalar $S$-ideal classes over $L$ vanish modulo cubes and the scalar space embeds by localization. Use the spaces:
$$
 \begin{array}{ll}
   H=H^1(G_{L,S},\mathbf F_3), & V=\bigoplus_{w\mid S}H^1(L_w,\mathbf F_3),\\
   H_\pm=H^1(G_{k,S},M_\pm), & V_\pm=\bigoplus_{v\in S}H^1(k_v,M_\pm).
 \end{array}
$$
The scalar injection follows by class field theory. The two lower injections require a qualification: adding places cannot detect an everywhere locally zero class. Throughout, take $H_\pm$ **modulo its kernel of localization at $S$**, and retain that kernel separately as global classes. Enlarge $S$ with detecting primes for all classes in its old strict kernel that are nonzero at some place. No new strict class arises after enlargement, since one trivial at a newly allowed prime was unramified there already. In particular all elements of the retained global kernel vanish on restriction to $L$. This also follows directly from the scalar injection. None of our changes affect them.

Use the alternating scalar local pairing $\Omega$ on $V$ after identifying $\mu_3$ with the scalars, so $\Omega(gh,gh')=\chi(g)\Omega(h,h')$. On $V_\pm\times V_\mp$ use the local pairing in the indicated order, reverse order meaning negative transpose. In both rows the global images are exact annihilators by Poitou–Tate. Let $\mathcal L_\pm\subset V_\pm$ be the old Kummer spaces. The initial Selmer groups have images $S_\pm=H_\pm\cap\mathcal L_\pm$ in old local coordinates.

Over $L$, fix an identification of the two grades. For $u\in G_L$ write the action on the CM lattice modulo $\lambda^2$ as $1+\lambda f(u)$, taking the same normalization as the scalar twisting character. The map $f:G_L\to\operatorname{End}(M)$ is additive and its entries are in $H$. Its image $\mathscr F$ consists of self-adjoint operators. For example this follows from the Hermitian pairing and $\bar\lambda=-\lambda$: the cyclotomic multiplier is one modulo $\lambda^2$, and comparison of first terms gives $f^\dagger=f$ for the adjoint under $\beta$. Equivalently the transverse Kummer graph at a new split prime is self-annihilating under the two grade identifications. By $p_0$ the image contains the identity. For $h\in V$ write
$$
       u_h(x)=\Omega(h,x)\quad (x\in H),\qquad
       f_h=(u_h(f_{ab}))_{ab}\in\mathscr F .
$$
All $f_h\in\mathscr F$ can occur, by ordinary linear duality. In particular fix $h_0$ giving $f_{h_0}=1$. We normalize the evaluations using this $h_0$.

For $h\in V$ define
$$
 Z^\pm_h(m)=\operatorname{cor}_{L/k}(h\otimes m)\in V_\pm,\qquad
 R^\pm_h x\in M,\quad
 \beta(m,R^\pm_h x)=\Omega_{k}(Z^\mp_h(m),x).
$$
Here the indicated sign on the coefficient downstairs is used in corestriction. By the projection formula $R^\pm_h$ is evaluation by $u_h$ on the scalar coordinates of the restriction upstairs. In particular it vanishes on global inflations, including $\eta$. Define the adjusted maps
$$
 \widehat R^\pm_h=R^\pm_h-f_h R^\pm_{h_0},\qquad
 \widehat Z^\pm_h=Z^\pm_h-Z^\pm_{h_0}f_h .
$$
They satisfy the same duality because $f_h$ is self-adjoint.

## 2. Interpolation theorem

Define the unital associative algebra
$$
 \mathscr A\subset \operatorname{End}(M)\times\operatorname{End}(M)
$$
generated by $(\rho(g),\chi(g)\rho(g))$ for $g\in G$ and $(F,F)$ for $F\in\mathscr F$. It is stable under the involution $(B,C)\mapsto(C^\dagger,B^\dagger)$, because this sends a group generator to $\chi(g)$ times the generator of $g^{-1}$, and fixes the other generators.

Choose any sum of the following elementary operators on $V_\pm$:
$$
 \begin{aligned}
 D_+&= \widehat Z_h^+ B \widehat R_{h'}^+ + \widehat Z_{h'}^+ C^\dagger \widehat R_h^+ ,\\
 D_-&= \widehat Z_h^- C \widehat R_{h'}^- + \widehat Z_{h'}^- B^\dagger \widehat R_h^- ,
 \end{aligned}                                                   \tag{1}
$$
with arbitrary $h,h'\in V$ and $(B,C)\in\mathscr A$. Arbitrary scalar multiples are understood. The two expressions are related by duality.

**Claim.** There exists a cubic twist by a scalar of $k$, locally a cube on $S$, ramified modulo cubes only at fresh primes completely split in $L$, whose first-isogeny Selmers modulo the original strict kernels are given by the linear equations
$$
       x\in H_\pm,\qquad z\in V_\pm,\qquad
       z=D_\pm(x+z/2),\qquad x+z\in\mathcal L_\pm .              \tag{2}
$$
For every original class inflating from $G$ the solution $z=0$ is realized by that very same global class. In particular this keeps $\eta$ whenever $\eta$ was Selmer. If $D_\pm^2=0$ these are just the graph conditions $x+D_\pm x\in\mathcal L_\pm$.

The assertion is constructive in terms of finite cochain fields and Frobenius conditions. The number of auxiliary primes in the proof is extremely large.

## 3. Scalar sources over $L$

Take fresh split primes $q_i$ with a distinguished place $w_i$ of $L$ above each, and transported places $g w_i$ with transported choices of Frobenius and tame generator. For scalar cohomology at a place above $q_i$ write $(u,m)$ for the Frobenius and residue coordinates. The local pairing in this basis is
$$
                   \chi(g)(u m'-m u')
$$
at $g w_i$, with one common normalization. Write $\mathcal I$ for the diagonal matrix of these signs indexed by $(i,g)$. All our primes will be chosen with specified columns $h_i\in V$, initially arbitrary. Require that at $w_i$ the Frobenius evaluation on $H$ be $u_{h_i}$. Such evaluations can be given arbitrarily by Chebotarev over $k$, choosing a lift and working in $G_L$.

There is a unique scalar class $z_i$ over $L$ unramified outside $S$ and $w_i$, of residue one there and with old localization exactly $h_i$. Indeed, changing the unramified condition to unrestricted with unrestricted old conditions allows every new residue, by the vanishing of the dual strict kernel upstairs. Reciprocity against the old global classes then makes the difference from $h_i$ orthogonal to $H$, hence in $H$. Subtract it. This construction can be made one prime at a time and the resulting classes do not change when other primes are added. Use all conjugate sources $g z_i$. Let $Z$ be the matrix of old columns $g h_i$ and $C$ the Frobenius readings of all sources at all new sites. The matrix of old-global readings is the restriction of
$$
                         R=\mathcal I Z^t\Omega.
$$
Reciprocity of the sources in pairs gives
$$
 C^t\mathcal I-\mathcal I C+Z^t\Omega Z=0,\qquad
 A=C-\tfrac12 RZ,\qquad A^t\mathcal I=\mathcal I A .
$$
Both $C,A$ commute with left translation on the regular coordinates.

On introducing a new prime we can prescribe its entire row of cross blocks of $A$ to earlier primes, subject only to left equivariance. In fact the earlier classes $g z_j$ have independent restrictions modulo $H$ by their private inertia coordinates. Thus their evaluations at a new Frobenius can be chosen freely. The transposed blocks are then forced by the adjoint relation. The self block over one prime remains unknown.

Impose now the balance
$$
                              \sum_i h_i=0 .                       \tag{3}
$$
This ensures the existence of a *single* $b\in k^\times/k^{\times3}$ locally a cube on $S$, of valuation one modulo three at each $q_i$ and zero modulo three elsewhere. Indeed by Poitou–Tate for scalar $\mu_3$ the obstruction to these local residues and the strict old conditions is evaluation against all scalar $\mathbf F_3$ characters over $k$ unramified off $S$. The sum is zero by (3) on restriction to $L$, since the sites are split. Equivalently use the dual of the ray class group modulo cubes. Put $e_{i,g}=\chi(g)$. The scalar $b$ over $L$ has this residue vector and
$$
               Ze=\sum_{g\in G}\chi(g)\,g\sum_i h_i=0 .
$$
Consequently, as a scalar cohomology class over $L$ it is exactly the linear combination of sources with vector $e$. This uses injection at the old places upstairs. Write $d_i$ for its unit reading at $w_i$, equivalently the ratio of its Frobenius and residue readings at any of the places over $q_i$. Then
$$
            P^0=\operatorname{diag}(d_i)-A
              \quad\text{satisfies}\quad
             P^0 e=0,\qquad (P^0)^t\mathcal I=\mathcal I P^0 .      \tag{4}
$$
This replaces freedom of the scalar diagonal, which one must not assume in this problem.

## 4. Returning to $k$

For every equivariant matrix $A$ with blocks on regular coordinates define $A_\pm$ by
$$
                 (A_\pm)_{ij}=\sum_{g\in G} A_{i,1;j,g}\rho_\pm(g).
$$
This preserves multiplication: the entry of the scalar product at $1,g$ is the convolution in the indicated order. Signed transposition $(\cdot)^*=\mathcal I(\cdot)^t\mathcal I$ interchanges the two signs with transpose and $\beta$-adjoint. No division by $|G|$ is used.

Over $k$ use the global sources $\operatorname{cor}_{L/k}(z_i\otimes m)$ for $m\in M_\pm$. Their new residue at $q_i$ is exactly $m$ because only the distinguished place contributes to that residue. All global classes with prescribed new residues are obtained from these by adding old classes. Their old columns are $Z^\pm_i=Z^\pm_{h_i}$, their Frobenius readings are $C_\pm$, and an old class is read by $R^\pm_i=R^\pm_{h_i}$. Moreover
$$
              (RZ)_\pm=R^\pm Z^\pm .
$$
For example the $(i,j)$ block on $m$ is
$\sum_g\Omega(h_i,g h_j)\rho_\pm(g)m$ by restricting the corestriction of $h_j\otimes m$ in the projection formula.

At $q_i$ the ramified local Kummer graph of the resulting twist is
$$
                         u_i=(d_i1_M+f_{h_i})m_i .                \tag{5}
$$
Indeed the inertia action is a scalar of order three, so its fixed three-power torsion is exactly the $\lambda$-kernel. This is all rational at the split prime. Divide these points once in the two-layer torsion. In the Kummer cocycle the inertia reading identifies this kernel with the residue coordinate; the Frobenius reading is the sum of the first digit of the old lattice and that of the scalar twist.
 This exhausts the local Kummer image by the local torsion computation away from three. The two grades identify locally.

With $P_\pm=P^0_\pm+\operatorname{diag}(f_{h_i})$, the new equations are
$$
           P_\pm m=R^\pm(x+Z^\pm m/2),\qquad
                   x+Z^\pm m\in\mathcal L_\pm .
$$
Whenever $P_\pm$ are invertible this gives exactly (2) with
$$
                      D_\pm=Z^\pm P_\pm^{-1}R^\pm .              \tag{6}
$$
In particular, if the chosen old class is killed by the actual input evaluations, then $m=0$ works and nothing changes. For a global inflation this holds for every actual column. The same statement need not hold for elements killed only by some *effective* input rows in a construction with additional dummy vertices. We distinguish these issues below.

## 5. Realizing prescribed blocks despite the unknown self block

We first use an elementary selection argument. The data $h$ for an individual prime are called its type. Take a sufficiently large finite supply of primes for each of finitely many required types. We can choose them so as to prescribe, **after seeing the self blocks** $-A_{ii}$ modulo scalar matrices, any bounded configuration of cross blocks of $P^0$, on a set of selected vertices having a single self color per type. All cross blocks are regular equivariant, with the reverse orientation fixed by the adjoint rule.

Indeed prescribe colors of unordered pairs, with a fixed orientation for each, independently uniformly from the finite palette of equivariant blocks. For each type with $N$ vertices a most frequent self color occurs on at least $cN$ vertices for fixed $c>0$. For every choice of such subsets we want every bounded cross-block pattern. A pattern on $d\ge2$ vertices has $\gg N^2$ edge-disjoint placements in those subsets. Greedily each placement costs $O(N^{d-2})$ possibilities out of $\gg N^d$. The probability of failure for fixed subsets and pattern is therefore at most $\exp(-c'N^2)$.
 A union bound over $\exp(O(N))$ choices works. Prescribe such good colors before choosing Frobenius elements, using §3. Ignore unused vertices. This proof does not assume independence of the unknown self colors.

It is consequently sufficient to design a matrix satisfying (4) with allowed cross blocks and with each prescribed self block congruent to its known color modulo the scalar identity. The actual remaining scalar is automatic, since both matrices kill $e$ and a scalar diagonal killing $e$ is zero.

Here is the first stage of the design. Suppose we want any effective list of $r$ actual columns $h_i$ balanced as in (3), and any effective constant matrix $P^0$ satisfying (4), without any condition on its self blocks. Suppose the resulting two matrices after adding $\operatorname{diag}f_{h_i}$ are invertible. Take $r$ divisible by three and larger than $|G|+\dim M$, as will hold in the application. We will realize the two effective calculations (6) up to **multiplication of the outputs by two**.

Duplicate each vertex. Work in the diagonal and antidiagonal subspaces of each pair, with respective coordinates $(x,x)$ and $(y,-y)$. These basis changes have Gram multiplier two, so adjoints in the new coordinates are unchanged. Let $U_i$ be a representative of the obtained self color. The desired self block $B_i$ on the diagonal subspace is realized by the within-pair block $B_i-U_i$. On the antidiagonal subspace this gives $2U_i-B_i$. Put the desired cross blocks on the diagonal subspaces only, realizable by half that block in each original position. All original antidiagonal subspaces are now uncoupled from their diagonal subspaces. They have unknown self blocks even after adding $f_{h_i}$. The vector $e$ has coordinate zero there.

For each original pair add a zero pair of type $h=0$ and an auxiliary pair of type $h=h_0$ with $f_{h_0}=1$. Balance (3) persists since $3\mid r$. Take for the zero pairs a common self representative $U$ with eigenvalue one on the vector $(\chi(g))_g$ of the regular representation, possible by adjusting the scalar. This vector lies in the one-dimensional $\chi$-eigenspace for left translation. Use $U$ as the within-pair block as well. Thus the zero pair has zero antidiagonal block and diagonal block $2U$. Couple its antidiagonal by identity to the corresponding original antidiagonal. This gives an invertible block $\left(\begin{smallmatrix}*&1\\1&0\end{smallmatrix}\right)$ in both signs after all first digits are added.

On the diagonal subspaces of the zero and auxiliary pairs together take the constant block
$$
                     \begin{pmatrix}2U&-2\\-2&2\end{pmatrix}
$$
with scalars meaning regular scalar matrices. This kills their part of $e$, and after adding the first digits the bottom right entry becomes zero in both signs. Thus this block is invertible as well. Its contribution to (6) cancels because it is repeated identically $r$ times. The auxiliary diagonal block $2$ is realized as for the original pairs by choosing a within-pair block, leaving freedom in the scalar on the corresponding antidiagonal.

On the auxiliary antidiagonals alone arrange a matrix
$$
                 1_r\otimes U' + T_r\otimes 1
$$
after adding the first digits. Here $U'$ is common, including the unknown self color, and $T_r$ is any symmetric scalar matrix with irreducible characteristic polynomial of degree $r$. Its diagonal is obtained by adjusting the auxiliary scalars just noted, and all its cross terms are free. Such a $T_r$ is multiplication by a generator of the field of size $3^r$ in an orthonormal basis for a suitable scaled trace form, since one can adjust the determinant class by the norm.
 Since in each sign the represented $U'$ has dimension $\dim M<r$, it has no eigenvalue of degree $r$. The auxiliary antidiagonal matrix is invertible. It has neither input nor output. These are all the couplings, and all preserve (4). On the original diagonal subspaces the input is unchanged and the output is doubled. This proves the first stage.

## 6. Free matrix calculation

We can now use the following unrestricted effective scheme. Take arbitrary rows $h_i$, separate freely chosen $F_i\in\mathscr F$ and **any** regular equivariant constant matrix $B$ satisfying $B^*=B$, without the constraint of killing $e$. Form
$$
                    \mathcal P_\pm=B_\pm+\operatorname{diag}F_i .
$$
Suppose these are invertible, and use them in (6) with the adjusted maps $\widehat Z,\widehat R$ in place of $Z,R$.

To see why this works, in the effective problem of §5 choose $a_i\in V$ with $f_{a_i}=F_i$, and use a pair of vertices of types $a_i+h_i,a_i-h_i$. On their antidiagonal subspaces prescribe the desired constant matrix $B$ freely. Add for each pair another pair both of whose types are $h_0$. On the latter antidiagonal use zero constant, so the first digit makes the actual block identity, with zero input and output. On the two diagonal subspaces take the scalar constant block
$$
                      \begin{pmatrix}2&1\\1&2\end{pmatrix},
$$
killing the corresponding vector $e$.

Account for the first digits of the original pairs. Their difference couples the antidiagonal to the diagonal by $f_{h_i}$. In either sign the resulting matrix and right side, in order original antidiagonal, original diagonal, and auxiliary diagonal, are
$$
   \begin{pmatrix}
        \mathcal P_\pm & f_h & 0\\
        f_h & 2+F & 1\\
        0 & 1 & 0
   \end{pmatrix}
   \begin{pmatrix}z\\p\\q\end{pmatrix}
       = \begin{pmatrix}R_h\\R_a\\R_{h_0}\end{pmatrix},
$$
where the lists $f_h,F$ are block diagonal and the signs are suppressed. This is invertible, with
$$
 p=R_{h_0},\qquad z=\mathcal P_\pm^{-1}\widehat R_h,\qquad
 q=R_a-(2+F)R_{h_0}-f_h z .
$$
The contribution to (6) is twice
$$
 \widehat Z_h \mathcal P_\pm^{-1}\widehat R_h+
 Z_a R_{h_0}+Z_{h_0}\big(R_a-(2+F)R_{h_0}\big).
$$
The last two terms are independent of $h$.

Repeat the entire construction three times, setting the evaluations $h_i$ to zero in the second and third copies but leaving $a_i,F_i$ and all matrices unchanged. This gives (3), since the sum within each pair is independent of $h_i$. The diagonal responses cancel identically. Only the first set of antidiagonal observations contributes. The number of effective vertices is divisible by three. Pad by useless groups of the same shape to reach the size required in §5. Applying §5 doubles the output again, for a total factor $4=1$. Thus the unrestricted scheme gives exactly (6). There is no claim that its effective columns describe the actual individual new residues.

Finally, any word $w$ in the generators of $\mathscr A$ can be used as a corner of an inverse. Use a unit upper bidiagonal $T$ with negatives of the successive generators as superdiagonal entries and take
$$
             \mathcal P=\begin{pmatrix}0&T^*\\T&0\end{pmatrix}.
$$
Here $*$ interchanges signs and takes the adjoint transpose. Group generators and their adjoints in the two signs are represented by actual regular blocks and their signed adjoints. Every appearance of a generator $(F,F)$ and its adjoint is an off-diagonal symmetric pair. These pairs occupy disjoint coordinates in $\mathcal P$, even with repetitions. A scalar congruence by sum and difference within each such pair puts the variable part on the diagonal, still with allowed first digits. For a congruence $U^t\mathcal P U$ replace $Z$ by $ZU$, $R$ by $U^t R$. The adjusted evaluation columns are linear functions of $h$ and the output is unchanged. Thus this is an unrestricted scheme of the kind just proved.

The opposite corner entries of the inverse are $w,w^*$ and the diagonal halves are zero. Placing $h,h'$ in the two corner positions yields exactly (1). Direct sums and scalar multiples realize all the claimed combinations. This proves §2.

## 7. Exactly which old global classes escape all adjusted evaluations

Let $X_\pm$ be the image in $H_\pm$ of all global inflations from $H^1(G,M_\pm)$ together with the torsion Kummers of $M_\mp^{G}$ on the opposite variety. Then
$$
                    X_\pm=\bigcap_{h\in V}\ker(\widehat R^\pm_h|_{H_\pm}).
$$
Indeed on restriction to $L$ a torsion Kummer is $u\mapsto f(u)w$ for $w$ in that opposite kernel, up to the normalization unit. This follows by dividing into the second layer. For the converse, if all adjusted evaluations vanish then on restriction to $L$
$$
                  x(u)=f(u)w,\qquad w=R^\pm_{h_0}x .
$$
This is because the full scalar dual of $H$ is available by local duality. The transformation law
$$
             f(gug^{-1})=\chi(g)\rho(g) f(u)\rho(g)^{-1}
$$
and equivariance of the restriction of $x$ force $w$ to be invariant for $\rho_\mp$, using some $u$ with $f(u)=1$. Subtract its torsion Kummer. The remaining global class is zero over $L$ and hence is inflated. This is an exact assertion even if $H^1(G,M_\pm)$ is nonzero or some of its members vanish everywhere locally. The latter have already been retained separately.

## 8. Removing Selmer dimensions

The exact equations (2) give a useful rank criterion. Suppose the constructed $D_+$ has rank $r$ on $V_+$ and the pairing
$$
                    (x,y)\longmapsto \Omega_k(D_+ x,y)
                          \quad(x\in S_+,y\in S_-)
$$
also has rank $r$. The same statement holds on the opposite side by transpose. Then the twist drops **both** Selmer dimensions by exactly $r$.
 In fact any $z$ in (2) belongs to $\operatorname{im}D_\pm$ and annihilates $S_\mp$ since both $x$ and $x+z$ do. The rank hypothesis makes this annihilator zero on that image, so $z=0$. Now (2) is equivalent to $x\in S_\pm\cap\ker D_\pm$. This argument needs no condition $D_\pm^2=0$.

For example, if $\mathscr A=\operatorname{End}(M)\times\operatorname{End}(M)$, then **any**
$$
         r\le\min_\pm\big(\dim S_\pm-\dim(S_\pm\cap X_\pm)\big)
$$
can be realized. By §7 the scalar readings $\beta(w,\widehat R_h^\pm x)$ span all functionals on $H_\pm/X_\pm$. Choose $r$ independent such functionals in each sign on the Selmers, realized by linear combinations if necessary, and pair them in order by (1) with the second algebra component zero. This yields a sum of $r$ operators of rank at most one on the entire old local space and a pairing of rank $r$ on the desired spaces. The preceding criterion applies. In absolute global dimensions add back the strict kernels, which are themselves inflated and so cause no change in the formula for the allowed drop.

A sufficient condition for the full algebra is that $\rho$ be absolutely irreducible and not isomorphic to $\rho\chi$. Indeed the group algebra acts onto the product of the endomorphism algebras of these two distinct absolutely simple modules by the density theorem, in any characteristic. More generally the two modules can be tested for this property over the enlarged algebra with the first digits included. Nothing in §§1–7 requires it.

## 9. Consequence for the full Weyl group

Assume the geometric and twisting inputs of **fano-ambient.md**, and finiteness of the 3-primary Tate–Shafarevich groups for the two fivefolds after twisting. Let $k$ not contain $\mu_3$, with full line group $W(E_6)$, and suppose the smooth surface is everywhere locally soluble. Then the modular calculation above proves existence of a global Kummer twist after a quadratic extension of the ground field and hence a rational point, using the degree-five argument of that note.

Indeed the initial twist construction there applies with no Brauer condition since $W$ is generated by involutions, so has no character of order three. Use the allowed disjoint quadratic extension, still denoted by $k$, so the line group remains full and the cyclotomic sign nontrivial. The joint line and cyclotomic group $G$ is either the product or the graph of the determinant. This follows since adjacent simple reflections have product of order three and all simple reflections therefore have the same image in every sign quotient.

Here are the needed finite representation facts, with $R=E_6$ the integral root lattice, $\Lambda=R^\vee$ and $M=R/3\Lambda$. The module $M$ is absolutely simple by the simple reflection argument of **fano-ambient.md** §2 and the nondegenerate form. The two twists are nonisomorphic since their determinants differ in dimension five. Neither has invariants, so there are no torsion contributions to §7. Moreover
$$
            H^1(G,M)=\langle\eta\rangle,\qquad H^1(G,M\chi)=0 .
$$
For the first claim a cocycle on $W$ is determined by its values on the six simple reflections, each in the associated negative eigenline, whereas the coboundaries have dimension five. A central trivial factor of order two makes no difference. The class $\eta$ is nonzero. Indeed project a line class to $\ell\in\Lambda$ by subtracting $h/3$, with $h=-K_X$. This gives a nonzero class modulo $R$ since $h$ is primitive in the Picard lattice. If $\eta$ were a coboundary, for some $u\in R$ we would have $(s_i-1)(\ell-u)\in3\Lambda$ for every simple reflection. Each simple root is nonzero in $M$, so $(\ell-u,\alpha_i)$ would be divisible by three for every simple root. This implies $\ell-u\in3\Lambda\subset R$, a contradiction.

In the product case the second cohomology assertion follows from the central involution acting by $-1$. In the determinant case write $v_i$ for the value of a twisted cocycle on $s_i$. We have $v_i\in\alpha_i^\perp$ since the action is $-s_i$. For nonadjacent nodes $i,j$ commutation gives
$$
                   (1+s_j)v_i=(1+s_i)v_j ,
$$
hence $v_i-v_j\in\langle\alpha_i,\alpha_j\rangle$. The affine lines $v_i+\langle\alpha_i\rangle$ and $v_j+\langle\alpha_j\rangle$ thus meet at a unique point. In any triple of pairwise nonadjacent nodes the three roots are independent by their diagonal Gram matrix, so the three intersections coincide. Number the long chain $1,2,3,4,5$ with node $6$ attached to $3$. The triples $135,156,146,246$ in succession share pairs, hence all six lines pass through one common vector $v$. Thus $v_i=(1+s_i)v/2$, giving a coboundary as claimed.

Set $\Delta=\dim\operatorname{Sel}_{+}-\dim\operatorname{Sel}_{-}$, with the plus side targeting $\eta$. It can be adjusted to $1$ before applying interpolation. For any good prime $q$ outside all current old data, take Frobenius $(w,-1)$ with $w$ either one simple reflection or a product of three commuting simple reflections. Both have determinant $-1$. Give $q$ a scalar twist of valuation one modulo three, while holding the old places fixed and allowing no other new ramification. Such a prime and scalar can be chosen at each step: choose $q$ also trivial in the elementary ray class quotient modulo cubes at all old places. The intersection with the joint splitting field is trivial by absence of order-three characters. The Frobenius line group is cyclic of order two, so the local class of $\eta$ vanishes.

The old plus local condition has dimension $\dim M^w$, by good reduction. The new plus condition has dimension $\dim M^{-w}$, since the full geometric three-primary torsion fixed by inertia is the $\lambda$-kernel, all rational such points on $J^\chi$ are in $M^{-w}$, and $\lambda$ kills every rational three-primary point on the source. Here we use that away from three the local quotient can be computed on three-primary torsion by the formal subgroup. Poitou–Tate, or the comparison of both Selmers with the strict and relaxed ones at that place, therefore changes $\Delta$ by
$$
                       \dim M^{-w}-\dim M^w.
$$
This is $-3$ with one reflection and $+1$ with three commuting reflections. Nonnegative sums realize any integer. The further split $p_0$ change in §1 leaves $\Delta$ fixed.

Now §8 applies with $r=\dim\operatorname{Sel}_{-}$, since the plus protected space has dimension one, the opposite zero and the two modules generate the full product algebra. The resulting Selmers are precisely $\langle\eta\rangle$ and zero. Let $A,B$ be the finite three-primary Tate–Shafarevich groups on the source and target. Cassels–Tate duality with the principal polarizations makes the two isogenies adjoint up to sign. The opposite kernel on $B$ is zero by the opposite Selmer, so $A\to B$ is onto. Both orders are squares by the alternating pairings at three, hence the kernel has square order. Its order is at most three by the plus Selmer, so it is trivial. This proves that $\eta$ is globally Kummer and finishes the reduction.

## 10. Application assuming the joint first-digit algebra is full

The following application of the interpolation argument handles arbitrary line groups, in particular those with nonzero torsion and inflation subspaces, **under the additional arithmetic hypothesis**
$$
       \mathscr A=\operatorname{End}(M)\times\operatorname{End}(M).
       \tag{7}
$$
The elementary proof in §9 did not use the extra results below. For (7) an explicit sufficient criterion is in **fano-digit.md** §4. It is enough to have absolute irreducibility of the single algebra generated by line operators and the first digits, since determinants then distinguish the two signs when $\chi$ is nontrivial. Adjoining one new split ramified scalar place gives all scalar matrices in the first-digit space. Subsequent scalar twists preserve (7): over the line and cyclotomic field they change each first digit only by a scalar. The hypothesis does not follow merely from the residual module being five-dimensional.

Assume the geometric and initial twist inputs in **fano-ambient.md**, the inflated-row comparison in **fano-brauer.md**, nontrivial cyclotomic sign, and finite three-primary Tate–Shafarevich groups. Then under (7), a smooth cubic surface whose adèles pass the Brauer–Manin test has a rational point. For transparency, the dependency on the inflated-row comparison is confined to §11. An equivalent abstract input to §§12–16 is an initial twist having the three properties at the end of §11.

Hereafter write $\Sigma_i$ for the **actual** first-isogeny Selmer space in sign $i=+,-$, $I_i$ for its intersection with the inflations from $G$, $T_i$ for its actual torsion Kummers and $\overline\Sigma_i=\Sigma_i/T_i$. Take the joint splitting field of the lines and $\mu_3$ for $L$, with no extra constants. Use a split ramified scalar place $p_0$ as in §1 and preserve all its local data. Thus
$$
 T_i\simeq M_{-i}^G,\qquad T_i\cap I_i=0 .
$$
Indeed all rational three-primary points on the corresponding target variety belong to that kernel by inertia at $p_0$. These dimensions persist. The torsion cocycles themselves usually change on twisting and must be replaced by the new torsion cocycles. This distinction is crucial to the construction.

Use the alternating Cassels–Tate forms $\psi_i$ on $\overline\Sigma_i$, pulled back from the respective principally polarized varieties. The following variation rule will be used several times. Let $x,y$ be two Selmer cocycles in one grade, and choose a continuous scalar primitive
$$
                  d\Phi_{xy}=\beta(x\cup y).
$$
It exists: locally on the cyclotomic field the two Kummer conditions identify and are orthogonal, hence this cup class vanishes there by the Brauer local-to-global theorem. Restriction is injective at three. Take all places of ramification of these primitives into the protected set in advance. At a finite list of new good primes prescribe Frobenii $s_j$ with $x(s_j)=y(s_j)=0$ literally, unramified on the chosen data. Change the twist by a scalar locally a cube on the protected set, ramified only at those primes modulo cubes, with valuations $b_j$. Then the same classes persist, and for a fixed nonzero convention factor
$$
          \psi_i^{\rm new}(x,y)-\psi_i^{\rm old}(x,y)
                     =c_i\sum_j b_j\Phi_{xy}(s_j).
             \tag{8}
$$
In the applications the primes split in $L$ except when explicitly stated.

For the calculation use the finite Cassels–Tate formula as in **fano-grid.md** §3, on the sequence
$$
        0\longrightarrow M_{-i}\longrightarrow J_{-i}[3]
                           \xrightarrow{\lambda}M_i\longrightarrow0 .
$$
Here $J_+=J_t$, $J_-=J_t^\chi$. On the middle module the scalar twist changes the differential of a cochain lift of $x$ by $a\cup x$, where $a$ is the scalar Kummer cochain in the sign line up to a fixed unit. Thus a primitive in the pairing changes by $-a\cup\Phi_{xy}$. At an old place with $a=du$, the transported local lift changes by $-u x$, and the two changes in the local representative combine to $-d(u\Phi_{xy})$. At a new place $y$ vanishes on the decomposition group, so the local lift term disappears. The invariant of the remaining cup is the stated multiple of valuation times Frobenius value. All other changes are unramified. This proves (8).

## 11. Arranging the initial conditions

Choose the initial twist over the disjoint quadratic extension of **fano-ambient.md** §5 and use **fano-brauer.md** §4 there. We retain all the required old conditions in every future step. The disjoint extension keeps the line and cyclotomic image. Over the line and cyclotomic field, restriction to any further subgroup of index prime to three preserves the additive first-digit image up to the scalar contribution. If the Sylow type already supplies a point by the reductions of **Weyl-prime-to-three.md**, or if $\eta=0$ globally, there is nothing to show. We discuss the remaining cases.

Initially force every inflation in $I_+$ to satisfy the cyclic tests $U(G)$ of **fano-brauer.md** §5. Indeed $H^1(G,M)$ comes from the line group, the possible kernel having order at most two. If an inflation violates a test, it still violates it on restriction to the three-part of that cyclic group, by transfer. This three-part has a fixed line by the finite classification there. Choose a good prime of that Frobenius and one of inverse Frobenius on the composite with the elementary ray quotient at the protected places. This permits a scalar of valuation one at each and locally a cube at the old places, with all other valuations zero modulo three. Both are allowed line places. The old local Kummer image at either of these primes is unramified, and after scalar ramification the new image intersects the unramified subspace trivially. To see the latter, if an unramified Kummer class from rational three-primary torsion had an inertia-invariant division, that division would belong to the $\lambda$-kernel since inertia acts through the primitive scalar. This forces the point to vanish. Thus the offending inflation is removed. The set of surviving inflations can only decrease. Also include $p_0$, which is an allowed place. The comparison of **fano-brauer.md** §4 still applies.

That comparison gives the vanishing of $\psi_+(\eta,y)$ on the intersection with $\mathcal C(G)$ of that note. By its §5 the quotient of $I_+$ by the intersection has dimension at most one. If needed, remove a nonzero value on a generator $y$ by a single additional split prime. The primitive $\Phi_{\eta y}$ is nonzero on the kernel of the line action intersected with the kernel of the elementary ray quotient: otherwise subtract an extended scalar character of that quotient to make it descend to the line group. This contradicts the nonlift calculation of that note for the remaining one-dimensional obstruction. Imposing trivial cyclotomic sign as well makes no difference by the index. Pick the corresponding good prime by Chebotarev and use (8) with the necessary nonzero valuation modulo three. All the classes in $I_+$ are zero at that prime, hence persist. The pairing against the intersection still vanishes by the comparison since we used an allowed place.

Finally arrange
$$
            \dim\overline\Sigma_+-\dim\overline\Sigma_-\quad
                          \text{odd}.
$$
If necessary choose a new good prime with negative cyclotomic sign and Frobenius of two-power order on the joint data, including the protected elementary ray field, the inflated cocycles and their primitives. Such an element exists by taking the odd part power of any element of negative sign. Its image in the elementary ray field is trivial. Normalize the inflated cocycles to vanish on the cyclic two-subgroup by subtracting coboundaries. The corrected primitives vanish there as well since they are then additive with values of order three. More explicitly, one first takes a finite quotient carrying the cochains and then makes the corrections on that same quotient by the cup coboundary identities. Thus (8) gives zero change on the inflated pairs. All inflations have trivial local class, so the old sets of Selmer inflations persist. The resulting change of the Selmer difference is
$$
                         \dim M^{-g}-\dim M^g ,
$$
as calculated in §9, where $g$ denotes the line action. This is odd since $g$ is semisimple and the eigenvalues different from $1,-1$ occur in inverse pairs. The torsion dimensions have not changed.

In sum the input for the remaining steps, besides (7) and the scalar place $p_0$, is

1. $0\ne\eta\in I_+$,
2. $\psi_+(\eta,I_+)=0$,
3. $\dim\overline\Sigma_+-\dim\overline\Sigma_-$ odd.

In particular the remaining construction does not require a formula for every inflated pair.

## 12. Singular interpolation and arbitrary recorded coordinates

We need a version of §§5–6 which records the new residues and allows singular matrices. We spell it out to avoid any use of inverse formulas for a singular matrix. In the unrestricted scheme of §6, with a list of types $h$, keep the variable $a=x+z/2$ and the output variable $z$ of (2). In each sign, use the system
$$
 x\in H,\qquad x+z\in\mathcal L,\qquad
                 \mathcal P m=\widehat R_h a,\qquad
                 z=\widehat Z_h m,                              \tag{9}
$$
suppressing the sign on each letter. Here $H$ in (9) is the corresponding downstairs old global image, with its strict kernel added separately.

This system is realized with an actual bijection of solution spaces, even for singular $\mathcal P$. First, §5 used invertibility only on the discarded subspaces: with $a$ as a given input, the original diagonal coordinates are preserved exactly and their output is doubled. All auxiliary variables are uniquely determined by the input. In §6 keep the first displayed block system, with its right-hand maps evaluated on $a$. The second and third rows solve the auxiliary coordinates uniquely, leaving the equation on the original antidiagonal without inverting its matrix. When padding for balance and to cancel the auxiliary outputs, use $r$ copies with the test types $h$ set to zero in those copies, with $r\equiv2\bmod3$ arbitrarily large. Retain all $a_i,F_i$ there. On those extra antidiagonals choose the free regular constant to be $T_r\otimes 1$, acting on the copy index with identity on every original coordinate, with $T_r$ as in §5. After adding the individual $F_i$ this is invertible by the same eigenvalue argument. Its right side after elimination is zero. Thus all extra antidiagonal coordinates vanish, even if the active matrix is singular. The diagonal outputs still cancel with multiplicity $r+1$, and the two factors of two still cancel. The active coordinates are retained unchanged. This proves (9).

A coordinate $m_j$ of this system has a literal reading by inertia. Take one actual site from each of the two duplicates of the corresponding original pair in §6, choosing one representative of each sign in that pair after §5. Their residues are $p_j+m_j$ and $p_j-m_j$. The difference reads $2m_j$ in **both** grades. Use tame generators normalized so the scalar Kummer character of a uniformizer reads one, transporting them as in §3. The two sites have the same scalar valuation, so the difference of the selected tame inertia generators, in the sense of product with inverse, acts trivially to the first digit on the new lattice over $L$. These assertions concern geometric inertia in the absolute Galois group, where all the cochains restrict to homomorphisms at this level. Accordingly any linear combination of the recorded coordinates can be read by a product of powers of such elements. We will use specified, unchanged coordinates. No statement about the residues on the auxiliary vertices is needed.

Here is a further consequence. In (9) one may use a square matrix $D$ over $\mathscr A$ **of any rank** by using
$$
                   \begin{pmatrix}0&D^*\\ D&0\end{pmatrix}
                   \tag{10}
$$
for the active matrix, and may read every one of its original coordinates by the preceding procedure. Here $D^*$ is the transpose with coefficient involution of §2. To justify this, express every entry of $D$ as a sum of words. A product of length at least two can be replaced by auxiliary coordinates: write $D=D_0+U T^{-1} V$ with $T$ a direct sum of upper bidiagonal matrices with identity diagonal and negative single generators as superdiagonal entries, and $U,V$ scalar blocks selecting endpoints and coefficients. This works for words of length one as well, so $D_0$ can be scalar. Replace $D$ in (10) by
$$
                    \begin{pmatrix}D_0&U\\ -V&T\end{pmatrix}.
$$
Give all added coordinates zero test type. Elimination of their invertible part and the adjoint part leaves (10) with unchanged original input, output and coordinate readings. Each first-digit generator occurs in a disjoint symmetric pair entirely in the added coordinates. Diagonalize each pair by scalar congruence as in §6, using zero types there throughout. These changes leave all recorded original coordinates unchanged. The unrestricted system now applies. The construction also respects direct sums of such systems with the common $a,z$ and with $z$ equal to the sum of the outputs.

## 13. Growing and distinguishing both Selmers

Write
$$
                    \Sigma_i=T_i\oplus I_i\oplus E_i.
$$
Given any $m\ge0$ we can pass to a twist such that the new dimensions increase by $m$ in **each** grade. The inflation spaces $I_i$ and every pairing on each $I_i$ are unchanged. The complement $E_i'$ in each grade has a basis with the following property. For each of its members $y$ and any $v\in M$ there is a $\delta\in G_L$ with
$$
 f_{\rm new}(\delta)=0,\quad y(\delta)=v,\quad
 y'(\delta)=0\quad\text{for all other basis vectors of both complements}.
                 \tag{11}
$$
All inflation and torsion classes also vanish on that element. Representatives of the old noninflation classes need not persist at this step.

First add observations for the old complements. In (10) choose
$$
                 D_i=\begin{pmatrix}1&-B_i\\0&1\end{pmatrix}
$$
in each sign, distributing input test types on the lower half of (10) only, in the second group of rows of $D_i$, with all other test types zero. In the coordinates of (10), solving gives zero on its lower half and on its upper half it gives $D_i^{-1}$ applied to the indicated input. Thus this system contributes zero output to $z$ for **every** $a$. The first group of upper coordinates reads $B_i\widehat R_h a$ in grade $i$. By (7) we can choose the matrix blocks $B_i$ independently as arbitrary matrices on copies of M. Indeed on the original inputs we use blocks in the full product algebra, implemented by the last paragraph of §12. By §7 the totality of the adjusted readings on $H_i$ has kernel the image of the torsion plus the inflations. Thus on $\Sigma_i$ it has kernel $T_i\oplus I_i$. Take a sufficient finite list of types. In distinct recorded rows we can read, for each chosen basis vector of $E_i$, its scalar coordinate times each one of the five basis vectors of M, putting zero in the corresponding rows of the opposite grade. Use the union of the two lists of types and enough zero rows to keep the two block sizes the same.

For each of the $m$ added pairs of classes, take one more system (10) with **all** test types zero. Set $D_-$ equal to the identity and choose $D_+$ of corank one on a sufficiently large sum of copies of M. Give its right kernel a generator with five successive entries a basis of M, and its left kernel, identified by $\beta$, a generator with five successive entries also a basis. This is possible by prescribing the kernel line and image hyperplane, then choosing any isomorphism of the quotient onto that hyperplane. In (10) the positive kernel lies in the upper half and the negative kernel in the lower half. In particular these have independent coordinate readings despite the transpose relationship. Again (7) permits these literal choices.

The combined system (9) has $z=0$, $a=x$ and exactly $m$ free new parameters per sign. This proves the dimension count. Old inflations persist as the same classes, since the actual new places are split. Torsion is replaced by the new torsion and contributes zero to all the specified readings by the inertia observation in §12. Take the old complement parameters and the new kernel parameters for the new complement. More formally, the indicated readings on the solution space have joint rank $\dim E_i+m$ in the sense of measuring that many independent scalar coordinates, and vanish on $I_i,T_i^{\rm new}$. The dimension count makes the joint kernel exactly their direct sum. We can therefore select lifts with those scalar coordinates as a basis. The inertia readings just proved give (11).

Finally, to preserve every pairing of two inflations, protect the primitives of (8) at the start. Each restricts to an additive character of $G_L$ since both cocycles vanish there. Include these characters in $H$ by enlarging $S$ initially. At all actual selected split primes the two classes vanish literally, and (3) gives zero sum of all the primitive readings. Formula (8) proves the asserted preservation.

## 14. Moving every other alternating entry at a single prime

Rename the result of §13 as the current twist. Set $C_i=I_i\oplus E_i'$ using the chosen representatives from that section. We can make every simultaneous prescribed change in the two alternating pairings on $C_i$ which vanishes on $I_i\times I_i$. At this step the dimensions of the Selmers may increase. We remove this issue in §15.

For each sign and each member $y$ of the private basis of $E_i'$, use a product
$$
                s=\prod_j[g_j,\delta_j],\qquad
        g_j\in G_k,\qquad \delta_j=\delta(y,v_j)
$$
where $\delta(y,v)$ is an element from (11). Impose
$$
                         \sum_j(\rho_i(g_j)-1)v_j=0.            \tag{12}
$$
The Frobenius candidate $s$ belongs to $G_L$ and kills every cocycle in the two $C_i$ literally. Indeed the reading on a conjugated inertia element is the translated reading, so the only possible nonzero sum is (12). It also lies in every abelian ray kernel.

For each other basis member $x$ of that same $C_i$, calculate the increment on $\Phi_{xy}$ by its differential. With $x(\delta_j)=0$ this gives
$$
                   \Phi_{xy}(s)
                       =-\sum_j\beta(x(g_j),\rho_i(g_j)v_j).    \tag{13}
$$
For instance in $g\delta g^{-1}$ the terms from $g,g^{-1}$ cancel and leave $\Phi_{xy}(\delta)-\beta(x(g),\rho_i(g)y(\delta))$. Multiplying by $\delta^{-1}$ cancels its primitive reading, with no cross term as $x$ is zero on the conjugate. All sums over commutators are additive for the same reason. On pairs not involving $y$ in either sign the increment is zero, since both cocycles vanish on each $\delta_j$. The reversed orientation is fixed by alternation of the resulting pairings.

Subject to (12), the right hand sides of (13) range over the full list of possible values. If a linear combination annihilates them, write $x$ for the corresponding combination of the other basis members. The functional on the direct sum of copies of M indexed by the $g$ factors through (12), so some $w\in M$ has
$$
                \beta(x(g),\rho_i(g)v)
                   =\beta(w,(\rho_i(g)-1)v)\quad(g\in G_k,\ v\in M).
$$
Perfection and invariance imply $x(g)=\rho_i(g)w-w$, up to a common sign. This is a coboundary, impossible for a nonzero combination of the selected cohomology basis. Only finitely many summands are needed for each prescribed vector.

We need one refinement for the next section: the total Frobenius should also satisfy $f_{\rm current}(s)=1$. All the commutators above have first digit zero because each $\delta_j$ does. Choose an inertia element from one of the actual new primes of §13, whose first digit is the identity. Multiply it by private elements (11) to kill all complement readings while keeping that first digit. This gives $\delta_0\in G_L$ killing both $C_i$ literally. Take an element $g_0\in G_k$ of negative sign and put
$$
                           s_0=[g_0,\delta_0].
$$
This lies in every abelian ray kernel and kills both $C_i$. The same commutator formula gives zero on every tested primitive, since both its entries vanish on $\delta_0$. Yet its first digit is $(\chi(g_0)-1)1_M=1_M$ by the transformation rule of §7. Include this extra factor.

Compose these operations for all basis vectors, setting the change on any already assigned entries to zero in subsequent operations. On each full product both entries of every test pair vanish, so all the primitive values add. Protect the cochains and choose a single fresh prime $q$ by Chebotarev with the prescribed total Frobenius on the finite data, also trivial in the exponent-three ray field. Use a scalar twist ramified only there modulo cubes, of valuation one, locally a cube at the old places. This is possible by the ray prescription. Both $C_i$ persist as the same classes and (8) gives the desired alternating values. All old and initial protected places, including those from §13, have remained unchanged.

## 15. Removing any additional dimensions while keeping the new pairings

The split prime $q$ of §14 changes the Euler difference by zero. The current $\Sigma_i$ contain the same $C_i$ and the new torsion spaces $T_i$, with trivial intersections. Indeed any nonzero new torsion class has a nonzero residue at $q$, whereas every member of $C_i$ vanishes there. There are equally many additional dimensions in both signs, say $r$.

**Detecting the extras.** Take a tame inertia generator $\tau$ at $q$ normalized as in §12. On $G_L$ the current first digit has $f(\tau)=1$. For any $g\in G_k$, set
$$
                     d_g=g\tau g^{-1}\tau^{-\chi(g)} .
$$
This kills $f$ and both $C_i$. On a class with residue $v=x(\tau)$ in sign $i$ the reading is
$$
                        (\rho_i(g)-\chi(g))v .
$$
If all these vanish, $v\in M_{-i}^G$. Subtract a new torsion Kummer with residue $v$, possible by the inertia calculation at $q$. The difference is unramified at $q$. Since the new local condition meets the unramified condition trivially, the difference is actually zero there. At all other places the local conditions are those of the twist immediately before §14. It is therefore a member of the **previous** Selmer with zero localization at $q$. This previous Selmer was $C_i\oplus T_i^{\rm prev}$. At $q$ the previous first-digit reading is identity by the extra factor $s_0$, so every nonzero previous torsion Kummer has nonzero localization there. Since all $C_i$ vanish at $q$, the difference belongs to $C_i$. This proves that the joint readings on $d_g$ have kernel exactly $C_i\oplus T_i$ inside the current Selmer.

**Correction with zero pairing cost.** Include $q$ and all ramification of current cochains and cup primitives of the $C_i$ in $S$. Use old data now at this enlarged stage. Every element $d_g$ defines a scalar evaluation on $H$, hence an $h\in V$ by duality. For these types $f_h=0$, so their adjusted readings are just their actual readings. They all vanish on both $C_i$, and by the preceding paragraph they span after scalar linear measurements the duals of $\Sigma_i/(C_i\oplus T_i)$. The strict kernel from §1 lies in $I_i$ and causes no loss. By (7) we can use the rank-$r$ construction in §8 with **only these types as effective testing rows**, together with zero types. This drops exactly the extra dimensions. We must check the actual stages of the realization, since (2) alone does not guarantee preservation of the literal classes in $C_i$ or the pairings.

Every $F\in\mathscr F$ can be obtained from an $h$ killing both $C_i$ under $R_h$. Indeed, start with any prescribed first-digit reading over $L$ and clear the complement readings one by one by multiplying by elements (11). Those elements are products of inertia elements at the growth primes of §13, so local cubeness of the switch at $q$ **at the growth places** preserves their zero first digit. They still have the same readings on the literal classes $C_i$. The inflations vanish automatically over $L$. Take $h$ representing the resulting scalar evaluation. Consequently one may choose $h_0$ and every $a_i$ of §6 with this vanishing. All actual types used in §§5–6 are then in the linear space of types killing both $C_i$. This includes duplicated pairs, auxiliary pairs, balance copies and any first-digit matrices introduced for the word construction. At every actual new prime, the Frobenius readings of the $C_i$ are therefore zero. All these classes remain literally unchanged.

In prescribing Frobenius for these actual types we can require the readings on all the tested primitives $\Phi_{xy}$ to be linear functions of the prescribed scalar evaluations $u_h$. To see this, take the subgroup of $G_L$ killing all the $C_i$. On it every $\Phi_{xy}$ is additive, as are all evaluations on $H$. Their joint image is a vector space. Its projection onto the scalar evaluations contains the full subspace being used, because the readings on both $C_i$ are already determined by $u_h$. Choose any linear section on that subspace. These extra prescriptions are unramified at subsequent candidate sites. They therefore do not interfere with the arbitrary evaluations on earlier scalar sources in §3: the earlier sources have independent inertia readings over all these finite data. The self-block selection proceeds unchanged. By (3), the sum of the resulting primitive readings is zero. Hence (8) preserves **all** pairings on the two $C_i$ in this corrective step.

After correction the current Selmers have exactly the dimensions of the original $C_i$ plus the respective torsion dimensions. In each sign the same literal $C_i$ and the current torsion give a direct sum: when a correction is made, the actual new sites have zero readings on $C_i$ and nonzero torsion readings for every nonzero invariant vector. When $r=0$ there is no correction and the conclusion already holds at $q$. Thus the alternating forms on $\overline\Sigma_i$ are exactly the prescribed forms on $C_i$.

## 16. End of the argument under (7)

Choose $m$ in §13 large and of the parity making $\dim C_+$ odd and $\dim C_-$ even, possible by §11. Require
$$
           \dim E_+'\ge\dim I_+-1,\qquad \dim E_-'\ge\dim I_- .
$$
On the positive side take the unchanged distinguished $\eta$ as first basis member of $I_+$. Its row against all other members of $I_+$ is zero by §§11,13. Set its remaining row to zero by §14. Pair the remaining basis of $I_+$ bijectively, with identity matrix, with the same number of complement members, with all other entries involving those partners zero up to alternation. The remaining complement space has even dimension, so arrange disjoint ordinary alternating pairs there. The resulting form has radical precisely $\langle\eta\rangle$ regardless of the fixed entries on $I_+$, since the equations at the partners first force all the other inflation coordinates to vanish. Do the same on the negative side with the entire $I_-$ and no omission. By §§14–15 we have these two forms on the corresponding Selmer quotients.

Here is the final parity argument, which uses finiteness. Write $A,B$ for the respective three-primary Tate–Shafarevich groups and $\lambda:A\to B$, $\lambda':B\to A$ for the two arrows. The restrictions of their perfect alternating pairings to the respective kernels have radicals
$$
        \ker\lambda\cap\operatorname{im}\lambda',\qquad
        \ker\lambda'\cap\operatorname{im}\lambda
$$
by adjunction. The two Selmer quotients map onto these kernels and their forms are the pullbacks. Thus the second kernel is nondegenerate and has even dimension. If $\eta$ had nonzero image in the first kernel, the first radical would have dimension exactly one. But
$$
               0\to\ker\lambda'\to B[3]\xrightarrow{\lambda'}
                     \ker\lambda\cap\operatorname{im}\lambda'\to0
$$
is exact by composition. The middle term has even dimension by the paired elementary divisors of the finite symplectic group $B$, a contradiction. Consequently $\eta$ is globally Kummer. Apply **fano-ambient.md** §§1–3 to obtain the desired rational point by the degree-five argument.

This extension beyond §9 is conditional on the indicated inputs, in particular (7). The unsolved question for using it on all groups is how to replace (7) when the algebra preserves a proper submodule of $M$ and the first-digit image does not break that submodule. The unrestricted interpolation §§1–7 remains valid without (7), but the private observations in §13 and the corrective rank calculation in §15 used it.
