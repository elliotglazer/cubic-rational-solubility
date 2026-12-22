# The distinguished section of the determinant-15 equation

Use C16 `d15.md` (1) and `d15local.md`. The contact section $\mathcal C_t$ consists of the polynomials P of degree at most two, equivalently $U=V$. Its local criterion differs from that for the surface. In particular the section cannot be used unchanged as input to the local Kummer lift at all places.

**Proposition.** For the same rational parameters as in `d15local.md`, the smooth section $\mathcal C_t$ has a local point except precisely in the following cases.

* At two, $v_2(D)>0$ and $3\nmid v_2(D)$.
* At three, $v_3(t)=-1$, $v_3(t)>0$, or $t\equiv-1\bmod3$.
* At $p\ge7$, $v_p(D)>0,\ 3\nmid v_p(D)$ and $Z=HQ-2H+1\not\equiv0\bmod p$. The last condition is automatic except at 199.

In particular no condition on the cubic residuosity of five enters this criterion.

## Coordinates

Put
$$
 C=\frac{A-\Lambda B}{1-\Lambda}
   =B+\frac{A-B}{1-\Lambda},\qquad L=\frac W{1-\Lambda},
 \qquad b_0=(t-1)(t+2)(w+1)^2(2w+1).
$$
For these notes $b_0$ is the displayed polynomial. The section is
$$
 F=U^3-3RX^2U+RCX^3+3q(U^2-CXU+RX^2)+Lq^3=0 .         \tag{1}
$$
The following identities are useful.
$$
\begin{split}
 1-\Lambda&=QZ/[H(Q+1)^2],\qquad Z=(H-1)^2+H(3w+1),\\
 \Delta=C^2-4R&=-b_0^2(w-1)(3w+1)/(Q^2Z^2),\\
 L&=-b_0^2(w-1)/(H^2QD Z),\qquad
 RL-\Delta=-b_0^2(w-1)(H-1)^2/(H Q^2 Z^2).
\end{split}
$$
For $\Delta\ne0$, take $i+j=C,\ ij=R$ and $M=U-iX,\ N=U-jX$. Then
$$
             F=\frac{-j M^3+i N^3}{i-j}+3qMN+Lq^3 .
$$
Thus over a field of characteristic different from two and three this plane is smooth if $R,\Delta,L,RL-\Delta$ are nonzero. These conditions hold over $\mathbf Q$ for the indicated parameters. There is a real point by odd degree.

Throughout, when the pure terms have distinct valuations modulo three we use the minimum-valuation test. A mixed monomial is harmless if its valuation is at least the weighted average of the corresponding pure valuations. Its valuation then strictly exceeds the minimum whenever the monomial is nonzero. A smooth finite-field point lifts by Hensel, and a smooth plane cubic over a finite field always has a point.

## 1. Primes at least five

Parameters near zero, minus one and infinity already have points by the contact equations in `d15local.md` §2. At five with $D\equiv0$ we have $v_5(R)=1$, $v_5(C)\ge1$. Put $q=0,\ X=1,\ U=5u$ and divide (1) by 25 for a simple linear equation modulo five.

Suppose first $t,t+1,D$ are units. When Z is a unit the coefficients are integral. If $\Delta\equiv0$, set $X=1,\ q=0$. The reduction is a cubic in U with a double and a simple root since $R$ is a unit. Otherwise $L$ and $RL-\Delta$ are units by the identities above, so the reduced plane is smooth.

If $s=v_p(Z)>0$, put $a=v_p((H-1)(Q+1))$. If $s>2a$, C has valuation $2a-s<0$ and $v_p(L)\ge2a-s$. Divide (1) by C and put $X=q=1$, obtaining a simple linear equation in U modulo p. If $s\le2a$, either $H\equiv1$ or $Q\equiv-1$. In the second case $3H\equiv1$ by Z. Since $Q+1=(t+2)(w+1)$ and $w+1=0$ would give $H=1$, this forces $p=5,\ t\equiv-2$. Here $2w+1\equiv0$, so $v_p(L)>0$ and the substitution $X=0,\ q=1,\ U\equiv-3$ gives a simple root. In the first case $H\equiv1$, $3w+1\equiv0$, so $p=7,\ t\equiv1$. Here $v_p(b_0)=a=v_p(t-1)$. All coefficients are integral. If $s<2a$, $C\equiv B$ and $\Delta\equiv0$. For $s=2a$ both L and $RL-\Delta$ are units. Thus the preceding double-root or smooth-plane arguments apply.

It remains to take $p\ge7,\ n=v_p(D)>0$. Then $H^2-H+8/27=0\bmod p$, $Z\equiv19/27-2H$, of norm $199/729$ in that quadratic algebra. Put $s=v_p(Z)\ge0$. By `d15local.md` §1 the valuations of $R,C,L$ are $n,-s,-n-s$. With $s=0,\ 3\nmid n$ the pure terms of (1) have distinct valuations modulo three and all mixed terms meet the weighted bound. With $s=0,\ n=3k$ use $X=p^{-k}x,\ q=p^ky$. The reduction is a smooth Hesse cubic
$$
 U^3+(p^{-n}R) C x^3+(p^n L)y^3-3C Uxy,
$$
because $C^2-RL$ is a unit by the displayed identity, as $H-1$ and $3w+1$ are units.

If $s>0$ we can arrange that the $qXU$ term and one or two pure terms have the least valuation. In detail, the pure valuations $r_U,r_X,r_q$ are arbitrary integers congruent respectively to $0,n-s,-n-s\bmod3$. Choose $r_U=0$ and the least nonnegative $r_X,r_q$ in their classes. Their sum is s modulo three and is at most four. Increase $r_X$ by a multiple of three to make the sum s, except if $s=1$ and $r_X=r_q=2$, when take $r_X=r_q=-1$. Then
$$
      (r_U+r_X+r_q-s)/3=\min(r_U,r_X,r_q),
$$
exactly the claimed valuation of $qXU$. The other mixed terms have strictly higher valuation by their coefficients. After scaling each variable accordingly, the leading equation has a simple unit solution. Choose the units of the one or two surviving pure terms to give nonzero sum and solve for a remaining unit via the product term. This proves the first assertion away from two and three.

## 2. At three

For $v_3(t)>0$ set $X=x/t,\ q=t^2 y$. Then $R/t^3\equiv2,\ C\equiv-2,\ t^6L\equiv2\bmod9$ and all mixed terms are divisible by nine. The reduction $U^3-4x^3+2y^3\bmod9$ cannot vanish on a primitive triple, since each unit cube is $\pm1\bmod9$.

For $t\equiv-1\bmod3$, put $a=t+1,\ X=a^2x,\ q=ay$, and multiply (1) by three. Here $Z/3\equiv1-2a,\ a^3R\equiv-2,\ 3a^3 C\equiv3a^3 L\equiv2+a\bmod9$ by the identities above. Thus
$$
            3U^3+(2+a)(-2x^3+y^3)-6Uxy\equiv0\bmod9 .
$$
This forces $y\equiv-x\bmod3$ with x a unit by primitivity. But then $3U^3-6Uxy\equiv0\bmod9$ and the remaining sum is nonzero.

For $t\equiv1\bmod3$ we have $v_3(C-B)\ge2v_3(t+2)+6$ since $A-B=-(H-1)^2/H$. The substitution $X=1,\ q=0,\ U=-2r+9u$, $r^2=R,\ r\equiv1\bmod3$, gives a simple linear equation modulo three after division by 81, exactly as in `d15local.md` §4.

Finally suppose $v_3(t)=-n<0$. Put $X=x/t,\ r=R/t^2$. Then $v_3(r)=1,\ v_3(C)=0,\ v_3(L)=-n-1$. For $n=1$ the pure coefficient valuations in $U,x,q$ are $0,2,-2$, and all mixed terms meet the weighted bound, so there is no point. For $n\ge2$, put $x=1,\ U=3u$, and $q=9a$ if $n=2$ or $q=0$ otherwise. Divide by 27. The derivative in u is a unit modulo three. At $u=0$ the constant vanishes modulo three for $n>2$, and when $n=2$ the term $27La^3$ lets us make it vanish. This proves the claim.

## 3. At two

For $v_2(t)<0$ take $q=0,\ X=1/t$ and lift $U=0\bmod2$ as in `d15local.md` §3. Otherwise Z is a unit. Write $d=v_2(D)>0$.

For t even put $n=v_2(t),\ k=v_2(t+2)$. The following table gives the possibilities directly from $D=8-9(t+2)+3(t+2)^2$, $B=(D+w^3)/Q$, and the identity for C.
$$
\begin{array}{c|cccc}
 k&d&v_2(R)&v_2(C)&v_2(L)\\\hline
 1,2&k&3n+k&k&k-6n\\
 3&\ge4&3+d&3&-d\\
 \ge4&3&6&\ge4&2k-9
\end{array}
$$
For $k=1,2$ put $X=x/t,\ q=t^2 y$. The pure coefficient valuations are $0,2k,k$ and mixed terms meet the weighted bound. For $k=3$ use the unscaled equation with pure coefficient valuations $0,d+6,-d$, again satisfying the weighted bound for all mixed terms. There is no point in either case for $3\nmid d$. If $k=3,\ 3\mid d$, use $X=0,\ q=2^{d/3}$ and lift $U=1\bmod2$. If $k\ge4$, put $q=0,\ X=1,\ U=8u$ and divide by 512. The reduction $u^3+u$ has a simple root at zero.

For t odd put $n=v_2(t-1),\ m=v_2(t+1)$. Now $D=8+9(t-1)+3(t-1)^2$. We have
$$
\begin{array}{c|cccc}
 n&d&v_2(R)&v_2(C)&v_2(L)\\\hline
 1,2&n&n-3m&n-3m&n-3m\\
 3&\ge4&d-3&0&3-d\\
 \ge4&3&0&\ge0&2n-6 .
\end{array}
$$
For $n=1,2$ put $X=(t+1)^2 x,\ q=(t+1)y$. The pure valuations of the coefficients are $0,2n,n$ and the mixed terms meet the weighted bound. For $n=3$ take the unscaled equation with valuations $0,d-3,3-d$ and the same mixed bound. Thus there is no point if $3\nmid d$. If $n=3,\ 3\mid d$, put $X=0,\ q=2^{d/3-1}$ and lift $U=1\bmod2$. If $n\ge4$ put $X=0,\ q=1$ and again lift $U=1\bmod2$.
