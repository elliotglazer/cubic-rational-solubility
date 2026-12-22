# C11 · Excluding twelve geometric branches in degree six

Provisional result, 22 December 2026. Assume the surface, signed lattice and branch results in `paper/signeddegrees.tex`. Let $\Gamma/\mathbf Q$ be a smooth geometrically integral projective curve of genus at most one satisfying the signed model in its rational form, with $\deg s=6$. The character of $Y$ **cannot have twelve geometric branches**. No rational point is required. The proof uses the trigonal exclusion in `six_finish.md` for the zero signed vector. It does not require my degree-five exclusion. The only remaining positive branch count in degree six is six.

## 1. Sign contacts and the signed vector

Use $S$ and the notation of (signeddegrees:s1)–(signeddegrees:s4). The full signed image is birational to $\Gamma$, since a proper image would have degree at most three over $s$ and a ramified character. We also denote the horizontal image by $\Gamma$ where intersections are concerned. At each of the two signs all six points are branches, and simple over $s$. Each of the three conjugate length-three chains receives two points. They lie on the intermediate components, transversely at smooth points of the fibre. This follows from the inner equation and its resolution, as in `five_branch.md`, §1. More explicitly at a branch the two factors $W_1\pm(1-3(s^2+2)s(Z/D)^3)$ have positive orders adding to three. Their orders are one and two, in some order, specifying the intermediate component. The degree-one intersection with the fibre excludes a crossing.

Write $L=[\Gamma-6O]$ on the generic genus-four fibre. Use the four signed integral coordinates of `five.md`, §1. Since the outer component at one is missed, the outer restriction of §5 there gives
$$
                  L=aU+bV,\qquad (r_{00},r_{01},r_{02})=(a,b,b)
$$
with the other rows zero. Indeed only the nonzero rows could contribute a nontorsion point to the outer restriction, and the point $(-8,-28)$ on $y^2=x^3+1296$ is nontorsion, as checked there. The two attachments on the outer curve give the opposite nonzero three-torsion points $(0,\pm36)$.

Let $D_0$ be the sum of these signed representatives, using the hyperelliptic involute for negative entries, plus $(6-p_0)O$ for $p_0=|a|+2|b|$. Write $\Gamma=D_0+\mathcal V+\operatorname{div}f$ as in `five.md`, §2, with outer vertical coefficients zero and inner coefficients $p_+,p_-$ at one. Triviality of the outer restriction now requires $p_--p_+\equiv0\pmod3$. If the chain next to $A_+$ has $m$ contacts at the first intermediate component and $2-m$ at the other, its first vertical coefficient is
$$
              (2p_++p_--2m-(2-m))/3.
$$
This is integral, so $m=1$. Thus every intermediate component is met once. Its vertical coefficient is linear interpolation from the endpoints minus one. The endpoint contacts after transferring the intermediate ones are $(3,3)$. With $s_0=D_0.A_+-3$, $t_0=D_0.A_--3$ one has
$$
 p_+=(2s_0+t_0)/3,\qquad p_-=(s_0+2t_0)/3,
 \qquad p_--p_+=(a+2b)/3 .
$$
Here the positive sections in row zero meet $A_-$ at one. In particular $9\mid a+2b$. The other sign is interchanged by the rational structure.

Write $i=\Gamma.O$, $j=\Gamma.\widehat P=\Gamma.\widehat{-P}$, $e=\Gamma.E_0$, $h=\Gamma.H_O$, $v=\Gamma.H_+=\Gamma.H_-$. The paper gives
$$
 3e+h+2v=6,\qquad i+2j\le15,\qquad i=j+e+v,\qquad
                 \deg t=2i\le14 .
$$
Here $b'=12$ and $t=D/(sZ)$. Write $\gamma=(q,w,w)$ for the intersections with the inserted components at infinity. Six times the vertical correction is
$$
   C_{\rm vert}=6(3e^2+4ev+2v^2)+288+3(q^2+2w^2).
$$
Indeed eliminating the chains contributes $6\cdot6\cdot2=72$, since $(1,1)$ has inverse-matrix norm two, and the transferred endpoints contribute $4(3\cdot9+3\cdot9)=216$. The remaining terms are as in `five.md`, §1. The height and adjunction inequalities give
$$
  13a^2-8ab+22b^2=6(12i+36-\Gamma^2)-C_{\rm vert}\le660
$$
because $K_S.\Gamma=2(i+2j)+6-e\le36$ and $\Gamma^2\ge-2-K_S.\Gamma$. Thus $|a|\le7$, $|b|\le5$ by the inverse matrix. Intersecting the row-zero sections and their involutes gives the further bounds
$$
          |13a-4b|\le6i-3q,\qquad |11b-2a|\le6i-3w.       \tag{1}
$$
For example the sixfold intersection with a positive section in column $n$ is $6(i+6)-36-3\gamma_n-6\langle L,D_{0n}\rangle$, since at each sign the potential of the transferred endpoints is three. Its involute reverses the last term.

For $L=0$, on the generic fibre all functions with a unique pole of order at most six at $O$ are polynomials in $Z$ of degree at most three. The corresponding divisor would be a sum of hyperelliptic pairs, hence either reducible, or giving a quadratic quotient by $W\mapsto-W$.

The quadratic quotient is excluded by `six_finish.md`. The rest of the proof is independent of those tests.

For $L\ne0$, negate the vector using the hyperelliptic involution to take $a+2b$ positive or, if zero, $a>0$. The bounds and congruence above leave
$$
                         (2,-1),\qquad(1,4),\qquad(3,3).
$$
Indeed $a+2b=0$ or 9. In the latter case $|117-30b|,|15b-18|\le42$.

## 2. Leading terms on the inner components

At one use $r=Z/D$, $\Phi_s=1-3(s^2+2)sr^3$, $\Phi=1-9r^3$. Then $W=D^3 W_1$ with $W_1^2=\Phi_s^2+4D^3s^3r^9$. Put
$$
 D_Z=\prod_{n=0}^2 (Z-\zeta^nD/s)^{|r_{0n}|},
 \qquad d_s(r)=D^{-p_0}D_Z(Dr),\qquad d(r)=d_1(r).
$$
Write $f=(A(Z)+B(Z)W)/D_Z$, with $A,B$ polynomials over $E(s)$ and $E=\mathbf Q(\zeta)$. The pole bound at $O$ gives
$$
        \deg_Z A\le\lfloor(6+p_0)/2\rfloor,\qquad
        \deg_Z B\le\lfloor(p_0-3)/2\rfloor .
$$
On $A_\pm$ let $T_\pm$ be the nonzero reduction of $D^{p_\pm}f$. Its divisor there is determined by the support of $D_0$ and the vertical coefficients because $\Gamma$ misses $A_\pm$. At a chain attachment its order is the endpoint coefficient minus the adjacent coefficient. At the outer attachment $r=\infty$ its order is the endpoint coefficient.

For $(2,-1)$ the exponents $p_+=p_-=-1$ give
$$
       T_+=\frac{\alpha\Phi}{r^2+r+1},\qquad
       T_-=\frac{\beta\Phi}{(r-1)^2}
$$
for nonzero constants. The difference $(T_+-T_-)d$ must be $2\Phi$ times a constant since $\deg_Z B\le0$. In fact adding and subtracting the two sheet evaluations makes $D^{-5}A(Dr)$ and $D^{-2}B(Dr)$ integral in the Gauss field of $r$. Thus $\alpha(r-1)^2-\beta(r^2+r+1)$ must be constant, which is impossible.

For $(1,4)$ or $(3,3)$ the exponents are $p_+=0,p_-=3$, so
$$
                 T_+=\alpha,\qquad T_-=\beta\Phi^2/d .
$$
Now $\widetilde A=D^{-6}A(Dr)$ and $\widetilde B=D^{-3}B(Dr)$ are integral by adding and subtracting the two sheet evaluations of $D^3f$. On $A_+$ the limit of $D^3f$ vanishes, so $\widetilde B\bmod D=-\beta\Phi/2$. On that sheet
$$
              W_1=\Phi_s+2D^3s^3r^9/\Phi_s+O(D^6).
$$
Comparing the coefficient of $D^3$ in $\widetilde A+\widetilde B W_1$ gives
$$
         \alpha d=[D^3](\widetilde A+\widetilde B\Phi_s)-\beta r^9.
$$
The bracket has $r$-degree at most seven. Hence the coefficient of $r^8$ in $d$ is zero, i.e. $a=b$. This leaves only $(3,3)$.

## 3. The character decomposition under the deck group

Write $\pi$ for the elliptic quotient of the genus-four fibration and $R$ for its section with $X=D^3/s^2$. The notation $R$ in this memo is the elliptic section. With $O'$ the elliptic zero section one has on the generic fibre
$$
               D_0=\pi^*(3[R]-[O']).
$$
Let $\rho$ act by $Z\mapsto\zeta Z$. The divisor $D_0$ is invariant. So is $\mathcal V$ after increasing the three inserted coefficients at infinity to their maximum, giving $\mathcal V'$. This change does not affect intersection with $\widehat P$, which meets the central component there. All three eigensummands of $f$ lie in $L(D_0+\mathcal V')$ by averaging. They have form $Z^a g_a$ for $a=0,1,2$, where generically
$$
 g_a\in L(3[R]-(a+1)[O']).
$$
Indeed the divisor of $Z$ is $\widehat P+\widehat{-P}-2O$ on the generic fibre and $\pi$ is totally ramified at these three points. Hence $g_2=0$ as $R$ has infinite order. If $g_1\ne0$, the associated effective divisor has horizontal part
$$
             O+\widehat P+\widehat{-P}+H_Q,
 \qquad Q=[3]R,\qquad H_Q=\overline{\pi^*[Q]}.
$$
This follows since $\operatorname{div}g_1=[Q]+2[O']-3[R]$.

We have $H_Q.\widehat P=7$. To see this, the height of $Q-P$ on the elliptic K3 surface is $9\cdot3/2=27/2$. Its components at the two $I_9$ fibres are those of $-P$, with contributions two each, because $R$ has components 3 or 6 there. The $I_2$ contribution is $1/2$. Use the height formula of `paper/signeddegrees.tex` to get $(Q-P).O'=7$. These are exactly the ordinary coincidences $Q=P$, counted with multiplicity. Indeed at the two signs and infinity the components differ, and at zero $Q$ specializes to $O'$. At every coincidence the point $P$ is smooth with $X$ a local parameter over the base. Pullback uses $X=sZ^3$, so restriction of the pullback divisor to $Z=0$ counts precisely the same order. Also $\widehat P^2=-1$ by adjunction and (signeddegrees:eq1). Hence $j\ge7-1=6$, contradicting $i=j+e+v$ and $i+2j\le15$.

Consequently $f=g_0$ and $\Gamma$ is invariant under $\rho$. Its induced automorphism on the normalization is nontrivial of order three since $Z$ is generically nonzero.

## 4. An identity between three polynomials

Set $l=e+v=i-j$. Restrict as in `five.md`, §2, with $m=6-p_0=-3$, $H=-l$, $p_+=0,p_-=3$, and $\theta=W/Z^5$. Then
$$
     (\theta^{-3}f)|_O=s^{-6}C,\qquad
     f_+=\frac{s^l C_+}{(s+1)^3},\qquad
     f_-=\frac{s^l C_-}{(s-1)^3}.
$$
The three nonzero polynomials $C,C_+,C_-$ have homogeneous degrees $i,j,j$. Their homogeneous zero divisors are exactly the intersections with $O,\widehat P,\widehat{-P}$ respectively. In particular the projective classes of $C_+,C_-$ are exchanged by coefficient conjugation followed by $s\mapsto-s$. Define
$$
 Q_4=1+9s^2+9s^4,\qquad L_7=1+3s-12s^3+27s^6-27s^7 .
$$
I obtain the identity
$$
       L_7(-s)C_+(s)+L_7(s)C_-(s)+24s^{3-l}Q_4(s)C(s)=0.            \tag{2}
$$

For verification put $z=Z^3$, $d_0=D^3/s^3$, $r=z/d_0$ in this paragraph only. By invariance one has
$$
       f=\frac{A_0(z)+(U+b_3 z)W}{(z-d_0)^3},\qquad \deg_z A_0\le2,
                   \qquad b_3=4s^{-3}C
$$
using $\theta^2 Z\to4s^3$ at $O$. On the positive row-zero sections the function $w(r)=W/d_0$ has
$$
   w^2=(s^3-3s(s^2+2)r)^2+4D^3r^3,\qquad w(1)=2(3s^2+1).
$$
Let $w_0,w_1,w_2$ be its first three Taylor coefficients at 1. Vanishing of the numerator to order at least three on the opposite sheet forces $A_0(d_0r)/d_0$ to be the Taylor polynomial through order two of $(U+Vr)w(r)$, where $V=b_3d_0$. At zero this gives $U c+Vw_2$ with $c=w_0-w_1+w_2$. Therefore
$$
 f_\pm=-d_0^{-2}\big(U(c\pm s^3)+Vw_2\big),\quad
 8s^3w_2 C=D^3\big((c-s^3)f_+-(c+s^3)f_-\big).
$$
Expanding the square gives $8w_0^3 w_2=48D^3 Q_4$ and $8w_0^3(c\pm s^3)=\pm16(s\mp1)^3L_7(\pm s)$. Substitution proves (2).

## 5. Fixed points and the finite exclusion

For a nonzero binary form $A$ let $r_3(A)$ count its distinct geometric zeros of multiplicity not divisible by three. Since the three marked sections are fixed pointwise by $\rho$, any such zero of a marked polynomial must receive an actual fixed point on the normalization. Indeed contributions from other branches occur in triples of equal local order. The three sections are disjoint, and Hurwitz gives at most three fixed points of the order-three automorphism. Thus
$$
                 r_3(C)+r_3(C_+)+r_3(C_-)\le3.
$$
Conjugacy gives $r_3(C_+)=r_3(C_-)\le1$. In homogeneous coordinates each is therefore a linear form to the power $j\bmod3$ times the cube of a form of degree $\lfloor j/3\rfloor$, up to a scalar. The characteristic-zero divisor argument gives the factorization over $E$ since the sole possible exceptional root is rational over that field.

By (1) one has $i\ge5$. The constraints $0\le i-j\le3$ and $i+2j\le15$ leave the seven pairs in the table. Reduce (2) at the inert prime 11, jointly scaling $C_+,C_-$ to be primitive. Both reduce nontrivially. Indeed $Q_4$ is squarefree and prime to both $L_7(\pm s)$, and neither marked polynomial can have more than two distinct roots after primitive reduction. A nonzero reduction of only one would force $Q_4$ to divide it. Here $C$ is integral by (2) and the unit Gauss norm of $24s^{3-l}Q_4$. It has nonzero reduction because $L_7(s),L_7(-s)$ are coprime of degree seven, greater than $j$. As usual $r_3$ cannot increase in a nonzero reduction, by factoring into primitive linear forms.

Over $\mathbf F_{121}$ enumerate projectively $X=C_+$ as the indicated product of powers of linear forms. Set $U=L_7(-s)X$, $V=\overline{U(-s)}$ using the field involution. Require that $U+\alpha V$ be divisible by $s^{3-l}Q_4$ for some nonzero scalar $\alpha$. Its value is forced by the leading nonzero remainder coefficients. For each surviving pair compute $r_3$ of the quotient, counting infinity in degree $i$.

| $(i,j)$ | pairs after divisibility | $r_3$ values when nonempty | maximum allowed for $C$ |
|---|---:|---|---:|
| $(5,2)$ | 1 | 5 | 1 |
| $(5,3)$ | 0 | | 3 |
| $(5,4)$ | 0 | | 1 |
| $(5,5)$ | 1 | 5 | 1 |
| $(6,3)$ | 0 | | 3 |
| $(6,4)$ | 3 | 6 | 1 |
| $(7,4)$ | 10 | 6 or 7 | 1 |

This excludes all seven pairs. The computation `python3 -Bu verify_six_twelve.py` checks the signed vectors, polynomial identities, and the residue search, repeating the last check independently at 17 as well. See `verify_six_twelve.txt`. The argument for nonzero $L$ uses the surface and lattice assertions of the paper and the indicated restriction formulas. The zero-vector exclusion comes separately from `six_finish.md`.
