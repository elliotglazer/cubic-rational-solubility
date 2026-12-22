# C10. A denominator variant using the scalar of class 18

Use C10/denomternary.md and its hypotheses, replacing $T=q$ above three by
$$
                         [T]=[2q]=[18].
$$
At $v_3(u)=-2$ this is locally admissible by C26/denom.md. At $v_3(u)\le-4$ its local admissibility is checked separately below. Take only $\mathbf Q_3$ and $F=\mathbf Q_3(\zeta)$ above three. Use the local identifications and notation of denomternary.md with these new planes:
$$
 A=L_1=\langle [2],u_0\rangle,\qquad
 B=L_{q^2}=\langle [2],[9]\rangle
$$
over $F$, where $u_0$ is unramified. The equality on $A$ is the cubic case in paper/mixedpairthree.tex. On $B$ use the valuation case there. These are the distinguished and exchanged conditions since the short parameters are $T/(2q),qT/2$. We have $L_{1/4}=A$ too. Indeed $1/4-1=-3/4$ and its double has nonsquare leading coefficient in the uniformizer $\lambda$, so the possible initial grade one does not occur by the exceptional-grade proof of mixedpairthree:cube. The upper grade two and the unramified class give the full space.

## 1. The mixed first condition

Over $F$ we have
$$
                         L_W=e_1 B+e_2 A .                      \tag{1}
$$
In the cubic probe of denomternary.md §2 replace $\pi^3=3(1+i\pi^2)$ by $\pi^3=3(1+\pi^2)$, still adjoining $i^2=-1$ first. The two probe classes again have depths four and eight. The comparison descends just as there, using one small refinement. The subgroup changing $\sqrt[3]2$ can now act on the tangent by a scalar deck as well. In the product coordinates diagonalize the differential of the operator $\lambda$ divided by the scalar $\lambda$. It is integral with square one, so this is an integral direct sum, since two is a unit. The two eigenspaces are defined over the intermediate field before adjoining $\sqrt[3]2$, by the differential formulas involving $X$ in cmaxesdeep. On either eigenspace cancel the multiplier of this subgroup by scaling the basis with a suitable power of $\sqrt[3]2$, a unit. Choose lifts of the group of the preceding cubic step fixing that root. Thus the logarithmic averaging estimates there persist. The first mixed lines are again identified separately, since their two digits $t+\alpha,t-\alpha$ differ by $2\alpha\ne0$ on the probe. The central parameters are now $q^2$ and $1/4$.

The second short parameter has a representative $a^2$ with $a=-1/(2(1+\pi)^3)$ as in denomternary.md. Its exceptional grade-four line has leading coefficient a multiple of $i$, since $a-1$ starts with $-\pi^4$. It therefore excludes $\alpha$, whose leading coefficient at that grade is rational. The first short parameter has a representative $(1+\pi^2)^2$, with exceptional grade-two line rational, since twice its deviation starts with $4\pi^2$. The class $[\zeta]$ has grade seven with leading digit $-2\lambda\pi^2$ by the same expansion. Thus it is excluded by the grade pairing, exactly as in denomternary.md §3.

The $e_1$ coordinate of a mixed class now has zero $[\zeta]$ component, since the unramified class restricts into the top grade and $B(F)$ restricts into the first short plane on the probe. Pair with the pure $e_1$ torsion class of label $t+\alpha$ to exclude the unramified component by its nonzero valuation. The $e_2$ coordinate has zero $\alpha$ component, since $A(F)$ restricts to the second short plane and $[\zeta]$ has grade seven, which could a priori interact with the exceptional grades. More precisely first pair with the pure $e_2$ torsion class of reading $t-\alpha=[2]$. This already excludes $[\zeta]$ by its complementary grade, leaving $A(F)+\langle\alpha\rangle$ and making the probe exclusion applicable. This proves (1) by dimension.

## 2. The ternary block and the original middle

For the ternary basis $Z,E,Y$ of C19/ternary.md the inverse $Z$ condition and the two projections are
$$
       L_Z=A,\qquad L_E^{\mathrm{proj}}=B,\qquad L_Y^{\mathrm{proj}}=A.     \tag{2}
$$
Here the argument of denomternary.md §5 still applies to the **difference** of the two second-digit maps. The two relevant first action digits are the same $t-\alpha$ on the distinguished and $e_2$ coordinates. Thus their second coefficients need not individually be cocycles, but their difference is one. Changes of lifts give classes in $A$, and changes of representatives add multiples of the first action digit, also in $A$. The alternation proof applies by subtracting the two length-two isotropy formulas. Explicitly the first terms involving the nonzero action digit cancel because the arguments and that digit coincide on the two axes, with each formula divided by its own unit norm. This gives the same map $\Delta:A\to H/A$ and (3) of that note. The first torsion point in the $Y$-direction gives a class whose $Y$ projection is $t-\alpha=[2]\ne0$. Hence $\ker\Delta\ne0$. The alternating form on the two-dimensional space is zero. Therefore $L_Z=A$ and $L_Y^{\rm proj}=A$.

The second $e_1$ digit of a mixed lift of $(0,y)$ modulo $B$ defines a linear function on $A$. Its action digit in the relevant cross entry is zero, so this is a cocycle. It vanishes at $[2]$ by using the first-kernel point on $e_2$ and the off-diagonal divisibility by $\lambda^3$ of cmaxesell:congr, since $\psi=0$. It vanishes on $u_0$ by the simultaneous negative involution over $\mathbf Q_3$, since source and target have opposite sign from the second layer and $H/B$ is entirely negative for the ordinary action on cube classes. The first two mixed directions have the same residual sign for this involution, and one can choose lifts with the same sign by averaging. Such a change of lifts could add an $e_1$-multiple of $y$ at the second digit. In the given gluing basis this correction is absent since the $e_1$ coefficient from $e_2$ under the involution vanishes through order one, by stability of the plane $Q$ as in C10/denommiddle.md §2. The projection via $f$ now shows that $E$ is always in $B$. The $Z$-coefficient modulo $A$ of a lift of $y$ depends only on $y$, by pairing with the $Y$-projections and isotropy of $E B$. At $y=t-\alpha$ the torsion calculation has $Z$-entry $-\alpha$ from the off-diagonal first digit, in general **outside** $A$. Thus by dimension the actual condition is
$$
              L_{C'}=\{ Zz+Ee+Yy:\ e\in B,\ y\in A,\
                           z\bmod A=\mathcal R(y)\},             \tag{3}
$$
where $\mathcal R([2])=-\alpha\bmod A$ up to the basis convention. Only (3) is used. The middle condition on the original fivefold equals $B$, because it contains the common $[2]$ by summing all three pure lifts and dividing by $\lambda$, and contains $\alpha$ by the upper coboundary calculation of denommiddle.md §5. Local duality gives equality. All the assertions descend over $\mathbf Q_3$ by taking the respective signs.

## 3. Euler counts for the proposed application

Take a number field $k$ of odd degree prime to three, with just one real place, one $\mathbf Q_3$ completion, and otherwise copies of $F$ above three. Retain disjointness from the line group and the five outputs of C26/five.md. At every active pole split both signs and take the same two scalar options as there. At any numerator primes take nonzero unramified scalar over the cyclotomic completions when available. On an odd-degree ground field an inert numerator prime can require a different completion. The immediate counts here apply to $A_{\rm num}=-1$ so that this issue does not arise.

For the marked signs the centered contributions from $\mathbf Q_3$ on $E_1,B_s,W_s,W_1$ are
$$
                            (-1/2,-3/2,-1/2,-3/2).
$$
Indeed the ordinary negative parts of $A,B$ have dimensions one and zero, and the marked signs on the indicated coordinates are trivial at this completion. The full pair contributes zero. At the real place the same coordinates all have centered contribution $-1/2$, and the full pair again contributes zero. Thus with the five outputs of C26/five.md, the Euler differences are $(1,3,-2)$ on $E_1,B,W$, with the mixed mark on the left. The original middle system on $s$ has difference zero on using $B$ there. The changed Euler counts require a separate global argument.

## 4. Local admissibility in the deeper denominator case

Let $b=v_3(a)\ge2$ in the coordinates of C26/rm.md, last section, with $1/u=-a^2$. Its $H_a$ is normalized as there. A slight change in the tangent construction produces all three rational unit classes times nine. Choose
$$
                (X,H,r,z)=(0,h,\epsilon a/3,1),
                    \qquad\epsilon=0,\pm1
$$
with $h$ solving the cubic. The derivative in $H$ is a unit and $h=O_{b+1}$ by the table there, where $O_j$ means valuation at least $j$. For tangent vectors $(3s,3ms+l,1,0)$ the gradient equations give
$$
                m=-3/4+O_3,\qquad l=-9/8+O_4 .
$$
For example the new term $2c_{0120}\epsilon a/3$ in the $r$-derivative is multiplied by $h$, while $3c_{0030}(\epsilon a/3)^2$ has valuation at least five. The other derivative estimates follow from the same coefficient table.

The quadratic coefficient along the vector, divided by $9a$, is integral and reduces to $10s-\epsilon\bmod3$. In detail the terms with one $z$ give
$$
               a\big(54s^2+90s+27/2\big)\pmod{27a}
$$
by the substitution in C26/rm.md. The terms with no $z$ and a factor $h$ are divisible by $27a$ since both first coordinates of the vector have valuations at least one and two and $c_{0120}$ is divisible by nine. Of the terms with a factor $\epsilon a/3$ only $3c_{0030}\epsilon a/3$ survives, giving $-9\epsilon a$. Indeed $c_{2010}(3s)^2$ and $2c_{0120}(3ms+l)$ are divisible by $81$, and the other terms have at least this precision. These divisibilities also follow directly from the exact coefficient expansion of C26/deepcoeff.py.

Lift the simple root $s=\epsilon\bmod3$. On the tangent vector
$$
                    H_a\equiv-9+54s^3\bmod81 .
$$
Thus $\epsilon=-1$ gives the desired class of $18$, and zero and one give $9,36$ respectively. The tangent-line criterion used there therefore proves the local Kummer assertion over $\mathbf Q_3$ itself.

## 5. Primary pairing on the mixed opposite

We record how to handle the two extra first classes on the mixed reversal, assuming a compatible first construction as in C26/fiveprimary.md. In the orientation $(\sigma,\chi)$, assume the three-dimensional mixed Selmer has basis the torsion $m=t+\alpha$ in the second coordinate and two pure $\chi$ classes $\tau_1,\tau_2$. Assume these two are fixed before the analytic search, unramified off $\Sigma=S\cup Q$, and locally zero at the five outputs. Their restrictions to the group over the line field are independent if an active place of scalar $-\alpha$ is used. Indeed the only possible inflated combination on this sign is $\alpha$, and its ramification excludes the mixed condition there.

The primary entry between these two classes may be prescribed arbitrarily without altering the original lower entries of C26/fiveprimary.md §5. The same cochain calculation there applies to the mixed lattice with $\eta$ replaced by $\tau_1 e_1$, $x$ by $\tau_2 e_1$, and the primitive $\Theta$ now satisfying
$$
                 d\Theta=c\,\tau_1\cup\tau_2,\qquad c\ne0 .
$$
Here $e_1$ is the second coordinate in this orientation. The pairing is the unit first norm; isotropy makes the right side locally zero in cohomology, and the same Brauer and class-group argument gives an unramified-off-$\Sigma$ primitive. In the reference cochain choose an arbitrary lift of the first scalar, zero on its kernel after the signs split. All occurrences at old places are determined by the old data. At an output over the sign field, the two characters vanish locally so the change in the entry is a fixed nonzero multiple of the primitive reading on the square of Frobenius, by the proof there. Vary the positive-output Frobenius by the commutator of two elements killing the line field. Their first readings on $\tau_1,\tau_2$ can be freely prescribed. Thus the alternating determinant gives any desired change. The other lower entries are unchanged since the commutator formulas for those each contain $\alpha$ or $\psi$. Any further test obtained by a third commutator leaves this entry unchanged. These are central variations over fixed fields, compatible with the same abelianized rays.

Prescribe a nonzero value. The mixed opposite pairing then has rank two and radical exactly the torsion. The marked mixed first space is the one-dimensional projection of the mark by assumption. Under the usual finiteness and parity inputs the total free rank is odd, hence at least one, and the sum of the two primary radical dimensions is two, including one torsion. Both primary radicals consist entirely of Kummers. Thus both mixed three-primary Tate–Shafarevich groups are killed by $\lambda$, using the usual identification of the primary radical modulo points with the kernel elements admitting a further division. The marked one is in fact zero since its first space is already exhausted by Kummers.

The compatibility hypotheses of this section are substantive. The calculation does not control the unprojected original class.
