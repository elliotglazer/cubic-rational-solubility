# Using the full degree in the metric and inertia tests

Note, 22 December 2026. This supplements fano-picard-exchange.md by using the lattice at all primes. Its main object is $M=m_*=9c$, $3\nmid c$, with $c>1$. The same numerical improvements apply to higher $3$-valuation.

## 1. The mixed lattice

Keep the notation of fano-picard-exchange §§1–4. Set
\[
                       A=M/3.
\]
At every prime the elementary ideals of $K$ are $1,A,M$. Indeed they are prescribed locally by the two elementary ideals of $L$ together with a unit, by unimodular gluing. Away from three use the two primitive axis generators, at three the sum and divided difference. Thus every two by two minor of a pairing matrix between integral vectors of $K$ is divisible by $A$ in $O$, as is every two by two minor of an operator mapping $K^\#$ into $K$. The latter follows by factoring the matrix through the inclusion $K\to K^\#$.

For isotropic $f\in K$ and any $x\in K$, $|H(f,x)|^2$ is divisible by $A$. At each rational prime dividing $A$ split off a unit line. This is possible also over a split ring by pairing generators on the two sides, and over the inert dyadic ring by the finite-field trace. The other two directions have pairings divisible by $A$. Consequently the unit coordinate of $f$ has norm divisible by $A$ locally, which suffices even at split primes on expanding $|H(f,x)|^2$. For two nonparallel isotropics $f,f'$ the valuation at three of $H(f,f')$ in the local uniformizer is at least $2d-2$, since both unit coordinates are divisible by $\lambda^{d-1}$. In particular
\[
                        |H(f,f')|^2\ge 3^{d-1} A.
\]
We do not assert the bound $A^2$ at split primes.

## 2. Ends when $A>4$

At an end suppose the normalized action $R$ is trivial on $C$. Put $N=R-1$ on $K$. Then $NK^\#\subset K$. The determinant excludes three nonzero eigenvalues of $N$, and the sum of the two-row principal minors excludes precisely two. Indeed in the first case the determinant is a nonzero multiple of $AM$ of absolute value at most eight, in the second the sum a nonzero multiple of $A$ of absolute value at most four. These are statements on actual integral complex monodromy, not merely on a local three-adic lattice.

There is a slight point for $d=2$ compared to fano-picard-exchange §2, since a primitive eigenvector of norm three cannot be excluded just by the residual form. Here is an exclusion under the Weyl marking. The only new case is a nontrivial Jordan block at eigenvalue one with other eigenvalue $\alpha\ne1$, satisfying $N^2=(\alpha-1)^2P_v$, $H(v,v)=3$. Then $\alpha$ is a primitive cube root by divisibility. On $M=T/\lambda$ the operator has rank at most two after subtracting one, with nonzero square since $v$ is primitive and $(\alpha-1)^2/3$ is a unit. Thus its line action is nontrivial unipotent of order three. In the coordinates normalizing $D=Z+\langle u\rangle$ and $Z$ it is either a sum-zero rotation or cyclic permutation times such a rotation. Conjugate in the latter case to the permutation itself and apply the Fourier change of marking of paper/deepexchange.tex to obtain a sum-zero rotation again. Since the square is nonzero the support is two. Now use the last paragraph of paper/inertiadefinite.tex's Proposition inertiadefinite:pair: the saturated image of $R^3-1$ gives a primitive isotropic line reducing to $Z$, and the quotient of its perpendicular by this line has trivial residual $R$-action. The integral line of eigenvalue $\alpha$ in the quotient splits off orthogonally over $O$ because $\alpha-1$ generates $(\lambda)$ and the action is trivial modulo $\lambda$. The quotient is positive definite unimodular (remove a hyperbolic plane from $T$), so the line has norm one. Its reduction has norm class two by the support computation, impossible. This proof uses a marking only when treating the double eigenvalue one. A finite power of an actual family monodromy is sufficient for the Jordan assertion, as in fano-picard-exchange §7.

In particular there are no permutation cusps with $c>1$. With negative sign an end of phase zero is one of the centers, mirrors, or translations of fano-picard-exchange §2. With positive sign there are just negative unit centers of order three and translations. The unequal-phase argument of §3 there applies as written for $d=2$ except for the sentence excluding a missing primitive root by four factors. Replace four by three: the minimal polynomial on $W$ has at most three factors counted with maximal block lengths, and if one primitive root is missing the other occurs there unless the action on $W$ has no nontrivial primitive eigenvalue at all. In that last case it is unipotent of index at most two, so adding the other axis factor still costs at most three. Thus the same argument applies.

## 3. Metric consequences

Continue to assume $A>4$. For positive sign and $A\ge12$ (including all $d=2,c\ge4$), take the radius with $\cosh r=3.01$ around every center, and the cusp parameter $D_0=6.30$ of fano-picard-angle §3. Distinct center pairs have squared half-distance cosine at least $A$ by §1 and fano-picard-exchange §4. The horoballs are disjoint since $D_0^2<3\cdot3^{d-1}A$. A cusp and a center ball are disjoint because
\[
                 6.30 e^r < 2\sqrt3\cdot 12.
\]
Use $|H(f,x)|^2/(-H(x,x))\ge A$ from §1 and, for high centers, the primitive projection of §4 of that note. Thus the area argument there applies with no angular issue: the cusp term has $6.30>2\pi$ and the center term $2\pi(\cosh r-1)>4\pi$ per unramified lift gives strictly more than the orbifold penalty after division by three. This excludes all nonconstant low-genus variations in this positive sign case and gives a uniform area bound at fixed genus.

For either sign and $A\ge141$ take the same cusp parameter and $\cosh r=6.001$ with the tubes as in fano-picard-exchange §5. For mirrors the squared pairing of distinct normals is $4\bmod A$. Equality to four would give an isotropic perpendicular to a norm-two vector, impossible as in §2 there. Smaller values are impossible. Thus $|H(m,m')|^2\ge A+4>4\cosh^2 r$. For a unit center and mirror the pairing has norm $-2\bmod A$, thus at least $A-2$, giving squared half-distance sine at least $(A-2)/2>\sinh^2 r$. For high centers not on a mirror one uses $A/2$ instead. Finally $6.30e^r<\sqrt3 A$ also separates all mirror tubes and center balls from the cusps. The same proof gives the genus and area conclusions.

## 4. Arithmetic permutation inertia

For the arithmetic case $M=9c,\ c>1$, permutation inertia of order three away from three is possible only at a prime $q$ for which $c$ is a power of $q$. In fact if $\ell\mid c,\ell\ne q$, work on the integral $\ell$-adic lattice. A permutation of order three with zero phase, after Fourier, has support two. The arithmetic double-eigenvalue-one case is already excluded by inertiadefinite:pair, so the two nontrivial eigenvalues of the normalized operator, counted with multiplicity on the mixed space, are primitive cube roots. This remains true at $\ell$: pass to a fixed local semistability field and take the finite action of the chosen inertia element on the three graded pieces (the two toric pieces and the abelian part). Its characteristic polynomials are independent of auxiliary prime via the two torus lattices and the characteristic polynomial of an endomorphism of the abelian reduction. Thus the underlying ordinary multiplicity of the nontrivial roots is four on $W$. On each of the two conjugate coefficient sides the multiplicity is two, since the two sides have reciprocal eigenvalues by polarized duality. But the second coefficient for $R-1$ on each side is a product of two units at $\ell$, whereas all minors are divisible by $\ell$ by the gluing. This is a contradiction. This argument presupposes the common normalization, as in paper/deepexchange.tex. The scalar on pro-three inertia is a cube root acting by the same deck power on every Tate module.

