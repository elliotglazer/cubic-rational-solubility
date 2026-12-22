# C06 AM. A local matrix for the first short strings

Assume the independent case and the cuts of [C27/freeM.md](../C27/freeM.md) §§1–8 with the original three-adic table of [AI](cycliclocal.md). Let $k$ be the base, $K=k(\zeta)$, $L=L_w$, $E=E(M)$, $x=\lambda=\rho-\rho^2$, $y=\sigma-\sigma^2$ for $w(\sigma)=1$. Write $X_L,Y_L$ for the sign and ordinary scalar first Selmer groups on the label $M$ over $L$. In the nontrivial quadratic case $x$ interchanges $E$ and $E^\chi$. Use $A_X$ for the global sign group with local structures
$$
 A_F=\{a:\operatorname{res}a\in y X_{L\otimes F}\}
$$
as in AI, where the subscript denotes a local condition when the field is local. Assume $Y_M=0$ over $k$. We use the identifications and primary pairings of [C27/strings.md](../C27/strings.md), in particular $U$ there is the sign part of $\ker x$ on the primary Sha group $H$ over $KL$. Write $U_{\rm top}$ for this group here, to distinguish it from the sign parameter $U$.

This note supplies a way to force
$$
                     yU_{\rm top}\cap xH=0                   \tag{AM1}
$$
in the temporary rank-zero case of those notes. This is condition (6) there. It does not by itself exclude the rank-zero case.

## 1. The local matrix

For $a,a'\in A_X$ define a bilinear form
$$
    \mathcal B(a,a')=\sum_v
                  \langle b_v(a),a'_v\rangle_v                \tag{AM2}
$$
with the ordinary/sign local Tate pairing. Here are the choices of $b_v$, using $F=k_v$.

* If $w_v=0$, or if $v\nmid3$ is nonsplit in $K/k$ and $w_v\ne0$, put $b_v=0$. In the latter case $A_F=0$.
* If $v\nmid3$ is split in $K/k$ and $w_v\ne0$, write $a_v=t w_v$ on the chosen component, identifying the two coefficient groups. Indeed this is exactly the restriction kernel in AI §4. Put $b_v=tM_v$, with the scalar identification in which the first boundary of the torsion generator is the label. Both identifications reverse sign together on changing component.
* At the nonsplit three-adic places use $N=L\otimes_k F$, a field. Choose $S\in E(N)$ whose first class satisfies $y[S]=\operatorname{res}a_v$. The norm of this first class vanishes, since its restriction vanishes by $y^2=1+\sigma+\sigma^2$ on first cohomology and restriction on sign classes is injective. Thus
$$
                      NS=xQ,\qquad Q\in E^\chi(F),
$$
writing $N$ also for the norm operator. Put $b_v=[Q]$ in the ordinary condition. Choose the classes of $S$ linearly on a basis, extending the point expressions additively.

At three, changing $S$ by an $x$-multiple changes $[Q]$ by a norm of an ordinary scalar class, vanishing against $\operatorname{res}^{-1}X_N$. Hence the pairing descends to the chosen linear combinations of the first classes. The construction below works with any fixed such choices. At split places with unramified $M,w$, both $w$ and $M$ are unramified, giving zero contributions.

**Claim.** If the image of $\operatorname{res}a$ in $U_{\rm top}$ belongs to $xH$, then $\mathcal B(a,a')=0$ for every $a'\in A_X$.

### 1.1. Global cochains

Use the isogeny exact sequence
$$
 0\longrightarrow\mathbf F_3\longrightarrow E[3]
                  \xrightarrow{x}\mu_3\longrightarrow0 .
$$
The scalar identifications on $E^\chi[x]$ and $E[x]$ are the ones giving the torsion label as above. The hypothesis gives a global $x^2$-Selmer lift $D$ over $L$ of $\operatorname{res}a$. Indeed choose the ordinary preimage in Sha, which is killed by $x^2$, and lift using the isogeny sequence. Its projected class can differ from $\operatorname{res}a$ by a first Kummer class. Adjust by a global Kummer class for $x^2$ to make the projection exact. Adjust the cocycle by a coboundary to give the literal projection $\operatorname{res}a$. The corestriction of $D$ has zero projection, so it vanishes by $Y_M=0$. In this use of exactness, a global ordinary class mapping to an $x^2$-Selmer class already belongs to $Y_M$, by the commuting local Kummer diagrams.

There is an $E[3]$-valued cochain $D_0$ over $k$ projecting to $a$ and satisfying
$$
                   dD_0=w\cup b_0
$$
for an ordinary character $b_0$. Indeed the obstruction in $H^2(k,\mathbf F_3)$ dies on $L$. Over $K$ the cyclic relative Brauer description expresses it as a cup with $w$. Averaging under the quadratic involution in the coefficient spaces before the identification with roots of unity gives an ordinary $b_0$ over $k$, and restriction to $K$ is injective here. Adjust the cochain by an ordinary cochain to get the literal differential.

The difference $e=D-\operatorname{res}D_0$ is an ordinary character on $L$ of corestriction zero. For the last assertion, the transfer of $\operatorname{res}D_0$ is zero by the computation in [C07/localbalance.md](../C07/localbalance.md) §2. Briefly, with representatives $t=1,s,s^2$ and $gt=t'h_g$,
$$
 t'D_0(h_g)=D_0(g)+gD_0(t)-D_0(t')
                       -w_g(b_0)_t+w_{t'}(b_0)_{h_g}.
$$
Choose $s$ with $w(s)=1$ fixing $K$. Summing gives zero since $\sum_t D_0(t)$ belongs to the ordinary kernel, $\sum_t (b_0)_t=0$ and $(b_0)_{h_g}$ is independent of $t$. The map of ordinary cohomology into $E[3]$-cohomology over $k$ is injective since $\mu_3(k)=0$ in additive notation.

Now $ye$ is invariant since $y^2e=\operatorname{res}\operatorname{cor}e=0$, and it descends to an ordinary $b_1$ on $k$ since $ye(s^3)=0$. Put $b=b_0-b_1$. For any lift $s$ as above, in particular any such local lift at a place where $w_v\ne0$, the same transfer identity with $g=h\in G_L$ gives
$$
 yD(h)=(h-1)\big(D_0(s)-D_0(s^2)\big)-b_h.                  \tag{AM3}
$$
The notation on the left is the difference of conjugated cochains by $s$ and $s^2$. The formula uses $1-2=-1$. In particular $\operatorname{res} b\in Y_L$ by the Kummer diagrams, so that $b_v$ in (AM2) can be set to zero when $w_v=0$, as its sum with the localization of $b$ then annihilates $A_F=X_F$.

### 1.2. Local evaluation

At $w_v\ne0$ write $D(h)=(h-1)Z'$ locally on $G_N$ and put $Z=xZ'$, $P=x Z\in E(N)$. Here $Z'$ can be chosen to realize the literal representative because a coboundary can be absorbed in the division point. By (AM3) the point
$$
       R=x\big(y Z'-D_0(s)+D_0(s^2)\big)=yZ+a_s
$$
belongs to $E^\chi(N)$ and
$$
              [R]=-\operatorname{res}b,\qquad xR=yP .        \tag{AM4}
$$
The correction $a_s$ is essential even when $\operatorname{res}a_v=0$. At a split place away from three, $a_v=t w_v$, so $Z$ is already an $N$-point. The action of $y$ on the ordinary scalar line over $N$ is zero. Thus $[R]=t\operatorname{res}M_v$. The restriction kernel on ordinary classes is the line of $w_v$, which annihilates $a_v'$. This proves that $b_v(a)+b|_F$ annihilates $a'_v$ there.

At three write $P=yS+xR_1$ for $R_1\in E^\chi(N)$ using the selected $S$. The corestriction of $D$ is zero, so $NP=x NR_1\in x^2 E(F)$. Since $E^\chi[x](F)=0$, this gives $\operatorname{cor}[R_1]=0$. Moreover $xR=yP$ and $y^2=N+x^2$ on points give
$$
                        R=Q+x S+yR_1 ,
$$
because $E^\chi[x](N)=0$. Choose $z\in H^1(N,\mu_3)$ with $\operatorname{cor}z=a_v'$. This is possible by $w_v\cup a'_v=0$ from AI and the cyclic norm criterion. Then $y z-[S']$ is invariant, where $y[S']=\operatorname{res}a'_v$. It descends because $\mu_3(N)=0$. By local duality $[R_1]$ pairs trivially with $[S']$, and by its zero corestriction it pairs trivially with every descending class. Hence
$$
  \langle b|_F+[Q],a'_v\rangle_F
       =-\langle y[R_1],z\rangle_N
       =\langle [R_1],yz\rangle_N=0 .
$$
These identities prove the claim by reciprocity for $b,a'$.


## 2. Prescribing the matrix

This step uses the hypotheses and auxiliary choices of C27/freeM §§1–8. Before the cuts include a spare split place $q_*$ with $w\ne0$, $M$ ramified, and $u=U=c=\gamma=\eta=0$. It can be included among the preliminary places after constructing $\eta$ and before introducing the private $\alpha_i$. Require all the latter classes zero there. As in those notes, include the places with $w=0$ excluding the $u,U$ coefficients from $A_X$, independently of $c,\alpha_i$. Thus after the cuts
$$
               A_X\cap\langle u,U,c,\alpha_i\rangle=0.
$$
Use the preterminal targets (2), (8) in C27, and leave the ranks of the two generator quadratic forms larger than twice the total number of fixed linear readings plus ten. This requires only a fixed number of extra preliminary places since the preterminal dimension of $A_X$ is two.

At a new split place $q$ put $u=U=c=\gamma=\eta=\alpha_i=0$ and specify a nonzero unramified value of $w$. Prescribe an arbitrary linear functional $\ell$ of unramified readings on the old $A_X$ using the chosen component. Give $M$ inertia one and a slope to be chosen. Then the $A$ condition is unchanged, and the change in (AM2) is
$$
                 \kappa\,\ell(a)\ell(a')/w(q),                 \tag{AM5}
$$
where $\kappa$ is the fixed nonzero pairing of a uniformizer and the unramified basis with the chosen orientation. This follows immediately from $t=a_v/w_v$. The coefficient can take either nonzero value by the choice of $w(q)$.

Here is why all preterminal targets can be preserved. In the notation of C27/freeM §§4,8 choose the old localizations $\tau$ for the fresh sign generator supported only at $q_*$ and on the line of $M$ there. Its pairing with $w$ is nonzero and can select either sign. It annihilates $\gamma,\eta$, so the ordinary readings stipulated at $q$ hold. It also belongs to **all three old scalar sign conditions** at every old place. The new global sign class with these old localizations and inertia one at $q$ therefore serves as the relaxed generator for each of the three scalar pairs. Their respective old sign groups have zero readings at $q$, and $u=U=0$ there. Consequently all three scalar restrictions forbid the same single slope. Their old ordinary groups also have zero readings, and the unchanged indices preclude new ordinary classes when this slope is avoided.

For the old localizations of the fresh ordinary generator choose $\rho$ annihilating $u,U,c,\alpha_i$ and giving the required readings on $A_X$ by reciprocity. The linear prescriptions are consistent by the independence above. Impose the one extra quadratic value in C27/freeM §8 which makes the off-diagonal entry controlled by $\rho$ in the relaxed paired graph equal to $w(q)$. The high-rank argument there applies after the additional linear prescriptions. Hence the determinant is $(d-\lambda)^2$, with just one forbidden slope $\lambda$ for the exchanged pair. There remains a choice among the three slopes after excluding the common scalar slope as well. As in C27, the two generator prescriptions are simultaneous by opposite quadratic eigensigns. At this place the first lower condition is full since $w\ne0$ and the lines of $M+w,M-w$ are distinct. If desired one may impose the additional zero reading on $p$ by the commutator of C27 §1.

Repeat with the same $q_*$, taking the new $\tau$ zero at each previously added prime. The available quadratic ranks do not decrease by C27 §8. The symmetric matrices $\ell\otimes\ell$ span all symmetric matrices by polarization. Thus arbitrary symmetric changes of $\mathcal B$ are possible. Even without an assertion that $\mathcal B$ itself is symmetric, these allow a nonsingular choice. In a fixed basis the determinant after varying diagonal entries is a polynomial of degree at most one in each variable with coefficient one on the product of all variables, so it cannot vanish identically on $\mathbf F_3^n$.

At the final inert place arrange $w(q_{\rm final})\ne0$. This reading is determined by reciprocity against the old local $M$ prescriptions when the final inertia is one. If it would be zero, make one additional change with $\ell=0$, adding a nonzero old contribution against $w$ and preserving the matrix. The nonzero terminal reading leaves $A_X$ and the matrix unchanged. These steps use the subsequent terminal prescriptions only subject to their compatibility with the ray, as in [C08/freeM.md](../C08/freeM.md).

Under rank zero each class of $yU_{\rm top}$ is represented by $\operatorname{res}a$ for some $a\in A_X$ by C27/freeM §9. Nonsingularity and §1 give (AM1), as claimed. This supplies a hypothesis of C27/strings §4. The resulting decomposition by itself leaves the long exchanged strings possible.
