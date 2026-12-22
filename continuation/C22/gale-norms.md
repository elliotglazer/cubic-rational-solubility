# Normalizing the three Gale matrices

The notation follows C22/gale.md and C14/tritangent.md. The assumptions on the Galois image and signed action are essential to the following identities. In particular all unnormalized Gale parameters and plane readings may be taken in the abelian line extension over $\mathbf Q$ before adjoining $\zeta$. Put $F=F_\beta,\ E=F_\alpha,\ L=EF$, with $\sigma$ increasing $i$ and decreasing $c$, $\tau$ increasing $j$.

## 1. One bracket for the ratio of the two norm corrections

The mixed differences of the two matrices $a_i-b_j$ and $b_j-r_c$ in C22/gale.md §5 are ground-field cube classes. The Hilbert 90 argument of C14/tritangent.md §6 in both directions gives
$$
 \prod_j(a_i-b_j)=H v_i^3,\quad
 \prod_i(a_i-b_j)=G w_j^3,\quad
 \prod_j(b_j-r_c)=H' z_c^3.
$$
Here $H,G,H'$ are rational numbers, $v_i,w_j,z_c$ the respective equivariant families in $F,E,F$. For instance the $\sigma$-ratio of the first product is a cube over the splitting field since $(\tau-1)^2=1+\tau+\tau^2$ on cube classes. The cube root descends uniquely to $F$, since a nontrivial pure cubic extension of a real number field cannot lie in an abelian extension over that field. Its norm is one. Cyclic Hilbert 90 now gives the formula. Every assertion holds also for the negative sign of a product, absorbed in the cube. Fix the signs as displayed above.

In the notation of C14/tritangent.md put
$$
 Q_X=N_E(y_0 w_0),\qquad Q'_X=N_F(x_0 v_0).
$$
Then as rational numbers
$$
                         Q_X/Q'_X=H/(qG).                     \tag{10}
$$
Indeed $G N_E w_0=H N_F v_0$ by taking the full product, and $N_F x_0=q N_E y_0$ by the equation of the cubic.

This correction has a single skew bracket formula. Let
$$
 R=\frac{[L_{21},C_{01}][L_{12},C_{02}]}
         {[L_{21},C_{02}][L_{12},C_{01}]},\quad
 L_{ij}=\ell_{12}(-i-j,j-i),\quad C_{ca}=\ell_{31}(c,a).
$$
The bracket uses any line frames, which cancel. Set $A_i=a_i-r_0,\ B_j=b_j-r_0,\ C_{ij}^*=a_i-b_j$. Restricting $X_i,Y_{-i}$ to the line with permutation $\pi(h)=-h-a$, as in C22/gale.md §3, gives
$$
 [L_{i,-i},C_{0a}]
   \sim \frac{A_{i-a} C_{i+a,-i+a}^*}{B_{-i}B_{-i+a}},
                         \qquad a=1,2 .
$$
The omitted factors are row or column frame factors and signs. Indeed $\pi^{-1}(-i)=i-a$, leaving $i+a$ as the third coordinate in the remaining linear equation. The quotient is therefore, up to sign,
$$
 R=\frac{A_1A_2 B_0^2 C^*_{02}C^*_{01}}{A_0^2 B_1B_2 C^*_{10}C^*_{20}}
  =-\frac{H}{qG}\left(\frac{B_0 v_0}{A_0 w_0}\right)^3.        \tag{11}
$$
Here $A(r_0)/B(r_0)=-1/q$. The identity holds without assuming distinctness inside a family.

The two line differences have middle and top-$g$ coordinates $(1,-1)$ and $(1,1)$, respectively, and zero top-$f$ coordinate. Indeed $L_{21}-L_{12}$ is $e_2$ modulo the bottom, and $C_{01}-C_{02}$ is $-e_1$ there. The cross brackets are all between skew lines. After subtracting the scalar first digit on the line group, the bottom vector inputs contribute zero, and the normalized digit pairing is symmetric. Thus (11) reads the middle diagonal minus the top-$g$ diagonal, namely $\rho+\psi$ in the convention where the $\psi$-bracket of C14/tritangent.md (2) reads $+\psi$. For the opposite uniform bracket sign the two formulas reverse together. This assertion initially holds on the line field with $\zeta$ adjoined. It descends to cube classes over $\mathbf Q$ when the signed characters $\rho,\psi$ use rational representatives, by injectivity on rational cube classes into the abelian extension. In particular this comparison has no ambiguity from adding $\alpha$ or $\beta$.

## 2. A factorization for all three matrices

Put
$$
 A_{ij}=\frac{a_i-b_j}{v_iw_j},\qquad
 B_{jc}=\frac{b_j-r_c}{w_j z_c},\qquad
 D_{ic}=\frac{a_i-r_c}{v_i z_c}.
$$
Each matrix has one and the same product for every row and column. The common product for each matrix, respectively, is
$$
 M_A=\frac H{N_E w_0}=\frac G{N_F v_0},\qquad
 M_B=\frac{H'}{N_E w_0}=\frac{-qG}{(1+q)N_F z_0},\qquad
 M_D=\frac{H}{(1+q)N_F z_0}=-\frac{H'}{q N_F v_0}.
                                                               \tag{12}
$$
A sign needs tracking here. From $B(r)+qA(r)=(1+q)\prod_c(r_c-r)$ with $B(r)=\prod_j(b_j-r)$, evaluation at $r=b_j$ gives
$\prod_c(b_j-r_c)=-qG w_j^3/(1+q)$, giving the second equality for $M_B$ in (12). Evaluation at $a_i$ gives $\prod_c(a_i-r_c)=H v_i^3/(1+q)$ with positive sign, and evaluating at a root gives the negative sign for $M_D$. This sign is invisible modulo cubes.

For any such matrix $U=(U_{ij})$ of nonzero entries with common product $M$, let $d_k^+$ and $d_k^-$ be the two product families along $i+j=k$ and $i-j=k$. There is an exact identity
$$
                        d^+_{i+j}d^-_{i-j}=M U_{ij}^3.        \tag{13}
$$
Indeed the four entries outside the indicated row and column have product $M U_{ij}$. They appear once on the left, with the central entry squared. Since the two indices $i+j,i-j$ vary independently, all ratios within a family of $d$'s are cubes. In the present real abelian line field their cube roots are unique and belong to the fields of the ratios. For a family cyclically permuted by Galois the roots of the successive ratios have norm one, so Hilbert 90 gives an equivariant family whose cubes have the indicated ratios. For a fixed family one simply chooses the rational cube roots relative to one entry. Formula (13) then yields an exact factorization
$$
                  U_{ij}=V_{i+j}W_{i-j},                      \tag{14}
$$
where a common rational factor has been absorbed into one family.

For $A$, the factors belong to the complementary cyclic cubics cut out by $\beta-\alpha,\beta+\alpha$ respectively. If $a_\pm$ are their respective norm products, then $M_A=a_+a_-$ and
$$
                   (\sigma-1)(\tau-1)[A_{00}]
                                      =[a_+]-[a_-].
$$
The same assertion holds for $B$ after indexing it by $(-c,j)$. For $D$ the factor on $i+c$ is a list of three rational numbers $t_k$ and the factor on $i-c$ is a cyclic family $V_l\in F$. Hence
$$
  D_{ic}=t_{i+c}V_{i-c},\qquad
  M_D=(t_0t_1t_2)N_F V_0,\qquad
  \left[\frac{D_{00}D_{11}}{D_{01}D_{10}}\right]
                     =[t_0t_1t_2]-[N_F V_0].                 \tag{15}
$$
In these indices $\sigma$ decreases $l$ by one. The bracket in (15) is exactly the $\psi$-bracket. In particular the cube roots of $N_F(a_0-r_d)/N_F(a_0-r_0)$ are explicitly $t_d/t_0$.

The accompanying scripts bracket_span.py and bracket_search.py were used to locate (11) by finite-field identities. They are not needed to infer the formulas. The factorization by itself does not prove that $Q_X$ is a full norm.
