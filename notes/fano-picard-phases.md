# Three simultaneous partition phases on a Picard curve

Supplement to paper/picardrestriction.tex, 22 December 2026.

## 1. Hypotheses and conclusion

Suppose the geometric mixed factor can be replaced by a principally polarized Picard Jacobian over the function field of a smooth projective complex curve $B$, as in that section. In particular assume geometric simplicity among Eisenstein-stable factors. Use the ordered coordinates $t_1=x,t_2=y,t_3=0,t_4=1$ and the three **partition** directions in the first kernel
\[
  d_0=(1,1,-1,-1),\quad d_1=(1,-1,1,-1),\quad
  d_2=(1,-1,-1,1).
\]
We require trivial projective residual monodromy, so the four labels can indeed be ordered over $B$, and a diagonal first digit in these three directions modulo scalars. In addition suppose that for any two local monodromies inducing nontrivial first-digit permutation-free ramification as described in §2, their central primitive lines transported to the reference fibre satisfy the following. The generators of two *different* types are orthogonal modulo $\lambda^2$. For two of the *same* type, the lines agree modulo $\lambda^2$. These conditions do not require chosen origins for individual lines.

Then $g(B)\le1$ forces constancy of the polarized Picard Jacobian. The proof permits all three types of ramification to occur, with no prior choice of a common phase.

## 2. The three types

Write
\[
  u^3=x,\qquad v^3=y,\qquad p^3=x-1,\qquad
  q^3=y-1,\qquad w^3=x-y .
\]
By the braid formula picardrestriction:first, the first digit is diagonal precisely when
\[
       [x]=[y-1]=A,\qquad [y]=[x-1]=B_1,\qquad [x-y]=0,
\]
in the function field modulo cubes. Indeed each off-diagonal entry is, up to a unit, the difference between the two winding numbers of the remaining opposite pair of edges.
 Thus
\[
                    P=u/q,\qquad Q=v/p,\qquad w
\]
belong to $\mathbf C(B)$. Let $D$ be the connected cover adjoining $u,v$, and take $p,q$ in its function field.

At a ramification point the valuation vector of $A,B_1$ modulo three has one of the following forms, with $i\ne0$.
* Type 0, $(i,i)$. Both $x,y$ have poles of the same order, and $y/x\to1$.
* Type 1, $(i,0)$. Here $x\to0,\ y\to1$.
* Type 2, $(0,i)$. Here $x\to1,\ y\to0$.

Indeed nonzero residue of $\operatorname{ord} x$ with $x$ a pole implies the same residue for $x-1$, and similarly for $y$. In the pole case divisibility by three of the order of $x-y$ gives equality of orders and cancellation. With neither a pole the stated alternatives follow immediately.

The two small coordinates are $(1/x,(x-y)/x)$, $(x,y-1)$, $(x-1,y)$ respectively. Both have positive orders equal modulo three in each case. After an affine scaling we have two disjoint colliding pairs of finite points, namely $(12)(34),(13)(24),(14)(23)$ respectively. The common perpendicular to the two inner homology summands is the central line, reducing to $d_i$ in type $i$. The projective local monodromy rotates just this line by a primitive cube root. This follows from the disjoint inner pieces in picardrestriction:first. The actual linear operator may differ by a scalar.

## 3. Comparing phases

Write $P_j,Q_j,w_j$ for the indicated limits at type $j$ when nonzero and finite. We claim the common choices
\[
       P_0=Q_0=w_2=1,\qquad Q_1=P_2=w_1=-1                         \tag{1}
\]
are possible simultaneously, omitting the types that do not occur.

For two approaches of a common type, close up the path in the ordered configuration space by a connector inside the corresponding punctured bidisk, as in paper/picardrestriction.tex. The first digit of this loop has zero off-diagonal entries involving the relevant partition direction by the parallelism modulo $\lambda^2$. Consequently the other two opposite-edge ratios have zero winding modulo three. The limits of the indicated two cube roots are the same since the ratios extend to the corner nonvanishing and local roots there are separate.

For different types 0 and 1 the entry $(0,1)$ measures winding of $(t_2-t_3)/(t_1-t_4)=Q^3$. We give a reference connector whose transported central lines are orthogonal modulo $\lambda^2$. Realize the first corner by two small pairs of real points in order $1,2,3,4$. Exchange the middle labels 2 and 3 by **three** half twists inside the disk on their common diameter. The unlabeled endpoint is unchanged and now describes the second corner. One can take the points within each pair arbitrarily close, and connect within both corner bidisks to the desired approaches. Sending $t_3,t_4$ to $0,1$ by affine changes does not affect the ratios or the projective homology transport. The extra ambiguity from lifting to the cyclic cover is scalar.

On the unnormalized family the operator for this exchange may be taken self-adjoint. Indeed its square is the cube of a full twist of the two middle points, acting trivially on homology by the local calculation above. The lift may be chosen with trivial effect on the exterior of the exchange disk. The operator is unitary, so the involution is self-adjoint. Thus the pairing of a central generator with its transform is in $\mathbf Z_3$. It is zero modulo $\lambda$ because its residual directions are $d_0,d_1$, so it is zero modulo $\lambda^2$. The connector changes the argument of $Q^3$ by three half turns, with denominator fixed. Taking limits gives the change $Q_1=-Q_0$.
 For an arbitrary connector coming from the two paths on $B$ the same holds. Its discrepancy from this reference is a pure loop with zero $(0,1)$ entry in the first digit, since both transported pairings vanish modulo $\lambda^2$. This is exactly zero winding modulo three for $Q^3$. The order of the two paths and the sign convention on the first digit are immaterial to this vanishing.

The same argument after relabeling gives $P_2=-P_0$ and $w_1=-w_2$. The relevant opposite-edge ratios may be inverted or negated without changing that conclusion. The three initial choices of roots can be adjusted independently. This proves (1).

## 4. The common elliptic character

Consider the four maps from $D$ to the Fermat cubic $U^3+V^3=1$ given in order by
\[
    (u,-p),\qquad(v,-q),\qquad(w/u,v/u),\qquad(w/p,q/p).
\]
Use the regular differential $dU/V^2$. The four pullbacks are
\[
 \begin{split}
 \omega_1&=du/p^2=dp/u^2,\qquad
 \omega_2=dv/q^2=dq/v^2,\\
 \omega_3&=(u\,dw-w\,du)/v^2=(v\,du-u\,dv)/w^2,\\
 \omega_4&=(p\,dw-w\,dp)/q^2=(q\,dp-p\,dq)/w^2.
 \end{split}
\]
Under the deck transformation multiplying $u,q$ by $\zeta^a$ and $v,p$ by $\zeta^b$, all four pullbacks transform by $\zeta^{a+b}$. Hence they descend to holomorphic differentials on the cover corresponding to $A+B_1$. This cover has degree three whenever there is any ramification, and is ramified at exactly the original $r$ branch points, by §2. The remaining map from $D$ to this cover is unramified, since the inertia direction at each branch point is nonzero under addition.

The differential
\[
                      -\omega_1+\omega_2+\omega_3-\omega_4          \tag{2}
\]
has a zero of order at least three above each branch point. To see the precise orders, if the downstairs small coordinates have orders $a,b$, their pullbacks have orders $3a,3b$ and write $m=\min(a,b)$. Each quantity that is a local cube root of a nonvanishing unit in the two small coordinates differs from its limiting value by order at least $3m$. A differentiated error has order at least $3m-1$.

* At type 0 put $s=1/x$ and $t=(x-y)/x$. Write $\omega_1=-(u/p)^2d(1/u)$, and similarly $\omega_2$. Both have order $a-1$. Their leading ratio $\omega_1/\omega_2$ is $P_0/Q_0$, because $u/v,\ p/q$ are cube roots tending to roots of unity and $P/Q=up/(vq)$. The first-coordinate ratio of the last two maps is $p/u$, and their second coordinates are units. Both differentials have order $b-1$ with leading ratio $\omega_3/\omega_4=P_0Q_0$. Both ratios just computed are one.
* At type 1 use the two first formulas for $\omega_1,\omega_3$ and the last formulas for $\omega_2,\omega_4$. One has $\omega_3/\omega_1\to-w_1/Q_1^2=1$ and $\omega_4/\omega_2\to Q_1^2/w_1^2=1$. The respective orders are $a-1,b-1$.
* At type 2 use the last formulas for $\omega_1,\omega_4$ and $\omega_3$ and the first one for $\omega_2$. Then $\omega_4/\omega_1\to-P_2^2/w_2^2=-1$ and $\omega_3/\omega_2\to P_2/w_2^2=-1$. The respective orders are $a-1,b-1$.

In each ratio the error has order at least $3m$ by the unit observation. This includes terms from differentiating a unit times a vanishing coordinate, since the coordinate itself has order one more than its differential. Thus each of the paired differences in (2) has the asserted vanishing. If $g(B)\le1$ and $r>0$, then $3r>3(2g(B)-2)+2r$, the canonical degree on the common-character cover. Consequently (2) vanishes identically.

## 5. The translation contradiction

If the Kummer span has rank two, the connected total cover $D$ admits the deck transformation $(a,b)=(1,-1)$. The automorphism
\[
                    (U,V)\longmapsto(\zeta U,\zeta^{-1} V)
\]
of the Fermat cubic is translation by a nonzero point $T$ of order three. Indeed it is nonidentity, has cube one and leaves the regular differential fixed. On the four maps this deck transformation acts by translation by
\[
                         T,\quad -T,\quad -T,\quad T
\]
respectively. But vanishing of (2) on $D$ implies that the corresponding signed sum of maps into the elliptic group is constant in characteristic zero. The deck transformation translates this sum by $-4T\ne0$, a contradiction.

If the Kummer span has rank at most one and there is ramification, only one type can occur. Relabel the finite points so this is type 0. The first-digit condition is unchanged up to permuting the three directions, and after normalizing $t_3,t_4$ the two classes satisfy $A=B_1$ by rank one. The paired argument of paper/picardrestriction.tex now applies: the difference $\omega_3-\omega_4$ alone vanishes to order at least three at every branch point and is therefore zero. By matching its two elliptic maps at one ramification point after multiplying their two coordinates by cube roots, the adjusted pullbacks agree by their leading coefficients. The two maps then agree everywhere by the group law. Their first-coordinate cubes cannot agree. This is impossible.

When $r=0$, the cover $D$ has genus at most one and all six differences are cubes there. The unramified argument in paper/picardrestriction.tex applies directly. This completes the curve proof.

## 6. A lattice interface for deep exchanged axes

Here is one setting supplying exactly the hypotheses above. Assume the exchanged nonsplit case of paper/deepexchange.tex with common axis degree $m_*=3^d c$ and $d\ge3$. Suppose the geometric marking of the two individual axes permits common scalar units and individual cube roots, and that after scalar removal its action on the *entire* first kernel lands in the rotation/permutation three-group of that section. This last requirement is extra. Suppose further that $c$ has even valuation at every inert prime, so $c\equiv1\bmod3$. In particular this includes $m_*=27$. Write $K$ for the integral lattice of $W$.

At every prime away from three, the homogeneous lattice is split into axes since the two projectors have denominator $\lambda$. Principalize separately on their discriminant modules, taking a whole side at split primes and the middle power at inert primes, and transport via the anti-isometry of discriminants to $K$. These choices are invariant under the allowed scalar action. At the prime three put $E_i=w_i/\lambda^d$ for the two primitive axis generators, and $C'=\mathcal O E_1+\mathcal O E_2$, a self-dual lattice with orthogonal norms $c$. The actual lattice $L$ in $C$ lies in $\lambda^{d-1} C'$. Use the discriminant anti-isometry
\[
                    I:L^\#/L\longrightarrow K^\#/K
\]
to obtain a principal lattice $K'$ as the inverse image of $I(C'/L)$. Altogether these give a principal isogeny model, since the finite-index enlargement is a monodromy-invariant maximal isotropic group in the polarization kernel. Indeed the corresponding finite subgroup scheme over the function field of the curve is rational by monodromy, and the quotient polarization is principal.

Choose a unit line $\mathcal O e_0\subset K$ at three and lifts $z_i\in K^\#$ orthogonal to it, representing $I(E_i/\lambda^{d-1})$. Put $f_i=\lambda^{d-1}z_i$. These vectors are in $K'$ and
\[
   H(f_i,f_j)\equiv-c\,\delta_{ij}\pmod{\lambda^{2d-2}}.
\]
Hence $e_0,f_1,f_2$ form a basis of $K'$, all of residual norm $-1$. The perpendicular part of $K$ to $e_0$ lies in $\lambda^{d-1}(\mathcal O f_1+\mathcal O f_2)$ by pairing with the $z_i$. A monodromy element $R$ acting by $\alpha_i\in\mu_3$ on each homogeneous axis has
\[
                       R f_i-\alpha_i f_i\in\lambda^{d-1}K.
\]
This proves the diagonal first-digit assertion including the $e_0$ entries by unitarity. The remaining diagonal sign on $e_0$ is positive by the three-group requirement. It suffices for this step to assume that positive sign on the one-dimensional quotient, rather than the whole three-group hypothesis.

At a branch point in §2, $R$ acts on $W$ by two cube roots with multiplicities two and one, with central line the simple eigenspace. Indeed the local Picard family, up to scalar, has exactly this form by the disjoint collisions above and residual triviality. If $\alpha_1=\alpha_2$, then both $f_i$ must lie on the double side modulo $\lambda$, by the displayed congruence and $d-1\ge2$. The primitive eigenline of the simple eigenvalue in the ambient fivefold splits off unimodularly at three: the projector has denominator at most $\lambda$ since the two eigenvalues differ by a uniformizer, and the norm has even valuation. Thus its primitive generator is in $K$ with unit norm and is parallel to $e_0$ modulo $\lambda^{d-1}$ in $K'$.

If the two $\alpha_i$ are distinct they both occur on $W$, again by the congruence. Suppose $\alpha_i$ is the simple eigenvalue there. In the full ambient unimodular lattice choose a vector pairing to one with $w_i$ and apply $\lambda$ times the projector onto this eigenvalue in the fivefold. This gives an integral vector $u_0$ in the eigenplane with $H(w_i,u_0)=\lambda$ (Hermitian form linear in the second slot). Hence
\[
                       v_*=(m_*/\lambda)u_0-w_i
\]
is in $K$, on the central eigenline. The gluing congruence applied to $u_0=(\lambda/m_*)(w_i+v_*)$ gives
\[
                       v_*/\lambda^d\equiv f_i
                              \pmod{\lambda^{d-1}K}.
\]
Indeed $(\lambda^{d+1}/m_*)$ is a unit times $1/\lambda^{d-1}$, and all lifts differ by $K$. This proves that every transported center is parallel to its assigned basis direction modulo $\lambda^2$. Distinct basis directions are orthogonal to the same precision. Sections 1–5 apply.

This calculation does not include the case of a nontrivial residual sign on the unit line. Nor does it give a principal model when an inert prime occurs to odd exponent and the two different phases must be retained.
