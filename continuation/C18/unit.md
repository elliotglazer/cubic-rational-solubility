# One missing plane direction over the cyclotomic extension at three

C18, 22 December 2026. This sharpens the field schedule of [outer.md](outer.md). It supersedes the multi-input approach there for two close pairs. The coefficient for ramification index three was found in C15's `unit9.py`. The argument below proves the exact spaces over **every odd residue degree** and allows the residue degree to be a large multiple of three. The one-dimensional difference concerns the full local defect $z$, before subtracting any other local inputs.

## Local formula

Put $H=\mathbf Q_3(\zeta_9)H_0$ with $H_0/\mathbf Q_3$ unramified of odd degree $l$. Let $D_0$ be the fixed field of the involution negating $\pi=\zeta_9-\zeta_9^{-1}$ and fixing $H_0$, so $H=D_0(\zeta)$, and $D_0$ has ramification index three and residue degree $l$. Write $k=\mathbf F_{3^l}$ and normalize depth by $v(\pi)=1$. For an elliptic coefficient $C$ use $\mathscr D(C)$ over $H$ as in [scalar.md](scalar.md) and $D(C)=\mathscr D(C)^-$ for the anti-invariant part in cube classes. A minus sign in a superscript denotes this eigenspace. Denote the image of $1+\pi^j\mathcal O_H$ in cube classes by $\mathcal U_j$.

For $\epsilon=\pm1$ set
$$
               C_\epsilon=(1+\pi^4)^\epsilon .
$$
Then
$$
\begin{split}
 D(C_{-1})&=\mathcal U_7^-,\\
 D(C_1)&=\{x\in\mathcal U_7^-:\operatorname{tr}(\operatorname{gr}_7 x)=0\}.
\end{split}                                                        \tag{1}
$$
Here $\operatorname{gr}_7$ reads the coefficient of $\pi^7$ in a unit representative at depth seven, and $\operatorname{tr}:k\to\mathbf F_3$. The dimensions are $l+1$ and $l$. In particular they are nested with codimension one.

### The filtration

The identity $(\pi^3+3\pi)^2=-3$ gives $3=-\pi^6\bmod\pi^{10}$. Cubing on principal units of depth greater than three is an isomorphism onto the units six grades deeper, by logarithms. At depth three of the input it has leading output $w^3-w$ at depth nine. At input depths one and two it starts respectively at depths three and six, with bijective cubing on the residue field. Thus $\mathcal U_7$ has grades $k,k,\mathbf F_3$ at depths $7,8,9$ with signs $-,+,-$ respectively. The last line is the unramified line. It belongs to every $\mathscr D(C_\epsilon)$ because unit coefficients have only unit evaluations by the valuation argument in [scalar.md](scalar.md) and the first space is Lagrangian. Directly it occurs by taking $z$ of depth three and solving near $t=1$ in the equation $z^3=C_\epsilon t(t-1)$. The leading residue of $t-1$ there varies over $k^\times$ by residual cubing.

Write $P^-=(1-\iota)/2$ for the anti-invariant projector. We will show that every evaluation has anti-invariant part of depth at least seven, with grade in
$$
                           \{w-\epsilon w^3:w\in k\}.           \tag{2}
$$
We use unramified lifts of residue digits, denoting Teichmüller lifts by brackets in the expansions. All carries between unramified lifts cost at least six grades. The anti-invariant projection kills any unit in $D_0$ and retains the leading odd digit of a representative that has only even lower digits. The scalar coefficient itself is invariant. It suffices to treat integral $t$ by inversion, since $t\mapsto1/t$ changes $t(t-1)$ by a cube factor and negates its evaluation. A residue zero is reduced to residue one by $t\mapsto1-t$, since the two evaluations sum to the negative of the invariant coefficient class. The branch evaluations contribute invariant classes only.

### Residue one supplies every required grade

Write $t=1+s$, $z=\pi w'$ with $w'$ integral of residue $w$. Then $r=z^3/C_\epsilon$ and $s+s^2=r$. To precision $\pi^8$ this gives
$$
 t=1+\pi^3[w]^3+\pi^6 A-\epsilon\pi^7[w]^3
                                     \pmod{\pi^8},
$$
where $A$ is an unramified lift. Indeed the next digit of $w'$ in its cube contributes first at depth six in $r$. Divide by $(1+\pi[w])^3=1+\pi^3[w]^3-\pi^7[w]\bmod\pi^8$. The depth-six term is invariant and the anti-invariant leading digit is precisely $w-\epsilon w^3$. Every $w$ occurs by the unit derivative at $s=0$.

### Other nonsingular residues

For $x=\bar t\notin\{0,1,-1\}$, put $B=x/(x-1)$ and $A=1+B\ne0$. Normalize $z$ by its Teichmüller residue, with first digit $r$ after normalization. The first two digits of $t/[x]$ vanish by the unit derivative. The fifth digit also vanishes, since no term of that degree occurs in the cube, the coefficient or a product of two perturbations of depth at least three. Write
$$
       t/[x]=1+\pi^3[a]+\pi^4[b]+\pi^6[c]+\pi^7[d]
                                                  \pmod{\pi^8}.
$$
Comparing depths three, four and seven gives
$$
             Aa=r^3,\qquad Ab=-\epsilon,\qquad
             A d+2B ab+\epsilon A a=-r .
$$
Indeed the correction between $[x]-1$ and $[x-1]$ starts at depth six and has no contribution at the indicated depths. The depth-seven term of the normalized cube is $-r$. Dividing $t/[x]$ by $(1+\pi[a^{1/3}])^3$ leaves only even digits below depth seven. The remaining odd digit is
$$
 d+a^{1/3}-ab
    =\big(1-A^{-2/3}\big)a^{1/3}
       -\epsilon\big(1-A^{-2}\big)a,
$$
using $2B+A=1$ in $k$. This is again of the form (2).

### The critical residue

Let $x=-1$, so $\bar z=-1$. Put $V=2t-1$. We have
$$
                       V^2=1+4z^3/C_\epsilon .
$$
The first digit of $-z$ must be zero, since otherwise the right hand side has depth three. Put $-z=1+\pi^2[v]+\pi^3[w]+O(\pi^4)$. The right hand side has leading term $\epsilon\pi^4$, so only $\epsilon=1$ is possible since $-1$ is nonsquare in $k$. Through depth nine the right hand side consists of even terms at depths four, six and eight and the single odd term $\pi^9(w-w^3)$. This follows by cubing the displayed expansion and using $4=1-\pi^6\bmod\pi^{10}$. The square root $V$ therefore has only even digits below depth seven and its odd digit at depth seven is $\pm(w-w^3)/2$. In $t=(1+V)/2$ the leading odd coefficient relative to the invariant constant is the same. Its trace is zero.

Together the three cases prove (2) and its attainment. For $\epsilon=1$ the image in (2) is the trace kernel, and for $\epsilon=-1$ it is all of $k$ since $-1$ is nonsquare. Adding the already available last unit line proves (1).

### Freedom in the coefficient

The same proof gives a family. For any $C\in D_0$ with $C=1+\pi^4[a]+O(\pi^6)$ and $a\ne0$, replace $\epsilon$ by $a$ in (2). The higher coefficient digits are even, so do not affect the three compared digits at nonsingular residues or the odd digit of $V^2$ at the critical residue. In that last calculation the leading square root is now $b\pi^2$ with $b^2=a$. Its odd digit becomes $(w-w^3)/(2b)$, which lies in the required image since
$$
                 b(w'-a(w')^3)=bw'-(bw')^3.
$$
Thus for nonsquare $a$ one gets all of $\mathcal U_7^-$, and for square $a$ the hyperplane cut out by $\operatorname{tr}(b\,\operatorname{gr}_7 x)=0$. Inversion replaces $a$ by $-a$. In particular, by taking $a=-b^2$, one can choose **any** hyperplane containing $\mathcal U_9$ as the smaller space in (1), by nondegeneracy of the trace pairing.

### Freedom in the field

In fact let $D_0/\mathbf Q_3$ be **any** field of ramification index three and odd residue degree $l$, and $H=D_0(\lambda)$ with $\lambda^2=-3$. A uniformizer $u$ of $D_0$ gives the anti-invariant uniformizer $\pi_0=\lambda/u$ of $H$. Multiply $\pi_0$ by an unramified unit so that $\lambda/\pi^3$ has residue one. This is possible by bijectivity of residual cubing. This ratio is invariant, so it is one to depth at least two, giving $3=-\pi^6\bmod\pi^8$. This precision is sufficient in all the preceding computations. In the critical-residue calculation the possible correction at depth eight in $4=1+3$ affects only the even digits of $V^2$ and the coefficient at depth nine in $3$ is zero by invariance. The same statements (1) and (2) therefore hold in these fields with the normalized uniformizer.

## Application to the deep ordered pair

Assume $x,y$ are normalized with $x=1-\bar y$, and $y,x-1$ have depth strictly greater than three over $K=\mathbf Q_3(\zeta)$ in the depth giving $\lambda$ value one. Suppose the degree-nine line group is $A$ as in `aone:action`. Both $\alpha,\beta$ come from additive characters over $\mathbf Q_3$, so their restrictions to $K$ are in the span of $[\zeta]$ and the last unit line. Taking **$l=9$** above kills both by adjoining $\zeta_9$ and the unramified cubic. Thus $D_0$ already splits all lines, by restriction and corestriction. Its degree is 27 and the original local line field has degree at most nine, giving the extra factor three needed to kill the constant primitive on the line field. The difference classes $[x],[y-1]$ are zero by depth, and $[y], [x-1]$ are multiples of the additive first direction and thus zero over $H$. The normalization has $[x\bar x]=0$. Choose the common local coefficient $C=C_{-1}$, which is in $D_0$.

For clarity the decomposition of `scalarkummer:ramified` in this case is
$$
            L_H=e\,\mathscr D(C)\oplus f\,\mathscr D(C)
                                      \oplus g\,\mathscr D(C^{-1})     \tag{3}
$$
when $g$ is external, the difference of the sums on the two close pairs. Indeed the two internal disks at $(0,y),(1,x)$ give the first spaces $\mathscr D(C)$ since every label difference is a cube. The complementary factors vary at relative depth greater than nine over $H$, hence by cubes. For the external direction set $T=1/v$ with $v$ integral and $1-v$ a unit. The required point equation is equivalent to $C^{-1}v(v-1)$ being a cube, using $CT^2(T-1)^2$ modulo cubes. The first differences inside each pair are zero and the outer coordinate is a nonzero multiple of $[1-v]$. These evaluations generate $\mathscr D(C^{-1})$ since approaching $v=0$ and using inversion and interchange of the two branches recovers all evaluations, allowing the coefficient class. The latter is available independently by division of the $g$-kernel point since the normalized first digit is zero. The three inclusions exhaust the local dimension. For the other diagonal orientation one interchanges $f,g$ in (3).

The same proof treats gaps of depth exactly three over $K$ after the following adjustment. Every depth-three principal unit from $K$ becomes a cube over $H$ by the unramified cubic extension. Hence $[x]=[y-1]=0$ over $H$. As $[x/y]$ and $[x/(x-1)]$ both vanish over the line splitting field, all label differences are again cubes there, using also $x-y=s^3$. In any of the three disks the perturbing factors are principal units of depth at least nine. For parameters with residue in $\mathbf F_3$, replace the parameter by its residue lift from $K$ in these factors, at a cost of depth greater than nine. Thus the last unit line is separately obtained on every axis by parameters near the branches, using the point equation with $z$ of depth three as above. When the parameter residue is outside $\mathbf F_3$, one can change the parameter at depth nine to match the perturbed point equation by the unit derivative. At infinity one uses the squared version of the elliptic product, with the same unit derivative since the product is a unit. The evaluation errors are at most the last unit line, already present on all axes. This is the adjustment used in `alocal.tex:601–629`.

For the external $g$ orientation, descend (3) using the invariant part on $e$ and the anti-invariant parts on $f,g$. The scalar anti-invariant dimension is $l+1$, its invariant dimension is $2l$, and the anti-invariant dimension on $g$ is $l$. Consequently
$$
   d_{D_0}(E)=l,\quad
   d_{D_0}(P)=4l-1,\quad
   \Delta_{D_0}=-1,\quad h=0,\quad z=1.                         \tag{4}
$$
Indeed $gD(C^{-1})\subset gD(C)$ with codimension one and the other axis has equality. Thus the full plane projection is contained in $FD$, so there is no projected input outside $FD$, and its missing direction in $FD$ is exactly one. The mark vanishes locally, and one can take the comparison and auxiliary additive and odd inputs zero there. This does not give the inclusion $gD(C)\subset L_B$. It supplies the precise smaller configuration needed for an argument that can handle one missing direction.

For the nonzero last letter required by [C15's ordered construction](../C15/g-defect.md), take the anti-invariant projection of the residue-one evaluation above with $\operatorname{tr}(w)\ne0$. Its seventh digit has trace $2\operatorname{tr}(w)\ne0$. This gives $z_*\in D(C)\setminus D(C^{-1})$, and multiplication by $\lambda$ of its local scalar point gives a lift over the zero odd letter with this prescribed last letter. For a concrete choice at $l=9$, let $a^3-a=1$, $u^3-u=a^2$ in the residue field. The two successive cubic extensions follow from the nonzero trace of the right hand side at each step. In each step the relative trace of the square of a root is $-1$ by summing over translates by $\mathbf F_3$. Hence $w=a^2u^2$ has absolute trace one. For the family with leading coefficient $-b^2$ instead use $w=b^{-1}a^2u^2$ in the same evaluation.

For the field schedule use one such place and a pair of large positive adjusted elliptic places of `alocal:donors` with zero excess. The adjusted elliptic contribution of this place is $-l/2$. Take the other two degrees divisible by $3l$ and their combined adjusted elliptic contribution arbitrarily large, by unramified enlargement. Use sign-split fillers over $H$ with common coefficient class zero and no plane defects by the same three-disk argument. They have degree $6l$. Matching local degrees as in [outer.md](outer.md) gives an odd global degree prime to three and numerical targets $d_E=1$, $d_B=0$ after equal decrements. No extra rank-one tame input or reciprocity restriction on the local additive characters is required for this schedule.

## A second construction when the additive characters are unramified

One can instead use ramification index one and odd unramified degree $l$ divisible by nine. Then $H=D_0K$ splits the lines, and take $C=1-3[k_0]$ with $k_0\in k$ such that $1+k_0$ is a nonzero square and $1-k_0$ is nonsquare. There are $(3^l-3)/4$ such choices. For instance, as observed independently by C29, take $s=(w-w^{-1})/2$, $t=(w+w^{-1})/2$ with $w\ne0,\pm1$, and $k_0=s^2-1$. Then $1-k_0=-t^2$. Each choice has four preimages, corresponding to the two signs of each of $s,t$. Formula (3) of [scalar.md](scalar.md) gives additive dimensions two and one with the second space contained in the first. Here $d_{D_0}(E)=1$, $d_{D_0}(P)=l$ and again $\Delta_{D_0}=-1,\ h=0,\ z=1$.

## The pole case with both plane directions preserved

In the ordered diagonal model of `alocal:beta`, suppose $y$ has a pole. Normalize $s$ as in [wild.md](wild.md). The pole depth $m$ is positive odd, and $m=1$ is excluded. For a unit $s$ this is the norm calculation of `scalarplane.tex:191–196`. For a nonunit $s$, one would have $[x/y]=0$ but $[x/(x-1)]$ ramified, contrary to the diagonal hypothesis. Thus $m\ge3$, both $p,q$ are unramified, and $\beta$ is unramified by `alocal:beta`.

Let $H_0/\mathbf Q_3$ be unramified of degree $l=9$. Over $H_0K$ the classes of $x,y,x-1,y-1$ coincide, since $p,q$ vanish and $[y\bar y]=[x\bar x]$. Thus the common class is represented by $r=(y\bar y)^2\in\mathbf Q_3^\times$. If $r$ is a noncube, take $D_0=H_0(\sqrt[3]r)$. The cubic over $\mathbf Q_3$ is totally ramified since an unramified cubic would be normal and contain the cube roots of unity, impossible by its odd degree. If $r$ is a cube use $D_0=H_0(\sqrt[3]3)$. In both cases $D_0$ has ramification index three, and all label differences become cubes over $H=D_0 K$.

With $\pi$ normalized as above choose $C=1+\pi^4$ in $D_0$. Rescale the coordinate by $T/y$, obtaining close pairs $(0,1/y),(1,1+s^3/y)$ with both gaps of depth at least nine in $H$. Coefficients stay in the same cube class. The argument for (3), including the boundary adjustment, now places the two copies of $\mathscr D(C)$ on the **two original pair axes**, hence on their whole plane, and $\mathscr D(C^{-1})$ on the middle axis. The scalar anti-invariant dimension is $l$ and the invariant middle dimension is $2l$. Thus
$$
   d_{D_0}(E)=l-1,\qquad d_{D_0}(P)=4l-2,
   \qquad \Delta_{D_0}=-1,\qquad h=z=0.
$$
This gives a unit-coefficient version of the pole rows of `scalardonors:main`. As in [donor.md](donor.md), any odd number $r'$ of such places permits the targets $d_E=1,d_B=1-r'$ with no plane defects here, using paired positive places, split fillers and equal index decrements. The fixed degree $27$ suffices for the extra factor of three on the local line field, and the split fillers here may have degree $54$ by taking $H$ and coefficient class zero.

## Checks

The script `python3 -B check_donor.py` computes the two predicted subspaces of grades seven and nine for $l=3$ and compares them with full-rank point samples from C15's `unit9.py` at seeds 1, 19 and 83. Both full dimensions are ten. The two anti-invariant spaces have dimensions four and three and agree with the predicted spaces, including containment. A further run over all 26 nonzero leading coefficients, each with an additional even digit, confirms the formula and produces exactly 13 hyperplanes. The proof of (1) uses no random sampling.
