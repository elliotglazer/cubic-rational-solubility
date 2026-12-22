# First derivatives and a realized obstruction to the torsion route

Calculation, 22 December 2026. The conclusion here is that even for *rational* cubic surfaces with scalar rotation, an exchanged pair of degree three does not in general allow a torsion trivialization of the Albanese mark on any scalar twist, even after extensions of degree prime to three. This makes no assertion of insolubility. The projected Kummer problem in the mixed factor and a further integrality issue remain.

## 1. Setup and necessary test

Write $K=\mathbf Q(\zeta)$, take $\sigma\equiv1+\lambda\bmod\lambda^2$, $\lambda^2=-3$, and use the signed Tate lattice $T=T_3J\chi$ identified modulo $\lambda$ with $M=J[\lambda]$. Throughout the main calculation work over a positive field containing $K$ with pro-three joint image, or simply one over which the claimed residual description holds.

Suppose the line action has image $I=\langle r_u\rangle$, with additive character $\alpha$ to $\mathbf F_3$. Write $N=r_u-1$. Then $N^2=0$, $\operatorname{rank}N=2$. The restriction of the Albanese mark to this image is represented by $\alpha w$, where $w$ is a nonisotropic vector in $\ker N$. Indeed in the rotation model the displacement on $\ell_{12}(0,0)$ is $e_2-e_1$ up to radical contributions in $\operatorname{im}N$, and $\ker N/\operatorname{im}N$ has dimension one.

Suppose the homogeneous plane consists of two distinct elliptic axes with common reduction $z$ and primitive vectors of norm $3b$ with $b\equiv1\bmod3$. Use the mixed lattice of fano-scalar-exchanged-local, $P=\langle\lambda v',w,x\rangle$ of rank three, and its unimodular enlargement $D=\langle v',w,x\rangle$ with reduced form $\operatorname{diag}(1,-1,1)$. The quotient of the full lattice by its intersection with the homogeneous plane is
\[
                    P^\#=\langle v'/\lambda,w,x\rangle
\]
by self-duality. The positive action on $D/\lambda$ is trivial. After removing a scalar character, write its first digit as
\[
 B(g)=
 \begin{pmatrix}
 0&0&\alpha\\
 0&e&f\\
 \alpha&-f&i
 \end{pmatrix}.
\]
Here one may replace $\alpha$ by its negative and change basis signs as needed. The characters $f,e-i$ and the vanishing test below are independent of the removed scalar.

**Criterion.** If none of $f,e-i+f,e-i-f$ lies in $\langle\alpha\rangle$, no torsion element kills the projected mark on any twist. This remains so after any extension of degree prime to three.

Indeed the quotient has residual action $v'/\lambda\mapsto v'/\lambda+\alpha x$, fixing $w,x$. The mark projects to $\alpha w$ up to a nonzero scalar and a coboundary. Thus a torsion solution of the coboundary equation must have $\lambda$-order at least two, since a solution in the first kernel could only give a multiple of $\alpha x$. It suffices to test three-primary torsion, since the mark itself is three-primary. The leading nonzero digit of a solution of order $\lambda^n$ is fixed and hence has form $Aw+Bx$. Over $H=\ker\alpha$ the mark vanishes, so the first two digits of this torsion element are fixed there. Since the quotient residual action of $H$ is trivial, the second digit cannot correct the derivative of the first. In the $w,x$ directions the derivative is
\[
 \left(\begin{pmatrix}e&f\\-f&i\end{pmatrix}
                   +\text{scalar}\right)\binom{A}{B}.
\]
In particular $Aw+Bx$ gives a common eigenline of the displayed nonscalar matrices on $H$. The two coordinate axes require $f=0$ there. The other two lines require $e-i+f=0$ or $e-i-f=0$ there. This proves the criterion. Extension by a degree prime to three preserves the joint image on all the displayed additive characters, proving persistence. In particular this is a test at *all* depths, including lifts initially based on an isotropic direction in the full fivefold.

## 2. Arithmetic first digits on a Picard Jacobian

For a Picard curve $Y^3=c\prod_{j=1}^4(T-t_j)$ with these four finite labels rational, use
\[
 V=\{(a_j)\in\mathbf F_3^4:\sum a_j=0\},\qquad
            a\longmapsto\sum a_j P_j
\]
in the first kernel, with coefficient lifts of sum zero and $P_j$ the finite branch points. The residual form is minus dot product, as in paper/picardrestriction. Write $[d]$ for the Kummer character of $d$. Up to a common nonzero factor and a scalar matrix the first digit on $D$ is
\[
          \sum_{j<k}[t_j-t_k]\,(\mathbf e_j-\mathbf e_k)
                                  (\mathbf e_j-\mathbf e_k)^t .
\]
For completeness, pair the three-division of $\sum b_j P_j$ with $\sum a_j P_j$ by the Weil pairing. The Kummer evaluation formula uses $\prod_j(T-t_j)^{a_j}$, with divisor $3\sum a_j P_j$. Overlapping support causes no change modulo cubes if one evaluates the leading unit at each point in a local uniformizer. This follows by moving the second divisor by a principal divisor and applying Weil reciprocity in tame-symbol form, since the orders of the first function are multiples of three and the signs are cubes. At $P_j$ take uniformizer $Y$. The leading unit of $T-t_j$ is $1/(c\prod_{k\ne j}(t_j-t_k))$. Thus the pairing is
\[
 -[c]\sum_j a_j b_j-\sum_{j<k}[t_j-t_k](a_j-a_k)(b_j-b_k)
\]
up to inversion. This gives the claimed first digit by the adjunction between the $\lambda$-pairing and the three-pairing, using $\lambda^2=-3$.

Take $(t_1,t_2,t_3,t_4)=(s,t,0,1)$ and $w=(1,1,-1,-1)$, $x=(1,-1,0,0)$, $v'=(0,0,1,-1)$. Then the $v'w$ entry vanishes provided
\[
               \left[\frac{s t}{(s-1)(t-1)}\right]=0.
\]
Subject to that relation, up to nonzero constants, the other three characters in the criterion are obtained from
\[
 \alpha=\left[\frac{s(t-1)}{t(s-1)}\right],\qquad
 f=\left[\frac{s(s-1)}{t(t-1)}\right],\qquad
 e-i=\left[\frac{s-t}{s(s-1)t(t-1)}\right].
\]
For example the last equality follows since the quadratic evaluation on $w$ is the sum of the four cross differences, while that on $x$ must be divided by $-1$ and includes additionally $[s-t]$. Independent sign choices on $f,e-i$ only interchange the two tests.

## 3. The example

Take
\[
             Y^3=(T-2)(T-3/2)(T^2+3)
\]
over $\mathbf Q$, with its usual majority deck action. Normalize the finite labels by sending $T\mapsto(T+\lambda)/(2\lambda)$. This gives $s=(2+\lambda)/(2\lambda)$ and $t=(3/2+\lambda)/(2\lambda)$. We have
\[
 \frac{s}{s-1}\frac{t}{t-1}=-1,\qquad
 s(s-1)=-7/12,\qquad t(t-1)=-7/16,\qquad s-t=1/(4\lambda).
\]
Consequently $\alpha$ is nonzero and represented up to sign by $(2+\lambda)/(2-\lambda)$, the Kummer class of the cyclic conductor-seven field over $K$. It is invariant under complex conjugation as an additive character. The character $f$ is represented by $4/3$ up to sign and is nonzero. At the two primes of $K$ over seven the two valuations of $\alpha$ are opposite and nonzero, those of $f$ vanish, and those of $e-i$ are equal and nonzero. This gives all the nonvanishings of §1.

The Jacobian is absolutely simple. One direct test uses good reduction at $37$. The point counts over the fields of degrees $1,2,3$ there are $32,1310,50729$. Here is reproducible pseudocode, with the top coefficient convention irrelevant.

    for n in 1, 2, 3:
        A = F_37 if n == 1 else F_37[X]/(X^n - 2)
        c = array indexed by A, initially zero
        for y in A:
            c[y^3] += 1
        N = 1
        for t in A:
            N += c[(t-2)*(t-3/2)*(t^2+3)]
        print(N)

The two larger rings are fields since $2$ is neither a square nor a cube modulo $37$. The Frobenius polynomial from the counts and duality is
\[
   Z^6-6Z^5-12Z^4+169Z^3-444Z^2-8214Z+50653
       =Z^3 H(Z+37/Z),\quad H(T)=T^3-6T^2-123T+613.
\]
The cubic is irreducible by the rational-root test, with discriminant $3^9\cdot331$. Its three roots are real and strictly between $\pm2\sqrt{37}$, by the Weil bounds and irreducibility. Hence the sextic is irreducible. The field $F$ of a Frobenius root $\pi$ contains $K$ since the deck action commutes with Frobenius and its centralizer on rational endomorphisms is $F$. Indeed the centralizer on a rational Tate module has dimension six by distinct eigenvalues, and $F$ already has this dimension. The compositum $F=K F^+$ with the real cubic is not normal over $K$ since the real cubic's discriminant remains nonsquare there.

No positive power $\pi^n$ belongs to a proper subfield of $F$. A real power would force every conjugate power to have square $37^n$ and hence every slope to be one half, impossible since $37\nmid169$. For a nonreal power, $\pi^n+37^n/\pi^n$ is in the real cubic. Unless it is rational, $\pi^n$ generates the sextic. Otherwise $\pi^n$ lies in the unique quadratic subfield $K$. Taking the least such $n$, and a prime $p\mid n$, gives $F=K(\pi^{n/p})$. If $p=3$ this extension is normal since $\mu_3\subset K$. Otherwise the norm relation shows $\pi^n$ is a $p$th power in $K$, hence $\pi^{n/p}$ is a product of an element of $K$ and a $p$th root of unity. This too makes $F/K$ normal, a contradiction. Therefore every finite-extension Frobenius polynomial is irreducible, proving absolute simplicity by specialization.

## 4. Realization on a smooth cubic surface

Use the Picard Jacobian from §3 as $W'$, with unimodular signed lattice $D$ at three. Complex conjugation acts there modulo $\lambda$ by interchanging labels three and four. Thus $v'$ is negative and $w,x$ positive. Choose lifts with those signs, by averaging. We may take them orthogonal by Gram--Schmidt, and scale $v'$ by a rational three-adic unit so that its norm is exactly one. We use the same symbols for these lifts. Let $\delta$ be the $v'v'$ first derivative of $W'$ (without scalar removal). It is odd under conjugation as a character of $G_K$. The derivative in the pair $v',x$ is symmetric with off-diagonal $\alpha$, now choosing the sign and scaling of $\alpha$ by the derivative formula of §2.

Take a principal equianharmonic elliptic curve $E_0/\mathbf Q$ of majority deck type with rational first kernel, for instance $y^2=x^3+1$ with multiplication by $\zeta$ on $x$. On its signed Tate lattice the scalar $\psi_0$ on $G_K$ is one modulo $\lambda$. By a rational cubic twist we may take
\[
                      \psi_0=1+\lambda\delta\bmod\lambda^2.
\]
Indeed its previous first digit was also odd, and all odd additive characters of $G_K$ arise by restriction of Kummer classes of rational numbers by restriction--corestriction for the quadratic extension. Form the two conjugate elliptic curves over $K$ with characters $\psi_0\sigma^{\pm\alpha}$. Their product descends by exchange to a polarized abelian surface over $\mathbf Q$. On the signed lattice choose generators $c_\pm$ of norm one with conjugation $c_+\mapsto -c_-$. Start with the product with $W'$.

Retain its self-dual lattice away from three. At three put
\[
 P=\langle\lambda v',w,x\rangle,\qquad
 C_0=\langle\lambda c_+,y=c_+-c_-\rangle,\qquad
 T=P+C_0+\mathcal O h,\quad
                 h=(v'+c_++c_-)/\lambda.
\]
The form is integral on $T$ (in particular the norm of $h$ is one), and $T$ has the same volume as the product lattice. It is thus self-dual. Further, $T\cap W'=P$ and the intersection with the homogeneous plane is $C_0$, since $v'$ and $c_++c_-$ both generate cyclic quotients of length two on division by $\lambda$. The projection of $T$ onto $W'$ is $P^\#$.

The action preserves $T$. For $g\in G_K$ this follows on $h$ from the derivative formula, which gives
\[
              (g-1)h\equiv\alpha(x+y)
                          \pmod{\mathcal O\lambda v'+\mathcal O\lambda c_+
                                        +\lambda T}
\]
in the ambient rational space. In fact the terms coming from the common first digit are $\lambda\delta h$, and the remaining errors are in $\lambda D+\lambda\langle c_+,c_-\rangle$. Conjugation fixes $h$. The other generators are immediate. The common residual class $z=[\lambda v']=[\lambda c_\pm]$ together with $h,w,x,y$ forms a basis of $T/\lambda T$. All are fixed by complex conjugation. The positive generators act on this basis by
\[
 z\mapsto z,\quad w\mapsto w,\quad x\mapsto x+\alpha z,\quad
 y\mapsto y-\alpha z,\qquad h\mapsto h+\alpha(x+y)+b z .
\]
Indeed $w$ has zero first cross digit against $v'$, and $y$ gives $2\alpha z$. The last coefficient $b$ is forced by isometry. In particular an element with $\alpha=0$ acts trivially. The resulting cyclic image has nontrivial operators $1+N$ with $N^2=0$ and rank two.

The lattice construction gives a principally polarized isogeny replacement over $\mathbf Q$, with the prescribed deck and Tate lattice. One can for instance take the quotient by $3^{-r}T/T_{\rm old}$ for sufficiently large $r$, maximal isotropic in the $3^{2r}$-torsion by self-duality, then use multiplication by $3^r$ to identify the lattices. The signed convention changes none of these subgroup tests. No elliptic curve of majority type maps with norm one into the new lattice. An elliptic image in the product up to isogeny lies in the homogeneous plane by absolute simplicity of $W'$. The integral geometric Hom lattice in that plane has the two unit coefficient directions away from three and at three the congruence $a_++a_-=0\bmod\lambda$. A vector of norm one would be a single Eisenstein unit times one of the two basis vectors and cannot satisfy the congruence. This Hom calculation uses a common geometric source elliptic curve and the ordinary Tate lattice comparison. The phases introduced by geometric identifications are units at all primes, and even without matching the phases each coefficient line separately has nonzero primitive image modulo $\lambda$.

Apply the inverse period construction as in Proposition scalarell:hecke. For clarity, the same argument by the tangent cone works over $\mathbf Q$ because the two projective eigenspaces are distinguished by their dimensions, including under negative semilinear action. The possible tangent scalars in the geometric identification are again signs. Indeed any scalar on tangent is a sixth root by restriction to the homogeneous elliptic plane, and a primitive cube-root scalar would make a rational four-space of majority type for the original deck, by agreement or inverse agreement on the four tangent copies with that type. For this last argument compare the scalar and the deck as simultaneous automorphisms. It is impossible since the maximal homogeneous dimension is two. Conjugating the residual representation by a marking preserves $W(E_6)$ inside the full orthogonal group, of index two with complementary central sign. Our residual action has odd order, hence lies in $W(E_6)$. No negative sign therefore intervenes in descent of the geometric identification.

More explicitly the nontrivial residual action is conjugate to the scalar rotation. Every nonzero square-zero rank-two skew operator on the nonsingular five-space has totally isotropic image $D_0$ of dimension two, kernel $D_0^\perp$ and induces an invertible alternating form on the quotient by that kernel. Such operators are conjugate by Witt extension and the transitive change of basis on nonzero alternating forms in dimension two. Here $N$ is skew since $(1+N)^{-1}=1-N$. This also verifies that the projected mark has the nonzero $w$ coefficient in §1. Thus this construction realizes the torsion obstruction on a smooth cubic surface over $\mathbf Q$. It does not require this surface to have any particular local solubility properties.

## 5. A separate weighted fixed-point test

This records a possible geometric direction and a limitation. Give the quotient abelian threefold with lattice $P^\#$ its affine deck action by using the projected Albanese torsor. Over the positive field the fixed set is an affine $\mathbf F_3^3$ on which the line generator acts as
\[
                     (X,Y,Z)\longmapsto (X+1,Y+Z,Z).
\]
Here $X,Y,Z$ are the $w,x,v'/\lambda$ coordinates with suitable sign choices and origin. The images of the 27 branch lines consist of nine distinct points in each plane $Z=1,-1$ and three points each of multiplicity three at $Z=0$. This follows by restricting the line labels to $\langle z,w,x\rangle$ in the model of paper/definitepair. Equivalently the two grids involving the third index retain both free coordinates, while the remaining grid retains its sum only.

Consequently an equivariant codimension-two virtual class over the positive field, supported in dimension at most one there, whose pullback to the Fano surface has degree divisible by nine and whose normalized fixed restrictions at these targets are
\[
                         Z^2(X^2+Y^2)+ZXY
\]
would give a point. The normalization is as in the derived pullback argument of paper/scalarell, dividing the target character of restriction by the square of the common nonzero cotangent factor on the Fano surface before reducing modulo $1-\zeta$. Require for this assertion that the pullback have proper, hence zero-dimensional, support. Indeed the displayed polynomial is invariant under the affine generator and on each plane $Z=\pm1$ agrees with $(Y-ZX)^2$. The weighted sum over all lines therefore gives $12\bmod9$, while every free orbit contributes zero modulo nine in the absence of a point.

A direct trial of this criterion by a dimension-four cyclic Jacobian fails on the lattice. If the complement to $P$ is a single elliptic line of majority type, its norm must be $3d$ with $d\equiv-1\bmod3$ for the discriminants to cancel locally. The resulting rational determinant cannot be that of a unimodular global Eisenstein lattice, since the determinant on $P$ has class $-3$ modulo norms, and $d$ is not a norm. If instead it has negative type, the first-kernel representation with projection $P^\#$ cannot come from the desired six branch points of two types in two cyclic orbits. The primitive complementary vector in the dual lattice has to glue to $v'/\lambda$ up to units. The residual action takes this top generator to an element with nonzero $x$ coefficient and no $w$ component, then has nonzero second difference in $z$ since $x\mapsto x+\alpha z$. By contrast the sum-zero permutation module on two triples modulo the branch relation $(1,1,1,-1,-1,-1)$ has square-zero difference. Indeed the second difference on either triple is the sum of its three coordinates repeated, giving a multiple of that relation. Thus a putative construction of a curve with the indicated weights needs a further idea.

