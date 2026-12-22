# Degree six with six geometric branches

**Result.** In the signed rational setting of paper/signeddegrees.tex suppose $\Gamma/\mathbf Q$ is smooth, geometrically integral, projective of genus at most one, $s$ has degree six and the character of $Y$ has exactly six geometric branches. Use intersections with the regular model of that paper. Then
$$
              k=I_*+6-e\ge6,\qquad e=\Gamma.E_0 .
$$
Here $I_*$ is the sum of intersections with $O,\widehat P,\widehat{-P}$. Equivalently $k$ is one third of the corresponding projective hyperplane degree in C11/hyperplane.md. The estimate removes the two smallest possible $k$. It does not exclude six branches for all degree-six curves. See C08/signed-six-twelve.md for twelve branches.

The finite check is python3 -B signed6verify.py in the present directory. See signed6verify.txt. It uses the local modules signed6one, signed6low, signed6exact, signed6disc, signed6pencil, signed6inv, signed_pure and signed_local. The check needs only Python 3.9 or newer and no precomputed tables. The more extensive exploratory matrices signed6mat.cpp and associated files play no role in this proof.

## 1. The candidate list

The same birationality argument as in C08/signed-six-twelve.md §1 applies. Moreover $Z$ generates the field over $E(s)$ with $E=\mathbf Q(\zeta)$. Otherwise the involution over $(s,Z)$ inverts the cubic character, so it must act freely on all branches, impossible on a set of three at one sign. Inversion precludes a fixed branch since the order there is nonzero modulo three.

Work at one, the other sign being interchanged under conjugation. The three inner chains have the same total interior intersection by Galois symmetry, and this total per chain is one or two. In the latter case all intersections at the sign would be interior, neither attachment to an endpoint could be used, and each chain contains exactly one branch point. A contact with the node between the two intermediates would have orders one on each and hence $Y$-order nine, impossible. Two separate transversal contacts would give two branches per chain. The only remaining option is contact of order two with the same intermediate in each chain. But the missed outer component forces $l_3=l_4=0$ and equality of the two endpoint vertical coefficients modulo three, by C08/signed-six-twelve.md §1. Their first intermediate coefficient would then be nonintegral. This excludes total two. For total one each chain carries a contact, either at the smooth locus or at the adjacent endpoint. Endpoint load at a node is counted separately. No argument below presumes transversality away from the intermediate.

Use the signed basis $(U,V,B_0,B_1)$ and coefficients $l=(l_1,l_2,l_3,l_4)$ of paper/signeddegrees.tex. The row array is
$$
       c=(l_1,l_2,l_2,l_3,l_4,0,l_3,0,l_4).
$$
The sign of $l$ may be reversed by hyperelliptic involution. A class of reduced weight $r\le2$ is impossible. The reduced divisor of degree $r$ together with $|(6-r)O|$ already gives the whole system by Riemann–Roch with $K=6O$. For $r=0$ every member consists of pairs, and otherwise there is fixed horizontal support. Thus any explicit expression of length at most two can be removed, including those given by the simultaneous row shift $(-2,1,1)$ or its inverse. This shift is a relation by the elliptic images $R,R+P,R-P$. This is all that the length screen in signed6one.py requires.

Use the data
$$
                (e,h,v,i,j,q,w,A,B,\theta).
$$
The first seven have the meaning of C11/five.md. The zero-fibre contacts are $e,h,v,v$, the three marked intersections are $i,j,j$ and the inserted intersections at infinity are $(q,w,w)=\gamma$. For $\theta=2$ the contact in each chain is nearest $A_+$ and for $\theta=1$ it is nearest $A_-$. Eliminate the two intermediate vertices as in C11/five_branch.md. Then $A=a+\theta$, $B=b+3-\theta$ with $a,b\ge0$ actual endpoint loads. Write $\beta=A+B$. The outer restriction rules out $\beta=6$, since for a pure first-row class the endpoint difference of vertical coefficients must be zero modulo three when the outer component is missed, whereas the chain calculation gives $\theta\bmod3$. Hence
$$
   3\le\beta\le5,\quad 3e+h+2v=6,\quad
   \beta=i-j+6-e-v,\quad i+2j\le15,\quad q+2w\le6 .
$$
When $e=1$ one has $h\ge1$ and a zero of $s$ of order at least four. Indeed $\mathcal O(\Gamma)|_{E_0}=\mathcal O_{E_0}(eO_0)$ by the vertical restriction as in C11/five_branch.md §2. The unique degree-one representative is $O_0=H_O\cap E_0$. The two fibre multiplicities there are one and three.

For reproducibility let $d_n=6\langle L,D_n\rangle$, $H_L=6\langle L,L\rangle$ from the nine-section Gram entries of paper/signeddegrees.tex, and $g_+=2A+B,\ g_-=A+2B$. The height and section conditions are
$$
\begin{split}
 H_L&\le 6(12i+36+2(i+2j)+6-e)
 -6(3e^2+4ev+2v^2)-4(Ag_++Bg_-)-3\sum\gamma_n^2-12,\\
 6\Gamma.S_n&=2(3i+18-m_n)-3\gamma_{\mathrm{col}(n)}-d_n
                    \in6\mathbf Z_{\ge0},
\end{split}
$$
where $m_n=2g_-$ for row zero and $3e+3v+g_+$ otherwise. For the opposite section swap $g_+,g_-$ and negate $d_n$. The first inequality has difference divisible by twelve. Indeed adjunction gives the difference as $12p_a$ after subtracting 24 for the two sets of three chain corrections of $2/3$ apiece in the sixfold energy, then returning 12 for allowing arithmetic genus zero. This is the degree-six version of C11/five_branch.md §1, with the same component matrices.

Finally put $N_0=|l_1|+2|l_2|$, $N_1=|l_3|+|l_4|$, $p_0=N_0+2N_1$. Define $D_0$ as the signed horizontal representatives in $c$ plus $(6-p_0)O$. Normalize the vertical divisor and $f$ in
$$
           \Gamma=D_0+\mathcal V+\operatorname{div}f
$$
as in C08/signed-six-twelve.md. The coefficients on $A_+,A_-$ at one are $u,y$ determined by
$$
        u+y=N_0+N_1-\beta,\quad
        3(u-y)=-l_1-2l_2+l_3+l_4-A+B,\quad y-u\equiv\theta\bmod3 .
$$
At the other sign interchange them. These conditions imply the congruence tested in signed6one.py. The bound for $H_L$ peaks at 636 over the whole search. Cauchy–Schwarz with the inverse Gram diagonal $(4/27,4/27,1/12,1/18)$ for the sixfold matrix gives the box $(9,9,7,5)$. Restricting to $k\le5$ leaves 48 tuples. They all have $e\in\{1,2\}$, $p_0\le9$ and $|u-y|\le2$.

## 2. Necessary polynomial conditions

Write $D_s=1-s^2$, $P_0=D_s^3-3(s^2+2)sZ^3$, $F=P_0^2+4s^3 Z^9=W^2$ and
$$
   D_Z=\prod_n(Z-Z_n)^{|c_n|},\quad H=N_1-e-v,\quad
   f'=s^{H-j} f=(A'+B'W)/D_Z .
$$
The numerator has monomials $s^d Z^tW^\epsilon$ with $\epsilon=0,1$, $2t+9\epsilon\le6+p_0$, and
$$
\begin{split}
 d&\le\beta+N_1-6\epsilon-t,\\
 d&\ge\max\left\{
 t+3\epsilon-N_0-N_1-e-v-j,\
 -N_0-j,\
 -N_0-j+\left\lceil(t-N_1-v)/3\right\rceil\right\}.
\end{split}
$$
The same Laurent coefficient proof as in C08/signed-five-review.md §2 applies. At infinity the pole bound of $f$ is $i+6-p_0$. At zero the vertical coefficients are $H$ on $H_\pm$, $2H-e$ on $E_0$, and zero on $H_O$. These give the displayed bounds directly after scaling. No nonzero finite pole occurs by restriction to the outer or irreducible component and the nonsquare of the degree-nine polynomial there.

The solver signed6low.py imposes the following linear conditions on this list.

1. At each nonzero entry $c_n$ require numerator vanishing through order $|c_n|-1$ in $Z-Z_n$ on the opposite sheet $W_0=-\operatorname{sgn}(c_n)W_n$. Taylor-expand by squaring. To remove denominators multiply the jet of order $a$ by $(2W_0)^{\max(0,2a-1)}$. For $a\ge1$ the corresponding cleared coefficient of $W$ is
$$
    (2W_0)^{2a-2}F_a-\sum_{1\le d<a}\widetilde W_d\widetilde W_{a-d}
$$
where $F_a$ is the coefficient in the translated $F$.
2. At the inserted component in column $b$, substitute $Z=-\zeta^b s+z$, $W=s^5 w'$. The denominator grows as $s^{p_0-n_b}$ with $n_b=\sum_{n\equiv b\bmod 3}|c_n|$. The vertical coefficient there is $i+6-p_0+(n_b-\gamma_b)/2$. Thus the coefficient of every power of $z$, separately without and with $w'$, has growth at most $s^{\beta+N_1-(n_b+\gamma_b)/2}$. The two parts are independent since on that inserted component the scaled square is a quadratic in $z$ with two simple roots, by the node of thickness two. This can also be read from the scaled equation at infinity.
3. At either sign take $Z=D_s z$, so the denominator has order $N_0+N_1$ at the generic point of each endpoint. Require $A'\pm B'P_0$ to have order at least $N_0+N_1-u_\pm$, with $(u_+,u_-)=(u,y)$ at one and $(y,u)$ at minus one. Indeed $W=\pm P_0+O(D_s^6)$ there. Testing both signs first gives common lower bound $N_0+N_1-\max(u,y)$ for $A'$ and $D_s^3 B'$ separately. The omitted term gains three orders, enough since $|u-y|\le2$. Equivalently the coefficient of $Z^t$ in $A'\pm B'P_0$ has order at least $N_0+N_1-u_\pm-t$. Clear negative powers by a common power of $s$ and use binomial expansion.

All imposed constraints are necessary for a characteristic-zero member. Reduce at $\zeta=3\bmod13$ after scaling its joint Laurent coefficients to an integral primitive vector. The linear kernel dimensions are as follows.

| $k$ | dimension zero | one | two |
| --- | ---: | ---: | ---: |
| 4 | 7 | 3 | 0 |
| 5 | 25 | 11 | 2 |

## 3. The discriminant tests and the last equations

Enumerate every projective point of each nonzero kernel over $\mathbf F_{13}$. Form the binary sextic
$$
           M=s^{N_0+2j}\frac{(A')^2-F(B')^2}{D_Z}.
$$
Up to a base scalar this is the norm equation of the horizontal divisor. Multiplication by $D_Z$ removes the horizontal first-row and signed pole divisor from the norm of $f'$. Equivalently the jets guarantee the indicated exact division. The calculation includes the scalar power to give polynomial coefficients. Degree-six discriminants are unchanged modulo squares by base scaling. The script takes the Bézout determinant of the two homogeneous partial derivatives, equal to the binary discriminant up to a fixed nonzero scalar. Indeed for two degree-five forms the determinant of the coefficients of $(a(x)b(y)-a(y)b(x))/(x-y)$ gives their resultant up to sign, by evaluation at the roots of $a$ and cancellation of the Vandermonde factors. Euler's relation identifies this resultant for the two partials with the discriminant up to sign and a power of six. These identities extend to all binary forms by polynomiality.

The actual sextic is separable and has total ramification at most twelve. The fibre over zero costs at least three if $e=1$ by §1, and at least four if $e=2$ as then the whole fibre meets $E_0$ of multiplicity three. Thus outside zero the discriminant has at most $10-e$ geometric odd places. In a nonzero reduction count odd places including infinity but omitting the direction zero. Each must receive an actual odd place outside zero by primitive factorization. Discard cases above the bound, keeping identically zero reductions. The two support calculations in signed6inv.py agree on all tested nonzero discriminants.

Six profiles remain. Recompute their linear spaces over $\mathbf Q(\zeta)$ with signed6exact.py, which uses the identical Laurent equations. Three one-dimensional systems have both numerator polynomials divisible by $Z$, forcing the two marked points into the horizontal divisor since $D_Z(0)\ne0$ generically. Their vectors are $(1,1,-1,-1),(1,1,-1,0),(1,1,0,-1)$.

All three others have $l=(1,1,0,0)$. Put $t=s^2$, $x=sZ/D_s$, $X=x^3$, $V=s^3 W/D_s^3$. The one-dimensional system with $(A,B,\theta)=(4,1,2)$ gives the equation
$$
              -D_s^5+sD_s^2(t+8) Z^3-16s^2 Z^6=0 .
$$
The other one-dimensional system and the pencil give
$$
            V=t-(2+7t)X-csD_s x(X-1).                         \tag{4}
$$
The line has $c=0$. The missing member of the pencil corresponds to $f'=Z$, excluded since it has reducible support. These equations follow from the exact coefficients checked in signed6verify.py. For example the second basis numerator has $B'=s^{-2}$ and
$$
        A'=(2/s^2+7)Z^3-D_s^3/s^3 ,
$$
and the first adds $cZD_Z$. In (4) the quantities $x,V,t$ are fixed by signed conjugation, whereas $s$ changes sign. Thus $c\in\sqrt{-3}\,\mathbf Q$ on any genuine curve.

The first quadratic in $Z^3$ and the case $c=0$ in (4) give respectively
$$
  Z^3=\frac{D_s^2(t+8\pm s\sqrt{t+80})}{32s},
  \qquad
  Z^3=\frac{D_s(4+5t\pm3s\sqrt{t+8})}{8s}.
$$
Each quadratic subfield has genus zero. Each cubic extension ramifies above both points at zero by the simple poles, and at one point above each sign by a zero of order two or one. Four cubic branches force genus at least two. This eliminates both.

## 4. The pencil

For $c\ne0$, taking the norm in (4) and removing the horizontal denominator gives
$$
 Q=-4D_s^2 X^2+t(4+5t)X-t^2
       -2csx(t-(2+7t)X)+c^2 tD_s x^2(X-1).
$$
Here $e=1$, so only nine odd places outside zero are available. The determinant from §3 over the integers is, up to sign,
$$
                5184\,s^{21}(1-s^2)^2 R(s,r),\qquad r=c^3 ,
$$
where $R$ has degree fifteen in $s$ and six in $r$. The seven coefficient rows are in signed6verify.txt. The leading coefficient in $s$ times the ordinary discriminant of $R$ is, up to sign, the Sylvester resultant of $R,R_s$. This resultant must vanish. Otherwise $R$ has fifteen distinct finite roots and at most one could be at zero.

Divide the resultant by its integer content and by $r^{28}(r^2-1)^3$ to obtain an integer polynomial $T$ of degree 118. Neither removed factor vanishes at $r$ since $c\ne0$ is purely imaginary. Modulo 37 its constant and leading coefficients are 29 and 1 in the determinant convention of signed6pencil.py. Hence a root $r\in E$ must be a unit at any prime above 37. This prime splits, and the only cube residues in $\mathbf F_{37}^*$ with $T=0$ are $11,26$. For either residue the specialization of $R$ has degree fourteen and gcd one with its derivative. Its fourteen finite simple roots force at least thirteen odd places outside zero in characteristic zero. This contradiction finishes the pencil.

For replication, signed6pencil.py computes the determinant with monomial indices $\deg_s+50\deg_c$, using the bound forty on the $s$-degree of any product. It evaluates the 29 by 29 Sylvester determinant by fraction-free elimination at 175 consecutive integer arguments, sufficient by the degree bound $29\cdot6$. Divided differences reconstruct the exact integer polynomial, including the powers removed above. All divisions in these operations are checked.
