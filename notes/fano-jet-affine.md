# Arbitrary tests against a pointed inflated lift

Research draft. Read with fano-jet-general.md and fano-jet-inflations.md. This strengthens the latter by putting **both** ends of a path on inverse blocks. In particular a dual test need not vanish on any of the reference inertias. We also use arbitrary reference elements alongside the scalar ones. All representations in the calculation can be reducible, and all finite splitting degrees are allowed.

## 1. Conventions and claim

Use the Tate lattice, scalar twists and sign conventions of fano-jet-general. Write $L/k$ for a finite Galois extension splitting the residual modules and containing $\mu_3$, $G=\operatorname{Gal}(L/k)$, $G_L$ for the absolute group over $L$. Write $\chi$ for the sign on $\mu_3$ and $\rho_s$ for the residual representation in sign $s$. Its underlying space $M$ has the invariant symmetric perfect form $\beta$. Grades successively change sign by $\chi$. Use the first-order normalization $\sigma=1+\lambda\bmod\lambda^2$ and put
$$
 R(h)=1+\lambda f(h)\bmod\lambda^2,\qquad h\in G_L
$$
for the old **already twisted** representation in use. Here $f(h)$ is self-adjoint for $\beta$, by preservation of the polarized pairing with the conjugation $\bar\lambda=-\lambda$ and multiplier $1\bmod 3$. It is independent of the starting sign. We work over the same number fields and with the usual Kummer local conditions.

Let $x\in Z^1(G,M_s)$ be inflated, with a genuine Selmer lift of length $n\ge2$. Thus at length two
$$
                    X=x+\lambda\xi\bmod\lambda^2 .
$$
Throughout, take the **positive** affine convention $g*w=\rho_s(g)w+x(g)$, so a fixed centre $w$ gives the local lift $(1-R)\widetilde w$. This changes the signs of the second coordinates of the auxiliary affine module and the centres compared with fano-jet-inflations. It agrees with fano-universal-jet §7.

Fix one or more scalar reference elements $\delta_i\in G_L$ with $f(\delta_i)=I$ (for instance the chosen unit scalar inertias). Write $t=s\chi^{n+1}$ for the test sign. For an arbitrary residual Selmer class $y$ of sign $t$ write
$$
             w_i=-\xi(\delta_i),\qquad v_i=y(\delta_i).
$$
Use any of the following endpoint pairs $(d,e)$, where $d$ is a vector and $e$ depends linearly on $y$:
$$
 \begin{array}{c|l|l}
     &d&e\\ \hline
 1&w_i-w_j&v_i-v_j\\
 2&\rho_s(g)w_i+x(g)-w_i&\chi^n(g)\rho_s(g)v_i-v_i
                               \qquad(g\in G)\\
 3&-\xi(h)-f(h)w_j&y(h)-f(h)v_j
                               \qquad(h\in G_L).
 \end{array}                                                     \tag{1}
$$
The three lines are differences of centres, differences after transport, and defects at a nonscalar reference. The factor in the second line is $\chi\rho_t=\chi^n\rho_s$, because a tame residue is a twisted evaluation. All the listed readings on $G_L$ are additive there.

For any two endpoints $A,B$, define the functional
$$
       y\longmapsto \beta(d_A,e_B)+(-1)^{n-1}\beta(d_B,e_A).
                                                                  \tag{2}
$$
**Claim.** In the sense of fano-jet-general §1, any set of output coordinates independent on the span of (2) can be prescribed in the obstruction to lifting $X$ one further step, after a scalar change at split good primes alone. The twist change is locally cubic at the old places. Both residual Selmer spaces are preserved by canonical residue continuation, with unchanged old localizations. The cocycle $x$ stays literally unchanged. Its two-layer lift is retained at the old places up to scalar transport and coboundaries. The higher layers can change. Lower errors are kept zero. There is no conclusion here that a new two-layer lift has **geometric** centres at every new prime.

## 2. Scalar columns for arbitrary reference elements

The number of distinct references in (1) needed in any instance is finite. Enlarge $S$ to kill the $S$-class group modulo three over $L$ as usual. Include all fixed ramification in $S$. We need columns $h_j$ for each reference element $\delta_j$ (now including arbitrary $h$ of line 3) satisfying the scalar reciprocity equations and **mutually isotropic with all translates**. They need not be unramified at $S$.

Here is an explicit construction. Add one private good prime of $k$ completely split in $L$ per reference to $S$, with the old twist and all original data unramified there. These primes have the ordinary unramified local condition and will not be twist sites. The scalar space $H=H^1(G_{L,S},\mathbf F_3)$ after enlargement surjects by residues onto one free regular $G$-module per private prime. Indeed one can prescribe arbitrary new valuations modulo three by Kummer and the previous class-group condition. The sign on residues makes no difference to freeness. Choose a $G$-linear splitting by lifting one free generator per orbit. Multiply each $\delta_j$ by private inertias so its evaluation on the lifted free generators and their translates is precisely the coordinate functional at its own distinguished private place. All the conjugate evaluation functionals are now independent. This alters none of the original data, including all readings in (1). The same modification can be applied to a scalar reference: the private inertias act identically on the Tate lattices.

The restriction of $H$ into the old direct sum of local scalar spaces upstairs is injective and Lagrangian by class field theory and Poitou–Tate. Use the alternating pairing $\Omega$ there with the fixed root of unity and local invariants. Its multiplier under $G$ is $\chi$. Take a column $h_j$ with $\Omega(h_j,z)=z(\delta_j)$ for $z\in H$, translating it equivariantly (with the corresponding sign convention on transported evaluations). Replace the columns, including their translates indexed by $i$, by $h_i+z_i$, $z_i\in H$, where
$$
                   \Omega(z_i,h_l)=-\Omega(h_i,h_l)/2
                         \qquad\text{for all }l .
$$
Independent evaluations give solutions, and one can choose them on representatives of the free orbits and translate. All new pairings are zero. This construction uses division only by two.

At a new physical split prime $q$ of type $j$, take the distinguished Frobenius equal to $\delta_j$ on the prescribed old finite data. The scalar character $B_{q,1}$ over $L$ with residue one there, no other new residue, and old column $h_j$ exists uniquely by the scalar source construction of fano-interpolation §3. Transport it to $B_{q,g}$ at every conjugate. Use the usual signed self-adjoint raw Frobenius matrix $C$; no centering correction is needed by isotropy. Each physical prime contributes one regular cocycle $B_q$ over $k$ restricting to the array of transported scalar characters, by Shapiro. Projecting a regular coefficient $e_g$ to $\rho_r(g)m$ gives the downstairs corestriction source of residue $m$ in sign $r$.

As in fano-jet-general §§3–4 and fano-jet-inflations §2, separate physical primes into binary blocks. Balance an array by requiring its sums over physical primes to vanish separately for each reference type and transported orientation. A finer subdivision into types with identical references is allowed. Use zero raw readings between blocks. The alternating triple templates on balanced combinations from distinct blocks are freely prescribable as in those notes. We explain the only modification needed for the possibly ramified columns. The initial element $\delta_j$ used for a new block need not have zero previous source readings. Multiply it by previous tame inertias to give zero on **all** earlier source characters, including their translates. This does not change any old datum. Use the same resulting baseline in all vertices of that type. The resulting readings on previously chosen primitives disappear by balance in the new block. The prescribed commutators of two earlier inertias then give any triple changes, preserving old data and the source readings. One need only use these commutators on earlier balanced combinations. Each such primitive exists upstairs, since the cup of balanced combinations from two different blocks vanishes locally everywhere, and class-group triviality gives the degree-two local-global injection. Their exchanges by reciprocity use only balance and zero cross readings. All within-block edge specifications are independent as before.

## 3. Graphs, transpose and affine first lift

Use paired physical copies as in fano-jet-general §2. Each reference type contains a multiple of three copies. On the paired diagonal we specify $C$ below to be signed self-adjoint and to kill the sign array $\chi(g)$ constant in the physical primes of the block. Write $C_r$ for the represented matrix reading coefficients $\rho_r(g)m_q$ at distinguished Frobenii. With $F=\operatorname{diag}(f(\delta_{j(q)}))$ put
$$
                        P_r=F-C_r .
$$
The signed exchange rule gives
$$
                C_r^\dagger=C_{r\chi},\qquad P_r^\dagger=P_{r\chi}
                                                               \tag{3}
$$
for the sum of the $\beta$ pairings on **physical** vertices. This follows entry by entry from $\rho_r(g)^\dagger=\rho_r(g^{-1})$ and the factor $\chi(g)$ of the reversed symbol. All $P_r$ used will be invertible.

The scalar twist $A_b$ of block $b$ is the sum of the $B_q$ projected by $e_g\mapsto\chi(g)$. It has zero old localization, unit residue at each physical prime of its block, and zero distinguished Frobenius reading at every new place. Write $a_b=0,1$ for its switch. At physical $q$ with Frobenius $\mathcal F_q$ and generator $\tau_q$, the fresh local equation is
$$
    X(\tau_q)=0\quad(a_b=0),\qquad
    X(\mathcal F_q)=D_q X(\tau_q)\quad(a_b=1),\qquad
    D_q=\frac{R(\mathcal F_q)-1}{\sigma-1}.
                                                               \tag{4}
$$
The numerator reduces to zero mod $\lambda$ because the place splits, and the denominator is a uniformizer times a unit. The quotient is an integral linear operator with reduction $F_q=f(\delta_{j(q)})$. It need not be invertible. Equation (4) follows directly by division by $\sigma-1$ in the torsion module: for the active local cocycle, writing $X(\tau_q)=(\sigma-1)p$, the desired Kummer reading is $(R(\mathcal F_q)-1)p$.
 The point $\lambda^r p$ at precision $r$ is fixed by inertia and Frobenius by these equalities. Conversely active inertia gives no invariant Tate rank, so local Kummer classes come from local torsion at these primes away from three. The inactive condition is the usual good reduction one.

A residual class $z$ in sign $r$ is continued in an active block by source residues
$$
                    m=P_r^{-1}\big(z(\delta_{j(q)})\big)_q .       \tag{5}
$$
This is forced by (4). Every type-constant array is sent by $P_r^{-1}$ into a balanced array in the constructions below. Thus (5) changes no old localization. Conversely subtract the global sources for an arbitrary residual Selmer class on the new twist. The remainder is an old cocycle by the inertia sequence. The same equation (5) implies that the removed sources have zero old localization, proving equality of the two residual spaces through this continuation. The $x$ in §1 is unchanged since $x|_{G_L}=0$. The continuation is canonical on classes since global coboundaries vanish on the references. Torsion Kummers continue to the corresponding torsion Kummers by the first digit of the scalar action.

For the first lift use the affine module
$$
             D:\quad g(a,p)=\chi(g)(a,\rho_s(g)p+a x(g)).
$$
For each $q$ choose a vector $m_q$ below and map the regular module by
$$
            e_g\longmapsto\chi(g)(1,\rho_s(g)m_q+x(g)).
$$
Write $(A_b,U_b)$ for the resulting sum of images of $B_q$ on one block, and put $L_b=A_b x-U_b$ with pointwise product. This gives $dL_b=-A_b\cup x$ and
$$
               X_{\rm new}\equiv x+\lambda(\xi+\sum a_b L_b)
                                                 \pmod{\lambda^2}. \tag{6}
$$
Thus in the notation $(\phi,\phi x-\xi)$ for the old affine cochain the change is exactly $\sum a_b(A_b,U_b)$. Since $m$ is balanced and each type count vanishes, this increment is locally a $D$-coboundary at the old places by corestriction. That is the change by local scalar transport and a change of division in (6).

At an active new prime equation (4) through the first two layers becomes
$$
      F_q m_q=-\xi(\delta_{j(q)})+
                 \sum_{p,g} C_{q,pg}\chi(g)(\rho_s(g)m_p+x(g)).
                                                               \tag{7}
$$
Indeed $x$ vanishes on both generators and $\xi_{\rm new}(\tau_q)=-m_q$. At an inactive block (6) is unramified.

## 4. Endpoint matrices

All formulas here prescribe the paired diagonal. The dot product on the physical vertices counts both members of a duplicate pair. Use an ordinary block with one scalar reference $i$ and $C=0$ there, so its affine answer is $m=w_i$ and its dual answer (5) is $v_i$. In an endpoint block we want a physical probe $p$, balanced by type, so that the two answers satisfy
$$
          p^t m=d,\qquad p^t P_t^{-1}(y(\delta_{j(q)}))_q=e.       \tag{8}
$$

For lines 1 and 2 of (1) use respectively (2) and (3) of fano-jet-inflations §2. Explicitly choose $u$ equal to one on three duplicate pairs of one type (or any positive multiple of three pairs there), zero elsewhere. For line 1 let $b$ have sums $1,-1$ on types $i,j$ respectively, zero otherwise, disjoint from $u$ in a separate type. Take
$$
                          C=(ub^t+bu^t)\otimes I .
$$
For line 2, all vertices use type $i$, with $b$ disjoint from $u$ of sum one. Let $\Delta$ have distinguished reading $\chi(g)$ times the $g$-coordinate minus the identity coordinate, translated on all other rows. Use
$$
                     C=ub^t\otimes\Delta + bu^t\otimes\Delta^* ,
$$
where the last star is the signed adjoint. These are self-adjoint in the signed sense, have cube zero since $u^tu=u^tb=0$, and kill the sign array. Thus $P_r$ is invertible. On a type-constant input its inverse adds $u$ times a vector and so has balanced output.
 Equations (7) and (5) have solutions $m_q=w_{j(q)}+u_q d$ and $v_{j(q)}+u_q e$ respectively. In line 2, $\Delta$ reads $\rho_s(g)w_i+x(g)-w_i$ on the affine array and $\chi(g)\rho_t(g)v_i-v_i$ on the dual one. Choose $p$ a suitably rescaled difference of a pair in $u$ and a spare pair in the same type. Then $p^tu=1$ gives (8).

For line 3 take two types $A,B$ with references $h,\delta_j$ and first digits $D_0=f(h),I$. Match each duplicate pair of $A$ to a distinct duplicate pair of $B$, leaving further spare pairs of $B$. Take positive multiples of three of both matched and spare pairs. In coordinates constant within each duplicate pair use on each matched pair of pairs the symmetric scalar matrix
$$
                 C=\begin{pmatrix}1&-1\\-1&1\end{pmatrix},
\qquad
 P_r=\begin{pmatrix}D_0-I&I\\I&0\end{pmatrix},\qquad
 P_r^{-1}=\begin{pmatrix}0&I\\I&I-D_0\end{pmatrix}.
$$
Take $C$ zero on the spare pairs. These matrices kill the sign array where required and again send type constants by $P_r^{-1}$ into balanced arrays. There are no affine shifts in the readings of $C$ since only identity orientations occur. Thus the affine outputs on matched $A,B$ respectively are
$$
                  w_j,\qquad w_j-\xi(h)-D_0 w_j ,
$$
and the dual outputs are $v_j,v_j+y(h)-D_0v_j$. A spare pair of $B$ has answers $w_j,v_j$. This proves (8) by the difference of a matched and an unmatched $B$ pair, scaled by $1/2$.

In every case complete the complementary paired antidiagonal as in fano-jet-general §2. The new feature in line 3 is a nonzero scalar paired-diagonal self-entry, which only changes the scalar identity in the corresponding self color, already adjustable by the choice of Frobenius lift.
 More explicitly, on each subtype take many duplicate pairs with a common self color modulo scalar, using the finite pattern selection of fano-interpolation §5. On these antidiagonals prescribe the doubled self representative plus a symmetric scalar matrix of irreducible characteristic polynomial of degree larger than $\dim M$. Such a matrix is obtained from multiplication in a finite field with a scaled trace form. It makes $P_r$ invertible on this summand in both signs since the repeated represented operator $F_q$ minus the doubled self representative has no eigenvalue of that degree. The physical self block, the half sum of the diagonal and antidiagonal entries, has the prescribed color modulo scalar. The rest is achieved by free cross entries and tame choices of Frobenius lifts. Pad the numbers of pairs in each subtype in multiples of three. In particular matched and spare pairs can each be subdivided according to the probe, retaining matching counts. All physical probe sums and contractions below are preserved in the residue field.

## 5. Elimination and the obstruction coordinates

At each grade retain **all** old local discrepancies as outputs. Select for the inverse only the projection of the global differential to coboundaries and the fresh equations. Include the strict degree-two obstruction among the outputs, with the fixed old representatives of fano-jet-general §5. The strict kernel in degree one on the enlarged group remains the old strict kernel: unramified classes trivial at the original $S$ restrict to zero upstairs by the class-group condition, hence are inflated and vanish at all split primes. This applies also when adding the private primes of §2.

The leading inverse first solves the projected global equation by a fixed complementary cochain $Y$. Use as fresh equation $(1-a_b)X(\tau)+a_b(D X(\tau)-X(\mathcal F))$, with leading $D=F$. At a right hand side $r_b$ the correction by the global sources is
$$
 m_b=
 \begin{cases}
 r_b-Y(\tau_b),&a_b=0,\\
 P_r^{-1}\{r_b+Y(\mathcal F_b)-F Y(\tau_b)\},&a_b=1 ,
 \end{cases}                                                    \tag{9}
$$
where $r$ in $P_r$ denotes the sign of the correcting grade. This is affine on binary inputs. With zero right hand side its variable part is
$$
                 P_r^{-1}\{Y(\mathcal F_b)-C_rY(\tau_b)\}.        \tag{10}
$$

Use the integral cochain lifts and triangular series of fano-jet-general §5 with this simpler inverse. In detail, lift the residual parity modules over $\mathbf Z_3$ separately. Choose evaluations on lifts of the global sources equal to the prescribed units on inertias and lifts of $C_r$ on Frobenii, identically zero on other blocks. This is possible by taking arbitrary cochain lifts with the finitely many evaluations fixed on a fine enough quotient. Use the actual evaluations for fresh equations with a parity lift of $F$ for the leading operator. With the global projected differential lifted to kill the source lifts, (9) is then a true lifted inverse, since the chosen lifts of $P_r$ are invertible. The discrepancy from the actual operator has positive filtration. On a fresh equation it has the additional term
$$
             a_b (D_q-\widetilde F_q)X(\tau_q)
$$
of positive filtration. After the inverse this term involves no new variable besides $a_b$ because it is supported on that very block. Thus it cannot contribute to the highest terms below.

We specify why the last output on a **moving** test is read by a fixed linear combination of the old and strict errors. If the strict error vanishes, solving the selected equations gives an actual global cocycle in that grade by the first-error argument of fano-jet-general §5. Its fresh local conditions are solved, and its old discrepancies pair with the unchanged localizations of the test. For a strict error take an old representing cocycle $K$ in degree two, with fixed old local primitives. At a fresh $q$ choose an unramified local primitive with value zero on $\mathcal F_q$, possible by changing the primitive by an arbitrary unramified character in the residual modules. It has zero on $\tau_q$ as well. Subtracting that primitive to make an actual local cocycle does not affect the solved graph (4) in the error layer.

The Poitou–Tate correction for $K$ against the old test uses the old local primitives and a fixed global primitive of $K\cup y$, unramified outside the old places, as in fano-jet-general §5. Against the **added sources** of (5) it vanishes. Here is a check by compact-support cup products. Upstairs $\operatorname{res}_L K=dR$ with an old primitive $R$ by the class-group condition.
 Include these finitely many $R$ among the old data read by Frobenii. By the restriction-corestriction projection formula, pairing the relative class $(K,\text{local primitives})$ against a corestricted source is the sum upstairs of the pairings of $R$ minus the local primitives against that source. This follows also by subtracting the differential of $R$ in the relative complex. At old places the sums vanish since the upstairs distinguished source columns are balanced with their residues from (5). At new places only the distinguished ramified coordinate of each source can contribute. Its contribution up to common sign is the contraction of $R(\mathcal F_q)$ against the residue $m_q$, since the chosen local primitive has zero reading there. Again this vanishes on summing by type. Thus the strict correction is indeed the same fixed old correction. The dimension of the output coordinates is independent of the number of switches.

The leading old output on added sources with arbitrary residues $m_q$, tested in sign $t$ when the correcting sign is $t\chi$, is
$$
                 \pm\sum_q\beta(m_q,y(\delta_{j(q)})).            \tag{11}
$$
To see this pair the global source with the **old** $y$ and use ordinary reciprocity. At the fresh sites the latter is unramified with precisely the indicated readings. The common sign depends on the invariant convention. This computation involves no factor of $[L:k]$.

## 6. Degree calculation

Choose the initial family of cochains with the old lift at zero and the first-order adjustment (6), using arbitrary higher cochain lifts of its coefficients with fresh evaluations zero on other blocks. The first error has filtration at least two for every choice of switches. The equations are solved in the selected coordinates by the iterated lifted inverse as in fano-jet §4. Use the inclusion-exclusion degree on the binary variables with values in the filtered additive groups **before** taking any digits.

For $r\ge1$ the bound in grade $r$ for cochains and outputs is $2r-1$. The grade-one cochain is (6), of degree one. The weight-$j$ change of the global and old local equations uses at most $j$ variables, by the scalar action and old scalar transports. The initial fresh changes use only their own block. Inverting the projected global equation adds no variable, and (9) adds at most one.
 Starting with the constant old cochain, the first nontrivial changes have filtration two, using at most two variables before the inverse. Starting in positive grade $r-j$, the bound before the inverse is $2(r-j)-1+j\le2r-2$, with equality requiring $j=1$. The weight-two action on the original mark also attains degree two at $r=2$ and is included next. This proves the bound inductively. Each highest symbol for $r\ge2$ must therefore end with a **fresh inverse variable**, through (10), and the resulting cochain symbol is an array of ordinary global sources. In particular its strict output is zero.

At $r=2$, before the inverse, the only mixed global equation involves
$$
            A_i\cup L_j+A_j\cup L_i+(A_iA_j)\cup x               \tag{12}
$$
for distinct blocks, where $A_iA_j$ is pointwise. This follows by the chosen first digit and the mixed second digit of the scalar action. It has a genuine primitive on the allowed group by fano-jet-inflations §5, (9)–(10): replace the affine coordinate $P_i$ there by $-U_i$ here. Explicitly the cochain (12) equals, up to a differential, the symmetrized cup of $(A_i,-U_i)$ and $(A_j,-U_j)$ under $(a,p),(b,q)\mapsto aq-bp$. Each of these is corestricted from a balanced array on distinguished vertices. Upstairs the restricted cup with the other vanishes locally everywhere. The projection formula and the old class-group condition therefore give the assertion without dividing by the splitting degree. On $G_L$ (12) reduces to $A_i\cup L_j+A_j\cup L_i$ exactly.

For $r>2$ the highest input is a first change $A_i\cup z$ on a preceding maximal source $z$ from other blocks. All such sources below the final stage are balanced, as verified in §7. The same argument using the corestriction of $A_i$ gives a genuine primitive. In each case the projected global inverse therefore produces an actual primitive $Y$ with the negative of this differential.

On an unused block the readings inside the braces of (10) are the primitive readings of fano-jet-general (3) modulo arrays constant by reference type. Indeed, on restriction to $L$ the difference from a chosen primitive unramified off the earlier arguments and $S$ is an additive character. Its accidental inertia on the new block is exactly removed by the subtraction $C_rY(\tau_b)$; the other cross readings vanish. Inertia conjugates with the indicated residual action, since the differential at an unused inertia vanishes in either argument. This is true also of (12), as $x$ and every earlier increment have zero on that inertia. Remaining old characters have type-constant readings. Testing on arbitrary balanced arrays supported in the distinguished orientations determines the asserted equivalence modulo constants. No assumption that an individual unbalanced source has primitives is involved.

## 7. Transmission and extraction

For a single desired generator (2) use $n$ inverse blocks $Q_1,\ldots,Q_n$ with endpoint matrices $A,B$ at $Q_1,Q_n$, all other $Q$ ordinary. Use $n-1$ ordinary scalar blocks $P_1,\ldots,P_{n-1}$. On the endpoint blocks take probes $p_1,p_n$ as in (8). On intermediate $Q_i$ choose balanced paired probes $p_i$ with nonzero squared sum, for instance values $1,-1$ on one pair each, zero elsewhere. On each $P_i$ choose paired weights $b_i$ with nonzero sum. Pad as above. Prescribe exactly the triple templates
$$
 T_{q,r,l}=(p_{i+1})_q (b_i)_r (p_i)_l,
 \qquad q\in Q_{i+1},\ r\in P_i,\ l\in Q_i,\quad 1\le i<n ,
                                                               \tag{13}
$$
on distinguished orientations, with alternating exchanges, conjugates and no mixed orientations. Here $T$ is the contraction of the primitive of the negative cup as in fano-jet-general (3), restricted to balanced arguments. Other independent templates are zero, including all interpath triples. Multiple paths use disjoint blocks.

The variable part in (10) propagates as follows.

* A scalar differential contracts a constant-in-type array on its block, so it must occupy a $P_i$ in (13). The preceding source must give a nonzero probe reading at the neighboring $Q$. At grade two the two terms in the restriction of (12) give exactly this rule, with the initial reading $-d$ from $L_b$ at an endpoint by (6) and (8). An ordinary block has zero initial probe reading.
* At an ordinary $Q$ the new reading before the inverse is a multiple of the prescribed probe plus a type constant; the inverse on these paired vectors is the identity. At a $P$ there is only a constant. All are balanced. At an endpoint without an incoming probe the inverse can turn type constants into new probe readings, but the resulting array is still balanced by §4.
* To obtain an incoming probe at an endpoint one needs a chain of nonzero readings from some endpoint of the same path. Tracing back through (13), one cannot use the final endpoint a second time, since all indices are distinct. Thus the chain must have started at the other endpoint, requiring $n-1$ transmissions. No such array is needed until the terminal stage. This proves the balance assertions of §6 by induction on the grade, including for sums of different terms.

The only contribution to (11) in degree $2n-1$ must be a nonconstant input at a terminal endpoint, since every other output is balanced. There are exactly enough stages for a full traversal from the other endpoint **starting at grade one**. In particular an incidental reading produced from type constants at a later stage cannot reach its terminal slot in time. The last contraction at, say, $Q_n$ is
$$
 \sum_q\beta\!\left(
       (P_{t\chi}^{-1}(p_n u))_q,\ y(\delta_{j(q)})\right)
       =\beta\big(u,\ p_n^t P_t^{-1}(y(\delta_{j(q)}))_q\big)
       =\beta(u,e_B)
$$
by (3) and (8), with $u$ the transmitted vector. The other direction gives the same scalar factors from the $n-2$ intermediate squared probe sums and $n-1$ ordinary scalar sums. Each reversed triple changes sign.
 Thus the top coefficient is a unit multiple of (2), with no group order factor. This includes $n=2$ with a single triple and no intermediate probes. The argument rules out all other degree $2n-1$ terms involving variables of different paths.

Take arbitrarily many disjoint copies of paths spanning the required output coordinates. Keep all lower old and strict errors, and in the final layer quotient by the kernel of the selected output. This is a fixed finite filtered group. The extraction argument of fano-jet §8 applies verbatim: all lower errors use at most $2n-3$ variables per summand and vanish at the origin, so have simultaneous vanishing probability bounded below independently of the copy count. Every character nontrivial on the selected last layer has mean tending to zero by $2n-1$ grouped Cauchy–Schwarz differences on the disjoint top monomials. Fourier inversion gives a choice solving the lower equations and attaining any selected last-layer value. This proves §1.

## 8. Exact annihilator with a spanning frame

Assume now that the $w_i-w_j$ span $M$; this holds for the complete line centres. For a given test $y$, all functionals (2) vanish if and only if there are $P\in\operatorname{End}(M)$ and $c\in M$ with
$$
 \begin{gathered}
   P^\dagger=(-1)^n P,\qquad
   P\rho_s(g)=\chi^n(g)\rho_s(g)P,\qquad
   P x(g)=\chi^n(g)\rho_s(g)c-c,\\
   P f(h)= f(h)P,\qquad
   y(h)=-P\xi(h)+f(h)c
                    \qquad(g\in G,\ h\in G_L).
 \end{gathered}                                                  \tag{14}
$$
For necessity, a linear relation among the $d$ gives the same relation among the $e$ by testing (2) against spanning $d$'s. Thus $e=P d$ on every endpoint with a unique $P$. Equation (2) gives the stated adjoint relation. Line 1 gives $v_i=P w_i+c$, and line 2 gives the two identities involving $g$ by subtracting two choices of $i$ and then substituting back.
 Applying the same argument to line 3 gives the remaining identities. Conversely (14) implies $e=P d$ throughout (1), which suffices. The proof only needs finitely many $h$, since all these readings of $y,\xi,f$ range through a fixed finite quotient.

To compare directly with the affine tests of fano-universal-jet §11, take the untwisted first digit $f_0$ so that $f=f_0+\phi I$ on $G_L$ and write
$$
       B=(\phi,\phi x-\xi),\qquad dB=dB_0,\qquad
       U=B-B_0,\qquad Q(a,m)=a c+Pm .
$$
The identities involving $g$ say exactly that $Q:D\to M_t$ is equivariant. In particular $y-QU$ is a cocycle. Its restriction to $G_L$ is
$$
                         f_0(h)c+Q B_0(h).
$$
Hence it factors through the fixed quotient of $G$, the untwisted first digit and $B_0$. Equivariance plus the adjoint identity also give automatic transport at any new split prime of the present construction: if $y=Y_0+QU$ with (14), its continued residues in (5) are $c+P m_q$. Indeed (7), $P f=f P$ and the equivariance of $Q$ give (5) upon substitution. The candidate affine tests here may still include old global inflations from the line group. Vanishing of the actual obstruction on this exceptional space is a **separate** task. In particular this rank computation alone does not give the next lift.

## 9. Preserving geometric centres at every new site

There is a strengthening when the scalar references are a $G$-stable affine spanning set of line centres as in §8, with the given lift pointed at them. In this case all the new first lifts can be required to be the local geometric lifts of lines. The resulting span of functionals on the tests is **unchanged**.

For line 1 of (1), take the reference on the support of $u$ and its spare copies to be $j$, counted as their own type for balancing. Take $u$ with values only zero and one. The new centres there are $w_i$ and $w_j$ respectively. The same choice of values of $u$ in line 2 replaces $w_i$ on its support by $g*w_i$, still a line centre. Ordinary blocks do nothing.

In line 3 retain the matched pairs of §4. Use the spare uncoupled scalar pairs now with references from the entire spanning set, including spare copies of $j$. Write $C_0$ for the matrix in §4 including zero on the uncoupled pairs, $P_0=F-C_0$. Let $a$ be the indicator of the $A$ vertices, $l$ the indicator of the matched $B$ vertices. Choose a paired physical weight $b$ on the uncoupled scalar pairs with
$$
             \sum b_q=0,\qquad
             \sum b_q w_{j(q)}=D_0 w_j+\xi(h).
$$
The affine span and invertibility of two give these weights. Replace $C_0$ on the paired diagonal by
$$
                         C=C_0+ab^t+ba^t ,
$$
using only identity orientations. This remains signed self-adjoint and kills the sign array. Since $P_0^{-1}a=l$ and $P_0^{-1}b=b$, the perturbation after $P_0^{-1}$ is $l b^t+b a^t$ with cube zero, by the three disjoint supports. Consequently $P_r$ remains invertible.

For a type-constant input $z$,
$$
                  P_r^{-1} z=P_0^{-1}z+l\,b^tz
$$
because $a^t P_0^{-1}z=0$. This is balanced. The fibre under (7) now has **exactly** $m_q=w_j$ on all $A$ and all matched $B$, and $m_q=w_{j(q)}$ on every spare pair. The probe from a matched $B$ pair minus a spare $j$ pair therefore gives the new endpoint
$$
               d=0,\qquad
               e=y(h)-D_0 v_j+\sum b_q v_{j(q)} .                 \tag{15}
$$
The antidiagonal and the selection argument are unchanged; the extra term has no individual self entries. At every new active prime, the two-layer cocycle (6) thus has inertia value $-\lambda m_q$ and Frobenius value $-\lambda F_q m_q$, exactly the two-layer local cocycle of the fixed line of that centre. At the new inactive primes the lift is unramified, as required by good reduction.

The annihilator is unchanged: lines 1–2 still give $v_i=P w_i+c$ with all the affine and adjoint conditions of §8. Testing (15) against the spanning differences of line 1 forces
$$
            y(h)-D_0(Pw_j+c)+P(D_0w_j+\xi(h))=0 .
$$
Varying $j$ and subtracting therefore gives $[P,D_0]=0$ and $y(h)=-P\xi(h)+D_0c$ exactly as in (14). Conversely those conditions suffice for vanishing. Equal annihilators mean equal spans. This is a statement at length two at the new places, not a claim of matching all geometric divisions in higher layers.
