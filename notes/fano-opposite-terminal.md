# Opposite signs on a repeated pair, with one split and one inert terminal prime

This is a conditional finite-level reduction of the scalar \(H_3\) problem. It avoids prescribing any mutual residue symbol between the two terminal primes. Its first-Selmer size and middle-coordinate hypotheses are inputs still to be arranged.

## 1. Coordinates and elliptic data

Use the Witt coordinates and notation of fano-two-primes-elliptic, with
\[
 M=D\oplus e\oplus D^*,\quad D=\mathbf F_3^2,\quad
 \rho(g)(d,m,p)=\big(d+r m+(zJ-\tfrac12rr^t)p,\ m-r^tp,\ p\big)
\]
for positive \(g\), where \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). Here \(K=k(\mu_3)\) is quadratic, \(S=H_3\), and the negative involution \(c\) has signs \(\Delta=(+,-)\) on \(D\), opposite on \(e\) and the same two on \(D^*\). By opposite on \(e\) we mean \(c e=-e\), as forced by the invertible alternating top component \(p_\eta=Jr\) and equivariance. Thus \(r=(b,a)^t\) with \(a\) additive and \(b\) a character of sign \(\chi\). Here \(a,b\) are independent on \(G_K\), and \(c\) negates the central parameter. Extend the coordinates to \(gc\) using the positive element \(g\).

Let the scalar elliptic use the model of fano-two-primes-elliptic §1 in which the positive residual Selmer \(A_E\) is additive and the opposite \(B_E\) has coefficients \(\chi\). Assume
\[
 A_E=\langle a,\gamma\rangle,\qquad B_E=\langle b,\tau\rangle
\]
with \(\tau\) the torsion Kummer class, and with some designated split place of scalar inertia so that the only primary torsion over \(K\) is in the first kernel. Assume the trace-zero norm prescription for \(a\) is locally possible. The first local membership suffices since its actual points supply local divisions and plane elements. We do not require an old global two-layer lift. Assume also that the fivefold has the repeated pair of this character and its \(\chi\)-twist. Contraction of the lattice with the two primitive elliptic axes gives the two residual projections, and the two inclusions are those of \(D\). The arguments use their preservation of local Kummers. One can use actual homomorphisms approximating the indicated maps as in paper/properprecision.tex.

Take the cubic norm over \(L=k^{\ker a}\) as in fano-two-primes-elliptic §2, but demand **one split prime** \(p\) and **one inert prime** \(q\) with
\[
 {\rm Fr}_p:\rho=1,\quad \gamma=1,\quad\tau\ne0,\qquad
 {\rm Fr}_q:\rho=c,\quad\gamma=-1 .
\]
The finite testing extension is a three-group extended by the sign. To see compatibility, set the total Artin sign negative by local scaling at an inert place, adding one if necessary. Multiplying an old plane element by a base scalar changes its norm by a cube and a local uniformizer toggles the sign. The product kills all additive characters from the base by the norm prescription and reciprocity. On the line image of \(G_L\), which is \(\langle b,\mathrm{center}\rangle\rtimes\langle c\rangle\), the abelianization sees only the sign because \(c\) inverts the two three-directions. First choose a positive element trivial on lines with \(\gamma=1,\tau\ne0\). Their independent readings on the positive kernel of the lines follow from parity, the independence of \(\gamma\) from \(a\), and the scalar reference inertia for \(\tau\). The second Frobenius is then any lift of the remaining Artin product, corrected by a commutator of \(G_L\) to have line action \(c\). The terminal norm lemma chooses the primes with these Frobenii. It gives the new point realizing \(a\), on a twist ratio of character \(\xi\) trivial locally at the old places and unramified off the old places and \(p,q\), with valuation one at both.

At a fresh prime with old Frobenius \(g\) and new scalar inertia, the residual local Kummer spaces for the two signs change from the unramified spaces to transverse spaces whose inertia readings are the full Frobenius eigenspaces for the *opposite* sign. Indeed over the unramified extension killing \(g\) on the residue module, all three-primary local points are in the first kernel, by the scalar inertia condition and invertibility of \((\sigma-1)/\lambda\). The first Kummer map is an isomorphism onto its inertia readings. Descent through a degree-two unramified extension takes invariants.

For \(E\) the old two-site evaluation ranks are \(1,1\), and the new local inertia dimensions are \(1,2\). The old \(A_E\) has kernel \(\langle a\rangle\), and the old \(B_E\) has kernel \(\langle b\rangle\). Reciprocity against the old opposite Selmer forces the new inertial images into the corresponding annihilators, of respective dimensions \(0,1\). The new torsion Kummer \(\tau+\xi\) realizes the latter dimension up to the scalar convention. Thus
\[
 A_E'=\langle a\rangle,\qquad B_E'=\langle b,\tau+\xi\rangle .
\]
The actual point realizing \(a\) is nontorsion since the positive sign has no torsion Kummer. By finiteness of the primary Tate--Shafarevich groups, the sum of the residual dimensions modulo torsion agrees with rank modulo two. It is two, so the elliptic rank is exactly two and both first classes are Kummer.

## 2. Sufficient old fivefold dimensions

Write \(\mathcal A,\mathcal B\) for the old first Selmer spaces of \(M,M\chi\). Assume
\[
                  \dim\mathcal A=9,\qquad \dim\mathcal B=7 .
\]
The inclusions of \(D\) give pure subspaces of dimensions \(4,3\), respectively. Indeed a coboundary in the pure subspace must come from a vector whose top coordinate is zero, since the middle shift sees all of \(D\) on the positive group. Its middle coordinate then gives a multiple of \(r\), which is a coboundary only in the negative grade. The top components of the two spaces have the forms
\[
 p_x=(A_xa+u_x\gamma,\ B_x b+v_x\tau)^t,\qquad
 p_y=(C_yb+u_y\tau,\ D_y a+v_y\gamma)^t .
\]
Here and below use actual representatives vanishing on a chosen negative involution on the finite data. The residual projections to the two elliptic kernels give these expressions. Require the maps to \((u,v)\) to be surjective on both spaces. On their kernels, subtract from the first grade the unique multiple of the mark making \(p_x=S_xr\) symmetric. In the second grade \(p_y=S_y r\) is already symmetric. Thus
\[
 S_x=\begin{pmatrix}0&f_x\\f_x&0\end{pmatrix},\qquad
 S_y=\begin{pmatrix}g_y&0\\0&h_y\end{pmatrix},\qquad
 m=\mu-\tfrac12r^t S r .
\]
These formulas hold directly on the positive subgroup, and the displayed \(\mu\) extends as a character of sign \(\chi\) in the first grade and additive in the second by equivariance under \(c\). The middle character is well-defined modulo \(b\) and \(a\) respectively from changing representatives. Define two-dimensional spaces
\[
 V_A=\ker(u,v)_{\mathcal A}/(\langle\eta\rangle+\text{pure}),
 \qquad
 V_B=\ker(u,v)_{\mathcal B}/\text{pure}.
\]
Assume the following elementary conditions on the linear maps:
* \(f\ne0\), and \(\mu\bmod b\) does not vanish on \(\ker f\subset V_A\).
* \(g\ne0\), and \(\mu\bmod a\) does not vanish on \(\ker g\subset V_B\).

The claim is that the Frobenii above can be chosen so the evaluation ranks of \(\mathcal A,\mathcal B\) are **both six**.

For the first Frobenius, arrange the \(\mu\) evaluations on the indicated one-dimensional kernels nonzero, simultaneously with the required evaluation of \(\gamma,\tau\). The signs separate these prescriptions, and within either sign they require avoiding the union of at most two proper subspaces. One can then scale the positive even component to make \(\gamma=1\). Every such evaluation can be made on the positive kernel of the lines because the only lost characters of the two signs are \(a,b\).

In either grade the top row contributes rank two, read at \(p\). On its kernel the middle has rank one by the choice of the first Frobenius. For \(\mathcal A\) the middle of the second Frobenius is invisible. For \(\mathcal B\) the two middle values sum to zero since \(\mu\) is additive and \(r\) vanishes. The two pure rows in the bottom contribute rank two, one from \(\gamma\) with opposite readings and one from \(\tau\) visible only at \(p\). The missing bottom coordinate is the sum on the component fixed at \(q\), namely component one for \(\mathcal A\) and component two for \(\mathcal B\).

For positive elements \(l,h\) of \(G_L\) with \(r(l)=(1,0)^t=v,\ r(h)=0\), multiplication of the second Frobenius on the left by \([l,h]\) preserves its Artin class over \(L\), line image, and all indicated ordinary characters. Its change to the bottom coordinates on our top kernels is
\[
               v\mu(h)-z(h) J S v .
\]
Indeed the line actions commute, and the cocycle on the commutator is \((\rho(l)-1)x(h)-(\rho(h)-1)x(l)\). Choose \(h\) a positive commutator with \(z(h)=1\), so every middle character vanishes there. Thus our changes to the two missing bottom coordinates are \(-f_x,+g_y\). Each is nonzero on the kernel of its respective chosen middle row because the middle was made nonzero on \(\ker f,\ker g\). Taking the zeroth, first or second power of the same commutator avoids the at most two forbidden scalars. This gives the two ranks six simultaneously, independently of unknown mutual residue data.

## 3. Conclusion under those hypotheses

At the split prime and inert prime the total new local inertial dimensions are \(8,7\) for the two grades of \(J\). Reciprocity against the old opposite spaces bounds the new global inertial dimensions by \(8-6=2,\ 7-6=1\). The new unramified kernels have dimensions \(9-6=3,\ 7-6=1\). Thus
\[
                   \dim\mathcal A'\le5,\qquad
                   \dim\mathcal B'\le2 .
\]
Two dimensions are torsion, from the two invariant lines in \(D\) over \(K\). The rank of \(J\) is at least four from its two isogenous elliptic factors. It is odd by the original even sum of the two old residual dimensions, since the new local comparison changes their difference by one. This uses Poitou--Tate on changing the local conditions and the ordinary parity formula under the stated finiteness assumption. Hence rank is at least five, equal to the upper bound from the residual dimensions modulo torsion. Every residual Selmer class is therefore Kummer. In particular \(\eta\) is Kummer, since it remained Selmer at the new primes (its localization is already zero).

### Unresolved point

There is no proof here of the pre-terminal dimensions or middle-coordinate hypotheses. The preliminary idea of dimensions \(8,8\) does **not** give the two ranks six because the unavoidable kernel of \(\mathcal A\) already has dimension at least three. The dimensions \(9,7\) and the indicated independence assumptions are a sufficient criterion, not an assertion that local geometry or the Euler constraints always permit them.
