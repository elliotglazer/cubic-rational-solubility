# C12. First digit of the ordered Picard model and its scalar

This note uses the geometric Picard identification in [C17/picard.md](../C17/picard.md) **as a hypothesis** for §§2–3. Section 1 is independent of the identification. We normalize the three residual directions and the two elliptic axes as in gluing.md. The deck convention on both curve models is chosen to have the same majority tangent character. Use cube-class notation throughout so the common unit between additive digits and evaluations is suppressed.

## 1. The complementary two by two block

Put $C:Y^3=a\prod_{i=1}^4(T-t_i)$, $p_i=P_i-P_\infty$, and $\ell_{ij}=[t_i-t_j]$. Use the sum-zero four-space with residual form minus the dot product, $p_i=\mathbf e_i-\mathbf 1$, and the ordered directions
$$
           e=(1,-1,0,0),\qquad r=(1,1,-1,-1),\qquad t=(0,0,1,-1).
$$
They have norms $1,-1,1$. Reversing any generator conjugates the following matrix by its diagonal sign matrix. Write
$$
 \begin{array}{ll}
 S=\ell_{13}+\ell_{14}+\ell_{23}+\ell_{24},&
 H_1=\ell_{13}+\ell_{14}-\ell_{23}-\ell_{24},\\
 G_1=\ell_{13}-\ell_{14}+\ell_{23}-\ell_{24},&
 J_1=\ell_{13}-\ell_{14}-\ell_{23}+\ell_{24},\\
 U_1=\ell_{12}-S,\qquad &V_1=\ell_{12}-\ell_{34}.
 \end{array}
$$
The full first digit in this basis is
$$
 D_W=([a]-\ell_{12}-S)I+
          \begin{pmatrix}
            0&H_1&J_1\\
            -H_1&U_1&G_1\\
            J_1&-G_1&V_1
          \end{pmatrix}.                                           \tag{37}
$$
Indeed by the evaluation proof of paper/scalarzero.tex, Lemma scalarzero:opposition, the off-diagonal pairings $\beta(D_W p_j,p_i)$ are $[a]+\ell_{ij}$. The additional constant is fixed by $T-t_i$ at infinity: its leading coefficient in the uniformizer $T/Y$ is $1/a$. One may use leading coefficients by tame-symbol reciprocity as in evaluation.md §2. These values and the row sum zero give
$$
       D_W=[a]I+\sum_{i<j}\ell_{ij}
           (\mathbf e_i-\mathbf e_j)(\mathbf e_i-\mathbf e_j)^t
$$
on the sum-zero space. Applying this formula to each of $e,r,t$ gives (37).

In particular the mean elliptic digit fixes the scalar by
$$
                          [a]=\tau+\ell_{12}+S.                      \tag{38}
$$
The same formula follows by evaluating $(T-t_1)/(T-t_2)$ directly on $P_1-P_2$ as in evaluation.md §2. The sign on a normalized elliptic curve $V^3=d\,U(U-1)$ in this convention is **positive**: $U$ has leading coefficients $-1/d$ and $d$ at the branches $0,\infty$, respectively, giving $[-1/d^2]=[d]$. These evaluations compare on the same polarization, with the norm-one generator on each side.

## 2. The normalized norm-three family

Use $N_D(u)+H(z,l)=T_{\rm tw}w^3$ where $H=p z^3+z l^2+r_0 l^3,\ L=1/(27p)$. Write
$$
 \begin{array}{ll}
 U_\pm^2-r_0 U_\pm-L=0,&
 V_\pm^2-(r_0-1)V_\pm-L=0,\\
 \Delta_U=r_0^2+4L,&\Delta_V=(r_0-1)^2+4L .
 \end{array}
$$
Assume the four ordered Picard labels are $U_+,U_-,V_+,V_-$, and the split-$D$ elliptic factor is the Jacobian of the Eckardt cone $w^3=H(z,l)/T_{\rm tw}$, with mean digit unchanged under the cubic rotations of the $D$-twist. For the geometric link and the applicability range see C17. The scalar of this ordered Picard model then is
$$
                   \boxed{\qquad a\ \sim\ p/T_{\rm tw}\qquad}       \tag{39}
$$
where $\sim$ means modulo cubes over the ordered coefficient field containing $\zeta$.

For the elliptic calculation let $d^2=\operatorname{disc}(H)$ and $H_0(u,v)=uv(u-v)$. Over the algebraic closure take a linear change $g$ such that $H=d^{-1}H_0(g)$; this is possible by the transitivity on ordered triples of roots and scaling. Because $\operatorname{disc}(H_0)=1$, the discriminant law gives $(\det g)^6=d^6$. Multiplying $g$ by a cube root of unity and, if necessary, composing with a determinant-minus-one symmetry of $H_0$ arranges $\det g=d$. For the latter symmetry take $(u,v)\mapsto(-v,-u)$. The Galois cocycle of $g$ over the field containing $d$ is therefore determinant one and fixes $H_0$. It acts trivially on the Jacobian of $w^3=H_0/(d T_{\rm tw})$: fixing $w$, its action on the plane cubic residue differential is determinant one, hence the induced group automorphism of its elliptic Jacobian is the identity in characteristic zero. This proves the exact descent of the elliptic **Jacobian** without adjoining the individual cubic roots of $H$. It gives
$$
                              \tau=[1/(d T_{\rm tw})].
$$
Products over the two $V$-roots give $(U_i-V_+)(U_i-V_-)=U_i$, so $S=[-L]$ and $\ell_{12}=[\sqrt{\Delta_U}]$. Finally $d^2=-27p^2\Delta_U$. Formula (38) gives
$$
 a\sim\frac{(-L)\sqrt{\Delta_U}}{d T_{\rm tw}}
       \sim\frac{L}{p T_{\rm tw}}\sim\frac p{T_{\rm tw}},
$$
since $3\sqrt{-3}$ is a cube up to sign and $L=1/(27p)$. This proves (39).

The remaining coordinates are equally explicit:
$$
 H_1=[U_+/U_-],\quad G_1=[V_+/V_-],\quad
 J_1=\left[\frac{(U_+-V_+)(U_--V_-)}
                 {(U_+-V_-)(U_--V_+)}\right],\quad
 U_1=\left[\frac{\sqrt{\Delta_U}}{-L}\right],\quad
 V_1=\left[\frac{\sqrt{\Delta_U}}{\sqrt{\Delta_V}}\right].
$$
Here $\prod_i(U_i-V_j)=-V_j$. In particular $U_1,V_1$ are represented by rational cube classes when $p,r_0$ are rational, since $[\sqrt d]=-[d]$ for $d$ whose square root is present.

## 3. The common-kernel criterion of C25

Reduce $U_1,V_1,G_1$ modulo $\langle\psi,b_0,\gamma\rangle$, still denoting their images by the same letters. Then the lower block of $B=D_W-\tau I$ has a nonzero common kernel on $\ker(v)$ precisely in any of these cases:
$$
 \begin{split}
   &G_1=0,\quad U_1=0\text{ or }V_1=0,\\
   &G_1\ne0,\quad U_1=-V_1=\pm G_1 .
 \end{split}                                                         \tag{40}
$$
Indeed the four possible projective lines are $r,t,r+t,r-t$; substitution in (37) gives the displayed alternatives. Restricting a character to $\ker(v)$ is the same as killing the span of the three rotations for this linear comparison.

In particular $G_1\ne0$ and its additive sign different from that of $U_1,V_1$ suffice for trivial common kernel. On the norm-family model $G_1$ has additive sign $\delta_G$ over the rationals, by permutation of $V_\pm$ with sign $\chi\delta_G$ and the change from cube classes to additive characters. The rational labels $U_1,V_1$ have sign $\chi$. Thus one sufficient condition is the independence of the $G$ character modulo the three rotations and $\delta_G\ne\chi$. Here use the full sign action over the field of the relevant discriminants before passing to further extensions of degree prime to three. Restriction to such an extension preserves independence. If that sign argument is unavailable, (40) itself only needs cube classes over the ordered coefficient field.


The exact arithmetic checks in [digitcheck.py](digitcheck.py) verify the matrix on all 729 assignments of the six edge classes, and (39) on 11,597 ordered nonsingular finite-field instances over eleven primes. They check the algebra, not the geometric identification of the model.
