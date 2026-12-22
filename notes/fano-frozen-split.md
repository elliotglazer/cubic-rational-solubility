# Freezing a scalar Selmer system under two terminal split primes

This is a variant of fano-grassmann.md for the relative binary cubic norm of fano-two-primes.md. It uses one **fixed auxiliary prime** \(o\) before the two terminal primes \(p,q\). It costs no inert places. No mutual residue between \(p,q\) needs to be prescribed.

## Setup and choice of primes

Let \(S\) contain all fixed old places, including any earlier switches for purposes of testing Frobenius independently. Enlarge so the \(S\)-class groups over the ground field and its cyclotomic quadratic extension vanish modulo three. Let \(H_0,H_1\) be all additive and odd scalar characters unramified off \(S\), where odd means coefficients \(\mu_3\). On the subset of \(S\) used for recording the relaxed subspace one can allow unrestricted conditions, and elsewhere in \(S\) any fixed exact dual conditions. We preserve the full localized subspace before imposing those conditions.

Assume the current odd elliptic torsion character is \(\tau\). Take a positive split prime \(o\) trivial on all fixed testing data, including \(H_0,H_1\) and the lines. Choose scalar local coordinates using a primitive cube root at each split site, so the local pairing of additive and odd is a common nonzero multiple of \(u m'-m u'\) in arithmetic Frobenius and tame inertia coordinates. There exist global additive and odd characters \(X_o,Y_o\) with residue one at \(o\), zero localization throughout \(S\), and unramified outside \(S,o\). This follows by Poitou--Tate with the free unramified coordinate at \(o\) and the respective vanishing of \(H_1,H_0\) there. Reciprocity gives \(X_o(o)=Y_o(o)\) on the chosen Frobenius lift.

Use the cubic norm plane for \(a\in H_0\), with two terminal split primes \(p,q\). Prescribe old twist ratio \(\xi\) zero at \(S\) and equal to \(Y_o\) at \(o\); its valuations at \(p,q\) are one. For clarity \(\xi\) denotes the actual Kummer class of the output norm divided by the old parameter. At \(o\) the old line action is trivial and \(a\) is zero. A local plane element with the desired norm is available from a locally divisible point on the new elliptic curve by the ordered-root construction. For any previously given cochains which need compatible divisions one may impose triviality on their finite splitting data when choosing \(o\).

Require the following evaluations on \(p,q\).
* Both annihilate \(H_0\) and have trivial line image.
* The prime \(q\) annihilates \(H_1\), while \(\tau(p)\ne0\).
* \(X_o(p)=1,\ X_o(q)=-1,\ Y_o(q)\ne0\).

On additive characters the total Artin constraint is satisfied, including on \(X_o\), since \(\xi-Y_o\) is trivial on \(S,o\). At the two primes the orientations are chosen using the representatives of their Frobenii. A total positive sign is obtained by scaling one old local plane element by an inert base scalar of odd valuation if necessary. This changes the norm by a cube.

For the opposite-sign \(H_3\) group the full Artin constraints are compatible with these assignments. In the Galois group \(G_L\) of \(L=k^{\ker a}\) the line image is \(\langle b,\mathrm{center}\rangle\rtimes\langle c\rangle\), both three-directions inverted by the negative involution. Hence neither of them, nor any odd scalar direction, occurs in the abelianization of \(G_L\). Choose the first positive representative with the required readings and trivial line image by independence of scalar evaluations, using \(\tau\notin\langle b\rangle\) and the private ramification of the two new characters. Then take the second representative giving the required total Artin class. Its additive readings and sign are already correct. Correct the odd readings and the line image by commutators inside \(G_L\). Explicitly the positive image on the combined old and new odd scalars and the line coordinates \(b,\mathrm{center}\) is elementary abelian, the negative involution acts by negation, and commutators with it fill that image. The central coordinate is independent of scalar characters since a commutator of two elements in the full positive line group produces it. The adjustment can include all old odd scalar readings, including any finite enlargement with \(Y_o\). All stated data are chosen before the two-prime theorem is applied.

The scalar calculation below applies also in other line groups whenever the indicated Artin prescriptions can be met. For the independent negative sign acting trivially on \(H_3\), the central Artin evaluation must additionally vanish. The condition from fano-two-primes-elliptic §2 suffices when the local inputs give that evaluation. At \(o\), where the line field splits and the central character is zero, the local contribution for this center is zero even though the scalar twist is changed.

## Exact elimination

The relaxed additive system is unramified outside \(S,o,p,q\), and at these three new places its local condition is the annihilator of \(\tau+\xi\). The old \(\tau\) is unramified there. By reciprocity against \(\xi\), trivial at \(S\), any relaxed additive class with new residues \(m_o,m_p,m_q\) satisfies
\[
                     m_o\tau(o)+m_p\tau(p)+m_q\tau(q)=0.
\]
In particular \(m_p=0\). Since \(q\) annihilates \(H_1\) there is an additive source \(X_q\) with residue one at \(q\), zero at \(S\), and unramified elsewhere. Reciprocity with \(Y_o\) gives \(X_q(o)=Y_o(q)\ne0\). Write the relaxed class as
\[
                       h+m_o X_o+m_q X_q,\qquad h\in H_0 .
\]
At \(o\) its new local condition is the line of \(Y_o\) in the same scalar coordinates. The character \(X_o\) satisfies this condition by the self equality above, and \(h\) vanishes there. Thus \(m_q X_q(o)=0\), so \(m_q=0\). At \(p\) the new condition is transverse to unramified classes, forcing \(m_o X_o(p)=0\). Hence \(m_o=0\). Conversely every old class satisfies all three conditions literally. The new relaxed additive space is therefore exactly \(H_0\).

By Poitou--Tate its odd counterpart has the old localized image at \(S\). It also has unchanged dimension by the dimension comparison with the same old unrestricted additive conditions and their annihilators at \(S\), since at the three fresh split places an unramified line was exchanged for a line. In more detail, this comparison fixes the dimension of the odd kernel of localization at \(S\), initially zero. Thus odd localization remains injective. A direct continuation on the odd side sends any \(y\in H_1\) to
\[
                        y+\frac{y(p)}{\tau(p)}\,\xi .
\]
At \(o,q\) its local representative is proportional to the new torsion character, and this holds at \(p\) by the indicated coefficient.

The elimination works simultaneously for any fixed finite list of scalar systems whose odd conditions at the three fresh sites are spanned by \(\tau_i+\xi\), where \(\tau_i\in H_1\) and all \(\tau_i(p)\) are nonzero. Two nonzero scalar prescriptions can always be met when both characters remain nonzero on the positive line kernel, by avoiding the union of two proper subspaces. In the opposite-sign case this gives the ordinary elliptic and the scalar \(g\) systems of fano-opposite-shallow.md. The reduced local conditions for \(f\) also use the same ordinary elliptic lines at new sites.

## Pure tests

In particular, if the initial elliptic dimensions are \(1,2\), with generated classes \(a\) and \(b,\tau\), the new ones are \(1,2\) with \(a\) and \(b,\tau+\xi\). The actual point realizing \(a\) gives rank two by parity as before. The positive pure space of fano-opposite-shallow.md has every test represented, modulo the new torsion, by an old class zero at the three new places: simply subtract the pure odd torsion component in the old class to kill its evaluation at \(p\). This works because its odd component is automatically zero at \(o,q\), and the additive component is zero at all three. Thus the extra pre-terminal common-intersection hypothesis of §4 there is unnecessary in this construction. The relative pairing and commutator variation in that section work without change, adding \(o\) to the newly ramified places. Its contribution is fixed. Multiplication by a commutator of positive elements fixing \(L\) does not change any of the scalar evaluations in this note.

