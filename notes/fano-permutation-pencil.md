# A permutation pencil and a scalar class on a moving threefold

Research note, 22 December 2026. This is a conditional geometric reduction of cubic surface solubility. Its special virtue is that the class to be killed has rank-one coefficients, even though its target moves in a non-CM family. It does not prove the requisite local-to-global assertion. See §6 for hypotheses still to be discharged.

## 1. Starting from a marked section

Suppose over a number field k we are given a smooth plane section D of our smooth surface X with coordinates
\[
       D:\ \gamma s^3+\psi(t,Z)=0,\qquad \gamma\ne0,
\]
where the binary form is separable. The plane will be denoted \(w=0\). Write \(v=(1,0,0,0)\). If D has a k-point then we are finished, so assume the root algebra R of \(\psi\) is a cubic field. Assume \(Q_v\), the polar quadratic form at v, has rank three. Translate s by a multiple of w to kill the coefficient of \(s^2 w\). The coefficient of \(sw\), reduced modulo w, must then be a nonzero linear form in \(t,Z\) by the rank hypothesis. Choose this form for t and depress the cubic in Z by translating Z by a linear form in \(t,w\). Its leading coefficient B is nonzero by irreducibility of \(\psi\). This gives
\[
 X:\ F_0(s,t,w)+BZ^3+(Q_0t^2+Q_1tw+Q_2w^2)Z=0,\qquad
          F_0(s,t,0)=\gamma s^3+c t^3 .
\]
Let \(r\in R\) have conjugates the roots \(r_i\) of \(Bz^3+Q_0 z+c\). We seek \(q\in R\) such that
\[
 \operatorname{Tr} q=0,\qquad \operatorname{Tr}(rq)=-Q_1/B,\qquad
              \operatorname{Tr}(q^2)=-2Q_2/B .
\]
Assume the binary quadratic Q is nonsingular. The trace pairing on the trace-zero plane is nondegenerate. If \(Q_0\ne0\) we solve a quadratic on a line. If \(Q_0=0\) then r is isotropic and \(Q_1\ne0\), so the equation on that line is linear. Consequently a solution exists after at most a quadratic extension, preserving the irreducibility of the cubic. Nonsingularity ensures r and q form a basis of that plane.

Put \(\ell_i=r_i t+q_i w\) and \(G=F_0+B\prod\ell_i\). Then
\[
                X:\ G(x)+B\prod_{i=1}^3 (Z-\ell_i)=0,
       \qquad x=(s,t,w),\qquad G(s,t,0)=\gamma s^3 .
\]
Assume \(C:G=0\) is smooth. It has rational flex \(O=(0,1,0)\) with tangent \(w=0\). Identify C with \(E=\operatorname{Jac} C\) using O as origin.

## 2. The family

Choose \([\mu]\in\mathbf P(\ker\operatorname{Tr}_{R/k})\) with \(N\mu\ne0\), and set
\[
  Y_\mu:\ G(x)+B\prod z_i=0,\qquad
     \sum\mu_i z_i=L_\mu(x)=-\sum\mu_i\ell_i .
\]
The three z-coordinates carry the permutation descent of R. This is a cubic threefold in a hyperplane in \(\mathbf P^5\). It contains X as the hyperplane \(z_i=Z-\ell_i\), since this parametrizes a four-dimensional vector subspace. Write \(u_i=\mu_i z_i\) and \(b=B/N\mu\), giving
\[
                 G(x)+b\,u_1u_2u_3=0,\qquad \sum u_i=L_\mu(x).
\]
Thus \(S_3\) permutes the u-coordinates geometrically, with Galois conjugation given by the R-permutations.

Its smoothness is equivalent to that of C and \(C_\mu:G+bL_\mu^3/27=0\). Indeed the Lagrange multiplier equations on the u-coordinates say all pairwise products coincide. If these products vanish then two coordinates vanish, and we obtain a singularity of C. Otherwise the three coincide, and substitution gives the singularity condition for the second curve. Conversely each singularity of a curve lifts by these rules. In what follows work at smooth parameters.

## 3. Integral decomposition of its intermediate Jacobian

Use \(S=F_1(Y_\mu)\), \(J=\mathrm{Alb}\,S\), \(T=\mathrm{Alb}^1 S\), \(\alpha:S\to T\) and the standard principal polarization of J. Let \(D_E=\ker(\sum:E^R\to E)\), \(K_0=E^R/E_{\mathrm{diag}}\) and write \(\varepsilon\) for the permutation sign of R. In particular \(D_E^\vee=K_0\).

Each hyperplane \(u_i=0\) cuts a cone over C with vertex \(P_i\) given by \(x=0,\ u_i=0,\ u_j=-u_k\). Its generators are denoted \(Q_i(P)\) for \(P\in C\). For a general line of S, projection to the x-plane gives a line, and intersecting the original line with \(u_i=0\) gives a point whose x-projection belongs to C. As these are the three intersections with C, we have a rational map \(p:S\dashrightarrow D_E\) extending everywhere, by the extension theorem for maps to abelian varieties. Its degree is three. Indeed at a general triple let U be the two-dimensional vector space for its x-line, with linear forms \(l_i\) vanishing at the three points. The \(u_i|U\) have to be \(d_i l_i\), where
\[
            \sum d_i l_i=L_\mu|U,\qquad
            \prod d_i=-G|U/(b\prod l_i).
\]
The first equation cuts out an affine line with direction having three nonzero coordinates, and the second a degree-three subscheme there. This identifies the general fibre scheme, generically étale in characteristic zero. The induced surjection \(p_*:J\to D_E\) has connected kernel since otherwise p would factor through a degree-three isogeny and yield a birational map from S to an abelian surface, contradicting irregularity five.

For \(j\ne i\) the j-coordinate of \(p(Q_i(P))\) is P where \(L_\mu(P)\ne0\), hence identically by continuity. Its i-coordinate is consequently \(-2P\). The sum of the three homomorphisms \(i_i:E\to J\) induced by \(Q_i\) is zero, since the three lines at P form a plane section (use Abel–Jacobi). Thus they induce \(i:K_0\to J\), satisfying
\[
                    (p_* i(x))_j=\sum x_i-3x_j.
\]
This isogeny \(K_0\to D_E\) has kernel \(E[3]\otimes\varepsilon\), as in fano-binary-pencil.md §3.

Let \(\sigma=(123)\) permute u. Its action on the complex tangent space of J has eigenvalues \(1,1,1,\zeta,\zeta^2\) by the residue description of the Hodge structure of a smooth cubic threefold, the degree-one part of the Jacobian ring times the determinant character, up to duality. Thus \(A=\ker p_*\) of dimension three is the connected fixed part for this action and \(K=i(K_0)\) is the moving part. They are orthogonal for the principal polarization. As in fano-binary-pencil.md §3, \(K\cap A\) has order \(9/\#\ker i\), a square since it is the kernel of the restricted polarization. Order one would split the principally polarized intermediate Jacobian, contradicting irreducibility of its theta divisor. Hence i is injective,
\[
         A\cap K=E[3]\otimes\varepsilon,\quad
         \operatorname{type}(\Theta_A)=(1,1,3),\quad
         \operatorname{type}(\Theta_K)=(1,3).
\]
All these assertions descend, since \(\langle\sigma\rangle\) is Galois stable.

## 4. The rank-one obstruction

Write \(o_i=\alpha(Q_i(O))\). These map to zero under the morphism \(T\to D_E\) induced by p. Since \(\sigma\) cycles the three points and is the identity on A,
\[
        h=o_2-o_1=o_3-o_2=o_1-o_3\in A[3].
\]
It is nonzero because the Albanese map of the Fano surface is an embedding. Galois acts on h by \(\varepsilon\). Moreover
\[
                         h\notin A\cap K.
\]
To check this last assertion, let \(q:J\to A^\vee\) be the polarization projection with kernel K. Over \(\mathbf C\), use \(o_1\) as origin in T. If \(h\in K\), then \(q\alpha\) is invariant under \(\sigma\). Its codimension-one pushforward class on \(A^\vee\) must therefore be divisible by three, by factoring through the geometric quotient of S by this order-three action. But the class \(\alpha_*[S]=[\Theta_J]^3/3!\) gives a primitive class after this pushforward. Indeed base-changing q by the restricted polarization \(\delta:A\to A^\vee\) identifies the pullback with the projection \(A\times K\to A\), via addition on J, so
\[
       \delta^*q_*\alpha_*[S]=
          [\Theta_A]\int_K[\Theta_K]^2/2=3[\Theta_A].
\]
In a symplectic elementary-divisor basis for \(H_1(A,\mathbf Z)\), the blocks of \(\delta\) have multipliers \(1,1,3\), and the inverse pullback shows \(q_*\alpha_*[S]\) has block coefficients \(3,3,1\) in the dual basis. This proves primitivity. The standard Fano class computation used here is the Clemens–Griffiths minimal cohomology class formula.

The three-element set of embeddings of R is a torsor under \(\mathbf F_3(\varepsilon)\) upon choosing a cyclic order. Denote its affine class by \(\beta_R\). The fibre \(T_0\) over zero of \(T\to D_E\) is an A-torsor with class equal to the image of \(\beta_R\) by \(1\mapsto h\), as is immediate from the \(o_i\). The original torsor T has this same class pushed into J. Therefore with
\[
          \phi:A\to A/\langle h\rangle,\qquad
          \phi_J:J\to J/\langle h\rangle
\]
the following are sufficient conditions for a k-point of X, in decreasing order of strength:
\[
   \beta_R\in\delta_\phi\big((A/\langle h\rangle)(k)\big),\qquad
   \beta_R\in\delta_{\phi_J}\big((J/\langle h\rangle)(k)\big).
\]
Indeed the latter gives \(T(k)\ne\varnothing\), which implies a zero-cycle on S of degree prime to three by fano-ambient.md. Intersecting the corresponding lines with X gives such a zero-cycle on X. Even for a line inside X, a rational point on that line exists over the field of definition. Finally use the theorem of Alexeev–Schreieder. All steps remain sufficient after an extension of degree prime to three.

## 5. A simultaneous initial local condition

Choose the unique \([\mu_0]\) in the trace-zero projective line with \(\operatorname{Tr}(\mu_0 r)=0\). Its coordinates, up to a common scalar, are \(r_2-r_3,r_3-r_1,r_1-r_2\), all nonzero. Then \(L_{\mu_0}\) is a nonzero multiple of w because r,q form a basis. In the section \(w=0\), write \(z_i=Z-r_i T'\) independently of the coordinate t. The equation becomes
\[
              \gamma s^3+B\prod(Z-r_i T')=0.
\]
This is a cone over the initial section D with apex \(x=(0,1,0),\,z=0\). If D is everywhere locally soluble, each completion admits lines on this cone. In fact choose the local points with all \(z_i\ne0\) and \(s\ne0\), using Zariski density. Each resulting generator maps by p to zero, since all three hyperplanes meet it at the apex projecting to O.

Thus, assuming \(Y_{\mu_0}\) smooth, both indicated Kummer tests hold locally at \(\mu_0\), and persist near it at any finite set of places by smoothness of the abelian torsors in the smooth family. The scalar \(\beta_R\) in this construction is independent of the parameter.

To choose general closed parameters of degree prime to three retaining these local properties one can use the elementary construction in fano-flex.md §10. Briefly take \(\mu_0\) as coordinate zero, remove the zero set of a polynomial M cutting out all finite bad parameters, with \(M(0)=1\), and remove infinity. Enlarge a finite set of places S so the smooth family and torsors extend away from those parameters over the S-integers. Take an additional prime totally split in R outside S. At it the \(o_i\) provide rational origins regardless of the parameter. Choose monic polynomials \(u^n+M(u)P(u)\) with \(n\) prime to three and large, coefficients integral outside S and the split prime, and P sufficiently small at S so that all roots lie close to zero there. Outside S and the split prime every root is integral and M at the root is a unit by the resultant. At such places the torsors have points by Lang and smooth lifting. Take one irreducible factor of degree prime to three and avoid any prescribed finite exceptional set by varying P. The stronger Hilbert specialization conditions, where needed, require the corresponding extra hypotheses as in that note.

## 6. Scope

The hypotheses of §§1–5 include a locally soluble marked j-zero section, a vertex of rank three, a nonsingular binary Q, and smoothness of C and \(C_{\mu_0}\). They should not be assumed simultaneously without verification. In particular the initial rank-two direction used elsewhere cannot be this v. Another diagonal vertex may be chosen after a quadratic extension when appropriate. The Kummer statement is a reduction, not a proof of rational solubility. Even finiteness of Tate–Shafarevich groups and a one-dimensional scalar isogeny Selmer group by themselves do not prove this Kummer condition.

## 7. Removing the extra genericity on the previously constructed flex slice

There is a simpler way to obtain the whole pencil. In particular the nonsingularity condition on Q in §1 is unnecessary for the primary application. Start directly with the rank-two polar form
\[
 X:G_0(x)+a Z^3+bZ t^2=0,\qquad t=\ell(x).
\]
As in fano-flex.md, choose c with \(C:G_0+c t^3=0\) smooth, a rational flex O with \(t(O)=1\), and flex tangent \(w=0\). Choose s so \(G_0+c t^3|_{w=0}=\gamma s^3\), with \(s(O)=0\). Assume the section
\[
                     D:\ \gamma s^3+aZ^3+bZ t^2-c t^3=0
\]
is smooth and everywhere locally soluble. This is supplied by fano-flex.md §§1–3,9 under the hypotheses there. The root algebra R of \(az^3+bz-c\) can be taken a field as before. The special choice
\[
     G=G_0+c t^3,\qquad \ell_i=r_i t,\qquad B=a,\qquad
     L_\mu=-\operatorname{Tr}(\mu r)t
\]
gives the entire construction of §§2–5 directly. Here Q has rank at most one, and the vector q of §1 is zero. The same calculation works also with \(b=0\) whenever such a section is given.

In this instance \(L_{\mu_0}=0\) identically. Thus \(C_{\mu_0}=C\) and \(Y_{\mu_0}\) is smooth automatically. No argument in §§2–5 requires L nonzero. In the projection calculation, the statement \(p_j(Q_i(P))=P\) for \(j\ne i\) follows even for identically zero L because the intersection with \(u_j=0\) cannot project to \(x=0\) (the vertex has \(u_j\ne0\)). At the initial parameter the cone description and the Kummer condition are unchanged.

In fact the moving companion is exactly another member of the same plane cubic pencil,
\[
             C_\mu:\ G_0+c' t^3=0,\qquad
             c'=c-\frac{a\,(\operatorname{Tr}(\mu r))^3}{27N\mu}.
\]
This map of parameter lines has degree three. The two binary forms defining the numerator increment and denominator have no common zero by the formula for \(\mu_0\). Its poles occur over R and its fibre at c is triply ramified. This is not the binary-scalar pencil of fano-binary-pencil.md. It keeps C and the scalar module \(\mathbf F_3(\varepsilon)\) constant, and moves a different three-dimensional factor A.

The scalar obstruction remains genuinely nontrivial as a class with finite coefficients unless R splits. Over the separable closure descent on A itself depends on the permutation descent of the u-indices only through its sign: three-cycles act trivially and a transposition induces \(-1\) on A, by the same residue calculation as in §3. In particular the fixed flex O identifies h with a section independent of the affine translation in that permutation descent.
