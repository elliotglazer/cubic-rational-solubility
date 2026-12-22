# Different radii for center balls and mirror tubes

A supplement to fano-picard-exchange. This proves the period bound for exchange and either sign under its hypotheses when $A=M/3\ge45$. The same distance improvement applies whenever its list of allowed ends and the same global elementary lengths away from three are available.

## 1. Global separations

Use $A=M/3$, not merely its three-primary part. The determinant of any binary Gram matrix on $K$ is divisible by $A$. At a prime over $\ell\ne3$ the nonunit elementary divisors have valuations $e,e$ where $e=v_\ell(M)$, since the complementary lattice splits in the two axes. The claim follows by taking minors. In particular $|H(f,x)|^2\ge A$ for an isotropic and a nonorthogonal integral vector. For two distinct cusps the stronger three-part estimate gives $|H(f,f')|^2\ge3^{d-1}A$.

Take a center radius $R$ with $\cosh R=6.01$ and a mirror radius $r$ with $\cosh r=2.01$. Take all centers, including those on mirrors. Two distinct centers are separated by at least $2\operatorname{arcosh}\sqrt A>2R$, by the Gram determinants for two unit centers and the high-center pairing argument in fano-picard-exchange §4 otherwise. Two distinct norm-two mirror tubes are disjoint, since the squared pairing is at least $4+A$, using the previously proved exclusion of equality to four. For a center not on a mirror the squared hyperbolic sine of half their distance is at least $(A-2)/2$, giving distance greater than $R+r$. All these neighborhoods miss the cusp horoballs with $D_0=6.68$, since
\[
         6.68 e^R<2\sqrt3 A,\qquad
         6.68 e^r<\sqrt3 A .
\]
The only overlap left is between a center ball and the tube **of a mirror through it**. The following potential gives the required precise charge on that overlap.

## 2. A joint estimate

Write $P=\cosh R-1=5.01$, $p=\cosh r-1=1.01$. We show that a tube together with all the incident center balls carries at least
\[
       2\pi p\,(\text{mirror intersection number})
         +2\pi(P-p)\,(\text{number of center hits with multiplicities}).
\]
Every marked center on this mirror contributes at least $2\pi P$ since its multiplicity in the mirror is at least its order of approach to the center.

In ball coordinates $(x,y)$ based at a center, the mirror has equation $x=0$. Put $a=|x|^2,b=|y|^2$. Use the potential
$\Phi=-2\log(1-a-b)$.
It is the supremum over $s,t\ge0$ of
\[
      s\log a+t\log b
        -s\log s-t\log t+(2+s+t)\log(2+s+t)-2\log2 .
\]
Indeed the maximizing pair is $(2a,2b)/(1-a-b)$. Use zero times a logarithm equal to zero on the boundary.

Restrict the supremum first to $s\ge p$. The resulting plurisubharmonic function $\Phi_p$ differs from $\Phi$ only where $2a/(1-a-b)<p$, precisely the radius-$r$ tube. Its difference there depends only on distance to the mirror, since putting $s=p$ and optimizing $t$ gives $t=(2+p)b/(1-b)$ with $p\log(a/(1-b))$ the only dependence on $a$ in $\Phi_p$. In particular this modification is independent of which center was used to write the coordinates. The difference has singular part $p\log|x|^2$ along the mirror.

Now restrict to $s\ge p$ and $s+t\ge P$. The new potential $\Phi_{p,P}$ is plurisubharmonic and agrees with $\Phi_p$ outside the radius-$R$ ball. Indeed if the unrestricted sum was at least $P$, imposing $s\ge p$ cannot decrease the sum, by the formula for $t$ just given. Near the center the singular part is
\[
                  p\log|x|^2+(P-p)\log(|x|^2+|y|^2)
\]
up to a bounded term. For sufficiently small $a+b$ the maximizing sum is $P$ (reduce either parameter still above its lower bound otherwise). With that sum fixed, the maximum of the linear terms is $p\log a+(P-p)\max(\log a,\log b)$ and all the remaining terms are bounded. Away from the coordinate axes all suprema are continuous convex functions of the two logarithms. Extension across the axes uses local upper bounds and the displayed limits. Thus these are genuine local positive potentials, also after pullback to any curve not lying in the mirror.

On the torsion-free target level combine the difference $\Phi_p-\Phi$ in the tube with the adjustments $\Phi_{p,P}-\Phi_p$ in the disjoint incident balls. Each is invariant under the corresponding stabilizer since the first depends on mirror distance and the second on the two distances to mirror and center. Equivalently patch local potentials modulo the original smooth potential transitions. Their differences from the original potentials glue to one locally integrable function on the source curve, compactly supported away from the cusp ends. Local finiteness and strict separation are as in fano-picard-exchange §5. Applying $dd^c$ to that function gives total integral zero and the adjusted curvature is positive. Its atoms at the mirror and centers therefore give the claimed estimate. This also handles a tube containing no marked centers by the first adjustment alone. No lower bound on the angle of intersection with the mirror is needed.

Adding the ordinary single-ball and cusp estimates proves the same strict bounds as fano-picard-exchange §5 with the separate radii. The excess at a general isolated mirror end is at least $2\pi\cdot0.01$ per lift. At an incident center the excess over any required order up to six is again at least this much.
