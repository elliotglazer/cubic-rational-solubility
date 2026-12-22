# C23. A rank obstruction to bypassing the last scalar uncertainty

Use the original order-nine graph of paper/aone.tex, aone:action, and C14/ordered-graphs.md §2 or §4. This is a conditional consequence for a **single terminal twist**. It is independent of the arithmetic assumptions needed to reach the first spaces.

Write $F:J\to Y$ for the two projections multiplied by $\lambda$, $G=\lambda^2F^{-1}$, and use the sign conventions of C23/result.md §6. Take $J^+$ to have the additive residual graph of aone:action. Then the corresponding $Y^-$ first groups are $B_P$ and two copies of $A_E$. The $Y^+$ groups are $A_P$ and two copies of $B_E$. Let $K_X^\pm$ be genuine first Kummers modulo genuine torsion, $k_X^\pm$ their dimensions. Assume the following actual groups.

* On the elliptic $K_E$ has additive generator $\alpha$ and odd generator $y$. The full odd first Kummers are $\langle\tau,y\rangle$ with $\tau$ torsion. The three additive characters $\alpha,\beta,\gamma$ are independent.
* On $P$ the only genuine nontorsion first direction is $G_\alpha=(0,g\alpha)$ on $B_P$. All its first Kummers, including torsion, are spanned by $G_\alpha,t_e=(\sigma,-G_{ff}^{-1}f\alpha)$ on that grade and $t_f=(-\alpha,f\tau),t_g=(0,g\tau)$ on $A_P$. Here $G_{ff}$ is the entry of the plane metric and $\sigma=\tau+\rho\ne0$. The hypothesis allows extra nongenuine Selmer rows, including the two $H_\beta,H_\gamma$ of C14 §4 if they pair off.
* There is a split tame scalar inertia trivial on the lines with unit first scalar digit on the normalized systems. This is the private ramification available in the graph procedure. The original $J$ reduction on that inertia has scalar first matrix digit. One may instead assume directly that its opposite first torsion Kummers are precisely $\tau f,\tau g$ on the bottom, and the original first torsion Kummers zero.

Then $k_J^+\le2$. If a formal comparison has already given an actual residual class $\eta+c f\gamma$ for some $c\in\mathbf F_3$ (bottom notation), then
$$
          K_J^+=\langle g\alpha,\eta+c f\gamma\rangle,
       \qquad \eta\text{ is genuine }\Longleftrightarrow c=0 .
$$
In particular **$G(f\gamma)$ on the elliptic side cannot be genuine** in this configuration. A proof producing a third genuine direction there by a further comparison of finite groups would contradict the free ranks.

Indeed the residual maps, with a nonzero diagonal rescaling of the bottom, are
$$
 F(d,m,p)=((0,p),p),\qquad
 G((n,p),p')=(G_{\rm plane}(p'-p),0,0).
$$
The invariant subspace of the original residual action is exactly the bottom plane by aone:action and independence of $\alpha,\beta$. The opposite has no invariants. A scalar inertia with invertible first digit rules out torsion beyond the first kernel. The two elliptic torsion rows map by $G$ onto the two bottom torsion rows of the opposite grade, by functoriality and their independent inertia readings. Thus both $fy,gy$ survive independently on this grade modulo torsion: on the positive subgroup the only bottom-only coboundaries are multiples of $f\alpha,f\beta$, of opposite sign to $y,\tau$. On the original grade the only bottom-only coboundaries are those two rows as well. In particular $g\alpha$ survives while $f\alpha$ is killed.

Put $a_\pm=\dim F K_J^\pm$, $b_\pm=\dim G K_Y^\pm$. We obtain $k_Y^+=2,k_Y^-=3,b_+=2,b_-=1$. For $F K_J^+$ the middle must be zero so the $t_e$ term is absent. The two scalar planes are equal, so the only image is a multiple of the common $g\alpha$ pair. For $F K_J^-$ the $t_f$ term is absent by the same middle test and the only possibility is the common $g\tau$ pair, zero modulo torsion. Hence $a_+\le1,a_-=0$. The signed homogeneous Smith identity of C23/result.md §6 gives
$$
 k_J^+=k_Y^+ +a_+-a_-+b_- -b_+ =1+a_+\le2.
$$
The marked class has nonzero top $-g\alpha$ and therefore is independent of every bottom class. The independent bottom $f\gamma$ cannot be removed by the two displayed coboundaries or by $g\alpha$. This proves the assertion.

The same bound still holds if $P$ has further genuine **pure middle** rows on $B_P$, with middle inputs independent modulo $\sigma$. They add nothing to $b_-$ or $a_+$, and do not change $k_Y^+$.

The obstruction does not determine $c$. In the ordered-$\alpha$ approach this requires either controlling the true second letter of $y$ modulo $\langle\alpha,\beta\rangle$, or proving that a prescribed formal $P_3$ differs from the actual $P$ choice by a matching $c f\gamma$ at the last letter. Enlarging the first spaces while pairing off every extra row leaves the obstruction in force. An additional genuine $P$ row on $A_P$ or a genuine $H_\gamma$ on $B_P$ could change the rank calculation. A two-dimensional primary radical alone does not force this, by the paired finite example in C14/scalar-audit.md §1.

## 2. An obstruction to eliminating both unknown coefficients separately

Here the reduced norms are equal, the frame has $\beta$ unramified at three, and the local hypotheses of C29/independence.md are imposed, including the purity of $(\beta,fy)$ at the deep comparison and $gD$ pure there. Write $\mathcal C_E(\gamma,\beta)=s\ne0$ in the convention of C15/mixed-charge.md §3. Suppose a formal second letter is corrected on the scalar by $c_\beta\beta+c_\gamma\gamma$ after genuine shifts. On $P$ use $c_\gamma F_\gamma$, where $F_\gamma=(h,f\gamma)$, leaving the scalar $f\beta$ difference as a bottom coboundary. Let $V$ be the finite primary space of $B_P$ modulo its genuine rows with nondegenerate alternating form $\Omega$. Let $A\subset V$ be the space of permissible last shifts, with $F_\gamma\notin A$. Suppose every needed test in $A^\perp$ has the spin-free middle $u y$ modulo torsion and scalar plane
$$
              W=(u y, f\delta+g\varepsilon),
             \qquad \delta,\varepsilon\in\langle\alpha,\beta,\gamma\rangle .
$$
Suppose the unknown coefficients are to cancel **coefficientwise**, using the scalar-exchange identity of C15/mixed-charge.md §3. This is stronger than requiring a cancellation for a particular actual pair of coefficients.

The coefficient of $c_\beta$ demands $\mathcal C_E(\beta,u\beta+\delta)=0$ and hence $\delta=a\beta+l\alpha$. The coefficient of $c_\gamma$ demands
$$
              \Omega(F_\gamma,W)
                =\mathcal C_E(\gamma,u\beta+\delta)
                =(u+a)s .
$$
Nondegeneracy and $F_\gamma\notin A$ give at least one such $W$ with $u+a\ne0$. At a coupled tame site write $A_0=\alpha(I)\ne0$, $t=\tau(I)=\pm A_0$, $r=\beta(I)/A_0$. The marked identity gives $y(I)=rt-b(I)$, and the middle cost for $W$ is $-(A_0/t)\delta(I)$. Thus at every such site one has the same affine equation
$$
                       (u+a)r+l=u b(I)/t .
$$

If $b(I)=0$ on all coupled sites, this is impossible. Indeed $r$ would be constant. By the tame nonramification argument in C29/independence.md, $\beta-r\alpha$ would be unramified outside three and nonzero, hence a multiple of the cyclotomic additive character over the original rational field. Thus $r\ne0$, $l\ne0$, and $\alpha$ ramifies at three because $\beta$ is unramified there. At a retained deep completion the inner intersection is the unramified line $U$. We have $e\beta$ pure, and subtracting this row from the pure first comparison $(\beta,fy)$ puts $y\in U$. Now subtract from $W$ the pure $g\varepsilon$, $u e y$, and $a f\beta$ there. This forces $l f\alpha$ pure, contradicting that intersection. The argument applies in particular to $b=t_0\rho$ because $\rho=0$ at all coupled sites.

This rules out the indicated coefficientwise procedure in the dependent case. It allows C15/mixed-charge.md §4 when $b(I)=-r\tau(I)$, and gives no obstruction to controlling an actual scalar coefficient arithmetically or to a method with more general middle tests.
