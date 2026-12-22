# Branch cutting when the extra derivative is dependent

Draft, 22 December 2026. This is a supplement to reverse-rank.md, reverse-balanced.md and reverse-lower.md. All notation refers to those notes. The simultaneous prime prescriptions use relative-chebotarev.md. This note does not claim a general theorem for exchanged axes.

## 1. Inputs

Keep \(u,U\) independent and \(w\ne0\). Assume there is a nonsplit multiplicative place away from 3, as in reverse-balanced.md §7. Replace independence of \(u,U,h\) by
\[
                            h=\alpha u+\beta U .
\]
We use an additional split local input allowing at least one site \(p_*\) with
\[
 w=u=U=h=0,\quad T=c=0,\quad
 \gamma\ \text{nonzero unramified},\quad
 Y_B^{\rm loc}=X_B^{\rm loc}=0\oplus H^1 .
 \tag{1}
\]
This notation identifies the two coefficient fields by the local splitting. We require the local lower compatibility of reverse-local.md. Such a site is provided by a multiplicative completion with \(Q\) on the nonidentity 3-component, after split extension and the corresponding initial choices. In the case \(\alpha=0,\beta=-1\) use at least twelve such sites. Insert a fixed extension degree by adding a multiple of 24 to the existing degree, using identical copies in multiples of 24 at one place and padding the other places by triples of the standard eightfold data. This preserves all cubic sums and the preterminal Euler indices.

The argument below covers all \((\alpha,\beta)\ne(0,0)\) with these additional inputs. For \((0,0)\) it gives a criterion using one scalar Selmer index.

## 2. Replacement of the pressure probe

Keep \(\theta\) in case A only. Use a single sign character \(n\) in the pair \(\nu=(0,n)\). At one copy of (1) prescribe its valuation to be 1. At every other preceding place prescribe it to be trivial. Take one additional split prime \(p_2\) of valuation 1, with all of \(w,u,U,\theta\) locally trivial.
 These choices are possible by the abelian ray and sign independence of reverse-rank.md §2. The only prescribed ramification so far is at a split site with \(w=0\). At \(p_2\) use type \(x\), \(T=c=n\). Then \(\nu\) is preterminal in \(X_B\) and \(L(n)\ne0\), with just the chosen copy of (1) contributing. The same assignment preserves all earlier probes. At every later auxiliary place require \(n=0\).

Retain the triple of type \(r\) sites with \(0\ne w=u,\ U=-u\) and all earlier probes zero, including \(n\). Add a type \(x\) site with \(u=w=0,\ U\ne0\) and the same zero probes. These are possible by independence of \(u,U\) and private supports. In particular \(h\) has the value determined by them, and it may vanish. The second probe condition of reverse-lower.md §1 now follows without varying \(h/w\). In its notation, a test \((j\gamma,lw)\) at (1) has \(j=0\), since the branch first component is zero. Then at any of the three type \(r\) sites the unramified \(l w\) cannot be on the ramified line \(\langle c\rangle\) unless \(l=0\). For this assertion, the first component zero forces the coefficient of the ramified first column to vanish and then the coefficient of the second column to vanish, using \(U\ne0\). The ordinary unpaired line is \(\langle c\rangle\).

Keep the ordinary probes \(P,\psi_0,I=\langle\eta_i\rangle\) and sign probes \(\Delta\) as in reverse-balanced.md §8. Their construction needs independence of \(U,u\), but no independence of \(h\). Define
\[
                 H_Y=\langle P,\psi_0,I,w\rangle,\qquad
                 H_X=\langle\Delta,\theta,n,u,U\rangle .
\]
Throughout the subsequent branch cut we have
\[
             Y_B\cap H_Y^2=P^2,\qquad
             X_B\cap H_X^2=\Delta^2+\langle (0,n)\rangle.          \tag{2}
\]
For the first equality, the private type \(s\) sites rule out \(\psi_0,I\) by ramification, and the type \(r\) sites rule out \(w\) by transversality. For the second, subtract \(\Delta^2\). The extra type \(x\) site forces the two coefficients of \(U\) to vanish, and the type \(r\) triple then removes the two coefficients of \(u\). The private type \(s\) place of \(\theta\) forces its two coefficients to vanish by ramification, and (1) excludes \(n\) from the first coordinate. The reverse inclusions are by protection of the probes.

## 3. Two choices of slope

A new split type \(x\) prime can have
\(w=u=0,\ U=1\).
A new type \(r\) prime can have
\(w=u=1,\ U=-1\).
All other generators of \(H_X,H_Y\) are required to vanish in both cases. These prescriptions coexist by private ramification and the separation of ordinary and sign characters. The matrix in (3) of reverse-rank.md is respectively
\[
              M_x=\begin{pmatrix}0&1\\-\beta&0\end{pmatrix},
       \qquad M_r=\begin{pmatrix}0&-1\\\beta-\alpha&0\end{pmatrix}.
\]
If \(\alpha\ne0\), these matrices have no common invariant line. Their sum would preserve such a line, forcing it to be the second coordinate, which \(M_x\) does not preserve. Also, if \(\beta=1\), already \(M_x\) has no invariant line.

Suppose one of these two hypotheses holds, and \(\dim Y_B>6\). Then \(\dim X_B>7\) by the index. At either type of site the sign evaluation \(E_X\subseteq\mathbf F_3^2\) on \(X_B\) can be made nonzero, by (2). 
On the ordinary side choose some element of \(Y_B\) and a functional vanishing on \(H_Y\) giving a nonzero two-vector \(v\) on this element. If \(v\) does not span an invariant line of \(M_x\), take type \(x\). Otherwise \(\alpha\ne0\). Take type \(r\) and add a multiple of the functional to a fixed extension of the prescribed ordinary values. The resulting vectors on our element have the form \(v_0+t v\). Each invariant line of \(M_r\) rules out at most one \(t\), and there are at most two such lines. If there is none, avoid just the possible zero. Thus the resulting ordinary image \(E_Y\) is nonzero, and when one-dimensional is not invariant under the chosen matrix. Apply reverse-rank.md §4 to decrease dimension strictly.

If a site of type \(r\) was used, follow it by two more of type \(r\) with the same constant evaluations and the same nonzero valuation class of \(c\), so that the triple leaves all required ray sums unchanged. At the latter two sites mere nonincrease suffices. As long as both spaces are larger than target, at the current site choose a nonzero evaluation on each by (2), imposing the same earlier linear restrictions as at the first prime. Loss of at least one ordinary dimension and possible gain of at most one suffice. If already at target, both evaluations are zero. In the relaxed ordinary space there is a subspace of possible valuation vectors, with units uniquely determined linearly by those valuations since old evaluations vanish. Extend this linear map to a matrix \(J\) on \(\mathbf F_3^2\). The new graph has slope \((aI+M_r)/i\) with fixed nonzero valuation class \(i\) and free unit \(a\). Choose \(a\) so
\(\det(aI+M_r-iJ)\ne0\).
This is possible since the determinant is monic quadratic, and it prevents growth. Thus the triple still achieves strict overall decrease. Iteration gives \(Y_B=P^2,\ X_B=\Delta^2+\langle\nu\rangle\).

## 4. A scalar preliminary cut for a common eigenline

It remains to treat \(\alpha=0,\beta=-1\), and optionally \(\alpha=\beta=0\). Let \(\mathcal L\) be the invariant lines of \(M_x\) in \(\mathbf F_3^2\). For \(\beta=-1\) they are \(y=\pm x\). For \(\beta=0\) there is just the first coordinate. For each \(\ell\in\mathcal L\) let \(Y_\ell\subset H^1(k,\mathbf F_3)\) have the local conditions \(y e_\ell\in Y_B^{\rm loc}\), with \(e_\ell\) any fixed generator. Write \(X_\ell^*\subset H^1(k,\chi)\) for the Selmer group with the orthogonal scalar conditions. Put
\[
                  e_\ell^{\rm ind}=\dim Y_\ell-\dim X_\ell^* .
\]
The sufficient scalar condition for the proof is
\[
                       e_\ell^{\rm ind}<-\dim H_X
                       \quad(\ell\in\mathcal L).                    \tag{3}
\]
It is preserved by the type \(x\) and type \(r\) switches below. Indeed the corresponding graph preserves \(\ell\), so the scalar condition changes from a line to a transverse line at each such switch.

When \(\beta=-1\), (3) holds with twelve sites as in (1). Both invariant lines are anisotropic for the residual bilinear form, which is antidiagonal by reverse-lower.md §1. At a split finite place the full local Kummer space is self-annihilating under that form and local duality. Thus the scalar condition is isotropic for the nondegenerate local scalar pairing. Its dimension is at most 1 away from 3 and \(1+[k_v:\mathbf Q_3]/2\) over 3. At a nonsplit finite place, necessarily away from 3 in this setup, the ordinary local space already has dimension one. At (1) the scalar condition is zero. 
In the scalar Greenberg–Wiles formula the global term is 1, real places are absent, the complex contributions cancel the stated upper bound for the excess at 3, and every site (1) contributes \(-1\). Thus \(e_\ell^{\rm ind}\le1-12\), whereas \(\dim H_X\le7\). The isotropy argument does not give this when \(\beta=0\).

Assume (3). First use only type \(x\) switches with the restrictions of §3, preserving all marked probes. For each \(\ell\), \(Y_\ell\supset P\). If it is oversized it has an element outside \(H_Y\), by (2). Simultaneously make the ordinary evaluation nonzero for every oversized group. On the sign side require nonzero evaluation on each \(X_\ell^*\), possible since by (3) its dimension exceeds \(\dim H_X\). These choices use avoidance of at most two proper affine subspaces on each side. The sign evaluations forbid new valuation in each scalar ordinary group, and thus an oversized one decreases strictly. No restriction on temporary growth of the full branch groups is needed. Continue until \(Y_\ell=P\) for every invariant line.

We claim that whenever \(Y_B\) is still oversized, the ordinary evaluation can be made nonzero and not contained in any \(\ell\). Otherwise for some \(\ell\) the projection
\[
                 Y_B\longrightarrow H^1(k,\mathbf F_3)
\]
along \(\ell\) takes values in \(H_Y\): if each invariant line separately could be avoided, both could be avoided together by linear avoidance. In this projection the coefficients of \(\psi_0\) and the \(\eta_i\) vanish by their private type \(s\) sites where the full branch condition is unramified. The coefficient of \(w\) vanishes too: at the type \(r\) triple the projected graph is a transverse line, since its slope preserves \(\ell\), and the other probes there vanish. Thus the projection takes values in \(P\). Subtracting elements of \(P^2\), this puts the rest of the ordinary classes on the line \(\ell\), so \(Y_\ell=P\) implies \(Y_B=P^2\), a contradiction.

Choose this ordinary evaluation, and on the sign side avoid zero evaluations on \(X_B\) and all \(X_\ell^*\). These restrictions are possible by (2),(3), since at most three proper affine subspaces need be avoided and the requirement for \(X_B\) deserves the following qualification. Over \(\mathbf F_3\), three affine hyperplanes can cover if parallel. But for the \(X_\ell^*\) conditions there is abundant freedom: \(\dim Y_\ell\ge3\), so (3) gives \(\dim X_\ell^*-\dim H_X\ge4\). The forbidden sets for those conditions have relative size at most \(3^{-4}\), whereas that for \(X_B\) has size at most \(1/3\). The sign choice is therefore possible. The type \(x\) step of reverse-rank.md §4 cuts the full space strictly without regrowing any \(Y_\ell\). This finishes the iteration.

## 5. Conclusion and limitations

Proceed with the scalar cut and terminal choices of reverse-balanced.md §§7–8, replacing \(\nu\) there by \((0,n)\). The evaluation of \(n\) at the exceptional prime is nonzero by \(L(n)\), exactly the pressure needed there. All prerequisites of the lower test are retained, in particular the three common sign probes, the exclusions in §2 above and the extra type \(x\) sites for the ordinary companion probe. This result still depends on the common local, geometry, prime and lower-matching arguments. It does not remove the need for a nonsplit multiplicative place and at least one site (1), and gives only the extra criterion (3) when \(h=0\).
