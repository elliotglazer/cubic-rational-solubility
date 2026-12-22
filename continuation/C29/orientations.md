# Inversions of the toric linking calculation

Use C14/linking.md §§1–2 with the indicated compatible local roots. At a tame place of the positive field suppose $\alpha=\beta=0$ and $u,s$ have nonzero valuation. The calculation is over the local field, including its group of cube classes written additively. Put $a=[\zeta]$ and denote the local value of (2) there by $K(u,s)$. Inverting either parameter leaves $w$ unchanged, and preserves the vanishing of the two local characters. For $u,s$ both of positive valuation the result is
$$
 \boxed{\quad K(u,1/s)=K(u,s),\qquad
 K(1/u,s)=K(1/u,1/s)=-K(u,s)-a .\quad}                       \tag{1}
$$
In particular with the positive-valuation result of C14 this says $K=-[3\zeta(1+w)]$ if the original $u$ is small, $K=[3(1+w)]$ if it has a pole, independently of $s$. Degenerate labels $u^3=-1$ are excluded as before. Here $1+w\ne0$, since $1+w^3=s^3(1+u^3)^2/(u^3(1+s^3)^2)$.

## 1. Conventions

For $x$ in the local field with $x^3=W$, let
$$
       L(x)=[R(x)],\qquad R(x)=\frac{1-\zeta x}{1-\zeta^2x},
       \qquad m(x)=[1-W].
$$
Now $K(W)=L(x)$ in the convention of C14. We use
$$
       L(x^{-1})=-a-L(x),\quad L(\zeta^i x)=L(x)-i m(x).
$$
Both follow directly by multiplication. Write $x\sim y$ for $x/y\to1$ in the residue field. If $x'\sim\zeta^i x$, then
$$
                         L(x')=L(x)-i m(x)                       \tag{2}
$$
unless $x^3\to1$. In this exceptional case the same equality holds if $m(x')=m(x)$. Indeed when $x\to\zeta^d$, $L(x)=a-d m(x)$. This includes the critical residues at which it would be invalid simply to replace the arguments in the individual linear factors.

For the rest of the proof $u,s\to0$. Put
$$
 D_i=u-\zeta^i s,\qquad E_i=us-\zeta^i,\qquad S_i=s+\zeta^i,\qquad
 P=1+s^3,\qquad t=s/u.
$$
Choose $p^3=(u^3-s^3)/(u^3s^3-1)$ so $p\sim u w$. This is possible since the cube of their ratio is $P^2/(u^3s^3-1)^2\to1$. Take $q^3=B$ as in C14 (3). Write
$$
 A_i^*=p\frac{\zeta^i us-1}{u-\zeta^i s},\quad
 q_0=q,\quad q_1=q p E_1/D_1,\quad q_2=q p^{-1}D_2/E_2.
$$
These are the roots for $A_{0i}$ and $B_{j0}$ respectively. Use $L_i=L(q_i)$, $m_i=m(q_i)$. The table of C29/auxiliary.md gives, with $Q_k=[(\zeta^k s)(\zeta^k s-1)]$,
$$
 m_i=-\psi_i+Q_0,\quad Q_k=Q_0+k a,\quad
 \rho=0,\qquad b=a .
$$
For the last assertion use $b=[A_1/A_2]$ from generic.md (6), where the $A_i$ there are the rational functions in the three odd characters. The quotient divided by $B=\zeta D_1E_2S_2/(D_2E_1S_1)$ tends to $\zeta$, even if a $D_i$ has unusually high valuation. Hence
$$
                    m_i=m_0-i a .                               \tag{3}
$$
After inversion of $u$, $\psi_i$ changes to $\psi_{-i}$ by its formula in $v_i=\zeta^i u+\zeta^{-i}/u$. Inverting $s$ preserves every $\psi_i$ and changes $Q_k$ to $Q_{-k}$. These statements are identities of classes, using that $s^3$ is a cube.

## 2. The three $A$ roots

We have
$$
                         \sum_i L(A_i^*)=0 .                    \tag{4}
$$
If $t\to0$, the three roots are congruent and tend to a common cube root of one. Their $m$'s are affine in $i$ by the rotated table, so the critical-residue rule gives (4). If $1/t\to0$, the roots likewise tend to cube roots of one, now with exponents of the form $e-i$. Here $B\to\zeta^2$, so $a=0$. Thus the three $m$'s are equal and (4) holds.

If $t$ tends to a cube root of one, say $\zeta^j$, then $D=-w$ has positive valuation. The product $\prod_i(1-\zeta^it)$ is a cube up to a principal unit, and $(1-\zeta t)/(1-\zeta^2t)$ is a cube since it is equivalent to $B$. Consequently the three factors have the same class. The ratio of the two unit factors reduces to $-\zeta$ or its inverse, so $a=0$. Two of the $A_i^*$ tend to zero and the third to infinity, proving (4).

Finally take a unit residue $t$ with $t^3\ne1$ there. In the residue field $D^3=1-t^3$ with $D=-w$, and the three $A_i^*$ have residues $D/(1-\zeta^it)$. None of their cubes is 1, since $(1-\zeta^it)^3=1-t^3$ would imply $3\zeta^it(1-\zeta^it)=0$. Thus we may compute in residues:
$$
 \prod_i R(A_i^*)\ \longrightarrow\
 \frac{(1-\zeta D)^3-t^3}{(1-\zeta^2D)^3-t^3}
                  =\zeta^2 R(D).
$$
On the Fermat cubic $D^3+t^3=1$, direct expansion gives
$$
       R(D)R(t)=\zeta\left(\frac{D+t-\zeta^2}{D+t-\zeta}\right)^3 .
$$
The excluded residues avoid the zeros of the denominators, and $R(t)$ has the class of $B$, which is zero. This proves (4), including at residue characteristic two.

## 3. The four $B$ roots and inversion

For the four choices in order $++,-+,+-,--$ invert a variable in each minus position. In the same order take roots $(p,q),(1/p,q),(1/p,1/q),(p,1/q)$. These choices are exact since inversion of either parameter inverts $p^3$, and inversion of $s$ alone inverts $B$ while inversion of $u$ preserves it. The roots of $A_{00},A_{01}$ become $(A_0^*,A_1^*)$, their inverses, $((A_0^*)^{-1},(A_2^*)^{-1})$, and $(A_0^*,A_2^*)$.

In the next table use the roots of $B_{00},B_{01},B_{10},B_{11}$ themselves for the first two rows. For the last two rows take their **inverses**. Entries agree up to $\sim$.
$$
\begin{array}{c|cccc}
 &00&01&10&11\\ \hline
 ++&q_0&\zeta q_2&q_1&q_0\\
 -+&q_0&\zeta q_2&q_2&\zeta^2 q_1\\
 +-&q_0&q_1&q_1&\zeta q_2\\
 --&q_0&q_1&q_2&\zeta^2 q_0
\end{array}
$$
For verification the 00 and 10 columns are exact. For 01 the two non-inverted rows have actual root $qD_2E_1 S_1/(uwP)$. In the last two the actual inverse root is $quwP/(\zeta E_2D_1S_2)$. For 11 the four entries before approximation, with the last two inverted as above, are
$$
 qp\zeta E_1E_0S_1/(uwP),\qquad
 qp^{-1}\zeta^2 D_2D_0S_1/(uwP),\qquad
 qpuwP/(\zeta^2D_1D_0S_2),\qquad
 quwP/(pE_2E_0S_2).
$$
Use $D_0D_1D_2=p^3E_0E_1E_2,\ p\sim uw$ and the unit limits of $E_i,S_i$. Every entry listed as $\zeta^e q_i$ has $m=m_i$ by (3) and the transformations after it. Inversion of a cube argument preserves $m$. Thus (2) applies also at the critical residues.

Put $D_A=L(A_1^*)-L(A_0^*)$. By (4) the contributions of the two $A$ terms to $K$ are $D_A,-D_A,D_A,-D_A$ in the four rows. For the last four terms of C14 (2) take the weighted sum $(-1,1,1,-1)$ of their $L$ values, negating the sum for the final two rows. The inversion constants disappear. With $L_\Sigma=L_0+L_1+L_2$, the first and third rows give $L_\Sigma-m_2$; the second gives $-L_\Sigma-m_2-m_1$ and the fourth gives $-L_\Sigma+m_0$. By (3) the sum of either negative-$u$ row and the positive row is $-a$, as required in (1).

## 4. Polynomial certificate at the true tie

The companion tie.py is an independent exact check of the final short rational expression in C14/check_tie.py. On $N^3+\zeta X^3+\zeta^2=0$, put
$$
 D=\frac{NX(1-\zeta^2)}{\zeta(X^3-\zeta^2)},\qquad
 Q=\frac{X^2-N}{X^2-\zeta N}\frac{N^2-\zeta X}{N^2-X}
     R(X)R(N/X)\frac{N-\zeta}{N-\zeta^2}.
$$
Then
$$
 Q(1-D)=-\frac{\zeta^2}{3}
  \left(\frac{\zeta X^2-\zeta^2XN+\zeta^2N^2-\zeta X-N+1}{N^2-X}\right)^3 .
$$
After clearing denominators, the two polynomials have identical nonzero normal forms with 57 terms, reducing by $N^3=-\zeta X^3-\zeta^2$ then $\zeta^2=-1-\zeta$. Thus $[Q]=-[3\zeta(1-D)]$ wherever all the displayed divisions are defined. This is a field identity on the indicated curve, independent of the derivation of the linking expression.
