# Coupled-sign inert switches on the bottom line

Research draft, 21 December 2026. This adapts the primitive argument in [fano-grid-neighbor.md](fano-grid-neighbor.md) §4 to a negative involution which does **not** fix the lines. It addresses one first-digit deficiency under a second-digit hypothesis. It does not give control of the full primary pairing.

## 1. Statement

Use [fano-neighbors.md](fano-neighbors.md). The joint group is $S\rtimes\langle s\rangle$, where $S=P$ or $H$, and $s$ has negative sign and acts on the middle three coordinates by negative transposition $(12)$, on $z$ and $h$ by $-1$. Write $E$ for the middle, $w=e_1-e_2$, $u=e_1+e_2+e_3$, $Z=\langle z\rangle$, $D=\langle z,u\rangle$. In $M$ the $+1$-eigenspace of $s$ is the line of $w$. The flag
$$
           Z\subset D\subset D^\perp=\langle z,u,w\rangle
                      \subset Z^\perp\subset M
$$
is preserved by the group. The coefficient $p(g)$ of $u$ in $\rho(g)w-w$ is a $\mu_3$-valued cocycle, up to a unit the permutation character on $S$. It is nonzero in cohomology and zero as a cocycle on elements acting by $s$. These facts follow from the matrices in fano-Weyl.

Let $T=\chi T_3(J)$, with Witt lifts of the flag. Assume the entire first-digit cocycle can be gauged to preserve $Z$, i.e. $[n]=0$ in fano-neighbors §2 for $Z$. Thus
$$
 g z=\chi(g)\big((1+\lambda a(g)+\lambda^2 b(g))z+
                         \lambda^2 W(g)\big)\pmod{\lambda^3}.   \tag{1}
$$
Here $a$ is a $\mu_3$-valued cocycle and $W$ is middle-valued. The top coefficient is zero since the norm of the lift is zero, so twice that coefficient vanishes by expanding the norm through degree two. A scalar twist adds the normalized twisting character to $a$, leaves $W$ unchanged and can change $b$. Use $F_g$ for the first-digit matrix. The further hypothesis is that for some absolute element $\varphi$ acting by $s$,
$$
                     W(\varphi)\notin\langle u,w\rangle.         \tag{2}
$$
It suffices that the projection of $W$ to this one-dimensional quotient be nonzero on the line and sign kernel, by multiplying a lift of $s$ by an element of this kernel. No restriction on $F_\varphi w$ is needed.

**Claim.** Let $C_+$ be the primary alternating pairing on the Selmer group of $\lambda:J_t\to J_t^\chi$, with coefficients $M$. After a twist at finitely many good inert places of line Frobenius $s$, preserving arbitrary old local cube classes, one has
$$
          \operatorname{rad} C_+\cap\operatorname{im} H^1(k,Z)
                        \subseteq\langle\delta_t(z)\rangle.      \tag{3}
$$
All initially Selmer inflations remain Selmer since $s$ has order two. We use the identification of the radical with the image of the multiplication-by-three Selmer on $J_t^\chi$, or assume finiteness of the two Tate–Shafarevich groups as in fano-grid-neighbor §4a.

## 2. Local shape of a radical lift

Fix an old finite set $\mathscr S$ containing the places over three and infinity, all bad or ramified places for the initial twist, the ramification of the initial fields including (1), and all old prescriptions. Enlarge it to kill the strict scalar $\mu_3$ group by detecting a finite list from the original strict kernel. A strict class is unramified at every newly added prime. Hence for every enlargement $\mathscr T$ the map
$$
      H^2(G_{k,\mathscr T},\mathbf F_3)
                    \to\prod_{v\in\mathscr T}H^2(k_v,\mathbf F_3)
$$
is injective by Poitou–Tate.

Choose $m\equiv2\bmod6$ fresh primes $q_i$, as many as needed, each with the same initial Frobenius $\varphi$ on fixed finite data including a sufficiently deep old ray class quotient modulo cubes. Choose prolongations. The twist has normalized inertia $-1$ at $q_1$ and $1$ at all others. Its total is zero modulo three.

Suppose a class on the left of (3) has a radical lift $n$ in $J_t^\chi[3]$. Normalize its projection as a cocycle to be $xz$, where $x$ has values in $\mu_3$. With the torsion convention of $T$, write
$$
             n(g)=x(g) z/\lambda^2 + Y(g)/\lambda.
$$
Here $Y$ has coefficients $M\chi$, and
$$
                        dY=-(a\cup x)z .                         \tag{4}
$$
This follows directly by multiplication. All cochains are unramified outside $\mathscr S$ and the fresh primes. Changing $x$ by $dC$ changes $Y$ by $a C z$ via the coboundary of $C z/\lambda^2$.

At $q_i$ let $I_i$ be normalized tame inertia and $F_i$ a Frobenius lift. Put $r_i=x(I_i)/a(I_i)$. Locally the three-Kummer lift for $r_i z/\lambda$ comes from $r_i d(z/\lambda^3)$ with coefficients $r_i a$ and $r_i(b z+W)$. Its projection and the prescribed projection differ by a cohomologically trivial class since their difference has zero inertia and the scalar sign is negative. The local lift is unique in cohomology: scalar inertia gives precisely the first layer on three-primary torsion, and the reverse isogeny annihilates all rational three-primary points of $J_t$. Thus projection on local three-Kummer images is injective.

Normalize $x$ locally to $r_i a$. The remaining difference of lifts is a coboundary of $d_i w/\lambda^2+y/\lambda$, since $M^{F_i=1}=\langle w\rangle$. Thus
$$
 \begin{split}
  Y(I_i)&= d_i a(I_i) w+r_i b(I_i)z,\\
  Y(F_i)&\equiv d_i F_\varphi w+r_i(W(\varphi)+b(F_i)z)
                                   \pmod{\langle w\rangle}.     \tag{5}
 \end{split}
$$
Scalar changes of $F_\varphi w$ lie on $w$, and the image of $\chi(F_i)\rho(F_i)-1$ is the same line. We used $W(I_i)=0$ by good reduction. Other normalizations of $x$ only affect the $z$ coordinate.

The projection of $Y$ to $(M/D^\perp)\chi$ is a cocycle unramified off $\mathscr S$. Include all such cocycle fields, a finite set, in the initial Frobenius prescription. Pairing with $u$ in (5), condition (2) gives constants $r,\gamma$ such that
$$
                           r_i=r+\gamma d_i .                    \tag{6}
$$
There is no dependence on unprescribed terms of the new twists since those contribute nothing in the quotient. Subtract $r$ times the global torsion Kummer and its lift. Then (6) holds with $r=0$ and with the same $d_i$.

## 3. Two sets of scalar primitives

For $j=2,\ldots,m$ choose $\kappa_j$ of normalized valuations $1,-1$ at $q_j,q_1$, elsewhere zero modulo three, locally zero at $\mathscr S$. This is possible by the ray class prescription. Take their sum for the twist, thus $a=a_0+\sum_j\kappa_j$. Use a consistent scalar normalization for the Kummer character and for choices of tame generators. For each $j$ fix a primitive
$$
                           dP_{j,p}=\kappa_j\cup p
$$
unramified off $\mathscr S,q_1,q_j$. It exists by the injectivity in §2: the cup is locally zero at old places and at the fresh primes since $p$ is zero there. For $i,j\ge2$ put
$$
                 R_{ij}(p)=P_{j,p}(F_i)-P_{j,p}(F_1) .          \tag{7}
$$
At the fresh places $P_{j,p}$ is locally a character with trivial coefficients and is therefore unramified. All Frobenii are fixed as actual elements in the finite quotients being used, with prolongations as above.

Let $\mathscr T=\mathscr S\cup\{q_1,q_2\}$ and $\mathcal X=H^1(G_{k,\mathscr T},\mu_3)$, with linear cocycle representatives, including the indicated $p$. For $j\ge4$ set $\kappa'_j=\kappa_j-\kappa_3$, of support $q_j,q_3$ modulo cubes and trivial also at $q_1,q_2$ in local cohomology since these are inert and its valuations there vanish. Take
$$
 dP'_{j,x}=\kappa'_j\cup x,\qquad
                 P'_{j,p}=P_{j,p}-P_{3,p}
$$
linearly on $x\in\mathcal X$. For a complement to $p$, use primitives unramified off $\mathscr T,q_j,q_3$, possible by the same injectivity. At $q_i$ for $i\ge3$ adjust $x$ locally to zero by $x\mapsto x+dC_i$, and take the corresponding $P'{}^i_{j,x}=P'_{j,x}-\kappa'_j\cup C_i$. This is a locally unramified character. For $i,j\ge4$ define
$$
 R'_{ij}(x)=P'{}^i_{j,x}(F_i)-P'{}^3_{j,x}(F_3).
$$
Both $R,R'$ are alternating. Indeed for any two characters $\kappa_i,\kappa_j$ of the relevant list and any common input $x$ use the closed cochain
$$
 \kappa_i\cup P_{j,x}+\kappa_j\cup P_{i,x}
                              -(\kappa_i\kappa_j)\cup x .
$$
The product in parentheses is pointwise in degree one. Changing $x$ to zero locally with the prescribed primitive change adds a coboundary. The same holds on setting each $\kappa$ locally to zero at the old places, by changing its primitive by the cup of the correcting zero-cochain with $x$. Elsewhere the terms are unramified. Thus reciprocity gives skewness by the local pairing of valuation with unramified character, with the same nonzero scalar factor at all places. This is precisely fano-grid-neighbor §4c. Also $R'(p)$ is the restriction of $R(p)$ to the columns $\mathbf e_j-\mathbf e_3$, $j\ge4$, in those coordinates. The $\mathbf e_i$ denote the standard basis indexed by primes other than $q_1$.

## 4. The two necessary equations

Write $\bar Y$ for $Y$ modulo $Z$, so $\bar Y$ is a cocycle by (4). The cochains
$$
       W_j=\kappa_j w + (p\kappa_j+P_{j,p})u
                             \quad\text{in }(M/Z)\chi
$$
are cocycles. In fact $d(\kappa_j w)=(p\cup\kappa_j)u$, and the differential of the pointwise product $p\kappa_j$ is $-p\cup\kappa_j-\kappa_j\cup p$. At each $q_i$ the value of $W_j(F_i)$ modulo $w$ is $P_{j,p}(F_i)u$, and its inertia coefficient at $i\ge2$ is $\delta_{ij}w$. Thus
$$
             \bar Y^0=\bar Y-\sum_{j\ge2}d_j W_j
$$
is unramified off $\mathscr S,q_1$. After choosing $q_1$, impose common Frobenius on the finite fields of all such cocycles at all subsequent primes. By (5),(6) modulo $z,w$, the coefficient of $u$ in $\bar Y(F_i)$ is then $\delta d_i$ for one fixed scalar $\delta$ (computed from $F_\varphi w+\gamma W(\varphi)$). In particular, writing $d=(d_i)_{i\ge2}$, with $\mathbf 1$ the all-ones column of that length, we must have
$$
               (R(p)-\delta I)d\in\langle\mathbf 1\rangle.      \tag{8}
$$

We shall make the space in (8) precisely $\langle\mathbf e_2\rangle$. Then $r_i=d_i=0$ for all $i\ge3$. The normalized $x$ is therefore in $\mathcal X$ up to the chosen representative. Normalize it to this representative by a global coboundary. Put
$$
       a_{\rm old}=a_0+\kappa_2,\qquad
       Y^0=Y+\sum_{j\ge4}P'_{j,x}\,z .
$$
We have $a=a_{\rm old}+\sum_{j\ge4}\kappa'_j$ since $3\mid(m-2)$. Thus $dY^0=-(a_{\rm old}\cup x)z$, and $Y^0$ is unramified off $\mathscr T$. Indeed at the fresh places $i\ge3$, normalize $x$ locally to zero. The adjusted $Y$ has zero inertia and its value on Frobenius belongs to $\langle w\rangle$ by (5). The adjusted primitives are unramified, and undoing the adjustment on $Y^0$ uses only the unramified $a_{\rm old}$.

Include the finite fields of every such pair $x,Y^0$ in the common Frobenius requirement at $q_i$, $i\ge3$. These are finite lists, since for fixed $x$ two choices of $Y^0$ differ by a cocycle unramified off $\mathscr T$. Every cochain used here factors through a finite quotient, as follows also by writing (4) in a unipotent block matrix. In (5) after local normalization, the term involving $a_{\rm old}$ and the correction $C_i$ is common across all $i\ge3$. Taking the $z$ coordinate and differencing against the row at $q_3$ gives
$$
                         R'(x)\mathbf 1'=0,                     \tag{9}
$$
where $\mathbf 1'$ is the column of ones of length $m-3$. The vector $w$ has zero $z$ coordinate, so no local ambiguity contributes to (9). We will make the map in (9) injective on $\mathcal X$.

## 5. Linear design

Put $B=\mathbf F_3^{m-1}$ with its ordinary dot product, indexed by $2,\ldots,m$. Let $H_0=\mathbf1^\perp$, $v=\mathbf e_2-\mathbf1$. Since $\mathbf1^2=1$, $H_0$ is nondegenerate, $v\in H_0$ is nonzero isotropic and $\dim H_0=m-2$ is even. We can choose a skew-adjoint $A$ on $H_0$ such that
$$
                  A-\delta I\text{ invertible},\qquad
                         Av\notin\langle v\rangle .
$$
If $\delta=0$, choose a symplectic form on $H_0$ pairing $v$ nontrivially with some $k\in v^\perp$ independent of $v$. Otherwise choose an isotropic dual vector $v'$ and a nonzero $k$ perpendicular to the hyperbolic pair. The map $y\mapsto (v',y)k-(k,y)v'$ is skew, nilpotent and sends $v$ to $k$. Define the alternating matrix $R=R(p)$ by its compression $A$ on $H_0$ and
$$
                        R\mathbf1=-(A-\delta I)v .
$$
Then (8) has kernel exactly the specified line, since $\mathbf e_2=\mathbf1+v$ and the compression of $R-\delta I$ is invertible. In particular $R_{i2}=-\delta$ for all $i\ge3$, **the same value**.

The subspace on the columns $\mathbf e_j-\mathbf e_3$, $j\ge4$, is $H_0\cap v^\perp$. The image of $\mathbf1'$ by this inclusion is $-v$. Thus $R'(p)\mathbf1'\ne0$ by the condition on $Av$. The row sums of an arbitrary alternating matrix fill the hyperplane of total sum zero, by using only edges incident to a single prescribed vertex. Hence, for $m$ large enough, we can prescribe the other $R'(x)$ making (9) injective, while keeping the required $R'(p)$. The dimension of $\mathcal X$ is fixed once $q_1,q_2$ are chosen.

## 6. Simultaneous prime choices

Choose $q_1,q_2$ in that order, imposing at $q_2$ the additional common $\bar Y^0$ fields over $\mathscr S,q_1$. Choose $\kappa_2,P_{2,p}$. Fix the additional fields for $x,Y^0$ over $\mathscr T$. Now fix $m$ and the matrices. We may prescribe all the common Frobenius data just described while setting $R_{32}(p)=-\delta$ at $q_3$. Here it is necessary to attend to overlap. The fields of $x,Y^0$ may themselves involve $P_{2,p}$. Do **not** preassign their particular Frobenius. Choose a lift of the earlier Frobenius, correct the value of $P_{2,p}$ by a commutator of inertia at $q_2$ with an element $\tau$ of positive sign with $p(\tau)\ne0$, then use this corrected lift for the common values on the enlarged fields. The commutator leaves all fields unramified at $q_2$ fixed, including every $\bar Y^0$. It changes $P_{2,p}$ by a nonzero unit times $p(\tau)$, as follows immediately from its differential and $\kappa_2(I_2)=1$. Choose $q_3$ by Chebotarev. For all later indices the resulting common prescription, including $P_{2,p}$, gives the required $R_{i2}(p)$.

Inductively, after $q_j$ choose all corresponding $\kappa_j$ and primitives, compatible with (7). To prescribe row $i\ge4$ on the earlier columns $j\ge3$ multiply the proposed Frobenius by commutators of $I_j$ with positive-sign elements $\tau$. They preserve the new common fields, since $j\ge3$. On all scalar characters and fixed action data they act trivially. For $j=3$ prescribe $R_{i3}(p)$ first. This may change multiple $R'_{ij}$ since $q_3$ is the anchor of the primed system. Then for $4\le j<i$, the commutator at $q_j$ varies only the $j$th earlier column, by a common nonzero unit times $x(\tau)$ on $R'_{ij}(x)$, and the same variation on $p$ for $R_{ij}(p)$. It fixes all earlier fields unramified there. In this calculation the local normalization at $q_i$ stays fixed, and the formula follows directly from $dP'_{j,x}=\kappa'_j\cup x$. The evaluations on $\ker\chi$ fill $\mathcal X^*$: restriction is injective by index two, and on this subgroup all the characters are additive. Compatibility on $p$ holds because the primed restriction was prescribed from $R(p)$. One may use a product of commutators, since all the relevant first-order readings vanish on each commutator. Chebotarev supplies the prime. Skewness ensures the opposite entries throughout, and diagonals are zero. This proves simultaneous realizability.

Equations (8) and (9) now force $x=0$ after subtracting the one torsion Kummer, proving (3). Neither the sign with a two-dimensional fixed middle nor the failure of (2) is addressed by this calculation.
