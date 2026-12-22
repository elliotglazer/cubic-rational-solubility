# Euler preparation at 3 for the reverse conic

Draft, 22 December 2026. This is an alternative to the multiplicative-place hypothesis of reverse-balanced.md §§7–8. It supplies precisely the indices and the inert fourth output required there. The other hypotheses of that argument are separate.

## 1. Index notation

Use the notation of reverse-rank.md and cyclic-induced-parity.md, and put \(M_0=T+u+U\). At a finite place \(v\) of the enlarged number field with \(\chi_v\ne1\) let \(n_v=[k_v:\mathbf Q_3]\) above 3, and \(n_v=0\) elsewhere. Let \(d_T,d_{M_0}\) be the dimensions of the local Kummer images with sign coefficients for the two scalar labels, and \(d_B\) the dimension of the ordinary branch image. Define
\[
         a_T=d_T-n_v/2,\quad a_{M_0}=d_{M_0}-n_v/2,\quad
         b=2+n_v-d_B.
\]
At a real place put \((a_T,a_{M_0},b)=(1/2,1/2,1)\). Only these places are used in the sums below. The three preterminal differences, sign side first, are
\[
      \dim X-\dim Y=-1+\sum a_T,\quad
      \dim X_0-\dim Y_0=-1+\sum a_{M_0},\quad
      \dim X_B-\dim Y_B=-2+\sum b.                              \tag{1}
\]
Indeed the split places away from 3 contribute zero in the Greenberg–Wiles formula. Over split places at 3 the scalar and branch contributions from the Kummer groups, less the kernel dimension, are \(n_v/2,n_v\) respectively by the differential calculation. Subtracting the archimedean terms and using the sum of the local degrees gives (1). At each ordinary good inert place away from 3, ramifying \(T=M_0\) with \(c=0\) gives \((1,1,0)\).
 Our targets for the three sums are \((0,0,3)\) before the terminal \(q_s\), which adds \((1,1,0)\) to the sums.

## 2. Scalar calculation at a nonsplit completion \(F\) over 3

Write \(n=ef\) for the absolute local degree, with ramification index \(e\) and residue degree \(f\). We first arrange
\[
                       w=u=U=h=0,\qquad 2\in F^{\times3}.
\]
A tower of odd degree suffices. Adjoin the cyclic cubic for \(w\) and the relevant cube roots of elements of the field. In a field missing the cube roots of unity, a nontrivial pure cubic extension is necessarily totally ramified: otherwise it would be unramified and thus Galois. These steps preserve the nonsplit sign. Use the scalar model of reverse-euler.md §2 with \(m\) a sufficiently small nonzero cube, \(x=m+1,\ y=m-1\). Then \(T=M_0=c=\gamma=0\) in cube classes and all upper and lower requirements and cubic rays hold.

At label zero the model of reverse-conic.md is \(Y^2=X^3+16\), obtained by \(X=-4z/l_1\), \(Y=4(2l_0/l_1+1)\). It is isomorphic to \(E:Y^2=X^3+1\) over \(F\). The quotient by the rational kernel \((0,\pm1)\) is \(\phi_1:E\to E':Y^2=X^3-27\), with differential multiplier 1 before minimizing. This follows, for instance, by substituting the coordinates \((X+4/X^2,Y(1-8/X^3))\) and differentiating. The sign-coefficient image is for the dual isogeny.

Shift the old \(X\) by \(-1\) on \(E\) and by \(3\) on \(E'\). The right sides become \(X^3-3X^2+3X\) and \(X^3+9X^2+27X\). Rescale by uniformizer powers
\(i=\lfloor e/4\rfloor,\ i'=\lfloor3e/4\rfloor\), respectively (power \(2i\) on \(X\), \(3i\) on \(Y\)). The models are integral, and their discriminant valuations \(3(e-4i),3(3e-4i')\) are below 12, hence minimal. Their Tamagawa numbers have zero 3-valuation. Indeed these are good or the tame types III, \(I_0^*\), III*, according as the corresponding remainder is \(0,1,2,3\). This also follows directly from Tate's algorithm: the coefficient of \(X\) has valuation equal to the remainder and the quadratic coefficient has valuation at least half the remainder rounded up. At remainder two the residual cubic of the algorithm is squarefree with nonzero linear term.

The minimal differential multiplier has valuation \(i'-i\). By the local isogeny formula (see [Bhargava–Klagsbrun–Lemke Oliver–Shnidman, §10.2](https://lemkeoliver.github.io/papers/19-3IsogenySelmer.pdf#page=15)), the cokernel dimension for \(\phi_1\) is \(1+f(i'-i)\). Local duality with \(H^1(F,\mu_3)\), of dimension \(n+1\), gives
\[
 a_T=a_{M_0}=\frac{n}{2}-f(i'-i)=
 \begin{cases}
 f/2 & e\equiv1\pmod4,\\
 -f/2 & e\equiv3\pmod4,\\
 0 & e\text{ even}.
 \end{cases}                                                     \tag{2}
\]
When \(e\) is odd we may choose its residue modulo four without changing \(f\), by a further totally ramified extension of degree 7 if necessary.

## 3. Branch calculation

Put \(E_3=F(\zeta)\). At \(c=0\) the branch isogeny over \(F\) is the product of \(\phi:J\to J'\) with \(\nu^\chi\), up to factors prime to three. As in cyclic-induced-parity.md §3, writing \(\ell\) for local cokernel dimension we have
\[
 d_B=\ell(\phi,F)+n+1-\ell(\phi^\chi,F),\qquad
 b=1+\ell(\phi^\chi,F)-\ell(\phi,F).                              \tag{3}
\]

* If \(J\) is potentially multiplicative then \(b=1\). The Tate splitting character is trivial or \(\chi\): rationality of \(Q\) requires one of the two characters, the splitting character or its product with \(\chi\), to be trivial. For split \(J\) the point \(Q\) is off the identity component because \(\mu_3\) is nonsplit. The Tate quotient maps by the identity, with zero cokernel both over \(F\) and over \(E_3\). For the second case \(J^\chi\) is Tate and the corresponding kernel is toric since the component quotient has trivial character. The quotient is cubing from a Tate curve of parameter \(q\) to one of parameter \(q^3\). Its cokernel over \(F\) has dimension \(n+1\) and over \(E_3\) dimension \(2n+2\). Thus in both cases \(\ell(\phi,F)=\ell(\phi^\chi,F)\) by splitting the 3-primary groups over the quadratic extension.

* If \(J\) has good reduction over \(E_3\) and \(e\) is odd then \(b=0\). One of \(J,J^\chi\) is good over \(F\), since the inertia representation away from the residue characteristic is trivial or acts through the quadratic by a determinant-one involution. The corresponding target is good too. Let \(a\) be the differential multiplier for this good isogeny; it remains minimal over \(E_3\). By the local isogeny formula the dimension over \(E_3\) is \(1+2f\,v_F(a)\), and that over \(F\) for the good isogeny is \(1+f\,v_F(a)\) or \(f\,v_F(a)\) according as it is \(\phi\) or \(\phi^\chi\). Thus \(\ell(\phi,F)-\ell(\phi^\chi,F)=1\) in either case. **Good reduction over \(E_3\) is a hypothesis**, not inferred from rationality of the 3-torsion at a place over three.

## 4. Sufficient schedules

**A.** Suppose that at one place \(v\mid3\) of the starting number field, \(\chi\) is nonsplit and \(J\) is potentially multiplicative. This works without a hypothesis on the real embeddings. Use an even total degree, leaving no real places in the new field. Keep the eightfold local data of reverse-local.md. At \(v\) add three completions as follows.

* If the starting absolute ramification is odd, use two copies of the same local field \(F\) from §2, with \(e\equiv3\bmod4\), and its unramified quadratic extension as the third. The last extension retains the nonsplit ramified quadratic character. Their contributions to (1) are \((-2f,-2f,3)\). Add \(2f\) good inert places with \(w=0,\ T=M_0\ne0,\ c=0\), exactly as in reverse-euler.md §4. This gives \((0,0,3)\).

* If the starting ramification is even, the nonsplit quadratic is unramified. Use two copies of \(F\) and a totally ramified quadratic extension of \(F\). The total is already \((0,0,3)\).

At the selected place the relative degrees of the three factors sum to an even number. Take the total global degree sufficiently large, \(8\bmod24\), padding by even-degree factors splitting \(\chi\) and killing all constant classes. For precision, before taking the three factors increase the odd degree of \(F\) by any necessary power of three. Padding at the selected place can then be made in multiples of the degree of one fixed split field killing the constants; this degree can be taken to divide \(2\cdot3^a\) for a fixed \(a\), by adjoining \(\zeta\) then cube roots. At all other old places use the ordinary eightfold copies with any required triples of copies.

**B.** Suppose the starting field has one or three real places. At each place above 3 suppose that the cyclotomic character is either split or nonsplit with **odd** absolute ramification index and that, in the latter case, \(J\) has good reduction over \(F(\zeta)\) for some odd-degree local extension \(F\) of the starting completion. Suppose at least one of the nonsplit places has odd absolute residue degree. Suppose also that no bad nonsplit place off three is potentially multiplicative (otherwise apply reverse-balanced.md §7).

Use odd total degree and choose three real embeddings in all, one above each of the three starting real places, or three above the unique real place. At every nonsplit place above three, use one odd-degree factor satisfying §§2–3 with \(e\equiv3\bmod4\). Let \(f_*\) be the sum of their absolute residue degrees. It is odd because the starting field has odd degree, the split places over 3 have even absolute ramification and all selected relative residue degrees are odd. Use further odd unramified extensions as necessary to make \(f_*\ge3\). Their total together with the real places is \(((3-f_*)/2,(3-f_*)/2,3)\).
 Add \((f_*-3)/2\) good inert places as in A. At every old nonsplit finite place away from 3 take an odd-degree factor killing \(u,U,w,h\). This suffices to make \(J\) good there. Indeed for potentially good reduction the inertia action on the 3-adic Tate module is finite, and its reduction is injective on that finite group since \(1+3M_2(\mathbf Z_3)\) is torsion-free. The residual inertia after killing \(U\) is trivial. Use \(c=T=M_0=\gamma=0\) as before, contributing zero. At these places the only quantities to watch are the quadratic sign rays, addressed below.

In this schedule at each old place keep the original eightfold data, and pad by fields splitting the sign and killing the constants with the same zero-cube-class scalar model. To arrange the degree take \(8+3^a b_0\) with \(a\) sufficiently large and \(b_0\) a sufficiently large odd integer. At the nonsplit finite places first multiply the selected odd degrees by suitable powers of three by unramified extensions, retaining the conditions above, so that the remaining even padding degrees can use the fixed splitting fields as in A. At each originally split finite place we can use arbitrary multiples of an odd power-of-three degree killing all the constants. All added scalar choices have zero contribution to the cubic rays, since \(u,U,w\) vanish locally. There is no assertion that such an odd schedule covers every starting signature.

For both constructions the local field product can be realized by weak approximation on separable polynomials as in reverse-local.md. Include an irreducible reduction at a further place splitting the desired disjointness field. This retains all original global independences. All the indices are computed before the terminal choices and before imposing any of the new split rank probes.

## 5. Quadratic signs and scope

At any stage before the final primes, correct all four linear output quadratic signs by good inert places of large residue characteristic with \(w=0\). There \(u,U,h\) are automatically trivial, and \(A\) can be taken locally scalar. With \(x=m+1,\ y=m-1\), each of \(m=1+\varpi^3,-1+\varpi^3,\varpi^3\) gives \(c=T=\gamma=M_0=0\) and changes respectively only the \(y,x,s\) signs. This follows since units are cubes at such a place. Scaling both \(x,y\) by a uniformizer changes all four signs and preserves the cube classes. These choices correct any vector of signs, in particular forcing only \(q_s\) to be inert. The cubic ray requirements are unchanged. Real signs in schedule B are imposed by the archimedean open boxes of reverse-local.md.

The rest of reverse-balanced.md §§7–8 then uses only the resulting indices, the stated split or inert signs and the old labels. At new nonsplit places over 3 all upper and lower marks vanish as in §2. In particular if a mismatch probe \(\theta\) is needed it can still be chosen on the original split data.

For reverse-dependent.md one must separately check the scalar indices there. In either schedule the twelve-site estimate of that note should use more copies of (1) there if needed. Indeed at a nonsplit place over 3 an ordinary scalar local dimension is at most \(n_v+1\), and the stated scalar estimate may lose up to \(n_v/2\) there. One can hold the newly selected nonsplit factors fixed and then increase the global degree by multiples of all padding degrees while adding the required number of split sites. Real places can be held fixed as well.

This calculation does not treat all possible \(3\)-adic reduction types. In particular in schedule B one cannot simply omit the good-reduction hypothesis over \(F(\zeta)\).
