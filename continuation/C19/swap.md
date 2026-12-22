# Replacing the initial primes instead of adding a second set

This sharpens [eckardt-descent.md](eckardt-descent.md), preserving its hypotheses and its actual local realizations at every place. The difference is in the support of the same transferred first class $b$. In this argument the scalar corrections are induced from the fixed fields of the initial cyclic Frobenius groups. The reference primes disappear from the support.

**Bound.** Six new primes suffice unless there are nine or eighteen geometric Eckardt points. In those two cases the bound is $7+\dim\mathcal A_k$, hence at most eight or ten, respectively. All residues can still be normalized to one line column, and all auxiliary primes can split in a prescribed Galois extension of degree prime to three. The general lower bound of six for prescribed old data is [six-primes.md](six-primes.md), §6.

## 1. Simultaneous choice of labels

Use the notation of [eckardt-descent.md](eckardt-descent.md), §§1–3. The additional finite fact we need is the following. Given a three-Sylow $G_3$ of the line image and its invariant set of Eckardt triples, one can choose $m$ distinct lines, $m=6$ for $\dim\mathcal A=0$ and $m=7$ otherwise, satisfying all of the following.

* Their columns span $V$, with any six independent if $m=7$.
* Imposing $\Omega(r_{L_i},-)\in E_{L_i}$ on those $m$ labels already cuts out $\mathcal A$.
* The stabilizer readings on these labels span all stabilizer readings on $H^1(G_3,V^\vee)$.

[The joint finite verification](joint_lines.py) uses the proofs and scripts of [six-primes.md](six-primes.md), §3, and [eckardt-descent.md](eckardt-descent.md), §2. For each of the 50 subgroups of a fixed Weyl three-Sylow and each reflection-closed set of triples invariant under it, the program finds such a subset and checks the ranks. A random seed merely orders the search for witnesses. Their existence is checked by exact linear algebra. A line stabilizer in the three-Sylow has order one or three, so a single nonidentity element when available spans the readings of that stabilizer. The count of pairs by Eckardt count is
$$
\begin{array}{c|rrrrrrrrr}
 e&0&1&2&3&4&6&9&10&18\\ \hline
 \text{pairs}&50&162&297&546&945&948&242&351&215
\end{array}
$$
for a total of 3,756. Every actual pair occurs after a Weyl change of labels.

Run the first-prime construction of [eckardt-descent.md](eckardt-descent.md), §3, with these $m$ labels. All lifts of the chosen three-Sylow line stabilizer are allowed with the specified prime-to-three restrictions. As before the sum of these evaluation subspaces surjects onto the restriction to the linear tests alone. The $m$ labels span $V$, which suffices for the splitting-kernel part of the argument even if $m=7$. Complete the total test span by at most $\dim\mathcal A_k$ further evaluations, of line-fixing three-power image. Include one position for every initial label even if its selected evaluation is zero. A zero evaluation can be realized by trivial Frobenius on the test quotient. Use the resulting list $L_1,\ldots,L_n$, so that $n\le m+\dim\mathcal A_k$.

Let $q_i^*$ be the corresponding **reference** primes. There exists $b^*\in H^1(k,D)$ with the desired values on $S$, residue $r_i=r_{L_i}$ at $q_i^*$, and unramified elsewhere. We need not match its unramified readings at these primes. The prescribed reference Frobenius readings make the sum over $S$ plus the desired geometric local contributions at the references zero for all linear and alternating tests.

## 2. Exchanging one reference prime

Let $L/k$ be the compositum of the line field, $k(\mu_3)$, and the prescribed prime-to-three Galois extension. Denote its group by $\Gamma$. Write $s_i$ for Frobenius of a distinguished prime of $L$ over $q_i^*$, $H_i=\langle s_i\rangle$, $K_i=L^{H_i}$. The order of $H_i$ is one or three. It fixes $r_i$ and all of $E_{L_i}$, and $K_i$ contains $\mu_3$. The distinguished prime $\nu_i^*$ of $K_i$ has degree one over $q_i^*$ and is inert in $L/K_i$, including the trivial case.

Choose new primes $q_i$ with the same Frobenius $s_i$ in $L$, and with the same reference readings on the finite test quotient of §1. Let $\nu_i$ denote the corresponding prime of $K_i$. We impose in addition that there be a scalar Kummer character $\theta_i$ over $K_i$ with

* residue $+1$ at $\nu_i$ and $-1$ at $\nu_i^*$,
* zero local class at all places above $S$ and every other reference place, including the other places of $K_i$ above $q_i^*$,
* unramified at all remaining places.

This is possible with a finite Frobenius prescription. Use the scalar dual over $K_i$ with ramification allowed only on the places of the second bullet. It is unramified at $\nu_i^*$. Require Frobenius at $\nu_i$ to have the same values on this finite space as Frobenius at $\nu_i^*$. This is exactly the scalar Poitou–Tate condition for the above tuple with the unramified parts free at the two residue places. The requirements are compatible: in a common normal quotient take the image of an actual lift of arithmetic Frobenius in the reference decomposition group. Its restriction gives the prescribed value at $\nu_i^*$, since that place has degree one, even if conjugate fields have extra ramification over $q_i^*$. Chebotarev realizes this element at new primes. All further modifications of the element below leave these fixed data unchanged.

Set
$$
             b=b^*+\sum_i\operatorname{cor}_{K_i/k}(\theta_i r_i).
$$
At $q_i^*$ the induced residue $-r_i$ cancels exactly that of $b^*$ since the selected place has degree one. At the new prime $q_i$ the induced residue is $r_i$. This class still has its prescribed values at $S$. Thus the only necessary corrections concern the missing coordinates of the unramified readings at the **new** primes. All reference primes now require only an unramified local realization.

## 3. Pairwise freedom for the cyclic decomposition fields

Choose a prime above each place and lifts of arithmetic Frobenius $f_i$. The local unramified quotient at $q_i$ is $D/(s_i-1)D$. Its projection onto the missing readings is well defined since $s_i$ fixes $E_{L_i}$ pointwise. At each candidate use as defect the difference from the prescribed constant readings of [eckardt-descent.md](eckardt-descent.md), §1, on that row space.

For two different positions $i,j$ the cross terms are indexed by double cosets $H_i g H_j$ in $\Gamma$. Fix a lift of $g$ to absolute Galois and put
$$
 H_{ij}=H_i\cap gH_jg^{-1},\qquad m_i=[H_i:H_{ij}],\quad
 m_j=[H_j:g^{-1}H_{ij}g].
$$
In additive scalar coordinates the two readings are
$$
   X_{ij}(g)=\theta_j(g^{-1}f_i^{\,m_i}g),\qquad
   X_{ji}(g^{-1})=\theta_i(g f_j^{\,m_j}g^{-1}).
$$
Their contributions to the two unramified classes in the respective quotients are
$$
        \chi(g)\,X_{ij}(g)\,g r_j,\qquad
        \chi(g)\,X_{ji}(g^{-1})\,g^{-1} r_i .
$$
Indeed the first is the orbit of $gH_j$ on $\Gamma/H_j$ under $s_i$. The transfer formula reads the cocycle at the unique crossing after a full cycle of length $m_i$, modulo $s_i-1$. This remains true when $m_i=3$, with no multiplication by three. The sign comes from transport of $\mu_3$. The reverse orbit gives the other expression.

The reverse readings satisfy
$$
                    X_{ij}(g)=\chi(g)\,X_{ji}(g^{-1}).
$$
Apply reciprocity over $L^{H_{ij}}$, which contains $\mu_3$, to the restrictions of $\theta_i$ and the scalar homomorphism $h\mapsto\theta_j(g^{-1}h g)$. Each of the specified new places is unique above the respective distinguished place of the character field because the latter is inert in $L$. Their Frobenius powers are $m_i,m_j$ above the ground places. The corresponding tame residues are $1,\chi(g)$, the second from the transport of the normalized tame generator. At either reference the other character is locally zero. All other pairings vanish, since above $S$ both characters are zero and elsewhere both are unramified. The two nonzero tame contributions give the displayed formula. In particular the available edge vectors have the same form as in the split argument:
$$
                 (\,g r_j,\ \chi(g)g^{-1}r_i\,).
$$

These forward values can be freely prescribed during the successive choice of candidates. Over $L$, the restrictions of the transported earlier characters for $j$ are indexed by $\Gamma/H_j$. They are independent modulo all fixed data, because at each of their distinct new tame primes one has a nonzero inertia value and all the others and the fixed data are unramified. The inertness condition ensures that a transported character has exactly **one** new prime of $L$, also when $H_j$ has order three. The restrictions to the kernel of the fixed quotient therefore remain independent. Multiplying the chosen Frobenius lift $f_i$ on the left by an element of that kernel inside $G_L$ changes $X_{ij}(g)$ by the sum of its readings on the $m_i$ distinct indices in the orbit of $gH_j$. Indeed expand the power of the product, noting that $\chi(s_i)=1$. Disjoint orbits use disjoint sets of indices. These sums can take independent values, including for an orbit of size three. Thus all the finite Chebotarev specifications can be imposed successively.

## 4. Vanishing of the defects

Use the pool selection argument of [eckardt-descent.md](eckardt-descent.md), §5, for the now fixed $n$ positions. The colour records the defect from $b^*$ and the position's own induced term, minus the required constant geometric readings there. It has at most nine possible values per position. Then the pairwise changes in §3 are available simultaneously with these single-position contributions fixed. The proof uses only the forward independence and reverse reciprocity just established, and the same finite union bound works with $n$ replacing seven.

Let $z_i\in E_{L_i}$ annihilate the edge changes. The condition for a double-coset representative holds on its entire double coset, as $H_i,H_j$ fix the labels and the rows and have trivial sign. In particular $g=1$ gives a single alternating form on all labels as before. By §1 this form belongs to $\mathcal A$. If $\mathcal A=0$ there is no annihilator. Otherwise the initial seven-column circuit still enforces full signed invariance by the argument of [eckardt-descent.md](eckardt-descent.md), §5. Every extra row is already determined, so the annihilator is exactly $\mathcal A_k$.

For such an $\Omega$ apply reciprocity to $\tfrac12\Omega(b\cup b)$. At each new prime the target geometric contribution from its residue and required constant readings is exactly the reference contribution by the initial Frobenius choice. Those reference targets together with the old sum give zero. All actual references now have zero residue and hence zero local contribution. The difference between actual and desired new contributions is precisely the pairing of the defect against the annihilator, with the fixed tame sign. Therefore the defect lies in the span of the available changes. Select a transversal killing all missing coordinates. The local realization result of [eckardt-descent.md](eckardt-descent.md), §1, now applies at the new primes. Everywhere else outside $S$, including the discarded references, use the unramified realization there. This proves the bound.

The remaining possible increase from six arises from the extra alternating rows in the nine- and eighteen-point configurations. The numerical upper bounds for these two cases are not asserted to be optimal.
