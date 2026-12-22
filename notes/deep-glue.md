# Local control of both projected Selmer groups at large polarization depth

Draft. This is a conditional algebraic lemma. The geometry and construction of twist parameters are separate. Use image.md and prym-quotient.md, with $s=I^\vee$, $r=sj$, $J=jI$, and $N=rI=sJ$. All groups here are 3-primary or 3-adically completed. Put $e=v_3(N)$. Suppose the relevant Tate–Shafarevich groups are finite and
$$
          3^cG^P_{i,v}=3^cG^Q_{i,v}=0,\qquad
          3\Sha(A_i)=0,\qquad e\ge 2(c+2).
$$
Write $m=3^{c+2}$. Units in $N$ are harmless. We assume the local defects vanish away from finitely many old places $\Sigma$, which include all bad primes and primes over three for the initial twist. The residual $T_i,U_i,F_i,W_i$ and the inclusions and projections between them are fixed. Old maps over $k_v$ are identified by the local twisting isomorphisms. The twists may differ at additional good primes where $F_i$ and its dual are acyclic in cohomology. Everywhere else outside $\Sigma$ all conditions are unramified. At acyclic primes suppose the Kummer conditions for $g_i,f_i$ are unchanged and unramified. Require the following common data for each grade:
1. The finitely generated pro-3 group $\mathcal P_i=A_i(k)\otimes\mathbf Z_3$, with its two $\lambda$ arrows.
2. The maps to $A_i(k_v)/mA_i(k_v)$ at old places.
3. The global Kummer maps $\partial_\lambda:\mathcal P_{i+1}\to H^1(k,F_i)$.

The claim is that $J_{g_i}\subset \mathrm{Sel}_{g_i}$ and $J_{f_i}\subset \mathrm{Sel}_{f_i}$ stay fixed under these identifications. This statement concerns projections, without a choice of compatible global lifts at multiple twists. It does not assert constancy of their intrinsic pairing.


## 1. The ordinary glue tests

Fix a grade. Write $\mathcal N_v$ for the local $N$-Kummer in $H^1(k_v,A[N])$ and $\mathcal D_v$ for either glue Kummer, that for $a$ or for $b$. Its image in $H^1(k_v,A)$ is $G_v$ (respectively $G_v^P,G_v^Q$). Its intersection with $\mathcal N_v$ is the Kummer image of $L_v=rP(k_v)$ or $L_v=sQ(k_v)$ respectively by prym-quotient.md §3. Thus $3^c A(k_v)\subset L_v$ by duality. For $\beta_v\in H^1(k_v,A)[m]$ an arbitrary Kummer-sequence lift to $H^1(k_v,A[m])$, followed by inclusion into $A[N]$, determines an element
$$
       \sigma_v(\beta_v)\in H^1(k_v,A[N])/\partial_N L_v
$$
independent of lift. Changing it adds a Kummer of $(N/m)A(k_v)\subset L_v$.

The admissible data for a global $\mathcal D$-Selmer class are a tuple $\beta_v\in G_v$ at old places and zero elsewhere, with $M\in\mathcal P$, such that
$$
    \sum_v\langle\beta_v,P_v\rangle_v=0\quad(P\in\mathcal P),\qquad
    \sigma_v(\beta_v)+\partial_N M_v\in\mathcal D_v/\partial_N L_v
    \quad(v\in\Sigma).
$$
The first pairing is local Tate for $A$ via its principal polarization. Global duality gives a class $\beta\in H^1(k,A)$ with these localizations by finiteness of the dual Sha. Choose the 3-primary part. Then $3^{c+1}\beta=0$ since $3$ kills Sha. For any global lift $z_s\in H^1(k,A[m])$ the class $z=z_s+\partial_N M$ meets the glue conditions. Conversely every glue Selmer class arises this way by projecting it to $\beta$, lifting this to $z_s$, and applying Kummer exactness to the difference. This parametrization need not be injective. Its admissible data are constant across the twists in the lemma.


## 2. The polarization projection

The kernel of $ga$ is $T\oplus A[N]$. Given $x\in\mathrm{Sel}_g$, impose $(x_v,z_v)$ locally Kummer for $ga$. The allowable $z_v$ are a coset of the $a$-Kummer. Away from $\Sigma$ this is the ordinary $N$-Kummer. At old places all allowable images $\beta_v$ in $H^1(k_v,A)$ are killed by $3^{c+1}$ since $3z_v$ is an $a$-Kummer. The argument in §1 applies with these cosets: the resulting global $\beta$ is killed by $m$, and the local condition in the displayed test uses the coset in place of $\mathcal D_v$. This proves constancy for $J_g$.

## 3. Presentation of the branch extension

Write $U=Q_i[d]$, $F=A_i[\lambda]$, $A=A_i$ and $A'=A_{i+1}$. Write $\pi:U\to F$ for $s|_U$, which kills $JF$ because $3\mid N$. Use the same notation on $V=U/JF$, and $\mathrm d$ for a cochain differential. The kernel of $fb$ fits into
$$
 0\longrightarrow A[N]\longrightarrow E\longrightarrow V\longrightarrow 0,
 \qquad
 E=\{(z,u)\in A[N\lambda]\oplus U:Nz=-\pi u\}/\{(w,-Jw):w\in F\}.
$$
Indeed $(z,u)$ represents $Jz+u\in D'$ and $d(Jz+u)=I\lambda z$ belongs to $K_{i+1}[a]$. Conversely any such element is so represented by dividing the $A'$ coordinate by $\lambda$. In particular the map $E\to A'[N]$ given by $\lambda z$ sends the local $fb$-Kummer to the local $a_{i+1}$-Kummer by projection along $a_{i+1} f_i^0$.


For $y\in J_{f_i}$, applying $N/\lambda:A'\to A$ to the image of a global lift under $\lambda z$ gives $-\pi y$. It kills the small summand in §1 and sends $\partial_N M$ to $\partial_\lambda M$. Thus one must have
$$
                         -\pi y=\partial_\lambda M_0
                   \quad\text{for some } M_0\in\mathcal P_{i+1}.
$$
This uses the common data alone. For any $y\in\mathrm{Sel}_{f_i}$ passing it, choose common cocycles and a common cochain $u$ lifting $y$ to $U$. Write $\mathrm d u=J b_2$ with $b_2$ a 2-cocycle in $F$. For $M_0$ choose a division cocycle $z_0=\partial_{N\lambda}M_0$ with $Nz_0=-\pi y$ as cocycles. Adjust a division by torsion to do this. The cochain $(z_0,u)$ in $E$ has differential exactly $b_2\in F\subset A[N]$.

At each place choose a local $fb$-Kummer lift of $y$ with the given representative, and write it as $(z_0+w_v,u)$. A lift exists since the local condition is the image of points of $R_{i+1}$ for both isogenies. We have $w_v\in C^1(k_v,A[N])$ with $\mathrm d w_v=-b_2$. At good places outside the old and new primes choose unramified data throughout. At additional acyclic places choose $w_v$ with values in $F$, because $H^2(k_v,F)=0$ and $H^1(k_v,A[N])=0$.


**Pointed convention for the common data.** We strengthen items 2 and 3 above, a necessary precaution if $F(k_v)\ne0$. For corresponding points $M$ choose $\lambda$-divisions with identical global residual cocycle. Require the local divisions at old places to differ by elements of $m A(k_v)$ under the identifications. The differences are rational since the coboundaries agree. At finite precision one can equivalently work with representatives of the completions and their division torsors, as changing by sufficiently divisible global points has no effect.

This allows identical $w_v$ at old places in the two twists. Indeed the two $z_0$ differ by an $N$-Kummer of the difference of the local divisions, up to coboundary in $A[N]$. It belongs to the $b$-Kummer since $m A(k_v)\subseteq sQ(k_v)$. Thus leaving $w_v$ unchanged still gives a valid lift.

Here $3w_v$ is a cocycle. Its image in $H^1(k_v,A)$ is killed by $3^c$, since tripling the local lift gives $3w_v+3z_0$ in the $b$-Kummer (as $3u=0$), and $3z_0$ is an $N$-Kummer. Write $mw_v=\mathrm d h_v$ in $A(\bar k_v)$. Then $B_v=(N/m)h_v$ is rational as $N w_v=0$. Using an $m$-division of $h_v$ as $N$-division of $B_v$ gives the cochain decomposition
$$
                       w_v=w_{v,s}+\partial_N B_v,
             \qquad m w_{v,s}=0 .
$$


## 4. The composition pairing

Use the finite-module Cassels–Tate pairing for $0\to A[N]\to E\to V\to0$, with local conditions from $b,fb,f$. Its left radical is $J_f$ and the dual tests are the $a$-Selmer classes $z$ of §1. Use the inverse Weil pairing $e_N$ from the glue identification. Up to common signs the formula sums the local invariants of
$$
                  e_N(w_v\cup z)+p_v ,
       \qquad \mathrm d p=e_N(b_2\cup z).
$$
This is the relative cup formula of Morgan–Smith, https://arxiv.org/pdf/2103.08530. Since $F$ annihilates $A[m]$ inside $A[N]$, the global right side uses only $\partial_N M$, and even there only its projection to the Cartier dual of $F$. This is precisely $\partial_{\lambda^\vee}M$ by functoriality. Choose the same cocycle on that projection, and the same primitive $p$ with values in $\mu_3$ by 3-cohomological dimension. For the small summand choose representatives in $A[m]$.

At an old place the term against $z_s$ depends only on $\beta_v$. The two small cochains pair trivially as $m^2\mid N$ on the 3-part, and $e_N(\partial_N B_v\cup z_s)$ is the local Tate pairing against $\beta_v$.


The term against $\partial_N M$ also agrees. In the factorization $[N]=\lambda^\vee\circ\mu$ take $H$ the difference of the two chosen local $N$-divisions. Then $\mu H=mD$ for $D\in A'(k_v)$ by the pointed convention. Write $H=m H_1+H_2$ with $\mu H_1=D,\ \mu H_2=0$. The term against $\mathrm d H_2$ integrates to zero because $\mathrm d w_v$ lies in $F$, which annihilates $\ker\mu$. The term against $m\,\mathrm d H_1$ vanishes on $w_{v,s}$, and on $\partial_N B_v$ it is a product of ordinary Kummers, of invariant zero.

Outside the old places choose the very same $w_v$ in $F$ at any additional acyclic place by §3, and unramified in $F$ at all remaining good places by unramified 3-cohomological dimension one. The paired projection of $z$ on $F^\vee$ is fixed. Thus every invariant agrees, even at a place where the primitive ramifies. This proves equality for each admissible datum, hence equality of the radicals and of $J_{f_i}$. All the conditions used are local except the fixed residual classes and the common assignments of global Mordell–Weil data.


## 5. Exact precision improvement

It actually suffices to require the differences of the pointed divisions in $sQ(k_v)$, in each grade. Multiplying by $\lambda$ then gives differences of the points in $rP(k_v)$ since $r d=\lambda s$, with grade changes understood. All the admissible data of §1 and the tests of §2 agree with this smaller precision. The cosets in §2 have images modulo $G^P$ prescribed by $x$. For their Tate tests an element in $rP$ need not annihilate every coset representative. One must check this last issue separately; it is not the same as comparing ordinary glue tests with images in $G^P$.

For the $J_f$ calculation of §§3–4, the comparison does work directly. The change of $z_0$ is an $N$-Kummer of a point of $sQ$ up to coboundary. For the other pairing the change of $\partial_N M$ is the $\mu$-Kummer of the difference of the pointed divisions in $sQ$. Pair it with $\lambda w_v$ by functoriality of the inclusion $\ker\mu\to A[N]$. The latter is a cocycle with image in $G^P$ by the local $a$-Kummer projection and because $\lambda z_0$ is an ordinary Kummer. Its pairing with $sQ$ vanishes by local Tate duality.

For $J_g$ at any prime with $G^P=0$, the stronger precision condition on undivided points can still matter: if the coset has nonzero image in $H^1(A)[3]$, the local pairing can see it. An ordinary residual $j$-class has coset image containing zero since it is already locally Kummer after mapping into $P$. Thus it is necessary to distinguish the two types of local class.


**Resolution of this precaution.** Every allowable coset representative in §2 has image in $G^Q$. Indeed the image of $x_v+Iz_v$ is zero in $H^1(K)$ by the composite Kummer condition, hence also zero in $H^1(Q)$. The entire $T$ summand is killed by $j$, leaving $J\beta_v=0$. Thus the differences in $rP$ suffice by local duality, including for the nonordinary classes. This proves the improvement as stated. At any old prime with $G^P=0$ there is consequently no pointed precision condition at all once the global residual cocycles match.

