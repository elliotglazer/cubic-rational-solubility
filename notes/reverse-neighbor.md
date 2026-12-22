# The gluing class on the self-dual neighbor

Research draft for the exchanged pair in paper/reversebridge.tex, 22 December. The construction of the neighbor combines the birational and analytic arguments. The reduction and signs are given below. No arithmetic existence theorem is asserted here.

## 1. Statement and conventions

Keep the notation and hypotheses of reversebridge, with cyclotomic character χ nontrivial, binary sign ε=χ and ordinary additive character w nonzero. Write all labels additively. Fix a sign character D and put
\[
 M=T+u,\qquad M_0=M+U,\qquad c=M+D,\qquad
 P=B_c\oplus E(M_0)\oplus\operatorname{Res}_{K/k} E(M+w).
\]
Here B has the cyclic triple action (Y_i)→(Y_{i+1}), and the elliptic curves have the indicated deck action, not its inverse. Under changing T by t all the factors are twisted by the common scalar \(\rho^{-t}\). The coordinate on the conjugate of the last elliptic curve has label M−w. Use the difference λ=ρ−ρ². The letter D here is not the linear output x−y in reverseconic.

There is a degree-\(3^5\) isogeny \(f:P^\chi\to A\) to a fivefold with a symmetric self-duality, with \(A\) twisted by the same scalars when T varies. On \(A[\lambda]\) there is a distinguished class \(\theta\), independent of T in the fixed model. Suppose one can choose T so that

* \(c\ne0\) and \(u+D\) is a λ-Kummer class on \(E(T)^\chi\),
* \(\theta\) is a λ-Kummer class on A.

Then \(X(k)\ne\varnothing\). The converse at the level of a given compatible section and literal divisions holds as explained below. In particular the ordinary scalar γ of reversebridge need not be fixed in advance.

## 2. The finite model

Let \(V=P[\lambda]\), coordinates \((x_1,x_2;y_0,y_1,y_2)\) in the conventions of reversebridge. Thus all coordinates are ordinary except that the last two entries are interchanged by negative elements. Choose ±1 times the principal self-dualities on the factors to give the first-kernel symmetric form β with hyperbolic cross coefficient −1 on \(e_1,e_2\) and diagonal +1 on the three elliptic coordinates. The use of a negative sign can be avoided if only a polarization of degree prime to three is desired, by replacing −1 by 2. Put
\[
 q=(0,-1;1,1,1),\qquad L(x;y)=\beta(q,(x;y))=x_1+\sum_i y_i,\qquad S=\ker L .
\]
In \(P^\chi[3]\) take top and lower coordinates with respect to λ^χ as in reversebridge:second and reversebridge:cochains. The top is V and the lower is \(V^\chi\). For B the change from the top to the bottom is
\[
           \begin{pmatrix}c_g&U_g\\-h_g&c_g\end{pmatrix}.
\]
For the elliptic coordinates, after permuting the top, the lower correction is the diagonal matrix with entries \(M_0(g),(M+w)(g),(M-w)(g)\). This uses common lifts on the model of label 1, equivariant for the signs before twisting. Those three-division points exist over K.

Write \(W=P^\chi/S^\chi\), with \(u_*:W\to P\) induced by λ^χ. Then
\[
 W[\lambda]=\{Z\in P^\chi[3]:\lambda^\chi Z\in S\}/S^\chi .
\]
Here the notation λ denotes the induced map \(W\to W^\chi\), and the equality follows by taking preimages under \(P^\chi\to W\).
In this description the coordinates are top in S and the single bottom L-value. The element \(q_0=(q,0)\) is invariant: the L-projection of its Galois correction is \(-U+M_0+2M=0\). Take
\[
                     A=W/\langle q_0\rangle,\quad v:W\to A,\qquad
                      f:P^\chi\longrightarrow W\longrightarrow A .
\]
Indeed \(q_0\) is also stable under the deck action, as it is killed by the difference. Its lift together with \(S^\chi\) is maximally isotropic for the three-Weil form on \(P^\chi[3]\): lower coordinates are mutually isotropic, and the cross pairing with this lift is zero exactly on \(S^\chi\). Consequently A has the claimed self-duality by descent of three times the chosen symmetric isomorphism. Equivalently, the dual of f composed with the original self-duality inverse and f, divided by three, is integral and self-dual. Changing T adds t times the identity to the lower corrections. This disappears on W[λ] since \(L(S)=0\). Thus all constructions commute with the common twist and the resulting residual module is fixed.

The subgroup \(W[\lambda]/\langle q_0\rangle\subset A[\lambda]\) has a bottom line of type χ and quotient \(S/\langle q\rangle\). A convenient basis of this quotient is
\[
               a=e_1-v_0,\quad b=e_2,\quad d_*=v_1-v_2 ,
\]
where \(v_i\) denote the standard elliptic vectors. The form on the first two vectors has matrix
\(\left(\begin{smallmatrix}1&-1\\-1&0\end{smallmatrix}\right)\), and \(d_*\) has square −1 and is perpendicular to them. Under an element g one acts by the sign on \(d_*\), leaves a,b unchanged and adds to the bottom coordinate, after its sign, the row
\[
             (D-U,\ U,\ -w)(g)
\]
applied to the transformed triple. This is obtained by applying L to the displayed lower corrections. It is also pairing with \(-Ua-Db+wd_*\). In particular
\[
             \theta=\bigl(-w(a+b)+D d_*,\ -wD\bigr)
                 \quad\in Z^1(k,W[\lambda]/\langle q_0\rangle)
\]
is a cocycle. In the bottom entry the multiplication is pointwise. Equivalently take the top representative
\[
             Z=(-w,0;0,-w+D,-w-D).
\]
The bottom correction on this representative is \( -D_g w_h-\chi_g w_g D_h\), exactly the required product cross term. None of this construction needs h=0.

## 3. The torsion translation

On the exchanged pair in \(P^\chi[\lambda^\chi]\) there is the invariant vector \(e=(+1,-1)\). Its opposite λ-division gives the top cocycle
\[
                         (M+w,-M+w).
\]
The sum of its two second entries can be taken equal to \(-Mw\). To see this, take a lift of the chosen generator modulo λ³ on the common model E(1). Choose the lifts for the two axes equal and opposite. The base action over K is \(1\bmod\lambda^2\), as the reference three-torsion is split. The lifts can be chosen compatible with conjugation since taking invariants for the group of order two is exact. The possible common λ² correction of the untwisted action therefore cancels on summing. On each axis the cubic rotation up to this order is
\[
              \rho^{-m}=1+m\lambda+\tfrac12 m^2\lambda^2
                         \pmod{\lambda^3}
\]
since \(\rho^{-1}=(-1-\lambda)/2\) and \(\lambda^2=-3\). Thus the sum is
\[
       \tfrac12\big((M+w)^2-(M-w)^2\big)=-Mw .
\]
Equivalently choose a geometric lift \(\widetilde e\in P^\chi\) with \(\lambda^2\widetilde e=e\), supported only on this pair. Then \(g\widetilde e-\widetilde e\in P^\chi[3]\) has the stated top and lower sum. To check this last description directly, its top and lower coordinates are the coefficients of λ and λ², respectively, in the displacement of a compatible lift of e in the Tate module. The use of λ² rather than [3] fixes the sign. One may choose the same order-three lift used in the definition of the coordinates in §2. Alternatively restrict the calculation to K, where the difference from the claimed sum is a χ-character and the common correction cancels literally. Since the claimed sum and the actual cochain have the same differential and restriction on this character is injective on cohomology, the remaining discrepancy is a coboundary on k and can be corrected in the lower coordinates.

## 4. Recovery of the section

A class in a first kernel is Kummer precisely when its image in the full group of Weil–Châtelet classes vanishes. Choose therefore \(a\in A(\bar k)\) with \(ga-a=\theta_g\) literally, as we are free to change a by a kernel point. Lift a to a geometric point of W and then to \(P^\chi\). Its displacement in W lies in \(W[\lambda]\): it is a lift of \(\theta_g\) and each lift differs from \((Z,-wD)\) by a multiple of \(q_0\), also killed by λ. The displacement in \(P^\chi\) therefore belongs to \(P^\chi[3]\) with coordinates
\[
                      \text{top}=Z+\gamma q,\qquad
                      L(\text{lower})=-wD
\]
for some ordinary cocycle γ, since \(q_0\) is invariant. Add the point \(\widetilde e\) of §3. The new top and bottom are
\[
 (-w,-\gamma;\gamma,\gamma+c,\gamma-c),
                   \qquad p+b_0+k_*=-wD-Mw=-wc .
\]
They come from actual points by construction. Finally the ordinary torsion of \(E(T)\) has opposite boundary T, so \(u+D\) Kummer on the companion implies \(c=T+u+D\) Kummer. The hypotheses of reversebridge:target are satisfied.

Conversely, given literal simultaneous actual divisions with these top labels and that bottom equality, subtract the lift in §3 and project through f. The preceding equations show that θ is Kummer. This implication applies locally too, with no condition \(c\ne0\) on the local data. In particular the degree-eight construction starting from a Brauer-orthogonal point provides compatible local θ and \(u+D\) at parameters T,D deduced from the actual section. There is still an arithmetic choice of the two global parameters to make.

## 5. Reduction to a common scalar search, and a warning

The projection to the exchanged factors is necessary. If E(M+w) over K has no free point and its λ-Kummer image is just the line of \(M+w\), the equations force c and γ to agree with torsion up to common scaling. In particular a generic D independent of M requires an actual point on E(M+w). Merely lifting θ by one arithmetic step would not ensure this rank. Also the bottom line of \(A[\lambda]\) receives the L-projections of all λ-Kummers and Selmer classes of \(P^\chi\), by f. At h=0 this includes the full sign pure first-coordinate group on B, modulo the connecting map of the middle coordinates. Thus a naive small primary Selmer target can still be too small.
