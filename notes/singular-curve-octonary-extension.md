# Octonary cubics with singularities of dimension at most one

21 December 2026. Proposed research extension for independent checking. This argument includes isolated singularities and replaces the longer conormal analysis in isolated-octonary-extension.md. It depends on smooth-octonary-hasse-proposal.md, octonary-smooth-local.md and their companion proofs.

**Claim.** Let \(X\subset\mathbf P^7_{\mathbf Q}\) be a geometrically integral nonconical cubic with \(s=\dim\operatorname{Sing}X\le1\). Under the same finite-Sha hypothesis as in the smooth octonary proposal, local solubility everywhere implies \(X(\mathbf Q)\ne\varnothing\).

Assume the contrary, so in particular the form has no nontrivial rational zero. We retain the notation \(F,B,B_x,D_x,r_x,M_U,Z_U\) of the smooth proof. Put \(K_x=\ker B_x\) in the vector space \(V\) of dimension eight. Work geometrically over an algebraic closure in characteristic zero.

## 1. Rank estimates and lines

For the projective dimensions \(t_r,s_r\) of the rank-\(r\) strata on the smooth and singular loci respectively, [Bonolis–Browning–Glas–Wang, Lemma 3.9](https://arxiv.org/pdf/2610.08226#page=13) gives
\[
 t_r\le\min(6,r,2r-3),\qquad s_r\le\min(s,7-r,2r-4).
\]
Here one subtracts one from their affine dimensions. In particular \(s_2\le0\) and \(t_2\le1\). By the [parafactoriality theorem recalled by Colliot-Thélène](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/Brauersingulier9juin2008.pdf), the class group is generated freely by a hyperplane. Consequently each rank-at-least-three polar quadric cuts an integral divisor on \(X\). Otherwise its divisor would be the sum of two hyperplane sections, forcing factorization of the quadric itself since the ideal of \(X\) has no quadratic elements. Here sections of \(\mathcal O_X(1)\) come from linear forms. Distinct projective points have linearly independent polars by nonconicality.

There is no \(\mathbf P^5\) in \(X\). The two normal derivatives along it would be quadrics vanishing simultaneously on a locus of dimension at least three contained in the singular locus. There are only finitely many \(\mathbf P^4\)'s. Along each, the three normal quadrics cut a locus of dimension at most one, so form a regular sequence. They have no linear syzygies, which gives zero tangent space to the scheme of these four-planes.

For general \(x\in X\) one has \(r_x=8\). Otherwise differentiate the identity \(B_x(k,k)=0\) as a kernel vector \(k\in K_x\) varies over the constant-rank open in \(X\). It follows that \(D_k\) is proportional to \(D_x\). If the proportionality is nonzero, then \(D_{x+tk}=D_x+t^2D_k\) vanishes for two different parameters, putting \(x\) on a secant of singular points. Those lines sweep dimension at most \(2s+1\). In the remaining case \(x\in K_k\) for a singular \(k\), and the union of those projective kernels has dimension at most \(\max_r(s_r+7-r)\le5\), again impossible. Full rank on a nonempty open of \(X\) also gives full rank at general ambient points. Moreover no ambient divisor has generic rank at most six. Differentiating along it would put all \(D_k\), \(k\in K_x\), in a common one-space. As \(\dim K_x\ge2\) some nonzero \(k\) would be singular, contradicting the same dimension bound.

The Gauss map \(\gamma\) on \(X_{\rm sm}\) is generically birational onto its image by the full-rank differential and biduality. Each fibre has dimension at most two. On a positive-dimensional component of its projective closure the partials are all multiples of one nonzero section of \(\mathcal O(2)\), whose zero divisor is in \(\operatorname{Sing} X\).

For a general \(v\in X\), the space of lines through \(v\) on \(X\) is an integral complete intersection of a nonsingular quadric and a cubic in \(\mathbf P(\ker D_v/\langle v\rangle)=\mathbf P^5\). Indeed the equations follow by expansion and a change of lift changes the cubic only by a multiple of the quadratic. At most finitely many of these lines meet the singular locus, since any such point \(y\) satisfies \(D_v(y)=0\) and a general \(v\) avoids the quadric \(B_y=0\) for a fixed \(y\) on each component. All lines through general \(v\) avoiding the singular locus are free by generic smoothness of evaluation on each dominating stratum. Their normal bundle has degree three by adjunction and is generated at a point, hence splits with nonnegative degrees. The scheme of lines through \(v\) is smooth of dimension three there, by the normal bundle twisted down by \(v\). This proves the equations cut properly, and the complete intersection is normal by the codimension of the possible singular locus. Connectedness gives integrality. It spans \(\mathbf P^5\).

Through general \(v\), a general such line \(E\) is therefore contained in no plane on \(X\) meeting \(\operatorname{Sing}X\). Otherwise the general point of this irreducible threefold of directions lies on a line contained in it and passing through one of the finitely many directions to a singular point. One such direction would give a vertex, impossible because the threefold spans the ambient space and is contained in a nonsingular quadric. This is also true for the general line of any covering family of dimension at least eight. Indeed the incidence with a marked \(v\) then has fibre dimension at least three over general \(v\).

## 2. Auxiliary geometry

For general \(u\), \(H=\ker D_u\), \(Q=B_u|_H\), \(G=F|_H\), the fourfold \(Y_u=(Q=G=0)\) in \(\mathbf P H\) is a complete intersection as before, since \(Q\) is nonsingular and \(X\) contains no five-space. Its singularities occur only at singular points of \(X\) by the variation argument in §1 of the smooth proposal. This gives finitely many points, none of rank two, by the same \(D_u(y)=0\) condition as above. Thus \(Y_u\) is normal and integral.

Every line on \(Y_u\) through a general \(v\in Y_u\) misses these singular points. For each such \(y\), the additional equation \(B_y(v,v)=0\) cannot hold identically on \(Y_u\). Otherwise \(B_y|_H\) is proportional to \(Q\). It has \(y\) in its radical and is nonzero since \(r_y\ge3\), a contradiction. Hence the normal-bundle argument of the smooth proposal applies along all the relevant lines. The general pair has \(v\) general in \(X\), since for smooth \(v\) the admissible \(u\) vary in dimension five except at rank two, where \(t_2\le1\), and the pairs with \(v\) singular have dimension at most seven.

It follows that the construction of \(q_1,q_2\) and their smooth elliptic quartic in the smooth octonary proposal carries over. In octonary-smooth-local.md, the family of lines \(E\) in the proof of \(B(v,h,h)\ne0\) still has dimension at least eight and covers \(X\). By §1 here, a plane through its general line cannot meet the singularities. The normal-bundle exclusion of such a covering plane family therefore applies unchanged. All the variations producing the simple zero, and the odd discriminant valuation, are unchanged.

For the monodromy argument in §2 of the smooth proposal, the no-vertical-component proof uses precisely the generic full rank on \(X\), absence of ambient divisors of rank at most six, and nonconicality, all now available. Its irreducibility proof only needs \(Y_u\) integral and the generic nonvanishing on it. The ordinary tangent line giving simple discriminant in §3 is still available.

## 3. Sieve geometry

We need dimension at most ten in \(\operatorname{Gr}(2,V)\), of dimension twelve, for each bad locus. For the scalar-cube binary restrictions \(f_U\), including zero, the proof from §4 of the smooth proposal applies at smooth triple roots with \(t_2\le1\). At singular roots the bound \(s+6\le7\) suffices.

For the other exclusion, take \(f_U\) separable, \(U\cap W=0\), \(f_W=0\) and all mixed terms zero. Write
\[
 A=A_W=\operatorname{span}B(W,W)\subset V^*,\quad d=\dim A,\quad
 M=A^\perp,\quad R=M/W,\quad q_w=B_w|_R\quad(w\in W).
\]
Then \(U\subset M\), and its projection into \(R\), of dimension \(6-d\), is an isotropic two-plane for both quadrics, with four parameters for its lift into \(M\). We must bound the image of the flags in the space of \(U\)'s. We need not always bound the flags themselves. Every dimension estimate by differentiation below applies at the general smooth point of any irreducible family in the indicated stratum, using characteristic zero.

### Rank three and rank zero

At \(d=3\) use the fourteen independent differentials among the equations on pairs in §4 of the smooth proposal. The proof uses only separability of \(f_U\) and surjectivity of the map to binary quadrics on \(W\). At \(d=0\) the line is entirely singular, hence from a finite list. Some \(q_w\) on the six-space \(R\) is nonzero by nonconicality. Its isotropic two-planes vary in at most six dimensions. For example choose an ordered pair of distinct projective points on the quadric, subtracting two for choices on their line. Adding four for lifts suffices.

### Rank two

First the family of \(W\)'s has dimension at most five.

* For lines meeting a singular \(y\), fixed \(y\) costs at most four dimensions for the line. The directions in \(\mathbf P^6\) are cut by a quadratic and a cubic. A common component would give a five-space on \(X\), directly for a linear factor, and for an irreducible quadratic since then \(F=x_0 Q+C\) in coordinates centred at \(y\) is divisible by \(Q\). Varying \(y\) adds at most one dimension. In case of equality a general point \(p\) of a general line is general on \(X\). Indeed for general \(y\) of the moving component, \(r_y\ge3\), and those points sweep the integral divisor \(X\cap(B_y=0)\) by dimension. These vary with \(y\), hence sweep \(X\). Thus \(r_p=8\) and \(q_p\) has rank four, since \(M=W^{\perp_{B_p}}\).
* For lines avoiding singularities the Gauss map on the line is a double cover of a line by a base-point-free binary quadratic pencil. A general \(p\) determines a distinct partner \(p'\) with \(\gamma(p)=\gamma(p')\), and the pair determines the line. The locus of \(p\)'s has dimension at most five by generic birationality and \(p'\) costs at most two dimensions. Subtracting one for marking \(p\) gives at most six. Equality would make the \(p\)'s dense in a divisor swept by two-dimensional Gauss fibres. The closure of such a fibre contains a curve component of \(\operatorname{Sing}X\) by §1. Thus \(D_p(y)=0\) for all \(y\) on a fixed such component for general \(p\) of that divisor, since there are finitely many components and every fibre lies in its tangent hyperplane. Two distinct \(y\)'s there of rank at least three give distinct integral divisors both containing this divisor, a contradiction.

The quadrics on \(\mathbf P R=\mathbf P^3\) have at most one dimension of common lines away from common plane components, unless both quadrics vanish. Indeed a family of dimension two would sweep a surface, and the only such quadric components carrying two dimensions of lines are planes. Thus outside the exceptions the required count is \(5+1+4=10\).

Suppose both quadrics vanish. A first-order variation of \(W\) into \(V/M\) is a linear syzygy of the two independent binary quadrics from \(V/M\to\operatorname{Sym}^2W^*\), by differentiating \(f_W=0\). The syzygy space has dimension at most one. Variations with image in \(M\) induce zero variation of \(A\), since \(B(W,M,M)=0\). Hence \(M\) varies in dimension at most one, and \(U\subset M\) costs in total at most \(1+8=9\).

Suppose there is a common plane and at least one quadric is nonzero. Let \(D\subset M\) denote the vector five-space over such a plane, with \(W\subset D\). We have \(B(W,D,D)=0\). For each \(W\) there are finitely many such planes. Thus for \(U\subset D\) a bound of four dimensions on the family of \(W\)'s suffices, giving \(4+6=10\). In particular this handles all lines meeting singularities by the rank-four conclusion in the equality case above.

For \(W\) avoiding singularities, decompose \(V=D\oplus k n\oplus N\) with \(M=D\oplus k n\), \(\dim N=2\), and choose a lift \(S\) of \(D/W\) in \(D\). The variation of \(W\) into \(N\) vanishes by the syzygy observation and base-point-freeness. Consequently \(\dot D\colon D\to V/D\) maps \(W\) by \(t(w)n\) and \(S\) by \(\ell(r)n+N(r)\). For \(w\in W,r\in S\) set \(\psi(w,r)=B(w,n,r)\). Differentiating \(B(w,w,r)=0\) gives
\[
 D_w(N(r))+2t(w)\psi(w,r)=0.
\]
If \(\psi\ne0\), choose \(r\) with \(\psi(-,r)\ne0\). The products \(t(-)\psi(-,r)\) must belong to the base-point-free binary pencil, so \(t\) varies in at most one dimension. The displayed equation determines \(N(r)\) for every \(r\). Thus \(\dot D\) has at most \(1+3=4\) parameters, sufficient. If \(\psi=0\), we have \(B(W,M,D)=0\), so derivatives of \(A\) vanish on \(D\) modulo \(A\). They belong to \(\operatorname{Hom}(A,(M/D)^*)\) of dimension two. Hence \(M\) varies in dimension at most two and \(U\subset M\) costs at most \(2+8=10\).

### Rank one

Here \(M\) is a seven-space and \(R\) a five-space. The gradients on \(\mathbf P W\) are given by one nonzero scalar quadratic times a fixed covector. If it has two distinct zeros, \(W\) joins two singular points and the family has dimension at most two. Otherwise \(W\) has a unique singular point \(y\), with \(W\subset K_y\). For \(r_y=r\), such a family has dimension at most \(s_r+6-r\le4\).

For a nonzero quadric in \(\mathbf P^4\), lines vary in dimension at most four. At rank at least three the bound is three, and every three-dimensional component of lines sweeps the quadric. Indeed the rank-five quadric has one three-dimensional family, the rank-four cone has two such families over the two rulings and the rank-three cone one family over its base conic. For rank four the lines through the vertex have dimension two. For rank three every line other than the vertex line lies in the unique plane over a point of the base conic, giving an irreducible three-dimensional family sweeping the quadric. Thus two nonproportional quadrics with one of rank at least three have at most two dimensions of common lines. When all ranks are at most two, four dimensions require a common hyperplane since each linear factor gives a hyperplane and a line on such a quadric lies in one factor. If both quadrics vanish identically, \(B_p\) vanishes on \(M\) for general \(p\in W\), hence \(r_p\le2\). Then \(t_2\le1\) implies a finite list of \(W\)'s. Even the full six parameters for the projected plane then give a total at most ten including lifts.

A four-dimensional family of \(W\)'s requires either \(r_y=2\) or \(r_y=3\) with \(y\) moving along a curve. In either case \(F\) must vanish on \(K_y\) by equality in the count. The first case is impossible by absence of five-spaces. In the second case \(\mathbf P K_y\) is a fixed four-space by finiteness. At a general point \(p\) there, \(r_p=6\). Indeed the three normal quadrics on that four-space form a regular sequence, so are algebraically independent (extend to a homogeneous system of parameters). Their Jacobian has rank three generically. This gives a rank-three off-diagonal block in \(B_p\) whose block on the five-space \(K_y\) is zero. A general \(p\in W\) is general on this four-space since all lines through general \(y\) there occur densely. On \(R\), \(q_p\) has rank four since \(M=\ker D_p\) and passage to this tangent hyperplane lowers rank by two, then quotient by \(W\) changes no rank. Meanwhile \(q_y\) has rank at most three and is nonzero since \(r_y=3\). Thus the bound here is \(4+2+4=10\).

With \(W\)'s varying in dimension at most three, the only case left is a three-dimensional family with a common hyperplane for the quadrics and at least one nonzero. The singular point \(y\) is then unique and double. Let \(D\subset M\) be the vector six-space over the hyperplane, containing \(W\), so \(B(W,D,D)=0\), \(U\subset D\). We require the family of \(D\)'s to have dimension at most two.

If the restriction of \(B_y\) to \(M\) has rank at most one, then \(r_y\le3\). For \(r_y=3\), this is possible only when \(M\) is the inverse image of a tangent hyperplane to the rank-three quadric in its nondegenerate quotient. These vary in dimension one for each \(y\), and \(D\) is unique, the radical of the restriction. For \(r_y=2\) the point \(y\) is from a finite list. Rank at most one on \(M\) requires \(K_y\subset M\), giving at most one parameter. If the rank is one then \(D\) is again unique. If it is zero then \(M\) is one of two factors, hence fixed. The smooth points of \(W\) lie in the Gauss fibre corresponding to \(M\), so \(W\) varies in dimension at most one as the line through fixed \(y\) and a point of that fibre of dimension at most two. At least one \(q_w\ne0\) then gives finitely many \(D\)'s per \(W\).

In the remaining case use \(V=D\oplus k n\oplus k z\), \(M=D\oplus k n\), \(D=W\oplus S\), \(\dim S=4\). As above, \(\dot W\) has zero \(z\)-coordinate by differentiation of \(f_W=0\), since \(q(w)=B(w,w,z)\) is nonzero. Put \(\psi(w,r)=B(w,n,r)\) for \(r\in S\). Now \(\psi(y,-)\ne0\), since otherwise \(D\) annihilates \(M\) for \(B_y\), forcing rank at most one on \(M\). Write the normal variations of \(D\) on \(W,S\) as \(t(w)n,\ell(r)n+N(r)z\). Again
\[
 q(w)N(r)+2t(w)\psi(w,r)=0.
\]
Choose \(r\) with \(\psi(y,r)\ne0\). Since \(q\) has a double zero at \(y\), the product on the right can be divisible by \(q\) only for \(t=0\). Then \(N=0\) as well.

Let \(C=F|_D\), descending to \(S=D/W\), with polarization \(B_C\). For \(w=y\) fixed and \(a_w\in S\) representing the variation of \(w\) in \(D/W\), differentiation of \(B(w,r,r)=0\) gives
\[
 B_C(a_w,r,r)+2\ell(r)b(r)=0,\qquad b=\psi(y,-)\ne0.
\]
If \(b\mid C\), then \(D\) contains one of the finitely many vector five-spaces on which \(F\) vanishes. Such \(D\)'s vary in dimension at most two. Otherwise the subspace of first polars of \(C\) divisible by \(b\) has dimension at most two. To see this, write \(C=P+bQ+b^2L+c b^3\) in coordinates extending \(b\), where \(P,Q,L\) involve the other three coordinates only, \(P\ne0\). A divisible subspace of dimension at least three forces the whole space of polars to have dimension four and its restriction to \(b=0\) to have dimension one. But then the quadrics in the restricted list \((\partial_1 P,\partial_2 P,\partial_3 P,Q)\) span one dimension. Thus \(P\) is a scalar cube in a single linear form and \(Q\) a multiple of its square. Then \(C\) depends on at most three linear forms, a contradiction. Consequently \(\ell\) varies in dimension at most two, and this bounds the image dimension of \(D\). Together with \(U\subset D\) the count is at most \(2+8=10\), finishing the sieve.

## 4. Arithmetic

At each excluded finite place an available local point gives a smooth local point by [Kollár, Theorem 2](https://arxiv.org/pdf/math/0005146). At other primes the sieve uses only the images bounded in §3 and the same spreading-out and primitive-column arguments as the smooth proposal. Thus the local construction, monodromy, Hilbert specialization, Swinnerton-Dyer argument and descent in that proposal apply. Under the stated finiteness hypothesis this gives the desired contradiction.

The case of a singular surface in a cubic sixfold is not claimed here.
