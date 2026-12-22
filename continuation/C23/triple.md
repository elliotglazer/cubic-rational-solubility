# C23. Local reduction of the third matrix entry at triple collisions

Use the original signed diagonal Picard model in C29/characters.md and the frame of C29/result.md, with label order $x,y,0,1$. This note works **before** the auxiliary base change. Let $R$ be the threefold action divided by the elliptic scalar, normalized so the actual reference action is $q_0R$ for $q_0$ on $Y^2+Y=X^3$. Let $\lambda=\zeta-\zeta^2$, $\lambda^2=-3$. On the positive field write $R=1+\lambda A+\lambda^2B+\lambda^3C+\cdots$ in a signed orthogonal frame with equal reduced norms, using
$$
 A=\begin{pmatrix}\rho&-\alpha&0\\ -\alpha&0&0\\0&0&0\end{pmatrix},
 \qquad B_{eg}=b,\quad B_{fg}=\beta,\quad B_{gg}=0,
 \qquad C_{eg}=\phi,\quad C_{fg}=\xi,\quad C_{gg}=\psi .
$$
In this normalization $\partial\phi=\alpha\cup\beta-\rho\cup b$, $\partial\xi=\alpha\cup b$. There is no carry in these entries since the first $g$ column vanishes. For $q_0=1+\lambda^2 a+\lambda^3 b_3\pmod{\lambda^4}$ see C29/wild.md §1. The argument below concerns the $\phi$ contribution to the triple sum of C29/four.md §5. It does not evaluate the full sum.

## 1. Geometric label

Work at a tame place $v$ over the positive field with normalized inertia a nontrivial rank-one unipotent and
$$
             A=B=0\quad\text{on the local group}.
$$
This second hypothesis is automatic in the dependent case $b=t\rho$ at unipotent sites with $\beta_v=0$. Indeed the image line is isotropic and has all three coordinates nonzero. Frobenius preserves it, so $A(Q)$ does as well, forcing $\alpha(Q)=\rho(Q)=0$ by the zero last row. The same holds on inertia. Then $B$ is skew, and with $b=\beta=0$ only its $ef$ entry could remain. Line preservation kills it. In what follows assume $\psi(I)\ne0$ on a tame generator. Then
$$
                     C(I)=\kappa z z^t,\qquad z=(e_*,f_*,1),\quad
                     e_*,f_*\in\{1,-1\},\quad\kappa\ne0.
$$
Indeed $C$ is symmetric by the unitary action and $z$ is the reduced saturated image of inertia.

In the stable marked line of the four finite labels and infinity, a triple of finite labels is separated from a singleton $j$ and infinity. This follows also from the tame cyclic cover description. An edge gives an unramified node in the cover exactly if the sum of exponents on one side is zero modulo three, hence exactly for this partition. All other edges lift to single nodes. To see this directly, after finite extension separating the labels and making the thicknesses multiples of three, on an edge annulus divide the equation by the cubed factors and units. The remaining equation is $w^3=T^r$ with $r$ the sum of the interior exponents. Analytic units congruent to one have cubic roots since the residue characteristic differs from three. This gives three edges at $r\equiv0$ and one otherwise. Each stable vertex here has connected cover, since it has at least one nontrivial branch exponent. Without an unramified edge the lifted graph is a tree, contradicting positive toric rank. With one such edge the graph has rank two. Resolving nodes only subdivides its edges.

The component containing $j,\infty$ is rational in the cover, branched only at these two points. The class of the divisor $P_j-P_\infty$ specializes to the torus in the generalized Jacobian. Indeed the divisor has multidegree zero and maps to zero on the normalization of every component. It is a nonzero first-kernel point by picardrestriction:labels, and specialization of prime-to-residue-characteristic torsion into the Néron model is injective. The toric Tate line is the saturated monodromy image by [SGA 7 I, Exposé IX, §2.3 and Theorem 2.4](https://grothendiecksga.com/read/sga7/en/9-2.html) because the fixed space is the perpendicular of that image. Its reduction is the toric first kernel. Here one uses the usual identification of the degree-zero component of a semistable Jacobian with the generalized Jacobian of its regular semistable fiber, as in [Bosch, Lütkebohmert and Raynaud, §9.5](https://www.math.stonybrook.edu/~kamenova/homepage_files/Bosch_Raynaud_Neron_Model_tc.pdf#page=271). The line is unchanged by the temporary field extension, which scales the nonzero monodromy operator.

In the dot-product coordinates
$$
 e=(1,1,-1,-1),\quad f=(1,-1,1,-1),\quad g=(1,-1,-1,1)
$$
the class $P_j-P_\infty$ is the $j$th coordinate vector projected off constants. Thus
$$
                (e_*,f_*)=(e_j/g_j,f_j/g_j)
                  =(1,1),(-1,1),(1,-1),(-1,-1)
$$
for $j=x,y,0,1$ respectively.

More explicitly let $m=v(u),n=v(s)$ for $x-y=s^3$, $x/(1-y)=u^3$. A triple occurs exactly for $mn\ne0$. For $n>0$, one has
$$
 x=u^3(1+s^3)/(1+u^3),\qquad y=(u^3-s^3)/(1+u^3).
$$
If $m>0$, $x,y$ are close to zero. If $m<0$ they are close to one. If $m=0$ they are neither, or both are poles, when a rescaling gives two pairs. At $n=0$ the two differences $x-y,0-1$ are units, and the pole case again gives two pairs. At $n<0$ use $T'=(T-y)/s^3$ with new labels $(1,0,y,x)$ in old names, hence parameters $1/u,1/s$. This proves
$$
                  e_*=-\operatorname{sgn}m,\qquad
                  f_*=-\operatorname{sgn}n.
$$

## 2. The toric eigenvalue

Write $Q$ for arithmetic Frobenius, $q$ for residue cardinality. The normalized reference action on the toric Tate line is $q$ times a finite unit in the Eisenstein field, since the toric cocharacter group has rank two and the positive Frobenius commutes with the deck. As $q_0R$ is one modulo $\lambda^2$, that unit is one. From $q=1+3a\bmod9$ and $q_0\equiv1-3a\bmod\lambda^3$, comparison at the second digit gives $a(Q)=0$. Thus $q\equiv1\bmod9$, and
$$
                  C(Q)z=c z,\qquad c=-b_3(Q).
$$
In particular
$$
      e_*\phi+f_*\xi+\psi=-b_3,\qquad
      \operatorname{inv}_v(\phi\cup\psi)=
        -e_*\operatorname{inv}_v((b_3+f_*\xi)\cup\psi).
$$
The first equality holds on the whole local group, since $zz^t z=0$ and $b_3$ is unramified. When $b=0$ globally the right-hand side uses only global characters. In that case the weights $e_*,f_*$ still vary from prime to prime.

## 3. A formula when two of the three labels are closer

Assume the triple contains a proper closer pair $i,j$, and take $w=P_i-P_j$ in the residual label coordinates. Then $w^t w=-1$, $w^tz=0$, and precisely one coordinate of $w$ is zero. The separating edge to the pair lifts to one edge. Its elliptic tail has a cubic model with three exponent-one branch points (two finite labels and the ramified attaching point). The rest of the normalized curve is rational. Consequently the generalized Jacobian splits as the product of the torus and that elliptic tail, with the divisor $P_i-P_j$ purely in the elliptic factor. These splittings are defined over the residue field since the components are distinguished by the ordered labels. For this calculation one may equivalently use semistable reduction over the original positive local field. The depth of the triple is $3\min(|m|,|n|)$, and the extra depth of a closer pair is divisible by three, immediately off the tie and by the local cube condition $\alpha=0$ on the tie. The reference scalar coefficient is a local cube in the displayed triple chart, since $x/(1-y)$ is a cube and $1-y$ is a cube near zero, with the corresponding statement by relabeling in the other charts. Thus the same annulus construction needs at most unramified extension for the unit roots. Alternatively the semistable Jacobian and its toric part already descend by unipotent inertia.

The tail is a cubic twist of the reference elliptic curve with the same deck action. In fact after moving its three labeled branch points to $0,1,\infty$ the equation is $w^3=c'T(T-1)$. Its Frobenius eigenvalue divided by $q_0(Q)$ is in $\mu_3$, hence one by reduction modulo $\lambda^2$. Thus $C(Q)w=0$. Symmetry and the two eigenvectors now give
$$
            C(Q)=cI+A_0 zz^t+cww^t.
$$
Subtracting the first and last terms leaves a symmetric matrix killing $z,w$, hence a multiple of $zz^t$. Therefore
$$
 \phi(Q)-e_*\psi(Q)
      =c(-e_*+w_e w_g-e_*w_g^2)
      =e_* c\begin{cases}
                  1&w_e=0,\\
                  0&w_f=0,\\
                 -1&w_g=0 .
                \end{cases}
$$
The same three multipliers give $-e_*\operatorname{inv}_v(b_3\cup\psi)$ times $1,0,-1$ in the local symbol, since $\phi(I)=e_*\psi(I)$. The rows of this table occur for $|m|<|n|$, $|m|>|n|$, and $|m|=|n|$ with a deeper third pair, respectively. In the first chart $m,n>0$ these are $x,y$ or $x,0$ or $y,0$. The other charts preserve the zero-coordinate index.

## 4. A geometric label in the remaining tie when $b_3(Q)\ne0$

Suppose the three interior labels have pairwise equal depth. The triple component is an elliptic curve $E$ with three labeled branch points and three attachment points $A_0,A_1,A_2$ cyclically permuted by the deck. Choose a branch point for the origin. The attaching points are rational over the residue field $F$: Frobenius acts trivially on the torus cocharacter group by §2, and the group of permutations of the three edges acts faithfully on that group. The same normalized elliptic calculation as above applies to the quotient $E$ of the generalized Jacobian $G$. In particular all of $G[\lambda^3]$ is rational and $E(F)[3^\infty]=E[\lambda^3]$ when $b_3(Q)\ne0$. The latter follows from $v_\lambda(q_0(Q)-1)=3$ on the elliptic Tate line.

We claim
$$
                        A_1-A_0\in\lambda^3 E(F).
$$
Here is an elementary pairing verification. For $x\in E[\lambda^3]$ lift to $G[\lambda^3]$, possible over an algebraic closure by surjectivity of $\lambda$ on the torus and then rational over $F$ by the preceding observation. View this as a rational $9$-torsion line bundle. On $E$ take a rational divisor $D_x$ of class $x$ with support away from the three nodes and a function $h$ with $\operatorname{div} h=9D_x$. Such a divisor can also be moved by weak approximation on the curve. Trivializing on the rational component, the ninth powers of the rational gluing constants imply $h(A_1)/h(A_0)\in F^{\times9}$.

For details, take a rational function $H$ with divisor $[9]^*D_x$, principal because $9x=0$. Then $H^9$ is a constant times $h\circ[9]$. Translation by a point $T\in E[9]$ scales $H$ by the Weil character of $x$ on $T$, up to the common reciprocal convention. This gives the usual perfect alternating pairing: trivial translation character would make $H$ descend under $[9]$, forcing $D_x$ principal. In particular for $[9]B_i=A_i$ the Frobenius ratio of $H(B_1)/H(B_0)$ is the pairing with $(Q-1)(B_1-B_0)$. It is one since its ninth power lies in $F^{\times9}$ and $\mu_9\subset F$. Since this holds for every $x\in E[\lambda^3]$, the difference $(Q-1)(B_1-B_0)$ belongs to $E[\lambda]$, the annihilator by $\bar\lambda=-\lambda$. Thus $\lambda(B_1-B_0)\in E(F)$, proving the claim.

Consequently $A_1-A_0$ has order prime to three when $b_3(Q)\ne0$. Since the difference is a unit times $\lambda A_0$, the three-primary component of $A_0$ is a unique branch point $P_k$ and is the same for all three attachments. Let $r$ prime to three kill $A_i-P_k$, and use $P_k$ for the origin. The map on the special curve equal to $[r]$ on $E$ and constant $P_k$ on the rational component is defined over $F$, commutes with the deck, and induces a splitting on three-adic Tate modules up to the unit $r$.

For the other two interior labels $i,j$, the image of this pullback contains the residual row $w=P_i-P_j$ **with its indicated gluing**. Indeed
$$
               [r]^*(P_i-P_j)-r(P_i-P_j)=\operatorname{div} h_0
$$
is deck invariant, so $h_0$ is a deck eigenfunction. It is a unit at the fixed point $P_k$, forcing its eigenvalue to be one. Hence it has equal values at the three attachments, and introduces no torus gluing discrepancy. This proves $C(Q)w=0$ on the residual row. The identical table in §3 applies with this new choice of pair. If $b_3(Q)=0$ the same argument applies whenever $A_1-A_0$ has order prime to three, but the divisibility just proved does not imply that stronger assertion.

## 5. Relation to the global triple sum

For characters $x,y,z$ pairwise proportional locally, let $\partial K_{xy}=x\cup y-y\cup x$ and
$$
             T(x,y,z)=\sum_v\operatorname{inv}_v(K_{xy}\cup z).
$$
The local primitives are characters. The following cyclic comparison keeps the possible mod-three Bockstein. The global cochain
$$
        K_{xy}\cup z+x\cup K_{yz}-(xy)\cup z-x\cup(yz)
$$
is closed by direct differentiation. At a place where $x,y,z$ are $r u,s u,t u$ respectively, its last two terms are $rst$ times the ordinary Bockstein of $u$, since the latter is $-(u^2\cup u+u\cup u^2)$ for symmetric lifts. Therefore
$$
       T(x,y,z)-T(y,z,x)=-\sum_v rst\operatorname{inv}_v(u\cup a)
$$
using the cyclotomic character $a$ as in C29/four.md §2. In particular the two sums are equal if at each ramified place one input vanishes and the other places are unramified outside three.

In the dependent case $b=t_0\rho$ before the frame change, $K_{\alpha\beta}$ may be taken to be $2\phi+2t_0\rho^2+\alpha\beta$. Indeed $\partial(\rho^2)=\rho\cup\rho$ and $\partial(\alpha\beta)=-\alpha\cup\beta-\beta\cup\alpha$. Assume the setting of C29/four.md, with $\beta$ zero at three. At ramified $\alpha$ sites away from three the tame comparison has $\rho=0$ and $\psi=0$. At ramified $\rho$ sites $\alpha=\beta=0$ by the tame exclusions. At the other potentially ramified sites away from three, the rank-one exception with $\beta\ne0,\psi(I)\ne0$ is explicitly excluded. Thus the Bockstein correction for cycling $T(\beta,\psi,\alpha)$ to $T(\alpha,\beta,\psi)$ vanishes.

There is a useful harmless change of the third character in this setting if $\rho_3=0$. Namely $T(\alpha,\beta,\rho)=0$. To check it, cycle to $T(\rho,\alpha,\beta)$, since the correction again vanishes. The primitive $K_{\rho\alpha}=B_{ef}-B_{fe}$ follows from multiplication of the matrices, since $\partial B=-A\cup A$ and the second digit has no carry. At tame ramified $\alpha$ sites a Frobenius killing $\alpha$ has $B(Q)=0$ by C29/tame.md, so this primitive and $\beta$ are proportional. At unramified nonzero $\beta$ sites the normalized inertia is trivial or trivial through the second digit, by the tame argument of C29/reciprocity.md. Thus the local cups vanish, and $\beta_3=0$ handles three.

With these assumptions one can replace $\psi$ by $\psi+t_0^2\rho$ in the cycled sum. This is the third $gg$ entry in the orthogonal frame $g\mapsto g-\lambda t_0 e+O(\lambda^2)$, with the matching change $e\mapsto e-\lambda t_0 g+O(\lambda^2)$. Indeed a general first-order change $g\mapsto g+\lambda r e$ gives $b'=b+r\rho$, $\beta'=\beta-r\alpha$, $\psi'=\psi-2rb-r^2\rho$. The $fg$ third digit in this new frame is a global character since $b'=0$. At the sites of §§1–4 all local first and second digits vanish, so the formulas there are unchanged by the frame adjustment.

The above reduction leaves the comparison at three, third middle readings at possible tame $\rho$ sites, and any surviving weighted sum from the toric terms. It supplies an explicit local test and does not imply automatic global cancellation.
