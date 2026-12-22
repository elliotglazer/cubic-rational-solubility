# The residual error without the prime-value hypothesis

Use the numerator setting of mixedzero.md, including the fixed field after C10/oneorbit.md, but **omit** the prime-value assumption in oneprime.md. The following bound also works for any other systems where the single-residual-prime matrix has been made minimal by the same procedure. It distinguishes what the elementary bounded-factor sieve suffices to prove.

Let $d=[E:\mathbf Q]$, where $E$ is the final boundary field. One can arrange all the old conditions of mixedzero.md and a finite set of freely prescribed switch primes, with the following conclusion. There is a further list of $r$ distinct scalar-ramified places
$$
                          1\le r\le R(d)
$$
where $R(d)$ is a fixed bound of C12/fixed.md §5 independent of the prescribed probes. At each further place choose the orientation of its unique simple root, with resulting scalar residue $a_i\ne0$ in $\mathbf F_3$. For each separated first module $V$, either sign, consider the quotient map on the new Selmer group
$$
       \partial:\mathcal S(V)\longrightarrow
             V^r/\{(a_1v,\ldots,a_rv):v\in V\}
$$
by its local inertia values. Its kernel has precisely the corresponding fixed dimension in the following table.

| Factor | Left | Opposite |
|---|---|---|
| $E_1$ | 1 | 0 |
| $B$ | 2 | 1 |
| $W$ | 1 | 1 |

In particular the excess above these dimensions on either side is at most $(r-1)\dim V$. Every class in the kernel is a linear combination of the explicit fixed classes in simultaneous.md §§2–3 and mixedzero.md §3. These include the first reductions of all the marked projections. We have not shown they are all Kummer.

To prove the claim, impose the main references and matrix choices as in oneprime.md and simultaneous.md with one additional requirement. Choose their sum of evaluations nonzero on a fixed old scalar character of the line kernel. This is possible by adding an extra main reference **before** the matrix choices, with that evaluation of one's choosing. All later auxiliary pivots have zero reference. Use the specialization of C12/fixed.md §§4–5 on the fixed family. One may take a direct affine progression $t=a+bj$ as in oneprime.md §1, enlarging the protected set for all small rational primes before choosing the switches, then use the sieve on the normalized polynomial there. The same degree and leading-unit conditions apply. The selected residue and scalar unit conditions hold exactly at every prescribed switch. At all other primes exclude orders divisible by three from the list of $r$ places. At such places all angular classes are unramified, and the first systems are unramified as well. At every remaining switch the simple root selects a local embedding of $E$. By reciprocity over $E$,
$$
              \sum_{j\ {\rm prescribed}} H(F_j)
                       +\sum_{i=1}^r a_i H(F_i)=0
$$
for each protected additive character $H$ of $\Gamma_E$. This is the weighted version of oneprime.md (2) and also proves $r\ge1$ by the extra reference requirement.

Now restrict the relaxed global systems **on both sides** to residues proportional to the vector $(a_i)$ on the $r$ new places. The residue parameters in these restricted spaces are exactly $K_A\oplus V$ and $K_B\oplus V^*$ of oneprime.md. Indeed the angular class $Z_v$ realizes the uniform part, and after subtraction all remaining classes are unramified at the extra places. The graph defect of the angular lift at any one extra prime is still $R_v(F_i)$. The scalar graph on a residue $a_i v$ prescribes Frobenius $(D(F_i)+[G(t)](F_i))v$, by the torsion formula. The $a_i$ therefore enter just in the weighted reciprocity sum. The matrix pairing between these two restricted relaxed spaces is precisely (4) of oneprime.md, with the same vanishing corner. Any actual first Selmer class with such residues must be in its corresponding kernel, since it satisfies the graph at all primes. For this implication sufficiency of the restricted matrix equations is unnecessary.

The main probes already detect every noninflated old class, so that adding further evaluations cannot change the old kernels. The initial matrix choices consequently give the stated dimension upper bounds on $\ker\partial$. They are equalities since the explicit classes counted in the fixed dimensions are actual first Selmer classes with uniform residues. For the uniform divided pair this also follows directly from its angular formula in oneprime.md §4. The bound on the remaining dimensions follows by injectivity after quotienting by the kernel.

The argument pinpoints the gap in replacing the prime-value input by a bounded-output sieve. The restricted matrix controls every uniform vector, but an extra independent residue modulo $(a_i)$ is possible already for two extra places. Neither the count of extra places nor the sum of their Frobenius evaluations controls the complementary matrix. In particular rank lower bounds of the stated sizes do not yet put the first Kummer images inside the displayed kernels.
