# C11 · Branches and the first nonconstant pencils

Provisional, 22 December 2026. This continues `five_branch.md` under exactly its hypotheses. The new lower bound in the geometrically branched case with $\deg s=5$ is $k\ge8$. The check leaves at most 847 possible numerical systems. This excludes no entire larger degree. The finite tests are run together by `python3 -B verify_branch.py`.

## 1. Numerator valuations

Continue to write $f=(A+B W)/D_Z$ with polar multiplicity sum $p_0$, and put $N_0=\sum_{\rm row\,0}|r_n|$. Let $A_t,B_t$ be the coefficients of $Z^t$. All are Laurent polynomials in $s$. Indeed, away from zero and infinity use a generic point of the fibre, on the outer component at a sign. The denominator is regular there and the two functions $1,W$ are independent over the rational abscissa field even at a nodal fibre, since its degree-nine equation is not a square. Thus no coefficient can have a pole. At the central component of infinity use $Z/s,W/s^6$ to get upper degree bounds
$$
                 \deg A_t\le i+5-t,\qquad \deg B_t\le i-1-t.
$$
At zero the two $H_\pm$ have generic $Z$ finite and $W=\pm1$. On $H_O$, $sZ$ is a free coordinate up to the square root, and $s^3W$ has limiting square $4(sZ)^9$. These yield, writing $J=A_t$ or $B_t$ and $w=0$ or $1$ respectively,
$$
               \operatorname{ord}_s J\ge\max(t+3w-p_0,-N_0-H).
$$
At $E_0$ use $s=r^3,\ Z=v/r$. The denominator has order $-p_0-2N_0$ in $r$ at this generic component. The independence of $1,W$ over the field of $v$ again prohibits cancellation, so also
$$
     3\operatorname{ord}_s J\ \ge\ t-p_0-2N_0-2H+e.          \tag{1}
$$
All these tests are linear. Interpolate after multiplying each coefficient by the power of $s$ dictated by the first lower bound. The degree ranges are shorter than the 24 samples. Thus the same primitive reduction used for `five.md` gives integral interpolated coefficients and all equations persist modulo $p=1000000009$.

The implementation `five_abcheck.py` also checks the bounds at the three inserted components at infinity. For a column $j$ with total $N_j$ of denominator multiplicities write $Z=-\zeta^j s+V$. Each term $s^a V^b$ in the coefficient polynomial $A$ or $B$ after this substitution has
$$
         a\le i+5-5w-(N_j+\gamma_j)/2
$$
from $\operatorname{ord}_G W=-5$ and the inserted vertical coefficient. In fact these checks do not cut further, as verified by the recorded dimensions, and can be omitted.

Of the 940 cases from `five_branch.md` the new condition at $E_0$ reduces the dimension by one in 274. The same reducible-subspace test now including the floor of the central vertical coefficient divided by three eliminates 28 cases. For this use, the other lower bounds are automatic for our reducible candidates when the $H$ components and central component of infinity are effective. The same fixed-quintic discriminant test eliminates a further 60. Exactly 852 remain, five of them with $k\le7$.

## 2. A determinant order estimate

Write $R(s,\alpha)$ for a binary polynomial of degree $n$ in $s$, of degree at most 16 in the parameter $\alpha$, after known even factors of the discriminant have been removed. The possible curves require at most ten roots of odd multiplicity, hence at most $(n+10)/2$ distinct roots. Here $n$ is even. Set $r=(n+10)/2+1$. Take the principal minor of size $2r-1$ formed as in `five_small.md`, §4, now using multipliers of degrees at most $r-2,r-1$ on $R,R_s$ and retaining the leading $2r-1$ coefficients. It must vanish, since the homogeneous gcd has degree at least $n-r+1$. We take the two charts $s$ and $s=2+1/x$. The degree bound on the minor in $\alpha$ is $16(2r-1)$.

Here is a convenient lower bound on its order over a parameter value, including infinity by homogenizing in $\alpha$. For a degree-$n$ polynomial of leading coefficient $a$ and roots $s_i$, the minor is up to sign
$$
          a^{2r-1}\sum_{|J|=r}\prod_{i<j\in J}(s_i-s_j)^2 .    \tag{2}
$$
Indeed eliminate the first $r-1$ rows by replacing $s^m R_s$ by its remainder modulo $R$. For distinct roots that remainder is $\sum_i s_i^m R(s)/(s-s_i)$ by interpolation. The resulting high-coefficient matrix is triangularly equivalent, with diagonal factors $a$, to the moment matrix $\big(\sum_i s_i^{m+j}\big)_{m,j<r}$. Apply Cauchy–Binet. The formula then holds identically. In homogeneous coordinates factor $R$ over a valuation extension into primitive linear forms and a scalar, integral by Gauss's lemma. Each difference in (2) can be replaced by a bracket between primitive forms, cancelling the necessary leading-coordinate factors against $a^{2r-1}$. The exponents remaining are nonnegative. Thus a set of $m$ selected roots in a cluster of mutual distances of valuation at least $q$ contributes at least $q\,m(m-1)$ to the order, invariant under an integral change of chart. Use the minimum over all choices of $r$ roots. This is only a lower bound, so cancellations improve it.

For the cluster checks an order-$c$ root at $s_0$ in the special polynomial gives $c$ roots with common reduction $s_0$. If the coefficients of $(s-s_0)^j$ have parameter order at least $c-j$ for $j<c$, all these roots have $v(s-s_0)\ge1$ by the Newton polygon. Any double root at least gives two roots of mutual distance valuation $\ge1/2$. Use the reciprocal chart for a cluster at infinity.

## 3. The first two systems

These have $l=(0,1,-1,0)$, $(q,w,A,B,\theta)=(0,1,2,2,1)$ in the notation of `five_branch.md`. Their respective $(k,e,h,v,i,j)$ are $(6,0,1,2,1,0)$ and $(7,1,2,0,1,1)$. Use the norm pencil $P(s,Z;a,b)=a^2 M_0+2ab M_1+b^2 M_2$ of `five_small.md`, §3. The formulas there, checked at integer fibres, hold identically for the numerator after specifying $f_\pm=s\,a,s\,b$. To use them with varying $a,b$, one can either verify the rational formulas directly or check them at eleven integer fibres since each proposed norm has degree at most eight in $s$. The script `check_table` checks the eleven integer fibres $s=2,\ldots,12$.

For $k=7$, $H=0,\ p_+=-1,\ p_-=0$. The restrictions are $f_\pm=(s\mp1)C_\pm$ with $\deg C_\pm\le1$. The norm is
$$
       M=P(s,Z;(s-1)C_+,(s+1)C_-).
$$
The marked restriction at $O$ gives $s C=2((s+1)C_--(s-1)C_+)$, so $C_+(0)=-C_-(0)$. These are nonzero since $v=0$ and a contact with $\widehat{\pm P}$ at zero would meet $H_\pm$. Every point above zero is on $H_O$ or $E_0$ and $Z$ has a pole at each by the divisor formula. Thus $M(0,Z)$ has to be constant by its construction. Instead the coefficient of $Z^2$ is $-4C_-(0)^2$, a contradiction.

For $k=6$, $H=-1$ and the same $p_\pm$ give $f_+=s(s-1), f_-=\tau s(s+1)$ after scaling. Here $\tau$ is finite nonzero because neither restriction vanishes identically. The norm is $M=P(s,Z;s-1,\tau(s+1))$. Its discriminant has the form
$$
                     (s^2-1)^{12}R(s,\tau),\qquad n=20 .
$$
This is the exact division in `five_bpencil.py`. For $\tau=1,-1$ the residual odd-part degrees modulo $p$ are 12 and 14, respectively. The minors at $r=16$ have degree bound 496. At $\tau=0,\infty$ the residual polynomial has ten roots near $s=1,-1$ respectively, of pairwise distance valuation at least one. In either case (2) must select at least six of the ten, guaranteeing order at least 30. At $\tau=1,-1$ the minors vanish to orders at least one and two respectively, checked by substitution and by differentiating the determinant one row at a time. Thus one can remove $\tau^{30}(\tau-1)(\tau+1)^2$ and the homogeneous parameter factor of order 30 at infinity in characteristic zero. The remaining degree bound is 433. Interpolation of the minors modulo $p$ gives degree 433 in both charts and gcd one, excluding all other parameters.

## 4. The last three systems

All have $(k,e,h,v,i,j)=(7,0,3,1,0,1)$. Change the last row of the table of signed coefficients if needed by the row shift $(-2,1,1)$ and the hyperelliptic involution. The three representatives are then
$$
 D_0=S_{00}+S_{01}+S_{02}+\iota S_{+,j}+\iota S_{-,-j}
               \qquad (j=0,1,2).
$$
Their transferred $(A,B,\theta)$ is $(1,2,1)$, with $H=0,p_+=0,p_-=1$. Put $\rho=\zeta^j$. By conjugation of this calculation at fixed $s$ it suffices to treat $\rho=1,\zeta$. Write $\delta=D/s,\ W_0=2\delta^3(3s^2+1)$ and
$$
 p_1=-\rho(s+1),\quad p_2=-\rho^{-1}(s-1),\quad
 D_Z=(Z^3-\delta^3)(Z-p_1)(Z-p_2).
$$
Here $m=0$, and $C=f_O$ is constant. The restrictions $f_+,f_-$ are $C_+/(s+1),C_-/(s-1)$ with $\deg C_\pm\le1$. They satisfy
$$
 C_+-C(s+1)=\rho\big(C_--C(s-1)\big).                           \tag{3}
$$
To verify this, on the eleven fibres $s=2,\ldots,12$ use the constants and a second function $f_1$ with marked values $(0,\rho s/(s+1),s/(s-1))$. The numerator of the latter has $B=D(f_+-f_-)/(2s^3)$ and
$$
 A=B W_0+(Z^3-\delta^3)(c_0+c_1 Z)
$$
where $c_0$ comes from its value at zero and $c_1$ from $A(p_1)=-B W_{+,j}$. The remaining equation $A(p_2)=-B W_{-,-j}$ holds by substitution. The two functions span the fibre jet kernel since the five opposite abscissae are distinct and the polynomial $A$ has degree at most five. This proves (3) by interpolation. The bound on the constant-in-$Z$ coefficient $B$ at $H_O$ is $\operatorname{ord}_s B\ge-2$, forcing $C_+(0)=-C_-(0)$ from the $P$ evaluations. Thus (3) makes $C_-(0)=-C$. Normalize $C=-1$, which is nonzero. On all eleven fibres we obtain
$$
                f=-1+\alpha f_1
$$
for a single scalar $\alpha$. The value zero is reducible.

The exact computation `five_b7.py` uses the above formulas at these eleven fibres and interpolates $M=s^3(A^2-FB^2)/D_Z$ with $\deg_s M\le8$. The discriminant now has the form
$$
 s^6(s^2-1)^6 J(s) R(s,\alpha),\quad n=24,\qquad
 J=\begin{cases}1&\rho=1,\\
 3s^2+2(2\rho+1)s-1&\rho=\zeta.
 \end{cases}
$$
The second $J$ is a scalar times a square. A harmless scalar power of three clears denominators. The exact bivariate interpolation uses degree bounds $64,16$ on the original discriminant. The function `exact7` verifies the following orders and cluster data over $\mathbf Q(\zeta)$.

* At zero, $R$ has two clusters of six at $1,-1$ and four at infinity, all of distance valuation at least one. The remaining eight specialize in pairs to the roots of $9s^4-3s^2+1$. Selecting 18 gives a minimum order of 28, attained by counts $4,3,3$ in the three large clusters and two in each pair.
* At infinity, ten specialize to zero with distance valuation at least one and there is a further double cluster. The latter is at infinity for $\rho=1$, or at $s=-(1+2\rho)/3$ otherwise. Selecting 18 among the 24 gives at least 13.
* For $\rho=1$ only, at $\alpha=2$ the two clusters of six at $1,-1$ have distance valuation at least one. Selecting 18 costs at least 12. The actual odd part there already has degree 12 modulo $p$.

The minors at $r=18$ have degree bound 560. After removing these guaranteed factors their homogeneous degrees are 507 for $\rho=1$ and 519 otherwise. In each case the second chart reaches this degree modulo $p$ and the polynomial gcd in the two charts is one modulo $p$. Indeed the unreduced affine degrees in the second chart are both 547, with first-chart degrees 546 and 545. This concludes the exclusion through $k=7$.
