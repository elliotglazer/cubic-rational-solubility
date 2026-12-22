# The explicit row orbit and degree-six pencil on the contact cubic

Here we work on the equation of `local_contact.md`, without the period assumptions. Keep the indicated smoothness assumptions and $h\in\mathbf Q^\times$. The formulae below are on the open where the triples are disjoint and separable, $1-H,1-8H,3-8H,D$ are nonzero, and the row and column fields have independent cubic characters over the sign field with $\zeta$ adjoined. The latter hypothesis is only used to see that the three new points avoid the nine grid points.

## 1. A row-cubic point

Let $s=(5-8H+\sqrt{(1-8H)D})/4$, with conjugate $s^{-1}$. Write
$$
  f=\frac{s^2+2s+4}s,\quad g=\frac{4s^2+2s+1}s,\qquad
  \lambda=\frac{2(8-s^3)}{s(s-1)},\quad \bar\lambda=\frac{2(1-8s^3)}{s(s-1)}.
$$
These letters refer only to the contact equation. In particular $\lambda$ is a scalar, unrelated to the deck isogeny. As in C21 `moving.md`,
$$
       8H s=(2s-1)(2-s),\quad D=2(s+1)^2/s,\quad
       \alpha=-\frac{(2-s)(s+1)g}{2sf},\qquad
       \beta=-\frac{(2s-1)(s+1)f}{2s g}.
$$
With $P=1-t,Q=A-tB$ one checks
$$
 \alpha+\beta=Q/P,\quad\alpha\beta=R,\quad
 d_*=\frac{\alpha f^3}{(\alpha-\beta)\lambda}
      =\frac{-\beta g^3}{(\alpha-\beta)\bar\lambda}.
$$
In the contact coordinates $U,X,q$ set
$$
 U-\beta X=fM,\quad U-\alpha X=gN,\quad q=-4h d_* z/(fg).
$$
Direct substitution gives $F/(Pd_*)=z^3-12h zMN+\lambda M^3+\bar\lambda N^3$. Define
$$
 \omega^3=2s-1,\qquad \omega_i=\zeta^i\omega,\qquad
 T_i=h(s+1)\omega_i+\frac R{h(s+1)\omega_i}.
$$
These are precisely the three roots of $T^3-3RT-RA$. Indeed $h^3(s+1)^3(2s-1)=Rm$ for $m=s(s-1/2)(s+1)$, where $m+\bar m=A,\ m\bar m=R$. The points
$$
        \boxed{\ D_i=(z,M,N)=(2+2s,\ \omega_i/(2h),\ s/\omega_i)\ }
$$
are on C. To verify this, put $A_0=8(1+s)^3,\ A_1=2s f/(s-1),\ A_2=-2s^3g/(s-1)$. Their sum is $12s(s+1)$, exactly the negative of the mixed term in the equation evaluated at $D_i$. Under $s\mapsto s^{-1},\ \omega_i\mapsto 2h/\omega_i$, the root $T_i$ is unchanged and the point transforms to $(z,N,M)/s$, which represents the same point in the original coordinates. With s fixed, root and point have precisely the same index action. Thus $D_i\in C(\mathbf Q(T_i))$.

Normalize $z=2(1+s)Z,\ M=\omega x/(2h),\ N=s y/\omega$. Write $A_*=(A_0+A_1+A_2)/3=4s(s+1)$. Then
$$
     \mathcal F=A_0Z^3+A_1x^3+A_2y^3-3 A_* Zxy=0,\qquad
               D_i=(1,\zeta^i,\zeta^{-i}).
$$
The rotation $\tau:(Z,x,y)\mapsto(Z,\zeta x,\zeta^{-1}y)$ has no fixed point, so it acts by translation by a nonzero point of order three. In particular $D_{i+1}-D_i=\tau$ in $\operatorname{Pic}^0(C)$, with the indicated abuse of notation.

## 2. The degree-six pencil

Write $\ell_i=U+T_i X+(T_i^2/R-1)q$. Its section divisor is the tritangent row $\Delta_i$ on the grid. In the normalized coordinates define
$$
 \begin{split}
 C_i&=Z+\zeta^{-i}x+\zeta^i y,\\
 L_i&=(A_0-A_*)Z+(A_1-A_*)\zeta^{-i}x+(A_2-A_*)\zeta^i y,\\
 X_i&=s\omega_i^2/(2h),\qquad k_i=X_i+s^3/X_i .
 \end{split}
$$
Thus $C_i$ is the chord through the other two D-points and $L_i$ is a tangent at $D_i$. They have the same residual intersection point since $2D_i\sim D_{i+1}+D_{i-1}$. Consequently on C
$$
   \operatorname{div}(L_i/C_i)=3D_i-\sum_j D_j .
$$
The crucial identity is
$$
          \boxed{\qquad \sum_i k_i\ell_i L_i/C_i=0\quad\text{on C}.\qquad}        \tag{1}
$$

Here are details of the calculation. Put $X_*=s\omega^2/(2h)$, $a=A_1/A_*,b=A_2/A_*$, and $q_0=-8h(1+s)d_* /(fg)$, so $q=q_0 Z$. We have
$$
 \begin{gathered}
    X_i=X_*\zeta^{-i},\quad X_*^3=m/\bar m,\quad
    \frac{b-1}{a-1}=-X_*^3/s^3,\quad
    T_i=m/X_i+\bar m X_i,\\
   \ell_i/q_0=
     (1+X_i+1/X_i)Z+
     \frac{a X_*^2}{m}(\alpha+T_i)x+
     \frac{b X_*}{m}(\beta+T_i)y .
 \end{gathered}
$$
The ratio identity can be read after cross multiplication. Let
$$
 \begin{split}
 t_Z&=(1+s^3)(1-A_*/A_0),\\
 t_x&=(a-1)(X_*^3+s^3)/X_*,\qquad
 t_y=(b-1)(1+s^3/X_*^3)X_*,\\
 T_*&=t_Z Z+t_x x+t_y y,\qquad
 e_i=k_i(1+X_i+1/X_i)-t_Z .
 \end{split}
$$
Then
$$
      k_i\ell_i/q_0=T_*+e_i C_i,\quad
      \sum_i e_i L_i=3A_* T_*.                                  \tag{2}
$$
For the first formula compare coefficients using $a\alpha/\bar m=b,\ b\beta/m=a$ and $(a-1)(X_*^3/s^3-s^3)=t_Z$. For the second, expand
$e_i=1+s^3-t_Z+(1+s^3/X_*^3)X_i+(s^3+X_*^3)/X_i$
and sum the three Fourier characters. Finally
$$
         \sum_i L_i C_{i-1} C_{i+1}
              =3\mathcal F-3A_* C_0 C_1 C_2 ,
$$
as follows immediately from $C_0 C_1 C_2=Z^3+x^3+y^3-3Zxy$ by weighting its three partial derivatives. Together these prove (1).

All $k_i$ are nonzero by (1) and disjointness of the divisors, since the $X_i$ are distinct and at most two $k_i$ could vanish. More explicitly the three sections $\ell_i L_i/C_i$ of the same degree-six line bundle $H_C+\sum_j D_j$ have zero divisors $\Delta_i+3D_i$, where $H_C$ is the plane class. No row contains any $D_j$, since its points have degree nine over the sign field by independence. Thus any two sections are independent with no common zero. The three span a pencil, proving the degree-six claim including the three target fibres prescribed in `contact.md` §2. This constructs the pencil on the plane equation. Identifying it with a specific map on the fivefold still uses geometric input.

`check_row.py` and `check_row.txt` check the row point, polynomial identity and uniqueness of the successful index pairing in 438 finite-field examples. The proof of (1) is algebraic.
