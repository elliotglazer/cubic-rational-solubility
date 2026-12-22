# Higher mixed derivatives and parity in the nonzero scalar case

Note, 21 December 2026. Continue **fano-derivative.md**, **fano-middle-interpolation.md** and **fano-middle-brauer.md**, with their assumptions on the initial twist, the full elementary group, the independent sign, the middle matrix algebra and the finiteness of the three-primary Tate–Shafarevich groups. Here $p=\pm1$, $B=pI$, $\theta=0$, $w=p u+v$, $l=p u-v$, $W=E+\langle l\rangle$, and $f$ denotes the first digit on the neighbor. This note proves a mixed entry and isolates the input on **other** jets still needed. It is not an unconditional claim to have controlled all higher layers.

## 1. Conventions for the derived pairing

Let $A_+=J'$ and $A_-=J'^\chi$, and let $\lambda$ interchange these varieties with reverse composition $-3$. On the first-isogeny Selmer in either sign (source $A_i$), take the quotient by the actual torsion Kummers, using as representatives the gauge complement at the same protected inert gauge as before. For $r\ge2$ let $C_{i,r}$ be the subspace of this complement consisting of classes lifting through the Selmer group for $\lambda^{r-1}$ with source $A_{(-1)^{r-2}i}$. The first quotient is $C_{i,2}=C_i$. Write $a$ for the image of a class $x$ in $\Sha(A_i)$, and choose a lift $\widetilde a\in\Sha(A_{(-1)^r i})$ with $\lambda^{r-2}\widetilde a=a$. Existence of a lift in this sense is equivalent to the stated Selmer lift, by the Kummer sequences and correction by a global Kummer at the fixed target $A_{-i}$. Torsion Kummers lift arbitrarily far.

For $x\in C_{i,r}$ and $y\in C_{(-1)^r i,r}$ with image $b$, put
$$
                    d_r(x,y)=\langle\widetilde a,b\rangle .
$$
Its sign upon exchanging the two arguments is $(-1)^{r-1}$ by the skew adjoint of $\lambda$. Independence follows by writing $b=\lambda^{r-2}\widetilde b$. Both radicals are the next $C_{i,r+1}$ in the appropriate sign. Indeed the images of the second argument are exactly $\ker\lambda\cap\operatorname{im}\lambda^{r-2}$, whose perpendicular is $\operatorname{im}\lambda+\ker\lambda^{r-2}$ by perfect pairings. This criterion on $\widetilde a$ says precisely $a\in\operatorname{im}\lambda^{r-1}$. In particular, once the two dimensions are $(1,0)$ and the remaining positive line has been identified, every subsequent pairing is zero on it by alternation or lack of an opposite test. This line is global Kummer by finiteness.

The cochain formula for $d_r$ uses a global lift of a chosen $(r-1)$-layer Selmer cocycle by one more layer, its defect paired with the residual $y$ and actual local Kummer lifts. This follows from the same finite-isogeny formula as in **fano-secondary.md** §1: the kernel for this one-layer passage is the first kernel in the opposite grade to $y$, with dual the residual module of $y$. Mapping to the Weil–Châtelet groups identifies this pairing with the stated Cassels–Tate value. As elsewhere the overall nonzero scalar can be normalized coherently and only nonvanishing matters here.

## 2. Old local splitting and parity

Suppose an orthogonal lift of the decomposition
$$
                      M'=\chi\langle w\rangle\ \perp\ W
$$
is stable modulo $\lambda^h$ for $h\ge2$. We also suppose at the originally protected places the Kummer conditions split on these two summands at each layer through $\lambda^{h-1}$, in both signs. This is an **additional local hypothesis**. At the remaining good places it holds automatically. At a good place before scalar ramification, away from three, it holds for the unramified condition. After scalar ramification the inertia-fixed primary torsion is the first kernel. Division of a rational such point represented by $m/\lambda$ uses $m/\lambda^{r+1}$ in layer $r$, so the conditions split for $r\le h-1$. The same local formula gives the normalized residues previously used, including at negative-sign places using the appropriate invariant points.

For the Euler computation we may first assume **every original old completion contains $\mu_3$**. After the quadratic extension used for the tangent directions, take a second quadratic extension locally adjoining $\mu_3$ at all those old places, splitting at places where it is already present, and disjoint from all fixed finite global data, by weak approximation with one extra ramification requirement. Use the prescribed tangent data by base change. All local Brauer sums are multiplied by two, so the same ray construction applies. Both extensions are taken before the initial auxiliary prime choices. The hypothesis about the old Kummer conditions is on the resulting data. If the projected decomposition was checked only before this further extension one must recheck those conditions over the larger completions.

By the first-layer splitting the two residual $W$ conditions are exact duals, and likewise on $w$. For $W$, Poitou–Tate gives even Euler difference between the two Selmers:
* At a nonarchimedean place containing $\mu_3$ the two conditions identify and are self-annihilating. For the rank-four module the term $\dim\mathcal L-\dim H^0$ is zero away from three and $2[k_v:\mathbf Q_3]$ over three. At a complex place the term is $-4$.
* At any additional inert good place with scalar ramification, the positive $W$ condition has dimension one, given by the $l$ residue, with $\dim H^0=3$ on $E$. The contribution is $-2$. Other unramified places have zero contribution.
* The global invariant correction in Poitou–Tate and the removal of the torsion Kummers both involve the difference of the two invariant dimensions, $3$ and $1$. Each correction is even.

In the $w$ system, the negative Selmer can be made zero by the inert tests as before. On the positive system the residual class
$$
                             s=d_* w
$$
is Selmer by projection of the neighbor marker $x_*=(Na,d_*u)$ and multiplication by a unit. It lies in the gauge complement and is nonzero by an axis with $N_i\ne0$. Every extra negative-sign scalar ramification at a previous good unramified prime contributes one to the Euler difference on the $w$ system. Thus use an inert identity-line prime with trivial ray reading and zero marker increment if required to ensure odd dimension of the positive $w$ complement. This preserves all earlier requirements. Inert inverse pairs and the line-split zero-output operations of the companions preserve this parity. From now on write $Z_w$ for the positive $w$ complement.

## 3. Primary preparation for $h\ge3$

The $w$ and $W$ parts are orthogonal also for $d_r$ when $r<h$. Indeed the cochains lift in their respective summands by the assumed splitting of the module through $\lambda^h$ and of the Selmer conditions through $\lambda^{h-1}$. For $d_r$ the defect in layer $r$ stays in its summand and local lifts at that layer can be taken in the same summand, so there are no cross contributions. The resulting filtrations continue to split over this range. Use the orthogonal lifted lattice for this calculation, replacing a chosen lift by a cohomologous cocycle if necessary. The local preimage and coboundary conditions split as well.

Write $\mu=x_*-(2p)^{-1}s$, so $\mu$ is the positive pure $W$ mark. In particular after arranging the marked primary row on $H$ as in the companions both $s$ and $\mu$ have zero row there, since both belong to $H$. Let $y$ be one designated newly grown pure middle class, in grade $(-1)^h$, with zero old localization, as will be constructed in §4. We can arrange
$$
 \begin{array}{c|cc}
             & C_{+,3}& C_{-,3} \\ \hline
 h \text{ even}&\langle s,\mu,y\rangle&0\\
 h \text{ odd}&\langle s,\mu\rangle&\langle y\rangle .
 \end{array}                                                     \tag{1}
$$

Here are details, including how to avoid an unanticipated second parity constraint. Insert the $n$ inert inverse pairs and the classes $Y'_j$ in the $W$ component as in **fano-derivative.md** §6. The positive pure $l$ subspace $Z_l$ in the gauge complement has bounded dimension, by the same scalar argument as there.

Use the derivative growth with the sign choice specified in §4 below and ordinary pure middle growth and observations, all in one preparation. Keep the $Y'_j$ in $W$ and all hidden and scalar spaces transported, as in **fano-derivative.md**. The growth adds one mobile class per grade per block. Since the $W$ Euler difference is even we can achieve both $W$ dimensions even for even $h$, and both odd for odd $h$, with arbitrarily large complements in either case. Use the marked-row argument on $H$ from the companions and then the scalar alternating changes (16) of **fano-middle-interpolation.md**. All these terminal changes are specifications within the same terminal operation.

One detail matters here. For even $h$ the designated pure $E$ member $y_0$ might have nonzero primary entries against $Z_l$. We permit it to be replaced by a member $y$ of the mobile $W$ space in the same grade, counted together with the $Y'_j$, keeping a prescribed nonzero value of the linear functional
$$
                     \mathcal F(y)=d_h(s,y).                    \tag{2}
$$
For this notation before the higher layers have been solved, use the **mixed local formula** of §4 on first-layer $W$ classes. It gives a linear functional fixed by terminal changes, and will agree with the derived entry when the arguments survive. In particular $\mathcal F(y_0)\ne0$ will be arranged by §4. For odd $h$ take $y=y_0$ directly since the entire negative $W$ complement is mobile.

Indeed, on the positive scalar space $Z_w/\langle s\rangle$ all alternating forms are added by a uniform random choice of $\omega$ in (16) of the companion: the $w$ characters modulo $d_*$ are independent there and $\beta(w,w)\ne0$. The dimension of this space is even, so the probability of a nonsingular result is bounded below by the positive product $\prod_{j\ge1}(1-3^{1-2j})$.

At the same time the entries of $Z_l$ against $n-1$ chosen $Y'_j$ receive a uniform rectangular matrix by (7) of that note. Thus the probability that some nonzero linear combination of the $Z_l$ rows vanishes on those columns, or agrees there with $\mathcal F$ in the even case, is at most $2\cdot3^{\dim Z_l-(n-1)}$. No independence between the two random matrices is needed. For $n$ sufficiently large we have a choice meeting both requirements. The full $\mathcal F$ on the positive mobile space in the even case is nonzero by $y_0$, so it is outside the span of the rows of $Z_l$. Consequently we may choose $y$ as stated annihilating all of $Z_l$. A replacement by a combination of mobile classes retains private $E$ readings.

The rows on $Z_l$ against the kernel of $\mathcal F$ are independent in this case. In both cases complete the remaining hidden-to-mobile and mobile-to-mobile $W$ entries by private $E$ readings, leaving $\mu$ and the selected $y$ radical. In detail, the only hidden space of positive $W$ not detected by its matrix $X$ is $Z_l$. Pair all additional hidden vectors outside $\langle\mu\rangle+Z_l$ independently against the available mobile columns modulo the previous rows, omitting $y$ if positive, then use mobile-mobile freedom for nonsingular completion as in §10 of **fano-middle-interpolation.md**. The prescribed parities are exactly those required. On the negative side choose any alternating form with radical zero or $\langle y\rangle$ as appropriate. This gives (1).

## 4. The first mixed entry

Use a sign-adapted lift of $w$ generating the desired invariant line modulo $\lambda^h$ and its orthogonal integral complement. One can work at finite precision, using a negative involution as in **fano-derivative.md** §1 and averaging before taking the complement. Over $G_K$ put
$$
       D(g)=\lambda^{-h}\operatorname{pr}_W R_g(w)\pmod\lambda,\qquad
                       D_E(g)=\operatorname{pr}_E D(g).
$$
This is additive by the splitting and trivial residual action, unchanged by scalar twist. The sign on $D_E$ is $(-1)^{h+1}$, since the source $w$ is negative and the middle target positive. We assume one of
$$
\begin{array}{ll}
 h\text{ even}:& D_E|_{G_L}\ne (A-c I)r\text{ for every fixed }r\in E,\\
 h\text{ odd}:&D_E|_{G_L}\ne0.
\end{array}                                                       \tag{3}
$$

For $s$ at depth $h$ use a pure $w$ lift through $\lambda^{h-1}$. It exists because in lower degrees the $w$ filtration has only $s$ in the positive grade and zero in the negative grade after the primary, so all further lower pairings are zero by §1. The $W$ lifts do not intervene by orthogonality through $d_{h-1}$. In computing $d_h$ against a $W$ test the global lift through $\lambda^h$ can still be taken in $w$ by the representation hypothesis, with defect in that line. Thus its cup with the test vanishes identically and one takes zero global primitive. Locally the $W$ component of the last-layer correction depends only on $s$ and on the local test, not on which lift in $w$ was used.

For the last assertion, a difference of two such local lifts has residual zero, so after a coboundary in $w$ it is $\lambda$ times a class through $\lambda^{h-2}$. That class is locally Kummer by the preimage property and can lift one further layer locally, projecting onto the $w$ component by the local splitting through $\lambda^{h-1}$. Multiplying back by $\lambda$ makes the difference through $\lambda^h$ an actual local lift still in $w$. Any remaining ambiguity in the top component is a local Kummer and pairs trivially with all the tests in question. The same argument treats local choices without any use of deeper global liftability. This proves the claimed well-defined local functional (2) even on unsolved first-layer $W$ tests. It is unchanged by further twists locally cubic at these places, since the identifications there commute with the decomposition, and by adding places where both classes are literally zero.

At a fresh ramified split site, use actual local torsion and its division by $\lambda^h$ to compute the entry. For the residual $w$ coefficient $m_s$ the division uses $m_s w/\lambda^{h+1}$. Its $W$ digit in the top layer is $m_s D(\mathrm{Fr})$ unramified. Indeed the lower mixed digits vanish and the scalar inertia has no off-diagonal part. Thus for a new pure $E$ test $y_0$ in grade $(-1)^h$ with zero localizations at all old places the functional (2) is exactly
$$
                c_h\sum_i m_{y_0,i}^t D_E(\mathrm{Fr}_i)m_{s,i}.
                                                                  \tag{4}
$$
Here $c_h$ is a fixed nonzero unit in the chosen convention. The conjugation signs agree as in **fano-derivative.md** §2: the $w$ residue has positive sign and the $E$ test residue sign is $(-1)^{h+1}$, the same as $D_E$.

Repeat §§3–5 of **fano-derivative.md**, with the triangular derivative from $w_+$ to $E_{-(-1)^h}$. For even $h$ the ordinary evaluations in these two slots have the same sign. For odd $h$ they have different signs, so **any** complementary graph stable under the sign element would have to be the zero graph. Thus (3) is precisely enough to get a relation word with nonzero derivative in both cases. The designated growth block is singular on $E_{-(-1)^h}$, so that its lower kernel is in the desired grade and its paired upper kernel in the opposite grade. Take the first input reading to be a protected normalized axis inertia on which $d_*$ is nonzero. The formula for (4) on the two kernel and input coordinates is unchanged, including the transpose on the lower half. It makes $\mathcal F(y_0)\ne0$. This assertion uses the local functional, which is already defined before arranging the primary.

For odd $h$ we cannot demand $\xi=0$ on each symbol separately, since $D_E$ itself is sign-positive. Instead retain the fixed-row calculation as follows. Take all test types and the gauge inertia with zero $\xi$ as before, and allow arbitrary $\xi$ on derivative symbol types only. At the physical split places the needed cancellation is
$$
                           \sum_i\xi_i m_{d_*,i}^2=0 .             \tag{5}
$$
Here the marker continuation has only $u$ residues in its plane component, with coefficient $m_{d_*,i}$, and $Na$ at these sites is zero. Equation (5) follows by the same physical doubling and congruence computation as for (4), applied now twice to the scalar input. Both inputs have zero gauge value. The result is insertion of $\xi$ on the individual symbol edges of the linearized matrix. Each such edge connects its upper and lower halves, whereas the solution on the ordinary scalar system is supported on its upper half only, even on the linearizing coordinates. Every insertion is therefore zero.

This proves (5) for each derivative block. Other growth and observation blocks can use zero $\xi$ on every digit type as before. Thus the sum in (9) of **fano-middle-brauer.md** still vanishes and the hidden marked row is valid.

## 5. Exactly what remains in the higher argument

Suppose the available neutral higher variations keep the residual classes and the calculated lower entries and permit a prescribed value of
$$
                            d_r(\mu,y)
$$
whenever the signs match, successively for $3\le r\le h$. They must preserve (2); twists locally cubic at old places, supported only at places where both arguments of (2) are zero, accomplish this. No higher variation of the scalar line is required. For $r<h$ set the stated entry to zero when present. The pure $w$ entries against $W$ vanish automatically below $h$. The positive pure $w$ line has no same-sign partner and the negative pure $w$ space is zero. By the sign of the transpose all other entries between the surviving lines are consequently zero: for even $r$ the pairing on each grade is alternating, and for odd $r$ it is between opposite grades. Hence (1) remains true until depth $h$.

At depth $h$ the entry $d_h(s,y)=\mathcal F(y)$ is nonzero. Choose
$$
                     d_h(\mu,y)=-(2p)^{-1}\mathcal F(y).
$$
If $h$ is even the other possible entry $d_h(s,\mu)$ also has to vanish. This last scalar was **not set by the derivative in §4**. It is a separate local sum, and its vanishing is an additional input in the even case. Subject to that condition, the next radical is the positive line $x_*=\mu+(2p)^{-1}s$ and zero in the other grade. Section 1 then gives $x_*$ globally Kummer, and the maintained original $Z$ condition gives the desired point.

## 6. Even depth. The omitted entry by an ordinary Weil cup

For $h=2m$ I give the missing zero entry in §5, still under the module and local hypotheses of §2. Work first over the sign field before the disjoint quadratic extensions, taking those disjoint also from the untwisted data in use. Let $P$ be the Hermitian orthogonal projection to the lifted $w$ line. It is self-adjoint, and equivariant on $T'/\lambda^h$ by hypothesis. Write $\mathcal E$ for the Weil pairing on this layer, namely the $3^m$ pairing, written additively with values in $\mu_{3^m}$. We use the same symbol for its cup pairing on cohomology, which is symmetric. Its restriction when one argument lies in $\lambda^{h-1}T'/\lambda^h$ is a fixed unit times the residual $\beta$ pairing of the digit against the other's reduction. Its restriction with **both** arguments in this last layer vanishes.

Construct the geometric cocycle $U_h$ by the differential of a division of the neighbor point $Q'$ of **fano-middle-brauer.md** §3 by $\lambda^{h-1}$. Its residual value is $x_*=(Na,d_*u)$, using the local or universal character as appropriate. It is an actual $h$-layer Kummer cocycle, since $\lambda Q'$ is rational. Take
$$
                        \mathcal C=\mathcal E(PU_h,PU_h).
                                                               \tag{6}
$$
Changing $Q_0$ by an element of the kernel changes the projected division by a vector in the $h$-layer torsion, so adds a coboundary, and $P$ carries coboundaries to coboundaries here. Other choices of divisions give the same invariance. The deck scalars commute with $P$ and preserve $\mathcal E$. Therefore (6) defines a class in the Brauer group of the direction field as in **fano-pointed-middle.md** §2. The same finite étale comparison applies away from the branch.

**Meaning at a local field.** Locally $P U_h$ reduces to an actual Kummer class through length $h-1$, by the local hypothesis. Choose an actual Kummer lift $V_h$ there, and write
$$
                     \delta=P U_h-V_h
$$
as the image of a class in the last digit, after matching representatives. Put $s_0=s/(2p)$, so the reductions of $P U_h,V_h$ both equal $s_0$, and $x_*=\mu+s_0$. The local Kummer images are isotropic. By self-adjointness and idempotence
$$
 \mathcal C=\mathcal E(U_h,P U_h)=\mathcal E(U_h,\delta),
 \qquad
 \mathcal C=2\mathcal E(P U_h,\delta).
$$
It follows that
$$
                 \mathcal E(U_h-P U_h,\delta)=\mathcal C/2.      \tag{7}
$$
The left hand side is, up to a fixed nonzero scalar, the cup of the last-digit discrepancy of $s_0$ with $\mu$. Indeed $PU_h$ is a pure $w$ lift of $s_0$, and the local calculation of §4 allows this lift for the mixed entry, irrespective of the lower pure $w$ lift chosen globally. Thus a zero total of (6) gives $d_h(s,\mu)=0$ whenever both arguments survive. This assertion also identifies the local functional before the lower choices have been made.

**Residues.** At a generic branch valuation, or at a fresh place of scalar ramification with fixed-line witness, set
$$
                 n=j u+\lambda m_E,\qquad j=-N_i
$$
in the case of a nonzero axis $i$, allowing arbitrary $j$ at line-identity places. Use the formal group reduction and constant witness of **fano-middle-brauer.md** §4. The cocycle is
$$
                U_h(g)=\lambda^{-1}(R_g-1)n\bmod\lambda^h.
$$

Put $K(g)=\lambda^{-1}(R_g-1)Pn\bmod\lambda^h$. This is the Kummer cocycle of the rational torsion represented by $Pn/\lambda$. The difference
$$
 (PU_h-K)(g)=\lambda^{h-1}\Delta(g),\qquad
        \Delta(g)=\lambda^{-h}[P,R_g]n\bmod\lambda
$$
is unramified because the commutator vanishes on scalar inertia. It is an ordinary constant character over the sign field, independent of the twisting parameter.

For clarity $\mathcal E(K,K)=0$ even at the geometric branch valuation. Here is a direct verification avoiding any import of local duality at that valuation. Use the integral alternating polarization form $B_0$ on $T'$ with values in $\mathbf Z_3(1)$, and set $b=Pn$. The cochain
$$
                      c(g)=B_0(b,R_g b)
$$
has differential
$$
 dc(g,g')=B_0((R_g-1)b,R_g(R_{g'}-1)b)
                      =3B_0(K(g),R_g K(g'))
$$
using integral representatives of $K$ and $\bar\lambda\lambda=3$. Thus $\mathcal E(K,K)$ is the connecting class of $c\bmod3$ for
$$
          0\to\mu_{3^m}\to\mu_{3^{m+1}}\to\mu_3\to0 .
$$
This connecting map on $H^1$ is zero because the powering map on these coefficient groups induces the surjective reduction on Kummer classes of field elements. In particular this computation already accounts for the cyclotomic action on $\mu_{3^m}$.

Consequently (6) equals the last-digit cup $2\mathcal E(K,\lambda^{h-1}\Delta)$. Its residue, with scalar ramification exponent $\epsilon$, is a fixed nonzero multiple of
$$
              \epsilon j^2\,\beta(Pu,\lambda^{-h}[P,R_g]u).
$$
Indeed $K(\tau)\bmod\lambda=\epsilon j P u$. Write $D=D_E+D_l l$ in §4. Since $h$ is even the two off-diagonal blocks of $\lambda^{-h}R_g$ are negative adjoints modulo $\lambda$, by the Hermitian similitude and trivial residual action over the sign field. Therefore
$$
    \beta(Pu,\lambda^{-h}[P,R_g]u)
           =-\frac{\beta(D,l)}{(2p)^2}=-\frac{D_l(g)}{2p}
$$
where the expression uses the blocks only. The residue is a unit times $\epsilon j^2 D_l$. The character $D_l$ is sign-positive, hence extends to the original ground field.

**Cancellation.** Apply the simultaneous ray argument of **fano-pointed-middle.md** §4 to $\xi,D_l$, with the two invariant sums from (6) of **fano-middle-brauer.md** at $q=1,D=0$ and (6) here. To recall the justification, multiply (6) here by three to kill all its residues. The norm and purity argument on the surface makes the sum of its protected evaluations three-torsion. Any linear combination of normalized residue characters in the span of the $a_i$ gives a forced equality by subtracting the cup with $t$ against the same combination of $N_i^2 a_i$. The remaining sums can all be corrected with triples of equal inert identity ray class and $j=0,1,-1$. Include detecting triples for a basis of the image of $(\xi,D_l)$ on the kernel of $a$, adding three copies if necessary. This does not change either original parameter prescription.

Later matched inert inverse pairs make no change. Require zero $\xi,D_l$ on all line-split growth symbols. This is possible for the derivative symbols of §4 because $D_E$ is negative in the present even case. For positive $E$ diagnostics use the detecting triples exactly as in **fano-middle-brauer.md** §7: any linear combination of such positive readings equal on the line field to a linear combination of the two characters extends downstairs with only rotations added, so must vanish on the chosen triples. There is therefore no additional loss. Gauge inertia is zero on both characters. The final commutator and higher variations use only fresh sites of zero $s,\mu$ value, so also preserve the vanishing. At the unused good unramified places the Kummer lifts may be taken unramified and the local cup has zero invariant. This proves the zero entry required in §5.

## 7. Higher variations under the split hypotheses

Subject to the higher obstruction variation assertion of **fano-jet.md**, its application here is as follows. Use $n=r-1$ there. Let $g$ have $Na(g)\ne0$, and let $g'$ be a private middle marker for $y$, with value on $y$ nonorthogonal to $Na(g)$ and killing $\mu,s$. This gives a nonzero evaluation of (1) there on the single requested coordinate $d_r(\mu,y)$. Keep all lower solution conditions zero and the already fixed primary matrices constant, by including their values among the lower outputs of that extraction. This is possible because those lower conditions hold at its origin. At every new site the residual classes concerned are literally zero. Hence (2) is unchanged. Under that higher variation assertion and (3), with the module and local splitting assumed in §2, this completes the argument for $h\ge3$.

## 8. Independent $l$ discrepancy in even depth

Under the same hypotheses as §§2–7 for $h\ge4$ even one may replace (3) by
$$
                      D_l\notin\operatorname{span}\{a_i\}.
$$
Require the good prime symbols of the ordinary growth and observations to kill $D_l,\xi$, using the detecting triples of §6. Include at least three identical additional detecting triples with $D_l$ nonzero. On **one** of those triples take the scalar character $\kappa$ with local valuations $j=0,1,-1$ respectively, zero on the other primes modulo cubes and locally cubic on all earlier protected data. This exists by the common ray class and $\sum j=0$. At any other inert support this character is zero, since its unramified local group vanishes. At each member of the triple the Frobenius has trivial rotation, so $\kappa l$ is a positive pure $l$ Selmer class. The scalar normalization of $\kappa$ is that of $d_*$ on that triple.

Formula (2) at this class is nonzero. Indeed the same actual torsion computation as (4), using the full $W$ projection at these inert identity places and restricting to the sign field, gives a nonzero fixed multiple of
$$
                         \sum_{j=0,\pm1}j^2 D_l(g)\ne0
$$
with the common ray reading $g$. Restriction to the sign field only adds a unit factor two. This value is preserved in ordinary auxiliary growth. At each growth site with trivial $D_l$ the continued pure $l$ and $w$ classes contribute zero. At the later inert axis pairs the older scalar character is zero.

Use ordinary pure $E$ growth with one designated member $y_0$ of zero old localization. Scale and add $\kappa l$ to that member so its value in (2) is nonzero. This is still a mobile complement member, with the same private $E$ readings and zero $w$ part. The change of mobile complement has no effect on the other $Y'_j$ columns used in the rank estimate of §3. Apply §§3,5–7 unchanged, using this new designated column and requiring that earlier pure $l$ members added to it have zero value at the $E$ markers. The latter can also be achieved by the zero-input preparation of fresh $E$ growth. At the higher jet step it suffices that the $E$ markers kill $\mu,s$ and that the pairing with $Na(g)$ survive. This gives the same conclusion.

## 9. Realizing arbitrary protected $W$ data in positive grade

Assume only the first-layer local splitting for now. Assume that the protecting character list at the growth stages consists of any fixed number of sign-positive characters, with the usual detecting triples if needed. A useful additional operation is to arrange **a single positive mobile $W$ class** with any prescribed tuple in the protected positive $W$ local Kummer conditions, provided one sets its value at the gauge to zero. The places of the tuple include all originally protected sites before the inert cuts. One may put the zero value at any previously added sites. If all tuple values are zero, use ordinary growth. In this section take the gauging inertia supported at the inert identity place itself in the sense of **fano-interpolation.md** §1, so its functional has just that support. The $\widehat R,\widehat Z$ maps carry the meaning of that section.

Write the tuple as $(Y_v,b_v l)$ with $Y_v$ in the $E$ coordinates. At the first step extend $b_v$ to a global Kummer character $b$ by adding inert inverse pairs, in the same ray quotient as in **fano-middle-brauer.md**. Indeed the rays with identity or axial rotation span the whole quotient. For each such pair give the first site the needed arbitrary valuation of $b$, and the second zero. Give the scalar twist valuation one on both and add to $d_*$ the usual common factor $j$ times that pair's Kummer character. These pairs cancel in the two correction sums and keep all previously prescribed local parameters. On the new inert sites prescribe the $E$ localization to be unramified with Frobenius value $-2p b(\tau)a$. Then the full tuple is locally Kummer also there. We used that the local $\chi$ character at such a site is determined by the valuation alone.

Let $S$ contain these old sites and any additional sites required for interpolation, enlarging so all global images used there are injective on localization. This can be done by Chebotarev as the relevant modules here are split over the quadratic field. At any added unramified places take $Y_v=0$, keeping $b_v$ equal to the localization. Write $Y$ for the entire tuple of middle coordinates. Then
$$
           Y\in H_+(E)+\sum_h \widehat Z_h^+(E) .                 \tag{8}
$$
Here $H_+(E)$ means the image of global $E$ characters unramified off $S$. To prove (8) apply duality with the negative grade on $E$ alone. The annihilator of $H_+(E)$ is $H_-(E)$. In this last space the additional annihilator of the adjusted columns consists precisely of the classes $A r$ for $r\in E$. Indeed if the adjusted readings all vanish then restriction to the line field is $A r$ there. The character $A$ over the sign field is sign-negative, so the difference vanishes by inflation and sign. Conversely the formula for the adjusted readings gives zero on $A r$. Now $(A r,-(a^tr)l)$ is a negative torsion Kummer, so it pairs trivially with our local tuple. The scalar terms in that pairing also sum to zero separately by global reciprocity of $b$ and $a^tr$. This proves (8).

Use only **sign-positive** local $h$ in (8), by taking the positive projections for the sign involution commuting with rotations. The $E$ columns $Z_h^+$ see only that projection, and so does $f_h$ by the negative sign of $A,c$ on the line field. Such types kill the entire positive middle input by $R_h^+$, and also by $\widehat R_h^+$ since the gauge functional is of the same sign. They vanish on all the listed protecting characters.

Implement (8) by (9) and (10) of **fano-interpolation.md**. More explicitly write $Y=X+\sum_j\widehat Z^+_{h_j}m_j$, with $X$ old global, $m_j\in E$, and add three zero types with $m_j=e_1,e_2,e_3$. In the lower half of the symmetric matrix put precisely these types. In the upper half put zero types. Prescribe the word matrix to be identity on all ordinary evaluations except the negative middle. There choose its left kernel spanned by the tuple $(m_j^t)_j$ and one-dimensional right kernel. The old positive class $(X,b l)$, together with these lower middle active coordinates, solves the middle system because all relevant right sides vanish even on the midpoint $X+(Y-X)/2$. Its plane response uses upper coordinates only, with zero effective output. Thus its old local data are exactly as prescribed. At every physical split prime the construction stays in $W$, because every first digit there preserves $W$ and acts by scalars on the plane. The three added zero-type coordinates give private middle readings of the new class.

All prior positive classes continue by taking lower middle coordinates zero. Thus the new readings kill those classes. The positive hidden space is preserved. In fact a class with nonzero new coordinate cannot be hidden by these readings, and with zero new coordinate it has zero effective output and restricts to its earlier data. A global middle inflation has zero middle response in this continuation since all physical primes are line-split. Both plane conditions and all the scalar conditions of the companions are preserved by the identity ordinary evaluations and zero effective output. The negative hidden space is still zero by the pure plane condition. Thus none of the later rank arguments are lost. The construction may be done before the growth for the many axial pairs, putting the new class through the later growth with the usual zero designated readings and asking its Frobenius value to vanish at the later inert pairs. This last request is possible using its private middle readings. In particular all prescribed earlier local values persist.

## 10. Primary completion if a mixed entry exists

Assume the old local conditions split in the residual layer. At $h=2$, with $f$ preserving $w,W$, use the mixed functional
$\mathcal F(y)=d_2(s,y)$
on the positive $W$ residual classes. Suppose there exists a positive pure $W$ class $y$ with nonzero value. It suffices that it exist at the end of growth before terminal variations. Then the point follows, without requiring separate splitting of the primary matrix.

Use odd positive $w$ dimension as in §2 and even dimensions on both $W$ grades by growth. Make the row of $x_*$ zero on $H$, then use (16) of **fano-middle-interpolation.md** on characters modulo $d_*$. Cross entries between pure $w$ and pure $W$ are unchanged in every terminal variation, and the row of $s$ is unchanged by these additional variations. Write $F=Z_w\oplus Z_l$ as before and let $N_w=\dim Z_w$. Choose $\omega$ uniformly.

First, with probability bounded below, no nonzero member of $Z_w$ annihilates $Z_w+\langle y\rangle$. To see this, use the hyperbolic pair $s,y$ for this alternating form. In $Z_w$ the kernel of pairing with $y$ is a fixed complement of $s$ and is unchanged by the extra variations. Its restriction receives a uniform alternating form, so is nonsingular with probability at least $\prod_{j\ge1}(1-3^{1-2j})>0$. This suffices.

Second consider $z_w+z_l$ with $z_l\ne0$. Write bars for their scalar characters modulo $d_*$. Then $\bar z_l\ne0$ by the axis condition. The row against the chosen $Y'_j$ of §3 receives at least $n-1$ independent entries, since $Y'_j$ is pure $W$ and formula (7) of **fano-derivative.md** applies. If $\bar z_w$ is a multiple of $\bar z_l$, there are at most $3^{\dim Z_l+2}$ choices of the tuple. Otherwise the row against $Z_w$ receives at least $N_w-2$ independent entries by restriction of an alternating form to a fixed nonzero first input on a space of dimension $N_w-1$. The two families of entries have at most one dimension of dependencies between them: the intersection of the subspaces $\bar z_l\wedge D$ and $\bar z_w\wedge D$ in $\bigwedge^2D$ is the line of their exterior product, where $D$ is the whole scalar-character space modulo $d_*$. In this case the number of tuples is at most $3^{N_w+\dim Z_l}$. Thus the probability of any radical vector of the second kind is at most
$$
              3^{\dim Z_l+2-(n-1)}
                       +3^{\dim Z_l+4-n}=o(1).
$$
Here $\dim Z_l$ is bounded independently of $n$. This gives injectivity of $F$ into the dual of the full positive complement by the alternating matrix. The usual completion keeping $x_*$ as its sole radical is now exactly that of **fano-middle-interpolation.md** §10. The remaining negative grade can be made nonsingular.

## 11. Even depth with rotation-only discrepancy

Use $h\ge2$ even and assume module and old splitting as in §2. After a sign-compatible lift change assume
$$
                    D_E=0,\qquad D_l=q^t a,\qquad q\ne0 .
                                                               \tag{9}
$$
Indeed an inner $D_E$ on the line field can be removed by a correction to $w$ by $\lambda^{h-1}r$ in the middle, moving the complement by the adjoint. This change respects the sign because $h-1$ is odd. The removed character remains zero on the entire sign field by its negative sign. The change can alter $D_l$ by a rotation character, and (9) is stated after that choice. When $D_l$ is independent instead apply §8 for $h\ge4$ and the same triple construction with §10 for $h=2$.

Put
$$
                        R=-(q^t N a)\,l .
$$
At every local place, consider the $W$ digit, in the top layer, of an actual $h$-layer Kummer lift of $s$ whose lower layers are pure $w$. By §4 this defines a class modulo the residual negative $W$ Kummer condition, independent of the choice of the lower pure lift. The sign here is negative since $h-1$ is odd. At every new inert axial support this class is represented by $R$. Indeed $d_*(\tau)=-N_i$ and the top off-diagonal term on that axis is $(q^t a)l$ by (9). These comparisons may equivalently be made over the unramified quadratic sign extension. At an inert identity support or a split ordinary construction the term and $R$ are both zero. At unused good places the condition is unramified and the same statement modulo Kummers holds.

Thus if any original local $W$ term fails to equal $R$ modulo Kummers, §9 applied to a positive $W$ local test detecting this failure gives a mobile $y$ with $\mathcal F(y)\ne0$. This follows from reciprocity for $R$ against $y$, and local duality on the split $W$ condition. The nonzero value persists through ordinary growth and terminal variations. Use §10 for $h=2$. For $h\ge4$ use §§3,5–7, replacing $y_0$ there by this designated positive mobile $y$ and maintaining its private middle readings.

Assume henceforth that the local term agrees everywhere with $R$. In particular $\mathcal F$ is zero on all positive $W$ classes, and this assertion persists through all ordinary split operations and the higher switches of §7.

### Primary preparation at $h=2$

At $h\ge4$ simply use §3 with a **negative** pure $E$ class $y$ designated as there, taking odd dimension in both $W$ grades. This gives primary radicals $\langle s,\mu\rangle$ and $\langle y\rangle$ as in the odd row of (1).

At $h=2$ use the same parities. There is only one extra issue, the row of $s$ on $Z_w$. We give details because the mixed entries of $d_2$ against the *other* $w$ classes need not vanish, even though those of $s$ against $W$ vanish. Use in addition the following one special triple before the many inverse pairs. Choose $i$ with $q_i\ne0$. Take three inert primes with the same axial Frobenius and same ray, giving $d_*$ the common valuation $-N_i$ and the scalar parameter valuation one. This leaves all ray and invariant prescriptions intact. Let $\kappa$ have valuations $0,1,-1$ respectively there and be a cube at the previous sites. This is possible by the common ray. Put $z=\kappa w$.

Next use §9, **after** choosing this triple, to realize a positive mobile $Y$ with $l$ coordinate $\kappa$, middle Frobenius $-2p\kappa(\tau)a$ on this triple, and old tuple zero elsewhere. Here $\kappa$ is already global, so §9 needs no additional inverse pairs. The order is important: prescribing these three middle Frobenii on an old character while also prescribing the ray class on that same character would be illegitimate. Instead the new middle class has freedom of ramification at the split sites of §9. The $z$ and $Y$ continuations through those sites then have the graph conditions of their respective summands. At every split site $D=0$ by (9). Consequently $z$ pairs nontrivially with $Y$ under the primary form. The pairing is a unit times
$$
                 (q^t a)\big(0^2+1^2+(-1)^2\big)\ne0 .
$$
It pairs trivially with $\mu$ since $d_*$ has constant valuation at the three sites and the sum of the $\kappa$ valuations is zero. Additional inverse pairs and all ordinary operations preserve both calculations. Include this single triple before making the parity adjustment on $Z_w$.

After making the marked row zero against $H$, write $\Lambda$ for the functional $d_2(s,-)$ on $Z_w$. We just proved $\Lambda(z)=0$, since $x_*=\mu+s/(2p)$. If $\Lambda=0$, then $s$ already belongs to the full radical. Repeat the random-form argument of §10 modulo $s$, taking the nonsingular random form on $Z_w/\langle s\rangle$ in its first step. The second step uses the same bound. Thus $F/\langle s\rangle$ injects into the dual of the positive complement. Complete with $s,x_*$ as the only positive radical, by the same private middle argument. The negative side can be set to have radical just $y$.

If $\Lambda\ne0$, we instead finish on the primary. We can and do take the two $W$ dimensions **even** for this alternative. To justify deciding the parity in time, the functional after the future marked-row choice is known in advance from $\Lambda=-2p\,d_2(\mu,-)|_{Z_w}$. Pure middle growth neither changes $Z_w$ nor this last functional, because the mixed discrepancy at split sites is zero. Thus decide this after all inert stages and before the final rank and parity growth.

The uniform variations on $Z_w/\langle s\rangle$ allow the restriction to $Z_w$ to have radical exactly the predetermined line $\langle z\rangle$, since $\Lambda\ne0$ and $\Lambda(z)=0$. More explicitly fix a member pairing nontrivially with $s$, pair it off with $s$, and choose a nonsingular alternating matrix on a complement of $s,z$ in $\ker\Lambda$. To guarantee full rank simultaneously on $F$, condition the random form of §10 only on $z$ annihilating $Z_w$. The desired radical on $Z_w$ then has probability bounded below by the same positive product. The extra line $\langle z\rangle$ pairs nontrivially with $Y$.

The second estimate of §10 stays valid with bounded changes to its exponents. Indeed after conditioning we retain at least all alternating variations on the scalar space modulo both $d_*$ and the scalar coefficient of $z$. On the new quotient every nonzero pure $l$ coefficient is still nonzero, by taking readings on the special triple and the three axes. The pure $l$ class vanishes there, while the two excluded coefficients are independent on that list. The $Y'_j$ rank loses at most one dimension and the $Z_w$ input loses one. The dependent case therefore has at most $3^{\dim Z_l+3}$ choices and the independent case loses at most two in its row-rank bound. The conditional failure probability is still $o(1)$. This proves injectivity on $F$. Finish as in §10 with only $x_*$ in the positive radical and the negative side nonsingular. No higher tests are needed in this alternative.

### The next odd entry

We now have primary radicals $\langle s,\mu\rangle$ and $\langle y\rangle$ in the remaining cases, with $y$ a designated negative pure $E$ growth class. We explain the growth choice in this paragraph. Put
$$
                 D'(g)=\lambda^{-h-1}\operatorname{pr}_E R_g w
                                                      \bmod\lambda .
$$
The quotient is integral by (9). Direct multiplication gives
$$
       D'(g g')=D'(g)+D'(g')-2p\,a_g(q^ta_{g'})
                                                      \quad(g,g'\in G_K).
$$
Thus on $G_L$ this is additive, and on commutators of elements of $G_K$ it takes the values
$$
                 -2p\big(a_g(q^ta_{g'})-a_{g'}(q^ta_g)\big).
$$
At least one is nonzero, since $q\ne0$ and the rotations span all three coordinates. In particular the derivative argument for **odd** index in §4 applies to a symbol with trivial first digit and zero $\xi$, given by such a commutator. This is a symbol in the free matrix calculation, specified by its evaluations on the finite list of old characters over $L$. All required regular source types can still be chosen with zero $\xi$. Designate $y$ as the corresponding negative middle partner.

For the calculation of $d_{h+1}(s,y)$ start with a pure $w$ global lift through length $h-1$ and extend its $w$ component through $h$. This latter step is always possible: for $h=2$ the required global Kummer lift through two layers follows from the radical condition, and for $h\ge4$ the previous lower pure lifts are available because the earlier pairings vanish on $s$. At length $h$ use the projection of an actual global Selmer lift reducing to $s$, adjusting the lower components if necessary. Indeed the projection is a cocycle and is locally Kummer through $h-1$. If a priori such a global Selmer lift through $h$ has not yet been obtained for $h\ge4$, its existence is exactly the radical criterion at $d_h$, since there the only positive partner for $s$ is $\mu$ and the mixed functional vanishes. The lower lifting and variation order is specified below.

To that projected lift add the last-layer character $\lambda^{h-1}R$. The result is locally Kummer: the local lift of the lower $w$ components has precisely the indicated $W$ discrepancy modulo Kummers, and the original projected lift agrees on the $w$ digit modulo the $w$ Kummer condition. For the latter statement, projecting the given actual lift may import a top $w$ discrepancy from its lower $W$ part. That lower part has **zero residual** because the original class is $s$. It therefore comes from a length $h-2$ Kummer class by multiplication by $\lambda$, can be locally lifted through $h-1$ purely on $W$ by the hypothesis on local splitting, and then multiplied back by $\lambda$. Subtraction removes the lower $W$ part with no change to the $w$ part. This proves the assertion also in local cohomology with arbitrary choices of divisions.

In the extension by the next digit the **middle part** of the global defect is just
$$
                         -2p\,a\cup(-q^tNa),
$$
up to the differential convention. The $w$ contribution is zero since the middle block out of $w$ vanishes modulo $\lambda^{h+1}$. This constant two-cocycle is a coboundary: it is locally so at the original sites by the local construction and the existence of local Kummer lifts, and is unramified at every remaining site. This may be checked over the sign field, using the scalar Hasse principle for $H^2$ there. Choose a primitive $P_E$ before the final derivative growth, adding its ramification to the old places. There is no circularity here: the local construction over each original place uses only local lifting, the already given agreement with $R$, and local projection of a Kummer lift of $s$ through length $h$, which always exists locally. Commutation of the projection on the module through $h$ suffices.

Since $y$ is pure $E$, the required global scalar primitive in the pairing may be taken as the cup with $P_E$. At fresh derivative sites $a=R=0$, so the actual local $E$ discrepancy from $s$ at layer $h+1$ is $m_s D'(\mathrm{Fr})$, up to a fixed unit. This follows by dividing the residual rational torsion point as in §4. A difference in the lower pure $w$ coefficients with zero residual lifts locally with zero further $E$ contribution, because $D_E$ vanishes and the module splits through $h+1$ on the local groups of these line-split sites. The local conditions there split through $h$: away from three they are computed on the first-kernel rational torsion.

The total contribution of $P_E$ at the derivative sites is zero. Indeed it is a linear sum of its Frobenius evaluations contracted with the residual $y$ coordinates. On $G_L$ its entries are ordinary characters. In the linearization of **fano-derivative.md** §4 the opposite-type sites $a_i\pm h_i$ have opposite $y$ coordinates, so only the test types $h_i$ contribute. All test types there are zero except the input position, on which $y$ is zero. The auxiliary gauge coordinates are zero as well by the same block equations, since $y$ has zero old input and $f_{h_i}$ times its coordinate vanishes at each test position. The physical pairs only double this zero sum. At the old sites $y$ is zero, and likewise for every later terminal variation. Therefore the pairing is a nonzero fixed multiple of
$$
                     \sum_i m_{y,i}^t D'(\mathrm{Fr}_i)m_{s,i}
$$
and nonzero by the derivative construction.

In order, make the primary preparation above. Use the variations of §7 at every odd index through $h-1$ to make $d_r(\mu,y)=0$. The row of $s$ is automatic below $h$ when $h\ge4$ by splitting. At $h$ the mixed entry vanishes by the global $R$ calculation. Hence both positive classes and $y$ lift as required. At $h+1$ make $d_{h+1}(\mu,y)=-d_{h+1}(s,y)/(2p)$, preserving the other calculation as in §7. The resulting single positive radical is $x_*$, as desired.

## 12. No splitting hypothesis when the projected mark is not locally Kummer

Here we drop **all** the former splitting assumptions on old Kummer conditions and on the module beyond the given first digit. Keep the split residual module, full middle algebra on the line field, $B=pI\ne0,\theta=0$, and take the disjoint quadratic extension in §2 so every originally protected completion contains $\mu_3$. We give a case of the result by purely primary operations.

**Suppose that at some such protected completion the $w$ projection of $x_*$ is not locally Kummer.** Then the point follows under the ordinary neighbor and comparison hypotheses. This is a condition on the assigned tangent data, with the given first digit and simultaneous corrections fixed.

Write $L$ for the residual local Kummer image at this place, in the decomposition of local spaces $V_w\perp V_W$. Since the completion contains $\mu_3$ the local pairing is symplectic and $L$ is Lagrangian. Write $L_w=L\cap V_w$ and $P_w=\operatorname{pr}_w L$. Then $P_w=L_w^\perp$ inside $V_w$ by duality. Consequently $P_w/L_w$ is symplectic of positive even dimension. Its dimension is at least two. Choose a local element with projection outside $L_w+\langle d_*w\rangle$, and prescribe zero at all other originally protected places and at the gauge.

This entire tuple is realized by a positive mobile class $Y_0$ as in §9. Here one extends **both** scalar coefficients $b_w,b_l$ to global Kummer characters by the inert auxiliary pairs, with the $w$ residue unrestricted and the required middle Frobenius determined just by $b_l$. The middle moment calculation is unchanged since the negative torsion Kummers paired there have no $w$ component. The singular matrix uses only the middle block for its kernel and is still invertible with zero output on both scalar systems. Thus no local splitting is needed in that proof. In the later axial pairs take $Y_0$ zero at the new sites as before, using its private middle readings. In the final growth transport its old local data unchanged.

Use the many axial pairs and pure $W$ classes $Y'_j$ of **fano-derivative.md** §6. These are still possible since their earlier local data are zero at all originally protected places. Write $H,F,Z_w$ as in that note. The map recording the two scalar coefficients on $F$, modulo $d_*$ in each, is injective: the coefficient on $l$ vanishes on the axial places so cannot be a nonzero multiple of $d_*$, and $d_* w$ is not Selmer at the stated old place. Write $r_w,r_l$ for the coefficient maps modulo $d_*$. Then $\ker(r_l|_F)=Z_w$, $\dim r_l(F)=O(1)$ as the number $n$ of axial pairs grows, and $r_w(Y_0)\notin r_w(Z_w)$ by the old projection. The boundedness proof from **fano-derivative.md** §6 uses unrestricted conditions at the finitely many original places, so applies unchanged.

Set the total positive parity odd and negative parity even by the inert identity and ordinary growth as in **fano-derivative.md** §6. Set the marked row to zero on $H$, and use the random scalar form $\omega$ modulo $d_*$. With probability uniformly bounded below $Z_w$ pairs injectively into the dual of $Z_w+\langle Y_0\rangle$. Indeed on $Z_w$ it receives a uniform alternating form and the column against $Y_0$ is independently uniform by the projection condition. Use the nonsingular alternating estimate on $Z_w$ for even dimension or on the one-larger space for odd dimension. On the latter space only one additional row and column occur, so these are exactly the entries being prescribed.

For $z\in F$ with $r_l(z)\ne0$, the row against the $Y'_j$ receives at least $n-1$ independent variations. If $r_w(z)$ is dependent on $r_l(z)$ there are at most $3^{\dim r_l(F)+1}$ such vectors by injectivity of the pair. Otherwise the row against $Z_w$ receives at least $\dim Z_w-1$ independent variations, and the spaces of linear tests on $\omega$ from the two lists overlap by at most one dimension by the exterior product argument of §10. Hence the probability that any of these vectors is radical is $o(1)$. Fixing a choice with all $F$ rows jointly injective, finish by private middle completion as in §10. This proves the assertion.

## 13. An even local failure before the global block

Suppose $h\ge2$ even, with the module and old local assumptions of §2, including the choice that all original old places contain $\mu_3$. Suppose moreover that the lifted splitting commutes through length $h+1$. In particular $D=0$. Define the local mixed form $D_v'$ on the residual positive $w,W$ Kummer images as in §4, pairing the final $W$ discrepancy of a pure lower $w$ lift with a $W$ test. The analogous formula for the other order has the opposite sign. Indeed pair the two actual $h$-layer lifts by the alternating coefficient pairing as in §6. The Kummer pairing is zero and each summand below the final digit is pure, so only the two indicated terms survive. At fresh sites this mixed form is zero. The global mixed entry on two surviving pure classes is, up to a fixed unit, the sum of these forms, by §4.

If $D'_v(s,-)\ne0$ at any original protected place, apply §9 to realize a detecting positive $W$ member, zero at all other originally protected places. This gives a nonzero mixed entry exactly as in §11 with $R=0$. If $h=2$ finish by §10. Otherwise use §§3,5–7.

There is also a second alternative. Suppose $D'_v(-,\mu)\ne0$ at some originally protected place, but $D'_v(s,-)=0$ at all such places. We can use an additional disjoint quadratic extension **split at every original protected place**, before the supplementary inert preparation and split interpolation. Take both copies of the existing tangent assignments. The old norm comparisons still hold because all their totals double; any additional local data arise at good places. Keep disjointness from every needed finite field as in §2. Thus there are two separate copies of the stated local discrepancy.

Choose positive $w$ classes $z_1,z_2$ detecting the two copies separately, zero at the other original places, with equal nonzero mixed pairings against $\mu$. Every tuple of positive $w$ local Kummers with zero gauge value can be realized: extend its scalar Kummer character using inert inverse pairs exactly as in §9, with no need of a middle condition since the $w$ residue is unrestricted and scalar Frobenius cohomology is zero. For each $z_i$ include a separate inert axial inverse pair with matching nonzero $z_i$ value and the other value zero, taking also spare axial places with both zero. These extra assignments preserve the ray equations. This ensures that the scalar coefficients of $z_1,z_2$ and $d_*$ are independent even modulo the pure $l$ coefficients, which vanish at every nontrivial inert axis. Use §9 to realize a positive mobile $Y$ whose mixed pairings against $z_1,z_2$ are respectively nonzero and zero. For example use the first local value of $\mu$ in the first copy and zero elsewhere. The subsequent split operations keep all old assignments. Use $Y'_j$ and growth as before.

When $h=2$, after making the marked row vanish against $H$, the functional $\Lambda=d_2(s,-)|_{Z_w}$ is nonzero by the second alternative and $\Lambda(z_1-z_2)=0$. That difference has nonzero primary entry on $Y$. Thus the same proof as the $\Lambda\ne0$ alternative of §11 applies with this difference replacing the special $z$. Take the two $W$ dimensions even and the $w$ complement odd.

When $h\ge4$, use those same parities but aim for primary radicals
$$
              \langle s,z_1,z_2,\mu,y\rangle,\qquad 0 ,
$$
where $y$ is $Y$ plus a linear combination of the $Y'_j$. Indeed use the scalar alternating changes to annihilate $s,z_1,z_2$ inside $Z_w$ and leave a nonsingular alternating form on the even-dimensional quotient. The $s$ row has already been fixed by the marked row and splitting. Conditional on annihilating the two extra directions, the remaining random variations contain all alternating forms modulo $d_*$ and those two directions. Thus $Z_l$ has independent rows on the $Y'_j$ with high probability, by (7) of **fano-derivative.md** and the independence ensured on the special axes. The nonsingularity probability on the $w$ quotient is still bounded below. Correct $Y$ using these rows to obtain $y$ annihilating $Z_l$. The old mixed form on $\langle z_1,z_2\rangle$ against $\langle\mu,y\rangle$ is unchanged since the $Y'_j$ have zero original old data. The other positive $W$ entries and all negative entries are completed by private middle readings as in §3.

At every intermediate even depth below $h$ kill all three alternating entries among $s,z_1,z_2$ and the entry on $\mu,y$. These can be prescribed jointly in **fano-jet.md** by the three independent scalar characters with $\beta(w,w)\ne0$ and the private middle member of $y$ as in §7. Mixed entries are zero by the earlier splitting, and there are no odd-index tests.

At depth $h$ the mixed matrix on $z_1,z_2$ against $\mu,y$ is invertible and the mixed row of $s$ is zero. Use the same four controls to make $x_*=\mu+s/(2p)$ radical and to set $d_h(\mu,y)=0$. The complementary matrix in the order $z_1,z_2,\mu,y$ has zero bottom right block and invertible off-diagonal block, so it is nonsingular. This proves the point.

This covers an even local failure whenever the local mixed form acts nontrivially on either component of the mark, even at just one original place.
