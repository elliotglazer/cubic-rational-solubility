# Full local Kummer coordinates at an active tame rank-one place

This is a local supplement to C29/exceptional.md and the ordinary branch in C14/ordinary.md. It gives all inertia variations at a place with $\alpha=0,\ \beta\ne0$ and rank-one inertia. In particular it treats the case in which even the third digit $\psi(I)$ is zero. The formulas concern actual Kummer towers. They distinguish the fourth test on $\beta$ from a test against a mixed threefold row whose plane component is $g\beta$.

## 1. Setup

Work over the old positive local field $B$ of residue characteristic different from three. Use a tame generator $I$, arithmetic Frobenius $Q$, residue cardinality $q$, $\mathcal O=\mathbf Z_3[\zeta]$, and $\lambda=\zeta^2-\zeta$. Fix the signed ordered model of aone:action. As in C29/reciprocity.md and C14/result.md §3, $\beta$ is unramified, $\rho=0$, and the normalized first digit is zero on the local group. Assume actual scalar membership of $\beta$. Since the first scalar space is then the unramified line it contains the coefficient character, so the latter is unramified. The reference scalar is good also in residue characteristic two. Write $q_0$ for its Frobenius multiplier. The coefficient change multiplies the threefold and scalar Frobenius by the same $\pi\in\mu_3$, with
$$
              t=\tau(Q)=(\pi-1)/\lambda\bmod\lambda .
$$
In particular $q_0=1\bmod\lambda^2$. Let $P$ denote the integral threefold Tate lattice, $P_{\rm rat}=P\otimes_{\mathbf Z_3}\mathbf Q_3$, $A_0$ the reference threefold Frobenius, and $A=\pi A_0$ the actual Frobenius. Write $N=I-1$ on the threefold. By assumption $N\ne0,\ N^2=0$ and the image has rank one. For a primitive generator $z$ of the saturated image and a primitive linear functional $\ell$ on $P$, write
$$
                      N=\lambda^n z\otimes\ell .
$$
Its kernel is $z^\perp$ by unitary isometry and square zero. All three reduced coordinates of $z$ are nonzero, by isotropy and equal norms. Consequently
$$
        \ell(w)\bmod\lambda=c(z_e w_e+z_f w_f+z_g w_g)
                        \quad (c\in\mathbf F_3^\times).
$$
Here $n$ is odd and at least three. Indeed the first digit vanishes, and an even leading digit would be skew for the reduced metric by isometry, incompatible with rank one. Thus $\psi(I)\ne0$ exactly for $n=3$, and $\psi(I)=0$ implies $n\ge5$.

Use the toric Frobenius input of C23/triple.md §§1–2. The reference eigenvalue on the saturated image is $q$ times a finite unit: on the toric Tate module the action on cocharacters is finite and commutes with the deck action, and the cocharacters have Eisenstein rank one. The unit is one since $A_0=1\bmod\lambda^2$ and $q=1\bmod3$. This step uses no vanishing of the second coefficient of $A_0-1$. It gives
$$
             A z=\pi q z,\qquad N A=\pi N.                       \tag{1}
$$
The second identity follows from $A N A^{-1}=qN$.

## 2. Independent coordinates for the rational inverse

For $x\in P_{\rm rat}$ put $W=(A-1)x$ and $Nx=\kappa z$. Then
$$
          \boxed{\lambda^n\ell(W)=(\pi-1)\kappa .}               \tag{2}
$$
Conversely **every** pair $(W,\kappa)$ in the rational spaces satisfying (2) arises. Choose any $x_0$ with $Nx_0=\kappa z$. By (1), $W-(A-1)x_0\in\ker N$. On $\ker N$ the operator $A-1$ is invertible over the fraction field. A nonzero kernel would give an invariant Tate vector and thus unbounded three-power torsion over the local field, impossible at residue characteristic different from three. Subtracting or adding the indicated inverse there gives $x$. This proves both necessity and sufficiency. In particular $\pi=1$ allows arbitrary $\kappa$ at fixed $W\in z^\perp$, including $W=0$. For $\pi\ne1$, every $W$ is possible but fixes $\kappa$.

On the scalar side any Frobenius vector $V$ is possible since $\pi q_0-1$ is invertible over the fraction field. The inertia vector is zero. For either the threefold or the graph a rational inverse with integral cocycle on $I,Q$ gives the Kummer of the corresponding local torsion point. Indeed its residue modulo the Tate lattice is Galois invariant, since the action is tame, and its tower is obtained by dividing the chosen rational Tate vector. Conversely every local Kummer class is obtained this way, since the three-adic completion of the group of local points consists of its three-primary torsion. The formulas use exact cocycles after choosing the lift of the torsion point; changing the lift adds the usual integral coboundary.

## 3. The fourth test at the mark

Use the lattice of aone:compare, without the common division by $\lambda$ used in C29/exceptional.md:
$$
         T=\big\{(\lambda m e+p,\ p+\lambda^2G^{-1}d)\big\}
                      \subset P\oplus\mathcal O^2 .
$$
The inertia vector of the rational inverse is $(\kappa z,0)$. In graph coordinates this is
$$
       (d_I,m_I,p_I)=
        \left(-\lambda^{-2}\kappa Gz_F,\ \lambda^{-1}\kappa z_e,\
                                                        \kappa z_F\right).
$$
Consequently membership in the graph requires $\kappa\in\lambda^2\mathcal O$, and the literal zero residual mark on inertia requires $\kappa\in\lambda^3\mathcal O$. For the prescribed mark on $Q$ we need
$$
      W=\lambda(\beta(Q)e+fy(Q)-gY(Q))+O(\lambda^2),\qquad
      V-p\in\lambda^3\mathcal O^2 .
$$
Its first graph digit is $(0,\beta(Q),0)$ and the second graph digit on inertia has only bottom component
$$
                       (X_d)_I=-\lambda^{-3}\kappa Gz_F\bmod\lambda .
                                                               \tag{3}
$$

If $t\ne0$, (2) gives $\kappa\in\lambda^n\mathcal O$. For $n\ge5$, the pairing term of aone:four is therefore unramified and has zero invariant at this place. In particular no fourth freedom arises from varying among the two nonzero unramified coefficients and their local comparisons. For $n=3$ the reduced $\kappa/\lambda^3$ is
$$
                    \frac c t(z_e\beta(Q)+z_f y(Q)-z_gY(Q)).
$$
At $y=0$, varying $Y(Q)$ therefore changes the fourth invariant freely. Indeed the unramified first argument $x_\beta$ has top $-g\beta(Q)$, so its pairing against (3) is a nonzero scalar times $\beta(Q)\kappa/\lambda^3$ modulo $\lambda$, by the unramified edge used in aone:unramchange. When comparing towers at the same coefficient, the change in $\Lambda_\beta$ is zero. In giving the local value modulo a constant primitive there is no assumption that the primitive itself has zero invariant.

If $t=0$, equation (2) requires $W\in z^\perp$. In particular
$$
                       z_e\beta(Q)+z_f y(Q)-z_gY(Q)=0 .
$$
Conversely these lower choices extend by solving for the higher middle digits, since the coefficient on $e$ is a unit. The parameter $\kappa\in\lambda^3\mathcal O$ in (3) is now **free**. It can be varied at fixed full $W,V$, full scalar cochains, and prescribed threefold cochains through the first three letters, by taking the difference with $W=0,\ V=0,\ \kappa=\lambda^3$. This changes the fourth test by a nonzero value even for $n\ge5$. Equivalently the change is $\lambda$ times the Kummer whose only nonzero residual inertia entry is the bottom $-Gz_F$. Thus replacing the old zero coefficient by a nonzero one without separately checking the old fourth contribution cannot be justified by the local mark alone.

## 4. A formal change $Z\mapsto Z-\beta$

At $t=0$ take the actual comparison $y=0,\ Y=(z_e/z_g)\beta,\ Z=\beta$ from §3, solving the middle digits to the required accuracy. Consider the threefold trial
$$
        \mathcal V_2=(\lambda\nu,\ gy+
                          \lambda(f\delta+g(Z-\beta))).
$$
For the following criterion suppose the prescribed first two letters are unramified and identify characters with their readings at $Q$. This is the situation of the trial just described. The first two letters are locally Kummer precisely when
$$
                y=0,\qquad z_e\nu+z_f\delta+z_g(Z-\beta)=0 .
$$
Indeed each digit of $W_{\mathcal V}$ must satisfy the perpendicularity from (2) successively, with $W_{\mathcal V}$ vanishing at its first digit since $z_g\ne0$. The condition suffices by lifting the perpendicularity integrally, taking any $\kappa_{\mathcal V}\in\lambda^2\mathcal O$. The third $g$-difference against the scalar continuation has inertia reading
$$
                     c_g(I)=z_g\kappa_{\mathcal V}/\lambda^2
                                                   \pmod{\lambda} .
$$
Thus one can choose zero invariant against $\beta$, or any desired invariant. This quantity is **not** independent of the choice of continuation. In contrast, testing against an actual mixed first row with Frobenius value $h e+g\beta\in z^\perp$ kills every such variation: both the $g$-term and the middle term of the third letter must then be included and their sum is zero on inertia. The same cancellation applies to the fourth threefold variation in §3 against a mixed row, regardless of whether a separate graph pairing against $x_\beta$ is varied.

In particular if $Z=\beta$ and $\nu=\delta=0$, take the zero trial and zero continuation at this place. At every other place with locally pure $g\beta$ and an actual two-letter lift over it agreeing on $g$ with a scalar $\beta$-lift, the formal change is realized by subtracting $\lambda$ times these two matched lifts. A second middle correction in the lift is harmless. This preserves the previous $c_g$ modulo the scalar first space on the other places, hence preserves all their invariant tests against $\beta$. If the prior ordinary summands vanished, these simultaneous choices give $\sum_v\operatorname{inv}_v(\beta\cup c_g)=0$. This statement about chosen local continuations does not make $g\beta$ pure at the active place, or replace the actual global threefold test there.

## 5. Consequence with a nonzero third digit

If one active place has $\psi(I)\ne0$, at every active place choose $t\ne0$, $y=Z=0$. The scalar, middle and both plane first conditions are the unramified lines. For the threefold, any integral $W$ in (2) gives $\kappa\in\lambda^{n-1}\mathcal O$, enough for two unramified letters. The threefold first space has exactly dimension three by local duality. Thus every $g\beta$ is pure there, and the corrected two-letter trials over $y=0$ have vanishing third test: their $W$ is divisible by $\lambda$, so $\kappa$ is divisible by $\lambda^3$. Use the free $Y$ at the selected place of depth three to adjust the old total fourth value on $\beta$, including any prescribed constant primitive. These choices can precede all the ordinary temporary graph data, and their $y$ and middle costs are zero. This gives the same local inputs as C14/ordinary.md at the former active places. It still requires the ordinary choices at the remaining places, the global gauge, graph, index, prime and finiteness hypotheses there. When all active $\psi(I)$ vanish, no such conclusion from nonzero coefficients follows.

## 6. Exact linear checks

The script toric_lifts.py uses the Witt lattice with Hermitian form $\operatorname{diag}(1,1,-2)$, equal reduced norms, $q=7,\ q_0=(-1-3\lambda)/2$, and $z=(e_*,f_*,1)$ with both signs arbitrary. Put $w=(-e_*,f_*,-1)/2$, $r=(2e_*,0,1)$. The basis $z,w,r$ has unit determinant, $(z,w)=1$, $z,w$ are isotropic and $r$ is perpendicular to both. Take $A_0$ diagonal in that basis with eigenvalues $q,1,q_0$, and $N=\lambda^n z\otimes H(z,-)$. These models have vanishing first digit and nonzero $\beta$ on $Q$. For $n=3,5,7$ and all three twists the script checks the exact rational inverse in §2, the fourth readings from (3), and both the free and the invariant third tests in §4. It checks 324 marked and 324 trial lifts. No arithmetic existence of a particular curve with these matrices is inferred.
