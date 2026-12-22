# A paired point with a rational tangent parameter

Assume the hypotheses of pair.md. One may additionally require that the auxiliary point $Q=(X,Y)$ on $V:\Im(bY^3-X^3)=0$ giving the pair has a split nodal tangent section. One may take the ground field after all steps of degree prime to three, disjoint from any prescribed finite extension. All conclusions of pair.md, including both odd indices, apply **on that field after** splitting the node. This does not yet claim any primary correction. The point is to obtain a rational tangent parameter with a rational parameter value representing this already admissible scalar.

Use $N$ for the norm of the ordering algebra and $\chi,\sigma$ for the two signs as in pair.md. The tangent discriminant of $Q$ modulo squares is
$$
                            h(Q)=N(XY)
$$
by centers.md §2, since the extra constant $b\bar b=q^2$ is a square. Throughout the local prescription one may perturb away from the lines and away from all undesired Zariski closed loci, keeping strict local inequalities. The quadratic field of interest is obtained by adjoining $\sqrt{h(Q)}$.

## 1. Parities over the other quadratic extension

Let $K$ be a totally ramified odd-degree field over $\mathbf Q_3$, let $K'$ be its unramified quadratic extension and $K''=K(\sqrt3)$. Its cyclotomic quadratic extension is $K(\sqrt{-3})$. These are the three distinct quadratics, since $-1$ is nonsquare in the residue field and $v_K(3)$ is odd. For a factor $A$ of dimension $g$ with the signed isogeny of tworanks.md, defined over $K$, the indices satisfy
$$
              d_{K'}(A)+d_{K''}(A)\equiv g[K:\mathbf Q_3]\pmod2 .
$$
Indeed each extension splits the completed local point groups, kernels and cokernels at three into its two signs. The common untwisted index occurs twice and the other two twists differ by $\chi$. Their sum is the displayed right side since the two isogenies compose to multiplication by $-3$. In particular the mixed parity is unchanged, while the elliptic parity flips.

In the short equation $y^2=x^3+c^2$ with $c\in K^\times$, the elliptic parity over $K'$ is zero for a cube $c$ and one otherwise. The difference is Lemma mixedpairthree:cube. For the base value use its proof. In the case of a cube, the image has no valuation grade and every internal grade is either full or zero. On the ramified cyclotomic extension over $K'$ each full internal grade has even positive dimension since the residue degree is two, and the top grade is negative. This proves the assertion. A quadratic sign trivialized by adjoining $\zeta$ does not change these parities on either even-degree extension.

At a numerator, use
$$
                    K=\mathbf Q_3(\zeta_9+\zeta_9^{-1},\sqrt[3]2).
$$
The real cyclotomic cubic and $\mathbf Q_3(\sqrt[3]2)$ are distinct since the latter is not Galois and $2$ is not a local cube. Hence the degree is nine. This compositum is totally ramified. Indeed in its normal closure with $\zeta$, the Galois group over $\mathbf Q_3(\zeta)$ is the elementary plane with characters from $\zeta,2$. Under conjugation over $\mathbf Q_3$ the first character is invariant and the second inverted. Any unramified cubic quotient must therefore factor through the cyclotomic ninth-root extension, which is totally ramified. The residue degree of $K$ divides nine, so is one. At scalar $T=1$ the mark is Kummer by matching.md §1. The mixed index over $K'$ is odd by the proof of matching.md §2, with both eigenspace dimensions now $2[K:\mathbf Q_3]+1$. The distinguished short parameter is $1/(2q)$, a cube over $K$. Consequently the indices over $K''$ have parities $(1,1)$.

At a denominator take $K=\mathbf Q_3(\sqrt[3]{3/2})$ as in degrees.md. Both $T=q$ and $T=1$ are admissible over $K$, as proved in pair.md §2. Over $K'$ they give odd and even mixed indices, respectively, by degrees.md. Their distinguished short parameters are $1/2$ and $1/(2q)$. The first is not a cube, the second is a cube over $K$. Thus over $K''$ the two parity pairs are respectively $(1,0)$ and $(0,1)$.

## 2. Isolating one nonsquare Hessian

Work over $K$ as above. Since $b/q$ is a cube in $K(D)$ in either case, rescale $Y=Y_0 y$ with $bY_0^3=q$. This does not change the Hessian square class since $N(Y_0)^3=q^2/(b\bar b)=1$. The equation is
$$
                \Im(X^3)=q\Im(y^3).
$$
Let $A=(1,0)$, $B=(0,1)$ in these coordinates. Both are Eckardt points. Near $B$ the scalar class is $[q]$, trivial in the numerator case. We show that for a suitable center $C$ arbitrarily close to $A$, a line through it has residual points near $B$ with one square Hessian and one of class $3$. For the same center a second line has both Hessians square and residual points near $B$.

Fix a sufficiently small nonzero $x\in K$ and take $\epsilon\in K^\times$ sufficiently small relative to $x$. Put
$$
  X_1=x+\epsilon D,\qquad X_2=\epsilon D,\qquad y_j=1+h_jD,
$$
where $h_j\in K$ is the unique small solution of
$$
            q(3h_j+D^2h_j^3)=\Im(X_j^3).
$$
The norms of $y_j$ are squares and those of the two $X_j$ have classes $1,3$, since $-D^2=3(1-4u^3)$. Both points are near $B$. Put $\Delta=h_1-h_2$. Then $h_2=O(\epsilon^3)$ and $\Delta/\epsilon\to x^2/q$. Parametrize their chord by
$$
             X=tx+\epsilon D,\qquad y=1+(h_2+t\Delta)D .
$$
The leading coefficient of $\Im(X^3)-q\Im(y^3)$ is $-qD^2\Delta^3$, and its quadratic coefficient is $3x^2\epsilon-3qD^2 h_2\Delta^2$. The roots include zero and one. The third therefore goes to infinity as $\epsilon\to0$, and the point $C$ on the chord tends to $A$ since $y/t\to0$, $X/t\to x$. The roots are distinct. The first line and its open requirements thus persist after a small change of $C$.

For the second line start at $A$ with residual pair given by $X=x+sD$, $X'=-x+sD$, $y=y'=1+hD$, where $s$ is nonzero sufficiently small and $h$ is chosen by the same equation. Both residual Hessians are squares. Their scalar classes are $[q]$, and the prescription is open for centers sufficiently near $A$. Fix this line before taking $\epsilon$ small above. Interchanging $X,y$, replacing $q$ by $1/q$, gives the analogous construction for both outputs near $A$, of trivial scalar class, with center near $B$. The scalar in the original equation is then close to $-1$.

## 3. Global realization

Choose a totally imaginary initial field $k_b$ of degree $2[K:\mathbf Q_3]+2$ with completions $K,K,\mathbf Q_3(\zeta)$. Use the usual split or cyclotomic completions of pair.md at all other old places. Include two and all small residue characteristics there. Impose the initial disjointness by a fresh totally ramified prime as before.

First choose a global center $C$ on $V$ by one preliminary quadratic projection from the rational Eckardt point $A$. At the first $K$ completion take the center of §2 giving near-$B$ outputs. At the second take an ordinary near-$A$ center in the numerator case and the special near-$B$ center of §2 in the denominator case. At the other specified places use a center arbitrarily near $A$. Each center can be perturbed locally in $V$ so that the residual points on the projection line from $A$ are distinct and the projection is in its open locus. The other center on the line has coordinates $(-\bar X,Y)$ in the original coordinates. It too is near the corresponding $A$ or $B$. This follows at $B$ from $X$ small, with $Y$ unchanged. At every extra center over the cubic completions choose only the second, two-square prescription of §2. At all other old completions take the open prescriptions of pair.md, including the extra cyclotomic factor at three. The corresponding projected inputs at $A$ deform to nearby centers, so this is legitimate.

Approximate the preliminary projection directions by one global direction. At a fresh sufficiently large place split in the prescribed fixed data use the nonsplit ramified quadratic prescription of pair.md §4, so the field $k_0=k_b(C)$ is quadratic and disjoint from those data. All specified old places split in this preliminary step. We may ensure that $C$ belongs to the required Zariski open set of centers from centers.md §3 by choosing a general direction. Indeed projection from $A$ is generically finite on the surface, and the image of a proper closed set in that open locus is not dense.

Over $k_0$ perform the moving-center interpolation of centers.md §3 and degrees.md in degree eight, followed by the quadratic step yielding the point $Q$. For each of the one or two special completions over three use one root near the special two-point input and seven near the two-square input. Elsewhere repeat the indicated ordinary pair. Choose the global affine direction line by two-point interpolation locally. In particular at the other cubic completions use only square Hessian inputs. As before, impose the Eisenstein condition for the interpolation field and the quadratic ramification condition for the final residual intersection at separate good primes split in the fixed data. The latter prime can be reserved before choosing the center so that $C$ is close to $A$ there. At any primes added to make the ring of integers away from the old set a PID, or at further good primes where a representative of $C$ needs rescaling, choose directions with unit leading coefficient and resultant by the good reduction argument of centers.md §3. Only ordinary unit output and good reduction are needed at those added primes.

Require also that the Hessian extension itself be disjoint from the fixed data, as follows. Before the preliminary step reserve one sufficiently large good place split in the fixed data, with $C$ near $A$ there. At this place, in the split ordering coordinates take $X=(z,1)$ with $z$ of valuation one and
$$
                        bY^3=(z^3+t,1+t)
$$
with $t,1+t$ unit cubes. Such residues exist by the Fermat cubic point count, then lift by Hensel. The coefficients of $b$ are cubes by the splitting assumption. Both scalar outputs at the Eckardt center are units and $h$ has valuation one. These requirements persist for the moving center and nearby directions. The preliminary, interpolating and residual extensions all split at this place. Thus adjoining $\sqrt{h(Q)}$ is genuinely quadratic, ramified there and disjoint as required.

The ray prime and resultant proof of pair.md gives the same control of the support of $T$ before adjoining $\sqrt h$. No optional odd elliptic switch is needed. In particular all fresh ramified scalar places away from the protected set lie above a single good prime where the local line action has order dividing two. The mark is in the first Selmer group by the original local conditions, and remains there after the last quadratic extension.

## 4. Checking the indices after splitting the node

At the cubic completions every ordinary output has square Hessian, so both indices occur twice. Exactly the exceptional branches of §1 have Hessian of class three. Their total contribution is $(1,1)$ in either case. At three on the extra cyclotomic factor the contribution is even for both indices: on a field containing $\zeta$ the index is $g[L:\mathbf Q_3]/2$, and summing over the new quadratic algebra doubles it. At complex places the total contribution is even by the total degree divisible by four. At the other old places away from three the cyclotomic character splits, hence both indices vanish.

At a new scalar ramification prime, if the cyclotomic sign was already split then again both indices vanish. Otherwise $h$ is a unit modulo squares there. Indeed over the local ordering algebra, which is unramified or split at this good odd prime, the two entries $bY^3,X^3$ must have equal valuation in each component, since the valuation of their difference is not divisible by three. Thus $X,Y$ have equal valuation in each component and $N(XY)$ has even valuation. A nonsplit Hessian extension is therefore the unramified quadratic, which splits the cyclotomic sign. A split one simply duplicates both indices. Other good places retain good reduction for the scalar twist by the original support argument, and contribute zero. This verifies both parity sums over the final field. The actual pair points come by restriction, and nontorsion is preserved by extension. The total degree here is $64(2[K:\mathbf Q_3]+2)$, at most 1280. The rank statements use exactly the finiteness hypotheses of pair.md over the final field.

## 5. The tangent parameter and boundary

The final point $Q$ may be taken off the lines, with a general tangent plane meeting the nine boundary lines in distinct smooth points. This is an open condition. A general tangent plane avoids each of the finitely many boundary intersection points because its containing a fixed point imposes the corresponding nonzero polar equation. A general point lies off all lines and has nonzero Hessian. Such an additional Zariski open can be imposed at the approximation stage by varying the local residual point on the smooth surface. At each simple residual root, projecting from the center is locally invertible on that branch.

The tangent plane at $Q$ cuts an irreducible nodal cubic. Indeed a reducible singular plane cubic has a line through its singular point, except when that point is singular on a remaining irreducible conic, which cannot happen. Its normalization by lines through the node is a rational parameter line, and both preimages of $Q$ are rational by the Hessian square. Send either one to infinity. Writing the normalized map by homogeneous cubics, the scalar pulls back to a degree-nine form. Its nine simple zeros are exactly the intersections with the boundary lines, since the generic tangent plane meets each away from all the others, transversally, and $Q$ is off the boundary. They form the same transitive orbit with stabilizer of order twelve as in pair.md. Thus there is a rationally parametrized family based at this very point, with scalar norm of degree nine and with a rational base parameter of admissible scalar. This section makes no assertion that other specializations are admissible without further work on the central character.

## 6. An optional probe place for a lower correction

Reserve a sufficiently large prime split in the prescribed finite fields, in particular the entire line field, before the preliminary quadratic step in §3. At this prime keep the center sufficiently near $A$. We may arrange a completion of the final ground field in which the scalar is a unit with good reduction and **exactly one row of three tangent roots collides on reduction**, with all three pairwise distances of valuation one. All other distances have valuation zero. The prime may remain unramified quadratic in the Hessian step, which has no effect on these valuations or on the splitting of the original data. This prescription does not change the parity calculation.

Use split coordinates
$$
    (x,y,z,w)=(X_1,\sqrt[3]{b_1}Y_1,X_2,\sqrt[3]{b_2}Y_2),
      \qquad y^3-x^3=w^3-z^3=T .
$$
Choose $x=-1+\varpi,\ y=1$, for a local uniformizer $\varpi$. On reduction choose $w^3-z^3=2$ with $zw\ne0$ and $z^3\ne-1$. The smooth projective Fermat cubic has at least $Q+1-2\sqrt Q$ points over a residue field of size $Q$, and the exclusions and points at infinity remove a bounded number. Lift $w$ for the specified $x,y$ by Hensel. Then $z^3+w^3\ne0$ on reduction. The point projects regularly from $A$, since $z\ne\pm1$ on reduction. The second scalar in the projection is $1+z^3$, also a unit. These are open conditions, so the moving center and interpolation used in §3 can achieve them. All components of the point are units, so the Hessian extension is at most unramified quadratic there. The reduction of the chosen point is off every line. In the three families of lines of this diagonal cubic, pairing the four cubes into opposite pairs would require either $T=0$ or $z^3=-1$ here. These families exhaust the lines since the three pairings give twenty-seven distinct lines on a smooth cubic.

Here is a direct calculation of the tangent parameters. On tangent directions $(d x,d y,d z,d w)$ use the projective coordinate
$$
                       s=\frac{x\,d y-y\,d x}{z\,d w-w\,d z}.
$$
Both forms kill the radial vector. Together they are independent on the tangent plane modulo that vector, since their common vanishing there forces the two pairs to scale by the same factor, using $T\ne0$. The preimages of the nodal point satisfy
$$
                          s^2=zw/(xy).
$$
Indeed the first-order equation identifies $y^2d y-x^2d x$ and $w^2d w-z^2d z$; taking squares and using
$$
 (y^2d y-x^2d x)^2-(y^3-x^3)(y(d y)^2-x(d x)^2)
                           =xy(x\,d y-y\,d x)^2
$$
gives the assertion from the second-order equation.

For the boundary line $x'=\zeta^i y',\ z'=\zeta^j w'$, its intersection with the tangent plane has
$$
      (y',w')=(w^2-\zeta^j z^2,\ y^2-\zeta^i x^2)
$$
up to scale. Substitution gives the corresponding direction
$$
        s_{ij}=v_j/u_i,\qquad
        u_i=\zeta^i(x+\zeta^i y),\qquad
        v_j=\zeta^j(z+\zeta^j w).
$$
Let $\tau$ be either preimage of the node and take $\theta_{ij}=1/(s_{ij}-\tau)$, sending that preimage to infinity. The parameter is defined over the local field of the chosen branch. A global coordinate with the same node at infinity can be adjusted by an affine change to agree to arbitrary local precision there.

On reduction $u_0=0$ with valuation exactly one before reduction, while $u_1=-u_2\ne0$ and $u_1^2=-3$. The three $v_j$ are nonzero and distinct since $z^3+w^3\ne0$ and $z^3-w^3\ne0$. No two are negatives, since they sum to zero and none vanishes. The six directions with $i\ne0$ therefore have distinct finite reductions. None equals $\tau$ on reduction, since this would imply $v_j^2=3zw$, contrary to
$$
                           v_j(v_j^2-3zw)=z^3+w^3 .
$$
The remaining three parameters are $u_0/(v_j-\tau u_0)$. They have valuation one and their pairwise differences have valuation one. This proves the assertion. An integral translation can keep the same distances and avoid any bounded list of unwanted residue values. The tangent parameterization by lines specializes with no base point here, because the reduced tangent section has no line through the nodal point. Consequently a finite parameter avoiding the indicated boundary residues gives a unit scalar in primitive coordinates.
