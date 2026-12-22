# Preserving the inner defect while killing an additive discrepancy

The calculation in [flexible.md](flexible.md) repeats on two consecutive grades for every ramification index $e=3^n$ over $\mathbf Q_3(\lambda)$ in a family of fields. A cubic extension interchanges the signs of those two grades. Two successive cubic extensions restore the signs. In particular **any two additive discrepancies over the initial field can be made pure on both planes** while retaining its numerical first-space pattern. Only the low digit of each discrepancy needs to be killed.

## 1. The calculation at general ramification

Let $n\ge1$, $e=3^n$, $N=3e$, $m=(N-3)/2$. Let $H$ be a local field with residue field $k$ of odd degree $l$ over $\mathbf F_3$, uniformizer $\omega$, and an involution $\iota$ fixing the unramified subfield and negating $\omega$. Assume
$$
        3=-\omega^{2e}\pmod{\omega^N}.
$$
In particular $H$ contains a square root of $-3$ negated by $\iota$, using Hensel's lemma on $-3/\omega^{2e}$. Write $D_0=H^\iota$, so $[D_0:\mathbf Q_3]=el$. For a coefficient
$$
        B=1+[b]\omega^{N-2}+[a]\omega^{N-1}+O(\omega^N)
$$
write $\mathscr D_H(B)$ for the scalar first Kummer in cube classes of $H$, evaluated by $[t]$ in $z^3=B t(t-1)$. Here brackets on digits mean unramified lifts. If $b=0$ take $B$ invariant. We claim
$$
       \mathcal U_{m+4}\subset\mathscr D_H(B)\subset\mathcal U_{m+1}.
       \tag{1}
$$
The quotient $\mathcal U_{m+1}/\mathcal U_{m+4}$ consists of two genuine grades $m+1,m+2$. The image of the Kummer is **exactly** the subspace of [flexible.md](flexible.md) with $b'=b,a'=a$. For $b\ne0$ it is
$$
     \left\{\left(\frac{b x^3}2,\frac{(1+a)x^3-x-b^2 x^9}2\right):x\in k\right\}.
     \tag{2}
$$
For $b=0$ it is $\mathbf F_3 r\oplus R_r$ if $1+a=r^2\ne0$, where $R_r=\ker\operatorname{Tr}(r\,\cdot)$. Otherwise it is $0\oplus k$.

### Proof of the depth bound

We can take $t$ a unit. Inversion preserves the point condition up to cubes and negates the evaluated class. Replacing $t$ by $1-t$ also preserves the point condition and introduces only the class of $B$, already deep enough. The branch evaluations are in the span of this class. Set
$$
  V=2t-1,\qquad z=-1-u,\qquad P=\omega^{2e},\qquad
  A=\sum_{i=1}^{n}\omega^{e-e/3^i},\qquad v=A-u .
$$
Here $u$ is integral since $z$ is. Work modulo depth $N$. The binomial coefficients divisible by three show that
$$
 A^3=P+PA-P\omega^{e-1},\qquad
 V^2=-u^3+P(1+u+u^2+u^3)
        +([b]\omega^{N-2}+[a]\omega^{N-1})(1+u^3) .
$$
The first identity telescopes, since cubing each exponent gives $3e-e/3^{i-1}$. Write $w$ for the valuation with $w(\omega)=1$.

For $w(u)=j<2e/3$ we have $w(v)=j$ and $w(V^2-v^3)\ge2e+j$. Indeed all other terms in the preceding identities and the mixed terms in $(A-u)^3$ reach that bound. For $w(u)\ge2e/3$ the formula simplifies to
$$
 V^2\equiv v^3-Pv+[b]\omega^{N-2}+(1+[a])\omega^{N-1}
                                      \pmod{\omega^N}.                 \tag{3}
$$
Thus whenever $j=w(v)<e-1$ we have $w(V^2-v^3)\ge2e+j>3j$. It follows that $v$ is a square, by its even valuation and square leading digit. Take a square root $q$ of $v$ with $q^3$ sharing the leading digit of $V$. Then
$$
       w(V-q^3)\ge2e-j/2>m.
$$
Since $2e>m$, $t=(1+V)/2$ agrees with $((1+q)/2)^3$ through grade $m$. This gives the required bound for a unit $t$. If $w(v)\ge e-1$, formula (3) gives $w(V)\ge m$. In this case $t$ agrees with the cube $-1$ modulo depth $m$, and grade $m$ is removable since $3\mid m$ and $m<N$. This proves the upper inclusion of (1).

For the other inclusion, the scalar Kummer is self-orthogonal for the cubic Hilbert pairing. Indeed the opposite isogeny over $H$ is the same up to a unit and the two cyclic kernels are identified by the principal polarization, so local isogeny duality gives equality with the annihilator. Units of depths with sum greater than $N$ have zero pairing. Since $(m+1)+(m+4)>N$, the lower inclusion follows. Equivalently this uses only the usual scalar duality and the unit filtration in the local computations of the paper.

Here is an independent verification by **explicit generators for the whole tail**. Put $T(z)=(1+\sqrt{1+4z})/2$, the integral power series with constant term one. For $1\le j\le e$ take $z=[c]\omega^j$ and $t=T(z^3/B)$. We have
$$
       \frac{t}{T(z)^3}=1-3z\pmod{\omega^{2e+j+1}}.
$$
Indeed $T(Z^3)-T(Z)^3$ is coefficientwise divisible by three by Frobenius, with linear coefficient $-3$. The coefficient $B$ changes $t$ only at depth at least $3j+N-2$. This supplies every genuine grade above $2e$, including the trace quotient at $N$. For $1\le j\le(e-3)/2$ take $v=[c]^2\omega^{2j}$ with $c\ne0$, $u=A-v$. The two expansions before (3) show
$$
     V^2=v^3-Pv\bmod\omega^{2e+2j+1}.
$$
Indeed $w(u)\ge\min(2e/3,2j)$, so $2w(u)>2j$, the mixed terms in $(A-u)^3$ have depth greater than $2e+2j$, and $N-2>2e+2j$. Choose the square root beginning with $[c]^3\omega^{3j}$. Its next nonzero term has digit $-1/(2c)$ at $2e-j$. Removing the cube $-(1+[c]\omega^j)^3$ from $t$ leaves this digit unchanged since $2e-j<2e$. These generators supply every genuine grade between $m+4$ and $2e-1$, as $2e-(e-3)/2=m+3$. Grade $2e$ itself is removable. This also gives the lower inclusion of (1) without using duality.

### Proof of the two grades

The genuine grades below $N$ are the positive integers prime to three. Grade $N$ contributes one dimension. This follows by cubing $1+c\omega^i$, which has leading digit $c^3$ at $3i$ for $i<e$, and $c^3-c$ at $3e$ for $i=e$. The higher units are cubes. Consequently $\dim\mathcal U_{m+4}=(e-1)l+1$, and the scalar index gives $\dim\mathscr D_H(B)=el+1$.

For $y\in k^\times$ set $v=\omega^{e-1}[y]^2$. The unit after removing $\omega^{2m}$ in (3) has leading digit $y^6$. Take the square root beginning with $[y]^3\omega^m$. Its coefficients at $m+1,m+2$ are
$$
     \frac{b}{2y^3},\qquad \frac{1+a-y^2-b^2/y^6}{2y^3}.
$$
Removing the factor $-1$ in $t$ and dividing by $(1+[y]\omega^{m/3})^3$ does not alter these digits since $2e>m+2$ and $2m>m+2$. Taking $x=y^{-1}$ gives (2). Its first coordinate is bijective when $b\ne0$. If $b=0$ the second coordinate is surjective unless $1+a=r^2$ for $r\ne0$, when its image is $R_r$ by the trace identity in [flexible.md](flexible.md). In this last case put $v=0$. The square root in (3) begins with $r\omega^{m+1}$. Its next digit is zero since $V^2$ is invariant and $V/\omega^{m+1}$ is the square root of an invariant unit with a fixed choice of residue. This supplies the last generator. The index proves equality in each case.

## 2. Two extension operations

Consider a totally ramified cubic extension $H'/H$ with anti-invariant uniformizer $\omega'$ satisfying
$$
           \omega/(\omega')^3=1+O((\omega')^6).                     \tag{4}
$$
The field condition in §1 persists with $e'=3e$, $N'=3N$. Indeed raising a unit of depth six to $2e$ gives depth at least $6e$ by successive cubing in $H'$, where $w'(3)=6e$. The old error of depth $N$ reaches $3N$. For $B$ as in §1 the restricted class has representative
$$
        B'=1+[b^{1/3}](\omega')^{N'-2}
                +[a^{1/3}](\omega')^{N'-1}+O((\omega')^{N'}).
        \tag{5}
$$
To see this, substitute (4) in $B$. The old two terms occur at depths $N'-6,N'-3$. Divide by the cubes of $1+[b^{1/3}](\omega')^{N-2}$ and $1+[a^{1/3}](\omega')^{N-1}$. Their terms $3x$ give precisely the two new digits with the displayed signs, since $3=-(\omega')^{2N}\bmod(\omega')^{3N}$. The second power terms have depth at least $3N$. Differences between unramified digits with the same residue cost depth at least $2N$. Invariance in the case $b=0$ is preserved.

One way of achieving (4) is to adjoin a cube root $\omega'$ of $\omega$, negated by the extended involution. Another way kills a prescribed anti-invariant class. Choose a representative $G$ with $\iota G=G^{-1}$ and leading term $1+[c]\omega^j$ where $c\ne0$, $j$ odd, $j\equiv1\bmod3$, $j\le N-3$. We use only $j=1$ at $e=3$ or $j=19$ at $e=9$. Such an exact anti-invariant representative can be obtained by applying $G\mapsto\iota(G)/G$, which preserves an anti-invariant class and its leading digit. Let $u^3=G$ and extend $\iota$ by $\iota u=u^{-1}$. Then
$$
    \xi=(u-u^{-1})/2,\qquad
    4\xi^3+3\xi=(G-G^{-1})/2,\qquad
    \omega'=\frac{\xi}{[c^{1/3}]\omega^{(j-1)/3}} .
$$
The cube equation gives $w(\xi)=j/3$ since $j<N$. This proves total ramification and that $\omega'$ is a uniformizer. It is anti-invariant as $(j-1)/3$ is even. The right hand side of the middle identity equals $[c]\omega^j$ up to relative depth two because its even digit vanishes. The term $3\xi$ has relative depth $2e-2j/3\ge2$. Therefore $(\omega')^3/\omega$ is one to depth two in the old normalization and (4) follows.

## 3. Killing the low digits

Start at $e=3$ with the field of [flexible.md](flexible.md) and one or two anti-invariant discrepancy classes $F,G$. Their only possible grade below five is one, since valuation and the even grades are invariant, and grade three is removable. If both first digits are zero take two successive uniformizer cube roots. If their span over $\mathbf F_3$ is a line, take the first extension in §2 killing a class with nonzero first digit and the second adjoining the new uniformizer cube root. Both discrepancies then have depth at least $45$ on the final field, as subtracting a multiple of the killed class on the original field leaves a class of depth at least five.

If the digits $c_F,c_G$ are independent, kill $G$ first. The class $F$ then has depth $19$ over $H_1=H(\sqrt[3]G)$. Here is a direct verification. Choose $\omega_1$ as in §2. For $T=F,G$ write $D_T=(T-T^{-1})/2$, using exact anti-invariant representatives. The odd unramified-digit series $D_G=[c_G]\omega+O(\omega^3)$ has an odd compositional inverse over the unramified ring. Hence $D_F$ is an odd power series in $D_G$ with linear coefficient lifting $c_F/c_G$. But
$$
          D_G=4[c_G^{1/3}]^3\omega_1^3
                         +3[c_G^{1/3}]\omega_1.
$$
Modulo depth $20$, $D_F$ therefore has only exponents divisible by three except at $19$, where its digit is $-c_F c_G^{-2/3}$. Passing from $D_F$ to $F=D_F+\sqrt{1+D_F^2}$ preserves this extra digit and the leading digit $c_F$ at depth three. Cubing a unit with first digit $c_F^{1/3}$ to remove grade three contributes $-c_F^{1/3}$ at grade $19$. The remaining lower exponents divisible by three can be removed without affecting that grade. The surviving digit is
$$
                 c_F^{1/3}-c_F c_G^{-2/3}\ne0
$$
by independence. Now kill $F$ by the second procedure in §2 with $j=19$. This proves in all cases that both discrepancies on the final field are in $\mathcal U_{45}^-$.

## 4. Application to the inner calculations

The final field $H_2$ has $e=27$. The decisive grades are $40,41$, of the same signs as $4,5$ originally. The new digits of all four coefficients are the old ones acted on by inverse Frobenius twice, so all the ranks, square statuses and trace conditions (1) of [flexible.md](flexible.md) agree. The tail $\mathcal U_{43}$ in (1) includes the restricted discrepancies. In particular they now appear purely on **both** plane axes. The gap $h$ retains a nonzero digit at $79$. The two internal and one external disk calculations remain valid, since their original gap depths of at least $18$ become at least $162$, greater than $N=81$. A prescribed initial comparison that is already correct through letter two survives restriction, and any two additive third-letter discrepancies can be absorbed by these pure local Kummers. This conclusion requires actual discrepancies represented by additive classes over the initial field.

In general for $n$ odd and the residue choices in [flexible.md](flexible.md), the descended additive scalar dimension is $(e+1)l/2$, the outside $g$ dimension is $(e+1)l/2+1-j$ and the inner contribution is $el+1$. Here $j$ is the indicator for $1-a$ a nonzero square, as in that note. The pure middle has dimension $(e-1)l/2+2$. Thus
$$
       d_E=(e+1)l/2-1,\qquad d_B=(3e+1)l/2-j,\qquad
       \Delta=1-j .
$$
For either residue-degree-five example, or any odd unramified enlargement thereof, $j=1$, the excess is zero, $p_f=1,z_f=2,X_f=0$ and $p_g=z_g=X_g=1$. The contribution $p-z=-1$ is retained. At $e=27,l=5$ one has $d_E=69,d_B=204$ and the extension on the sign-fixed side has degree $135$ over $\mathbf Q_3$. At $l=15$ it has degree $405$, with $d_E=209,d_B=614$. These are supplementary local degrees, to combine with other places in a global extension of degree prime to three.

For the general method using arbitrary signed discrepancies, including invariant classes, see [the local matching argument](absorption.md). It also recovers the simpler configuration of [five.md](five.md) at higher ramification, with no new projected input.

## 5. Independent finite checks

Run $\texttt{python3 -B check_tower.py}$. For $e=3,9,\ldots,2187$ over the model field $\omega^{2e}=-3$ of residue degree one it checks the generators above for each of $(a,b)=(1,0),(-1,0),(1,1),(1,-1),(0,0)$. Each check substitutes an approximate point into the actual field equation to the precision needed by Hensel's lemma and verifies the cube factor and leading digit. It covers $16{,}430$ leading generators, including every tail grade in each space, and the parity and precision inequalities of the signed-character step for every low grade through $e=2187$. These are tests on the model fields. The proof for the more general fields satisfying the displayed congruence, as needed in [absorption.md](absorption.md), uses the expansions above.
