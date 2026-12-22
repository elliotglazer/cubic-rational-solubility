# Explicit Kummer representative and Steinberg primitive in the signed diagonal case

Use the ordered signed diagonal case over the original rational ground field in §§102–103. Assume the Picard and Kummer identifications of C29/result.md §§2–4 (in particular its frame and the unramified assertion at three), the cube conditions of scalarzero:opposition, and nonzero $\alpha$. Work over $K_0=\mathbf Q(\zeta)$ and write classes in $K_0^\times/K_0^{\times3}$ additively. All formulas precede auxiliary base change. They are calculations on the fixed labels, independent of the final common twist.

Take $p=-q$ as in result.md. Then $s^3=x-y,\ u^3=x/(1-y)$ with $s$ rational and $u\bar u=1$. Choose the root $u$ which is $1$ or $-1$ modulo $\lambda^3$ at three, $\lambda^2=-3$. Indeed it is a unit there and multiplication by $\zeta$ can remove its depth-one term. The norm condition then removes its depth-two term. Up to a fixed nonzero factor for each character and in the corresponding adjusted frame, the two additive characters have the representatives
$$
 \boxed{\quad
 A=\left[\frac{u^3-s^3}{1+s^3}\right],\qquad
 B=\left[\zeta\frac{(u-\zeta s)(us-\zeta^2)(s+\zeta^2)}
                          {(u-\zeta^2 s)(us-\zeta)(s+\zeta)}\right].\quad}    \tag{1}
$$
Thus $\alpha$ is a fixed nonzero multiple of $A$ and $\beta$ one of $B$. In another signed frame the latter may have an added multiple of $A$. Section 4 gives an explicit primitive of the alternating product $A\wedge B$ in terms of Steinberg products. This is relevant to the remaining triple symbol in C29/four.md §5. It does not prove that symbol vanishes.

## 1. Labels

The exceptional denominator $s=-1$ is excluded in §5 below. Accordingly
$$
 x=\frac{u^3(1+s^3)}{1+u^3},\quad
 y=\frac{u^3-s^3}{1+u^3},\qquad
 x-1=\frac{u^3 s^3-1}{1+u^3}.
$$
Write $D_i=[u-\zeta^i s],\ E_i=[us-\zeta^i],\
 C_i=[u+\zeta^i],\ S_i=[s+\zeta^i]$ and $a=[\zeta]$. Lowercase $d,e,c,S$ denote the respective unweighted sums, and $d_1,e_1,c_1,S_1'$ the sums with weights $i$, for $i=0,1,2$. Thus
$$
 d+e=2S,\qquad A=d-S=S-e,\qquad B=d_1-e_1-S_1'+a.
$$
The first equality is exactly the cross-ratio cube condition. In the fixed ordering $p=[x/y]=-A$. Both $A,B$ are anti-invariant cube classes. For $B$ this follows from $\bar D_i=E_i-[u]-i a,\ \bar E_i=D_i-[u]-i a,\ \bar S_i=S_{-i}$. The opposition is a fixed nonzero multiple of $S-c$ by scalarzero:opposition.

## 2. Valuations away from three

Write $v$ for a finite-place valuation outside three and identify all valuations of cube classes with their reductions modulo three. When $v(A)\ne0$, result.md §3 gives $u\equiv\zeta^j,\ s\equiv\zeta^k$. The prime is split and odd. Only $D_{j-k}, E_{j+k}$ can contribute to $B$, with valuations $v(A),-v(A)$ respectively since the $S_i$ are units. Thus
$$
                         v(B)=-j\,v(A).
$$
This matches the second residue calculation of result.md (2) up to a common unit, in the frame with $c_0=0$.

If $v(A)=0$, all three sums $d,e,S$ have the same valuation modulo three. First suppose $u,s$ are units. In each family $D_i,E_i,S_i$ at most one valuation is nonzero, since $\zeta$ has order three in the residue field. If the common valuation modulo three vanishes, we are done. Otherwise $s\equiv-\zeta^k,\ u\equiv-\zeta^j$, because both $S$ and $d$ have positive valuation. The possible indices are then $j-k,j+k,k$, so the multiplier in $v(B)$ is $(j-k)-(j+k)-k=0\bmod3$. This includes the prime two.

If one of $u,s$ is not a unit, the $S_i$ have equal valuations when $s$ is not a unit. If only $u$ is a nonunit then the $D_i$ have equal valuations, so $S$ has valuation zero modulo three, and each $S_i$ does as only one can have positive valuation. Thus $d,e,S$ all have zero valuation modulo three. The three valuations in the $D$ family are equal except possibly for a single larger one in the tie $v(u)=v(s)$. The excess is therefore divisible by three. The same proof works in the $E$ family using $v(us)=0$ for its tie. This again proves $v(B)=0\bmod3$.

## 3. The place at three

In the next calculation $v(\lambda)=1$. Put
$$
 N=\zeta(u-\zeta s)(us-\zeta^2)(s+\zeta^2),\qquad
 M=(u-\zeta^2 s)(us-\zeta)(s+\zeta).
$$
Multiplication gives
$$
 \begin{aligned}
 N-M&=(\zeta-1)s(s-1)(u^2-u+1),\\
 N+M&=-\zeta^2(s+1)
       \{s(u^2-u+1)+2u(s^2-s+1)\}.
 \end{aligned}
$$
We claim $N/M\equiv\pm1\bmod\lambda^3$.

* If $v(s)\ne0$, $v(M)=3\min(0,v(s))$ and the first formula suffices since $|v(s)|\ge2$.
* If $s\equiv1\bmod3$, $v(M)=0$ when $u\equiv-1$ and $v(M)=2$ when $u\equiv1$. In the latter case $v(s-1)\ge4$. Otherwise $v(1-s^3)=4$ whereas $v(1-u^3)\ge5$, so $v(y)=v(x-1)=4$, contradicting the cross-ratio cube condition. The first formula now suffices in either case.
* If $s\equiv-1\bmod3,\ u\equiv1\bmod\lambda$, one has $v(M)=1$. Here $v(s+1)\ge4$, since otherwise $v(x)=4$ and $y$ is a unit, again violating the norm ratio. Use the second formula.
* If $s\equiv-1\bmod3,\ u\equiv-1\bmod\lambda$, one has $v(M)=3$. The braces in the second formula have depth at least four. Indeed $u^2-u+1\equiv s^2-s+1\equiv3\bmod\lambda^4$, so the sum is $3s+6u\equiv0\bmod\lambda^4$. This gives the claim.

Therefore $B$ is unramified by the last-unit residue equation. By result.md §4 the same holds for the adjusted $\beta$. At all tame places where $A$ is unramified, $\beta$ is also unramified by the tame first-digit arguments of C14/scalar-audit.md §3. At the remaining places the proportionality of the inertia values was just proved. The discrepancy after multiplying by one fixed unit thus defines an everywhere unramified additive cubic character over $\mathbf Q$. It vanishes by the discriminant bound. This proves (1).

## 4. A short exterior identity

For nonzero $r,1-r$ let $\mathrm{St}(r)=[r]\wedge[1-r]$ denote the formal exterior product of their cube classes. In this section write $D_i^\circ,E_i^\circ,C_i^\circ,S_i^\circ$ for the actual linear factors used above, before taking their classes. With indices cyclic modulo three, the identity is
$$
\begin{split}
 A\wedge B={}&
 \sum_{i=0}^2\left(
   \mathrm{St}\left(\frac{D_i^\circ}{D_i^\circ-D_{i+1}^\circ}\right)+
   \mathrm{St}\left(\frac{E_i^\circ}{E_i^\circ-E_{i+1}^\circ}\right)\right)\\
 &+\sum_{i,j=0}^2 i\left(
   \mathrm{St}\left(\frac{C_i^\circ}{\zeta^{i-j} S_j^\circ}\right)+
   \mathrm{St}\left(\frac{s C_i^\circ}{\zeta^i S_j^\circ}\right)\right).
\end{split}                                                         \tag{2}
$$
This is an identity already in the exterior square of the vector space of cube classes. The factor differences in the first sum have classes $(i-1)a+[\lambda]+[s]$ and $(i-1)a+[\lambda]$. In the second sum the numerator minus denominator is respectively $D_{i-j}^\circ,E_{i+j}^\circ$. Expanding the first sum gives $d\wedge d_1+e\wedge e_1-(d+e)\wedge a$. In the second sum all terms with $C_i$ vanish by $d+e=2S$, and the terms with $[s]$ vanish by summing the weights. The rest is
$$
         -S\wedge(d_1+e_1)-S_1'\wedge(d-e)+a\wedge e.
$$
These formulas give (2) immediately. Without imposing the relation, the right side minus the left is
$(c_1-e_1+S_1'-a)\wedge(d+e+S)$. The formal calculation can also be checked by running stein.py in this directory.

Map $X\wedge Y$ to the alternating cup of the corresponding Kummer characters, $X\cup Y-Y\cup X$. An ordinary cochain primitive for each term of (2) is given explicitly by the usual norm construction, recalled here to fix conventions. Choose $t^3=r$, $n_j=1-\zeta^j t$, $z=n_1 n_2^2$, and $w^3=z,\ m^3=1-r$. Put $X=[r],Y=[1-r]$ now as characters. Write $T_i=\prod_{0\le j<i} n_j$ for $0\le i\le 2$. For a group element $g$ with $i=X(g)$ represented by $0,1,2$, define $F(g)$ by
$$
                        g(w)/w=\zeta^{F(g)} T_i/m^i .
$$
Indeed rotation by one sends $z$ to $z n_0^3/(1-r)$, proving the formula. For $g,h$ the products $T_i\cdot g(T_{X(h)})$ acquire a factor $1-r=m^3$ exactly on crossing three. Consequently $dF=Y\cup X$. As $d(XY)=-X\cup Y-Y\cup X$ for the pointwise product, $-2F-XY$ is the desired alternating primitive. The sum weighted as in (2) therefore realizes $dL=A\cup B-B\cup A$ over $K_0$. One may project to the required sign by averaging, or compute directly over $K_0$. Ambiguity by global characters disappears in reciprocal sums. This construction does not determine the vanishing of the sum of local invariants against $\psi$.

## 5. The exceptional denominator

If $s=-1$ then $x=\lambda v,\ y=x+1$ with $v\in\mathbf Q^\times$. A rational cube $D^3=N(x)/N(y)$ would give
$$
                    X=3/D,\quad Y=3/v,\qquad Y^2=X^3-27.
$$
This curve has no rational point with $Y\ne0$. Here is a short check. Translate $X$ by 3 to get $E:y^2=x^3+9x^2+27x$. For a curve $y^2=x(x^2+a x+b)$ use its degree-two map to the curve with $a'=-2a,\ b'=a^2-4b$, given by $(x+a+b/x,y(1-b/x^2))$. It kills $(0,0)$. Applying the same formula back with the new coefficients then dividing coordinates by 4 and 8 gives a composite equal to duplication, by substitution. The image away from the origin and $(0,0)$ consists exactly of points whose first coordinate is a square: solving the quadratic for $x$ gives discriminant $y'^2/x'$, and the sign of $y$ is chosen to match. The analogous statement on the reverse map follows by swapping the curves.

The squarefree part of the first coordinate divides $b$ (negative valuations must be even, and so must positive ones away from $b$). On $E$ this gives only $1,3$, by positivity. On its partner $a'=-18,\ b'=-27$, the class $-1$ would give
$w^2=-U^4-18U^2 V^2+27V^4$
for coprime integers $U,V$, impossible since reduction modulo 3 forces $3\mid U$ and then the right side has valuation three. Translation by $(0,0)$ multiplies the first-coordinate class by $b'$, so 3 is excluded too. On either curve one may thus translate by the indicated two-torsion point to get a point in the image from its partner. Because the partner's two-torsion is killed by the reverse map, this shows every $P\in E(\mathbf Q)$ has form $2Q+T$, with $T$ zero or $(0,0)$.

For clarity this descent only needs the elementary height estimate for doubling. The first-coordinate rational function is $(x^2-b)^2/(4x(x^2+ax+b))$, a degree-four map without common factors. The logarithmic height of its value differs from four times that of $x$ by a bounded amount: the homogeneous numerator and denominator have a positive maximum on the compact real unit boundary, and their common divisor on coprime integer coordinates divides a fixed nonzero resultant. Thus iterating $P=2Q+T$ gives bounded heights after finitely many steps (translation sends $x$ to $b/x$). Repetition proves $P$ torsion. Reduction at 5 and 7, with six and twelve points respectively, bounds the torsion order by six. The three-division polynomial $3X(X^3-108)$ on the original model gives no rational three-torsion, and $X=3$ is the only rational two-torsion abscissa. This proves the exclusion.
