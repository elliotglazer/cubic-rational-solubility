# A restriction on the scalar at the simple triadic pole

Use C16 `d15.md` (1) and C30 `d15local.md` coordinates. Suppose
$t=1/(3s),\ s\in\mathbf Z_3^\times,\ e=s\bmod3=\pm1$.

**Proposition.** Let M be a finite extension of $\mathbf Q_3$ of degree prime to three, with $v(3)=1$. An asymptotic direction of $X_t$ at an M-point defined over M requires the unramified quadratic field $F=\mathbf Q_3(i)\subset M$. In the coordinates of `d15local.md`, the scalar of the resulting line on the triple cover is necessarily nonrational modulo cubes. More precisely, take the scalar norm down to F, then divide that class by $[M:F]$ in the group $F^\times/F^{\times3}$ of exponent three. This gives one of
$$
                       W(1-3e z^3),\qquad
                       z^2-ez-1=0,\quad z\in\mathcal O_F .       \tag{1}
$$
Either value can be attained over F. In particular the scalar cannot be taken rational even after a prime-to-three extension. This rules out a rational scalar for the full marked lift at this place by `fano:point`. It is not a local obstruction on the original cubic, which has points already over $\mathbf Q_3$.

## Proof

Write $\Phi=G(A,U)-\Lambda G(B,V)+Wq^3$ for (1) of `d15local.md`. Direct expansion gives
$$
 3R\equiv1,\quad A\equiv2,\quad\Lambda B\equiv1,\quad
 9W\equiv-e\bmod3,\qquad l=\Lambda t^3\equiv4\bmod9.
$$
The pure valuations at a point are $3v(U),3+3v(V),3v(X)-1,3v(q)-2$. They lie in three disjoint classes modulo $3v(M^\times)$. Every mixed term strictly exceeds their minimum by the weighted test of `d15contact.md`, since its coefficient valuation exceeds the weighted pure bound. Thus $U,V$ are nonzero. Scale to
$$
               U=1,\quad V=t(1+\eta),\quad X=\xi,\quad q=\omega,
        \qquad v(\eta)>0,\quad v(\xi)>1/3,\quad v(\omega)>2/3 .
$$
Put $a=v(\eta),b=v(\xi),c=v(\omega)$. The four leading valuations are now $1,3a,3b-1,3c-2$. The discarded terms have valuations at least $1+a,2b,1+c,b+c$, respectively or larger. Each exceeds the minimum, using $2b>3b-1$ if $b<1$. The only possible tie for the minimum is $1=3c-2$, since the ramification index is prime to three. Thus
$$
                 a>1/3,\quad b>2/3,\quad \omega/3\equiv-e
                                    \pmod{\mathfrak m_M}.
$$

In a tangent direction choose $V'=0$ by subtracting the base point. Then the derivative equation solves for $U'$ as a linear combination of $X',q'$ with coefficients of valuation $>-1/3$. Indeed $\Phi_U/3=U^2-RX^2+q(2U-AX)$ is a unit and $v(\Phi_X/3),v(\Phi_q/3)>-1/3$. The Hessian restricted to this two-space has reduction
$$
                 \begin{pmatrix}-2&e\\ e&2\end{pmatrix}.
$$
For this calculation all terms with $U'$ disappear, since the corresponding entries of the Hessian have valuations at least $1,>2/3,1$ in the $U,X,q$ coordinates. The remaining three entries are
$$
  6R((A-\Lambda B)X-U+\Lambda V+(1-\Lambda)q),\quad
  3(-AU+\Lambda B V+2R(1-\Lambda)X),\quad 6Wq .
$$
The two isotropic directions are therefore defined exactly over a residue field containing $\mathbf F_9$, by simple-root lifting. Normalize $q'=1$ and reduce $X'$ to a root of $z^2-ez-1$.

Now $\Phi(U',0,X',1)=W+R(A-\Lambda B)(X')^3$ up to valuation $>-1$, since $v(U')>-1/3$. This is nonzero and after dividing by W it is $1-3e z^3$ up to valuation $>1$. For the normalized norm of the scalar this expansion suffices. Every unit $1+\varepsilon$, $v(\varepsilon)>1$, has norm in $1+9\mathcal O_F$ by the product expansion and discreteness over F. This is a cube over F. The two normalized norm classes in (1) are nonrational, since over F their reduction after dividing by W has first unit digit $-ez^3\notin\mathbf F_3$, and the cube of any unit of residue one lies in $1+9\mathcal O_F$. This proves the nonrationality claim. Over F itself both scalars occur by lifting the directions at any rational point from `d15local.md`.

Finally, if a rational scalar gave a full Kummer mark over M, then `fano:point` would supply a degree-twenty zero-cycle on the twisted Fano surface. At least one closed point has degree prime to three, hence yields a line over a further prime-to-three extension. A line of the branch surface would give a contained asymptotic direction, excluded by the nonzero cubic coefficient just computed. Otherwise projecting the line to the branch coordinates gives an asymptotic direction and the specified scalar modulo cubes, also impossible.
