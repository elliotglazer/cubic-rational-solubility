# C10. A first-layer stop for a denominator with an active pole

Assume the geometry, higher lifts, finiteness and arithmetic hypotheses of C26/induction.md and C26/oneprime.md, **including the rational one-polynomial prime-value assumption** in the latter. Take the residual denominator branch $v_3(u)\le-2$, with at least one active prime, i.e. a prime $p\ne3$ with $v_p(q)$ prime to three. Use the sign conventions of C10/euler.md and C26/simultaneous.md.

**Claim.** A single switch in C26/oneprime.md can attain
$$
          E_1:(1,0),\qquad B:(2,1),\qquad W:(1,1).              \tag{1}
$$
In particular the finite-precision return of C26/mixedzero.md applies also to these denominators. The proof does not assume inclusion of the local conditions of the pure or mixed first coordinate in the distinguished one at three.

## 1. Initial fields, signs and indices

Use C26/mixedzero.md §§1–2 with C10/euler.md §§3–7. At an active pole use the extra $t=-\alpha$ branch as in that note and preserve also an ordinary zero-scalar place with nonzero good-axis second reading. Retain at least **50** local copies with scalar class zero at active poles, including at least one with the indicated nonzero reading, by the completely split initial arithmetic interpolation of sufficiently large degree. Preserve the three requirements at every further movement and interpolation. No further unramified degree increase is needed at these places. Use the auxiliary character primes of signs $(+,-),(+,+)$, and the single nonsplit prime of sign $(-,+)$, as there.

At three take
$$
 \pi^3=3/2,\qquad a=-1/(2(1-\pi)^3),\qquad
 K=\mathbf Q_3(\pi,r),\qquad r^3+3(r-1)=a .
$$
This is the totally ramified degree-nine field of the last section of C26/tworanks.md. The class $[q]$ is nonzero over $K$, equals $[1/2]$, and is represented by $a/r^3$ at depth thirteen. Use initial degree twenty with local fields $K,K,\mathbf Q_3(\zeta)$. On the two $K$'s take the preliminary quadratic fields $K'$ unramified quadratic, and $K(\zeta)$, respectively. Use the near-$B_0$ prescription of C10/euler.md §3 everywhere above three, so all further local scalars have class $t=\alpha$. This is admissible by C26/explicit.md and C26/denom.md. Only $K'$ is noncyclotomic. At the selected active rational prime one may split the initial degree into two unramified degrees ten. The other places have the original choices with this total degree. The single input at $K'$ and all later-preserved copies, and the ordinary split inputs at the cyclotomic places, satisfy the same inflated equations as in C10/euler.md §6.

The centered contributions at $K'$ are
$$
                 (c_{E_1},c_B,c_W)=(0,0,-1).
$$
Indeed in (4) of C10/euler.md the cube with $d=9$ occupies the full internal grades $14,16,17,19,20,22,23,25,26$, with four negative grades of dimension two. This gives centered $-1$. The noncube $[1/2]$ replaces the full grade at fourteen by two one-dimensional grades at thirteen and fourteen. The former is negative, so its centered value is zero. The distinguished short parameter is $1/2$, the central mixed parameters are $q^2/2,1/2$, and the pair is induced. The total Euler differences are consequently
$$
           (0,-1,1)+(0,0,-1)+(1,2,0)=(1,1,0).
$$
We next need the **coordinate** value on the mixed factor at this one noncyclotomic completion above three.

## 2. Comparing Kummer images in the deep approximation

We spell out a refinement of the good-coordinate comparison of paper/cmaxesdeep.tex, C26/tworanks.md and C26/degrees.md. Put $M=K'(\zeta)$, $L'=M(\sqrt[3]q,\sqrt[4]3)$. The normalization here and throughout this section is $v(3)=1$. On the models in that comparison one can use agreement modulo $I_b$ for $b=4/3$, including the signed operators and the descent. Indeed the translation $\delta=U/(2c_0)$ in C26/degrees.md gives this exact depth for the equation and for the descent, as its coefficient estimates show. Rigidity of the homomorphisms works modulo the entire $I_b$, by successive square-zero steps starting at their common special fibre. The graph quotient at two and the integral operation $(\lambda-1)/2$ then agree to the same depth by the étale and uniqueness argument of cmaxesdeep. The scalar twist $T=q$ uses a cube root in $L'$. The available trace-one loss over $M$ is $\epsilon=1/27$ from C26/tworanks.md. In particular $c=b-\epsilon>3/4$, and even $b-1/2>3/4$.

Here is the precise comparison on Kummers. Work first over $M$. The two first kernels over the algebraic closure are canonically matched by agreement of reductions at depth $b-1/2$, using the model identification. Indeed a kernel vector transported modulo $I_b$ has a smooth lift whose image under $\lambda$ has depth $b$. Correct it uniquely at depth $b-1/2$ by the formal bijection in the proof of cmaxesdeep:comparison. No nonzero kernel point is at any depth greater than $1/4$. The match is Galois equivariant, including the extra descent, and respects the product coefficient structure through the common operators.

Given an $M$-point $P$ on the first variety, transport it to an $M$-point $P'$ of the second with agreeing reductions at depth $c$ by the averaging proof of that lemma. Take any division point $Q$ with $\lambda Q=P$ over a finite extension and lift its reduction to the other variety by smoothness over the compositum with $L'$. The image under $\lambda$ differs from $P'$ by a point at depth $c$. Correct the lift at depth $c-1/2>1/4$ to an exact $Q'$, using the same formal bijection over this larger field. For each Galois element over $M$ the differences of the corresponding division points agree modulo $I_{c-1/2}$, since the models respect descent. The differences are in the first kernels. This identifies them by the preceding unique match because $b-1/2\ge c-1/2>1/4$. Thus their literal first Kummer cocycles correspond. Reversing the two models gives equality of the Kummer spaces. In particular this is not an inference from equal dimensions alone. Restriction and corestriction give the signed comparisons over $K'$.

We can also apply this argument to a first-kernel point itself, taking the matching first-kernel point as $P'$. For this the agreement of the actual points at depth $b-1/2>3/4$ suffices in place of $c$. Their Kummers thus match under the same identification. Over $M$ the entire first kernel is rational and these Kummers are precisely the first digit operator on first-kernel vectors. In the mixed basis its two entries are $t+\alpha=2\alpha$ on $e_1$, and $t-\alpha=0$ on $e_2$. On the central model its two diagonal factors have the corresponding nonzero and zero digits, because the majority coefficients are $qT=q^2$ and $q/T=1$ before halving to short parameters, and the equianharmonic reference character is trivial through the first digit. The two lines are identified individually, as kernel and image of the digit at an element with $\alpha\ne0$. Consequently the local first mixed spaces split on $e_2,e_1$ and the marked $e_2$ coordinate, on short parameter $1/2$, has centered value zero. This remains true with the same sign identification on descent, since both marked first characters at $K'$ are trivial.

## 3. Scalar inverse systems on the first coordinate

For $F=B,W$ let $L_{F,s}^i,L_{F,s}^p$ be respectively the inverse and projected local conditions on the first character $s=\chi\sigma$ of its marked row. Thus the inverse requires zero other coordinate and the projection allows arbitrary other coordinate. Write $\bar s=\sigma$ for the dual character. The local conditions on $\bar s$ are defined in the same way from the opposite row. Inverse and opposite projected are exact duals by linear algebra. We use the analogous old and new scalar Selmers, and set
$$
  e_{F,s}^i=\dim A_{F,s}^i-\dim B_{F,\bar s}^p,
  \qquad
  e_{F,\bar s}^i=\dim B_{F,\bar s}^i-\dim A_{F,s}^p .
$$
They are unchanged by the split switches, which impose identical scalar graphs on each sign coordinate in the chosen frames. Both scalar systems have zero global invariant difference.

For $W$ there is an integer $d_0\ge0$ with
$$
            e_{W,s}^i=1-d_0,\qquad e_{W,\bar s}^i=-1-d_0 .       \tag{2}
$$
Indeed every noncyclotomic local place has diagonal first Kummer condition on the two sign coordinates. At the one such place over three this is §2 with centered contributions zero on either first sign. At the single $(-,+)$ auxiliary prime the graph gives $+1,-1$ on the first signs. At other noncyclotomic places the conditions are unramified. At a cyclotomic completion both first systems identify, and the first-coordinate inverse space is isotropic for the local scalar pairing. The coordinate is nondegenerate in the symmetric residual form on the two-space, since it is a sign line distinct from its orthogonal complement, with the two characters distinct globally and the pairing invariant. Hence the common inverse dimension is at most half the scalar local cohomology dimension, and every deficit subtracts equally from both Euler differences. These deficits sum to $d_0$. If $d_0=0$, the inverse and projected conditions agree everywhere, since inverse is contained in projected and the opposite inverse is its own scalar annihilator at the cyclotomic places. Thus in this case the two scalar inverse Selmers are actual dual systems.

For $B$ both inverse Euler differences are at most $-20$. Indeed at each zero-scalar active copy the two axis conditions are the ramified and unramified lines, so the inverse on either sign is zero, contributing $-1$ to either difference. All other cyclotomic places give nonpositive contributions by the preceding isotropy argument. The one noncyclotomic place above three contributes at most $20$ even using the entire scalar local cohomology group by the local Euler formula. The one auxiliary nonsplit prime contributes at most two, and all other terms are unramified. This proves the loose bound using the 50 preserved copies.

The active copies give two further useful constraints, exactly as in C26/mixedzero.md §3. The only inflated sign-$s$ class is $\psi$ up to scalars, and there is no inflated class on $\bar s$. The class $\psi$ belongs to $A_{W,s}^i$ by the mark projection. It cannot belong to $A_{B,s}^i$ by a zero-scalar active place. The sign-$\bar s$ angular reading of C26/oneprime.md (6) is a nonzero multiple of $y$ with nonzero unramified component at the retained good-axis place. It lies outside both the projected and inverse opposite first-coordinate systems of $W$, and outside the inverse of $B$. These are local obstructions at one zero-scalar active place. It also lies outside the opposite system of $E_1$. In all these assertions the sign-$s$ angular reading is independent of the old additive evaluations by C26/oneprime.md §4.

## 4. One common first-coordinate matrix

Use the references of C26/oneprime.md spanning evaluations of **all** old additive characters over the line field, together with its additional independent angular reading. Include the inverse and projected scalar systems above in the simultaneous matrix variation. We first choose only the unrestricted sign-$s$ matrix, which acts on $\bar s$ by transpose.

Here is a probability bound directly from (4) and (5) of oneprime.md. For any one sign with primal and dual old dimensions $A,B$, write $a_0,b_0$ for their inflated dimensions, $e=A-B$, and $m$ for the number of prescribed coordinates after deletion of the auxiliary pivots. Suppose the last angular column is independent modulo the old primal image. The ordinary rectangle in (4) has
$$
           r=m-A+a_0\quad\text{rows},\qquad
           c=m-B+b_0\quad\text{columns}.
$$
Let $\tau=1$ if the last angular row vanishes modulo the old opposite image, and zero otherwise. Then the absence of any new primal class beyond its inflated subspace is equivalent to full column rank of a uniform
$$
                        (r-1)\times(c-1+\tau)
$$
rectangle when the common sign matrix is uniform. Indeed pivot on the last column, and if possible also on the last row. If the row is zero just discard it. The remaining restriction of the free matrix is uniform by surjectivity of restriction to subspaces. Thus for a nonnegative surplus
$$
                        j=a_0-b_0-e-\tau
$$
the failure probability is at most $3^{-j}/2$, by summing $3^{-i}$ for $i\ge j+1$. For $j=0$ the success probability is at least $5/9$: the product of the factors starting at $i=2$ is at least $1-\sum_{i\ge2}3^{-i}=5/6$, and the first factor is $2/3$. Take enough coordinates so all the fixed pivots are available. The calculation also applies to the transpose when viewing the dual sign as primal. No independence between the resulting events is assumed.

Apply the bound as follows.

* On $E_1$ the inflated dimensions are $1,0$, $e=1$, and $\tau=0$ by §3. The two target dimensions follow with probability at least $5/9$.
* On $W$ use the inverse $s$-system against the projected $\bar s$-system, and the inverse $\bar s$-system against the projected $s$-system. In both directions the last row and column are independent modulo the respective old images by §3. The inflated dimension pairs are $(1,0)$ and $(0,1)$, respectively. By (2) the surplus in each is $d_0$. When it is zero these are duals of one another, so one success gives both minima, with probability at least $5/9$. Otherwise the simultaneous success probability is at least $1-2/6=2/3$.
* On $B$ use the same two directions. The last column is independent in both cases, and the last row can cost at most one in either. Each inflated dimension is at most one, so each surplus is at least eighteen. The two failure probabilities sum to at most $3^{-18}$.

The union bound $4/9+4/9+3^{-18}<1$ proves the existence of a common sign matrix achieving
$$
 E_1:(1,0),\qquad
 (A_{B,s}^{i,\mathrm{new}},B_{B,\bar s}^{i,\mathrm{new}})=(0,0),
 \qquad
 (A_{W,s}^{i,\mathrm{new}},B_{W,\bar s}^{i,\mathrm{new}})
                         =(\langle\psi\rangle,0).                 \tag{3}
$$
The first pair in (3) denotes dimensions. The other two pairs denote the indicated subspaces.

## 5. Finishing both two-coordinate matrices

The argument of C26/simultaneous.md §§2–4 now applies with (3) replacing the local containment there. We give the checks to distinguish deductions from the local and global assertions.

For $B$, inflation on the marked side leaves only the actual marked line, since the two possible coordinates $\psi,\alpha$ must cancel on the good axis at the retained active zero-scalar place. There is no inflation on the opposite side. The uniform marked residues give exactly the torsion line, since the sign-$s$ reading is independent of all old additive evaluations and the sign-$\chi$ residue is supplied by the torsion. The opposite uniform residues give just the divided pair line. Indeed the two readings are nonzero multiples of $y,b$ by C26/oneprime.md §4 and both have nonzero unramified part at the retained active place. Cancellation on the ramified axis gives a nontrivial equation. One line with both residues nonzero is supplied by the actual divided pair from the one-orbit construction. Thus the fixed totals are $(2,1)$.

For $W$, inflation on the marked side gives the actual line $\psi e_2$. On the opposite side $\alpha e_1$ is impossible at the extra $t=-\alpha$ place, where projection to $e_1$ is unramified by C26/mixedzero.md §3. The two coordinates $y,b$ are excluded from the opposite $\bar s$ and marked sign-$1$ projections at the retained zero-scalar place because both mixed coordinates are then ramified lines. Again the sign-$s$ angular reading is independent of old evaluations. The only uniform contribution is therefore the sign-$\chi$ torsion class on the opposite side. The fixed totals are $(1,1)$.

In each of the four two-coordinate systems, a class with uniform second-coordinate residues can be reduced by the fixed classes to a class with second coordinate identically zero. To see this first subtract the available uniform line, when there is one. On the marked mixed side the uniform second residue already vanishes, since its old correction would be a multiple of $b$ by the spanning evaluations, excluded at the zero-scalar place. A second coordinate with zero residues at every switch is unramified outside the old set, and the common scalar graphs force all its prescribed evaluations to vanish. Hence it is inflated. On the marked pair one subtracts a multiple of the mark to remove any remaining $\alpha$. On the opposite mixed side that coordinate must be zero already by the $t=-\alpha$ projection. There is no inflation on sign $1$. What remains is in the **inverse** first-coordinate Selmer, so is zero or the fixed marked mixed line by (3). This argument is unaffected by the auxiliary pivots in oneprime.md §3, whose cross entries connect matching signs.

Remove the fixed uniform kernels and cokernels in the two bilinear matrices. The only remaining variable matrix acts on the nonuniform second-coordinate residues, by the two transposed orientations on signs $1,\chi$. Neither kernel contains a vector with zero such residues on the respective side, by the preceding paragraph. The fixed-block elimination of C26/simultaneous.md §4 therefore gives full possible rank for either matrix separately with probability greater than half under a uniform choice of this remaining matrix. The intersection is nonempty. Since the differences in §1 are exactly the differences of the fixed totals, both matrices attain precisely those totals. This proves (1).

All constructions here take place after retaining a successful input of C10/oneorbit.md at a sufficiently large fixed precision. The assumptions of C26/mixedzero.md on the ranks and finiteness now exhaust each of (1) by actual Kummer images and kill the three-primary Tate–Shafarevich groups on both signs of the separated factors. The return by the bounded comparison maps uses precision $2r+1$ as there. The arithmetic exclusion in C19/no-active.tex and C10/noactivecheck.md now ensures the required active pole. The one-polynomial prime-value assumption remains.
