# C12. The height-three commuting exceptions on the norm pair

This note classifies the negative commutants in [C25/commutator.md](../C25/commutator.md) §6 for full rotation image. For the geometric translation below assume the degree-three Picard description of [C17/picard.md](../C17/picard.md) and the conventions of [firstdigit.md](firstdigit.md). These calculations concern the first derivative only. At height three the absence of a negative commutant is sufficient in that argument. Its presence by itself implies no obstruction to solubility.

## 1. Two signatures and two matrix patterns

Let $B=D-\tau I$ be the self-adjoint matrix in the signature $\operatorname{diag}(1,-1,1)$ on $M=\langle e,r,t\rangle$, with conjugation signs $(-\epsilon,1,\epsilon\delta)$. Thus
$$
 B=\begin{pmatrix}
       0&b&-\gamma\\-b&U&G\\-\gamma&-G&V
    \end{pmatrix}.
$$
The three additive rotation characters $b,\psi,\gamma$ are independent and of signs $\epsilon,+,\delta$. The signs on $U,V,G$ are $-,-,-\epsilon\delta$, respectively. The negative commutant is nonzero exactly in one of the following cases, with $k=\pm1$ and **equalities of full characters**.
$$
\begin{array}{c|c|c|c|c}
    (\epsilon,\delta)&U&V&G& L\\\hline
    (+,-)&k\gamma&0&kb&-B_b\\
    (-,+)&kb&-kb&k\gamma&-B_\gamma
\end{array}                                                        \tag{78}
$$
Here the final column generates the negative commutant, and the subscripts on $B$ denote coefficients after the indicated identities.

Indeed a commuting $L$ is determined by $Le=w$, since the $B_ge$ span $\langle r,t\rangle$. It is self-adjoint. The difference $L^\dagger-L$ on $e$ pairs to zero with $e,B_ge$ by symmetry and commutation, then vanishes everywhere by the same spanning argument. A negative $L$ has $w\in\langle r,t\rangle$ of sign $\epsilon$. For $(-,-)$ there is no such nonzero vector. For $(+,+)$ restrict to a positive sign section of the evaluation map onto $b,\gamma$, where the lower block vanishes. Then $Lr,Lt$ lie in $\langle e\rangle$ by the sign. Commuting on $t$ with $B_b$ and on $r$ with $B_\gamma$ gives $Lt=Lr=0$, whence $w=0$.

For $(+,-)$ normalize $w=r$. The identity $Br=-bLr-\gamma Lt$ gives $U=k\gamma,G=l b,Lr=-e+l t,Lt=-k r$. Self-adjointness gives $l=k$. In $B Lr=L Br$ the $t$-entry gives $\gamma+kV=k^2\gamma$. Since $\gamma\ne0$ this forces $k\ne0$, so $k^2=1$ and $V=0$.

For $(-,+)$ normalize $w=t$. The identity $Bt=-bLr-\gamma Lt$ gives $G=k\gamma,V=l b,Lr=-l t,Lt=e-k r$, and self-adjointness gives $l=-k$. The $r$-component of $B Lt=L Bt$ gives $-b-kU=k^2 b$. Since $b\ne0$ we get $k\ne0$, hence $k^2=1$ and $U=kb$.

In the first row $L^3=L$ with three distinct eigenvalues and $B_\gamma=-k(I+L^2)$. In the second $L^3=0$, $L^2\ne0$, and $B_b=k(L^2-I)$. Direct multiplication verifies both converses. In particular all the $B_g$ commute in either case.


## 2. Ordered roots and rational classes

Take rational $p,r_0$ in the normalized norm family, four distinct nonzero roots
$$
 x=U_+,\quad y=U_-,\quad u=V_+,\quad v=V_-,\qquad
 xy=uv=d=-1/(27p),\qquad x+y=r_0,\quad u+v=r_0-1.
$$
Work over $\mathbf Q(\zeta,x,y,u,v)$, or a larger field of degree prime to three, which preserves cube-class relations by the norm. The sign involution is assumed to invert $\zeta$. In particular if it is actual complex conjugation the quadratic fields exchanged by it are imaginary. The first digit gives
$$
 b=[x/y],\quad G=[u/v],\quad
 \gamma=-[J],\quad
 U=[(x-y)/d],\quad V=[(x-y)/(u-v)],\qquad
 J=\frac{(x-u)(y-v)}{(x-v)(y-u)}=\frac vu\left(\frac{x-u}{x-v}\right)^2.
                                                                    \tag{79}
$$
Here scalar brackets denote additive cube classes, with a common normalizing unit absorbed. $U,V$ are rational classes, since $[\sqrt{d'}]=-[d']$. The relation $(x-u)(x-v)=x$ follows by substituting the sum and product.

In the first row of (78) swap $u,v$ to arrange $k=1$. The nonzero equality $[u/v]=[x/y]$ forces the two pairs to have the same permutation sign over $\mathbf Q$, since an automorphism swapping only one pair would negate only one class. Moreover the sign of the additive character $b$ is positive, so the negative involution exchanges $x,y$. Thus the two pairs generate the same genuine quadratic field $F$. In the second row swap $x,y$ to arrange $k=1$. The nonzero equality $b=U$ forces $x,y$ to be rational by the same argument. The involution exchanges $u,v$ since $G=\gamma$ has positive additive sign, so again there is a genuine quadratic field $F$. Write $\bar{\phantom z}$ for its nontrivial automorphism. The relations between classes of elements of $F$ can be checked in $F$ itself by the norm.

## 3. The first row is parametrized by two rational variables

Here $[u/v]=[x/y]$ means $a=u/x$ is a cube in $F$, since $v=y/a$. Also $a\bar a=1$. The identity $V=0$ means $d_1=(x-y)/(u-v)=h^3$ with $h\in\mathbf Q^\times$. We have $a\ne1$, and $d_1=-1$ forces $a=-1$ by $(1+a)(x-y/a)=0$. If $a=-1$ then $u=-x,v=-y,r_0=1/2$, and the last condition is $[16(x-y)]=0$. The associated Picard curve has the elliptic quotient $Y^3=A(S-x^2)(S-y^2)$ via $S=T^2$. This slice is excluded whenever one assumes no further geometric elliptic factor of this type.

Outside this slice the trace difference and $d_1$ give exactly
$$
 t=-\frac1{(a-1)^2(1+d_1)},\qquad
 x=t(a-d_1),\quad y=t a(1-a d_1),\quad u=ax,\quad v=y/a.            \tag{80}
$$
Substitution gives
$$
   J=\frac{(a-d_1)(1-a d_1)}{a(1+d_1)^2},\qquad
   \frac{x-y}{xy}J=-\frac{(a-1)^3d_1(a+1)}{a^2(1+d_1)} .
$$
Thus $U=\gamma$ says $(a+1)/(1+h^3)=z^3$ in $F$. Its conjugate is $z^3/a$, hence $a=(z/\bar z)^3$ and $z^{-3}+\bar z^{-3}=1+h^3$. With $\nu=z^{-1}$, $s=\operatorname{Tr}(\nu)$, we have $s\ne0$. The whole parametrization becomes
$$
 \boxed{\quad h,s\in\mathbf Q^\times,\quad
       \nu^2-s\nu+\frac{s^3-1-h^3}{3s}=0,\quad
       a=(\bar\nu/\nu)^3,\qquad d_1=h^3 .\quad}                     \tag{81}
$$
Conversely restrict to the open where the formulas have nonzero denominators and the roots in (80) are distinct and nonzero. Require also an irreducible quadratic in (81) with the prescribed sign. Conjugation exchanges $x,y$ and $u,v$, hence $r_0=x+y,p=-1/(27xy)$ are rational. The trace identity proves all first-row cube relations. As throughout, the separate full rotation hypothesis still requires $b,\gamma\ne0$ and a third independent character $\psi$.


## 4. The second row is a cyclic cover of a rational plane

The second row is equivalent to
$$
             [(x-y)/x^2]=[(u-v)y]=[(x-u)/(x-v)]=0.                 \tag{82}
$$
The first identity follows from $U=b$. Using it, $V=-b$ becomes the second. The formula for $J$ in (79) gives the third. Put $T=x-v$. By $(x-u)(x-v)=x$ the third identity gives $[x]=2[T]$. Thus $[x-y]=[T]$ and we may choose $A\in F$ with
$$
        A^3=\frac{x-v}{x-y},\qquad B=\bar A,\qquad
                 D=A^3+B^3-1=\frac1{x-y}.
$$
The ordered roots are then
$$
 x=\frac{A^3 B^3}{D^2},\qquad y=\frac{(1-A^3)(1-B^3)}{D^2},
 \qquad u=\frac{B^3(1-B^3)}{D^2},\qquad
 v=\frac{A^3(1-A^3)}{D^2}.                                         \tag{83}
$$
Since $u-v=(A^3-B^3)/D$, the one remaining condition is that $(A^3-B^3)(1-A^3)(1-B^3)$ be a cube in $F$. Write $S=A+B,N=AB,\Delta=S^2-4N$. Then $A^3-B^3=\sqrt{\Delta}(S^2-N)$ and $(1-A^3)(1-B^3)=1-S^3+3SN+N^3$. Hence the rational equation is
$$
     \boxed{\qquad W^3=\frac{(S^2-N)(1-S^3+3SN+N^3)}{S^2-4N},
              \qquad S,N,W\in\mathbf Q.\qquad}                     \tag{84}
$$
Conversely take any such parameters, a genuine quadratic with the prescribed sign $A^2-SA+N=0$ and $B=S-A$, and (83) with $D\ne0$, distinct nonzero roots. The first and third conditions of (82) follow immediately. The second follows from (84). The sum and product identities of §2 hold, so this gives rational $p,r_0$ as before. In testing full rotation image one can use
$$
 b=-[1-S^3+3SN+N^3],\qquad \gamma=[(1-B^3)/(1-A^3)].
$$
For example the simple rational curve $N=1,\ S=(1-2q^3)/(1+q^3)$ in (84) is excluded by $\gamma=0$.


A different curve $S=-N$ gives
$$
 W^3=(N-1)^3\frac{2N+1}{N-4},\qquad
                 N=\frac{4q^3+1}{q^3-2},\qquad W=(N-1)q.
$$
This time $b=[(q^3+1)/3]$, and $B=-A/(1+A)$ gives $\gamma=[(1+2A)/(1-A)]$. Both can be nonzero, as in the next section.

## 5. Geometrically simple examples in both rows

I use the rational parameters found by C25 in [picard_examples.py](../C25/picard_examples.py). The second parameter there is on the curve just given. In the table $d=-1/(27p)$.

| Row | Parameters | $r_0$ | $d$ | Quadratic field |
| --- | --- | ---: | ---: | --- |
| $+,-$ | $s=-2,h=2$ | $-409/154$ | $319345/94864$ | $\mathbf Q(\sqrt{-66})$ |
| $-,+$ | $q=-2$ | $61543000/3845521$ | $945923832000000/14788031761441$ | $\mathbf Q(\sqrt{-31})$ |

For the first row put $A_0=a+1/a=(1+h^3)^2/N(\nu)^3-2$. The trace and product in (80) are $(h^3 A_0-2)/d_0,\ (1-h^3 A_0+h^6)/d_0^2$, respectively, with $d_0=(A_0-2)(1+h^3)$. For the second use (83). The following residues in the same ordering certify independence of $b,\gamma$, by direct substitution in (79). All four rational primes split in the ordered field including $\zeta$.
$$
\begin{array}{c|r|c|c}
   &\text{prime}&(x,y,u,v)&\text{only nonzero of } b,\gamma\\\hline
   +,-&127&(20,26,38,7)& b\\
   +,-&61&(5,7,13,59)&\gamma\\
   -,+&373&(210,65,362,285)& b\\
   -,+&109&(101,82,58,15)&\gamma
\end{array}
$$
For example take the cubic field $D$ inside $\mathbf Q(\zeta_{79})$. Its rotation $\psi$ is ramified at 79 where the displayed characters and ordered fields are unramified. This gives full rotations, with the exchange at complex conjugation. Also 331 and 97 split in this $D$, so the second-digit examples of [C25/second.md](../C25/second.md) still have trivial rotations there. The polynomial $p z^3+z+r_0-1$ has simple roots modulo 79, for example 23 in the first row and 2 in the second. This only verifies the necessary ramification test at 79. No assertion on all local conditions or on rational points of these two surfaces is needed.

Both Picard Jacobians are **absolutely simple**. Consider the untwisted curve
$$
        Y^3=(T^2-r_0 T+d)(T^2-(r_0-1)T+d).
$$
The twists are geometrically isomorphic. The data below are verified in [simple.py](simple.py). The prime $P$ is one of good reduction since $d,(r_0^2-4d),((r_0-1)^2-4d)$ are units there. The counts $n_i$ are the numbers of points over fields of size $P^i$. They are obtained by looping over $T$ with one point at infinity and $0,1,3$ affine points according to the cubic residue of the right side.

| Row | $P$ | $r_0,d\bmod P$ | $n_1,n_2,n_3$ | $a,b',c$ | $\ell$ |
| --- | ---: | --- | --- | --- | ---: |
| $+,-$ | 19 | $14,15$ | $19,365,7240$ | $-1,2,125$ | 137 |
| $-,+$ | 43 | $41,8$ | $39,1817,80352$ | $-5,-4,343$ | 101 |

By the usual point-count formula for a curve and Newton identities, the Frobenius polynomial on the Tate module is
$$
       f=X^6+aX^5+b'X^4+cX^3+Pb'X^2+P^2aX+P^3 .
$$
We supply the power detail of the good-reduction test used also in the project's notes/fano-shallow-torsion.md. In the residue ring of $f$ modulo $\ell$, write $u=X\bmod f$. The program checks
$$
    u^{\ell^6}=u,\quad \gcd(f,X^{\ell^j-1}-1)=1,\quad
              u^{m(\ell^j-1)}\ne1
              \qquad(j=2,3,\ 1\le m\le1800).
$$
The first two tests give irreducibility modulo $\ell$. The third gives orbit size six for $u^m$ for each indicated $m$. If two distinct characteristic-zero Frobenius roots had the same positive power, their ratio would have some order $m$ with $\varphi(m)\le6\cdot5=30$ by the degree of the pair. Since $\varphi(m)^2\ge m/2$ by multiplication over prime powers, $m\le1800$. Reduction at $\ell$ then contradicts the orbit size test. Therefore every positive power has six distinct eigenvalues, and its polynomial remains irreducible over $\mathbf Q_\ell$ by transitivity on the original roots. A geometric proper abelian subvariety would be defined over some finite extension and would give a nontrivial proper $\mathbf Q_\ell$-subspace stable under a positive power of Frobenius, impossible.

All these witnesses depend only on finitely many congruences and the strict real inequalities for the signs. Thus infinitely many rational parameters in each family have the same properties. The first derivative alone cannot dismiss the two rows as geometrically impossible.


## 6. A local exclusion in the first simultaneous-zero family

Continue §3 and [C25/descent.md](../C25/descent.md) §2. Use $n=N\nu,\ \Delta=s^2-4n,\ E=s^2-n,\ P=n^3-h^3$. Let $q>3$ be a rational prime at which $s,n,h$ are units, $h^3\not\equiv1\bmod q$, and $m=\operatorname{ord}_q(P)>0$ is prime to three. Suppose the first-row negative test $R_0$ in (75) of C25/descent.md is already zero over $F(\zeta)$, with $F=\mathbf Q(\nu)$. Suppose also that the cyclic cubic field $D$ is cut out over $\mathbf Q(\zeta)$ by $M/\overline M$, where now the bar on $M$ inverts only $\zeta$, and
$$
         M=(n-\zeta h)(\nu-\zeta h)(\bar\nu-\zeta h).
$$
These are the conditions forced by the simultaneous zero of that reference for $F\ne\mathbf Q(\zeta)$, cyclic $D$, and nontrivial positive test before restriction. Write the surface as $N_D(y)=p Z^3+ZT^2+r_0T^3,\ T=\operatorname{Tr}(y)/3$.

Then $n\equiv h\bmod q$. If $D$ ramifies at $q$, choose $\zeta$ modulo $q$ so the unordered reductions of $\nu,\bar\nu$ are $\zeta^2,h\zeta$. This choice exists and is unique. In that case
$$
 X(\mathbf Q_q)\ne\varnothing
       \quad\Longleftrightarrow\quad
             \zeta^2\frac{1-\zeta^2 h}{1-h}\in\mathbf F_q^{\times3}.
                                                                      \tag{85}
$$
If $D$ is unramified at $q$, local points always exist under these hypotheses.

**Proof.** Identities (80)–(81) give
$$
 \Delta E^2=(1+h^3)^2-4n^3,\qquad
 d=\frac{n^3P}{\Delta^2 E^4},\qquad
 r_0=\frac{h^3(1+h^3)-2n^3}{\Delta E^2},\qquad
 p=-\frac1{27d}.
$$
Thus $\Delta E^2\equiv(1-h^3)^2$ is a nonzero square modulo $q$ and $F$ splits there. At one prolongation we have $\nu^3\equiv1,\ \bar\nu^3\equiv h^3$ since the sum and product are $1+h^3,n^3$. Write $\nu\equiv\zeta^i,\ \bar\nu\equiv h\zeta^j$ in the residue field with $\zeta$ adjoined. Both $\nu^3-1$ and $\bar\nu^3-h^3$ have order $m$, since the other factors in
$$
  (\nu^3-1)(\bar\nu^3-1)
      =(\nu^3-h^3)(\bar\nu^3-h^3)=P
$$
are units in the respective products. The valuation modulo three of
$$
 R_0=\varphi(h/\bar\nu)+\varphi(1/\nu)
                     -\varphi(h/\nu)-\varphi(1/\bar\nu),\qquad
 \varphi(z)=\left[\frac{1-\zeta^2 z}{1-\zeta z}\right]
$$
is $-(i+j)m$. Hence $i+j=0$ modulo three, proving $n\equiv h$. If $i=j=0$, $M/\bar M$ is a unit so $D$ is unramified. Otherwise $\zeta\in\mathbf F_q$, and by choosing the orientation we have $i=2,j=1$. The valuation of $M/\bar M$ is $m$, giving total ramification.

In the unramified case $r_0\equiv h^3/(h^3-1)$ is a unit distinct from 1. If the algebra is split take a nonzero element of trace and norm zero and $Z=0$. For an unramified cubic field take $T=1,Z=0$. Choose $u\bmod q$ such that $x^3-3x^2+ux-r_0$ has no root. At most $q-1$ values of $u$ are excluded by the possible nonzero roots. This irreducible polynomial lifts a generator with trace three and norm $r_0$.

In the ramified case, any unit norm from an element of trace three is congruent to 1 since its conjugates reduce equally. For $T=1$ and $\operatorname{ord}_q Z>m/3$, the right side reduces to $r_0\ne1$, impossible. For smaller orders the $p Z^3$ term dominates and the right side has cube class $[p]$. The same holds with $T=0$, where $Z\ne0$ is required. Thus a necessary condition is that $p$ be a norm. Since $M/\bar M$ is a norm of valuation $m$, and unit norms are cubes by reduction and Hensel, this is exactly that $pM/\bar M$ be a cube. It suffices as well, since for $c^3=pM/\bar M$ the element $y=c/\sqrt[3]{M/\bar M}$ has trace zero and norm $p$.

Finally the three ratios in $M/\bar M$ have unit-leading values
$$
 -\zeta,\quad \frac{1-\zeta^2h}{1-h},\quad
 \frac{\bar\nu-\zeta h}{\bar\nu-\zeta^2h}
 =\frac{P}{(\nu^3-h^3)(\bar\nu-h)(\bar\nu-\zeta^2 h)^2}
 \ \sim\ \frac{P}{(1-h^3)\zeta^2}
$$
where the last equivalence is modulo local cubes, using
$(\zeta-1)(\zeta-\zeta^2)^2=\zeta^2(\zeta-1)^3$. Multiplication by $p\sim(1-h^3)^4/P$ proves (85).

**Example.** The simultaneous zero $s=-8,h=9$ in C25/descent.md §4 is geometrically simple by the same calculation as §5. At $P_{\rm good}=31$ its point counts are $(34,938,28885)$, the first three Frobenius coefficients are $(2,-10,-325)$, and the power test succeeds at $\ell=107$. However it fails (85) at 19. We have $n=207/4\equiv9,\ \nu,\bar\nu\equiv7,4$, $m=1$ and $\zeta=11$. The test value is 2, a noncube. Directly $M/\bar M=(45+8\zeta)/(45+8\zeta^2)$ has leading unit 2 at valuation one, whereas $19p\equiv8$. Thus $pM/\bar M$ reduces to 16, also a noncube in the same class. This surface has no $\mathbf Q_{19}$-point.


## 7. Changing the negative involution removes every noncyclotomic row at height three

There is an important freedom in §§1–6. **Take the exchanged case of cyclic cubic $D/\mathbf Q$**, full rotations and $m=3$ as the target Selmer height. Under the geometric and local input hypotheses of [tower.md](tower.md), the only possible exceptions *after choice of preliminary field* to the negative-commutant criterion of [C25/commutator.md](../C25/commutator.md) are
$$
 \begin{array}{c|c|c}
 (\epsilon,\delta)&\mathbf Q(x,y)&\mathbf Q(u,v)\\\hline
 (+,-)&\mathbf Q(\zeta)&\mathbf Q(\zeta)\\
 (-,+)&\mathbf Q&\mathbf Q(\zeta)
 \end{array}                                                         \tag{86}
$$
together with the full character identities in (78). These rows still admit the further test of [C25/second.md](../C25/second.md).

Indeed start with the positive field $K_0=\mathbf Q(\zeta,x,y,u,v)$, and choose its negative involution initially by complex conjugation. The positive field trivializes the first kernels and has the required cyclic D rotation. The residual signs follow from [C17/picard.md](../C17/picard.md) §5 with $\delta_D=1$. If a negative commutant occurs, §2 forces the ordered roots into a single genuine quadratic $F$, with exactly the field patterns of (86) but with $F$ in place of $\mathbf Q(\zeta)$. If $F\ne\mathbf Q(\zeta)$ choose instead the preliminary field $k=F$, with the *same* $K_0=k(\zeta)$. This choice must be made **before** constructing the seed, so its elliptic labels and conjugations use this new $k$. All ordered roots are now fixed by the new negative involution, and the three mixed first-kernel signs are all positive. Equivalently $b,\gamma$ are both negative additive characters, since their cube-class representatives are fixed and $\zeta$ is inverted. The independent $\psi$ is still positive by cyclicity of D. The two elliptic axes are still exchanged, since their interchange character is $\chi\delta_D=\chi$. Thus the new signs are $(\epsilon,\delta)=(-,-)$. There is no nonzero negative endomorphism of the mixed residual space.

Here the involution is an element of the finite quotient $\operatorname{Gal}(K_0/k)$, not an order-two absolute Galois element. On any finite set of the three-primary actions and cocycles used in the lifting construction its preimage is an extension of order two by a three-group. Cauchy's theorem supplies an involution there, which suffices for signed averaging and for the inert Frobenius prescriptions. Equivalently one can project on cohomology by the order-two action throughout. The line rotation quotient is already a three-group over $K_0$, and so are the higher torsion and cochain kernels by the same finite filtrations as in [tower.md](tower.md) §2. Prime-to-three auxiliary fields are taken first when needed, retaining this quadratic comparison by disjointness. No real-place approximation is needed since this $F$ is imaginary. The geometric Brauer–Manin input persists by transfer to the quadratic field as in paper/definitepair.tex. The construction of [support.md](support.md) uses precisely this quadratic extension and sign data, including the $(-,-)$ chart. Subsequent odd extensions and the disjoint quadratic direction-field choice preserve the involution on the fixed finite data. Thus [C25/commutator.md](../C25/commutator.md) applies at height three.

This conclusion does not settle even target heights or the rank bound (72). For noncyclic $D$ the same simple sign change applies if adjoining the quadratic sign field of D and all ordered roots still does not adjoin $\zeta$. No general assertion about noncyclic D is made here.

### A locally soluble example showing the value of the field choice

C25 found a simultaneous zero of the two second tests for the original complex conjugation in the first family at $s=-38/43,\ h=-35/43$. Then
$$
 n=56/129,\quad \Delta=-5300/5547,\quad F=\mathbf Q(\sqrt{-159}),
 \qquad r_0=676264631/188648200,\quad
 p=-4448517920405000/461838967679468421 .
$$
The trace in (76) of C25/descent.md equals
$962940602/27270901=(1079/301)^3-3(1079/301)$, and $M$ there is a rational multiple of $(25+3\zeta)^3=14977+4950\zeta$. Thus both tests vanish for any $\psi$. The ordered reductions $(134,57,20,7)$ modulo 163 and $(20,5,173,80)$ modulo 229 have respectively only $b$ and only $\gamma$ nonzero. The Jacobian is absolutely simple by [simple.py](simple.py), with reduction at 31, point counts $(28,926,30343)$, first three coefficients $(-4,-10,245)$ and power test at $\ell=107$.

For infinitely many cyclic $D$ these surfaces have points at every completion. Take $D$ inside $\mathbf Q(\zeta_l)$ of degree three for a large prime $l$ splitting in $\mathbf Q(\zeta)$, the splitting field of $pZ^3+Z+r_0-1$ and the cube-root fields of all the finitely many bad rational primes of the normalized form, including $2,3$. Include in the bad set all denominators, nonunit leading coefficients, discriminant primes and ramification of the ordered root and first-character fields. Chebotarev permits infinitely many choices. Then these bad primes split in D by the cyclotomic Frobenius formula. At split places one can take $Z=T=0$ and $y=(0,1,-1)$, and D is totally real. At $l$ a simple root of the displayed polynomial lifts and gives $T=1,y=1$. At every other prime the reduction is a smooth cubic surface since D is unramified and the two discriminants are units. Chevalley–Warning gives a projective residue point and Hensel gives a local point. The rotation of D is independent of the other two by ramification at $l$. In fact the H-sign field is $\mathbf Q(\sqrt{53})$ whereas D is cyclic, so [C21/pencil.tex](../C21/pencil.tex), Appendix B, gives a trivial Brauer quotient under the identification of that appendix. Here $H,G,J_0$ are irreducible by the nonzero rotations $b,G=b,\gamma$ and the Cardano identification in C17. The height-three construction is available on the alternate negative involution, irrespective of the zero of the original second tests.


## 8. The second cyclotomic row is impossible

The second row of (86) admits **no nondegenerate parameters**. Here $F=\mathbf Q(\zeta)$ and $A,B\in F$ are as in §4. Put $Z=(1-B^3)/(1-A^3)$. Then
$$
           Z(Z-1)=\frac{(A^3-B^3)(1-A^3)(1-B^3)}{(1-A^3)^3}
                            \ \in F^{\times3}
$$
by (84). The conditions of §4 ensure that $A,B\ne0$, $A^3,B^3\ne1$ and $A^3\ne B^3$.

**Elementary elliptic calculation.** Over the Eisenstein field $F$, the curve $Y(Y-1)=X^3$ has precisely nine rational points. Indeed the first Kummer map for the deck difference $\lambda$, via the function $Y$ as in [evaluation.md](evaluation.md), is supported at no finite prime. At every such prime a positive order of $Y$ forces $3\mid\operatorname{ord}Y$ since $Y-1$ is a unit. A negative order gives $2\operatorname{ord}Y=3\operatorname{ord}X$. At $Y=0,1$ and infinity the leading coefficients are cubes. The Eisenstein integers are Euclidean and their units modulo cubes are generated by $\zeta$. The first Kummer quotient therefore has dimension at most one. Its kernel is $\lambda E(F)$, and the torsion quotient alone has order three because $E(F)[\lambda]$ has order three. Hence the Mordell–Weil rank is zero, using $\lambda^2=-3$. At either split prime 7 and 13 the curve has good reduction with nine points over the prime field, by counting solutions to $Y(Y-1)=X^3$ and adding infinity. Prime-to-residue-characteristic torsion injects under reduction, so the total torsion has order at most nine. There are already the three branch points and the six points
$$
                  Y=-\zeta,\ -\zeta^2,\qquad X^3=-1 .
$$
This proves the assertion.

Consequently $Z=-\zeta$ after orienting the primitive root. Thus $B^3+\zeta A^3+\zeta^2=0$. Apply the **same** calculation to
$$
             Y=-\zeta^2 A^3,\quad 1-Y=-\zeta B^3,\quad X=-AB.
$$
Then $Y(Y-1)=X^3$ and $Y\ne0,1$, so $Y=-\zeta^2$ or $-\zeta$. The former gives $A^3=1$, excluded. The latter gives $A^3=\zeta^2$, impossible in $F$. This contradiction eliminates the row.

Combining §§7–8, for cyclic cubic D and full rotations only the first row with both ordered pairs over $\mathbf Q(\zeta)$ remains to be considered for the height-three commuting criterion. A separate local exclusion is in [local.md](local.md).
