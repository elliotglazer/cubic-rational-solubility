# The local balance in the cubic rank argument

This note concerns the attempted rank-growth step of [direct.md](direct.md) and [C27/strings.md](../C27/strings.md). It gives a local identity, including completions containing the cube roots of unity. It rules out improving a particular upper bound by an isolated change of local profile. It does not rule out an improvement from correlations between places.

## 1. Statement

Let $F$ be a nonarchimedean local field of characteristic zero. Write $K=F(\zeta)$ as a quadratic algebra, using two copies of $F$ if split. Write $\chi$ for its character. Fix the CM scalar $E=E(M)$, the two isogenies $\lambda=\rho-\rho^2$ interchanging $E,E^\chi$ with $\rho$ the CM rotation, and a nonzero ordinary character $w:G_F\to\mathbf F_3$. Write $L/F$ for its cyclic cubic field and $\sigma$ for the generator with $w(\sigma)=1$. Set
$$
       y=\sigma-\sigma^2,\qquad N=1+\sigma+\sigma^2.
$$
Use the sign scalar space $X=X_F\subset H_s=H^1(F,\mu_3)$ represented by points of $E(F)/\lambda E^\chi(F)$, and its dual ordinary space $Y=Y_F\subset H_o=H^1(F,\mathbf F_3)$ represented by $E^\chi(F)/\lambda E(F)$. The coefficient groups are identified with the respective isogeny kernels. Use the same notation with subscript $L$ after extension. Put
$$
 I=\operatorname{res}^{-1}X_L,\quad
 A=\operatorname{res}^{-1}(yX_L),\quad
 D=\operatorname{cor}X_L,\quad
 \tau=\dim(D\cap\ker\operatorname{res}),\quad
 \epsilon=\dim(X_L^G/\operatorname{res}I).
$$
The last kernel in $\tau$ is on sign classes over $F$. Let $V\subset H_o\oplus H_s$ be the paired first Kummer condition on the twist by $w$ over $K$, using ordinary and sign coordinates as in [C08/freeM.md](../C08/freeM.md) §3. Thus a pair $(\beta,a)$ gives the two tops $\beta+a,\beta-a$ after splitting. Use the orientation in which a twisted point $Z_+$ over $KL$ satisfies $\sigma Z_+=\rho Z_+$. Reversing the orientation changes signs and leaves the subspaces below unchanged. Write
$$
 C=\operatorname{pr}_s V,\qquad
 C_0=\{a\in X:(0,a)\in V\},\qquad
 A_0=\operatorname{pr}_s\big(V\cap(Y\oplus H_s)\big).
$$
Let $h=\dim H^0(F,\mu_3)$. Then
$$
\begin{aligned}
 &D\subset C_0,\qquad \epsilon\le\tau,\qquad
 A_0\subset A,\qquad \dim A-\dim A_0=\tau-\epsilon,\\
 &\dim A_0=\dim(X+C)-\dim X+\dim C_0.                         \tag{1}
\end{aligned}
$$
The local bilinear term $B$ on $I$ of the primary comparison on descending invariant sign classes is specified in §2 below. Its left radical and rank satisfy
$$
 \operatorname{rad}_{\rm left}B=X+C,\qquad
 \boxed{\quad \dim X_L-\dim X-2(\dim A-h)-\operatorname{rank}B
              =-\dim(C_0/D)-2(\tau-\epsilon).\quad}          \tag{2}
$$
The three dimension terms on the left before the rank are precisely the local variation in $I_L-I_M-2I_A$, since $h$ is unchanged by the cubic extension. In particular, the local contribution minus the full local invariant pairing rank cannot be positive. Each independent sign class which qualifies in the scalar and as a pure sign in the pair but is not a scalar norm has already cost one in this estimate. When $\zeta\notin F$, both $\tau,\epsilon$ vanish.

All point equalities below can be taken on the 3-primary completions of the local point groups, so division by two in projections incurs no issue. Equivalently multiply all chosen representatives by a common power of two equal to one modulo three and perform the operations on actual points.

## 2. The local pairing and its radical

Take $a\in I$, $P\in E(L)$ representing its restriction, and $\lambda Z=P$ with $Z\in E^\chi(\bar F)$. For a lift $s$ of $\sigma$ to $G_F$ set
$$
 Q=Z+sZ+s^2Z\in E^\chi(F),\qquad
                B(a,b)=\operatorname{inv}_F(\delta_\lambda Q\cup b),
                          \quad b\in I.                      \tag{3}
$$
Indeed $(g-1)Z=a_g$ in the sign kernel on $G_L$ after a consistent choice of $Z$. To see this with literal cocycles, change $Z$ by a kernel element to match the chosen restriction representative. We can take $s$ acting trivially on $\mu_3$. For $g\in G_L$ the conjugate exponents in the displacement of $Q$ sum to zero since $a_{s^{-i}gs^i}=a_g+(\chi_g-1)i a_s$. Also $sQ-Q=a_{s^3}=0$. The lift-independent interpretation below shows the rank convention. One can fix $s$ throughout. Changing $P$ by $\lambda P_1$ changes $Q$ by $NP_1$, up to the sum of the translates of a kernel element, which vanishes. The ordinary class of $NP_1$ is orthogonal to $I$ by duality. Thus (3) is a well-defined bilinear form. No separate assertion of local alternation is needed.

Here is the identification with the usual cochain comparison. Suppose $a$ comes by descent and a global comparison cochain on the base has been chosen with values in $E[3]$, projecting to $a$, with differential $w\cup r$ in the ordinary kernel for an ordinary character $r$. Its restriction to $G_L$ is a cocycle. Such cochains arise from the cyclic norm description of the base obstruction killed after restriction. Locally the same existence follows since $H^2(F,\mathbf F_3)=0$ if nonsplit and cup with $w\ne0$ is onto this group if split. Call the cochain $D_*$. For the transfer with representatives $t=1,s,s^2$, write $gt=t' h_g$. Then
$$
 t'D_*(h_g)=D_*(g)+gD_*(t)-D_*(t')
                          -w_g r_t + w_{t'}r_{h_g}
$$
with the convention $dD_*=w\cup r$. Both last terms sum to zero since $\sum r_t=\sum w_{t'}=0$ and $r_{h_g}=r_g-w_g r_s$ independent of $t$. The remaining sum is zero too, since $\sum D_*(t)$ lies in the ordinary kernel by the sum of its projections. On the other hand a local actual lift given by $\lambda Z'=Z$ has transfer the boundary of $\sum tZ'$, whose $\lambda$-multiple is $Q$. The difference is an ordinary cocycle on $G_L$, its transfer is the ordinary class $\delta_\lambda Q$ up to sign, and pairing it with $\operatorname{res} b$ gives (3) up to sign. If using $[3]$ in place of $\lambda^2$, change the common sign.

By local duality $I^\perp=\operatorname{cor}Y_L$. Thus $a$ belongs to the left radical exactly if
$$
                      Q\in\lambda E(F)+N E^\chi(L).           \tag{4}
$$
On subtracting a point $P_0\in E(F)$ from $P$, one changes $Q$ by $+\lambda P_0$, since for $\lambda Z_0=P_0$ the sum of the three translates is $3Z_0=-\lambda P_0$. This changes $a$ by an element of $X$, which is already in the radical. Subtracting $\lambda P_1$ changes $Q$ by $-NP_1$. Consequently for a radical class, modulo $X$, we may arrange $Q=0$.

Put $R=sZ-s^2 Z$. The same displacement computation gives $(g-1)R=(1-\chi_g)a_s$ in the sign kernel for $g\in G_L$. Replacing $a$ by a cohomologous representative does not change $a_s$ when $s$ fixes the roots of unity. Instead change $R$ by the kernel element $a_s$, which cancels this displacement. This gives $R\in E^\chi(L)$, $\lambda R=yP$, $yR=\lambda P+Q$, since $s^3 Z=Z$ and $s$ fixes the added kernel element. Also $NR=0$, and $NP=\lambda Q$. When $Q=0$ these equations give $\sigma(P+R)=\rho(P+R)$ and $\sigma(P-R)=\rho^{-1}(P-R)$ on passing to $KL$. Their top projects to $a$ modulo the restriction kernel. In the split case that kernel is the line of $w$, which belongs to $C$ by the paired torsion columns. This proves the radical lies in $X+C$.

Conversely write any twisted point as $P+R$ by the two quadratic projections, using both components in the split case. Then $P\in E(L), R\in E^\chi(L)$, $yP=\lambda R,\ yR=\lambda P$. Its sign top $a$ has restriction represented by $P$. The $R$ constructed above differs from this one by at most a kernel point, killed by $y$. Thus $Q=0$ and $a$ is radical. This proves the radical formula including the possible need for $X$ as well as $C$.

## 3. The twisted projection with ordinary entry in the base scalar space

For $P_1\in E(L)$ with $NP_1=\lambda R_0$, $R_0\in E^\chi(F)$, the two points
$$
 Z_+=R_0+\sum_{i=0}^2\frac{\rho^{-i}-1}{\lambda}\sigma^iP_1,\qquad
 Z_-=R_0+\sum_{i=0}^2\frac{\rho^i-1}{\lambda}\sigma^iP_1            \tag{5}
$$
are twisted conjugates. The displayed quotients are integral CM endomorphisms. For example $\sigma Z_+-\rho Z_+=(1-\rho)(R_0-NP_1/\lambda)=0$, where the shorthand means multiplication by the integral endomorphism $(1-\rho)/\lambda$ on $NP_1$. Over the quadratic splitting field $R_0$ is identified with its image via the quadratic twist. The two tops are computed with the ordinary generator in both components. Thus if the first point is $P+R$, take the second to be $-P+R$. Its division by $\lambda$ then gives the conjugate displacement, since conjugation negates $\lambda$. This is the convention used also in §2 when projecting to $P$. On projection to $E(L),E^\chi(L)$, these are
$$
                   P=-yP_1/2,\qquad R=-(R_0+\lambda P_1)/2.
$$
Their literal top is $(\delta_\lambda R_0,a)$ for some $a$ restricting to the class of $yP_1$. For the ordinary entry this statement is immediate by restriction if its restriction map has zero kernel, but here the ordinary kernel is nonzero. We give the descent calculation below.

Over $K$ take $-2Z_\pm=R_0+\lambda P_1\pm yP_1$, a scaling congruent to one modulo three. Let $\lambda U=R_0$, $\lambda V_i=\sigma^iP_1$, with $V_i=s^i V_0$. Compatible division points are
$$
                    W_\pm=U+P_1\pm(V_1-V_2).
$$
The half sum of the displacements on $s$ is
$$
\begin{split}
 \tfrac12\big((\rho^{-1}s-1)W_++(\rho s-1)W_-\big)
      &=-\tfrac12 s(U+P_1)-\tfrac{\lambda}2 s(V_1-V_2)-(U+P_1)\\
      &=-\tfrac12(s-1)U-\tfrac32 U-\tfrac12 NP_1=(s-1)U.
\end{split}
$$
Here $NP_1=\lambda R_0=-3U$, and $-1/2$ acts by one on the kernel. At elements fixing $KL$ the same half sum is immediately the displacement of $U$. Since $s$ and that subgroup generate the absolute group of each component of $K$, and restriction through degree two is injective, the claimed ordinary entry follows. This verifies that no extra multiple of $w$ occurs.

Conversely start with a pair in $V$ having ordinary entry in $Y$. Write the two points as $R\pm P$ with $yP=\lambda R,\ yR=\lambda P$. By the ordinary membership after restriction to $L$, there exist $R_0\in E^\chi(F)$, $P_1\in E(L)$ with
$$
                  R=R_0+\lambda P_1.
$$
Then $P=yP_1+tT$ with $T$ an ordinary generator of $E[\lambda]$ and $t\in\mathbf F_3$. From $yP=\lambda R$ we obtain $NP_1=\lambda R_0$. Thus the pair is the construction (5) scaled by $-2$, plus the torsion pair $(tT,-tT)$. Its additional ordinary top is a nonzero fixed multiple of $tw$, and its additional sign top is a fixed multiple of $tM$, by the torsion boundary on the labels $M\pm w$.

If $t\ne0$, the condition on the ordinary top forces $w\in Y$. In this case $M$ already comes from a $P_1$ in (5) modulo restriction kernel. Indeed choose $R'\in E^\chi(F)$ representing $w$ and $\lambda P'=R'$. The division point $P'$ is defined over $L$, with $(\sigma-1)P'=T$ up to a nonzero scalar. Then $yP'$ is a nonzero multiple of $T$, and $NP'=3P'=-\lambda R'$. In the split case the possible restriction kernel is generated by $w$, which qualifies in $A_0$ by taking equal torsion points on the two components. These arguments prove the exact equality
$$
          \operatorname{res} A_0
               = y\ker(\operatorname{cor}:X_L\to X),\qquad
          \ker\operatorname{res}\subset A_0 .                \tag{6}
$$
Indeed the right side is made of invariant classes since $y^2=\operatorname{res}\operatorname{cor}$ on $X_L$. Formula (5) constructs each such class, and the converse has just been proved. In particular $A_0\subset A$.

Finally $D\subset C_0$. Given $P_1\in E(L)$, take the point pair
$$
             \pm\sum_{i=0}^2\rho^{\mp i}\sigma^iP_1.
$$
Here the point with the minus sign belongs to the inverse twist. Divide by $\lambda$ using the same expressions with $s^i V_0$ in place of $\sigma^i P_1$ as above. On the subgroup fixing $KL$ the displacements of the two division points are opposite and are the transfers of the Kummer character of $P_1$ up to sign, since $\rho$ acts trivially on the kernel. On $s$ the terms telescope with the twisted actions, leaving the two opposite displacements $\pm(s^3-1)V_0$, also precisely the transfer values. The paired top therefore has the form $(0,\operatorname{cor}[P_1])$. Corestriction also gives membership in $X$.

## 4. Dimensions and the identity

The local space $V$ is Lagrangian for the pairing of the two coordinate types crosswise, by elliptic local duality over $K$ and projection through degree two. In particular
$$
 \dim V=\dim H_s=\dim H_o=n,\qquad
 V\cap(H_o\oplus0)=C^\perp\oplus0 .
$$
The kernel of projection of $V$ to $H_o/Y$ has dimension $n-\dim X+\dim C_0$ by duality. Inside that kernel the further projection to the sign entry has kernel $Y\cap C^\perp=(X+C)^\perp$. Subtraction proves the second equality of (1).

Write $j_i$ for the number of size $i$ Jordan blocks in $X_L$. If the sign module splits over $F$, an invariant class of $L$ descends precisely when its character has value zero on $s^3$, by extending the character from $G_L$ to $G_F$. This value is also the corestriction on $s$. In the nonsplit case every invariant class descends and the restriction kernel vanishes, by inflation–restriction. Hence
$$
 \dim\operatorname{cor}(X_L^G)=\epsilon,\qquad
 \dim I=j_1+j_2+j_3+h-\epsilon .
$$
An invariant in $yX_L$ descends even in the split case, since conjugation by $s$ fixes $s^3$. Thus $\dim A=j_2+j_3+h$. Also $\dim D=j_3+\tau$, since $y^2$ has rank $j_3$. On the inverse image under $y$ of $(yX_L)^G$, the image of corestriction is $D\cap\ker\operatorname{res}$, because $y^2=\operatorname{res}\operatorname{cor}$. The kernel of $y$ has corestriction image of dimension $\epsilon$ there. Formula (6) now gives $\epsilon\le\tau$ and the asserted formula for $\dim A-\dim A_0$.

Combining the equalities gives
$$
 \operatorname{rank}B
 =\dim I-\dim(X+C)
 =j_1+\tau-2\epsilon-\dim X+\dim C_0.
$$
Since $\dim X_L-\dim X-2(\dim A-h)=j_1+j_3-\dim X$, this proves (2).

## 5. Checks and scope

For the three rows of [cyclic3.md](cyclic3.md) the first two rational paired projections are full and the cubic projection is $U_2$ by [C06/twostage.md](../C06/twostage.md). In each case $I=X+C$, the left side of (2) is zero, and no pure sign outside the norm image is available. In contrast the rational $M=0$ row has $X=0$, $X_L=U_2$, $C=0$, $A=0$. Hence the local term has rank two, cancelling the apparent gain of two exactly. For the $X_L$ calculation the argument of [cyclic3.md](cyclic3.md) §2 gives grade four by the small root and excludes grade one. The square root of $1-4/(1+\rho)^3$ has grade two with square leading residue by (1) there, giving the missing grade. The paired space on the label $w$ over $\mathbf Q_3(\zeta)$ contains $w$ and the unramified unit class of grade three, the latter from the small root with parameter of valuation one. These are two distinct ordinary classes, the full space by dimension, so $C=0$.

The scripts [cyclic_table.py](cyclic_table.py) and [wild_overlap.py](wild_overlap.py) explore these terms for the tame quadratic, pure cubic and wild cubic fields. The computations use only the cyclic field with defining relation $\rho^3=3-3\rho^2$, corresponding to the conductor-nine class. The proof of (1)–(2) does not assume a particular field or rely on these computations. In particular the identity concerns the rank of the full local term. The rank after restricting the sum of local terms to a smaller global space is a separate question.
