# Choosing the last primary prime after the tangent base point

C30. This removes the norm-plane prime input NP from C21 `normic.md`, in both its uses in C21 `primary.md` with `commutator.md` and in C21 `secondary.md` §5. The assumptions retained are ordinary Schinzel for the degree-three and degree-nine pairs, and all the other geometric, duality, detector and elliptic finiteness inputs of those notes. No extra analytic assumption on Frobenius of a prime polynomial value is needed.

The decisive change is the **order of choices**. Obtain the global tangent base point P before imposing the private G-prime for x. All exceptional primes of P can then be put in the set where x is prescribed zero. It remains to obtain the cube conditions at that private prime on the already fixed tangent surface. A smooth member there has the required geometric Kummer independence, including an independent homogeneous scale when needed.

## 1. Scope and initial choices

Use the notation of C21 `normic.md`. Let $D/\mathbf Q$ be a cubic field of sign $\delta$, $K=\mathbf Q(\sqrt\delta)$ allowing $K=\mathbf Q$, and $L=KD$. Assume H is an irreducible binary cubic with $G=H-T^3$ irreducible. The D and H rotations are independent over the sign field as required for irreducibility in that note. In particular in the matching primary case, $w,b_H$ are independent. In the secondary case D is cyclic and distinct from the cubic field of H. The coincident subcase in C21 `secondary.md` uses no normic construction.

Complete all preliminary cuts. If a dual detector is needed in the matching primary case, choose it now with its H-prime and branch. This order is already the one in `commutator.md`. Make the local tangent prescriptions of `normic.md` **except** those at the still unchosen G-prime for x. Include all fixed small primes and all fixed exceptions. At each prescribed place one has a local target
$$
             N_D(Y)=H(S,T),\qquad T\,H(S,T)\,G(S,T)\ne0.
$$
The target for P is the modified local tangent target in `normic.md`, with the same $S,T$. In the secondary branch where the primary line w must satisfy $\eta(w)=0$, tune that scale now at the old good place with w nonzero. This uses the $\theta^4$ scaling in C21 `secondary.md` §5. All later exceptional contributions to $\eta(w)$ will be zero.

## 2. The base point without NP

Choose a rational binary pair $S_0,T_0$ in the prescribed balls, integral primitive away from those places, with
$$
 a_0=H(S_0,T_0)
$$
of order one outside that set at one large prime q and possibly one other large prime r, and a unit elsewhere. For $\delta\ne1$ arrange negative $\delta$ at both q and the optional r. This is exactly the ordinary degree-three specialization in C21 `result.md`, now with free old homogeneous scales. For clarity use a line $v_0+Nv_1$ in the binary plane as in C21 `secondary.md` §5. Choose $v_0$ in the prescribed balls and $v_1$ small there, both integral elsewhere. At the finitely many other primes dividing $H(v_0)G(v_0)$, choose $v_0+v_1$ giving two units. The line is nonconstant projectively, so both pullbacks are irreducible cubics, avoiding bad leading coefficients. There is no other fixed content. The conductor and real sign of the H output are then fixed after stripping the prescribed factors. If needed insert an H-root prime r of negative $\delta$ with prescribed order one, avoiding the other factors. Such primes exist by the odd-index root stabilizer argument of C21. This flips the remaining sign. Ordinary Schinzel on the pair gives q as claimed. The G output is not otherwise used. Primitivity away from the prescribed set follows already from the orders of H. Any finite list of forbidden projective ratios can be avoided.

At q and r with negative sign the cubic D has a linear component, so there is an integral local norm target of norm $a_0$ with order one on that component and zero elsewhere. With D cyclic there is only q. Since $a_0$ is a local norm at the prescribed places and all remaining places away from q, reciprocity makes it a norm at q too, forcing splitting by order one. Again take an integral target of this form. At the old places adjust the modified local norm targets slightly to the actual norm $a_0$.

Construct $Y_0\in D^\times$ of norm $a_0$ with these approximations, integral of unit norm away from these places and at most one extra large prime d splitting L. This is the Hilbert 90 argument of `normic.md` §1 **without** the extra Artin condition (7). Here are the details. The cyclic Hasse norm theorem gives $Y'\in L^\times$ with $N_{L/K}Y'=a_0$. Take local L-targets the prescribed D-targets in the cyclic case, their $\sigma$-translates otherwise, for $\sigma$ generating $\operatorname{Gal}(L/K)$. At any additional nonunit place of $Y'$ take unit targets. Use Hilbert 90 locally on target divided by $Y'$, representing the ratios by $Z_v/\sigma Z_v$. Approximate those elements by one $Z'\in L^\times$ with the prescribed valuations and one further degree-one prime. This is the prime ideal theorem in a fixed ray class. There is no condition involving x. Avoid the divisors of $H(S_0,T_0)G(S_0,T_0)$ and any further finite set. The rational prime d below this prime splits in L since L is Galois. Replace $Y'$ by $Y' Z'/\sigma Z'$. For D cyclic take $Y_0=Y'$. Otherwise take $Y_0=a_0/N_{L/D}Y'$. It has norm $a_0$, and the conjugation in $\operatorname{Gal}(L/D)$ inverts $\sigma$, so the local $\sigma Y$ targets give back the required Y.

We have thus constructed $P=(Y_0,S_0,T_0)$. Use the integral tangent plane coordinates, good local directions at q,r, and the possibly nonintegral direction at d of C21 `normic.md` §§2–3. At q and r both output binary values are units. At d the projective ratio gives good reduction, and one may have a common scale there. In all these cases use the ordinary unramified Selmer conditions, so the preliminary Selmer spaces have not changed. The added places q,r,d and all fixed exceptional primes now belong to the set where x will be zero. At d also $w=0$. In the secondary case w is zero at q by splitting, and r is absent. Any other added places with the integral good directions and two unit values give zero unramified terms in $\eta(w)$ by C21 `secondary.md` §4.

## 3. The geometry of a G-root on this fixed tangent section

Let
$$
 F(Y,S,T)=Y_1Y_2Y_3-H(S,T)
$$
in split coordinates. On the tangent hyperplane at P write
$$
 F(uP+v)=u F_2(v)+F_3(v),\qquad Q(v)=F_3(v)P-F_2(v)v .
$$
Here $F_2(v)=dF_v(P)$, and $Q(v+cP)=Q(v)$. This permits computing on any complement of P before using the prescribed integral coordinates. Fix a G-root r, now a root rather than an auxiliary prime. In the complementary plane $S=rT$ consider the plane cubic $C_r$ defined by $F_3(v)=0$. Its equations there are
$$
 Y_1Y_2Y_3=T^3,\qquad
 \sum_i Y_i/Y_{0,i}= \frac{dH_{(S_0,T_0)}(r,1)}{a_0}\,T.
$$
It is smooth provided
$$
                  dH_{(S_0,T_0)}(r,1)^3\ne 27a_0^2.                \tag{1}
$$
Indeed after dividing each coordinate by $Y_{0,i}$, the singularity at a nonzero product would require all three new coordinates equal. At $T=0$ the three coordinate flexes are smooth. Condition (1) omits only finitely many ratios $S_0:T_0$ and is included in §2. To see that the excluded polynomial is nonzero, substitute any H-root t for $S_0/T_0$. The directional derivative becomes $H'(t)(r-t)\ne0$, using the dehomogenized H.

On $C_r$ the three functions $Y_i/T$ have product one and Kummer rank exactly two over the algebraic closure. In fact $Y_i=0$ cuts three times a single flex $A_i$, while $T=0$ cuts the sum of all three. A combination of the first two functions which is a cube has exponents adding to zero modulo three by its orders at the flexes. But $Y_1/Y_2$ is not a cube since $A_1-A_2$ is not principal on the smooth genus-one curve.

The homogeneous scale supplies an **independent third** function modulo cubes. On this complementary plane $T_Q=-F_2(v)T$ along $C_r$. Interpret this cubic as a rational function by dividing by the cube of any nonzero linear form. The conic $F_2=0$ cuts six distinct simple points off the three flexes. Indeed it is nonzero at every flex since $dF_v(P)$ has just the term $Y_{0,i}Y_jY_k$ there. For each permutation $\pi$ of the H-roots $t_i$, the line
$$
              Y_i=Y_{0,i}\frac{S-t_{\pi(i)}T}{S_0-t_{\pi(i)}T_0}
$$
lies on $F=0$ by the product identity and passes through P. It lies in the tangent hyperplane and cuts $C_r$ in a zero of $F_2$, since the full line lies on the cubic. Those six points are distinct because $r\ne S_0/T_0$ and the fraction $(r-t)/(S_0-tT_0)$ is injective on the three roots. All their coordinates are nonzero. Bézout now proves simplicity. Thus $T_Q$ has order one modulo three at each of the six points, independently of the previous two functions.

## 4. The private prime and final interpolation

Choose $\ell$ **now**, large and avoiding the new finite exceptions of §3. In the matching primary branch use precisely the primary commutator prime of C21 `commutator.md` with the enlarged old set. The commutator has zero reading on every relaxed scalar character over the sign field, also for the enlarged set. In the secondary branch use complete splitting as in C21 `secondary.md` §5. Both choices give splitting of D,G and $\zeta_3$, x ramified at $\ell$ and zero at all earlier prescribed places. Use the exact G-root r required by the detector. The previous argument works for every such root.

On the smooth reduction of $C_r$ the Kummer cover adjoining cube roots of
$$
                    Y_1/T,\quad Y_2/T,\quad T_Q/\theta
$$
is geometrically integral of degree 27 for any $\theta\in\mathbf F_\ell^\times$, interpreting the cubic by a local projective normalization as above. The genus is bounded independently of $\ell$ by the tame formula, since only the nine marked points can ramify. The Weil bound gives rational points off all the exceptional divisors for every sufficiently large $\ell$. At such a point the three ratios $Y_{Q,i}/T_Q=Y_i/T$ are cubes, and the unit $T_Q$ has any prescribed cube class. This statement is independent of the scaling of v since the forms giving $Q$ are cubic.

Vary transversely to order one on G. Indeed on the chosen complement
$$
                S_Q-rT_Q=(S_0-rT_0)F_3(v).
$$
The factor $S_0-rT_0$ is a unit at $\ell$, and $F_3$ cuts the plane cubic smoothly. Lift the resulting class into a local ball. The cube conditions persist, $H(S_Q,T_Q)$ is a unit, and $H(s)$ is close to one. This is exactly the target required by C21 `primary.md` (6). For C21 `secondary.md` the term in $\eta(x)$ varies through all values with $\theta$, since x is ramified and the restriction radical is a fixed unit times the scale at this G-root. Here w vanishes by splitting. We can therefore impose $\eta(x)\ne0$ without disturbing $\eta(w)=0$.

Complete the degree-nine pair specialization of `normic.md` §§2–4 on this one fixed tangent surface. The local directions for $\ell$ just supplied replace the corresponding early tangent prescriptions there. At the only possible extra denominator d, x vanishes as required. All unprescribed places outside the H-primes have integral unit-norm coordinates. The proof of (6) in `primary.md`, including its reciprocity over the norm field, now works verbatim. Its cochain c is chosen **after** x, and there is no need for a central Frobenius prescription at q,r,d. This gives the same vanishing $\mathcal B(w,x)=0$ and the same terminal Selmer and parity conclusions under the reduced hypotheses.

**Finite checks.** `check_plane.py` and `plane.txt` record 93 smooth G-sections over finite fields. The six pairwise distinct zeros of the conic were recovered in every test. Some small primes realize only two unit classes, consistent with the sufficiently large prime requirement in §4.
