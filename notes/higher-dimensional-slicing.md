# Slicing cubic hypersurfaces over the rationals

Research note. The high-dimensional Hasse principle below is **conditional**. The singular codimension-three result does not need that condition.

Write \(X=(F=0)\subset\mathbf P^n_{\mathbf Q}\) for a geometrically integral nonconical cubic hypersurface, \(n\ge4\). Write \(s=\dim\operatorname{Sing}(X_{\overline{\mathbf Q}})\), with \(s=-\infty\) in the smooth case, and \(c=(n-1)-s\).

* If \(c\le2\), then \(X(\mathbf Q)\ne\varnothing\).
* If \(c=3\), the Brauer–Manin obstruction on a smooth projective model is the only obstruction to a rational point. In particular, rational solubility is decidable in this class.
* If \(c\ge4\) and \(X\) is everywhere locally soluble, it contains an everywhere locally soluble smooth cubic surface over \(\mathbf Q\) whose 27 lines have Galois group \(W(E_6)\). Thus the Hasse principle for this subclass of surfaces implies the Hasse principle throughout this third case. This implication does not require weak approximation on any surface. Decidability on such surfaces alone would not justify this implication.

The last statement isolates a common failure mode. If the third class contains a Hasse counterexample, a Hasse counterexample already occurs on a surface with full line monodromy.

## Geometry of sections

Over a characteristic-zero field, [Kollár, Theorem 2](https://arxiv.org/pdf/math/0005146) gives unirationality of an integral nonconical cubic hypersurface of dimension at least two from a rational point. Thus a point implies points in every nonempty open, over \(\mathbf Q\) or any completion. This identifies existence of a rational point with that on a smooth projective model, by passage to a common nonempty open. In the reverse direction for a general smooth projective model one uses the Lang–Nishimura lemma, or simply chooses a model mapping to \(X\). For local existence on a smooth model, local points are Zariski dense when nonempty.

For a general geometric hyperplane \(H\), Bertini gives geometric integrality and
\[
\operatorname{Sing}(X\cap H)=\operatorname{Sing}(X)\cap H
\]
setwise. General sections remain nonconical. Indeed, any vertex \(v\) of such a section belongs to the singular locus of \(X\). The polar \(D_vF\) vanishes on \(H\). This quadric is nonzero because \(X\) is nonconical. It therefore has at most two hyperplane factors for each \(v\), so this incidence projects to a locus of dimension at most \(s<n\) in the dual projective space. A general hyperplane thus preserves \(c\) until the singular locus disappears.

For \(c\ge3\), there is a rational pencil **all** of whose geometric members are geometrically integral. A geometrically nonintegral hyperplane section has singular locus of dimension at least \(n-3\), by intersecting components or using a repeated component. Since \(s\le n-4\), the hyperplane is tangent along an at least \((n-3)\)-dimensional subset of the smooth locus of \(X\). The Gauss map from that locus has source of dimension \(n-1\), so the exceptional parameters have dimension at most two. Their closure in the dual \(\mathbf P^n\) has codimension at least two. A general line avoids this closure. Choose the line over \(\mathbf Q\) with its general member satisfying the previous paragraph and its axis not contained in \(X\).

For a resolution of the graph of the pencil the morphism \(f:Y\to\mathbf P^1\) has split fibres. Indeed, remove the axis and the singular locus of \(X\). In this open, the graph is the original smooth variety there, and each integral fibre retains its generic point with multiplicity one. Resolve without changing this open. For a dense open in the base the smooth projective fibres are birational to the corresponding sections, by generic smoothness and spreading out. The geometric generic fibre is rationally connected. A smooth cubic of dimension at least two is Fano. A singular nonconical cubic is geometrically rational by projection from a geometric double point.

## Singular loci of codimension at most three

For \(c\le2\), take successive general rational sections down to a threefold. Its singular locus has positive dimension, so [Browning, Lemma 4](https://arxiv.org/pdf/0808.0125#page=8) implies that it has a rational point.

For \(c=3\) the threefold case is also settled. The same lemma reduces the case with no rational point to exactly 3, 6, or 9 isolated singularities. For 3 and 6 the Hasse principle is known by Colliot-Thélène–Salberger and Coray–Lewis–Shepherd-Barron–Swinnerton-Dyer, as recorded immediately after that lemma. For 9 apply [Shepherd-Barron, Lemma 3.1, Theorem 4.5 and Proposition 4.7](https://arxiv.org/pdf/1210.5178#page=8). The proposition passes from a smooth compactification of the smooth locus to the smooth locus for the Brauer–Manin test.

For dimensions higher than three, suppose a smooth projective model has a Brauer–Manin adelic point. Use birational invariance for smooth proper varieties to take the graph resolution \(Y\) above. Alternatively one can start with this very model. We use the following implication for the split pencil, writing \(\eta\) for its generic point.
\[
Y(\mathbf A_{\mathbf Q})^{\operatorname{Br}Y}\ne\varnothing
\quad\Longrightarrow\quad
Y_t(\mathbf A_{\mathbf Q})^{\operatorname{Br}Y_t}\ne\varnothing
\quad\text{for some rational }t\text{ in any prescribed nonempty open.}
\]
Here are the details because a direct citation of a conditional fibration conjecture would be insufficient. Follow [Harpaz–Wittenberg, proof of Corollary 9.23](https://www.math.univ-paris13.fr/~wittenberg/zcfib.pdf#page=47) through its penultimate sentence. The geometric generic fibre has vanishing \(H^1_{\rm et}(-,\mathbf Q/\mathbf Z)\) and \(H^2(-,\mathcal O)\) by rational connectedness. Lemma 8.6 gives a finite generic Brauer quotient. Extend a finite set of representatives over a suitable open \(U\) with \(\infty\in U\) after a base coordinate change. Their span \(B\) is finite by torsion. Proposition 4.1 gives a Hilbert subset on which \(B\) surjects onto the fibre Brauer group modulo constants. Shrink \(U\) to ensure the desired geometric conditions and remove one more finite rational point \(a\). In [Theorem 9.17](https://www.math.univ-paris13.fr/~wittenberg/zcfib.pdf#page=42) take \(M'=\{a\}\), allowed because every fibre is split. The residue map is surjective by Remark 9.18(ii), and Conjecture 9.1 holds here by [Theorem 9.11(i)](https://www.math.univ-paris13.fr/~wittenberg/zcfib.pdf#page=38), since the total degree is one. Theorem 9.22 therefore gives the claimed rational parameter and a fibre adelic point orthogonal to \(B\), hence to the full Brauer group of the fibre. The last approximation step in the corollary's proof is unnecessary for existence.

The section corresponding to \(t\) is nonconical and has singular locus of codimension three. Its smooth projective model \(Y_t\) therefore has a rational point by induction. The map to \(X\) gives the required rational point.

Effectivity uses parallel enumeration of points and finite Brauer–Manin obstructions on a smooth projective model, as explained in [Poonen, §8.2.6](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=249). A resolution can also be found by enumerating smooth projective varieties with a birational morphism to \(X\) and explicit witnesses. It is unnecessary to make the fibration theorem effective.

## Smooth varieties and singular loci of codimension at least four

Assume \(X\) has a point everywhere locally. A pencil as above spreads out over the integers with finitely many primes removed, with geometrically integral sections for every parameter modulo every remaining prime. To see this, construct the bundle of hyperplanes over the parameter line and restrict \(F\) to it. The locus of zero forms and of products of a linear and a quadratic form is closed in local coefficient charts, by properness of the projective multiplication map. Its projection to the prime spectrum is closed by properness of the parameter line and misses the generic point. Remove these finitely many primes. Uniform Lang–Weil estimates in bounded degree and dimension, with the smaller-dimensional singular locus removed, give smooth finite-field points on every section at each sufficiently large remaining prime. Hensel's lemma lifts these to all corresponding local parameters.

At each of the finitely many other places choose a smooth local point of \(X\) outside the axis where the pencil map is submersive. Such points exist by the density observation above and generic smoothness. The implicit function theorem gives an open set of parameters with smooth local points on the section. Weak approximation now selects a rational parameter satisfying the finitely many requirements and lying in any prescribed nonempty Zariski open. Repetition produces a smooth everywhere locally soluble threefold because the singular locus has codimension at least four.

For this threefold choose a general rational Lefschetz pencil. Its cover of 27 lines has full geometric group \(W(E_6)\), as recorded in [Alexeev–Donagi–Farkas–Izadi–Ortega, §§1.1–1.2](https://www.mathematik.hu-berlin.de/~farkas/a6.pdf#page=6). The arithmetic monodromy is likewise full since it preserves the line incidence. Apply Hilbert irreducibility with weak approximation at the last selection of parameters to retain this full group. This proves the third claim. This proof uses only local conditions on the initial variety.

There is also an effective construction of one such surface under the stated local hypothesis. Enumerate rational 3-planes, testing smoothness and the splitting group of the finite scheme of lines by polynomial arithmetic. Test local solubility by good reduction and finitely many local decisions. The existence proof guarantees termination. A negative answer from a point oracle on this particular surface would not prove that \(X\) has no point. In particular this algorithm does not reduce general decidability to a decision oracle on surfaces.

## Boundary of the conclusion

The above arguments are independent of the recent announcements about BSD and Vojta. [Bonolis–Browning–Glas–Wang, Theorem 1.1](https://arxiv.org/pdf/2610.08226#page=1) settle every homogeneous cubic with at least ten variables. [Hooley's nonary result, summarized by Heath-Brown](https://mathshistory.st-andrews.ac.uk/RS/hooley_rs.pdf#page=14), covers smooth forms and those with only isolated ordinary double points in at least nine variables, subject only to local solubility. The missing cases include smooth threefolds through sixfolds and possible nonordinary or positive-dimensional singular loci of codimension at least four below ten variables. Several special families are known separately.

For an affine input first homogenize, writing the omitted hyperplane as \(L=0\). For reducible forms solve rational factors separately. An irreducible non-geometrically-integral cubic splits into three conjugate hyperplanes, and rational points lie in their linear intersection. For a cone, compute the vector space \(\{v:D_vF=0\}\) by linear algebra. Its projectivization gives a point if not contained in \(L=0\). Otherwise \(L\) descends to the quotient by this vector space and one tests the lower-dimensional base with the descended affine condition. Only after this step may one use the nonconical density argument. Variables at the vertex must not be counted toward the ten-variable threshold for the affine problem.
