
# Scalar cyclic, the degree-three marking cover and its norm obstruction

Use the scalar Hesse frame with $a=1$, $L/k$ cyclic cubic permuting the axes and no other line rotations except the scalar. Thus after extending by $\zeta$ the branch curve $\Gamma$ is a twist of the standard Hesse curve
$J: Z_0^3+Z_1^3+Z_2^3=3\delta Z_0Z_1Z_2$,
with origin $O=Q_{00}$. The twist is translation by $\tau Q$, where $Q=Q_{10}-Q_{00}$, $\tau$ a character for $L$ (up to switching the generator). The coordinate permutation has no fixed point on $J$ when $\delta^3\ne1$. It takes each $Q_{i\ell}$ to $Q_{i+1,\ell}$, and $Q$ is a rational point of order three. Pass throughout this note to $k(\zeta)$, renaming it $k$ and extending $L$ accordingly. The norm condition determined below descends to the original field by corestriction.

Take the isogenies $\varphi:J\to J'=J/\langle Q\rangle$ and $\nu:J'\to J$ with $\nu\varphi=[3]$. The kernel of $\nu$ is $\mu_3$. Consider the following three-sheeted cover of the simple section locus of the dual plane of $\Gamma$. Write the section as an unordered divisor $\sum P_i$ on $J$ under a geometric trivialization, so the sum is zero as a point. The fibre consists of triples $R_i$ on $J'$ up to simultaneous $\ker\nu$ translation, with $\nu R_i=P_i$ and $\sum R_i=0$. There are nine ordered choices for a fixed order of the $P_i$ and three classes of choices. The quotient description is independent of the Hesse trivialization in use: shifting by $Q$ acts by simultaneously shifting the lifts by any $\tilde Q\in J'[3]$ above $Q$. The lift is well defined modulo the specified translations.

The fibre is a torsor under $\mu_3\epsilon$, where $\epsilon$ is the sign of the three points. Indeed the differences of two lifts are triples in $\ker\nu$ summing to zero modulo the diagonal. This is the sign quotient, and a coordinate after ordering is the difference at indices one and two. Equivalently, over the field of the ordered triple and frame, the class is the Kummer obstruction to $\nu$-division of $P_1-P_2$.

This is exactly the bottom class $d$ of $\theta$ in the scalar frame, up to a nonzero factor, if the section has the independent full binary permutation group of cyclicinit. In detail, use notation in cyclicinit for $W=(\sum D_i)/\lambda$. Over the field splitting the ordered triple and frame, $\partial_\lambda W=\partial_\lambda(f_{00}-f_{10})$ by the displayed formula for $W$ there. The determinant-ratio calculation of the same section identifies this with the Kummer class of $P_1-P_2$ under $\nu$, up to sign. Indeed pairing $[3]$-division with $Q$ quotients the kernel $J[3]$ by $\langle Q\rangle$, since its own pairing with itself is trivial and the pairing is perfect. Both classes are defined over $k$. A potential difference inflates from the direct product of the frame group and the binary $S_3$, with coefficient of binary sign. Such a difference can only be a multiple of the bare three-cycle class $c$ after adjoining $\zeta$. To remove that ambiguity, work over the original field before adjoining $\zeta$, where both coefficients are $\chi\epsilon$. The frame part contributes no character by independence of the binary sign. On the binary factor the independent cyclotomic sign kills any character into this coefficient. Thus there is no inflation ambiguity for this comparison. Equivalently for the vanishing implication used below, $d=0$ over the original field forces splitting of the marking cover.


The total covering surface itself has a simple description. Before twisting, it is an open of $|3(0_{J'})|/\ker\nu$. In diagonal coordinates $z_0,z_1,z_2$ for the translation by a generator of the kernel the weights are $0,1,2$ in some order. These coordinates exist over $k$: the line bundle $3(0_{J'})$ is the pullback of $(0_J)$, so has the canonical linearization with three eigensections, each a section of a degree-one twist on $J$. On the dense torus of the quotient use $r_i=z_i^3/(z_0z_1z_2)$, with $\prod r_i=1$. They determine the quotient, by taking cube roots and observing that two choices with fixed product differ by a scalar times the given translation.

Translation by $\tilde Q$ acts as a cyclic permutation with multipliers $a_i$, after a possible renumbering of the eigencoordinates. Indeed it normalizes the projective kernel and, being a translation, commutes projectively. It cannot preserve the eigenlines each: on the sections upstairs their zero divisors are fibres of $\nu$, taken to different fibres by $\tilde Q$. Thus it cycles the three eigenlines. For any $s\in G_k$, one has $s\tilde Q=\tilde Q+c_s R$ with $R$ generating the kernel. It follows that $s(a_i)/a_i$ is a common scalar times $\zeta^{\pm i c_s}$ with consistent sign, by applying the corresponding diagonal transformation. Hence the induced multipliers $b_i=a_i^3/\prod a_j$ on $r_i$ are in $k$, and $b_1/b_0$ is the Kummer class $\partial_\nu Q$ or its inverse.

Twisting by the original translation cocycle now gives the equations $r_i=b_i\,\tau(r_{i+1})$ for a generator $\tau$ of the cyclic Galois group, up to replacing the generator by its inverse. Taking $r_0$ as coordinate gives
\[
                        N_{L/k} r_0=b_0^2 b_1.
\]
No $k$-point occurs off the torus since the three coordinate hyperplanes are transitively permuted and have no common point. Conversely if the norm equation is soluble, its solutions are dense by the elementary cyclic Hilbert 90 parametrization. This converse concerns the total cover and does not impose local solubility of the resulting companion.

To compute the norm coset, $Q=Q_{01}-Q_{21}$ by the permutation rule. The tangent-ratio pairing gives
\[
 \partial_\nu Q \ \equiv\
 \frac{m_{10}(Q_{01})m_{00}(Q_{21})}
 {m_{00}(Q_{01})m_{10}(Q_{21})}
 =\frac{(1-\delta\zeta)^2}{(1-\zeta)(\delta-\zeta)}
 \equiv\frac{3}{1+\delta+\delta^2}
 \quad\bmod k^{\times 3}
\]
up to inversion, since $-\zeta(1-\zeta)=-(\zeta-\zeta^2)\equiv 1/3$. Thus erasing the scalar bottom by this marking requires $3/(1+\delta+\delta^2)$ to be a norm from $L$. The condition is not implied by the existence of a rational point of the original surface. For example take $k_0=\mathbb Q$, $\delta=2$, and $L_0$ the unique cyclic cubic subfield of the $13$th cyclotomic field. The prime $7$ is inert in $L_0$ (its fourth power is $9$ modulo $13$), so $3/7$ is not a norm. In the scalar equation choose $Y=1,T=1$ and $A=-(1+\delta+\delta^2)/3=-7/3$.
 This gives an explicit rational point with independent scalar rotation, since $A$ has valuation one at $7$ while $L_0$ is unramified there. Finally the norm obstruction cannot be removed by an extension of degree prime to three: norming a putative solution back shows that the same power of the original class, coprime to three, is a norm. Thus this specific promising simplification of the trace marking is genuinely restricted.
