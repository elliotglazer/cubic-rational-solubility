# C25. A variable third reading at the split boundary

This note supplements [C12/extended.md](../C12/extended.md) §1 and [defect-partner.md](defect-partner.md). It uses the same single-orbit family and one-polynomial prime-value conjecture. The formula below also works for a seed whose mixed second Selmer $N_2$ has **no prescribed third Selmer**. The global cohomological third lift always exists by the constant bottom and the Brauer local-global injection over $K$.

## 1. Independent regularization on the $r$ axis

Use [C12/split.md](../C12/split.md) §§1–4, allowing additional fixed signed scalar labels in $F_0$, with $\tau$ independent and $c,b,\psi$ retaining the independences used in that note. All the new labels needed below are additive over $K$, so the commutator proof for $N_t$ is unchanged. We can additionally include a finite list of second readings (122) for auxiliary tests $T$, both coordinates if needed. All their readings and the transfer $Z_i$ descend from $E_1$ at the reference branch. Keep the separated comparison of the first deformation. In the second deformation, splitting the nonzero $d_i$ of (157), also require the separated comparison of [C10/angular.md](../C10/angular.md) §§5–6 at a fresh prime.

Before that second deformation the regularization of the length-two class $N'_2$ at a branch over $E_1$ is **exactly** $d_i r$ in mixed coordinates. The upper vanishes and the $t$ bottom is zero. The two actual elliptic length-two representatives are local coboundaries by the complete-field argument of C12/extended.md §1. Hence the $e$ entry is already a scalar graph multiple by $p=\eta$ and vanishing of the rotations. Subtracting the coboundaries in the three coordinates leaves exactly the $r$ character in (157). Its nonvanishing over $E_1$ follows from the first separated comparison. The unique transitive labelling over this root is now by the three embeddings of the cyclic cubic $E_2/E_1$.

After the second deformation take the Chern pullback of C12/extended.md §1 with the local shape of C10/angular.md §6. Explicitly allow a general cubic fixing zero, near $\varpi^{-3M}v(v-1)(v-a)$ with $a,1-a$ units at the second comparison prime and $M$ large. The non-Galois cubic condition over the preceding root field is retained by the same Hilbert specialization with approximation. This gives a single transitive boundary. Let $E$ now denote its final root field. Obtain a global third lift $N'_3$ as in C12/extended.md, matching the chosen global third lift at the input and averaged in the required sign.

Let $\Delta_i=(\Delta_{i,w},\Delta_{i,d},\Delta_{i,r})$ be its regularized third reading over $E$. These are additive characters by the constant bottom, using the inertia normalization of [C26/higher.md](../C26/higher.md) §2. Then
$$
 \Delta_{i,r}\ \text{is independent modulo}\
  \langle\Delta_{i,w},\Delta_{i,d}\rangle+
      \operatorname{res}_{E/E_2}H^1(E_2,\mathbf F_3).                \tag{126}
$$
In particular one may prescribe it freely after fixing any readings from $F$, $Z_i$, (122) and the other two third coordinates, provided those other selections are mutually consistent.

Here is the separated comparison argument in this rank-one instance. At the new auxiliary prime split the old fields, the roots and the splitting labels, and take good unramified old data. Over that completion there is a third cohomology lift on the **old** punctured line. Indeed the branch obstructions vanish locally by splitting $d_i$, its constant obstruction vanishes by specializing at the old good input, and the Chern summand dies on deleting a rational branch point. Compare the final lift to the pullback of this local lift, matching the second cocycles. Their difference is a constant bottom class plus
$$
                       \sum_j m_j[1-v/a_j]
$$
over the split local field, where $a_j$ are the final boundary roots. This follows by valuations on the punctured line as in (2) of C10/angular.md.

At each old root the inertia-fixed points of the second affine torsor form a torsor under the mixed bottom module. Its arithmetic translation action on the root stabilizer is precisely $d_i r$. A third lift selects one point of this second torsor equivariantly at each new root by reduction of the inertia-fixed fibre. Transitivity within each label block, also retained through the cubic pullback over the previous root field, makes this selected point constant within each label. Changing just that label by the cubic translation changes the selected point by a nonzero multiple of $r$. No spanning assumption on the other directions is needed. Subtracting the unchanging selection of the old local lift, the change of $m_j$ is the same vector up to a common unit by the simple inertia computation.

Compare two clusters at a fixed copy of one old root, with the same label over it and all labels identical except at one *other* old root. These are two completions of $E$ over the same completion of $E_2$. The regularized contribution of the difference cocycle at the observed copy is, up to an unchanged term and common unit,
$$
              \sum_{\ell\ne j}(m_\ell-m_j)[1-a_j/a_\ell].
$$
In the comparison each cluster has constant pairwise difference order nonzero modulo three. The cubic pullback keeps these orders modulo three within each inverse branch, with zero orders modulo three between inverse branches by the prescribed factor $\varpi^{-3M}$. Thus the difference of inertia readings is a nonzero multiple of $r$. Every restriction from $E_2$ has identical inertia readings in the two completions, even if the character ramifies there, since the two embeddings extend the same local map and all the completions are split. This proves (126).

## 2. Specialization and the cost on one new test

Use [incidence.md](incidence.md) §§1–2 with the enlarged fixed labels. Let $T=y d_0+z r$ be a desired negative first test with $y\in G^\perp,z\in G$ given on $S$. Suppose $z\notin G_0^-$, as in (123). The old scalar characters give fixed entries on any extra summand of $T$ with labels in $F$; such summands vanish at the new switches. The following claim also allows any bounded linear combination of these extra summands.

The obstruction of $N'_2$ against $T$ can be set arbitrarily while realizing the chosen $G$. By obstruction we mean the sum of bottom local errors between $N'_3$ and actual local third lifts paired against $T$. After the rank bound and finite mixed Sha this is exactly $\langle[N'_2],[T]\rangle$ up to a common unit by (175). At old split places it is fixed by the prescribed localization. At the retained inert places choose the seed global lift locally actual by weak approximation on its bottom characters, as for $U$ in [defect-partner.md](defect-partner.md). Include all new ramification in the protected split list by the final quadratic choice. At all remaining nonswitching places the unramified conditions apply.

At a new switch of scalar order one the local Kummer on the length-three module is represented by the inertia classes of torsions. On subtracting the geometric inertia value as a coboundary, the resulting cocycle is the inflated last-kernel reading $\Delta_i$ specialized at Frobenius, by the integral unramified comparison of the punctured disk. More explicitly after removal of inertia on the complete branch over $E$, the restricted cocycle is unramified in the parameter and takes values in the last kernel. It extends over an étale neighbourhood of the branch after that coboundary, so the same formula holds at good specializations reducing to that branch by Hensel and finite étale continuity. The bottom error is defined modulo first Kummers, which contain the scalar graph. Equivalently one can alter the cocycle by a bottom scalar graph multiple, with zero cost. Thus the fresh contribution, up to the common sign and tame orientation, is
$$
        \sum_{i\ \mathrm{prescribed}}
            \big((m_i-m_*)\Delta_{i,d}(F_i)+
                    (n_i-n_*)\Delta_{i,r}(F_i)\big),               \tag{127}
$$
where $m,n$ are the positive and negative scalar inertias of $y,z$, and $*$ denotes the single residual prime. As in (125), this uses reciprocity for the normalized root factor on $E$ on **each** additive reading. The conjugate component doubles the contribution.

The main differences $n_i-n_*$ are precisely the basis coefficients in (123)–(125), so at least one is nonzero. The main differences $m_i-m_*$ are determined before the choices of third readings as well. Pair the positive global scalar with an arbitrary old negative scalar and use reciprocity. The scalar pairings on $S$ are fixed, the inert sites have opposite orthogonal conditions, and the residual evaluation on any old scalar is minus the sum of the prescribed ones. Thus $C^{\mathsf t}(m-m_*{\bf1})$ is prescribed on the old negative space for the surjective $C$ of [incidence.md](incidence.md) §2; here the auxiliary evaluations are zero. This determines all main differences. If zero-evaluation auxiliaries are used, require all fixed third readings and all (122) readings to be zero at them, by splitting these fixed data. The private ramification of earlier scalar sources still supplies the independent matrix entries, since all their primes are outside the fixed exceptional set.

At the main primes choose any simultaneous extension of the required old evaluations and $Z_i$ and any preassigned independent (122) readings to the other two third coordinates. Keep those extended values fixed. By (126) vary just $\Delta_{i,r}$ at one main prime with nonzero coefficient. Thus (127) may prescribe the total test cost at will, jointly with those (122) readings. The same argument works with $y=0$ or with $y$ an old fixed character, and needs no global third Selmer hypothesis at the seed.
