# Auxiliary elliptic primary controls and remaining ambiguity

Use C14's proposal of a second scalar character $s=\tau+\psi$, varying together with the actual scalar so $s'=\tau'+\psi$. All hypotheses on the single graph, choice of $\psi$, and ordinary ordered cubic norm plane are separate from the calculation below. In particular we assume one twist with
$$
 A_s=\langle\alpha,\beta,\xi,\chi_0\rangle,\qquad B_s=\langle s,h\rangle,
 \qquad A_E=\langle\alpha,\beta,\gamma\rangle,\quad B_E=\langle\tau,y\rangle,
$$
in the notation of C14/single-active.md. The new letter $\chi_0$ is additive and distinct from the sign. Require the signed groups to transfer to the terminal twist by frozen:split for both scalar systems. This uses the elementary prescription $\psi(p)=\psi(q)=0$ in addition to the old vanishing conditions. A simultaneous odd norm ordering of $y,h$ is not assumed.

## 1. Two adjustable additive rows

Use a pair of split supplementary places for each of $\xi,\chi_0$, disjoint from each other and all supports of $\gamma$, with
$$
 \alpha=\beta=b=h=y=\nu=0,\qquad
 \rho\ne0\ \text{unramified},\qquad
 \tau\ \text{ramified},\qquad \psi=-\rho.
$$
The odd scalar torsion lines are $\langle\tau\rangle$ and $\langle\tau-\rho\rangle$ respectively, and the pure middle is $\langle\tau+\rho\rangle$. The three lines are distinct. Take $\xi$ and $\chi_0$ supported respectively on their own pair with normalized opposite nonzero values in the second scalar line, so the additive evaluations on $\tau,\rho,b,\psi,h,y,\nu$ all sum to zero. We specify these as old coordinates for graph construction. They need not vanish at the intervening graph places. They remain independent modulo the middle tests $\mathcal U$ and $\gamma$, by their nonzero pairing on the pure middle at their respective private coordinates. Thus
$$
 \beta\wedge\xi,\quad \beta\wedge\chi_0,\quad \xi\wedge\chi_0
$$
are independent modulo all $\alpha\wedge a,\ \beta\wedge\mu,\ \beta\wedge\gamma$, with $a$ additive and $\mu\in\mathcal U$. Indeed reduce first by $\langle\alpha\rangle$, then by $\langle\beta\rangle$ and use the two independent images. This gives the primary controls of these entries on $A_s$ by C22/ordered-scalar.md §§1–4, using the fixed scalar difference $\psi$. The local scalar targets in the primary over the second system may differ from their first-system counterparts. The alternating tensor for their variation is unchanged. Terminal commutators in the two odd rows are separate from these additive commutators.

What is left is the row of $\alpha$. Choose an old $R$ with $dR=-\psi\cup\alpha$, possible by the two scalar first memberships and degree-two injection. Then $Y'+R$ gives a scalar second cochain over $\alpha$ on the second system. Impose the full old $Y$ match on the actual system by C22. Use corresponding fixed local scalar seconds over $\alpha$ on the second. The two frame changes cancel on subtracting these seconds, since $\psi$ remains fixed. Thus the $\alpha$ row on the second system is given by the old local differences
$$
                         Y_v+R_v-Y^s_v
$$
paired with its first classes. All three terminal sites have zero additive first readings in these tests. In particular we can require $b_s(\alpha,\xi)\ne0$ by changing $Y_v$ by $a\tau_v$ on just one of its private sites. The local pure $\beta$ and $\alpha$ gauges there are unchanged since both vanish. The local second on the actual scalar is changed by the scalar torsion second, and on the threefold use the parallel divided $g$ torsion. Its extra middle and $f$-component are zero since $b=\beta=0$. Hence no additional middle cost occurs there. The change of $b_s(\alpha,\xi)$ is a unit times $a\operatorname{inv}_v(\tau_v\cup \xi_v)\ne0$ for $a\ne0$. Now $b_s(\beta,\chi_0)$ has nonzero coefficient in the Pfaffian of the second alternating matrix; setting this one independent entry makes the latter nonsingular.

This calculation concerns the graph and second scalar primary only. Any demands on additional lower sums or other shifts on the same private sites require separate compatibility.

## 2. When the extra rows are in the middle tests

An alternative is to use $\psi=\rho$ at the direct places, varying $c=b/\rho$ through 0 and 1. Suppose the chosen extra scalar rows are then in $\mathcal U$, and each type of supplementary place detects their two-dimensional span independently modulo $\alpha,\beta$. Duplicating their private pairs with both values of $c$ suffices for this last requirement. Here the $\beta$ gauge on the second scalar can also be read from the first graph. Indeed if
$$
 d\kappa=(\psi-\rho)\cup\beta+b\cup\alpha+\alpha\cup y,
$$
then $m'-\kappa$ is a second cochain over $\beta$ on $s'$. The old primitive exists by the scalar first membership of $\beta$ on the second system and the old marked comparisons. Assume the actual middle gauges against both new additive classes can be imposed. Then the mixed entries of the second scalar matrix are fixed by the old $Y_v,m_v$ targets. At a supplementary place changing $Y_v$ by $a\tau_v$ changes $m_v$ by $-a b_v$ modulo the pure middle by divided $g$ torsion. For an extra row $z$, its local value lies on the scalar $\tau+\rho$ line. Hence the two changes are proportional to
$$
                 a\,(1,c)\operatorname{inv}_v(\tau_v\cup z_v).
$$
Take one place of each type with independent evaluations on $\xi,\chi_0$. The Pfaffian then has a nonzero coefficient on the product of the two free values of $a$. The $\alpha,\beta$ entry is fixed at these variations, and $(\xi,\chi_0)$ can be kept fixed by its independent commutator. Therefore a nonsingular choice exists, since the resulting polynomial has degree at most one in each variable over $\mathbf F_3$.

## 3. The ambiguity

Nonsingularity of the first additive primary makes the odd $h$ genuine by the finite evenness argument with at most one residual direction. It does not give a prescribed second letter over $h$ that is genuine. A matched formal lift differs by $z\in A_s$, and the exchange of C14/mixed-four.md then has unknown change $b_s(z,\beta)$. Since $\beta\ne0$ and $b_s$ is nonsingular this has the entire field as possible values. Matching a genuine tower would need independent information, or an additional cancellation. Nor does setting $\psi=h-\tau$ to make a moving middle $s'=\tau'+\psi$ equal to auxiliary torsion solve the issue. Subtracting the true middle torsion leaves fixed difference $p=\psi-\rho$. In the defect subtraction the term $s'\cup(\rho-\psi)\cup m$ already contains $-\tau'\cup p\cup m$. Commuting it past $p$ restores the same quadratic twist term one sought to eliminate. This agrees with C14's independent direct calculation.

A further possibility is a top-$f$ change of the residual representative, replacing the middle $\beta$ by $\beta+c\alpha$, at a ramified-$\alpha$ wild site with unramified nonzero second scalar. The latter character can be perpendicular to $s$ without belonging to the scalar Kummer space. But then a change of the genuine third letter of $h$ is no longer killed by local orthogonality, and that extra unknown remains. No conclusion for the exceptional branch is inferred here.
