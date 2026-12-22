# The scalar line group in the Fano method

Research note, 21 December 2026. The first results here apply to arbitrary first congruence image. A conditional completion for the independent sign uses the **full first-digit algebra**, an extra hypothesis on the surface. The last sections discuss what happens without it. The argument is conditional on the Fano, interpolation, Brauer comparison and finite Sha inputs indicated below.

## 1. The module and signs

Use the notation of [fano-ambient.md](fano-ambient.md), with $M=R/3\Lambda$, the form $B$ up to common scaling, and $\eta$ in $H^1(k,M)$. Let $I=\langle z\rangle$ act by the simultaneous internal scalar rotation of all three coordinates. Put $n=z-1$. In the basis $h,e_1,e_2,e_3,d$ with $d=\lambda_d e_1$ the images are
$$
 nh=-e_1-e_2-e_3,\qquad ne_i=-d,\qquad nd=0 .
$$
Thus $n^2=0$, $n^\dagger=-n$, $U=nM$ has dimension two and is totally isotropic, $H=\ker n=U^\perp$ has dimension three, and $V=M/H$ has dimension two. The bilinear form $B(v,nw)$ on $V$ is symplectic. Take
$$
 l=e_2-e_1,\qquad \eta(z)=l,\qquad H=U\oplus\mathbf F_3 l.
$$
Here $l$ is nonisotropic. The formula comes from $(z-1)(e_1-e_2)/\lambda_d$. All these assertions follow also from $\lambda_d^2=-3$ and the trace form.

Write $G=\langle I,x\rangle$ for the joint line and cyclotomic group retained after a prime-to-three extension in [real-Weyl-lifts.md](real-Weyl-lifts.md). The independent sign means $x$ acts trivially on the lines and $\chi(x)=-1$. In the other three cases the representatives below act on $l$ by $\delta$ where $xzx^{-1}=z^\delta$. The classes in $H^1(G,M\chi^i)$ are precisely the $\delta(-1)^i$ eigenspace of $x$ in $M/U$, represented by a cocycle's value on $z$. This follows from restriction since the sign lift has order prime to three, and $1+z+z^2=n^2=0$. For the opposite kernel, $M\chi$, interchanging the signs negates the eigenvalue. For rational $\lambda$-torsion use the $(-1)^i$ eigenspace in $H$.

| $x$ on lines | $\delta$ | on $V$ | $\dim M^G,\dim(M\chi)^G$ | $\dim H^1(G,M),\dim H^1(G,M\chi)$ |
|---|---:|---|---|---|
| identity | $+$ | $1$ | $3,0$ | $3,0$ |
| simultaneous negative conjugation | $-$ | $1,-1$ | $1,2$ | $2,1$ |
| negative transposition | $+$ | $-1$ | $1,2$ | $1,2$ |
| order four, square negative transposition | $+$ | $x^2=-1$ | $1,0$ | $1,0$ |

Indeed $V$ has basis the common class of the $e_i$ and $h$, and $U\simeq V\otimes\delta$. The order-four assertion uses the action proved in the referenced note. In particular the table describes the residual **potential** inflation groups. It does not assert local Kummer membership of every entry. All the grade-zero inflation classes lift integrally from $R$. Over $I$ this follows from the zero norm on $R$ and the surjectivity $R\to M$. Use transfer from $I$ for the signed groups. Equivalently, the quotient of the first inflation space by $\eta$ is the three-part of the algebraic Brauer group modulo constants. In using [fano-brauer.md](fano-brauer.md), the fixed-line condition on its lift is automatic over $I$, since only the identity fixes a line. Transfer keeps that condition. Thus on the initial local construction the primary pairing of $\eta$ against every grade-zero inflated Selmer class vanishes.

For $\delta=+$ the allowed negative elements have scalar part zero if their image centralizes $I$ and has order prime to three. Indeed the cube-primary part otherwise contains $z$ and admits no line. When $\delta=-$ every negative element is conjugate to $x$. On the involution itself the grade-zero Euler jump is $\dim M^{-x}-\dim M^x$, using unramified and ramified local images as in [fano-interpolation.md](fano-interpolation.md) §9. Its values for the four rows are $-5,+1,+3,-1$ respectively, where for order four the same difference is used with the two eigenvalues $-1$ and $1$. In that last case the $(-1)$-eigenspace of $x^2$ contributes neither. For the inversion row the negative conjugation fixes $h,d$ and negates all three $e_i$. For the negative transposition row $l$ is its only fixed vector. These jumps concern places of good reduction away from three.

## 2. Preparatory control of actual residues

This section uses the matrix realization of [fano-interpolation.md](fano-interpolation.md) §§1–7, including its distinction between physical and effective vertices. Denote the two Selmers by $S_+,S_-$, with $S_+$ targeting $\eta$. Use the common splitting field $L$ of the sign and lines, and $\mathscr A$ as in that note. For this section allow arbitrary $G$. At least one split good prime has already been ramified in the parameter as required there. All old classes used here are identified before and after a matrix operation by its old-source coordinate $x$, with the old strict kernels retained.

Suppose $\mathscr A=\operatorname{End}(M)\times\operatorname{End}(M)$. There is a change preserving both Selmer dimensions and acting identically on every inflation, with the following additional property. At finitely many designated new ramified split primes the actual residues of the transported Selmer classes can be prescribed arbitrarily and independently on a chosen complement to inflations and torsion Kummers in **each** grade. They are zero on inflations. On torsion Kummers they are the underlying rational $\lambda$-torsion points, in the common normalization of the interpolation note.

Here is the construction. Set the operator $D$ of §2 there to zero in both grades. In §6 use a matrix
$$
 \mathcal P=\begin{pmatrix}0&T^*\\ T&0\end{pmatrix}
$$
with $T$ unit upper triangular. Put all input and output labels $h_j$ on the second half only. Thus the second half of the solution is zero, the first is $T^{-1}\widehat R_h$, and $\widehat Z_h\mathcal P^{-1}\widehat R_h$ vanishes identically. Choose a first coordinate $i$ of the first half, and from it draw disjoint directed paths to the coordinates bearing the desired inputs. Use a separate path for each summand, repeating labels if necessary. An entry $-w$ of $T$ on an edge inserts the generator $w$ on that path. Use the scalar identity as the first edge of every path, so no variable first-digit edge touches $i$. This realizes at $i$ an arbitrary sum
$$
                   z_i=\sum_j w_j\widehat R_{h_j},
                   \qquad w_j\in\mathscr A.
$$
All variable edges occur on disjoint coordinate pairs in $\mathcal P$, hence can be diagonalized by the prescribed sum-and-difference changes. These leave the coordinate $i$ unchanged. The same construction with disjoint blocks treats any finite list of such outputs.

By §7 of that note, restriction of the adjusted evaluations to the complement has trivial common kernel. With the full algebra this realizes every linear map from that complement into $M$, independently by grade. In particular choose $z_i$ equal there to the prescribed map minus $R_{h_0}$, with $f_{h_0}=1$ as in the interpolation note.

In the actual realization in §6 the original diagonal solution is $p=R_{h_0}$ because the effective old correction is zero. One of the two original vertices therefore has residue $p+z_i$, exactly the prescribed map. It is in the first, active copy among the three repetitions. Duplication as in §5 does not change this residue, since the new antidiagonals have zero input and invertible system. The total effective old correction is zero throughout. The old classes and the strict classes therefore identify the new groups. To see that transported old torsion Kummers represent precisely the new torsion Kummers, one can either read the equations or use the scalar twist directly. In the new model each $m\in M_\mp^G$ has Kummer equal to the old Kummer plus $a m$ for the scalar twist class $a$. Its old corrections vanish and its residues are $m$ throughout, as is also forced by the matching system on the constant vector. The old-source coordinate remains unchanged by this transport.

A useful weaker sufficient hypothesis in place of fullness is that the desired rows minus $R_{h_0}$ on the chosen complement are sums $\sum_j w_j\widehat R_{h_j}$ in the actual algebra. The proof requires no stronger hypothesis.

### One extra class in each grade

There is also a simultaneous growth by one in each grade with all old classes still extending, when the full algebra is available. In the unrestricted construction of §6 use **zero** adjusted labels throughout. Introduce a block of the same form $\mathcal P$ with $T$ replaced by a circuit as follows. Use a unit upper triangular path matrix $T_0$ and border it by a coordinate, placing scalar and regular blocks on the border so that eliminating $T_0$ gives $1-W$ at this coordinate. Here $W=(W_+,W_-)$ is any desired element of $\mathscr A$: take one path per word as above, input and output scalar edges on the border, so that the Schur complement is the indicated difference. Components of $T_0$ for different words are disjoint. This permits independent choice of $W_+$ a rank-one idempotent, and $W_-=0$. The inverse-graph construction is now singular with kernel dimension exactly one per grade, since one triangular half has corank one and the other is invertible, with halves interchanged by adjunction. All its variable edges can still be diagonalized exactly as above.

For clarity, in this singular use do **not** repeat the singular block three times. In the two balancing repetitions use the same vertex types, hence the same $a_i,F_i$ and zero adjusted labels, but change the free constant block to the invertible choice obtained by deleting both border connections and keeping the unit block on the border. The balance and cancellation on the diagonal parts in §6 are unchanged. In all three copies the antidiagonal system has zero right side and zero contribution to the old correction. Thus the only effect of the singular copy is the indicated free kernel. Duplication as in §5 preserves this conclusion. The actual extra class is noninflated and linearly independent of the torsion Kummers since its old-source coordinate is zero and at least one actual new residue is nonzero. The old class extension and torsion assertions follow as in the previous construction. This argument applies the unsolved matching equations of §4 before inversion, so it does not invert a singular matrix.


## 3. A neutral prime for the independent sign

From here through §5 assume the joint image is $I\times\langle\chi\rangle$. Write $K/k$ for the cyclic cubic field of the lines, $L=K(\mu_3)$. Set $T=\mathbf F_3[I]/(z-1)^2$ with the left regular action modulo this ideal and with trivial action of the independent sign. Its augmentation is denoted $\epsilon$. The module $M$ is a $T$-module, and a constant vector $m\in M$ determines the equivariant map $T\to M$ by $b\mapsto bm$.

Assume the twist is ramified at a good split prime $p_*$ of valuation one in the scalar normalization. The grade-zero Selmer is locally zero there and a complement $S_-^0$ to the three torsion Kummers in the opposite Selmer is also locally zero there. This follows from the zero-residue prescription of §2 when its hypothesis holds, since a ramified Kummer class with zero residue is zero. Let $\Sigma$ be a finite set containing all existing bad places, all ramification, and three. Additional finite cochain data below can be protected by enlarging $\Sigma$. Write $f$ for the first-digit matrix in the current twist, on $G_L$, with $f(\tau)=1_M$ on a chosen tame generator at $p_*$. Denote by $X$ the direct sum of $S_+,S_-^0$.

Take a fresh split prime $q$ with a chosen Frobenius $s\in G_L$ satisfying
$$
 f(s)=1_M,\qquad x(s)=0\ (x\in X),\qquad
 u(s)=0\ (u\in H^1(G_{k,\Sigma},T^*)).
 \tag{3.1}
$$
Here $T^*$ is the ordinary linear dual, with **no** cyclotomic sign. The cocycles have well-defined readings on the kernel of the linear action.

By Poitou–Tate there exists $w\in H^1(k,T\chi)$ with zero class at all old places, unramified outside $\Sigma\cup\{q\}$ and with residue $1\in T$ at $q$. Indeed changing strict old and unramified other conditions to relax just that prime gives the obstruction by evaluation on the old dual classes specified in (3.1). The scalar class $a=\epsilon w\in H^1(k,\chi)$ is therefore a legitimate change of twist, old locally a cube and of valuation one at $q$.

The result has the same Selmer dimensions. In the plus grade all original classes persist literally, and in the minus grade the normalized complement persists literally while torsion is replaced with its new Kummers. To prove this, take any class in the new minus Selmer, of residue $m$ at $q$. Subtract $w m$, and the result $y$ belongs to the former minus group, since it has become unramified at $q$. The local Kummer graph condition for $y+wm$ is
$$
                    (1_M-b n)m=y(s),
       \qquad w(s)=a(s)+bn\ \text{in }T .
$$
The coefficient is invertible for **every** unknown $b$, since $n^2=0$. This gives existence and uniqueness for each old $y$, and preserves $S_-^0$ pointwise. The change at a split prime has zero Euler difference, hence the plus inclusion is equality as well. This argument avoids any assumption on the self residue symbol of a chosen generator above $q$.

There is a basic choice of Frobenius in (3.1). Work throughout in finite quotients containing the specified cochains. One can take the image of all module actions, cocycles and cup primitives used below to be a finite extension of $I\times\langle\chi\rangle$ by a 3-group. Indeed the cocycles give triangular extensions by elementary abelian groups. A primitive $P$ of a scalar cup extends this by one more additive coordinate with multiplication determined by that cup, again with 3-group kernel. Choose an involution $\sigma$ lifting the negative sign with trivial line action. Let
$$
                   s_*=(\tau(\sigma\tau\sigma^{-1})^{-1})^2.
$$
This gives $f(s_*)=1$ because $f$ is odd under $\sigma$. It kills every $T^*$ reading, since these readings are even. The normalized classes vanish on both conjugates of $\tau$ and hence on $s_*$. This argument only uses the local zero and the inertia digit at $p_*$, so that prime need not be inert or satisfy any old ray condition.

### Pairing readout

For a pair $x,y$ of normalized classes in one grade choose $P_{xy}$ with
$$
                dP_{xy}= B(x\cup y)\in C^2(k,\mathbf F_3).
$$
Such primitives exist by local duality: at sign-split places the local Kummer condition is self-annihilating, and at the other places $H^2(k_v,\mathbf F_3)=0$. Restrict to $k(\mu_3)$ and apply Brauer reciprocity and transfer for global vanishing. Choose the cochains simultaneously before the prime $q$, protecting all relevant finite ramification. The change in the primary Cassels–Tate pairing is, up to a common unit for that grade,
$$
                              P_{xy}(s).
 \tag{3.2}
$$
For completeness, take a lift $N$ of $x$ through the length-two sequence, with $dN$ in the opposite coefficient module. A primitive $R$ satisfying $dR=B((dN)\cup y)$ changes to $R-a\cup P_{xy}$, since the differential on $N$ changes by $a\cup x$. In the cochain formula of [fano-grid.md](fano-grid.md) §3 all other terms cancel at the old places by the local cube identification. If the cube root changes by a scalar $b$ then the discrepancy is the coboundary of $-bP_{xy}$. At the new prime both old cocycles are literally zero, by unramifiedness, splitting and (3.1), so use the zero local lift. The resulting invariant is the unramified reading of the primitive times the residue of $a$, up to the sign convention. All other invariants vanish by the unramified computation. Finally $P_{xy}(s_*)=0$: on $\tau$ and its conjugate the normalized cocycles vanish, so the readings of the primitive on the two are equal by the cocycle rule with prescribed differential.

Here are three modifications of $s_*$ which still satisfy (3.1).

1. **Two readings in the linear kernel.** Multiply by a commutator $[d,e]$ of elements of $G_L$. All linear readings, including $f$, vanish on it. Up to a common sign its primitive reading is
   $$
                B(x(d),y(e))-B(x(e),y(d)).
   $$
   Arbitrary readings of normalized mobile classes can be prepared by §2 at different inertia elements. In particular arbitrary alternating perturbations among these classes are possible, independently in the two grades. This has no effect on pairings with inflation classes.

2. **A double commutator.** Choose a lift $\gamma$ of $z$ with positive sign which commutes with $\sigma$ in the finite quotient. The lift coset has odd order, so the involution has a fixed point on it. For $d\in G_L$ use $d_+=(d\,\sigma d\sigma^{-1})^2$, which has the same plus readings as $d$, zero minus readings and zero $f$ reading. Put $e=[\gamma,d_+]$. Then $x(e)=n x(d)$ in the plus grade, $x(e)=0$ in the minus grade, and $f(e)=0$. Use the modifying element $[\gamma,e]$. It kills all module readings in (3.1) by $n^2=0$ on both $M$ and $T^*$. Its $f$ reading also vanishes. For an inflated plus cocycle $\beta$ and a mobile plus cocycle $x$ the primitive changes by
   $$
                       \pm B(\beta(z),n x(d)).
   \tag{3.3}
   $$
   Indeed $\beta(e)=0$, and $x(e)$ is fixed by $z$. Apply $P(gh)=P(g)+P(h)-B(\beta(g),g x(h))$ to compare $\gamma e$ and $e\gamma$. In particular (3.3) vanishes for $\beta=\eta$. There is no effect on the minus grade or on an inflated-inflated pair.

3. **A cube.** The element $\gamma^3$ kills every reading in (3.1) of $M$ or $T^*$ by $1+z+z^2=0$. It commutes with $\sigma$, so the $f$ reading is zero. For two plus inflations with readings $v,w$ at $z$, the primitive on $\gamma^3$ is $\pm B(v,nw)$. In fact substituting $z^j=1+jn$ into the cocycle rule gives
   $$
       P(\gamma^3)= -B(v,zw)-B(v+zv,z^2w)
                    =-B(v,nw)
   $$
   in the differential convention above. The minus primitives have zero reading: choose cocycle representatives vanishing on $\sigma$, by averaging over the involution, and then $x(\gamma)=0$ since $x(\gamma)=\sigma x(\gamma)=-x(\gamma)$. This cube modification cannot in general be imposed by requiring a trivial ray class over the whole cubic field. The shorter module $T$ in (3.1) is essential.

The changes add under products, as every modifying element acts trivially on $M$ and has zero normalized readings. Chebotarev realizes their product with $s_*$ in a single fresh split prime. In taking a Frobenius always fix a lift of the prime to the finite data.


## 4. A sufficient theorem for the independent scalar group

Suppose $I$ is the line image, $\chi$ is independent and nontrivial, and a Brauer–Manin family is given. Assume the full first-digit algebra of §2 and finiteness of the relevant three-primary Tate–Shafarevich groups. Then the Fano approach yields a rational point on $X$, subject to the inputs above.

Use [fano-ambient.md](fano-ambient.md) §§4–5 to start the twist, and a further quadratic extension to split the cyclotomic sign locally at all old bad places as in [fano-independent.md](fano-independent.md) §3. Maintain disjointness from the joint line and sign field. There is no loss of the full digit hypothesis: over $L$ the digit kernel has 3-group quotient, and restricting to the disjoint quadratic step leaves its image unchanged. A scalar twist changes each digit by a scalar, not the unital algebra. The Brauer comparison applies to the two initial directions with equal multiplicities. On subsequent twists the same first-row argument applies for every **surviving inflation**, since the old cube classes are unchanged and all newly ramified primes split in the line field. Alternatively, for the row of $\eta$ the primitive on the finite group is zero on the identity.

Write
$$
 S_+\cap\operatorname{inf}H^1(I,M)
       =\langle\eta\rangle\oplus V',\qquad r=\dim V'\le 2 ,
$$
choosing lifts of $V'$ in $l^\perp$. This space is unchanged when one adds new ramification only at primes split in the lines and keeps the old cube classes. The opposite group has no inflations. Add one good split ramified prime as in the interpolation construction and one inert prime split in the lines as in [fano-independent.md](fano-independent.md) §3, keeping all else fixed. The difference of the two Selmer dimensions is now $3-5=-2$. The negative grade has three dimensions of torsion Kummers, the positive grade none. Use §8 of the interpolation note to drop a common number of dimensions until
$$
                        s_+=1+r,\qquad s_-=3+r.
$$
This is possible because the protected dimensions are exactly $1+r$ and $3$, respectively. Subsequent changes at split primes do not affect the difference or the protected dimensions.

If $r=1$ use the one-dimensional growth of §2 once. Now the dimension of the normalized minus complement is either zero or two. Prepare §3 by designating a zero-residue prime $p_*$ and as many auxiliary readings as needed on each complement. This changes neither dimension. The primary pairing of $\eta$ against the surviving inflations remains zero.

* For $r=0$, the required forms already have their minimal radicals.
* For $r=2$, modification 3 gives any alternating form on $V'$ because $B(v,nw)$ is nondegenerate there. Make it nonsingular. Modification 1 gives any alternating form on the two minus mobile dimensions and hence makes that form nonsingular too.
* For $r=1$, write the plus basis $\eta,\beta,x$, with $x$ the new mobile class. First make $C_+(\eta,x)=0$ by the test-vertex argument of §5. This step can be made **before** the preparatory zero-residue and auxiliary readings of §3 if that preparation would not change this pairing. To avoid needing such an invariance assertion, use the preparations **in the same matrix construction as §5**. Now modification 2 makes $C_+(\beta,x)\ne0$ by (3.3), using a designated reading with $B(\beta(z),nx(d))\ne0$. This does not change the zero already obtained. Modification 1 then makes the normalized negative form nonsingular.

In every case the plus radical is precisely $\eta$ and the negative radical consists exactly of the three torsion Kummers. The finite-group argument of [fano-independent.md](fano-independent.md) §3 now shows that $\eta$ is globally Kummer. The conclusion follows from [fano-ambient.md](fano-ambient.md) §1.

## 5. Adjusting the last marked entry in the rank-one case

There is a reason for a separate construction. A single commutator $[\gamma,d_+]$, with $x(d_+)=l$, would change $C_+(\eta,x)$ but might fail the $T^*$ condition in (3.1). Indeed the primitive of $\eta\cup x$ itself encodes precisely such a two-layer module. One must change the matching data too.

We use two observations about §2.

**Local readings.** The statement there about prescribing the actual plus readings applies to the **whole old local space** $V_+$ modulo the common kernel of the actual $R_h^+$, independently of the negative prescription. Indeed if the adjusted readings $\widehat R_h^+(u)$ all vanish, then $R_h^+(u)=f_h m$ for $m=R_{h_0}^+(u)$. The map $h\mapsto R_h^+(u)$ is equivariant up to the sign of the scalar local pairing, by local restriction and transport of the tuple $u$ over the places of $L$. Explicitly,
$$
        R_{g h}^+(u)=\chi(g)\rho(g)R_h^+(u),
      \qquad f_{g h}=\rho(g)f_h\rho(g)^{-1}.
$$
Here $u$ is an old tuple over $k$, so its restriction is invariant under simultaneous permutation and transport of coefficients; no global-origin hypothesis on $u$ is needed. Taking $h=h_0$ forces $m\in(M\chi)^G=0$. Thus $R_h^+(u)=0$ for every $h$. Linear duality and the full algebra now give the stated stronger prescription. The new mobile class has some nonzero reading by noninflation and the old scalar injection.

**Inverse entries.** At any designated egress used in §2 the diagonal physical block of $P_\pm^{-1}$ is zero. To verify this, apply arbitrary input only to that egress. At the level of §6 the auxiliary diagonal row still forces $p=0$. The antidiagonal response there has zero self entry by the bipartite inverse, since the designated coordinate avoided the sum-and-difference changes. Thus there is no diagonal response at the original vertex, even for such an arbitrary input. At duplication in §5 the inverse on its additional antidiagonal has top left block zero by the displayed matrix with identity off-diagonals. The physical self entry therefore remains zero. The same argument gives zero mixed inverse entries for designated egresses on disjoint blocks. In particular a change $\Delta$ of the actual matching matrix supported in rows and columns of a pair of such egresses (that is, in their two-by-two principal submatrix) gives
$$
                (P+\Delta)^{-1}=P^{-1}-P^{-1}\Delta P^{-1}
$$
in each grade, since $\Delta P^{-1}\Delta=0$.

In the preparation of §2 designate, in addition to the previous sites, two physical primes $q,d$ on disjoint blocks. These are completely split in $L$. Prescribe
$$
   m_q^+(V_+)=0,\qquad m_d^+(V_+)\subset\mathbf F_3 l,\qquad
                       m_d^+(x)=l,
$$
where $m_i^\pm$ means the $i$-th component of $P_\pm^{-1}R^\pm$. This is possible by the two observations. Prescribe zero readings at $q$ on the normalized negative complement. We will replace only $q$ by another prime whose old scalar type is **the same**, so $Z,R,f$ are unchanged. Let $\tau_d$ be a tame inertia at $d$ with the original normalization and let $d_+=(\tau_d\,\sigma\tau_d\sigma^{-1})^2$. Take a lift $\gamma$ of the generator of the cubic field. Use
$$
                              c=[\gamma,d_+].
$$
The replacement Frobenius is the original Frobenius multiplied by $c$, or by its square or the identity. It is understood in a finite quotient containing the old scalar data, all previously chosen sources except the replaced one, and the cochains used in the pairing comparison below. Since $\tau_d$ is invisible on all the original old scalar data, $c$ does not change the type of $q$. It changes only the cross reading of the $d$-sources, and the reverse reading by signed transpose. The reason is that every other source and all of its translates are unramified at $d$. For a residue $m$ at $d$, the change in its plus reading at $q$ is precisely $n m$ and in its negative reading is zero. This follows directly by evaluating a cocycle on $c$. The two sign readings in the reverse direction are forced by reciprocity.

The scalar unit readings $d_i$ of the twist at all other sites remain the same, including at $d$. In the notation of the interpolation note they come from $Ce$. The changes of the cross blocks have zero character sum both on the trivial and on the sign representation, since the new word is a commutator with $\gamma$ of positive sign and the scalar coefficient action has $\gamma=1$. The reverse block therefore has zero character sum too. The self block at the replaced vertex is unrestricted. Consequently the total perturbation $\Delta$ is supported in the stated principal submatrix, and $\Delta_+P_+^{-1}R^+=0$ on the **whole local space** by $nl=0$. Thus the effective $D_+$ is unchanged and still zero. The same holds for $D_-$ by transpose. On all normalized negative Selmer classes the changed input to the two-by-two system is also zero: the forward perturbation acts trivially in that grade and the reverse one meets zero residue at $q$. Both sets of normalized representatives therefore stay literally the same global cocycles modulo coboundaries, since they use no source at $q$. The prescribed zero and other auxiliary readings for §3 are retained. The new torsion Kummers are as usual.

First use the selection argument to design the matrix and obtain an initial $q$. Keep all other primes. The classes just identified are represented using only the other sources. The ratio of the two twists will be a local cube at every original old site and every other auxiliary site. For the pairing comparison one must control the ramification of $P_{\eta,x}$ at any remaining sites without a circular prime choice. The scalar primitive for the marked row may be taken in the old set together with the actual auxiliary sites other than $q$. To see this, keep $x$ represented by the fixed sum of old and auxiliary source cocycles, unramified outside that set. The obstruction in $H^2(G_{k,\Sigma'},\mathbf F_3)$ to producing this primitive vanishes because it is zero globally and the strict dual kernel for $\mu_3$ over $k$ is zero. In detail, for $\Sigma'$ containing the original old set and the auxiliary sites except $q$, localization of $H^1(G_{k,\Sigma'},\mu_3)$ is injective by the original scalar injection over $L$ and restriction for $\mu_3$ (the inflation $H^1(G,\mu_3)$ is zero for the independent sign). Adding sites preserves injection since a strict class at a new site was unramified there. Poitou–Tate then gives the required degree-two injectivity. This argument uses the odd-primary version with all places above three included. Thus the primitive is available before choosing the replacement. There is no corresponding issue with the top scalar two-cochain $R$ of the cochain comparison, since one uses the same original $R$ on both sides and its contributions cancel. At another unramified site where the two good twists are related by an unramified scalar, choose unramified local lifts on both sides: their difference, and also the local scalar times the primitive, give unramified cup products of zero invariant.

The old and new prime give zero normalized local readings of $x$ and $\eta$. Apply the comparison (3.2) with the ratio, whose two residues are opposite. The difference of the two Frobenius readings of the primitive is its reading on $c$, up to the chosen power. This equals
$$
                  \pm B(l,l)\ne0
$$
by the same commutator calculation as in (3.3), now with $x(d_+)=l$. Thus one choice makes the required entry zero. In particular the single commutator is used only **inside** the matrix construction. It is not asserted to satisfy (3.1).


## 6. A stronger balanced adjustment, including all the signed scalar cases

This is a more general alternative to §§3–5. It **does not need** a separate short-module prime or the Euler equality used there. Assume the geometric and finite comparison inputs of [fano-ambient.md](fano-ambient.md) and [fano-brauer.md](fano-brauer.md), the matrix realization of [fano-interpolation.md](fano-interpolation.md) through §7, and finiteness of the relevant three-primary Tate–Shafarevich groups. Write $G$ for the joint image of the lines and the nontrivial sign. Assume the first-digit algebra is the full product. Then the Fano method gives a rational point for any such surface with a Brauer–Manin family. In particular the same argument works for all four scalar rows in §1. Fullness remains an extra hypothesis here.

### 6.1. Protecting the marked row on the inflations

Carry out the initial tangent-pair construction with the finite protecting set large enough for all the Brauer classes used below. Use the prescribed line-preserving ramification for the initial twist. Additional changes in this subsection have local cube ratio at the already protected places. Write $P$ for a Sylow 3-subgroup of the joint group, identified with a 3-subgroup of the line group. Each $g\in P$ fixing a line can be introduced as Frobenius at three fresh primes with the same elementary old ray class. The product of their uniformizer idèles is trivial modulo that ray quotient, so one scalar with these three valuations one modulo three, old locally a cube and all other valuations zero modulo three suffices. Do this for all these elements, including the identity if necessary to supply a split ramified prime. At each new prime the old inflation is unramified and the new Kummer condition meets the unramified subgroup trivially. Indeed the rational three-primary points of the target at such a prime are precisely the fixed part of the opposite residual kernel, by scalar inertia. Dividing once and reading inertia gives an injection of this group into the residue module. Away from three these torsion points compute the local Kummer quotient, by invertibility of the isogeny on the small formal subgroup. Thus every surviving plus inflation belongs upon restriction to $P$ to the subspace $U$ of [fano-brauer.md](fano-brauer.md) §5.

Write $h_\pm=\dim M_\pm^G$, $s_\pm=\dim S_\pm$ and $a_\pm=s_\pm-h_\mp$, removing the torsion Kummers. If $a_+-a_-$ is even, introduce one fresh prime of negative sign whose joint Frobenius has 2-power order. Such an element exists by taking an odd power. It is compatible with a trivial elementary old ray class since every intersection with the ray quotient has exponent three. The same idèle argument gives the scalar. This change preserves every inflation, since all such cocycles on a 2-group are coboundaries. Its change in $s_+-s_-$ is
$$
                      \dim M^{-g}-\dim M^g .
$$
The two multiplicities sum to an odd integer: eigenvalues outside $\{1,-1\}$ occur in inverse pairs since $g$ is orthogonal, and $\dim M=5$. Thus $a_+-a_-$ is now odd. For the Brauer comparison at this prime one can use a line over a residue extension of degree prime to three. In the local geometric argument, pass to that extension and divide the invariant sum by its degree, using the exceptional above a line as in [fano-brauer.md](fano-brauer.md) §4. All other newly used primes so far have actual fixed lines.

Let $Y$ be the plus inflations in the current Selmer group. For $y\in Y$, choose a primitive $P_y$ with $dP_y=B(\eta\cup y)$ on the absolute Galois group, linearly in $y$. Existence follows as in §3. On $G_L$ these are additive characters. Their simultaneous values on the kernel of an elementary ray quotient restricted to $G_L$ fill precisely the annihilator of the subspace of $Y$ for which a primitive exists already on the finite joint group. Indeed if $P_y$ vanishes there, the character on $G_L$ factors through a subspace of the elementary ray quotient and extends linearly. Subtracting this global character gives a primitive descending to $G$. Conversely, if a finite primitive exists, the difference is a global scalar character. Choosing the ray quotient **after** choosing the primitives and including their ramification ensures that these differences are among its characters.

For $y$ in this kernel of variation the marked pairing already vanishes. A primitive on the joint group gives a lift to $R/3R$ as in §2 of the Brauer note. On the Sylow the above cyclic tests hold. For the eight rank-one Sylow types, the finite comparison there gives $U\cap\operatorname{im}H^1(P,R/3R)=\mathcal C(P)$, with the indicated projection to $H^1(P,M)$. For clarity this equality needs the actual **liftable dimension**, not just the dimension of $\mathcal C(P)$; the separate lift computation in [fano-independent.md](fano-independent.md) §2 gives that dimension. Transfer of the lift satisfying the line stabilizer equations supplies the required global lift. The independent sign causes no change for plus coefficients. The other Sylow types already have the elementary point or contraction argument in [Weyl-prime-to-three.md](Weyl-prime-to-three.md) §2. The geometric Brauer comparison gives the claimed zero.

Consequently one split prime of trivial elementary old ray class can set the marked pairing to zero simultaneously for every $y\in Y$, by (3.2) with the indicated primitive readings. The dimension difference does not change. This use of (3.2) requires only local vanishing of the two old cocycles at the split prime, not the auxiliary hypotheses (3.1) for preserving all the other Selmer classes.

Every subsequent matrix packet preserves this zero on inflations. Enlarge the old set to include all ramification of the finitely many primitive readings over $L$. In the notation of the interpolation construction each packet uses only split primes with
$$
                    \sum_i h_i=0 .
$$
Its net change on this row is therefore zero by (3.2), because $P_y|_{G_L}$ is one of the scalar characters being evaluated, and each actual residue of the scalar is one in the chosen units. Ramifying at split primes preserves exactly the same inflation groups in both grades.

### 6.2. Enough mobile classes

The sets of torsion Kummers and of inflations have zero intersection in each grade. In fact the split ramified prime detects every nonzero torsion Kummer on inertia, where all inflations vanish. Denote by $Y_\pm$ the two Selmer inflation spaces, and by $X_\pm$ chosen complements to them and to torsion Kummers. These are called the mobile spaces in this proof. Simultaneous singular growth by §2 changes each $a_\pm$ by one. Repeat it sufficiently often, and with the correct parity, that
$$
 \begin{array}{l}
 a_+\ \text{is odd},\qquad a_-\ \text{is even},\\
 \dim X_+\ge\dim Y_+-1,\qquad \dim X_-\ge\dim Y_- .
 \end{array}
$$
No preliminary minimization is necessary. There is no constraint on the difference beyond the previously arranged odd parity. All later operations will preserve both dimensions.

### 6.3. A physical vertex can read arbitrary mobile coordinates up to its torsion

Put $K_\pm=(M_\mp)^G\subset M$ in the underlying common space of coefficients. This is the unavoidable set of residues in each grade coming from the torsion Kummers. For a prescribed linear functional $\ell$ on the mobile complement in one grade, extend it to the **old local space** $V_\pm$ so as to vanish on the common kernel of the adjusted readings $\widehat R_h^\pm$. This is possible by §7 of the interpolation note, since their restrictions separate the chosen mobile complement. Any old strict kernel is part of the inflation space. Similarly one can prescribe any tuple of such linear functionals independently by grade.

If a local tuple lies in that common kernel, the same equivariance calculation as in §5 shows that $R_{h_0}^\pm$ takes values there in $K_\pm$. More explicitly,
$$
    R^\pm_{gh}(u)=\chi(g)\rho_\pm(g)R^\pm_h(u),
       \qquad f_{gh}=\rho(g) f_h\rho(g)^{-1}.
$$
Every such kernel tuple has $R^\pm_h(u)=f_h R^\pm_{h_0}(u)$ and $f_{h_0}=1$, giving the assertion. Thus by adding a linear combination of adjusted evaluations using the full algebra, the actual physical residue map of §2 may be made
$$
                  m_i^\pm = b_i^\pm+\ell^\pm v_i^\pm\quad
                        \text{on all of }V_\pm,
 \qquad b_i^\pm(V_\pm)\subset K_\pm .
 \tag{6.1}
$$
Here $v_i^\pm$ is any prescribed vector. The error $b_i^\pm$ can be chosen zero on the mobile complement: choose it to agree with $R^\pm_{h_0}$ on the common kernel and extend it by zero on that complement. The adjusted combination needed is then $b_i^\pm+\ell^\pm v_i^\pm-R^\pm_{h_0}$, vanishing on the common kernel by construction. In particular a test vertex $q$ can be required to have $\ell^\pm=0$ in both grades; then all normalized classes have residue zero and the torsion Kummers keep their forced residues.

Use disjoint output blocks to prepare one such $q$ and every source vertex needed in §6.4, before making any further variation. The inverse matrix restricted to all these designated vertices is zero by §5.

### 6.4. Permitted Frobenius words at the test vertex

Keep the designated auxiliary primes fixed. The prime $q$ itself may be replaced by a new prime whose Frobenius differs by any product of words described below. Work over a finite quotient including the old scalar data over $L$, the auxiliary sources other than the one at $q$, and the necessary scalar cup primitives for the normalized new classes. All words are invisible on the original scalar data and have trivial line and sign image. This keeps the type of $q$ unchanged.

For one grade choose one mobile functional $\ell$, and finitely many $g_j\in P$ with arbitrary vectors $v_j\in M$ such that
$$
                         \sum_j (g_j-1)v_j=0.                 \tag{6.2}
$$
At distinct designated vertices $d_j$ of the matrix prescribe (6.1) with the term $\ell v_j$ in that grade, and with only the $K$-valued error in the other grade. Let $\tau_j$ be normalized tame inertia at $d_j$. Fix arbitrary lifts $\gamma_j$ of $g_j$ and use the word
$$
                           c=\prod_j[\gamma_j,\tau_j].
$$
In the representation of the matching matrix this changes just the forward blocks at $(q,d_j)$ by the signed choice of $g_j-1$, identical in both grades because $\chi(g_j)=1$. This assertion follows by applying a global source cocycle to the commutator: it is zero on all the other $\tau$'s, its value on $\tau_j$ is its prescribed residue, and the value on the commutator is $(g_j-1)$ times that residue. Its value on $\gamma_j$ cancels. The reverse blocks change by the adjoints. Both scalar character sums of every changed cross block vanish, since both characters are trivial on the $g_j$. Consequently the scalar units at other primes are unchanged. All of these statements also hold if there are several disjoint words, using fresh designated vertices for each.

Let $\Delta$ be the resulting change of $P_\pm$, including the unknown self block at $q$. We claim
$$
                       \Delta P_\pm^{-1}R^\pm=0
                     \quad\hbox{on all of }V_\pm .            \tag{6.3}
$$
For the cross entries in row $q$ this follows from (6.2) and $P$-invariance of $K_\pm$. For the reverse entries this follows from $m_q^\pm(V_\pm)\subset K_\pm$. For the self entry, note that $(P^0)e=0$ for both choices, where $e$ on a block is the vector of sign values. Since the altered cross blocks have zero sign sum, the difference of the two self entries of $P^0$ has zero sign sum too. On $K_\pm$ the action $\rho_\pm$ of each group element is the scalar $\chi(g)$. Thus this arbitrary self difference kills the possible residues at $q$. The first digit has not changed since the original type is fixed. This proves (6.3), including in the signed cases.

The zero inverse submatrix of §6.3 guarantees invertibility after the change, regardless of the self entry. Equation (6.3) implies that the old correction is unchanged and still zero in both grades. All normalized global classes, inflations and mobile representatives remain the same because none has a residue at $q$. The only moving representatives one need ignore are the torsion Kummers.

There is a second kind of word, namely a commutator $[\tau_d,\tau_e]$ of two designated inertia elements. It has zero reading on all the sources, so the same argument applies without any changed cross block. In this case give each of $d,e$ just one nonzero reading on a selected mobile basis, independently in the grades.

### 6.5. What the words do to the two forms

Choose the normalized cocycles in both grades using no source at $q$ as justified above. The test prime and its replacement have zero normalized residues and thus zero local normalized cocycles in the split Kummer graph, since both primes split the module. For the comparison of their pairings choose cup primitives unramified outside the original old sites and the auxiliary sites other than $q$. To guarantee their existence in all signed cases, enlarge the original old set at the outset to make localization of scalar Kummer classes in $H^1(G_{k,\Sigma},\mu_3)$ injective. For example, with the upstairs scalar injection already imposed, add detecting primes for the finitely many possible inflations from $G$. A nonzero scalar Kummer class is detected at some prime, by restriction to the cyclotomic field and Chebotarev. Adding primes preserves injectivity. The Poitou–Tate argument of §5 then provides the required primitive. Thus there is no circularity in fixing the comparison data before replacing the test vertex.

Use (3.2) as a ratio comparison at the two primes of opposite residue, as in §5. For the first type of word, for any inflation $\beta$ and mobile class $x$ in the selected grade the shift is, up to a common sign,
$$
                     \ell(x)\sum_j B(g_j^{-1}\beta(g_j),v_j).
                     \tag{6.4}
$$
Indeed the inflated cocycle is zero on $\tau_j$ and on each commutator. Comparing $\gamma_j\tau_j$ with $[\gamma_j,\tau_j]\tau_j\gamma_j$ in the primitive formula yields the indicated summand, and there are no cross terms between different factors because $\beta$ vanishes on each of them. The analogous readings in the other grade are zero, since the other normalized mobile residues vanish at these designated sites. The value on two inflations is always zero for these words.

The expressions in (6.4) range over the entire dual of $Y_\pm$. To see this, run $g_j$ through $P$, and take all tuples in the kernel of the map $(v_g)\mapsto\sum_{g\in P}(g-1)v_g$. The orthogonal complement of this kernel is precisely the set $(g^{-1}w-w)_{g\in P}$ under the form $B$. Thus a cocycle gives the zero functional for every tuple exactly when its restriction to $P$ is a coboundary. Restriction to $P$ is injective on $H^1$ by transfer. This proves the assertion even for inflations invisible on all cyclic subgroups. Using independent mobile functionals gives arbitrary inflation-mobile entries.

The second kind of word gives the alternating product of the two prescribed inertia readings, as in §3. Since $B$ is nondegenerate, it therefore gives every alternating perturbation on the mobile space, independently in each grade. It has zero effect on every inflation-mobile entry. A first-kind word can also alter mobile-mobile entries, but these can now be reset by second-kind words. All the perturbations just described add, since each whole word has zero readings on all the normalized cocycles. Chebotarev realizes the final product in a single replacement. No actual prime or source has to be used twice with different prescribed values.

Finally, in each grade keep the inflation-inflation form fixed. In the plus grade its marked row vanishes by §6.1. Pair each inflation other than the marked basis vector with a separate mobile class, or every inflation in the minus grade. Set the resulting rectangular block to the identity on these pairs, the marked-mobile entries to zero and all mobile-mobile entries on these pairs to zero. The resulting paired block has shape
$$
                      \begin{pmatrix} *&1\\-1&0\end{pmatrix}
$$
and is nonsingular. Use the remaining even number of mobile dimensions for an independent nonsingular alternating form. This gives radical exactly the torsion Kummers and $\eta$ in the plus grade and exactly the torsion Kummers in the negative grade. If $\eta$ was already a torsion Kummer or zero, the result needed no construction. Otherwise the finite-group argument of [fano-independent.md](fano-independent.md) §3 proves that it is a global Kummer under finiteness. This concludes the conditional argument.

### What remains without the algebra hypothesis

The success of §6 depends on realizing (6.1) and on having enough growth. For example when the independent scalar group acts and the first digits add only scalars, the grade algebra is only two copies of $\mathbf F_3[n]/n^2$. Then a linear combination of readings cannot be treated as an arbitrary matrix on $M$. In particular all readings taking values in $U$ remain in $U$, and $B(U,U)=0$. Such a pair cannot be adjusted by the second word on the basis of their raw readings alone. This observation neither precludes other constructions nor establishes that this first-digit situation occurs for any given surface. It is a limitation of this proof.


