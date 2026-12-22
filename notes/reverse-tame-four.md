# Local comparison at a place of tame type III or III*

Proof draft, 22 December 2026. This is another schedule for the indices of reverse-three.md §1, with an inert fourth linear output. It uses a bounded-depth comparison of two good models with action. The comparison is local and independent of the analytic prime lemmas.

## 1. Initial local assumptions and conclusion

Let \(F_0\) be an extension of the chosen completion of the starting number field at 3. Make these assumptions.

* Its absolute ramification index \(e_0\) and residue degree \(f\) are odd, \(f\ge3\), and \(2\) is a cube in \(F_0\). The local classes \(u,U,w,h\) have been killed.
* Over \(F_0\) the elliptic curve \(J'\) of the branch construction has tame potentially good reduction of type III or III*. The condition on its model used in §5 is explicit.

There is no loss in adjoining cube roots in odd-degree extensions while retaining odd ramification, odd residue degree and tame order four. If necessary one can further enlarge \(f\) by a factor of three. We can and do also take the relative degree of \(F_0\) over the original completion divisible by a sufficiently large power of three, for padding at the end.

We will take \(F=F_0(\pi)\), \(\pi^r=\pi_0\), for a uniformizer \(\pi_0\) of \(F_0\) and arbitrarily large **odd** integers \(r\). Write
\[
            e=r e_0,\qquad n=ef,\qquad
            t=\begin{cases}1&e\equiv1\bmod4,\\-1&e\equiv3\bmod4.\end{cases}
\]
Use \(A=2a_T=2a_{M_0}\) for the doubled scalar contribution, and \(b=2+n-d_B\) for the branch contribution as in reverse-three.md. Here \(A\) is an index, not the coefficient of the reverse conic.

The two local options for the cube class \(c\) will be called trivial and weak. In the weak option let
\[
                c=1+a\pi^{(3e-1)/2},\quad a\in\mathcal O_F^\times .
\]
In either option use the scalar model of reverse-euler.md §2 with \(m=1+c z^3\) and \(z\) sufficiently small and nonzero. Then \(m\) is a cube and \(T=M_0=c,\ \gamma=0\). The companion Kummer condition holds by the torsion label. On the branch and unpaired factor the marked labels are zero, and on the exchanged factors the local specified points are opposite on identical twists. Thus the lower requirements hold also, with the same root convention as in that model. There is no contribution to the cubic ray sums.

We claim that there is a sign \(\epsilon_*\), independent of \(r\), such that
\[
\begin{array}{c|cc}
  & A & b\\\hline
  \text{trivial} &tf &\epsilon_*tf\\
  \text{weak} &t(f-2I)&\epsilon_*t(f-1).
\end{array}                                                       \tag{1}
\]
Here \(I=0\) or \(1\), freely selectable by the residue of \(a\).

First suppose (1). For \(\epsilon_*=1\), use three weak places and one trivial place, all with \(t=-1,I=0\) where applicable. Their total is \((-4f,3-4f)\). Add \(2f\) good inert places away from three with \(w=u=U=h=0,\ T=M_0=c\) ramified and \(\gamma=0\). Each contributes \((2,2)\), by cyclic-induced-parity.md §1 or direct computation on the inertia-fixed torsion. These good choices use \(m=1+\varpi\) and the same scalar model.

For \(\epsilon_*=-1\) use \(f\) weak places with \(I=0\) and signs \(t\) summing to 3, then three trivial places with \(t=-1\). This already gives total \((0,3)\).

Both cases use an even number of local factors of odd degree at the selected place above 3. In each case keep the standard eightfold choices and pad by split fields killing all constants to a sufficiently large global degree \(8\bmod24\) exactly as in reverse-three.md §4A. The total added degree at the chosen place is even and divisible by the required power of three. Make the quadratic corrections of §5 there. This produces the indices for reverse-balanced.md §§7–8 at arbitrary archimedean signature.

## 2. The scalar calculation

Because \(2\) is a cube, the model of label \(c\) is \(E_c:Y^2=X^3+c^2\), with isogeny to \(E'_c:Y^2=X^3-27c^2\) of raw differential multiplier one. Shift \(X\) as in reverse-three.md §2. In the weak case the new constant coefficients have valuations \((3e-1)/2\) and \(3e+(3e-1)/2\). After the same rescalings \(i=\lfloor e/4\rfloor\), \(i'=\lfloor3e/4\rfloor\), the discriminant valuations are unchanged from that note. The models remain integral minimal. In the weak case their reduction types are II and IV* in that order if \(t=1\), and IV* and II if \(t=-1\).

Indeed the constant and linear coefficient valuations for the type II model are \(1,1\); for the type IV* model they are \(4,3\), with quadratic coefficient of valuation at least two. This is precisely the triple-root step of Tate's algorithm with separable quadratic at the next relevant step. The Tamagawa number for II is one, and for IV* it is three or one according as the leading unit of the constant coefficient is a square or nonsquare in the residue field. Let \(I\) be 1 in the former case and 0 in the latter. Either is possible, since that leading unit is a fixed nonzero scalar times \(\bar a\). Replacing \(c\) by \(1/c\) interchanges the two choices: the leading unit changes sign and \(3^f\equiv3\bmod4\).

The local isogeny ratio calculation of reverse-three.md §2 therefore gives precisely the \(A\)-column of (1), with
\[
                A(c)+A(1/c)=2t(f-1)
\]
in the weak case. For the trivial case the corresponding sum is \(2tf\).

## 3. A bounded-depth local index lemma

Here \(N/F\) is a finite Galois extension of local fields with absolute residue characteristic 3, group \(G\), relative ramification \(e_N\), different exponent \(D\) measured in \(N\), and \(F\) has absolute degree \(n=ef\). Suppose a surface \(B\) with good abelian scheme model \(\mathcal B/\mathcal O_N\) has a semilinear descent action of \(G\). Let \(\chi:G\to\{\pm1\}\) be a character, and let
\(\lambda:B\to B^\chi\) have square \(-3\) after the natural identification over \(N\). We compute
\[
          R_F(B)=\log_3\frac{|\operatorname{coker}\lambda(F)|}
                                   {|\ker\lambda(F)|}.
\]
For the actual branch \(b=n-R_F(B)\), since the primary kernel has two constant dimensions. In comparisons the model surface need not have that same rational kernel.

For either of the two actions (untwisted \(+\), twisted \(-\)), let \(\Lambda_\pm\) be the fixed \(\mathcal O_F\)-lattice inside the Lie lattice \(\mathcal V=\operatorname{Lie}\mathcal B(\mathcal O_N)\). Write \(D_\pm\) for the \(\mathcal O_N\)-length of \(\mathcal V/\mathcal O_N\Lambda_\pm\). For an integer \(s>2D+2\) divisible by \(e_N\), let \(P_s^\pm\) be the reduction modulo \(\mathfrak p_N^s\) of the action-fixed integral points. These are the **images** of the actual fixed points. Then
\[
 R_F(B)=n+ f\,\frac{D_+-D_-}{e_N}
                   + v_3|P_s^-|-v_3|P_s^+|.                     \tag{2}
\]
Moreover all the data on the right other than the field degrees are determined by the smooth model and descent action modulo \(\mathfrak p_N^M\), for any \(M>2s+2D+2\).

We give the approximation details. In coordinates at the identity the action of \(g\) is a power series with integral coefficients, semilinear linear part \(L_g\) and error of order at least two. Choose \(a_*\in N\) with trace one and valuation at least \(-D\), using the codifferent. On the formal ball of valuation \(s\) the change of coordinates
\[
        z\longmapsto\sum_{g\in G} L_g\big(a_*\,z(g^{-1}P)\big),
                          \qquad z=z(P),
\]
is equivariant and has derivative the identity at the origin. Its nonlinear coefficients have valuations at least \(-D\), so it is an analytic isometry onto the ball by contraction. Thus the fixed balls have tangent coordinates \(\pi_F^{s/e_N}\Lambda_\pm\). Their volume ratio for the map is given by the derivative determinant.
 More explicitly, the invariant top form normalized in a lattice basis at the identity gives the lattice volume on the ball: the original integral formal coordinates have translation-invariant volume on that ball, the change above differs from the identity by a strictly contracting map, and after restriction the invariant form still has constant absolute value measured in a basis of the fixed vectors. Alternatively compare with a still smaller ball and count the intervening indices using differences of the isometric coordinates. The determinant over \(N\) has valuation \(e_N e\) because \(\lambda^2=-3\) in dimension two. Passing from the full Lie bases to the fixed bases contributes \(D_+-D_-\) to that valuation. Multiplying the ball ratio by the ratio of the orders of the two reduction images proves (2).

For the lattice assertion, \(\mathcal O_N\Lambda_\pm\) contains \(\mathfrak p_N^D\mathcal V\). Indeed for an integral basis \(b_i\) and trace dual \(b_i^*\), the identity
\[
             v=\sum_i b_i\sum_{g\in G} L_g(b_i^*v)
\]
holds by trace duality, and the inner sums are integral fixed vectors for \(v\in \mathfrak p_N^D\mathcal V\). Also any fixed vector modulo \(\mathfrak p_N^M\) lifts to a vector \(v\) with fixed approximation \(\sum_g L_g(a_*v)\) congruent to \(v\) modulo \(\mathfrak p_N^{M-D}\). This determines both lengths at the asserted precision.

For the points, any fixed point modulo \(\mathfrak p_N^M\) lifts by smoothness to \(P\in\mathcal B(\mathcal O_N)\). Put \(d_g=z(gP-P)\); all these vectors have valuation at least \(M\). Then
\[
               d_{hg}=d_h+L_h d_g\bmod\mathfrak p_N^{2M}.
\]
With \(v=\sum_g g(a_*) d_g\), we obtain \(d_h+L_h v= v\bmod\mathfrak p_N^{2M-D}\). Adding to \(P\) the formal point with coordinates \(v\) therefore raises the precision of fixedness to at least \(2M-2D\), preserving the reduction modulo \(\mathfrak p_N^s\). Iteration gives an actual fixed point with that reduction. This proves the assertion about the two images. No claim about smoothness of a wildly fixed scheme has been used.

## 4. Uniform bound for the splitting fields

Take \(F_2/F\) unramified quadratic, \(F_4=F_2(\pi^{1/4})\), and \(N=F_4(\sqrt[3]c)\). Then \(F_2\) contains a square root \(i\) of \(-1\), and \(F_4\) contains the ramified quadratic \(F(\zeta)\), since all units of \(F\) become squares in \(F_2\). The extension \(N/F\) is Galois. For trivial \(c\) its relative ramification is four and its different exponent three.

For weak \(c\), let \(E=F_2(\zeta)\). Over \(E\) the valuation of \(c-1\) is \(3e-1\), and the Newton polygon of \((1+Z)^3-c\) gives a totally ramified cubic with \(v_{E(\sqrt[3]c)}(\sqrt[3]c-1)=3e-1\). A uniformizer is \(\pi_E^e/(\sqrt[3]c-1)\), with \(\pi_E\) a uniformizer of \(E\). Its difference from either nontrivial conjugate has valuation 2, since \(v_{E(\sqrt[3]c)}(\zeta-1)=3e\). Thus the different exponent at this step is four. The rest of \(N/E(\sqrt[3]c)\) is tame of degree two, and the total different exponent over \(F\) is \(1+2\cdot4+6\cdot1=15\).
 So we may always take \(s=48,M=150\) in (2), regardless of the ramification growth.

## 5. Comparison after unramified quadratic extension

The explicit local condition in §1 is a minimal model
\[
                 J':\quad y^2=x^3+a_2x^2+a_4x+a_6,\qquad
      v(a_4)=h,\quad 2v(a_2)>h,\quad 2v(a_6)>3h,\quad h=1,3
                                                                  \tag{3}
\]
over \(F_0\). Here \(h\) is a local integer unrelated to the derivative character. These are the ordinary type III and III* forms with the singular root translated to zero and the square completed. One can also take (3) directly as a checkable hypothesis. Over \(F_{0,2}(\pi_0^{1/4})\), with the analogous notation as in §4, scaling by \(\pi_0^{h/4}\) yields good reduction
\[
                              y^2=x^3+a x,\qquad a\ne0.
\]
The residual descent action on this model scales \(x,y\) by the corresponding second and third powers of a fourth root of unity (powers fixed by \(h\)), together with the residue field action.

Choose for \(J'_*\) one of
\[
          E_*: y^2=x^3+1,\qquad E_*': y^2=x^3-27
\]
matching the same \(h\) over \(F_0\). They have types (3) for the two different values of \(h\) by reverse-three.md §2. Give \(J'_*\) the kernel of \(1-\zeta\) as marked subgroup, using the CM action \((x,y)\mapsto(\zeta x,y)\). Write \(\epsilon_*=1\) when \(J'_*=E_*'\), and \(\epsilon_*=-1\) when \(J'_*=E_*\).

The two special elliptic curves become isomorphic over the quadratic residue extension: the ratio of their linear coefficients is a fourth power there because \(3^f+1\) is divisible by four. The scaling isomorphism commutes with the inertia action. On each curve the special fibre of the marked subgroup of rank three is the unique such subgroup. Indeed the curves are supersingular (the Hasse invariant, the coefficient of \(x^2\), vanishes). Any subgroup scheme of rank three is connected, hence killed by Frobenius by its length, and is therefore the Frobenius kernel. For the actual branch the marked subgroup is \(\langle R_0\rangle\), and one takes its finite flat closure in the good elliptic model. This is the flat closure inside the finite flat 3-torsion over a discrete valuation ring.

Over \(N\), the good model of \(B\) is formed by taking the sum-zero subgroup in the cube of that good elliptic scheme, and quotienting by the indicated diagonal finite flat subgroup. These operations commute with base change: the first subgroup is a product of two elliptic schemes and the second quotient is the abelian-scheme quotient by a finite locally free subgroup. The descent action is the indicated elliptic action and the permutation of the three cube roots of \(c\). Use exactly the same construction for \(B_*\) attached to \(J'_*\).

The subfield \(F_{0,2}(\pi_0^{1/4})\) is contained in \(N\), and the further ramification above that field is at least \(r\). For \(r>150\) the base map to \(\mathcal O_N/\mathfrak p_N^{150}\) thus factors through its residue field. Consequently the two good models, with both choices of sign, are isomorphic at this depth **for the action over \(F_2\)**. The isomorphism is the special-fibre scaling just described, commuting with inertia, and with the permutation of the three coordinates. By (2) the two local \(R_{F_2}\)-values agree.

## 6. Returning to \(F\)

The equalities of indices descend even when the fourth-root scaling does not. In fact \(R_{F_2}=2R_F\) for each of the two surfaces. First, \(D_\pm\) in (2) are unchanged under unramified quadratic extension. The fixed lattice for the subgroup over \(F_2\) carries unramified semilinear descent, so is the base change of the fixed lattice for the full group. The determinant contribution in (2) doubles accordingly.

For the finite images use, on the truncated models of §5, the automorphism
\[
                            I(x,y)=(-x,i y).
\]
It acts on all three factors and preserves the special marked subgroup by uniqueness. It commutes with inertia, including the index permutation, and \(I^2=[-1]\). A lift \(\tau\) of the nonidentity residue involution satisfies \(\tau I\tau^{-1}=-I\), since \(3^f\equiv3\bmod4\), and the extra coordinate scalings and permutations commute with \(I\). These assertions apply to either sign action. By the lifting argument of §3, \(I\) acts on the actual finite reduction images over \(F_2\): they are the images of the fixed points at depth 150 under reduction to depth 48. On their 3-primary parts the \(+1,-1\) eigenspaces of \(\tau\) consequently have equal order. The invariant image is the image over \(F\), since the kernel of reduction on the points over \(F_2\) is a pro-3 group, whose first cohomology for the order-two involution vanishes. Thus the last two terms in (2) double too. This proves
\[
                             R_F(B)=R_F(B_*).                    \tag{4}
\]
In particular this argument does not require an isomorphism between the two generic elliptic curves, nor a comparison of a differential determinant modulo \(3\) at growing ramification.

## 7. Evaluating the CM index

Write \(\rho\) for the CM automorphism on \(J'_*\), and \(\varpi=\rho-\rho^2\). On a triple \((P_i)_{i\in\mathbf F_3}\) of sum zero use the pair of morphisms
\[
       f_+=\sum_i\frac{\rho^i-1}{\varpi}P_i,\qquad
       f_-=\sum_i\frac{1-\rho^{-i}}{\varpi}P_i.
\]
The coefficients are integral CM endomorphisms. The determinant in \(P_1,P_2\) is \(3/\varpi\) up to sign, and one entry is a unit. Thus the joint map has degree three and its kernel is the diagonal CM kernel, which it kills by summing coefficients. It realizes the quotient \(B_*\) as a product over the splitting field. The index permutation of the triple changes the two maps by the opposite CM rotations associated to \(c\); conjugation of \(\rho\) and reversal of the indices together supply a factor \(-1\). Explicitly for the Galois permutation \(i\mapsto\chi_g i+c_g\), evaluation on \(gP\) gives \(\chi_g\rho^{\pm c_g}g(f_\pm(P))\). Hence the two descended curves are the sign twist of \(J'_*\), further twisted by opposite powers of \(c\). Also \(\lambda\) acts on the factors by opposite signs of the CM difference.

When \(\epsilon_*=1\), the descended factors are therefore \(E_c,E_{1/c}\) in either order. Their two degree-three isogenies have ordinary kernels. For each factor the logarithmic ratio \(R\) is \(n-d_T=n/2-A(c)/2\), or its inverse-label version, by local duality. For \(\epsilon_*=-1\) both factors are the sign twists of these, so the isogenies have sign kernels and the corresponding logarithmic ratios are \(d_T=n/2+A(c)/2\) and the inverse-label version. By (4),
\[
              b=n-R_F(B)=\epsilon_*\,\frac{A(c)+A(1/c)}{2}.
\]
Using §2 now proves (1).

This argument addresses the simultaneous indices only. In applications requiring extra split places for scalar-direction cuts, increase the split padding after fixing the local factors used here. The preterminal fields and the old data remain fixed before any prime searches.
