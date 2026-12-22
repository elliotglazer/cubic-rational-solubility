# Failure of the determinant-fifteen complement at a simple pole above three

Use C16 `d15.md` and `d15-complement.md` in their exceptional geometric case, including the identification of the elliptic axes and fixed fibres. Let $t=1/(3s)$, $s\in\mathbf Z_3^\times$, $D=3t(t+1)+2$, and take $\Phi$ from `d15local.md`. All assertions concern this **local** field, with $v(3)=1$.

**Proposition.** On no scalar twist over any prime-to-three extension of $\mathbf Q_3$ is the line mark $\eta$ Kummer on $T_{f'}=\ker f'{}^\dagger$. In particular the projected mark $\eta_0$ on $T_0$ of C16 `d15-complement.md` cannot be Kummer. This prevents that particular compression at the simple pole. The original cubic has local points. The prime-value route through a Hecke replacement is unaffected.

## 1. The elliptic projections

Set $F=\mathbf Q_3(i)$, $K=\mathbf Q_3(\lambda)$, $\lambda^2=-3$, $F_1=FK$, and choose a primitive cube root $\zeta\in K$. Work after adjoining $F_1$ whenever convenient, an extension of degree prime to three. Write $S,J,J^1$ for the Fano surface, Albanese and Albanese torsor on a scalar twist, and $a:S\to J^1$ for the Albanese map. The base line $\ell_0$ belongs to the 12-grid. Put
$$
      b(Q)=f'{}^\dagger(Q-a(\ell_0))\in E_Y,\qquad Q\in J^1 .
$$
This map descends over the field with signs killed, since the whole 12-grid has the same fixed value. Take the origin of $E_Y$ to be that value. In particular b commutes with the deck action. A Kummer realization of $\eta$ on $T_{f'}$ implies a rational Q with $b(Q)=0$: the image cocycle in the connected complement becomes a coboundary there, so one can correct $a(\ell_0)$ by a point of that complement. A realization of $\eta_0$ would have the same consequence by $1+f f^\dagger$ from C16 `d15-complement.md`, whose image on $T_0$ remains inside $T_{f'}$.

We recall the elliptic input explicitly. The repeated axes $f,g$ and the singleton $f'$ have elliptic targets $E_P,E_P,E_Y$, respectively, over a field containing $F_1$. Use
$$
          E_T:\quad v_0(v_0+T)=u_0^3,\qquad
                     T=T_P,\ T_Y
$$
for their models. The common repeated character and the singleton character differ by the cubic radical of D, hence $[T_Y]-[T_P]=\pm[D]$ in the cube-class group. Only equality up to sign is needed. This is the character calculation of C16 `d15-complement.md`, “The integral lattice”. Equivalently the three conjugates of the differential of $(f'-g)/\lambda$ are labelled by the cubic root of $r$, with $[r]=-[D]$. In either model scaling $v_0,u_0$ by $T,T^{2/3}$ identifies it with the unit model, so this character specifies the ratio up to orientation. Both parameters change by the same power $+1$ or $-1$ of the surface scalar modulo cubes, since the deck acts by the same primitive root on the two majority elliptics. At a rational scalar these parameters can be taken rational, allowing for quadratic twists killed over K. Indeed the axis lines descend, the action on the nonzero fixed points is killed over K, and a descended elliptic curve of invariant zero with rational nonzero fixed points has the displayed form by completing the square. Equivalently, twists of the unit model preserving the two distinguished fixed points are given by $H^1(\mu_3)$. In particular parameters at scalars defined over F can be taken in F.

For a line $P\in S(L)$, $L\supset F_1$, let
$$
                  A(P)\in H^1(L,\mathbf F_3)
$$
be the first $\lambda$-Kummer of $b(a(P))$. Orient by $\zeta$ so that its multiplicative representative is the cube class of $Y=v_0/(v_0+T_Y)$ from `grid-map.md`. Indeed the divisor of Y is three times the difference of the other two fixed points. The resulting Kummer map is the first isogeny descent up to sign, since those points generate the kernel of the dual isogeny. At a zero or pole of Y use the elliptic Kummer, giving a power of $[T_Y]$. This convention is compatible with field extension and scalar twists, whose identifications differ by deck transformations acting trivially on Y.

The first $\lambda$-Kummer space of $E_{T_P}$ over L contains both $A(P)$ and the fixed class $\theta$ from the row character. Here and below the two elliptic kernel identifications may change by a sign. To check this, let $B=a(P)-a(\ell_0)$ and choose $\lambda C=B$. Then $dB=-\eta$ and $dC$ has values in $J[\lambda^2]$. Projection by $f^\dagger$ of $dB$ gives $-\theta$, the Kummer of $\lambda f^\dagger B$. Both $g^\dagger B$ and $f'{}^\dagger B$ are rational, since their projections on $\eta$ vanish. Their Kummers are the corresponding projections of $dC$. On geometric targets identified by the axis frames their difference is $-\lambda y^\dagger dC=y^\dagger\eta=-\theta$, since $y=(f'-g)/\lambda$. All entries in this comparison are in the first kernels, where the cubic twists act trivially. This proves the assertion.

By local duality the first space over L is isotropic for the cubic Hilbert pairing: the dual isogeny differs by a unit. It contains $[T]$ by the fixed torsion point. In particular
$$
       A(P)\perp T_P,\quad A(P)\perp D,\quad
       \theta\perp T_P.                                      \tag{1}
$$
For cohomology over F we pair $H^1(F,\mathbf F_3)$ with $F^\times/F^{\times3}$ by local reciprocity. Checks of these pairings over $F_1$ are equivalent by its degree two over F.

The row class $\theta$ is the restriction of a ramified ordinary cubic character of $\mathbf Q_3$, with $\theta(D)\ne0$. For clarity, in C16 `d15-complement.md`, “A remaining wild question”, its multiplicative representative over K up to sign is
$\zeta^{-e}(1+\lambda^3)^{-s_1-e-1}$, where $s=e+3s_1,\ e=\pm1$. The second factor is unramified and the first is ramified. The symbol against $D\sim 3^{-1}(1+3(e s_1+e-1))$ is $\pm e$. Both properties persist over F.

## 2. The two scalar orientations

Start at the rational base point in `grid-map.md` §4. Its two lines $P_+,P_-$ are over F on conjugate scalars $c_+,c_-$. Write $T_+,T_-\in F^\times/F^{\times3}$ for their respective repeated parameters, and
$$
                    a_\pm=\tfrac12\operatorname{Cor}_{F_1/F} A(P_\pm).
$$
In fact $A(P_\pm)=\operatorname{Res}_{F_1/F}a_\pm$: conjugation over F exchanges the two grid labels $+,-$ (the square roots $\alpha,\beta$ in `grid-map.md` have respectively opposite and trivial sign), so sends Y to its inverse, precisely the correction from $\mu_3$ to constant coefficients. Both $a_\pm$ are ramified. Indeed the norm of each Y to K has nonzero $\lambda$-digit modulo cubes by `grid-map.md` §4. An unramified Kummer over $F_1$ is represented by a unit $1+O(\lambda^3)$, as follows by reducing
$$
               (1+\lambda x)^3=1+\lambda^3(x^3-x-\lambda x^2)
$$
and choosing an Artin–Schreier constant of nonzero trace.

We claim
$$
      v(T_\pm)=2\bmod 3,\qquad
      v(T_{Y,\pm})=0\bmod3 .                                 \tag{2}
$$
The ratio $T_+/T_-$ is a nonzero anti-invariant unit class by `d15wild.md` (1). If $v(T_\pm)=0\bmod3$, remove cubes and Teichmüller factors to write $T_\pm=1+3t_0\bmod9$. Its first digit is nonrational. In fact $t_0=\pm i$ in $\mathbf F_9$, since the rational ramified character $\theta$ kills $T_\pm$, so the norm to $\mathbf Q_3$ must have zero unit digit. For these two digits the first readings over F of $E_{T_\pm}$ contain the whole unit plane. Indeed the torsion gives $t_0$, and for $r\ne0,\pm1$ in $\mathbf F_9$ choosing the residue of $v_0$ to be $r^3$ gives the digit
$$
              \frac{-t_0+r(r+1)}{1-r^3}
$$
by the Teichmüller carry modulo nine (C16 `additive.md` §7). The formula determines a unit for which the product is a cube, since $1+9\mathcal O_F$ consists of cubes. For $r=i$ or $-i$ one obtains a digit outside the span of $t_0$. These readings restrict to first Kummers over $F_1$, contradicting isotropy with $\theta$.

If $v(T)=1\bmod3$ for either elliptic, its first readings over F contain all of $F^\times/F^{\times3}$. Normalize $v(T)=1$. For $v_0=TH$, $H=3h$ with h any unit of prescribed nonzero residue, choose the first unit digit of h so $T^2H(1+H)$ is a cube. Modulo cubes then $v_0=T^{-1}(1+H)^{-1}$, yielding all unit digits after use of the torsion. The torsion itself supplies the valuation. This would force $\theta=0$ for the repeated parameter or $a_\pm=0$ for the singleton, both impossible. Thus the repeated valuation is two, and since $v(D)=-1$, the singleton must have valuation zero. This proves (2).

The three classes $T_+,T_-,D$ are independent over $\mathbf F_3$. Indeed their first difference spans the anti-invariant line, and the average of $T_+,T_-$ is rational, has valuation two and is annihilated by $\theta$, whereas D is not annihilated. Consequently
$$
      \mathscr L_\pm=\langle T_\pm,D\rangle^\perp
                            \subset H^1(F,\mathbf F_3)
$$
are independent lines in a space of dimension three, and $a_\pm$ are generators by (1).

## 3. A fixed corestriction for every closed point

Suppose a scalar twist has an Albanese point over a prime-to-three extension. Enlarge this field by $F_1$ and then by a further prime-to-three extension carrying a Fano line. This is possible by the degree-twenty cycle in `fano:point`. Call the enlarged field M. By `d15wild.md` the scalar c in M is
$$
                      c_\epsilon(1+O_{>1})\pmod{M^{\times3}}
                                                              \tag{3}
$$
for one orientation $\epsilon\in\{+,-\}$, where the subscript uses $v(3)=1$. The orientation is unique even after any extension of ramification index prime to three over F. Indeed the ratio $c_+/c_-$ has nonzero unit digit at depth one. To absorb it into a cube modulo depth $>1$ would require a unit $1+\xi$ with $v(\xi)=1/3$. Here and below the valuations of the unnormalized representatives of $c_\pm$ agree.

**Claim.** For every finite extension L of M and every $P\in S(L)$, including closed points of degree divisible by three, one has
$$
       \operatorname{Cor}_{L/F} A(P)=[L:F]a_\epsilon .        \tag{4}
$$

First we give two elementary filtration checks.

* By (2) and (3), over M the singleton parameter $T_Y$ is a unit cube modulo $3\mathcal O_M$ after removing a cube. Over any L the first Kummer of every point of $E_Y(L)$ is represented by $1+\lambda\mathcal O_L$. Indeed for $v_0(v_0+T_Y)=u_0^3$ with $v(v_0)<0$, the valuation of $v_0$ is in $3v(L^\times)$, so a further common cube scaling makes $v_0$ a unit, and $T_Y$ still a cube modulo 3, possibly of positive valuation. Otherwise at least one of $v_0,v_0+T_Y$ is a unit. Modulo 3 the square of $w=v_0-T_Y$ is a cube, since $w^2=u_0^3-3v_0 T_Y+T_Y^2$. If $v(w)\ge 1/2$ then w is zero modulo $\lambda$. Otherwise writing $w^2=z^3+O_{\ge1}$ gives $(w/z)^3=w+O_{>1/2}$. Hence both factors are cubes modulo $\lambda$, and the unit factor gives the required class up to inversion. The special fixed points use the class of $T_Y$ itself.
* A class in $1+\lambda\mathcal O_L$ pairs trivially with $1+O_{>1}$ for the cubic Hilbert symbol. Indeed for $v(x)\ge1/2,\ v(y)>1$, the Steinberg relation gives in additive notation
$$
  \{1+x,1+y\}
    =\{1+x,R_0\}-\{-y,R_0\},\qquad
          R_0=\frac{(1+x)(1+y)}{1+x+y}.
$$
Use Steinberg on $-y/(1+x)$ and on $-y$, with $y=0$ trivial. Since $v(R_0-1)>3/2$, $R_0$ is a cube by the logarithm.

For later use, if a class in $H^1(F,\mathbf F_3)$ restricts to a unit in $1+\lambda^2\mathcal O_{F_1}$ modulo cubes over $F_1$, it is unramified. Indeed on passing to multiplicative coordinates it is anti-invariant under $F_1/F$. Applying the anti-invariant projector improves the representative to $1+\lambda^3\mathcal O_{F_1}$ since conjugation fixes the residue field and $\lambda^2$. The Artin–Schreier calculation of §2 proves unramifiedness, which descends through degree two. If it also pairs trivially with D, it is zero since $v(D)=-1$.

Now let $\alpha_P=\operatorname{Cor}_{L/F} A(P)$. Always $\alpha_P\perp D$ by (1). If the ramification index of L over F is divisible by three, then $N_{L/F_1}(1+\lambda z)$ lies in $1+\lambda^2\mathcal O_{F_1}$. In fact its first digit is the residue trace of z multiplied by the ramification index over $F_1$, which is still divisible by three. Restriction of $\alpha_P$ to $F_1$ is the sum of this norm class and its conjugate in constant coefficients. It therefore has a representative of depth at least two in $\lambda$. The preceding observation gives $\alpha_P=0$, proving (4) in this case.

Suppose instead the ramification index is prime to three, with residue degree arbitrary. By `d15wild.md` and its proof, the line P arises from one of the two distinct asymptotic directions at its intersection with the branch hyperplane. The other direction gives a line $P'$ over L on a scalar $c_{-\epsilon}(1+O_{>1})$ modulo cubes. In particular (1), (3), the two filtration checks, and the projection formula give
$$
              \alpha_P\in\mathscr L_\epsilon,\qquad
              \alpha_{P'}\in\mathscr L_{-\epsilon}.
$$
For the second line use (2) with the opposite orientation. By `grid-map.md` (7), the product $Y(P)Y(P')$ agrees modulo cubes and terms of depth $>1/2$ with $Y(P_+)Y(P_-)$ restricted to L. Norms of units of depth $>1/2$ to $F_1$ still have depth $>1/2$, hence at least one. It follows that
$$
    \alpha_P+\alpha_{P'}-[L:F](a_++a_-)
$$
restricts to $1+\lambda^2\mathcal O_{F_1}$ modulo cubes. This class pairs trivially with D, so is zero. The independence of $\mathscr L_+,\mathscr L_-$ gives (4).

## 4. The Albanese comparison

Assume $Q\in J^1(M)$ and $b(Q)=0$. The reduced theta divisor $\Theta$ given by the difference of two Fano surfaces is defined over M and invariant under the deck. Set
$$
 Z_Q=c_1\big((a-Q)^*\mathcal O(\Theta)\big)^2\in\mathrm{CH}_0(S),
 \qquad
 \Sigma(Q)=\sum_{P\in Z_Q} b(a(P))\in E_Y(M)
$$
using traces, multiplicities and any representing cycle. This expression factors through rational equivalence. The degree of $Z_Q$ is twenty by `fano:point`.

We claim $\Sigma(Q)$ is fixed under the deck. Over an algebraic closure the variation of $\Sigma$ in Q has linear part equal up to sign to $8f'{}^\dagger$. To see this, use Q as origin and vary it by $j\in J$. The change of the theta line bundle is the degree-zero line bundle $\mathcal P_j$ on J associated to j by the principal polarization, up to inversion. The Albanese image of the product of two such degree-zero factors on S vanishes: it is a morphism in the two parameters and biadditive, hence zero by rigidity. The mixed term is twice the homomorphism from $\operatorname{Pic}^0(J)$ to J obtained by intersecting with the one-cycle $a_*[S]\cdot\Theta$. Here translations in the embedding of S have no effect on the cohomological calculation. This cycle has class
$$
              \Theta^4/3!=4\,\Theta^4/4!
$$
by the Fano class formula. The resulting homomorphism is four times the inverse polarization up to sign. Indeed over $\mathbf C$ its pairing on integral one-forms is $\int_J\alpha\wedge\beta\wedge4\Theta^4/4!$, four times the symplectic pairing in a principal basis. This follows by normalizing the component curves of the one-cycle and composing restriction to their Picard varieties with pushforward of their Jacobians. The action on first cohomology determines a homomorphism of abelian varieties. These arguments may be checked over $\mathbf C$ after spreading all input over a finitely generated field of characteristic zero. The asserted linear part follows by projection to $E_Y$.

Now $b(\sigma Q)=\sigma b(Q)=0$, so $\Sigma(\sigma Q)=\Sigma(Q)$. By invariance of $\Theta$ and equivariance of a and b this is $\sigma\Sigma(Q)$. Consequently $\Sigma(Q)$ is a fixed torsion point, and its first Kummer is a power of $[T_Y]$. By (2)–(3) it admits a representative in $1+3\mathcal O_M$ modulo cubes, after removing a Teichmüller cube. Its corestriction to F is unramified by §3.

On the other hand (4), compatibility of Kummer with trace, and the degree give
$$
      \operatorname{Cor}_{M/F}\operatorname{Kum}(\Sigma(Q))
                      =20[M:F]a_\epsilon.
$$
This is ramified by §2 since $[M:F]$ is prime to three. The contradiction proves the proposition.
