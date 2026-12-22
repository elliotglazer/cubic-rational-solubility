
# The opposite scalar lattice and the cubic spin

This is a calculation, not a proof of the requisite analytic estimate or of the overall scalar case. Use reversebridge with U=0, ε=χ and w≠0. Lower-case Latin letters denote mod-three cocycles or cochains, square and juxtaposition without a cup denote pointwise products, and d is the inhomogeneous differential. In particular d(ab)=−a∪b−b∪a for cocycles. Write K=k(ζ).

## 1. A lift on the other lattice

Use F=J/⟨R⟩ and ψ:J→F, ξ:F→J with ξψ=[3]. Put P₀=ψQ, choose R′∈F[3] with ξR′=R, and V with ξV=Q. Thus 3V=P₀, gV=V+s_g P₀ for an ordinary character s. Put
\[
 B_R=(\mathrm{Res}^1_{L_c/k}F)/\Delta\langle P_0\rangle,\qquad
       a_R:B_R\longrightarrow C
\]
via ξ. Identify triples modulo constants with sign-twisted sum-zero triples by the difference λ. Over C^\vee the section class under discussion has components
\[
             (-i^2w_g+i p_g)Q-i\gamma_g R \pmod\Delta,
                   \qquad dp=c\cup w.
\]
Consequently on C^\chi its entries are (−i w−p)Q+γR. A fixed representative of a lift under a_R^\chi takes the form
\[
 X_{g,i}=(-i\widehat w_g-\widehat p_g)V+\gamma_g R'
             +(-i^2 p_g+i b_g)P_0\pmod{\Delta P_0}.
\]
Here i and hats denote representatives 0,1,−1 and b is an ordinary cochain. The sum is zero by 3V=P₀. Every lift differs by the iP₀ term, the generator of the kernel.

The lift is a cocycle if and only if
\[
 db=F_w+c^2\cup w+c\cup p,\qquad
 F_w=\mathrm{carry}(w)+s\cup w ,
\]
where carry(g,h)=(ŵ_g+ŵ_h−ŵ_{gh})/3. Indeed the action on an entry of X_h is χ_g g applied to index χ_g(i−c_g). The integer displacement in i−c, divided by three with the representative subtracted, is i² c−i c² modulo three. Thus the quadratic coefficient in X_g+gX_h−X_{gh} cancels by dp=c∪w, and the linear coefficient is precisely db minus the indicated right side. Constants lie in ΔP₀ by projection to C^\chi.

## 2. A four-character identity

Let r,t have sign χ and w have trivial character. Assume cochains π,R₁,U with
\[
 d\pi=t\cup w,\quad dR_1=r\cup t,\quad
 dU=r\cup\pi+R_1\cup w
\]
exist. Their respective types are χ,1,1. Suppose B is a cochain with dB=t²∪w+t∪π. Then
\[
 2r\cup B + R_1\cup\pi-U\cup t
            +r\cup(t\pi)+R_1\cup(tw)
\]
is a two-cocycle with coefficients χ. To check it use
\[
 d(t\pi)=-t\cup\pi-\pi\cup t+t^2\cup w+t\cup(tw)
\]
and collect terms. The only leftover is −3r∪t²∪w. If instead dB has an extra fixed F_w as above, add a fixed cochain of differential 2r∪F_w to the expression. This exists by cohomological dimension at three.

Polarizing gives the corresponding identity with two variables. The quadratic part of the difference from a baseline c₀,p₀ is exactly this B for t=c−c₀ and π=p−p₀. The remaining part has differential
\[
                   -c_0t\cup w+t\cup p_0 +c_0\cup\pi .
\]

One cannot silently assume the linear and quadratic parts individually admit primitives. For example at a prime where t is ramified, w=0, π is unramified and π(Frob)≠0, the local invariant of t∪π is nonzero. One should either work with c,p themselves, or use the combined right hand side and compensate by a primitive of the discrepancy of the *two*-cochain identity, not by assuming B exists separately.

## 3. Realization over the splitting field

Work over K and suppose w,r independent. Let W=K(w,r) and denote by σ,τ the generators with readings (1,0),(0,1) respectively. Take α in W^* with norm t in cube classes. Its Kummer one-cocycle in the permutation module of nine entries is denoted A_{ij}. Thus the action on the entry is inverse subtraction of (w,r). Put
\[
 \begin{array}{lll}
 t=\sum A_{ij},& \Pi=\sum i A_{ij},& R_1=-\sum j A_{ij},\\
 V=-\sum ij A_{ij},&
 \pi=\Pi-tw,& U=V-R_1 w .
 \end{array}
\]
The cocycle law gives directly
\[
 d\Pi=-w\cup t,\qquad dR_1=r\cup t,\qquad
 dV=r\cup\Pi-w\cup R_1-(rw)\cup t .
\]
Since d(R₁w)=−R₁∪w−w∪R₁+(rw)∪t+r∪(tw), this is precisely the required system. Signs may be ignored on K. Alternatively the norm construction can be made equivariant when the norm lift and its labels allow this.

At a moving prime q split completely in W take the component Q above it where just A₀₀ ramifies and all others are unramified. Here w=r=0, Π=π, V=U and π,R₁,U are unramified. Thus of the extra terms in §2 only −U∪t contributes, equal, up to overall normalization of local reciprocity, to
\[
  {\rm ord}_q(t)\ \sum_{i,j=\pm1} i j\,
                A_{ij}(\mathrm{Frob}_Q).
\]

Exponentiating by ζ gives the product of cubic residue symbols
\[
       \left(\prod_{i,j=\pm1}
                \left(\frac{\sigma^i\tau^j\alpha}{Q}\right)_3^{ij}
       \right)^{{\rm ord}_q(t)} .
\]
Here to read the symbols fix roots above the component where the Kummer lift is represented by α. The signs of the two inverse deck transformations are the same, so inverse reindexing does not change the formula.

For two such primes with respective α,α′, the mutual interactions are symmetric after removing the old ray terms. Indeed exchanging numerator and denominator by cubic reciprocity and then acting by σ^{-i}τ^{-j} preserves the weight ij. The third-order analogue with just i would have antisymmetric weight. This is a conditional local-to-global reduction only. The norm and primitive choices must still enforce the lower local lifts, old congruences and any requirements on the support of r. No equidistribution of this spin is claimed here.
