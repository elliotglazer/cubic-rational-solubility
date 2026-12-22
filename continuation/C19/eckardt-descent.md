# Actual finite descent on the open surface, including every Eckardt configuration

This completes the local-realization conclusion of [six-primes.md](six-primes.md) for all smooth cubic surfaces over number fields, with a slightly larger absolute bound. We use the same unit Kummer class $\tau$ on the line complement $U_X$, with values in $D=V\otimes\mu_3$. We also use the tame transfer and prime-selection method of `paper/basejoint.tex`, here for the class on $X$ itself. There is no Selmer or Tate–Shafarevich hypothesis.

**Theorem.** Under the notation and old-place hypotheses of [six-primes.md](six-primes.md), if the prescribed old points satisfy the three-primary Brauer sums then there exists one $b\in H^1(k,D)$ matching their $\tau$-values, realized by actual $Y_v\in U_X(k_v)$ at every other place, and unramified outside $S$ and at most **sixteen** new primes. At each new prime its residue is one Frobenius-fixed label $r_L$, and the local point can be taken transverse to exactly that line. All new primes may be required to split in any fixed prime-to-three Galois extension. With zero Eckardt points six already suffice by [six-primes.md](six-primes.md).

Consequently the full Brauer–Manin set of $X$ is nonempty if and only if the indicated finite descent on $U_X$ has a locally soluble twist. This is a descent by the finite group $D$ on an open variety. It does not by itself give a rational point or the untransferred higher Selmer data of the paper.

## 1. The missing rows are constant on each line

For a line $L$, let $E_L\subset V^\vee$ be the span of $M-N$ for the geometric Eckardt tritangents $L+M+N$, acting by intersections modulo three. Its dimension is the number $e(L)\le2$ of Eckardt points on $L$. Indeed take $L$ as origin and the five neighbouring line pairs as in [companion.md](companion.md). Each $M-N$ is zero on $r_L$ and all the neighbour labels from the other pairs, and is nonzero on its own pair. The five rows form the dual coordinates on the translation quotient.

At a sufficiently large good place with cyclotomic sign one and line Frobenius $s$ of three-power order fixing $L$, each row in $E_L$ is fixed individually. Indeed $s$ permutes at most two such triples and their within-pair signs. The value of $\tau$ at a transverse point reducing to a general point of $L$, evaluated against a row of $E_L$, is a fixed unramified character. In fact the class for $M-N$ is represented geometrically by $d_M/d_N$ up to a constant and cubes by [line-brauer.md](line-brauer.md). The pencils have their common tritangent plane as a simple factor. After cancelling it, their other four planes each cut $L$ in the same Eckardt point, giving constant ratio on $L$. A geometric constant class descends to a constant character over the field of the row by the restriction-inflation sequence for the rational line. Denote the resulting unramified reading by $c_{L,y}$ for a fixed row $y$; it is linear in $y$. This holds on the indicated residue open by spreading out and Hensel lifting.

Conversely, at such a place every local $D$-class of residue $r_L$ with the prescribed constant unramified readings on $E_L$ occurs from such a transverse point. To see this, use the line as local origin and [companion.md](companion.md) at length two. The first direction gives the line centre with the chosen scalar valuation, and the second direction supplies every unramified scalar and translation in the common negative summand. This is exactly the annihilator of the displayed missing rows, including the scalar component. In passing to unramified cohomology, the missing coordinates remain a direct summand by the Eckardt projectors and their trivial action here. Hence equality of these values is sufficient. The transferred direction class differs from $\tau$ by a constant by [bracket-lift.md](bracket-lift.md), §5. It is unramified outside the enlarged initial set. Thus the comparison is valid in the fixed global normalization as well.

## 2. The finite alternating test space

Over geometric coordinates put
$$
  \mathcal A=\{\Omega\in\operatorname{Alt}^2(V,\mathbb F_3):
                  \Omega(r_L,-)\in E_L\ \text{for every }L\}.
$$
For arithmetic tests retain $\mathcal A_k$ with $\Omega(gx,gy)=\chi(g)\Omega(x,y)$. Such forms give invariant pairings $D\times D\to\mu_3$.

Two finite facts used below are as follows. One has
$$
          \dim\mathcal A=
        \begin{cases}1&\text{at nine Eckardt points},\\
                      3&\text{at eighteen},\\
                      0&\text{otherwise}.
        \end{cases}
$$
For each configuration one can choose seven distinct labels $r_{L_i}$, any six a basis, such that imposing the row conditions just on these seven labels already defines $\mathcal A$.

Here is an exhaustive finite proof using [eckardt_sets.py](eckardt_sets.py) and [eckardt_circuit.py](eckardt_circuit.py), with the line matrices of [strict_check.py](strict_check.py). Each geometric set of Eckardt triples is a subset of the 45 tritangent triples, each line used at most twice. It is closed under the reflections of its members. A reflection fixes the three lines through its centre and exchanges every other line with its partner in the plane it spans with the unique meeting line of the triple, as shown in [companion.md](companion.md), §2. The scripts enumerate from the empty set by adjoining one triple, closing under all resulting reflections and discarding counts greater than two. Any actual configuration occurs since closure never leaves it when adding one of its members. The 2,232 resulting sets have ten orbits under all 45 graph reflections, with (size, orbit count)
$$
 (0,1),(1,45),(2,270),(3,240),(4,720),
 (6,120),(6,540),(9,40),(10,216),(18,40).
$$
On each lexicographically first representative the same seven indices $4,14,16,19,22,23,26$ work, in the zero-based order of the script. The reflection permutations preserve the line configuration, hence the Picard action, and transport these choices.

For a spanning list of labels the rank computation uses unknown rows $z_i\in E_{L_i}$ with equations $z_i(r_{L_j})+z_j(r_{L_i})=0$ for $i\ne j$. The diagonal is automatically zero. These conditions are equivalent to saying $z_i=\Omega(r_{L_i},-)$ for an alternating form: any linear relation between the columns is a relation between the rows by evaluation on each spanning label. The script checks the same solution dimension on the seven chosen labels as on all 27. Since all rows are determined by the form, equality of dimensions gives the assertion.

## 3. The first set of at most nine primes

Let $W=H^1_S(k,V^\vee)$. For $(y,\Omega)\in W\oplus\mathcal A_k$ use the class on $U_X$
$$
                 \tfrac12\Omega(\tau\cup\tau)+\langle\tau\cup y\rangle .
$$
Its residue at $L$ is an ordinary character on the field of definition of the line,
$$
           g\longmapsto e_{g,L}(y)+c_{L,\Omega(r_L,-)}(g).
$$
In this formula $\Omega(r_L,-)$ takes the untwisted residue in the first slot, so gives a map $D\to\mathbb F_3$ on the line stabilizer. The constant-character assertion follows from §1 over the algebraic closure and descent. The residue formula itself follows by writing $\tau$ as its unramified part plus a uniformizer character times $r_L$. The uniformizer square term vanishes by alternation and the two cross terms agree. This uses the common tame sign convention also in [six-primes.md](six-primes.md).

The prescribed negative sum of local invariants on $S$ factors through the line residues. Indeed if they vanish, the displayed class extends over $X$ by purity, and is three-torsion. The collection of such tests as $S$ is enlarged is finite. Over the kernel of a fixed finite quotient recording the lines, sign and all the constant characters in §1, the other terms vanish, so $y$ vanishes by the spanning of all $r_L$. Thus one can and does enlarge the fixed initial exclusions to make all these unramified classes evaluate trivially elsewhere.

The residue evaluations span the dual of the residue image. They can be taken on elements whose action on lines has three-power order, with trivial action on $k(\mu_3)$ and any fixed Galois extension of degree prime to three: take powers prime to three in a common finite quotient. We claim at most $6+\dim\mathcal A_k$ such evaluations suffice. On restriction to $W$, [six-primes.md](six-primes.md), §3, realizes **every** functional annihilating the line kernel with six labels. More precisely for each of those six labels allow all lifts of the prescribed three-Sylow stabilizer subgroup, acting trivially on the extra prime-to-three data. This is a subgroup of the line stabilizer, so the corresponding evaluations on $W\oplus\mathcal A_k$ form a vector subspace, each sum being attained by a single product of arguments. The sum of those six subspaces surjects onto the restriction to $W$ of the total residue span. Its codimension within that span is at most $\dim\mathcal A_k$. Choose that many or fewer further stabilizer evaluations to complete it. Powers absorb all coefficients.

Realize the evaluations at distinct good primes $Q_0$ by Chebotarev. At each choose an actual transverse local point of residue $r_L$, as in §1. For the above tests their invariant contributions depend only on the chosen residue character evaluated at Frobenius. Thus all local sums vanish on $\Sigma=S\cup Q_0$. Poitou–Tate as in [six-primes.md](six-primes.md), §4, gives $b^0\in H^1(k,D)$ equal to the old classes on $S$, with these new residues and unramified elsewhere. The discrepancy from the desired $\tau$-value at each $q\in Q_0$ is unramified.

## 4. Seven correction columns

Let $L'/k$ be a fixed finite Galois field containing the line and cyclotomic fields, the extra prime-to-three data and fields splitting the finitely many constant characters of §1. All the primes in $Q_0$ were chosen unramified in it. Write $\Gamma=\operatorname{Gal}(L'/k)$. Use the seven labels of §2. At each $q\in Q_0$, fix one prime $\nu_q$ over it in $L'$. Unramified corestriction onto $H^1_{\rm nr}(k_q,D)$ is surjective: in Frobenius coordinates it sends an upstairs vector to its class modulo ${\rm Frob}_q-1$ by the one-crossing transfer formula. Express the required discrepancy as a sum of the seven columns. Thus for each column $i$ there is a scalar old tuple $h_i$ over $L'$, unramified at all the $\nu_q$, zero at every other place over $\Sigma$, whose seven corestrictions after multiplication by $r_{L_i}$ correct the whole discrepancy.

For each $i$ take a fresh split prime $p_i$, with a distinguished prime $\nu_i$ above it, and a scalar character $\theta_i\in H^1(L',\mu_3)$ with the prescribed old tuple $h_i$, residue one at $\nu_i$, unramified at all other new places and off $\Sigma\cup\{\nu_i\}$. These exist as follows. Let $\mathcal H$ be the finite group of ordinary scalar dual characters over $L'$ unramified outside the primes over $\Sigma$. The required Frobenius on $\mathcal H$ is the negative of the old local pairing with $h_i$, in a fixed tame normalization. This is a linear combination of inertia readings at the $\nu_q$, since the old values are unramified. It is realized by a product of powers of such inertia elements in $G_{L'}$. This gives split prime choices by Chebotarev in a common finite normal quotient. Poitou–Tate for the scalar character now gives $\theta_i$, because the unramified component at $\nu_i$ is free. Uniqueness is unnecessary here.

Set
$$
           b=b^0+\sum_i\operatorname{cor}_{L'/k}(\theta_i\,r_{L_i}).
$$
This gives the required old classes on $\Sigma$ and the seven indicated new residues. The only remaining problem is to make all the missing unramified readings at the $p_i$ zero. That target is zero because $L'$ splits all the constant characters. Choose compatible local identifications with $\mu_3=\mathbb F_3$. The defect vector is
$$
                (b({\rm Frob}_{p_i})\bmod E_{L_i}^{\perp})_i .
$$
This is independent of the lift of Frobenius since $E_{L_i}$ kills $r_{L_i}$.

## 5. Simultaneous freedom and its annihilator

For $i\ne j,\ g\in\Gamma$, the pairwise symbols allow the elementary defect change
$$
             (\,g r_{L_j},\ \chi(g)g^{-1}r_{L_i}\,)
$$
at positions $i,j$, projected to their defect quotients. Indeed the new scalar Frobenius at $\nu_i$ can be chosen freely on all transported earlier scalar characters, independently of the old prescriptions: the distinct conjugate primes of their tame ramification detect the coefficients, while all old tests are unramified there. The reverse reading follows from reciprocity on $L'$ for the two scalar characters, since their old values are unramified and the only other nonzero local pairings are the two fresh primes. Explicitly in scalar coordinates one may work with the transported homomorphism $\theta_j(g^{-1}(-)g)$, with no scalar twist on transport. Then $g$ acts on the coefficient in the corestriction by $\chi(g)g$, and the reverse symbol has the extra factor $\chi(g)$ coming from the transported tame generator. The span of resulting pairs is the one displayed.

To keep the single-prime contributions fixed, use the finite selection argument of `basejoint.tex`, paragraph “Freedom at distinct primes”. For completeness, give each of the seven positions a pool of $N$ candidates and prescribe all forward symbols between pools by independent uniform values. This prescription can actually be realized in any forward order of pools, by the preceding independence argument for each successive candidate, avoiding all primes already used. Give each candidate its colour consisting of the defect from $b^0$ and its own induced term alone. There are at most nine colours since $\dim E_L\le2$. For all subpools of sizes at least $N/9$, every vector of forward symbols on a transversal can be required to occur. Indeed greedily choose at least $cN^2$ transversals with no reused pair of positions and candidates: each previous transversal excludes at most $\binom72N^5$ further choices among at least $(N/9)^7$. For a fixed pattern these transversals have independent chances bounded below by a fixed positive constant. The failure probability is at most $\exp(-c'N^2)$, sufficient for a union bound over the at most $2^{7N}$ subpools and the fixed number of patterns. Choose a largest colour class in each pool. This leaves the claimed pair freedoms with the single-prime terms fixed. Only the transversal is used in $b$.

A row tuple $z_i\in E_{L_i}$ annihilates all edge changes exactly when it is of the form $z_i=\Omega(r_{L_i},-)$ for $\Omega\in\mathcal A_k$. Indeed $g=1$ gives the alternating form already in $\mathcal A$ by §2. For general $g$, the identities
$$
       \Omega(r_{L_i},g r_{L_j})=
                   \chi(g)\Omega(g^{-1}r_{L_i},r_{L_j})\quad(i\ne j)
$$
give full signed invariance, because the six labels with $j\ne i$ still span, and then the $i$'s span too. The converse follows immediately.

Each such annihilator kills the actual defect vector. Apply global reciprocity to $\tfrac12\Omega(b\cup b)$. The contributions from $\Sigma$ sum to zero by §3, and the other places off the new primes are unramified. At the new primes the sum is precisely the pairing against the defect, up to the common sign, by the same tame calculation. Therefore the defect belongs to the span of the available changes, so a transversal with all missing coordinates zero exists. Section 1 gives actual local points there. At the other unramified places use the geometrically connected finite étale cover and Lang–Weil as in [six-primes.md](six-primes.md), §5. This proves the bound $6+3+7=16$.

## 6. The exact Brauer–Manin equivalence

The forward implication follows from the theorem. Conversely, if $b$ is globally defined and realized at all places by $\tau$-values, cup with any integral root-lattice test modulo three. Global reciprocity and [line-brauer.md](line-brauer.md) give the three-primary Brauer–Manin condition. To recover the full condition, at each local point choose a tangent line whose contact has order two and take its rational residual point. The points may first be perturbed on a dense open preserving the finitely many evaluations. In the Chow group the replacement is $H^2-2[Y_v]$. Evaluation on the fixed degree-three cycle sums to zero globally. Multiplication by $-2$ preserves zero sums on the three-primary part and kills the two-primary part modulo constants. The entire quotient is killed by six. Thus there is an adelic point orthogonal to the full Brauer group.

The last replacement need not preserve prescribed old points. The prescribed-point theorem itself uses only the three-primary sums, exactly as stated in §1. The equivalence is for **nonemptiness**, and uses local solubility in both directions. The constructed $b$ is a transferred finite class. It does not produce a rational point of the open surface or a compatible family of all higher individual lift data.
