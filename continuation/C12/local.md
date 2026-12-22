# C12. Eliminating commuting tests by a local place of the seed

This note continues [exceptions.md](exceptions.md) and [C25/commutator.md](../C25/commutator.md), under their full rotation and geometric hypotheses for the norm pair. Write $d=-1/(27p)$, let $x,y$ be the roots of $T^2-r_0T+d$, and $u,v$ the roots of $T^2-(r_0-1)T+d$. Let $e,r,t$ be the signed residual basis of [firstdigit.md](firstdigit.md).

**Claim.** Suppose a rational prime $q\ne3$ has
$$
                  \operatorname{ord}_q(r_0)>0,\qquad
                  \operatorname{ord}_q(d)>0.                          \tag{87}
$$
The convention is $\operatorname{ord}(0)=\infty$. In either residual negative-commuting row of (78) one can arrange the height-three construction without the further test of [C25/second.md](../C25/second.md). In fact one can exclude both $Le=r$ and $Le=t$ as commuting tests already at the first local Kummer conditions. The field changes are made at the start, before the seed and using degrees prime to three globally. No conclusion about the full Selmer radical follows.

## 1. The local mixed Kummer calculation

Over the completion at $q$, $x,y$ have positive order. By Hensel the second pair consists of one root of positive order and a unit congruent to $-1$. Write $u$ for the first and $v$ for the second. Reversing $u,v$ only reverses $t$. Take a finite local extension $L$ with the following properties.

* All fixed line and first-kernel data split, and $L$ contains $\zeta$ and the ordered roots.
* Choose the local scalar $T_{\rm tw}=p$ in the norm-pair convention, so the Picard equation of [C17/picard.md](../C17/picard.md) has leading coefficient one. The two elliptic factors at this scalar have good reduction, and all factors have trivial action through $\lambda^2$. This is achieved by finite extension, since the elliptics are equianharmonic and the torsion data finite. Equivalently for good elliptic reduction one may normalize the equation $y(y+A)=x^3$ to $A=1$.
* The six differences among the four labels are cubes, and the positive orders of $x,y,u$ in integral normalization are all bigger than one. Take finite radical and ramified extensions as needed. A further unramified extension of large degree prime to three is allowed below.

Write $H=L^\times/L^{\times3}=H^1(L,\mathbf F_3)$ with a fixed orientation and choose $c$ generating its unramified line. For the mixed first Kummer subgroup $\mathcal K_L\subset H\otimes M$ one has
$$
                c e\in\mathcal K_L,\qquad
                c r,\ c t\notin \mathcal K_L .                       \tag{88}
$$
Here the class $c$ can be chosen nonzero after the final unramified extension.

Use the model
$$
                     Y^3=(T-x)(T-y)(T-u)(T-v).
$$
In the sum-zero four-space of [firstdigit.md](firstdigit.md), the first label of a point minus infinity is, up to a common unit, the vector of classes $[T-t_i]$, $t_i=x,y,u,v$. Indeed these are its pairings with $P_i-P_\infty$ by [evaluation.md](evaluation.md) §2. Their sum is zero and the form is minus the dot product. The leading coefficient of each function at infinity is one in the parameter $T/Y$.

We first show that every unramified vector in the sum-zero space with last coordinate zero occurs. Put $I=\{x,y,u\}$, choose $\rho$ a difference of two members of least valuation, and let $\alpha_i$ be the residues of $(t_i-x)/\rho$ for $t_i\in I$. At $T=x+\rho z$ with $z$ avoiding these residues, the three unit classes are those of $z-\alpha_i$ in the residue field, since $\rho$ is a cube. The last class vanishes since $T-v$ is congruent to one. Any three values of sum zero, equal on repeated $\alpha_i$, can be prescribed after sufficiently large unramified extension of degree prime to three. For detail choose constants of the requested cube classes in the initial residue field, one for each distinct residue. The equations $Z_i^3=(z-\alpha_i)/a_i$ for distinct residues define a geometrically integral curve on the indicated open because the simple-rational-function classes are independent by valuation at their own roots. The finite-field point bound for a smooth projective curve, removing the finitely many deleted points, gives a point over every sufficiently large finite extension. Choosing degrees prime to three retains the nonzero unit class. A single degree works for all the finitely many choices. The product is a cube, so Hensel gives the required $Y$.

If the residues are distinct this suffices. Otherwise exactly two coincide. The preceding construction supplies $(c,c,c,0)$. Center now at one member of the closer pair and rescale by their own difference, also a cube. On the remaining member of $I$ the difference class is constant zero by the pairwise cube condition. The same two-residue construction gives $c,-c$ on the closer pair and zero elsewhere. The two vectors span the desired plane. This proves the first assertion of (88).

Finally take $T$ equal to a uniformizer $\pi$ of $L$. The four classes are $([\pi],[\pi],[\pi],0)$ since the three small roots have order greater than one. Again the product is a cube. In the sum-zero space the vector $(1,1,1,0)$ pairs nontrivially with each of $r=(1,1,-1,-1)$ and $t=(0,0,1,-1)$. The unit line pairs perfectly with $[\pi]$ in tame local duality. The first Kummer subgroup is isotropic by local duality for $\lambda$ and its adjoint, proving both exclusions in (88).


## 2. Exact comparison at the local place

All fixed rotations and $\eta$ vanish over $L$. Choose the local elliptic points with both labels $x_+=x_-=c$, possible by good reduction and the full unramified first Kummer line. Their common-label constraint is satisfied since $b=0$ locally, and
$$
                   X'=cQ,\qquad X=ce .
$$
We impose these data at one component of a split quadratic completion and use their conjugates at the other. In particular there is no demand for $c$ to have either sign on this one component.

The exact comparison $p(R_E,N_2)=0$ is possible for any actual elliptic representatives $R_E$ above these labels. Here $p$ denotes the map of [gluing.md](gluing.md) (12). The elliptic representatives are unramified, since their coefficients through length two are constant and the curves have good reduction. Choose a local actual length-two mixed lift of $ce$, and write it in any fixed linear splitting as $ce+\lambda Z$. Since $\lambda^2=-3$ and the action is trivial through this level, this is an ordinary additive cocycle in the three-torsion. Its $Z_e$-coordinate is unramified. To see this, cup it with itself using the three-Weil pairing. The top contribution vanishes because the upper part has values in a single line and its lift there is alternating. The bottom square vanishes by the isotropy of the first kernel. The two cross terms agree by graded commutativity. Up to an overall unit the resulting invariant is therefore
$$
                         2\operatorname{inv}_L(c\cup Z_e).
$$
It is zero since the lift is an actual local three-Kummer. The annihilator of the unramified scalar line is that same line, as needed. Thus $p(R_E,N_2)$ is an unramified character in the old line, since $p$ kills $\lambda P$ and the upper is $cQ$. Add a suitable multiple of $\lambda c e$ to the mixed lift, admissible by (88). Formula (12) cancels precisely this character. The local common lift follows by the same isogeny argument as in [gluing.md](gluing.md) §§2–3.

These local elliptic choices can be made on the open charts of [result.md](result.md) §§1–2. For a split quadratic algebra the first point consists of the two independent component points after the prescribed sign change. Each first Kummer coset is open. Simultaneously varying the scalar near $p$ by cubes and both points in their cosets gives an analytic open in the space of such pairs, hence avoids proper exceptional charts. The labels and conclusions above persist on this open.

## 3. Inserting the auxiliary completion without changing old sums

Start after the preliminary choices and quadratic direction extension used in [support.md](support.md), retaining the geometric old local data. Fix one place over $q$, with completion $k_v$. Enlarge $L$ to include $k_v$ and its cyclotomic quadratic algebra's field factors before making the choices in §1. Given $a=[L:k_v]$, choose a large odd prime degree $N>3a$ exceeding the disjointness bounds of the fixed finite fields. By approximation of a monic polynomial and an extra Eisenstein prime, take a global extension with local algebra
$$
             k_v^{\,N-3a}\ \times\ L\times L\times L
$$
at $v$ and split copies at the remaining prescribed finite places. Use pairwise distinct separable defining polynomials for the isomorphic factors and stability of finite étale local algebras under small coefficient changes. One may also require all real places split. At the $N-3a$ factors use the original local data. At the three new factors impose identical copies of §2. If the extension was chosen before some additional exceptional places of the fixed cochains were named, copy the geometric data there by restriction, or include them at the outset.

Here are the compatibility checks relevant to changing the initial local input.

* All local invariant sums for the first support step, the projected tests of [projected.md](projected.md) and the angular formal sums of [angular.md](angular.md) have coefficients of exponent three. At the old $k_v$ factors the geometric sum has its same weight $N$ modulo three. The new three factors contribute identical values, hence sum to zero. All constants, cochains and prolongations on the three copies can be identified, including on both split cyclotomic components. Actual lifts and local choices in the formal sums can likewise be identical on the three factors. In the projected $\gamma t$ comparison the new local test is zero outright.
* The initial seed is selected after these choices. The old approximation argument and the prescribed-ratio first divisions still give (15), by §2 on the new components. For the formal angular sum, use the same local cube roots for inputs on the three copies before transport. In (69) of [angular.md](angular.md) the choice of roots in the permutation cocycle is immaterial on these new components since the stabilizers of all fixed angular factors act trivially there and the fixed coefficients split. A phase adjustment at the local mixed lift is by a multiple of $D e$, which is zero here since the mixed first digit vanishes. Later specializations repeat these local choices in split copies and the near-zero changes preserve the local classes.
* Only the local Kummer class $X=ce$ and the exact comparison are used at the auxiliary place. Subsequent duality corrections of [C25/direct.md](../C25/direct.md) and [tower.md](tower.md) already allow all old local lifts with that comparison. The new factors need not themselves arise from geometric directions. Their triple occurrence is the reason one can dispense with that requirement without adding a Brauer or local trace hypothesis.

For a commuting test of [C25/commutator.md](../C25/commutator.md) §6 the candidate is $T_w=L X$, up to actual torsion and the mark itself. On the selected component it is $c w$. Both $w=r$ and $w=t$ are excluded by (88). Thus in either row of (78) at height three the unique possible commuting test fails to be a first Selmer class. The commutator argument for all the other tests applies verbatim to their surviving subspace.


## 4. A wild criterion for the first row

Suppose that after an affine change of ordered branch coordinates over a finite extension of $\mathbf Q_3$ one has
$$
 x=0,\qquad y=\epsilon,\qquad
 v_3(\epsilon)>5/2,\quad v_3(u)=v_3(v)=0,\quad v_3(u+v)<3/2,        \tag{89}
$$
where $v_3(3)=1$. Then the same height-three conclusion holds in the **first** row of (78). We will construct a local upper $X=ce$ with the exact comparison, for which $LX=cr$ fails the first local Kummer condition. No separation condition is imposed between $u,v$.

Take a finite extension $L$ of the local coefficient field splitting all fixed data and containing $\zeta$ and the cube roots of all branch differences. Enlarge its ramification index $E=\operatorname{ord}_L 3$ so that $6\mid E$, $3\mid l=\operatorname{ord}_L(u+v)$, and
$$
          \operatorname{ord}_L\epsilon>5E/2+2/3,\qquad
                         m=3E/2-l-2>0.
$$
Both are possible by (89). Only now take a uniformizer $\pi$ and choose the scalar twist so that the local models are
$$
 \begin{split}
  C:\quad &Y^3=\pi z(z-\epsilon)(z-u)(z-v),\\
  E_+,E_-:\quad &Y_E^3=\pi s(s-1).                                  \tag{90}
 \end{split}
$$
For the last assertions use [firstdigit.md](firstdigit.md) (37)–(39). The mixed coefficient is a fixed constant times $T_{\rm tw}^{-1}$ after the affine change. With the rotations split and all differences cubes, its class equals each elliptic coefficient class, simultaneously for every twist. The deck action is the same in all three equations. Use $P_0-P_1$ in the $s$-coordinate for each elliptic generator, changing signs of the Jacobian identifications if needed. All scalar classes below use the common evaluation convention of [evaluation.md](evaluation.md) §2. Thus the common digit is $[\pi]$, and the fixed $\eta,\psi,b,\gamma$ vanish.

### 4.1. Shared upper label

Choose two units $t_i$ of distinct nonzero residue with
$$
       t_i(t_i-\pi^2)=w_i^3,\qquad s_i=\pi^{-2}t_i .
$$
Indeed prescribe the residue of $t_i$, lift the unique cube root of its square to $w_i$, and solve for $t_i$ by Hensel since the derivative is a unit. Thus $(s_i,\pi^{-1}w_i)$ are elliptic points. At $z_i=\epsilon s_i$ on $C$, each of $z_i-u,z_i-v$ is a cube since its ratio to the corresponding constant $-u,-v$ has depth greater than $3E/2$. Here and below any unit $1+\xi$ of depth $\operatorname{ord}_L\xi>3E/2$ is a cube, with a cube root of depth $\operatorname{ord}_L\xi-E$. This follows by substituting $1+(\xi/3)w$ into the cube equation and applying Hensel at $w=1$. Since $\epsilon$ is a cube, points of $C$ over $z_i$ exist.

Write $U_i=s_i/(s_i-1)$. Take the difference of the two indicated points on each curve, using the same order. On both elliptics the first label is $c=[U_1/U_2]$. On $C$ the $e$-projection gives this same label by $U=z/(z-\epsilon)$. The $t$- and $r$-projections vanish, since the last two factors are cubes individually and the product of the first two factors has constant class $-[\pi]$. This gives $X'=cQ$ with mixed part $ce$. Moreover $U_1/U_2=1+\xi$ with $\operatorname{ord}_L\xi=2$ by the distinct residues.

### 4.2. Exact comparison

Let $d'$ be the scalar discrepancy of (12) between the actual length-two Kummers of these differences and the zero target. Over
$$
                    L'=L(\sqrt[3]{\pi},\sqrt[3]{U_1},\sqrt[3]{U_2})
$$
the upper labels and all digits vanish. We claim $d'|_{L'}=0$. Use [evaluation.md](evaluation.md) (21)–(25) for the indicated three divisors. On $C$ the change $U=z/(z-\epsilon),\ V_0=Y(U-1)^2$ gives
$$
 V_0^3=\pi\epsilon^2(\epsilon-u)(\epsilon-v)
                U(U-B)(U-C_0)(U-1)^2,\qquad
 B=u/(u-\epsilon),\quad C_0=v/(v-\epsilon).
$$
On the elliptic curve $U=s/(s-1),\ V_0=Y_E(U-1)$ gives $V_0^3=\pi U(U-1)$. Divide the two $V_0$'s by cube roots of their coefficients over $L'$. Choose $b_1^3=B,b_2^3=C_0$ close to one with
$$
                    v_3(b_i-1)=v_3(\epsilon)-1>3/2+2/(3E).
$$
The functions in the evaluation formula are
$$
 g_C(R)=R(R-b_1)(R-b_2)(R-1)^2,\qquad g_E(R)=R(R-1).
$$
For each cube root $R_i$ of $U_i$, $v_3(R_i-1)=2/(3E)$. Indeed $v_3(U_i-1)=2/E<3/2$, so in expanding the cube the cubic term in $R_i-1$ has strictly least order. The same holds after multiplying by either cube root of unity. At all these arguments the quotient
$$
    g_C(R)/g_E(R)=(R-1)^3
       \big(1+(1-b_1)/(R-1)\big)\big(1+(1-b_2)/(R-1)\big)
$$
is therefore a cube in $L'$. By the simplified evaluation after (25), the two second evaluations agree pointwise, as each is $[g(\omega R_i)/g(R_i)]$ for the same deck generator $\omega$. If the auxiliary function $h$ of (23) vanishes, the same calculation uses leading units since it enters by a cube on the étale $R$-cover. The three equal evaluations of the differences sum to zero, proving the claim.

Consequently $d'\in\langle[\pi],[U_1],[U_2]\rangle$. Every scalar in this span is a first local elliptic Kummer. For $[\pi]$ use the torsion digit. For the others subtract the elliptic point at $s=\infty$, where $U=1$. By (12) adding $\lambda$ times a suitable actual local point on one axis therefore cancels $d'$ exactly without changing any upper label. This gives the required local comparison. A later phase change by $D_W e=[\pi]e$ is admissible by the same torsion calculation. As in §2 actual points in the resulting cosets modulo $\lambda^2$, and scalars in the same cube class, may be chosen on the required open chart.


### 4.3. A mixed class detecting $cr$

Here $m\equiv1\bmod3$. Put $S=\pi^m(u+v)$, $P=\pi^{2m}uv$, $j=\operatorname{ord}_L S=3E/2-2$. Take any nonzero residue $\alpha$, and a unit $w$ lifting the cube root of $\alpha^4$. The polynomial
$$
                   t^4-S t^3+P t^2-w^3
$$
has roots $t_+,t_-$ of residues $\alpha,-\alpha$ by Hensel. They satisfy $t_-+t_+\equiv0\bmod S$, by applying uniqueness modulo $S$ to the even reduction. With $z_\pm=\pi^{-m}t_\pm$ the values $\pi z_\pm^2(z_\pm-u)(z_\pm-v)$ are cubes, since $1-4m\equiv0\bmod3$. So are $1-\epsilon/z_\pm$, giving actual points on $C$.

Evaluate $r$ on their difference, using $z(z-\epsilon)/((z-u)(z-v))$. The result is the class of
$$
 1+\theta=
 \frac{1-S/t_-+P/t_-^2}{1-S/t_++P/t_+^2}
               \equiv 1+2S/t_+ \pmod{\pi^{j+1}}.
$$
Indeed $P$ has positive order and $t_-^2-t_+^2$ is divisible by $S$. The depth is $j$ and its leading coefficient ranges over all nonzero residues with $\alpha$.

For clarity, the nonzero local pairing with $c=[1+\xi]$ can be seen directly. Write braces for the cubic Hilbert symbol in additive notation. Subtracting the Steinberg relations for $1+\xi(1+\theta)$ and $1+\xi$ gives
$$
 \{1+\xi,1+\theta\}
        =-\{1+\xi\theta/(1+\xi),-\xi(1+\theta)\}.                    \tag{91}
$$
Put $\lambda_0=\zeta-\zeta^2$, so $\lambda_0^2=-3$. The first entry on the right is $1+\lambda_0^3 d_0$ with $d_0$ integral and having any prescribed nonzero residue. Choose it of nonzero absolute trace. A cube root written $1+\lambda_0 z$ satisfies
$$
                         z^3-\lambda_0 z^2-z=d_0.
$$
The residue polynomial is separable and has no root by the trace condition. It is an irreducible cubic, hence gives a nontrivial unramified Kummer extension. The second entry of (91) has valuation two, so is not a norm from this extension and the symbol is nonzero. This proves that $cr$ has nonzero local cup against an actual first mixed Kummer, excluding $cr$ by local isotropy. In particular $c\ne0$.

Use §3 with these identical local choices at the three new components. There $D_W e$ need no longer vanish, but the stated phase adjustment by the torsion digit in §4.2 preserves the comparison. The fixed angular characters still split, and the three equal copies cancel every old sum as before. This completes the proof of (89).

## 5. Applying (89) to the cyclotomic first row

In (80)–(81) there is a useful affine representative for the four ordered roots,
$$
                  (0,\ h^3,\ \nu^3-1,\ \nu^3).                     \tag{92}
$$
Indeed use $z=h^3(T-x)/(y-x)$, so the last two images differ by $-1$, and the last equals $(1+h^3)/(1+a)=\nu^3$. In particular all four cyclically consecutive differences are cubes by $\nu^3+\bar\nu^3=1+h^3$.

Suppose now $F=\mathbf Q(\zeta)$. The following disjunction suffices for (89).
$$
 \boxed{\qquad
       v_3(h)>0\quad\text{or}\quad
       v_3(\nu)<\min(0,v_3(h))-5/6 .
       \qquad}                                                     \tag{93}
$$
Divide (92) by $\nu^3$. In the second case $u,v$ are units congruent to one, and $y$ has the required depth. In the first case the trace identity forces $v_3(\nu)\le0$, as the two conjugate terms have equal valuation. If this valuation is negative, the same unit argument applies and $v_3(y)\ge3$. If $\nu$ is a unit, $\nu\equiv-1$ in the residue field $\mathbf F_3$ by the trace equation. Thus $\nu^3\equiv-1$ to depth at least $3/2$, and $u,v$ are units with
$$
                    v_3(u+v)=v_3(2\nu^3-1)=1 .
$$
Again $v_3(y)\ge3$, as required.

This gives another sufficient height-three test independent of the paired-second formulas. It does not address the global radical bound, uniform heights or the cases with smaller rotation image.


## 6. Tame clusters with the opposite isolated branch

There is a complementary criterion for the first row. Let $q\ne3$ be a place at which after an affine change over a local field containing all four ordered roots and $\zeta$ we have
$$
          x=0,\qquad y=1,\qquad
          \operatorname{ord}(u),\operatorname{ord}(v)>0,\qquad
                             \psi\ne0 .                             \tag{94}
$$
The last restriction is local. It includes both unramified and ramified $\psi$. Unlike §1, do **not** split the remaining fixed three-primary data. Use a further ramified extension of degree prime to three if needed so that $u,v$ both have order greater than one, preserving $\psi$. Call the resulting local field $L$, with uniformizer $\pi$. Choose the scalar twist for which
$$
                      Y^3=z(z-1)(z-u)(z-v).
$$
In (37) all edge classes vanish except possibly $\ell_{13},\ell_{14},\ell_{34}$. It follows that $b=\ell_{13}+\ell_{14}$, $\tau=-b$ in the orientations of (78)–(79). Choose $c=\psi$. The two elliptic labels are now actual, since
$$
                   c-b=\tau+\psi,\qquad c+b=-(\tau-\psi)
$$
are the respective signed torsion digits. This uses no good reduction assumption.

Put $w=(1,0,1,1)=-(e+r)$. The entire subspace
$$
                  H^1(L,\mathbf F_3)\, w\subset\mathcal K_L           \tag{95}
$$
consists of mixed Kummers. Indeed at $z=\pi a$ for any unit $a$ the four factor classes are $([z],0,[z],[z])$ since all ratios used are principal units, up to $-1$. Hence actual points exist, and subtracting infinity gives the claimed classes. Their span contains the unit classes by subtraction and the uniformizer class by $a=1$. In particular $X=-\psi w$ is a first Kummer. Moreover $\beta(e,w)\ne0$, so by (12) one can correct any discrepancy with $\eta$ in the lower line using a mixed bottom Kummer. As in (13) this discrepancy is a scalar character after the upper matching, regardless of the action on the old middle. In contrast,
$$
      T=L_{\rm com} X=\psi(r-e+t)
$$
for the normalized commuting generator $L_{\rm com}$ in (78). Its $y$-coordinate is $-\psi$. Since a sum-zero vector pairs with $w$ by its $y$-coordinate, (95) and perfect local scalar duality exclude this $T$. Here $L_{\rm com}$ denotes a linear operator, distinct from the local field $L$.

The same argument works when $x$ is isolated. In coordinates $y=0,x=1$ the relations are $\tau=b,\ c=-\psi$, and $w=(0,1,1,1)=e-r$. Then $X=-\psi w$, $c-b=-(\tau+\psi)$, $c+b=\tau-\psi$, and the $x$-coordinate of $T=\psi(-r-e+t)$ is nonzero.

For the global insertion take the three copies in §3, preserving $\psi$ locally at the outset. In the cyclotomic case one may start at $\mathbf Q(\zeta)$, and any preliminary quadratic direction extension has local degrees prime to three. Prescribe split copies at this place in the later field changes. When the rotations themselves need not vanish, use the following checks in place of the simplifications in §3.

* By (95) choose the mixed correction so that the local lifts are compatible with the two chosen elliptic divisions. This gives the common local Kummer and, by one further division, a local actual lift on the old lattice as in [projected.md](projected.md) §4. Use the same choices at all three copies. Their local contributions to (35) cancel. The geometric contributions at the other copies retain the old common weight modulo three. The earlier support sums likewise cancel on three identical copies.
* The ordinary change by $D_W e$ and the scalar frame change are allowed at these places, as in [relative.md](relative.md) §1 and [angular.md](angular.md) §4. The $D_W e$ change against $\gamma t$ contributes only a square cup by (11). For (69) the full change of the permutation cocycle cancels the lift changes by (65) and (68), even with nontrivial local angular action. Thus all sums may be evaluated using the identical old choices. No local Selmer assumption on a formal projected test is required here.

Finally in the family (92) condition (94) holds at any place above $q\ne3$ with
$$
                 v_q(h)<0,\qquad v_q(\nu)>v_q(h),\qquad \psi\ne0.   \tag{96}
$$
Indeed divide (92) by $h^3$. In particular a denominator prime of $h$ with this pole imbalance and nonsplit $D$ suffices in the cyclic cyclotomic case. Primes of degree at most two in the positive field do not split a nonsplit cubic local algebra of cyclic type.


## 7. Sharpening the cyclotomic conditions at three

Continue §5 with $F=\mathbf Q(\zeta)$, $D/\mathbf Q$ cyclic and $F_3^{\rm loc}=\mathbf Q_3(\zeta)$. To avoid confusion with the residue field write $L=F_3^{\rm loc}$, $v_3(3)=1$, $\operatorname{ord}=2v_3$. Set $\lambda_0=\zeta-\zeta^2$. The principal unit groups of $L$ are denoted $\mathcal U_i=1+\lambda_0^i\mathcal O_L$ for $i\ge1$.

Every unit of $L$ is of the form $\pm\zeta^j(1+3a)$ since the six indicated roots of unity exhaust the unit residues modulo three. Its cube belongs to $\pm\mathcal U_4$, and all of $\mathcal U_4$ consists of cubes by §4.1.

**All parameters with $v_3(h)\ne0$ are covered by (93).** Indeed divide the trace identity by the cube of the larger of $1,h$ in 3-adic absolute value. Write $X$ for the normalized $\nu$. The right side is $1\bmod9$. Thus $v_3(X)\le0$. A unit would give trace of its cube congruent to $\pm2\bmod9$, impossible. For $v_3(X)=-1/2$ write $X=a+b\lambda_0$ with $a\in\mathbf Z_3$, $3b\in\mathbf Z_3^\times$. Then
$$
          X^3+\bar X^3=2a\big(a^2-(3b)^2\big)\equiv0\pmod3 ,
$$
also impossible. Therefore $v_3(X)\le-1$, as required.

For $h$ a unit congruent to $1\bmod3$ the same trace calculation leaves, outside (93), only $\nu$ a unit. For $h\equiv-1\bmod3$ it leaves $v_3(\nu)=-1/2$ or $v_3(\nu)>0$.

In this last case use C25's [cross-ratio criterion](../C25/crossratio.md) (82). With $X=\nu,H=h,Z=1$, simultaneous failure of the two second readings implies for some $i,k\bmod3$
$$
 F_{ik}=\frac{(X-\zeta^{i+2}H)(X-\zeta^{k+1}Z)}
             {(X-\zeta^{i+1}H)(X-\zeta^{k+2}Z)},\qquad
                         [F_{ik}]\in\langle\psi\rangle .
$$
In particular its local norm to $\mathbf Q_3$ must be a cube, since $\psi$ is a positive additive character, hence its cube-class representative is inverted by conjugation. Write $d_\nu=v_3(\nu)$. For $h\equiv-1\bmod3$ and $d_\nu\ne0$ one has
$$
                         v_3(F_{ik}-1)=1/2+|d_\nu|                  \tag{97}
$$
for every $i,k$. Indeed the numerator of the difference is $\lambda_0 X(\zeta^i H-\zeta^k Z)$, whose parenthesis is a unit, and each denominator factor has valuation $\min(d_\nu,0)$.

If $|d_\nu|=1/2$, the norm of $F_{ik}$ differs from one by an element of valuation exactly one. In fact the two conjugates of $(F_{ik}-1)/3$ have the same nonzero residue. This excludes the simultaneous failure. If $d_\nu=1$, the element lies in $\mathcal U_3\setminus\mathcal U_4$, representing a nonzero unramified cubic character by the trace calculation of (91), since the residue field here is $\mathbf F_3$. Thus $\psi$ must then be unramified **and nonzero** at three for the paired failure. For $d_\nu\ge3/2$ every $F_{ik}$ is locally a cube.

## 8. The opposite two deep pairs with ramified $D$ at three

Suppose $h\equiv-1\bmod3,\ d_\nu\ge1$ and $\psi$ ramifies at three. We now exclude the commuting class already at the local first Kummer test. By §7 the new range beyond the second readings is $d_\nu\ge3/2$.

Use the field $L$ and valuation $\operatorname{ord}$ of §7. The local class $\psi$ has a representative $U_*\in\mathcal U_1\setminus\mathcal U_2$. Indeed conjugation inverts its class, so the valuation is divisible by three and we can take a principal unit. Membership in $\mathcal U_2\setminus\mathcal U_3$ contradicts the norm condition of §7. Membership in $\mathcal U_3$ would give an unramified or zero class. Put
$$
                          A=1/(U_*(U_*-1)).
$$
Then $\operatorname{ord}A=-1$. In the coordinates (92) write the roots
$$
                    x=0,\quad y=h^3,\quad
                    v=\delta_1=\nu^3,\quad u=y+\delta_2,\quad
                    \delta_2=-\bar\nu^3 .
$$
Both $\delta_i$ are cubes of order at least six and $y$ is a unit cube. All branch differences are cubes. Take the mixed coefficient $A$, so the elliptic coefficients are $A U_*,A/U_*$ up to cubes by (37)–(38) and (11). Here $\tau=[A],\ b=\gamma=0$. Use $c=0$ and the two zero elliptic labels. We need the mixed class $X=\psi r$, whereas its commuting test is $T=\psi(-e+t)$.

### 8.1. Mixed upper and the failed test

Let $s=U_* /(U_*-1)$ of order $-1$. Then $A s(s-1)$ is a cube by the substitution in §4.2. On
$$
                   C:\quad Y^3=A z(z-y)(z-u)(z-v)
$$
take points over $z=\delta_1 s$ and $z=y+\delta_2 s$. The two distant factors at each point are cubes by their closeness to $\pm y$ to depth at least five. Thus both points exist. Use their sum minus twice infinity as a divisor. On each close pair the ratio of the first factor to the second has class $[U_*]=\psi$, and their product has class $-[A]$, the same on both pairs. The residual projections on $p_1=(1,0,0,-1)$ and $p_2=(0,1,-1,0)$ therefore both give $\psi$. The third orthogonal vector is $e-t=(1,-1,-1,1)$, and its evaluation is the quotient of the two equal product classes, hence zero. Since $p_1,p_2$ have norm one and $p_1+p_2=r$, the resulting class is exactly $\psi r$.

For an outer point choose a principal unit $U_0$ of depth two with $A^2 U_0(U_0-1)$ a cube. For instance solve $U_0(U_0-1)=A^{-2}$ by Hensel at one. Put $z=y U_0/(U_0-1)$. The factors $z-v,z-u$ differ from $z,z-y$ by cube ratios by the depth conditions. Moreover $A z^2(z-y)^2$ is a cube by the equation for $U_0$. The divisor of this point minus infinity gives $e,t$ projections $[U_0],-[U_0]$, respectively. Thus it pairs nontrivially with $T$, since the Hilbert symbol of the two units $U_*,U_0$ at depths one and two is nonzero by (91). In that formula the first entry on the right has depth three with nonzero residue coefficient, and the second has order one. This excludes $T$ by local isotropy.

### 8.2. Full correction in the lower line

Write $H=L^\times/L^{\times3}$, of dimension four by §7 and the three principal-unit grades below $\mathcal U_4$. We have
$$
               e\cdot\mathcal K_L=[A]^\perp\subset H .              \tag{98}
$$
The inclusion is by local isotropy with the torsion Kummer $D_W e=[A]e$. The left side contains $[A]$, the outer class $[U_0]$ of depth two, and a class equal to $\psi$ up to sign and a multiple of $[A]$. For the latter take the first inner point minus infinity, evaluated on $e$. Its value is $[s]=[A]-[U_*]$ by $A s(s-1)$ a cube. These three classes are independent by their valuation and unit grades, proving (98).

The elliptic curve of coefficient $A U_*$, in the coordinates $V^3=(A U_*)U(U-1)$, has no first Kummer label $\psi$. Otherwise a point with $U=U_* w^3$ would give that label, since $U$ is the function of the chosen branch generator. None of the three branch points can supply it, as their classes lie in $\langle[A U_*]\rangle$. The order of $U$ is divisible by three, so the order condition on the equation forces $U$ to be a principal unit. Then $w$ is a principal unit as well, and $w^3\in\mathcal U_4$. Consequently
$$
       \frac{U(U-1)}{U_*(U_*-1)}\in\mathcal U_3 .
$$
After multiplication by $U_*$ this belongs to $\mathcal U_1\setminus\mathcal U_2$, impossible for a cube. Since the torsion digit $[A]+\psi$ is a first elliptic Kummer, $[A]$ cannot belong to this first elliptic Kummer group either. By its local self-duality, some elliptic first Kummer therefore pairs nontrivially with $[A]$.

Together with (98) the sum of the three first Kummer projections is all $H$. Thus the discrepancy with $\eta$ is removable by (12), retaining $c=0$. Use the resulting actual local points on the open elliptic charts after perturbing in cosets modulo $\lambda^2$. If a preliminary direction extension is needed, restrict the construction to the resulting local extensions of degree prime to three. The nonzero symbol persists by restriction and transfer, and the exact comparison persists by restriction. The triple-copy argument of §§3 and 6 now applies.

Combining §§5–8, for cyclic $D$, full rotations and the other hypotheses of the height-three construction, the cyclotomic first row can remain outside these tests only when $h$ is a 3-adic unit and either
$$
 \begin{array}{ll}
 h\equiv 1\bmod 3,&v_3(\nu)=0,\\
 h\equiv-1\bmod 3,&v_3(\nu)\ge1,\quad D\text{ unramified at }3 .
 \end{array}
$$
In the second line with $v_3(\nu)=1$ the prime three must be inert in $D$. The paired second conditions and the tame tests of §§1,6 continue to apply.
