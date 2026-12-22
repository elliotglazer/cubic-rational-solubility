# Rational equations for the dependent branch

This calculation treats the ordered rational labels of C29/characters.md. It applies to the dependent case $b\in\langle\rho\rangle$ **assuming** the Kummer formula
$$
 b\equiv \pm(d_1+e_1+c_1)\pmod{\langle \rho\rangle}
$$
in the notation of that note. The rational identities themselves require no assumption on the Galois representation. This is a reduction and a small exact search. It does not prove the dependent case is empty.

## 1. Three symmetric rational parameters

Write $\lambda=\zeta-\zeta^2,\ \lambda^2=-3,\ u=(1+\lambda j/3)/(1-\lambda j/3)$ with $j\in\mathbf Q$, and $s\in\mathbf Q^\times$, excluding $s=-1$ as in C29/characters.md §5. Thus $u\ne-1,\ u^3\ne-1$, and $j\ne\pm1$. Put
$$
 h=s+s^{-1}-1,\qquad z=\frac{2(1-j^2)}{h(1+j^2/3)},\qquad
 A=1-2/z,\quad B=1+(1+j)/z,\quad C=1+(1-j)/z.
$$
The rational label constraint is that
$$
 R=-\frac{y\bar y}{x\bar x}
 =\frac{(u^3-s^3)(u^3s^3-1)}{u^3(1+s^3)^2}
$$
is a strictly negative rational cube. Use $S_2=AB+BC+CA,\ S_3=ABC$. Then
$$
 \boxed{\quad A+B+C=3,\qquad R=\frac{S_3}{1-S_3},\qquad
 \left(\frac{s-1}{s+1}\right)^2=
      \frac{4S_2-9-3S_3}{3(1-S_3)}.\quad}                    \tag{1}
$$
The formula for the additional Kummer class is
$$
 \frac{(u-\zeta s)(us-\zeta)(u+\zeta)}
      {(u-\zeta^2 s)(us-\zeta^2)(u+\zeta^2)}
 =\frac BC.                                                   \tag{2}
$$
In fact the numerator expands to $s(u^3+1)-(s^2-s+1)u(\zeta u+\zeta^2)$. Substituting $u$ and cancelling the common denominator gives $2s(1-j^2)+(s^2-s+1)(1+j^2/3)(1+j)$, and the lower expression changes $1+j$ to $1-j$. Also
$$
 1+R=\frac{u^3+u^{-3}+2}{s^3+s^{-3}+2}
 =\frac{4(1-j^2)^2}{(1+j^2/3)^3 h^2(h+3)}
 =\frac{z^2}{(1+j^2/3)(h+3)} .
$$
Multiplication out gives $1-S_3=1/(1+R)$, and $3-S_2=3(1+j^2/3)/z^2$, proving (1).

Conversely, from nonzero rational $A,B,C$ with sum three, $A\ne1,\ S_3\ne1$, take $z=2/(1-A)$, $j=(B-C)/(1-A)$. If the square in (1) equals $w^2$, then $s=(1+w)/(1-w)$ with $w\ne\pm1$, because $3-S_2>0$. The same identities recover $h$. In particular $j\ne\pm1$, since $h\ne0$. The corresponding $u,s$ recover the original labels and cube constraint if $R$ is a nonzero cube as above. This inverse does not assert any line-rank conditions.

The opposition spans the class of $1+R$, since $1+R=s^3/(x\bar x)$, and $[x]=[\bar x]$. Thus the additional condition is $[B/C]\in\langle[ABC]\rangle$, equivalently **one of $B/C,C/A,A/B$ is a cube**. This follows at once by adding or subtracting the class of the product. A nonzero rational number is a cube in $\mathbf Q(\zeta)$ precisely when it is a rational cube, by the degree. The three tests are permuted by (1). In a search for existence one may therefore take $B/C$ a cube by permuting the three entries, with the following caveat. The distinguished parameter $A$ after permutation must still be different from one to apply the inverse. If any one entry is one, $S_3=1-x^2$ for some nonzero rational $x$, so $R=x^{-2}-1$. Then $X=\sqrt[3]{R}, Y=1/x$ satisfy $Y^2=X^3+1$, a separate small case. The forward tests can simply retain $A=1$ as an extra necessary candidate without relying on an inverse in this case.

## 2. Integral normalization and the third character

Take the cube-ratio pair $B,C$. In lowest terms write
$$
           A=3a/d,\quad B=3b_0/d,\quad C=3c_0/d,\qquad
                         a+b_0+c_0=d .
$$
Allow a simultaneous change of all signs. Then $b_0,c_0$ are individually integral cubes.

Indeed if $p\nmid d$ and at least one of $a,b_0,c_0$ is a nonunit, the condition that $R=27ab_0c_0/(d^3-27ab_0c_0)$ is a cube implies the sum of the three valuations is zero modulo three. The last two valuations agree modulo three by the ratio condition, so the first agrees as well. At least one valuation is zero by the sum. At $p\mid d$, at most one numerator is divisible by $p$ since the sum vanishes modulo $p$ and the four integers have gcd one. Again the ratio condition gives the assertion. This argument includes the prime three because of the factor three on each entry in the normalization.

Accordingly set $b_0=m^3,\ c_0=n^3$, and $a=d-m^3-n^3$. Write
$$
 D=d^3-27a m^3n^3=
 (d+3m^2 n+3mn^2)(d+3\zeta m^2n+3\zeta^2mn^2)(d+3\zeta^2m^2n+3\zeta mn^2).
$$
Then $a/D$ must be a cube and
$$
              3D\big(4d(a m^3+a n^3+m^3n^3)-d^3-9a m^3n^3\big)
$$
must be a nonnegative square. These are exact tests by (1).

If the formula for $\psi$ proposed by C29 holds, put
$P_i=(u-\zeta^i s)(us-\zeta^i)(u+\zeta^i)(s+\zeta^i)$.
Then
$$
 \frac{P_i}{s(1+u^3)(s+\zeta^i)}=(A,B,C)_i,\qquad
 \psi=\left[\frac{3}{P_1P_2}\right]=[3s(s+1)A]=[6(1-w^2)A].
$$
The first identity follows by the expansion in §1. To see the second,
$P_1P_2=BCs^2(1+u^3)^2(s^2-s+1)$. The class of
$ABC=(u^3-s^3)(u^3s^3-1)/(s^3(1+u^3)^2)$
is $-[1+R]$ by (1), whereas
$[(1+u^3)^2(1+s^3)]=[1+R]$ by the formula for $1+R$ in §1.
Thus $[P_1P_2]=-[s(s+1)A]$, as asserted. This uses the original order of $A,B,C$ and the normalized frame. Rotating the distinguished axis permutes the three formulas.

## 3. Scope of the check

The script labels.py checks the rational identities and tests a bounded set of triples. It makes no assertion about integral points outside the indicated range. The next task is to determine the rational points of these two equations or to derive the required cochain vanishing on their nontrivial solutions. This condition applies only to the dependent branch. General incompatible tame data may have independent $b,\rho$.

Run with Python 3, labels.py checks 13,416 pairs in (1)–(2). For $1\le m\le25,\ 1\le |n|\le25,\ n\ne m,\ 1\le|d|\le600,\ \gcd(d,m,n)=1$, 1,213,686 triples remain after imposing $aD\ne0,\ R<0$. Eight pass the cube test and none also passes the square test. These bounds are on the normalized integers, not heights in the original labels. The omission $m=n$ removes the direct $j=0$ degenerate frame, though a permutation can move a different equal pair into this position. It is not an exclusion of all such degeneracies. The finite search omits no $A=1$ triples in the specified box.
