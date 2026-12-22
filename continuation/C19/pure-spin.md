# The distinguished elliptic test for the all-zero denominator construction

Consider the rank-four construction in [C26/rankeight.md](../C26/rankeight.md) §2, with the accompanying [C10/allzero.md](../C10/allzero.md) local and primary calculations. We take **the nonzero primary pairing on the marked $r,\gamma$**, and retain the imposed nonzero opposite primary pairing on $(Z-Y)d_i$. The inputs here include the actual line and module identifications, the global construction on one scalar, and arithmetic finiteness. This comparison does not require either elliptic or mixed rank three.

## 1. A single elliptic discrepancy vector detects the secondary step

Let $P_1:J\to E_1$ be the adjoint of the primitive distinguished inclusion $i_1$, with the corresponding signs and the usual units at three. Put $D=\langle d_1,d_2\rangle$, the opposite distinguished first system, and let $X_2$ be any marked original length-two Selmer lift of the fixed $\eta$. Then
$$
                  P_1X_2\in\operatorname{Sel}_2(E_1)
$$
has first reduction $\psi$, up to a normalization fixed throughout. In this note the subscript denotes **length in powers of $\lambda$**. The first reduction is Kummer by the distinguished primary minima. Subtract any global length-two Kummer continuation of that reduction and divide the remainder by the bottom inclusion. This gives a unique class
$$
                                  b_*\in D.                     \tag{1}
$$
Indeed the opposite distinguished system has no points. Any difference of representatives has zero image in the opposite Tate–Shafarevich group by the ordinary Kummer sequences. Changing the original lift by a bottom opposite first class leaves (1) unchanged, since that whole system is lower and $P_1$ kills $U$ on first coefficients.

The secondary test of the mark on the opposite original primary radical has values
$$
        \operatorname{CT}_{2,J}(\eta,i_1 d)
                   =\pm\operatorname{CT}^{\rm opp}_{1,E_1}(b_*,d),
               \qquad d\in D.                                    \tag{2}
$$
Here a common unit may be needed for the chosen coordinates. This is Cassels–Tate adjointness, applied to the Weil–Châtelet image of $X_2$ and $i_1d$. Every original opposite test is such an $i_1d$. The pairing on the right is perfect. Thus (1) vanishes precisely when $\eta$ admits a length-three lift. In the rank-four comparison this means $p=0$ in C26/rankeight.md. Four final dimensions would still remain.

The connection with the ternary test is also exact. On $N=P\times C'$ the bottom discrepancy $w$ of $fX_2$ lies in the four-dimensional opposite system on $C'$. Writing $w=Za+(Z-Y)b$ in the notation of C10/allzero.md, the pure projection from $C'$ is $(z,e,y)\mapsto\lambda^2z-y$, so $b_*=b$ up to a fixed unit. This projection composed with $f$ is the distinguished adjoint up to a unit, by the norm of the primitive axis. Also $w$ annihilates both $(Z-Y)d_i$, since these are killed by $g$. The block matrix in C10/allzero.md therefore determines $a$ from $b$, and $b$ from $a$. In particular a second independent cancellation problem is not hidden in $a$. This explanation of (1) also works in the conditional rank-eight variant.

## 2. What is left by adding the three pure third digits

On the ordered cyclotomic field let $b_i=\psi,\psi+\alpha,\psi-\alpha$ be the three first labels, and $m_i=m_i^0+t$ the three pure first digits. A global continuation of $X_2$ to a three-layer **cochain** has projections with second cochains $h_i$ and third cochains $k_i$. The $h_i$ satisfy $dh_i=-m_i\cup b_i$. By
$$
                   w_1+w_2+w_3=\lambda q_C
$$
the first sum of the labels vanishes, and the sum of the second cochains is fixed by the middle of the literal $\eta$, independently of the choice of scalar. Thus in adding the divided third differentials the explicit $t^2$ term cancels; the term $t\cup\sum h_i$ uses only the fixed middle. This cancellation reflects the kernel $q_C$ identity. At the level of individual pairings it cannot simply be used to replace the distinguished test by three ordinary tests. The equal-label pair test $(d_i,d_i)$ is **not** an ordinary opposite pair Kummer at $v_i$: the third axis there is good with unramified first condition and $d_i=\alpha$ is ramified. The remaining local correction would require a matched third reading on that good axis.

Here is a precise version of the persistence of the mixed term in the individual distinguished calculation. It adapts the identity of paper/middlespin.tex to the present signs. It also gives explicit compatible source cochains, so the existence of the primitives in this calculation is separate from any global Selmer assertion.

## 3. The mixed term for two independent changes

Write $r_0=\psi$ (not the additional selected column $r$), of sign $\chi\sigma$, and $d\in D$ of sign $\sigma$. Work first on the subgroup over $F=k(\mu_3,D_{\rm ord})$, where $D_{\rm ord}=\sqrt{12u^3-3}$ denotes the ordering discriminant and the signs split. All cochains are additive modulo three, juxtaposition is cup except for a pointwise product in parentheses, and the differential of a scalar one-cochain is $da(g,h)=a(g)+a(h)-a(gh)$.

For two scalar changes $s,t$ of sign $\chi$, choose $U,V$ with $dU=-s r_0,\ dV=-t r_0$. In the second coefficient of the elliptic lift take these as the respective changes. The part of the third cochain equation bilinear in the two changes is
$$
                   C=-s V-t U-(st)r_0.                         \tag{3}
$$
In fact the scalar twist in the first two action digits is $1+\lambda t+\lambda^2t^2/2$, with the orientation of $t$ chosen accordingly. The carry from the first label is fixed and the extra carry from changing the second label lies above length three. Choose
$$
                  dW=-d t,\qquad dQ=d V+W r_0 .
$$
The first $d$ in $dW,dQ$ denotes the differential, and $d$ on the right denotes the test. The exact identity is
$$
          d\cup C=d_{\rm cochain}\big(W U+(ds)V+(Ws)r_0-sQ\big).   \tag{4}
$$
Expanding gives $d_{\rm cochain}(WU)=-d t U+W s r_0$, $d_{\rm cochain}((ds)V)=-d s V-s d V+(ds)t r_0$, and $d_{\rm cochain}(Ws)=-W s-s W-(ds)t-d(st)$, proving (4). The signs of $U,V$ are $\sigma$, that of $W$ is $\chi\sigma$, and $Q$ has trivial sign.

If $s,t$ are supported at separate fully split primes $i,j$, with the old vanishings below and $r_0,d$ locally zero at both, (4) gives the single mixed invariant
$$
                         -\operatorname{inv}_i(s\cup Q).          \tag{5}
$$
Indeed $U,V,W$ are unramified at both primes and $Q$ at $j$, with all terms except the last zero there in invariants. At $j$ the last term is unramified as well. All old invariants vanish as checked in §5. Equivalently (5) is a fixed unit times $Q(\mathrm{Frob}_i)$. This computes the primitive for the mixed differential, before any extra changes of the second label forced by Selmer conditions. It does not assume that one can choose $U,V$ independently and still have a Selmer lift.

## 4. Source cochains with a nontrivial mixed character

Over $F$, $r_0,d$ are independent for any nonzero $d\in D$ by the line and selected inertias. Let $L/F$ be the elementary plane they cut out, indexed by their two readings. The group over $k$ is a semidirect product by the sign group, since its order is prime to three after quotienting the plane. The needed independent primes can be chosen split in any given fixed auxiliary field containing $L$.

For a fresh completely split prime $j$ take a prime of $L$ above it principal with generator $\beta$ congruent to one sufficiently deeply at every old place. These requirements are possible by imposing splitting in the normal closure of a fixed ray field. Multiply $\beta$ over a complement to the plane in the Galois group over $k$, obtaining $\beta_0$ fixed by this complement. Its divisor consists of one prime over each prime of $F$ above $j$, with multiplicity one. Its norm to $F$ lies in $k$. The Kummer one-cocycle of $\beta_0$ in the induced module over $F$ has entries $A_{uv}$, indexed by $u,v\in\mathbf F_3$, with the group acting by inverse subtraction of $(r_0,d)$. For example take the cocycle on chosen cube roots of the nine conjugates and divide the action on the roots by the permuted roots. A complement-compatible choice of roots can be made by averaging in the affine space over $\mathbf F_3$.

Put
$$
 t=\sum A_{uv},\qquad R=\sum u A_{uv},\qquad B=\sum v A_{uv},
          \qquad H=\sum uv A_{uv}.
$$
Then
$$
 d_{\rm cochain}R=-r_0t,\quad d_{\rm cochain}B=-dt,\quad
 d_{\rm cochain}H=-r_0 B-d R-(r_0d)t .
$$
Consequently
$$
                  V=(tr_0)-R,\qquad W=B,\qquad Q=H-(Br_0)
$$
have exactly the stated differentials. These three formulas follow directly from the cocycle law with the permuted entries. The character $t$ is the Kummer class of the norm. Under the complement the Kummer values acquire $\chi$, the two index coordinates acquire $\chi\sigma,\sigma$, respectively, giving precisely the signs listed after (4).

At every old place the Kummer cocycle in the induced module is a coboundary, because the conjugates are local cubes. The root choices need not make this coboundary literally zero simultaneously at every old place. We explain the needed local interpretation in §5. At a chosen place over $j$ only $A_{00}$ has nonzero inertia, after arranging the labelled frame there; this is possible since $\beta_0$ has a unique prime above a fixed place of $F$. Thus $V,W,Q$ are unramified on that chosen subgroup. The other copies can use the corresponding conjugate frames. A different frame adds only lower terms to $Q$, as is clear from the moment formulas.

Nontriviality of the mixed character modulo all lower readings follows without any frame condition. Let $x$ be inertia over $j$ with $t(x)=1$, and let $h,g$ be in the sign kernel with
$$
        r_0(h)=d(g)=0,\quad d(h)=r_0(g)=1.
$$
Then on $[h,x]$ one has $W=1,V=0$. Comparing $g[h,x]$ and $[h,x]g$ in the equation for $Q$ gives
$$
                           Q([g,[h,x]])=1 .
$$
The first characters and the two-letter cochains $U,V,W$ of the corresponding source vanish on this iterated commutator. It lies in the kernel of all fixed unramified data since it is a product of conjugates of fresh inertia. Thus $Q$ is genuinely ramified on the subgroup over the fixed data, independently of all those lower readings. This argument also applies to every nonzero linear combination of the two tests, by using the joint extension cut out by $r_0,d_1,d_2$ and the corresponding linear moments in the last two indices.

## 5. Local normalizations and scope

If a local induced cocycle in §4 is $g a-a$ for a single vector $a=(a_{uv})$, the first moments give $t=0,\ R=r_0\sum a_{uv},\ B=d\sum a_{uv}$. In particular $V=-m r_0$, $W=m d$ with the **same** scalar $m$. All terms of (4) involving $s,t$ vanish there. The possibly nonzero term $WU$ is a multiple of $d\cup r_0$ if both sources have this normalization. In the present application this cup has zero invariant at every old place: $d$ is zero off its prescribed active sites and the selected graphs, and at these sites $r_0$ is respectively the same ramified direction or zero. At the other choices of frame above $i,j$, one can compute on fixed representatives over the two chosen decomposition groups and then conjugate the cochains when computing local invariants. In particular no literal simultaneous vanishing of a global primitive at all old places is needed.

This establishes a ramification test and a conditional mixed-term formula on independently chosen split probes. It supplies no equidistribution on the correlated linear/norm outputs of C26/quadratic.md. Nor does it identify the supplementary second-cochain adjustments for arbitrary moving primes with zero. Those are distinct requirements for using it to make (1) vanish.
