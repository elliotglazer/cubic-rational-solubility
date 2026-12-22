# Local limitations of the quadratic-field shortcut for moving sections

Use C21 `moving.tex`, especially §§2–3 and the final section on quadratic working fields. Write $n=v_3(h)$, $H=h^3$. Denote by $\rho$ the row and by w the moving class. Put $m=1-a$ on the smooth section, so a class r in multiplicative notation is locally primary precisely when
$$
             x^3+r^2 y^3+m r z_0^3=3rxyz_0 .                  \tag{1}
$$
These classes form a subgroup containing $[m]$, by taking $x=0$ in (1). We may rescale r by cubes along with y and $z_0$, keeping m fixed.

**Proposition.** If $n\ge2$, over any finite extension of $\mathbf Q_3$ and at every smooth moving parameter, local primary admissibility of w implies that of the row. This includes wildly ramified extensions. It rules out extension of the particular local exclusion at three in C21 to this range. It places no restriction on other ways of obtaining a shorter working field.

For $n=1$ the two congruence rows and the two local tests in C21 were independently checked in `check_quadratic.py`, [independent replay](check_quadratic.txt). In particular the required identity in the second row is just $3(2z^2+2z+1)=0\bmod9$ after expansion.

## 1. The limiting parameters

For $n\ge2$ the quadratic sign splits at three. Choose $s$ with $\sqrt{MD}/3\equiv1\bmod3$ and take $d$ as in the quadratic working-field argument. Put $a_*=a_1,\ b_*=b_1,\ c_*=a_1\kappa/b_1$, with $\kappa$ the middle coefficient of the nodal sextic. Then
$$
 \begin{gathered}
   r_0=2s-1\sim3,\qquad g=63+O_{\ge6},\qquad b_*=1+O_{\ge4},\\
       a_*=-49H(1+O_{\ge4})/9,\qquad c_*=833+O_{\ge4}.
 \end{gathered}                                                   \tag{2}
$$
Here $\sim$ denotes equality modulo cubes and the subscripts are lower bounds for valuations with $v(3)=1$. For the last two formulas use $a_* b_*=-R/d^2$, $d=(9/7)(1+O_{\ge4})$ and
$$
   c_*=(1-a_*/b_*)(1-3\tau)+\gamma d\,\tau^2/b_* ,
   \qquad \gamma d=1/4+O_{\ge4},\qquad \tau=64+O_{\ge6}.
$$
These follow by substituting $v(H)\ge6$ in the constants of C21. In particular $1-192+64^2/4=833$.

Use Y as in C21 and put
$$
 B=-a_*Y^3/(b_* g),\qquad
 Z=a_*d_6(Y)/(b_*Y^3).
$$
For the proof take $Y\ne0,\infty$, excluding vanishing denominators. The final implication also holds at omitted smooth parameters by local constancy of the two Kummer conditions. Expansion gives
$$
 \begin{split}
 Z&=c_*-gB+3g(B-g)/Y+3g^2(B+1)/Y^2+g^3/Y^3,\\
 w&=\left[\frac{a_*^2}{b_*^2g^2}\frac{B-g}{B+1}\right],\\
 m&=\frac{(B-g)(B+1)Z}{(B-g+(g/Y)(B+1))^3}.
 \end{split}                                                       \tag{3}
$$
In particular $v(B)=3n-4+3v(Y)$ and
$$
              B\sim7/3,\qquad
   w=\left[\frac{B-g}{B(B+1)}\right],\qquad \rho=[7/B]=[3].
                                                                  \tag{4}
$$

## 2. Large Y and the section of the limiting equation

Suppose $v(Y)\le0$. If $v(B-7)>3/4$, then $w=2\rho$ additively, since
$$
          B(B-g)+49(B+1)=(B-7)^2+(63-g)B
$$
has valuation $>3/2$, and $49(B+1)$ is a unit. Indeed a unit $1+O_{>3/2}$ is a cube by the logarithm. This gives the desired implication.

Otherwise take $\beta=-7(B+1)/(B-g)$, representing $\rho-w$. Take $z_0=1+g(B+1)/(Y(B-g))$ so $mz_0^3=(B+1)Z/(B-g)^2$. Then $x=\beta X,\ y=1$ gives
$$
       f(X)=-49(B+1)X^3+7(B-g)(1-3X)-Z-21g(B+1)X/Y=0 .
$$
The limiting coefficients $g=63,\ Z=833-63B$ give $f(1)=0$ exactly. Equivalently, with $T=8(B-7)/(B-63)$ the limit has $\beta=1-T,\ m=1-T^2$ and the explicit section $(1-T,1,1)$.

In the actual equation,
$$
 \begin{split}
 f(1)&=(g-63)B+14g-49-c_*
      -3g(B-g)/Y-3g^2(B+1)/Y^2-g^3/Y^3-21g(B+1)/Y,\\
 f'(1)&=-21(8B+7-g)-21g(B+1)/Y.
 \end{split}
$$
If $v(B)<0$, divide by B. The derivative has valuation one and the error valuation at least three. Otherwise the coefficients are integral as written. If $v(B-7)=0$, use the same bounds. If $0<v(B-7)\le3/4$, then $v(Y)=(4-3n)/3\le-2/3$, giving derivative valuation at most $7/4$ and error valuation at least $11/3>7/2$. Hensel's lemma proves that $\rho-w$ is primary.

## 3. Intermediate Y

If $0<v(Y)<3/2$, then $v(B)>2$ and
$Z=833+O_{>3/2}$ by (3). Thus
$$
               m r_0/w\ \sim\
       -(B+1)^2 Z\,3b_*^2g^2/a_*^2\ \sim\ -17 .
$$
The second comparison uses (2) and $833=49\cdot17$. Since $-17\equiv1\bmod9$, this is a cube. Hence $\rho=w-[m]$ in additive notation and is primary whenever w is.

## 4. The endpoint range

Suppose $v(Y)\ge3/2$. Put $z=Y/g,\ v(z)\ge-1/2$. Then $v(B)\ge13/2$. Take $r=3$ and put
$$
 m_*=g(1-B/g)(1+B)\frac{a_* d_6(Y)}{b_*g^3}.
$$
Indeed in (3) the quotient by this expression is $-1/(z^3(B-g+(g/Y)(B+1))^3)$. Writing $M_*=m_*/9$ gives
$$
 M_*=7(1+3z-189z^2+833z^3)+
 \begin{cases}
     O_{\ge4},&v(z)\ge0,\\
     O_{\ge4+3v(z)},&-1/2\le v(z)<0 .
 \end{cases}                                                      \tag{5}
$$
To check the error, the last factor defining $m_*$ equals
$$
     1+3z-3gz^2+c_*z^3+
                    (a_*/b_*)g^2 z^4(g z^2-3z-3).
$$
The relative error from $B/g$ has depth at least $9/2$. All remaining errors satisfy (5) directly by (2).

In (1) use $z_0=C/3$ where $C=-(1+B+z(B-g))$ is a unit. Then $mC^3=m_*$, so it remains to solve
$$
                x^3+9y^3+M_*=3Cxy .
$$
Let $e=z-1$, and choose $x=e$ if $v(e)<2$, $x=9$ otherwise. Put $b=v(x)\in[-1/2,2]$ and $D_x=(x^3+M_*)/3$. For $x=e$ its main polynomial from (5) is
$$
           1512+4956e+5390e^2+1944e^3 .
$$
The four coefficients have valuations $3,1,0,5$. With the errors in (5), and also when $v(e)\ge2$ and $x=9$, we get
$$
        v(D_x/x)\ge r,\qquad r=\min(b,1).
$$
Indeed for nonnegative b the bound before division by x is $\min(3,1+b,2b)$, and for negative b it is $2b$. On the ball $v(y)\ge r$ the map $y\mapsto(D_x+3y^3)/(Cx)$ is a strict contraction since $1+2r-b>0$. A fixed point solves (1). This proves local admissibility of the row itself throughout this range.
