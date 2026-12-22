# The ordinary cubic extension at three for the comparison with $E(M)$

Use the proposed second stage of [direct.md](direct.md) and [C27/freeM.md](../C27/freeM.md). Write $L_w/k$ for the cyclic cubic extension of $w$. We calculate the local sign groups for the elliptic label $M$ before and after this extension, including their module structure. Throughout $w$ comes from a ramified cubic character over $\mathbf Q_3$. Let $D/\mathbf Q_3$ be its ramified cyclic cubic field, $F=\mathbf Q_3$ or $F_0=\mathbf Q_3(\pi)$ with $\pi^3=3$, and $L=FD$. Use integral valuations in each field. Denote by $U_i(H)$ the image of $1+\mathfrak p_H^i$ in $H^\times/H^{\times3}$ for local $H$. The sign image $X_H(M)$ consists of classes from
$$
                 H_1(1+H_1)=M Z^3,\qquad [H_1],
$$
including the torsion label. This is the scalar formula of reversebridge:model, with the harmless minus sign absorbed in $Z$. For $\sigma$ generating $L/F$ write $y=\sigma-\sigma^2$, and
$$
            A_F=\operatorname{res}^{-1}(yX_L(M)).
$$
Let $j_i$ count the Jordan blocks of size $i$ of $\sigma$ on $X_L(M)$ over $\mathbf F_3$. In the last table row $\pm[4]$ denotes the two nonzero rational unit classes restricted to $F_0$.

| $F$ | $M$ | $\dim X_F$ | $X_L$ | $\dim X_L$ | $(j_1,j_2,j_3)$ | $A_F$ |
|---|---|---:|---|---:|---|---|
| rational | valuation $1\bmod3$ | 2 | $U_2(D)$ | 2 | $(2,0,0)$ | 0 |
| rational | valuation $2\bmod3$ | 1 | $U_1(D)$ | 3 | $(1,1,0)$ | $w^\perp$ |
| $F_0$ | $\pm[4]$ | 1 | $U_7(L)$ | 5 | $(0,1,1)$ | $U_2(F_0)$ |

The local proof does not use finiteness of a Tate–Shafarevich group. In residue characteristic three with residue field $\mathbf F_3$ and odd absolute ramification index $e$, the nonzero positive cube-class grades are the positive integers less than $3e/2$ prime to three, one dimension each. This follows from the first terms of $(1+z)^3$, removing successive cubic leading terms. Above the endpoint one can extract a cube by Hensel iteration or the convergent logarithm. All fields here have these hypotheses.

## 1. Uniformizers and restriction of the signs

Choose a uniformizer $\rho$ in $D$ with $3/\rho^3$ of residue one. Then
$$
                      3/\rho^3=1+\rho^2+O(\rho^3).                \tag{1}
$$
Indeed for its Eisenstein polynomial $X^3+aX^2+bX+c$, the valuation of the derivative at $\rho$ is twice $v_D(\rho-\sigma\rho)$. The latter is at least two since the tame quotient of order dividing two is trivial, and both nontrivial conjugates have the same valuation of the difference. The three derivative terms have distinct valuations modulo three, with the leading monomial's derivative of valuation five. Thus the valuation is four, $v_3(a)=1,\ v_3(b)\ge2$, and the two leading differences have opposite residues modulo $\rho^3$ after division by $\rho^2$. The derivative divided by $\rho^4$ has residue $-1$. Hence $2a/\rho^3\equiv-1\bmod\rho$, so $a/3\equiv1\bmod3$. Also $c/3\equiv-1\bmod3$. Substitution in the polynomial proves (1).

In $D$, $[3]$ consequently has grade two. The rational class $[4]$ has grade four, by removing $(1+\rho)^3$ from $1+3$ and using (1). These classes span $U_2(D)$.

For $F=F_0$ put $b=\pi/\rho-1$. In the valuation extending $v_D$ one has $v(b)=2/3$, by $(1+b)^3=3/\rho^3$ and (1). Thus $L$ is totally ramified of absolute degree nine and $\theta=\rho/b$ is a uniformizer. In its integral valuation,
$$
 b^3=\rho^2(1+O(\theta^3)),\qquad
 \theta^3=\rho(1+O(\theta^3)),\qquad
 \pi=\theta^3(1+\theta^2+O(\theta^3)),\qquad
 3=\theta^9(1+O(\theta^6)).                                         \tag{2}
$$
The first relation follows since $v_L(3b)=11$ and $v_L(\rho^2)=6$. The next relations follow by $\rho=b\theta$ and $\pi=(1+b)\rho$. Restriction to $L$ carries the four classes
$$
                  \pi,\quad 1+\pi,\quad1+\pi^2,\quad1+\pi^4
$$
to grades $2,5,8,13$, respectively. For the three units divide by $(1+\theta^i)^3$ for $i=1,2,4$; the first correction terms have competing grades $3i+2$ and $9+i$, with the earlier nonzero. In particular the rational unit $4$ has grade four over $F_0$ and grade thirteen over $L$. One useful refinement is
$$
     \frac{-2}{(1-\pi)^3(1+\theta^4)^3}
                    =1-3\theta^4+O(\theta^{14}).                  \tag{3}
$$
In fact $(-2)/(1-\pi)^3=1+\pi^4+O(\pi^5)$, and (2) gives $\pi^4=\theta^{12}+O(\theta^{14})$.

Finally $H^1(F,\mu_3)\to H^1(L,\mu_3)^{\langle\sigma\rangle}$ is an isomorphism by inflation–restriction, since $\mu_3(L)$ is trivial. The displayed restriction grades therefore determine the invariant dimensions as soon as the sign spaces below are known.

## 2. The rational rows

The dimensions over $\mathbf Q_3$ are those of [result.md](result.md) §4.1. They also follow directly. For a label of nonzero valuation modulo three the torsion line is present. In valuation one (after scaling), the small root of $x(1-x)=M$ gives a unit of grade one from $H_1=x-1$. In valuation two the positive-valuation case of $H_1$, after inversion if necessary, gives $[H_1]=[M]-[1+H_1]$ with $v(H_1)\ge2$, which supplies no extra unit. For $H_1$ a unit with $1+H_1$ nonunit, that translate has valuation at least two as well. Both cannot be units at a nonzero-valuation label.

Over $D$ write $M=1+s\rho^2+O(\rho^3)$ modulo cubes for $s=1,2$. This follows from (1) and the grade of $[4]$. All classes are units, since any positive or negative valuation of $H_1$ is a multiple of three. Torsion gives grade two and the small root of $x(1-x)=M\rho^3$ gives grade four, by comparing $1-x$ with $(1-\rho)^3$. Thus $U_2$ occurs. For grade one the only possibility is $H_1=1+l$ with $v_D(l)=1$. Indeed the other branches near $0,-1,\infty$ give only grades at least two by the equation. Comparing the terms of
$$
                   2+3l+l^2=MZ^3
$$
at grade two gives $(l/\rho)^2=-s$ in the residue field. For $s=1$ this is impossible. For $s=2$, take $Z=-1$; the discriminant $1-4M$ has valuation two with square leading unit, so such a root exists. This proves the two descriptions of $X_D$.

In the first case every element is invariant by §1. In the second case the invariant dimension is two, hence there is one block of size two and one of size one. The image of $y$ is therefore an invariant line. Its inverse image is contained in $w^\perp$: if a sign $a$ has restriction $(\sigma-1)z$ for a sign character $z$ over $L$, the cup with $w$ vanishes.

Indeed write $z=[Z]$ with $Z\in L^\times$, $a=[a_0]$. The character identity gives $a_0=(\sigma Z/Z) b_0^3$ for some $b_0\in L^\times$. Taking field norms gives $a_0^3=(N b_0)^3$. Since $F$ has no nontrivial cube roots of unity, $a_0=N b_0$. This proves the claimed inclusion directly, and equality follows by dimension. Here $y$ and $\sigma-1$ have identical images.

## 3. The $F_0$ row

Over $F_0$, both labels $M=\pm[4]$ have grade four. The scalar group is $U_4(F_0)$. To verify this directly take a representative $M\equiv1\bmod\pi^4$. For $H_1$ near zero, infinity or $-1$, remove the leading cubic term using the equation. For example $1-x$ for the small root $x(1-x)=MZ^3$, $v(Z)\ge1$, differs from a cube by depth at least four, by the cube comparison below. For $H_1=1+l$, the equation $2+3l+l^2=MZ^3$ rules out $v(l)=1$; at $v(l)=2$ compare to $Z_0^3$ for $Z_0=-1+\pi$, which is $2+3\pi-3\pi^2$. For $M=[4]$ use representative $4/(1+\pi)^3=1-\pi^4+O(\pi^5)$, and for $M=-[4]$ its inverse. Thus $MZ_0^3-2$ has grade-four coefficient $1+2(-1)$ or $1+2(1)$, namely $-1$ or $0$ modulo three. Neither allows the nonzero square required. Higher grades give classes in $U_4$. Torsion supplies that line.

In $L$ the two labels have grade thirteen. We show directly that $X_L=U_7$. Write $p=\theta$ and choose a representative $M=1+O(p^{13})$. Near $-1$ take $H_1=x-1$, $x(1-x)=MZ^3$ with $v(Z)=h>0$; near zero and infinity use the same small root and the torsion label, and inversion. The integral power series $G(T)=1-x(T)$, $x(T)(1-x(T))=T$, satisfies $G(Z)^3\equiv G(Z^3)\bmod3$ coefficientwise. Its first linear coefficient is $-1$. Consequently $G(MZ^3)/G(Z)^3-1$ has leading term $3Z$ when $h=1,2,4$, and depth at least ten for all $h\ge1$. This supplies grades $10,11,13$.

For $H_1=1+l$, use an initial unit $Z_0$ with $MZ_0^3=2(1+\epsilon)$ where $\epsilon=0$ for the label $-[4]$ and $\epsilon=-3p^4+O(p^{14})$ for $[4]$. These follow from $M=1/4,Z_0=2$ in the first case and (3) with $M=4$ in the second, adjusting for any change of representative. Put $Z=Z_0(1+z)$. Then
$$
        l^2+3l=2((1+\epsilon)(1+z)^3-1).                          \tag{4}
$$
The residue of $z$ is zero. If $v(l)<7$ the right side at its first nonzero term through grade twelve must start with $2z^3$. Thus $v(l)=3,6$ and $v(z)=2,4$ respectively. At grade six one can remove the leading term of $l$ in $1+l$ by a cube. If $v(l)=3$, then $l^2=2z^3+O(p^{11})$. Since 2 is a cube up to depth thirteen, $l$ differs from a cube by depth at least eight: after dividing by $p^3$ the square of the resulting unit is a cube modulo $p^5$, so that unit is a cube modulo $p^5$. Consequently $1+l$ is a cube modulo $p^8$. This proves the upper inclusion $X_L\subseteq U_7$.

To attain grades eight and seven use $z=-p^2$ and $z=-p^4$ respectively. Completing the square in (4) yields
$$
              (l+3/2)^2=2((1+\epsilon)(1+z)^3-1)+9/4.
$$
At $z=-p^2$ the leading term is $-2p^6$ and the first correction is $-6p^2$ of grade eleven. Square roots exist by the leading residue. The correction to $\sqrt{-2}\,p^3$ in the square root has grade eight with nonzero leading digit. The leading term $\sqrt{-2}\,p^3$ can be removed in $1+l$ by a cube through grade eight since $\sqrt{-2}\equiv1\bmod p^9$ with the positive residue. At $z=-p^4$ the leading term is $-2p^{12}$; the next is $-6p^4+2\epsilon$ modulo $p^{14}$, nonzero for both labels. The resulting correction has grade seven, and the initial grade six is removable. This supplies the two missing graded dimensions and proves $X_L=U_7(L)$.

By (2) its invariant subspace is precisely the restriction of $U_2(F_0)$, of dimension two. The total dimension five forces the two Jordan sizes $3,2$; in particular every invariant is in the image of $y$. This proves the last row and the assertion about $A_F$.

## 4. Scope

These local calculations apply independently at any number of repeated rational and pure cubic places of the indicated types. For the schedule with $f$ of each, $M$ of valuation two once and valuation one at the other rational copies, the three-adic contributions to the scalar sign-minus-ordinary indices are $f-1$ over $k$ and $f+1$ over $L_w$, before adding the common global constant $-1$ and the non-three inert changes. This follows by subtracting half the total three-adic degree. The computation of invariants or Euler indices alone gives no assertion about growth of the Mordell–Weil rank. In particular a lower bound on the primary pairing rank by a difference of opposite kernel dimensions would be invalid without further information on the lengths of the finite module strings.
