# The Heisenberg refinement of the relative prime lemma

Note, 22 December 2026, used by reverse-rank.md. The main analytic estimates are those proved in relative-prime.md.

## 1. Relative characters in arbitrary degree

Let \(M/k\) be fixed of degree \(d\ge2\), \(n=[k:\mathbf Q]\), and \(\psi\) a finite-order Hecke character of \(M\). Suppose there is a finite idèle \(r\) of \(M\), square in the finite idèles, with local norm 1 at every place of \(k\), equal to 1 over the conductor, and whose fractional ideal \(\mathfrak H\) satisfies \(\psi(\mathfrak H)\ne1\). Then the Gowers conclusion of relative-prime.md §1 holds verbatim with \(M\) in place of \(K\).

Here are the changes in the proof. At each archimedean place of \(k\) use logarithmic ratios of the absolute values of the coordinates above it to one chosen coordinate above that place. Those ratios have a full lattice under the norm-one units. Indeed the total number of ratios is the difference in unit ranks, and the image of the norm contains all \(d\)-th powers of ground-field units. The kernel of the logarithmic ratios on the norm-one units is finite, and bounded ratios imply bounded ordinary logarithms under the norm-one condition, hence discreteness. The same sup-norm minimum domain is semialgebraic. Bounded ratios and a bound \(O(X)\) on the \(k\)-coordinates imply all \(M\)-coordinates are \(O(Y)\), with \(Y=X^{1/d}\), by using the real local degrees in the norm. Thus \(Y^{dn}=X^n\). The comparison of ideal representatives uses precisely \(r\) and \(\mathfrak H\) above. Finally the homogeneous polynomial map in the horizontal step now has degree \(d\), and restriction to the rational subspace \(k\) is \(z\mapsto\alpha z^d\).
 Composition repeats the filtration indices \(d\) times, still a fixed degree bound, with the same nilpotency step. Homogeneous degree \(j\) is read in degree \(dj>1\) without contamination by the additional additive linear phase. The smoothness transfer uses \(Y^{-dj}=X^{-j}\). All box, boundary and logarithmic estimates remain as stated with ambient dimension \(dn\).

A sufficient way to find \(r\) is a pair \(\mathfrak p_1,\mathfrak p_2\) of degree-one primes over the same prime of \(k\), away from the discriminant and conductor, on which the two character values have quotient of order greater than 2. Take the square of a local ground-field uniformizer in the first component and its inverse square in the second, and 1 elsewhere.

## 2. The group

Take a finite elementary abelian 3-group \(V\), independent linear forms \(y_1,y_2\) on \(V\) and put
\[
 H_0=V\times\mathbf F_3,\qquad
 (v,z)(v',z')=\left(v+v',z+z'+\tfrac12(y_1(v)y_2(v')-y_2(v)y_1(v'))\right).
\]
Let \(G=H_0\rtimes\langle s\rangle\) for \(s(v,z)s^{-1}=(-v,z)\) of order two. Given a Galois extension of \(k\) with group \(G\), restrict to rays forcing the sign of the prime to be positive. At these primes one can require the Frobenius to have
\[
                  v\in\{v_0,-v_0\},\quad z=z_0,\qquad
                  v_0\in W=\ker y_1\cap\ker y_2
\]
with any such prescribed data. More precisely the weighted prime assertion for these constraints, after normalizing the density, has the Gowers error of relative-prime.md §6. Ordinary anticyclic linear requirements on other coordinates are already included by enlarging \(V\).

Indeed expand the indicator over \(V\times\mathbf F_3\) by additive Fourier analysis, grouping opposite linear frequencies on \(V\). For zero central frequency, a nontrivial symmetrized linear frequency is the induced character of the corresponding nontrivial character of the quadratic sign field. Its Gowers norm as prime weight is covered by relative-prime.md. For nonzero central frequency \(a\) insert \(1_W(v)\) after Fourier expansion, valid since the original target is supported there (one does this to the whole nonzero-frequency component, which is itself supported there). The symmetrized term
\[
    1_W(v)\big(e_3(\ell(v)+az)+e_3(-\ell(v)+az)\big)
\]
is one third of the restriction to \(H_0\) of the character induced from
\(\psi(v,z)=e_3(\ell(v)+az)\)
on \(H=\{(v,z)\in H_0:y_1(v)=0\}\), where \(e_3(a)=\exp(2\pi i a/3)\). In fact \(H\) is abelian and normal of index 6 in \(G\). Conjugating in \(H_0\) shifts the center by the three multiples of \(y_2(v)\) on \(H\), cancelling the sum unless \(v\in W\). The other three cosets supply the term with negative linear frequency.

For the corresponding degree-six field \(M\), class field theory gives the character used in §1. Choose an unramified prime with Frobenius \((v,z)\) having \(y_1(v)=0,\ y_2(v)=1\). Its conjugate by an element with \(y_1=1\) changes the central value by 1. Both are in \(H\) and occur at degree-one primes of \(M\) over the same prime of \(k\). Their \(\psi\)-values have quotient of order 3 as required. The trace of the induced character on a Frobenius equals the sum of the \(\psi\)-values at the degree-one primes, since these correspond to the fixed cosets in the induced representation. Thus §1 applies.

The constant Fourier coefficient is \(|\{v_0,-v_0\}|/(3|V|)>0\). Divide the tested prime weight by this number. Apply cube-multiplier.md, using the resulting full-lattice function (the induced-character expression even outside the already constrained rays). This proves the assertion and allows separate tests of this kind at each of the four linear outputs. One can prescribe two different lists of tests and still retain a common input prime \(v_1\) for the two searches, since the exceptional sets in the cube-multiplier statement have arbitrarily large logarithmic savings.

## 3. Application to primitives of cups

Use \(K=k(\zeta_3)\) and independent classes \(y_i\in H^1(k,\chi)\) with zero cup in \(H^2(k,\mathbf F_3)\). Include them in a finite basis of such characters (the additional characters need not have vanishing cups), giving the joint cocycle \(v(g)\) with values in \(V\otimes\chi\). For an inhomogeneous primitive \(E\) with \(dE=y_1\cup y_2\), the function
\[
 z(g)=-E(g)-\tfrac12 y_1(g)y_2(g)
\]
gives the missing coordinate of a homomorphism to \(G\) together with \(v(g),\chi(g)\). Indeed \(d(y_1y_2)=-(y_1\cup y_2+y_2\cup y_1)\). The image on the positive subgroup projects onto \(V\) and contains all central elements by commutators, hence the full group occurs. At primes where the two characters vanish the central value is exactly \(-E(\operatorname{Frob})\). In particular the refinement allows either prescribing that value or varying it while holding the required linear data fixed.
