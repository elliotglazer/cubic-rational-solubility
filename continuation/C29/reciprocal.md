# Toward the toric sum when $b=0$

Use the coherent frame of C29/generic.md, allowing the single $u$-rotation which makes $b=0$ globally when $b\in\langle\rho\rangle$. Work on the cross-ratio cube locus, assuming $u$ nonrational, $s\ne-1$, and nondegenerate labels. These are calculations on the original signed parameters. They are independent of the subsequent schedules. For the interpretation of the projected term $\phi\cup\psi$ use C23/triple.md, with any fixed changes of signs translated. The full global vanishing is open.

## 1. Integral normalization

Use C15/labels.md §§1,2. Put
$$
 A=3a/d,\qquad B=3m^3/d,\qquad C=3n^3/d,\qquad
 d=a+m^3+n^3,\qquad \gcd(a,m,n)=1 .
$$
Here $d$ is an integer, unrelated to the character $d$ in generic.md. Use $\zeta$ such that $u=(1+(\zeta-\zeta^2)j/3)/(1-(\zeta-\zeta^2)j/3)$, $j=(B-C)/(1-A)$. This gives the following formulas with their signs fixed:
$$
 \begin{split}
 U&=a+\zeta^2m^3+\zeta n^3,\qquad u=U/\bar U,\qquad
 N=U\bar U,\\
 D&=d^3-27am^3n^3=3dN-U^3-\bar U^3,\qquad
 k^3=a/D,\quad r=3kmn,\\
 1+r^3&=d^3/D,\qquad s/(s+1)^2=d N/D,\\
 D_i&=d+3mn(\zeta^i m+\zeta^{-i}n)
     =a+(\zeta^i m+\zeta^{-i}n)^3,\qquad
                           D=D_0D_1D_2 .
 \end{split}                                                       \tag{1}
$$
Here $D_i$ denotes an actual number, unrelated to the factors in generic.md. The identities follow by the Fourier transform of $a,m^3,n^3$, or direct expansion. To check the equation on $s$, one has $3-S_2=3N/d^2$ for $S_2=AB+BC+CA$ and $1-S_3=D/d^3$ for $S_3=ABC$, and applies C15/labels.md (1).

## 2. Tame primes over $U$

Write $v$ for a tame finite valuation of $K_0=\mathbf Q(\zeta)$, $h=v(U),\ j'=v(\bar U)$. We may choose one embedding with $h\ge j'$. If $h>j'$ the rational prime is split. The cases here concern the ones with $h>j'$.

* If $j'=0$, then $D\equiv-\bar U^3$ is a unit. Consequently
$$
                    |v(s)|=v(d)+h\ge v(u)=h .
$$
For this calculation one uses $v(s/(s+1)^2)>0$. On replacing $s$ by $1/s$ if necessary, assume $v(s)>0$. This exchange corresponds to the label permutation $(13)(24)$ with affine transformation $T\mapsto(x-T)/s^3$. It leaves $u$ unchanged and does not alter the $e_*$ sign of C23/triple.md. The first substantial residue is
$$
                  t=\overline{s/u}=-d/\bar U
$$
in the residue field, where the bar on $\bar U$ still denotes complex conjugation, not reduction.
* If $j'>0$, reduction gives $a\equiv m^3\equiv n^3\ne0$ by primitivity and thus $d$ a unit. For $h>2j'$ one has $v(D)=3j'$ and $|v(s)|=h-2j'<v(u)$. For $h<2j'$ one has $v(D)=h+j'$, so $s$ is a unit. At equality $v(D)\ge h+j'$ so $s$ is a unit as well. Thus the second case with a triple falls in the strictly smaller $|v(s)|$ alternative of C23/triple.md §3, contributing zero there.

Assume $j'=0$ and $v(d)=0$, the tie. The four residues below form a convenient parametrization of its elliptic component. Put $\ell=-k\bar U$ in the residue field. Then
$$
 \begin{array}{lll}
 \ell^3=a,&1-t=3a/\bar U,\\
            &\zeta-t=3m^3/\bar U,&
                  \zeta^2-t=3n^3/\bar U,\\
 V=3\ell mn/\bar U=-r,&t^3+V^3=1 .
 \end{array}
$$
In particular $(1-t)/(1-V)$ has cube class $[3/((1+r)\bar U)]$ in the true tie, meaning $Vt\ne0$. C23 is investigating its interpretation by the tangent functions of the Fermat component. At a tie with $V=0$, the two nonzero differences among $1-t,\zeta-t,\zeta^2-t$ instead give $[3/\bar U]=[\lambda]=-[3]$ provided $[\zeta]=0$ in the residue field. Here the right sides for the nonzero differences have cube numerators after removing the common $3/\bar U$.

In the strict case $v(d)>0$, with the same hypothesis $[\zeta]=0$ on the residue field, one has $[\bar U]=[3]$ there, since $a\equiv\bar U/3\ne0$ is a cube modulo this prime. Also $r$ reduces to a negative cube root of unity. If $r\equiv-1$, use $1+r^3=d^3/D$ and $[D]=0$ to get $[1+r]=-[3]$ in the local field. Otherwise use $1-\zeta$ or $1-\zeta^2$, of the same cube class. Thus $[3/((1+r)\bar U)]=[3]$. The condition on $\zeta$ follows at triple places with $\psi(I)\ne0$ under the assumptions of C23/triple.md §2.

## 3. A possible reciprocal expression

Define a rational number
$$
                         Z=\frac{3N}{1+r}.
$$
At $j'=0,h>0$ one has
$$
                 \operatorname{inv}_v(Z\cup u)
               = \operatorname{inv}_v\!\left(
                           \frac{3}{(1+r)\bar U}\cup U\right) .      \tag{2}
$$
Arguments denote Kummer classes. Indeed $v(1+r)$ is a multiple of three there by (1): when positive the complementary factor has residue 3, and $r$ is integral since $D$ is a unit. Thus $3/(1+r)$ and $\bar U$ have zero cup. Expand $Z\cup u$ using $u=U/\bar U$ and $N=U\bar U$, observing $-2=1\bmod3$. This proves (2). The two strict subcases above agree with the predicted signs from C23 for $-Z\cup u$ in the convention $b_3=-[3]$. The full tie requires the stated elliptic comparison.

Even if the tie formula is proved, one cannot immediately invoke global reciprocity to discard this sum. At places with both $U,\bar U$ units the new term can involve a pole of $r$, for instance from $p\mid D_i$ alone, and there are also primes dividing both $U,\bar U$ and the wild calculation. Here is a further simplification of one of the pole terms. Suppose $v(D_i)>0$, $d,m,n,U,\bar U$ units and the other two factors units. Then $v(D_i)$ is a multiple of six if $a$ is a unit: divisibility by three follows from $k^3=a/D$, and the equation on $s$ forces even valuation since $s$ is a unit with $s+1$ small. The local valuation of $1+r$ is then $-v(D_i)/3$. The exact residue identity
$$
                         u\equiv D_{i-1}/D_{i+1}
$$
follows by putting $M=\zeta^i m,N'=\zeta^{-i}n$. Indeed $a\equiv-(M+N')^3$, hence $U\equiv(\zeta^2-1)(M-\zeta N')^2(M-\zeta^2N')$, with the factors interchanged in $\bar U$. The ratio equals $(\zeta^2-1)(M-\zeta N')/((\zeta-1)(M-\zeta^2N'))$, which is also obtained by subtracting $D_i$ from the numerator and denominator on the right. A remaining task is to control the total of these residues including the overlaps. Individual vanishing is not proved.

## 4. Reciprocity correction eliminating all tame off-support terms except one class

In this section write
$$
             \Theta=D_2/D_1,\qquad
             \mathcal B= Z\cup u + (3r)\cup\Theta.                \tag{3}
$$
The second term is a global correction, so adding it does not change the reciprocity sum. At all tame places above $U$ alone it has zero invariant. In fact the new expression has **zero invariant at every other tame place** except possibly
$$
 \boxed{\quad p\mid d,\quad p\mid a,\quad p\nmid mn,\quad
       m/n\equiv-\zeta^i,\ i=\pm1,\quad v(a)\not\equiv0\bmod3 .\quad}  \tag{4}
$$
This is an explicit remaining prime set, not an assertion of vanishing there. At (4) one has $v(a)<3v(d)$, $r\equiv-\zeta^l$ for some $l$, and the term is
$$
                   \operatorname{inv}_v\big((3r)\cup D_i^{-i}\big).
                                                                    \tag{5}
$$
Here $i=1,2$ is read modulo three. The equivalence $m/n\equiv-\zeta^i$ gives $\zeta^i m+\zeta^{-i}n\equiv0$, as needed.

The proof uses the toric input from C23/triple.md that at a tame triple with $\psi(I)\ne0$ the cyclotomic class $[\zeta]$ vanishes locally. This requires the first- and second-digit vanishing there, as holds in the remaining dependent branch with no exceptional nonzero $\psi(I)$. The local calculations below use Kummer symbols over $K_0$. At conjugate embeddings the expression has the same invariant, as $Z,r$ are rational and $u,\Theta$ are inverted by conjugation. Thus it suffices to work with $h\ge j'$.

### 4.1. $D$ a unit

Each $D_i$ is a unit. Then $r$ is integral and $1+r$ has valuation a multiple of three by (1), including when its reduction is zero. If $r$ is not a unit, one of $a,m,n$ has positive valuation. For $a$ this makes all $D_i$ cubes locally, since each reduces to the cube of a unit. For $m$ or $n$, all $D_i$ have the same nonzero residue. In either case the added term vanishes. The original term vanishes when $U,\bar U$ are units. This covers in particular the desired surviving toric sites where $j'=0<h$.

### 4.2. Both $U,\bar U$ nonunits

Use $h\ge j'>0$. As in §2, $a,m,n,d$ are units and $a\equiv m^3\equiv n^3$. Pick $i$ with $M=\zeta^i m\equiv N'=\zeta^{-i}n$. Then $D_i\equiv9M^3$, while
$$
  D_{i+1}=\bar U+3N'(M-N')^2+(1-\zeta)(M-N')^3 .
$$
Since $U-\bar U=(\zeta^2-\zeta)(M^3-N'^3)$, we have $v(M-N')\ge j'$. Hence $D_{i+1}/\bar U$ is a principal unit. Also $D=D_0D_1D_2$ is a local cube since $a$ is one. Consequently the classes of $\Theta$ and $D_{i-1}/D_{i+1}$ coincide. In additive Kummer coordinates, writing $L=[3]$, this says $[\Theta]=L+[\bar U]$. Indeed $D_i$ has class $-L$ and the three classes sum to zero.

Put $P=[kmn]$. Here $r$ has negative valuation, so
$[Z]=[U]+[\bar U]-P$. Substituting in (3) and using alternation gives
$$
             \mathcal B= [N/3]\cup[\bar U k mn].                \tag{6}
$$
For verification set $X=[U],Y=[\bar U]$. The left side is
$(X+Y-P)\cup(X-Y)+(P-L)\cup(L+Y)$;
its expansion is $(X+Y-L)\cup(Y+P)$.

If $h<2j'$, then $D\sim3dN$ with ratio a principal unit. But $d\equiv3M^3$ and $D$ is a cube. Thus $N/3$ is a cube. At equality $h=2j'$ the valuation of $N$ is divisible by three. If $v(D)=3j'$, the second argument of (6) is a unit. If $v(D)>3j'$, then $3dN\sim\bar U^3$, and $N/3$ is a cube as before.

Finally suppose $h>2j'$. Now $D\sim-\bar U^3$, and $\bar Ukmn$ is a unit whose cube reduces to $-M^9$, since $a\equiv M^3,\ mn\equiv M^2$. Its class is a power of $[\zeta]$. If $h+j'\equiv0\bmod3$, (6) vanishes by valuations. Otherwise $v(u)=h-j'>|v(s)|=h-2j'>0$ and this triple has nonzero $\psi(I)$. For example take $s$ small by inversion. Then
$$
         \psi=\left[3(s+1)\frac{(u-s)(us-1)}{u^2-u+1}\right]
$$
has valuation $h-2j'\not\equiv0\bmod3$. The stated toric input now gives $[\zeta]=0$, proving the claim in this case.

### 4.3. $D$ nonunit, $U,\bar U$ units, $d$ a unit

Here $a,m,n$ are units by (1). At most one $D_i$ is a nonunit. Indeed if two vanish modulo the prime, then $m^3\equiv n^3$ by their difference, and the vanishing factors occur at the two indices for which $(\zeta^i m+\zeta^{-i}n)^3\equiv-m^3$. Thus $a\equiv m^3$, contradicting that $U,\bar U$ are units. As in §3, $D$ is a local cube since $a$ reduces to a cube; hence $[\Theta]=[D_{i-1}/D_{i+1}]=[u]$. Since $r$ has negative valuation and $N$ is a unit, $Z\cdot3r$ is a unit. The two terms of (3) cancel.

### 4.4. $D,d$ nonunits, $U,\bar U$ units, one of $m,n$ a nonunit

By primitivity just one of $m,n$ is a nonunit and $a$ is a unit reducing to the negative cube of the other. Put $z=v(d)$, $w=v(mn)$. Then $D$ is a local cube. If $z<w$, then all $D_i$ have ratios which are principal units, $v(r)=w-z>0$, and both terms vanish. If $z>w$, or $z=w$ and all $D_i$ have valuation $w$, then $v(r)=v(\Theta)=0$, $v(1+r)\equiv0\bmod3$, and again both terms vanish.

In the remaining case $z=w$ and one $v(D_i)=w+l$ with $l>0$. There can be only one such factor, by taking differences of the three expressions. Here $3\mid l$, $v(r)=-l/3$, and $[\Theta]=[D_{i-1}/D_{i+1}]$. Subtracting the factor $D_i$ from numerator and denominator does not change this local ratio modulo cubes. As in §3, the resulting ratio reduces to
$$
 \frac{(\zeta^2-1)(M-\zeta N')}{(\zeta-1)(M-\zeta^2N')}.
$$
For $m$ a nonunit this is $-\zeta$, and for $n$ a nonunit it is $-\zeta^2$, precisely the corresponding residue of $u$. Thus $[\Theta]=[u]$ and the two terms once more cancel.

### 4.5. $D,d$ nonunits, $m,n$ units

Now $a$ is a nonunit, $m^3\equiv-n^3$, and $u\equiv-1$ so its class vanishes. There is exactly one $i$ with $D_i$ a nonunit; the other two are cubes locally. Thus $[\Theta]=-i[D_i]$. If $v(a)\equiv0\bmod3$, the valuation of $D_i$ is divisible by three. The second argument in (3) then has valuation divisible by three, but $r$ might have negative valuation. In that case $v(D_i)>v(a)=3v(d)$, and $a=D_i-(\zeta^i m+\zeta^{-i} n)^3$ is a local cube, forcing $D_i$ a local cube too. When $v(r)>0$, one has $v(D_i)=3v(d)<v(a)$, so $D_i\sim d^3$ again a local cube. If $v(r)=0$, both arguments of the second term in (3) are units modulo cubes. This proves all the required vanishings except (4). There (5) follows since $v(D_i)\equiv v(a)\not\equiv0\bmod3$ forces $v(a)<3v(d)$, so $r^3\equiv-1$.

A last simplification of (5) is that $3r$ can be replaced by $1/(1+r)$ inside it. If $r\not\equiv-1$, substitute $r\equiv-\zeta^l$ with $l\ne0$ to get $[1+r]=-[3r]$. If $r\equiv-1$, use $1+r^3=d^3/D$ and the fact that $1-r+r^2\equiv3$, giving the same identity modulo $[D_i]$.

**Status.** Subject to the toric calculation and the compatibility of signs in C23/fermat.md, this reduces the tame toric sum to the explicit opposition primes (4) and the wild value of (3). That reduction does not establish that the remaining opposition or wild terms vanish. The adjustment of any separate wild $\phi\cup\psi$ term must also be accounted for.

### 4.6. One further cancellation

In fact replace (3) globally by
$$
             \mathcal B' = Z\cup u + 3(1+r)\cup\Theta.          \tag{7}
$$
Here $3(1+r)$ denotes a Kummer argument, not multiplication in the vector space. This preserves all the preceding local invariants away from (4) at tame primes. For $r$ a nonunit with negative valuation, $(1+r)/r$ is a principal unit. If $v(r)>0$, the preceding cases give $[\Theta]=0$. If $r$ is a unit outside (4), each of $v(\Theta),v(1+r)$ is a multiple of three, or $i=0$ in §4.5 and $[\Theta]=0$.

At (4) let $r\equiv-\zeta^l$. For $l=0$, $1-r+r^2\equiv3$ and hence $[3(1+r)]=-[D]=-[a]$. For $l\ne0$, the identity $(1-\zeta^l)^2=-3\zeta^l$ gives $[3(1+r)]=-l[\zeta]$. Together with $[\Theta]=-i[a]$ this gives
$$
       \operatorname{inv}_v\mathcal B'
              =il\operatorname{inv}_v([\zeta]\cup[a]).       \tag{8}
$$
Only split $p\equiv4,7\bmod9$, with both $i,l\ne0$, can therefore contribute. In the normalization with $\zeta$ identifying the cubic residue of a unit with its exponent, the weighted residue is $il\, v_p(a)(p-1)/3\bmod 3$, up to the single convention sign for the invariant.

For the deep wild chart with adjusted $u=1+O(\lambda^7),s=1+O(\lambda^8)$, gap depth at least nine and $\beta=0$ in the adjusted frame, C23's computation gives $\Theta=0$ and $Z=[3]$ in local Kummer coordinates. The rotation to $b=0$ changes $[u]$ only by a multiple of $[\zeta]$, and $[3]\cup[\zeta]=0$ by global reciprocity. Thus $\operatorname{inv}_3\mathcal B'=0$ in this case. This is a separate calculation from $\operatorname{inv}_3(\phi\cup\psi)$, which C23/phi.md finds nonzero at gap depth nine. With the toric conventions of C23/fermat.md, the remaining fourth test divided by the common unit equals
$$
           \operatorname{inv}_3(\phi\cup\psi)
              +\sum_{v\text{ in }(4)} il\operatorname{inv}_v
                                        ([\zeta]\cup[a]).      \tag{9}
$$
This reduction is conditional on the cited toric and wild comparisons in the same frame; in particular one must track any $\beta$-shift needed to rotate $b$. No cancellation between the two terms in (9) is asserted here.

## 5. Checks and scope

The companion reciprocal.py checks (3), (5), (7), (8) using valuations and leading coefficients of local inputs at the split primes 7, 13, 19, 31, 37 and 43. It computes both embeddings via a lifted cube root of unity and selects $h\ge j'$. For each primitive integral tuple with $a/D$ a local cube, it uses the three possible local cube roots. When $r$ approaches $-1$, the leading term of $1+r$ is obtained from $d^3/(D(1-r+r^2))$. In the range $h>2j'>0$ the cyclotomic condition in §4.2 is imposed when needed. Exact-zero or insufficient-precision inputs are skipped. These are local computations without a global rational solution or the full list of geometric hypotheses. The default run checked 23,613 cases, including 2,718 nonzero right sides of (8), without a discrepancy.

An exploratory linear search among 90 elementary Kummer products in this script fails on these inputs to produce the right side of (8) in isolation. This negative search is only about the finite list of classes on the enlarged local input set. In particular a reciprocal expression requiring a rational $s$ or further marked hypotheses would not be ruled out. The optional geometry and corestriction modes are experimental. Two pitfalls are that choosing the smaller $s$ separately at different primes is not a single global choice, and that in a totally ramified local cubic the angular coefficient of $\zeta^i\sqrt[3]a$ changes when $i$ changes. Both issues matter for proposed extra cancellations.

The identity
$$
                 \boxed{\qquad \psi=[N/3]\qquad}
$$
in the $b=0$ frame follows directly from $\psi=[3s(s+1)A_0]$, $[s(s+1)]=[dN/D]$ and $[a/D]=0$. It is independent of the choice $s$ or $1/s$. Thus the right side of (7) can also be written $(\psi-[3]-[1+r])\cup u+[3(1+r)]\cup\Theta$.

The paired terminal argument in C14/paired-graph.md and C15/paired.md is a separate prospective bypass in cases with an active exceptional tame site. It does not follow from these computations. Conversely (9) is not needed in a case where the hypotheses of a bypass have already been independently verified.
