# An origin-free Hasse norm expression on the common Hesse curve

This supplements [tritangent.md](tritangent.md) §6, using the balanced matrices studied with C22 and C29. Use the variables and signs of [C22/gale.md](../C22/gale.md), including $\sigma$ increasing $i$ and decreasing $c$, and $\tau$ increasing $j$. Thus the three index characters are $\beta,-\alpha,-\beta$. The sign of $\Psi$ is chosen by the ratio in tritangent.md (2). We assume the local hypotheses of that note. In particular all references to local full norms are for the line extension $L/K$. Write
$$
        h=h_{\alpha,\beta},\qquad
        \ell_v(x)=\operatorname{inv}_v([x]\cup\alpha_v)
$$
as in [norm.md](norm.md) §4. In sums at $\beta_v=0$ the index-zero embedding of $F=K_\beta$ is arbitrary but fixed.

## 1. Normalizations

Write
$$
 \prod_i(a_i-b_j)=G w_j^3,\qquad
 \prod_j(a_i-b_j)=H v_i^3,\qquad
 \prod_j(b_j-r_c)=H' z_c^3 .
$$
All three normalizations follow from tritangent.md (6) and the two mixed bracket identities by the same descent. The numbers $G,H,H'$ are rational and the cube factors can be taken in the respective real cyclic fields. Define
$$
 A_{ij}=\frac{a_i-b_j}{v_i w_j},\qquad
 B_{jc}=\frac{b_j-r_c}{w_j z_c},\qquad
 D_{ic}=\frac{a_i-r_c}{v_i z_c}.
$$
The product across every row or column of $A$, respectively $B,D$, is one common number $M$, respectively $M',m$. For instance $\prod_c(a_i-r_c)=H v_i^3/(1+q)$ and $\prod_i(a_i-r_c)=-H'z_c^3/q$. Similarly $\prod_c(b_j-r_c)=-qG w_j^3/(1+q)$. Equality of the rational row and column products follows by cubing. In particular
$$
         m=\frac{H}{(1+q)N_F z},\quad
         M'=\frac{-qG}{(1+q)N_F z},\quad
         \theta=\frac{H}{qG},\qquad m=-\theta M'.               \tag{1}
$$
The geometric signed bracket identification of C22 gives $[\theta]=\pm(\rho+\psi)$, so $\theta$ is a local full norm at every place by the old comparison hypotheses. One can instead just assume this local condition below.

Here is a convenient elementary form of the factorization observed by C22. Any matrix $B_{jc}$ as above with equal products factors as
$$
               B_{jc}=U_{j+c}V_{j-c}.
$$
Indeed with diagonal products $d_s^+=\prod_{j+c=s}B_{jc}$, $d_t^-=\prod_{j-c=t}B_{jc}$ one has $d_s^+d_t^-=M' B_{jc}^3$. Thus all ratios within each family of diagonal products are real cubes in the compositum. The real cube roots are unique, and choosing $U_s/U_0$ and $V_t/V_0$ accordingly, with $U_0 V_0=B_{00}$, gives a factorization. To choose it equivariantly, the ratios in each family give a projective point stable with the indicated cyclic coordinate shifts. Hilbert 90 removes the projective factors, and then the remaining common scalar in the matrix equality is rational. Thus $U$ has shift $-\alpha-\beta$, $V$ has shift $\beta-\alpha$. In particular $M'=(\prod U_i)(\prod V_i)$. The mixed difference $d_\sigma d_\tau [B_{00}]$, $d_\sigma=\sigma-1$ and likewise for $\tau$, is
$$
                       -[\prod U_i]+[\prod V_i]=\pm b .
$$
With $[\theta]$ a local full norm, $m$ and $M'$ are also local full norms. Indeed $M'$ is automatically one wherever either $\alpha$ or $\beta$ vanishes, by its row and column expressions. At places with both nonzero and proportional, one of the factors $\prod U_i,\prod V_i$ is a norm from the local cyclic line field. The other is also a norm by the mixed difference and the local proportionality of $b$. Thus the individual factors are local full norms everywhere. The same proof applies to $A$.

For $D$ the factorization has the more special form
$$
                   D_{ic}=t_{i+c} W_{i-c}
$$
with the $t_d$ rational and $W$ of shift $-\beta$. Put
$$
                          c_*=\frac{t_1}{t_2},
         \qquad R=\prod W_i,\qquad D_*=\prod t_i .
$$
The bracket ratio of tritangent.md (2) is the cross ratio $D_{00}D_{11}/(D_{10}D_{01})$. Consequently
$$
                  m=D_* R,\qquad [\Psi]=[D_*]-[R],
              \qquad [R]=[\Psi]-[m].                            \tag{2}
$$
In particular $R$ and $D_*$ are local full norms. The ratio $c_*$ is the real cube root of the ratio of the two tritangent orbit constants at $d=1,2$. These formulas hold without a smoothness assumption on the Hesse cubic.

## 2. Removing the unit origin from the test

For $Q_X$ of tritangent.md (7) one has
$$
       Q_X=\theta N_F(x_0v_0),\qquad
       \boxed{\quad h(Q_X)=h(\Psi)-h(M')
                         -\sum_{\beta_v=0}\ell_v(c_*).\quad}   \tag{3}
$$
Here $x_i$ are the equivariant readings on the first grid as in that note. The first identity follows from $G N_Ew=H N_F v$ and $N_F x=q N_E y$.

To prove the boxed equality, take a place with $\beta_v=0$. The row identity of C22/gale.md §6 on the equivariant origin gives
$$
       \ell_v(x_i v_i)+\ell_v(D_{i0})+\ell_v(z_0 K_0)=0
$$
where $K_0$ is the degree-two reading at the root $r_0$. Thus the weighted term for $N_F(x_0 v_0)$ is
$$
      \ell_v(x_1v_1/(x_2v_2))
                =-\ell_v(c_*)-\ell_v(W_1/W_2).
$$
Since $\sigma W_i=W_{i-1}$, the last term is $+\ell_v(\sigma W_0/\sigma^2 W_0)$, the weighted term for $R$. Formula (3) of norm.md now gives the boxed identity using (1), (2). This is intrinsic even if $c_*$ is not itself a global norm, since it is rational. In particular the final known sum can equivalently be written with reversed sign over the remaining places by reciprocity.

The $h(M')$ term has a simpler split-place description
$$
       h(M')=-\sum_{\beta_v=-\alpha_v}\ell_v(U_1/U_2)
               +\sum_{\beta_v=\alpha_v}\ell_v(V_1/V_2).          \tag{4}
$$
This uses bilinearity of $h_{\alpha,\beta}$ in its character indices and the two factorizations as cyclic norms. The generator increasing the component index in each case is used for the respective local embeddings.

These formulas replace the torus-origin problem by the Kummer values of three explicit triples and their common Hesse geometry. Formula (3) still contains an intrinsic $h(\Psi)$ term. Comparing it to C29/four.md via norm.md gives an identity with the local correction, not a proof that the global test vanishes.
