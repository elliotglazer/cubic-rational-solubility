# The Fano torsor over a pure 3-group of lines

Research note, 21 December 2026. This isolates a reduction and an obstruction for the new threefold method. It does not yet force the final Kummer condition.

Let $k$ be a number field, $X$ a smooth cubic surface, $W_t:F_X=t z^3$ and $J=J_t$ the principally polarized intermediate Jacobian of this threefold. Assume the geometric identification in fano-ambient.md of the kernel of the skew isogeny $\lambda:J\to J^\chi$ with
$$
 M=R/3\Lambda,\quad R=E_6,\quad \Lambda=R^\vee.
$$
Here the identification uses line differences, *without* a cyclotomic twist, $\chi$ is the mod-three cyclotomic sign and the opposite kernel is $M\chi$. Take the positive root form $\beta$ on $M$. Choose a line weight $\ell$. The torsor to be made Kummer is
$$
              \eta(g)=g\ell-\ell\bmod 3\Lambda .
$$
It is the extension class of the affine coset of $M$ in $\Lambda/3\Lambda$ on which the degree is one. In particular its cohomology class does not depend on the line. Suppose the line group $S$ is a 3-group. The statements on $\eta$ here do not require $\chi\ne1$. The switching statements do require it, so the joint image is then $S\times\langle\chi\rangle$.

## 1. Exactly when is the extension split?

The answer is **exactly when $S$ fixes a line**. In particular it is never split for a Picard-rank-one 3-group. Use Weyl-prime-to-three.md. A fixed line gives the required weight. Conversely the conjugacy types support 2, scalar $I$ and their overgroups contain a cyclic subgroup of order three with that type. For support 2 take the rotation $(1,1,0)$, for $I$ take $(1,1,1)$ and in both cases take $\ell=(e_1-e_2)/\lambda_d$. Then $\eta(g)=-e_1+e_2$ in $M$, whereas
$$
       (g-1)M=\langle e_1+e_2,z\rangle
       \quad\text{or}\quad
       \langle e_1+e_2+e_3,z\rangle ,
$$
respectively, where $z=\lambda_d e_1$. These follow directly by applying $g-1$ to $h=(e_1+e_2+e_3)/\lambda_d$, the three $e_i$ and $z$. Support 1 and the trivial subgroup are the remaining possibilities and both fix a line. This proof distinguishes the support-2 case which has a stable six, but no fixed line and a nonsplit affine extension.

In particular for **every** $g\in S$, $\eta(g)\in(g-1)M$ holds if and only if $g$ fixes a line. The allowed Frobenius elements are the identity and those of support-1 type. They have fixed dimensions $5$ and $3$, respectively. The order-nine elements with fixed dimension one are excluded.

## 2. Finite cohomology table

Define
$$
 U_S=\{x\in H^1(S,M): x(g)\in(g-1)M\ \text{whenever}\ \eta(g)\in(g-1)M\}.
$$
Let $s=\dim M^S$, $h_1=\dim H^1(S,M)$, $u=\dim U_S$, and $v=\dim(U_S\cap\operatorname{im}H^1(S,R/3R))$. The last column counts **nonidentity** allowed elements. This is a calculation over $\mathbf F_3$.

| line type | $s$ | $h_1$ | $u$ | $v$ | nonidentity allowed |
|---|---:|---:|---:|---:|---:|
| support 1 | 3 | 2 | 0 | 0 | 2 |
| support 2 | 3 | 2 | 2 | 2 | 0 |
| $I$ | 3 | 3 | 3 | 3 | 0 |
| Zero | 2 | 4 | 1 | 1 | 4 |
| Rep | 2 | 4 | 2 | 2 | 2 |
| $A$ | 2 | 4 | 4 | 3 | 0 |
| $C_9$ | 1 | 1 | 1 | 1 | 0 |
| $V$ | 1 | 5 | 2 | 2 | 6 |
| $H$ | 2 | 4 | 4 | 4 | 0 |
| $B$ | 1 | 2 | 2 | 1 | 0 |
| $P$ | 1 | 3 | 2 | 2 | 6 |

The computation is reproducible by running fano-independent.mjs with Node. The script builds the six-dimensional affine matrices on $\Lambda/3\Lambda$. Translation columns for $r_j$ use $(\zeta_d-1)/\lambda_d=-\zeta_d^2$, and for $p=(123)$ one uses $(p-1)\ell=-h-\lambda_de_2$. Unknown values on generators extend along the multiplication table via $x(gh)=x(g)+g x(h)$. A linear equation is added whenever a vertex is reached a second time. Local constraints are computed by the left nullspaces of $g-1$. Finally $R/3R$ is the contragredient of the six-dimensional matrix representation, and its projection to $M$ is restriction of functionals to $M$ followed by the inverse of $\beta$. In these coordinates the matrix of $\beta$ is diagonal $2$ on the middle three coordinates and $\left(\begin{smallmatrix}2&1\\1&0\end{smallmatrix}\right)$ on $h,z$. The script checks in all cases that $\eta$ itself lifts, as it must by taking its values in $R$ before reducing. A lift to $R/3R$ is weaker than a lift to $R$, so no Brauer comparison is asserted from this column alone.

## 3. The inert-prime reduction, including the rational kernel

Suppose an initial twist with $\eta$ locally Kummer has been obtained. Write $A=\operatorname{Sel}_\lambda J$ and $B=\operatorname{Sel}_{\lambda'}J^\chi$. Include all old bad places, ramification and places above $2,3$ in $S_0$. Assume first that all these places and the archimedean places split on $\chi$. This can be arranged after one further quadratic extension, split at the originally split places, locally cyclotomic at the others, and ramified at a further good odd place to remain disjoint from the fixed fields. The initial local conditions persist. No new place at which good reduction fails is thereby introduced.

At a new good prime with $\chi=-1$ and line Frobenius $g$ one has
$$
       H^1(k_q,M)=M_g\quad\text{unramified},\qquad
       H^1(k_q,M\chi)=M^g\quad\text{via tame inertia}.
$$
Indeed $g$ is unipotent, so $-g-1$ is invertible. At a ramified cubic twist the inertia-fixed three-primary torsion is exactly the $\lambda$ kernel since an inertia generator acts through a primitive CM scalar and its difference from the identity generates the same ideal as $\lambda$. Thus the local $\lambda$-image becomes zero, because the target $J^\chi$ has no rational three-primary torsion there. Local Kummer groups away from three are computed on primary torsion by quotienting by a pro-residue-characteristic open subgroup. The opposite local condition becomes full by duality. These changes are reversed from the good unramified conditions.

It follows one can make
$$
          A=\operatorname{inf}(U_S)\cap A_{\rm initial}
$$
by twisting only at finitely many such primes, always with $g$ allowed and keeping the twist unchanged at $S_0$. Indeed $A$ can only decrease. A class not inflated from $S$ has a nonzero value over the common kernel of both linear actions, by inflation-restriction and the order-two sign. Multiplying such an element by an order-two lift of the negative cyclotomic sign and trivial line action yields an inert prime with trivial line action detecting this class. The lift has zero cocycle value in $M$. An inflated class outside $U_S$ is detected with line action the offending $g$ and negative sign. These statements use Chebotarev on the finite quotient carrying the current cocycles. Pair every chosen Frobenius with its inverse in the compositum with an old ray field, choosing distinct primes. The product of the two prime ideals has trivial ray class, so has a generator which is a local cube at the old finite places after taking a large modulus. Both primes are allowed. The other unramified good conditions do not change. Iteration proves the assertion. A further single inert prime with trivial line action and trivial image in the three-primary ray quotient can always be added without changing this final $A$ by taking a negative-sign involution and using a cube of a fractional ideal in the ray prescription.

Let $n_5,n_3$ count the new inert primes with trivial and nontrivial allowed line actions. The Greenberg–Wiles formula gives
$$
             \dim A-\dim B=s-5n_5-3n_3 .
$$
For the initial twist the old local terms total zero since the two isogenies identify at split places and are dual, and the unramified good places give zero separately. The initial difference is thus the global degree-zero term $s$. Each change at an inert prime reduces the difference by $\dim M^g$ by the preceding local calculation.

When at least one such prime is present, $J(k)[3^\infty]=M^S$ and $J^\chi(k)[3^\infty]=0$ by the same inertia argument. In particular $B$ contains the **$s$-dimensional** Kummer image $T$ of $J(k)[\lambda]$. Write $\mathcal C_A,\mathcal C_B$ for the alternating pairings on the two Selmer groups induced by Cassels–Tate and the canonical principal polarization. Then $T\subset\operatorname{rad}\mathcal C_B$.

A sufficient condition under finiteness is
$$
 \dim\operatorname{rad}\mathcal C_A=1,\quad
 \eta\in\operatorname{rad}\mathcal C_A,\quad
 \operatorname{rad}\mathcal C_B=T.
$$
Indeed the radical of the alternating pairing on $\Sha(J)[\lambda]$ is its intersection with $\lambda'\Sha(J^\chi)$ by functoriality and perfect duality. If the image of $\eta$ is nonzero, let $\tilde\eta$ be a preimage under $\lambda'$ in $\Sha(J^\chi)[3]$. Then the nonzero class $\eta$ spans the whole radical of $\Sha(J)[\lambda]$, by the dimension bound. The radical of $\Sha(J^\chi)[\lambda']$ is zero. Thus the map $\lambda'$ from $\Sha(J^\chi)[3]$ to the former radical is surjective with kernel $\Sha(J^\chi)[\lambda']$ of even dimension, by nondegeneracy. But $\Sha(J^\chi)[3]$ has even dimension by perfect alternation on the full finite three-primary group. This is impossible. More generally the two Selmer radicals modulo their respective Mordell–Weil contributions have the same parity.

The reduction to $U_S$ settles only the first Selmer dimensions. A construction of the required pairing ranks and the fixed-row computation are separate remaining tasks.
