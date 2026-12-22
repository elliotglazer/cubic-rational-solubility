
# The omitted-axis secondary switch for unequal diagonal second digits

Proof for audit, 21 December 2026. Read with fano-pointed-middle.md, fano-grid-third.md and fano-secondary-digit.md. Assume the elementary rotations with independent sign, full middle generation, $B=\theta=0$, and the gauged bottom-to-middle second digit zero. Use the same primary controls and, separately, the hypotheses on the second neighbor in fano-grid-third §§1–2. There is no hypothesis on the third digit here. Use $K=k(\mu_3)$ over the current ground field, with the old disjointness conventions. Normalize $\beta(u,v)=-1$, $P:u\mapsto v$ killing $E,v$, and retain $\Pi$ as that literal integral map on higher levels.

## 1. Exceptional correction

In the notation of fano-pointed-middle write
$$
                R\Pi R^{-1}-\Pi=\lambda^2\alpha P
                                                \pmod{\lambda^3}.
$$
Here $\alpha=J_{vv}-J_{uu}$ is the difference of the two diagonal second digits on $G_K$, an ordinary character independent of the scalar twist. For the formula note that $R_{Ev}$ and $R_{uE}$ have order at least three, by the gauged vanishing and orthogonality, and $R_{uv}$ has order at least three by isotropy. Assume $\alpha\ne0$. If $\alpha=r^ta$ is a rotation character, choose the representative of the marking so $N_j=0$ for an index with $r_j\ne0$; the other entries of $N$ are the two nonzero elements. We retain the notation $x=(Na,d u)$ for its neighbor representative.

As in fano-grid-third, let $X$ be a locally Kummer two-layer lift of $x$, and consider only the possible exceptional test
$$
                         Y=PX+\lambda Z,\qquad
                   Z\in Z^1(k,M'\chi)
$$
with $Y$ locally Kummer. Normalize all readings on the negative gauge inertia $\tau_0$ to zero, with the same conventions on representatives. Prepare the private negative observations as in fano-pointed-middle §5, with this modification.

At each initially chosen inert support prime of marked residue $l$, impose on $Z$ the **translated** negative Kummer condition
$$
                       Z-l\alpha v\ \in\ \mathcal L_- .          \tag{1}
$$
This is necessary. Over the local sign field the Kummer cocycle $X$ is cohomologous to the differential of a point represented by $m/\lambda^3$ with residual coordinate $m_u=l$, by the scalar-inertia argument of §5. The difference between the images of this differential by $\Pi$ and the differential of $\Pi m/\lambda^3$ in the two-layer module is $-\lambda\alpha l v$. This proves (1) by the kernel-layer preimage property, and descent to the inert completion follows by the prime-to-three degree. At later line-split observations require $\alpha=0$ on the auxiliary Frobenii by sign, so no translation is required. Keep the originally protected places unrestricted for $Z$.

Use the linear span of this affine system together with the homogeneous relaxed tests. The negative observations have private readings on all nonzero $E$ projections over $L$, since they have negative sign. Indeed the simultaneous system is invertible with zero effective correction on the whole old local space and the same affine translations stay at the earlier places. As before the kernel of restriction on negative $E$ is zero. For a pure plane member the inert equations give $Z_u=0$ globally and force its trivial-coefficient $Z_v$ as follows. First use enough inert identity-line pairs of $l=0$ to reduce both components to inflations, choosing them after the original finite data. At good inert sites a trivial coefficient is unramified, and the intersection of the ordinary graph with the unramified space is zero. If $\alpha$ is not in the rotation span, add an inert identity-line pair with $l=1$ and nonzero $\alpha$; thus no pure plane member with inhomogeneous parameter one exists. If $\alpha=r^ta$, each inert axis gives $Z_v(\mathrm{Fr})=-N_i\alpha(\mathrm{Fr})$ by (1). Consequently the only candidate is
$$
                            Z=qv,\qquad q=-r^t Na .             \tag{2}
$$
The homogeneous pure plane system is zero in both cases.

For the private observations retain the full negative enlarged system modulo this pure kernel. Each nonzero observed combination is detected by (8) of fano-grid-third. Therefore either the test is quadratically independent modulo the ordinary negative tests, or one can subtract such tests and assume
$$
                              Y=PX+\lambda q v                \tag{3}
$$
literally in cohomology. Only this latter case needs the following argument.

## 2. The scalar primitive

Use coordinates on $T'=T_3(J')\otimes\chi$ through the four layers $T'/\lambda^4=J'^\chi[9]$. Its Weil form is $E_9$. Over $K$ write
$$
 E_9(wu,w'v)=\epsilon[\bar w w']_\lambda
$$
in additive coordinates, absorbing the hyperbolic sign into $\epsilon$, a unit. Let $c$ denote the common first scalar digit, so $c,d$ are negative-sign characters; $\alpha,q$ have trivial coefficients. We need the following continuous one-cochain with values in the sign line:
$$
                              \partial A=\alpha d+c q .        \tag{4}
$$
Juxtaposition denotes cup product unless otherwise stated. To see existence, at every place lift both $X$ and (3) locally through **three** layers as actual Kummer cocycles. Such lifts exist by local Kummer divisibility of the representing point over the algebraic closure; adjust representatives to give literal reductions. If the resulting lifts are $W,V$, then
$$
                    V-\Pi W-\lambda\widetilde q\,v
                                       =\lambda^2 z
                                                 \pmod{\lambda^3}
$$
for some local cochain $z$, with $\widetilde q$ an integer lift of $q$. Differentiate over the local sign field and take the $v$ component. The commutator contributes $\alpha d$ and the second term $c q$; integer carries have order at least three after multiplication by $\lambda$. Thus the right side of (4) is locally exact. Global exactness follows by Brauer reciprocity, first over $K$ and then by restriction and transfer. This uses the Kummer property of (3), not of $PX$.

For a four-layer cochain lift $\widetilde X$ put
$$
 \begin{split}
 B(\widetilde X)&=\tfrac12 E_9(\widetilde X\cup\Pi\widetilde X)
                        +E_9(\widetilde X\cup\ell),\qquad
                     \ell=\lambda\widetilde q\,v,\\
 D_X&=-\tfrac12 E_9(X\cup C\cup X)-E_9(X\cup\partial\ell),
                      \qquad C=R\Pi R^{-1}-\Pi .               \tag{5}
 \end{split}
$$
In the last line lifts are immaterial since $C,\partial\ell$ have order at least two. The formula uses the finite scalar coefficient $q$ with fixed choice of integer lift, assigning zero to zero. It is also valid off $G_K$ with the semilinear action. Both terms of $D_X$ lie in the order-three coefficients; it is a cocycle by the cup identities. If $A_X$ is any primitive, then up to a fixed sign
$$
        \operatorname{CT}(X,Y)=
          \sum_w\operatorname{inv}_w\{B(W_w)-A_X\},            \tag{6}
$$
where $W_w$ are local Kummer lifts of $X$ to four layers. This is the calculation of fano-secondary-brauer §2 with the additional linear term. Differentiating the added term contributes exactly the ordinary unsymmetrized relative pairing of $\partial\widetilde X$ against $\lambda q v$, besides its term in (5); the same holds in the local difference. Only the sum in (3) must be Selmer.

## 3. Choosing the omitted-axis Frobenii

Let $L_0$ contain $K$, the fields of the two non-omitted rotation coordinates, $d$, and **every pure positive $v$ Selmer character in the gauge complement**, not merely the ones initially in the radical. Use the smallest such Galois field. Thus it splits $x,q$ and the indicated positive classes but omits $a_j$ by the independent signs. One can and will enlarge the finite scalar old set over $L_0$ for the interpolation construction, without adjoining more splitting characters to $L_0$.

Choose $g\in G_{L_0}$ with $a_g=e_j$ and the following properties on the finite data. Its first digit on $M'$ is
$$
                  F=I+N_0,\quad N_0u=-e_j,\quad
                      N_0m=(e_j,m)v,\quad N_0 v=0.             \tag{7}
$$
Its first digit on $M''$ is identity. Its evaluations on all normalized negative $E$ characters and on the negative gauge complement of $J''$ are zero. To arrange these, take the positive part of an axis-$j$ evaluation under sign conjugation in the joint additive quotient over $K$, then multiply by the gauge inertia $\tau_0$. The $E$-matrix, scalar and second-neighbor first digits on $K$ other than the indicated rotation blocks are negative characters; the common scalar at the gauge is one. All normalized readings on that inertia are zero. In particular $F$ is invertible.

Choose normalized inertia $\iota$ with $x(\iota)=u$, using the initial inert axial place of $-N_i=1$. Its first digit is identity. Since $x(g)=0$, write $X(g)=\lambda X_1(g)$. We may impose
$$
                        X_1(g)=F w,\qquad w_v=0 .              \tag{8}
$$
Indeed multiplying $g$ by a power of $[\tau_0,\iota]$ adds a freely chosen multiple of $u$ to $X_1(g)$, without changing any previous additive prescriptions. This follows by the affine two-layer cocycle law, since both first digits are identity but $x(\tau_0)=0$. The $v$ component of $F^{-1}u$ is $-1$, by $N_0^2u=-v$. Thus there is a choice with (8). This is why an axial rather than an identity Frobenius is useful here.

Now set
$$
                 h=[g,\iota],\qquad g_s=g h^s,
                       \quad s=0,1,2 .                          \tag{9}
$$
These all lie in $G_{L_0}$ and agree on the abelian readings over $K$. They have
$$
 X_1(g_s)=F(w+s u),\qquad
 A(g_s)=A(g)-s\alpha(g),\qquad \alpha(g)=r_j\ne0.               \tag{10}
$$
The first equation again follows by the cocycle law, now using $F$. For the second observe $d(g)=q(g)=q(\iota)=0$, $d(\iota)=1$, and apply (4) to the commutator. The restriction of $A$ to $G_{L_0}$ is additive.

## 4. Regular sources and one scalar moment

Use the regular module $\mathcal V=\mathbf F_3[\Gamma]$, $\Gamma=\operatorname{Gal}(L_0/k)$. Write $\epsilon_1(e_\gamma)=\chi(\gamma)$ for its scalar map to the sign line, and $\epsilon_0(e_\gamma)=1$ for its scalar map to the trivial module. Use the physical duplication and antidiagonal invertibility construction of fano-secondary §2 with diagonal $P^0=0$ on paired sites. Use the three Frobenius types (9), each repeated the same nonzero number modulo three, denoted by $n$. We may choose either $n=1$ or $n=2$; this includes the physical duplication factor. Choose sufficiently many vertices of each kind. The effective first digits on each sign of the two neighboring lattices are invertible by (7). As usual include the finite old cochains needed below in the Frobenius data, choosing the additional old scalar places before constructing the sources.

For detail about the old columns, the scalar functional over $L_0$ for $g_s$ is represented by $h_s=h_0+s h_1$. Choose $h_1$ in the image of $1-\iota$ on the old local space over $L_0$. Indeed $h$ in (9) is the difference of $g$ and its $\iota$-conjugate on the abelian quotient over $L_0$. The scalar cup identifying evaluations has no sign on $\iota$. Thus from any old column $h_0$ for $g$ the corresponding difference works. The sum of the $h_s$ over the sites is zero, and their first moment $\sum_s n s h_s$ is killed by corestriction with **either** scalar character (and with every coefficient module split by $K$) because $\chi(\iota)=1$. This assertion uses the actual columns, not merely their evaluations.

Let $b_s$ be the sum of the regular cocycle sources at sites of type $s$. Put
$$
                  b=\sum b_s,\quad t=\epsilon_1 b,\qquad
                        z=\epsilon_0\sum s b_s .                 \tag{11}
$$
Thus $b$ is a coboundary at the old places and $z$ is zero there. At a private prime of type $s$, writing $l$ for the scalar character of inertia one from the construction,
$$
                      b=e_1 l,\qquad t=l,\qquad z=s l .         \tag{12}
$$
Indeed on the diagonal subspace $P^0=0$ the actual source matrix is the scalar diagonal plus $RZ/2$ in the notation of fano-interpolation §3. The last correction annihilates the first residue list by the zero sum of the old columns. For the weighted residue list it vanishes **after scalar projection** by the first moment just proved and $(RZ)_\pm=R^\pm Z^\pm$. No assertion of zero weighted regular old column is required.

The ordinary first-Selmer systems on $M',M''$ retain their full dimensions with parametrizations by old solutions. The input evaluations at every site in any one system agree because the elements (9) agree on all characters over $K$. The response in that system is therefore constant on all the sites, obtained by applying $F^{-1}$ or identity as appropriate; the antidiagonal coordinates are zero. Thus the effective old correction is zero by the sum of the actual columns. This works also for the relaxed negative tests having prescribed translations at the old sites. The pure positive $v$ classes in the gauge complement literally persist since the chosen Frobenii kill them. No new normalized pure $v$ classes arise: use the same scalar calculation on the pure $v$ line, which $F$ preserves, and at the split sites the pulled-back graph is its scalar graph. In this calculation the affine translations in the negative system remain unchanged, since the new marked inertia is zero.

The negative primary pairing on $J''$ is unchanged by (8) of fano-interpolation: all its normalized readings vanish at these Frobenii, and each primitive over the subgroup killing the two readings is additive, so its sum over (9) is zero. The negative primary pairing on $J'$ is unchanged too. Here one includes the elementary $u$-coordinate condition in the initial inert cuts: this ordinary character is zero at each new inert site by the negative Kummer graph (the $E$-to-$u$ digit is zero), so identity-line and all axial tests kill every such character, allowing unrestricted original old places. At subsequent split line-trivial sites the projection to $u$ satisfies the scalar system and the zero-correction operations preserve the vanishing. Consequently all ordinary negative tests have values in $E+\langle v\rangle$ and read only $v$ at the new Frobenii. Their continuations add only $v$ components.

For the last pairing assertion one can use the following direct projected calculation. Lift these negative cocycles through two layers with values in $E+\langle v\rangle$ on both layers. This module is stable because the line $v$ and its perpendicular are stable through two layers. The global differential and the scalar-change primitive, after cupping with another such test, use only the two $E$ projections. The latter are unchanged. A primitive of their residual cup exists because it is the full cup of the two ordinary negative tests. At old places changes of local lifts are identified by the cube scaling, as in fano-interpolation §10; the old local values of the continued classes agree. At new places the $E$ projections vanish. The local Kummer lifts of the remaining $v$ values can be taken entirely in the two layers of $v$: the point $m v/\lambda$ divided by $\lambda^2$ gives this since $R_g v$ has no off-line component through order two. Hence no new local term other than the primitive enters. Its sum over (9) is zero as before. Unramified good terms vanish. This proves both primary controls without assuming that unramified $v$ readings were zero before the switch.

## 5. The two affine lifts

Write $T_t=1+\lambda t$ through two layers, and use the actual cubic scalar at higher precision. Define
$$
 \begin{aligned}
  p(e_\gamma)&=\chi(\gamma)(\rho(\gamma)w-x(\gamma)),\\
  X^0_b(g)&=T_{t(g)}X(g)+\lambda p(b(g)),\\
  X_b(g)&=X^0_b(g)+\lambda z(g)u,\qquad
  Y_b=PX_b+\lambda qv .
 \end{aligned}                                                    \tag{13}
$$
Here $\rho$ is the residual neighbor action. Its restriction to $G_K$ is trivial. The first affine lift is a cocycle by the same affine formula as fano-secondary §3, and the last addition is a cocycle since $\lambda u$ has trivial coefficients. The term $qv$ in the kernel layer also has trivial coefficients and can be retained literally. At the old places these are transported Kummer lifts: the regular cocycle is a local coboundary and the ordinary character $z$ vanishes. For $Y$ apply $P$ to the affine transport, using that $\lambda qv$ is unchanged by scalar transport and $P$ commutes on the two layers. At a new prime (12) and (10) show explicitly that $X_b$ is the coboundary of a vector of reduction $w+s u$ since the first digit at Frobenius is $F+l(\mathrm{Fr})I$ and on inertia it is identity. The correction $q$ is zero there so $Y_b$ is likewise a coboundary. At all other places the unramified conditions suffice. The residual $x$ is unchanged.

We calculate the change of (6) in two stages. In the first stage $X^0_b$ need not be locally Kummer at the new places; this stage only tracks the global primitive.

## 6. The regular part of the primitive

On $\mathcal P=\mathcal V\rtimes G_k$ use the affine action (13) before adding $z$, with $b$ now the first coordinate. The expression $D_{X^0_b}-D_X$ is a universal three-cocycle with values in $\mu_3$. It restricts literally to zero on $G_k$ with first coordinate zero and on $\mathcal V\times G_{L_0}$. For the latter assertion $x=q=0$ there, so both copies of the two-layer affine cocycle are divisible by $\lambda$ and $\partial\ell$ vanishes.

It admits a global primitive $U$ on $\mathcal P$, zero on the zero section. To prove this use the extension spectral sequence with kernel $\mathcal V$. In total degree three the edge restriction to $\mathcal V$ is zero. For coefficient degrees one and two the cohomology of the elementary abelian group $\mathcal V$ is its dual in degree one and the sum of its alternating square and a Bockstein copy of the dual in degree two, with the outside coefficient twist. Each is a direct summand of a sum of regular modules for $\Gamma$: use the regular tensor square with diagonal action and the alternating projector. Restriction from $G_k$ to $G_{L_0}$ is therefore injective on their cohomology by Shapiro. The target spectral sequence for the direct product degenerates by Künneth, so the vanishing after restriction kills these graded pieces as well. More explicitly a survivor whose image on the target is zero has an $E_2$ representative with zero image there, hence is zero by injectivity. The remaining piece is inflated from $G_k$ and vanishes on its splitting section. This proves exactness. Subtract the pullback of the zero-section restriction of any primitive to normalize it. Take continuous cochains; all these data can be prepared before selecting the primes.


At an old place where $b$ is a coboundary, the zero section and the section defined by $b$ are conjugate. This gives a local prism in $\mathcal P$. Use the given local Kummer lift $W$ at one end and any lift of the translating term on the connecting arrow, taking the actual cubic scalar as its linear part. Conjugated transport defines a four-layer cocycle on the two-object groupoid lifting $X^0_b$; the other end is Kummer since the transport is a scalar isomorphism followed by addition of a coboundary. Use the cochain $\ell$ of (5) on all the edges, via projection onto $G_k$. On this groupoid the difference of the $B$ expressions of (5) has differential the pullback of $D_{X^0_b}-D_X$ since both lifts are cocycles. Subtracting $U$ gives a cocycle whose class restricts to zero at the first end. The two vertex restrictions are cohomologous by the prism identity, so at the new end $U$ accounts for exactly the local change in (6) modulo coboundaries. Here $z$ is zero.

At a new prime the restriction of $U$ to $\langle e_1\rangle\times G_{L_0}$ is a cocycle with zero restriction to $G_{L_0}$. By Künneth it is cohomologous to a sum
$$
                        l\cup\gamma+b_0\operatorname{Bock}(l),
$$
for a fixed character $\gamma:G_{L_0}\to\mathbf F_3$, a fixed coefficient $b_0$, and the first coordinate $l$. Trivialize the sign at the chosen prime over the base, using the same transport as in the interpolation. The invariants of the first term are a common constant times $\gamma(g_s)$ since $\gamma$ is unramified there, and these readings vary affinely in $s$ by (9). For the Bockstein with constant coefficients $\mathbf Z/9$, compare the differential with that for $\mu_9$ under the transported generator. The latter connecting map is zero locally by Kummer theory, since every class modulo cubes lifts modulo ninth powers. The difference is the cup of the character $(\kappa-1)/3\bmod3$ with $l$, up to sign, with $\kappa$ cyclotomic. Thus its invariants also vary affinely in $s$, and in fact are constant since the commutator in (9) has trivial cyclotomic image. All fixed characters here are in the finite data before selection, and summing $n$ copies of each type kills these two contributions. This proves that $U$ has no net effect at the new places.

## 7. The scalar moment part of the primitive

Define the one-cochain
$$
            A_b=A+L(b)-tq,\qquad L(e_\gamma)=\chi(\gamma)q(\gamma),
$$
where $tq$ **here** means pointwise multiplication. Since $\partial L(b)=-q\cup t$ and $\partial(tq)=-t\cup q-q\cup t$, we have
$$
               \partial A_b=\alpha\cup d+c_b\cup q,\qquad c_b=c+t .
$$
At a private place $q=0$, $L(e_1)=0$ and $A_b=A$.

Normalize values in the subgroup killed by three of $\mu_9$ by division by $3\epsilon$ in the additive coordinates of §2, with the same sign action. On subtracting the two values in (5), the change on passing from $X^0_b$ to $X_b$ is
$$
 \begin{aligned}
  (D_{X_b}-D_{X^0_b})/(3\epsilon)
  &=-\tfrac12 z\cup\alpha\cup d+\tfrac12 d\cup\alpha\cup z
                                         -z\cup c_b\cup q \\
  &\equiv -z\cup(\alpha\cup d+c_b\cup q)
                                   =\partial(z\cup A_b).          \tag{14}
 \end{aligned}
$$
Here on the full base group the characters $c_b,d$ have sign, the others are ordinary, and the cup notation incorporates these actions. For the first summand the product of scalar powers in the Hermitian pairing is $\overline\lambda\lambda^2=3\lambda$; for the second it is $\lambda^3=-3\lambda$. For the third use $\partial\ell=\lambda^2 c_b\cup q\,v\bmod\lambda^3$. The equivalence uses the graded reversal of $d\cup\alpha\cup z$. Specifically, exchange adjacent factors with the cochain identity $\partial(fg)=-f\cup g-g\cup f$ for pointwise products of characters and multiply by the remaining factor, with the usual differential sign. Thus there is an exact equality after adding the differential of a two-cochain trilinear in $d,\alpha,z$. This correction is literally zero where $z=0$ or $d=0$.

In (6) take the new primitive to be $A_X+U(b)$ plus $3\epsilon$ times $z\cup A_b$ and the indicated correction in (14). At old places the scalar part is zero, while at a private place $d=0$. Use the common normalization of the local invariant with tame inertia in the first cup slot, so that the invariant of $l\cup A$ at a private place is identified with $A(g_s)$. The sum of the scalar contributions in normalized units, **before** the subtraction in (6), is then
$$
                  n\sum_{s=0}^2 s(A(g)-s\alpha(g))
                       =-n\alpha(g)\sum_{s=0}^2 s^2.            \tag{15}
$$

## 8. The private quadratic terms

At a new place put $m_s=w+s u$. By §5 take $W=\partial_b\widetilde m_s$ for a four-layer lift of $m_s$, and $\ell=0$. Integration by parts gives
$$
          B(W)\sim-\tfrac12 E_9(\widetilde m_s\cup C\cup W).
$$
In fact the differential of $E_9(\widetilde m_s\cup\Pi W)$ equals twice the left side plus $E_9(\widetilde m_s\cup C\cup W)$. The known orders of $C$ and $W$ are two and one. The order-one inertia of $W$ is $m_s$ and $\alpha$ is unramified. Consequently, in the units of (15), the local invariant of $B(W)$ equals
$$
                         -\tfrac12\alpha(g)(w_u+s)^2 .
$$
Indeed the scalar power product $\lambda^3$ contributes a minus sign, as does reversing the unramified and inertial cup slots. At good places other than the private sites all terms in the difference are unramified. From (15) and (6) the total change is therefore
$$
                  \frac n2\alpha(g)\sum_{s=0}^2 s^2\ne0.         \tag{16}
$$
The alternative multiplicities $n=1,2$, and omission of the operation give all three values. In particular one can set the exceptional secondary output equal to zero. Formula (16) uses the scalar primitive and the local quadratic term together; using just one can give a wrong coefficient.

## 9. Returning to the original fivefold

Split primes of nontrivial axis can enlarge the original bottom scalar system $S_Z$. We do **not** require preservation of that system after starting this operation. Indeed the common lattice comparison gives a morphism
$$
                                \lambda:J'^\chi\longrightarrow J
$$
on every twist, induced by multiplication by $\lambda$ since $\lambda T'\subset T$ in the ambient rational Tate space before the sign twist. This is the CM morphism on the common rational variety, with integral maps at all primes, equivalently the map at the end of fano-neighbor §4. To distinguish the scalar character $z$ in (11) write $z_0$ for the bottom of $M$.

In the initial two-layer cocycle $X$ the $v$ coefficient has order at least one. Under this morphism $X$ maps into $J[\lambda]$, and on the sign field the image has coordinates
$$
                (0,Na,(X_v/\lambda)\,z_0)
                       =\eta+\xi z_0,\qquad
            \xi=X_v/\lambda-\tfrac12 a^tNa.                    \tag{17}
$$
Use the convention $u=\lambda h,\ v=\lambda^{-1}z_0$ and write each torsion representative as a numerator over $\lambda^2$. The image of the $u$ term is then integral, the middle gives the displayed middle, and the bottom is exactly as asserted. The later hyperbolic gauge eliminating the second digit of $v$ does not change this calculation when $u$ is retained and $v$ changes by $\lambda E$ plus a multiple of $\lambda^2u$, with the adjoint completion on $E$. In general one can instead take the literal projection in the ambient lattice and use its bottom coefficient. The scalar $\xi$ is a character as both summands are cocycles with equal projection modulo $Z$, including on the base with the chosen $x$. Equivalently one may recover the base equality from the sign field since the line action has trivial sign, the restriction is invariant and the index is prime to three.

Already on the **initial** twist this image is locally Kummer by functoriality. The original $\eta$ is Selmer there too. Hence $\xi$ lies in the initial $S_Z$, assumed cut to inflations, so $\xi z_0$ is a coboundary of a middle vector. In (13) the added terms have no $v$ coordinate because $w_v=x_v=0$ in the residual representation. The scalar multiplication also leaves $X_v$ unchanged through two layers. The later affine switches (5) of fano-grid-third have the same property. Thus (17) stays cohomologous to $\eta$ **regardless of any new bottom scalar classes**. A final global Kummer conclusion on $X$ now gives the required conclusion on $\eta$ by the displayed morphism.

## 10. Continuation and scope

After (16) take the actual positive primary radical on the new twist. Under the second-neighbor hypotheses of fano-grid-third §§1–2 it suffices to test the negative ordinary classes and the lifts of the pure positive $e v$ radical classes. No assertion of invariance of the entire positive radical is needed. For $e=d$ we have the literal lift (3), transported as in (13), whose secondary pairing against the marked lift is now zero. For every other direction use any lifts normalized on the gauge. The finite field for the subsequent switches of fano-grid-third §§4–6 now contains **all** the line characters. Hence $q$ is zero on its absolute group. All old private negative readings still apply since the residual pure positive $v$ characters were retained and the negative continuations have unchanged $E$ projections. In particular the gauge inertia and all previously recorded negative private elements give the original evaluations on the relevant residual classes.

For clarity, in the final switch family the full exceptional lift still has the form $P X_{\rm new}+\lambda q v$. Repeat §6 verbatim on the direct sum of the later regular sources over the full residual field of fano-grid-third. On the product of this regular module with the residual kernel we again have $x=q=0$; the same Shapiro argument supplies a primitive of the full change. The relative comparison at old places uses the prism as in §6. At each private place just one direction can be nonzero, the new lift is locally zero, and both the primitive and all local terms depend only on that one binary choice. Everywhere else the change is unramified. This proves directly that the exceptional output is linear with zero constant, as required for the simultaneous extraction. The universal primitive is chosen before the directions, so any additional ramification may be placed among the protected old primes.

This completes elimination of the exceptional secondary obstruction associated to $\alpha\ne0$, conditional on the simultaneous ordinary and exponent hypotheses and the geometric inputs listed at the outset. In particular it does not assert that a two-dimensional radical on the second neighbor can be ignored.


## 11. Changing gauge for this operation only

Here is the compatibility needed when the ordinary third-neighbor test was built with an $N$ having $N_j=b\ne0$ for the only $j$ with $\alpha(e_j)\ne0$. This section assumes $\alpha=r^ta$ and that we have reached the exceptional output (3) with $q=-r^tNa$ in the original gauge. Denote the switching source by $b_{\rm src}$ to free the letter $b$.

Use any initial inert axial inertia $\tau_j$ at axis $j$, normalized by scalar digit one. Its marked inertia is $-b$. Use $K_1(m),K_2(m)$ for the first and two-layer Kummers of the constant torsion point with coordinate $m$; in particular on the sign field the numerators are $(R-1)m/\lambda$ modulo $\lambda,\lambda^2$ respectively. With the compatible scalar lifts of $u,v$,
$$
     K_1(u)=(-a,c u),\qquad K_1(v)=c v,\qquad
     K_2(v)-P K_2(u)=\lambda\alpha v .
$$
The last identity follows by applying the commutator of §1 to $u$ and dividing by $\lambda$. These are identities of cocycles with the indicated sign actions, or can be checked after restriction to $K$ with prime-to-three descent for the Kummer equalities. Thus take
$$
 \begin{gathered}
  N'=N-bI,\qquad d'=d+b c,\qquad q'=q+b\alpha=-r^tN'a,\\
  X'=X+bK_2(u),\qquad Y'=Y+bK_2(v)=P X'+\lambda q'v .
 \end{gathered}
$$
Their finite pairing is unchanged. The new residual $x'$ has zero reading on $\tau_j$. In the proof of (8)–(10) only this residual vanishing is needed, not the vanishing of the kernel-layer reading of $X'$ there. Use $\tau_j$ instead of $\tau_0$ in constructing the Frobenii. For $\iota$ take an inert axial normalized inertia having $-N'_i=1$.

Temporarily take gauge complements normalized on $\tau_j$. This is possible by the inert sign and the scalar unit on inertia. It does not change a finite pairing. On $B_2$ with $\theta_2=0$ the two scalar torsion Kummers are $cH,cZ$, so the previous named radical becomes $d'H,d'Z$. On $B_1$ the negative gauge adjustment is by torsion Kummers with coordinates in $E$, adding only $E,v$ and preserving the zero $u$ projection. On the positive classes with zero $u$-coordinate the adjustment uses only $K_1(v)$. In particular it changes neither the mobile $E$ readings nor the subspace of classes with zero $u$-coordinate. Normalize every pure positive $v$ class in this way in defining $L_0$. It still omits $a_j$ by the signs.

For the possible positive $E$ growth on $A_1,A_2,A_3$ include its characters in the vanishing prescriptions for $g$ in (7). The precise requirements are to kill the positive $E$ projections with zero $u$ on $A_1$, all on $A_2$, and those with zero $Z_3$ on $A_3$. Their joint span has no nonzero intersection with the rotation span: indeed over each retained inert axial prime these projections are unramified with zero Frobenius by the first-layer graph, including for $A_3$ where only $Z_3$ feeds $E$. Evaluation on the three axes proves the assertion at once. Hence the choice is possible on the positive part, and multiplication by $\tau_j$ does not disturb it since these characters are unramified at an inert site. The mobile characters are not adjoined to $L_0$; one need only prescribe their Frobenius values in the extra finite data. All slope-zero assertions here concern literal characters.

Consider the third-neighbor obstruction when $k=C_0 a$. The first digit in its positive grade has $E$-column from $Z_3$ equal to $k$, scalar $c$ on the plane diagonals, and no first column out of $H_3$. A term $Z_3\to H_3$ does not matter. The first digits at the types (9) are invertible on this lattice as well, since the middle diagonal is identity, the plane diagonals are one and the extra blocks are strictly triangular in the order $Z_3,E,H_3$.

A positive third-neighbor candidate of $Z_3$-coordinate $d$ changes by $b$ times the $Z_3$ torsion Kummer, and by an $H_3$ torsion Kummer for gauge normalization, giving $Z_3$-coordinate $d'$. Its middle becomes $-C_0N'a$ plus any allowed free term in the usual construction. More generally one can require that **all** these candidate middle readings vanish on $g$: any relation with the rotation functionals in the enlarged set must have rotation coefficient zero at $j$ by evaluating at the original inert axis $j$, since $d'$ has zero residue there. Thus sending $a$ to $e_j$ is consistent with killing all these extra middle coordinates. Scalar plane characters of negative sign vanish on $g$ by the sign projection followed by the new gauge. All these assertions persist on every $g_s$.

Consequently the candidate classes and the growth test on $A_3$ have zero readings at the new Frobenii. They persist literally. No new candidates occur: the local $Z_3$ projection obeys its independent scalar equation with scalar digit $c$, and the old-to-new parametrization in §4 respects that projection, as follows either from the triangular equations or by projecting them and applying the scalar inverse. A prescribed $Z_3$-character $d'$ has zero residues at the new sites, so the old projection is exactly $d'$ there too. The same argument in the opposite grade for pure $H_3$ uses its scalar graph and proves the scalar cut persists. The new ordinary entries between the positive candidate classes and the growth test are unchanged. For each pair its primitive is additive on the subgroup of the sign field killing both classes. It contains $g,g_s,h$, so the normalized contribution of those readings sums to zero by (9). The entire third-neighbor exclusion of fano-grid-finite §1 therefore persists.

The same argument preserves the ordinary negative pairing on $B_2$ in this gauge, and the $B_1$ calculation of §4 applies unchanged. On $A_1$ every class with $u=0$ normalized on $\tau_j$ persists literally, since the positive middle projections were killed and the remaining scalar character has negative sign. There are no new classes with $u=0$ by the same projected scalar inverse. Thus selecting the necessary cubic witnesses later still uses exactly the mobile middle criterion of fano-grid-finite §2, including in the presence of a positive growth.

Finally subtract the corresponding two-layer torsion Kummers on the **new** twist. The positive mark is restored with the original matrix $N$ and scalar $d_{\rm new}=d-b t$ since the scalar digit is now $c+t$. The correction $q$ in (3) is restored unchanged. Also the two-layer $v$ coordinate of the restored $X$ is exactly the former one: $K_2(u)$ has the same $v$ coordinate before and after scalar twisting since the matrix entry $(v,u)$ has order at least two, and (13) did not change this coordinate of $X'$. Thus §9 is unaffected. The named positive and negative plane characters involving $d'$ return to the corresponding claims with $d_{\rm new}$ after the new torsion adjustments, including the $A_3$ exclusion. On the original gauge inertia $t,z$ vanish. Although $b_{\rm src}$ is a coboundary there, $p(b_{\rm src})$ could still reflect the affine translation if $d'$ is nonzero on inertia. In this case one normalizes the two-layer readings again by a coboundary of a vector on the old gauge. Its $v$-coefficient must be zero as the $v$ reading has not changed. A global coboundary does not affect the conclusion of §9 or any finite output. The exceptional lift can be changed by the corresponding $P$ coboundary throughout. As usual the later finite quotient is taken with the normalized actual representatives.

This allows the original choice of $N$ for the growth obstruction to be made before choosing $j$ for the secondary switch. The two choices need not omit the same index.
