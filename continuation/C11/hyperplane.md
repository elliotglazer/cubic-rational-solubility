# C11 · Counting hyperplane degree on the Tate circle and its branches

Provisional, 22 December 2026. Assume the split multiplicative hypotheses of `circle.md`. Let $d=\deg u$, suppose the signed map is nonconstant with $t$ nonconstant, and use the intersection numbers of `paper/signeddegrees.tex`, §4 pulled back to the normalization. Write $I=\Gamma.O$, $I_\pm=\Gamma.\widehat{\pm P}$, $I_*=I+I_++I_-$, $e_0=\Gamma.E_0$, $h_O=\Gamma.H_O$. Let $k$ be one third of the degree of the pullback of a hyperplane by the source map to the ordinary projective Fermat cubic (forget the square root coordinate). Then
$$
 k=I_*+d-e_0=\deg t+I+h_O .
$$
There is a nonnegative integer $M$ and a number $e$ with
$$
                         k=e+9M,\qquad 2\le e\le d .             \tag{1}
$$
Here $e$ is the total degree of the nonconstant reductions onto the six opposite-pair lines, per fundamental period of the target. Every other nonconstant projected reduction has total degree divisible by nine after grouping into wild inertia orbits.

In particular when $d=5$, $I_*\le12$ by the project tangency bound, and $e_0\le1$. This leaves only
$$
                    k\in\{4,5,11,12,13,14\}.
$$
If $d=5$ and $M=1$ there is just one wild orbit of nonconstant components outside the six lines, of combined degree nine. It must project onto a coordinate line, since a component with all coordinates nonzero and nonconstant $\bar g$ at the critical scale is excluded by `frobenius.md`. We verify the case of constant $\bar g$ below as well.

## 1. The characteristic-zero degree

In notation of `circle.md`, the three coordinates $r_i$ together with a fourth equal to one have elementary symmetric functions $-t,(t^3-\sigma)/(3t),g^2$ in the first three, where $\sigma=1+3g^2$. At each point of the target normalization put $a=\operatorname{ord}u$, $b=\operatorname{ord}t$, $c=\operatorname{ord}\sigma$. The source map is étale of degree three, so by the Newton polygon the local pole contribution per lift is
$$
                   \max(0,-b,(b-c)/2,2a/3).
$$
When $3b=c$ any cancellation in the second coefficient is harmless since $(b-c)/2=-b$.

For clarity one can sum pointwise with the divisor formulas of `paper/signeddegrees.tex`, §§1,4. Away from $s=0,\pm1$ the local answer is the sum of the intersection orders with $O$ and $\widehat{\pm P}$. At $s=\pm1$ it is the same. Indeed if the point meets $O$, it is on the outer component only, and $b=2o+c$ for the intersection order $o$ with $O$. At $\widehat{\pm P}$ the order of $t$ is minus the contact order, and elsewhere $0\le b\le c$.

At zero denote the local orders with $E_0,H_O,H_++H_-,O,\widehat P+\widehat{-P}$ by $r,h,v,o,p$. Then
$$
              a=3r+h+v,\qquad c=-2a,\qquad b=2o-p-2r-v .
$$
If $h>0$ then $v=p=0$. If $v>0$ then $h=o=0$. If both vanish, $o=p=0$. Substitution gives the maximum $o+p+2r+h+v$ in every case. Summing proves $k=I_*+d-e_0$. The other equality follows from $I_*=3I+d+e_0+h_O-b'$ and $\deg t=2I+2d-b'$ in the same paper.

## 2. Degree via the residue maps

We give the counting argument to avoid assuming that every projected component occurs with multiplicity one on some fixed algebraic model. Work on the geometric source Tate curve with the three $r_i$ and one. Draw the Tate circle with the finitely many paths to the zeros and poles of the $r_i$, keeping common paths only once. Subdivide edges at changes of the minimum among the four coordinate valuations. These valuations are affine along the edges by Laurent expansion or the divisor slope rule, and constant in every open disc off the graph. All branch points and break points have rational radii.

At a vertex, normalize by a coordinate of minimum valuation and reduce on its geometric residue line. Regard the projective map there as extended across all common zeros and poles by taking ratios. On each edge the dominant ratios have constant leading values, since no zero or pole of an individual ratio lies off the edge in a side direction and the tied coordinates have equal slopes. Equivalently a reduced nonzero ratio at an interior point of the edge can have zeros or poles only in the two edge directions, and has order zero there when its two coordinates tie throughout the edge. The constant projective value along the edge is the value of the adjoining residue maps at the attachment points. The same statement applies to the rays to ordinary marked points.

Choose a hyperplane over an unramified extension with reduction avoiding these finitely many constant values, the images of all constant residue maps, and the finitely many attachment images. Also avoid containing a nonconstant residue image. Every zero of its pullback then lies in a free direction of a nonconstant residue map. In such a direction some dominant coordinate is a unit after scaling, all ratios with that denominator remain bounded without poles in the open disc, and the number of zeros is the order of the reduced hyperplane section there by the Newton polygon. Thus the total hyperplane degree is exactly the sum of the geometric projective degrees of these nonconstant residue maps, with inseparability included.

The shift by a third-period on the source gives three equal contributions over each corresponding vertex on the target. The lifted coordinates on a chart of the target are given by the Tate uniformization, so wild inertia acts on the three labeled coordinates without permutation in each lifted chart. We can therefore count $k$ on the target, choosing one lift of each vertex. A nonconstant residue on an opposite-pair line has degree $\deg\bar g$, as the signed square root determines the sign in the formulas of `circle.md`. Hence their combined degree $e$ is at most $d$, and it is at least two by the circle argument.

## 3. Every remaining orbit costs a multiple of nine

Suppose a nonconstant geometric residue is not on an opposite-pair line. Normalize by a dominant coordinate. All three of its leading pair sums $A,B,C$ as in `frobenius.md`, §2 are nonzero. The Fermat identity of `notes/fano-signed-skeleton.md`, §2 gives
$$
           v(L)=1/3,\quad ABC=\overline{L/3^{1/3}}^{\,3}
$$
where $L$ is the sum of the four normalized coordinates before reduction. The choice of dividing coordinate is immaterial. A tame centre is impossible by the project note.

If all four coordinates are nonzero then the ratios are cubes by `frobenius.md`, §2. If exactly one coordinate vanishes, the other three sum to zero. Their product agrees with $ABC$ up to sign, so for any ratio $r$ between two of them we have $r(r+1)$ a cube. Its derivative gives $(2r+1)dr=0$, hence $r$ is a cube, including the constant case. Two vanishing coordinates would already give an opposite pair. Thus in all cases the projective degree is divisible by three.

An orbit of at least three under wild inertia therefore has combined degree divisible by nine. For an invariant disc with nontrivial residual translation group the preceding argument applies in its invariant field exactly as in `frobenius.md`, §3. This supplies the additional factor of three. For trivial residual action, the orders of $\overline{L/3^{1/3}}$ are divisible by three by the open-disc argument applied to $L$ itself. Here $L$ is meromorphic in the lifted parameter with all coordinate ratios defined over the ground field in that chart, and there is no tame centre. Hence $ABC$ is a ninth power. Taking cube roots of the entire normalized residue tuple now permits a second application of the argument, proving divisibility by nine again. This proves (1).

When $d\le10$ a nonconstant residue outside the opposite-pair lines with all four coordinates nonzero would necessarily have $v(g)=0$, $v(t-1)=1/3$ and hence $v(R-1)=1/3$. If $\bar g$ were constant then `wild.md`, §1 makes $\overline{(R-1)/3^{1/3}}$ constant as well. The symmetric functions of the three coordinates are then constant, forcing each coordinate constant. Otherwise the strengthened bound at the end of `circle.md` applies. Thus the only remaining nonconstant images are coordinate lines, as asserted.
