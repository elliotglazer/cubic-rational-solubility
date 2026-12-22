# Brackets give the geometric affine lift and its exact two-direction norm

Use the notation of `paper/basejoint.tex`, especially equations `basejoint:equation` and `basejoint:line`. The application in §§3–4 is to split data. The comparison in §5 descends without a line-splitting assumption. The key geometric facts are explicit determinant identities and $H^1(\bar Q,\mathbb F_3)=0$.

## 1. Three exact polynomial identities

Fix a volume form on the ambient four-dimensional vector space and the frame $Y,U,V,R$ of [conductor.md](conductor.md), §1. Use $W=uU+vV$, $l_Y(R)=1$, $d=\det(Y,U,V,R)$, $q(u,v)=l_W(Y)$, $f(u,v)=F(W)$, and $r(Y)=\operatorname{Res}(q,f)/d^6$. Write $\Lambda=\langle Y,W\rangle$ for the moving projected line. For a branch line $A$, fix vectors $a_1,a_2$ spanning it, and put
$$
       p_A(u,v)=[A,\Lambda]=\det(a_1,a_2,Y,W).
$$
Let $d_A(Y)$ be the determinant of the symmetric matrix of the ternary quadratic
$$
 Q_A(X_1,X_2,s)=F(X_1a_1+X_2a_2+sY)/s.
$$
This is precisely the quintic of the conic pencil through $A$, evaluated at $Y$. Replacing $Y$ by $Y+a$ for $a\in A$ changes the quadratic by a determinant-one substitution. Replacing $Y$ by $cY$ scales its determinant by $c^5$. Its roots on the pencil are the five tritangent planes through $A$.

First,
$$
 \boxed{\quad \operatorname{Res}(q,p_A)=-4d^2 d_A(Y),\qquad
          N_{\mathrm{directions}}(p_A/p_B)=d_A(Y)/d_B(Y).\quad}
$$
Indeed write $l_i=l_Y(a_i)$ and $l_2a_1-l_1a_2=\alpha U+\gamma V+\delta Y$. Expanding the determinant in the frame gives $p_A=d(\gamma u-\alpha v)$. The resultant is $d^2q(\alpha,\gamma)$, with the convention $\operatorname{Res}(q,au+bv)=q(-b,a)$. In $Q_A$ the mixed column is $(l_1,l_2)^t/2$ and the bottom-right entry is zero. Expansion gives $-4d_A(Y)=Q_A(l_2,-l_1,0)=q(\alpha,\gamma)$. The second identity follows by taking ratios of resultants.

For a tritangent plane $\Pi=A+B+C$, write $\Pi$ also for a defining linear form. Normalize $f_A$ modulo $\Pi$ by
$\det(a_1,a_2,-,-)=\Pi\wedge f_A$, and likewise for $B,C$. There is a scalar $c_\Pi\ne0$ with $F|_\Pi=c_\Pi f_A f_B f_C$. Then for a triple direction and, respectively, as sections on $X$,
$$
 \boxed{\qquad
      F(W)=\frac{c_\Pi\,p_Ap_Bp_C}{\Pi(Y)^3},\qquad
      \Pi(Y)^6 r(Y)=-64 c_\Pi^2\,d_A(Y)d_B(Y)d_C(Y).
       \qquad}
$$
Indeed the point vector $Z=\Pi(Y)W-\Pi(W)Y$ belongs to $\Pi$ and $f_A(Z)=p_A$. Cubic expansion gives $F(Z)=\Pi(Y)^3 F(W)\bmod q$, because the other terms contain $F(Y)$, $l_Y(W)$ or $l_W(Y)$. This proves the first assertion. Taking the resultant against $q$ proves the second with the stated normalization. All rational-function equalities hold on their domains of definition. The section identity extends globally. In particular the product of the two direction readings can be computed without adjoining the two directions.

## 2. The direction surface has no geometric unramified cubic characters

Let $Q\to X$ be the proper smooth direction surface of `paper/mastergeo.tex`. Then
$$
                 H^1_{\rm et}(\bar Q,\mathbb F_3)=0 .
$$
Here is a proof allowing Eckardt points. Work over an algebraic closure in characteristic zero. The discriminant of the direction quadratic is the section $h=\det(\mathrm{Hess}F)/4$ in [conductor.md](conductor.md), §1. Over the complement of the points where this quadratic is identically zero, the direction scheme is the finite double cover
$$
         Z_0:\quad F(Y)=0,\qquad w^2=h(Y)
$$
where $w$ has weight two. This follows by taking the discriminant on local tangent frames, dividing its square root by the frame determinant. Equivalently the common function field is given by adjoining $\sqrt h$, and the nonzero binary quadratic gives the usual monic quadratic cover locally after choosing a direction at infinity which is not a root. The omitted points are exactly the Eckardt points, since the tangent cubic there consists of three lines through the point. They are finite. The direction surface is smooth and integral by the blowup and cyclic map in the draft. Thus $Z_0$ is integral, regular off a finite set and a local complete intersection, hence normal. The map $Q\to Z_0$ extends over the omitted fibres by normality of $Q$ and integrality of the square root. It is an isomorphism away from those points. Its exceptional geometric fibres have underlying space $\mathbf P^1$, since all directions are possible and the discriminant value is zero. Proper base change and the low-degree Leray sequence give $H^1(Z_0,\mathbb F_3)=H^1(Q,\mathbb F_3)$.

Consider the ordinary complete intersection
$$
      Z\subset\mathbf P^4:\qquad F(Y)=0,\qquad z^4=h(Y).
$$
Its quotient by $z\mapsto-z$ is $Z_0$. The finite map gives an injection of $H^1(Z_0,\mathbb F_3)$ into $H^1(Z,\mathbb F_3)$, by invariants on the finite pushforward and averaging over the two-element group. No smoothness of $Z$ is needed. In fact $U=\mathbf P^4\setminus Z$ is the union of two affine opens with affine intersection, each of dimension at most four. The affine cohomological dimension bound and Mayer–Vietoris give $H^i(U,\mathbb F_3)=0$ for $i>5$. By duality on the smooth fourfold $U$ this gives $H_c^2(U,\mathbb F_3)=0$. The sequence for $U\subset\mathbf P^4$ now shows $H^1(Z,\mathbb F_3)=0$. For the cohomological dimension, duality and proper base change used here see [Milne, Lectures on Étale Cohomology, §§14–15, especially Theorem 15.1](https://www.jmilne.org/math/CourseNotes/LEC.pdf#page=105) and [§17](https://www.jmilne.org/math/CourseNotes/LEC.pdf#page=116).

## 3. Residues of a bracket ratio

On $Q$ let $D_M$ denote the curve of directions equal to a branch line $M$. For two branch lines $A,B$, the Kummer class of $p_A/p_B$ has no residues off the $D_M$, and
$$
    \operatorname{ord}_{D_M}(p_A/p_B)
                 \equiv (A-B)\cdot M\pmod3.
$$

To check the assertion off the $D_M$, the only way a moving line $\Lambda$ not on the surface can meet $A$ is at its unique point $Y$ on $X$. Choose a tritangent plane through $A$ avoiding containment of the generic $\Lambda$ along the divisor under consideration and with the other two lines not containing the generic $Y$. If $Y$ varies on $A$, any of the five planes works since a moving line in the tritangent plane would meet its other two lines away from a general $Y$. If $Y$ is fixed, the divisor lies over an Eckardt point and one chooses a different tritangent plane through $A$ from the Eckardt plane. The generic direction in the exceptional $\mathbf P^1$ lies in none of these other planes. The two other brackets are then units. In a regular direction frame $F(W)$ is a unit, so the tritangent identity gives order divisible by three.

Along $D_M$ work at its generic point, where the coefficient of the triple linear form is a transverse parameter $c$ on $Q$, by the Grassmannian coordinates of `mastergeo.tex`. If $M$ is skew to $A$, $p_A$ is a unit. If $M\ne A$ meets $A$, the first derivative of the bracket is nonzero. Indeed at $Z=M\cap A$ it is, up to a nonzero scalar, the component of the infinitesimal motion of $Z$ out of the plane spanned by $M,A$. That plane is $T_ZX$, and the first-order variation of the cubic at $Z$ equals the value of the triple linear form there. This is nonzero because $Y$ is generic on $M$. Thus the bracket has order one. If $M=A$, choose a tritangent plane through $A$. Its equation evaluated at $Y$ has order one along $D_A$ since the direction projection is étale at a general point of this divisor and the plane section is reduced along $A$. The other two brackets have order one by the previous calculation, and $F(W)$ has order one. The tritangent identity gives order $1+3-1-1=2$ for $p_A$. These three orders are precisely the line intersections modulo three, including $A^2=-1$.

## 4. Exact splitting-field formula for the affine lift

Assume $k$ splits the lines and contains $\mu_3$. Use the chosen origin $L_0$ for the affine solution $B_{\rm geom}$ on $k(Q)$ in `basejoint.tex`. On this field $\eta=0$ and $B_{\rm geom}$ is a $D$-cocycle. Identify $V^\vee$ with the perpendicular to $H=-K_X$ in $\operatorname{Pic}(\bar X)/3$ by the intersection form. For skew $A,B$ let $y=A-B\in V^\vee$, so $y(r_M)=(A-B)\cdot M$. Choose a line $L$ skew to both, which exists by the 27-line configuration. The local line solution at $D_L$ now gives
$$
 \boxed{\quad
 y(B_{\rm geom})=\kappa_{\frac{p_A[A,L]^{-1}}{p_B[B,L]^{-1}}}
             +y(0,f\,w_L)\qquad\text{in }H^1(k(Q),\mu_3).
 \quad}
$$
The second term is a constant character and vanishes for $L_0=L$. With a different origin, it is computed by the matrix of [line-digit.md](line-digit.md), applied linearly to $w_L$ and then to $y|_M$.

Indeed the geometric solution has residues $r_M$ on $D_M$ by `basejoint:line`. Thus the difference of the first two displayed characters is unramified everywhere by Section 3. Since $Q$ is smooth, such a Kummer class extends over $Q$: the divisor is divisible by three and taking the corresponding line bundle gives the torsor. Section 2 and the low-degree cohomology sequence imply it comes from $k$. To evaluate it, the normalized bracket ratio at the generic point of $D_L$ equals one, and the line reading has $y(r_L)=0$. The remaining term there is exactly $y(0,f\,w_L)$, proving the equality, since restriction of a constant Kummer character to the rational function field of $L$ is injective.

The skew differences generate $V^\vee$. For example in a blowup marking the five adjacent differences of exceptional classes together with $h-e_1-e_2-e_3=(h-e_1-e_2)-e_3$ form a basis of the root lattice, which maps isomorphically modulo three to $H^\perp$ in $\operatorname{Pic}/3$ by primitivity. The degree functional is also directly given by the tritangent scalar formula in §1. Thus this computes the **entire** first affine lift over the split field using only brackets and the pencil digit matrix. It also determines the sign of the formula for skew bracket tests in `notes/fano-plucker.md` when the differential convention in the draft is fixed.

## 5. The transferred difference on the surface over the original field

Return to an arbitrary number field $k$. Write $\mathcal L$ for the 27 geometric lines, $P=\mathbb Z^{\mathcal L}$, $A=\operatorname{Pic}(\bar X)$, $N=\ker(P\to A)$ sending the basis vector to its line class, and $U=X\setminus\bigcup\mathcal L$. The line classes generate $A$, and the sequence of units and divisors gives
$$
             N=\bar k[U]^\times/\bar k^\times,\quad
             \operatorname{rank}N=20.
$$
Let $\mathcal T$ be the torus with character lattice $N$. For $Y,Y'\in U(k)$, each $n\in N$ has a representing unit $u_n$ on $\bar U$, unique up to a scalar. The ratio $u_n(Y)/u_n(Y')$ defines a canonical point $z(Y,Y')\in\mathcal T(k)$.

There is a canonical surjection
$$
   p:\mathcal T[3]\longrightarrow D,\qquad
   p^\vee:V^\vee\hookrightarrow N/3,\qquad
   y\longmapsto\sum_{L\in\mathcal L} y(r_L)[L] .
$$
Here $[L]$ denotes the basis vector in $P$. For $y=A_1-A_2$ a skew difference, the vector of integral intersection numbers maps under $P\to A$ to $-6y$. To see the identity, the sum of the ten lines meeting a line $A_1$ is $5(H-A_1)$ by its five plane pairs. Including its own intersection $-1$ gives $5H-6A_1$, and subtracting gives the desired result. Thus $p^\vee$ takes values in $N/3$ since $A$ is torsion-free. It is injective since the $r_L$ span $V$. All operations are equivariant.

Assume first that an absolute solution $B_0$ of `basejoint:equation` exists over $k$. Form
$$
       b=\operatorname{cor}_{k(Q)/k(X)}(B_{\rm geom}-B_0)
                       \in H^1(k(X),D).
$$
Then $b$ is unramified over $U$, and for points $Y,Y'\in U(k)$ with distinct directions one has
$$
           \boxed{\qquad b(Y)-b(Y')=
                    p_*\,\kappa_{\mathcal T}\!\left(z(Y,Y')\right).\qquad}
$$
The left side denotes the difference of the sums of the two local direction readings, with corestriction in a quadratic field if needed. Changing $B_0$ only subtracts a constant on $X$. The average instead of the sum has the same formula with a factor $1/2$.

For the proof only $D_L$ contributes a residue above a generic $L$, with residue degree one and value $r_L$. The other sheet has no line residue there. This proves the ramification assertion by the corestriction residue formula. Over $U$ take the torus-valued morphism $Y\mapsto z(Y,Y')$, which is defined over $k$ by equivariance. The Kummer class on the right has exactly these same residues by the definition of $p^\vee$. The difference therefore extends to $X$ and comes from $k$, since $\bar X$ is rational and has no geometric unramified cubic characters. Equivalently over $\bar k$, one can see this from torsion-freeness of $\operatorname{Pic}(\bar X)$ and the Kummer sequence. Evaluate at $Y'$ to identify the constant. For applications to differences of point readings the hypothesis of an absolute solution is automatic over any field carrying such $Y'$, by the local direction construction and restriction-corestriction of degree at most two.

For the explicit comparison, the ratio $d_{A_1}/d_{A_2}$ is a unit on $\bar U$ whose divisor modulo three is $p^\vee(A_1-A_2)$, since $d_A$ cuts out $5A$ and the ten lines meeting it. Thus the norm identities in §1 also give a direct computation of every geometric character. The residue proof above is needed for descent of the equality itself, as restriction to the line field need not be injective.

This is a formula for the transferred **first** layer. Neither a lift on the individual sheets over an arbitrary field nor the required higher global lift follows just from the torus evaluation.
