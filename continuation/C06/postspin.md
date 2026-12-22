# C06 AF. Prescribing the mixed coefficients at primes of the sign tests

This is a variant of [C07/affine.md §§4–5](../C07/affine.md). Its purpose is to choose the pure first sign tests **after** the first-norm Boolean labels, for example over a further working field. No claim about the size of a lower-test space follows from this variant. Use the hypotheses of C07 §5 for the affine second Selmer lifts, including the local transports and the interpretation of the third obstruction in [C08/spin.md](../C08/spin.md).

## 1. Cochains fixed before the sign tests

Let $k$ be the current working field with $K=k(\zeta_3)$ quadratic. Take the first-norm signs $d_i$ independent and ordinary $w,\gamma$ independent, remaining so over $K$. These conditions persist after a field extension of degree prime to three. Take the sign cochains $\pi_i^0$ from C07 with
$$
                       d\pi_i^0=d_i\cup\gamma ,
$$
and the analogous ones for $w$. Use C07’s pairwise normalizations: at a place of $p_i$, every $d_j,\pi_j^0$ for $j\ne i$ is zero after the specified local transport. At the earlier old places the $d_i$ are all trivial, with $\pi_i^0=j_i\gamma$ under the chosen offsets, and similarly for $w$. At any exceptional place where that normalization is unnecessary, assume the $d_i,\pi_i^0$ unramified or the same local solvability conditions below. It suffices to verify these facts over $K$. Representatives are taken from fixed choices of roots as in C07, and the data can be restricted from an earlier field. The $d_i,\pi_i^0$ are unramified away from the old and private sites.

For each $i<j$ take **ordinary** cochains $D_{ij}$ and $B_{ij}$ with
$$
\begin{split}
 dD_{ij}&=d_i\cup d_j,\\
 dB_{ij}&=(d_i d_j)\cup\gamma-d_i\cup\pi_j^0-d_j\cup\pi_i^0.       \tag{AF1}
\end{split}
$$
Here $d_i d_j$ means pointwise multiplication, so $d(d_i d_j)=-d_i\cup d_j-d_j\cup d_i$. This verifies the second right-hand side is a cocycle by cancellation against the differentials of the $\pi$'s. Both right-hand sides have zero local obstruction. Over $K$ they vanish at every earlier place with the two $d$'s zero, and also at each private place by the pairwise normalization. Elsewhere they are unramified, so their classes vanish by cohomological dimension one of the unramified quotient. This proves the global assertion by restriction to $K$, Brauer injectivity there, and corestriction through degree two. Set $D_{ji}=-D_{ij}-d_i d_j$. Include **all** additional ramification of these chosen primitives in the old set before constructing sign tests. The tests can be required zero at those additional places.

Write the corrected second changes as $\pi_i=\pi_i^0+m_i d_i$. The $m_i$ may be completely unknown, e.g. dependent on the eventual terminal prime. For the mixed difference of the global third entry in the $i,j$ directions one can use
$$
             B^m_{ij}=B_{ij}-m_jD_{ij}-m_iD_{ji}.                \tag{AF2}
$$
Indeed its differential is exactly the mixed difference of C07 (8). The actual difference can differ by a global ordinary character, which has zero total pairing with any global sign test by reciprocity. In particular at places with both $d$'s zero the formula is $B_{ij}+(m_i-m_j)D_{ij}$.

## 2. The adjustable prime of one test

Fix the localizations $a_v$ of a sign test at the old set $S$, including the private $p_i$ and every additional ramification just specified. Require $a_v=0$ at every $p_i$ and all places where the prescribed old transport of C07 need not hold. Assume the local values are permitted pure sign classes. At the other old sites the mixed local third entry in directions $i,j$ can be taken to be $-j_i j_j\gamma$, by the reindexing in C07 §5. Thus the old contribution to the mixed functional in the normalization of (8) is
$$
 A_{ij}+(m_i-m_j)C_{ij},\quad
 A_{ij}=\sum_{v\in S}\operatorname{inv}_v(a_v\cup(B_{ij}+j_i j_j\gamma)),\quad
 C_{ij}=\sum_{v\in S}\operatorname{inv}_v(a_v\cup D_{ij}).           \tag{AF3}
$$
Terms with $a_v=0$ are read as zero. This formula may equally be computed on the places of $K$ and divided by two. The ordinary characters in these local pairings are closed because the $d_i$ there vanish over $K$.

Globalize $a$ with the prescribed values and one new good split prime $q$ at which it has valuation one, using the ordinary generator-ray prescription for signs. As usual it is necessary that the prescribed values annihilate every ordinary character required to vanish at $q$ and unramified off $S$. Include $w,\gamma$ among those characters. Impose $u=U=0$ and zero readings on all the $d_i$ at $q$. Also impose zero readings on both families of $\pi_i^0$. The additional nonabelian requirements here and below are justified in §3. Use $q$ as a private type $P$ place where $c$ is on the line of $a$ and the local hypotheses of C07 hold. For instance with the first input a unit and the second near a simple scalar root, $G/H$ is a cube and $M=-c$. The line of $c$ is adjustable. Changes of the second cochain are zero here. For the local third entries one can use the same representative at all vertices, so their mixed difference is zero. More intrinsically, an extra linear root offset multiplies the fixed second entry and its quadratic term multiplies $\gamma=0$.

At all other sites require one of the following conditions.

* The test is zero.
* The test and the cochains in (AF1) are unramified, and all local third representatives can be taken unramified as in C07.
* The test and the cochains in (AF1) are unramified, and the local $d_i,\pi_i^0$ all vanish with $\gamma=0$, as at the other private $P$ sites, so the mixed local third contribution is zero.

Inert terminal primes satisfy the first condition for an unramified sign test. Ordinary good $G$ sites with unramified branch satisfy the second condition, irrespective of their omitted-axis behavior.

With these hypotheses the mixed difference of the third obstruction on $a$ is, up to one fixed unit,
$$
        A_{ij}+\epsilon B_{ij}(q)
             +(m_i-m_j)\big(C_{ij}+\epsilon D_{ij}(q)\big),         \tag{AF4}
$$
where $\epsilon\ne0$ is the uniformizer/unramified pairing unit. There is no dependence on the remaining Boolean coordinates. Consequently one can make every correction term vanish by prescribing $D_{ij}(q)=-C_{ij}/\epsilon$. The $B_{ij}(q)$ can then prescribe **every** mixed coefficient independently of the unknown affine part.

## 3. Simultaneous Frobenius prescriptions

Use a finite Galois extension containing the fields of the displayed cochains and the prior prescriptions. Start with a Frobenius meeting the compatible ordinary ray, sign and splitting conditions at $q$. Work over $K$, so the sign characters are now homomorphisms. Choose elements $g_i$ reading the $d$'s as the $i$th coordinate vector and reading $w,\gamma$ as zero. Choose $h_\gamma,h_w$ reading the ordinary characters $\gamma,w$ as the corresponding coordinate vectors and all $d$'s as zero. This follows from character independence over $K$, with any further genuinely independent first-level characters taken zero when needed.

1. Multiply by powers of $[g_i,h_\gamma]$ and $[g_i,h_w]$ to set the two families of $\pi$-readings to zero. Their readings on the respective entries are units and all other such readings are zero by the two cup differentials.
2. Multiply by powers of $[g_i,g_j]$ to set the $D_{ij}$ readings as prescribed. These commutators are invisible on the $\pi$'s. They are the elementary alternating matrix entries on the $D$'s.
3. Multiply by powers of $[g_i,[g_j,h_\gamma]]$ for $i<j$. The inner commutator has all first-level readings zero and only the $j$th $\pi^\gamma$ reading nonzero, up to a fixed sign. The outer commutator is invisible on all first-level characters, $\pi$'s and $D$'s. Its $B_{kl}$ reading is zero except for $\{k,l\}=\{i,j\}$, where it is a unit. To check this last assertion, in (AF1) restrict to the subgroup generated by $g_i$ and $[g_j,h_\gamma]$. The character $\gamma$ vanishes on this subgroup, the $\pi$'s become homomorphisms, and the differential of $B_{kl}$ becomes the negative sum of two ordinary cup products. The commutator evaluates their alternating determinant as asserted.

All these adjustments are invisible on the abelian ray of $k$ and the elementary sign fields over $K$. At the final Frobenius the $d_i,\gamma,w,\pi_i^0$ readings are zero, so the $D,B$ adjustments add linearly and their final readings are well defined up to conjugation. For example, over $K$ the cochain equations have zero cross terms with such a Frobenius on either side, and the same holds under conjugation over $k$ since $B,D$ are ordinary. Chebotarev gives arbitrarily many choices of the split prime with the required evaluations. This argument presumes no additional ray **over a nonabelian intermediate field** restricting the commutators. Any such extra prescriptions need separate checking.

One may repeat the construction for a basis of sign tests, taking every new test zero at the previous supporting primes and each later prime split on the earlier tests. For multiple independent families of $d$'s the same commutators work on the combined list. It is not necessary to prescribe mixed terms across families that are never used simultaneously. The linear independence hypothesis concerns the combined list if arbitrary assignments to that list are used.

## 4. A source of the old local data

In the independent $u,U$ setting with an old $r$ prime as in [AD](affine.md), consider a family of sign vectors representing the desired local pure-sign quotients at three. Take them zero at all supplementary completions when those quotients are zero. Suppose the protected ordinary characters other than $w$ vanish at these original three-adic places, as in §4 of AD. At $r$ the local ramified line of $c$ is permitted on the pure sign side, while $w$ is a nonzero unramified character. Adjust the value on that line to cancel the single global pairing with $w$. This retains zero pairing with $\gamma$ on the common ramified line. All other protected ordinary entries are assumed zero there. For probes also required on the omitted axis the same adjustment is allowed since the omitted line at $r$ agrees. Alternatively use the subspace already annihilating $w$ in AD §5. Thus old values for the new tests can be chosen even if the restrictions of the earlier tests fail to be admissible at the supplementary places.

The conclusion is conditional on the scalar cuts keeping those sign tests and on the specified local transports at every other place. It addresses the mixed coefficients for any one terminal search. It does not require comparing the affine parts for different terminal shifts.
