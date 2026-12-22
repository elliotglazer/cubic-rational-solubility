# An index adjustment with both plane directions preserved

C18 application to the single-radical construction of [C14](../C14/scalar-audit.md) and [C15](../C15/positive.md). This result concerns the **isolated integral pair** in the ordered diagonal setting at three. It supplies the negative odd difference of indices without requiring a tame nonsplit prime ramified in the opposition. No assertion is made here about the other local conditions or the terminal twist.

Use the hypotheses and labels of [wild.md](wild.md) with $s$ a nonunit and $y$ integral. Then $p=0$ by the gap and $q=0$ by the diagonal hypothesis $p=\pm q$. Thus $\alpha=0$. We have $\nu(x-y)\ge6$ and $\nu(x-1/2),\nu(y-1/2)\ge5$ by the unit argument there. The character $\beta$ may vanish. Otherwise it is unramified. Let $D_0/\mathbf Q_3$ be the unramified extension of any **odd** degree $d$ divisible by nine, and put $H=D_0(\lambda)$, with $\nu(\lambda)=1$. Both additive characters vanish over $D_0$, so the line action is split. Put $\ell=[4]$. Here $\ell$ remains nonzero since its second log digit is $-1$.

## Local statement

Take the Picard coefficient $c=16$ up to cubes. Then
$$
 C=[c]+[x\bar x]=2\ell-\ell=\ell.
$$
This is a valid local choice of common scalar. The signed graph identifies the scalar coefficient by this class, as in `scalarplane.tex:29–45`. All choices here are from the base field in cube-class notation. In particular $x\bar x$ agrees with $1/4$ modulo cubes, and the known elliptic normalization $(2t)^{-1}$ gives class $\ell$ at $t=1$.

In the three orthogonal evaluation coordinates $e,u_1,u_2$ of `scalardonors.tex:52–66`, the full first Kummer space over $H$ is
$$
          L_H=e\,\mathscr D(0)\ \oplus\
                 u_1\,\mathscr D(\ell)\ \oplus\
                 u_2\,\mathscr D(-\ell).                         \tag{1}
$$
Moreover, $\mathscr D(\ell)=\mathscr D(-\ell)$ is the entire space of unit classes of depth at least two. Thus both plane directions carry the scalar condition, in both grades. With the conventions of `tamebalance.tex:152,385–393`,
$$
           d_{D_0}(E)=0,\qquad d_{D_0}(P)=d-1,\qquad
           \Delta_{D_0}=d_{D_0}(P)-d_{D_0}(E)-d=-1.             \tag{2}
$$

### Proof of the three inclusions

The internal pair gives $u_1\mathscr D(\ell)$ by `scalarplane.tex:90–110`. Explicitly put $T=y+(x-y)t$ for integral $t$. The external factors have constant classes $[y]=[y-1]=\ell$. The effective coefficient is $[c]+2[x-y]+[y]+[y-1]=\ell$. Differences of the resulting evaluations isolate the $u_1$ coordinate and generate the entire elliptic first space.

For the other two axes write $U=2T-1$ and $\delta=x+y-1$. The equation is
$$
       W^3=(U^2-1)((U-\delta)^2-s^6).
$$
Whenever $\nu(U)\le0$, the second factor agrees with $U^2$ modulo cubes since $\nu(\delta)\ge5$ and $\nu(s^6)\ge12$. This remains true over any extension used below. The $u_1$ evaluation is a cube. The other two evaluations are
$$
                    \frac{U^2}{U^2-1},\qquad \frac{U+1}{U-1}
$$
in cube classes. We take traces of point divisors, subtracting the corresponding multiple of infinity. The normalized leading coefficients of these functions at infinity are one.

To obtain $e\mathscr D(0)$ choose $v$ with $v(v-1)$ a cube, $v\ne0,1$ and $\nu(v)\le0$. Allowing just these values suffices since inversion changes the evaluation by a sign and the point equation by a cube factor. Evaluate at both roots $U^2=v$ using their quadratic étale algebra. The $u_2$ evaluations cancel and the product of the middle evaluations is $v^2/(v-1)^2$, of class $[v]$. This gives the required first space.

For $u_2$ use the normalization of the collapsed curve also used in [C14's isolated-pair comparison](../C14/isolated.md), §4. Choose $t\ne0,1$ with $t(t-1)/4$ a cube and $\nu(t)\le0$. Put $r^2=t$ and $U=(r+1)/(r-1)$. If $t$ is a pole, the two linear factors have the same negative valuation and $U$ is a unit. For a unit $t$ with $r\in H$, choose the sign of $r$ to give $\nu(U)\le0$. For a nonsquare unit $t$ its residue is nonsquare and both linear factors are units in the quadratic field. The identity
$$
              U^2(U^2-1)\,\frac{t(t-1)}4=(rU)^3
$$
gives the Picard point after restoring the negligible perturbation. Its middle coordinate is in $\mathscr D(0)$ over the field of the point, since $v=U^2$ gives $v(v-1)$ a cube and $[v]-[v-1]=2[v]$. Its trace therefore stays in $\mathscr D(0)$ over $H$, by compatibility of Kummer evaluation with norm. Subtract the middle contribution already obtained. What remains is $[r]$ in the $u_2$ coordinate, giving $[t]$ upon doubling if $r\in H$, and giving $[-t]=[t]$ upon norm otherwise. Again inversion suffices to treat all elliptic evaluations. This proves the third inclusion. Each of the three spaces has dimension $d+1$, so the inclusions exhaust the dimension $3(d+1)$.

### Computing the indices

In the coordinates of [scalar.md](scalar.md), $\ell$ and $-\ell$ have first digit zero and second digit $-1$ and $1$ respectively. Thus $1+c_2$ is zero or $-1$. The latter is nonsquare for odd $d$. The formula there gives $\mathscr D(\pm\ell)=\{a=0\}$, with both other digits free. Under the sign involution the second digit is fixed and the third trace negated, so the anti-invariant dimension is one. For $\mathscr D(0)$ the formula gives $a\in\mathbf F_3$, $\operatorname{tr}(b)=0$ and unrestrained third trace. The invariant dimension is $d-1$.

Over $D_0$ the middle in grade $B$ uses invariants and the two plane axes anti-invariants. Its local dimension is therefore $(d-1)+2=d+1$, and the scalar local additive dimension is one. Subtracting the respective first-kernel dimensions two and one proves (2). The other grade has the opposite eigenspaces. In particular the scalar inclusions on both $f$ and $g$ hold after descent for either diagonal orientation.

## Incorporation into a degree schedule

This is an additional place with $\alpha=\beta=0$ locally and a line. The mark is literally zero in the ordered coordinates. Take the zero comparison, $y=\gamma=0$ and zero local higher corrections. A correction in the old span of $\alpha,\beta$ is also zero. The local middle first space need not equal the scalar space. Its contribution to the graph has $E_0=T=G$, $\Pi=\Xi=FD$ and no plane defect, as used in C14. The scalar sum test for constructing the initial twist sees no nonzero additive line character here. The constant primitive in the fourth test causes no problem either. Over the local field splitting the line image at degree dividing three it is a cocycle, since $x_\beta=0$ there. Restriction to $D_0$ multiplies its invariant by a multiple of three since $9\mid d$. This is the degree precaution from [C15](../C15/result.md), §1.

For any fixed positive odd $r$ take $r$ copies of this place. Take also two identical large places of `alocal:donors` with arbitrarily large odd residue degree $l$ and zero excess. The total difference is $-r$, while the adjusted elliptic contribution is $-rd/2+l$, as large as needed. Other prescribed sites and the one real place have bounded contribution under the schedule of `scalardonors.tex:394–465`. At three fill remaining degrees by the sign-split extensions of the zero-excess places. One can choose $d$ divisible by the fixed odd base degree of this filler and by nine. The two large places may be unramified enlargements of the same fixed base and have that divisibility as well. The sum of the supplementary degrees above three is odd. Thus retaining the original tangent and sign places with common multiplicity prime to three, the remaining global degree can be an arbitrarily large odd common multiple of the filler degrees and three as at `tamebalance.tex:444–459`. Require enough multiples of three also on the remaining bad-place fillers for the same primitive argument. All the added places at three have zero plane defect. With equal index decrements away from three as there, the final numerical requirements are
$$
                       d_E=1,\qquad d_B=1-r .
$$
The condition that the original data and other supplementary sites contribute zero excess is the sign-split and equal-decrement schedule of the cited argument. Thus arbitrary even nonpositive $d_B$ is available under that schedule in this configuration.

## A positive choice and a balanced plane deficit

The same geometry allows the missing-direction adjustment of [balance.md](balance.md) **without a tame opposition assumption**, under the isolated integral pair hypotheses here. This variant is for the paired construction, where [both first divisions are ordered](two-points.md). The possible final $W$ shift by a multiple of $\tau$ on the sign group vanishes under additive projection here. It does not retain every pure $g$ correction.

Take any common coefficient class $C$ represented over the unramified field $D_0$ above, and write $B=C-\ell$. Recall that $[c]=C+\ell$ and hence $[c/16]=B$. Then
$$
       L_H=e\mathscr D(B)\oplus
                  u_1\mathscr D(C)\oplus u_2\mathscr D(-C).       \tag{3}
$$
The internal disk gives $u_1\mathscr D(C)$ as before. The collapsed equation on the other disks now requires $B\,U^2(U^2-1)$ to be a cube, writing $B$ multiplicatively just for the point equation. For $v=U^2$, take the two roots and sum their evaluations as above. The middle class is now $2[v]-2[v-1]=[v]-B$. Taking $v$ sufficiently close to one with $B v(v-1)$ a cube recovers $-B$ and gives the full first summand. To obtain the last summand use exactly the identity with $r,U,t$ above. The new requirement is that $t(t-1)/(4B)$ be a cube, so the elliptic coefficient is $-\ell-B=-C$. The middle value $[v]-[v-1]=2[v]+B$ is still in $\mathscr D(B)$, also over the possible quadratic field. Subtracting the middle norm gives the same last-axis argument. This proves (3) by dimension.

Let $a,a',m$ be the anti-invariant dimensions of $\mathscr D(C),\mathscr D(-C),\mathscr D(B)$ respectively. The middle invariant dimension is $d+1-m$, so
$$
              d_E=a-1,\qquad
              d_B=d-1-m+a+a',\qquad\Delta=a'-m .
$$
Choose $d=9$ for both places and take the following unit coefficients.

| $C$ in additive notation | $a$ | $a'$ | $m$ | $\Delta$ | missing plane dimension |
|---|---:|---:|---:|---:|---:|
| $0$ | 2 | 2 | 1 | 1 | 0 |
| $[1-3[k_0]]$ as below | 2 | 1 | 2 | $-1$ | 1 |

Indeed the three second log digits in [scalar.md](scalar.md) are $k_0,-k_0,k_0+1$, since $\ell$ has digit $-1$. The anti-invariant dimension of each elliptic space is one plus the indicator that one plus its second digit is a nonzero square. For the first row $k_0=0$, giving the displayed entries since $-1$ is nonsquare. For the second choose $1+k_0$ a nonzero square and $1-k_0$ nonsquare by the parametrization in [unit.md](unit.md). Then $k_0-1$ is a nonzero square. The full additive scalar condition is on $u_1$, and the smaller condition on $u_2$ is its last unit line. Thus this place has one missing dimension on $u_2$ and no plane projection outside the scalar plane. Both places have $\alpha=\beta=0$, so the zero comparison and prescribed zero higher letters apply.

Together each pair reduces $p-z$ by one with zero total excess and no extra projected input. The adjusted elliptic sum need not be positive here. Use the large neutral places of $\texttt{alocal:donors}$ as above to increase it before equal negative decrements. The cost of the section on the missing axis is its $u_2$ coordinate. It is nonzero on the diagonal $f$ of any coupled $f$-input, while a separate rank check is needed for combinations of exceptional inputs. Thus the calculation supplies the count rather than asserting the graph rank. The two places at three have combined degree $18$. A sign-split filler of degree $18$ is available by taking $H$ and coefficient zero in (3), giving both scalar plane rows and a full direct middle over the split field. Use an odd number of large odd neutral places of degree divisible by nine when the supplementary degree at three is required to be odd.
