# Independent check of C09/degrees.tex

This concerns the changes to A11 in C09/additive.tex and the finiteness reduction only. The notation A, V refers to the versions named in C09/degrees.tex. This construction avoids the extra odd first classes discussed separately in C16/odd-extra.md.

* At every originally specified inert tame prime, the odd cubic filler outside valuation one can be chosen to kill $d,\theta$. If $d\ne0$, it is ramified, and $\theta=0$ by the tame computation in A6 since the odd and additive signs differ at this prime. Adjoining the cube root of $D$ kills $d$. If $d=0$ then the additive character is unramified at this prime and dies in the unramified cubic. Neither cubic field contains $\zeta_3$. The resulting $T=1$, zero mark is valid, since the old zero-mark identity in A13.4 explicitly allows $d=\theta=0$ even with nontrivial $L$. Each of the two elliptic odd unramified groups is zero. Any bounded increment to the surface dimension is removed by adjusting the difference of the two kinds of degree-27 nonunit filler as in A11.2. The $T=1$ degree-27 filler permits the desired parity of the total degree and eventually gives the needed signature with half a dimension to spare per copy. The initial residues modulo three are unchanged.
* At valuation one, with $\pi=-(\zeta_9+\zeta_9^{-1})-1$, the identity $\pi^3=3(1-\pi^2)$ follows from $t^3-3t+1=0$ at $t=\zeta_9+\zeta_9^{-1}$. Thus $\pi$ is a uniformizer and $\pi^3\equiv3\bmod\pi^5$. The degree-three field $C$ and its unramified quadratic extension $W$ both have odd absolute ramification index, so neither contains the ramified quadratic cyclotomic field over $\mathbf Q_3$. They kill $\theta$ since it is the local real cyclotomic character by A7.4. In the elliptic calculation, cubing in grade one surjects onto grade three and units of grade at least five are cubes by the logarithm. The small-root construction gives every class of grade four. Of the small $2Y+1$ values, a term of grade one is impossible, grade at least three would lose the nonzero leading class of $4$, and grade two requires leading square one. This adds one dimension even over the quadratic residue extension. Taking $2Y+1=\pi^2$ realizes the extra line. Other units with $2Y+1$ invertible are Teichmüller modulo grade three by the invertible derivative. Hence the $K(1)$ ranks are $2,3$, respectively. The odd surface dimensions are $4,7$ by the full diagonal. For $C,T=\pi$ the odd elliptic rank is three by the complementary grade calculation and the extra odd torsion gives surface dimension five.
* In the degree-$7+6j$ base, $\mathbf Q_3,C,C,jW$ have exactly the required total degree. Above each $W$ take the ramified quadratic extension $P=\mathbf Q_3(\zeta_9,i)$. Its increments in $k_1-l,k_F-2l$ are $6,12$. Above one $C$ use $P_0=\mathbf Q_3(\zeta_9)$, with increments $3,6$. For the first row the remaining places $2\mathbf Q_3,W$ contribute $5,13$, for the second $C_2,W$ contribute $5,11$, and for the third $C_2,C_\pi,C_1$ contribute $7,15$. This gives $8,19$, $8,17$, $10,21$ before the $jP$ contribution. With the field totally imaginary this recovers the three desired indices in A11.3–5. The split wild copies all kill $\theta$. The only copies with nonzero $\theta$ use restriction of the rational $T=9$ choice, so the wild cost of A14 applies. The use of the zero mark on $C_\pi$ is covered by the arbitrary-scalar identity of A13.4.
* If the chosen rational $d$-ramification is inert, its unramified quadratic extension is split for the sign and preserves the ramified $d$. Already $\theta=0$ there. On its positive copy the table of A11.1 gives $K_1=\langle d\rangle$, $K_2$ unramified and the two surface axes $\langle d\rangle$, by the nonzero torsion lines. Thus $s=\theta=0$, and $\lambda\partial h$ in A8 adjusts $A_{1,w}$ by $\tau=d$ to give zero. The negative copy has the unramified $e$ axis and excludes a ramified pure $e$ row. No cyclotomic-digit constraint is imposed on this case by A11.3 or A10. It is the sign on the completion that enters these conditions. With no rationally split $d$-ramification, the opposite toric prime is distinct from this ramification and exists by A7.4 after the elementary exclusions. Then the two savings in the graph calculation scale as $5j+3j-7j$ and $5j-3j+7j$. The prescribed degrees fit separately at the two rational primes for all large $j$. If a split ramification exists, the $8j$ negative block dominates the $7j$ cost and the positive block, even when doubled for a separate inert prime, fits. The rank-one axis and witness estimates use only the split conditions just checked.
* At the extra unramified rational prime the base field is totally ramified and the quadratic step is ramified by an odd valuation. Any common subfield with the sign and line extension would be both unramified and totally ramified there, hence trivial. The local square classes in the other completions and negativity at real places are compatible by weak approximation. In particular the original degree and disjointness hypotheses of A are met, and the smaller field has degree prime to six.
* V4 gives the actual elliptics and principal surface over the working field. For each factor independently the Weil restriction to the smaller field has dimension at most four and carries the descended product principal polarization. The Shapiro identification of the global degree-one cohomology respects the family of local maps, giving equality on the Tate–Shafarevich kernels. A product with a fixed elliptic curve fills any remaining dimensions. The sign twist is isogenous via $\lambda$, so restriction to the positive quadratic field introduces no additional finiteness requirement on three-primary parts. This argument requires the fourfold assumption only on the indicated fields and factors, quantified before making the terminal scalar choice.

I find no additional obstruction in this change of field. The argument remains conditional on the source geometric, prime-ideal, interpolation and terminal comparison inputs and the specified finiteness hypothesis. I have audited the field and lattice substitutions, not independently proved all those inputs.


## Separate elliptic criterion

I also checked C09/elliptic-input.tex. In the quartic change set
$w+1/w=X-2$. Its cubic factor is
$X^3-6X^2+9X+2(A_0-1)$. This gives the asserted short model with
$c=2(A_0-1)$ and $u=c/X$. The two quotient projections satisfy
$pp^\dagger=2$ and $p\rho p^\dagger=-1$, so the degree to the
trace kernel is three. The two trace kernels have finite kernel on
mapping into the restriction of scalars since the operator
$3-\Delta\operatorname{Tr}$ acts by three on them. This statement
on Tate--Shafarevich groups uses only finiteness of their three-torsion.

For the zero-projection profiles A11.3--5 the two projections in A10
are literally $0,D_3$. Hence $Y_3$ has entries $0,-D_3$
on the repeated elliptics, regardless of the mixed choices at the
tame places in A11.3. The first elliptic contributes only genuine
classes. The entry $b_1(d,\gamma_-)$ in A13.6 vanishes by the
Selmer lift $D_2$, independently of any finiteness assumption.
The finite-group calculations remaining in A10, A13.6 and A16
use only the second elliptic and the surface. The identity
$gY_3=\lambda^2\eta$ then suffices in ordinary $H^1(k,J_T)$.
Thus only $k(\sqrt[3]{T/D})$ is required on these profiles,
including all valuation-one cases in the degree variant. The
independence of $d,\tau$ and the opposite sign of $\theta$
give the individual disjointness assertion.


## Rank criterion

I checked C09/rank-input.tex separately. On a single factor with
$m$ rational first-kernel generators, the two Mordell--Weil
quotients together have dimension $m+r$ by the exact sequence
through $B(k)/3B(k)$. On the joined maximal divisible subgroup,
the sequence
$\ker\lambda\hookrightarrow\ker3\xrightarrow{\lambda}\ker\lambda$
is exact and surjective on the right, as $\lambda^2=-3$.
This gives exactly $q$ divisible first directions and does not
require a $\lambda$-stable complement. The primary-radical
identification is at finite level. In A16 the nonzero pairing
of $Q_2$ with $x$, and the adjoint pairing of any two-layer
lift of $x$ with $d$, both vanish against divisible targets,
excluding the two independent signs $x,d$ from that subgroup.
This verifies the ranks in the table without assuming finiteness.
The ordered norm gives an explicit nontorsion point and the
avoidance immediately preceding the one-variable distribution
in A Appendix A permits infinitely many choices. This last
deduction uses the prime assertion. It does not check its full
analytic proof. Actual-rank parity is a sufficient additional
hypothesis and is not established here.
