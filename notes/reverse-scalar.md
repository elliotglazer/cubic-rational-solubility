
# Scalar rotations, a tame cup and the reversed conic

Conditional proof draft, 22 December 2026. This addresses the augmentation $U=0$ case of reverse-conic.md under additional local hypotheses. The case of a cyclic ternary frame with scalar rotations Fourier-transforms to this case. This note uses reverse-local.md, reverse-lower.md, reverse-local-aux.md and the prime inputs of relative-chebotarev.md as separate ingredients. In particular it does not claim the analytic inputs without independent verification. The new parts are an affine version of the scalar cutting argument, an extra ordinary $B$-direction when $(0,w)$ is forced, and joint control of its primary pairing and the lower test.

## 1. Hypotheses

Use the notation of reverse-balanced §§7–8, with sign spaces $X,X_0,X_B$ and ordinary spaces $Y,Y_0,Y_B$. These are names for the groups and do not refer to the surface. Assume vanishing $U$ as a cube class. Keep
\[
 w\ne0,\quad M=T+u,\quad z=(-w,-\gamma),\quad
 X_B^{\rm tors}=\langle(c,-h),(0,c)\rangle .
\]
Assume:

1. The data of reverse-local, including the Brauer sum and the chosen upper and lower local representatives. Assume the finiteness needed for the primary-pairing argument in reverse-euler §1.
2. At some finite place away from 3 the local invariant of $h\cup w$ is nonzero. Use the eightfold data over this place, with at least two copies having distinct local slots in the new field. All factors in this construction have 2-power relative degrees, so nonvanishing persists. Call two such places $v_1,v_2$.
3. There are the following separate auxiliary completions, with the indicated local data. They can lie over the same original place as others.

   * A split place $p_*$ as in reverse-local-aux §1, in particular $u=w=h=0$, $c=T=0$, $\gamma$ a nonzero unit class, and the local $B$ condition on either side the full second axis.
   * A split place $p_t\nmid 3$ of multiplicative reduction with $Q$ in the identity component, and $u=w=h=[2]=[3]=0$. Take $A=\bar A$ locally with class zero, $x=m+1,y=m-1$, $m$ a cube of large positive valuation. Take $c=T=\gamma=0$. For $T$ this uses $H=m-1$ and $T+u=c+[m]$. All five functions $x,y,d=x-y,s=x+y,R=N F_1$ are cubes. The scalar model of reverse-euler §2 with opposite paired points proves lower compatibility here as well, using the prescribed roots in matching the two $A$-coordinates. In Tate coordinates $Q$ generates $\mu_3$, so $\phi$ is cubing and $\nu$ is induced by the identity. The $B$-condition when $c=0$ is therefore the entire first axis and $W_0$ is unramified. This place is needed for the extra direction only if $(0,w)$ is in the local condition everywhere.
   * A nonsplit multiplicative place away from 3 as in reverse-balanced §7.
4. The following scalar index inequalities hold after the preliminary extension and preparation, before the terminal primes. For a line $\ell\subset\mathbf F_3^2$ let $S_\ell$ be the sign scalar Selmer structure given by $x e_\ell\in X_B^{\rm loc}$, for a generator $e_\ell$. Its ordinary dual has the annihilator conditions in scalar local Tate duality. Write $e_\ell^X$ for the sign-minus-ordinary index of this pair. Require

\[
                    e_\ell^X\le -24
\]
for the second axis if $h$ is independent of $u$, and for all four lines otherwise. This is an extra checkable numerical hypothesis, not asserted automatic. The elementary split places introduced before the cutting do not change these indices. In the dependent case this uses $h=0$ at every fresh type $x$ place, since $u=0$. At all type $s$ places the branch condition does not change. Each copy of the $p_t$ condition decreases the second-axis index by one, but can increase the first-axis index by one. A copy of the $v_i$ condition decreases the indices for all lines other than the second by one, as computed below. The change of total degree can affect other contributions, in particular at 3.

Use the added split places in triples (or with local degree adjusted to keep all ray sums fixed) and choose the field disjoint as in reverse-local. For $p_t$ where $w,u,h$ vanish one can simply add copies of total degree divisible by 24. At the exceptional nonsplit multiplicative place use the three extra local fields of reverse-balanced §7 if $W=(0,w)$ fails an old $B$-condition, and otherwise use **one** extra local field. For the latter, follow the degree-$a_1$ field there by a totally ramified extension of degree 24. It retains nonsplit sign, and $u=w=h=0$ and the multiplicative property remain. Take $m=\varpi^3$ in the scalar model. Now $c=T=\gamma=0$, and the valuations of $x,y,d,s$ have parities $0,0,0,1$ even in residue characteristic 2. In both versions insert the identical total degree at the same place. Every extra nonsplit slot has $w=0$ so it does not affect the choice of version. At the other places pad by the required multiples of the old data, independently of this choice.


Write $\epsilon_W=1$ if $W$ is admitted everywhere, $0$ otherwise. Until the last five primes the indices are
\[
       \dim X-\dim Y=\dim X_0-\dim Y_0=-1,\qquad
       \dim Y_B-\dim X_B=-1+2\epsilon_W,
\]
directly by cyclic-induced-parity §1 and the computation of the nonsplit contribution for $c=0$. At the last five primes $q_x,q_y,q_d,q_s,q_F$ use the same output types as reverse-lower, with $q_s$ inert and the others split, $w=u=0$ at the four split places. The quadratic signs match by reciprocity. The two scalar indices become zero.

## 2. The four classes at a nonzero-cup place

At either $v_i$ identify sign with scalar. Use the alternating local cube pairing, a nondegenerate form of dimension two. Local Kummer conditions and the torsion boundaries give
\[
 c\cup w=0,\quad h\cup w=c\cup\gamma\ne0,\quad
 M\cup\gamma=T\cup c=0,\quad
 M\cup c+w\cup\gamma=0 .
\]
The first two equalities use the columns $(c,-h),(0,c)$ against $z$, the last uses the two paired elliptic points against $M\pm w$. Therefore $w$ is a nonzero multiple of $c$, $M\cup c\ne0$ and $u\cup c\ne0$. In particular $\gamma$ belongs to the ordinary $0$-condition and does not belong to the ordinary companion condition. The sign class $c$ belongs to the companion condition and does not belong to the sign $0$-condition.

The two branch columns are independent, so give exactly the local plane on either side. In particular no nonzero pair $(a u,b u)$ belongs to it. Of the pairs $(a w,b w)$ exactly those with $a=0$ belong. The plane meets each line other than the second in zero scalar dimension, and meets the second in scalar dimension one. This proves the index assertion at $v_i$.

## 3. Pressure and probe choices

Use the functional $L(\xi)=\sum_{\rm old}\operatorname{inv}(\gamma\cup\xi)$ and the conventions for choosing local identifications and prime generators of reverse-rank §§1–3. Put one sign probe $\theta$ equal to $c$ at $v_1$, zero at the other initial sites. It has $L(\theta)\ne0$. Obtain it by approximation with just one new ramification place $p_\theta$, split for the sign. There use type $s$ with $T=\theta$. Thus $\theta$ belongs to $X$ and not $X_0$.

Use a second sign probe $n$ equal to a ramified class at $p_*$, zero at all other initial sites and at $p_\theta$, with one fresh split ramification prime $p_n$. Ask there that $w=u=\theta=0$ and assign type $x$ with $T=c=n$. This puts $(0,n)$ in $X_B$, with $L(n)\ne0$. Indeed under $U=0$ the second column is $(0,c)$ even if $h\ne0$. The abelian ray compatibility for the new prime with $w$ holds because $w=0$ at $p_*$ and the earlier prescriptions of $n$ are zero elsewhere; sign conditions are independent. This is the same pressure construction as reverse-dependent §2.

For $\epsilon_W=1$ we also impose $n=0$ at $p_t$ as above, and make the following new **ordinary** probe $r_t$. Give it a nonzero valuation at $p_t$ and require it zero at all other preceding sites. One further split prime $p_r$ suffices, with a prescribed nonzero valuation there as well. Here and below this use of Poitou–Tate is with sign as dual: the desired local class at $p_t$ gives a functional by pairing with every global sign class unramified outside the preceding set. Choose the new prime so its Frobenius times the chosen valuation cancels precisely that functional.
 The old conditions determine the full local class at the preceding sites, while at the fresh prime only the valuation is prescribed. The middle Poitou–Tate sequence gives the desired global character (reverse-rank §3). We have $u=h=[2]=[3]=n=\theta=0$ there since all had zero restriction at $p_t$, and we may also require $w=0$ by sign independence. Take type $x$ with $c=T=r_t$. Choose $y$ and the coefficient $b$ of $A$ to be units of cube class zero by the residue choice in reverse-rank §3. Then $y,d,s,R$ have zero cube class, and the class of $x$ is $T$. Require the probe to vanish on later auxiliary supports. By reciprocity the evaluations of $r_t$ on all five final prime ideals are zero: the four unit functions here and all five at $p_t$ are cubes, and $r_t$ pairs trivially with its own local class. We have
\[
        (r_t,0)\in Y_B,\qquad
        r_t\notin Y,Y_0,\qquad (0,r_t)\notin\mathcal D.
\]
For the last two assertions use $p_t$ and its unramified scalar conditions. For the first assertion use $(c,0)$ at $p_r$ and the full first axis at $p_t$.

Construct the ordinary probe $\psi_0$ with value $\gamma$ at $v_2$, zero at all other preceding places, using the same argument with a further prime $p_b$. Again we may require that the new prime split all preceding ordinary probes, including $w$, though this is not necessary for $w$. The sign probe $\theta$ is zero here because it was zero at $v_2$. Use type $s$ with $M=\psi_0$ under the chosen local identification. Thus $\psi_0\in Y_0$ but $\psi_0\notin Y$, and no component supported just on this probe can occur in the branch groups since $B$ is good at $p_b$.

Its evaluation row on the five last primes has distinct entries on $q_s,q_d$. Indeed the ratio $s/d$ has class $M-c$, whose pairing at $v_2$ with $\gamma$ is nonzero, whereas at $p_b$ it pairs trivially with $\psi_0$ as $c=0$ there. Elsewhere the prescribed supports have $\psi_0$ zero. Reciprocity gives the assertion.

For the companion choose two ordinary probes $\eta_i$ separately by a pair of fresh split type $s$ places, with $w=0,\ u\ne0$. At both places split the preceding sign and ordinary probes except $u$ and constants dependent on it. These prescriptions are consistent by the private ramification of $\theta,n$ and by $u\ne0$. Require the same evaluation on all preceding sign classes unramified outside the previous set. Prescribe opposite nonzero valuations for $\eta_i$ by Poitou–Tate as before, and use $T=\eta_i$ in the local identification. This gives $\eta_i\in Y$, $\eta_i\notin Y_0$, with neither branch axis possible by ramification where $c=0$. Both rows on the final prime ideals vanish. Indeed take $x=1$, so the classes of $y,d,R$ are respectively $0,[2],2u$ at the two places, and determine $[s]$ by $T$. Their pairings cancel between the two places since the valuations of $\eta_i$ are opposite and the other sign evaluations agree.

Finally add $P,\Delta$ of dimension three each with the common probes of reverse-rank §3 and its three evaluation rows (4), at fresh sites splitting all earlier probes and constants. Thus
\[
 P^2\subseteq Y_B,\quad\Delta^2\subseteq X_B,\qquad
 \Delta\subseteq X,X_0,\quad P\subseteq Y,Y_0.
\]
All earlier probes vanish there. Later auxiliary changes keep these probes zero locally as well.


## 4. Affine scalar cuts

In the branch stages exclude the following spaces from evaluation at each fresh split place:
\[
 H_X=\langle\Delta,\theta,n,u\rangle,\qquad
 H_Y=\langle P,\psi_0,\eta_1,\eta_2,w,r_t\rangle
\]
with $r_t$ omitted when $\epsilon_W=0$. They have dimensions at most 6 and 8. At every stage of the branch cuts
\[
 X_B\cap H_X^2=\Delta^2+\langle(0,n)\rangle,\qquad
 Y_B\cap H_Y^2=P^2+
 \begin{cases}0&\epsilon_W=0,\\
 \langle W,(r_t,0)\rangle&\epsilon_W=1 .
 \end{cases}                                                   \tag{14}
\]
Indeed subtract the common probes. Ramification at type $s$ sites excludes $\theta,\psi_0,\eta_1,\eta_2$, and the calculation at $v_2$ or $v_1$ excludes $u$ and the first $w$ coordinate. Then $p_*$ excludes the first $n$ coordinate and $p_t$ the second $r_t$ coordinate. If $W$ is excluded somewhere that exclusion remains. All other indicated classes are preserved because their evaluations are zero. In particular the indicated dimensions in (14) are 7 and $6+2\epsilon_W$.

We give the scalar cutting argument explicitly because restricting only the homogeneous line would not control the possible affine shifts of these lines. Use the lines $\ell$ specified in hypothesis 4. At any split type $x$ place with $H_X,H_Y$ zero and $c=T$ ramified the slope matrix preserves each such line. Indeed $U=0$, and for the all-lines case $h$ is a multiple of $u$ and therefore zero at the place. Write
\[
     X[\ell]=\{x\in X_B:\text{projection of }x
                     \text{ along }\ell\text{ lies in }H_X\}.
\]

Select a complement and denote the other coordinate, along $\ell$, by $a$. Against the ordinary dual of $S_\ell$ as defined above, the sum of local pairings of $a$ is determined by the given projection alone. In fact the difference of two local choices of $a$ lies in the homogeneous scalar condition, and at almost all places unramified choices can be used. This defines a linear functional on the dual scalar group for every projection in $H_X$ **locally permissible everywhere**, whether or not a global $a$ exists. Restrict the dual group to the simultaneous kernel $D_\ell$ of these functionals. Then
\[
                 \dim D_\ell\ge -e_\ell^X-\dim H_X\ge18 .
\]
At a new place where $H_X$ is locally zero the projection is zero and is admitted by both the old and new conditions. If a class in the new $X[\ell]$ has coordinate $a$ ramified there, its pairing sum with every element of $D_\ell$ away from that place is zero, because the omitted old local term can be taken to be zero. Thus by reciprocity a nonzero evaluation on $D_\ell$ forbids such a new valuation. Since the slope is transverse to the unramified plane, with this choice the new $X[\ell]$ is exactly the old subspace with zero evaluation at the changed place.

When some $X[\ell]$ exceeds the indicated sign target in (14), take a sign evaluation vanishing on $H_X$ and detecting one such excess. On the ordinary side impose zero on $H_Y$ and nonzero evaluation on all $D_\ell$. This is possible by linear avoidance: even modulo $H_Y$ each has dimension at least ten, and there are at most four such requirements. Use these evaluations at a new type $x$ switch. It cuts the selected scalar problem strictly without growing any of the others. The indices persist since each homogeneous scalar condition at this place changed from an unramified line to a transverse line. Continue until all $X[\ell]$ are the sign target. The dimensions of the other branch groups need not be controlled during this finite preliminary process.

Now suppose the sign branch group still exceeds target, and hence the ordinary group does also by the index. Choose an ordinary evaluation killing $H_Y$ but nonzero on $Y_B$ and all $D_\ell$, possible by (14) and the same sizes. For a sign evaluation killing $H_X$ require a nonzero image of $X_B$. If both images are lines, we need either that the ordinary line is not the annihilator of the sign line, or that the slope matrix does not preserve that ordinary line.

If $h$ is dependent, avoid the annihilator line of the selected ordinary line on the sign side. This is possible precisely because the respective $X[\ell]$ has already been cut. If $h$ is independent and the ordinary line is the second axis, do the same with that axis, which is its own annihilator. If $h$ is independent and the ordinary line is different, require also nonzero evaluation of $h$, possible since it is independent of $H_X$ by private ramification. Then the nilpotent matrix with sole nonzero entry $-h$ at position $(2,1)$ does not preserve the ordinary line. Here two proper linear subspaces cannot cover the choices. The statement for full ordinary image requires only nonzero sign evaluation.

Use the choice of unit and valuation sign of $c$ in reverse-rank §4. In detail, changing the ordinary plane loses the dimension of the ordinary evaluation image and gains at most two minus the dimension of the sign image, by reciprocity. When both images are lines the only possible new valuations are multiples of a generator $b$ of the annihilator of the sign line. For that valuation the relaxed unit is fixed modulo the ordinary line. Varying the scalar slope avoids that coset if $b$ is off the ordinary line. Otherwise changing the valuation sign changes the image of $b$ modulo the ordinary line by the noninvariance just proved. Thus a strict decrease is possible. The $D_\ell$ conditions ensure no scalar cut is undone. This reaches precisely the two groups in (14).

## 5. The scalar and terminal ranks

Use type $s$ places for scalar cutting. Retain zero evaluation on $P,\psi_0,\eta_1,\eta_2,r_t$ and on $\Delta,\theta$. Then exactly the proof of reverse-balanced §8, case A, applies. The extra $r_t$ is excluded from each scalar group by ramification at $p_t$ where the other protected ordinary classes vanish. On the sign side $\theta$ is excluded from $X_0$ at $v_1$. On the ordinary side $\psi_0$ is excluded from $Y$ at $v_2$ and the $\eta_i$ from $Y_0$ by the distinct local slopes at their own supports. Consequently one obtains
\[
 X=\Delta+\langle\theta\rangle,\quad Y=P+\langle\eta_1,\eta_2\rangle,\qquad
 X_0=\Delta,\quad Y_0=P+\langle\psi_0\rangle.
\]
Indeed any oversized space has a nonzero available evaluation on both sides of its scalar pair, and the two nonvanishing conditions for two oversized spaces can be met simultaneously. For a pair at target, avoid the one possible growing unit of $T$ as in reverse-balanced. The branch conditions do not change and the pressure $L$ on the probes is unchanged.

Use the five terminal supports with the three sign evaluations on $\Delta$ independent and the same old rays and ordinary rows as above. The scalar ranks from reverse-balanced §8 give
\[
 X_f=\langle T,c\rangle,\quad (Y_f)=\langle\eta_1,\eta_2\rangle,
 \quad X_{0,f}=\langle M\rangle,\quad Y_{0,f}=\langle\gamma\rangle .
\]
For $B$ we still have sign rank seven in eight slots and ordinary rank six. Indeed $n$ has nonzero evaluation at $q_F$ by $L(n)$, while $\Delta$ is zero there and injects on the three split linear places. The ordinary rows of $P$ retain rank three after omitting $s$, and $W,(r_t,0)$ vanish at all four sites.

Thus by reciprocity and the independent displayed global labels
\[
 X_{B,f}=\langle(c,-h),(0,c)\rangle,\qquad
 Y_{B,f}=\begin{cases}
             \langle z\rangle & \epsilon_W=0,\\
             \langle z,W,(r_t,0)\rangle & \epsilon_W=1 .
           \end{cases}
                                                               \tag{15}
\]
In particular there is no unknown sign correction for either of the two lower lifts.

We can impose the nondegeneracy of the ordinary companion pairing by reverse-balanced §5, case A. Its primitive is for $\eta_1\cup\eta_2$, independent of the ordinary modifications over the cyclic field of $w$ since the two characters are independent on that field by their private supports. The proof uses comparison of the scalar twists at the linear primes only. It does not need $u=0$ at the private places of $\eta_i$: the old scalar classes and the local parameters there are unchanged in all searches. Under finiteness, the square-order argument in reverse-euler §1 gives $c$ and $\gamma$ actual Kummer on their respective elliptic curves.

## 6. The lower test before the branch rank conclusion

We use (9) of reverse-lower before knowing that $z$ is globally Kummer. The following details justify this order. Global cochains $p,q$ of (6) exist since both obstruction classes, valued in $\mu_3$, are locally zero by the prescribed Kummer lifts. Apply the Brauer invariant theorem. Define $b_0$ by (8) and evaluate (9) just as there, using actual local choices at every place. Poitou–Tate supplies simultaneous Selmer lifts when this functional is zero. Only after $z$ is shown to be Kummer will we need that such lifts are then actual, as in reverse-lower §2.

On any branch test in $Y_{B,f}$, (9) is, up to the same fixed unit, the primary Cassels–Tate pairing of $z$ with the test.
 Indeed use the extension with middle term $B^\chi[3]$ in reverse-lower §2. The chosen global cochain lift is a cocycle, so the pairing formula takes its difference from the local Kummer lifts and pairs precisely the two residual coordinates crosswise against the dual test (Morgan–Smith, Definition 3.2). The chosen local branch lifts are allowable for this computation even when specified simultaneously with $b_0$. In particular the functional vanishes on $z$ by alternation. It vanishes on $(0,\gamma)$ by actual Kummer on the unpaired factor. It vanishes also on $W=(0,w)$ whenever $W$ is admissible for the larger test (5), by the global cocycle calculation of reverse-local-aux §2. That calculation only uses the cochain $p$ with $dp=c\cup w$. All additional places in this construction either have $w=0$, or have $c=\gamma=0$ with good branch reduction away from 3.

Valuations of tests at the three split linear primes vanish by $\Delta$ exactly as in reverse-lower. To check the intersection with $\langle w,\gamma\rangle^2$, subtract multiples of $z,(0,\gamma)$ leaving $(j\gamma,n' w)$. At $p_*$ the first projection of $W_B$ is zero while $\gamma\ne0$, hence $j=0$. The only further possible test is $W$ itself. Thus the surjectivity proof using (12) applies unchanged after dividing out this one extra test when present. In particular the functional can be killed on the entire space (5).

If $\epsilon_W=1$, force at the same time
\[
                    {\rm CT}_B(W,(r_t,0))\ne0 .                  \tag{16}
\]
This additional prescription is compatible as follows. Use an ordinary primitive $E$ with $dE=w\cup r_t$. The two characters have disjoint supports with one zero at every place ramifying the other. Thus the cup vanishes locally everywhere and hence globally as in reverse-balanced §5.

Between searches the derivative for a fixed residual lift of $W$ changes only in the second coordinate and by $\tau_-\cup w$, since only $c$ changes. Paired with $(r_t,0)$ this is precisely the ordinary primitive comparison with multiplier $\tau_-$, not $\tau_+$. Explicitly the change of primitive may be taken to be $\pm\tau_-\cup E$ by the cup rule. At old places the local cochain terms do not change: at the two supports of $r_t$ we have $w=0$, and at all other original places $r_t=0$. Equivalently the index shift on the local lower coordinate is a multiple of $w$. At good unramified places all contributions vanish, and at changing split linear supports both characters vanish. At $q_s$ the branch conditions and the parameter change are unramified. At $q_F$ both test characters vanish and the branch parameter does not change. Thus by the same calculation as reverse-lower §8 the additional functional on the two auxiliary norm choices is, up to a unit,
\[
                  \sum_v\operatorname{inv}_v
                  (r_t\cup([N\beta_{x,v}]-[N\beta_{d,v}])).
\]
By (12) this functional would lie in the span of the lower tests only if some admissible test had first coordinate in $\langle w,\gamma\rangle$ and second coordinate $r_t$ modulo that span. At $p_t$ both $w,\gamma$ vanish, the ordinary branch has pure first condition and the ordinary omitted axis has unramified condition. A ramified second coordinate there is impossible. This proves independence and therefore (16). The comparison is simultaneous with the companion central requirement, since the latter can still be changed using a commutator on the subgroup fixing $w$.

By (15) the branch primary radical is now exactly spanned by $z$ in both versions of the construction. The opposite space is torsion Kummer. Finiteness and the square-order argument give that $z$ is Kummer: the nondegenerate primary part contributes either zero or two to the primary kernel dimension on Tate–Shafarevich groups, and the opposite kernel is zero.

Finally the simultaneous Selmer lifts obtained above by killing (9) are actual by the two opposite torsion statements and reverse-lower §2. This supplies the exact lower matching of cyclic-induced-bottom (4), not just its image in the product of the elliptic groups.

## 7. Scope

The result here is conditional on §1. In particular it leaves open cases where the old pairing $h\cup w$ vanishes everywhere. Then the character $c$ can be forced in the opposite omitted-axis group, and in addition $(w,0)$ can be forced in the branch group. The scalar Euler inequalities and the availability of both kinds of split multiplicative places are separate limitations. This argument does not classify all such failures or show that those cases have points by some other method.
