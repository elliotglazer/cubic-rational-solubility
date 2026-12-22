# C10. A conductor-square obstruction to the elliptic input

This is a number-field obstruction, independent of the generic calculations. Use the notation of cubicfield.md. Let $a=A/B$ be in lowest terms with $3\mid A$, $N=B^3-3A^3=p$ a prime congruent to one modulo nine, $q=B^3/p$. Assume $D^2=1-4/q<0$, with the two independent quadratic characters of $D,\zeta$, and retain
$$
 k=\mathbf Q(D),\quad P=(1-D)/(1+D),\quad \alpha=[q],\quad\psi=[P],\quad
 L=\mathbf Q(\xi),\quad \xi^3-3\xi=q-2 .
$$
The orderings at $p$ have $\psi=\pm\alpha$, with both signs and nonzero valuations, giving the required independence. At three, $D^2=-3(1-4a^3)$, $k_3=\mathbf Q_3(\zeta)$, $\alpha=0$, and $\psi=[\zeta]$ up to sign. Put $\pi=1+\xi$. The completion $L_3$ is a totally ramified cubic over $\mathbf Q_3$, with uniformizer $\pi$ by
$$
                       \pi^3-3\pi^2+4-q=0 .
$$

**Proposition.** Suppose there is a cyclic cubic extension of $L$ of conductor exactly $(\pi)^2$ at three, unramified at every other finite prime. Then
$$
          \alpha\notin\kappa_1(E_*(L)),\qquad
          \alpha\notin\kappa_P(E_P(k)).
$$
Here the notation for the conductor means the square of the prime ideal over three, independently of the other valuations of the displayed local uniformizer. In fact the first class over $L$ does not lift to the length-three isogeny Selmer group. The second exclusion follows from cubicfield.md §1. Below we construct the required extension for $a=-57/64,-192/73$. No finiteness of Tate–Shafarevich groups is needed. This rules out the elliptic input in generic.md §5 on those examples. The class on the whole ternary factor and the point problem on the surface require further work.

## 1. A projection of the third division layer

Take $E_*:y(y+1)=x^3$ and $T=T_3(E_*)$, free over $\mathcal O=\mathbf Z_3[\zeta]$. Write $\chi$ for the quadratic sign of $\zeta$, $\chi_9$ for the cyclotomic character modulo nine. For $g$ fixing $\zeta$, the scalar $\rho(g)$ on $T$ is one modulo three: all the three-torsion is rational over $\mathbf Q(\zeta)$, using $(0,0),(-1,\zeta)$ as generators. Write $\rho=1+\lambda^2 R\bmod\lambda^3$, where $\lambda=\zeta-\zeta^2$ and $R$ is rational modulo three. Then $\rho\bar\rho\equiv1+3R\bmod9$ by the norm identity and $\lambda^2=-3$. Thus $\rho\equiv\chi_9^{-1}\bmod\lambda^3$.

On $T/\lambda$ the sign is $\chi$, since this quotient is the first kernel twisted by $\chi$ under division by $\lambda$, and the first kernel is rational. Choose a generator $v$ on which complex conjugation acts by minus one, by projecting with $(1-\mathrm{conj})/2$. It follows that
$$
       T/\lambda^3=\mathbf Z/9(-1)\,v\oplus\mathbf F_3\,\lambda v ,
                                                               \tag{4}
$$
the first module having action $\chi_9^{-1}$ and the second trivial. Projection on the first followed by reduction modulo three gives the first odd isogeny kernel $\mu_3$. The first Kummer on the target $E_*$ is $[y]$, up to generator, by the function with divisor $3(0,0)-3(O)$.

Suppose a length-three Selmer lift of $\alpha$ exists on this Tate lattice. Denote its projection in $H^1(L,\mathbf Z/9(-1))$ by $X$, taking the generator so that the first class is $\alpha$. It is unramified away from three, by good reduction of the reference curve. There is also a class $X_0$ on $\mathbf Q$ lifting $\alpha$ in this module and unramified outside $3,p$. Indeed the exact sequence
$$
        0\to\mu_3\xrightarrow{\iota}\mathbf Z/9(-1)
                        \longrightarrow\mu_3\to0
$$
uses multiplication by three for the inclusion on underlying digits. Away from $3,p$ the class is unramified and lifts on the procyclic unramified quotient. At three it is zero. At $p$ the field contains the ninth roots of unity, so the lift exists by ordinary Kummer theory. The real place is harmless. The obstruction in $H^2(\mathbf Q,\mu_3)$ thus vanishes by the Brauer local-global theorem. At each additional ramified prime of any global lift, its inertia character is in the bottom digit, and a rational prime to the appropriate exponent in that digit cancels it by tame Kummer theory, without introducing new ramification away from three.

Consequently
$$
                       X=\operatorname{res}X_0+\iota[\gamma]
                  \quad\text{for some }\gamma\in L^* .
$$
At $p$ the local degree is totally ramified three, as $v_p(\xi)=-1/3$ in the rational valuation. The top class of $X_0$ has valuation $-1$ modulo three. Its restriction therefore has bottom inertia of valuation $-1$ modulo three, since a compatible ninth-root Kummer generator multiplies the valuation by the ramification index three. At other finite primes off three the two length-three classes are unramified. It follows that
$$
                         \beta=(\xi-1)\gamma
$$
has valuations divisible by three off three. Indeed $\xi-1$ has valuation $-1$ at the prime above $p$. Elsewhere off three use $(\xi-1)^2(\xi+2)=q$, where both factors are integral, at most one has positive valuation, and the valuation of $q$ is divisible by three.

## 2. The local bottom digit at three

Write $H=L_3$, $v_H(\pi)=1$. A unit in $H$ is a constant sign modulo $\pi^2$ precisely when its linear coefficient is zero. This property is invariant under multiplying by a cube of a unit. Also every rational element of $\mathbf Q_3^*$ has valuation divisible by three and has this property after dividing by the corresponding power of $\pi$, since
$$
                3/\pi^3=(\pi^2-1+(q-1)/3)^{-1}\equiv-1\bmod\pi^2 .
$$

The top of the local lift is zero as $q$ is a cube at three. The bottom digit of $X$ over $H$ therefore has a reading $[\gamma_H]\in H^1(H,\mu_3)$. This reading is unique since $H$ does not contain $\zeta$. We claim its valuation is divisible by three and its unit part has zero linear coefficient.

To justify the local Kummer condition on this particular digit, let the lift come from a local point $Q\in E_*(H)$. Its zero first reading means $Q=\lambda Q'$ with $Q'\in E_*^\chi(H)$. On Tate cocycles the two lower layers now come from the ordinary three-Kummer of $Q'$, on $T^\chi/\lambda^2$, multiplied by $\lambda$. In (4) this projects away the coefficient of $v\otimes\chi$ and retains, up to sign, the coefficient of $\lambda v\otimes\chi$. The former spans the rational three-torsion line on $E_*^\chi$, the latter has sign $\chi$. Pairing with the rational line by the Weil pairing detects exactly the retained coordinate. This is the three-Kummer evaluation of the tangent function at a rational nonzero three-torsion point, up to generator. In the short equation $Y^2=X^3-27/4$ the rational point is $(3,9/2)$. Translating to $x=X-3,\ y=Y-3X+9/2$ gives
$$
                      y(y+6x+9)=x^3.
$$
Thus the required reading is $[y]$ or its inverse.

Here is a direct valuation check. For nonzero $x,y$, write $m=v_H(x), n=v_H(y)$. If $n<6$, then $3+m\le n$ would force $m\le2$ and $3m\ge2(3+m)$, impossible. Thus $3m=2n$. If $n>6$ then $m\le3$ would give $3m\ge n+3+m$, also impossible. Therefore $3m=n+6$. In every case $3\mid n$, including $n=6$. At the exceptional points the readings are zero or powers of $[9]$, with the desired property.

Represent the reading by a unit $b_0\equiv1+c\pi\bmod\pi^2$, absorbing a sign by a cube. If $c\ne0$ in the residue field, an integral primitive solution would satisfy
$$
               b_0^2 U^3+6b_0 U V W+9b_0 W^3-V^3=0 .
$$
If $\min(v_H(U),v_H(V))=0$ or $1$, then both equal that minimum. After dividing by the corresponding cube of a power of $\pi$, the two cross terms vanish modulo $\pi^2$ and the coefficient of $\pi$ forces $c=0$, impossible. Thus $W$ is a unit; set it to one and put $U=\pi^2 u,V=\pi^2 v$. Divide by $\pi^6$ and reduce modulo $\pi^2$, using $6/\pi^2\equiv\pi$ and $9/\pi^6\equiv1$. With bars denoting residues the two equations are
$$
              \bar u+1=\bar v,\qquad
                 2c\bar u+\bar u\bar v+c=0 .
$$
The three possibilities $\bar u=0,-1,1$ give respectively $c,-c,-1$ for the second left side. This proves the claim.

The class $X_0$ at three also has zero top, so its bottom is rational and has zero linear coefficient after normalization. It follows that $\gamma$ has valuation divisible by three at $H$ and unit part with zero linear coefficient. But $\xi-1=\pi-2$ has nonzero linear coefficient. We have obtained a global virtual unit $\beta$ (all valuations divisible by three) with nonzero linear coefficient at the prime above three. A cyclic cubic character of conductor precisely the square of that prime and unramified elsewhere is nontrivial on this local class: it is nontrivial on $(1+\pi\mathcal O_H)/(1+\pi^2\mathcal O_H)$ of order three. All other local evaluations vanish. This contradicts reciprocity and proves the proposition.

## 3. Producing the character by a Heisenberg lift

Suppose there is an element $B_0\in k^*$ with all valuations divisible by three, norm a rational cube, whose class is zero over both orderings at $p$ and is nontrivial unramified over $k_3=\mathbf Q_3(\zeta)$. We show that it supplies the desired cyclic cubic extension of $L$.

Write $\omega=\chi\sigma$, where $\sigma$ is the sign of $D$. The Kummer exponents of $P,B_0$ on $k(\zeta)$ extend to characters with coefficients $\mathbf F_3(\omega)$ over $\mathbf Q$. For $B_0$ this follows by restriction and corestriction since the norm is a cube. For $P$ choose the cocycle $f$ given by
$$
                 g\delta=\zeta^{\sigma(g) f(g)}\delta^{\sigma(g)},
                         \qquad \delta^3=P .
$$
The twisted cocycle law follows by multiplication. In particular $f=0$ on $G_L$, since fixing $\xi=\delta+\delta^{-1}$ requires fixing the unordered pair $\{\delta,\delta^{-1}\}$. Write $h$ for the cocycle of $B_0$.

The cup $f\cup h$ with trivial coefficients is zero. It suffices to check after restriction to $k(\zeta)$, where the Brauer local-global theorem applies. Off $3,p$ both are unramified, at $p$ the second is zero, and at three an unramified class pairs trivially with the unit class $P$. Thus the two characters lift to a homomorphism to the order-27 Heisenberg group extended by $\omega$, acting by negation on the two inputs and trivially on the center. Explicitly the central cochain has multiplication error $f(g)\omega(g)h(g')$, with either overall central sign chosen consistently. Its restriction to $G_L$ is an ordinary additive character since $f$ vanishes there.

One can make this character unramified off three. At any rational prime $l\ne3,p$, the pro-three part of inertia has zero inputs and maps centrally. Tame Frobenius conjugation then forces the central value zero if $l\not\equiv1\bmod3$. Otherwise cancel it on the one cyclic tame three-part by a rational cubic Dirichlet character of conductor $l$. Centrality makes this work at every conjugate place, and only finitely many corrections are needed. At $p$, on the pro-three part of inertia the first input is ramified and the second zero. A cyclic tame generator has image of order three and the first input is nonzero, so restricting to $G_L$ kills this inertia. These arguments suffice on pro-three inertia because any remaining image of the additive character has order dividing three.

At three the two inputs are ordinary characters since $\omega$ is locally trivial. They are independent, the first ramified (the cyclotomic cubic) and the second nonzero unramified. The local image is therefore the whole Heisenberg group by the commutator formula. Inertia is the order-nine subgroup with second input zero: unramified quotients are cyclic, of exponent dividing three, and one such quotient is given by the second input. Over the unramified cubic the local extension is totally ramified abelian of exponent three. Its only ramification break is one. In fact the base is unramified over $\mathbf Q_3$ so the cube of its principal units is exactly the units of depth at least two by the logarithm. All nontrivial characters therefore have conductor two by local reciprocity, giving the assertion also in lower numbering. Restricting to the subgroup over $L_3$ intersects the lower groups with the kernel of the first input. Inertia in this subgroup is the center and still has break one. The central character is nonzero there, giving exact conductor two on $L_3$, as required.

## 4. Explicit certificates

Write $k=\mathbf Q(\sqrt\Delta)$ with negative fundamental discriminant $\Delta$, and $B_0=(u+v\sqrt\Delta)/2$. Here are all the needed integers:
$$
\begin{array}{c|r|r|r|r|r|r}
 a&p&\Delta&u&v&n&\sqrt\Delta\bmod p\\ \hline
 -57/64&817723&-752187&2108&6&199&256\\
 -192/73&21622681&-6285424611&9374641&51&29647&5329
\end{array}
$$
In both rows, $u^2-v^2\Delta=4n^3$ and $\gcd(n,v\Delta)=1$. Therefore each prime of $n$ splits and is supported on only one prime ideal in $(B_0)$, so the ideal is a cube. The residues in the specified ordering are $1822,4823210$ respectively. Raising to $(p-1)/3$ gives one in both cases, and the conjugate values are cubes too by the norm. At three choose $\sqrt\Delta=\lambda C$ with $C\equiv1\bmod3$. Then $B_0\equiv1+3\lambda,-1+3\lambda\bmod9$ respectively. Each represents a nontrivial unramified Kummer class. Indeed after adjusting the sign, the coefficient of $\lambda^3$ is nonzero and the substitution $(1+\lambda z)^3$ gives a residue equation $z^3-z=c$ with $c\ne0$ over $\mathbf F_3$. It is separable irreducible and lifts over the unramified cubic. This verifies §3 in the two stated cases.
