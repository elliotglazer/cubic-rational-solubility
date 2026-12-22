# Octonary cubics with a singular surface

21 December 2026. Proposed extension for independent checking, building on singular-curve-octonary-extension.md (the curve note), octonary-rank-three.md (the rank note), smooth-octonary-hasse-proposal.md (the smooth note) and the associated local and descent arguments. The rank note supplies the two geometric exclusions specifically needed for this step.

**Claim.** Under the same finite-Sha assumption, if \(X\subset\mathbf P^7_{\mathbf Q}\) is a geometrically integral nonconical cubic with \(\dim\operatorname{Sing}X=2\), everywhere locally soluble, then \(X(\mathbf Q)\ne\varnothing\).

Assume the contrary. We use \(V,F,B,B_x,D_x,K_x,r_x,t_r,s_r\) as in the curve note. We work geometrically in characteristic zero. That note's rank bounds continue with \(s=2\). By the rank note \(s_3\le1\), every component of the singular locus of dimension two has general polar rank four or five, and only finitely many projective four-spaces lie on \(X\). The class group and integral-divisor arguments in §1 of the curve note still apply since the singular locus has codimension four in \(X\). In particular any polar quadric of rank at least three cuts out an integral divisor, and distinct such projective polars give distinct divisors.

## 1. Polar map and lines through a general point

The argument of the curve note for generic full polar rank on \(X\) and the absence of ambient divisors of polar rank at most six still works. Secants of singularities sweep at most five dimensions, and \(\max_r(s_r+7-r)\le5\) by the extra rank-three exclusion. The Gauss map \(\gamma\) is again generically birational. Its fibres have dimension at most three by intersecting a projective closure with the zero divisor of a partial derivative that is generically nonzero there.

Fix a general smooth \(v\in X\). The possible singular points \(y\) joined to \(v\) by a line on \(X\) are precisely
\[
 C_v=\{y\in\operatorname{Sing}X:D_v(y)=0\}.
\]
This has dimension at most one by nonconicality, and only finitely many of these \(y\) have rank at most three. For every curve component of \(C_v\) the general pair \((y,v)\) is obtained by taking \(y\) general on a singular surface and \(v\) general in the integral divisor \(X\cap (B_y=0)\). Indeed such a pair family has dimension seven, and over each \(y\) the divisor has dimension five. For that general pair,
\[
 D_v\notin\operatorname{im} B_y .
\]
Otherwise \(D_v\) annihilates \(K_y\). For nonzero \(k\in K_y\) independent of \(y\), the quadric \(B_k\) would vanish on the integral divisor \(X\cap(B_y=0)\), forcing it proportional to \(B_y\), impossible. This last argument uses the absence of degree-two equations of \(X\).

As in §1 of the curve note, the variety \(\mathcal L_v\) of directions of lines on \(X\) through \(v\) is an integral complete intersection of type \((2,3)\) in \(\mathbf P(\ker D_v/\langle v\rangle)=\mathbf P^5\). In fact all lines there missing \(\operatorname{Sing}X\) are free, since the general \(v\) avoids the images of the non-dominating strata of the line incidence. The lines that do meet the singularities are parametrized by at most a curve. The complete intersection has dimension three, is smooth away from this possible curve, and thus is normal and connected. Its quadric is nonsingular and \(\mathcal L_v\) spans \(\mathbf P^5\).

## 2. Planes through lines

We show that a general line through a general \(v\) is contained in no plane on \(X\) meeting the singularities. As in the curve note this suffices for the argument with \(B(v,h,h)\) in octonary-smooth-local.md.

For fixed \(y\in C_v\) write a plane through \(v,y\) as the span of \(v,y,w\). Put
\[
 M=\ker D_v\cap\ker B(v,y,-),\qquad R=M/\langle v,y\rangle.
\]
Then \(\dim M=6\), by invertibility of \(B_v\), and \(\dim R=4\). On \(R\), \(q_v\) induced by \(B_v\) is nonsingular by removing the isotropic two-plane \(\langle v,y\rangle\). Any plane as above is parametrized by \([w]\in\mathbf P R\) with \(q_v(w)=q_y(w)=F(w)=0\) for a choice of lift. For exceptional \(y\)'s in a finite set, this family has dimension at most one. Indeed if it had dimension two, its line directions in \(\mathcal L_v\) would comprise the whole tangent hyperplane section of the direction quadric at the direction of \(y\). This is a threefold, impossible since \(\mathcal L_v\) is irreducible and spans the ambient space. More explicitly the projection of that tangent hyperplane section from the direction of \(y\) is exactly the nonsingular surface \(q_v=0\) in \(\mathbf P R\). Thus finitely many \(y\)'s give at most two dimensions of directions, including the choice of a line through \(v\) on each plane.

We deal with the general pair \((y,v)\) of §1. From \(y\) project the polar section \(X\cap(B_y=0)\) to \(\mathbf P(V/\langle y\rangle)\). This section is a cone with vertex \(y\), and its image \(T_y\) is the integral complete intersection of the quadric induced by \(B_y\) and the cubic in any chosen lift, of dimension four in \(\mathbf P^6\). A plane as above gives a line through general \(\bar v\) on \(T_y\). Lines on \(T_y\) through general \(\bar v\) contained in its smooth locus are finite in number. Indeed the covering ones are free, by generic smoothness as before, and the normal bundle has degree zero by adjunction.

The singularities of \(T_y\) are either projections of other singularities of \(X\) or are in \(\mathbf P(K_y/\langle y\rangle)\). Indeed off that kernel the singularity condition on a lift \(w\) gives \(D_w\) proportional to \(B(y,w,-)\), so \(w+\alpha y\) is singular on \(X\) for some \(\alpha\).

**Two singular points.** Planes through \(v\) containing two distinct singularities do not supply general directions in \(\mathcal L_v\). The point \(v\) lies on no secant of singularities, so the two directions are distinct. They lie on the image of \(C_v\), and our directions lie on lines joining such pairs. To sweep a threefold, the pairs must vary in dimension two. They are therefore dense in a product of two irreducible curves of directions and \(\mathcal L_v\) is their join. The spans of those curves are orthogonal for the nonsingular direction quadric and together span the ambient space. Thus they are complementary and each restriction is nondegenerate. Neither span can be a line, which would be totally isotropic. Consequently both spans are planes and the curves are smooth conics. Their join satisfies the two independent quadratic equations of the conics in complementary coordinates, impossible for a \((2,3)\) complete intersection with only one independent quadratic equation.

**Kernel directions.** Put \(J=K_y/\langle y\rangle\). An admissible direction \(k\in J\) must satisfy
\[
 D_v(k)=B_v(k,k)=F(k)=0 .
\]
These are well-defined on \(J\) since \(B_y(k,-)=0\) and \(B_y(v,v)=0\). The first is nonzero generically as above. At rank five, \(\dim J=2\), giving finitely many possibilities. At rank four, \(\dim J=3\). If \(F|_{K_y}\ne0\), the linear forms \(D_v|_J\) as \(v\) varies span \(J^*\) by the independent-polar argument of §1. Thus a general one is not a linear factor of the cubic, giving finiteness again.

Suppose \(r_y=4\) and \(F|_{K_y}=0\). If the kernel directions have positive dimension generically then the quadratic \(A_v=B_v|_J\) is divisible by \(L_v=D_v|_J\) for general \(v\). Now \(A_v\) depends linearly only on the class of \(v\) modulo \(K_y\), which projectively lies on the smooth quadric surface \(Q\subset\mathbf P(V/K_y)\). The projection from \(T_y\) to \(Q\) away from \(\mathbf P J\) is dominant. Indeed \(A\) is not identically zero on \(Q\), since otherwise \(\mathbf P K_y\) would lie in \(\operatorname{Sing}X\), and the lifted affine quadratic equation in \(J\) has a solution for any base point with \(A\ne0\).

Over a general base point, choosing one general representative \(v\) on \(T_y\), the fibre is the affine quadric
\[
 L_v(k)+A_v(k)=0,\quad k\in J.
\]
If \(A_v=L_v H_v\) with \(H_v\) independent of \(L_v\), this fibre has an affine line of singularities. By generic smoothness of the projection on the smooth locus of \(T_y\), those singularities would all be singular points of \(T_y\). This forces dimension at least three for its singularities outside \(\mathbf P J\), whereas they come from \(\operatorname{Sing}X\) of dimension two. The only remaining possibility is that a general \(A_v\) has rank one, a square proportional to \(L_v^2\). The linear map on \(V/K_y\) defining \(A\) would then send \(Q\) into the Veronese surface of squares. Its image must be a point. Indeed a linear map of rank two gives a line as image closure, one of rank three projects onto a dense subset of a plane, and rank four embeds \(Q\), which contains lines. None fits in the Veronese surface. This would make \(L_v\) projectively constant, impossible.

We conclude that through general \(v\), for general \(y\) on each relevant curve there are only finitely many planes of the smooth-line or kernel-direction types. Varying \(y\) and the direction on such a plane therefore costs at most two dimensions. The two-singularity type was handled separately. This proves the required exclusion.

## 3. Lines through the auxiliary fourfold

For general \(u\) the complete intersection \(Y_u\) of the smooth note has singularities only in \(\operatorname{Sing} X\cap\ker D_u\), now of dimension at most one. It is still normal and integral. The count for pairs \((u,v)\), \(v\in Y_u\), works as in the curve note, with pairs at singular \(v\) of dimension at most eight. For a general pair \(v\) is general on \(X\), and \(u\) varies in dimension five.

If a line on \(Y_u\) through \(v\) contains a singularity \(y\) of \(X\), then \(y\in C_v\) and necessarily \(u\in M\), \(B_v(u,u)=B_y(u,u)=0\) in the notation of §2. For the finitely many exceptional \(y\)'s, the nonzero \(q_v\) gives at most four dimensions in \(\mathbf P M\). For the general \(y\) on any curve component the form \(q_y\) has rank \(r_y-2\), hence two or three. Indeed remove the isotropic vector given by \(v\) in \(V/K_y\), then impose \(D_v=0\) using a kernel direction by §1. Quotienting out \(v,y\) removes only radical directions at this stage. Thus \(q_y\) is nonzero and not proportional to \(q_v\), of rank four. The two quadrics give at most three dimensions for \(u\) in \(\mathbf P M\), or four including \(y\). Hence a general pair avoids every such line.

It follows that the smooth-curve and local arguments of the curve note now apply, using §2 here for the plane exclusion. The monodromy and discriminant arguments require no further changes.

## 4. Sieve geometry

We use the notation \(A,d,M,R,q_w,U,W,D\) of §3 of the curve note, now independently of §2 above. The goal is to bound the **image** of bad flags in \(\operatorname{Gr}(2,V)\) by dimension ten. As before, at least one of the following must be excluded.

* \(F|_U\) is a scalar cube including zero. The same count works, with singular triple roots contributing at most \(2+6=8\) parameters.
* \(F|_U\) is separable and a disjoint two-space \(W\) has \(F|_W=0\), \(B(U,U,W)=B(U,W,W)=0\). As before \(U\subset M\), and a common isotropic two-plane on \(R=M/W\) costs four further parameters to lift.

Rank three is unchanged. At rank zero \(W\) is entirely singular, and such lines have dimension at most one as a family. In fact a two-dimensional family of lines in an integral surface forces a plane by looking at all tangent directions through a general point. The singular locus contains no plane by [Bonolis–Browning–Glas–Wang, Lemma 3.11](https://arxiv.org/pdf/2610.08226). Some \(q_w\) on the six-space \(R\) has rank at least three since the rank-two singular points are finite. Its isotropic two-planes have dimension at most five as a family. For instance the general lines outside the vertex are parametrized either by isotropic two-planes in the nondegenerate quotient plus lifts, or by a point in the vertex and one in the base quadric plus one lift modulo the vertex point. At rank three the latter count is \(2+1+2=5\), and all other ranks give at most five as well. The count is thus \(1+5+4=10\).

### Rank two

The family of \(W\)'s meeting a singular \(y\) has dimension at most \(2+4=6\) by the calculation in the curve note. In case of equality, a general pair \((y,p)\), \(p\in\mathbf P W\), is as in §1 of the present note. In particular \(p\) is general on \(X\), by variation of the integral polar divisors. Thus \(q_p\) is nonsingular and \(q_y\) has rank two or three, just as in §3. Their intersection in \(\mathbf P^3\) has only finitely many lines, sufficient even with six parameters for \(W\). The same nonsingular \(q_p\) conclusion applies to a family of dimension five meeting singularities of rank three. In that case the \(y\)'s must vary on a curve and equality for the fixed-\(y\) count of four again gives all of each integral polar divisor.

For \(W\) missing the singularities, the Gauss double-pair argument of the curve note gives dimension at most \(5+3-1=7\). Equality is impossible. It would make the first points dense in a divisor with three-dimensional Gauss fibres. Their projective closures contain a fixed singular surface for general first points, hence the divisor would lie in the intersection of two distinct integral polar divisors as before. Thus the bound is six here too.

The case of both quadrics identically zero on \(R\) is settled by the same variation of \(M\) as before. If there is no common plane component in \(\mathbf P R=\mathbf P^3\), the common lines have dimension at most one and are finite unless the pencil has dimension at most one as a vector space. Consequently only a six-dimensional family of \(W\)'s with proportional quadrics, one of rank at least three, still requires consideration in this case. It must miss the singularities. Choose the unique \([k]\in\mathbf P W\) with \(q_k=0\). Then \(M\) is a totally isotropic six-space for \(B_k\), so \(r_k\le4\). If \(r_k=2\), \(W\) is spanned by \(k\) and a representative \(p\in K_k\) with \(F(p)=0\). Indeed \(W\) is tangent to \(X\) at \(k\), and \(\ker D_k=K_k+\langle k\rangle\). Since \(\mathbf P K_k\) is a five-space not contained in \(X\), this costs at most \(1+4=5\) parameters using \(t_2\le1\). If \(r_k=3,4\), the space \(M/\langle k\rangle\) is a totally isotropic hyperplane in the six-space \(\ker D_k/\langle k\rangle\) of rank \(r_k-2=1,2\). There are only finitely many such hyperplanes for each \(k\). Now \(F|_M\) descends to a cubic on \(M/\langle k\rangle\). The image of \(W\) is a singular point of that cubic in \(\mathbf P^4\), since \(B(W,W,M)=0\). At this point the polar on the tangent coordinates is the nonzero pencil member up to scalar on \(M/W\), hence has rank at least three. The singular locus has tangent dimension at most one there. Thus the count for \(W\) is at most \(t_4+1\le5\) or \(t_3+1\le4\), again a contradiction.

It remains to consider a common plane with preimage the five-space \(D\subset M\), when the quadrics are not both zero. The argument of the curve note handles all \(W\)'s missing singularities and all families of dimension at most four. We treat a family of dimension five meeting a singularity \(y\). Since \(d=2\), this point is unique. It has rank at least four generically, by the rank-three equality discussion above and finiteness at rank two.

Use \(V=D\oplus k n\oplus N\), \(D=W\oplus S\), \(M=D\oplus k n\) with \(\dim N=2,\dim S=3\), and \(\psi(w,r)=B(w,n,r)\) as before. The variation of \(W\) into \(N\) is a linear syzygy \(L\colon W\to N\) for the two normal binary quadrics. These share precisely one factor, so the syzygy space is one-dimensional and a nonzero syzygy is invertible as a linear map. Write
\[
 \dot D(w)=t(w)n+L(w),\qquad \dot D(r)=\ell(r)n+N(r),\qquad w\in W,\quad r\in S .
\]
Differentiating \(B(w,w,r)=0\) gives
\[
 D_w(N(r))+2t(w)\psi(w,r)+2B(w,r,L(w))=0 .
\]
This determines \(N(r)\) from \(t,L\).

If \(\psi(y,-)\ne0\), the displayed equation at \(y\) costs one condition on \(t,L\), leaving at most two parameters in total for \(t,L\). Otherwise \(B_y|_M\) has rank at most one. For \(p\in W\) independent of \(y\), \(M=\ker D_p\cap\ker B_y(p,-)\). Here \(B_y(p,-)\ne0\), since the pencil rank is two. If \(D_p\notin\operatorname{im}B_y\), the isotropic reduction as in §3 would give rank \(r_y-2\ge2\) on \(M\). Therefore \(K_y\subset M\), and the variation of the marked singular point \(y\) has values in \(K_y\) by differentiating \(D_y=0\). This forces \(L(y)=0\), hence \(L=0\). Again at most two parameters remain for \(t,L\).

If \(\psi=0\) identically, the variation of \(M\) has rank at most two by the curve note since \(L=0\). This suffices. Otherwise take \(w\) with \(b=\psi(w,-)\ne0\). On the kernel of the variations \(t,L\), the remaining \(\ell\) satisfies
\[
 B_C(a_w,r,r)+2\ell(r)b(r)=0,
\]
where \(C=F|_D\) descends to \(S\) and \(a_w\) is the variation of \(w\) in \(D/W\). This follows by differentiating \(B(w,r,r)=0\). At most two independent \(\ell\)'s are possible. Otherwise the ternary cubic would have three independent first polars all divisible by \(b\), whereas such divisibility forces \(b^2\mid C\) and at most two independent polars. Thus \(\dot D\) has rank at most \(2+2=4\) and \(U\subset D\) gives at most \(4+6=10\) parameters.

### Rank one

The gradients on \(\mathbf P W\) are a single covector times a nonzero binary quadratic. If its roots \(y,z\) are distinct, \(W\) joins two singular points and costs at most four parameters. If its root \(y\) is double, \(W\subset K_y\), so the bound is \(s_r+6-r\le4\) for \(r=r_y\), now using the rank note at rank three.

The two quadrics on \(\mathbf P R=\mathbf P^4\) identically zero are handled as in the curve note, using \(t_2\le1\). If the quadrics are independent and share no hyperplane, their common lines have dimension at most two by the rank-one discussion in the curve note. Thus \(4+2+4=10\) suffices. If they are proportional and one has rank at least three, the bound for common lines is three, but now \(W\) costs at most three parameters. Indeed choose \([k]\in\mathbf P W\) with \(q_k=0\). Then \(B_k\) vanishes on the hyperplane \(M\), so \(r_k\le2\). If smooth, \(k\) varies in at most one dimension and, together with a singular point of \(W\), determines \(W\). If singular, \(k\) is from a finite list. With a second singular point we are done. With a double root, \(W\subset K_k\) and the nonzero cubic on the projective five-space \(\mathbf P K_k\) is a cone from \(k\). Thus such lines have dimension at most three.

Finally suppose all quadrics contain a common hyperplane in \(\mathbf P R\) whose preimage in \(M\) is \(D\) of vector dimension six. Assume some quadric nonzero. We bound the family of \(D\)'s by two dimensions, or else bound the \(W\)'s directly. Use the rank-one notation and calculation of the curve note,
\[
 V=D\oplus k n\oplus k z_0,\quad M=D\oplus k n,\quad D=W\oplus S,
 \qquad \psi(w,r)=B(w,n,r),\quad q(w)=B(w,w,z_0).
\]
The variation of \(W\) into the last coordinate is zero, since its linear form times the nonzero \(q\) vanishes. With the remaining variations \(t,\ell,N\) as there one has
\[
 q(w)N(r)+2t(w)\psi(w,r)=0.
\]

If at some singular point \(y\) of \(W\) one has \(\psi(y,-)=0\), then \(B_y|_M\) has rank at most one, so \(r_y\le3\). For rank three the \(y\)'s vary in dimension at most one and \(M\) in at most one dimension for each \(y\), with \(D\) unique, by the tangent-hyperplane argument of the curve note. At rank two \(y\) is from a finite list and \(M\) varies in at most one dimension. If \(B_y|_M\) has rank one, \(D\) is again unique. If it is zero then \(M\) is fixed up to finite choices as a linear factor of \(B_y\). The smooth points of \(W\) lie in its Gauss fibre of dimension at most three. Since \(W\) is a line through the fixed \(y\), this gives at most two dimensions for the \(W\)'s and hence for their finitely many \(D\)'s.

Otherwise \(\psi(y,-)\ne0\) at every root of \(q\). If there are two distinct roots, evaluation there gives \(t=0\). At a double root choose \(r\) with \(\psi(y,r)\ne0\), so the same conclusion follows by divisibility by a square. Thus \(N=0\), and the four-dimensional polar-divisibility argument from the end of the curve note applies unchanged. In particular for \(b=\psi(y,-)\), if \(b\) divides the cubic on \(D/W\), the space \(D\) contains one of the finitely many vector five-spaces on which \(F\) is zero, by the rank note. If it does not divide the cubic then at most two independent \(\ell\)'s occur. In either case \(D\) varies in dimension at most two, and \(U\subset D\) contributes at most eight further parameters. This proves the sieve estimate.

## 5. Conclusion

All required geometric replacements in the smooth proof have now been supplied, including at the exceptional flags used for the sieve. The local, Hilbert specialization and descent arguments are unchanged as in §4 of the curve note. In particular a local point at an excluded prime can again be taken smooth by [Kollár, Theorem 2](https://arxiv.org/pdf/math/0005146). This gives the proposed Hasse implication with the same finite-Sha hypothesis.
