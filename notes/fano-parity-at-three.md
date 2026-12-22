# The local parity input at three for the proper four-dimensional factor

Calculation for the non-full rational order, 22 December 2026. This is a criterion for testing potential local fields and scalar twists. It does **not** guarantee a change for every abelian fourfold.

Let $F/\mathbf Q_3$ be a finite extension not containing $\mu_3$, $K=F(\mu_3)$, $\tau$ its involution. Let $A/F$ be the desired four-dimensional abelian variety after a fixed local scalar twist. Over $K$ suppose given the deck action by $\mathbf Z[\zeta_3]$, with $\tau$ conjugating it, $\lambda=\zeta_3-\zeta_3^{-1}$. The corresponding isogeny over $F$ is $\lambda:A\to A^\chi$ for $\chi$ the quadratic character of $K/F$. Write
\[
      d_F=\operatorname{ord}_3
         \frac{\#\,\operatorname{coker}(\lambda:A(F)\to A^\chi(F))}
              {\#\,\ker(\lambda:A(F)\to A^\chi(F))}.
\]
This is the local exponent in the parity computation, with its sign immaterial modulo two. Compare the conventional local index formula in Bhargava, Klagsbrun, Lemke Oliver and Shnidman, [arXiv:1709.09790](https://arxiv.org/abs/1709.09790). We compute it directly using $A(K)$.

Over $K$ take the Néron model of $A$. Let $k_K$ be the residue field and put
\[
          c_K=\#\Phi(k_K),
\]
the number of residue-rational components. If $K/F$ is ramified, let $f=[k_K:\mathbf F_3]$, let $u$ be the unipotent rank of the special fibre, and let $r$ be the dimension of the negative $\tau$-eigenspace on the Lie algebra of its connected unipotent radical. Then
\[
 \boxed{\quad
 d_F\equiv
 \begin{cases}
     \operatorname{ord}_3 c_K, &K/F\text{ unramified},\\
     \operatorname{ord}_3 c_K+ f(r-u/2), &K/F\text{ ramified}
 \end{cases}
                    \pmod 2.\quad}                              \tag{1}
\]
In particular $u$ in the second line is even. When $A$ has good reduction over $K$ the answer is always even. For semistable reduction it is precisely the parity of the component exponent in both cases. The formula uses the special fibre over $K$, including the descent involution in the ramified case.

## 1. Compact linear algebra

Put $\mathcal O=\mathbf Z_3[\zeta_3]$ and let $D$ be the pro-three completion of $A(K)$, a finite type $\mathcal O$-module with semilinear involution. Since two is invertible, the isogeny at issue on pro-three completions is $\lambda:D^+\to D^-$. This suffices for the ratio because $\lambda^2=-3$. For a $\tau$-stable $\mathcal O$-lattice $B$ of finite index in $D$, additivity of the index gives
\[
                  d_F\equiv\dim_{\mathbf F_3}(B/\lambda B)^-
                                    +\operatorname{ord}_3[D:B]\pmod2.
                                                               \tag{2}
\]
Indeed on the lattice the kernel is zero and the cokernel is that negative eigenspace, while on a finite group the ratio is the quotient of the orders of its two eigenspaces; modulo two their exponents add. This also applies with $B$ replaced by the torsion-free quotient, adding the full exponent of three-primary rational torsion. Counting *only* the first-kernel torsion in this last expression would in general be wrong.

Use the formal logarithm on the sufficiently deep $m$-th congruence subgroup to take $B=\mathfrak p_K^m\mathcal L$ with $\mathcal L$ the integral Lie lattice of the Néron model. The congruence quotient above the first kernel has order $|k_K|^{4(m-1)}$. By smooth reduction and connectedness over a finite field (Lang's theorem), one gets
\[
                  \operatorname{ord}_3[D:B]\equiv
           \operatorname{ord}_3 c_K+\operatorname{ord}_3\# A^0_s(k_K)
                                                        \pmod2. \tag{3}
\]
Here $A^0_s$ denotes the connected special fibre. The deck and descent actions extend to the model by its defining property. The toric part has residue-rational order prime to three, and the unipotent part contributes $u[k_K:\mathbf F_3]$. Lang's theorem also justifies using the product of counts in the connected filtration.

## 2. The unramified involution

In the unramified case an anti-invariant unit of the coefficient field $K$ multiplies $B$ bijectively, commutes with the differential of $\lambda$, and exchanges the two eigenspaces. The $\mathcal O$-rank of $B$ is $4[F:\mathbf Q_3]$. Thus the first term of (2) is even.

Let $B_s$ be the abelian quotient of $A^0_s$. Its étale three-adic Tate module is free over $\mathcal O$ because it is $\mathbf Z_3$-torsion-free and $\lambda^2=-3$. The action of the residue Frobenius for $F$ on this module, using descent, is semilinear with coefficient conjugation. Its square $D_0$ is $k_K$-Frobenius, so
$\det_{\mathcal O}(1-D_0)$ is invariant under conjugation, hence in $\mathbf Z_3$. The three-primary residue-rational points are the kernel of $1-D_0$ on the corresponding divisible group, of order the index of $1-D_0$ on this étale lattice. Indeed the residue-rational group is finite, so there is no eigenvalue one. This index has even exponent because the determinant over $\mathbf Z_3$ is a norm of that rational determinant. The unipotent contribution is even as well, since the residue degree doubles. Equations (2)–(3) now give the first line of (1).

## 3. The ramified involution

The extension is tamely ramified quadratic. On the abelian quotient $B_s$ the induced involution is a residue-field automorphism. Its positive and negative parts are complementary up to a power-of-two isogeny, via $1\pm\tau$. Multiplication by $\lambda$ interchanges these parts by isogenies since $\lambda^2=-3$. Consequently the dimension of $B_s$ is even and its residue-rational count is a square. The corresponding positive and negative ranks of the torus are likewise equal, by the same isogenies on its rational character space. Thus $u$ is even. On the special Lie algebra of the abelian and toric quotients the two eigenspaces have equal dimension, because their decompositions by the power-of-two isogenies are separable at three. In particular the total negative Lie dimension is
\[
                           d_-=(4-u)/2+r .
\]

Choose $m$ sufficiently large and even. A basis of $\mathcal L$ over $\mathcal O_K$ consisting of $\tau$ eigenvectors exists by lifting a residue eigenbasis and applying $(1\pm\tau)/2$ to the respective lifts. Choose a uniformizer $\varpi$ of $K$ negated by $\tau$ (e.g. scale $\sqrt{-3}$ by a power of a uniformizer of $F$). The same basis after a scalar in $F$ serves for $B$. In these coordinates $B^+$ has determinant valuation $d_-$ over $K$ relative to the chosen basis of $B$, while $B^-$ has determinant valuation $4-d_-$. This is because each negative coefficient forces a factor $\varpi$ in positive elements, and conversely. We compare the $\mathcal O_F$-linear map $\lambda:B^+\to B^-$. The determinant of $\lambda$ on the full $K$-Lie space has valuation $4 e_F$ for $e_F=\operatorname{ord}_F(3)$, by $\lambda^2=-3$. Hence
\[
   \dim_{\mathbf F_3}(B/\lambda B)^-
             =f\,\frac{4e_F+d_--(4-d_-)}{2}
             = f\{2(e_F-1)+d_-\}.
\]
Here division by two on determinant valuations is ramification index, not a parity operation. Adding the unipotent term $fu$ in (3) gives the second line of (1).

## 4. Consequences and limits

If $K/F$ is ramified, an auxiliary unramified quadratic extension of $F$ keeps the ramified involution but eliminates the Lie contribution to parity in (1). Its component exponent must then be evaluated over the doubled residue field. In the unramified case one can enlarge the residue degree by any odd factor while keeping that case unchanged. In particular if after an odd enlargement the full three-primary component group is rational over $k_K$, its geometric order can be used in (1).

For potentially good $A$ it is insufficient to make a large extension giving good reduction over $K$. Formula (1) shows why this produces no odd term for a fourfold. A use of this place for a parity change must instead exploit multiplicative or additive reduction for a compatible scalar twist. In the ramified case both the component group and the involution on the additive part have to be accounted for. I have not shown such a choice exists uniformly, nor that it is compatible with the pointed lifting data at every initial place.
