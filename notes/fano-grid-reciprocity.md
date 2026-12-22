# Killing the second neighbor by simultaneous primary variation

Proof draft, 21 December 2026. This supplies the extra hypothesis (2) of fano-grid-third in two cases. It uses the same geometric and arithmetic inputs, together with the auxiliary-place machinery of fano-middle-interpolation, fano-middle-brauer and fano-pointed-middle. No claim of universal occurrence of the hypotheses.

## 1. Criterion and notation

Retain the full rotation group, independent sign, and full middle algebra, with $B=\theta=0$ in the first neighbor, and use coordinates where the second $v$-to-$E$ digit vanishes. Write $R_g$ for the semilinear matrix on that lattice. Thus $R_{E,v}\equiv0\bmod\lambda^3$, $R_{u,v}\equiv0\bmod\lambda^3$. Let
$$
 H=\lambda u,\quad Z=\lambda^{-1}v,\qquad
 M''=J''[\lambda]=\langle H,Z\rangle\oplus E,
$$
using the second neighbor of fano-grid-third. This is all trivial as a residual module. In its first digit $f''$ the blocks on $E$ and $\langle H,Z\rangle$ are
$$
               A,\qquad c\,1+\theta_2 H Z^* ,
$$
where $Z^*$ extracts the coefficient of $Z$ and $\theta_2(g)=R_{u,v}/\lambda^3\bmod\lambda$ on $G_K$. The two mixed blocks vanish. In its second digit, the two columns from $H,Z$ into $E$ are
$$
                      -a,\qquad k=R_{E,v}/\lambda^3\bmod\lambda .
$$
These follow by rescaling the basis, using orthogonality for the reverse columns. The first-digit coefficients are negative-sign characters, and the two mixed second-digit columns are ordinary characters, independent of the scalar twist. For the latter assertion multiply the semilinear matrices: the first digits have zero mixed blocks, and $\lambda^2=-3$ is fixed. One may use the lifts compatible with the negative involution as in fano-pointed-middle §2.

**Claim.** If
$$
         \theta_2\ne0\quad\hbox{or}\quad k|_{G_L}\ne0,                 \tag{1}
$$
one can secure both (1) and (2) of fano-grid-third, simultaneously with the nonsingular ordinary negative pairing and the vanishing of the marked relative primary row on the first neighbor. This is compatible with the pointed preparation of fano-pointed-middle, in the cases where that preparation applies.

Use the following notation for *gauge complements* of first Selmers, after all the inert cuts:
$$
 C=\Sigma_{J',-}^{0},\qquad D=\Sigma_{J'',-}^{0}.
$$
Both carry their ordinary alternating primary forms. All five negative coordinates on $M''$ have sign $\chi$, so the ordinary torsion Kummers have arbitrary gauge residues, with one such class for each vector. Write
$$
             F=\ker[D\to H^1(k,E\chi)],\qquad
             Y=\ker[D\to H^1(k,\langle H,Z\rangle\chi)] .
$$
Thus $F$ consists of pairs $(r,s)$ of scalar characters in $H^1(k,\mu_3)$. We will obtain a form on $C$ that is nonsingular and one on $D$ whose radical is exactly $\langle dH\rangle$. Here $x=(Na,d u)$ is the marked positive class on $J'$ with gauge value zero as in fano-middle-brauer. In particular $d$ is nonzero by its readings on the nonzero $N_i$ axes.

In fact $d H\in D$ is forced into the radical as soon as the ordinary marked row is zero. The isogeny $\lambda:J'\to J''^\chi$ is integral on these lattices, since the first lattice maps into the second after multiplication by $\lambda$. On the first kernel it sends the $u$ coordinate to $H$, killing $v$ and $E$. Its adjoint is the reverse map times sign, so it takes first-kernel tests back to first-kernel tests. Functoriality of local Kummer images and adjunction of the ordinary pairings prove the assertion.

## 2. Inert preparation and parity

Use the inert cuts of fano-pointed-middle §§1,5. Thus the positive $E$ projections even for the relaxed tests are rotation inflations, the negative $E$ projections are injective on the relaxed negative system, and the original scalar test is retained. The same identity and axial primes kill the entire positive first Selmer of $J''$ by fano-grid-third §1. Keep the zero-mark gauge site, and all axes.

After these cuts we can impose
$$
                    \dim C \ \text{even},\qquad \dim D\ \text{odd}.
$$
At each further inert site the $J''$ negative local condition goes from zero to the whole five-space of tame residues and the positive Selmer remains zero. Thus $\dim D$ rises by five by duality. On $J'$ the local positive dimension goes from three to two, so the global positive minus negative dimension decreases by one. At a trivial-line inert site of trivial old ray class, the positive dimension rises by two. Indeed its old $E$ projections vanish on the new Frobenius and both independent new residues are supplied by the ray character of the site, in $u$ and $v$. Conversely the surviving $E$ projections are still diagonal, and subtracting off the new residues returns an old class. Thus the negative dimension rises by three. Such a site, with two-power Frobenius on the required old data and $d$ increment zero, is enough for the first parity.

For the second parity use three inert sites with the same axial line action and equal Frobenius in an elementary ray field, the common ray class being zero if available. At a nonzero axis the new local graph reads $E(\mathrm{Fr})=-r a$ for residue $r$ on $u$. Thus the $u$ residues of any positive class are determined by its inflated diagonal $E$ projection. The positive dimension rises by at most three: record the three new $v$ residues and, for fixed diagonal, the $u$ residues are constant and determined by the diagonal. More care with the upper bound and the lower bound is given below.

Indeed choose the twist character of that triple (unit valuation at each of its sites, locally zero at the protected old set) in the $u$ coordinate times the required common residue. This gives a continuation of every old positive class, and can be subtracted from any new one. For $v$, prepare in advance the scalar system whose condition at every fresh inert support prime following the initial data is unrestricted, ordinary unramified off all supports and zero on the initially protected set. Its dual, with trivial coefficients, can be killed by the same inert identity and axial inverse pairs: the dual condition becomes zero at all such sites, and the usual inflation test is exhaustive. The sign negative unramified condition at these inert places had already been zero. Thus by Poitou–Tate one can assign any three new $v$ residues, with old conditions as in this scalar system, allowing changes at the previous unprotected inert sites. These are all permissible changes for pure $v$, since the $v$-to-$E$ digit is zero. Subtracting off all new residues now gives an old positive class. Hence the positive dimension rises by exactly three, and the negative by six, as claimed. The prescribed $d$ increment on this triple uses the common $-N_i$, and the triple has zero total in all additive rays and fixed character corrections. A change of the inert gauge by earlier inert classes of this construction does not affect dimensions modulo torsion.

For the large family below one can impose the parities last. All the dimensions used there have errors bounded independently of family size, so the bounded extra switches are harmless.

## 3. The fixed pairing with the middle

At additional negative-sign inert primes, always with identity or axial line action, the negative condition on $J''$ is full. Let $m$ be their number, taken to infinity with the initial set fixed. At the end of inert preparation
$$
 \dim D=5m+O(1),\quad\dim F=2m+O(1),\quad\dim Y=3m+O(1).
$$

These bounds follow just from ray characters. For each sign-negative scalar coordinate the attainable residues, requiring zero at the initial set, have bounded codimension given by the dimension of the fixed elementary ray group. Conversely all coordinates are unramified off this union of places, so the ambiguity after specifying the new residues is bounded.

For $f=(r,s)\in F$ and $y\in Y$, the pairing restricted to these two inputs is the sum of local terms computed by the second digits. For clarity, the argument of fano-fixed-block §1 applies to the whole plane in place of an isotropic line, since the second argument is in its orthogonal complement. A global cochain lift of $(r,s)$ confined to the plane has differential confined to the plane in the kernel layer because the first digit preserves it. Its cup against $Y$ is zero. At a fresh inert place, with normalized unit valuation, the local contribution therefore is a fixed nonzero unit times
$$
 \beta\left(-r(I)a(\mathrm{Fr})+s(I)k(\mathrm{Fr}),y(I)\right).         \tag{2}
$$
Indeed dividing the local residual torsion representative twice, the $E$ component of the Frobenius discrepancy of the lift is given by these columns of the second digit. Any first-digit effects are in the plane only. The unit is the same at all such places when using normalized tame characters and the same normalization for the cubic twist. At old places we only use bilinearity and vanishing when $y$ has zero class there.

There is a useful persistence statement for (2). All initial old scalar localizations can be retained in the ordinary invertible zero-output observations of fano-interpolation §13, with the same shifts in the old classes on $J''$ as in the ordinary scheme. We need the active split sites for these observations to have $a=k=0$. This is possible: the middle and nilpotent generators, all negative readings and scalar inertia have negative character on restriction over the sign field. On the elementary additive quotient we may take their types on the negative eigenspace, killing all fixed positive characters including $a,k$. 

Such split sites contribute zero on $F\times Y$. The local torsion calculation used for (2) has zero mixed discrepancy on the entire decomposition group through the second digit, by triviality on inertia and the displayed zero Frobenius readings. This applies to every local $F$ class: the scalar inertia is a unit at each actual support, and the local points modulo $\lambda$ are represented by the full residual torsion there. The systems on $F$ and $Y$ are continued separately because the coefficient actions and all first digits at those sites are block diagonal. All previous localizations persist, so the following rank estimates need only be proved before observations. The same conclusion holds at terminal split commutator sites: second mixed columns on $M''$ are ordinary characters, so vanish on the commutators and the scalar gauge. Equivalently one may use the ordinary first-layer commutator formula there.

For the $H$-only subspace of $F$, the rank against $Y$ grows without bound. Use as many repeated inert axial pairs as necessary, with opposite Frobenius in the old data, and restrict to inputs zero at the initial set and supported on these pairs. Formula (2) has rank equal to the number of such primes before the bounded ray constraints. More generally if $k|_{G_L}\ne0$, do this also for all the other lines $\langle bH+c_0 Z\rangle$ of the plane. For $c_0\ne0$ use repeated pairs with $a=0$ and $k\ne0$. These exist by independence: the joint group of the additive positive characters is a 3-group disjoint from the sign, and $k|_{G_L}\ne0$ gives the required nonzero reading. For any line $\ell$ of the plane put $F_\ell=D\cap H^1(k,\chi\ell)$. It follows that
$$
 \dim F_\ell=m+O(1),\qquad
 \operatorname{rank} C_D(F_\ell,Y)\longrightarrow\infty              \tag{3}
$$
for $\ell=H$ in every case and for all lines if $k|_{G_L}\ne0$.

When $k|_{G_L}\ne0$ we further ensure
$$
                dZ\in D\quad\Longrightarrow\quad C_D(dZ,Y)\ne0.      \tag{4}
$$
Take nine inert line-identity primes with the same Frobenius in the elementary old ray and positive character fields, including $k$, requiring its reading $k_0\ne0$. Give the scalar unit valuation at each, and take three triples with respective prescribed $d$-values $(0,1,-1)$ on each triple, using one of each value each time. Such marked choices are exactly the three available line levels at identity Frobenius, as in fano-middle-brauer §6. They have zero total effect on either ray condition and all constant character sums there and in the pointed construction, by the three copies. The $\chi$-Kummer character with residues $1,-1$ on the first two sites and zero elsewhere modulo the old unramified conditions exists by the equal ray classes. Multiply it by an $E$ vector pairing nontrivially with $k_0$. This gives a member of $Y$ with zero old values and no other residues, witnessing (4) by (2). If $dZ$ only becomes a class after the zero-output preparation, apply (2) directly with the continued witness: its old values are still zero there and all split contributions vanish. Recall that the old set in this rank argument is fixed independently of the number of inert pairs.

## 4. Joint controls on $C,D$ and the marked row

Use the middle observations and the terminal commutators over $K$ of fano-middle-interpolation §§3,7 and fano-pointed-middle §5. Here is the relevant algebra. On the two negative middle pieces the action over $G_L$ and the sign character agree, so the literal middle blocks act identically on them. They are still available, separately from both scalar planes and the positive middle, by the dimension-three full matrix hypothesis and the two sign projectors. In fact on the semisimplification the middle is distinguished from all the scalar factors, and any remaining strictly triangular part on the second plane is killed by squaring a lift of the middle identity. This gives the pure projector.

If $\theta_2\ne0$ on $G_K$, it is nonzero on $G_L$ by the opposite signs of $\theta_2$ and the rotations. After projection off the middle, applying a first digit and subtracting its scalar part therefore yields a literal $Z\to H$ block, killed on the scalar plane of the first neighbor. The same sign projector singles out this block on $D$. Its adjoint is again of this shape. The zero-output observation construction is triangular and invertible on every auxiliary module, including the original scalar, the entire second neighbor, and both the ordinary and the partially relaxed systems specified in fano-pointed-middle §5.

At the terminal commutator operation, on the old gauge complements the following variations are available.

1. Kill the relative positive marked row on $J'$ as in fano-pointed-middle §1. This uses the Brauer vanishing for the immovable tests, followed by ordinary commutators for the others. Consequently $dH$ kills all of $D$ by adjunction. Any later commutator preserving the marked positive row preserves this property.
2. Vary the scalar-plane part on $D$ by arbitrary forms
$$
           \omega(r,s')-\omega(r',s),                              \tag{5}
$$
where $\omega$ is an alternating form on the span of all the sign-negative scalar characters at issue modulo $\langle d\rangle$. If $\theta_2\ne0$ also vary by arbitrary alternating $\omega_Z(s,s')$ **without** taking that quotient.
3. Vary the part on the two negative middle projections by one common arbitrary alternating form on their joint span. In particular the marginal variations on each projection are unrestricted.

To verify 2 for (5), use the sign-negative projected readings of actual group elements in $G_K$, applied to the hyperbolic plane. Their evaluations span the entire dual of the indicated character space. They may be taken to kill $d$, and rotation characters of positive sign then vanish as well. The ordinary commutator formula gives the elementary wedges in (5). The changes this causes in the middle pairings can be left until step 3. There is no positive marked-row effect since the readings kill $x$.

For the extra variation in 2, apply one recorded $Z\to H$ reading and one ordinary negative-sign reading. Since a recorded element kills the positive marked class, has zero rotation, and kills the $v$ component of the whole relative positive system, there is again no effect on its marked row, even for an ordinary reading nonzero on $d$. To obtain the stated vanishing on the relative $v$ component, implement the recorded observations also on the scalar system unrestricted at all earlier places and ordinary at these split places, exactly as in fano-pointed-middle §5. These scalar readings are indeed zero because the recorded block acts by zero on the scalar module. The $s$ coordinate of $D$ is an ordinary scalar on the sign field and no inflation with negative sign exists, so the gauge-normalized readings on $G_L$ suffice. The resulting alternating changes are the wedges on $s$ exactly. Any change in the middle is again harmless.

For 3 use two recorded middle elements. The $E$ projections of the two negative gauge complements may overlap, which is why only their joint form is prescribed, but arbitrary readings on the span of these projections are available. In the interpolation the adjusted inputs are the actual ones on the gauge complements, and all these character readings over $G_L$ are faithful by the negative sign. Joint observations are legitimate by evaluating the same triangular word system on both underlying scalar and vector systems; its old operator is zero, and the recorded coordinates are the stated combinations of the old readings. In particular the equalities of readings on the joint span refer to the old gauge complements before continuation. This is sufficient: the projections onto old middle classes commute with the triangular preparation, and no new middle class arises with zero old projection. The elements again have zero effect on the relative marked row and no scalar-plane effect on $D$.

In using the relative changes in fano-pointed-middle §6 Case B, choose the two rotation elements on the positive-character part. Then the additional compensating commutators are zero on **both** middle and scalar projections of $D$, whose characters all have negative sign. If the negative form on $C$ needs resetting after such an operation one may choose the coefficient of the relative change first, as the branch calculation there is independent of all subsequent changes preserving the local targets.

## 5. The rank argument

We first show that the choices in 2 can ensure
$$
                 F\cap\operatorname{rad} C_D=\langle dH\rangle .
$$
Choose the allowed alternating forms uniformly and independently, and consider any fixed $f=(r,s)\in F$ outside this line. Only candidates in the left kernel of the pairing with $Y$ need be considered. The change of its row on $F$ is the linear functional
$$
  (r',s')\longmapsto
        \omega(\bar r,\bar s')+\omega(\bar s,\bar r')
                                 +\omega_Z(s,s'),                   \tag{6}
$$
bars denoting reduction modulo $d$, and $\omega_Z$ unavailable unless $\theta_2\ne0$.

For the counting use the original pre-observation scalar space $W$ of characters unramified off the fixed initial set and the $m$ new inert primes, normalized to zero on the gauge. Its dimension is $m+O(1)$, and $F$ is of bounded codimension in $W^2$. Formula (6) uses this space before observations: actual evaluation on the continued characters by elements of $G_K$ realizes at least all linear functionals on the old coordinates, by the faithful continuation of their scalar projections.  For detail, the old projection in the auxiliary linear system subtracts the actual newly introduced global source characters, with coefficients given by the new residues. This is a common linear operation on characters of the same sign in all coordinates, independently of the first-digit matrices determining those residues. Thus every relation among the continued $r,s,d$ implies the corresponding relation on their old projections. This argument applies to ordinary readings in (5); the recorded $Z\to H$ elements already read old coordinates.

If $\theta_2\ne0$ and $\bar s\ne0$, the rank of (6) as a function of the varying parameters is at least $2m-O(1)$. On $r'$ the first alternating form supplies every functional annihilating $\langle d,s\rangle$, and independently the last supplies all functionals annihilating $s$ on $s'$. Restricting to $F$ costs bounded codimension. By (3) on $H$ alone, candidates in this case number at most $3^{2m-r_H+O(1)}$ where $r_H\to\infty$ is that rank. The expected number surviving is thus negligible. When $s\in\langle d\rangle$ the number of candidates is at most $3^{m-r_H+O(1)}$, by slicing by $s$ and using the same fixed rank on $H$. Unless $s=0,\bar r=0$, (6) has rank at least $m-O(1)$ on the $s'$ coordinate, either by the first or by the last varying form. The exceptional case is exactly the prescribed line.

If $\theta_2=0$ and $k|_{G_L}\ne0$, take first $\bar r,\bar s$ independent. An alternating form on $W/\langle d\rangle$ has arbitrary values on pairs with the two given vectors except for their diagonal and mutual skew constraints. The rank in (6) is at least $2m-O(1)$, so the same estimate works. For rank one of $(\bar r,\bar s)$, take the line $\ell$ such that this pair has values in $\ell$. 
There are only boundedly many translates of $F_\ell$ here, as can be seen by evaluating the two coordinates modulo that line. By (3) at most $3^{m-r_\ell+O(1)}$ candidates survive and the rank in (6) is at least $m-O(1)$. For rank zero the only candidates outside the prescribed line would imply $d Z\in D$ and $C_D(dZ,Y)=0$, contrary to (4). This finishes the desired intersection claim by the union bound.

It remains to use the middle projection. On $D/\langle dH\rangle$ the restriction of the current form to $F/\langle dH\rangle$ versus the full space has zero left kernel. Split off its internal nondegenerate part and choose partners in the full space for the remaining isotropic radical. This splits off a nondegenerate block regardless of the values on the partners themselves, and leaves a space of even dimension injecting into the middle coordinates. More explicitly choose as the residual representatives a complement modulo $F$ in its annihilator, after the internal nondegenerate block is removed. Their entries against the isotropic radical are zero. The cross terms with the partners can be eliminated by adding multiples of that radical, without changing their mutual pairing. Thus a uniform change on the middle projection produces a uniform alternating form on this residual space. Its chance of nonsingularity is at least
$$
      \prod_{j\ge1}(1-3^{1-2j})\ \ge\ 1-\sum_{j\ge1}3^{1-2j}
                         =5/8 .
$$
On $C$ the projection to the middle is injective and dimension even, so its marginal chance is likewise at least $5/8$. No independence is needed: some choice therefore satisfies both requirements. This proves the claim by the even-rank argument of fano-grid-third §1. In its later higher-pairing selection include also the entire negative gauge complement of $J''$ and its ordinary primitives among the prescribed old data, as in §4 of that note.

**Scope.** This includes arbitrary $k$ when the third digit $\theta_2$ is nonzero, and arbitrary $\theta_2$ when $k$ does not factor through the rotations. The third digit $k=C_0 a$ with $\theta_2=0$ requires further work. A nonscalar $C_0$ gives every growth estimate in (3), but (4) is then not ensured. In the scalar case one of the lines can also have bounded fixed rank. The proof does not turn the one-isogeny vanishing into the full exponent assertion without the extra pairing control.

## 6. A further case from the two diagonal digits

Assume $\theta_2=0$, let $k=C_0 a$, and put
$$
          \delta(g)=(R_{u,u}-R_{v,v})/\lambda^2\bmod\lambda
                    \quad(g\in G_K).
$$
The opposite sign for $\delta$ would be equivalent. This is an ordinary character on the base field: on $M''$ the first digit is scalar on the plane, so the diagonal difference in the second digit is additive and has positive sign. Scalar twisting has no effect. There is a further sufficient condition:
$$
                         \delta|_{G_L}\ne0,\qquad C_0\ne0 .             \tag{7}
$$
The conclusion of §1 still holds. Here the exceptional higher test must be addressed separately as in fano-grid-third §6.

To see this, use the identity-line arrangement of (4) with $\delta$ nonzero there in place of $k$. Compare the two pairings
$$
           C_D(dZ,e H)-C_D(dH,e Z) ,
$$
where $e$ is the difference of the two equal-ray primes there. All four entries are understood as classes of $D$; the two entries with $e$ exist, and (as in (4)) it is enough to argue conditionally on $dZ$ belonging to $D$. Since both first-digit columns on the plane are now scalar, the two global lift differentials paired against the other input give **identical** three-cochains. Indeed lift $d$ by one common two-layer scalar cochain on each column. The first-digit action on these columns is identical, and the residual cross pairing is symmetric. Therefore their primitives can be chosen identical. At good inert auxiliary primes compute the local corrections with the ordinary three-Kummer lifts from scalar inertia as in (2). Their difference is a fixed nonzero unit times
$$
                     \delta(\mathrm{Fr})\,d(I)e(I).                    \tag{8}
$$

At all other initially protected sites $e$ vanishes. At the later split observation sites choose $\delta=0$ by the same positive-character prescription. The two $e$ entries continue with the same scalar character, and the local contributions in the difference vanish there: the two diagonal lifts have identical diagonal action through order two, and off-diagonal terms annihilate the opposite input. Thus (8) gives a nonzero total, proving (4) since $dH$ is in the radical.

If $C_0$ is nonscalar, (3) is available for every line already. Indeed for the line $\langle b H+c_0 Z\rangle$ use any one of the three axes with $(-b\,1+c_0 C_0)e_i\ne0$. The argument of §5 is unchanged. If $C_0=t\,1$ with $t\ne0$, precisely one line
$$
                    W=\langle t H+ Z\rangle
$$
is missed by (3). Its perpendicular inside the plane is $W'=\langle-tH+Z\rangle$. The rank of
$$
                           C_D(F_W,F_{W'})
$$
grows without bound. In fact repeat pairs with $a=0,\ \delta\ne0$ as above. Use (2) with the two orthogonal lines now replacing plane and middle. Since the first digit is scalar on the plane, the global differential pairs to zero. The same local computation gives a nonzero multiple of $t\,\delta(\mathrm{Fr})$ times the two inertia coordinates. To check this directly, the two second-digit off-diagonal entries from $H$ to $Z$ and $Z$ to $H$ vanish by isotropy of the two lifted lines: the mixed first digits are zero so the norm of a column to order two contains just twice its off-diagonal second coefficient times the hyperbolic unit. The diagonal difference is $\delta$. Thus the rank assertion follows by the bounded-codimension ray argument. All subsequent split controls preserve this fixed rank, since their $\delta$ values are zero. 

For rank-one candidates of type $W$ modulo $d$, count against $F_{W'}$ instead of $Y$. Formula (5) vanishes on each such candidate against $F_{W'}$, by orthogonality and the quotient by $d$. On each translate of $F_W$ the number killing $F_{W'}$ is therefore at most $3^{m-r+O(1)}$ for $r$ tending to infinity, exactly as required in §5. The full-rank count used only (3) on $H$, available independently. This proves the additional criterion (7). The same extra inert sites may be repeated in packets of three to retain zero errors in all previously needed ray and character sums. Their purpose here is to obtain a fixed nonzero pairing, for which the auxiliary witness $e$ uses only two sites.
