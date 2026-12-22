# Simultaneous Selmer switching on the 243-cover

Working note, 21 December 2026. This is conditional on the stated geometric, arithmetic and local hypotheses. It does not prove the general cubic-surface theorem. The aim is to isolate the remaining obstruction, including arbitrary excess in the old local conditions. Notation at variance with the earlier note is specified here.

## 1. Setting and target

Use [prym.md](prym.md) §§1–4 for the Prym isogenies \(j,d,j^\chi,e\), kernel modules \(T,U,W\), local table, and marked norm condition. Use [vertex-pro3.md](vertex-pro3.md) for the proposed degree-\(3^5\) cover. Let \(G_0=W(E_6)\times\langle\epsilon\rangle\times\langle\chi\rangle\) with the last two independent sign coordinates. Put \(R=E_6/3E_6\) modulo its radical, an orthogonal module of dimension five, and
\[
 C=\epsilon\oplus\epsilon\chi R.
\]
The \(3^6\) labels form an affine space under \(C\). Coordinates on labels are \((i,v)\), \(i\in\mathbf F_3,\ v\in R\). The affine translation cocycle is \(\theta=(c,b)\) with full joint image \(C\) over the field of the linear data. Thus \(c\) is the affine cocycle of the three binary roots. The character \(\chi\) is cyclotomic. We assume \(G_0\) and the full translation image throughout.

There are \(n\) geometric branches in each block, \(6\mid n\), with \(n\) sufficiently large. The combined branch and linear group is
\[
 G=S_n^{C}\rtimes(C\rtimes G_0).
\]
Set \(L=\mathbf F_3[\Omega]\) on all the branch letters, \(\Delta=\langle1\rangle\), \(L^0=\ker(\deg)\), \(N\subset L\) the functions affine-linear on the labels, \(F=N/\Delta\simeq C^*\simeq C\). Use the dot product on \(L\). The subspace \(N\) is totally isotropic. Define
\[
 U=L^0/\Delta,\quad V=U/F=L^0/N,\quad
 V^*=F^\perp=N^\perp/\Delta,\quad M=N^\perp/N.
\]
In this note \(F\) denotes the six-dimensional module, not a Frobenius. The projection of the branch cocycle \(\eta\in H^1(k,U)\) to \(F^*\simeq C\) is \(\theta\), by evaluation on affine functions. Its two components map to zero individually upon lower inclusion \(F\hookrightarrow U\), since they are the coboundaries modulo constants of suitable scalar multiples of \(i^2\) and \(Q(v)\), with \(Q\) the invariant quadratic form.

**Additional hypotheses used.**

1. The geometric linear image on \(T\) is the full symplectic group in sufficiently large dimension, independently of the internal symmetric groups. Over these data the translations on \(W\) are \(\operatorname{Hom}(U/F,T)\), the affine \(F\) has a Galois lift inside \(W\), and the further translations to arrange \(\tau(\mathrm{Fr})=0\) when a branch letter is fixed are independent. The group arguments below require only the consequent ability to choose the connecting map on Frobenius invariants with any rank and kernel containing the invariant \(F\) vectors. The total auxiliary group over \(G\) must have no additional homomorphisms to sums of branch or linear modules. This holds for a perfect symplectic group acting on sums of its natural module.
2. The principally polarized sixfold of [prym.md](prym.md) §6 gives the lower inclusions for \(F\) on this cover. More explicitly, write \(B_1=B^\chi\), \(B_2=B\), with isogeny \(\lambda:B_1\to B_2\) of kernel \(F\), and dual \(\lambda':B_2\to B_1\) of kernel \(F^\chi\). Let \(\mathcal A_q,\mathcal A'_q\) be their ordinary local Kummer images. Let \(\mathcal D_q,\mathcal D'_q\) be the local conditions on \(U,U^\chi\) for \(d,e\), and \(\mathcal L_q,\mathcal L'_q\) their preimages on \(F,F^\chi\). Assume
\[
 \mathcal A_q\subseteq\mathcal L_q,\qquad
 \mathcal A'_q\subseteq\mathcal L'_q.
\]
We allow arbitrary finite excess at old places.
3. The initial marked condition \(\tau\) is everywhere locally Kummer and the companion plane cubic is locally soluble everywhere. The companion \(\phi\)-isogeny and its dual have kernels \(\epsilon,\epsilon\chi\), and \(c\) is its distinguished Selmer class. The companion remains locally soluble at a new twisting prime whenever the binary triple has a fixed root there.
4. Ordinary \(\mathcal A\) contains \(\theta\) but excludes \(c\) on its own at at least one protected place. This is the useful mixing condition. It implies that the only ordinary global classes supported on the two original cocycles \(c,b\) lie in \(\langle\theta\rangle\). The *larger* lower condition \(\mathcal L\) necessarily contains both \(c,b\) globally. No equality at the mixing place is assumed.

**Target of the argument.** Denote by \(\mathcal V\) the image of \(\mathcal D\) in \(H^1(V)\) at each completion, and \(\mathcal V^\vee\) the pullback of \(\mathcal D'\) to \(H^1(V^*\chi)\). These are dual by local Tate duality. We seek
\[
 \operatorname{Sel}_{\mathcal L'}=0,\qquad
 \operatorname{Sel}_{\mathcal V}=\langle\bar\eta\rangle,\qquad
 \operatorname{Sel}_{\mathcal V^\vee}=0,\qquad
 \operatorname{Sel}_\phi=\langle c\rangle,\quad
 \operatorname{Sel}_{\phi^\vee}=0.
\]
This gives \(\operatorname{Sel}_{\lambda'}=0\) and surjectivity of
\[
 \operatorname{Sel}_{\lambda}\longrightarrow
 \bigoplus_q(\mathcal L'_q/\mathcal A'_q)^*
\]
by Poitou–Tate (the star here means ordinary linear dual). Moreover \(\operatorname{Sel}_e=0\), because the projection of an \(e\)-class to \(F^\chi\) is in the annihilator of \(\mathcal L\), hence in the zero ordinary dual group. Its lift to \(V^*\chi\) is then in the zero pullback group. The image of \(\operatorname{Sel}_d\) in \(H^1(V)\) is exactly the indicated line. Its kernel consists of lower \(\mathcal L\)-classes mapped into \(U\). This last kernel is **not** proved Kummer here. The dimension of the ordinary \(\lambda\)-group can be made arbitrarily large, in one parity. The parity is fixed by the initial data in the switches used below.

## 2. Cohomology checks

We record
\[
 H^1(G,V)=\langle\bar\eta\rangle,\quad
 H^1(G,V^*\chi)=0,\qquad
 \dim H^1(G,M\chi)\le1 .
\]
For these computations the internal symmetric groups have trivial first and second cohomology with trivial mod-three coefficients, by abelianization and the Schur multiplier. The same holds for the Weyl group in degrees one and two. In degree two for the latter one may argue directly: a central extension by a cyclic group of order three has a unique involution above each simple reflection; conjugating the power of a product by a lift inverts it while fixing its central value. Hence all Coxeter relators lift exactly. Shapiro gives \(H^1(G,L)=0\), since the stabilizer of one letter has the indicated symmetric and linear factors. The same holds after a \(\chi\)-twist by the independent central sign in the linear stabilizer.

The dimension-five Weyl module is absolutely simple. Indeed a nonzero stable subspace contains a root by subtracting a reflection and then contains their entire orbit. The root reflections span and separate vectors. The module has no invariant alternating form and its commuting ring is scalar.

For clarity, \(H^1(W(E_6),\operatorname{End}R)=0\) follows from the rigidity of the reflection representation over the dual numbers. A cocycle gives a representation lifting the given one over \(\mathbf F_3[z]/z^2\). Each simple reflection acts by \(1-v_i f_i\) for a rank-one direct summand, with \(f_i(v_i)=2\). Any two simple roots remain independent after reduction, and their two covectors do also. For nonadjacent roots commutation forces both cross entries to vanish. For adjacent roots the braid relation forces \(f_i(v_j)f_j(v_i)=1\): the conjugate reflections have identical negative lines, spanned respectively by \(v_j-v_i f_i(v_j)\) and \(v_i-v_j f_j(v_i)\). Rescale along the Dynkin tree to make both cross entries \(-1\). The Cartan matrix is therefore the original constant one, of rank five modulo three. As the six vectors generate and the covectors separate, the map from six free coordinates has exactly the kernel of this constant matrix. The resulting representation is a change of basis of the original lift.

Now \(H^2(G,\mathbf F_3)=H^2(G,\chi)=0\) by the extension spectral sequence. In total degree two the terms from the elementary translation group \(C\) are the exterior square and Bockstein copy of \(C^*\). The central \(\epsilon\) kills terms of odd tensor degree in \(C\). The exterior square has no trivial or \(\chi\)-part by the orthogonal irreducible summand. In addition \(H^2(G,C^*)\) injects into \(H^2(C,C^*)\), after passage through the block group, since the potentially remaining \(H^1(G_0,\operatorname{End} C)\) vanishes by the rigidity calculation and independence of \(\chi\). The internal group does not affect these low degrees. The only survivors on the translation group are Bockstein terms. The exact sequence
\[
 0\to\mathbf F_3\to N\to C^*\to0
\]
maps these by cup with the affine translation class injectively into \(H^3(C,\mathbf F_3)\), since the products \(x_i\beta x_j\) of basis characters with their Bocksteins are independent. Thus \(H^2(G,N)=0\). The degree sequence and Shapiro now give \(H^1(G,V)=\langle\bar\eta\rangle\), with nonvanishing from the upper projection. Similarly \(H^1(G,U\chi)=0\), whence \(H^1(G,V^*\chi)=0\) since \((F^\chi)^G=0\).

There is a direct proof of the last bound. Write \(D_{\mathrm{int}}=S_n^C\). Then \(M^{D_{\mathrm{int}}}=\mathbf F_3[C]/N\), since every invariant modulo \(N\) is invariant under internal transpositions, and every block constant is automatically orthogonal to \(N\). The exact sequences with the permutation module give
\(H^1(D_{\mathrm{int}},M)=N^*\): the internal invariants in \(L\) map to zero in \(N^*\) since \(3\mid n\). After twisting by \(\chi\), this has no \(C\rtimes G_0\) invariants. Thus it remains to consider \(J=\mathbf F_3[C]/N\) over the affine group.

On the translation group \(H^1(C,J)\simeq H^2(C,N)\) since the full function module is regular. The part of \(H^2(C,\mathbf F_3)\) mapping into this group is a quotient of its Bockstein copy, since cup with the translation class exhausts the exterior square. That quotient has odd central \(\epsilon\)-sign. The remaining part embeds in \(H^2(C,C^*)\), where the terms of even central \(\epsilon\)-sign belong to \(C^*\otimes C^*\), with no \(\chi\)-invariant after twisting. Hence
\[
 H^1(G,M\chi)=H^1(G_0,J^C\chi)
 =H^1(G_0,\operatorname{Sym}^2(C^*)\chi)
 =H^1(W(E_6),R).
\]
Here functions whose first differences are affine are quadratic modulo affine functions, by the unique polynomial expansion with individual exponents at most two. Independent signs leave only the cross term \(i\,\ell(v)\) in the last equality. By §10 of vertex-slice.md this is a one-dimensional group with cocycle, up to scalar,
\[
 g\longmapsto i\langle gL_0-L_0,v\rangle ,
\]
where \(L_0\) is a line class. On an element with zero affine translation, \(\chi=1,\epsilon=-1\), and Coxeter line action \(g\), this class is detectable on a two-cycle of labels \((i,v),(-i,-v)\) with \(v\in R^g\), because the affine line discrepancy pairs nontrivially with \(R^g\).

### Weyl elements and label tests

Use the simple reflections \(e_i-e_{i+1}\) followed by \(h-e_1-e_2-e_3\). In the coordinates \(ah+\sum x_i e_i\) modulo three, subtract a multiple of \(H=3h-\sum e_i\) to make \(x_6=0\). Under reflections applied in the listed order the Coxeter element \(g_*\) has
\[
 R^{g_*}=\langle (0,2,1,0,2,1,0)\rangle,\quad
 R^{-g_*}=0,\quad
 (g_*e_6-e_6)_{\rm red}=(0,1,1,1,1,2,0).
\]
These follow by applying \(x\mapsto x+(x\cdot r)r\) successively, reducing after the word. The first vector pairs to 2 with the third. Its orbit consists of all 90 vectors of norm \(-1\). To reproduce the short finite check, initialize a set with the vector, apply each of the six reflections to each new element, reduce by the stated \(x_6\) convention and reinsert until closed. The orbit has size 90. Equivalently, in the \(D_5\) orthogonal coordinates \(a+x_i\) for \(i=1,\ldots,5\), the even signed permutation subgroup gives all 80 vectors of support four, and applying the remaining reflection also produces the ten vectors of support one. The norm is minus the sum of the squares. Every nonzero quadratic form is nonzero on at least one of these vectors, by first testing individual coordinates and then summing over signs on each four-element support to isolate each mixed term.

In \(W(D_5)\) also use the element \(g_0\) with a negative four-cycle and a negative singleton. Its characteristic polynomial is \((X^4+1)(X+1)\), so it has no fixed vector, a one-dimensional negative eigenspace, and order eight. It acts semisimply over \(\mathbf F_3\). In particular a prescribed kernel adjustment through \(F\) may be chosen on its eigenspaces by averaging.

## 3. Choice of new primes and exact local conditions

All old bad places and previous support primes are protected by requiring the new twist multiplier to be a local cube there. Use the exponent-three ray class quotient, with large enough modulus, and Frobenius prescriptions in finite Galois extensions. Unless indicated otherwise a prime may be required to have trivial class in this quotient. Then a multiplier of valuation one there modulo three and zero elsewhere modulo three, a cube at the protected places, exists by the definition of the ray class group. Only cube classes matter. The product version uses the product of the two ray classes.

Require a Frobenius with zero label translation, so it fixes the label origin and the root of \(g\) corresponding to zero. At least one letter in each fixed block is fixed. Choose internal permutations arbitrarily subject to these requirements. The marked norm class can be made zero on this Frobenius by the independent translations in hypothesis 1, using one of the fixed letters. This ensures local solubility of the companion and the marked norm condition and gives a local point of the new cover at the fixed ramification point.

The following independence observations justify the evaluation prescriptions below. Both simple modules \(\epsilon,\epsilon\chi R\) have vanishing \(H^1(G_0,-)\) by a central sign. Their \(\chi\)-twists do also. Thus the only inflation classes on the two untwisted factors over the marked data are \(c,b\) respectively, by restriction to the translation subgroup \(C\). On the twisted factors there are none. The two simple modules and their twists are pairwise nonisomorphic. Restrictions of independent classes modulo these inflation directions can be evaluated freely on the kernel of all the marked data, by simplicity and the scalar endomorphism rings. These evaluations are independent of the exponent-three ray condition. For example commutators with a negative central sign fill the corresponding nontrivial summand. The auxiliary group has no abelian quotient of order three, by the stated geometric hypotheses and the central sign on \(C\).

### Inert moves

Use the following two choices, with the Frobenius action on each column indicated by its fixed dimension. Here \(f_+=\dim F^{\rm Fr}\) and \(f_-=\dim(F^\chi)^{\rm Fr}\).

| move | \(\chi\) | \(\epsilon\) | line element | \(f_+\) | \(f_-\) | old companion / dual |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| I | \(-1\) | \(-1\) | \(g_0\) | 0 | 2 | 0 / 1 |
| II | \(-1\) | \(+1\) | identity | 1 | 5 | 1 / 0 |

Choose the branch permutation of order prime to three, e.g. induced by the labels and trivial on the internal coordinates, with optional transpositions. On \(U\) each of its two sign eigenspaces is nondegenerate under the dot product. For each sign choose the kernel of the connecting map of [prym.md](prym.md) §3 to contain the corresponding \(F\)-eigenspace together with a dual totally isotropic subspace pairing perfectly with it. An arbitrary further middle subspace is allowed. Write \(k_\pm=2f_\pm+m_\pm\) for these kernel dimensions. Hypothesis 1 permits this by choosing a lift on the symplectic module \(T\) with ample positive and negative eigenspaces exchanged by the pairing. The image rank in each case is the dimension of the corresponding \(U\)-eigenspace less \(k_\pm\).

The lower conditions \(\mathcal L,\mathcal L'\) then coincide with \(\mathcal A,\mathcal A'\) at this prime. Indeed their unramified intersections are zero: the common \(d,e\) directions from §3 of prym.md are the annihilators of the connecting kernels by duality of the two kernel sequences, and the chosen dual test vectors detect every \(F\)-direction. At a good place with ramified twist, ordinary \(\lambda\) Kummer images for \(B_1,B_2\) have zero unramified part and attain all possible inertia residues. This follows because the inertia-fixed 3-primary torsion is the respective \(\lambda\)-kernel and \(\lambda\) kills that kernel. Thus \(\dim\mathcal A_{\rm new}=f_-\) and \(\dim\mathcal A'_{\rm new}=f_+\). Their inclusions in the lower conditions force equality, by the local cohomology dimension formula.

For any Selmer structure define \(\kappa\) as its dimension minus that of the dual group. By Poitou–Tate the variation of \(\kappa\) is the variation of the local dimension. The local table yields
\[
 \Delta\kappa_d=k_- - k_+,\quad
 \Delta\kappa_\lambda=\Delta\kappa_{\mathcal L}=f_- - f_+,\quad
 \Delta\kappa_{\mathcal V}=f_- - f_+ +m_- -m_+ .
\]
In the last identity the kernel dimension of \(H^1(F)\to H^1(U)\) does not change under twisting, and cancels. The companion Euler changes are \(+1,-1\) respectively. A pair of moves increases \(\kappa_\lambda\) by six and leaves the companion Euler invariant. Since the internal permutations allow many cycles of both signs, the independent middle dimensions allow arbitrary cumulative adjustment of \(\kappa_{\mathcal V}\) for sufficiently many pairs.

### A split conversion of pure classes

At this step take \(\chi=\epsilon=+1\), line action \(g_*\), and zero shifts of both label types. Then \(f_+=f_-=2\), one from each summand. Choose the action on \(T\) with no fixed vectors, for example \(-I\). Although the label permutation need not have order prime to three, the map of unramified cohomology \(F_{\rm Fr}\to U_{\rm Fr}\) is injective. Indeed differences of fixed letters detect both summands: use the nondegenerate fixed line of \(g_*\) in \(R\) and the three \(i\)-values. The common local \(d,e\) dimensions are zero by the local table. Again both lower conditions are the ordinary Kummer conditions.

At this split place the *new* two-dimensional ordinary condition contains no nonzero pure \(\epsilon\)-class and no nonzero pure \(R\)-class. To check the first assertion on the Hermitian lattice \(M_{\rm lat}=E_{6,\mathcal O}+\lambda E_{6,\mathcal O}^\vee\) of [prym.md](prym.md) §6, the \(\epsilon\)-direction in \(M_{\rm lat}/\lambda M_{\rm lat}\) is represented by \(\lambda L_0\), where the line means its projection to the dual root lattice. The inertia action on the \(\lambda^2\)-torsion is multiplication by \(1+u\lambda\) with \(u\) a unit modulo \(\lambda\). Thus a Kummer class with pure nonzero \(\epsilon\)-residue must arise from this target vector up to a nonzero scalar. Lift it to the \(\lambda^2\)-torsion. The \(R\)-component of Frobenius discrepancy, modulo \((g_*-1)R\), is a nonzero multiple of \(g_*L_0-L_0\): the extra elliptic scalar \(1+z\lambda\) affects only the \(\epsilon\)-coordinate. This rules out a pure \(\epsilon\)-class. The condition is Lagrangian for the local cup product and the two component planes are nondegenerate and orthogonal. Thus its projection to the \(R\) plane is surjective, which rules out an intersection with that same plane by orthogonality. This proves the second assertion.

The change of \(\kappa_{\mathcal V}\) at this prime is zero since both local dimensions for \(d,e\) agree and the lower dimensions agree. The change of \(\kappa_\lambda\) and the companion Euler change are zero also.

## 4. Killing the lower dual while keeping the companion small

The controlling space for the ordinary directions below is
\[
 Z=\operatorname{Sel}_{(\mathcal L')^\perp}\subseteq\operatorname{Sel}_\lambda .
\]
Using this smaller group matters: it is exactly dual to the enlarged lower condition for \(e\) even at the old places. The projection of the marked class puts \(\theta\) in \(Z\). At every new place used here, \(\theta\) is zero locally and the lower and ordinary Kummer conditions agree.

1. Repeat move I until the enlarged lower group \(\operatorname{Sel}_{\mathcal L'}\) and the dual companion group both vanish. Each nonzero old class can be made nonzero on a relevant Frobenius by the evaluation observation: both the \(\epsilon\chi\) and the \(\epsilon R\) summands have a nonzero fixed direction for this element. The target condition is now zero on each group, so neither can grow. No new class is introduced when killing the other. This takes only finitely many primes.
2. Repeat move I another \(N_0\) times. Every available new inertia residue in \(F\) occurs globally in \(Z\) at each step, since the old dual is zero. Thus \(Z\) grows by \(2N_0\), the rank of its projection to \(H^1(k,\epsilon)\) grows by at least \(N_0\), and the companion group grows by \(N_0\). Its pure \(R\) subspace, i.e. the kernel of that projection on \(Z\), has dimension at least \(N_0-O(1)\): all the projected characters are unramified outside the earlier fixed set and the \(N_0\) new primes, each of which can supply at most one inertia coordinate. Finiteness with bounded ramification gives the constant.
3. If necessary, perform a bounded number of split conversions. Prescribe the localization of \(Z\) onto the full two-dimensional old condition. This is possible using one pure \(R\) class to obtain its nonzero \(R\)-coordinate and a class whose \(\epsilon\)-projection is independent of \(c\) for the other. No pure \(R\) class of \(Z\) can be a multiple of \(b\), by the protected mixing condition. Also demand nonzero localization of a companion class other than \(c\). The two simultaneous nonzero \(\epsilon\)-tests are possible even when dependent, because a vector space over \(\mathbf F_3\) is not the union of two proper affine hyperplanes. The \(R\) evaluation is independent. Any new dual class is zero at the prime by reciprocity against the old space: its new local condition intersects the old one trivially. Hence the two dual groups remain zero, and \(Z\) and the companion group have unchanged dimensions by their Euler ratios. But any pure \(R\)-class of the new \(Z\) is zero locally by the split conversion. It therefore lies in the old pure \(R\) subspace, and that old subspace loses precisely one direction. This **increases** the dimension of the \(\epsilon\)-projection of \(Z\) by one.

4. Use move II exactly the current companion dimension minus one times. At each step require a nonzero localization of an \(\epsilon\)-projection of \(Z\) other than \(c\), and a nonzero localization of a companion class other than \(c\). Both are possible as above. The new dual lower condition has only one ramified direction and no unramified part, and the old \(Z\)-class detects that residue by reciprocity. Thus both dual groups stay zero. The companion dimension drops one, while \(Z\) grows by four. The dimension of its \(\epsilon\)-projection can drop by at most one, since only one old condition has been imposed. The number of moves II equals \(N_0+O(1)\), so taking sufficiently many split conversions at step 3 supplies the required extra \(\epsilon\)-directions. Their number is bounded independently of \(N_0\).

This gives the two companion targets and \(\operatorname{Sel}_{\mathcal L'}=0\). When three-primary Tate–Shafarevich groups are finite, the companion class is then Kummer by the square-order argument. The quantities \(m_+,m_-\) at the inert moves can be chosen so that \(\kappa_{\mathcal V}=1\) at the end of these steps, for arbitrarily large \(N_0\). Indeed the baseline variation is fixed per type and the number of required moves after step 1 is known. The two available integer ranges for the extra middle dimensions per pair contain intervals much larger than the fixed changes. Increasing \(N_0\) allows either sign of any fixed correction, and all intermediate values. This choice does not affect the lower or companion calculations.

## 5. Removing mobile classes on the quotient

It remains to address the two groups for \(V,V^*\chi\), now of dimension difference one. A class in the latter maps injectively, on the global Selmer group, to \(H^1(k,M\chi)\). Indeed a global class in the kernel comes from the lower \(F^\chi\), whose induced Selmer group is zero. We explain why every pair consisting of a class outside \(\langle\bar\eta\rangle\) in the former and a nonzero class in the latter can be made to lose one direction in each group.

Use a split \(\chi=+1,\epsilon=-1\) prime. For the line action choose identity except in the exceptional inflated case below; in that case use \(g_*\). Both choices satisfy \(F^{\rm Fr}=0\), with the same assertion after twisting, and the companion also has zero local \(H^1\). Thus none of the four initial targets already attained changes. Choose zero label shifts and at least one fixed letter over the origin.

Consider first a class with nonzero restriction to the absolute subgroup fixing the finite branch and auxiliary data, in either \(V\) or \(M\chi\). The restriction image contains, modulo affine functions, a nonzero subspace of the quadratic functions of the labels. Indeed a vector nonconstant within a block yields all within-block coordinate differences by transpositions and conjugation, hence all block sums; these are the block functions since \(3\mid n\). Otherwise the vector is already a block function modulo affine functions. Taking repeated differences with respect to translations yields a nonzero quadratic modulo affine functions: in the unique polynomial with individual degrees at most two, take a suitable derivative of total order two below the leading degree. For the identity line element these quadratics are fixed by inversion of all labels. They are detectable on invariant letter combinations obtained from opposite labels minus twice the origin, using internal permutations chosen accordingly. Such combinations have zero total and zero first moment, so belong to \(N^\perp\). A nonzero quadratic is nonzero on some such test.

The exceptional possibility for the twisted middle projection is inflation from \(G\), where the sole potential class is the cross cocycle in §2. The given auxiliary group contributes no other inflation classes by the hypothesis on its kernel. In that case take \(g_*\) instead of identity. Use a two-cycle of labels \(\pm(i,v)\) with \(v\) on the fixed line of \(g_*\), and the origin again. This detects the cross cocycle. It can also detect a member of any nonzero \(G_0\)-stable space of quadratic functions coming from the first class. Indeed otherwise all its quadratics vanish on the planes with \(v\) on any conjugate of this line. Testing \(i^2\), the mixed terms, and then the pure forms contradicts the orbit calculation in §2. Although the action on all labels need not be semisimple, the required cycles here have order one or two and the internal permutations can realize them.

Accordingly prescribe the two old evaluations nonzero locally. For both classes this can be done simultaneously: the joint restriction image projects to the two indicated spaces, and the two conditions to avoid are proper affine subspaces. Only the first condition requires adjustment in the exceptional inflated case. After that, select a single test \(m\in U^{\rm Fr}\) with both pairings nonzero, again by the same two-subspace argument. In this local calculation \(H^1(F)=H^1(F^\chi)=0\), so \(H^1(V),H^1(V^*\chi)\) are the original local branch groups.

Choose the common connecting kernel to be precisely \(\langle m\rangle\). By §3 of prym.md the original unramified conditions each lose one direction, and the chosen two classes detect those losses. The new ramified directions cannot occur globally by reciprocity against the old opposite class. Both global groups therefore drop by one. In prescribing the Frobenius, vary the connecting-map component after the global evaluations: the geometric translation group has no quotient with values in the branch modules, so this does not change the two evaluations. If an unrestricted trivial character in the evaluation fields requires a nontrivial ray class, use a second prime with inverse ray class modulo cubes, same split signs and identity line element, and zero connecting kernel. It leaves these groups and the companion and affine conditions unchanged. Both primes may be handled by a single global twist multiplier. The prescribed marked local conditions hold by hypothesis 1.

Iteration ends at the target dimensions since \(\kappa_{\mathcal V}=1\) and \(\bar\eta\) is retained. This argument does **not** simultaneously control the polarization groups. Their later width-one adjustments can use \(\chi=+1,\epsilon=-1\), identity line element and zero connecting kernel with \(t=u+1\) in the notation of prym.md. Such changes would preserve all the groups addressed above, provided the corresponding inflation classes in the polarization groups have first been dealt with.

## 6. Limitations

The ordinary \(\lambda\)-dimension can be increased by six per neutral pair. A negative four-cycle with negative singleton replaced in an individual move by a different line action requires rechecking its local dimensions. In particular one cannot freely toggle parity at ordinary good primes: the orthogonal five-dimensional representation has odd difference of its positive and negative fixed dimensions. This follows from the parity of the number of Jordan blocks at eigenvalues \(+1,-1\), since even-sized blocks occur in even multiplicities. The two initial dimensions of \(\lambda\)-Selmer therefore have a parity constraint in addition to any issues with the old places.

Even when both dual groups vanish, making a Cassels–Tate pairing zero on a large isogeny Selmer group proves divisibility, not vanishing in Tate–Shafarevich. A model with two groups \((\mathbf Z/9)^2,(\mathbf Z/3)^2\), reduction and multiplication by three, and their standard alternating pairings illustrates the error. The first kernel pairs trivially with itself and the dual kernel is zero. One still needs a genuine argument for disposing of the lower classes, or a way to use their pairings without claiming they are all Kummer.

The material here is a research argument to be checked, not a solved decision problem. It assumes full independent Weyl, sign, affine and geometric data and says nothing by itself about nonsurjective images.
