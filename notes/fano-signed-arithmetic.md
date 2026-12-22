# Arithmetic consequences of the signed Tate model

Assume (4) and (5) of fano-signed-cover.md. Write $D=1+3u^2$, $B=2-3u^2$, $x=x_0=9uz^3$. Then
\[
 Y+\bar Y=-D^3-3Bx,\qquad Y\bar Y=x^3,\qquad X=-x.
\]
The associated cubic extension $E(\sqrt[3]{Y})$ is $EL$ for a cyclic cubic $L/\mathbf Q$ (allow the trivial split algebra). Indeed $\bar U=x/U$ on the root $U$ extends conjugation and commutes with multiplication of $U$ by $\zeta$.

## 1. Three is completely split

Write $a=v_3(u)$, $d=v_3(D)=v_3(B)=\min(0,1+2a)$, $m=v_3(x)=2+a+3v_3(z)$. Set $D'=D/3^d$, $B'=B/3^d$, $x'=x/3^m$, $y_0=Y/\lambda^{3m}$, with $\lambda^2=-3$. Thus $y_0$ is a unit in $\mathbf Q_3(\lambda)$, $N(y_0)=x'^3$ and $x'\equiv1\bmod3$ by reduction of a unit norm. We have $m\le2d$ since otherwise the trace term $-D^3$ is strictly dominant and has valuation $3d<3m/2$.

For $r=2d-m>0$, $\lambda^{3m}(y_0+(-1)^m\bar y_0)=-D^3-3Bx$ yields
\[
 v_\lambda(y_0+(-1)^m\bar y_0)\ge\min(3r,2+r).
\]
In particular $m$ is odd. If $r=1$, then $a\ge0$ since $m\equiv2d\bmod3$ for $a<0$, and $D'^3+B' x'\equiv0\bmod3$, improving the bound. Hence $y_0-\bar y_0\equiv0\bmod\lambda^4$. Since $N(y_0)\equiv1\bmod9$, $y_0\equiv\pm1\bmod\lambda^4$, a cube by the logarithm on $1+\lambda^2\mathcal O$.

For $m=2d$ use $t=Y/3^{3d}$. If $a\ge0$, then $a\equiv1\bmod3$, so $D'\equiv1$ and $B'\equiv2\bmod27$. We get $\operatorname{Tr}(t-1)\equiv0\bmod9$ and $N(t-1)\equiv x'^3+2+6x'\equiv9\bmod27$. This is impossible: valuation two of the norm means $t-1$ is three times a unit whose trace is nonzero modulo three. If $a<0$ set $u_0=3^{-a}u$, $K=3^{-1-2a}/u_0^2$, $w=x'/u_0^4$, $t'=t/u_0^6$. Then $w$ is a cube congruent to one modulo nine, and
\[
 N(t'-1)=w^3-3w+2+3K(1+2w)+3K^2+K^3.
\]
The first three terms give a multiple of $81$. If $v_3(K)=1$ the last three terms are each $27$ modulo $81$ since $K/3\equiv1\bmod3$. Otherwise $v_3(K)\ge3$. Thus $t'\equiv1\bmod\lambda^4$, also a cube. This proves the claim without assuming anything about the local action at three in the fivefold.

## 2. Other primes

Every denominator prime of $u$ splits in $L$. For $\ell\ne3$ and $v_\ell(u)<0$ divide the equation by $D^3$ in trace and $D^6$ in norm. With $T=Y/D^3$, $w=x/D^2$, one has
\[
 T+\bar T\equiv-1+3w,\qquad T\bar T=w^3,\qquad
 w\equiv (z/u)^3
\]
in reduction for integral $w$. For a unit $w=v^3$ in the residue field, the two roots of the reduced polynomial are cubes: if $a+b=-1$ and $ab=w$, then $a^3+b^3=-1+3w$. The quadratic for $a,b$ splits over the residue field of $E$ when $a^3$ is known there, except possibly with $a^3=b^3$ and conjugate $a,b$; in that case the common root squared is $w^3$, hence is itself a cube. When $v_\ell(w)>0$ one root reduces to $-1$; the norm gives the other. When $v_\ell(w)<0$, the trace has valuation at least $v_\ell(w)$ and the norm valuation $3v_\ell(w)$. Both roots thus have the same integral valuation $3v_\ell(w)/2$ and after rescaling by a cube their residues square to a cube. In all cases the result follows by Hensel.

An inert prime away from three cannot ramify in a cyclic cubic by tameness. At a split prime $\ell\ne3$ with $u$ integral, $D$ a unit, the same valuation analysis for $v_\ell(x)\ne0$, and the unit norm for $v_\ell(x)=0$, show no ramification. For $d=v_\ell(D)>0$ the numerator $B$ is a unit. The three terms of the trace and norm force $v_\ell(Y)$ to be divisible by three unless
\[
 v_\ell(x)=3d,\qquad 1+81u(z/D)^3\equiv0\bmod\ell.
\]
Indeed if $v_\ell(x)<3d$ the trace has valuation $v_\ell(x)$, and if $v_\ell(x)>3d$ the trace has valuation $3d$. In either case unequal root valuations are that of the trace and its complement to $3v_\ell(x)$; equal valuations are multiples of three automatically. The same applies in the absence of cancellation. Since $u^2=-1/3$ in reduction, $[u]=[3]$ in the cube-class group. Cancellation therefore requires $3$ a cubic residue modulo $\ell$.

## 3. Trace form

Over $EL$ put $U^3=Y$, $V=X/U$, so $\bar U=-V$. The Fourier expressions
\[
  \alpha_i=\frac{\zeta^i V-\zeta^{-i} U+s^2-1}{-3sZ}
\]
are fixed by conjugation, hence in $L$, and permuted cyclically. From §6 of fano-signed-cover,
\[
 \operatorname{Tr}_{L/\mathbf Q}(\alpha^3)=1,\qquad
 N_{L/\mathbf Q}(\alpha)=-1/(9u^2),\qquad
 \operatorname{Tr}_{L/\mathbf Q}(\alpha)=D/(3uz).
\]
This uses no adjoining of $\sqrt[3]3$. References to conjugates in the split case mean the three entries.

## 4. Branch count on a curve

If a geometrically integral curve over $\mathbf Q$ carries this solution with $u$ nonconstant, pass to its smooth projective normalization $B_0$. The calculation of §2 in residue characteristic zero, applied to its places, shows the geometric cyclic cover can ramify only over $s=\pm1$, with the cancellation above. Each closed branch point then contains $E(\sqrt[3]3)$ in its residue field, since $u^2=-1/3$ and $3$ is a cube there. Thus the total geometric number of branch points is $r=6n$ and $\deg(u)\ge3n$. If $r>0$, Riemann–Hurwitz gives $g(\widetilde B_0)=3g(B_0)-2+6n$. If $B_0$ has genus zero and a rational point, geometric unramifiedness gives a constant cyclic extension. These are restrictions only, not an exclusion of the branched case.
