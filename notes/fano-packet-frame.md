# Packet stopping without cyclicity or inflation restrictions

Companion to fano-packet-stopping.md, 22 December 2026. Keep its finite interpolation input and its scalar inertia and parity assumptions. In particular for the direct regular-order implementation assume the full linear span (7). We remove both cyclicity of $M$ and the assumption about number and signs of inflations. The mark is assumed nonzero. This note only uses switched test matrices, not any interleaving proof for the input.

## 1. A vector built out of a whole frame

In the packet convention of §1 replace **each** of the four labels $B_1,B_2,C_1,C_2$ by $m=\dim M$ elementary regular labels. Thus a label now supplies $M^m$ in each sign. Instead of a cyclic $h$ use
\[
                       h=(h_1,\ldots,h_m)\in M^m
\]
for any basis of $M$. Keep exactly the same alternating matrices on the enlarged labels with $H$ and $K$ now of codimension one in $M^m$. The construction from saturated order matrices in §8 works verbatim, since the matrix required on the elementary labels is finite and uses only off-diagonal entries. The common multiplicity intersection now uses $4m$ coordinates per list. This still costs bounded codimension.

Each active label has the old words $s_{j,1},\ldots,s_{j,m}$ of its elementary indices. On the active coefficient at $B_j h$ these read the individual basis vectors $h_l$. Thus a linear combination of associated switch symbols provides every $v\in M$, even with no conjugations of these words. In §4 the unwanted interactions can again affect only the dead space in one of these enlarged $B$ labels, paired perfectly with its reserve. In the opposite inactive sign the entire enlarged $B$ has a reserve.

## 2. Several inflations in either sign

Take $I_\pm$ to be the subspaces of $C_{n+1,\pm}$ represented by inflations. Use cocycles on the joint sign-and-line quotient throughout. The scalar inertia prevents any nonzero torsion Kummer from being an inflation: evaluation there reads the invariant point itself up to a unit, and higher three-primary rational torsion is excluded by scalar inertia. Restriction to the positive subgroup is injective on these classes in each sign by index two. In particular the transport argument for (4) can give *any* functional on $I_+$ or, separately, on $I_-$. The elements of these two subspaces have no packet coordinates. They are bounded in number independently of the multiplicities, since they come from the fixed finite quotient.

Use the length-$n$ lifts of all these classes as affine inputs in §4, retaining the chosen projection of the $(n+1)$-layer lift for $\eta$. Impose zero on their two-layer readings at every retained active word as in §8. This adds a bounded number of linear equations to the multiplicity intersection. The readings in question exist for these actual lifts and are additive on the words by their trivial Tate action. Restriction to nonsingular complements as in §8 leaves the same bounded-loss conclusion.

Simultaneously choose the following opposite-sign entries at $d_{n+1}$:
\[
              I_+/\langle\eta\rangle\hookrightarrow V^*,\qquad
              I_-\hookrightarrow U^*,\qquad d_{n+1}(\eta,-)=0 ,
\]
where $U,V$ are active positive and negative subspaces. Indeed for a negative active label use the sums of transport symbols at positive group elements with the corresponding vectors from §1 so that $\sum_g(\rho(g)-1)^\dagger v_g=0$. This realizes any desired change on that coordinate in $I_+^*$ and respects $d_n$ on its active direction. The identical procedure on a positive active label realizes a change on $I_-$. Each symbol in this operation is paired only with tests of the appropriate opposite sign in the derived matrix. There is no mixed sign restriction from using positive transports. Inactive directions do not survive $d_n$. None of these changes alter a row of $d_n$ belonging to an inflation, since they vanish in (1) of fano-packet-stopping. Consequently the $I_\pm$ are the same actual spaces of inflations afterwards. The new $d_n$ errors on old argument versus dead $B$ argument can all be absorbed simultaneously by reserve additions: every added correction in the active sign uses only its $C_i K$ subspace, never its $C_i c$ direction. In the inactive sign the $C_i M^m$ spaces are mutually orthogonal. Thus there is still no error on old against old, and the proof that the full $\eta$ row is zero on $C_{n+1}$ works without change. The entries on other old inflation pairs can be arbitrary.

## 3. Simultaneous completion of the two cross rectangles

Put $C_{n+1,+}=U\oplus P$ and $C_{n+1,-}=V\oplus Q$. By §5 of fano-packet-stopping, all entries of active versus opposite mobile are available independently, with all previous choices retained. Thus we may make both
\[
             P/\langle\eta\rangle\longrightarrow V^*,\qquad
                       Q\longrightarrow U^*
\]
injective, extending the injections on the inflation subspaces. Denote the first row image by $J$ and write the transpose of the second map as $q:U\twoheadrightarrow Q^*$. Choose the still free block $U\to V^*$ with image in a complement $J'$ of $J$, mapping $\ker q$ **onto** $J'$. The dimension bound in §1(v) is sufficient. The rows of $U$ now have image $J'\oplus Q^*$, which is complementary to the image of the $P$ rows regardless of the old-to-old matrix. Hence the negative radical is zero and the positive radical is exactly $\langle\eta\rangle$ plus a subspace of $U$. The final even form argument of §6 applies as stated since the basis readings give all of $M$.

Thus under the finite packet-and-mark input the stopping mechanism uses no sign restrictions on hidden inflations, and no cyclicity property of the cubic's group. In particular it does not require proving that a further inflated tester is excluded by a prescribed axis prime.
