# C10. Independent check of the C19 denominator exclusion

This records an elementary verification of C19's sign argument, with a polynomial replacement for the real angles. It applies to the denominator branch of C10/result.md §11 and C10/denomstop.md.

Suppose $u=A/B$ in lowest terms, $B>0$, $v_3(B)\ge2$. If there is no active prime, then $B^3-3A^3=3C^3$ for an integer $C$, since the three-adic valuation is one and every other exponent is a multiple of three. Write $B=3d$. Then
$$
                  A^3+C^3=9d^3,\quad 3\mid d .
$$
Moreover $d$ has even valuation at every prime $p\equiv2\bmod3$. In fact if such a prime divides $B$, unramifiedness of the quadratic sign of $-3(B^3-4A^3)/B^3$ requires even valuation. The numerator valuation is zero for odd $p\mid B$ and two for $p=2\mid B$. This uses only the necessary even valuation at two.

## 1. The elliptic curve

On $E:y^2+y=x^3-1$, take
$$
               x=3d/(A+C),\qquad y=(A-2C)/(A+C).
$$
Writing $x=a/b^2, y=c/b^3$ in lowest terms, $b>0$, gives $a^3=c^2+cb^3+b^6$. Neither three nor any inert prime divides $a$. Indeed an inert prime cannot divide the binary norm at a primitive pair, and if three did then $c\equiv b^3\bmod3$ and the norm would have valuation one by expansion. The primitive triple is
$$
                     A=c+2b^3,\quad C=b^3-c,\quad d=ab.
$$
Its common divisors divide three and the same norm argument excludes three. Thus $3\mid b$ and $v_p(b)$ is even at inert primes.

For clarity the rank-one assertion has a short descent. Completing the square gives $Y^2=x^3-3/4$, with three-isogenous quotient $Y^2=x^3+81/4$, or $E':y(y+9)=x^3$. The isogenies kill the corresponding lines at abscissa zero. The first quotient on $E'(\mathbf Q)$ embeds by the tangent function $y$ into rational cube classes supported at three. The quotient on $E(\mathbf Q)$, after restriction to $\mathbf Q(\sqrt{-3})$ of degree two, embeds by $y+(1+\sqrt{-3})/2$ into Eisenstein cube classes. These are the standard tangent functions from the order-three divisor and its dual isogeny, as in paper/mixedpairthree.tex. Away from three the valuations of the two conjugate factors are divisible by three because their product is $x^3$ and their difference is a unit. For negative valuation use equality of the two negative valuations. The norm forces divisibility at the prime over three also. The Eisenstein integers are principal, so this quotient has dimension at most one, from roots of unity. Both rational quotient dimensions are at most one. The rational kernel on $E'$ has dimension one, with nonzero Kummer class $[9]$ on its generator. Thus no such generator lifts to a rational point of $E$ under the dual direction, and $E(\mathbf Q)[3]=0$ since its own first kernel is nonsplit. The two dimensions sum to the rational rank plus one by the degree-three composition. The point $P=(1,-1)$ has nonzero Eisenstein reading $[\zeta]$, proving rank one. Torsion is trivial by good reduction at two and five, whose point counts are three and six, using the prime-to-residue-characteristic injections. Hence the given point is $mR$ for some generator $R$ and nonzero integer $m$.

## 2. The denominator signs

For a point $Q\ne O$ let $b(Q)$ denote its positive denominator as above. The reduction orders of $P$ at two, three and five are $3,3,6$, respectively, using the nonsingular group at three. All rational points reduce nonsingularly there by $3\nmid a$. The orders follow from the indicated group sizes, $2P=(7,18)$, and $x(3P)=73/36$. For five, $3P$ reduces to a nonzero point of order two. The same reduction orders hold for $R$, since $P$ is a multiple. Further $v_2 b(3P)=1$ and $v_5 b(6P)=1$, the latter by doubling $3P$ whose tangent denominator has exact valuation one at five. Hence $v_2 b(3R)=v_5 b(6R)=1$. In the respective formal groups further multiplication adds the valuation of the multiplier. At two the quadratic coefficient of formal doubling vanishes since $a_1=0$, and at odd primes the logarithm is isometric at positive integral depth.

It follows that $3\mid m$, then $v_2(m)$ is odd and $6\mid m$, then $v_5(m)$ is odd. Replacing $m$ by $m/2^{v_2(m)-1}$ preserves all the required denominator conditions, using the formal argument at each odd inert prime on the smaller denominator support. Write now $m=30h$ with $h$ odd, $v_5(h)$ even, and put $Q=hR$. Replace $Q$ by its negative to make $w=2y(Q)+1<0$. For $j=1,2,3,5,6$ every inert prime other than two and five has even valuation on $b(jQ)$ by passage to $30Q$. The valuation at two is zero unless $3\mid jh$, when it is $1+v_2(j)$. The valuation at five is zero unless $6\mid jh$, when it is $1+v_5(jh)$. Hence the signs modulo three of the three-free positive parts of $b(jQ)$ in the stated order are
$$
        (+,+,-,+,-)\quad(3\nmid h), \qquad
        (-,-,-,-,-)\quad(3\mid h).
$$

## 3. A polynomial contradiction

Use $a,b,c$ now for $Q$ and put $\xi=x(Q)^3>3/4$. The division polynomials satisfy
$$
\begin{split}
 \psi_2&=w,\quad \psi_3=3x(\xi-3),\quad
 \psi_4=wH,\qquad H=2\xi^2-30\xi-9,\\
 \psi_5&=(4\xi-3)^2 H-27\xi(\xi-3)^3,\\
 \psi_6&=\psi_3 w(\psi_5-H^2).
\end{split}
$$
For $\Psi_j=b^{j^2-1}\psi_j$, one has $b(jQ)=b|\Psi_j|$. Indeed at a finite nonsingular reduction the division formulas have no common zero. This follows also from the adjacent division polynomials, since a point cannot specialize to the origin under two consecutive multipliers. At a pole use the primitive homogeneous numerator of the multiplied abscissa with leading coefficient one. To check the only bad prime directly, the numerator $a\Psi_j^2-\Psi_{j-1}\Psi_{j+1}$ is a unit at three whenever $3\mid\Psi_j$: reduction of the formulas gives units at $j=1,2,4,5$, and at seven by $\psi_7=\psi_5\psi_3^3-\psi_2\psi_4^3$. The same latter unit check applies when $3\mid b$.

Modulo three, $W=b^3 w=2c+b^3$ is a unit and
$$
      \Psi_2=W,\quad \Psi_3/3\equiv1,\quad
      \Psi_5\equiv-1,\quad \Psi_6/3\equiv W .
$$
Indeed $b^{12}H\equiv-1$ and $a\equiv1$. Both sign tuples force $W\equiv-1$ from $w<0$ and the ratio at two. In both tuples the ratios at three and six relative to the first are equal. Thus $\psi_3,\psi_6$ have opposite real signs and the formula for $\psi_6$ forces $\psi_5>H^2$. In the second tuple the ratio at five is positive, forcing $\psi_5<0$, impossible. In the first tuple the ratio at three is negative, so $3/4<\xi<3$. But there $H<-30$ and
$$
             \psi_5<27\xi(3-\xi)^3
                 \le 27(3/4)(9/4)^3<231<H^2 .
$$
This contradiction proves that at least one active pole exists in the residual denominator branch.
