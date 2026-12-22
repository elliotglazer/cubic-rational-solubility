# An explicit alternating primitive and the tame local linking terms

The fourth test in C29/four.md §5 is $T(\beta,\psi,\alpha)$. Under the hypotheses there, including local proportionality of all three characters, the cyclic comparison of C23/triple.md §5 gives
$$
 T(\beta,\psi,\alpha)=\sum_v\operatorname{inv}_v(K_{\alpha\beta}\cup\psi)
       +\sum_v r_v s_v t_v\operatorname{inv}_v(U_v\cup a), \tag{1}
$$
where $dK_{\alpha\beta}=\alpha\cup\beta-\beta\cup\alpha,\quad
(\alpha,\beta,\psi)_v=(r_v,s_v,t_v)U_v$, and $a=[\zeta]$. Work over the sign field $K=\mathbb Q(\zeta)$ with $\zeta$ primitive of order three, and use the coherent frame of C29/generic.md. In particular the hypotheses on $\beta$ at three must hold in the frame being used when applying (1). The aim is to calculate the first sum. This note does not assume that it vanishes.

## 1. Steinberg cochain with specified constants

For $W\ne0,1$ write $x=[W], t=[1-W], m=x+t$ using additive cube classes. Let $v^3=W,\ h^3=1-W,\ R(v)=(1-\zeta v)/(1-\zeta^2v),\ r^3=R(v)$. Put
$$
 P_i=\prod_{k=0}^{i-1}\frac{1-\zeta^{2+k}v}{h},\qquad
 \frac{gr}{r}=\zeta^{L(g)}P_{x(g)} .
$$
Indeed $P_3=1$ and $R(\zeta v)/R(v)=P_1^3$. Since $gP_i=\zeta^{-it(g)}P_{i+x(g)}/P_{x(g)}$, $dL=t\cup x$. Thus
$$
 K(W)=L-(xt),\qquad dK(W)=x\cup m-m\cup x
$$
where juxtaposition inside parentheses is pointwise multiplication. The following conventions keep track of constants.

* If $x=0$ locally then $K(W)=[R(v)]$.
* At a tame place with $W\to0$ and $h\to\zeta^\ell$, $K(W)=\ell x$, since $r$ can be chosen near 1.
* If $W\to\infty,\ h/v\to-\zeta^\ell$, then $R(v)\to\zeta^2,\ t=x$. The residual exponent of $P_i$ is $(2-\ell)i+\binom i2$, so $K(W)=-a+\ell x$.
* If $W\to1,\ v\to\zeta^i$, then $x=0,\ K(W)=a-i m$, by $R(1)=-\zeta$ and the product formula for $P_i$.

All arrows here mean congruences at a tame place, or ratios tending to 1 where a leading factor is displayed. These computations follow from divisibility of principal units by three.

## 2. Six functions

Write $s,u,w$ as in C29/mordell.md and $D_i=u-\zeta^i s,\ E_i=us-\zeta^i,\ S_i=s+\zeta^i$. Put
$$
 R_*=\frac{u^3-s^3}{u^3s^3-1},\qquad
 A=R_*\frac{E_0^3}{D_0^3},\qquad B=\zeta\frac{D_1E_2S_2}{D_2E_1S_1}.
$$
Subscripts $jk$ on functions mean replacing $u,s$ by $\zeta^j u,\zeta^k s$. As proved in C29/auxiliary.md §1, with $V_j=[(\zeta^j u)(\zeta^j u-1)],\ Q_k=[(\zeta^k s)(\zeta^k s-1)]$,
$$
 [A_{jk}]=\alpha,\quad m_{A_{jk}}=\psi_j+k\beta_j+\rho+V_j+Q_k,
 \qquad [B_{jk}]=-\beta_j,\quad m_{B_{jk}}=-\psi_j-k\beta_j+Q_k ,
$$
where $\psi_j=\psi+jb-j^2\rho,\ \beta_j=\beta-j\alpha$.
It follows that
$$
 \boxed{K_{\alpha\beta}=K(A_{01})-K(A_{00})
       -K(B_{11})+K(B_{10})+K(B_{01})-K(B_{00}).} \tag{2}
$$
Indeed the difference in $k$ for $A_{0k}$ has differential $\alpha\wedge(\beta+Q_1-Q_0)$, and that for $B_{jk}$ has differential $(-\beta+j\alpha)\wedge(Q_1-Q_0)$, with $x\wedge y=x\cup y-y\cup x$.

Choose $p^3=R_*,q^3=B$. The six roots $v$ used in (2) will be
$$
 v_{A,0k}=p\frac{\zeta^k us-1}{u-\zeta^k s},\qquad
 v_{B,00}=q,\quad v_{B,01}=q\frac{D_2E_1S_1}{u w(1+s^3)},\quad
 v_{B,10}=q p\frac{E_1}{D_1},\quad
 v_{B,11}=q p\frac{\zeta E_1E_0S_1}{u w(1+s^3)}. \tag{3}
$$
These identities follow by cubing and using the defining identity for $w^3$. When $\alpha,\beta$ are independent, the local choice of the two roots $p,q$ may be made independently at places with $\alpha=\beta=0$ for this computation. Indeed a change of decomposition by conjugation changes the restriction of (2) by a linear combination of $\alpha,\beta$, hence by zero there. The same argument works modulo multiples of a shared local character where $\alpha,\beta,\psi$ are proportional. The rational number $w$ remains fixed.


## 3. Positive toric chart

Let $n=v(u),m=v(s)>0$ with $n>0$ as well, at a tame place where $\alpha=\beta=0$. Then
$$
                 K_{\alpha\beta}=-[3\zeta(1+w)].                 \tag{4}
$$
Here and below it is useful that
$$
  1+w^3=\frac{s^3(1+u^3)^2}{u^3(1+s^3)^2}.                    \tag{5}
$$
In this chart $\rho=0,\ \psi=[3]+[u-s]$. We write $\sim$ for equality up to a principal unit, using the six roots in the order $A_{00},A_{01},B_{00},B_{10},B_{01},B_{11}$.

If $n<m$, then $b=a,\ w\sim-\zeta^\ell$. Choose $p\sim-u,\ q\sim1$. The roots tend to $1,1,1,\zeta,\zeta^{2-\ell},\zeta^{-\ell}$. Since
$m_{B,jk}=-\psi-jb+[s]+ka$, the answer from §1 is
$$
 -\ell m_{B,11}-m_{B,10}-(2-\ell)m_{B,01}=(\ell+1)b+a=(\ell+2)a.
$$
This is (4) by $[1-\zeta]=-[3]-a,\ [1-\zeta^2]=-[3]+a$, using (5) to give $[1+w]=-[3]$ when $\ell=0$.

If $n>m$, then $0=\beta=a,\ b=0,\ w\sim\zeta^\ell s/u$. Take $p\sim s$. We have $q^3\sim\zeta^2$ and roots $1,\zeta^2,q,q,\zeta^{1-\ell}q,\zeta^{-\ell}q$ to leading order. Here $m_{A,01}=[3]+[u]-[s]$ and all $m_{B,jk}=-[3]$. The last pair of roots has ratio $\zeta$ in the residue field, giving a difference of $K$'s equal to $-m_B$. Thus the answer is $m_{A,01}-m_B=[u]-[s]-[3]$, as required.

Suppose $n=m$. Write $t=s/u,\ X_i=1-\zeta^it$, and take the root $D^3=1-t^3$ with $D\sim-w$. The root exists since $w^3/(t^3-1)$ is a principal unit. Choose $p\sim-uD,\ q\sim X$ with $X^3=X_1/X_2$. The roots have respective leading terms
$$
        D/X_0,\quad D/X_1,\quad X,\quad
           \zeta X D/X_1,\quad \zeta^2 X X_2/D,\quad X. \tag{6}
$$
First suppose no $X_i$ has positive valuation. Put $N=\zeta X^2D/X_1$, so $N^3=X_0/X_2,\ N^3+\zeta X^3+\zeta^2=0$. The leading terms in (6) are
$\zeta^2 X/N^2,\zeta^2 N/X^2,X,N/X,1/N,X$.
None of their cubes is 1 modulo the prime. For the first two this follows from $X_jX_k-X_i^2=3\zeta^it$ for distinct indices. For the last four it follows from $X_i-X_j$ being a unit. Therefore only residual values of $R$ are needed. Their product with signs as in (2) is
$$
 Q=\frac{X^2-N}{X^2-\zeta N}\frac{N^2-\zeta X}{N^2-X}
      \frac{1-\zeta X}{1-\zeta^2X}\frac{X-\zeta N}{X-\zeta^2N}
      \frac{N-\zeta}{N-\zeta^2}.
$$
Here the factor for $X$ was simplified using $-2=1\bmod3$ on cube classes. The exact identity found by C29 after the finite search in check_tie.py is
$$
 Q(1-D)=-\frac{\zeta^2}{3}
  \left(\frac{\zeta X^2-\zeta^2XN+\zeta^2N^2-\zeta X-N+1}{N^2-X}\right)^3 .
$$
Indeed substitute $D=NX(1-\zeta^2)/(\zeta(X^3-\zeta^2))$, clear denominators and reduce by $N^3+\zeta X^3+\zeta^2=\zeta^2+\zeta+1=0$. See also C29/tie.py. This proves (4) as $1-D\sim1+w$.

Finally let $X_i$ have positive valuation. In each case $\beta=0$ forces $a=0$, since one of $X_1/X_2,X_0/X_1,X_2/X_0$ is a cube with residue $-\zeta$, using $D^3=X_0X_1X_2$. The only unit terms in (6) are positions $3,6$ when $i=0$, position 5 when $i=1$, or position 4 when $i=2$. Thus (2) equals $[R(z)]$ for $z^3\equiv-\zeta$, the two terms with negative signs in the first case combining into one. The same exact identity for $Q(1-D)$ specializes by limits in (6), since $R$ has regular unit values at $0,\infty$, and $R(\infty)=\zeta^2$ is a cube here. This yields $-[3]$, again (4).


## 4. Cyclic and reciprocity normalization

Set $R_0=[3(1+w)]$, $\omega=[(1+\zeta w)/(1+\zeta^2w)]$. All the expressions in this paragraph are global, and the sum (1) is unchanged by replacing its summands with
$$
 \mathcal L_v=\operatorname{inv}_v\big((K_{\alpha\beta}+a+\omega)\cup\psi
    +r_vs_vt_v\,U_v\cup a + R_0\cup[u]\big).                     \tag{7}
$$
This uses only ordinary reciprocity. At a pair of split places computations are made after transporting the conjugate place to the first residue field, so the pair invariant of cube-class symbols uses their **difference**. Equivalently one can project the first slot of a cup against rational $\psi$ to the anti-invariant part of the cube classes.

First (7) vanishes at every odd tame coupled place with $\alpha$ ramified in the coherent frame. Write $u\to\zeta^j,s\to\zeta^k$, so $\beta=-j\alpha,\ \psi=-jk\alpha$ as full local classes by the marked hypothesis and C29/shifted-row.md §5. Put $d=v(u^3-s^3),e=v(u^3s^3-1)$. Both are positive, their sum is divisible by three and they are unequal. In particular $w\to0,\ R_0$ and $[u]$ are unramified and $\omega=0$. When $jk=0$ this suffices. Otherwise $\psi$ is ramified. Modulo multiples of $\alpha$, the only terms of (2) are $-a$ at each pole and $a$ where $W\to1$ with root tending to 1. To see the exact count, let $F(0)=0,F(1)=1,F(2)=-1$. The valuations of $A_{0i},B_{ri}$ are
$$
 d-e+3e\,{\bf1}_{j+k+i=0}-3d\,{\bf1}_{j-k-i=0},
 \qquad dF(j+r-k-i)-eF(j+r+k+i).
$$
Among the six functions the only possible zero valuation is $B_{11}$ at $j=k=-1$, tending to 1 by the formula for $B-1$. Choose its root tending to 1 using the freedom in §2. Inserting these valuations, for either $d<e$ or $d>e$, gives $K_{\alpha\beta}\equiv a$ for $j=1$ and $0$ for $j=-1$. In both cases $(K_{\alpha\beta}+a)\cup\psi$ cancels $k\alpha\cup a$ in the invariant.

Next (7) has zero **paired** sum at every toric pair with $\alpha=\beta=0$. For this use (4) and C29/orientations.md §3. All toric primes are split since $u$ is norm one. On the side with $v(u)>0$, the anti-invariant part of $K_{\alpha\beta}$ is $-R_0+a$ and $\omega=a$. The latter follows from the Fermat complement of C29/orientations.md §2 when $s/u$ (or $1/(su)$ at a pole of $s$) is a unit with noncritical reduction. At a critical reduction $w\to0$ we have $a=0$. For $w\sim-\zeta^\ell$ it follows from (5), which has cube right side here. For $w$ a pole we have $a=0$ since $\beta=0$. Thus (7) reduces on the positive side to $R_0\cup([u]-\psi)$. If $n=v(u)\le m=|v(s)|$, then $\psi-[u]$ is unramified by the formula of §3 after replacing $s$ with $1/s$ if needed (this preserves $\psi$). At deeper ties the excess is a multiple of three by the equation for $w$. Also $R_0$ is unramified, including at $w\to-1$ by (5). If $n>m$, put $s_+=s$ or $1/s$ with positive valuation. Now $\psi=[3s_+],\ w\sim\zeta^\ell s_+/u,\ a=0$, so $R_0=\psi-[u]$ and again the invariant vanishes. The $R_0\cup[u]$ correction was suggested independently by C29 and C22.

The analogous toric calculation with $\alpha=0,\beta\ne0,\psi(I)=0$ has a caveat. In the positive chart $n>m>0$, one has $\beta=a\ne0,\ 3\mid m$. No $B_{jk}$ is a local cube, and none tends to 1. Their contributions to $K$ are unramified. The two $A$-roots approach $1,\zeta^2$, giving $K(I)=v(u)$ in the tame valuation convention. With $w\sim\zeta^\ell s/u$ this leaves
$$
                 \operatorname{inv}_v(\ell a\cup[u])
$$
in (7). This is not identically zero. For example $p=7,\ u=7^4,\ s=2\cdot7^3$ permits all three local choices of $\ell$, and the conjugate doubles this remaining local invariant. This is a local observation, not a claim of a global counterexample.

## 5. Checks and remaining issue

The scripts tame.py and tame_fit.py test a provisional extension of these computations to the other odd split strata, on exact tame valuations and residue classes. They do not impose a global rational realization of the labels. The first script constructs leading terms with the coherent roots (3), taking $W\to1$ terms by §1, and evaluates the signed pair. The columns in its short report give sample count, number with nonzero (1), number with nonzero (7), and number with nonzero (7) after adding an attempted further correction of C29. These samples include overlapping characteristics of residue patterns and are not an exhaustive classification. In particular the toric random routine only takes valuations of size at most three, so the caveat in §4 is a separate test. The second script seeks a correction by pairing the ordinary cube classes of
$$
 3,\zeta,u,s,w,D_i,E_i,u+\zeta^i,S_i,u-\zeta^i,s-\zeta^i,w+\zeta^i
$$
against one another with constant coefficients. It finds incompatibility already at the level of the local samples. This is a limitation of that proposed identity. There could be further global constraints or new functions contributing. The full global cancellation remains open.


## 6. A normalization supported only on the divisor of $u$ away from three

It is useful first to omit the last term of (7). Set
$$
  \mathcal B_v=\operatorname{inv}_v\big((K_{\alpha\beta}+a+\omega)\cup\psi+
                          r_vs_vt_v\,U_v\cup a\big).
$$
**Claim.** Under the coherent hypotheses of §1 and the tame local mark conditions in C29/four.md,
$$
 \mathcal B_v=0\quad(v\nmid3,\ v(u)=0),\qquad
 \mathcal B_v=\operatorname{inv}_v([u]\cup\psi)
                  \quad(v\nmid3,\ v(u)\ne0,\ v(s)=0).              \tag{8}
$$
The proof follows. All valuation computations are before supplementary extension. At an inert prime there can be no ramified $\alpha$ by the additive sign.

### 6.1. $u,s$ units and $\alpha,\rho$ unramified

Write $d,e,c,l$ for the valuations of $u^3-s^3,u^3s^3-1,1+u^3,1+s^3$. Since $d+e\equiv2l$, all four are congruent modulo three. If they all vanish modulo three, $\psi$ is unramified by its formula in §2 (at most one factor of each family can have positive valuation). Otherwise $u\to-\zeta^j,s\to-\zeta^k$, so the total coefficient in the squared-moment formula for $\psi(I)$ is $-((j-k)^2+(j+k)^2+j^2+k^2)=0$. In both cases $\omega$ is unramified by (5), using $[1+w^3]=-\rho$, and $\beta$ is unramified by the tame hypotheses. At the prime above 2 the odd unramified character $\psi$ vanishes, so assume the prime odd.

By §1 a term $K(W)$ can ramify here only if $W\to1$ and $m_W$ ramifies. By the table of §2 the only possible sources are $V_0,Q_0,Q_1$. If $V_0$ ramifies, $u\to1$ and $v(u-1)>v(s^3-1)$. Indeed if both approach cube roots of one, $c=l=0$ and $\min(v(u^3-1),v(s^3-1))=\min(d,e)$, a multiple of three by hypothesis, since 2 is a unit. Thus $R_*\sim-1$, and we may take $p\sim-1$, giving both $A$-roots tending to 1. Their $K$'s are unramified.

If $Q_k$ ramifies, $s\to\zeta^{-k}$ and $v(s^3-1)>v(u^3-1)$ by the same argument. Now $R_*\sim1$, and $p\sim1$ gives $v_{A,0k}\to1$ and $v_{B,1k}/v_{B,0k}\to1$. The ratio follows directly from (3), as $pE_1/D_1$ for $k=0$ or $p\zeta E_0/D_2$ for $k=1$. If $m_{B,jk}$ ramifies then $B_{jk}\to1$: its first character is unramified, so all other reductions have unramified $m$. Thus the two $B$-roots have the same residual exponent and the same $m$-inertia, and their contributions cancel. This proves (8) here.

### 6.2. $u,s$ units and $\rho$ ramified

Necessarily $c>l$, since $c<l$ forces $d=e=c$ and then $3\mid c-l$. In particular $u\to-\zeta^j$, and $w\sim-\zeta^\ell$ by (5). Direct reduction with $c>l$ gives
$$
 \alpha=\beta=0,\qquad b=j\rho,\qquad\psi=-j^2\rho.
$$
For example at $j=0$, $D_i\sim-(1+\zeta^is),E_i\sim-(s+\zeta^i)$, the first-moment expression for $b$ is zero and $\psi=[(s+1)^3]=0$. Rotation gives the other cases. The same calculation is valid in residue characteristic two since the small factors in the $s$ terms have valuation at most $l<c$. Also $\omega\equiv a\bmod\rho$ by (5) and the three possible reductions of $w$. It remains to prove $K_{\alpha\beta}\equiv a\bmod\rho$ at $j=\pm1$.

Choose $p\sim q\sim1$. For any unit $z$ put
$$
 M(z)=\zeta^2(1+\zeta z)/(1+\zeta^2z),\qquad R(M(z))=-\zeta z .
$$
Write $L(x)=[R(x)]$. Whenever $x\sim M(z)$ we have $L(x)=[-\zeta z]$ because $M(z)$ cannot have residue $\zeta$ or $\zeta^2$ for a unit $z$, and $R$ takes unit values also at zero and infinity. Likewise $L(x^{-1})=-a-L(x)$. At $j=1$ the two $A$-roots are equivalent to $M(s),M(\zeta s)$, respectively. At $j=-1$ both leading terms invert. The $A$ contribution is therefore $ja$.

In both cases $v_{B,00}\sim1$ and $v_{B,01}\sim\zeta^{-1-\ell}$. Put $i=-1-\ell$. The remaining roots $v_{B,10},\zeta^{-i}v_{B,11}$ tend to 1 for $j=1$, and are equivalent to $M(s),M(\zeta s)$ for $j=-1$, by (3). In the $B$-sum the two rotations by $i$ cost $i(m_{B,11}-m_{B,01})$, zero modulo $\rho$. Hence its contribution is 0 for $j=1$, and $-a$ for $j=-1$. Together these give $a$ modulo $\rho$ in both cases. The exponent removal is done using the exact rule $L(\zeta^i x)=L(x)-i[1-x^3]$, before substituting leading terms. This avoids any loss of information at a reduction equal to a cube root of unity. The proof includes the prime above 2.

### 6.3. $u$ a unit and $s$ a nonunit

Here $\alpha=\beta=0,\ \rho=[1+u^3],\ \psi=[3u/(u^2-u+1)]$. Take $w\sim-\zeta^\ell$, $q\sim1$, and $p\sim-u$ or $-1/u$ according as $s$ tends to zero or infinity. The two $A$-roots both tend to 1. The exponents of the $B$-roots in the order $00,10,01,11$ are respectively
$$
       (0,1,2-\ell,-\ell),\qquad (0,2,2-\ell,1-\ell).
$$
Since $m_{B,jk}=m_{B,00}+j(\rho-b)\pm ka$ in the corresponding cases, this gives
$$
              K_{\alpha\beta}=a+(1+\ell)(b-\rho).
$$
All characters in this expression, as well as $\psi,\omega$, are unramified unless $u\to-\zeta^j$. In that case $b=j\rho,\ \psi=-j^2\rho,\ \omega\equiv a\bmod\rho$, as above. This proves (8) for all $u$-units, including the ramified-$\alpha$ case of §4, where $R_0\cup[u]$ is zero.

### 6.4. $v(u)\ne0$ and $s$ a unit

Write $\epsilon=\mathrm{sgn}(v(u))$. Here $3\mid v(1+s^3)$ by the equation for $w$, $\alpha=0$, and
$$
                  \psi=[3s(s+1)] .
$$
In particular $\rho,b,\beta,\psi,\omega$ are unramified. For $\omega$, $w$ has a pole, so $\omega=-a$. Take $p\sim s^\epsilon$. The two $A$-roots tend to $1,\zeta^{-\epsilon}$, and $v_{B,1k}/v_{B,0k}\to\zeta^{-k\epsilon}$. In the $A$-sum the inertia value is $\epsilon(V_0(I)+Q_1(I))$ by the critical-root rule. In the $B$-sum the only possible ramification is from $Q_k$ when $s\to\zeta^{-k}$. The ratio of roots above shows that the $k=0$ pair gives no ramification and the $k=1$ pair contributes $-\epsilon Q_1(I)$, since an unramified first character with ramified $m$ forces $W\to1$. Hence $K_{\alpha\beta}(I)=\epsilon V_0(I)=[u](I)$, proving (8). This last reduction also follows from C29's independent small-$u$ calculation.

Thus, for the sign-field sum, **only the primes in the divisor of $u$** need contribute away from three under this normalization. C22/wild-linking.md evaluates $K_{\alpha\beta}\cup\psi$ at three, to which the normalization adds $(a+\omega)\cup\psi$. This still leaves the arithmetic relation among the primes in that divisor and the wild charge.


## 7. Two short expressions for the surviving terms

Here is a version of (8) as a single arithmetic test. Assume the adjusted sign frame and wild hypotheses of C22/wild-linking.md, in particular $\beta_3=0$ and $u\equiv\pm1\bmod\delta^3$, $\delta=\zeta-\zeta^2$. Write $j_3$ for the signed residue in (1) of that note, zero off its specified chart. Then $\mathcal B_3=j_3$. Indeed in its two possibly nonzero charts, either $w$ has depth at least six and $\omega=0$, or $w\equiv-1$ to depth at least ten and $\omega=a$. In both cases $\psi=\pm[3]$ and $a\cup[3]=0$. Else $\psi=0$.

For each pair of primes in the divisor of $u$, use the embedding with $n=v(u)>0$ and put $m=|v(s)|$. The primes are split, and none divides three. Set
$$
 B_v=\begin{cases}
       [3s(s+1)],& m<n,\\
       [3(1+w)],& m\ge n .
      \end{cases}
$$
Then in sign-field normalization (1) becomes
$$
                \boxed{\displaystyle
                  j_3+2\sum_{v(u)>0}\operatorname{inv}_v([u]\cup B_v).} \tag{9}
$$
No claim is made here that the sum is zero. For the first line with $m=0$ this is (8). For toric sites put $s_+=s$ if $v(s)>0$, and $s_+=1/s$ otherwise. We have $[s_+(1+s_+)]=[s(s+1)]$. When $n>m$ and $\beta=0$, §4 gives the first line since $R_0=\psi-[u]$ and $\psi=[3s_+]$. For $n\le m$ and $\beta=0$, §4 gives the second line directly.

At a toric pair with $\beta\ne0$, the assumption $\psi(I)=0$ applies and $\alpha=0$. Inverting either variable preserves $\alpha=0$ and the nonvanishing of $\beta$. Thus $n<m$ is impossible by the positive chart. When $n=m$, necessarily $3\mid n$, since any excess valuation in $u-s_+$ is divisible by three. The quantities $K_{\alpha\beta},\omega$ are unramified at both embeddings. For this, if the tie is not deeper none of the six cubed roots has residue 1. Indeed this follows for the $A$'s from the calculation of §3 for all three indices, using inverses under changes of chart, and for the $B$'s from nontrivial unramified $\beta$. At a deeper tie none of the $A$'s is a critical unit and $w\to0$; the $B$'s still cannot tend to 1. Now both sides of (9) have zero local term.

Finally if $n>m>0,\ \beta\ne0$, then $3\mid m$ and $w$ has a pole. At the positive-$u$ embedding the $A$-roots tend to $1,\zeta^2$, taking $p\sim s$ for either sign of $v(s)$. Indeed $u^3s^3\to0$, $D_i\sim-\zeta^i s$. At the other embedding these invert with its choice of $\zeta$. The corresponding inertia reading of the $A$-sum is $v(u)$ on each side since $\rho,\psi,\beta,Q_1$ are unramified. The $B$'s do not contribute ramification. Thus $\mathcal B_v=\operatorname{inv}_v([u]\cup\psi)$ at each embedding. We have $\psi=[3s_+]$, as required. This accounts for the caveat in §4 rather than assuming the additional term in (7) cancels there.

A second useful normalization replaces $\mathcal B_v$ by
$$
            \mathcal C_v=\mathcal B_v-\operatorname{inv}_v([u]\cup(\psi+\rho)).
$$
For $v(u)=0$ and $\rho$ ramified we proved $\psi=-j^2\rho$ with $[u]=ja$, so the change gives zero. If $u$ is a unit and $\alpha,\rho$ are unramified there is likewise no change, away from three. At coupled $\alpha$-ramified places the residual $-[u]\cup(\psi+\rho)$ is $b\cup a$ when $\beta$ ramifies and zero otherwise. At primes with $v(u)\ne0$, $\rho=0$ as a full local character (for $s$ a unit use the leading term of $w^3$). Hence the first line of (9) contributes zero, and the second line after sign projection becomes
$$
       \operatorname{inv}_v\left(\left[\frac{1-s_+/u}{1+w}\right]\cup[u]\right)
                    \quad\text{at the embedding with }v(u)>0 .     \tag{10}
$$
Indeed $\psi=[3u(1-s_+/u)]$. In (10) the first argument is unramified: in a deeper tie use the cube condition on $w$, and for $w\to-1$ use (5). Thus this second formulation leaves only (10) with $n\le m$, the coupled $b\cup a$ terms just indicated, and the wild value $j_3-\operatorname{inv}_3([u]\cup(\psi+\rho))$. Formula (9) avoids the last two corrections.


The companion [verify_link.py](verify_link.py) checks the paired version of (8)–(9), using direct residue evaluation of (2) via [tame.py](tame.py). Its default run has 2,229 accepted odd split local pairs, including 171 unilateral pairs, 711 with unequal nonzero depths, 33 equal-depth pairs and 1,314 with $u$ a unit. This tests the local algebra, not realization over $\mathbb Q$ or the wild calculation. [C29/tie.py](../C29/tie.py) separately verifies the 57-term normal form certificate in §3.
