# Descent from the cyclic splitting field

Note on the independent scalar group, 21 December 2026. No first-digit hypothesis is used in §§1–4. The last obstruction in §4 is real at the level of modules.

## 1. Strong cleaning

Let $K/k$ be cyclic cubic with group $I=\langle z\rangle$ splitting all lines, and assume the cyclotomic sign $\chi$ remains nontrivial over $K$. As in [fano-scalar.md](fano-scalar.md), write $M=J[\lambda]$, $n=z-1$, $U=nM$, $H=\ker n=U\oplus\mathbf F_3 l$, and $\eta(z)=l$. The Galois module $M$ is constant over $K$, and $n^2=0$. Start with an initial scalar twist for which $\eta$ is locally Kummer. Then by changing the scalar at finitely many further good primes split in $K$ and inert in the sign, we can arrange
$$
                    S_+(K)=\operatorname{Sel}_\lambda(J/K)=0.
 \tag{1}
$$
Each prime of $k$ gives three simultaneous switches upstairs. At every one of them, away from three, the local positive condition changes from all unramified classes to zero. This follows from the torsion computation in [fano-independent.md](fano-independent.md) §3, with target $J^\chi$ and trivial line action. A nonzero class upstairs is an additive $M$-valued character, unramified off the current set. Its restriction to the kernel of the sign is nonzero. Thus some Frobenius in $G_K$ of negative sign detects it. Prescribe that Frobenius in a finite normal extension of $k$ containing all conjugate data. Together with a distinct prime with inverse element in the old ray quotient this permits changing the scalar with the required support and old cube classes. The positive group upstairs strictly decreases, and iteration proves (1). Ensure at least one such ramified place, adding an inverse pair if needed. The same argument works over any 3-group splitting field disjoint from the sign.

Consequences over $K$ are
$$
 J(K)[3^\infty]=M,\quad J^\chi(K)[3^\infty]=0,\qquad
                     \Sha(J/K)[\lambda]=0 .
$$
The torsion assertion follows from scalar inertia at one new place and the nontrivial sign. Write $N=J(K)\otimes\mathbf Z_3$, $D=J^\chi(K)\otimes\mathbf Z_3$. Kummer theory gives an exact sequence of $\mathbf Z_3[I]$-modules
$$
                 0\longrightarrow M\longrightarrow N
                        \xrightarrow{\lambda} D\longrightarrow0 ,
 \tag{2}
$$
with $D$ torsion-free. The opposite Selmer group $S_-(K)$ contains
$$
                     \bar N=N/3N\quad\text{with }M\hookrightarrow\bar N
$$
via the opposite Kummer map, since $\lambda' D=-3N$. Here $\lambda'$ denotes the isogeny on the opposite twist. In particular the $M$ in the opposite Selmer group consists of torsion Kummers and $M\cap3N=0$ in $N$.

## 2. What a first lift yields

Assume $\eta$ is in the radical of the primary plus Cassels–Tate form over $k$. Then there is $y\in S_-(K)$ with
$$
                        n y=\delta(l)
 \tag{3}
$$
up to the common sign of the Kummer convention. In fact take a lift of the Selmer class to the multiplication-by-three Selmer group of $J^\chi$ by the finite isogeny Cassels–Tate sequence
$$
          0\longrightarrow M\chi \longrightarrow J^\chi[3]
                         \xrightarrow{\lambda'} M\longrightarrow0.
$$
Alternatively, under finiteness, the radical condition puts the locally trivial image of $\eta$ in $\lambda'\Sha(J^\chi/k)$, and a preimage is killed by three. Lift that preimage to the three-Selmer group and correct its projection by an ordinary global three-Kummer. Adjust the cocycle representative to have projection exactly $\eta$. Its restriction $y$ to $K$ then takes values in $M\chi$. It is locally Kummer there, since its image in the Weil–Châtelet group is locally zero. For a lift $\gamma$ of $z$, the cocycle identity gives $(\gamma y-y)(g)=(g-1)X(\gamma)$ on $G_K$ for this global cocycle $X$. As $\lambda' X(\gamma)=l$, (3) follows.

Under (1), positive Selmer classes downstairs are inflated, by restriction. In the scalar case the initial Brauer comparison and the use of only line-split primes therefore give the radical hypothesis on $\eta$. The argument does not assert that $y$ in (3) belongs to $\bar N$.

## 3. Exact integral criterion and trace ambiguity

Let $T=1+z+z^2$. Then
$$
 \begin{aligned}
  M\cap n\bar N &=(M\cap nN)+(M\cap TN),\\
  (M\cap TN)+U&=(M\cap n^2\bar N)+U .
 \end{aligned}                                                     \tag{4}
$$
Use the injection of $M$ into $\bar N$ on the sides where this is needed. If $n x=m+3r$ in $N$ with $m\in M$, then $Tr\in M$ since $Tm=0$ and $3Tr=0$. The identity $3-T=-n(z+2)$ shows $m+Tr\in nN$. Conversely $T$ reduces to $n^2$ on $\bar N$, giving the reverse inclusion. For the second equality write $Tx=m+3r$. Then $nm=-3nr=0$ since $M\cap3N=0$, and $nr\in M$. Thus $Tr=3r+n^2r$ with $n^2r\in U$. Subtracting $Tr$ from $Tx$ proves the nontrivial inclusion.

The desired Kummer membership is **exactly**
$$
                              l\in nN .
$$
Indeed the cocycle splits in the group of rational points over $K$ precisely by this equation. Passing to the 3-adic completion loses no obstruction, since $H^1(I,J(K))$ is killed by three and the group is finitely generated. Because $H/U$ has dimension one, it is sufficient to prove
$$
            l\in n\bar N,\qquad l\notin n^2 S_-(K)+U.          \tag{5}
$$
The second condition is stronger than necessary. For the first condition of (5), a sufficient hypothesis is
$$
 \widehat H^0\big(I,\Sha(J^\chi/K)[\lambda']\big)=0 .
 \tag{6}
$$
In fact the image of $y$ in (3) in this quotient is invariant. Under (6) subtract $T y'$ from $y$ for a suitable $y'\in S_-(K)$ and obtain an element of $\bar N$ with the same difference.

## 4. A concrete warning

Writing $D$ as a sum of indecomposable lattices for $I$, the possible nonfree terms are the trivial lattice and the cyclotomic lattice. A trivial generator lifting to $x\in N$ contributes $nx\in M$, which is precisely a candidate for the required Kummer coboundary. A cyclotomic generator lifting to $x$ contributes $Tx\in M$. The latter can imitate the coboundary in $\bar N$ even though it is not one in $N$.

For example choose $D=\mathbf Z_3[\zeta_3]$ and $N$ generated over $\mathbf Z_3[I]$ by $M$ and $x$ with the relation $Tx=l$. This is a valid extension: the submodule generated by $Tx$ in a free rank-one group ring is a copy of the trivial lattice, so pushing out its inclusion by $1\mapsto l$ gives the displayed extension with $M$ still embedded. Here $D^I=0$, so $nN\cap M=nM$ and $l\notin nN$. Nevertheless $l=n^2\bar x$ in $\bar N$. This is a module example, not an assertion of geometric realization.


## 5. An exact test for the trace ambiguity

Write $Y=S_-(K)$, $A_\pm=S_\pm(k)$, $\mathcal R=\mathbf F_3[I]$, $D_2=\mathcal R/(n^2)$; the letter $D_2$ here is the two-dimensional modular representation and not the lattice $D$ in (2). Consider the Galois modules
$$
 0\longrightarrow M \xrightarrow{\ \iota\ } M\otimes\mathcal R
  \xrightarrow{\ p\ } M\otimes D_2\longrightarrow 0,
                \qquad \iota(m)=m\otimes n^2 .
 \tag{7}
$$
The middle term is the induction of $M$ over $K$, in the diagonal-action coordinates. Give it the local Kummer conditions upstairs by Shapiro, and give the quotient their images. Call this last Selmer group $C$. The dual map to $\iota$ is corestriction from $K$ to $k$, with the coefficient duality between $M$ and $M\chi$ given by $B$.

The same line-split inert switches as in §1 make $C$ an inflation space, simultaneously with (1). Its local condition at such a new prime becomes zero as the image of zero. The unramified condition is preserved at all remaining good primes: the map on unramified $H^1$ is surjective by right exactness of coinvariants. The earlier detection argument now uses $M\otimes D_2$ instead of $M$. A class zero over $K$ is an inflation by restriction. These operations also leave the positive inflations unchanged.

There is an isomorphism $H^1(I,M\otimes D_2)\simeq H$ by the connecting map to $H^2(I,M)$ for (7), since the induced middle term is free and $TM=0$. Explicitly $u\in H$ corresponds to a cocycle with value $u\otimes 1$ on $z$, as projecting to $D_2$ kills $n^2$. The augmentation map $\pi:M\otimes D_2\to M$ maps this class to $\eta$ times the coefficient of $l$ in $u$. On local conditions this augmentation after Shapiro is corestriction, which preserves Kummers. In particular $\pi C\subseteq \langle\eta\rangle$.

The relative pairing on (7) uses as its outer local conditions the preimage and projection of the induced Kummer condition. The left preimage need not be the usual positive local condition. Dually the projection to $M\chi$ is the **local norm** condition. Define $A_-^{N}$ using the local norms of the upstairs Kummer conditions. Then
$$
             \omega:\big(A_-^{N}/\operatorname{cor}Y\big)\times C
                                \longrightarrow \mathbf F_3
 \tag{8'}
$$
is perfect by (1) and the isogeny-form duality for finite modules (Morgan–Smith, [Cassels–Tate pairing for finite Galois modules](https://arxiv.org/abs/2103.08530)). The left error in (8) is exactly the local quotient $A_-/A_-^N$. In particular local non-norm membership already suffices to exclude a global norm.

There is a useful exact way to include this error. Suppose all old bad places, all above three and all archimedean places are split on the sign. This can be arranged before the switches as in [fano-independent.md](fano-independent.md). At such old places the positive and negative local conditions identify. At all other nonsplit places of the cubic field the twist has good reduction over an unramified extension, and the unramified restriction preimage and corestriction image are the standard local conditions. For the latter claim, corestriction is the natural surjection of coinvariants from $s^3$ to $s$, and restriction detects inertia. At line-split places the assertions are automatic. Write $d$ for the total local defect, summed over $v$, of the positive restriction preimage over the usual positive condition. By local duality this is also the sum of the dimensions of the usual negative conditions modulo the local norm conditions. Then Poitou–Tate applied to nested conditions gives
$$
        \dim(A_-/A_-^N)=d-\big(3-\dim A_+\big).
 \tag{9}
$$
Indeed the positive enlarged Selmer, with local preimage conditions, is exactly the full inflation $H^1(I,M)$, since $S_+(K)=0$. Write $1+r=\dim A_+$ and put
$$
            c=\dim C,\quad c'=c+d-2+r=\dim(A_-/\operatorname{cor}Y).
$$

## 6. The guaranteed trace directions

If a cocycle $\beta\in A_+$ has value $v$ on $z$ after inflation, then
$$
                    \delta_k(nv)\in \operatorname{cor}Y .        \tag{10}
$$
Here and below $\delta_k$ and $\delta$ are the opposite Kummers downstairs and upstairs. To see this choose a **global cocycle** $X$ in $J^\chi[3]$ with projection $\beta$, without imposing local Kummer conditions on $X$. The degree-two obstruction in $M\chi$ is locally zero since the local Kummer conditions lift. It is globally zero by duality: the everywhere locally trivial $H^1(k,M)$ vanishes because such a class is inflated from $I$ by Chebotarev, and restriction to a place of Frobenius $z$ detects every nonzero inflation. We take the projection literally equal to $\beta$. Now $y=X|_K$ takes values in $M\chi$ and $ny=\delta(v)$ as in §2. Thus $Ty=\delta(nv)$, giving $\operatorname{cor}y=\delta_k(nv)$ since restriction on $H^1(k,M\chi)$ is injective by the nontrivial sign over $K$.

At every place choose a local Kummer lift $X_w$ of $\beta$ and write $b_w=X-X_w$ in $M\chi$. The local defects of $y$ relative to the Kummer conditions upstairs are exactly the restrictions of $b_w$. This argument by itself does **not** put $\delta_k(nv)$ in the local norm conditions: corestricting $b_w$ does. Indeed corestriction of the restriction multiplies $b_w$ by three and is zero. Thus $\delta_k(nv)\in A_-^N$. Its pairing (8) with $u\in C$ is, up to a common sign, the sum of the defects $b_w$ paired with the corestrictions of local lifts of $u$ to the middle term of (7). This follows either by the projection formula on local cup products, or directly by using the global lift $y$ in the dual of (7), for which the differential is zero. The corestrictions of these local lifts are exactly $\pi u$. Consequently
$$
                 \omega(\delta_k(nv),u)
                    =\pm\mathcal C_+(\beta,\pi u)=0 .
$$
The last equality uses $\pi u\in\langle\eta\rangle$ and the zero marked row. This proves (10). In particular if $r=2$ then all of $\delta_k(U)$ are global norms.

## 7. A one-prime stable shift

Pick a good prime $v$ of $k$, inert on the sign and with line Frobenius $z$. It is inert of degree three in $K$, say with prime $w$. There is a scalar $A\in K^\times$ with valuation one modulo three at $w$ and one new prime $q'$ above a prime $q$ of $k$ split in $K$ and negative on the sign, a cube locally at the protected old places, and all other valuations zero modulo three. To see this, select $q'$ in the inverse elementary ray class of $w$ over $K$, prescribing also the negative sign. This is possible over $k$ by taking the normal closure of the elementary 3-ray field over $K$; its Galois group over $k$ is a 3-group, as the compositum of all conjugates over $K$ is still a 3-extension. Thus a pure negative sign is available, and an element acting trivially on $K$ and with the specified ray reading at the chosen lift exists. Take the parameter multiplier $a=N_{K/k}(A)$, using the fixed nonzero convention for the first digit. At $v$ it is a local cube because the valuation is three and the residue field has no third roots of unity. Thus it changes the support only at $q$.

After twisting, $Y$ is enlarged at the three primes above $q$ by a free $\mathcal R$-module $M\otimes\mathcal R$. Indeed the old positive group upstairs is zero, so every negative residue is attainable by the strict/relaxed Poitou–Tate comparison, and at the changed places the entire local negative condition is allowed. A free quotient splits. In particular the natural map on Tate groups from $Y$ to its enlargement is an isomorphism. A similar residue-lifting assertion holds at the single old place $w$ upstairs, where the negative local condition was zero. For $m\in H$ choose a relaxed class $Z_m$ there of residue $m$, satisfying all other old conditions upstairs. Then $nZ_m\in Y$, since $m$ is fixed, and
$$
                     T Z_m=n(n Z_m)\in Y^I .
$$
The element $\operatorname{cor} Z_m$ lies in $A_-^N$: its localization at $v$ is zero since it has zero restriction and $H^0(K_w,M\chi)=0$ at this negative place. The new torsion Kummer differs from the old one by $\delta'(m)-\delta(m)=a m$ (after normalization). Since $A m-Z_m$ belongs to the new opposite Selmer over $K$, this changes the stable class of $\delta(m)$ by $T Z_m$. Equivalently the change downstairs, modulo new norms, is $\operatorname{cor} Z_m$.

For $u\in C$ the change in its evaluation by (8) is
$$
                     \omega(\operatorname{cor} Z_m,u)
                            =\pm B(m,u).                         \tag{11}
$$
At all places other than $v$ the chosen global lift $Z_m$ is locally Kummer. At $v$ the local defect in the middle term of the dual of (7) has residue $m$ at the unique upstairs place. Shapiro sends this to the invariant residue vector $m\otimes(1+z+z^2)$, i.e. $m\otimes n^2$ on regular coordinates. It pairs with the local quotient cocycle taking the value $u\otimes1$ on Frobenius. The regular-coordinate dot pairing gives $B(m,u)$ up to sign. This proves (11) directly without identifying the relative pairing groups for different twists. To make this last point explicit, for a preexisting element of $A_-^N$ its functional is unchanged: one can use a global lift when available, or a cochain lift and the usual degree-three correction. In the comparison the cohomological sequence is unchanged and $u$ is zero at every new prime, so a change of local Kummer lift at such a place has zero contribution. The subspace $C$ itself is unchanged because it has already been cut to inflations. This shift vanishes for $m\in U$ and detects $l$ whenever $C$ contains a vector outside $U$.

## 8. Numerical consequences

Count $j$ new inert, line-split ramified primes following the initial choice with all old bad places sign-split. Use also any number of split-sign and split-line good sites as necessary. The Euler differences downstairs and upstairs give
$$
 \dim A_- = 1+r-3+5j,\qquad
                         \dim Y=15j-5.
$$
These equalities use the positive global invariant dimensions $3,5$ respectively, opposite invariant dimension zero, zero total old Euler contribution, and a drop of five at each new inert site. Write $e=\dim(Y^I/A_-)$ using the injective restriction, and let $Y$ have Jordan multiplicities $a,b,p$ in lengths one, two, three. Then
$$
 \begin{aligned}
 a+b+p &=5j-2+r+e,\\
 a+2b+3p&=15j-5,\\
 p&=5j-2+r-c',
 \end{aligned}\qquad
 \begin{aligned}
                a&=3r+2e-c'-1,\\
                b&=2c'-e-3r+1 .
 \end{aligned}
$$
The last input is $TY=\mathrm{res}\,\operatorname{cor}Y$, with $\dim TY=p$. In particular when $r=2$ and $d=0$ one has $c=c'=3$, by $b\ge0$ and $c\le3$. Formula (11) then makes $\delta(l)$ a non-norm if it was not one already. By (10) this proves the second half of (5). The class $\delta(l)$ is fixed and lies in $nY$ by §2, so its being a non-norm implies $b\ge1$. Consequently $e=0$, $a=2,b=1$ in this case. The same non-norm argument works without the zero-defect assumption whenever $r=2$ and $C$ contains a vector outside $U$, or when $\delta_k(l)$ is already not a local norm. For $r<2$ the effects of the remaining $U$ directions require attention. This calculation does not prove the first condition of (5).

