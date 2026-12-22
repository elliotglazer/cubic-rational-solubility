# One nonsplit branch at three

Assume the arithmetic and geometric identifications of pair.md, including those used in tworanks.md. All the conclusions of pair.md hold in **degree 128 uniformly**. The modifications of centers.md and auxiliary.md can be retained. At the auxiliary cubic completions at three, the difference between the global exchanged pair lift and the projection of a local two-layer lift of the mark may be taken to be the restriction of a single difference over each cubic completion. This last assertion is local. The remaining cyclotomic completion, and any global correction by an additive character, require separate arguments.

## 1. The local data

Choose the totally imaginary initial field of degree eight with
$$
 k_0\otimes\mathbf Q_3=K_0\times K_0\times\mathbf Q_3(\zeta).
$$
At a numerator use $K_0=\mathbf Q_3(\zeta_9+\zeta_9^{-1})$, $T_0=1$. At a denominator use $K_0=\mathbf Q_3(\pi)$, $\pi^3=3/2$, $T_0=q$. In both cases $K_0$ is totally ramified cubic, and $M=K_0(D)=K_0(\zeta)$ is quadratic ramified. Let $K'$ be the unramified quadratic over $K_0$.

In both cases $b/T_0$ is a cube in $M$, and the mark on the normalized scalar $T_0$ is locally Kummer over $K_0$. At a numerator, $[q]=0$ and $[P]=\pm[\zeta]$ over $\mathbf Q_3(\zeta)$, so both admissible scalars from rm.md become trivial in $M$. Restriction and corestriction through the quadratic extension give the assertion. At a denominator use $[P]=0$ and explicit.md. Choose $Y_0\in M$ with $bY_0^3=T_0$.

On each $K_0$ factor take eight roots over $K_0$ in the interpolation step of degrees.md. At **one** of these sixteen roots require the final quadratic step to be $K'/K_0$. At the other fifteen require the final step to split. Throughout use points arbitrarily close to the same point
$$
                         X=0,\qquad Y=Y_0 .
$$
To realize either prescription at the Eckardt center take $s\in K_0^\times$ sufficiently small, take $R\in K_0^\times$ sufficiently small of the desired square class, and solve near $Y_0$
$$
                bY^3=T_0+D s(3R+D^2s^2).
$$
The derivative at $Y_0$ is nonzero. Formula (1) of pair.md gives precisely $x^2=R$, $X=x+sD$, and
$$
                   T=T_0-x(R+3D^2s^2).
$$
Both geometric outputs are near $T_0$, hence of that cube class in their fields. Choose the data in the usual open conditions. The prescribed square classes, nonvanishings and neighborhoods persist on perturbing the direction or replacing the center by a sufficiently close one. For the completion requiring two prescriptions, interpolate the two directions at zero and one and use seven roots very near the split choice and one very near the nonsplit choice. Elsewhere repeat the split choice. Use the original local data at the cyclotomic completion or any admissible pair there.

## 2. The mixed parity

The split pairs have even total mixed index. At the nonsplit branch the scalar over $K'$ has class $T_0$. For a denominator the mixed index is odd by the comparison of degrees.md. At a numerator use the toric calculation in tworanks.md, §One local pair. This calculation requires only $\alpha=0$, the torus and period description over the cyclotomic completion, and $\sigma=\chi$ nonsplit. The assumption that all lines split there was used for the mark and is unnecessary here. In fact on $K'(\zeta)$ the first mixed image at the trivial scalar is $lH$, where $H=K'(\zeta)^\times/K'(\zeta)^{\times3}$ and $l$ is the toric kernel line. The proof of the scalar action on the kernel in tworanks.md uses the dual pair of toric isogenies and applies unchanged.

The two conjugation eigenspaces of $H$ both have dimension seven. Indeed the invariant space is the cube quotient over $K'$, which has degree six over $\mathbf Q_3$ and does not contain $\zeta$. The whole space has dimension fourteen by the local unit formula. Thus the descended Kummer dimension is seven in either convention for the signed isogeny. Its rational kernel dimension is zero or two by the scalar action. This proves odd index. The cyclotomic completions supply even mixed indices as in pair.md. No support computation in the interpolation or choice of additional primes requires splitting of the quadratic step at three. Thus $[k:\mathbf Q]=2\cdot8\cdot8=128$ as asserted, with the same finiteness assumptions as in pair.md for rank conclusions.

## 3. Comparing literal pair lifts

Fix the signed first representative of the mark and a local length-two Kummer lift over $K_0$ at the scalar $T_0$. Fix also roots of the two constant first labels in the ordering field's separable closure, compatibly with the first representative. Compare nearby twists to this one by the unique cube root of $T/T_0$ sufficiently close to one. This identifies the actual first representations, since the scalar automorphism acts trivially there. In each completion take the corresponding restriction of the fixed local Kummer lift.

The two global points of pair.md have, after this identification, constant length-two Kummer representatives locally near the chosen point, modulo coboundaries with trivial first component. Here are details concerning the first division choices. On the first axis the equation is $y(y+bT)=x_E^3$ and the point satisfies
$$
                  y=bX^3,\qquad y+bT=b^2Y^3,\qquad x_E=bXY .
$$
The first-division cover described by the tangent function has coordinate $r^3=y$ off the zero. On the open where $y+bT\ne0$ it is equivalently given by $r_1^3=y+bT$ with $r r_1=x_E$. These descriptions glue on the common open and the second one is étale across $X=0$. If $\beta^3=b$, the chosen first root $r=\beta X$ extends as $r_1=\beta^2Y$, so the division choice is continuous even at the zero. This is the ordinary cyclic first isogeny cover, since the divisor of the tangent function is three times the nontrivial kernel divisor. The same calculation applies on the conjugate axis. Any fixed generator change or negation can be applied on the whole neighborhood.

Over a finite splitting extension choose one more division of this fixed first division at the limiting point. The division map is étale in characteristic zero, hence there is a unique nearby such division over that same extension for nearby points. Comparing with each conjugate gives a locally constant difference in the finite torsion group, since subtraction is continuous and that group is finite. The same neighborhoods can be chosen after extending the base to $K'$ by using the compositum. This proves the assertion about representatives and hence about the divided difference
$$
                    (Z-\operatorname{pr}Y_{\mathrm{loc}})/\lambda
$$
between the marked pair point lift and the projected local lift. In particular it is a common restriction even after quotienting by projected opposite first Kummer images. This argument does not require this common difference to vanish.

## 4. Other numerator places

For the stronger unramified upper condition in C10/stopping.md take a single unramified degree-eight completion of the initial field at each numerator $p\ne3$, as suggested by C10. Both signs split there. Whenever $\psi\ne0$, use the existing input of pair.md with both outputs nonzero unramified classes. If $\psi=0$, then $p\ne2$ since $2^8\equiv4\bmod9$. Here both entries of $b$ are cubes. Take $X=(x,x)$, $bY^3=(1,1)$, giving $T=1-x^3$, $T'=1+x^3$. One can obtain any prescribed nonzero residue classes $[a],[a']$ for these two values. Indeed over $\mathbf F_{p^8}$ the smooth projective model of
$$
                  u^3=(1-x^3)/a,\qquad v^3=(1+x^3)/a'
$$
is a geometrically connected degree-nine cover of the $x$-line by the disjoint simple zero sets of the two radicands. Its six branch points have inertia order three, so the genus is ten. The point count $p^8+1-20p^4>27$ suffices to avoid all six branch fibers and infinity. Lift $x$ and perturb on the surface into the open set as in pair.md. The two classes persist at the final completions if the interpolation roots split locally or give one field of degree eight. This supplies the full unramified upper condition by the stated C10 local calculation.

## 5. Optional degree 64

The initial totally imaginary field can instead have degree four, with completions $K_0\times\mathbf Q_3$. Use exactly one nonsplit branch among the eight $K_0$ roots as above. In the denominator case take all eight rational inputs with paired split branches of class $q$ near $X=0,bY^3=q$. Their mixed indices are even in total, and §3 applies. For the numerator case the rational completion must supply the cyclotomic field in the final quadratic projection. Write $F=\mathbf Q_3(\zeta)=\mathbf Q_3(D)$. Over $F$ take the ordered components
$$
 X=D(x,1),\qquad bY^3=D^3(\zeta+x^3/2,-\zeta^2-x^3/2)
$$
for $x\in\mathbf Q_3$ sufficiently small and nonzero. The entries on the right are conjugate, and the two coefficients of $b$ have classes $\pm[\zeta]$ in the same order. Choose $Y$ with conjugate entries, regarded as an element of the rational ordering algebra. In the direction formula, $s=(x-1)/2$ is rational, and $R=D^2(1+x)^2/4$ is nonsquare rational. Thus these are rational projection data. The scalar over $F$ is $D^3(\zeta-x^3/2)$, of class $[\zeta]$, admissible. This point is precisely that of C10/lower.md §3 up to the common scaling by $D$. The mixed contribution over the cyclotomic field is even.

The degree reduction for pair.md follows independently of the primary calculations. For the stronger compatibility of the local corrections use additionally the conjugation calculation in C10/lower.md §3. That calculation makes the two discrepancies equal in the common quotient and permits an invariant representative on the opposite pair. It therefore descends from $F$ to $\mathbf Q_3$ by restriction and corestriction. This is a comparison of residual representations, which are independent of the two scalar twists. The identifications of the first division choices use the same origins and roots as §3. For §4 and for reducing the number of active poles use a single unramified degree-four initial completion instead of degree eight. The same bound $p^4+1-20p^2>27$ applies in §4 since $p^4\equiv1\pmod9$ implies $p\equiv\pm1\pmod9$. At the remaining old primes use two copies of the ordinary cyclotomic algebra, and retain the auxiliary split prescriptions when needed.
