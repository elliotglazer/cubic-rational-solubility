# The local contribution at three for the six Steinberg functions

Use C14/linking.md (2)–(3) in the coherent frame of C29/generic.md. Write
$K=\mathbf Q_3(\zeta)$, $\delta=\zeta-\zeta^2$, $v(\delta)=1$, $a=[\zeta]$. Normalize the global root $u$ by $u\equiv\pm1\bmod\delta^3$, possible by removing the linear term with a power of $\zeta$ and then using $u\bar u=1$. Assume $s\in\mathbf Q_3^\times$, $w^3=(u^3-s^3)(u^3s^3-1)/(u^3(1+s^3)^2)\in\mathbf Q_3^{\times3}$, and all six functions defined away from $0,1$. The rational root $w$ is the one in the global formula. Assume
$$
                 \beta|_K=0,\qquad [\alpha\cup\psi]|_K=0 .
$$
The latter condition is automatic from reciprocity under the tame hypotheses of C29/four.md. With arithmetic Frobenius and invariants in $\frac13\mathbf Z/\mathbf Z$ identified with $\mathbf F_3$, the answer is
$$
 \boxed{\displaystyle
 \operatorname{inv}_K(K_{\alpha\beta}\cup\psi)
  =
 \begin{cases}
     \dfrac{u-1}{\delta^7(u+1)}\bmod\delta
           &s\equiv u\equiv1\bmod\delta,\quad v(u-1)=7,\\
     0&\text{otherwise}.
 \end{cases}}                                                     \tag{1}
$$
In the first case necessarily $v(s-1)\ge8$. If summing over the sign field and transferring back, the same global factor $1/2$ as at the tame completions is applied to (1).

## 1. Reduction and admissible precision

Use $p^3=R_*=(u^3-s^3)/(u^3s^3-1)$, $q^3=B$ as in C14, so $[R_*]=\alpha$ and $q\in K$. Put $L=K(p)$, $\mathcal R(x)=(1-\zeta x)/(1-\zeta^2 x)$. Let $a_0,a_1,b_{00},b_{10},b_{01},b_{11}$ be the six roots in C14 (3), in particular $b_{00}=q$. Then
$$
 K_{\alpha\beta}|_{G_L}=[X],\qquad
 X=\frac{\mathcal R(a_1)\mathcal R(b_{10})\mathcal R(b_{01})}
          {\mathcal R(a_0)\mathcal R(b_{11})\mathcal R(q)} .     \tag{2}
$$
Indeed on this subgroup all first characters vanish. The kernel of restriction on characters of $K$ is $\langle\alpha\rangle$, so it suffices to express (2) as the restriction of a class of $K$. The ambiguity vanishes against $\psi$. The choices of $p,q$ are harmless under the independent global character hypothesis, by the conjugation argument of C14 §2.

Use the extension of $v$ to $L$, still with $v(\delta)=1$. Any ratio $1+z$ of depth $v(z)>3$ is a cube, by the logarithm and exponential on depth $>1$. We use $O_i$ for any element of valuation at least $i$. For units $x,y$ we use
$$
        \mathcal R(x)-\mathcal R(y)
              =\frac{-\delta(x-y)}{(1-\zeta^2x)(1-\zeta^2y)} . \tag{3}
$$
In particular if all $1-\zeta^i x,1-\zeta^i y$ for $i=1,2$ have valuation at most one, then $x-y=O_5$ gives $[\mathcal R(x)]=[\mathcal R(y)]$. Two exact identities, with the third stated on cube classes, are
$$
 \mathcal R(x)\mathcal R(-x)=1/\mathcal R(x^2),\quad
 \mathcal R(x)\mathcal R(1/x)=\zeta^2,\quad
 [\mathcal R(\zeta^i x)]=[\mathcal R(x)]-i[1-x^3].              \tag{4}
$$
The last follows by multiplying the three factors $1-\zeta^j x$.

Set $v_0=u+u^{-1}$. The formulas used throughout are
$$
 \psi=\left[3(s+1)\frac{sv_0-s^2-1}{v_0-1}\right],\qquad
       1+w^3=\frac{s^3(1+u^3)^2}{u^3(1+s^3)^2}.               \tag{5}
$$
Cups of two rational classes vanish here, since their invariants over $K$ change sign under conjugation. Also $a\cup[3]=0$ since $3$ is the norm of $(1-\zeta_9)(1-\zeta_9^{-1})$ from $K(\zeta_9)$. Finally $[1+c\delta^3]$, for integral $c$, is the unramified character with Frobenius $-\bar c$. Indeed substitute $1+\delta z$ for its cube root. The residual equation is $z^3-z=\bar c$, and $(\zeta-1)/\delta\equiv-1$. This gives
$$
                  \operatorname{inv}([1+c\delta^3]\cup[3])=\bar c,  \tag{6}
$$
as the valuation of 3 is two.

## 2. Charts where $\psi=0$

Suppose $u\equiv-1\bmod\delta^3$, $\ell=v(u+1)$ odd and at least three. Then $v_0=-2+O_{2\ell}$, $v(v_0+2)=2\ell$, and $3/(v_0-1)$ is $-1$ times a cube. If $s\not\equiv-1$ (including nonunits of either valuation sign), the numerator $sv_0-s^2-1$ equals $-(s+1)^2$ up to relative depth at least $2\ell$. Hence $\psi=0$.

If $k=v(s+1)>0$, then $k$ is even and $v(1+w^3)=2(\ell-k)$. If positive this valuation is at least four, as $w$ is rational over $\mathbf Q_3$ and $w\equiv-1\bmod3$. If negative it is a multiple of three. Thus $|k-\ell|\ge3$. For $k<\ell$ the same argument with relative depth $2(\ell-k)$ gives $\psi=0$. For $k>\ell$ the leading factor in the numerator is $s(v_0+2)$, up to relative depth $2(k-\ell)$. Now $1+w^3$ is a cube and
$$
 [1+w^3]=[v_0+2]+[s+1]=\psi .
$$
In fact $(1+u^3)^2/u^3=(v_0+2)(v_0-1)^2$ and $s^2-s+1=-3s+(s+1)^2$, with $s$ a cube in this case.

Suppose instead $u\equiv1\bmod\delta^3$, $k=v(s+1)>0$. Then $v_0=2+O_6$ and $v(1+w^3)=-2(k+2)$. Thus $k\equiv1\bmod3$, $k\ge4$, and $1+w^3$ is a cube. Both $\psi$ and $[1+w^3]$ equal $[12(s+1)]$ by (5), so again $\psi=0$.

## 3. The nonunit charts with $u\equiv1$

Let $t=s$ if $v(s)>0$, and $t=1/s$ otherwise. Assume $m=v(t)>0$. From
$$
 B-1=\frac{(\zeta-1)s(s-1)(u^2-u+1)}
                 {(u-\zeta^2s)(us-\zeta)(s+\zeta)}
$$
one gets $v(B-1)=m+1$. A unit with first nonzero term of depth three is not a cube in $K$, by (6). Thus $m\ge4$, $q=1+O_{m-1}$ can be chosen, and $\psi=[3]$. Use
$$
 w=-1+O_{3m-2},\qquad
 p=
 \begin{cases}
 -u+O_{3m-2}& t=s,\\
 -u^{-1}+O_{3m-2}&t=1/s .
 \end{cases}
$$
These follow by cubing and (5). In particular $\alpha=0$. Both $a_i$ are $1+O_{m+3}$ by $u-u^{-1}=O_3$.

For $t=s$, write $b_{10}=\zeta r,\ b_{01}=\zeta^2 r',\ b_{11}=r''$. Then
$$
 r/q=\frac{1-\zeta^2ut}{1-\zeta t/u}(1+O_{3m-2}),\qquad
 r'/r''=\frac{1-\zeta^2t/u}{1-ut}(1+O_{3m-2}).
$$
For $t=1/s$, write $b_{10}=\zeta^2 r,\ b_{01}=\zeta^2 r',\ b_{11}=\zeta r''$. Now
$$
 r/q=\frac{1-\zeta t/u}{1-\zeta^2ut}(1+O_{3m-2}),\qquad
 r'/r''=\frac{1-\zeta ut}{1-t/u}(1+O_{3m-2}).
$$
Each right side is $1+O_{m+1}$, and $r',r''=1+O_{m-1}$. Consequently (3) cancels all unrotated factors of (2). By (4) the remaining class is
$$
              m_{B_{01}}-m_{B_{10}}\quad\text{or}\quad
              m_{B_{10}}+m_{B_{01}}+m_{B_{11}}
$$
respectively, where $m_W=[W]+[1-W]$. All three $B_{jk}$ are cubes. Since $\alpha=\beta=0$, C14 §2 gives $m_{B_{jk}}=Q_k-\psi_j$ with $Q_k=[\zeta^k s(\zeta^k s-1)]$. Here each $\psi_j$ is rational and $Q_1-Q_0\in\langle a\rangle$ since $m\ge4$. Both displayed classes cup trivially with $[3]$.

## 4. The chart $s,u\equiv1$

Write $k=v(s-1)$, $\ell=v(u-1)$. The first is even and the second odd. Put $h=\min(k,\ell)$. As $v(w^3)=4+2h$, one has $h\equiv1\bmod3$. Thus $k\ge4,\ell\ge5$. Here $v(B-1)=k-1$ by the same identity as in §3. Since $\beta=0$, $k=4$ is impossible. The congruence on $h$ now gives $h\ge7,\ k\ge8$. Choose $q=1+O_{k-3}$.

The two quadratic cofactors of $u^3-s^3$ and $u^3s^3-1$ are both $3(1+O_h)$. For example $u^2+us+s^2=3s^2+3s(u-s)+(u-s)^2$. Hence
$$
 p^3=\frac{u-s}{us-1}(1+O_h),\qquad
 w^3=\frac94 (u-s)(us-1)(1+O_h),\qquad \psi=-[3].            \tag{7}
$$
If $\alpha=0$, choose $p\equiv\pm1\bmod\delta^2$. If $\alpha\ne0$, then $p$ has distance of valuation at most one from each $\pm\zeta^i$. Otherwise $p^3$ would be a signed 1 to depth $>3$ and be a cube in $K$. The same bound for $p^2$ relative to $\zeta,\zeta^2$ follows by factoring the difference of squares. Thus (3) applies to
$$
     a_0=p^{-2}(1+O_h),\qquad
     a_1=-p(1+O_{h-1}),\qquad
     b_{10}=p(1+O_5).
$$
By (4) the quotient $\mathcal R(a_1)\mathcal R(b_{10})/\mathcal R(a_0)$ has class $a$. Also $[\mathcal R(q)]=a$ by (3) and $\mathcal R(1)=-\zeta$. The valuation of $b_{01}$ is $2-(2h+4)/3\le-4$, so its factor has the class of $\mathcal R(\infty)=\zeta^2$.

Only $b_{11}$ remains. Its valuation is $1+h-(2h+4)/3=(h-1)/3$. When $h>7$ this is at least three, so (2) gives $[X]=-a$ and the answer is zero. For $h=7$ one has $\ell=7,\ k\ge8$. Put $j=(u-1)/(\delta^7(u+1))\bmod\delta$. In the residue field $p$ is 1 and $w/\delta^6$ is 1 by (7). In
$$
 b_{11}=q p\frac{\zeta(us-\zeta)(us-1)(s+\zeta)}
                            {u w(1+s^3)}
$$
the normalized factors $(us-\zeta)/\delta$, $(us-1)/\delta^7$ have residues $1,-j$. Thus $b_{11}/\delta^2$ has residue $-j$. This proves
$$
            [X]=-a+[1-j\delta^3]\quad\text{over }L .
$$
The equality includes a possibly ramified $L/K$, since the omitted relative error has valuation strictly greater than three on the base scale. Now (6) and $\psi=-[3]$ give exactly $j$. This proves (1).

## 5. Frame qualifications

The cyclic comparison only needs both alternating differentials to vanish locally in the two sums under comparison. When $\beta|_K=0$, this holds even if $\alpha,\psi$ are independent there. Both correction terms in the closed cochain of C23/triple.md §5 vanish.

In the normalized frame the argument of C29/characters.md §3 makes $\beta|_K$ unramified. Thus proportionality to a ramified $\alpha|_K$ forces $\beta|_K=0$. If $\alpha|_K$ is nonzero unramified, the only possibilities under $\alpha\cup\psi=0$ are the two borderline cases of C29/border.md §1, since (7) excludes nonzero unramified $\alpha$ when $s,u\equiv1$, also before requiring $\beta=0$. In each borderline case $s,u\equiv-1$ and $\beta|_K=0$ in the normalized frame. Consequently when $\alpha|_K\ne0$ at most one global shear has $\beta|_K=0$, and that is the normalized one. This uses the tame hypotheses to deduce $\alpha\cup\psi=0$ for the normalized frame when needed.

A shift $u\mapsto\zeta^t u$ preserves $\alpha\wedge\beta$ but replaces the tested character by $\psi+t b-t^2\rho$. One may keep the old primitive in the **global** sum. A change of primitive by a global character preserves the total by reciprocity. Locally at $\alpha=\beta=0$, the correction with this fixed primitive is
$$
                 \operatorname{inv}_K\big([X]\cup(t b-t^2\rho)\big)
$$
with all six roots of (2) in $K$. It need not vanish by the frame change alone. It can be calculated using the unique decomposition
$$
 x=\delta^v\zeta^a4^b(1+c\delta^3)\pmod {K^{\times3}} .
$$
Here $v,a,b,c\in\mathbf F_3$ are obtained successively by the valuation and unit digits. For a rational $z=3^m4^n\bmod K^{\times3}$ the invariant is $an+cm$. Indeed (6) gives the last term and local reciprocity on $\zeta_9$ gives $\operatorname{inv}([\zeta]\cup[4])=1$, since $N_{K/\mathbf Q_3}(4)^{-1}=16^{-1}=4\bmod9$. This describes precisely how to use the normalized answer without silently imposing invariance of the wild summand.

The accompanying exploratory script wild_symbol.py implements the six roots and the cubic descent independently of the simplifications above. It is a check on finite examples only. Equation (1) follows from the valuation proof.
