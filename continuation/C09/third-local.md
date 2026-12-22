# A third projection excludes the two rational residue digits

Use the hypotheses and notation of [local rigidity](local-rigidity.md). Thus $L/\mathbf Q_3$ contains $\zeta$, $3\nmid[L:\mathbf Q_3]$, $w(3)=1$, $n=v_3(a)\ge6$ is divisible by three and $D$ represents a noncube unit class. We use [the far comparison](../C16/far-universal.md) over extensions of $L$. No rank or finiteness assumption is used.

**Theorem.** For a genuine line mark the scalar has a representative $T=1+3t_0$ with $\overline t_0^2=-1$ in the residue field. In particular the residue degree is even. This holds with arbitrary ramification of index prime to three. When $L=L_0(\zeta)$ for an odd-degree extension $L_0/\mathbf Q_3$ of degree prime to three, no scalar works, even over $L$ itself.

Consequently any global working field of degree prime to three that supplies a genuine mark must have even residue degree at every place above three of local degree prime to three. In particular if the global degree is odd, some place of odd local degree must have local degree divisible by three. The cubic and two quadratic completions in A7 have exactly the indicated form.

We prove the theorem by contradiction, assuming a genuine mark and a rational leading digit. The lower comparison in the earlier note has already reduced the leading digit to $1,-1,i,-i$ and excluded $T$ in the span of $D$.

## Detecting a valuation after cubic restriction

Put $\delta^3=4$, $M=L(\delta)$, $W=\delta-1$. Let $\gamma$ send $\delta$ to $\zeta\delta$. The two characters of $D$ and $4$ agree up to sign, and $w(W)=1/3$. For a local field $P$ let $U_{>c}(P)$ denote the units differing from one to depth strictly greater than $c$. We will distinguish classes modulo cubes and $U_{>1/3}(M)$.

Three observations explain this choice.

* For any $X\in M^\times$ there are $l\in L^\times$ and $j\in\{0,1,2\}$ such that
$$
             X^3=l(1-jW+\text{terms of order greater than }1/3).
$$
Indeed write $X$ as a base scalar times $W^j$ times a unit, and use $W^3=3(1-W-W^2)$. The expansion of a cubed unit from the local rigidity note has coefficients of strictly positive order on $W,W^2$ and constant coefficient a unit. This proves the observation.

* Every unit from $L$ dies in $M^\times/(M^{\times3}U_{>1/3}(M))$. Remove its residue by a Teichmüller cube. For any remaining leading term of positive order at most $1/3$ the order is in the base group, hence is strictly less than $1/3$. Choose an $M$-element $X$ whose cube has the required leading term. This is possible since $M/L$ is totally ramified of degree three. By the preceding observation the cube is a base element up to absolute error of order $>1/3$. Dividing by $(1+X)^3$ now cancels the term while keeping a base unit up to such error. Iteration proves the assertion. In contrast $1+cW$ for $c\in\mathcal O_L^\times$ survives in this quotient, since the integral order of $W$ in $M$ is $e_L$, prime to three. The cube of a principal unit cannot have this first order. In particular the image of $3$ here is $1+W$, and that of a base element of order $m$ is $(1+W)^j$ where $j\equiv m$ in $\mathbf Z_{(3)}/3$.

* For any $V$ with $w(V-1)\ge1$ and any finite extension $P/L$, all first readings on $E(V)$ are represented by $U_{>1/3}(P)$. In fact they have depth at least $1/2$. Write $Y(Y+V)=X^3$. For integral $Y$ with $2Y+V$ a unit, solve $R(R+1)=X$ by Hensel using the cube root of the residue of $Y$. Thus $Y\equiv R^3$ modulo terms of order at least one. If $Y$ is a nonunit use $Y+V$ and the product. For negative order use $Y^{-1}(1+V/Y)=(X/Y)^3$, and the same simple-root argument gives $1+V/Y$ a cube to this precision. If $Z=2Y+V$ has positive order then $Z^2\equiv(1+X)^3$ modulo terms of order at least one. For $w(Z)\ge1/2$ use $Y=(Z-V)/2$. Otherwise $1+X$ is a square since its cube agrees to leading order with a square. Choose a square root $R$ with $w(Z-R^3)\ge1-w(Z)>1/2$. Then $Y$ agrees with $(1-R)^3$ to depth at least $1/2$. The torsion readings follow from $V$ directly.

## The required equality through three layers

In the common product neighbor of V2 the $t$ and $\beta_1$ coordinates of $f$ sum to zero on $h,b^*,y,z$, and their sum on $b$ is $\lambda^2$. For a three-layer lift of $\eta$ this sum is therefore $\lambda^2d$ modulo $\lambda^3$. The $\beta_1$ coordinate itself is $-B^\dagger$. Thus on restriction to $M$ the third $t$ coordinate and the third coordinate of $B^\dagger$ agree, as do the second ones. Both uppers vanish there. We can negate both elliptic and surface projections together to normalize the prescribed first coordinate over $L$ to the reading $4$.

Choose the actual point $P$ on $E(T)$ corresponding to $B^\dagger$ and the actual point $P'$ on $E(1/T)$ of the second-layer comparison of local rigidity. Write $Q,Q'$ for divisions over $M$ with the following orientation convention. Use the standard deck on both to define $Q,Q'$ as first divisions, with $P,P'$ having the same standard upper. For the reversed deck on the second factor use the point $-P'$, so that its first division for the reversed deck is still $Q'$. We use the same first-kernel generator in both deck conventions. This negation and the reversal preserve the upper and negate the usual lower. In particular the two upper classes after shortening over $M$ agree when the second is taken in the reversed convention. To obtain literal agreement, choose the division $Q$ prescribed by the original projected cochain and adjust $Q'$ by first torsion to remove a possible multiple of $\tau$. The ambiguity of a multiple of $d$ has disappeared on $M$.

Denote this common shortened upper by $s$. The second entries on $Q$ for the standard deck and on $Q'$ for the reversed deck must differ by a character represented in $U_{>1/3}(M)$. Indeed the shortened surface class has upper $(s,s_e)$ and its second $t$ entry equals that on $Q$ by the preceding three-layer equality. The universal far comparison gives an actual lift on the reversed elliptic with the same upper $s$ and lower discrepancy in $\langle s,s_e,\tau\rangle$. Any difference from the lift on $Q'$ belongs to the first group of $E(1/T)$, by shortening with zero upper. All these classes are deep by the preceding observations, since $s$ is an elliptic first class and $s_e\in K_M(TD)$ by A7.1. Equivalently the sum of the two standard lowers on $Q,-Q'$ is deep. A change of the lift of the first-kernel generator adds only a multiple of $s$.

## The two ordered cubics

Use the ordered elements $q,q'$ of the local rigidity note, with the abscissae of $Q,Q'$ equal to $-T/q,-1/(Tq')$. The first choice of division on the second factor has been made as above, so the product of the two first ordered ratios is a cube over $M$. Thus for some $\chi\in M^\times$ and scalar $c_*\in L^\times$ we have
$$
                    qq'=c_*\chi^3,\qquad c_*N_{M/L}\chi\in\mu_3 .
$$
The normalization in that note with $\delta^3=4$ gives $q\sim_L\delta(1+yW)$ and $q'\sim_L\delta(1+y'W)$, where $\sim_L$ here means up to a factor in $L^\times$ and $y,y'$ are integral. Write $\chi$ up to base scalar as $W^j\chi_0$ with $\chi_0$ a unit, $j=0,1,2$. The case $j=1$ forces the nonrational digits. For $j=0$ the residues of $y,y'$ are $0,1$, and for $j=2$ they are $0,-1$. This follows either from the residue equations there, or by multiplying $(1-W-W^2)^j$ by $(1+W)^{-2}=1+W$ in the residue ring with $W^3=0$. Interchange the two ordered elements if necessary so that $w(y)>0$. Such interchange amounts to swapping the two elliptics and negating both $Q,-Q'$ in the sum of standard lowers, so its required depth is unchanged.

Put $q_1=\gamma q,q_2=\gamma^2q$ and similarly for $q'$. Write
$$
                h=\zeta-1,\qquad u^3=q_1/q_2,\quad v=u-1 .
$$
The character $s$ is that of $q_1/q_2$ up to a common orientation. We have
$$
 w(v)=1/6,\qquad V=v^3/h\equiv V_0\pmod{w>1/3}
             \quad\text{for a unit }V_0\in L,\qquad \overline V_0=-1.
$$
In fact
$$
       \frac{q_1/q_2-1}{h}
         =2+h-\frac{y\delta}{1+y(\zeta^2\delta-1)} .
$$
This differs from $2-y$ by a term of order $>1/3$. Taking the cube root gives the stated order of $v$, and the correction $3uv/h$ has order $2/3$. In particular $u\notin M$, since otherwise the image of $h$ in the quotient of the first section would vanish, whereas $w(h)=1/2$ is nonzero modulo three. Write $P_*=M(u)$.

The ordered cubic on the point $Q$ has roots $r$ satisfying
$$
                         r^3-3(T/q)r-T=0 .
$$
Choose $a_1=-q_2 u^2,\ a_2=-q_2u$. Then $a_1a_2=T/q$, $a_1^3+a_2^3=T$, so $r=a_1+a_2$ works. For the point $-Q'$ choose
$$
 A=\epsilon_0\gamma\chi/\chi,\quad
 B=\epsilon_0\gamma^2\chi/\chi,\quad
       \epsilon_0^2=c_*N_{M/L}\chi,\quad\epsilon_0\in\mu_3,
 \qquad r'=A/a_1+B/a_2 .
$$
Then $AB=(qq')^{-1}$, so $r'$ solves the analogous cubic of parameter $1/T$ and abscissa $-1/(Tq')$. Indeed $(A/a_1)^3=-q_1'^2q_2'$ and $(B/a_2)^3=-q_2'^2q_1'$. Hence the product of the next ordered roots is
$$
                         R=rr'=(1+u)(B+A/u).
$$
Its norm to $M$ equals one. For either generator $\sigma$ of $P_*/M$, the sum of the two standard lowers on $Q,-Q'$ restricts over $P_*$ to the class of $\sigma R/\sigma^2R$ up to a common sign. The two standard uppers are identical, so the orientation is common. Changing the chosen ordered roots amounts to adding first torsion in the divisions and changes the class by a multiple of $\tau$, already deep.

Set $z=1+R+R\sigma R$, choosing $\sigma$ below to ensure $z\ne0$. Since $R=z/\sigma z$, the last ratio equals $N_{P_*/M}z/(\sigma^2z)^3$. Therefore the required depth forces $N_{P_*/M}z$ to vanish in $M^\times/(M^{\times3}U_{>1/3}(M))$. Indeed the kernel on restricting to $P_*$ is generated by $s$, already deep.

## Computing the norm to the critical depth

All reductions to depth $1/3$ in what follows take place in the valuation ring of $P_*$ modulo terms of order strictly greater than $1/3$. We record a useful elementary rule. If $X\in M$, $a\in\mathbf Z$, $w(Xv^a)>0$, then $(Xv^a)^3$ agrees to this precision with an element of $L$ of positive order. This follows from the first observation, since the possible linear term in $W$ is multiplied by a factor of positive order, and $v^3=hV$ agrees relatively with a base element to depth $>1/3$. The same rule applies to sums and products of such small monomials after cubing, since the mixed terms have coefficients divisible by three. It applies to convergent expansions by truncation.

Put $\beta=h/(Wv)$, a unit, so that
$$
             \beta^3=\frac{-\zeta}{(1-W-W^2)V}
                        \equiv B_0(1+W),\qquad
                        B_0\in L,\quad\overline B_0=1 .
$$
Thus $\bar\beta=1$. We will use
$$
 \begin{split}
   (R-1)/v^2 &= (1-j\beta)^2+\text{small terms},\\
   (\sigma R-R)/(hv)&=\varepsilon\,2(1-j\beta)+\text{small terms},
               \qquad \sigma u=\zeta^\varepsilon u,\quad\varepsilon=\pm1 .
 \end{split}
$$
Here every small term is a sum of positive-order monomials of the preceding rule, allowing also multiplication by $\beta$ and its powers. Their cubes therefore agree with base terms of positive order to the required precision.

For verification write $\chi=W^j\chi_0$ up to a base factor, and normalize the unit as $\chi_0=1+bW+cW^2$ with $w(b)>-1/3$, $w(c)>-2/3$. Each of $\gamma^k\chi_0/\chi_0-1$ for $k=1,2$ has order $>1/6$. Their sum has order $>1/3$ by the trace, since $\operatorname{Tr}\chi_0=3(1-b+c)$. The other factors in $A,B$ are $(1+h\delta/W)^j$ and $(1+(\zeta^2-1)\delta/W)^j$, apart from the common $\epsilon_0$ of depth at least $1/2$ relative to one. Consequently
$$
 \begin{split}
 (A-1)/v&=j\beta+\text{small terms},\qquad
 (B-1)/v=-j\beta+\text{small terms},\\
 (A+B-2)/v^2&=j(j-1)\beta^2+\text{small terms}.
 \end{split}
$$
Use $R-1=3+2(A+B-2)+(B-A)v+Av^2/(1+v)$. For $j=0,2$ the coefficient $2j(j-1)$ equals $j^2$, giving the first formula. The second follows from $(\sigma R-R)/h=((\zeta^\varepsilon-1)/h)(Bu-\zeta^{-\varepsilon}A/u)$.

Now
$$
       z=(R-1)^2+3R+R(\sigma R-R),\qquad
       \frac{z}{hv}=V(1-j\beta)^4+\varepsilon\,2(1-j\beta)
                                 +\text{small terms}.
$$
Choose $\varepsilon=1$ for $j=0$ and $\varepsilon=-1$ for $j=2$. The displayed quotient is a unit in both cases, using $\bar V=-1,\ \bar\beta=1$. In particular $w(z)=2/3$. In this computation $V$ itself can be replaced by $V_0$ with an error of order $>1/3$.

Since $w(R-1)=1/3$ and $w(\sigma R-R)\ge2/3$, we have
$N_{P_*/M}z/z^3=1/(R^2\sigma R)\equiv1$. Cubing the last formula yields
$$
 \frac{N_{P_*/M}z}{h^4}
   \equiv V^4(1-j\beta^3)^4+\varepsilon\,2V(1-j\beta^3)
                       +\text{a base term of positive order}.
$$
The base terms and any positive-order perturbations of $V_0,B_0$ do not affect the coefficient of $W$ in this expression, since multiplication by $W$ raises their order strictly above $1/3$. For $j=0$ the expression is a unit from $L$ to this precision. For $j=2$ its constant residue and its linear coefficient on $W$ are given by
$$
                (1+X)^4-(1+X)=(1+X)X^3,\qquad X=1+W .
$$
This is $2+W$ at the indicated precision, hence a base unit times $1-W$. The prefactor $h^4$ in both cases contributes the class of $1+2W$, since $w(h^4)=2$. Thus the norm class is $1+2W$ for $j=0$ and $1+W$ for $j=2$. Neither is zero. This contradicts the required depth and proves the theorem.
