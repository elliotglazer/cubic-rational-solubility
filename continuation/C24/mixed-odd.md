# C24. Using the ordered odd point for the entire mixed fourth test

Use C14/single-active.md, C29/mixed-control.md and the conventions of paper/aone.tex in the ordered rational case. This argument is conditional on the graph, local membership and lower gauges specified here. In particular it replaces only the mixed fourth calculation. Work in the signed model, with products of cochains in parentheses pointwise, and cohomology signs restored by restriction and descent as in the cited notes.

## 1. Targets

Use no spare toric or raw missing-$g$ place. Seek $d_E=d_B=1$ and
$$
 \begin{aligned}
 A_E&=\langle\alpha,\beta,\gamma\rangle,& B_E&=\langle\tau,y\rangle,\\
 A_P&=\langle t_f,t_g,v=(0,gy)\rangle,&
 B_P&=\langle t_e,G_\alpha,H,G_\gamma\rangle,\\
 G_a&=(0,ga),&
 H&=(h,-f\beta+kg\beta),\qquad h=y+b,\qquad k\ne0.
 \end{aligned}
$$
Here $b$ may be independent of $\rho$. This is the case of interest. Normalize by a signed shear first if replacing $b$ by $b-t\rho$.

Assume the same single active split place as C14 with $\alpha=\tau=\rho=y=Z=0,\beta\ne0$. If $b=-(z_f/z_e)\beta$ here, the condition $z_e h-z_f\beta+kz_g\beta=0$ gives $k=-z_f/z_g$. At coupled places use $y=r\tau-b$, so $h=r\tau$. At supplementary direct places, take $\rho\ne0$ unramified, $\tau$ ramified, $b=c\rho$, and $y=c\tau$. Thus $h=c\sigma$ lies in the pure middle, $\sigma=\tau+\rho$. Include all $c=0,1,-1$. At other places require the indicated first memberships and the local comparisons below. In particular sites with $b\ne0,\alpha=0$ require checking separately, as setting $y=0$ need not make $h$ a pure middle.

The graph count in the ordinary zero-defect case uses $p=\dim P$ with joint kernel $P_0$ of codimension two as in C14. The active ramified input projects to $P_0$ since $\tau=y=0$, and $\beta$ on its middle has nonzero evaluation. Thus $\beta$ supplies one dual of $P_0$. Use $\alpha,\beta$, $p-3$ other duals of $P_0$, a cost test $\theta$ for $C(g\beta)$, and one for $C(f\gamma)$, giving the $p+1$ expected tests. Their existence and global realization are independent graph requirements. Since
$$
              C(f\beta)=-[h]+k C(g\beta)
$$
and $h$ is global, the unknown scalar third letter at the active place is paid exactly as in C14/single-active §2 by a single $\lambda^2f\beta$ correction after ordering. This correction is free on recombination by C14/scalar-audit §2.

## 2. Keep one specified two-letter trial

Require a global odd character $\nu$ realizing precisely the local middle costs of
$$
                  V_2=(\lambda\nu,\ g(y+\lambda Z)).
$$
Here $y+\lambda Z$ is the actual ordered scalar, with common frame changes as in the cited notes. At the active place take $\nu=Z=0$. On the coupled places the required $\nu$ is $(r^2-b(I)^2)\tau$ modulo the pure middle by C14/ordinary §1 in normalized inertia coordinates. On the supplementary direct places divided $g$-torsion gives
$$
                     \nu\equiv cb=c^2\rho\bmod \langle\sigma\rangle .
$$
This already makes $\nu$ independent modulo $\tau,\rho,b,y$. Modulo $\sigma$, those four have affine readings in $c$ in units of $\tau$, while $\nu$ reads $-c^2$. Also $y$ is independent of $\tau,\rho,b$ by the separate inertia and Frobenius readings. The supplementary $c=0$ sites with their own private pairs may support the $\gamma$ detections. Use zero $\nu$ on those pairs.

Require local exactness of
$$
                            h\cup\nu+\rho\cup y.                \tag{1}
$$
This holds at a coupled place by the common line, at the active place by the zero choices, and on any common scalar line with $\rho=b=0$. It holds on all the direct supplementary sites. Indeed $h=c\sigma$ and $c^3=c$, giving $h\cup\nu\sim c\tau\cup\rho$, cancelled by $\rho\cup y$. On the remaining sites it is automatic if $y=\nu=0$, or by vanishing of the local degree-two additive group at a nonsplit site. These are all local requirements. By degree-two injection choose a fixed old primitive $dL=h\cup\nu+\rho\cup y$.

Choose the primary of $H,G_\gamma$ to be a nonzero unit times the scalar primary of $\beta,\gamma$, using the same pure $g$-comparisons and the local zero of $h\cup k_\gamma$ as in C14. Use the temporary $\gamma$-selection for the fourth test on $G_\gamma$ and the third test of this specific $V_2$ on $G_\gamma$. In the fourth comparison require the local invariance for the active $f\beta$ change. This follows by local subtraction with the $g\gamma$ lift if its second middle kills $h$ locally, its first $\gamma$ is zero at the active place, and the extra $f\beta$ makes no cross term against the pure $g$ lift. Those conditions hold on the coupled common lines and the prescribed $c=0$ supports with $b=0$. The remaining lower and scalar gauges are as in C14. No gauge is imposed on the value of the fourth test on $H$.

## 3. Moving the mixed test

For the final scalar $\tau'$ use the notation $M_v,F_v,c_v$ of C29/mixed-control §2 with $\delta=0$. Take $K_f$ old and $K_e$ moving, with
$$
 dK_f=-\beta\cup y+\alpha\cup\nu,\qquad
 dK_e=-b\cup y-\rho\cup\nu-\tau'\cup\nu.
$$
These primitives exist by the prescribed local continuations and degree-two injection. The change of the fourth test against $H$ per unit addition of $\lambda V_2$ is, up to the fixed convention unit,
$$
 {\cal N}_H=\sum_v\operatorname{inv}_v
  \{h\cup(M_v-K_e)-\beta\cup(F_v-K_f)+k\beta\cup c_v\}.        \tag{2}
$$
This is the literal change for a **specified** lift, by bilinearity of the compact pairing and subtraction of the actual scalar continuation on $g$. It is not a secondary pairing well defined on first radicals. In particular replacing $V_2$ by $V_2+\lambda G_\gamma$ would change it by a nonzero primary. We never use such a replacement.

Writing $dZ=-\tau'\cup y$, direct differentiation gives
$$
 d\{h\cup K_e-\tau'\cup L+(h\tau')\cup\nu+
                    \rho\cup Z+(\tau'\rho)\cup y\}
       =h\cup b\cup y+h\cup\rho\cup\nu .
$$
Indeed use $d(uv)=-u\cup v-v\cup u$ on characters and (1). The right side is old. Subtract its old primitive $\Theta$, then use reciprocity to replace the first term of (2) by
$$
      h\cup M_v-\tau'\cup L+(h\tau')\cup\nu+
                    \rho\cup Z+(\tau'\rho)\cup y-\Theta .     \tag{3}
$$
A common frame change of the local $M_v,Z$ contributes a multiple of (1), thus zero invariant. The two plane differences are unchanged by the common frame. At new terminal places kill $y,b,\rho,\nu,\alpha,\beta$ on the old data. The only surviving invariant comes from $-\tau'\cup L$, since all fixed primitives are unramified.

On the positive group of the ordered cubic field $L_y$, $dL=b\cup\nu$. Thus a commutator of positive elements dual to $b,\nu$, killing all other independent elementary rows, changes the reading of $L$ by a unit. Both elements can be taken in the kernel of $y$, so this operation preserves the abelian product prescription over $L_y$. At representatives killing $b,\nu$, the value of $L$ is conjugacy invariant over $L_y$, by its differential there and additive sign. Use the commutator at one terminal representative having nonzero new residue. This preserves scalar additive primaries, the additive gauges on $Y,m$, and all conditions using a factor of $\alpha,\beta,\gamma$ or a private additive row. It leaves the two pure-$g\gamma$ comparisons unchanged under their usual assumptions. It therefore sets ${\cal N}_H\ne0$ prior to prime realization. This step uses no commutator involving the ordered $y$ itself.

## 4. Scope and the finite obstruction

The same proof applies with an independent $h$, chosen on the local cost of $-f\beta+kg\beta$. In particular one may take $h=0$ at the active place and $k=z_f/z_g$ whatever the value of $b$ there. If $h\cup\nu=0$ locally instead, use $dL=h\cup\nu$ and omit the two terms with $\rho$ in (3), varying $[h,\nu]$. C14 independently suggested this flexibility. C22 is checking the elevated version without the local exactness hypothesis.

There is a genuine unresolved **finite** obstruction. The $A$ and $B$ primary radicals modulo torsion have dimension one each. Existence of the length-three mark and even vanishing of both its first-kernel tests after (2) do not force it genuine. Indeed take opposite determinant forms on $D_A=D_B=(\mathbf Z/9)^2$, with maps $\lambda_A=\operatorname{diag}(1,-3)$, $\lambda_B=\operatorname{diag}(-3,1)$. Each first kernel and its radical has dimension one. The chains have length four and every mark in the radical has a length-three lift. Adjoin a symplectic $\mathbf F_3^2$ in $B$ killed by both maps, accounting for $H,G_\gamma$. Adding one of these two rows to the specified $V_2$ realizes an arbitrary nonzero mixed change. Thus the calculations above control one literal obstruction but require a separate higher-order argument, or different ranks. This counterexample is finite linear algebra, not an arithmetic example.
