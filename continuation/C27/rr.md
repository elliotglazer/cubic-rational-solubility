# Transferring arbitrary inert counts with a common array of shifts

This is a conditional analytic lemma for the Riemann–Roch proposal of C06, C07, C08. The finite mask argument was also found independently by C08. The conditions on the existence of the array, the arithmetic at its fixed support and the success criteria for its rows are essential assumptions here.

## 1. The finite array

Use the notation of [C07/affine.md](../C07/affine.md). Fix a nonempty set of rows $x\in\mathcal X$ and a constant $\delta>0$. Let $r$ be fixed, $m$ a large integer and $\mathcal A=[m]^r$. For each $(x,g)\in\mathcal X\times\mathcal A$ take $J$ multipliers $t_{x,g,j}$ in the quadratic algebra. For each $\ell\in\mathcal A$ take $A$ shifts $d_{\ell,a}$ in that algebra. The desired array has
$$
 [H(t_{x,g,j}d_{\ell,a})]=H_x+\sigma_{\ell,a}                         \tag{R1}
$$
as cube classes. Search over one large $v$. The inputs at that entry are
$$
  t'=t_{x,g,j}d_{\ell,a},\qquad v'=v/d_{\ell,a}.
$$
Consequently $G(t'v')=G(t_{x,g,j}v)=G_i(v)$ depends on $i=(x,g,j)$ alone and $P(v')=P_b(v)$ on $b=(\ell,a)$ alone. The class $c$ is $H_x+\sigma_b-[P_b(v)]$. At every successful prime $P_b$ assume **at least a fraction $\delta$ of all rows $x$ are permitted**, possibly depending arbitrarily on $b,v$. For example this is the conclusion needed from the uniform affine perturbation of a high rank Boolean quadratic system at each fixed $b,v$. No relation among these permitted subsets for different $b$ is used.

There are $r$ positions, each with $m$ inert marker primes. At position $u$ the $G_i$ valuation is congruent to one at the marker $g_u$ and zero at all others. The $H,P$ valuations agree and are congruent to one at $\ell_u$, zero at all others. They can be positive everywhere with the $G$ orders greater, as in [C06/inert.md](../C06/inert.md) §2. Thus $c$ is trivial there, while $M$ has valuation $v(G_i)-v(H)$ modulo three. The number of new scalar activations is exactly
$$
                    2\,\mathrm{dist}(g,\ell).                      \tag{R2}
$$
This uses only the indicated local classes. The actual powers and the product class of each $P_b$ must be compatible with its own input patch. The fresh inert count is observed in $G_i$ outside the markers. If it is even and at most $2r$, any such count can be complemented to $2r$ by (R2). A fixed odd parity can be treated by subtracting its fixed offset first.

For every good $i$ allow an arbitrary required distance $d_i\in\{0,\ldots,r\}$ determined after seeing $v$ and the complete $G_i$ data. More generally one may specify the exact subset $S_i$ of coordinates where a difference is needed. Goodness and these requests must be independent of the choice of $b$. We allow an exceptional subset of at most fraction $\eta$ of the fiber $\ell_{S_i^c}=g_{S_i^c}$ to be forbidden in addition, also determined by $i,v$.

## 2. Missing masks cost little

For fixed $v,x$, call a mask $g$ represented if some good $i=(x,g,j)$ exists. Choose any one such $i$ and its request. Let $D_x$ be the set of $\ell$ meeting none of the requests at this $x$. If a fraction $e_x$ of the masks are unrepresented, then
$$
 \frac{|D_x|}{m^r}
 \ \le\ e_x+\sum_{S\in\mathcal S}(\eta+|S|/m),                      \tag{R3}
$$
where $\mathcal S$ is the list of allowed difference subsets. For distances alone take $S=\{1,\ldots,d\}$, giving $(r+1)\eta+r(r+1)/(2m)$ for the sum.

Indeed take any represented $g\in D_x$, with requested set $S$. In its fiber every member of $D_x$ must be exceptional or agree with that $g$ in at least one coordinate of $S$. Thus at most fraction $\eta+|S|/m$ of the fiber is in $D_x$. Summing over fibers containing such a $g$ and then over $S$ proves (R3), including $S=\varnothing$. This argument does not assume the requests at different masks are independent.

Call $\ell$ bad if at least fraction $\delta$ of the $x$ have $\ell\in D_x$. At any other $\ell$ every successful $P_b$ has a permitted row with a good matching request. Writing $b_0(v)$ for the fraction of bad $\ell$, we obtain
$$
 b_0(v)\le\delta^{-1}\left(\mathbb E_x e_x+
                  \sum_{S\in\mathcal S}(\eta+|S|/m)\right).          \tag{R4}
$$

## 3. Weighted estimates

Use [C08/maynard.md](../C08/maynard.md) §§1–4 with all $h=|\mathcal A|(|\mathcal X|J+A)$ forms $G_i,P_b$ and the **unconditioned** additive model. Assume the forms are pairwise nonproportional irreducible cubics, with all original bad places, exceptional denominators, resultants, the small primes and any prescribed markers treated in one compatible patch. Each $P_b$ is a relative norm plane as in [oneprime.md](oneprime.md), with precisely the prescribed fixed ideals and compatible product condition. Use the positive-polynomial comparison [fulllevel.md](fulllevel.md) (9) with fixed tolerance $1/2$. Set $Y=X^n$ and take $R=Y^\alpha$, $z=Y^\beta$ with
$$
    2\alpha+C s\beta<\theta,\qquad \alpha/\sqrt h<\beta,
$$
where $\theta$ is below the common available level. Take $s$ sufficiently large and $\beta=b_*/s$ with $b_*>0$ absolute and sufficiently small. All groups can be made arbitrarily large by increasing $J$ and taking $A=|\mathcal X|J$. State expectations $\mathbb E_*$ with the nonnegative squared Maynard polynomial $\mathcal L^2$ and the original smooth weight, normalized by their sum. All large-$h$ errors below are in the order of limits of C08, with the final finite patch enlarged as necessary after the array and $X$ taken large last.

For each group $(x,g)$ the count of rough $G_i$ has mean asymptotic within fixed factors to
$$
   \mu_G=e^{-\gamma_{\rm E}}\frac{\alpha}{4\beta}\frac{J}{h}\log h .
$$
Its probability of falling below $\mu_G/2$ is $O(\exp(-c s\log s))+o_h(1)$ by C08 (9). If extra exclusions are imposed suppose the expected number of rough but excluded rows per group, **averaged over the groups**, is at most $\epsilon\mu_G$. Markov gives
$$
      \mathbb E_*\mathbb E_x e_x\ll
           \exp(-c s\log s)+\epsilon+o_h(1).                        \tag{R5}
$$
Only an average over $g,x$ is used. There is no union bound over $m^r$.

For each $\ell$ write $N_\ell$ for the number of actual single-prime successes $P_{\ell,a}$. Then with $\mu_P=\alpha(A/h)\log h/12$,
$$
    \mathbb E_*N_\ell\gg\mu_P,\qquad
    \mathbb E_* N_\ell^2\ll \mu_P^2/\beta^2                         \tag{R6}
$$
for sufficiently large $h$. The constants are absolute under the stated product normalization. For the second bound dominate by the count of rough successes and apply C08 (9) and its variance estimate to that group. The first bound uses only individual prime detections. On the event $P_b$ is prime one has $\mathcal L=\mathcal L_b$. The conditional expectation of $\mathcal L_b^2$ in the model conditioning on $P_b$ unit at good primes in the weight is exactly the one of C08 (5). Divided by the unconditioned second moment, it is asymptotic to
$$
              c_b\alpha(\log Y)(\log h)/(4h)
$$
up to the stated successive errors. The intrinsic single-prime density in the patch is $1/(3c_b\log Y)$ before the fixed tolerance. To check this identity use C08 (4) and oneprime §2. The plane unit product through $Y$ is asymptotic to $e^{-\gamma_{\rm E}}/(c_b\log Y)$. The ambient unit product is asymptotic to $e^{-\gamma_{\rm E}} C_S/\log Y$ by Mertens in the cubic field, the discrepancy between base and absolute norm cutoffs on higher degrees being negligible. The ratio gives $\mathfrak S C_S=1/c_b$. All fixed primes are omitted on both sides. Thus (9) of fulllevel applied to the **nonnegative** $\mathcal L_b^2$ yields the lower bound after summing over $a$. The additive error there is negligible for each fixed finite array. In particular no common Chebotarev density loss depending on $m$ or the degree may be inserted here. The product class is already enforced by the fixed patch.

## 4. Choosing the shifts

Pointwise Cauchy in $\ell$ and then Cauchy in the weighted input give
$$
 \mathbb E_*\mathbb E_\ell 1_{\ell\ {\rm bad}}N_\ell
 \le (\mathbb E_* b_0)^{1/2}
                (\mathbb E_*\mathbb E_\ell N_\ell^2)^{1/2}.
$$
Hence whenever
$$
 \exp(-c s\log s)+\epsilon+
       \sum_{S\in\mathcal S}(\eta+|S|/m)+o_h(1)
                          \ll_{\rm small} \delta\beta^2              \tag{R7}
$$
with a sufficiently small absolute implied constant, (R4)–(R6) leave positive weighted prime mass at good $\ell$. Any one success there suffices. In particular $r=O(s)$ and $\delta\ge\exp(-O(s))$ are permitted. First fix $s$ large, then $m$ sufficiently large and $\eta,\epsilon$ sufficiently small. Take $\alpha$ below all required power levels and then $J$ large. The logarithm of $h$ must dominate the group count, which may itself be arbitrarily large. All lists are finite before the final analytic limit.

The same proof allows weights for a finite list of requests at each represented $g$. To cover each request one may union bound the (R3) error, counting missing $g$ only once if every represented $g$ supplies the whole list. More generally for a set of bad $\ell$ defined by failure of **one** of several such covering statements, sum their bounds. If the forbidden set depends on $a$ beyond the $\ell$ symbol, an estimate on just its marginal size in $a$ does not suffice for (R6). Additional grouping of the shifts with distinct copies at each finer symbol is one way to address this.

## 5. Limitations

The lemma proves the transfer of the inert count conditional on (R1), the local and prime hypotheses and the mean exclusion bound. In particular it does not construct the simultaneous Riemann–Roch points, prove the base change preserves all old scalar groups, or give a global lower correction. If the field itself depends on $h$, the comparison exponent and the exclusion parameters used to choose $h$ must be uniform in that extension. Errors which merely affect the last height threshold may depend on the final field. A candidate based on (R1) must also check that all different prime forms have distinct projective directions and that the simultaneous common patch has positive density.
