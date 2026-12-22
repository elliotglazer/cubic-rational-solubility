# Coupled signs, the neighbor obstruction and a torsion shortcut

Research note, 21 December 2026. Companion [fano-neighbors.mjs](fano-neighbors.mjs). Notation follows [fano-Weyl.md](fano-Weyl.md), [fano-higher.md](fano-higher.md) and the cyclic threefold $F_X=t z^3$ in [fano-ambient.md](fano-ambient.md). The symbol $z$ in the *module* denotes the bottom vector and has no relation to the last coordinate of the threefold.

## 1. Arithmetic shortcut

Let $k$ be a number field with nontrivial cyclotomic sign $\chi$. Let $\Gamma$ be the joint image on the lines of $X$ and on $\mu_3$, with fixed field of the kernel $L$. Let $J_t$ be the Fano fivefold with the two isogenies $\lambda:J_t\to J_t^\chi$ and its reverse, and identify $J_t[\lambda]=M=R/3\Lambda$ by differences of lines. Let $\eta$ be the degree-one line cocycle in $H^1(k,M)$. Take a nonzero vector $v\in M$ transforming by $\chi$, so it represents a rational point of $J_t^\chi[\lambda]$. Put $Z=\langle v\rangle$, and let
$$
 c_v=\text{image of }\delta_t(v)\text{ in }H^1(k,M/Z),\qquad
 \delta_t:J_t^\chi(k)\to H^1(k,M).
$$

* The class $c_v$ is independent of $t$. In fact fixing one geometric model, varying $t$ adds to $\delta_t(v)$ every class coming from $H^1(k,Z)$. On a divisor $w$ of $v$ under $\lambda$ one has $3w=0$ and $(\sigma-1)w$ a fixed nonzero scalar multiple of $v$. This follows from $\lambda=\sigma(1-\sigma)$ and $\sigma v=v$. Thus the change of the Kummer cocycle by a cubic twist is the Kummer character of the ratio in $H^1(k,\mu_3)$ times $v$, up to a fixed unit. All characters occur.
* If every first digit $f$ on $G_L$ preserves $Z$, then $c_v$ is inflated from a **unique** class of $H^1(\Gamma,M/Z)$. Indeed on $G_L$ the restriction of $\delta_t(v)$ is exactly $f(-)v$, up to the choice of uniformizer, whence the quotient restriction is zero. Use inflation–restriction.
* Consequently, **if $c_v$ is a nonzero scalar multiple of the image of $\eta$, then $X(k)\ne\varnothing$**. By the cohomology exact sequence and the first observation, choose a single $t$ with $\delta_t(v)$ equal to that scalar times $\eta$. Hence $\eta$ is globally Kummer and its image, the Albanese torsor, vanishes. The theta intersection and Alexeev–Schreieder argument of fano-ambient gives a point. This requires no conjectural finiteness or Selmer control. The argument is existential. The parameter need not meet any previous local conditions, since it gives a point outright.

## 2. Neighbor and obstruction

Put $\mathcal O=\mathbf Z_3[\zeta]$, with uniformizer $\lambda=\zeta-\zeta^2$. Use the Tate lattice of $J$ with the harmless $\chi$ twist, so $T/\lambda T=M$. Indeed in $T_3J/3T_3J$, multiplication by $\lambda$ identifies the quotient by $\lambda$ with $J[\lambda]$ with a sign change. The perfect alternating pairing of the Tate lattice yields a perfect Hermitian form
$$
 h(x,y)=\langle\lambda x,y\rangle+\lambda\langle x,y\rangle .
$$
Its residual symmetric form $\beta$ is the one used in fano-higher, up to normalization. Choose a generator for the underlying Tate twist. For Galois $g$, $h(gx,gy)=\chi_3(g)\chi(g)\,g(h(x,y))$, where $\chi_3$ here is the full 3-adic cyclotomic character. The scalar multiplier is $1\bmod\lambda^2$. Unimodularity follows since $\langle\lambda x,T\rangle\subset 3\mathbf Z_3$ implies $x\in\lambda T$.

Choose an isotropic $\Gamma$-stable space $U\subset M$. Lift to a Witt decomposition $T=U_0\oplus E\oplus U_0^\vee$ with opposite free isotropic summands reducing to $U$ and its dual partner. Existence follows by lifting a residual hyperbolic pair, normalizing its cross pairing and correcting the self-pairings (two is a unit), or by orthogonalization and Hensel lifting. In these coordinates the matrix of $h$ is constant modulo $\lambda^2$ over $\mathbf F_3$, taking the middle form diagonal. Write the semilinear action modulo $\lambda^2$ as
$$
                  (1+\lambda f_g)\rho(g)\circ g_{\mathcal O}.
$$
The operator $f_g$ is self-adjoint for $\beta$, and the $f_g$ form a cocycle in $\chi\operatorname{Sym}^2(M^*)$ after identifying an operator with its associated symmetric form. This follows by multiplying two such matrices in $\mathcal O/(\lambda^2)=\mathbf F_3[\lambda]/(\lambda^2)$, where $g_{\mathcal O}(\lambda)=\chi(g)\lambda$. On $G_L$ this is the first digit in fano-higher.

Suppose $f_g U\subset U$ for $g\in G_L$. Restrict the symmetric forms to $U\times U^\perp$, retaining the symmetry on $U\times U$. Denote this space by $N_U$, and restriction to $U\times U$ by $N_U\to D_U=\operatorname{Sym}^2(U^*)$. Both restrictions are surjective on cochains, by extending symmetric matrices. We obtain
$$
 [n]\in H^1(\Gamma,\chi N_U),\qquad
 [o]\in\operatorname{im}\bigl(H^1(\Gamma,\chi N_U)
                         \to H^1(\Gamma,\chi D_U)\bigr).
$$
These are independent of the Witt lifts. Changing lifts by $1+\lambda a$ for a self-adjoint $a$ changes $f$ by a coboundary. Every such residual $a$ is realized: lift to a self-adjoint endomorphism by averaging with the adjoint, then use the Hermitian isometry $(1+\lambda a/2)(1-\lambda a/2)^{-1}$. Equivalently the same statements follow by considering the maps on a basis of $U$ and its dual in the matrix over the dual numbers. A scalar twist adds a multiple of the identity to $f_g$ and so does not change either class.

The obstruction $[o]$ vanishes **if and only if** some such choice gives the Galois-stable self-dual neighbor
$$
                      T'=\lambda^{-1}U_0\oplus E\oplus\lambda U_0^\vee.
$$
In fact the block sending $U_0$ to $U_0^\vee$ must vanish modulo $\lambda^2$. All other required divisibilities follow already from the residual flag $U\subset U^\perp$. The block condition is precisely vanishing of the $D_U$-valued cocycle after the allowed change of lift. The necessity for a general lift also follows from symmetry of $\beta(u,a u')$ on $U$ when $u+\lambda a u$ is still isotropic modulo $\lambda^2$. If even $[n]=0$, the first-order cocycle can be made to preserve $U$ for **all** $g$. In that case the residual neighbor has $U^\perp/U$ as an orthogonal summand. The remaining summand is an extension of $\chi U$ by $\chi U^\vee$, with possible skew corner from the second-order block. In rank one this corner vanishes by orthogonality. Neither vanishing implies irreducibility of the neighboring first-digit algebra.

When $U=Z$ as in §1, $\chi N_Z\simeq M/Z$ by evaluation on $v$, using the form $\beta$. Under this identification $[n]$ is $c_v$ up to a fixed unit. In particular $[o]$ is its pairing with $v$. The assertion follows by taking a constant residual lift of $v$ in the preceding coordinates: $\chi(g)\rho(g)v=v$, so dividing that lift once gives the cocycle $f_gv$, up to the common unit.

## 3. Computation for the larger Sylows with a negative involution

Use the Weyl basis $h,e_1,e_2,e_3,z$ in fano-Weyl and put $u=e_1+e_2+e_3$, $D=\langle z,u\rangle$. For $P,B,C_9$ the only possible invariant isotropic line and plane are respectively $z,D$ by the length-five Jordan block. For $H$ the possible lines are in $D$ and only that plane can occur, by fano-higher §10. A line name below denotes its span. The negative involution $x$ in the joint image has line component

* $1$ for independent sign,
* $b$ for the involution negating the three middle coordinates only,
* $s$ for negative coordinate transposition $(12)$ on the middle and simultaneous negation of $h,z$,
* $bs'$ with $s'=p^2 s p^{-2}$, so its underlying transposition is $(13)$.

The first pair of columns after $U$ are the dimension of the domain of the cohomology map in §2, and the dimension of its image, respectively. The bounds are on *possible* obstruction spaces, not statements about the actual image of any fixed surface. Column $l$ is only for a line with character $\chi$. There it is the dimension of the image of $H^1(\Gamma,M)$ in $H^1(\Gamma,M/U)$. In every such line case the projected $\eta$ pairs nontrivially with its generator. The last column records whether the other direction after imposing zero pairing projects nontrivially into $H^1(\Gamma,M/D)$.

| $S$ | $x$ | $U$ | $n$ | $o$ | $l$ | extra projects |
|---|---|---|---:|---:|---:|---|
| all | $1$ | all | 0 | 0 | | |
| $P$ | $b$ | $D$ | 2 | 1 | | |
| $P$ | $b$ | $z$ | 0 | 0 | | |
| $P$ | $bs'$ | $D$ | 3 | 1 | | |
| $P$ | $bs'$ | $z$ | 2 | 1 | 1 | yes |
| $P$ | $s$ | $D$ | 3 | 2 | | |
| $P$ | $s$ | $z$ | 2 | 1 | 1 | yes |
| $B$ | $bs'$ | $D$ | 2 | 0 | | |
| $B$ | $bs'$ | $z$ | 2 | 1 | 1 | no |
| $C_9$ | $bs'$ | $D$ | 2 | 1 | | |
| $C_9$ | $bs'$ | $z$ | 1 | 1 | 1 | |
| $H$ | $b$ | $D$ | 4 | 3 | | |
| $H$ | $b$ | $z$ | 0 | 0 | | |
| $H$ | $b$ | $u$ | 2 | 1 | 2 | no |
| $H$ | $s$ | $D$ | 6 | 6 | | |
| $H$ | $s$ | $z$ | 2 | 1 | 2 | no |

The independent row follows at once by the central negative involution. For the other rows the companion calculation enumerates all negative normalizing involutions up to conjugacy in $N_W(S)$ and multiplication by $S$, neither operation changing the joint subgroup up to conjugacy. For each, take representatives of invariant lines up to its signed normalizer. To compute $N_U$ use the entries of the symmetric matrices on a basis of $U$ extended to $U^\perp$, apply inverse substitution with the sign, and list entries on $U\times U$ first. Compute 1-cocycles by assigning unknowns to the generator values and imposing consistency around all Cayley edges. Divide by principal cocycles and take the rank of restriction modulo principal cocycles on $D_U$. For quotient modules repeat using a basis modulo the prescribed space and the line cocycle of fano-Weyl. This computes all columns by ordinary elimination over $\mathbf F_3$.

## 4. Consequences and precise limitations

* For the coupled $C_9$ with $f(G_L)$ preserving $z$, **either the first digit can be made to preserve the line on all of $G_k$ or $X$ has a rational point**. This needs no enumeration: on $M/Z$ the cyclic generator is one block of length four. The norm is zero and the coinvariants are one-dimensional. Restriction to $C_9$ injects in degree one by transfer. The line cocycle has nonzero top value by the formulas for the cyclic generator $r_1p$, so it spans. Apply §1.
* For coupled $P,B$ with $Z$ of character $\chi$, if the actual $[o]\ne0$ and $c_z$ lifts through $H^1(\Gamma,M)$ then the same shortcut applies. The lifting condition is automatic only for the *absolute* group. The extra dimension in the table must not be discarded. Its connecting class is nonzero in $H^2(\Gamma,Z)$, but its inflation to absolute cohomology must vanish for it to occur here.
* For $B,H$ in the line cases with $[o]\ne0$, some multiple of $\eta$ minus a torsion Kummer projects to zero in $H^1(k,M/D)$, by the last column. This is weaker than vanishing modulo the line. It does not force a point by §1. For $P$ even this stronger projection to $D$ need not vanish in the abstract module calculation.
* The degree of a prime-to-three preliminary extension is harmless when the shortcut supplies a point, by Alexeev–Schreieder. No use of extensions of degree three to kill an actual first-digit obstruction is justified by this argument.
