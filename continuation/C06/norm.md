# C06 AL. A norm identity in the equal-label case and the first degrees of a section

Assume $u=U=[-9]$, $d=-2$, and everywhere local solubility over $\mathbf Q$ as in [AJ](dependent.md). Normalize $A=A_1$ to have norm one. This is possible because if $A\bar A=t^3$ then $t=N(A/t)$, so $A/(A/t)^3$ has norm one. Rescale the other coordinates compatibly and use $K=\mathbf Q(\zeta)$ with $L=K(r)$, $r^3=3$. The equation over $K$ is
$$
 -9x^3+A y^3+A^{-1}z^3+6xyz+T^3/9=0.                 \tag{AL1}
$$
A $K$-point suffices for a rational point by the usual quadratic descent on a cubic.

## 1. Norm condition

In fact $A=N_{L/K}b$ for some $b\in L^\times$. To see this, at each prime of $K$ not over three where $A$ has valuation a multiple of three, the norm condition holds by unramifiedness. All other such primes lie over split rational primes, since the class of $A$ is anti-invariant. At a prime of this second type, write $a=v(A)\not\equiv0\bmod3$. If $3$ is not a cube locally then the two terms in $x,T$ have combined valuation $3\min(v(x),v(T))$ since $81$ is also a noncube. The other two pure monomials have valuations $a+3v(y),-a+3v(z)$ in the other two congruence classes. The mixed term has valuation at least the average of the valuations of the three pure monomials in $x,y,z$, and strictly larger than the smallest finite pure valuation. Thus cancellation is impossible. This proves the norm assertion everywhere except possibly at the unique place above three. Reciprocity at this last place and the norm criterion for the cyclic algebra give the assertion.

One possible strategy would be to supply a rational section of (AL1) for
$$
           A=S=N_{L/K}(b),\qquad b=B_0+rB_1+r^2B_2
$$
with three indeterminates. It suffices to specialize in a dense set of representations of any given $A$, available by multiplying $b$ by $\sigma t/t$, where $\sigma r=\zeta r$. Over a splitting field the latter map onto the norm-one torus is surjective and the rational points in the source are dense already over $K$. Below we rule out a particular low-degree form of such a section. This limitation concerns a proposed universal construction only.

## 2. Polynomial sections

There are no nonzero quadruples $x,T,y,z$ over $K[B_0,B_1,B_2]$ solving (AL1), homogeneous of degrees $n+1,n+1,n,n+2$ respectively for $0\le n\le 2$. Zero individual polynomials are allowed.

Indeed $S$ is irreducible, by transitivity on the three linear factors $b_i=\sigma^i b$. The $b_i$ are independent variables after extension to $L$. Multiplication by $S$ and reduction modulo $S$ gives $z=S k$ with $\deg k=n-1$. Then
$$
 N(T-3rx)=-9S(y^3+S k^3+6xyk).                        \tag{AL2}
$$
If $k=0$ and $y\ne0$, then $T-3rx$ must equal a constant times $b_i y$. In fact each irreducible factor of $y$ stays irreducible over $L$ by degree. If $y=0$ and $k\ne0$ the same argument gives a constant times $b_i b_j k$, allowing $i=j$. Neither is possible since the coefficient of $r^2$ in $T-3rx$ is zero, whereas the three conjugate monomials in the $b_i$ are independent. Vanishing of both $y,k$ gives the zero quadruple.

In the remaining case, replacing $b$ by a conjugate if necessary, write $T-3rx=b c$ and let $z_i=\zeta^i\sigma^i c$. The two equations from the $r^2$ coefficient and (AL2) become
$$
 \sum b_i z_i=0,\qquad
 z_0 z_1 z_2+9 y^3+9 b_0 b_1 b_2 k^3-\frac6r
                \Big(\sum\zeta^i b_i z_i\Big)y k=0 .          \tag{AL3}
$$
On each coordinate axis $y=0$, so $n=2$ is necessary. In that case $y=\sum_i a_i b_{i+1}b_{i+2}$ with conjugate nonzero $a_i$. Put $P=\prod a_i$, $b_i=a_i X_i$, $z_i=P Z_i/a_i$, $Y=\sum X_i X_{i+1}$, $\delta=9P$ and $J=\zeta-\zeta^2$. Thus $y=P Y$. Set $t=(6J/r) k$. The second equation in (AL3) is
$$
 Z_0 Z_1 Z_2+\delta Y^3-\frac3{8J\delta} X_0 X_1 X_2 t^3
            -J^{-1}\Big(\sum\zeta^i X_i Z_i\Big)Y t=0.       \tag{AL4}
$$
Write $Z_i=u_{i+1} X_{i+2}-u_{i+2} X_{i+1}$ with linear forms $u_i$ by the syzygies of the independent variables. One can average the three conjugate expressions to ensure $\sigma u_i=\zeta^{-1}u_{i+1}$, since $\sigma Z_i=\zeta^{-1}Z_{i+1}$. On $X_i=0$ the restricted $u_i$ divides $\delta Y^3$ and is nonzero, by (AL4). Thus it is a multiple of $X_{i+1}$ or $X_{i+2}$ there, with consistent orientation by conjugacy. By reversing the generator and replacing $\zeta$ by its inverse we may assume the former. Then
$$
 Z_i=D_i X_{i+1}X_{i+2}+h_{i+1}X_{i+2}^2-h_{i+2}X_i X_{i+1},
 \quad \sigma h_i=\zeta^{-1}h_{i+1},\quad \sum D_i=0 .
$$
Here the $h_i$ are nonzero. Put $d'=\delta/(h_0 h_1 h_2)\in K$ and write $t=\sum t_i X_i$. The equations on $X_i=0$ are
$$
 \zeta^i t_{i+1}=h_iD_i,\qquad
 \zeta^i t_{i+2}=h_i h_{i+1}-\delta/h_i,
 \qquad D_{i+1}=\zeta(h_i-d' h_{i+2}).
$$
In particular $(1-d')\sum h_i=0$.

In (AL4) compare $X_i^4 X_{i+1}X_{i+2}$. With $a=h_i$, $b'=h_{i+1}$ and $c'=h_{i+2}$ the equation is
$$
 (c')^2 b'-\frac{3t_i^3}{8J\delta}-
 J^{-1}\zeta^i(\zeta-1)c't_i=0,\qquad
 t_i=\zeta^{2-i} c'(b'-d'a).
$$
Consequently $v_i=h_{i+1}/(d'h_i)$ satisfies
$$
 (v_i-1)^3+\frac{8J\zeta^2}{3}v_i(v_i+\zeta^2)
       =(v_i+1)(v_i-J)(v_i+1/J)=0 .
$$
All roots belong to $K$, so the three conjugates $v_i$ coincide. Hence $h_i=h_0\rho^i$ with $\rho^3=1$ and $d'=\rho/v_0$. The case $\rho=1$ requires $d'=1$, which would give the nonroot $v_0=1$. Divide the identity by $h_0^3$, equivalently normalizing $h_0=1$ and $\delta=d'$. The remaining six possibilities already fail modulo seven, at $\zeta=2$. The table gives $(\rho,d')$ and the values of (AL4) at $(1,1,1)$ and $(1,1,2)$ in that order. All denominators are units in this reduction.

| $\rho$ | $d'$ | First | Second |
|---|---|---|---|
| 2 | 4 | 4 | 0 |
| 2 | 5 | 2 | 6 |
| 2 | 6 | 0 | 3 |
| 4 | 1 | 6 | 0 |
| 4 | 3 | 1 | 6 |
| 4 | 5 | 1 | 0 |

This proves the stated nonexistence. The argument leaves higher degrees, other forms of rational section, and direct constructions for individual arithmetic inputs open.


## 3. A full obstruction to the universal section

There is a stronger conclusion, superseding the degree bound in §2. Over
$$
 K(B_0,B_1,B_2),\qquad A=N_{L/K}(B_0+rB_1+r^2B_2),
$$
the surface (AL1) has **index three**. This rules out all rational formulas in a generic norm representation, even after a further extension of degree prime to three. The proof uses only divisor classes and Euler characteristics, and has no finiteness assumptions.

Put $k=K(A)$ with $A$ transcendental, $l=k(r)$, and write $X$ for (AL1) over $k$. Its index is three. In fact at $A=0$ any finite extension of degree prime to three has at least one place with both ramification index and residue degree prime to three. The valuation of $A$ there is prime to three and the residue of $3$ remains a noncube. The valuation argument of §1 applies. A rational line section of $X$ gives degree three.

Also
$$
               \operatorname{Pic}(X_{\bar k})^{G_k}=\mathbf Z H,
                                                               \tag{AL5}
$$
where $H$ is a hyperplane section. Indeed the Galois action on lines in cyclicbridge:lineaction has $d_0=U$, $d_1=w$, $d_2=-w$ for independent characters $U=[-9],w=[A]$ over $k$. At the three indices the translations in the two trits are
$$
             (w,-U),\qquad (U+w,-w),\qquad (w-U,w).
$$
Thus each set of nine lines at one index is a single orbit. Each orbit sums to $3H$ by the three flex tangents. The geometric Picard group of a smooth cubic surface is torsion-free and spanned by the lines, as is also seen by blowing down six skew lines. Averaging proves (AL5) over $\mathbf Q$ and $H$ is primitive by intersection with one line. Smoothness here follows directly from the Hesse condition $d^3\ne U$ and the nonzero coefficient of $T^3$.

The element $A$ remains a nonnorm from $l(X)$ to $k(X)$. Otherwise $A=N(f)$ gives $\operatorname{div} f=(\sigma-1) D$ for some divisor on $X_l$, by the permutation basis of divisors. The geometric class of $D$ is fixed by $G_k$ and therefore equals $nH$ by (AL5). The equivalence to $nH$ already holds over $l$, by Hilbert 90 applied to a function giving the geometric equivalence. Hence $f=c\,\sigma(g)/g$ for some $g\in l(X)^\times,c\in l^\times$. But $A=N(c)$ is impossible by its valuation one at $A=0$.

Let $Y$ be the twisted projective plane obtained by descent from $\mathbf P_l^2$ with $\sigma$ on coefficients and the linear substitution on coordinates
$$
              (V_0,V_1,V_2)\longmapsto(V_1,V_2,A V_0).
$$
The cube is scalar $A$, giving projective descent. On the open torus the three functions
$$
              V_1/V_0,\quad V_2/V_1,\quad A V_0/V_2
$$
are cycled and multiply to $A$. This identifies the open with $N_{l/k} b=A$. Its function field over $k$ is precisely the generic norm parameter field over $K$ of this section, by eliminating the indeterminate $A$.

Let $\Gamma\subset X\times Y$ be any integral surface dominant over $Y$, with degree $m$ over $Y$, and put $d$ equal to its degree over $X$ or zero if nondominant there. Then $3\mid d$. Indeed at the generic point of $\Gamma$ the open of $Y$ supplies a norm representation of $A$. If $d$ is prime to three, taking the norm back to $l(X)$ gives a representation of $A^d$ as a norm down to $k(X)$. This contradicts the preceding paragraph.

For every coherent sheaf $\mathcal G$ on $X$,
$$
            \chi(X,\mathcal G)\equiv\operatorname{rk}\mathcal G
                     \pmod3 .                               \tag{AL6}
$$
Here is an elementary verification. For $\mathcal O_X(n)$ the hypersurface exact sequence gives $1+3n(n+1)/2$. For a finite-support sheaf the assertion follows from the index. Each integral curve $C\subset X$ is Cartier with divisor class a multiple of $H$ over $k$ by (AL5) and Hilbert 90. Thus $\chi(\mathcal O_C(n))$ vanishes modulo three by subtraction. Dévissage gives the congruence for all sheaves of dimension at most one, by filtering generically on each curve into rank-one factors and neglecting finite support. Finally take as many independent sections of a high twist as the rank and apply the torsion case to the cokernel. This proves (AL6). Apply (AL6) to the alternating higher direct images of $\mathcal O_\Gamma$ under projection to $X$. Their alternating rank is $d$, so
$$
                         \chi(\Gamma,\mathcal O_\Gamma)\equiv0\pmod3.
$$

Write $\chi_i$ for the Euler characteristic on $\Gamma_l$ of the pullback of $\mathcal O_{\mathbf P_l^2}(i)$. For $i=1,2$ each cohomology group carries a $\sigma$-semilinear map whose cube is scalar $A^i$ or $A^{-i}$, according to pullback convention. This follows by pulling back the indicated linear substitution, with trivial cubed action on the underlying projective scheme. Taking its determinant shows that $A^{\pm i e}$ is a norm from $l$ for each cohomology dimension $e$, so $3\mid e$. Thus $3\mid\chi_i$ for these two $i$, and for $i=0$ by the preceding paragraph and base change. Finally
$$
                          m=\chi_2-2\chi_1+\chi_0.
$$
For instance take two general lines intersecting at a point of the finite flat locus of degree $m$ and use the Koszul resolution of the fiber, twisted by two. Consequently $3\mid m$. The closures of closed points over $k(Y)$ give such correspondences, proving the index assertion.

This obstruction is geometric over a function field. It implies no failure of rational solubility for any individual everywhere locally soluble surface over $\mathbf Q$. A construction using additional arithmetic input, such as prime choices depending on $A$, is outside its scope.


## 4. Extension to towers

The proof of §3 shows a more general invariance. Start with any infinite field of characteristic zero and a smooth cubic surface $X$ of index three whose invariant geometric Picard group is generated by $H$. On adjoining the function field of **any** cubic cyclic norm equation $N_{l/k}b=a\ne0$, the index remains three. If $a$ is a nonnorm use the proof from (AL5) onward, with $A$ there replaced by $a$. If it is a norm the torus is rational by Hilbert 90, since $t\mapsto\sigma(t)/t$ descends birationally from $\mathbf P(l)$, and purely transcendental extension preserves the index by specialization. The same rational case applies to a split cubic algebra.

In particular in §3 one may start with $k=K(A)$, or its first norm field, then iterate any finite sequence of the following operations without ever obtaining a prime-to-three point on $X$.

* Take a finite field extension of degree prime to three.
* Adjoin variables, a conic function field, or more generally the function field of any geometrically integral variety with dense closed points of degrees prime to three.
* Adjoin the function field of a cyclic cubic norm equation with nonzero right side over the current field.

Indeed the second step preserves the index by spreading out any putative prime-to-three point to a finite flat family over a nonempty open and specializing. The first step uses the tower law. All regular extensions leave the action on geometric lines unchanged. Finite prime-to-three extensions also leave that action unchanged here because it factors through a group of order nine. Hence (AL5) holds at each step. The third step then follows by the argument above.

This also explains a limitation of treating the equal-label case by repeatedly solving Hilbert-symbol conditions generically. Their arithmetic solvability can matter over number fields, but a finite tower of generic cyclic norm representations alone cannot produce the desired point.
