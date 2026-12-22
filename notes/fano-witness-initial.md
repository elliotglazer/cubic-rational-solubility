# Initial joint affine system for the marked witnesses

Calculations of 22 December 2026. Read with fano-witness and fano-universal-jet §§7–10. This treats the initial two-layer conditions, still leaving the higher simultaneous tower and the existence of the starting affine comparison for deep residual testers. I use inhomogeneous products in formulas such as $f_g g x_h$ and homogeneous indices for transported slots.

## 1. Data and tests

Use the first scalar twist **after** all the witness packets of fano-witness, including their dummy terms, have been inserted as the fixed base twist in this note. Write
$$
 E=M\oplus W,\qquad \mathbf x=(x,a),\quad x=\eta,\qquad
 V'=\mathbf F_3 e\oplus E,\qquad g e=e+\mathbf x_g,
 \qquad D'=V'(\chi).
$$
Here $W$ is the direct sum of the residual witness copies. Denote by $f_g$ the first matrix digit of the resulting base twist, so $f_{gh}=f_g+\chi(g)g f_h g^{-1}$. It is block diagonal, self-adjoint on each block for the underlying invariant symmetric form. The normalized first unknown is
$$
 B=(\phi,\phi\mathbf x-\xi),\qquad d B=C=(0,f_g g\mathbf x_h).
$$
At the old places including the packets we initially take $\phi=0$ and the pointed lifts, so $B_v=(0,-\xi_v)$. At a fresh prime with a fixed centre $r=(1,w,z)$ require the solution from $(1-R)(w,z)$, where $w$ is a geometric line centre for $x$ and $z$ is **any** centre for the other marks. Thus the unit term in $B$ is $(0,f_g g(w,z))$, and the scalar residue is $r$.

Assume the pure first-level observables for the whole vector vanish as required by fano-witness, in particular all the mixed and witness-only forms of level two whose discrepancies are of level one. The old $x$ system by itself has a solution at the present places with the indicated local data, including the specified centres on all the packets. By construction, over the kernel of the old line, sign and $f$ action the translations $a$ fill $W$. In fact the independent dummy inertia vectors can be taken as differences with a spare scalar inertia having zero witness vector. Ensure there are such spares. The common old twist only changes $f$ by a scalar.

Let $\Omega:D'\times D'\to\mu_3$ be invariant alternating, and let $Y$ be a cochain with values in $V'^\vee$ such that
$$
                       dY=-\Omega(-,C).
$$
A hidden test means
$$
        \Omega(r,(0,f_g g(w,z))) +Y(g)(r)=0                    \tag{1}
$$
for every $g$ fixing the centre $r=(1,w,z)$. Indeed once there is a global $B_0$, these are precisely the zero-residue pairs of fano-universal-jet with $Y=y-\Omega(-,B_0)$. The use of a linear $Y$ independent of $B_0$ allows one to handle the initial strict degree-two obstruction as well.

## 2. Classifying the hidden tests

Write $V=\mathbf F_3 e\oplus M$. By the full independent translation subgroup $W$, $\Omega$ is zero on $W\times E$: apply invariance to $e$ and any vector in $E$. Thus
$$
          \Omega=\Omega_0+\Omega_\ell,\qquad
       \Omega_\ell(e,z)=\ell z,\qquad \ell:W\to\mathbf F_3(\chi)
$$
where $\Omega_0$ is pulled back from $V$ and $\ell$ is equivariant. The form $\Omega_\ell$ has the canonical test
$$
             Y^\ell_W(g)=-\ell f_g,\qquad Y^\ell_M(g)=0,\qquad
             Y^\ell_e(g)=\ell f_g a_g .
$$
Here the subscript is the corresponding restriction or value. Indeed $g\mapsto \ell f_g$ is an ordinary dual cocycle, and the differential of the scalar part including the affine correction is $-\ell f_g g a_h$. At a fixed centre $a_g=(1-g)z$, so (1) follows.

For any invariant symmetric bilinear form $P$ on $E$ having zero $M\times M$ block, another canonical hidden test is
$$
              \Omega=0,\qquad
              Y^P_E(g)=P(\mathbf x_g,-),\qquad
              Y^P_e(g)=-\tfrac12 P(\mathbf x_g,\mathbf x_g).
$$
The cocycle property and (1) follow by expanding the square. The cross block of $P$ need not identify isomorphic representations; it may be any invariant bilinear pairing.

**Claim.** Modulo coboundaries every hidden test is a sum of the two types just displayed and a hidden test pulled back from the old $x$ system alone.

Subtract the term involving $\ell$. On the subgroup where the lines, sign, $a$, and $f$ are trivial, (1) forces $Y=0$ by spanning. Thus $Y$ factors through the finite joint group. Let $N$ be its pure translation subgroup $W$, acting only by $e\mapsto e+u$. If either input of $dY$ lies in $N$, its right side is zero because $\Omega_0$ sees neither $a$ nor $W$. Thus both $Y_M|_N$ and $Y_W|_N$ are linear maps of $u$. The affine correction to $Y_e$ requires $Y_W(u)(u')=Y_W(u')(u)$ by comparing the two orders of the commuting translations. The two maps are equivariant by conjugation, since the pure translations act trivially on the dual of $E$. They therefore specify the $W\times M$ and $W\times W$ blocks of a $P$ as above. Subtract $Y^P$. The scalar part on $N$ is now linear and removable by a coboundary from $W^\vee$. The resulting $Y$ vanishes on $N$ and its values are fixed by $N$ by comparing $ng$ with $g(g^{-1}ng)$. Thus $Y_W=0$ identically and $Y$ is pulled back from the old quotient. Given a line fixed by an old element, we can choose a lift with $a_g=0$ by changing the translation. Condition (1) then gives exactly the old vanishing test. This proves the claim.

In particular a linear test $Y$ trivial on every cyclic decomposition group has no $Y^P$ part: on a pure translation any coboundary has only scalar value. For a strict dual class this condition holds by Chebotarev. It follows that the obstruction to the existence of one global $B_0$ vanishes. Indeed local exactness follows from the local lifts, and for the remaining strict dual pairing we have just reduced to the $x$-only system where a solution is known. Use the finite-set version by putting all the ramification, archimedean sites and sites above three in the old set. The strict dual kernel for that version is tested locally at the old sites only; to invoke the everywhere-local version as just proved, first use global $H^2(k,D')$ and then enlarge the old set to contain the ramification of the chosen global $B_0$. At added good sites the desired local solutions are unramified. They need not coincide with that arbitrary $B_0$. For old-only hidden tests the originally existing global $x$-solution can be used there.

## 3. Vanishing of the hidden tests

For a given $\Omega,Y$ define
$$
 F(B)=\tfrac12\Omega(B\cup B)+\langle B\cup Y\rangle
                                  -\tfrac12\Omega(C_{012},B_{02}).
$$
Then
$$
 F(B)-F(B_0)=\tfrac12\Omega(U\cup U)+\langle U\cup y\rangle
                                 \pmod{\text{coboundaries}},
 \qquad U=B-B_0,\quad y=Y+\Omega(-,B_0).
$$
This follows by expanding and taking the differential of $\Omega((B_0)_{01},U_{01})$. In particular for the two canonical types of §2 one has
$$
                         \partial F(B)=\langle C\cup Y\rangle,        \tag{2}
$$
since $\Omega(C,C)=0$ for both. To check the last identity use
$$
 \partial\Omega(C_{012},B_{02})=
 \Omega(B\cup C)+\Omega(C\cup B)+
 \Omega(C_{123},C_{013})-\Omega(C_{012},C_{023}).
$$

For a test pulled back from the old system, the desired sum of invariants vanishes by the actual solution for $x$ alone. For each new type it is the sum of $F(B_v)-F(B_0)$ with the second term serving as the indicated primitive by (2).

**The symmetric $P$ test.** Use on the direct sum lattice the alternating scalar-invariant form of level two
$$
        \mathbb B(u+\lambda u',v+\lambda v')
                          =-P(u',v)+P(u,v').
$$
Its discrepancy is
$$
             \mathbb C_g(v,v')=P(f_gv,v')-P(v,f_gv').
$$
On the local lifts $W=\mathbf x+\lambda\xi$ with $\phi=0$, direct expansion gives
$$
 \tfrac12\mathbb B(W\cup W)=F(B_v)+H
              -\tfrac12 d[P(\xi_{01},\mathbf x_{01})],
 \qquad
 H(g,h)=-\tfrac12 P(f_g g\mathbf x_h,g\mathbf x_h).
$$
Indeed $F(B_v)=-P(\xi_g,g\mathbf x_h)$ here. Globally $\partial H$ is the difference between $\tfrac12\mathbb C\cup\mathbf x\cup\mathbf x$ and $C\cup Y^P$. This follows by the digit identity for $f$ and the cocycle equation for $\mathbf x$ and requires no global lift of $\xi$. Thus $F(B_0)+H$ is the correct primitive of the pure first observable. Its vanishing, achieved in fano-witness, proves the $P$ assertion. Only components involving a witness of target length at least two require this test. A witness stopped at length one is kept as a leading mark and does not enter the two-layer system.

**The $\ell$ test.** Identify $\ell$ using the residual pairing with a fixed element $e_\ell$ of $W(\chi)$. Then $z_g=\ell f_g$ is a torsion Kummer cocycle in the dual first coefficient, by lifting the invariant element to the dual numbers. In particular it has a global Kummer lift $Z=z+\lambda z'$ in the length-two system paired with the witness marks. Its first component is exactly the one indicated, by choosing the constant section of the dual numbers and using the self-adjointness of $f$. Locally $F(B_v)=\langle\xi_a\cup z\rangle$, since $\phi=0$ kills the scalar terms. Its differential is $-\langle(f\cup a)\cup z\rangle$, as in (2).

The invariant pairing on the two-layer lattices is, up to an overall normalization,
$$
 \Psi(u+\lambda u',v+\lambda v')=
                       \langle u',v\rangle-\langle u,v'\rangle .
$$
Therefore $\Psi(W_a\cup Z)=F(B_v)-G$, with
$$
 G(g,h)=\langle a_g,\ \chi(g)g z'_h+f_g g z_h\rangle.
$$
This is a global cochain whose differential is $-\langle(f\cup a)\cup z\rangle$ by the equation for $Z$. Equivalently this is the usual cochain identity transporting the leading lifting obstruction to the liftable dual test. As a result $F(B_0)-G$ is a global cocycle. Each local value of $\Psi(W_a\cup Z)$ has zero invariant by local Kummer orthogonality. This proves the last vanishing by reciprocity.

## 4. Result and the starting cutoffs

One can now repeat fano-universal-jet §§9–10 for the enlarged affine module. The permitted labels are **all** $(1,w,z)$ with a geometric $w$ and unrestricted $z$. They span the full module. The linear and quadratic sums on the local data vanish on the kernel of all residue functionals by §§2–3. Add the prescribed first-support sites and correct their remaining defects by the split signed matrix as there. At any nonsplit first-support site the affine centre is fixed for the combined action, so the first mark has a local geometric line and each witness has a fixed residual centre. The latter fact by itself would not ensure the identity (2) of fano-witness §1, which was stated only for further **split** sites. There are two ways to examine this last point:

1. At a new nonsplit site unramified on all original coefficients, use an old unramified primitive for the regular witness. Its local primitive need not project to the chosen centre if the regular source restricts nontrivially. One must compute the resulting mixed residue.
2. Alternatively arrange in advance that any nonsplit first-support corrections contribute zero to the **next** exact probe linear functional, by treating this requirement as a simultaneous extra linear equation.

Thus the calculation here proves the compatibility of the starting affine tests, not yet preservation of every witness moment under the correction. There is a related issue for the surjectivity of the new labels: the action of pure translations fixes no centre, so changing a Frobenius lift to allow a given $z$ can also change its value on a separate linear test. The classification of §2 used all actual group elements with a fixed centre, and so already accounts for that issue.


### 4a. Correction resolving the nonsplit issue

The local comparison is in fact immediate at any **new** nonsplit point fixed for the combined affine action. The witness regular source $b^*$, $D$ and $x$ are all unramified there. Although $b^*$ may represent a nonzero unramified local class, $a$ is a coboundary because of the fixed affine centre. At a good prime away from three with fresh ramified scalar twist, all rational local three-primary torsion is killed by $\lambda$. Hence any ordinary Kummer lift $A$ of the residual coboundary $a$ is itself a local coboundary, or one can take the pointed lift from the chosen centre. In the notation of fano-witness §1,
$$
               \langle u\cup A\rangle+\gamma\cup b^*
      \equiv \langle\partial u,\widetilde d\rangle+\gamma\cup b^*
$$
modulo coboundaries, where $A=\partial\widetilde d$. The right hand side is unramified since $\partial u$ is the fixed residual $\lambda^{j-2}D\cup x$ up to sign, independent of scalar action. Thus the combined cocycle has zero invariant. There is **no** requirement on a primitive of $b^*$ there and no division by a local degree. This settles the issue in §4. The same integration by parts explains the invariance of first-level pure checks on adding fresh sites whose residual centres all exist.

For the independent cyclic nine case with $p$ even the $j=2$ witnesses can be included through length two in their own right. Their only extra mixed first pure conditions involve an invariant pairing of $M$ with $M\chi$, which is zero by the independent negative sign. The preceding dummy argument handles all pairs among witnesses. In general the smallest witnesses may instead be inserted **after** the first joint affine construction by the graph method, preserving its two-layer lifts. At such a later operation take reference elements splitting the already imposed leading marks, using the independent dummy translations to adjust them without changing the linear discrepancy. Use the joint affine centres $(w,z)$, with $z$ free, and the same graph criterion and moment construction as in fano-singular-rigidity, projecting the desired functional onto the $w$ component only. In the cross-block constraints, a map from the enlarged affine module annihilates the independent translations $W$ (the test residual action has no translation part), so it contributes only the previously allowed constraints. This gives the same prescribed moments. Use a splitting field containing all leading marks when restricting subsequent operations to fully split scalar supports.

