# C28. An index change at any nonsplit tame toric place

This is a local supplement for the extra quadratic-sign problem in [C13, nu.md](../C13/nu.md). It concerns **equal** lengths, (2,2), and the split residual plane. Work over the base after removing the extra quadratic sign, as in that note. Use a finite place of residue cardinality q away from three where the cyclotomic sign is nonsplit. Thus q≡−1 modulo three. Suppose the opposition ρ is unramified there and the normalized mixed threefold P has nontrivial unipotent inertia. No Brauer or Sha hypothesis is needed for the local calculation.

The line extension is unramified here by the tame relation in the three-group H₃. After an unramified cubic extension if necessary, assume all lines split. This keeps the sign nonsplit and the inertia unchanged. The scalar-normalized threefold now admits the following two local choices. Use the grade B sign convention of paper/scalaraway.tex: the middle e has sign χ and the plane F has trivial sign. As there, D is the scalar additive condition and Π,Ξ are the projected and pure plane conditions.

|scalar class τ|D|Π=Ξ|d(E)|d(P)|d(P)−d(E)|
|---|---|---|---|---|---|
|0|unramified line|wD|0|−1|−1|
|nonzero|0|0|−1|−1|0|

Here w is an isotropic line in F determined by inertia. The first row gives a single dimension of Z₀ transverse to w and no X contribution. The second gives neither. Both choices have a fixed line for the actual comparison and zero local marked invariant.

## Proof

At τ=0 let T be the Eisenstein lattice for P perfect at three, V its fraction space and R a tame inertia generator. We use the normalization where the scalar curve is the good Fermat elliptic, so the actual inertia action is unchanged. We have (R−1)²=0 by semistable monodromy for unipotent inertia, as in paper/scalaraway.tex. Thus W=im(R−1) in V is a line, isotropic by unitarity, and V^I=W^⊥. Write Q for an arithmetic Frobenius. It is semilinear on this space and preserves W. Therefore the primitive reduction w of W is a sign-stable isotropic line in T/λ. It must lie in the plane F since the only other sign eigenspace is the nonisotropic middle line. Using the opposite sign on the underlying point lattice would give exactly the same eigenspaces.

We claim Q² is the identity on V/W^⊥. Denote its eigenvalues on W and on V/W^⊥ by θ and μ respectively. The tame relation gives θ/μ=q² via the map R−1. The Hermitian similitude gives barθ μ=q². Hence μ barμ=1. As Q itself is semilinear on a one-dimensional quotient, μ=a bar a for a local Eisenstein unit a. Thus μ is rational and is one modulo λ, forcing μ=1.

Over the unramified quadratic field splitting the sign, the values of a first Kummer cocycle on inertia and Frobenius can be represented by

    (R−1)x mod λT,           (Q²−1)x mod λT,

where x is a representative in V of a rational three-primary torsion point in V/T. Indeed the torsion points suffice for the first Kummer quotient since all other factors of the compact local point group away from three are uniquely divisible by three. Dividing the torsion point by λ gives the displayed cocycle under the identification λ⁻¹T/T≅T/λT. The two values lie respectively in w and w^⊥ by the result for Q².

In the descended grade B first cohomology the inertia value must lie in the χ eigenspace, since q≡−1. Thus that value is zero. The unramified value belongs to F and hence to F∩w^⊥=w. Conversely take a primitive integral vector y on W. The operator Q²−1 is invertible on V^I by the finiteness of local rational three-primary torsion over the unramified quadratic field. Solve (Q²−1)x=y there. The point x mod T is invariant, giving zero inertia and the nonzero Frobenius value y mod λ. Its grade B class descends by normalized corestriction since the plane has trivial sign. This proves the entire first Kummer image is the unramified line wD. Subtract the two plane kernel dimensions for P, and one kernel dimension for E, to get the first row.

For τ≠0 the scalar first image is zero and the opposite scalar torsion fills the odd line. The same opposite division of the two plane kernel points forces zero plane projection on P by duality. The middle torsion Kummer is nonzero, since its coefficient is τ+ρ and ρ is unramified, hence zero over this nonsplit place in the odd character space. Thus the first Kummer dimension is one on P, giving the second row.

## Scope

Together with the opposition-ramified case in C13, nu.md, this gives an index choice at a nonsplit tame place where the scalar-normalized threefold has nontrivial inertia. Indeed a vanishing opposition on inertia leaves unipotent inertia here by the first-digit and eigenvalue argument of paper/scalaraway.tex. A new global scalar must still meet the local prescriptions at all sites. The lemma does not ensure such a place exists.
