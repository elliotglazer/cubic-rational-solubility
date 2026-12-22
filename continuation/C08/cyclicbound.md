# A bound for the two kernels over the cubic field

Let $L/k$ be cyclic of degree three with generator $\sigma$. Let $S,T$ be the finite 3-primary Tate–Shafarevich groups of the quadratic twist and the untwisted elliptic curve over $L$ respectively, for the CM scalar label $M$ in C27/freeM.md. More generally take finite 3-primary abelian groups with perfect alternating pairings, isometric action of $\sigma$, and adjoint-up-to-sign maps $\lambda$ between them commuting with $\sigma$ and satisfying $\lambda^2=-3$. Set
$$
 Z=\sigma-\sigma^2,\quad N=1+\sigma+\sigma^2,\quad
 U=\ker(\lambda|S),\quad V=\ker(\lambda|T),\quad W=NS.
$$
Assume $\lambda W=0$, e.g. when the target group of corestriction from $T$ is zero. Write $u,v,b,e$ for the dimensions of $U,V,ZU,ZV$ respectively. Write $r$ for the rank of the pairing restricted to $U^\sigma$. Then
$$
                 u-v\ \le\ 2b+r+\dim W-e .                 \tag{A}
$$
This avoids the generally false assertion $u-v\le\operatorname{rank}(\mathrm{CT}|_U)$. For instance one can take $S=(\mathbf Z/9)^2$, $T=(\mathbf Z/3)^2$ with reduction and negative multiplication by three, and standard pairings.

**Proof.** Use $Z^\dagger=-Z$, $Z^2=N-3$, $\ker Z=S^\sigma$ on $S$. Consider
$$
                 F=U^\sigma\cap ZS .
$$
Since $ZS=(S^\sigma)^\perp$, imposing orthogonality first to $U^\sigma$ and then to $S^\sigma/U^\sigma$ gives
$$
         |F|\ \ge\ 3^{u-b-r}/|\lambda S^\sigma|.            \tag{B}
$$
Here $|\lambda S^\sigma|=|S^\sigma/U^\sigma|$ even without any a priori exponent bound on $S^\sigma$.

For $Zs\in F$, the element $\lambda s$ is in $T^\sigma$ and $\lambda^2s=-Ns\in W$ since $Z^2s=0$. Thus the map
$$
   F\longrightarrow R/\lambda S^\sigma,\qquad
       Zs\longmapsto\lambda s,\qquad
   R=\{t\in T^\sigma:\lambda t\in W\}
$$
is well-defined. The denominator is contained in $R$ by the same computation. The kernel is $ZU$ because subtracting an invariant preimage does not change $Zs$. In fact the image is all the quotient if every $t\in R$ lies in $\lambda S$. The estimate
$$
      |F|\ \le\ 3^b |R|/|\lambda S^\sigma|
             \ \le\ 3^{b+v-e+\dim W}/|\lambda S^\sigma|
$$
uses $\ker(\lambda|R)=V^\sigma$. Together with (B) this proves (A).

**Equality.** Sharpness requires $\lambda(T^\sigma\cap\lambda S)\supset W$ and $V^\sigma\subset\lambda S$. Moreover all of $S^\sigma/U^\sigma$ must be detected by pairing against the radical of $U^\sigma$. If $r=0$ this implies $S^\sigma\cap(\lambda T+ZS)\subseteq U^\sigma$ by taking orthogonals. The assertion that $3S^\sigma=0$ would require further hypotheses and fails for the displayed example with trivial action.

For the proposed parameters $u-v=I_L-1=f+2+\nu$, $\dim W=f-1$, $r=0$ and $b\le(3+\nu)/2$ with $\nu=1$ or $3$, the upper and lower values coincide. Thus $e=0$, $b=(3+\nu)/2$, and all the equality requirements apply if there is no new rank over $L$.
