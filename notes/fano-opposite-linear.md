# Simultaneous choice of the old scalar subspace

This note gives finite linear algebra criteria for fano-opposite-shallow.md. The approximation move used to realize a subspace is fano-grassmann.md.

## 1. Four exterior forms over the field of three elements

Let \(V\) be a finite-dimensional space over \(\mathbf F_3\). Suppose \(F_i\) for \(1\le i\le4\) are nonzero alternating \(h\)-linear forms, with \(F_1,F_2\) decomposable. There is a tuple \(x_1,\ldots,x_h\in V\) where all four are nonzero, unless the \(F_i\) give the four distinct projective points on one projective line. In that exceptional case no tuple works.

The case \(h=0\) is immediate. For \(h=1\) a cover by four hyperplanes must be a pencil: off the first hyperplane each other one covers exactly a third if distinct, so their intersections must be contained in the first. Conversely a pencil of four covers. Three hyperplanes never cover. If the four forms span a plane, their values on a tuple are the four linear functions of the values of a basis. If not all four rays occur, at most three distinct conditions are imposed and their product is nonzero somewhere. Indeed choose a common contraction keeping each nonzero until degree one, possible since the radical of any nonzero alternating \(h\)-form has codimension at least \(h\).

For \(h\ge3\) and span of dimension at least three, choose a vector \(v\) retaining independence of three given independent forms upon contraction, and keeping the fourth nonzero. The union of the radicals of their thirteen projective combinations and the remaining form covers at most \(14/3^h<1\) of \(V\). Contraction of a decomposable form stays decomposable if nonzero. Induction reduces to \(h=2\).

Suppose no tuple works when \(h=2\). The two decomposable forms must be independent by the three-condition observation. Let \(T\) be the sum of their supports in \(V^*\), of dimension three or four. Then both other forms belong to \(\bigwedge^2T\). Indeed, for \(v\) off the radicals of \(F_1,F_2,F_4\), the contraction of \(F_3\) belongs to \(T\), by the degree-one result or by being zero. If the map \(v\mapsto \iota_vF_3\bmod T\) were nonzero, its kernel and the three radicals together would cover at most \(1/3+3/9<1\). The same argument treats \(F_4\).

For \(\dim T=3\), all bivectors on \(T^*\) are decomposable, and the degree-one result applies again to linear evaluations on this space of bivectors. Otherwise write \(T^*=P\oplus Q\) with \(F_1,F_2\) the area forms of the two planes. For \(v=p+q\), \(p,q\ne0\), either one of \(F_3,F_4\) has zero contraction or both contractions belong to the span of those of \(F_1,F_2\). In either case both \(F_3(p,q)\) and \(F_4(p,q)\) vanish if both contractions are nonzero, and at least one vanishes in every case. Hence the product of the two bilinear cross blocks vanishes everywhere and, by degree at most two in each variable, identically. One cross block is zero, say that of \(F_3\). Thus \(F_3=aF_1+bF_2\) with both coefficients nonzero, since repetitions are excluded. Its contraction is never zero for \(p,q\ne0\). It follows that \(F_4(p,q)=0\) as well, whether or not its contraction is zero. The four forms are therefore a pencil, as claimed.

## 2. A Pfaffian test

On \(V\oplus V^*\) take the split symmetric pairing. For a maximal isotropic \(P\), write \(A=\mathrm{pr}_V(P)\), \(d=\operatorname{codim} A\), and let \(\omega\) be the alternating form on \(A\) representing \(P\) modulo its vertical part \(A^\perp\). Thus \(\ker\omega=P\cap V\). For a given \(h\) there is an \(h\)-plane \(H\) with
\[
                     P\cap(H\oplus H^\perp)=0
\]
if and only if \(h-d\) is even and \(0\le h-d\le\operatorname{rank}\omega\). Indeed one needs \(A+H=V\), to exclude vertical vectors, and then needs \(\omega|_{A\cap H}\) nondegenerate. If these numerical conditions hold, the test on a basis tuple of \(H\) is nonvanishing of a single nonzero alternating \(h\)-form
\[
             \nu_{V/A}\wedge\widetilde\omega^{[(h-d)/2]}.
\]
Here \(\nu_{V/A}\) is a nonzero volume form pulled from the quotient and the tilde denotes any extension. Brackets denote Pfaffian divided powers, given by the signed sum over unordered matchings, so no factorial is divided out in the ground field. Extending the alternating form differently gives the same product. This proves the test, including nonvanishing of the form when the numerical conditions hold.

In applying §1 with two ordinary complement conditions and two such Pfaffian tests, the pencil exception cannot occur if the two fixed complementary targets of the ordinary conditions differ by codimension at least three in each. Here is a direct proof. The exterior forms of the two ordinary tests are decomposable with support intersection of codimension \(l\ge3\) in each support. Each nontrivial linear combination of these two forms has common exterior factors exactly the intersection of the supports. In fact after removing the common factors one has the sum of two nonzero volume forms of degree \(l\) on disjoint supports. For \(l\ge2\) this has no nonzero degree-one exterior factor, as seen by wedging with a putative factor. In particular it is not decomposable.

A nondecomposable Pfaffian test after removing its degree-one exterior factors is a divided power \(\omega^{[m]}\) on the symplectic support of \(\omega\), with \(1\le m<\operatorname{rank}\omega/2\). Indeed wedging with any nonzero covector in this support gives a nonzero form, by a symplectic basis with that first covector; outside the support this is automatic. Such a divided power cannot equal the sum above in degree \(l=2m\ge4\). The latter sum admits a contraction whose result is nonzero decomposable, by annihilating one of the two supports. On the other hand any nonzero contraction of this divided power has support of dimension \(\operatorname{rank}\omega-1>2m-1\), again by a symplectic basis. This proves the assertion.

## 3. Applying the tests

Use \(U,U^*\) for the old additive and odd coordinates. Let \(K,G\subset U\) be the direct sums of the local additive conditions for the scalar elliptic and the map \(g^\chi\) respectively. Their odd counterparts are \(K^\perp,G^\perp\). In particular
\[
      a\in K\cap G,\qquad b,\tau\in K^\perp,\qquad
      b,\theta\in G^\perp .
\]
Set \(B=\langle b,\tau,\theta\rangle\) and \(U_0=B^\perp\). Assume
\[
 K^\perp\cap B=\langle b,\tau\rangle,\quad
 G^\perp\cap B=\langle b,\theta\rangle,\quad
 \dim K=\dim G=k_0,\quad \dim U=n.
\]
The desired final additive subspace \(H'\subset U_0\) contains \(a\), has dimension \(n-k_0-1\), and meets each of \(K,G\) in exactly \(\langle a\rangle\). Then its annihilator meets the odd targets in precisely the required two dimensions. In
\(V=U_0/\langle a\rangle\) the variable \(H'/\langle a\rangle\) has dimension \(h=n-k_0-2\); its two ordinary tests are complementarity with the images of \(K\cap U_0,G\cap U_0\), of the correct dimensions by the stated intersections.

Write \(P_+,P_-\) for the direct sums of the local polarization conditions \(L_v\) of the two signs, with the coordinates ordered additive, odd in each case. These are maximal isotropic for the split symmetric forms, up to harmless common scalings. Adjoin the mandatory isotropic space
\[
             T=\langle(a,0)\rangle\oplus(0,B)
\]
inside \(U\oplus U^*\). The needed minimal intersections with \(H'\oplus(H')^\perp\) are zero for \(P_+\) and the line of \(r\) for \(P_-\), in additive-first order. First require that these hold already on \(T\). Pass next to \(T^\perp/T=V\oplus V^*\), replacing either polarization space by its reduction \(((P_\pm\cap T^\perp)+T)/T\). This is maximal isotropic, and its intersection with the reduced variable space is exactly the excess of the original intersection over \(P_\pm\cap T\). Thus §2 gives two further tests. If the numerical restrictions in §2 hold for each and the four forms are not the exceptional pencil, §1 gives a common \(H'\). All these checks concern finite spaces on the old places alone.

A spare old split place with trivial line action, \(\delta=0\) locally and nontrivial scalar inertia makes extension to the pre-terminal \(H\) automatic. Add a vector supported on its additive Kummer line, zero elsewhere. This lies in \(K\cap U_0\) and outside \(H'\), since \(a\) is zero at this place. It belongs purely to \(P_+\) as \(L_v=K_v\) at that place. The new \(H\) gives old scalar dimensions \(2,2\); on the common positive intersection it gives exactly one dimension. Indeed any element of that intersection before the terminal change whose additive component lies in \(H'\) belongs to the post-terminal common intersection, which is zero.

If \(\delta=\theta-\tau\) is independent of \(b\), one may reserve several old split primes trivial on the line group but not on \(\delta\), with nonzero scalar inertia. Such primes distinguish \(K^\perp\) and \(G^\perp\) since the two odd local lines there have the same nonzero residue but differ by a nonzero unramified class. Thus \(B\) has its desired intersections, using another reference place killing \(\delta\). Each such place contributes one to the distance of the two complementary targets before restriction to \(U_0\), and the restriction costs at most one, since \(K\cap U_0\) has codimension at most one in \(K\). Four of these places therefore preclude the pencil exception by §2. Here the ability to prescribe these local twists within a simultaneous global construction is a separate arithmetic issue.

