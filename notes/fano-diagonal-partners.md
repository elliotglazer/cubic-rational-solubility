# Hyperbolic partners for a nonscalar diagonal second digit

Research proof for audit, 21 December 2026. This continues sections 7–9 of fano-middle-interpolation.md and fano-middle-brauer.md. The hypotheses are the full elementary rotation group $V$, independent sign, and the full middle algebra over the line and sign field $L$. The inertial normalizations, finiteness and geometric assumptions are those used in the cited notes. We treat the previously missing case
$$
               b=B a,\qquad B=\operatorname{diag}(t_1,t_2,t_3)
                           \quad\text{nonscalar}.
$$
Together with those notes this removes the nonparallel-axis requirement except when all the $t_l$ are equal.

## 1. Axes and the invisible classes

Choose $i,j$ with $t=t_i\ne0$ and $t_j\ne t$. Choose the initial marked line so that $N_i,N_j$ are nonzero, by cyclically permuting the axes in the marking. Put $r_l=-N_l$. In the hyperbolic coefficient plane $U=\langle u,v\rangle$ of the neighbor set
$$
                    \alpha=v+t u,\qquad \beta=v-t u .
$$
These are orthogonal and both have nonzero norm. Write $(-,-)$ for the coefficient pairing. Use the simultaneous tangent construction of fano-middle-brauer. The protected marker on the positive sign of the neighbor has shape
$$
                 x=(N a,d_* u),\qquad d_*(\tau_l)=r_l
$$
at normalized ramified inert axis-$l$ places. Retain at least one such place on each axis and a negative-sign line-identity gauge of zero marked residue. Maintain the original scalar $Z$ test, the zero negative $U$ test, and the extra $\xi$ requirements of that note. The gauge complement $C_\pm$ consists of the first-isogeny Selmer classes with zero residue at the chosen gauge.

As in fano-middle-interpolation §9 let $H\subset C_+$ consist of the elements with middle component inflated from the rotation field. Put $F=\ker(H\to H^1(k,E))$. Every $y\in H$ has form $(X a,\ell_y)$ with $\ell_y$ a pair of scalar characters of negative sign. At any active negative-sign axis-$l$ prime its residues obey
$$
           X e_l=\left(-(\ell_y)_u(\tau_l)+t_l(\ell_y)_v(\tau_l)\right)e_l .
                                                               \tag{1}
$$
Thus $X$ is diagonal. For $y\in F$ the residue is in $\langle v+t_l u\rangle$. In particular $F$ is exactly the scalar plane Selmer with zero gauge reading. The negative hidden space is zero. Indeed the negative middle inflation vanishes by the independent sign, and the whole negative scalar plane Selmer is killed by the initial inert and axis tests. At additional inert primes the latter remains zero since its unramified subspace intersects the new Kummer condition trivially.

Use only the pure $E$ operations of fano-middle-interpolation §3, with $\xi=0$ at the active split sites as in fano-middle-brauer §7. The plane and the $u$-line separately are stable under first digits at these sites. All the pure $E$ operations have invertible matrices on the plane and on this line, with zero effective old correction on each, including affine systems whose fixed middle part is inflated. Thus they preserve dimensions and old data on $H,F$ and transport $x$ in its required shape. The torsion gauge remains the same. There is no assumption of a separate stable system on the $\alpha$-line at the split sites.

## 2. Producing orthogonal readings at many sites

Fix $n$ large compared with the present $\dim F$. First grow $n$ positive middle classes $Y_1,\ldots,Y_n$ with private middle readings and zero old localizations by the pure $E$ operation. This does not increase $\dim F$. We then insert $n$ inverse pairs of fresh negative-sign primes with line Frobenius on axis $i$, as in fano-middle-interpolation §4. For the pair indexed by $l$ prescribe the old middle readings
$$
             (Y_h)_E(\mathrm{Fr})=\delta_{hl}\,(2t)\,a_{\mathrm{Fr}}
                          \qquad (1\le h\le n).
$$
This is possible by the private readings. Use the chosen elements and their inverses in the joint finite quotient including the protected elementary ray field, all characters, and $\xi$. The inverse reads the negatives of both sides. Take scalar twisting parameters $\kappa_l$ for the individual pairs with valuation one on the pair and locally cubic on the old set, and use the same letters for their normalized scalar Kummer characters. At the other pairs all unramified sign characters vanish locally. Consequently
$$
                      Y_l'=Y_l+\kappa_l\beta
$$
are positive Selmer classes, since $-(-t)a+B a=2t a$ on this axis. Likewise $\kappa_l\alpha\in F$ since $-t a+B a=0$ there. The marker adjustment is $r_i\sum_l\kappa_l u$. For each pair the contributions to the fixed row cancel, because the two $\xi$ values are opposite. The new classes still have zero gauge reading. The $Y_l'$ are independent modulo $H$ by their private middle readings. Let $Y$ be their span.

Let $f_0$ denote the dimension of $F$ before these pairs. For these primes and any other subsequent inert $i$-axis sites, the quotient of $F$ by the kernel of those residue readings maps injectively to copies of $\mathbf F_3\alpha$. With no other new inert sites, the kernel is exactly the original space of dimension $f_0$, because vanishing on the new inertia coordinates recovers the old unramified conditions. At one selected prime in each pair the classes $\kappa_l\alpha,Y_l'$ have the two independent private readings $\alpha,\beta$. These facts require no independence assumption on the other primes of the pairs.

## 3. Two parity choices

Before any final pure middle preparation put
$$
             F_\alpha=\{y\in F:\ell_y\text{ takes values in }
                                              \mathbf F_3\alpha\}.
$$
This is the scalar Selmer with conditions pulled back under $\alpha$ and zero gauge reading. At an additional negative-sign $i$-axis prime its original local condition is zero, and after scalar ramification it is full of dimension one. At a $j$-axis prime both conditions are zero by $t_j\ne t_i$. All statements refer to these scalar conditions, not the full positive Selmer group.

We may require $\dim F_\alpha$ to be even. To do so first take a spare inverse pair on the $i$ axis, with the $Y_l'$ middle readings zero, preserving the earlier sites and all old conditions by taking the pair in inverse ray classes. These prescriptions remain possible since the private middle readings have not changed. If a parity flip is needed, take **three** further primes with the same Frobenius as the first of the spare pair on the old finite data **before** the spare pair, including the full dual scalar Selmer at that time. Require also identical ray readings among the three primes for the enlarged protected set including the spare pair. To achieve this one can choose any common lift to the enlarged finite quotient and then take three distinct primes in its conjugacy class. All relevant scalar and middle readings have the indicated values after choosing the local embeddings. The total elementary ray reading is zero, so a single twist with valuation one at all three and unchanged protected local data exists. The old dual scalar Selmer after the spare pair is the kernel of the two new localizations in the preceding dual Selmer. Its readings on the three new Frobenii are therefore zero. By Poitou–Tate the triple increases $\dim F_\alpha$ by exactly three. The previous $Y_l'$ remain locally Kummer since their middle values there vanish. The marker is adjusted by the common twisting parameter times $r_i$, and the sum of the three $\xi$ readings is zero.

Independently we may flip the parity of $\dim C_+-\dim C_-$ by an extra inert triple on axis $j$, with the same ray reading and zero middle evaluations of the $Y_l'$ on all three Frobenii. This does not change $F_\alpha$. Each of these primes changes the Euler difference by $2-3=-1$ because the neighbor coefficient action at a negative sign is $+1$ on $E$ and $-1$ on $U$, and scalar ramification exchanges the unramified dimensions. Torsion dimensions do not change. The adjustment to the marker is by $r_j$ times the new scalar twist. The original $Z$ test retains the same harmless inflations at each axial prime, because its unramified values already die in the original first-layer cohomology there. Thus we may and do assume opposite parities. There are at most three new non-$i$ sites, so after all these operations
$$
 \dim F\le f_0+2n+8,\qquad
 \dim\ker\big(F\to\text{all new }i\text{-axis residues}\big)
                                      \le f_0+3.                   \tag{2}
$$

## 4. Preserving enough readings

Write $K=k(\zeta)$, with $k$ here the current ground field after the disjoint quadratic choices of the initial step. On $G_K$ all neighbor cocycles are literal additive homomorphisms. At the stage after §3 take
$$
              T=\{g\in G_K:a(g)=0,\ d_*(g)=0\},
                       \qquad R_g(y)=\ell_y(g)\in U .
$$
Use the restrictions of these readings on $F+Y$. Since the rotation characters are sign-positive while all scalar plane entries and $d_*$ are sign-negative, a scalar plane entry vanishing on $T$ is a multiple of $d_*$ on $G_K$. For $F$ this shows the readings are jointly injective: a pair proportional to $d_*$ would have to lie simultaneously on the different residue lines for $i,j$ by (1), since $r_i,r_j$ are nonzero. Moreover
$$
            R_g(y)\in\mathbf F_3\alpha\ \ (\forall g\in T),\ y\in F
                    \quad\Longleftrightarrow\quad y\in F_\alpha .
                                                                  \tag{3}
$$
Indeed the projection onto $\mathbf F_3\beta$ would be proportional to $d_*$, but it vanishes on the $i$-axis inertias. The coefficient must be zero.

When more split operations are needed, retain exactly these readings as follows. Choose finitely many elements of $T$ giving all evaluations on the finite list of classes above. Represent their simultaneous finite readings by good primes of the ground field split on the sign and the lines, with Frobenius as indicated. Add these places to the protected set **before** the next operations, using chosen embeddings. Since all relevant classes are unramified there, their full cochain values over $K$ are determined by the localizations. Thus these same readings remain available on their continuations, and still annihilate the marker. We may use such detecting Frobenii independently of whether $\xi$ vanishes there, since these are protected places without scalar ramification, not active split sites.

Now grow both middle spaces further, with the parity giving $\dim C_+$ odd and $\dim C_-$ even. Require the positive mobile complement of $H$ to have dimension at least $\dim H-1$, and to contain the continued $Y$. Prepare private middle readings on mobile bases in both signs as in fano-middle-interpolation §9. The zero effective outputs there preserve the tests and old localizations just arranged. We continue to regard $F_\alpha$ in (3) as the subspace identified by the **retained** readings. There is no need for pure $\alpha$ values on the new split sites.

## 5. Random scalar commutators

Use first the terminal commutators over $K$ of fano-middle-interpolation §7 to set the entire row of $x$ on $H$ to zero. This is possible by the annihilator test (15) there and the fixed-row conclusion of fano-middle-brauer. All commutator specifications below are made in the **same** terminal selection. They add since the cocycles are additive on $G_K$ and hence vanish on its commutator subgroup.

Now use a uniformly random linear combination of the changes given by pairs of retained readings $R_g,R_h$ of §4. These give the forms
$$
           (R_g(y),R_h(y'))-(R_h(y),R_g(y'))
                    \quad\text{on }F\times (F+Y) .               \tag{4}
$$
Indeed the first argument has zero middle, so there is no middle contribution in the commutator formula. The marker vanishes on both elements, so this change leaves its whole row unchanged.

Here is the row count, with $n$ arbitrarily large. For a nonzero $y\in F$ let $U_y$ be the span of the retained $R_g(y)$. This is nonzero by §4. For a line $W\subset U$ write $r_W$ for the rank of the projection of the list of readings on $F+Y$ to $U/W^\perp$. The following bounds hold.
* If $U_y=W$ is a line, the space of possible changes of the row at $y$ on $F+Y$ has dimension at least $r_W-1$. Indeed a vector annihilating every change must have projected readings proportional to the scalar list of $y$, by the vanishing of all two-by-two determinants in (4).
* If $U_y=U$, the space of changes has dimension at least the rank of all readings on $F+Y$ minus four. Indeed choose two indices whose readings on $y$ form a basis. The values at those two indices for a vector annihilating all row changes then determine its readings at every other index by (4).
* For every line $W$, $r_W\ge n-1$, and the joint rank on $F+Y$ is at least $\dim F+n-1$. To see this, the $n$ selected inertias read the two standard independent vectors on the $n$ pairs of classes in §2. Taking linear combinations of these inertias with coefficient sum zero gives readings in $T$ and costs only one scalar dimension in the projected rank. On $F$ the $\beta$-projection is zero at all these sites. Thus the $Y$ readings are independent modulo those of $F$, up to at most one dimension. On $F$ itself we have injectivity.
* For any line $W\ne\langle\alpha\rangle$ at most $3^{f_0+4}$ vectors of $F$ have readings in $W$. Indeed all differences of normalized inertias between new $i$-axis sites give evaluations in $T$, since the marked value is the same $r_i u$ at all of them. For a vector of the indicated type these differences must vanish, since their readings also belong to $\langle\alpha\rangle$. The vector thus has a single common scalar residue and we apply (2).

The probability of a complete zero row against $F+Y$ is at most $3^{-r}$ for an available row-change rank $r$, regardless of the initial form. A union bound for vectors of full type and of line types other than $\langle\alpha\rangle$ is therefore $O(3^{f_0+6-n})$, tending to zero.

By (3) the remaining vectors are exactly $F_\alpha$. On this space the changes in (4) give every alternating form, since $\alpha$ has nonzero norm and the scalar readings on $F_\alpha$ are jointly injective. Its dimension is even by §3. The probability that its resulting alternating form is nonsingular is bounded below independently of that dimension: in dimension $2m$ it is $\prod_{j=1}^m(1-3^{1-2j})$, for example by splitting off the first vector and a partner successively. Hence a simultaneous choice exists for which $F$ has no nonzero vector orthogonal to $F+Y$.
 
## 6. Completion

Let $P$ be the positive mobile complement, and write $H=\langle x\rangle+F+H_0$ as a direct sum. Using the private middle markers, set the remaining entries of the $x$ row against $P$ to zero and vary $H_0\times P$ arbitrarily, as in the companion. This does not affect the $F$ rows, since their middle components vanish and the private markers are purely middle. Independently every alternating entry on $P$ and on the full negative complement can be set by pairs of private middle markers.

For clarity, the injective rows of §5 suffice for nonsingular completion on $F+H_0+P$. Split a nondegenerate part of the initial restriction on $F$ off by orthogonalization. The remaining part $R$ of $F$ is its radical. By §5 it pairs injectively against $P$. Take $P_1\subset P$ pairing perfectly with $R$ and put $P_0$ equal to the annihilator of $R$ in $P$, so $P=P_1\oplus P_0$. The restriction to $R+P_1$ is nonsingular regardless of the other entries. After subtracting $P_1$ components from $H_0$ to kill the $R$ readings, one still has the full freedom on $H_0\times P_0$ and on $P_0\times P_0$, keeping $P_1$ entries fixed. Subtracting $R$ components to finish the orthogonalization does not affect this freedom. Since $\dim P_0\ge\dim H_0$ and the remaining total is even, pair $H_0$ perfectly with that many $P_0$ partners, set the partner block and its entries against the leftover part to zero, and choose a nonsingular alternating form on the even-dimensional leftover space. This completes the required positive radical exactly $\langle x\rangle$. The negative complement can be made nonsingular outright.

The terminal switch and parity argument of fano-middle-interpolation §§7–8 now give global Kummer membership of $x$. The original $Z$ test was preserved, so applying $\nu$ to this class proves the original mark Kummer as in §6 there. This gives the asserted rational-point conclusion under the stated inputs.

## 7. Scalar $B$ with a nonzero off-diagonal plane digit

There is another case, including $B=0$, where the nonparallel-axis and anisotropic-axis arguments can both be discarded. Continue to assume the full elementary rotation group, independent sign and full middle algebra as above, and suppose
$$
                     B=t I,\qquad \theta|_{G_L}\ne0 .
$$
Here $\theta$ is the $u$-component of the first digit of $v$ on the neighbor, as in (1) of fano-middle-interpolation. Put $\alpha=t u+v$. The plane action on $G_L$ at the first digit now has the form
$$
                  c I+\theta N_0,\qquad N_0(v)=u,\quad N_0(u)=0.
$$
There is no hypothesis on $t$.

### Extra pure-plane observations

As in fano-middle-interpolation §3, literal $E$-matrix units supported on either single grade are available. Subtract the $E$ blocks from a first digit with nonzero $\theta$, project to the chosen grade of $U$ by the sign projectors, subtract the scalar plane component using the same projectors and the pure middle projectors, and normalize. This gives the literal block $N_0$ on $U$ in the positive grade alone. It is available also if the active primes have to split on $\xi$ in fano-middle-brauer. Indeed on $G_L$ all entries in the first digit are sign-negative, while $\xi$ is positive.

The invertible zero-output observation construction in fano-interpolation §13 therefore gives literal readings
$$
                    y\longmapsto e_y(g)u,\qquad
                    \ell_y=d_y u+e_y v ,
                                                               \tag{5}
$$
vanishing on the opposite grade and the positive middle coordinates. More precisely take the adjusted input with coefficient $N_0$ on the upper triangular word path. The input adjustment vanishes on the gauge complement. Evaluations of $e_y$ over the kernel of the rotations, sign and $\xi$ suffice for the entire dual of their character space: these are sign-negative characters and the extra characters removed on the sign field are positive. Actual differences of normalized inertias read the indicated values and have zero first digit. The observation is invertible with zero effective output also on $U$ and on the $u$-line, since the action preserves both. On the original scalar $Z$ test it has this same property. In fact on the two scalar composition factors of $U$ the coefficient $N_0$ acts by zero, and these scalar systems have the slope $c$ used by the $Z$ test. One can take observations simultaneously with the middle preparations. They preserve localizations, the marker shape and all the dimensions used below.

Put
$$
             F_u=\{y\in F:e_y=0\}.
$$
In the terminal commutators the readings (5) give every alternating form on $F/F_u$, with zero effect on the marked row. To see this take one of the two elements to be the designated inertia difference giving (5), and the other any element of $G_K$. The change on two classes of $F$ is a nonzero unit times the exterior product of the two $e$ readings. For the marker, its own $e$ reading is zero and its value on the other element has zero pairing against $u$. The exterior products span since $e$ is injective on $F/F_u$. It suffices to have the $e$-readings of the classes before final observations. Their rank persists by retaining a finite set of ordinary detecting Frobenii as in §4. Alternatively use the invertible observation simultaneously on the quotient plane modulo $u$, which keeps the same kernel dimension.

### Parities for the pure plane

Start with the same initial restrictions, with a protected inert gauge of zero marked residue. Arrange
$$
           \dim F\ \text{even},\qquad
           \dim C_+-\dim C_-\ \text{odd}.                          \tag{6}
$$
At a fresh inert axis prime, the allowed $F$ residue is the single line $\alpha$ by (1). At a fresh inert line-identity prime it is all of $U$. In each case the former local scalar-plane condition was zero. To see that one can adjust the parities exactly, take a spare inverse pair of each kind and include in the elementary ray prescription the old dual of the scalar-plane Selmer with zero gauge reading. That dual has trivial coefficients. Upon inserting these sites it shrinks to its kernel of restriction there. Now repeating either selected Frobenius at three more primes, with the same enlarged ray and $\xi$ data at all three, gives a valid new twist. The new dual does not shrink further, since the Frobenius readings are already zero there. Thus by Poitou–Tate the axis triple increases $\dim F$ by three and the identity triple by six. Each triple flips the Euler parity of the two full grades, because the local eigenvalue dimensions are three and two. The two operations suffice for (6). As before the marker increment uses $r_l$ times the twisting character on each axis and zero on line-identity triples. The $\xi$ corrections sum to zero. None of the three earlier scalar tests is spoiled.

Add as many inverse pairs as necessary on a single axis $i$ with $r_i\ne0$, again repeating the already detected Frobenius on the old dual plane system. Each pair increases $\dim F$ by exactly two without changing either parity. On the $u$-line the local condition is unchanged at zero since the residue on a nonzero axis must be proportional to $\alpha$. Thus $\dim F_u$ remains bounded, while every pair gives the pure classes $\kappa_l\alpha$ with private normalized residues. All have zero gauge reading. After this, pure middle growth gives the sizes and individual parities of the full complements used in §4. These and the word observations above keep $F,F_u$ and the full earlier localizations.

### The two remaining blocks

First set the entire marked row against the hidden space by the fixed-row and commutator argument above. For $y\in F_u$ the scalar character $d_y$ cannot be a nonzero multiple of $d_*$ since its readings are zero on every chosen $i$-axis inertia and the marked reading is $r_i\ne0$. Hence values of $d_y$ on the common kernel of $d_*$ and $a$ span the whole dual of $F_u$. Use commutators with an element of this kernel and the difference between one selected inertia and a final spare selected inertia. These differences vanish on $F_u$ and the marker and read the standard $v$-coordinates on the corresponding $\kappa_l\alpha$ classes for all nonspare indices. The first element also vanishes on the marker. Consequently we can arrange that $F_u$ has injective rows against $F/F_u$, without changing the marked row. Use enough pairs for this purpose.

It remains to complete an alternating form on the even-dimensional $F$. Its entries outside the rows of $F_u$ can now be changed by every alternating form on $F/F_u$ by (5). Split off a nonsingular part of $F_u$ if necessary and then pair its radical with partners in $F/F_u$. The remaining dimension is even and the free quotient block permits a nonsingular completion, as in §6. In fact the injective rows against $F/F_u$ suffice regardless of the original block on $F_u$. This makes the whole $F$ nonsingular. The arbitrary middle entries of §6 finish both primary forms, maintaining the marker. The desired point follows just as before.

Thus, under the same middle-algebra and group assumptions, the unresolved scalar case after this argument has $\theta|_{G_L}=0$.

## 8. A scalar nonzero $B$ with an independent second-digit character

Assume $B=t I$ with $t\ne0$ and $\theta|_{G_L}=0$. Keep $\alpha=t u+v$ and $\beta=v-t u$. In this section we use the normalization $(u,v)=-1$ of fano-middle-brauer and its $\xi$. The vanishing of $\theta$ over $L$ implies its vanishing over $K$: it is additive on $G_K$, changes sign under the negative involution, while every character factoring through the rotations is positive.

Write $\nu$ for the additive ordinary character defined by the normalized Hermitian multiplier $1+\lambda^2\nu\bmod\lambda^3$. Equivalently it comes from the three-adic cyclotomic character divided by its sign, reduced modulo nine. Put
$$
                           \omega=\xi-\nu/2 .
$$
We prove the same rational-point conclusion if $\omega$ is independent of the three rotation characters. As usual retain the old finite data before the initial choice of parameters, with the disjoint quadratic extension preserving this independence.

### An unvarying entry

Over the sign field the actual first digits are
$$
 f u=-a+c u,\quad f v=t a+c v,\quad
                f e=A e-t(a,e) u+(a,e)v.
$$
Consequently $f\alpha=c\alpha$ and its orthogonal complement is stable too. The second digit $J_g$ of fano-middle-brauer at an element of $G_K$ with $a(g)=0$ satisfies
$$
                        (J_g\alpha,\beta)=-2t\omega(g).
                                                               \tag{7}
$$
Indeed $J_g+J_g^\dagger=f_g^2+\nu(g)I$ by the Hermitian identity. In the two plane coordinates the off-diagonal coefficients of $J_g$ vanish there, its two diagonal coefficients sum to $c_g^2+\nu(g)$ and their half difference is $\omega(g)$ by (3) of that note. The pairing (7) is independent of the scalar twist.

For classes with scalar values in $\alpha$ and in $\beta$ respectively, their positive primary pairing is given entirely by local lift terms. In fact a two-layer lift of the first by taking zero upper coordinate has differential in $\alpha$, orthogonal to $\beta$ pointwise. Thus take global primitive zero. At a fresh prime with trivial line action and nonzero twist valuation, write the normalized scalar residues as $m\alpha,n\beta$, with inertia generator normalized by the actual twist valuation. At valuation one the local contribution is
$$
                       c'\,\omega(\operatorname{Fr})\, m n ,
                          \qquad c'\ne0.                          \tag{8}
$$
To verify it, first restrict to $K$. A residual point $m\alpha/\lambda$ on the target, divided by $\lambda^2$, gives a two-layer Kummer lift with lower coordinate $c m\alpha$ and correction $J_g m\alpha$. On inertia the projection has the prescribed residue. The local Kummer condition is transverse to the unramified space by scalar inertia, hence this represents the class. Pairing the correction against $n\beta$ uses (7) on the unramified Frobenius, as all changes in (7) from inertia scalars vanish. At an inert place the reading is doubled on the square of Frobenius and restriction also doubles the local invariant, so the same coefficient works downstairs. This proves (8). A site of different valuation with $\omega=0$ contributes zero as well. If one of the two classes restricts to zero the local contribution is zero: over $K$ even its representative is zero and the corresponding lift can be taken zero when needed. At unused good sites use unramified lifts.

If either class is continued in the line-split observations or growth operations with $\omega=0$ on all new Frobenii, the pure $\alpha,\beta$ descriptions persist on the respective continuations. The action on the scalar plane at all these sites is scalar; every line in it is stable and the observation has zero old output. The same statements apply to the class $d_*\alpha$ whenever it is in $F$, since in the $u$ direction of the marker the effective new scalar system is identical to the one for $d_*\alpha$. Indeed literal scalar changes by the prescribed input sources are the same there: the middle part of the marker is inflated and hence evaluates to zero over $L$. At protected sites the local cube identifications leave the local lift contribution unchanged. At added sites use (8). These observations preserve the full block between pure $\alpha$ and pure $\beta$. The terminal variations also preserve it by orthogonality.

### Many independent entries

In all split preparations require $\xi=\omega=0$ on Frobenii. This extra requirement is harmless after adding protected inert ramified sites of trivial line action whose readings detect the entire span of $\xi,\omega$ modulo the rotations. Such sites can be taken in inverse pairs with the protected ray conditions and marker residue zero. Indeed at these sites all positive middle readings vanish by (1) of fano-middle-interpolation, since $a=0$. A linear combination differing from a combination of the extra characters by rotations must therefore already differ only by rotations. Negative middle readings and first digits lose no freedom by the sign argument. The final commutators automatically kill both ordinary characters.

Choose $m$ arbitrarily large divisible by three. Take $2m$ fresh inert primes with trivial line action and **the same** elementary ray reading $s$ on the protected set, with $\omega(s)\ne0$. This exists by independence, and we include the extra characters in the ray data throughout. Twist to valuation one on all the primes, leaving the protected sites unchanged. Simultaneously change $d_*$ by a character of valuation one on the first $m$ and zero otherwise, also locally zero at the protected sites. The two elementary ray obstructions vanish by the multiplicities. This preserves the fixed-row identity for the mark: all these are allowed line-identity choices, and the $\xi$ contribution is zero since $m$ is divisible by three.

For any vector $b$ of length $2m$ of coordinate sum zero, there is a scalar Kummer character $\kappa_b$ with these residues, zero on the protected set, unramified off the indicated and protected places. The class on the neighbor with value $\kappa_b$ times $\alpha$ or $\beta$ is now locally Kummer. Indeed at each inert line-identity site the two-dimensional plane of inertia readings is fully allowed. Formula (8) on these classes in the two different lines gives a fixed nonzero multiple of the dot product on the coordinate-sum-zero hyperplane. Its rank is $2m-2$. Also, if $d_*\alpha\in F$, this class has nonzero pairing against one of the $\kappa_b\beta$: take $b$ to be a coordinate difference between the two halves of this list. These conclusions persist through subsequent inert additions, where all prior pure classes are locally zero by unramifiedness on sign characters. When $d_*$ changes at later sites, its old local values remain fixed. The $\kappa_b\beta$ are zero at those later sites. The conclusions also persist through the split operations by the preceding calculation.

### Completing the count

Use one or two more inert identity-line primes if needed for the opposite parity of the grades, with prime-to-three-order Frobenius on the relevant previous data and marked residue zero. Add the $n$ axial inverse pairs of §2, with $r_i\ne0$ and $n$ arbitrarily large after $m$. The auxiliary parity constructions of §3 are no longer needed. As in §4 prepare enough middle observations and growth, giving the required individual parities and sizes. The $\kappa_b\beta$ and corresponding pure $\alpha$ classes continue as above.

The count in §5 now changes only as follows. For readings on the kernel of $d_*,a$, the kernel on $F$ has dimension at most one, and is contained in the line of $d_*\alpha$. This follows by testing a multiple of $d_*$ at an $i$-axis site. No such nonzero vector is radical by the fixed entry above. The vectors on $F$ with readings in $\alpha$ are exactly the actual pure $\alpha$ classes as before. All readings on the full sign field may be taken after the preparatory observations. Alternatively one can retain the earlier readings using detecting Frobenii and use the transport of the pure classes just established.

The rank on $F+Y$ of all readings is now at least $\dim F+n-2$. The estimates for every line type distinct from $\alpha$ are unchanged with $f_0$ now depending on $m$. For the $\alpha$ type, with $f_\alpha=\dim F_\alpha$, the rank $r_{\langle\alpha\rangle}$ is at least $f_\alpha-1$ by the nonzero norm and the kernel bound. A radical candidate from $F_\alpha$ must already kill the pure $\beta$ space. Thus there are at most $3^{f_\alpha-2m+2}$ candidates, each nonzero-reading candidate with probability at most $3^{-f_\alpha+2}$ of having zero row. The resulting contribution is at most $3^{4-2m}$. Choose $m$ large and then $n$ large. The union bound is strictly below one. It gives the same injectivity on $F$ required by §6, completing the proof.

What remains in the nonzero scalar case after §8 has $\theta|_{G_L}=0$ and $\omega$ in the span of the rotations. In particular $\xi$ by itself cannot replace $\omega$ in this test: the multiplier term in the Hermitian identity need not vanish.
