# C12. Exact comparison of the two mixed rank tests

Continue [fiber.md](fiber.md) §§7–8 on its one common final twist. Write $\mathrm{Sha}_C=\mathrm{Sha}(C/K')[3^\infty]$ for the mixed factors, $G=\mathrm{Sha}_W$, $H=\mathrm{Sha}_B$, and use $W$ as its own polarized dual at three. Write $R_C$ for the image of the second Selmer in the first. This definition works without principal polarization. Assume $G$ and hence $H,\mathrm{Sha}_{B^\vee}$ finite. Denote the common free Eisenstein rank by $r_0$.

## 1. Two subspaces on the self-dual neighbour

Suppose the original mixed bound $\dim R_W/U_W\le1$ of [tower.md](tower.md) holds. Since $X$ lifts to the second Selmer and is nontorsion by the retained probes, the signed parity argument there shows $r_0=1$ and $\lambda G=0$. Indeed $G[\lambda]\cap\lambda G$ is the image of $R_W$ in Sha, which has even dimension. Its vanishing rules out a nonzero $\lambda G$ by taking a terminal element. Consequently **all** of $G$ is the image of the first Selmer $S_W$, and its primary pairing is perfect.

Let $\mathcal E,\mathcal P\subset G$ be the respective images of first Selmer classes with values in $\langle e\rangle$ and in $P=\langle r,t\rangle$. Here the factor $W$ has constant first module over $K'$. Under the maps $q:B\to W$, $j_W:W\to B$ of (141),
$$
           \mathcal E=\ker q^\vee_*,\qquad
           \mathcal P=\ker (j_W)_*,\qquad
                q_* H=\mathcal E^\perp .                          \tag{143}
$$
The first two statements follow from the cohomology sequences of the isogenies, whose kernels on $W$ are exactly the indicated subspaces of $W[\lambda]$. In detail, a class of $G$ killed by the corresponding map lifts to a global first class with values in the kernel. That first class is Selmer precisely because its image in abelian variety cohomology already vanishes locally. The last statement is adjunction and perfect duality. In particular (141) implies $[N_2]\in\mathcal E^\perp$, a consequence even for pure classes first appearing on the final extension.

Since $j_W q=\lambda$, we have $\lambda^2 H=0$ and
$$
 \begin{split}
          \dim R_B/U_B
               &=1+\dim \lambda H\\
               &=1+\dim\mathcal E^\perp
                                   -\dim(\mathcal E^\perp\cap\mathcal P).
 \end{split}                                                       \tag{144}
$$
The first equality uses the ordinary Selmer exact sequences and $\lambda H\subset H[\lambda]$. Thus, under the self-dual mixed bound, attaining the rank-one bound for $B$ as well is **equivalent** to
$$
                          \mathcal E^\perp\subseteq\mathcal P .
$$
For the particular mark it suffices that $[N_2]\in\mathcal P$, since $\lambda[b_3]=(j_W)_*[N_2]$ by (141). Only the negative sign of (143) is needed for this latter implication: $N_2$, in abelian variety cohomology, has negative sign. Therefore $(\mathcal E^-)^\perp\subseteq\mathcal P^-$ inside $G^-$ suffices. Equivalently one can check
$$
                           (\mathcal P^-)^\perp\subseteq\mathcal E^-
$$
in that space. This uses the original perfect mixed pairing and does not require constructing the full primary pairing on $B$.

## 2. A scalar check on genuine mixed classes only

Still with the same mixed bound, let $D_W=\tau I+B_W$ be as in (11). The actual mixed first space is $U_W+\langle X\rangle$, since $X$ is nonzero modulo torsion and accounts for the entire free rank. Its $e$-projection is $\langle \tau,b,\gamma,c\rangle$, by (10)–(11). Hence a sufficient condition for $\mathcal P^-=G^-$ is
$$
                   \operatorname{pr}_e S_W^-
                       \ \subseteq\ \langle\tau,b,\gamma,c\rangle^+ . \tag{145}
$$
In fact it is necessary for this equality as well: a class in $G^-$ lies in $\mathcal P^-$ precisely when one first representative can be adjusted by actual first Kummers to have zero $e$-coordinate. Use sign averaging to make the adjustment in the correct sign. Here $\epsilon=+1$, so $e$ is negative. In the first exceptional row the right-hand side is only $\langle b\rangle$.

If one seeks only solubility of the original mark, the following still weaker sufficient condition is often more convenient:
$$
                \operatorname{pr}_e S_W^-
                         \subseteq\langle\tau,b,\gamma,c,\psi\rangle^+ .
                                                                     \tag{146}
$$
Indeed $X$ is actual. Subtract an actual second lift of $X$ from $N_2$. This difference is the bottom of a negative first Selmer class on the mixed factor, up to a choice of representatives. Its $e$-coordinate is the discrepancy in (13), up to sign. The displayed five characters are actual contractions using the **two retained elliptic points**, the elliptic torsions and the mixed torsions. Thus (13) holds. This condition concerns only a projection of the genuine global mixed Selmer, which can be much smaller than the scalar space with projected local conditions.

These are exact linear implications on the common terminal twist. They do not imply that the self-dual mixed bound alone gives the bound on $B$, nor that (146) can be attained while retaining the prescribed elliptic points.
