# C06 AH. Old local conditions with $c$ fixed and $M$ varied last

Use the reflected $d=-2$, $h=0$, $U=[-9]$ setup. Here $u,U$ are globally independent and $v_3(u)=2\bmod3$. The rational ordinary character $w$ is ramified at three. This note concerns the two-stage design with an actual branch class and second entry $p$ selected before $M$. It assumes $\gamma$ fixed with the stated old profiles. It supplies the local and index inputs for the second step. It does not prove the global first stage, scalar cuts, Frobenius variation or global simultaneous lower assertion.

Write $T=M-u,\ M_0=M+U$. Write $W(t)$ for the scalar CM condition in a field containing $\zeta$, and $X(t),Y(t)$ for the sign and ordinary conditions in the base. At a nonsplit place let
$$
    C_M=\operatorname{cor}_{K_v/k_v}W(M+w)
$$
on the sign side. At a split place this denotes the sum of the conditions on the two labels $M+w,M-w$. These conventions use the opposite isogeny, as in reversebridge following the axis cochain calculation. The local conditions are
$$
       c\in X(T),\quad \gamma\in Y(T)\cap Y(M_0),\quad
       \gamma+c\in W(M+w)
$$
over the two components, with $\gamma-c$ on the other one. Given local representatives of these tops, the freedom in the sum of the axis lower entries is $X(M_0)+C_M$. Thus if this is the whole sign space, any fixed actual branch lift can be matched locally. At the places above three we can say more.

## 1. Rational and cubic completions

Use $f$ copies of $\mathbf Q_3$ and $f$ copies of $F_0=\mathbf Q_3(\sqrt[3]3)$, with $f\ge4$ prime to three. Take $c=\gamma=0$ locally at all these places. The local branch top $(-w,0)$ has a lift with $p=q'=0$ by the $c=0$ calculation of [C27/fixedbranch.md](../C27/fixedbranch.md) and [C08/donor.md](../C08/donor.md). The possible $p$ entries at the rational place are contained in the full two-dimensional sign space. At $F_0$ they are contained in $P_X=X(0)$, the two-dimensional space of classes of units of $\pi$-depth at least two, for $\pi=\sqrt[3]3$. Indeed $P_Y$ is full there by the cited calculation, so the opposite second projection $P_Y^\perp$ is zero. In each case the sign comparison below is with the difference from the zero representative of the exact top. At zero paired tops take the initial axis representatives to be zero as well.

The following table gives the local data. The last two columns are the dimensions of $X(M_0)$ and $X(T)$.

| completion | number | $M$ | $d_0$ | $d_T$ |
|---|---:|---|---:|---:|
| $\mathbf Q_3$ | $1$ | $u$ | 2 | 0 |
| $\mathbf Q_3$ | $2$ | $-U$ | 0 | 1 |
| $\mathbf Q_3$ | $f-3$ | $-U+[4]$ | 1 | 1 |
| $F_0$ | $f$ | one of $\pm[4]$ different from $u$ locally | 1 | 1 |

The dimensions follow from [C07/result.md §4.1](../C07/result.md) and [C08/mwlocal.md](../C08/mwlocal.md). At $F_0$ one has $U=0$, $u$ a multiple of $[4]$. At every one of the displayed places **$C_M$ contains the full possible difference in $p$**.

For the rational places put $j=2\zeta+1$, $j^2=-3$. A unit representative of $M+w$ after removing the valuation and choosing the residue sign is of the form
$$
                 D=j^n(1+bj+O(j^2)),\qquad n=1,2,\quad b\ne0\bmod3 .
$$
All the indicated $M$ have nonzero valuation modulo three. The nonzero grade-one digit is supplied by the ramified rational $w$ on restriction. Torsion gives the norm $2M$ of nonzero valuation. For a second value take the small root $X$ of $X(1-X)=D$; the sign of the product is immaterial since $-1$ is a cube. Then $1-X$ represents a scalar class. For $n=2$ its norm starts with $1-2j^2$. For $n=1$,
$$
              1-X=1-j-(b+1)j^2+O(j^3),
$$
so its norm has grade-two coefficient $-2b-3\ne0\bmod3$. In both cases the norm is a noncube unit of $\mathbf Q_3$. This supplies both sign dimensions.

For $F_0$ put $\theta=j/\pi$, so $\theta^2=-\pi$. The classes of $[4]$ and $w$ on the quadratic field have depths eight and seven respectively by [AC](sextic.md). Choose a representative $D$ of $M+w$ with $v_\theta(D-1)=7$. Again torsion gives $2M$, of depth eight. There is a square root $S$ of $1-4D$ with $S/j$ a principal unit, since $(1-4D)/j^2=1+O(\theta)$. We have
$$
              v_\theta(S-j)=7-3=4,\qquad
              H=(-1+S)/2=\zeta+(S-j)/2 .
$$
Then $H(1+H)=-D$, so $H$ is a scalar value. Its norm has grade four, since $\zeta$ has norm one and conjugation fixes the leading grade-four residue of $H/\zeta-1$. Together the two norms span all of $X(0)$. This proof uses the ramification of the original $w$ at three, including either orientation and any unramified component.

For a variant increasing only the total $T$ dimension by one, replace one rational row of type $(1,1)$ by $M=[4]$, with $(d_0,d_T)=(1,2)$. Then $C_M$ contains the nonzero unit $2M$ and $X(M_0)$ contains the nonunit $M_0$, which together still cover every $p$. The union is essential here. The alternative $M=0$ does not give this argument.

The finite enumeration in [paired.py](paired.py) independently checks the small fields. It uses the relation $\theta^{2m}=-3$ for $m=1,3$ and all units through grade $3m$. When $H,1+H$ are both units it enumerates every residue of $H$. For a positive valuation $n$ of one of them it suffices, in addition to the torsion class, to use the other unit factor. It obtains these by the small root of $X+X^2=D$ with $D$ in the label class and $n$ from 1 to $3m$. Larger valuations give the trivial unit class and negative valuations reduce by inversion. The unit-class coordinates use grades prime to three below $3m$ and grade $3m$ itself, together with valuation. The local scalar dimension is also checked by the computed sets of cardinality $3^{m+1}$. The sign projection uses the norm, and the tuple in [paired.txt](paired.txt) records $(d_0,d_T,\dim C_M,\dim(C_M+X_0),\dim(C_M+X_0+P_X),\dim(W\cap H_{\rm ord}),\dim(W\cap H_{\rm sign}))$.

## 2. Old sites away from three

At the original split places where $w$ ramifies, use the orientations of [C07/result.md §4.3](../C07/result.md). The following checks explain why a branch lift chosen independently of $M$ is allowed.

* For $u=\pm w$, take $M=0$, $\gamma=0$, $c=\pm w$ as there. The paired lines on $w,-w$ give the ramified line of $w$. The omitted label $U$ is unramified, so its sign condition is the unramified line. Their sum is full.
* For $u=-U$ with $U\ne0$, use $M=w+U$, $T=M_0=w-U$, $c=\gamma=\pm T$. The two paired labels are $-T,U$. Their lines already span the full sign space. The nonzero paired top is on $-T$, the other is zero.
* For $u=-U=0$, take $M=w$ and $c=\gamma=-w$. The two paired labels are $-w,0$, furnishing the ramified and unramified lines. Again their sum is full.

At an auxiliary split $r$ place with $w=u=-U\ne0$ unramified, take the ramified $c=T=-\gamma$ in the first component and put $M=c+w$. Then $M_0=c$. The two paired labels are $c-w,c$, with tops $\gamma+c=0$ and $\gamma-c=c$ respectively. The branch top qualifies by the two columns $(c,0),(U,c)$ since $(-w,-\gamma)=(U,c)$. The paired lines span the full sign space. Crucially, **neither $\gamma$ nor $c$ separately qualifies on the first paired label**, although their sum does. Use repetitions as required for the first-stage reciprocity sums.

At further split sites with $w=\gamma=u=0$ and ramified $c$, take $M=c$ or $-c$. Both paired labels equal $M$ and the companion condition holds. If $U\ne0$ the omitted line of $M+U$ completes the paired line to the full sign space. If $U=0$, the possible $p$ for the zero branch top are on the line of $c$. The opposite paired tops $c,-c$ admit opposite local representatives and opposite second entries, cancelling in the sum with $wc=0$. The allowed changes include the line of $c$, as needed. At an inert $c$ prime with $w=\gamma=0$ and $M=c$, the omitted sign condition alone is full.

At further good sites with unramified profiles the unramified comparison is unchanged. If the final $M$ adds a new good split ramified site with $c=\gamma=0$ locally, the paired sign lines of $M+w,M-w$ span the full sign space if $w\ne0$ there. If $w=0$ the omitted sign line completes them if $U\ne0$. When $w=U=0$ the paired and omitted sign lines coincide; impose the zero reading of the unramified $p$ in this case. At a new inert $M$ site the ordinary hypotheses on $w,\gamma$ and the sign hypotheses on $u,U$ should be checked in the terminal prescription. The ramified omitted line has full sign dimension there.

At any extra ramified $\gamma$ site with $w=u=U=0$, the orientation $M=c=-\gamma$ gives paired tops $0,c$ and labels $c,c$. For this site the projected first branch sign line and the two axis sign lines coincide. It is therefore necessary to check the reference representatives as well as their freedom. This site is treated separately below.


For this remaining site, use the explicit reference of [C08/result.md, Globalizing the character](../C08/result.md). The two nonzero tops are opposite on identical labels, so one can take opposite torsion representatives and cancel their second entries, with zero second entry for the zero top. The branch class $(0,c)$ is the second column since $U=0$ locally. Its reference lift gives $p=0$ as in [C07/result.md §4.3](../C07/result.md) and the type $r$ calculation in reverseconic. Thus the sum vanishes for the references. The entire first projection of the opposite branch at this site is on the line of $c$, by the split ramified-plane formula with $U=0$. Hence any other branch lift is still covered.

## 3. Indices and the ray of $M$

The total degree of the field prescription is $4f$, prime to three. Use polynomial approximation for the stated completions and the desired old split copies at non-three places, with the usual totally imaginary archimedean specification. The branch scalar index is
$$
                    -1-f/2+f/2+1=0
$$
including the single inert $c$ site. Before a final inert $M$ prime use the unramified conditions there. The two indices are then
$$
 I_0=-1-2f+(f-1)+f+1=-1,\qquad
 I_T=-1-2f+(f-1)+f+1=-1 .
$$
Here $f-1$ is the sum over the rational places of either dimension in the table, $f$ the sum over the pure cubics, and the final $+1$ the contribution from the inert $c$ prime on $M=c$. These formulas presume no other index-changing inert site. Split auxiliary sites including split ramified changes of $M$ contribute zero. A terminal inert $M$ prime of simple ramification raises both indices to zero. In the single-row variant at the end of §1 only $I_T$ rises by one instead.

If the final $M$ prime is to have zero $w$ reading, the old sum $\sum \operatorname{inv}(M\cup w)$ can be made zero using $f\ge5$ prime to three. In the $f-3$ repeated rational rows one may use either $M=-U+[4]$ or $-U-[4]$ without changing any of the proofs or dimensions. Since the rational $w$ is ramified it has nonzero reading on $4$, and two independent signs suffice to give every trit. This adjustment must precede other choices depending on those local $M$ classes, and later changes must preserve the sum or be compensated. One may alternatively use a split auxiliary place with $w$ nonzero unramified, $c=\gamma=0$ and $M$ ramified. The two paired sign lines then span the full sign space as above. The $\gamma$ sum is automatic if $\gamma$ is everywhere in the old omitted condition, since $M_0\cup\gamma$ is locally zero there by the torsion sign class and $U\cup\gamma$ has zero global sum with unramified data outside the old set.
