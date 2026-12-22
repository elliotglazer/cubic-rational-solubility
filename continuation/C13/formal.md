# Formal calculations for the compact unequal packet at three

Use [C28/packet.md](../C28/packet.md) §1, with the intermediate lattices
$$
 M_j=\langle e,f,U_j=\lambda^{-j}(g+G), V_j=\lambda^j G\rangle,
                  \qquad 0\le j\le b-1.
$$
Here $b\ge2$, the short norm is positive and the long norm is arbitrary. We give local lemmas under specified good-reduction conditions. The transport of good models between lattices is a separate step.

Write $K=\mathbf Q_3(\zeta)$, $\lambda=\zeta-\zeta^2$, $\epsilon^2=\lambda$ and $H=K(\epsilon,\sqrt[3]{4})$, with residue field $\mathbf F_3$, $v_H(\lambda)=6$. Indeed for $h=\sqrt[3]{4}-1$ one has $h^3=3(1-h-h^2)$, of depth four in H, so $h/\epsilon$ has depth one. Use $\varpi=h/\epsilon$. The arguments concern a good abelian scheme A over $\mathcal O_H$ with integral deck action, $\lambda^2=-3$, and a deck-compatible polarization of degree prime to three. The representation on the three-adic Tate module is written in an Eisenstein basis, and the residue pairing on $A[\lambda]$ is its nonsingular symmetric form up to a fixed unit. A prime-to-three rational adjustment on polarizations is allowed. Write F for the special Frobenius. We use the following hypotheses where indicated.

* The special fiber has $F^2=-3$ and $\lambda_0=SF$, for an integral automorphism S with $S^2=1$. In formulas on tangent coordinates S denotes its tangent matrix.
* On the good Lie lattice $d\lambda=\lambda D$ with D integral, $D^2=1$.
* The full $A[3]$ is H-rational. For the descent in §3 we take an A over K with $A[3]$ rational already over K, or at most unramified over K.

The first condition gives a connected special three-kernel and the reduction of $[\lambda](X)$ in formal coordinates starts with $S X^{(3)}$, where parentheses denote entrywise powers. Coordinates may be chosen odd using $X\mapsto(X-[-1]X)/2$. The second condition implies that the entries of every nonzero λ-point have minimum depth three. Indeed for an input of positive minimum depth a, the linear term has minimum depth $6+a$, and the homogeneous cubic term minimum depth $3a$ by the invertibility of S. All higher terms have greater depth than the cubic term. Cancellation is possible only at $a=3$. A point of order exactly $\lambda^2$ has minimum depth one by the same computation.

Define $z(P)$ for a λ-point by reduction of $P/\epsilon$ in formal coordinates, and $y(Y)$ for a three-point by reduction of $Y/\varpi$. These are additive. In particular z identifies the λ-kernel with the full residual tangent space since it is injective and both have dimension $\dim A$ over $\mathbf F_3$. For $Z=\lambda Y$,
$$
 z(Z)=k S y(Y),\qquad k=\overline{\varpi^3/\epsilon}\ne0.
                                                               \tag{1}
$$
Applying $[\lambda]$ to Z gives $\bar D z(Z)+S z(Z)=0$, so $\bar D=-S$. These assertions use the residue field $\mathbf F_3$.

## 1. A self-pairing that reads the special sign

Take $Y\in A[3](H)$, $Z=\lambda Y$. Use the character $\chi_Y(X)=e_3(X,Y)$ of $A[3]$ via the chosen polarization. Let $k_Y\in H^\times/H^{\times3}$ be the image under this character of the local three-Kummer of Y. For any λ-point P,
$$
 \chi_Y(P)=\zeta^{B(P,Z)}
$$
where B is the symmetric residue pairing up to one fixed nonzero multiple. This is simply the perfect pairing between $A[\lambda]$ and $A[3]/A[\lambda]$, using that λ is skew-adjoint. Define $S_z=z^{-1}Sz$. Then
$$
 k_Y\in U_4,\qquad
 k_Y\bmod U_5=c_*\ B(S_z Z,Z),\qquad c_*\ne0                      \tag{2}
$$
on identifying the fourth grade with $\mathbf F_3$ by $\varpi$. Here $U_i$ denotes the image of principal units at depth i. The fourth grade is unchanged by passing to cube classes, since a unit with cube congruent to one has residue one, and its cube has first nonzero grade divisible by three below depth eighteen.

To see (2), pull the $[3]$ torsor back to the completed identity neighborhood. The source is again the completed identity neighborhood, by connectedness of the special kernel. The character gives an invertible eigenfunction g on the source and a unit f on the target with
$$
        g(X+P)=g(X)\chi_Y(P),\qquad g(X)^3=f([3]X).
$$
Indeed the associated invertible module on the local base is free of rank one, and a trivialization gives g. This argument uses the character as a finite flat group scheme map. It extends since Y is an integral section of the polarized dual kernel. As this section reduces to zero, the reduction of g is invariant and hence descends along the torsor modulo $\varpi$. Dividing by the pullback of a lift of this unit, and normalizing the constant, we can take $g(0)=f(0)=1$ and $g\equiv1\bmod\varpi$. Consequently $f\equiv1\bmod\varpi^3$ by faithful flatness. The two derivatives at zero are the same row a since $d[3]=3I$.

Substitute a λ-point P into g. Every nonlinear term has depth at least seven. The identity $g(P)=\chi_Y(P)$ shows $v_H(a)\ge3$, by using the λ-points whose z images are a basis. On the sixth grade it gives
$$
       \overline{a/\epsilon}\ z(P)
              =\overline{(\zeta-1)/\lambda}\ B(P,Z).
$$
Now $k_Y$ is represented by $f(Y)$ up to inversion. At Y all nonlinear terms in f have depth at least five, while the linear one has depth at least four. Apply (1) to the linear term to obtain (2), with the common nonzero scale from the uniformizers and conventions. The choice of lift of Z through λ does not affect this leading grade.

In particular, if $Z$ is isotropic and $k_Y=0$, it lies in one S eigenspace whenever one eigenspace is a nonsingular line and S preserves B. Indeed $B(Z,Z)=B(S_zZ,Z)=0$ implies that both eigenprojections have norm zero. The projection to that line must vanish.

### 1.1. Application at a neighbor step

Suppose the assumptions above hold on $M_j$ for $0\le j\le b-2$, with the special eigenspace of opposite type to the scalar a nonsingular line. Suppose the actual positive action modulo $\lambda^2$ is trivial. Use $Z=U_j$ in kernel coordinates, $Y=\lambda^{-2}U_j$ in the rational Tate space modulo its lattice. The Kummer of Y for multiplication by three is read, up to a unit sign, by
$$
                (\sigma-1) U_j/\lambda^2\bmod\lambda^2.
$$
Its pairing against Y sees only the $V_j$ coordinate. Indeed the $U_j$ diagonal is literally zero and e,f are perpendicular. The actual scalar acts by a unit and the $V_j,U_j$ entry of the normalized action is
$$
                    \lambda^{-2j}(1-R_{gg})
                      \in \lambda^{2(b-j)}\mathcal O .
$$
The available depth is at least four, so this pairing is zero identically. By (2), $U_j$ lies in the majority special eigenspace. This argument works independently at every step once the special and Lie hypotheses have been transferred. In particular it needs no full-column scalar agreement at the fourth digit.

## 2. Torsor coordinates for a valuation twist

Keep the split good Lie assumption. In this section the base field L can be any finite extension of H, with integral depth $v_L(\lambda)=E$. Start with $A[\lambda]$ rational. In a fixed $\mathbf F_3$ basis of that kernel use the d coordinate characters $\chi_i:A[\lambda]\to\mu_3$, where $d=\dim A$. Their Cartier dual sections have depth $E/2$ by the same torsion calculation on the dual, using the polarization. As in §1 choose eigenfunctions $g_i$ for the λ torsor and units $f_i$ with
$$
            g_i(X)^3=f_i([\lambda]X),\quad
            g_i\equiv1\bmod\epsilon,\quad f_i\equiv1\bmod\epsilon^3.
                                                               \tag{3}
$$
The first congruence follows by descent modulo $\epsilon$, since the dual sections vanish over this entire quotient. The second follows by cubing and flatness. Normalize at zero. Replace each eigenfunction by the square root of its quotient by the value at $-X$ and f correspondingly. The square roots with constant one exist by the unit derivative and satisfy the same transformation law by uniqueness, since the special kernel is connected. Thus $g_i(-X)=g_i(X)^{-1}$ and likewise for f.

The derivative matrix $(dg_i)/\epsilon$ is invertible. Substitution of a λ-point P as in §1 yields, on dividing by $\lambda$ and reducing, the values of the independent characters, since all nonlinear terms have depth at least $3E/2$. The derivative identity
$$
         3\,dg=(df)\lambda D
$$
then makes $(df)/\epsilon^3$ invertible too. Change to the odd coordinates $X_i=(f_i-f_i^{-1})/(2\epsilon^3)$, in which
$$
 df=\epsilon^3 I,\qquad dg=-\epsilon D,\qquad
 f=1+\epsilon^3 X+O(\epsilon^6 X^2),\quad
 g=1-\epsilon DX+O(\epsilon^2 X^2,\epsilon X^3).                \tag{4}
$$
The notation for the error specifies divisibility of all coefficients of the indicated degrees, with the first error for g referring to the quadratic terms. The matrix D in these coordinates is understood from now on. A different allowed choice in (3) gives the same D modulo λ. Indeed two choices of g differ by a pulled back unit congruent to one modulo $\epsilon$ by faithful flatness. The normalized derivatives $dg/\epsilon$ therefore differ by a multiple of λ. The same holds for $df/\epsilon^3$.


### 2.1. Exact comparison for ramified valuation

Assume in these coordinates that D modulo λ is a constant $\mathbf F_3$ matrix. By a constant basis change of the characters we may suppose it is diagonal with entries $+1,-1$. For a twist of coefficient $C\in L^\times/L^{\times3}$ with valuation prime to three we claim that the whole first Kummer space is the direct sum of the first spaces of scalar curves of the indicated deck types on the respective coordinates. In terms of the ordinary scalar first space $\mathscr D$, these are $\mathscr D(C)$ for the matching type and $\mathscr D(-C)$ for the opposite type, provided the untwisted reference scalar has good reduction over L as above. Switching deck on the same scalar interchanges the two coefficients and rescales the first coordinate by a unit.

Let $L'=L(\sqrt[3]{C})$ and normalize $v_{L'}(\lambda)=3E$. If $\sigma$ generates this cubic group, a point of the twist over L is an ordinary point x over $L'$ with $\sigma x=\zeta_A^a x$, where $a=\pm1$ depends only on conventions. The special reduction is fixed by deck and hence zero since the kernel is connected. Use the coordinates (4). For $r=v_{L'}(x)>0$ one has
$$
            v_{L'}([\lambda]x)\ \ge\ r+3E.
$$
Indeed the coordinate differences $\sigma x-x$ have this bound, and $\zeta_A^a-1$ is λ times a unit as an endomorphism. For the difference bound one can choose a Kummer uniformizer $\theta$ of $L'$ with $\sigma\theta=\zeta^{\pm1}\theta$ and use the three summands $L,L\theta,L\theta^2$. The inequality is strict if $3\mid r$. The leading terms of $[\lambda]$ imply $r\ge3E/2$. In the equality case the strict inequality above forces the leading residue to be that of a rational λ-point. Indeed the leading equation is an invertible linear term plus an invertible Frobenius-linear cubic, of degree at most $3^d$ in total fiber cardinality by solving for the third powers. The rational λ-points have that many distinct leading vectors, including zero. Subtract such a point. We are reduced to $r>3E/2$.

On this last ball the formal logarithm is an isomorphism onto the same Lie ball. One elementary construction uses
$$
        y=\lim_{n\to\infty}(\lambda D)^{-n}[\lambda]^n x .
$$
The inputs of the nth step have depth $r+3nE$. The difference between steps n and $n+1$ has depth at least $3r-3E+6nE$, by oddness and the invertible linear part. These bounds also give a strict contraction for the difference from the identity on this ball, by taking the difference of the same power series on two inputs with the minimum depth r. Taking the limit in the formal addition and deck formulas gives additivity and intertwining with the differential. In particular the twist constraint on y is the linear eigenspace condition. The integral projectors $(1\pm D)/2$ show that all such linear solutions are available.

Put $t=\epsilon^3 x,\ u=\epsilon^3 y$, each of depth greater than $6E$. Then
$$
           u=t-\frac{D(Dt)^{(3)}}9
             =t-\frac{t^{(3)}}9\pmod{v_{L'}>9E}.                  \tag{5}
$$
For the first equality expand $f([\lambda]x)=g(x)^3$ using (4). It gives
$$
        [\lambda]x=\lambda D x-(Dx)^{(3)}
                         \pmod{v_{L'}>15E/2}.
$$
For example the terms with coefficient $3\epsilon^2/\epsilon^3$ have depth at least $9E/2+2r>15E/2$, the errors in cubing the nonlinear terms of g are still deeper, and the quadratic contribution on the f side after division by $\epsilon^3$ has depth at least $3E/2+2(3E+r)$. The logarithm agrees with $(\lambda D)^{-1}[\lambda]x$ through depth $9E/2$ by the bounds on subsequent steps. Multiplying by $\epsilon^3$ proves the first equality of (5). The second uses that the replacement of D by the constant diagonal sign matrix costs at least $3E$ in depth. The leading cubic expression before that replacement has depth strictly greater than $6E$.

The right-hand map in (5) is a bijection on the indicated ball modulo the indicated cutoff. Indeed the nonlinear summand is a strict contraction by the cubic difference formula. The possible u modulo the cutoff are exactly the direct sum of the scalar possibilities for the two deck types. To see this, choose integral bases of the two eigenspaces of D by projecting the corresponding standard basis vectors. The resulting matrix differs from the identity by a multiple of λ and hence acts trivially on this ball modulo the cutoff. In an eigenbasis the linear twist constraint is exactly the scalar one in each coordinate.

Finally the restricted λ-Kummer of x is read by $f(x)$ in $L'^\times/L'^{\times3}$. By (4) this is $1+t$ coordinatewise modulo depth greater than $9E$, which suffices for cube classes by the ordinary principal-unit logarithm. Formula (5) is coordinatewise and universal, including for a single elliptic scalar. Thus the two first spaces agree after restriction. On returning to L, the kernel of restriction on each coordinate is $\langle C\rangle$. If the untwisted action has trivial first digit over L, these classes already occur independently in the twist from the kernel-point Kummers. The same is true for the scalar space. This proves the claim with that first-digit hypothesis. Even without it the proof identifies the images of the deep formal points after restriction, with the contributions of the subtracted λ-points to be included separately.

## 3. Constancy of D modulo λ in the torsor coordinates

Suppose A is defined over K, has a good model over H as above, and all three-torsion is rational over K or at worst unramified over K. Suppose $A[\lambda]$ is already rational over K. Then the D of §2 is indeed a constant $\mathbf F_3$ matrix modulo λ. Here is the extra precision needed for descent, since ordinary Galois invariance modulo λ alone would not give this statement.

Choose extensions of the λ-characters to the three-kernel, over a sufficiently large unramified extension of K if necessary. Each extension is a Cartier character of the good kernel by finite flatness and properness of the dual, as in §1. Choose the three-torsor eigenfunctions $\widetilde g_i$ on the formal source. Write $A_1=(d\widetilde g_i)$ in any integral formal coordinates, with functions normalized at zero. Since the restrictions of the characters agree, $\widetilde g_i/g_i$ is pulled back from the target of $[\lambda]$. Consequently
$$
                  A_1\equiv dg\bmod\lambda,\qquad
                  A_1/\epsilon\text{ is invertible}.
$$

To compare the D matrices, write
$$
  \widetilde g_i(X)=g_i(X)h_i([\lambda]X),\quad
  h_i\equiv1\bmod\varpi,\quad
  A_0=dg/\epsilon,\quad H_0=dh/\varpi .
$$
The congruence follows by the normalization in §1 and descent. If an unramified extension is needed for a lift of a λ-point Z to a three-point Y, equation (1) still holds. Indeed $z(Z)\in\mathbf F_3^d$ and the leading relation with $y(Y)^{(3)}$ forces $y(Y)\in\mathbf F_3^d$. The grade-four equality from $\widetilde g_i(Y)=\chi_i'(Y)\in\mu_3$, where $\chi_i'$ denotes the extended character, is
$$
             \bar A_0 y(Y)+\bar H_0 z(Z)=0 .
$$
All nonlinear evaluations have strictly greater depth. Consequently $\bar H_0=-k^{-1}\bar A_0 S$. Thus
$$
           A_1(dg)^{-1}
              = I+\varpi\epsilon H_0 D A_0^{-1}
$$
differs from a scalar by a matrix of depth at least five, since $\bar D=-S$.

Now take $\mathcal D_1=A_1 D A_1^{-1}$ and $\mathcal D=(dg)D(dg)^{-1}$. The latter is precisely D in the coordinates (4), since the two coordinate matrices there differ by a scalar and right multiplication by D. We have just seen that $\mathcal D_1-\mathcal D$ has depth at least five. Both matrices are invariant under the tame involution through depth strictly below six. For $\mathcal D$ this is independence of the normalized λ-torsor eigenfunctions as proved after (4), using that the characters are fixed. For $\mathcal D_1$ we have more. Under the full inertia group the derivatives $A_1$ are canonical modulo three in the integral cotangent lattice, since the ratio of choices with the same character is pulled back by $[3]$. The inverse matrix has denominator at most $\epsilon$. Consequently $\mathcal D_1$ is invariant modulo depth nine under the full inertia group. In these statements the endomorphism D is intrinsic on the tangent space and commutes with descent by the original definition over K. The good model admits this descent action by uniqueness of the Néron model. Since the tame involution acts by minus on grade five, the two matrices in fact agree modulo depth six.

It remains to descend the entries of $\mathcal D_1$ through depth five. Average first over the tame involution. Every invariant entry now belongs to the cubic $K(\sqrt[3]{4})$ times the chosen unramified extension. There $a=h^2/\lambda$ is a uniformizer, of H-depth two. For a generator σ of the wild group the difference $\sigma a-a$ has H-depth four. Indeed $\sigma h-h$ has depth six and $h$ depth four. Thus an entry invariant modulo depth nine has no grade two or four term. Explicitly write its expansion through depth six with constant lifted residue coefficients in the unramified field. A first such term of index i in $a^i$ for $i=1,2$ produces a leading difference at depth $2i+2<9$, since $i$ is prime to three. This proves that $\mathcal D$ is constant modulo λ. Its entries at residue depth are in $\mathbf F_3$ by (1) and the λ-character evaluations, since the λ-kernel and its characters were defined over K. This proves the assertion.

## 4. The original coefficient zero over K

Here $A[\lambda]$ is K-rational, and the three-kernel is unramified over K. Retain the model and integral differential hypotheses above. Write $W=A[\lambda]$, with the symmetric residue metric B, and let $N$ be the first Frobenius digit on the three-kernel. Thus if $\lambda Y=P$ in the three-kernel, $\phi Y-Y=NP$, where $\phi$ is arithmetic Frobenius fixing H. This identifies the second kernel layer with W in the usual way. We assume

* $S_z$ preserves B and $S_z N=-N S_z$,
* the relative action on the Tate module after removal of the actual Fermat scalar is unitary.

These assumptions will be checked on the compact packet below. Use $\mathcal U_K^-$ for the anti-invariant cube classes over K, generated by the grade-one class $[\zeta]$ and the unramified line. We prove
$$
                       L_K=W\mathcal U_K^- .                     \tag{6}
$$
We also need the first two coefficients over an unramified leading class.

### 4.1. A Frobenius difference equation

For any $P\in W$ there is $p\in A(K^{\rm nr})$ of H-depth at least three with $\phi p-p=P$. It suffices to work over the unramified cubic. In the formal coordinates defined using $dg/\epsilon$ of §2, the linear action of $\operatorname{Gal}(H/K)$ is the tame sign modulo λ. Indeed the characters are fixed. The derivatives of functions normalized as in (3) change, after division by $\epsilon$, by a multiple of λ when the function is changed. The sign is the action on $\epsilon$. Use odd integral parameters with this differential. Consequently the point with coordinates $\epsilon b$ for any lifted unramified residue vector b has inertia differences of depth at least nine. This uses the cubic lower bound on the nonlinear terms in the action in odd coordinates. The formal logarithm of §2 identifies the ball of depth at least four with the corresponding integral Lie lattice, equivariantly. The differences of depth at least nine are a Lie-valued cocycle there.

This cocycle can be removed by a correction of depth at least five. By $h^3+3h^2+3h-3=0$, the sum of the inverses of the three roots is one by the coefficient of the linear term divided by their product. Thus $1/h$ has trace one, and $1/(2h)$ has trace one from H to K. Its H-depth is $-4$. Average the cocycle with the conjugates of this last element. For a cocycle $c_s$ the sum $\sum_s s(1/(2h))c_s$ has transform by t equal to itself minus $c_t$, which gives the correction. All this holds after unramified base change. We have proved that every leading residue at depth three is represented by an inertia-fixed point.

Choose b in the unramified cubic with $b^{(3)}-b=z(P)$, possible by the trace-zero condition over $\mathbf F_{27}$. In the coordinates in use z denotes the leading vector in those coordinates. The resulting inertia-fixed point has Frobenius difference P up to an error of depth at least four. That error has zero trace for the unramified group, since $3P=0$. Apply the same Lie correction now using an integral element of trace one from the unramified cubic, so it does not disturb the leading residues. This gives the assertion.

### 4.2. The first Kummer of the correction point

Use a fixed generator $\sigma$ of the wild group over $K(\epsilon)$, lifted to absolute inertia. For the point p of §4.1 its λ-Kummer restricted to inertia is
$$
                  \delta_\lambda(p)|_I = c_2\, S_z P\ [2]|_I ,
                    \qquad c_2\in\mathbf F_3^\times .              \tag{7}
$$
Here the convention for the class of 2 as a numeric character uses the fixed ζ. The constant is universal over our good models. We give details of both the support and the coefficient.

The restriction to inertia is Frobenius invariant, because $\phi p-p=P$ and P is λ-divisible over the unramified cubic. Hence it extends to an additive class on K. For example split the quotient $\hat{\mathbf Z}$ by a lift of Frobenius and give that lift value zero. Over the compositum of H and the maximal unramified extension the class is represented by $f(p)$ from (3), thus has depth at least twelve. A class on K with this property is a combination of $[2]$ and the unramified line. To verify this directly, $[\lambda]$ restricts to a class with first grade four up to a nonzero factor, since $[3]=2[\lambda]$ and $3=h^3/(1-h-h^2)$. A grade-one unit restricts to a class of grade ten. In fact $(\varpi^2)^3=\lambda(1-h-h^2)^2$, so dividing $1+a\lambda$ by $(1+a\varpi^2)^3$, $a=\pm1$, leaves exact grade ten. A grade-two change from K has depth at least twelve. The grades four and ten survive unramified extensions because they are prime to three and below eighteen. The class $[2]$ already vanishes over H. This proves the support assertion and also that a λ-division d of p exists over $H^{\rm nr}$, meaning the compositum above.

For a nonzero P, let $b=\overline{p/\epsilon}$ and $t=\overline{d/\varpi}$. The leading relation is
$$
                   b=k S t^{(3)},\qquad b^{(3)}-b=z(P).
$$
Here d has depth one by the same expansion as in (1). Write $\sigma\varpi-\varpi=c\varpi^3$ modulo depth four, where c is a nonzero residue. In the coordinates of §4.1 the linear part of the wild descent is the identity modulo λ, and there is no quadratic term. For any input of depth one the coefficient of $\varpi^3$ in its difference under σ is therefore
$$
                         c t+Q(t)
$$
for a homogeneous cubic Q over the residue field. Indeed coefficients of the higher uniformizer terms of the input may be taken in the unramified subfield, and terms of depth at least two change by depth at least four in the coefficient action. The leading vectors of inertia-fixed three-points run over all $\mathbf F_3^d$ by (1). Thus $Q(t)=-c t^{(3)}$ identically, including over the larger residue field. To justify the polynomial identity, subtract the stated expression. Each cube of a single variable reduces to the corresponding linear monomial on $\mathbf F_3^d$, and all other monomials have each exponent less than three and degree three. These reduced monomials are independent as functions. The formal group difference has the same leading term as the coordinate difference.

Since $(t^{(3)}-t)^{(3)}=k^{-1}S z(P)$ is rational over $\mathbf F_3$, the vector $t^{(3)}-t$ equals this same vector. Hence $z(\sigma d-d)$ is a fixed nonzero multiple of $S z(P)$. This proves (7) by evaluating the sole allowed inertia class on σ. For $P=0$ use the zero point.

### 4.3. The first image and the second unramified test

Every λ-Kummer over K is a unit class in each coordinate. Indeed over H the formal condition has depth at least ten by (3), ruling out the valuation generator as above. The unramified rows on every coordinate are consequently included by self-duality. To compute the remaining part, take any $P\in W$ and a three-point Y with $\lambda Y=P$, and set $x=Y+p$ where p is from §4.1 for $-NP$. This x is K-rational. The inertia reading of the λ-Kummer of Y is the second matrix coefficient of the actual Tate action on inertia applied to P. Indeed the first digit vanishes there, so division once more reads $(\sigma-1)P/\lambda^2$ on an integral lift in this formula. The correction p adds (7) with $-NP$.

The first grade of the Kummer of x, as a function of P, is a fixed nonzero scalar times the identity. Here is a check in coordinates to track the possible signs. Over H the image on grade ten is the linear term $df$ evaluated on the leading $y(Y)$; the correction p is deeper. The derivative identity in (4), or $df/\epsilon^3=-(dg/\epsilon)D$ in arbitrary formal parameters, gives on that grade the map
$$
              y(Y)\ \longmapsto\ \overline{dg/\epsilon}\ S y(Y)
                       = k^{-1}\overline{dg/\epsilon}\ z(P).
$$
The last expression is a common nonzero multiple of the coordinates of P by the character evaluations. Grade one over K maps nontrivially to this grade ten, proving the claim.

In the basis of unit classes $[\zeta],[2]$, unramified, the second coefficient on inertia is skew-adjoint for B. For the contribution of Y this follows from unitarity after removal of the Fermat scalar, since the second digit relative to the identity is skew-adjoint when the first is zero. The scalar has no coefficient on $[2]$, for its second digit is a multiple of the cubic cyclotomic character. For the contribution of p it follows from (7), since $N$ is self-adjoint (unitarity at the first digit) and $S_zN=-NS_z$. But the second coefficient must also be self-adjoint. Pair two rows of x in the λ-Kummer condition. The unramified terms pair trivially against units, the grade-one map is a nonzero scalar, and $[\zeta]$ and $[2]$ pair perfectly by complementary unit grades. The zero-pairing identity gives the asserted symmetry. Thus the second coefficient is zero. Together with the unramified rows this proves (6).

For the second test, set $x=\lambda p$ for the original p of §4.1 for P. The first Kummer has unramified value P, since p itself is its division. The next letter on inertia is the first Kummer of p, exactly (7). In particular on every majority vector P the second reading on inertia coincides with that of the matching scalar times P. No choice of unramified Frobenius lift is needed to obtain this equality. An unramified ambiguity in second letters vanishes after projection to the odd grade over $\mathbf Q_3$, since the unramified character is additive there.

## 5. The starting good models and the exceptional direction

Assume now a compact all-cube configuration at three. Precisely, in the principal threefold case the four finite labels form two close pairs. In the auxiliary principally polarized fourfold case the six labels form three close pairs. Every gap between the central vertex and a pair is at least six in λ-depth. Normalize the original scalar to the Fermat coefficient, with all finite differences and coefficients cubes in either equation. These configurations are those of [C23/positive.md](../C23/positive.md) §§2–4 under $\alpha=\rho=0$ outside the toric branch. For the six-label use with negative long norm use the positive rotated G of [C28/six-rank.md](../C28/six-rank.md) §1 in that argument. The same equation (5) there applies to the rotated G. In either six-label case any leftover triple edge with just one closer pair on each side gives the torus or positive 3-rank obstruction of [packet.md](packet.md) §3.1. That obstruction does not use the coloring once such an edge has been selected. For positive short norm use the sign argument of C23/positive §1 for the necessary shape of a stable isotropic line. Thus positive 3-rank would force positive long norm, $b=2$, and ramified $\beta$, already in the toric branch by the height calculation. The trivalent tree and the gap bounds use only all-cube differences, as in packet §3.

### 5.1. Good reduction over H

Each of the pair disks has an affine coordinate s at its own scale giving
$$
                  w^3=s(s-1)(1+O(\lambda^6)).
$$
The last factor is an integral analytic unit on the integral s-disk and is congruent to one to the indicated depth. All constants to be extracted are cubes. For a pair containing infinity in the six-label case put a different outside label at infinity, which preserves the cube conditions by the linear-fractional difference formula. For the central scale, placing the pairs at $0,1$ and, if present, infinity gives near $s=1/2$
$$
                 w^3=s^2(s-1)^2(1+O(\lambda^6)).
$$
For example the third pair contributes a unit $1+O(\lambda^6)$ after one endpoint is put at infinity. The substitution $w\mapsto w^2/(s(s-1))$ gives the first equation, with deck reversed. In each case put
$$
          s=\tfrac12+\epsilon^3 X,\qquad
          w=(-1/4)^{1/3}(1+\lambda Y).
$$
After division by $\lambda^3$ the smooth residual equation is $Y^3-Y=-4X^2$. Its nonsingular completion is an elliptic curve E over $\mathbf F_3$, with four rational points by direct counting. The Frobenius has trace zero and square $-3$. The tame involution acts by $X\mapsto-X$, hence by $[-1]$ on the elliptic curve. The same calculation applies to the genuine Fermat scalar. The reduced deck acts by a nonzero translation on the Y coordinate, with the opposite sign on the central component. In particular λ there is plus or minus Frobenius. For instance the Frobenius commutes with deck and both have square $-3$ in the case of F and the deck difference λ. The rational endomorphism algebra of a single elliptic curve has no zero divisors, so $(F-\lambda)(F+\lambda)=0$ gives the assertion.

For precision about reduction, these are distinct geometric divisorial valuations by their disjoint critical neighborhoods in the original T-line. Each gives a smooth open of the corresponding residue curve over H, still geometrically integral over any finite extension, by the displayed equation. After passing to a field of semistable reduction they persist as components by the resolution argument of packet §3.1. The elliptic components exhaust the genus. The graph is therefore a tree, and the geometrically good special Jacobian is their polarized product. This description descends to H. Indeed inertia over H fixes each indicated valuation and acts trivially on its residue function field by the coordinates above. Its action on the prime-to-three Tate module of the potentially good Jacobian is consequently trivial by specialization and the component Jacobian description. The Néron–Ogg–Shafarevich criterion gives good reduction over H. The identification of the special product respects Frobenius, deck and tame descent by the same coordinate computation. This argument only uses good reduction for the Jacobian.

Pass to $M_0$ using the prime-to-three identifications of C28/packet and the extra scalar. In the auxiliary fourfold case the positive-field scalar used in the principalization may have a different norm from the scalar in $M_0$. One first keeps the original principalization with its own polarization at three. The mixed factor and the auxiliary scalar are a direct sum integrally at three. The unpolarized scalar can subsequently be replaced with the required multiplier on the actual packet. All the stated good-reduction properties transfer. In particular integrality of $\lambda/F$ at three transfers through prime-to-three isogenies. Away from three it is automatic from $F^2=-3$; alternatively the numerator $-\lambda F$ kills the special three-kernel and hence factors through multiplication by three.

### 5.2. Norm of the exceptional line

For the initial principalized Jacobian, the minority line on the residual λ-kernel in §1 is the partition constant on the pairs. One can check this without identifying any particular section on an integral model. Pass to a further field containing H that kills all first digits and all cube constants required in the coordinates. Choose a twist of nonzero valuation modulo three. Sections 2–3 give the first space as the direct sum of the ordinary scalar space on the majority eigenspace and the inverse scalar space on the minority eigenspace. The same conclusion applies to the threefold before adjoining a scalar. On the label model every within-pair difference carries the entire ordinary scalar condition purely. Use the exact pair-disk construction in [packet.md](packet.md) §4.1. It applies to both pair counts, since the exterior factors all have cube class zero throughout the integral disk. The two scalar conditions are different by the near-zero grades of scalarcluster:main. Projection to the minority therefore annihilates every within-pair difference. The minority is the perpendicular line by self-adjointness. It has norm $-1$ since the residual metric is minus dot product, on the generator constant on the two or three pairs with values $1,-1$ or $1,-1,0$ respectively. The auxiliary scalar lies in the majority by the same comparison or by its actual inclusion. The norm on the minority thus does not change on going to $M_0$.

Here and in §3, the identification of the D eigenspaces in the normalized torsor coordinates with the claimed subspaces of W follows by reducing the character evaluations. In arbitrary parameters $(dg/\epsilon)\,z(P)$ reduces to the coordinates of P times the common nonzero scalar $(\zeta-1)/\lambda$. The change to $df/\epsilon^3$ has the additional right factor $-D$ and hence conjugates the involution to the same matrix.

The norm $-1$ persists under every step of the induction of [C23/positive.md](../C23/positive.md) §5. That argument gives the integral special S at each step, and its self-adjointness and preservation by the isogeny. Here are details on the norm. Work with special three-divisible groups and the two integral projectors $(1\pm S)/2$. The exceptional one-dimensional direction has height two, since on the initial product it is an elliptic summand and the isogenies preserve the projectors. Its Frobenius kernel is its λ-kernel. At every step the subgroup C of C23 §5.3 contains this kernel, since the reduced $U_j$ lies in the majority and C is its perpendicular inside the Frobenius kernel. On the exceptional summand the kernel D of the step cannot be larger than this order-three subgroup, since it is isotropic in the self-dual three-kernel of order nine. Thus on this summand the isogeny is λ followed by an isomorphism. Its polarization multiplier is three, just as for λ itself. The resulting isomorphism preserves the polarization and the special λ-pairing. By the leading-coordinate pairing in C23 §5.1 this proves preservation of the norm on the generic residual line.

At the final step $V$ is isotropic and belongs to the majority by the true scalar inclusion, as in C23 §5.3. The exceptional line is sign-stable. For instance use the calculation of §§2–3 on a sign-stable extension with the constants killed and a nonzero valuation twist from the fixed field. The two distinct scalar spaces are sign-stable there and the image modulo the ordinary scalar space recovers exactly this line. It therefore lies on e or within the signed plane $F=\langle f,U,V\rangle$. In that plane every vector perpendicular to V has the shape $a f+cV$, of norm $a^2 u_f$. The short norm is positive, so this cannot be a negative line. We conclude
$$
           \text{the exceptional direction on }M_{b-1}
                         \text{ is exactly }e.                   \tag{8}
$$

### 5.3. Order of the induction and local long movement

For $0\le j\le b-2$ the full three-kernel is K-rational when $\alpha=\rho=0$, since the long entry is of depth $b-j\ge2$ and all other first entries vanish. The actual scalar is normalized to Fermat. Apply C23/positive §5 with the self-test of §1 up to and including the construction of $M_{b-2}$. At this stage §4 applies with $N=0$. It gives the stronger fact that the whole second digit on inertia is scalar. Indeed the points Y are rational and one takes $p=0$ in §4.3. Their second inertia readings are the scalar grade-one matrix and zero grade-two matrix. In particular the $e,U_{b-2}$ entry of that digit, a nonzero multiple of the local β, is unramified. This is valid also at $b=2$. Thus the three-kernel of $M_{b-1}$ is unramified before its good Lie calculation is invoked. This order avoids assuming the very unramifiedness one needs for the final induction step.

Apply the last step of C23 §5. The three-points needed there are over an unramified cubic, and their leading vectors are rational over $\mathbf F_3$ by (1). The exceptional line assertion (8) now shows that $S_zN=-NS_z$ since the first unramified movement only exchanges e and the plane. Hence §§2–4 apply on the final packet as well.

## 6. The compact comparison in the global packet argument

Continue under the hypotheses leading to §5. The following conclusions are conditional on the global graph, transfer, finiteness and return inputs in [C23/packet.md](../C23/packet.md) and the draft. They give local profiles, the actual marked comparisons and the old invariant check, without independently proving those global inputs.

### 6.1. Original sites

At every original three-adic site replace the initial tangent times sign algebra of degree four by four rational copies with scalar coefficient zero. The invariant check for this replacement is below. By (6) the signed B condition is exactly $FD$, with D the full two-dimensional additive scalar space at $\mathbf Q_3$ and zero middle. Its A counterpart is pure additive e. The local indices of C23 §9 are $d_v(E)=1$ and $d_v(M)=3$, and $h=z_0=0$.

The mark has first $f\beta$ up to units, possibly zero. By §4.3 take the two-letter Kummer with that first row. Its next f coefficient on inertia agrees with that of the genuine scalar lift of β by (7)–(8). The next V and U coefficients on inertia vanish. The second plane differences with the prescribed scalar lifts are characters, since $\tau=\alpha=0$ and the first movement sends the plane to the middle. After sign projection they are odd and unramified, hence zero. In particular the packet and f scalar Kummer admit inverse on cocycles by [C28/packet.md](../C28/packet.md) (3). The inverse is genuine by saturation as in that section. Average for sign. Its middle difference from the mark is additive, so a multiple by λ of a pure e Kummer of the A grade supplies the correction through (3). The two remaining bottom differences are additive and can be corrected separately by $\lambda^2$ times the scalar and the true V inclusion. This is a genuine local marked comparison at the new coefficient.

For each symmetric trial of C23 (9) the first row is likewise an unramified class times a vector in $f,U$. Apply §4.3 with that vector. On the whole plane the second letters on inertia are the corresponding multiples of the scalar by (7)–(8), including zero V discrepancy. The second reading on the locally zero α is a scalar Kummer over zero, thus zero in the odd grade. All resulting plane differences vanish after sign projection. The difference at the middle is additive because the prescribed middle primitive has the same differential. It lies in the pure e space by (6). Hence the two-letter trial is locally Kummer, and the correction in C23 (9) can be zero.

### 6.2. Original Brauer sum

The second $f,e$ coefficient of the **normalized** action on the final packet is unramified. Indeed its inertia entry in §4.3 has zero first grade, and the grade-two adjustment from (7) vanishes on this entry since $Ne$ lies on V and $S_z$ preserves V. The sum after the adjustment is zero. The entry itself is a character, since the first relative action has zero f row. Thus it remains unramified on all extensions and is unchanged in the f component of the torsion calculation after a simultaneous twist.

Apply the argument of [packet.md](packet.md) §1 on the original tangents with arbitrary actual scalar digit τ. The middle kernel point has first $\tau e+a\beta V$ and second f coefficient unramified. Pair it with the two-letter lift of the mark with first $f\beta$. The only extra term compared to packet §1 is the pairing of this unramified second f coefficient with β. It is zero since β is unramified. The projected second U entry of the marked lift is scalar Kummer over zero by the true projection, and hence its pairing with the scalar β vanishes. Thus $\tau\cup\delta_J$ has invariant zero. When β itself vanishes this follows immediately from the same calculation with top zero. The linear and diagonal terms vanish by the scalar duality argument of packet §1, so the entire old contribution at three is zero. At the replacement copies it is zero by $\tau=0$. This proves the substitution for the old sum, even when the line center has an independent local character.

### 6.3. Supplementary site

Choose the odd-degree $D_0$ of C23/packet §9.2 containing the required line and constant splittings after adjoining ζ. Include $\sqrt[3]{4}$ in the constants. Write $D_0(\zeta)=L_0$, with $v_{L_0}(\lambda)=e_0$ an odd power of three divisible by three and residue degree l an arbitrarily large odd power of three. Adjoin $\epsilon$ to $L_0$ to obtain the good field L of §2, a quadratic extension. A twist from the negative base with valuation two modulo three on $L_0$ retains nonzero valuation modulo three on L. The untwisted first digit vanishes on L. Sections 2–3 and (8) give
$$
              L_{L_0}=e\mathscr D(-C)\oplus F\mathscr D(C).
$$
Indeed this equality holds after adjoining $\epsilon$ and descends by restriction and norm, since the degree two is prime to three. This is the aligned row of C23 §9.2. In its notation $q=(e_0+1)l/2$, $w=(e_0-1)l/2$ and
$$
           d_v(E)=q-1,\qquad d_v(M)=4q-2,\qquad h=z_0=0.
$$
The local mark is trivial there since the lines split. For the symmetric trials the first movement vanishes. The middle primitive is zero and both second letters are scalar Kummers over zero, lying on their majority axes. Thus zero correction suffices at this site too.

With the away profiles of C28 and the arithmetic assumptions of C23 §9.2, the indicated schedule with $4M_0$ rational original copies gives $d_E=1,\ d_M=2+l$ after the good negative decrements. The profiles have no plane deficit at three, so the ordering by α suffices. All modifications specify local data for a **single global scalar**. This supplies the compact positive-short comparison for $\alpha_3=\rho_3=0$, assuming the cited global inputs. No conclusion about nonzero local α or ρ follows just from these models.
