# An explicit Kummer reading on the Fano surface

Consider a smooth cubic surface with contact equation
$$
 \Phi=G(A,U)-L G(B,V)+W q^3,\quad
 G(A,U)=U^3-3RX^2U+RAX^3+3q(U^2-AXU+RX^2)
$$
as in `d15local.md` (1). Here L is that note's $\Lambda$.
Write
$$
  m+n=A,\quad mn=R,\quad x+y=B,\quad xy=R,\quad
  \alpha=m-n,\quad\beta=x-y,\quad
  D_0=\alpha^2-L\beta^2=RW,\quad C=(B\alpha^2-LA\beta^2)/D_0 .
$$
Assume all three root triples for $A,B,C$ are distinct and separable, $R L W\ne0$, and no Eckardt points. Assume the three-grid and Fano quotient conclusions of `fano-hecke-three.md` §3 for a norm-three axis reducing to z, with the first fixed fibre at the grid $12$ and the elliptic differential q. These conditions hold in the exceptional class on which C16 `d15.md` is based. The quotient $Q_{\rm surf}$ of the blown-up Fano surface is a double cover of the cubic, marking the two asymptotic directions. This note gives a formula for the two conjugate values of the elliptic Kummer function at a general point of that cover. No global prime-value assumption is involved.

## 1. The three plane forms

Write $Z_i=P(T_i)/F_A'(T_i)$, $Z'_j=P(V_j)/F_B'(V_j)$ in the polynomial notation of `d15local.md` where $F_A(T)=T^3-3RT-RA$, etc. Number the triples by
$$
 T_i=a\zeta^i+(R/a)\zeta^{-i},\quad V_j=b\zeta^j+(R/b)\zeta^{-j},
                       \qquad a^3=Rm,\quad b^3=Rx.
$$
Thus $\sum Z_i=\sum Z'_j=q/R,\ \sum T_i Z_i=\sum V_j Z'_j=X$, and $\sum T_i^2 Z_i=U+2q,\ \sum V_j^2 Z'_j=V+2q$. For a root r of $F_C$, an outside line is described by
$$
                  (r-T_i)Z_i=(r-V_{\pi i})Z'_{\pi i}.
$$
The plus grid means $\pi i=i+k$, the minus grid $\pi i=-i+k$. The first plane is $W_0=U-V$. The other planes are
$$
        W_+=\alpha(V-BX/2)-\beta(U-AX/2),\qquad
        W_-=\alpha(V-BX/2)+\beta(U-AX/2).                       \tag{1}
$$

Here is a verification, using the bilinear condition in `parameter.md` §2. For a candidate plane $\sum c_i Z_i+\sum d_j Z'_j$ set $X_i=(r-T_i)Z_i$ on an outside line and write $u_i=1/(r-T_i),\ v_i=1/(r-V_{\pi i}),\ e_i=u_i-v_i$. The line has relation $\sum e_i X_i=0$. The three pairwise products on it are independent. The gradient quadrics of $\Phi$ span the combinations of those products with sum of coefficients zero, by the Lagrange variation argument of (6) in `parameter.md`. Set $w_i=c_i u_i+d_{\pi i}v_i$. Eliminating the squares in $(\sum u_i X_i)(\sum w_i X_i)$, the coefficient sum is
$$
              (\sum u_i)(\sum w_i)-(\sum e_i)(\sum u_i w_i/e_i).
$$
Since $F_A'(r)=F_B'(r)\ne0$, its vanishing gives
$$
 F_A(r)\sum_i \frac{c_i}{r-T_i}
 +F_B(r)\sum_j \frac{d_j}{r-V_j}
       =(F_B(r)-F_A(r))\sum_i\frac{c_i+d_{\pi i}}{T_i-V_{\pi i}}.     \tag{2}
$$
This quadratic identity must hold at the three different r. Write the plane as $a_0 U+b_0 V+cX+dq$, taking
$$
       c_i=a_0 T_i^2+cT_i+R(d-2a_0-2b_0),\qquad d_j=b_0 V_j^2.
$$
The two nonconstant coefficients in (2) give $d=0,\ 2c=-Aa_0-Bb_0$.

For the plus grid replace b by $b\zeta^k$. Then $c_i+d_{\pi i}=J_1\zeta^i+J_2\zeta^{-i}$, where
$J_1=a_0R^2/a^2+b_0R^2/b^2+ca,\ J_2=a_0 a^2+b_0 b^2+cR/a$.
Using the logarithmic derivative of $p^3+q_1^3$, or multiplying out the three fractions, the last sum in (2) is
$$
 \frac{3(J_1+J_2 R^2/(a^2 b^2))}{(a-b)(1-R^3/(a^3 b^3))}.
$$
Its independence of k forces the numerator, which is affine in b after using $b^3=Rx$, to vanish at $b=a$ in that affine expression. This gives
$$
            (a_0+b_0)R(m+x)+c(mx+R)=0.
$$
Together these necessary conditions leave exactly the first plane of (1), up to scalar. Indeed $A\ne B$ and $R(m+x),mx+R$ cannot both vanish. The plane's existence is among the stated geometric hypotheses. Reversing the column orientation exchanges x and y and gives the other plane.

## 2. The product cutting the plus grid

The first grid is cut out by
$$
                         N_0=G(A,U)+\alpha^2 q^3/R .
$$
For the plus grid put $j=mx-R$. Use a formal r with $r^3=3Rr+RC$ and put
$$
\begin{split}
 a_1&=(mX-U)/\alpha,\qquad b_1=(U-nX)/\alpha,\\
 c_1&=(xX-V)/\beta,\qquad d_1=(V-yX)/\beta,\\
 a_2&=r a_1-m b_1-q,\quad b_2=r b_1-n a_1-q,\\
 c_2&=r c_1-x d_1-q,\quad d_2=r d_1-y c_1-q .
\end{split}
$$
Define
$$
\begin{split}
 N_+={}&\frac{j}{3R}(n a_2^3-y c_2^3)
      -x a_2^2 d_2+m c_2^2 b_2+x a_2 d_2^2-m c_2 b_2^2\\
     &+\{j(a_1+c_1)-mxX+rq\}(a_2 b_2-c_2 d_2).                 \tag{3}
\end{split}
$$
The coefficients of r and $r^2$ vanish after reduction, by expansion. Equivalently the polynomial is the value at zero plus $RC$ times its cubic coefficient. Write $N_-$ for the identical prescription with x and y interchanged.

Indeed the two nonconstant Fourier sums of $(r-T_i)Z_i$ are $(R/a)a_2/R,\ a b_2/R$, and likewise with b in the other triple. On a plus line their ratios with the corresponding column sums are opposite powers of $\zeta$. Thus $a_2 b_2=c_2d_2,\ n a_2^3=y c_2^3,\ x a_2^2 d_2=m c_2^2 b_2,\ x a_2d_2^2=m c_2 b_2^2$. This proves vanishing. The restriction in §3 below shows the cubic does not vanish identically on the surface, hence cuts out exactly the nine lines by degree. The same reasoning applies to the minus grid.

## 3. Norm and trace

On the elliptic target let Y be the quotient coordinate sending the three fixed values to $1,0,\infty$ for the grids $0,+,-$, respectively. It gives the Kummer reading up to inversion. Indeed in the model $v(v+T)=u^3$ this is the function $v/(v+T)$, with divisor three times the difference of the nonidentity fixed points. The cube class agrees up to inversion with that of v. Pull Y back to $Q_{\rm surf}$.

Put
$$
 P_0=W_0^3 N_0,\quad P_\pm=W_\pm^3 N_\pm,\qquad
 k_+=\frac{-3(mx-R)L}{mx D_0\alpha\beta},\quad
 k_-=\frac{3(m-x)L}{mD_0\alpha\beta}.
$$
The two values of Y satisfy
$$
   \operatorname N Y=\frac{k_+P_+}{k_-P_-},\qquad
   \operatorname N(1-Y)=\frac{P_0}{k_-P_-},\qquad
   \operatorname{Tr}Y=1+\operatorname N Y-\operatorname N(1-Y).    \tag{4}
$$

For the proof, the first two norm identities up to constants follow from divisors. Pulling back an elliptic fixed value on the quotient gives multiplicity three on the strict fibre in $Q_{\rm surf}$ and multiplicity one on the nine exceptional curves. Indeed at a fixed line the map to the elliptic curve is smooth, and the blowup quotient has ramification index three along the exceptional curve. Push to the cubic surface. The strict fibre maps birationally to its plane curve and each exceptional curve to the corresponding line. This gives $3(W_j=0)+(N_j=0)$ as the pushed divisor for each value.

To determine $k_-$, on $W_+=0$ write
$$
              X=s+t,\quad U=m s+n t,\quad V=x s+y t,\quad
                     \rho=R/(mx).
$$
The equation there is
$$
 (\alpha^2m-L\beta^2x)s^3+(\alpha^2 n-L\beta^2y)t^3
                 +D_0(q^3/R-3stq)=0.
$$
Direct substitution and use of this relation give
$$
 \begin{split}
 N_0&=\frac{L\alpha^2\beta^2(x-m)}{D_0}(s^3-\rho t^3),\\
 3N_-&=-y(m-x)^3(s^3-\rho^2 t^3),\\
 \det(\Phi''/3)&=4L^2\alpha^2\beta^2(m-x)^2(s^2-\rho t^2)^2 .
 \end{split}                                                       \tag{5}
$$
For the second identity the four first coefficients in (3) after exchanging x and y become $t,s,s,t$. For the last identity one can compute the Hessian using the full coordinates $U=m s+n t+\alpha z,\ V=x s+y t,\ X=s+t$, for which
$$
 \Phi=\alpha^2 H_{m,n}(s+z,t-z)-L\beta^2 H_{x,y}(s,t),\qquad
 H_{m,n}(s,t)=m s^3+n t^3+q^3/R-3stq.
$$
The coordinate determinant squared is $\alpha^2\beta^2$. Set z to zero after differentiation and reduce the terms $q^3,q^4$ by the plane equation.

At $t=1,\ s^2=\rho$, the last identity gives coincident asymptotic directions. Over the algebraic closure choose any q solving the plane equation. We have $\rho\ne0,1$, and $W_0=(m-x)(s-\rho t),\ W_-=\alpha\beta(s-t)$, so $P_0,P_-$ are both nonzero. Since $\operatorname N Y=0$, Y vanishes on the common sheet, so $\operatorname N(1-Y)=1$. Thus $k_-=P_0/P_-$ there. Substitution gives the constant displayed above, using
$$
 (s-\rho)^3(s^3-\rho)-\rho(s-1)^3(s^3-\rho^2)
                         =(1-\rho)(s^2-\rho)^3 .
$$
Reversing the columns gives $k_+$ by applying the same argument to $1/Y$. This proves (4).

## 4. Application at the simple triadic pole of the determinant-15 family

Take the local notation of `d15wild.md`, $t=1/(3s)$, $e\equiv s\bmod3,\ \lambda^2=-3$, $K=\mathbf Q_3(\lambda)$ and $F=\mathbf Q_3(i)$. Use $X=0,\ V=t,\ q=3a,\ U\equiv1\bmod3$ from `d15local.md` §4, with $a\equiv-e\bmod3$. Take the two asymptotic lines over F. Their scalar classes are conjugate and nonrational by `d15wild.md`. Over KF the corresponding images by the distinguished elliptic projection have nonzero first Kummer readings for each of these two classes.

Indeed the quotient map Y is the same for all scalars, since it is the quotient by the deck action. More explicitly, over a cube-root extension the scalar change identifies the two Fano surfaces and the maps, and changing the identification by a deck transformation acts trivially on Y. The fixed-value labels are defined over K since the square roots of the two discriminants are in K. Thus the norm from KF to K of the value of Y is the first expression in (4). Here we use a rational base point on the branch surface, so that the unramified conjugation interchanges the two asymptotic directions.

We show this norm is a noncube already modulo $\lambda^2$, after removing the quotient of the cubed W terms. Write $O_j$ for terms of $\lambda$-valuation at least j, and in the formulas of §§1–3 choose
$$
 \alpha=2/\lambda+O_1,\quad m=1/\lambda+1+O_1,\quad
 n=-1/\lambda+1+O_1,\quad \beta\sim B,\quad x=B+O_4,
          \qquad y=R/x.
$$
Here $\beta\sim B$ means their ratio is one on reduction. The valuations of $R,x,y,L,V$ are $-2,-6,4,6,-2$. We have
$$
        R=-1/\lambda^2+O_0,\qquad C=4R+O_0,\qquad
        y V^3=R+O_0,
$$
since $L x\equiv1\bmod3$ and $V^3=B+O_4$. Set
$$
              \Omega=-n(m^3+RC)U^3/\alpha^3 .
$$
Expansion of (3) gives
$$
 N_+=\frac{mx-R}{3R}\{\Omega+y V^3+O_0\},\qquad
 N_-=\frac{my-R}{3R}\{\Omega+O_0\}.                         \tag{6}
$$
For detail, $a_1,b_1$ have order one and $c_1,d_1$ order four. At $r=0$, $a_2,b_2$ are units and $c_2,d_2$ have orders $-2,2$, interchanged for the minus calculation. The terms after the first parenthesis of (3), including $RC$ times their cubic coefficients in r, have orders at least $-7,-2$ in the two respective calculations. The cubes of $a_2$ at zero can be computed ignoring q to this precision. The same holds for $c_2$ in the plus calculation. In the minus calculation $x c_2^3$ has nonnegative order at zero. This proves (6).

Now
$$
 \Omega=\frac{1}{2\lambda^2}(1-\lambda)(1+\lambda/4)+O_0
             =\frac{1}{2\lambda^2}+O_0 .
$$
Thus the ratio in (4), modulo cubes, is represented by
$$
 \frac{k_+ N_+}{k_- N_-}
  =-\frac{(mx-R)^2}{R(m-x)^2}\left(1+\frac{yV^3}{\Omega}+O_2\right)
  =-1+\lambda+O_2 ,
$$
which is not a cube since unit cubes in K are $\pm1\bmod\lambda^2$. The two individual readings are conjugate under $KF/K$, so both are nonzero.

This proves nonvanishing for the two line lifts above. It does **not** prove that no variation by an Albanese point can cancel the reading. The latter requires control of the local image of the Albanese under the same elliptic projection.

The script `check_grid_map.py` verifies the reductions of (3) and (5) by exact Laurent expansion. The script `d15norm.py` samples the final noncube test at 66 triadic parameters, using `d15asym.py` for the basic coordinates. See `grid-map.log`. The earlier exploratory scripts `d15map.py` and `d15param.py` are unnecessary for these checks.
