# Tame exceptional places and ordered $\alpha$

Use the original signed graph of §§102–103 with equal reduced norms. Work at a split tame prime at which $\alpha=0,\ \beta\ne0$ locally. The arguments of C14/result.md §3 and C29/reciprocity.md show that $\beta$ is unramified, $\rho(I)=0$, and the normalized Picard inertia is either trivial or of the form
$$
            R(I)=1+N,\qquad N^2=0,\quad {\rm rank}\,N=1,
                              \quad N\in\lambda^3{\rm End}(P).
$$
Consider the latter case. Let $z$ be a primitive generator of the saturated image. It is isotropic, all three of its coordinates $z_e,z_f,z_g$ are units, and $P^I=z^\perp$. The Frobenius $Q$ preserves this line and hence $\rho(Q)=0$ as in C14/result.md. We write graph vectors in the lattice
$$
          T=\{(me+p/\lambda,\ p/\lambda+\lambda G^{-1}d)\},
$$
where $G\equiv1$ is the plane metric in this normalization. The reduced mark on $Q$ is $(0,\beta(Q),0)$ in bottom, middle, top coordinates.

## 1. Keep the reference coefficient and make $y\ne0$

Take $\tau=0$ locally. Under the toric quotient input of middlemore:away, C14/result.md §3 gives the exact first condition on the sign field
$$
               L=z^\perp\otimes {\rm unr}
                         +\langle z\rangle\otimes {\rm ram}.
$$
The opposite condition identifies with it. In particular $g\beta$ is not pure, $E=0$, $G_{\rm mid}=U$ is the unramified line, and
$$
             C(f\beta)=-(z_f/z_e)\beta,\qquad
             C(g\beta)=-(z_g/z_e)\beta .
$$
Here the entries of $z$ in reduced formulas are reduced modulo $\lambda$.

There is a genuine local comparison at this coefficient with
$$
             Y=W=0,\qquad y=-(z_e/z_f)\beta\ne0
$$
and $Z$ unramified, through every required precision. In fact take $d=0$, an integral $m$ lifting $\beta(Q)$, and $p=\lambda f u$, with $u$ chosen so that $me+fu\in z^\perp$ exactly. The equation in $u$ has a unique solution since $z_f$ and the lifted diagonal norm are units. This gives a graph vector $v\in T^I$. The operator $Q-1$ is invertible on rational inertia invariants, by finiteness of rational three-primary torsion over the local field. Let $x$ be its inverse applied to $v$. Then $x\bmod T$ is a local torsion point, and the cocycle $(s-1)x$ has zero inertia value and Frobenius value $v$. It gives the required actual Kummer tower. The scalar $g$-projection is identically zero. The first $f$ letter after division by $\lambda$ is the indicated nonzero $y$. The middle and bottom have the required residues. Nothing about the precise depth of $N$ beyond the stated first-space hypotheses enters this argument.

Use the ordered **additive** scalar character $\alpha$ on the norm plane and impose its local point above zero here, through the precision for $Y,W$, as in middleaxis:ordered. This allows one to keep $W=0$ here when making global comparisons. The common frame change by $c\lambda$ on both sides sends $Z$ to $Z+c y$ and $m$ at the next letter to $m+c\beta$. It leaves $W=0$, since $Y=\alpha=0$. Thus prescribing $Z$ only modulo $y$ is sufficient here. The unramified $y$ belongs to the scalar condition, but $gy$ is *not* in the first condition. This choice is intended for a graph omitting $v_*$, with no need for a secondary adjustment.

This local choice also removes the obstruction to the primitive used by a middle test $\mu$ which is ramified here. In aone:gauge, where $\alpha=0$, the product needing a primitive is
$$
                     \mu\cup\beta+b'\cup y .
$$
The prescribed nonzero $y$ allows its invariant to be cancelled by $b'$, in contrast to taking $y=0$ with this same test. As in aone:criterion, the global choice of $b'$ uses split $y=0$ detectors for the additive scalar classes. This is needed for tests detecting a single $C(g\beta)$ cost.

**Variant for ordered $y$.** One may instead prescribe $y=0$, $Y=(z_e/z_g)\beta\ne0$, arbitrary unramified $Z$, and even arbitrary unramified $W$. With $d=0$ choose $p=-\lambda g\widetilde Y+\lambda^2(f\widetilde Z-g\widetilde W)$ on $Q$, using any indicated lifts. Solve $me+p/\lambda\in z^\perp$ now for $m$, possible since $z_e$ is a unit. Its reduction is exactly $\beta(Q)$. As above this gives an actual comparison with unramified letters. For fixed $Y$, changing $Z$ while holding $W$ fixed changes the next middle letter by $-(z_f/z_e)\Delta Z$ in reduced coordinates. Thus the freedom to choose $Z$ does not make this middle letter independent. Also a middle test ramified here with nonzero $\mu\cup\beta$ cannot be paid by $b'\cup y$ in this variant.

## 2. Consequence for the cost ranks

Take identical copies of this place, with the preceding same data, and of a split tame coupled place where $\alpha$ ramifies. Use the C14 graph hypotheses and the original completions of C29/independence.md. Include an auxiliary additive scalar row $\gamma$ with entries $+\beta,-\beta$ on two exceptional copies, $+\alpha,-\alpha$ on two coupled copies, and the usual additional opposite direct pair for independent detection by $E$. These prescriptions annihilate the old odd data in the sum of local dualities. Then
$$
                [\sigma],\quad C(f\beta),\quad C(g\beta),
                             \quad C(f\gamma),\quad C(g\gamma)
$$
are independent in $G_{\rm mid}/E$. Indeed C29/independence.md proves the first two independent modulo $C(g\beta)$, which is nonzero by §1. The difference on the two coupled copies detects only the new $f$-cost using $C(g\alpha)=0$. Then the difference on the two exceptional copies detects the new $g$-cost. The same argument permits adding the copies in triples with the extra $\gamma$-entry zero. The two readings from $f\tau,fy$ on the plane quotient $P_0^{\rm all}=\Pi/FD$ are independent since the former reads nontrivially on a coupled place and the latter reads nontrivially on the exceptional place, where $\tau=0$. At these places the three readings $f\tau,fy,gy$ thus have rank at least two, and $g\tau$ is pure by torsion.

These local ranks are the input for the ordered-$\alpha$ construction with four dual tests being studied by C14. Its target $B_P=\langle t_e,(0,g\alpha)\rangle$ removes the need for tests against either $g\beta$ or $g\gamma$. Section 1 alone does not prove that the initial tangent fourth test is unchanged. The present branch avoids using that assertion. Realizing one global twist and the ordered plane, and the scalar and threefold primary computations, are separate requirements.

## 3. An independent alternative when the third inertia digit is nonzero

Let $\psi(I)\ne0$ with $\psi$ as in C29/reciprocity.md. Take the scalar unramified first digit $t=\tau(Q)\ne0$. Here
$$
             R_P(Q)-1\equiv\lambda t\,{\rm Id}\pmod{\lambda^2},
                     \qquad N/\lambda^3\equiv\kappa zz^t
$$
with $\kappa\ne0$, and $\psi(I)=\kappa z_g^2$. The new first condition is the full unramified one: for any $v\in P$, $(Q-1)^{-1}v\in\lambda^{-1}P$ has integral inertia discrepancy divisible by $\lambda^2$, giving unramified first Kummers on all three axes. For every specified pair of unramified first and second letters the same construction works. The scalar component has good reduction here.

Take an initial unramified graph Kummer for the mark using any vector of §1. For any prescribed $p=f u+g v$ on $Q$, lift its coordinates to the lattice and set $x=(Q-1)^{-1}(0,0,p)$ in the rational graph. The operator is invertible on the whole rational space now. On the threefold projection,
$$
          x_P\equiv \lambda^{-2}p/t\pmod{\lambda^{-1}P}.
$$
Consequently $(I-1)x$ is integral on the graph, with reduction supported on the bottom plane and equal there to
$$
                      -(\kappa/t)G z_F(z_F^tp).
$$
This proves the existence of a local Kummer $Q_p$ with the indicated first cochain. Changing the mark by $\lambda Q_p$ shifts $y(Q)$ by $u$ and $Y(Q)$ by $-v$. The change in the invariant aone:four with $\delta=\beta$ is a fixed unit times
$$
               \beta(Q)(\kappa/t) z_g(z_f u+z_g v).
$$
Indeed $x_\beta$ is unramified, the pairing of its top with the inertia bottom is the displayed expression up to sign, and the unramified-by-inertia edge computes the invariant as in aone:unramchange. The inertia bottom is fixed by the residual action.

For a corrected two-letter trial $\mathcal V_2$ of C15/positive.md with prescribed unramified second letters, the third $g$-difference has inertia value
$$
                            \psi(I)y(Q)/t .
$$
Apply the same inverse to a threefold vector with first letter $g y(Q)$ and the prescribed second letter. Its projection is $\lambda^{-1}g y(Q)/t$ up to an integral vector. Multiplication by $N$ gives the displayed third $g$ digit, while the scalar continuation is unramified. Hence the aone:vthird invariant on $\beta$ varies with $u$ with nonzero coefficient. The aone:four invariant then varies independently with $v$. This can pay both sums at one site if the other prescribed inputs in the pure construction are compatible. For $\psi(I)=0$ this argument does not vary either sum, which is why the ordered construction in §§1–2 is useful.

## 4. Outstanding scalar gauge in the ordered-$\alpha$ branch

There is a further requirement in using §§1–2. The actual second letter $Z$ of the genuine odd $y$ in C15/ordered-alpha.md may differ from the assigned $Z_v$'s by the localization of the entire additive scalar first group, beyond the local common shifts. Its $\alpha$ component can be removed by a genuine adjustment and its $\beta$ component paid by the bottom $f\beta$ residual coboundary of C14/scalar-audit.md §2. A possible $\gamma$ component is not covered by those arguments. At the rank-one place in §1 a shift $c y$ of $Z$ by common frame also shifts the middle by $c\beta$. The obstruction is therefore still seen by a test detecting $C(f\gamma)$. Consequently this branch still requires control of the scalar $\gamma$ discrepancy or an alternative completion. The independent local assertions in §§1–3 and the cost independence of C29/independence.md do not require that control.
