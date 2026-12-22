# A denominator secondary comparison with an extra numerator prime

Assume the denominator case of relations.md and C10/denomternary.md, with a prime $p\ne3$ dividing the numerator of the rational parameter. As throughout fiveprimary.md this requires the indicated geometry, analytic theorem, sign choices and finiteness assumptions. We keep the two signs independent. All the following requirements are simultaneous.

* The separated minima and the original two-layer lift hold as in fiveprimary.md.
* Both signs of the first principal neighbor have three-primary Tate–Shafarevich groups killed by $\lambda$.
* A marked-side two-layer Selmer class on the original lattice whose projection is globally Kummer through length two has first class admitting a length-three lift.

This extends the secondary criterion of secondlocal.md. The stronger two-layer Kummer assumption on the projection remains necessary for this argument. We do not address the denominator with numerator minus one here.

## 1. Local choices

At three take one $K''$ of degree six and arbitrarily many ordinary $F$ of degree two, all of class $q$, as in C10/denomternary.md. Choose the number of ordinary places so the total degree is prime to three and sufficiently large. Take two active zero-scalar places $v_0,v_1$ and $h\ge2$ active negative-scalar places. The number $h$ may be arbitrarily large. Use one full-degree place at every active rational prime except a chosen one, and divide the rest of the local degree there as prescribed. At $v_0$ use the nonzero good-axis reading of five.md §1. At $v_1$ and every negative-scalar place take $a$ sufficiently close to $d$ in the five-output parameter, with the required scalar. The witness class $H=[s_0]$ after subtraction of first torsion then vanishes on both axes there, since $s_0=-1$ at $a=d$ by quadratic.md.

At $p$ include $h$ completions splitting the full lines and torus with trivial scalar. Call these supplementary places. Use the split torus computation of C10/wild.md §1, valid also at these toric places. Indeed one of $X^{\pm1}$ has positive valuation by the numerator condition, with split Tate reduction after a finite extension. The $\lambda$-stable torus is a rank-one Eisenstein lattice, with first image $lH$ for $l=e_1+\kappa e_2,\ \kappa=\pm1$, and $H$ the full local scalar cohomology. Here and below use a compatible ordering at each such place. At yet further places over $p$ and at other numerator primes away from three use the nonzero unramified scalar of fiveprimary.md after splitting the signs. To arrange the remaining degree one may take the supplementary degrees divisible by six, then the unused even degree is prime to three. The desired local algebras and disjointness are imposed by the usual polynomial approximation. At other places use the prescriptions of fiveprimary.md. The new supplementary places are cyclotomic, hence change none of the full signed Euler differences.

At each supplementary place the pure spaces all equal the unramified line $L$. The first ternary space is $ZH+EL$, as in C19/ternary.md §§2–3: the full $Z$ comes from the mixed torus, hence the projected $Y$ is zero, and a common pure label on the distinguished and mixed toral components gives every $E L$ by division, with an ignorable $Z$-correction. The middle first system on the original lattice is $L$ by division on the three pure axes and dimension. The mark is locally zero there. At three we use C10/denomternary.md §6. In particular the original middle is the common exchanged pure space $B$, the inverse ternary $Z$ contains $A+B$, and the projections on $E,Y$ are contained in $B,A\cap B$, where $A$ is the distinguished first space. The inverse mixed first coordinate of signs $s,\sigma$ is the distinguished one everywhere except for possible shrinkage at the supplementary places.

## 2. The first sign matrix

Use the selected references and both private characters of five.md, and keep the prescribed $\sigma$-column $\xi$ in fiveprimary.md §2. Prescribe also a sign-$s$ character $d_*$ in the opposite original middle system. Its old readings are as follows.

* At one ordinary $F$ take a member of $B$ outside $A$, for instance $\alpha$.
* At the two zero-scalar poles use $\alpha,0$, respectively, choosing the ordering with $\psi=\alpha$.
* At two negative-scalar poles use $\alpha,0$, respectively. Use zero at the remaining ones and at all other old places.

Impose the selected graphs, zero output residues and unramifiedness outside $\Sigma$. At the two negative outputs there is no unramified cohomology on this sign, and at the three positive ones there is none at all. Thus this uses no extra output constraint. The old prescription is obtained by the Poitou argument of fiveprimary.md §2 on the opposite sign, since the only excluded dual reference is $h_\sigma$, vanishing against this data. Use nonzero main selected residue vectors for both prescribed columns. The two matrix specifications are compatible: the sole consistency equation is the pairing between the prescribed column and row. Its failure is the sum of the local pairings of their selected graph errors weighted by the other inertia, hence up to sign the sum of the old local pairings by reciprocity. The only possible old contribution is at $v_0$, where both classes are multiples of $\alpha$, so this sum is zero.

Now vary the matrix as a map from the main selected residue space modulo the $d_*$ vector to the orthogonal complement of the $\xi$ vector. The invisible $s$ candidates are combinations of $\psi,d_*,V$, by subtracting the prescribed column at the selected equations and using the references. The unramified component at $v_0$ excludes $V$ in the distinguished, middle and pair inverse problems. The distinguished condition at the ordinary place excludes $d_*$; the middle includes both remaining classes. In the pair inverse both zero-scalar places require zero, excluding both coefficients. The invisible $\sigma$ candidates are combinations of $\xi,h_\sigma$, excluded at the two negative outputs exactly as in fiveprimary.md §2.

The distinguished, opposite middle on $s$, and inverse pair on $s$ have Euler differences $1,2,0$, respectively. Indeed the pair $s$-space at $K''$ is the negative part of the cube space with centered index zero by C10/euler.md §2, and the two negative outputs contribute two. The two zero-scalar places each cost one for the inverse pair. These are exactly three square successes, available by relations.md §§1–2 with the indicated domain and range. Its auxiliary blocks are chosen to factor through the indicated quotient and land in the indicated range, so preserve both prescriptions. By inverse containment the mixed first-coordinate minima follow from the distinguished one, including the marked $\psi$ on the mixed axis. The relaxed pair inverse $\sigma$ condition with unramified outputs is the line of $h_\sigma$ by the zero inverse pair difference and fiveprimary.md §3. In particular the two middle systems are now
$$
          \operatorname{Sel}_{M,\sigma}=0,\qquad
          \operatorname{Sel}_{M,s}=\langle\psi,d_*\rangle.       \tag{1}
$$

## 3. The second sign matrix

Take $h$ independent prescribed $\chi$ columns $\tau_i$ as in projected.md. Give each a nonzero unramified reading at its own negative-scalar active place and at its own supplementary place, and zero at every other old place. Use selected graphs, unramifiedness off $\Sigma$, and zero at all outputs. As in that note, impose also a scalar system $D_\chi$, with the ordinary exchanged $\chi$ condition where the axes agree, the ramified line of $\alpha$ at $v_0$, and full conditions at all other active places. In particular it uses $B$ at three and the unramified line at the supplementary places. Its Euler difference is $h+2$. Indeed its centered contribution at $K''$ is zero, its global invariant term is minus one, and the two negative outputs and $h+1$ full active places supply the rest.

Exactly as in projected.md, use the three selected square successes $B^0,W^0,D^0$. The pair excludes the prescribed columns by their negative-scalar unramified readings. For the mixed row, the inflated remainder is excluded at a negative-scalar place and the accompanying $\sigma$ is distinguished everywhere, hence zero. At the supplementary places the mixed condition $lH$ then excludes the coefficients of all prescribed columns. For $D^0$ the invisible kernel is the span of the $\tau_i,\alpha$ and the invisible cokernel the line of $h_0$, giving a square as claimed. The same output rows as before give
$$
                    D_\chi=\langle m,\alpha,\tau_1,\ldots,\tau_h\rangle .
                                                                    \tag{2}
$$
Here $m=t+\alpha$ has the usual scalar graphs, is zero at the negative-scalar places and belongs to $B$ at three by torsion. Thus every class in this system is ramified-line at $v_1$ too, and has one common $\alpha$-coefficient at all the negative-scalar places.

The proof of the original primary lift is unchanged by these prescriptions: it uses the zero middle on $\sigma$ in (1), and the same output equations. The projected upper line and ordinary separated minima are unchanged. The auxiliary conditions on $d_*$ and the $\tau_i$ use only fixed first data.

## 4. The ternary block

Apply C10/denomternary.md §7 with the following changes. The supplementary toric places allow extra $Z$-coordinates modulo $L$. At these places two $Z$-only classes pair to zero in the primary comparison because every first $Z$ reading can be lifted by the mixed torus under the inclusion of the separated lattice, whose second $Y$-digit is zero. Thus the unrestricted $Z$ tests of that proof still remove the excess above three. The requisite simultaneous excesses are available by the zero opposite distinguished system. The remaining possible $Z$-excesses are at the supplementary places.

Use the tests $E\tau_i+Z\rho_i$ of C19/ternary.md §3. They exist by exactly that proof: at a supplementary place use the common unramified label on the pure and toral axes, at a negative-scalar place use the unramified mixed direction, and elsewhere use zero or the common scalar graphs. The unspecified $Z$ readings can be filled because the opposite distinguished system is zero. In the primary pairing with a remaining $Z$-only discrepancy, the only contributions are at the supplementary places, where the calculation in C19/ternary.md §4 is the perfect pairing between $H/L$ and $L$, multiplied by a fixed nonzero scalar. Our individual readings separate these excesses. This proves the claimed primary return to the entire first principal neighbor by the same exact comparison and duality as in that note.

## 5. Reducing opposite radical classes to lower ones

Every opposite class has zero upper by the separated pair minimum. By (1), after removing the coboundary of the invariant upper vector, its middle is a multiple of $d_*$. This multiple vanishes for a primary radical class.

To see this, enlarge the opposite product system only at the negative-scalar poles by the unramified directions on $w_3$ of C10/twosign.md §4. Its realizable vectors of additional readings are exactly the annihilator of the one constant ramified vector under the nonzero local invariant weights. Indeed apply the change-of-local-conditions sequence with dual equal to the marked product. The mark has zero third reading there, $H$ has zero by §1, and the torsion gives a common nonzero multiple of $\alpha$. These are all dual tests by the pair minimum. In the primary pairing of this enlarged system with any opposite class of zero upper, only the middle at the negative-scalar poles contributes, and the coefficient at each is a common nonzero scalar times the invariant weight times the additional unramified reading. This is precisely C10/twosign.md §4, with $m_3(c)=-1$ and $\alpha(c)=1$ under the consistent ordering. Since the $d_*$ ramified coefficients are nonconstant there, some such test detects the middle. The resulting opposite radical classes therefore have lower representatives.

The argument of secondlocal.md §3.2 at the active places now applies without change. In particular every opposite radical class has a lower representative $b$ with a two-layer Selmer lift $B_2$ literally killed by the map to the first principal neighbor. At every place it thus has local preimage coefficients as in (5) there.

## 6. A global reciprocity identity for the secondary test

As in secondlocal.md reduce to a literal kernel cocycle $X_2$ and normalize its leading good reading at $v_0$ to zero by the witness. Use the local preimage coefficients there, with the notation
$$
              n=(r_2,r_3,z,e,y),\qquad
              S=r_2+r_3,\quad D=r_2-r_3 .
$$
Use primes on these letters for the opposite preimage of $B_2$. Thus by (5)–(6) of secondlocal.md the following are **global**:
$$
      -S-y=Z_*,\qquad D-e=X_*,\qquad z'=Y_b .
$$
At three $X_*$ is in $B$ by the first ternary description in §1. At both supplementary and ordinary numerator places it is unramified. At the active places and new graphs use the same verification as in secondlocal.md §3.1, imposing the unramified vanishing only at $v_0$ for now. Thus $X_*\in D_\chi$. By (2) its unramified reading also vanishes at $v_1$; there this means $r_3=0$ since $r_2,e$ are ramified-line. Subtract a multiple of the embedded marked pair Kummer, whose $X_*$ is a nonzero multiple of $\alpha$, so that all negative-scalar ramified readings of $X_*$ are zero. This preserves all the preceding zero-scalar normalizations and the literal kernel hypothesis.

In the next identity products of scalar readings mean local invariant cups, with the forms in the common ordered conventions. The opposite leading sum and difference are $S'+z'+y'$ and $D'-e'$, respectively. Hence the sum (1) of secondlocal.md, multiplied by a fixed nonzero scalar, equals
$$
 \begin{aligned}
   \sum_v \big[S(S'+z'+y')+D(D'-e')\big]
     &=\sum_v (S z'+S y'-D e')\\
     &=\sum_v (-y z'+S y'-D e').                           \tag{3}
 \end{aligned}
$$
The first equality uses local pair Kummer orthogonality $SS'+DD'=0$. The second is global reciprocity of $(-S-y)\cup z'$, not a local replacement. In particular the sum never requires $Z_*$ to be in the distinguished first system.

At three the first two coordinate products involving the pure readings vanish as follows. For $S y'$ and $D e'$ use the mutual orthogonality of the two pure $B$ spaces and $y',e'$ in the appropriate one. For the remaining product note first that $E B$ is available in the ternary first space: lift a pure $e_1 B$ reading in the separated lattice, apply its inclusion into the ternary block and divide by $\lambda$. At $F$ any extra $Z$ can be removed since the inverse is full. At $K''$ the second $e_2$ reading for the first pure $e_1 B$ lift can be taken zero by the split second comparison of C10/denomternary.md §4. The remaining $Z,Y$ block is orthogonal to $E$. At $F$ its $Y$-projection vanishes. At $K''$ the opposite $Y$-projection vanishes by §7 below, hence $z'$ lies in the opposite inverse $Z$ condition, which annihilates $y$. In particular $y z'=0$ as required.

At a supplementary toric place $y=y'=0$ and $D,e'$ are unramified. At all ordinary good, selected or output places all terms vanish by the common unramified or graph conditions on restriction to the sign field. At a zero-scalar active place $r_3=0$, and the other relevant readings are ramified-line, so again the terms vanish. At each negative-scalar active place the unramified direction on the ternary block is $(Z,E,Y)=(1,1,0)$, and the ramified directions satisfy $e(c)=-y(c)$. Indeed by notes/h3-branch-neighbor.md §1 the inertia digit on this block is
$$
        \begin{pmatrix}1&-1&-1\\0&0&-1\\0&0&1\end{pmatrix}.
$$
The displayed unramified direction is its kernel, lifted by the integral invariant inertia line as in C10/twosign.md §4. The ramified directions are its image by the first torsion Kummers. Together these give the full first space by dimension. Thus $z'(F)=e'(F)$ and $y,y',S,D$ are ramified-line readings. The remaining sum on the last line of (3) is proportional to
$$
               -(y(c)+D(c))e'(F)=-X_*(c)e'(F)=0 .
$$
This proves vanishing against all opposite radical classes, hence the secondary criterion.

## 7. The opposite ternary projection at the degree-six place

Here we verify that the opposite $Y$-projection is zero over $K''$. Use C10/denomternary.md §§4–6, with $M_0=\mathbf Q_3(i,\pi,\zeta)$, $i^2=-1$, $\pi^3=3/2$, and integral valuation $v(3)=6$. The involution fixing $K''$ negates $i$ and $\lambda$ simultaneously. Let $\iota$ negate just $i$ and fix $\pi,\zeta$. The first space $A$ on the distinguished $E_*:y(y+1)=x^3$ has dimension seven and its positive eigenspace under the simultaneous involution has dimension four, corresponding to the opposite sign $\sigma$. It is enough to show the alternating form of $\Delta=2D_p$ is nondegenerate there by the projection formula in C10/denomternary.md §5. Here $D_p$ is the pure second digit on $A$ modulo $A$, given by the tangent at $(-1,\zeta)$ together with the first tangent $y$. The simultaneous involution reverses both $D_p$ and the Hilbert symbol, and $\iota$ preserves both. Thus the two involutions preserve this alternating form, so their distinct joint eigenspaces are orthogonal.

Put $x_0=-1-\pi$, and take a square root $U_0$ of
$$
            4x_0^3+1=-9-12\pi-12\pi^2
$$
in $\mathbf Q_3(\pi)$. It exists by Hensel since division by $\pi^4$ gives residue $-8=1\bmod3$. This point has $v(U_0)=4$, $y_0=(U_0-1)/2$. Its first tangent class has grade four: the constant $[-1/2]$ has depth eight by C10/euler.md §2. The second tangent
$$
         f_R=(-\lambda/2)\big(1-2(x+1)-(2y+1)/\lambda\big)
$$
has grade one since $v(U_0/\lambda)=1$, the other nonconstant term has valuation two, and the constant class lies in the span of $[2]$ of depth eight. This is outside $A$, as all its classes have depth at least four. The first class is fixed by both involutions. Thus the restricted alternating form is nonzero on the $\iota$-positive piece.

For the $\iota$-negative piece take $x=x_0+i\lambda$, $x'=x_0-i\lambda$. Write $U^2=4x^3+1$, $(U')^2=4(x')^3+1$, taking the square roots agreeing to leading order with $U_0$. The perturbations have valuation at least nine versus valuation eight of the original square, so these roots exist and are fixed by the simultaneous involution and exchanged by $\iota$. Moreover
$$
          U^2-(U')^2=8i\lambda(3x_0^2+(i\lambda)^2)
                       =24 i\lambda(x_0^2+1)
$$
has valuation nine. It follows that $v(U-U')=5$. The ratio of the first tangent readings on these two points has grade five, giving a class fixed by the simultaneous involution and negated by $\iota$. The ratio of the second tangent readings has grade two, since $(U-U')/\lambda$ has valuation two whereas $x-x'$ has valuation three. This again lies outside $A$. All the asserted low grades are prime to three and below the critical depth nine, so they are detected in the cube quotient. The alternating form is therefore nonzero on this second piece too. Each piece has dimension at least two, and their sum has dimension four. Both restrictions are nondegenerate, as required.
