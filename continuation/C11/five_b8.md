# C11 · The degree-eight tests for a branched quintic

Provisional, 22 December 2026. This continues `five_b7.md`. The conclusion in the geometrically branched case at $\deg s=5$ is now $k\ge9$. These checks do not assume a rational point of the curve. They use that the signed class and the defining data are rational over $E=\mathbf Q(\zeta)$.

## 1. Families

There are fourteen systems left at $k=8$, all with $e=0,\ i=j=1$. Write their generic divisor using $a$ copies of $S_{00}$, one each of $S_{01},S_{02}$, and the involutes of $S_{+,j_0},S_{-,-j_0}$, completing to degree five with $(1-a)O$. Here $\rho=\zeta^{j_0}$. To obtain this convention when $(l_3,l_4)=(-1,-1)$ use the row shift $(-2,1,1)$ and the hyperelliptic involution, swapping $A,B$ and replacing $\theta$ by $3-\theta$ in the transferred profile of `five_branch.md`. The case $\rho=\zeta^2$ is the conjugate of $\rho=\zeta$ in the calculations at fixed $s$. The check `classify8` in `five_b8_exact.py` gives this table. We ignore the extra constraints at infinity after forming the list.

| Family | $a$ | $\rho$ | $(h,v,A,B,\theta)$ | Number |
|---|---|---|---|---:|
| A plane | 0 | 1 | $(3,1,2,2,1)$ | 2 |
| B plane | 1 | any | $(1,2,1,2,1)$ | 6 |
| A pencil | 0 | primitive | $(3,1,2,2,1)$ | 2 |
| B pencil | 1 | primitive | $(3,1,3,1,2)$ | 2 |
| C pencil | 2 | primitive | $(1,2,2,1,2)$ | 2 |

Use the three marked polynomials $C,C_+,C_-$ of `five.md`, (2), of degree at most one. All three are nonzero. Two universal norm forms are already available.

* $P(s,Z;g,h)$ of `five_small.md`, §3, uses the first generic class, with $f_\pm=s g,s h$. Write $R_A(s;g,h)$ for its discriminant after removing $(s^2-1)^6$. It is binary of degree 16 in $g,h$.
* $Q_\rho(s,Z;g,h)$ is the degree-seven computation `five_b7.md`, §4, for $f=-g+h f_1$, so $Q_\rho=s^3(A_{\rm num}^2-FB_{\rm num}^2)/D_Z$. Write $R_\rho$ for the discriminant after removing $s^6(s^2-1)^6 J$ of that memo, up to the indicated scalar.

In these expressions the arguments $g,h$ denote forms in $s$, unrelated to the earlier intersection notation. Only their ratio matters for discriminant parity. The universal tables are checked by exact substitution at $s=2,\ldots,12$ in `five_pen_exact.py` and `five_b7.py`. These eleven samples suffice throughout by the norm degree bound $2i+5+e+h\le10$, with the additional factor $s^2$ in the B plane still giving degree at most ten. In particular no all-parameter interpolation in characteristic zero is needed for identifying a proposed curve's norm.

## 2. The planes

For A the restrictions are $f_\pm=(s\mp1)C_\pm$ and $s C=2((s+1)C_--(s-1)C_+)$. Thus after choosing projective parameters $(a:b:c)$ the norm is $P(s,Z;g,h)$ with
$$
               g=(s-1)(a+b s),\qquad h=(s+1)(-a+c s).
$$
For B the restrictions are $f_\pm=s C_\pm/(s\pm1)$. By the identity defining $f_1$ in `five_b7.md`, §4,
$$
       s C_+-C(s+1)=\rho\big(s C_--C(s-1)\big).
$$
Thus $C(0)=0$ since $\rho\ne-1$, and the function at the eleven samples has the form $f=-g+h f_1$ with
$$
                        g=a s,\qquad h=b+c s .
$$
The norm is $Q_\rho(s,Z;g,h)/s^2$.

At the split prime 31, a putative $E$-parameter specializes to a point of $\mathbf P^2(\mathbf F_{31})$. Test the two forms $R_A,R_\rho$ by the odd-part criterion of `five_small.md`, §2. We can divide out any common even factors after reduction. The script removes $s^6(s^2-1)^6$ for A and $s^{10}$ for B to keep the remaining degree at most 30. No zero polynomial occurs. The only survivors of the 993 tests per plane are
$$
 \begin{array}{c|l}
 A&(1:1:1),(0:1:0),(0:0:1)\\
 B&(1:0:0).
 \end{array}
$$
Each identical characteristic-zero parameter would yield a marked component. To exclude nearby parameters, normalize a unit coordinate to one and write the other coordinates as their specified values plus $\epsilon$ times integral coefficients, at least one a unit, with $\epsilon$ a positive power of 31.

We give details about the lift because reduction to a reducible divisor alone does not exclude an irreducible lift. At an ordinary double root $s_*$ of a one-parameter specialization $R(s;\tau_0)$ which stays exactly double with its two leading Taylor coefficients units as appropriate, suppose $\partial_\tau R$ is a unit and $\tau(s)=\tau_0+\epsilon H(s)$ with $H(s_*)$ a unit and $H$ integral analytic on the disc. Scaling $s=s_*+\sqrt\epsilon\,x$ after a constant extension yields, after division by $\epsilon$, a separable quadratic with nonzero constant term in residue. This gives two simple discriminant roots. The checks `doublecheck` verify in characteristic zero and modulo 31 the four double roots used below. Their reductions are distinct and separated from $0,\pm1,\infty$. In particular those characteristic-zero roots can be used as centres. All simple roots counted at the other scales follow in the same way by Hensel lifting after extending residue constants.

**A near $(1:1:1)$.** Write $b=1+\epsilon B,c=1+\epsilon C'$. Away from the two signs the perturbation in $h/g$ is
$$
                \epsilon\,s((C'-B)s+C'+B)/g .
$$
Among the four ordinary double roots at ratio one it is nonzero to first order at at least three, giving six simple roots. If $C'$ is a unit, put $s=1+\epsilon x$. Dividing $g,h$ by $\epsilon$ gives the reductions $2x,2(x+C')$. The polynomial $R_A(1;1,\tau)$ has six simple roots away from $0,1,\infty$ in residue. Their preimages by this fractional linear ratio give six more simple roots away from $x=0$. If instead $B$ is a unit, at $s=-1+\epsilon x$ the pair has reductions $-2(x-B),-2x$, with the same count using $R_A(-1;1,\tau)$. This is at least twelve.

**A near $(0:1:0)$.** Set $a=\epsilon A',c=\epsilon C'$. At ratio zero there are already ten simple roots away from $0,\pm1,\infty$. If $C'-A'$ is a unit, at $s=1+\epsilon x$ the scaled pair reduces to $x,2(C'-A')$. This gives six more simple roots as above. Otherwise $A'$ is a unit, and at $s=\epsilon x$ the scaled pair reduces to $-(A'+x),-A'$. The polynomial $R_A(0;1,\tau)$ has four simple roots away from $0,1,\infty$, giving four more simple roots. The case $(0:0:1)$ follows by swapping the pair and replacing $s,Z$ by $-s,-Z$ in the formula for $P$, up to common scalars.

**B near $(1:0:0)$.** The perturbation in $h/g$ is $\epsilon (B+C's)/s$. Among the four ordinary double roots of $R_\rho$ at ratio zero at most one fails the unit condition. This gives six simple roots. At least one of $B\pm C'$ is a unit. At the corresponding sign $\sigma$ use $s=\sigma+\epsilon x$. All terms of $R_\rho(s;1,\tau)$ of total degree less than six at $(\sigma,0)$ vanish in characteristic zero. The homogeneous part of degree six evaluated at $(x,1)$ has six simple roots modulo 31, none zero. Replacing 1 by the residual unit $(B+\sigma C')/\sigma$ preserves that assertion. Thus we have six more simple roots. This proves both plane exclusions.

## 3. The pencils

Here put $\rho=\zeta,\ s_0=-(1+2\rho)/3$, $\delta=D/s$, $p_1=-\rho(s+1),p_2=-\rho^{-1}(s-1)$. The two abscissae agree at $s_0$, where the ordinates are opposite and nonzero. All numerator coefficients are integral there by `five_b7.md`, §1.

For the A pencil the same marked calculation as the A plane gives $C_+=a+b s,C_-=-a+c s$. Now the numerator $A_{\rm num}+B_{\rm num}W$ has $B_{\rm num}=C/(4s)$, independent of $Z$. Its two vanishing conditions at $s_0$ imply $C(s_0)=0$. Thus $2a=b+c+(c-b)s_0$ and $(b:c)$ parameterizes the remaining possibilities. The norm is calculated by $A_{\rm num}=B_{\rm num}W_0+(Z^2+\delta Z+\delta^2)(c_0+c_1Z+c_2 Z^2)$ with the constant term and the two opposite vanishing equations determining the coefficients. Here $W_0=2\delta^3(3s^2+1)$.

For the B pencil write $f=C+H f_1/s$ at the samples using the two-dimensional jet basis. The marked restrictions are $f_\pm=(s\mp1)C_\pm/(s\pm1)$, so
$$
              H=(s+1)C_--C(s-1),\quad
           \rho H=(s-1)C_+-C(s+1).
$$
Consequently $H$ is a polynomial of degree at most two. The $H_O$ bound on $B_{\rm num}$ gives $f_+(0)=f_-(0)$ as in `five_b7.md`, §4, hence $H(0)=0$. Write $H=s(b+c s)$. The values $C(1)=-\rho(b+c)/2,\ C(-1)=-(b-c)/2$ determine $C$. The norm therefore comes from $Q_\rho$ with parameters $-C,b+c s$.

For C the restrictions are $f_\pm=s C_\pm/(s\pm1)^2$ and $f_O=s^{-2}C$. Write $B_{\rm num}=B_0+B_1 Z$ and
$$
 A_{\rm num}=B_{\rm num}W_0+(Z^3-\delta^3)(c_0+c_1Z+c_2Z^2).
$$
Then $B_1=f_O$ and $B_0,A_{\rm num}(0)$ come from the two $P$ evaluations. Solve for $c_0$ from $A_{\rm num}(0)$ and for $c_1,c_2$ from vanishing at $p_1,p_2$. The remaining double jet at $S_{00}$ requires
$$
 3\delta^2(c_0+c_1\delta+c_2\delta^2)W_0
                  =B_{\rm num}(\delta)F_Z(\delta)/2 .
$$
At $s_0$, $W_0=0$ and the fibre is smooth, so $B_{\rm num}(\delta)=0$. Since also $B_{\rm num}(p_1)=0$ there with $p_1\ne\delta$, we have $C(s_0)=0$. Intersecting this equation with the double-jet equations at the eleven samples gives a two-dimensional space in the six marked coefficients. These computations are explicit in `five_b8_pencils.py`.

At the split prime 97 the 98 parameters per pencil give no odd-part survivor in B or C. In A only $(b:c)=(1:1)$ survives. Exact equality makes $C=0$. For any other nearby parameter set $b=1,c=1+\epsilon$ with positive valuation of $\epsilon$. The integral discriminant, after scaling the quintic by three to clear denominators, has no terms at $(s,c)=(\sigma,1)$ of total order below 22 for each $\sigma=\pm1$. With $s=\sigma+\epsilon x$, after dividing by $\epsilon^{22}$ the residual polynomial has eight nonzero simple roots at each sign. Thus there are sixteen simple roots in characteristic zero. The exact Taylor tests and residue polynomials are in `five_b8_exact.py` and `verify_branch.txt`.

All accepted exclusions use only the necessary bound of ten odd roots. No conclusion is drawn from a modular representative that happens to have small odd part without the local checks above.
