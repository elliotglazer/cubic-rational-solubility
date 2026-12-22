## 5. Complete reduction when the lines are unramified off three

Use this paragraph also whenever the two Kummer classes below are unramified off three, even if other lines ramify. The two classes over \(K\), which are independent because the rotations move the vertices with kernel \(I\) and \(I\) permutes \(H\) transitively, are
\[
              d=2a(a^2+27),\qquad v=(a+3\lambda)/(a-3\lambda).
\]
Indeed the \(H\)-equation at \(t=1\) is
\[
         a^2 z^2(z+1)=(z+2)^2(5z+1).
\]
Putting \(p=az/(z+2)\) gives \(a=p(9-p^2)/(p^2-1)\) and \(v=((p-\lambda)/(p+\lambda))^3\); the rational inverse for \(z\) follows from \(p^2=(5z+1)/(z+1)\). The angular sign is immaterial. Also
\[
           d^2\equiv 3h+1=\frac{4a^2}{a^2+27}
                  =\frac{(v+1)^2}{v}\pmod{(K^\times)^3}.
\]

If \(a\in\lambda\mathbf Q\), then \(v\) and \(d^2\) are both rational, so if unramified off three both are powers of three modulo cubes, impossible. Thus \(a\in\mathbf Q\). The norm-one class \(v\) is a power of \(\zeta\) modulo cubes: the primes off three have exponents divisible by three and the prime above three has exponent zero since the norm is one; use the Eisenstein PID. Replacing \(a\) by its negative if necessary gives
\[
          a+3\lambda=\kappa\zeta (X+Y\lambda)^3
\]
for coprime integers \(X,Y\) and \(\kappa\in\mathbf Q^\times\). In fact \(v/\zeta^2\) is the cube of a norm-one element, a quotient of conjugates by Hilbert 90. The sign of \(\lambda\) can be chosen compatibly with writing this primitive cube root as \((-1+\lambda)/2\), since negating \(a\) exchanges \(v\) with its inverse. Write
\[
       R=X^3-9XY^2,\qquad S=3Y(X^2-Y^2).
\]
Comparison of imaginary and real parts gives \(a=-3(R+3S)/(R-S)\) and
\[
 d=-216\frac{(R+3S)(R^2+3S^2)}{(R-S)^3}
       \equiv X^3+9X^2Y-9XY^2-9Y^3
                           \pmod{(\mathbf Q^\times)^3}.
\]
This last integer has 3-adic valuation 0 if \(3\nmid X\) and 2 otherwise, by coprimality. Since \(d\) is rational, nontrivial and unramified off three, we get \(d\equiv9\), so \(3h+1=3r^3\) for \(r\in\mathbf Q\). Equation (1) now has the explicit point
\[
                 U=r,\qquad V=1,\qquad y_0=0,\qquad
                   x_0^3=-1/(3d).
\]
Only the finitely many geometric exceptions from the earlier elimination require separate treatment.

More generally the same point works whenever \(3h+1\equiv3\) modulo cubes. Since \(d^2\) has this class and \(d\) is determined up to inversion, exchange the axes first if needed to use \(d=2a(a^2+27)\).