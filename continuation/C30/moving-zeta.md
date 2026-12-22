# A rotation of the auxiliary parameter and the distinct-target commutator

Use the moving conic of C21 `moving.tex` and the four roots of C30 `moving-conic.md` §1. This note considers a variant over the preliminary field $F=\mathbf Q(\sqrt{-3MD})$ of character $\chi\delta$, where the signs coincide but remain nontrivial. Keep $K_0=k_0(\zeta)$. The resulting *primary* coefficient module is now constant and the *dual* one is $\mu_3$. Thus the original terminal sign argument cannot be reused unchanged. The geometric pairing-independence argument and a new terminal test are given below.

## 1. The labels

Over F the scaling by $\zeta$ is an automorphism of the conic, because simultaneous conjugation changes both $\zeta$ and the orientation. Use the Y-coordinate of the sextic formula. The sign involution acts by $Y\mapsto-g/Y$ with $g\in\mathbf Q$. On the same parameter conic with coordinate j choose a rational function t over F with values $\zeta,\zeta^2$ at $0,\infty$, respectively. Such a function is obtained by choosing a general affine chart avoiding the two endpoints and linearly interpolating their values. Use
$$
         Y=j\frac{\zeta X^3-\kappa}{X^3-\kappa},
                  \quad \kappa=D\zeta^2 t,\qquad
         h_c=\zeta t\frac{j-c}{j-\zeta^2 c}.
$$
Indeed under conjugation $\bar\kappa=\zeta^2\kappa$ and
$Y\mapsto-g/Y$ for j transformed the same way and X fixed. The inverse roots over c satisfy $X^3=D h_c$. The $h_c$ are permuted equivariantly. Over each triple $c_i=\zeta^i c$,
$$
      \prod_i h_{c_i}=t^3 .
$$
Adjoin $x_{c_i}^3=h_{c_i}$ for each triangle block, with the relation $\prod_i x_{c_i}=t$. This descends since the original signed action permutes the blocks. The geometric degree of the label curve over the conic is $3^8$: in each block any relation on the three radicands has equal exponents by the orders at $j=c_i$, and the four sets of zeros and poles are disjoint. The inverse triangle roots are $d_l x_c$, $d_l=\zeta^l\sqrt[3]D$. The labels at zero and infinity have cubes one, with the indicated product relation. The same geometric independence over the label curve holds for inverse roots of the pure nodal A- and B-blocks, with two independent exponents apiece. For the remaining sextic the radicands are geometrically independent except for any whole $\zeta$-triples in its roots. There are no such triples since the sextic in Y has nonzero remainder coefficient of Y at a whole triple unless $Y^3$ has one fixed value, and the coefficient of $Y^2$ requires the opposite value. More explicitly for $Y^3=q$ the two coefficients are $3(\theta g^2-gq)$ and $-3(q+\theta g^2)$, incompatible.

## 2. Recovery of two independent readings

Work over algebraically closed constants. Put $X_c^3=D h_c$ and $R_r^3=D h_r$ on the full inverse splitting field N of the parameter j. Fix two **different original** nodal targets $r,r'=\zeta r$ in the A-block. For a triangle block T put
$$
      P_{r,T}=\prod_{c\in T}
             \frac{R_r-\zeta X_c}{R_r-\zeta^2 X_c}.
$$
The four classes of $P_{r,T}/P_{r',T}$ are independent in $N^\times/N^{\times3}$, even modulo any radicands from the original j-line. This is a geometric assertion before specialization.

Indeed let $\sigma$ rotate the $X_c$ for $c\in T$ by exponents $a_c\in\mathbf F_3$ summing to zero, and let $\tau$ rotate the A-block by $b_r=1,\ b_{r'}=0$ with third exponent $-1$. Take integer representatives of the $a_c$ summing to zero. These automorphisms of N exist by §1, fix the other blocks and commute. For $p(R,X)=(R-\zeta X)/(R-\zeta^2X)$, direct cancellation gives
$$
  \begin{split}
    p(R,\zeta X)/p(R,X)&=(R-\zeta^2 X)^3/(R^3-X^3),\\
    p(\zeta R,X)/p(R,X)&=(R^3-X^3)/(R-\zeta X)^3 .
  \end{split}                                                    \tag{6}
$$
The signs in these identities follow by factoring $R^3-X^3$. For $\Psi=P_{r,T}/P_{r',T}$, use (6) to form
$$
  \sigma\Psi/\Psi=L_\sigma^3
      \prod_{c\in T}\left(\frac{h_{r'}-h_c}{h_r-h_c}\right)^{a_c},
   \qquad
  \tau\Psi/\Psi=L_\tau^3\prod_{c\in T}D(h_r-h_c).
$$
The last product for $\sigma$ is a constant by
$$
   h_r-h_c=\zeta t(\zeta^2-1)
             \frac{j(r-c)}{(j-\zeta^2r)(j-\zeta^2c)}.          \tag{7}
$$
The last product for $\tau$ is a base cube times $(j^3-c^3)^{-1}$. A cube root of $j^3-c^3$ lies in N. It is a base factor times $\prod_{i=0}^2 X_{c_i}^{-i}$, up to inversion according to the indexing, as checked below. Its $\sigma$-character is nontrivial for suitable $a_c$.

For a precise check that the discarded $L$-terms do not affect this commutator, consider the two maps on a formal cube root of $p(R,X)$. On rotating X multiply the root by $(R-\zeta^2 X)/(R^3-X^3)^{1/3}$; on rotating R multiply it by $(R^3-X^3)^{1/3}/(R-\zeta X)$. When the auxiliary cube root of $R^3-X^3$ is held fixed, the two orders differ by a fixed factor in $\mu_3$: the first quotient of products is $1/\zeta$ or $\zeta$, independent of c. Consequently the $L$-terms in the block product contribute the power $\sum a_c=0$ of this constant. Equivalently one can multiply the two formulas (6) successively for each c using signed integer powers. What remains is exactly the transformation of the cube root of the last product for $\tau$.

Write $f_i=j-c_i$. Then
$$
       \prod_i X_{c_i}^{i}
             \quad\hbox{has cube}\quad
       (D\zeta t)^3\prod_i(f_i/f_{i-1})^i
              =(D\zeta t)^3 f_2^3/(f_0f_1f_2).
$$
Thus the resulting commutator is $\zeta^{\pm\sum i a_{c_i}}$, which is nontrivial for $(1,-1,0)$. For any other block it is trivial because $\sigma$ fixes that block. It is also trivial on all radicands from the j-line. If a combination were a cube, its cube root would already belong to the abelian extension N and the commutator would vanish. This proves the assertion.

For application to C21 §6, changing $R_i,R_j$ from roots over a common r to roots over distinct r and $r'$ introduces two extra types of terms in the scalar lift comparison. First the original lift readings at the two original targets are constants over the splitting field. Second the $d_c$ terms yield products of $(h_r-h_c)/(h_{r'}-h_c)$, again from the original j-line by (7). The two tested linear combinations with coefficient vectors $e_T(w),e_T(\rho)$ remain independent by §2, since these vectors are independent by C30 `moving-conic.md` §1. To retain this independence after specialization, prescribe the full Kummer degree over the inverse splitting field even after adjoining the cube roots of the finitely many extra terms, including all the original constant readings. This can be done before choosing the final working field: the original lift may be chosen over the fixed original line splitting field by the same residue argument, with its constant obstruction killed at a triangle after adjoining the cube root trivializing the projected class there. The potential degree of the extra covers affects the Hilbert conditions but not the degree of the selected closed point.

## 3. The dual test from the row block

Use the original row orbit of six triangles. Over $K_0$ its homogeneous polynomial in Y is represented by
$$
   H_1(Y)=q_0(Y^3-W_3)(Y^3-W_4).
$$
Choose $q_0\in K_0^\times$ so the class descends in dual Kummer coordinates to the conic over F. In fact under $\gamma=\operatorname{Gal}(K_0/F)$ one has $\bar W_3=-g^3/W_4,\bar W_4=-g^3/W_3$; hence
$[q_0]-[\bar q_0]=[\bar W_3\bar W_4]=\rho$.
This is soluble by the order-two projector. The class is represented over F by transfer and division by two. Pull it back to the X-line, where its only nonzero valuations modulo three are one on each inverse row triangle.

At an original nodal A-root r, C30 `moving-conic.md` gives
$$
 [(A-W_3)(A-W_4)]=[2(s^2-1)/J]
$$
in additive cube classes, since $J=2s^2+3s+2$. This class is invariant under $\gamma$, as the expression changes sign. Thus the anti-difference of $[H_1(r)]$, as a class of $K_0^\times$, is exactly $\rho$. The anti-difference of $[A]$ is $[A]+[B]=-[\theta]$. In particular if $\rho\notin\langle[\theta]\rangle$, there is no class from the working field k whose restriction to an inverse nodal A-root field equals this reading. To justify the last descent, retain disjointness of the original finite fields and the Kummer tests on A and $\theta$. The inverse extension is cyclic cubic after adjoining $K_0$ and r, with radicand $D h_r$. If a combination of a working-field character and this original constant were killed by the inverse extension with nonzero coefficient of $D h_r$, applying the conjugation sending r to $r'$ would give a dependence between these two inverse radicands. The prescribed joint degrees exclude that. The remaining passage from the original cubic root field to signed constants allows only a multiple of $[A]$, proving the claim.

For $v_3(h)\ge2$ this noncontainment follows even locally: by `moving-local.md` we have $\rho\sim3,\ \theta\sim9/49$ in the chosen embedding, and 49 is a noncube unit. Thus this dual test is available in particular where the simple local exclusion fails.

The intended application, still to be checked in the full simultaneous construction, is to add a primary character at a fresh nodal A-prime with pairing against $H_1$ nonzero. The same inverse root can kill all relaxed dual classes, since the preceding paragraph excludes any dependence on those classes. With zero readings at old places and reciprocity against $H_1$, the character must be nonzero at the row triangle terminal, consuming one of the two positive triangle changes. The other dual line added is the universal torsion class $[a]$. The signs on terminal primes and the need to normalize scalar lifts when $\chi\delta=1$ require separate care.

## 4. An obstruction in this parameter choice

There is a further obstruction before the global terminal tests. More generally take the product prescription in each block to be $\prod_i x_{c_i}=\zeta^{b_T}t$. The exponents $b_T$ must have opposite values on conjugate blocks by descent. At $j=0$ we have $h_c=\zeta^2t(0)$ for every c. An equivariant labelling above that endpoint over a prime-to-three extension of $K_0$ would require this common class to vanish in each of the four triangle fields. This forces it to vanish already over the prime-to-three extension, by independence of the row and mixed fields. Then all three multipliers in a block must agree by rotation equivariance, so their product is $\zeta^2t(0)$. This forces $b_T=2$ for every block, incompatible with the conjugate pair condition. At infinity the identical reasoning forces $b_T=1$ for every block. In particular the original pole construction, with all poles over the endpoints, cannot work for this substitution. These conclusions concern the specified normalization of the inverse labels.

At a general parameter the weighted product of the $x_{c_i}$ also gives a necessary relation. Suppose $c^3=W_T$, $c_i=\zeta^i c$, with $\sigma c=\zeta c$ over the signed extension. As noted independently by C21, put $U=x_c^2\,\sigma^{-1}x_c$. Then
$$
    \frac{U}{\sigma^{-1}U}=
         \zeta^{1-b_T}\frac{j-c}{j-\zeta^2c}.
$$
Thus $U$ is a ground-field multiple of $c^{1-b_T}(j-c)$. Taking norms gives
$
      [j^3-W_T]=(b_T-1)[W_T].
$
The existence of a prime-to-three field meeting all these relations and admitting the desired controls has not been established. In particular §§1–3 do not reduce the unconditional geometric degree bound of the general moving-section construction.
