# A local obstruction for the full 3-torsion Brauer group

This extends the symbol tests in label-units.md and new-symbols.md. It applies even to sums with arbitrary additional divisors, provided all their residues off the original boundary cancel.

## 1. Statement

Let $K=\mathbf Q_3(\zeta)$, $\delta=\zeta-\zeta^2$, with $v(\delta)=1$. Write $U=u^3,\ S=s^3$ and let $X$ be the affine surface over $K$
$$
                w^3=\frac{(U-S)(US-1)}{U(1+S)^2}
$$
with $us(U^2-1)(S^2-1)(U-S)(US-1)$ inverted. Put
$$
 s=1+\delta^{16},\qquad u=\frac{1+\epsilon\delta^7}{1-\epsilon\delta^7},
           \quad \epsilon=\pm1,
$$
and take the rational 3-adic cube root $w$ of the displayed expression. Denote the points by $P_\epsilon$.

**Theorem.** For every $\mathcal A\in\operatorname{Br}(X)[3]$,
$$
                        \mathcal A(P_+)=\mathcal A(P_-).        \tag{1}
$$
On the other hand the normalized local target of C14/linking.md §7 is $\epsilon$ on these points, by wild-linking.md §4. Thus *no* such Brauer class gives the required local function on the whole stated local domain. This does not show that the two points extend to global label data, nor rule out global reciprocity involving other local restrictions, a different cover, extra ramification or higher order classes.

Use the symbol convention $\{a,b\}=[a]\cup[b]$ with $\zeta$ used to identify coefficients. For residue bookkeeping take the tame map with $\partial\{\pi,c\}=[c]$ for a parameter $\pi$ and a unit $c$, reversing all residue signs if necessary. We use [Colliot-Thélène–Skorobogatov, *The Brauer–Grothendieck group*, §1.5 and Theorems 3.7.1–3.7.2](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf) for Faddeev and purity. All applications of purity below are over rings where 3 is invertible.

## 2. Separating the two rational axes

Make the change
$$
 r=\frac{U-S}{(1+S)uw},\quad t=\frac{US-1}{(1+S)uw}.
$$
Then
$$
        uw=rt,\qquad U=1+rt(r+t),\qquad S=\frac{1+rt^2}{1+r^2t}.
                                                               \tag{2}
$$
These identities are inverse formulas on the open surface. Over $K$, adjoining $u,s$ by (2) gives a smooth étale cover of the $r,t$ plane where the two radicands are defined and invertible. Further invert $U+1,S+1$. The old boundary in this chart consists exactly of the four lines
$$
                           r,t,r+t,r-t=0
$$
and their inverse images. Above either axis the component $u=s=1$, away from the origin, is an entire copy of $\mathbf G_m$, meeting none of the other components. We use these components.

Consequently the residue of $\mathcal A$ on $r=0$ is represented by $c t^b$, for $c\in K^\times$ and some integer $b$. Indeed by purity the residue is in $H^1(\mathbf G_m,\mathbf Z/3)$, which has this description by Kummer theory. After subtracting $\{r,c t^b\}$, the class extends over that whole punctured axis, possibly after deleting the other boundary components. Its restriction to the axis is a sum of a constant Brauer class and $\{t,d\}$ with $d\in K^\times$, by the Faddeev sequence. Thus the restriction is **constant at all cube values of $t$**. The analogous assertions hold with $r,t$ interchanged.

## 3. A smooth integral model and removal of the residues

Pass to an unramified extension $L/K$ of sufficiently large degree prime to 3, as specified below. Restriction on $\operatorname{Br}(K)[3]$ is injective by corestriction. Take
$$
 r=\delta R,\quad t=\delta T,\quad u=1+\delta x,\quad s=1+\delta y.
$$
The resulting smooth model near the origin over $\mathcal O_L$ is
$$
 x^3-\delta x^2-x=RT(R+T),\qquad
 y^3-\delta y^2-y=\frac{RT(T-R)}{1+\delta^3R^2T}.
$$
Indeed the two partial derivatives in $x,y$ are units at the origin. Write $B$ for the henselization of the local ring of the whole model at that closed point. It is étale locally parametrized by $R,T$. Its completion is $\mathcal O_L[[R,T]]$. The rings $B$ and its quotients by $R,T,R\pm T$ separately are regular local rings, hence factorial. On $B[1/\delta]$ the only removed divisors are the four lines of §2. On the two axes this model selects exactly $u=s=1$, because $x,y$ reduce to zero and the other roots are units.

On either line $r\pm t=0$ away from the origin, purity now gives a residue represented by
$$
                              r^{b_\pm}\delta^{a_\pm}h_\pm ,
                   \qquad h_\pm\in B^\times .
$$
In fact the punctured ring is $(B/(R\pm T))[1/(\delta R)]$, a localization of a factorial local ring. Its Picard group is zero and every unit has the stated form, lifting the remaining unit through the local quotient. Subtract both
$$
           D_\pm=\{r\pm t,r^{b_\pm}\delta^{a_\pm}h_\pm\}.       \tag{3}
$$
This removes the two residues, without changing the $t=0$ residue. At $r=0$ it only changes the old residue by a power of $t$, since $-1$ is a cube. Remove the new $r=0$ residue by $\{r,c' t^e\}$ for a constant $c'$ and integer $e$. The class then extends across everything except the divisor $t=0$. Its residue there is of the form $d' r^f$, but now extends across $r=0$ by purity, so $3\mid f$. Remove it by $\{t,d'\}$. Thus
$$
       \mathcal A=\mathcal B+D_++D_-+\{r,c't^e\}+\{t,d'\},
       \qquad \mathcal B\in\operatorname{Br}(B[1/\delta])[3].  \tag{4}
$$

For this $\mathcal B$, restriction to either punctured axis still has constant evaluation at cube arguments in the henselian neighbourhood. On $t=0$, the new terms in (3) have first slot $r$, and subtracting the original $t$-residue symbol from (4) leaves only a constant times $r$ symbol from the last two terms. On $r=0$, use the identity
$$
            \{r\pm t,r\}=\{\pm t,r\}+\{1\pm r/t,\mp t\}.
$$
It follows from Steinberg and the last symbol specializes to zero. Thus the $r$-residue part cancels as before and the other new symbols have first slot $\pm t$, or are symbols in $t$ and constants. This proves the assertion by §2.

## 4. A mixed difference vanishes

For $a,b\in\delta^2\mathcal O_L$, denote by $\mathcal B(a,b)$ evaluation at $R=a,T=b$, with the unique branch in the henselization. Then
$$
      \mathcal B(a,b)-\mathcal B(a,0)-\mathcal B(0,b)+\mathcal B(0,0)=0.   \tag{5}
$$
For this use [Lüders–Morrow, *Milnor K-theory of p-adic rings*, Theorem 1.3](https://arxiv.org/pdf/2101.01092). The ring $B$ is local, $3$-henselian and ind-smooth over the complete mixed-characteristic DVR $\mathcal O_L$. Take the degree of $L/K$ large enough for the residue field bound $M_2$ there, which is independent of $B$. By Kummer theory every such Brauer class lifts to $H^2(B[1/\delta],\mu_3^{\otimes2})$. The theorem expresses it as a sum of symbols of units of $B[1/\delta]$, hence of units of $B$ and powers of $\delta$.

For any such unit after removing its power of $\delta$, expand in the completion. Its value at $(a,b)$ divided by its value at $(0,0)$ is the product of the corresponding ratios on the two axes up to $1+\delta^4\mathcal O_L$, a group of cubes by logarithms. Each single-axis ratio lies in $1+\delta^2\mathcal O_L$. The cup of two such ratios is zero. For instance the Steinberg identity with $x(1+y)/(1+x)$ for $x,y\in\delta^2\mathcal O_L$ gives
$$
 \left\{\frac{x(1+y)}{1+x},\,\frac{1-xy}{1+x}\right\}=0,
$$
where $1-xy$ is a cube. Using $\{-x,1+x\}=0$ proves $\{1+y,1+x\}=0$, with $x=0$ immediate. Bilinearity now gives (5) term by term.

## 5. Evaluation

For the points in §1, the estimates of new-symbols.md §3 give
$$
     w=\delta^6(1+O_5),\qquad r,t=-\epsilon\delta^3(1+O_5),
       \qquad t-r=\frac{(S-1)(1+r^2t)}{rt}.
$$
In particular $R,T$ have depth two, $r,t,t-r$ are cubes since $S-1=-\delta^{18}(1+O_5)$, and $r+t$ has the class of $2$. Thus the last two terms of (4) are zero and $D_-$ is zero. The difference of $D_+$ at the two points is a symbol in $2$ and a ratio of values of $h_+$ that is $1\bmod\delta^2$. It vanishes by the same Steinberg argument since $-2\equiv1\bmod\delta^2$. Finally (5) and the constant axis evaluations in §3 imply equality for $\mathcal B$. Injectivity back to $K$ proves (1).
