# Five related conics with shared linear forms

This is a geometric and arithmetic identity, without a simultaneous prime or Selmer assertion. It is an attempt to couple the moving outputs of the construction in C26/quadratic.md. In this note assume additionally $K=k(i)$, $i^2=-1$, with bar the quadratic involution. The extra hypothesis on the fields changes the three-adic analysis, so the results for the earlier fixed numerator choices do not apply automatically.

For $w=a+i d$ and $\nu\in K^\times$ put
$$
             T(\nu,w)=
     \frac{\operatorname{Im}(\nu w)\operatorname{Im}(\nu\bar w)\,Nw}
                {4a^2d^2\,(N\nu)^2}.
$$
Here $\operatorname{Im}$ means the coefficient of $i$. Take $b=\nu^2$. The calculation of C26/quadratic.md supplies a point on $y(y+bT)=x^3$ over $K$ for this value. Replacing $\nu$ by $\nu$ times a cube preserves the underlying $b$-class. Use $\omega=1+i$ and the following labels:
$$
 \nu w=y+i x,\qquad \nu^2 w=z+i r,\qquad
 \omega\nu w=p+i q,\qquad n=Nw,\qquad m=N\nu .
$$
All letters in the first three expressions, as well as $a,d$, are $k$-linear forms on the same input $w$. Avoid their zeroes.

The following are exact identities:
$$
\begin{array}{c|c|c}
 \text{parameter pair }(\nu',w') & T(\nu',w') &
          \text{linear factors}\\\hline
 (\nu,\nu w) & -d r n/(4x^2 y^2)& d,r,x,y\\
 (i\nu,\nu w) & a z n/(4x^2 y^2)& a,z,x,y\\
 (\omega\nu/4,\omega\nu w) & -8d z n/(p^2 q^2)&d,z,p,q\\
 (\bar\omega\nu/4,\omega\nu w) & -8a r n/(p^2 q^2)&a,r,p,q\\
 (\nu^4 w^3,w)& 2z r x y p q/(a^2d^2m^8n^4)&
                                  a,d,z,r,x,y,p,q.
\end{array}                                                       \tag{1}
$$
All new $\nu'$ have the original cube class, since $i$ is a cube and $\omega/4=-\omega^{-3}$. The first four equalities are immediate from the defining formula. For the last, the two imaginary parts are $\operatorname{Im}((\nu w)^4)=4xypq$ and $n\operatorname{Im}((\nu^2w)^2)=2nzr$. The norm of the new coefficient is $m^4 n^3$.

Write $T_{ij}$ for the first four scalars, in the order $00,11,01,10$, and $T_*$ for the last. Then
$$
  \frac{\prod T_{ij}}{T_*^2}
       =-\frac{m^{16} n^{12} a^6d^6}{x^6 y^6p^6 q^6},
       \qquad \sum_{i,j}[T_{ij}]=2[T_*]+[m].
$$
Over the conic normalized by C26 the final term is $\alpha$. More particularly, partition the eight linear forms into
$$
                    \{a,d\},\qquad\{z,r\},\qquad\{x,y,p,q\}.
$$
Any two forms in **distinct** parts occur together in exactly one of the four original rows. Each form occurs twice in those rows. Their multiplicities in each scalar containing them are all $1\bmod3$. Consequently, for any quadratic form over $\mathbf F_3$ applied to the five scalar classes, its value at $T_*$ minus the sum of its values at $T_{ij}$ contains no cross term between different parts. The within-part terms and the terms involving the common norm, the constant coefficients or linear terms still need to be controlled. This is just a calculation on quadratic forms. In particular no assertion is made that the unknown arithmetic reads only these quadratic forms.

[The exact checks](square_conic.py) verify the formulas and incidence for 3,848 nondegenerate inputs over the Gaussian rationals. There is a further sign issue even for the first-layer systems. To give each of the four original scalars one negative linear prime in the two endpoint parts while making all middle primes positive, one must give every form of one endpoint part negative sign and every form of the other positive sign. Thus the last scalar would have two such negative primes even before counting the norm prime, changing the Euler difference on the pair. The identities do not remove the extra-coordinate problem on their own.
