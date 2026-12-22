# Matching the marked row by local cubic extensions

This removes the higher-letter obstruction in [five.md](five.md) **after a further local field extension**. It uses the general ramification calculation in [tower.md](tower.md). A direct argument needs neither a formula for the second Kummer coordinates nor a vanishing assertion for a third discrepancy. In particular the available configurations have
$$
         \Delta=0,\qquad P=X=0,\qquad z_f=1\ \text{or}\ 2,\qquad
         z_g=0,\qquad gD\ \text{pure}.
$$
The main argument costs a local degree $2187l$ over $\mathbf Q_3$ at each such supplementary site. This degree is for individual completions. The global sum must still be prime to three.

## 1. Removing an arbitrary signed character

Use the notation of [tower.md](tower.md), §1, in particular $N=3e$, $m=(N-3)/2$, $e=3^n$ with $n\ge1$. A signed character over $D_0$ restricts to a cube class of $H$ on which the involution acts by a sign. This follows by Kummer theory and the sign of the cube roots of unity. The scalar first spaces for all four coefficients contain the common tail $\mathcal U_{m+4}$.

**Lemma.** For any such character there exists a totally ramified cubic extension $H'/H$ with extended involution and anti-invariant uniformizer $\omega'$ satisfying
$$
                \omega/(\omega')^3=1+O((\omega')^6) .          \tag{1}
$$
The restricted character lies in $\mathcal U_{m'+4}$, where $m'=(3N-3)/2$. Every member of the original tail also restricts into the new tail. All coefficients retain their two final digits up to inverse Frobenius, in the sense of [tower.md](tower.md), (5).

**Proof.** A tail member stays there since $3(m+4)>m'+4$. For one already in the tail adjoin $\omega'=\sqrt[3]\omega$. It suffices in the remaining cases to kill the class itself in an extension satisfying (1).

If its valuation class is nonzero the sign is invariant. After inversion if necessary a representative is $G=\omega U$ with $U$ a unit of invariant class, since $-\omega$ and $\omega$ differ by a cube factor. Take $U$ exactly invariant by replacing it by $(U\iota U)^{-1}$, and remove its residue by an unramified cube. Then $U=1+O(\omega^2)$ by invariance. Take $\omega'=\sqrt[3]G$ and extend $\iota$ by negating $\omega'$. This gives (1).

Otherwise choose a representative $G$ beginning at a genuine unit depth $j<m+4$. Thus $3\nmid j$, $1\le j\le m+2\le N-3$, and the sign of the class is $\varepsilon=(-1)^j$. We can arrange $\iota G=G^\varepsilon$ by the invariant replacement just used, or by replacing $G$ with $(\iota G)/G$ in the other sign. Both replacements preserve the leading digit $c\ne0$. Set
$$
       u^3=G,\quad \iota u=u^\varepsilon,\quad
       \xi=(u-u^{-1})/2,\quad 4\xi^3+3\xi=(G-G^{-1})/2.
$$
The right hand side is $[c]\omega^j$ to relative depth two, since its next digit has the wrong sign. With $w(\omega)=1$ we have $w(\xi)=j/3$, and $3\xi$ has relative depth $2e-2j/3\ge2$. Thus this cubic extension is totally ramified. Put
$$
 \omega'=
 \begin{cases}
     \xi/([c^{1/3}]\omega^{(j-1)/3})&j\equiv1\bmod3,\\
     [c^{1/3}]\omega^{(j+1)/3}/\xi&j\equiv2\bmod3 .
 \end{cases}
$$
Both formulas have valuation $1/3$ and sign $-1$, and cubing gives (1). The coefficient assertion now follows from [tower.md](tower.md), §2. This proves the lemma.

By iteration, any list of $s$ signed characters can be put in the common tail after precisely $s$ such steps, including repetitions or zero characters. Each step has degree three also on the sign-fixed fields. Indeed $H'/D'_0$ is quadratic for the extended involution and $D'_0\supset D_0$. The new sign field is $H'=D'_0(\lambda)$.

## 2. Setup for the mark

Use the signed graph and coordinates of $\texttt{aone.tex:10–70}$ in the ordered deep two-pair configuration of [five.md](five.md). In particular the external axis is $g$, the two gaps have depths at least six over $\mathbf Q_3(\lambda)$, their opposite classes are given by a ramified additive character $h$, and the internal and external disk coefficients are respectively $Ch^{\pm1}$ and $C^{-1}$. Use the local fields
$$
 H=H_0(\pi),\quad \pi^3=\lambda,\quad \lambda^2=-3,
 \qquad D_0=H_0(\pi^2),\quad C=1+\pi^8,
$$
where $H_0/\mathbf Q_3$ is unramified of odd degree $l$. As in [five.md](five.md), the digits for the four coefficients are $(b,a)=(0,\pm1),(\pm1,1)$ at depths seven and eight. Use $y=0$ locally and its zero continuation $Z=0$. Assume $\alpha,\beta$ have the original additive restrictions from $\mathbf Q_3$, so their restrictions to $H$ belong to $\mathcal U_7^-$. This follows by restricting the span of $[\zeta]$ and the unramified line over $\mathbf Q_3(\lambda)$. In particular $\beta$ need not be zero in the argument below.

At every extension built as in §1 the first-space decomposition over the sign field is
$$
 L_H=(e_0+f)\mathscr D_H(C h)
            +(e_0-f)\mathscr D_H(C h^{-1})+g\mathscr D_H(C^{-1}),   \tag{2}
$$
where $e_0$ denotes the middle vector, to distinguish it from the ramification parameter $e$. This is the internal and external disk calculation of [five.md](five.md). The depth bounds it requires persist, since both the gap depths and the cube threshold multiply by three. The external torsion class is supplied by division of the $g$ kernel point as in that calculation. The coefficient formula of [tower.md](tower.md) applies by (1). In particular the tail occurs purely on each of the three axes, because $2$ is invertible in the pair of inner directions. This statement descends in either grade by restriction and normalized trace, independently of the signs on the individual axes. More explicitly the local Kummer maps commute with restriction and corestriction, whose composite on the sign-fixed field is multiplication by two. A downstairs first class with upstairs Kummer restriction is therefore Kummer downstairs.

## 3. Second and third letters

The following argument uses the actual signed cohomology classes. All divisions and Kummer corrections are in the appropriate isogeny grades. If two length-$r$ cocycles have the same truncated cohomology class, choose representatives with identical truncations by lifting the degree-zero coboundary between the truncations. Their difference is then a first-kernel cocycle in the last grade. Adding $\lambda^{r-1}$ times a local first Kummer to the last grade preserves local Kummer membership. This follows from the commuting Kummer maps, or by choosing compatible divisions of an actual local point. Likewise a local Kummer class has actual continuations to any higher finite length. These observations also allow us to keep the chosen representatives of the lower letters when continuing.

By (2) and the scalar spaces there are local points representing the first letters $\alpha$ and $-g\alpha$ respectively. Choose actual scalar letters
$$
             \alpha+\lambda Y+\lambda^2W
$$
through length three, and an actual threefold lift through length two. The trial
$$
                  P_2=(\lambda\beta,\ -g(\alpha+\lambda Y))
$$
is a signed two-letter cocycle. Indeed on the $g$ column the first action agrees with the scalar and has no middle term, and $\beta$ is additive. This is the truncation of $\texttt{aone:compare}$ for $y=0$. Its difference from the actual threefold two-letter lift is in the last grade. Thus it has **three signed character components**, since the associated graded of the signed threefold is diagonal on the middle and two plane axes, as in $\texttt{aone.tex:12–19,44–70}$.

Apply §1 three times. On the resulting sign-fixed field, $P_2$ is a genuine local Kummer. Indeed its difference from the actual restricted lift is now a last-letter correction from the common tail of (2). Also $(0,g(\alpha+\lambda Y))$ is a local Kummer by subtracting the middle $\lambda\beta$ term, which is itself a first Kummer in that grade since $\beta$ was in the initial common tail. The pure trial $(0,g(y+\lambda Z))$ is zero. All scalar and threefold corrections so far may be made with actual local points.

Take a genuine length-three continuation of $P_2$ and write its actual middle as $\lambda\beta+\lambda^2 m_v$. Use the trial with this same middle and with plane
$$
            -g(\alpha+\lambda Y+\lambda^2 W)
                     -\lambda^2G^{-1}(\alpha\beta,\alpha)^t.      \tag{3}
$$
Here $G$ is the graph metric. The trial is a cocycle by $\texttt{aone:differentials}$. The middle differential depends only on the shared lower letters, and the graph gives the plane differential with the indicated product correction in (3). Therefore the difference from the genuine continuation has **two signed character components** in the plane at the last grade and zero middle. Apply §1 twice more. The discrepancy then consists of pure local plane Kummers, so the trial itself is Kummer. Its middle is unchanged. This gives exactly $\texttt{aone:compare}$ with the prescribed zero $y,Z$. Actual continuations through the fourth letter are available. No global assertion about $m_v$ is required in this local step.

One more cubic extension by a uniformizer root restores the original parity of the two decisive grades. The cumulative ramification parameter is $3^{1+3+2+1}=2187$. All established Kummer memberships persist by restriction. This gives the promised matching on the final field.

If the initial two inner second entries are already a first Kummer, the second-letter step needs only the one extension for the remaining $g$ entry, giving $e=243$ instead. This shortening is unnecessary for the main argument. The sum on the right of (2), the two-letter differential and the arbitrary signed character lemma suffice without explicit higher coordinate evaluations.

## 4. Final dimensions and use

At $e=3^n$ with $n$ odd the first of the two grades, $m+1$, is even. The inverse Frobenius digit changes fix all the digits used here. Since $-1$ is nonsquare over every odd residue degree, [tower.md](tower.md) gives
$$
 \mathscr D(C)=\mathscr D(C^{-1})=\mathcal U_{m+2}.
$$
The inner projection on the anti-invariant grade $m+2$ has image of codimension $d=\dim\ker(1+F+F^2)$, with $F$ residue Frobenius. As in [five.md](five.md), $d=1$ if $3\nmid l$ and $d=2$ otherwise. The pure inner anti-invariant part is exactly $\mathcal U_{m+4}^-$. Thus with $D=\mathscr D(C)^-$,
$$
    \Pi\subset fD+gD,\qquad gD\subset L,\qquad
    P=X=0,\qquad z_f=d,\quad z_g=0.
$$
The pure middle dimension is $(e-1)l/2+d$ and $\dim D=(e+1)l/2+1$. Since the descended inner condition has dimension $el+1$, subtracting the first kernel dimensions yields
$$
         d_E=(e+1)l/2,\qquad d_B=(3e+1)l/2,
                     \qquad \Delta=d_B-d_E-el=0 .
$$
In particular $e=2187,l=1$ has $d_E=1094,d_B=3281,z_f=1$. Its adjusted elliptic contribution is $1/2$. Taking $l=3$ kills the unramified local character and gives $d_E=3282,d_B=9843,z_f=2$. The middle projection kills $\alpha,\beta$ by the common tail on both plane axes and scalar isotropy, and $g\beta,f\beta$ occur purely. A choice $h_{\rm mixed}=0$ on this summand for the mixed row is locally valid. The hypothesis on completing every $gD$ change in $\texttt{aone.tex:904–907}$ holds here with zero middle. No new $g$ deficit has to be handled by the terminal points.

Consequently arbitrary numbers of these supplementary copies can lower $p-z$ along the $f$ axis with no excess. The section map for the global graph must still have the necessary independent old $f$ inputs to surject onto these $z_f$ directions. The lemma does not create those inputs, establish the remaining global graph hypotheses or prove the prime-value or finiteness assumptions.
