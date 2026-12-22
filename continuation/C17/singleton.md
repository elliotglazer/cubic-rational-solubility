# C17. Arithmetic of the residual elliptic on the Picard model

Use the setting of [result.md](result.md) §9, [picard.md](picard.md) and the matrix calculation [C12/firstdigit.md](../C12/firstdigit.md) (37). In particular $m=2,N>4$, the hypotheses yielding a unique geometric moving plane hold, $D$ is a cubic field outside the fixed compositum, G and $J_0$ are irreducible, and we are testing everywhere locally soluble but possibly insoluble inputs. The pure singleton of norm $n=N$ has first kernel isotropic, so $3\mid n$, as in §9. The statements below are necessary constraints. They do not assert existence of an input with any of the resulting marked lattices.

## 1. A stronger table

Let $H_1,G_1,J_1$ denote the three cube classes cutting out H, G, $J_0$ over the compositum F of the discriminant fields and the cyclotomic field, using orientations (37) of C12. Write $\ell_{ij}=[t_i-t_j]$, $t_i=U_+,U_-,V_+,V_-$ in that order. Use additive cube classes and put
$$
 A=[\sqrt{\Delta_U}/(-L)],\qquad B=[\sqrt{\Delta_U}/\sqrt{\Delta_V}],
 \qquad \Delta_U=r^2+4L,\quad\Delta_V=(r-1)^2+4L.
$$
If the singleton has a different first kernel from Z use row I below. Otherwise use row $b=n/3\bmod3$. For some signs $s,u\in\{\pm1\}$ the following assertions hold, with the displayed vector v in the basis $e,h',j$ of [picard.md](picard.md).

| row | v | necessary cube-class identities | consequences for splitting fields over Q |
|---|---|---|---|
| I | $(0,1,s)$ | $H_1=-sJ_1,\ B-A=-sG_1$ | $H=J_0,\ \delta_G=\chi$ |
| $0$ | $(1,s,0)$ | $A=-sH_1,\ J_1=sG_1$ | $G=J_0,\ \delta_H=\chi$ |
| $-1$ | $(1,0,s)$ | $B=0,\ H_1=sG_1$ | $H=G,\ \delta_J=\chi$ |
| $1$ | $(1,s,u)$ | $A+B=uJ_1,\ B=sH_1+suG_1$ | $\delta_H=\delta_G=\delta_J=\chi$ |

Equality in the final column means equality of splitting fields, not equality of polynomials.

**Proof.** The singleton embeds in V. In P its image has norm n in row I, or $n/3$ in the other rows, since the isogeny divides by Z iff the two kernels agree. Its residual line in P is stable under the first digit on the field F. In row I the residual image comes directly from $V[\lambda]/Z$, with the isotropic directions of §9. In the other rows take the generator $w_0$ reducing to the vector z. In $T'$ of [picard.md](picard.md) its new primitive generator is $w_0/\lambda$. Since $(w_++w_--2w_0)/\lambda$ belongs to $T_0$, orthogonality to $Q=e_++e_-+e$ shows that the e-coordinate of the new generator is one. Its other two coordinates are the projection of $(w_++w_--2w_0)/\lambda$ modulo d on the old middle, as $-2=1$ in the residue field. This pair is nonzero by §9. The norms give precisely the three displayed types.

Modulo a scalar the first digit is
$$
       \begin{pmatrix}
          0&H_1&J_1\\
          -H_1&A&G_1\\
          J_1&-G_1&B
       \end{pmatrix}.
$$
This follows directly by the evaluation formula of [picard.md](picard.md) §3. Indeed $T-t_i$ at $P_j-P_\infty$ for $j\ne i$ gives $[p/t]+\ell_{ij}$, and the diagonal entries in that description follow from the sum relation. The matrix on the augmentation space is therefore $[p/t]I+\sum\ell_{ij}(e_i-e_j)(e_i-e_j)^{\mathsf t}$, as in [C12/firstdigit.md](../C12/firstdigit.md). Expressing it in our basis gives the stated matrix up to a scalar. Applying the matrix to v and equating to a scalar multiple gives the table. A proportional pair of nonzero rotation characters over F forces equality of the two cubic closures over Q. For example their composite then has three-part of degree three, so their intersection has degree divisible by three. A cyclic cubic or $S_3$ closure has no proper quotient of order divisible by three. The remaining sign constraints follow from §9.

## 2. The isotropic rows I and 0

In row I, $v$ is $D_i=P_i-P_\infty$ for one of the V labels, up to sign. In row 0 it is $D_i$ for a U label. In both instances $t_i\in\mathbf Q$ and its partner $t_j\in\mathbf Q$, by the discriminant signs in §1. The eigenvector condition on $D_i$ says exactly that the three cube classes $\ell_{ik}$, $k\ne i$, are equal, by the augmentation-space expression for the first digit. Consequently on normalizing $t_i=0,t_j=1$ by an affine substitution, both labels of the other pair are cubes in their splitting field of degree at most two. Restriction to F did not enlarge the set of cubes in this field, since the relative degree is prime to three. Write the labels $x=\xi^3,y=\eta^3$ with $\xi,\eta$ rational or conjugate over Q, accordingly.

In row I the G closure is **different** from the common H and $J_0$ closure. Indeed equality forces all three signs to be $\chi$, hence $\xi,\eta\in\mathbf Q$. We have $H_1=[(x-1)/(y-1)]$ up to sign and $G_1=[1/((x-1)(y-1))]$ up to sign, by the cross-edge formulas. Proportionality would make one of $x-1,y-1$ a rational cube, impossible by Fermat's theorem for exponent three and distinct finite labels off $0,1$. Likewise in row 0 the H closure is different from the common G and $J_0$ closure.

In row I write $s=x+y-1,\ N_0=(x-1)(y-1),\ b_0=\xi\eta$. The formulas of [picard.md](picard.md) §2 give
$$
 p=-s^4/(27b_0^3N_0),\qquad
 v_G=V_i/V_j=b_0^3/N_0,\qquad s=N_0(v_G-1).
$$
Thus $-p$ is always a norm from $\mathbf Q(\sqrt[3]{v_G})$, a cubic field isomorphic to the field of G. Indeed $s/N_0=v_G-1=N(\sqrt[3]{v_G}-1)$, and
$$
                  -p=N\!\left(\frac{s}{3b_0}
                            (\sqrt[3]{v_G}-1)\right).
$$
In particular the quick non-norm exclusion in [C21/exceptional.md](../C21/exceptional.md) cannot dispose of this case. The elliptic digit on v is $[p/t]+\ell_{ij}=[v_G/t]$, as $t_j-t_i=1/s$ in the original coordinates.

## 3. One simultaneous coincidence excluded in row 1

Here $v$ is up to sign a difference between one U and one V label by (2), since all norm-one vectors are pair differences and the within-pair ones have zero $h'$-coordinate. The labels are rational. Normalize the chosen U and V labels to 0,1, and write the others as $a,b$, respectively. The eigenvector condition says $[a]=[a-1]$, $[b]=[b-1]$. In fact the two remaining coordinates of the augmentation-space product must vanish. Put $A_0=a/(a-1)$, $B_0=b/(b-1)$, which are rational cubes. If $H=J_0$, the cross-ratio comparison (3)–(4) in [picard.md](picard.md) forces one of
$$
                    1/(a-1),\qquad b/(b-a)
$$
to be a cube. The first is $A_0-1$, impossible by Fermat. The second forces $(A_0-B_0)/(A_0-1)$ to be a cube by substitution and the cube property of $B_0$. Similarly $G=J_0$ forces $(B_0-A_0)/(B_0-1)$ to be a cube. Together they would imply that both $(A_0-B_0)/(A_0-1)$ and $(B_0-1)/(A_0-1)$ are rational cubes. They are nonzero and sum to one, again impossible. This argument supplies no such exclusion in row $-1$.
