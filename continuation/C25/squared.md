# C25. Two simultaneous rational cube tests for a vanishing skew digit

Use [C12/transfer.md](../C12/transfer.md) §§7–8 and [crossratio.md](crossratio.md), in the first cyclotomic row with full rotation image. Write $F=\mathbf Q(\zeta),\ \lambda=\zeta-\zeta^2$, $Y=\bar X$, $H,Z$ rational, $X^3+Y^3=H^3+Z^3$, with $Z=1$ unless indicated. We use the same nondegenerate open as [cyclotomic.md](cyclotomic.md). Put $K=N(X^3-H^3)/Z^6$, $b=[(Z^3-X^3)/(X^3-H^3)]$ and $\gamma=-[K]$. The hypothesis $\gamma\ne0$ is important. Write $N$ for the norm to the rationals.

## 1. The two rational conditions

Define $A_j=N(X-\zeta^jH)$ and $B_j=N(X-\zeta^jZ)$, with indices modulo three. Vanishing of the entire skew digit on the rotation kernel is equivalent to existence of $i,k$ with
$$
   \frac{A_{i+2}}{A_{i+1}},\ \frac{B_{k+2}}{B_{k+1}}\in\mathbf Q^{\times3},
         \qquad [F_{ik}]\in\langle b,\psi\rangle .                    \tag{89}
$$
Here $F_{ik}$ is the cross-ratio (82). In fact $A_0$ **of (130)** is $[N f(H/X)]$, where $f(t)=(1-\zeta^2 t)/(1-\zeta t)$. Adding $R_0$ of (75) gives $[N f(Z/X)]$. Shifting either argument by $\zeta$ adds $[K]$ to its norm class since $\varphi(\zeta t)-\varphi(t)=[1-t^3]$. The two restrictions to the rotation kernel vanish precisely if both rational classes belong to $\langle[K]\rangle$, by the signed decomposition and the coprime degree of $F/\mathbf Q$. This gives the two unique indices in (89).

Their choice also ensures $[F_{ik}]$ has norm zero as a cube class. Thus the negative summand in (82) vanishes, and the remaining positive test is exactly as stated. In particular one must retain $b$ in the span here, since the indices selected by the two norms have already been fixed. Equivalently, to test for membership in $\langle\psi\rangle$ alone one can shift both indices together again.

## 2. Hesse coordinates

Rotate $X$ by a power of $\zeta$ and $Y$ by the inverse, translating the two indices together, and if necessary interchange $X,Y$, negating them. Thus in (89) the possible normalized pairs are $(0,0)$ and $(-1,1)$. In the chart (84) of [hesse.md](hesse.md), using its homogeneous representative for $X,Y,H,Z$, the six squared distances are
$$
 \begin{aligned}
 (A_0,A_1,A_2)&=3\bigl(N(wV),N(vU),N(uW)\bigr),\\
 (B_0,B_1,B_2)&=3\bigl(N(wU),N(vW),N(uV)\bigr).
 \end{aligned}
$$
For the second line use $N(X-\zeta^jZ)=N(Y-\zeta^{-j}Z)$. The two subscripts zero follow from $X-H=\lambda wV$ and $Y-Z=(1-\zeta^2)wU$, and the others follow from §2 of hesse.md.

Subtraction in cube classes now gives the equivalent pair of rational conditions
$$
    N(uU/vV)\in\mathbf Q^{\times3},\qquad
   \begin{cases}
      N(UVW)\in\mathbf Q^{\times3},&i=k=0,\\
      N(uvw)\in\mathbf Q^{\times3},&(i,k)=(-1,1).
   \end{cases}                                                       \tag{90}
$$
Indeed for the first case $[N(u/v)]=[N(U/W)]=[N(W/V)]$, and for the second $[N(U/V)]=[N(w/v)]=[N(v/u)]$. In either case the complementary product in (90) is a noncube by (85) and $\gamma\ne0$.

The [exact check](squared.py) verifies all six squared-distance identities on 1,331 integer triples and the two class equivalences on all 729 scalar assignments each. The primitive search of height 60 in these coordinates gives no nondegenerate hit, as recorded in [the log](squared.txt). This is only a bounded test.

## 3. Aligned restriction at three

Assume now $Z=1, H=h\equiv1\bmod 3$ and use [aligned.md](aligned.md) §1 to normalize $X=1+\alpha$ with $d=v_3(\alpha)\ge1$, where $v_3(3)=1$. This normalization may differ from that of §2. We have
$$
       N f(H/X)-1=-\frac{\lambda H(X-Y)}{N(X-\zeta H)} .
$$
The denominator has valuation one. Thus the difference has valuation $v_3(X-Y)-1/2$, and the same holds for $Z$ in place of $H$. The valuation $v_3(X-Y)$ is half an odd integer at least $3/2$. If it equals $3/2$, then $d=1$ or $3/2$, so $v_3(K)=2d+2$ is four or five. Neither norm is then a cube and no shift by $K$ can help. Consequently (89) requires
$$
                         v_3(X-Y)\ge 5/2 .                          \tag{91}
$$
When (91) holds both unshifted norms are local cubes. If either selected index is nonzero then $K$ must be a local cube, which gives (86) of aligned.md. In particular depth $d=3/2$ is excluded. At $d=1$ the surviving parameters have $v_3(h-1)=1$ by the trace equation, since the real part of $\alpha$ has valuation one. The class $b$ is unramified or zero because $v_3(X^3-Y^3)\ge7/2$ and $v_3(1-X^3)=2$. The unshifted $F_{00}$ has unit depth $1/2$, hence $\psi$ must ramify at three there by (89).

## 4. Local rotations and ramification

Keep the two norm conditions of (89). At every tame place of $F$ take the ordinary local cube classes
$$
   P=[A]=[Z^3-X^3]=[Y^3-H^3],\qquad
   Q=[B]=[X^3-H^3]=[Z^3-Y^3],\qquad U=[F_{ik}] .
$$
Then $U$ belongs to the span of $P,Q$ whenever their span is nonzero, and **if $i\ne k$ all three classes span dimension at most one**. In either choice of indices, $U$ can ramify only where $H^3/Z^3\equiv1$. When $i\ne k$ it can ramify only where $H/Z\equiv1$, and it is zero wherever $\gamma$ ramifies.

Here are the details. The two cube conditions give
$$
 \begin{split}
     \varphi(\zeta^i H/X)&=\varphi(\zeta^{-i} H/Y),\\
     \varphi(\zeta^k Z/X)&=\varphi(\zeta^{-k} Z/Y).
 \end{split}                                                       \tag{92}
$$
Write $z=[\zeta]$. If $w\equiv\zeta^r$ in the residue field, then
$$
                 \varphi(w)=2z+r[1-w^3]
$$
by the shift identity and $f(1)=-\zeta^2$. This applies also to residual characteristic two.

First suppose $Q$ ramifies. Then $X/H\equiv\zeta^a$ and $Y/Z\equiv\zeta^b$ for some $a,b$. Indeed each difference of cubes with order prime to three has summands of equal order and equal leading cube. If $v(H)\ne v(Z)$, then $P=0$ by the strict dominance in $Z^3-X^3$, and the two opposite terms $\varphi(\zeta^{-i}H/Y),\varphi(\zeta^k Z/X)$ are unramified. The ramification of $Q$ in (92) now forces $a=i,b=-k$, hence $U=0$ by (92).

If $H,Z$ have equal order and $H^3/Z^3\not\equiv1$, the same opposite terms are still unramified, so $a=i,b=-k$ and $U=0$. Moreover for $t=H/Z$ and $e=k-i$ we get $\varphi(\zeta^e t)=\varphi(\zeta^e/t)=2z$, replacing arguments by ones with the same residue and using that all the linear factors are units. By $\varphi(1/w)=z-\varphi(w)$ also $\varphi(\zeta^{-e} t)=2z$. For $e\ne0$ this forces $[1-t^3]=0$ by the shift identity, hence $P=0$.

It remains to examine the common cluster. Write $H/Z\equiv\zeta^l$. Both $X/Z$ and $Y/H$ reduce to cube roots of unity. Then (92) gives exact **local class equations**
$$
  (i-a)Q=(-i-b+l)P,\qquad
  (k-a-l)P=(-k-b)Q,\qquad
              U=(i-a)Q-(k-a-l)P .                                  \tag{93}
$$
Independence of $P,Q$ forces $a=i,b=-k,l=i-k=k-i$, hence $i=k,l=0$. When $P=0$ we get $U=0$. When $P=Q\ne0$, (93) gives $b=a+l+i=a+l+k$, hence $i=k$ and $U=l Q$. When $P=-Q\ne0$, it gives $a+b=l=-l$, hence $l=0$ and $\gamma=0$. These are all cases. If only $P$ ramifies, interchange $H,Z$ and $i,k$, exchanging $P,Q$ up to signs and negating $U$.

If neither of $P,Q$ ramifies then none of the four $\varphi$ terms in (92) ramifies. Indeed at a unit argument reducing to a cube root of unity this follows from the displayed local shift identity. At every other argument the quotient is a unit. The unit classes span a line at a tame place of $F$. This concludes the proof.

In the aligned range of §3, if $i\ne k$ then $\gamma$ is locally zero at three by (86), and in the opposite range $H/Z\equiv-1$, $v_3(X/Z)\ge1$, both $P,Q$ vanish there. To conclude that $b,\gamma,U$ span at most one dimension at three in the aligned range, one must also compare $b$ with $U$. For $d\ge2$, $v_3(h-1)\ge d$, so $[F_{00}]$ is unramified for $d=2$ and zero for $d>2$, by [aligned.md](aligned.md) §1. If $d>2$ then (82) gives $U\in\langle b\rangle$. At $d=2$, write $X=1+9t$ with $t$ a unit. The local cube condition (86) is $N(t)\equiv1\bmod9$. It does **not** by itself imply that $t/\bar t$ has trivial grade one. Thus at present the all-place conclusion has the proviso $d\ne2$ or $b$ unramified at three. In all those cases if $i\ne k$ and $U\notin\langle b\rangle$ globally, (89) implies the three rotation characters have everywhere cyclic local image over $F$. Without this proviso the statement still holds away from three.
