# C11 · Degree-five signed systems and 21 tests by restriction

Provisional, 22 December 2026. Let $\Gamma/\mathbf Q$ be a smooth genus-one curve with a rational point on which the signed rational chart of `paper/signedmodel.tex`, §8, is defined generically. Suppose $d=\deg s=5$ and the cover defined by $\sqrt[3]Y$ over $E=\mathbf Q(\zeta)$ is geometrically connected and unramified. All conclusions below concern this particular character.

Use the regular surface $S$ of `paper/signeddegrees.tex`, §§1–4. Put $D=1-s^2$ and
$$
 W^2=F(Z)=(D^3-3(s^2+2)sZ^3)^2+4s^3Z^9.
$$
The map to the horizontal image in $S$ is birational. Otherwise the image has degree one over $s$, and the character is trivial by the signed section calculation. Also $Z$ generates the function field over $E(s)$, since the extension beyond $Z$ has degree at most two and divides five. Write $\Gamma$ also for the possibly singular horizontal image. The following computation gives necessary conditions only. In particular, the evaluation kernels computed over a finite field need not lift.

## 1. The numerical class

Over $E(s)$ the generic divisor class is $5O+L$. By saturation for the rational form in §3 of the cited paper,
$$
   L=l_1 U+l_2 V+l_3 B_0+l_4 B_1,\qquad
   r=(l_1,l_2,l_2,l_3,l_4,0,l_3,0,l_4).
$$
The nine entries are coefficients of $D_{ij}=[S_{ij}-O]$ in row order $0,+,-$, column order $0,1,2$. We may make the first nonzero entry of $l$ positive using the hyperelliptic involution $\iota$.

The reduced weight of $L$ must be four. Indeed, writing $L=[D_r-rO]$ with a reduced divisor of degree $r\le3$ would make every member of $|5O+L|$ the sum of $D_r$ and a member of $|(5-r)O|$. The latter consists of hyperelliptic pairs with $O$ added for odd residual degree. To see completeness, Riemann–Roch with $K=6O$ gives $h^0=2+h^0((1+r)O-D_r)$. The last term is one for $r=0,1$ and zero for $r=2,3$, by hyperelliptic reduction in degrees through four. This excludes a single orbit of degree five. Thus we may discard all vectors with an expression of length at most three, including any multiple of $U+V=\pi^*R$ since the elliptic point can be multiplied before pullback. For the length test one can shift the three rows by constants $x+y,-x,-y$ when $x\equiv y\bmod3$ by the row-sum identities. The test `short` in `five.py` only needs the shifts with $|x|,|y|\le3$. With weight four, $h^0(5O+L)=2$. Evaluation at $O,\widehat P,\widehat{-P}$ is injective, since its kernel would make $2O+L$ effective.

Use the following tuple in the scripts.
$$
 (k,e,h,v,i,j,q,w,a,b).
$$
Here $e,h,v,v$ are the intersections with $E_0,H_O,H_+,H_-$, and $i,j,j$ are those with $O,\widehat P,\widehat{-P}$. The numbers $q,w,w$ are the intersections with the three inserted components at infinity. At $s=1$ the intersections with $A_+,A_-$ are $a,b$, swapped at $s=-1$. These symmetries follow from the signed rational form.

No contact with the two intermediate curves on any of the three inner chains at either sign is possible. On the two $A$ components the orders of $Y$ are three and six, as follows from the inner chart and the product of the two roots. At an inner node $R=Z/D$ is a unit and the orders interpolate along the chain, giving four and five. Indeed the product is a unit times $D^9$ and there is no horizontal divisor of $Y$ there. A contact of total intersection one with the two intermediate curves in a given chain violates the unramified condition, even at the endpoint adjacent to $A_\pm$. The three chains over one sign are Galois conjugate over $E$ since $R^3=1/(9s)$, so positive total cost would be at least six.

Put $\beta=a+b$. From the divisor and tangency formulas of §4 and the nonconstancy of $t$ (also `paper/signedbidegree.tex`) we obtain
$$
 \begin{split}
 3e+h+2v&=5,\quad q+2w\le5,\qquad i+2j\le12,\\
 0\le\beta&=i-j+5-e-v\le5,\qquad
 2\le\deg t=2(j+e+v)\le14,\\
 k&=i+2j+5-e=i+h+\deg t,\qquad K_S.\Gamma=2(i+2j)+5-e .
 \end{split}                                                     \tag{1}
$$
The interpretation of $3k$ as the projective hyperplane degree on the source is in `hyperplane.md`.

Let $\gamma=(q,w,w)$, $g_+=2a+b,\ g_-=a+2b$. Put $d_n=6\langle L,D_n\rangle$ and $H_L=6\langle L,L\rangle$ for the Gram matrix in §2 of the cited paper. Inverting the same component matrices as there gives six times the correction for $\Gamma-5O$,
$$
 C=6(3e^2+4ev+2v^2)+4(ag_++bg_-)+3\sum\gamma_j^2.
$$
For example at zero the potentials at $E_0,H_\pm$ with $H_O$ grounded are $3e+2v,e+v$, and at one those at $A_\pm$ with the outer component grounded are $g_\pm/3$. Thus
$$
 6(10i+25+K_S.\Gamma)-C-H_L=12(p_a(\Gamma)-1)\ge0.
$$
Also $6\Gamma.S_n=2(3i+15-m_n)-3\gamma_{\mathrm{col}(n)}-d_n$, with $m_n=2g_-$ in row zero and $3e+3v+g_+$ in the other rows. For $\iota S_n$ swap $g_\pm$ and negate $d_n$. These numbers must be nonnegative multiples of six.

The bound on $H_L$ peaks at 460. By the inverse Gram diagonal this gives $|l_j|\le(8,8,6,5)_j$. The preceding integer tests give 53,837 combinations. The vertical integrality test in §2 leaves 17,882.

## 2. A vertical correction and the three marked values

Use $S_n$ for a positive entry of $r$ and $\iota S_n$ for a negative one, each with multiplicity $|r_n|$. Add $mO$, where $m=5-p_0,\ p_0=\sum|r_n|$, to make the divisor $D_0$. There is a function $f$ with
$$
                   \Gamma=D_0+\mathcal V+\operatorname{div} f.
$$
Here $\mathcal V$ is vertical. Absorb a base function to normalize the coefficient on every component met by $O$ to zero except at infinity, where it is $N=i+m$ by intersecting with $O$. The remaining coefficients are forced by the fibre graphs.

* At zero the $H_\pm$ coefficients are $H=|l_3|+|l_4|-v-e$ and the $E_0$ coefficient is $2H-e$.
* At one put $s_0=D_0.A_+-a,\ t_0=D_0.A_--b$. Then $p_+=(2s_0+t_0)/3,\ p_-=(s_0+2t_0)/3$ are the $A_\pm$ coefficients, with linear interpolation along each length-three chain. Integrality requires $s_0-t_0\equiv0\bmod9$. At minus one the coefficients are interchanged.
* The inserted coefficients at infinity are $N+(\sum_{\mathrm{col}(n)=j}|r_n|-\gamma_j)/2$.

This is `coeffs` in `five.py`. Put $\theta=W/Z^5$, a generic uniformizer at $O$. The three restrictions are
$$
 f_O=(\theta^m f)|_O=s^{2m}C(s),\quad
 f_\pm=f|_{\widehat{\pm P}}=s^{-H}(s-1)^{-p_\pm}(s+1)^{-p_\mp}C_\pm(s)
                                                               \tag{2}
$$
with $\deg C\le i,\deg C_\pm\le j$. Indeed $(\operatorname{div}\theta-O)|_O=2[0]-[\infty]$ by the charts. At zero, $v=rZ,\ r^3=s$, and the coordinate $W/v^5$ is divided by $r$ in the exceptional chart, giving $\theta$ a factor $r^6$. At infinity $\theta=s W'/(Z/s)^5$. The other horizontal terms of $D_0$ miss these sections, and $N+H+p_++p_-=j$. All three polynomials are nonzero for an irreducible horizontal curve as above.

## 3. The other eighteen restrictions

Fix a signed section $S$, and denote its coefficient in $D_0$ by $u$ and that of $\iota S$ by $u'$. Write $Z_S$ for its abscissa. Let the row be $r_0=0,1,-1$, and put
$$
 J_{r_0}=3s^2+3r_0s+1,\qquad
 K_0=(s^2-1)/s,\qquad K_{\pm1}=s\pm1.
$$
For each other signed section $T$ of **opposite orientation**, different row and different column, let $\ell_{ST}=Z_S-Z_T$ if both rows are nonzero. If one row is zero and the other $r'=\pm1$, put $\ell_{ST}=(Z_S-Z_T)s/(s+r')$. These are linear polynomials up to scalars. Denote the coefficient of $T$ in $D_0$ by $u_T$. Finally let $v_0,v_1,v_{-1}$ be the three coefficients of $\mathcal V$ on the components met by $S$ at $0,1,-1$, respectively. For a positive section these are $(0,p_-,p_-),(H,0,p_+),(H,p_+,0)$ in the three rows. For its involute swap $p_+$ and $p_-$.

Then
$$
 ((Z-Z_S)^u f)|_S=
 \frac{(J_{r_0}K_{r_0})^u C_S(s)}
 {s^{v_0}(s-1)^{v_1}(s+1)^{v_{-1}} J_{r_0}^{u'}\prod_T\ell_{ST}^{u_T}},
 \qquad \deg C_S\le\Gamma.S .                                  \tag{3}
$$
Here is a direct check of the finite corrections. The divisor $\operatorname{div}(Z-Z_S)-S$ restricts to $S$ at finite places in the divisor of $J_{r_0}K_{r_0}$. The involute meets at the simple zeros of $J_{r_0}$ where $W=0$. The finite vertical orders through $S$ are a pole at zero in row zero and a simple zero at each inner component visited, by the exceptional and inner charts. The other signed intersections are precisely the zeros of the indicated $\ell_{ST}$. Indeed sections of equal orientation are disjoint by §2 of the paper. With opposite orientations the ordinary abscissa coincidences must therefore be intersections, each simple by the linear difference. There are no extra coincidences in the special charts. At zero the row-zero coordinates $\theta/s^2$ are distinct up to their indicated signs and the other rows use $Z$ and the sign of $W$. At each sign the two inner rows are separated by $Z/D$. At infinity in each column the three slopes in $Z/s$ and two signs in the scaled ordinate separate all six sections on the inserted component. Alternatively the degrees at infinity in (3) follow by the intersection identity checked in `signed_data`. Formula (3) remains necessary when the restricting section is itself a component of a member of the linear system, by setting $C_S=0$.

## 4. Exact evaluation tests

Use $p=1000000009,\ \zeta=115381398\bmod p$ and $s=2,\ldots,25$. With
$$
  D_Z=\prod_n (Z-Z_n)^{|r_n|},\qquad L_0=5+p_0
$$
the generic function is $f=(A+B W)/D_Z$, where $\deg A\le\lfloor L_0/2\rfloor$ and $\deg B\le\lfloor(L_0-9)/2\rfloor$. Indeed multiplying by the denominator leaves only a pole of order at most $L_0$ at $O$. At each supported section the numerator must vanish on its involute to order $|r_n|$. These $p_0$ jets on $p_0+2$ coefficients are linear, with $W$ expanded from $W^2=F$. The restriction at $O$ is the top coefficient, in $A$ for even $L_0$ and $B$ for odd, times $(4s^3)^{\lceil L_0/2\rceil-p_0}$ because $\theta^2Z$ tends to $4s^3$. At $\widehat{\pm P}$ it is $(A(0)\pm D^3 B(0))/D_Z(0)$. For (3) use the numerator jet of order $u'$ divided by the denominator with the $S$ factor removed.

On a sample with jet-kernel dimension two, the image in the three marked values satisfies the single cofactor relation computed from that two-dimensional kernel. Apply it to (2). When the evaluation rank is two, invert an invertible minor to obtain the numerator, then use (3). Each scaled list giving $C_S$ must interpolate in the indicated degree, imposed by divided differences. These are all linear conditions on the $i+2j+3$ coefficients in (2).

The reduction argument works without good reduction of $\Gamma$. Scale the coefficients in (2) to be integral and primitive at the chosen split prime. At a sample with the asserted ranks mod $p$, the jet equations and the invertible evaluation minor recover the characteristic-zero numerator with integral values, even if a chosen rational presentation had a removable pole there. All remaining denominators in (2) and (3) are units at the samples. Thus the cofactor and divided-difference conditions survive reduction, and a nonzero kernel is necessary. The same argument gives an upper bound on the characteristic-zero dimension for the complete linear system under the weight-four hypothesis. Equivalently the characteristic-zero restriction matrix has rank at least that of its reduction.

Run `five.py` and compile `five_signed.cpp` as `five_signed` with C++17, then run `python3 -B five_signed.py`. The output `five_signed.txt` leaves 5,708 combinations across 161 vectors before local tests. The earlier three-section check `five_eval.log` left 8,000. See `five_small.md` for the small-degree elimination.

## 5. Restriction to the outer elliptic curve

If $\beta=5$, then necessarily $l_3=l_4=0$. The curve misses the outer component at one, so $\mathcal O(\Gamma)$ restricts trivially there. In the coordinates
$$
       x=4Z,\quad y=4W/Z^3,\qquad y^2=x^3+1296
$$
the outer node attachments are $(0,\pm36)$ of order three, and $O$ is infinity. Thus the contribution to $\mathrm{Pic}^0$ from vertical terms is torsion. Only the positive-index row meets the outer component. Its points are $Q=(-8,-28)$ and its two translates under the order-three endomorphism $\rho:(x,y)\mapsto(\zeta x,y)$, with signs reversed for the involutes. Consequently $(l_3+l_4\rho)Q$ must be torsion. The point $Q$ is of infinite order. For instance its double has slope $-24/7$ so reduces to infinity at seven, where there is good reduction. The formal group over $7\mathbf Z_7$ is torsion free by the formal logarithm, and $2Q\ne O$. Equivalently apply the integral torsion point criterion. Multiplication by the conjugate endomorphism gives $l_3^2-l_3l_4+l_4^2=0$, as required. This restriction works for any degree when the outer component is missed.
