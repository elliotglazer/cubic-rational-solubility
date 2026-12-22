# C06 AK. The split sextic excluding the unshifted sign and ordinary classes

Use $u=U=[-9]$, with $w$ ramified at three. This calculation supplements [X](wild.md) and uses the branch identifications of [C27/local-branches.md](../C27/local-branches.md) and [C08/acgraph.md](../C08/acgraph.md). Denote the present local profile by $Y$.

## 1. Field and assertion

Work at a split completion
$$
 F=\mathbf Q_3(\theta),\quad \theta^6=-3(1+\theta^2),\quad
 j=-\theta^3/\sqrt{1+\theta^2},\quad
 \zeta=(-1+j)/2,\quad \beta=(1+3j)/(1-3j).
$$
The square root reduces to one. This is a totally ramified sextic containing $\mu_3$. Identify both coefficient systems with $H=F^\times/F^{\times3}$ in the chosen component. By choosing the component we may take $w=[\zeta]+r[\beta]$, $r=0,1,2$. Indeed these are the two rational ordinary directions on $\mathbf Q_3(\zeta)$ and changing the identification negates the Kummer image of the ordinary character. Write $L=U_5(F)$ for the unit classes of depth at least five. Put
$$
 C=(1+\theta^5)(1+\theta^7)(1+\theta^8)^2,\qquad
 c=[C],\quad M=-U,\quad M_0=0,\quad T=U .
$$
There is a choice $\gamma=c+\tau[\beta]$ with $\tau\in\mathbf F_3^\times$ such that
$$
\begin{gathered}
 W(c)=W(-c)=P=I=W(0)=L,\qquad U\notin L,\qquad (-w,-\gamma)\in W_B,\\
 c,\gamma\in W(T),\qquad \gamma\in W(M_0),\qquad
              \gamma\pm c\in W(M\pm w),\\
                 c\notin W(M),\qquad \gamma\notin W(M).
\end{gathered}
$$
Here $P$ is the pure first branch condition and $I$ its second projection, equal to $P^\perp$ by local duality. Furthermore, on putting $A=W(M_0)+W(M+w)+W(M-w)$,
$$
                    A^\perp=\langle[\beta]\rangle,\qquad
                    A+\operatorname{pr}_1 W_B=H .                 \tag{AK1}
$$
Thus the local branch lift can be chosen to permit the simultaneous lower equality on the axes, and its first lower entry may then vary by its allowed differences in $A$. This is a local statement. Its use in the global construction is in [AJ](dependent.md).

## 2. Scalar checks

Use the ordered basis of $H$ consisting of $\theta$ followed by $1+\theta^i$ for $i=1,2,4,5,7,8,9$. The graded unit description follows by expanding cubes with $3=-\theta^6+\theta^8\bmod\theta^{10}$. Grades three and six are removable, and the leading cube at nine is $x^3-x$ on the residue field, hence zero. All units of depth at least ten are cubes by the logarithm. In digit strings in this basis the classes are
$$
         [\zeta]=00001100,\quad [\beta]=00000002,\quad
         U=00100000,\quad c=00001120 .
$$
Indeed $U=[j]=[(1+\theta^2)^{-1/2}]$. The following table lists spanning bases for the scalar conditions, with the final digit of a string read modulo three.

| label | basis |
|---|---|
| $0,c,-c$ | 00000001, 00000010, 00000100, 00001000 |
| $T=U$ | 00000001, 00000010, 00001100, 00100000 |
| $M=-U$ | 00000001, 00001100, 00100000, 01020020 |
| $M+w$ | 00000001, 00001120, 00100020, $0100011(2r)$ |
| $M-w$ | 00000001, 00001110, 00100020, $0101011(2r)$ |

For the finite test see [equal6.py](equal6.py) and [equal6.txt](equal6.txt). It enumerates the complete ring of unit residues through grade nine. Cubes are determined by the initial sign and three digits, and multiplying these cubes by powers of the seven unit generators enumerates all $2\cdot3^9$ units without repetitions among the resulting cosets. For each scalar label $b$ one includes the torsion line, then tests $D=\theta^n d$ for every unit residue $d$ and $0\le n\le9$ with $1+D$ a unit. The criterion $[D]+[1+D]=b$ supplies the two ratios $[D],[1+D]$ and their inverses by the scalar equation. Inversion of $D$ and exchange $D\mapsto -1-D$ reduce every possible valuation to this list or the torsion line, since for $n>9$ the second unit is a cube. Each resulting set has size $3^4$ as independently required by local CM duality. Row reduction gives the table.

It follows that the scalar assertions hold for **every** $\tau\in\mathbf F_3$. In particular $w\in L$ and
$$
               W(0)\cap W(M+w)\cap W(M-w)=\langle[\beta]\rangle .
$$
Each of the spaces in the intersection is self-annihilating, giving the first part of (AK1).

## 3. Two branch values

The branch computation uses the two divisions in [C08/acgraph_b.py](../C08/acgraph_b.py), [log](../C08/acgraph_b.txt). Here one takes its parameter $r=0$, since the computation is on the fixed label $C$, independent of the ramified character. The two chosen values $y,y'$ of the second projection have depth eight and $y'-y$ has depth nine. They are independent modulo $c$. Thus $I$ contains at least three independent elements, including $c$ by the torsion column $(U,c)$. Since $P$ contains $L$ and $\dim(P/L)$ is even by [C08/branch.md](../C08/branch.md), one has $P=I=L$. In particular there is a well-defined linear map
$$
                 G:L\longrightarrow H/L,\qquad
                 G(b)=a\bmod L \text{ if }(a,b)\in W_B .
$$
The same calculation gives
$$
              -G(y)=(0,2,1,0),\qquad -G(y')=(0,2,2,0)
$$
in the first four coordinates of §2. Only the resulting nonzero line of $G([\beta])$ matters, so a common reversal of orientation is harmless.

Here are the details of the division checks using the formulas of [C08/acgraph.md](../C08/acgraph.md). Let $\alpha^3=C$, $D=F(\alpha)$. Write $X_\pm(z)$ for the small roots of $X(1-X)=C^{\pm1}z^3$, and $P_\pm(z)=(X_\pm(z)-1,\alpha^{\pm1}z)$. Take $z=\theta^2,\theta^2+\theta^3$, with the same $z$ on both factors. The classes $[1-X_\pm(z)]$ coincide for each choice and give the two stated $y,y'$. Let $A_i=P_+(\theta^i)$ and $x_i=X_+(\theta^i)$ for $1\le i\le3$. Use the tangent function
$$
           f_R(X-1,Z)=\frac{1+\zeta^2 X-jZ}{X}.
$$
For the two $z$ the vectors $(e_1,e_2,e_3)$ equal $(2,2,2),(2,1,2)$ respectively, giving
$$
 [f_R(P_+)f_R(P_-)]=\sum e_i[1-x_i]\quad\text{on }D .
$$
Put $Q^3=1-X_+(z)$, $M'=F(Q)$, $q_+=Q$, and
$$
            q_-=Q\sqrt[3]{(1-X_-(z))/(1-X_+(z))}\,\zeta^2.
$$
Use the near-one root of the unit ratio over $F$, with the initial cube peeling as in the script. The second check with $a(q)=(q-\zeta)/(\zeta q-1)$ is
$$
     [a(q_+)a(q_-)]=\sum e_i[1-x_i]\quad\text{on }M' .
$$
Thus subtracting $\lambda\sum e_i A_i$ on the plus curve kills the middle character over both fields, hence over $F$ by independence of their defining classes. This verifies membership of the second entries without presuming the dimension of $I$.

The first residual on $N=M'(\alpha)$ is the class
$$
 \left[\frac{j(q_+-\alpha z)}{q_+(q_+-1)}\right]
 -\left[\frac{j(q_--\alpha^{-1} z)}{q_-(q_--1)}\right]
 -\sum e_i[f_R(A_i)] .
$$
The restriction kernel lies in $L$. Eliminating this residual using the restricted generators $\theta,1+\theta^i$ for $i=1,2,4,7,8,9$ gives pivots $26,35,44,62,77,81$ in both trials. The negative coordinates start with the displayed four entries. The precision required for unit comparisons is through grades $9,27,81$ over the successive fields. See the finite arithmetic of C08 cited above and [equal6graph.py](equal6graph.py) for the higher-precision repetition.

Finally $y'-y$ is a nonzero multiple of $[\beta]$, so $G([\beta])$ spans the line of $U$ modulo $L$. Since $G(c)=U\bmod L$, choose $\tau\ne0$ to give $G(c+\tau[\beta])=0$. This proves the branch assertion because $w\in L$. The annihilator of the first projection of $W_B$ is exactly the space of pure second classes by the crosswise duality. It does not contain $[\beta]$ since $G([\beta])\ne0$. The second part of (AK1) follows.
