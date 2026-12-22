# A split sextic supplying both tests with a common second input

Use C07/affine.md §1 and C08/donor6.md §1. This is a local result for $v_3(u)=2\bmod3$, $U=[-9]$, $w$ ramified at three, $\gamma=0$ locally. One split sextic completion supplies the two test directions of donor6.md (2), with all four scalar labels fixed and a single open set for the second input of a finite family. It needs a prescribed local class modulo $[3]$ and agreement modulo $\lambda^3$ with the **observed** baseline on the first elliptic curve. No prescription of that last digit is needed. These are local hypotheses on actual points. In particular this note does not by itself produce a global family with those properties.

## 1. The field and the branch

Write $[u]=[9\cdot4^e]$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$, $e=0,1,2$. Take
$$
 \kappa=2^e,\qquad \pi^3=3\kappa^2,\qquad
 F_0=\mathbf Q_3(\pi),\qquad E=F_0(\theta),\qquad
 \theta^2=-\pi,\quad j=\theta^3/\kappa,\quad \zeta=(-1+j)/2 .
$$
The working completion is $E$, so its quadratic algebra is split. Identify both coefficient characters with cube classes in $E$ using one component and $\zeta$. The involution $\theta\mapsto-\theta$ of $E/F_0$ still gives the decomposition $V^+\oplus V^-$ in donor6.md, with $V^+$ the $F_0$ sign classes. Write $U_n$ for the image of $1+\theta^n\mathcal O_E$ in cube classes. Depth refers to this filtration. Cubes contain the full principal unit group of depth ten by logarithm. Rational units have classes in $U_8$, since $4/(1+\pi)^3$ is at depth eight. Crucially
$$
                      [u]+U=0\quad\hbox{in }E,
               \qquad [u],U\in U_8 .                               \tag{1}
$$
Indeed $3=[4]^{-e}$ multiplicatively here, and $u(-9)$ has class $[3\cdot4^e]$.

For the trivial branch label $c=0$ denote by $L$ its scalar condition in either sign and by $P_{\rm br}$ its pure first branch condition. Then, writing $X(0),Y(0)$ for the sign and ordinary scalar groups over $F_0$,
$$
\begin{split}
 X(0)&=\operatorname{im}(1+\pi^2\mathcal O_{F_0}),\qquad
 Y(0)=\langle[\zeta],[\beta]\rangle,\qquad
 \beta=(1+3j)/(1-3j),\\
 L&=X(0)\oplus Y(0),\qquad P_{\rm br}=X(0)\oplus V^-,
                   \quad P_{\rm br}^{\perp}=Y(0).                  \tag{2}
\end{split}
$$
In particular $P_{\rm br}$ contains all of $U_4$ and lies in the units, $L$ has depth pivots $4,7,8,9$, and $P_{\rm br}$ has pivots $1,4,5,7,8,9$. The full local branch condition is $P_{\rm br}\times P_{\rm br}^\perp$ by the index reversal involution of donor6.md.

Here are checks of the slight change of field in (2). The scalar enumeration of donor6.md works unchanged since $3=\pi^3\bmod\pi^5$. For the isogeny computation of donor.md, write $g=\kappa^2=1\bmod3$. Translating $J'$ by $-1+\pi$ gives constant $15+3g+3\pi-3\pi^2$ with the same leading digit at valuation four as before. The other coefficients still have valuation three. On $J$, translating by $-1$ and dividing by $\pi$ gives coefficients $-\pi/g,-53\pi^2/g,503/g^2$. Translating by $1$ gives constant of valuation one, leading digit $-1$. Thus the types are still split $\mathrm{IV}^*$ and $\mathrm{II}$. After extension to $E$ the same further scale $\theta$ on $J'$ gives both types split $\mathrm{IV}$ as in donor.md. The multipliers are unchanged. This gives the same full ordinary and scalar sign pure first projections over $F_0$. The ordinary space $Y(0)$ follows also from duality with $X(0)$, because $[\zeta],[\beta]$ have depths seven and nine and are independent. Their pairings with $U_4$ vanish, as products of depths summing to more than nine. For the depth of $\zeta$ use the representative of §2. The depths and dimensions of the principal unit classes can be seen by cubing units. After the residue sign the possible nonzero depths are $1,2,4,5,7,8,9$. The depths three and six can be removed by cubes and cubing a unit of depth three already gives depth at least ten. Each listed depth contributes one dimension. Conjugation sends $\theta$ to $-\theta$, changing the sign of odd leading digits.

## 2. A first elliptic point with good precision

Represent $w$ by $D=\zeta^\sigma\beta^r$, $\sigma=\pm1$, $r=0,1,2$. For the two-component class of $D$ use $(D,D^{-1})$. Let $\epsilon=\pm1$ reduce to $\sigma\kappa$ in $\mathbf F_3$. The norm-one representative
$$
 D_0=D\left(\frac{1-\epsilon\theta}{1+\epsilon\theta}\right)^3
$$
has $v_\theta(D_0-1)=7$. To verify this, the degree-three terms of the two factors cancel modulo three, the possible degree-six term vanishes by norm one, and the term from $-3\epsilon\theta$ in the numerator and the corresponding denominator term give a nonzero digit at depth seven. The factor $\beta^r$ is $1\bmod\theta^9$. Equivalently use the 18 finite checks in shared6.py and shared6.txt. Put
$$
 a_{\rm ref}=(D_0+D_0^{-1})/2,\qquad h=(D_0-D_0^{-1})/(2j).
$$
Then $a_{\rm ref}=1+O(\theta^{14})$ and $v_\theta(h)=4$. The first norm has class $\mu_H=[-2h/3]$ of valuation $1\bmod3$, and the curve
$$
                       Y^2=X^3-3h^2
$$
has point $P_{\rm ref}=(1,a_{\rm ref})$ with boundary $-[D]$ by C07/affine.md §1. At every point of the same $[3]$-class we can normalize $D t^3=a+jh$ with $a=Y$, $X=N(t)$. The second component is $a-jh$. Cube rescalings of the original local first labels are understood in this normalization.

Let $P_*$ be any point congruent to $P_{\rm ref}$ modulo $[3]$ and let $P_i$ be any points congruent to $P_*$ modulo $\lambda^3$ on this same curve, where $\lambda$ is a CM prime above three. Write their $Y$ coordinates as $a_*,a_i$. The precision needed below is
$$
   a_*=1+O(\theta^{10}),\qquad
   a_i-a_*=O(\theta^{13}),\qquad N(t_i)/N(t_*)=1+O(\theta^7).        \tag{3}
$$

To prove this use $X=\theta^4 x,Y=\theta^6 y$ with $y^2=x^3+B$, $B=(jh/\theta^6)^2$ of valuation two. The subgroup of points reducing nonsingularly and the flex $T=(0,jh/\theta^6)$ generate the local points. Indeed a singular reduction point with $x\ne0$ has $y\equiv\pm jh/\theta^6\bmod\theta^2$. Subtract the flex of that sign. The slope has valuation $1-v_\theta(x)$. If it is a unit the resulting abscissa is a unit, and if negative the result reduces to the origin. Both flexes are in the kernel of $1-\zeta$.

For a smooth affine reduction point, $x,y$ are units and the doubling slope $3x^2/(2y)$ has valuation six. The abscissa difference in the next addition has valuation six and the ordinate difference is a unit. Thus the triple is formal of depth six. On a formal point of depth $m\ge1$ these same valuations are $6-m,6-2m,-3m$, respectively, so the triple has depth $m+6$. Also $1-\zeta$ takes a smooth affine reduction point to formal depth three, by the slope $-2y/((\zeta-1)x)$, and takes a formal point of depth $m$ to depth $m+3$. Consequently the images under $[3]$ and $\lambda^3$ lie in formal depths six and nine respectively.

The reference point is formal of depth two. In $z=-x/y$ a shift by a point of formal depth $n$ changes $z$ by $O(\theta^n)$, by the integral formal group law. At depth two the equation gives $x=z^{-2}(1+O(\theta^{14}))$, $y=-z^{-3}(1+O(\theta^{14}))$, since $Bz^6$ has valuation fourteen. For $n=6,9$ the relative change of $z^{-3}$ is of depth at least $n+4$ by expansion using $v_\theta(3)=6$. This proves (3).

## 3. One common second point and two tests

After observing $a_*$ choose
$$
 L_*=1+\theta,\qquad b=-a_* L_*^3,\qquad m_i=a_i+b .
$$
Then $b+jh$ has the class inverse to $D$ and $b-jh$ has the class of $D$. Indeed
$$
    \frac{-(b\pm jh)}{a_*\mp jh}=L_*^3+O(\theta^{10})
$$
since $L_*^3-1$ has valuation three and $jh$ has valuation seven. This realizes a common $v$ with $A'=\bar D v^3=b+jh$, $P(v)=h$. In the notation of C07, $c=\gamma=0$ and $M_i=[m_i]$. Now $m_i=m_*+O(\theta^{13})$, with $v_\theta(m_*)=3$. As $a_*$ is a cube, all labels are the same,
$$
  M=\left[1-\kappa^{-2}(\theta^4+\theta^5)\right],\qquad
                      M_0=T=M+U .                                 \tag{4}
$$
This follows by dividing $1-(1+\theta)^3$ by $-\theta^3$ and using (1).

Select a unit representative $C_0$ of $M_0$ congruent to $1-\theta^4-\theta^5\bmod\theta^6$ by taking $4/(1+\pi)^3$ for the basic rational unit. Write $A=W(M_0)=W(T)$ for the common scalar condition over $E$. Define
$$
 d=[C_0],\quad
 f=\left[\frac{-1+\sqrt{1-4C_0}}2\right],\quad
 t_0=[\zeta],\quad x=t_0-d .
$$
The discriminant has valuation four and square leading digit, giving $f$ of depth two. Its ratio has product label $C_0$, so $f\in A$, and $d\in A$ by torsion. The grade-five digit of $d$ excludes it from $L$. Indeed its conjugate quotient has a nonzero term in degree five and the anti-invariant part of $L$ starts in degree seven. Thus by (2)
$$
 d\in A\cap P_{\rm br}\setminus L,\quad f\in A\setminus P_{\rm br},
 \qquad x\in P_{\rm br},\quad x+d\in P_{\rm br}^\perp,\qquad
                 (x,f)=(t_0,f)\ne0.                               \tag{5}
$$
The last equality follows since $d,f$ lie in the same isotropic scalar group, $f$ is outside $P_{\rm br}$, and the unramified $[\beta]$ pairs trivially with every unit. Both $d,x$ pair trivially with $w$, and $f$ pairs trivially with $u,U$ by the depth inequalities. This gives exactly donor6.md (2). The local dimensions of the four scalar spaces are four and the pure first excess is two in either sign. In particular the scalar indices are all neutral here.

One may replace $f$ by $f+j'[\beta]$ to prescribe its pairing with $\mu_H$, since $\mu_H$ has valuation one modulo three. To see that this is allowed and that $M\in A$, note $A\subset U_2$. Indeed for $H(1+H)$ of label $M_0$, negative valuation of $H$ can be inverted, positive valuation is divisible by three, and a unit near $-1$ must have $1+H$ of valuation divisible by three. In the remaining case $H=1+s$ with $s$ of valuation one would give $2+3s+s^2$ of class depth two, inconsistent with $M_0$. Thus $A\subset U_2$. By self-duality $U_8\subset A$, as required.

## 4. Actual paired lower comparison

Use the two ratios before negating the second point. Their negatives have roots $q_{i,\pm}$ specified by
$$
 q_{i,\pm}^3=-\frac{b\pm jh}{a_i\mp jh},\qquad
                      q_{i,\pm}/L_*=1+O(\theta^4).
$$
These roots exist and are unique with this precision by the logarithm. Their difference is $O(\theta^4)$. Moreover both changes relative to the baseline have the form
$$
 q_{i,\pm}/q_{*,\pm}=1+r_\pm,\qquad
              v_\theta(r_\pm)\ge7,\quad v_\theta(r_+-r_-)\ge14.    \tag{6}
$$
The individual cubes are $(a_*\mp jh)/(a_i\mp jh)$ and their quotient is $1+O(\theta^{20})$ by (3). This proves (6).

By the inverse formula of C27/donor7.md §4 the paired lower term here is the class of
$$
                A(q_{i,+})/A(q_{i,-}),\qquad
                A(q)=\frac{q-\zeta}{\zeta q-1}.
$$
Both denominators $q-\zeta,\zeta q-1$ have valuation one. Thus this class lies in $U_5\subset P_{\rm br}$ by the difference formula
$$
 \frac{A((1+r)q)}{A(q)}-1=
             \frac{(\zeta^2-1)rq}{(\zeta(1+r)q-1)(q-\zeta)} .
$$
It is independent of $i$. Indeed the expressions on the right for the two changes from the baseline each have valuation at least eight. Changing $r$ between the two costs at least $14+3-2=15$ in the difference. Changing the initial $q$ by $O(\theta^4)$ costs a relative depth at least three in the fractional factor of $r$, so the difference still has depth at least eleven. This is a cube-class equality. The local branch class $(-w,0)$ has the zero lower entries of donor.md and the same pure opposite first change therefore suffices at every $i$. The omitted top class is zero.

For clarity on offsets, $q_{i,+}q_{i,-}$ is a cube root of $(N(v)/N(t_i))^3$ under the chosen local normalization. Relative to $N(v)/N(t_i)$ its root of unity is independent of $i$ by (3),(6). Before local normalization the product uses the additional factor $(\sqrt[3]{c_i})^2$. The change of its prescribed root relative to the local rescaling is exactly twice the transport offset of $c_i$. This controls the opposite change of the two first divisions after negating the second component. It is the ordinary reindexing in reverselower:obstruction and agrees with the transported change of $p$ there. The deck choice can change the two divisions by a common shift, whose contribution is a multiple of $M$. This is absorbed on the omitted axis since $M\in A$ by §3. The statement concerns coherent root transport, with the same fixed initial offset used throughout a comparison.

All of the conditions persist on a common open neighborhood of $v$ for the finite list of actual $t_i$. In particular there is no need to choose $v$ before the observed baseline. The existence of the global family with the local $\lambda^3$ comparison and the terminal rank selections are separate questions.
