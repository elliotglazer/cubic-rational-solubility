# The exact local criterion on the determinant-15 model

Let $t\in\mathbf Q\setminus\{-2,-1,0,1\}$, and use (1) of C16 `d15.md`. Write
$$
 w=t(t+1),\quad H=t^3,\quad Q=(t+1)^3,\quad D=3w+2,\quad
 J=D/Q,\quad R=HJ,\quad A=J+2-1/H,\quad B=J+H,
 \quad\Lambda=\frac{(w-1)(2w+1)^2}{H(Q+1)^2}.
$$
The following criterion on this equation is independent of the preceding period reduction.

**Proposition.** $X_t$ is soluble over the reals and at $2,3,5$. At any $p\ge7$ the only failure is
$$
           v_p(D)>0,\quad 3\nmid v_p(D),\quad
                          5\notin\mathbf F_p^{\times3}.
$$
In particular, writing $t=a/b$ in lowest terms, $X_t$ is everywhere locally soluble exactly when $N=3a^2+3ab+2b^2$ is a norm from $\mathbf Q(\sqrt[3]5)$.

**Coordinates.** As in `local_parameter.md`, put
$P(T)=p_0(T^3-3RT)+(q/R)T^2+XT+b_0$,
$U=b_0+p_0RA+q,\ V=b_0+p_0RB+q$. These are independent, since $A-B=-(H-1)^2/H$. Expansion gives
$$
 \begin{split}
 F&=G(A,U)-\Lambda G(B,V)+Wq^3=0,\\
 G(C,Y)&=Y^3-3RX^2Y+RCX^3+3q(Y^2-CXY+RX^2),\\
 RW&=A^2-4R-\Lambda(B^2-4R).
 \end{split}                                                    \tag{1}
$$
If $\Lambda$ is a local cube use $X=q=0$. This covers the real place.

## 1. The obstruction

Assume $p\ge7$, $n=v_p(D)>0$. Then t and $t+1$ are units, $v_p(R)=n$, and modulo p
$$
     H=(t+2)/3,\quad H^2-H+8/27=0,\quad Q=H-1,\quad
     A=2-1/H,\quad B=H,\quad \Lambda=-5/(27H^3).
$$
In particular H and $H-1$ are units. Also
$$
      H^2(A-\Lambda B)= H-11/27,\qquad
      H^2(A^2-\Lambda B^2)=5(H-1)/27 .
$$
Both are nonzero, the first by the norm $40/729$ of $H-11/27$ in the indicated quadratic algebra. Thus $v_p(W)=-n$.

If 5 is a cube modulo p, so is $\Lambda$, giving a point. If $n=3k$, take $q=0,\ X=p^{-k}x$ in (1). The resulting plane reduces to a smooth diagonal ternary cubic. It has a finite-field point by the genus-one bound and lifts. Otherwise, if neither condition holds, the three terms
$$
 U^3-\Lambda V^3,\qquad R(A-\Lambda B)X^3,\qquad W q^3
$$
have valuations $3\min(v_p U,v_p V),\ n+3v_p X,\ -n+3v_p q$, respectively, ignoring identically zero terms. They are distinct modulo three. All mixed terms have valuation strictly above the minimum. In fact their coefficients have the required valuation for the weighted average of the pure valuations, or a larger valuation, and there is no tie between the three groups. Thus a nontrivial zero is impossible.

**Generic obstruction.** The same argument applies to the discrete valuation of $\mathbf Q(t)$ at the irreducible polynomial D, with $n=1$. The residual $\Lambda$ is a noncube because 5 is a noncube in $\mathbf Q(\sqrt{-15})$. In an extension of degree prime to three there is a place above the divisor with both ramification index and residue degree prime to three, so the obstruction persists. In particular the generic equation has no rational section even after a base change of degree prime to three.

## 2. The remaining primes at least five

At a prime $p\ge5$ where $R,\Lambda$ are units and A,B integral, take $q=0$. If the reduced $\Lambda$ is a cube, lift directly. Otherwise the plane reduction is geometrically integral. A line factor over the algebraic closure must be of the form $U=aV+bX$ with $a^3=\Lambda$ on reduction. The coefficient of $V^2 X$ forces $b=0$, then the $VX^2$ coefficient forces $a=\Lambda$, hence $\Lambda=\pm1$, impossible. A geometrically integral plane cubic over a finite field of size at least five has a smooth point, by the genus-one bound or the genus-zero normalization with at most two points over the singularity. Lift by Hensel.

When $t,t+1,D$ are units and $\Lambda$ has positive valuation, use $U=V,\ X=1,\ q=0$. The reduction is $U^3-3RU+RA$, which has a simple root whenever its discriminant vanishes, since $R\ne0$ and $p>3$ exclude a triple root. The discriminant does vanish since
$$
 A^2-4R=\frac{(H-1)^2(3w+1)(1-w)(2w+1)^2}{H^2 Q^2}.
$$
At negative valuation divide first by $\Lambda$ and use B. Here $Q+1=(t+2)(w+1)$ and $B^2-4R=(t-1)^2(t+2)^2(w+1)^4/Q^2$. At $p=5,\ t\equiv2$, the missing case with $D\equiv0$, both D and $w-1$ have valuation one by completing the square. Then $v_5(R)=v_5(\Lambda)=1,\ A\equiv0$. Set $V=q=0,\ X=1,\ U=5u$ and divide by 25. This gives an integral equation with nonzero linear term and no higher terms modulo five.

For the three remaining parameter balls use the contact equation $U=V$. After dividing by $1-\Lambda$, it is
$$
       G(C,U)+Lq^3=0,\qquad C=\frac{A-\Lambda B}{1-\Lambda},\quad
                    L=\frac{W}{1-\Lambda}.
$$
If $v_p(t)>0$, put $X=x/t,\ q=t^2 y$. The reduction is
$U^3-4x^3+2y^3$, smooth. If $v_p(t+1)>0$, write $a=t+1$, put $X=a^2 x,\ q=a y$, and note
$$
           a^3(R,C,L)\equiv(-2,2/3,2/3).
$$
The reduction is $U^3-4x^3/3+2y^3/3-2Uxy$, again smooth. These evaluations follow directly or from
$1-\Lambda=Q(HQ-2H+1)/(H(Q+1)^2)$. Both ternary equations have finite-field points as before. If $v_p(t)<0$, take $q=0,\ X=1/t$. Now $R/t^2\equiv3,\ C\equiv-2$ and the reduction $U^3-9U=0$ has a simple root. This completes the local analysis for $p\ge5$.

## 3. The dyadic place

Every dyadic unit is a cube. If t is an odd unit so is $\Lambda$. If $v_2(t)<0$, take $q=V=0,\ X=1/t$, using $R/t^2$ a unit and $A-\Lambda B$ integral. The reduction in U is $U^3+U$, with a simple root at zero.

Suppose $n=v_2(t)>0$, and $k=v_2(t+2)$. For $n\ge2$ one has $k=1$; for $n=1$ one has $k\ge2$. In the cases $k=1,2$ we have $v_2(D)=k,\ v_2(B)=k,\ v_2(A)=-3n,\ v_2(\Lambda)=-3n-2k$. Thus $R(A-\Lambda B)$ is a unit. At $V=q=0,\ X=1$ the equation in U reduces to $U^3+1$. If $k=3$, $\Lambda$ is a cube by its valuation. If $k\ge4$, use $v_2(D)=3,\ v_2(R)=6,\ v_2(B)\ge4$, by reducing the numerator $D+w^3$ at $t=-2$. Put $U=q=0,\ X=1,\ V=8v$ and divide by $-512\Lambda$. The reduction is $v^3+v$, again sufficient.

## 4. The place at three

If $v_3(t)>0$, use $V=q=0,\ X=1$. Then $R\equiv0\bmod27$, $J\equiv B\equiv2\bmod9$, $H\Lambda\equiv2\bmod9$, giving $R(A-\Lambda B)\equiv-1\bmod9$. Substituting $U=1+3u$ and dividing by nine gives a simple linear equation modulo three. If $t\equiv-1\bmod3$, the formula for $1-\Lambda$ gives $\Lambda\in1+9\mathbf Z_3$, hence a cube.

For $t\equiv1\bmod3$, put $k=v_3(t+2)\ge1$. Then $v_3(w+1)=1,\ v_3(\Lambda)=-2k-2$, $R\equiv1\bmod3$ and $B\equiv2\bmod3$. Take $r^2=R,\ r\equiv1\bmod3$. The expression for $B^2-4R$ gives $v_3(B-2r)\ge2k+6$. Set $U=q=0,\ X=1,\ V=-2r+9v$ and divide by $-81\Lambda$. The constant is integral, the linear coefficient is R, and both higher coefficients are divisible by three.

Finally let $v_3(t)=-n<0$, $r=R/t^2,\ l=\Lambda t^3$. We have $v_3(r)=1,\ l\equiv4\bmod9,\ A-\Lambda B\in\mathbf Z_3^\times$. The congruence for l follows by dividing numerator and denominator by $t^6$ in $l=(4w^3-3w-1)/(Q+1)^2$. If $n\ge2$, set
$$
                 X=1/t,\quad U=3u,\quad V=3tv,\quad q=0 .
$$
After division by 27 this gives
$$
      u^3-lv^3-(r/3)u+l(r/3)t^{-2}v+
                            r(A-\Lambda B)/(27t)=0.
$$
Set u to zero on reduction, choose v there by bijectivity of cubing, then lift in u since its derivative is a unit. If $n=1$ then $v_3(W)=-2$ by the $ -\Lambda B^2/R$ term. Use $X=0,\ V=t,\ q=3a,\ U=1+3u$. Choose a modulo three so that $1-l+27Wa^3\equiv0\bmod9$, possible since $27W$ has valuation one. Division by nine leaves a simple linear equation in u modulo three. This completes the proof at all places.

## 5. The single norm condition

Outside $3,5$, primes with $5$ a noncube have unramified cubic field completion in $L_0=\mathbf Q(\sqrt[3]5)$, so local norms are exactly the elements of valuation divisible by three. At every other prime outside $3,5$ the cubic has a linear factor, so the norm map is onto. At five all units are cubes and 5 itself is a norm. At three both $3=N(2-\sqrt[3]5)$ and $5=N(\sqrt[3]5)$ are norms, and 5 generates the quotient of the local units by cubes. The real norm is onto.

For $t=a/b$ primitive, the integer $N=3a^2+3ab+2b^2$ has exactly the positive valuations of D outside 3, since $N\equiv3a^2\bmod b$. Thus the local condition of the proposition says exactly that N is everywhere locally a norm. The global norm claim follows by passing to $E=\mathbf Q(\zeta)$, where $L_0 E/E$ is cyclic. The cyclic Hasse norm theorem gives a global norm there, and taking the degree-two norm down to $L_0$ shows $N^2$ is a norm over $\mathbf Q$. As $N^3$ is a norm too, this proves the assertion. One must use the binary value N, since denominator primes can give negative valuations of $D=N/b^2$ that impose no local condition on the surface.
