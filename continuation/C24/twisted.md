# Direct twisted Weil cup in the all-negative branch

Assume the C16 and C09 lattice and sign conventions with $s=0$ and the local prescription $A_1=0$ of C16/additive.md §10.1. This gives a direct comparison between the second elliptic two-layer class tested against $d$, and the corresponding first elliptic comparison against $-\theta$. The argument uses no global reference scalar. It is conditional on the displayed two-letter global representatives and local continuations, as in C16. A separate issue is the compatibility of the two required vanishing conditions **before** an ordered norm.

## 1. A closed scalar cochain

Work on the positive group and sum local invariants upstairs divided by two. Use integer lifts in reductions of scalar digits in $\mathcal O/\lambda^3$, where $\lambda^2=-3$. A pair of juxtaposed scalar cochains in a single slot denotes pointwise multiplication. Write the first two-layer class as $X_2=\eta+\lambda\xi$, and put
$$
            u=\xi_{b^*},\qquad x=\xi_y,\qquad j=\xi_z,
            \qquad a=d\theta-x .
$$
Let $m$ be the coefficient of $\lambda^2$ in the $e$ entry of $gb^*$ on $C$ at the reference scalar $d$, as in C22/ordered-extra.md §4. In particular
$$
                     \partial m=\theta\cup d-d\cup\theta .
$$
The required global two letters are
$$
              D_2=(d,u)\text{ on }E_1,\qquad
              Y_2=(-\theta,a)\text{ on }E_2 .
$$
Here $D_2$ is the actual $B^\dagger$ projection and $Y_2$ is the shortened second elliptic projection of the C16 prescribed local continuations. Its global cocycle condition follows from the formulas below, and it is Selmer by the hypothesis $A_1=0$. Orient the two residual bases as in C22. At the actual scalar $\tau$ the action through the first digit on the subspace with zero $h$ component is
$$
\begin{aligned}
 g b^*&=b^*-\theta_g z+
    \lambda\big(\tau_g b^*+L_gb+\theta_g y+
               (m_g-(\tau_g-d_g)\theta_g)z\big),\\
 g y&=y-d_gz+\lambda(\tau_g y-\theta_g b-\tau_g d_g z),\\
 g z&=z+\lambda\tau_gz,\qquad gb=b+\lambda\tau_gb .
\end{aligned}
$$
This follows by multiplying the reference matrices of C22/ordered-extra.md (7) by the scalar with first digit $\tau-d$. Since the upper representative is $d(b+b^*)+\theta y-d\theta z$, the cocycle identities are
$$
\begin{aligned}
 \partial u&=-\tau\cup d,&
 \partial x&=-\tau\cup\theta-\theta\cup d,&
 \partial a&=(\tau-d)\cup\theta,\\
 \partial j&=\theta\cup u+d\cup x-
          (m-(\tau-d)\theta)\cup d+(\tau d)\cup\theta+\tau\cup(d\theta).
\end{aligned}                                                         \tag{1}
$$
Put
$$
                    q=m-d\theta,\qquad w=j-d(q-x).
$$
Thus $\partial q=-\theta\cup d,\ \partial(q-x)=\tau\cup\theta$.

Take absolute three-layer cocycle continuations $D_3=(d,u,r)$, $Y_3=(-\theta,a,R)$. These need not be Selmer. They exist whenever the scalar degree-two injections of the previous notes are imposed, since the given two-layer classes are locally Kummer. They may also be taken on the unrestricted absolute groups by the same scalar local-global principle. The two action scalars through this precision are
$$
  \sigma_T=1+\lambda\tau+\lambda^2(\mu+\tau^2/2),\quad
  \sigma_{T/D}=1+\lambda(\tau-d)+\lambda^2(\mu+(\tau-d)^2/2).
$$
The product $\nu=\sigma_{T/D}\overline{\sigma_T}$ is
$$
                    1-\lambda d+\lambda^2(2\mu+d^2/2).
$$
Thus
$$
                 C=Y_3\cup\overline{D_3}
$$
is a closed two-cochain with target action $\nu$. The cup transports the second argument, so
$$
           C_0=-\theta\cup d,\qquad
           C_1=a\cup d+\theta\cup u+(\tau\theta)\cup d .
$$
Using (1) we get
$$
\begin{aligned}
 C_1+d\cup q-\partial j
   &=(q-x)\cup d+d\cup(q-x)-(\tau d)\cup\theta-\tau\cup(d\theta)\\
   &=-\partial\big(d(q-x)\big).
\end{aligned}
$$
The last equality is the pointwise product rule using $\partial(q-x)=\tau\cup\theta$. Consequently
$$
          \mathcal I=\frac{C-\partial_\nu(\widehat q+\lambda\widehat w)}
                            {\lambda^2}\pmod\lambda                 \tag{2}
$$
is defined and closed with scalar coefficients. Here hats mean arbitrary integer representatives. Indeed the constant term and first digit of the numerator vanish, and the action on its last layer is trivial on the positive group. Changing an integer representative of $q$ changes (2) by a scalar coboundary; changing the integer lift of $w$ makes no difference. The use of the full twisted coboundary, rather than only the two terms involving $d,\mu$, includes the carry of $q$. Its sign on the negative involution is the $\mu_3$ sign, since the $D$ upper and $q$ are odd while the $Y$ upper and $w$ are additive.

## 2. The local sum

At each place replace the third letters by actual Kummer continuations $D_{3,v},Y_{3,v}$ of the same two-letter representatives. Compute $\mathcal I_v$ by (2) with these local continuations and the same $q,w$. The difference from the absolute global cochain is exactly
$$
          (R_v-R)\cup d-\theta\cup(r_v-r).
$$
Indeed the third digit survives with no first-digit action correction, and conjugation fixes $\lambda^2$. The two local discrepancies have the expected scalar signs. Summing and applying reciprocity to (2) gives
$$
 \sum_v\inv_v\mathcal I_v=
 \sum_v\inv_v\big((R_v-R)\cup d\big)-
 \sum_v\inv_v\big(\theta\cup(r_v-r)\big).                          \tag{3}
$$
In particular when $D_3$ is a genuine global continuation, the second sum is zero by Kummer orthogonality. The first sum is the negative of the secondary comparison for $Y_2,d$ with the global-minus-local convention. The exact overall sign is immaterial for vanishing. These formulas are independent of the choices of local last digits, by the same local orthogonality for $d\in K_2,\ \theta\in D_1$.

At every $d=0$ place the local invariant of $\mathcal I_v$ is zero, regardless of $\theta,\tau$. In fact $q$ is a local ordinary mod-three cocycle and the target $\nu=1+2\lambda^2\mu$ is cyclotomic. Lift $q$ by the Kummer surjection to a local $\mu_9$ cocycle, using the identification of integer constants modulo nine with the even coefficients. This is a permissible replacement of $\widehat q$, and gives zero twisted coboundary. The term $\partial_\nu(\lambda\widehat w)$ has no even coefficient through this precision. The local $D_{3,v}$ shortens to a two-layer Kummer on the same elliptic as $Y_{2,v}$. The even coefficient of $C$ divided by $\lambda^2$ is, up to sign, the first digit of their two-layer Hermitian cup. Indeed $D_{3,v}=\lambda D_{2,v}^{\rm short}$, and conjugation changes the sign of $\lambda$. The first digit is the Weil cup, of zero invariant by local Kummer orthogonality. This proves the assertion, including for ramified supplementary primes.

At unramified good places with unramified data use unramified representatives to give zero. At a sign-split negative ramification of $d$ the freedom to change the old $j$ by an unramified additive character $z_0$ changes (2) by the invariant of
$$
                                d\cup z_0.                         \tag{4}
$$
This change is surjective as $z_0$ varies. Indeed $q,x,u,a$ and the third letters in (2) can be kept unchanged. In the twisted coboundary the only new even entry is $-d\cup z_0$. The required local change of $X_2$ by $\lambda z z_0$ is a Kummer change through the pure unramified $e$ direction on the surface. In the neighbor notation multiplication on the $e$ axis has $\lambda e\equiv z$ on $J$; more precisely the actual $\lambda F$ map has first image $z$ on that axis. Its $f$ composition is divisible by $\lambda^2$. Thus the change preserves the fixed projected $A_1=0$, as well as $D_2$ and $a$. Keeping the corresponding scalar local continuations is permitted because (2) only requires local scalar Kummer lifts of those two classes separately.

## 3. Stability of the tested sum

At an old place compare in the positive group after the scalar has been matched there. Under a common scalar frame of first digit $-c_v$, the entries of $X_2$ transform as
$$
              u\longmapsto u-c_vd,\quad
              x\longmapsto x-c_v\theta,\quad
              j\longmapsto j+c_v d\theta .
$$
The last two terms cancel in the change of $w$, and $q$ is unchanged. The scalar $D_2,Y_2$ transform by this same norm-one frame. Choose the corresponding local third continuations; their cup is unchanged. A residual lower coboundary supported on $b,b^*,y,z$ contributes only a linear combination of $d,\theta$ to the lower $j$ on the positive group. Its contribution to (4) is zero by $[d\cup\theta]=0$. The restricted interpolation and subsequent three-prime changes have these old frames and coboundaries, and the same is required of the ordered norm. At the additional graph sites, or at sites with independent old $\theta y$ adjustments allowed only when $d=0$, the zero-invariant calculation of §2 applies.

Thus (4) allows selection of the **difference** in (3) prior to the initial affine interpolation, preserved through these changes of scalar. In particular it suffices on the final twist if the ordered norm has also ensured a genuine $D_3$. This argument alone does not establish the pre-norm vanishing of the second sum in (3) if that is required for the extra norm test. To deduce both vanishing conditions using this calculation and another local variation one must check their independence.

## 4. The wild evaluation of C16/equal.md (7) at valuation one

This is an independent check of the local constant in the comparison for the extra ordered test. Use C16/equal.md §§3–4, with the negative reference and its *own* $m$; at the place in question $d=0$, so its $m$ equals the $m$ in §1. Put $u=-\mu,\ x=a_0+m,\ r_0=a_0-m$ for the reference entries, where $(-\theta,a_0)$ is the true reference point on $E_2$. Here both reference elliptic scalars are zero. Primes on $u',x',j'$ indicate the local replacements on the new scalar $\psi$. Write $r'_v$ for a true third continuation at this place and $r=-h_0'$ for the third letter of the torsion reference $D_3$, where $h_0'$ is the third scalar action digit at $\tau=0$. This $h_0'$ is unrelated to the coefficient of the original cubic. In this section $\equiv$ denotes equality modulo scalar coboundaries of the expressions under consideration.

Let $\mathcal D_v$ be the local value of (7) of C16/equal.md with the global third letter replaced by $r'_v$. We find
$$
                         \mathcal D_v\equiv
                     \mu\cup r_0-\theta\cup L .                    \tag{5}
$$
On the rational $T=9$ place the additive first surface image is the diagonal of slope $k$. On the restricted cubic place it remains a diagonal of the same slope. Thus $u'=k\theta$ by the shortened surface projection $u't+\theta e$. This relation, not a choice of sign of the local identification of $\theta$ and $\mu$, suffices for the calculation. The term $\theta\cup\psi$ also vanishes in cohomology by elliptic duality.

First expand C16/equal.md (7). The scalar deformation is $v=u'+\mu,\ P=-v$. Its tensor lower coordinates are $\psi\theta-x'+x,\ j'-j$. The paired dual coordinate is $(u',\psi)$, the reference auxiliary coordinate $B_*=(\mu,0)$, and the dual tensor coordinates relevant to this calculation are $j+Z_1,Z_2-r_0$. Substituting and using
$$
          \partial(j\psi)=-j\cup\psi-\psi\cup j
                          -(\psi\theta)\cup\mu-\theta\cup(\mu\psi)
$$
because $\partial j=-\theta\cup\mu$, one gets
$$
\begin{split}
 \mathcal D_v\equiv{}&-\mu\cup r_0-m\cup u'
       +(\psi\theta)\cup u'-x'\cup u'+j'\cup\psi\\
        &-\theta\cup(u'\psi)+2\theta\cup(r'_v-r).
\end{split}
$$
For instance $-r_0\cup P+P\cup r_0+\mu\cup r_0\equiv
-r_0\cup u'-\mu\cup r_0$, canceling the $r_0\cup u'$ in the tensor pairing. The two-layer Weil cup of $(-\theta,-x')$ and $(u',r'_v)$ gives
$$
             (\psi\theta)\cup u'-x'\cup u'\equiv-\theta\cup r'_v .
$$
Consequently
$$
   \mathcal D_v\equiv-\mu\cup r_0-m\cup u'
             +j'\cup\psi-\theta\cup(u'\psi)+\theta\cup(r'_v+r).
                                                                    \tag{6}
$$

Here is a direct evaluation of the $j'$ term. The first elliptic and second elliptic agree locally, so subtract the true $e_2-e_1$ Kummer on $\theta$ from the new $X_{3,v}$ and shorten to a true $W_2$ on the opposite sign. Choose a third continuation $W_3$ and put $U=fW_3$. The identity
$$
                 e_2-e_1=y-\lambda h-\lambda^2e_2
                          \equiv y-\lambda h-\lambda z
                                      \pmod{\lambda^2\Lambda_J}
$$
gives upper coordinates $W_h=\theta,\ W_{b^*}=u',\ W_z=j'+\theta$. Hence
$$
 U_0=\theta Q+u'R,\qquad
 U_{e_1}+U_{e_2}+U_e=\lambda^2 j'\pmod{\lambda^3},\qquad
                  U_t=u'+\lambda r'_v\bmod\lambda^2 .              \tag{7}
$$
The middle identity follows because the three-coordinate sum is $3W_h+\lambda^2W_z$. For the last identity use $B^\dagger=-\pi_{\beta_1} f$, vanishing on the true difference axis, and $U_t+U_{\beta_1}$ divisible by $\lambda^2$. The true $r'_v$ can always be taken from the same continuation $X_{3,v}$, since its other choices change $\theta\cup r'_v$ by zero.

Let $H_t,H_e$ denote the third diagonal action digits on $F$ at reference scalar zero, and $h_\psi$ the third scalar action digit on the elliptic at the new parameter. The off-diagonal third digits on $F$ at the reference parameter are $m,-m$ in the $t$-to-$e$, $e$-to-$t$ order by unitarity and the metric $(-1,1)$. At the new parameter they are $m-\psi\theta,-m-\psi\theta$ by twisting the common second off-diagonal digit $-\theta$. The difference of the new $e$ third diagonal from $h_\psi$ is $\nu=H_e-h_0'$, unchanged by scalar twisting. Thus the three-layer torsion Kummer $V$ of $Q$ on $Y$ has expansion
$$
 V=\big(\psi+\lambda(\mu+\psi^2/2)+\lambda^2 h_\psi\big)Q
      +\big(-\lambda\theta+\lambda^2(-m-\psi\theta)\big)t
      +\lambda^2\nu e .
$$
All digits here are in fixed common scalar lifts, so any carries of the common digits cancel in the differences.

The even part of the local three-layer Hermitian cup of $U,V$ vanishes by the Weil pairing. Its reduction vanishes termwise since $Q,R$ span an isotropic subspace, so take the coefficient after dividing the even part by $\lambda^2$. Pairing the three components of $V$ against (7), with transport of the conjugated second argument, gives
$$
\begin{split}
 0\equiv{}&j'\cup\psi+(u'\theta)\cup\psi+u'\cup(m+\psi\theta)\\
           &+(u'\psi)\cup\theta-r'_v\cup\theta+\theta\cup\nu .
\end{split}                                                        \tag{8}
$$
In particular the term $(u'\theta)\cup\psi$ comes from transporting $Q$ into the $t$ coordinate, and the $(u'\psi)\cup\theta$ term comes from the first scalar action on $t$. Since $\partial r'_v=-\psi\cup u'$, we have
$$
       -r'_v\cup\theta\equiv\theta\cup r'_v+
                        (\theta\psi)\cup u'+\psi\cup(\theta u').
$$
Using $u'=k\theta$, the remaining pointwise products in (8) combine to
$$
        -\theta\cup(u'\psi)-k\partial(\theta^2\psi).
$$
Thus (6) becomes
$$
               \mathcal D_v\equiv-\mu\cup r_0+\theta\cup(r-\nu)
                                  =-\mu\cup r_0-\theta\cup H_e .    \tag{9}
$$

Finally the two shortened reference surface torsions
$$
    (\mu t-\theta e,H_t t+m e),\qquad
    (-\theta t+\mu e,-m t+H_e e)
$$
have zero two-layer Weil cup. Their lower entries are cocycles at this scalar. Hence
$$
                 \theta\cup(H_e-H_t)+\mu\cup m\equiv0 .
$$
On the elliptic the two-layer Weil cup of $(-\theta,a_0)$ and $(\mu,h_0')$ gives $\theta\cup h_0'\equiv\mu\cup a_0$. The exact action identity on the first neighbor gives $H_t=h_0'+L$ since $v+3u_B=R_B$ and $u_B$ has first digit $L$. Therefore
$$
             \theta\cup H_e\equiv\mu\cup(a_0-m)+\theta\cup L
                                  =\mu\cup r_0+\theta\cup L .
$$
Substitution into (9) proves (5). This last substitution is also compatible with the self-cup version at valuation one, where $\theta=\pm\mu$ forces $[\mu\cup a_0]=0$.
