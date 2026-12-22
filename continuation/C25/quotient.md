# C25. The order-nine quotient and completeness of the projected parity rows

Use the setting and local hypotheses of [C17/projected.tex](../C17/projected.tex) and the permutation notation of [C17/weyl_parity.py](../C17/weyl_parity.py). This concerns the rational three-primary Selmer representation of a full Weyl extension, separately from the rational solubility question. I checked the fourteen original dihedral applications and the semidihedral local orbit proof. An additional row gives a stronger bound. In fact the resulting rows generate the parity rows from **all subquotients** in this group of the two types used below.

## 1. New row and bounds

Set
$$
  g=(21436321435463),\quad b_0=(2324632),\quad
             J=\langle g\rangle,\quad Y=\langle g^3\rangle .
$$
The orders of $g,b_0$ are nine and two, and $b_0 g b_0=g^{-1}$. Take the dihedral quotient of order **six**
$$
     L^Y/L^{\langle g,b_0\rangle},\qquad K=L^J .
$$
The same [Mazur–Rubin theorem 6.4 and proposition 5.2](https://arxiv.org/pdf/math/0512085#page=13) as in C17/projected.tex gives zero parity for the trace of $g$ on $\mathcal S(L)^Y$. A fixed nonsplit cubic place has inertia divisible by three in the quotient, hence also in the original extension. Thus it is good away from three by hypothesis; the even local term is [Mazur–Rubin, Theorem 5.6 and Lemmas 6.5–6.6](https://arxiv.org/pdf/math/0512085#page=14). Paired and split places give zero together as before. On a Weyl character $\chi$ the row is
$$
                   \frac{\chi(g)+\chi(g^4)+\chi(g^7)}3=\chi(g),
$$
since there is one class of order nine. This differs from applying ordinary Mazur–Rubin to the full order-nine rotation in the dihedral group of order eighteen.

The fourteen original rows have binary rank 11. This row increases it to 12 and the semidihedral row brings it to 13. There are 4096 remaining binary vectors. With orders and column meanings as in the original table, the new minima are
$$
              94,\qquad100,\qquad102,\qquad94,\qquad141,\qquad171 .
$$
In particular the first gain bound for odd multiplicity of $V$ becomes 94; if the degree-27 gain is just the prescribed odd $m$, the bound is $6m+88$. The last bound when both base parities are even and the degree-54 gain is $m$ becomes $6m+165$. The local and parity assumptions of the original note still apply. The small [independent calculation](quotient_checks.py) checks the group data and computes minima by minimizing costs over partial parity syndromes, independently of enumeration of the binary kernel. It also performs the finite checks used below.

## 2. Reduction to groups with cyclic normal odd subgroup

Here is a short elementary induction argument for any finite group $H$. Let $\mathscr H$ be the family of its subgroups having a normal cyclic subgroup of odd order with two-group quotient. An odd multiple of the trivial character of $H$ is an integral linear combination of permutation characters of $H/E$ with $E\in\mathscr H$.

For each conjugacy class of cyclic odd subgroups $U$ take
$$
            E_U=U P,\qquad P\in\operatorname{Syl}_2(N_H(U)).
$$
The permutation character on $H/E_U$, reduced modulo two, at any element $h$ is its value at the odd part of $h$. Indeed the commuting two-part acts on the fixed cosets of the odd part, and nontrivial orbits have even size. At an odd generator of $V$ the character is zero unless $V$ is conjugate into $U$, and at a generator of $U$ it equals $[N_H(U):E_U]$, odd. This is a triangular system. It supplies a sum $f$ of the indicated permutation characters that is odd at every element of $H$. The polynomial
$$
                     \prod_{m\in f(H)}(f-m)
$$
vanishes pointwise and has odd constant term. Every positive power of $f$ is a sum of permutation characters whose stabilizers are intersections of conjugate subgroups in $\mathscr H$, still in the family. Expanding proves the assertion exactly, without dividing a congruence of class values by a group order.

Consequently to determine parity of the inner product of a restricted rational-valued Weyl character with any virtual character of $H$, it suffices to combine the corresponding inner products on $E\in\mathscr H$ by Frobenius reciprocity. The coefficients are independent of the Weyl character. All restrictions below are of real, integer-valued Weyl characters.

## 3. All ordinary dihedral quotient rows

Take an arbitrary subgroup $H$ of $W$, with a quotient dihedral of order $2\cdot3^n$ for $n\ge1$. Necessarily $n=1$ or $2$, by the computed element orders. Use the virtual character
$$
           1+\epsilon-\operatorname{Ind}_{C_{3^n}}^{D_{2\cdot3^n}}\alpha
$$
inflated to $H$, where $\epsilon$ is the reflection sign and $\alpha$ any faithful character of the rotation group. Its inner product with a Weyl character computes the ordinary dihedral parity row. Indeed the two one-dimensional multiplicities add to the invariant dimension under the rotation group on the quotient representation. The primitive rotation characters all have the same multiplicity by rationality, and the last term subtracts one such multiplicity. At $n=1$ this is precisely trace on the kernel invariants. At $n=2$ it subtracts one sixth of the dimension not fixed by the subgroup of order three.

Apply §2. If the image of $E$ is trivial or of order two the restricted virtual character vanishes. For a cyclic odd image its inner product is even by conjugate multiplicities. Any remaining image is an order-six or order-eighteen dihedral group with the same virtual character prescription, since a faithful odd cyclic character restricts faithfully. Let $A$ be the cyclic normal odd subgroup of $E$ with two-group quotient. It surjects onto the image rotation subgroup. The only odd element orders of $W$ divisible by three are 3 and 9.

* If $|A|=3$, a Sylow two-subgroup $P_E$ of $E$ maps onto a reflection. Its kernel $Y_E$ centralizes $A$, since $A$ maps injectively to the quotient. The resulting row is the trace of a generator of $A$ on $Y_E$-invariants. For each of the three rotation classes, all two-subgroups of its centralizer are conjugate there into one Sylow subgroup. The respective Sylow sizes are $8,4,8$, with $10,5,6$ subgroups. Checking **all** these subgroups gives rank 11 including the original fourteen rows, as verified in quotient_checks.py. This check even permits a kernel for which no inverting element realizes the given dihedral extension.
* If $|A|=9$, the two-part of the kernel centralizes $A$, because an automorphism of order a power of two acting trivially modulo three on $C_9$ is trivial. The centralizer has order nine, so this two-part is trivial. Thus $E$ is dihedral of order eighteen. For the order-six image we get exactly the new quotient of §1. For the order-eighteen image the row is
$$
       \dim M^{J}-(\dim M-\dim M^{Y})/6
$$
on a Weyl representation $M$. It agrees modulo two with the trace on the trace-$-3$ rotation class of order three, by the computed table.

This proves completeness for the ordinary rows, allowing arbitrary kernels, including kernels not centralized by a lift of the rotation.

## 4. All semidihedral quotient rows of the tower type

Let $R=C_3\rtimes P$ with $P=\langle t,b\rangle$ semidihedral of order sixteen, both generators inverting $z\in C_3$, $a=t^4$, as in C17/projected.tex. The kernel of $P\to\operatorname{Aut}(C_3)$ is the quaternion group $Q=\langle t^2,tb\rangle$. Use the degree-four character
$$
            \pi=\operatorname{Ind}_{C_3\times Q}^{R}(\alpha\otimes\theta),
$$
where $\theta$ is the two-dimensional irreducible of $Q$ and $\alpha$ is a nontrivial character of $C_3$. The character is zero off $\langle z,a\rangle$, has values $4,-4$ at $1,a$, and $-2,2$ at $z,az$ and their inverses. Hence its inner product gives exactly the semidihedral row $(\chi(1)-\chi(a)-\chi(z)+\chi(az))/12$.

For any subgroup $H\le W$ with quotient $R$, apply §2 to the inflation of $\pi$. We first check that the contribution from any **proper image** $T<R$ of $E$ is even. We can use a rational-valued character $M$ of $T$ by taking invariants under the kernel; its values remain rational by averaging. Up to conjugacy $T=U$ or $C_3\rtimes U$ for $U\le P$, by Sylow theory. Nontrivial $z$-eigenspaces in the second case are taken together. Use the following facts from the list $t^j,t^jb$: a subgroup of $P$ omitting $a$ has size at most two; every index-two subgroup contains $t^2$; and $t^2$ has square $a$ and commutes with $z$.

For $T=U$ omitting $a$, the inner product is $4\dim M/|U|$, even. If $a\in U$, it is $8\dim M^-/|U|$, with the superscript denoting the negative $a$ part. For $|U|\le4$ this is even, for $|U|=8$ use even dimension of $M^-$ by the eigenvalues of $t^2$, and for $|U|=16$ use $4\mid\dim M^-$ by rationality and the primitive eighth roots of $t$.

For $T=C_3\rtimes U$ let $D$ be the nontrivial $z$ part. Its dimension is even by rationality. When $a\notin U$ the inner product is $2\dim D/|U|$, even. When $a\in U$ it is $4\dim D^-/|U|$. For $|U|\le4$ use even dimension of $D^-$. If $|U|=8$, the commuting $z,t^2$ on $D^-$ have product with primitive twelfth-root eigenvalues, so $4\mid\dim D^-$ by rationality on this cyclic subgroup. This proves the claim since $|U|=16$ here would give the whole image.

For the full image, the cyclic normal odd $A$ of $E$ must have order three or nine. The second possibility is excluded by the normalizer of $C_9$, whose order divides $9\cdot6=54$. For order three the kernel of the map from a Sylow two-subgroup to $P$ centralizes $A$. Its Sylow two-subgroup must surject onto a group of order sixteen containing an element of order eight. The three normalizers of order-three subgroups have two-parts $16,8,16$. For the trace-three class the Sylow two-subgroup has no element of order eight, by the check below. Hence we must use the trace-minus-three class and a full Sylow two-subgroup of its normalizer, with trivial kernel. All choices are conjugate there. The character $\pi$ depends only on the rotation subgroup and $a$, the unique nonidentity central element of the Sylow two-subgroup. Thus its row is exactly the original semidihedral one. This proves completeness with rank 13 for the two types of subquotient parities together.

This conclusion concerns the linear span of ordinary dihedral and tower-type semidihedral rows. It places no limit on other arithmetic parity methods or on arguments using more information than the binary character multiplicities.
