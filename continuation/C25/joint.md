# C25. Joint inherited variation and a nondegenerate eight-dimensional block

22 December 2026. Continue [moving.md](moving.md) with the full rotation image. Assume the projected geometric vanishing (33) of [C12/projected.md](../C12/projected.md) on the seed. No finiteness of Sha is assumed. The statements below are over one final number field with one final twist, retaining the two actual elliptic points, the required first common condition and the sign parity already chosen. The nondegeneracy result concerns **specified subspaces** only.

## 1. Joint parameters

Let $H$ be a finite-dimensional conjugation-stable space of scalar characters over the current positive field containing all coordinates of $S,S_P$, the entries of $B$, the scalar digits $\tau,c$ and $W=\langle b_0,\psi,\gamma\rangle$. In this note $W$ denotes just the three-dimensional character space. Use $s$ for conjugation. The signs of $b_0,\psi,\gamma$ are $\epsilon,+,\delta$, respectively. Under the scalar change of moving.md the formula (19) of variation.md continues to hold for any pair of old mixed classes of equal sign. It only uses the change of the scalar action and the vanishing of the two inherited tests at every new ramified place. Include the old mixed-pairing primitives in the auxiliary field too.

Each slope $a=0,1,-1$ therefore supplies an arbitrary alternating form $\Lambda_a$ on $H$ with $b_0+a\psi$ in its radical. Indeed decomposable forms on the quotient span all alternating forms, and §4 of moving.md makes every dual reading on that quotient available. On simultaneous sign comparisons use $\Lambda_{\epsilon a}=s^*\Lambda_a$. This amounts to adding each probe and its conjugate, with coefficients available in $\mathbf F_3$ and two invertible. Conversely averaging gives all the changes with this symmetry.

Set $A=\sum_a\Lambda_a$, $J=\sum_a a\Lambda_a$. Up to the fixed nonzero normalizations in the two pairings, the changes relative to $n$ times the previous values are
$$
 \begin{split}
 \Delta B_{\rm CT}(Y,Z)&=A(Y_e,Z_e)-A(Y_r,Z_r)+A(Y_t,Z_t),\\
 \Delta\Phi(Y)&=R(Y_r)+T(Y_t),\qquad
 R=A(\psi,-)+J(b_0,-),\quad T=-J(\gamma,-).
 \end{split}\tag{37}
$$
The first line is on old mixed tests, the second on old positive projected tests. Orthogonality of opposite signs follows also by the symmetry of $A$. The complete restrictions on the triple $A,R,T$ are
$$
 \begin{gathered}
 s^*A=A,\qquad s^*R=R,\qquad s^*T=\epsilon\delta T,\\
 A(b_0,\psi)=0,\quad R(b_0)=R(\psi)=T(\gamma)=0,\\
 T(\psi)=-A(b_0,\gamma),\qquad
 T(b_0)=R(\gamma)-A(\psi,\gamma).\tag{38}
 \end{gathered}
$$

Indeed the radical condition gives $J(\psi,-)=-A(b_0,-)$ and $A(b_0,\psi)=0$. This and (37) give all the displayed restrictions. Conversely prescribe the three rows
$$ J(\psi,-)=-A(b_0,-),\quad J(b_0,-)=R-A(\psi,-),\quad J(\gamma,-)=-T.$$
Their alternating compatibility is precisely (38). Extend to an alternating form on $H$ and average for $s^*J=\epsilon J$. Choose another alternating form $C$ with $C(\psi,-)=-J(b_0,-)$ and $C(b_0,-)=A(b_0,-)$, which are compatible, and average for $s^*C=C$. Put
$$ \Lambda_0=A-C,\qquad \Lambda_{\pm1}=(C\pm J)/2.$$
The three radical conditions and signs hold. This proves (37)–(38).

It follows that after *any* feasible projected prescription the entire invariant space of forms $A$ with $A|_{W\times W}=0$ is still freely available as an increment to the mixed pairing. If the projected prescription is itself zero on every projected test supported on $W$, one can take $R|_W=T|_W=0$ by extending the functional on $S_P^+$ through the quotient by the rotation coordinates and averaging. In that case the final $A$ can be **any** such form vanishing on $W\times W$, with no fixed offset.

For reference, on a selected signed mixed subspace $V\subset S$ the remaining independent changes are dual to the image of
$$ Y\wedge Z\longmapsto
  Y_e\wedge Z_e-Y_r\wedge Z_r+Y_t\wedge Z_t
   \quad\bmod\ \bigwedge^2 W\tag{39}
$$
on equal-sign pairs. The map uses the same scalar exterior square for both signs. One cannot deduce independent choices on each projected coordinate or each signed pairing just from separate surjectivities.

## 2. Two consecutive moves

Subscripts $0,1,2$ label the seed and two successive specializations. Write $K_i$ for the successive positive fields, $D_i=\tau_i I+B$, $U_i=D_i M$, $X_i=c_i e+\psi r$ and $V_i=U_i+\langle X_i\rangle$. We omit restrictions to larger fields in these expressions. At each step include in the protected set all previous bad data and the finite fields of all coordinates used so far.

In the first move choose $\Phi_1(\operatorname{res} S_{P,0}^+)=0$ by (30) of moving.md. All old mixed and projected first classes survive. The old rotation-supported projected tests over $K_1$ are **exactly the restrictions** of the old ones over $K_0$:
$$ S_{P,1}\cap(W\otimes P)=\operatorname{res}\big(S_{P,0}\cap(W\otimes P)\big).\tag{40}$$
For the reverse inclusion in the direction needing a check, an inherited projected test over $K_1$ satisfies every old condition at the protected places because these split into copies with the old scalar up to cubes. Elsewhere the characters of $W$ are unramified and satisfy the old unramified condition automatically. This proves (40). Thus the projected correction needed in the second move is zero on all rotation-supported tests. No separate geometric vanishing for a newly arising test is needed at this step.

In each move $\tau_i,c_i$ for $i\ge1$ are independent modulo the scalar characters inherited from the preceding field. At the degree-one ramified branch for a fresh output of slope $0$ one reads nonzero $\tau_i$ inertia and zero $c_i$ inertia. At a nonzero slope the second reading is nonzero. Any inherited character in their span would be unramified at the underlying primes, by the existence at each prime of an unramified-scalar branch of local degree prime to three. Such a branch exists by the sum $n-1$ as in probes.md. Hence the coefficients both vanish. The seed $\tau_0,c_0$ are independent modulo $W$ and the entries of $B$ by the same two inertia readings at the seed outputs, which are good for the fixed untwisted data. These statements also show $V_0,V_1,V_2$ have dimension four and their sum on the final field is direct, since no nonzero linear combination of $\tau_i m+c_i j e$ has all its coefficients inherited.

Apply (37) to the second step, again killing $\Phi_2$ on **all** inherited $S_{P,1}^+$. This is possible by (40) and (38) with $R,T$ zero on $W$. Independently take $A$ supported on the two pairs
$$
 A(\tau_0,\tau_1)=1,\qquad A(c_0,c_1)=1,\tag{41}
$$
zero on all other basis pairs, using a conjugation-stable complement containing $W$ and every entry of $B$. Such a complement exists by the independence just proved and exactness of taking signs. The signs in each pair agree, so $A$ is invariant.

Over $K_1$ the form on $V_0\oplus V_1$ has zero cross block and is zero on $V_1$. In fact $U_1$ is torsion and the $X_1$ row on $V_0$ is zero by the projected prescription and sign orthogonality. The form on $V_0$ is immaterial. At the second move (41) produces an invertible cross block on $V_0,V_1$: in the ordered bases $D_i e,D_i r,D_i t,X_i$ it is a nonzero common multiple of $\operatorname{diag}(1,-1,1,1)$. This follows immediately from (37) since all other entries of the four columns are from the complement. It does not change the zero diagonal block on $V_1$. An alternating matrix with this invertible cross block and zero second diagonal block is nondegenerate, by testing against each block in turn.

Consequently on the final field
$$
 \boxed{\begin{split}
 B_{{\rm CT},2}|_{V_0\oplus V_1}&\ \text{is nondegenerate},\\
 \operatorname{rad}\big(B_{{\rm CT},2}|_{V_0\oplus V_1\oplus V_2}\big)&=V_2=U_2\oplus\langle X_2\rangle,\\
 \Phi_2(\operatorname{res} S_{P,1}^+)&=0.
 \end{split}}\tag{42}
$$
For the second line $U_2$ is torsion and $X_2$ pairs to zero with all inherited mixed tests by the third line. The third line also treats $S_P$ elements which have no global mixed lift. The hypothesis at the beginning concerning C12's geometric vanishing is only used in the first move.

Any radical element of the **full** mixed pairing has trivial projection to the nondegenerate eight-dimensional summand in its orthogonal splitting. The full primary radical may still be larger than $V_2$, and $X_2$ need not pair trivially with classes not accounted for in (42). In particular (42) does not suffice to invoke the finite-Sha stopping criterion. The obstruction is the contribution of new tests over each extension. Changing to the final scalar retains the literal elliptic points from its own affine construction, without asserting the earlier points are points of the final elliptics.

## 3. Checks

[moving_check.py](moving_check.py) and [moving_check.txt](moving_check.txt) enumerate twelve projected annihilator cases, including dependent and zero rotations, check the change by the transported middle lift in 729 cases, and check that the residual ranks after a projected prescription in dimension five are exactly the dimensions of invariant alternating forms zero on the rotation plane pairs for all four sign combinations. These finite checks support the algebra only.
