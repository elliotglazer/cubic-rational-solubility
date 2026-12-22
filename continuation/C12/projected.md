# C12. Killing the extra projected test by the original line geometry

Continue [relative.md](relative.md) on the same final twist. This note replaces (19) by a weaker projected condition including the extra $b_0r$ case in [C25/variation.md](../C25/variation.md) §6. It also explains a stronger utility of the projected pairing for the last lower comparison. The arithmetic hypothesis controlling **new** classes is still open.

## 1. The projected obstruction

Keep the fixed two actual elliptic cochains $R_E$ and the local $R_{W,w}$ of (15). Take $R_W^0$ as in relative.md §3, with $p(R_E,R_W^0)=\eta$ pointwise. For $Y\in S_P$ put
$$
 \Phi(Y)=\mathfrak t\left(
   \beta((\partial R_W^0/\lambda)\cup Y),\
   \left(\beta(((R_W^0-R_{W,w})/\lambda)\cup Y)\right)_w\right).       \tag{31}
$$
This is defined by paper/mastersetup.tex, “The trace convention,” since the first arguments lie in $P$. It is independent of the cochain lift with the stated $p$-image by the trace rule. Differences between allowed local lifts are bottom inclusions of
$$
             L_w=\mathcal K_w(W)\cap H^1(K_w,P),
$$
which annihilate $\operatorname{pr}_P\mathcal K_w(W)$, giving the other independence. On $\operatorname{pr}_P S$ this is the $X_W$ primary row up to the common unit, by relative.md §3. In particular it vanishes on $\operatorname{pr}_P U$ and $\psi r$.

Suppose $\Phi$ vanishes on **all** $S_P^+$. Then
$$
 X_W\in\operatorname{rad}S,\qquad
 X_W\text{ globally Kummer }\Longrightarrow
          d^\epsilon\in e\cdot S^-                                 \tag{32}
$$
for the scalar $d$ of (18), with the fixed $R_E$ and any actual global mixed lift. For the first assertion use the preceding paragraph and orthogonality of opposite signs. For the second take such an actual lift $R_W$ and choose $R_W^0=R_W+\lambda d e$. This global lift is a cocycle, whether or not $de$ is an actual first Kummer. Write $p_w=(R_W^0-R_{W,w})/\lambda$. Then $d_we-p_w$ is a local first Kummer, by bottom exactness. Now (31) is the sum of the cups of $p_w$ with $Y$. By the Poitou–Tate argument of (17), its vanishing on $S_P^+$ means that the sign-minus part of the tuple $p_w$ can be supplied globally modulo the $L_w$. Subtract this global sign-minus $P$-class from $d^\epsilon e$ to obtain a first Selmer, proving (32). In particular (32) does **not** require that all projected tests lift to first Selmers.

## 2. The extra class

Under the geometric construction of support.md, including the choices of §3 below at the original old places, one has
$$
           b_0r\in S_P\quad\Longrightarrow\quad \Phi(b_0r)=0.          \tag{33}
$$
The same holds with $\gamma t$ in place of $b_0r$. Indeed $-b_0r-\gamma t=\operatorname{pr}_P D_W e$ is a projected torsion class. It suffices to prove the assertion for $Y=\gamma t$.

On the original residual lattice take the middle vector $t_0=(0,0,1)$ and the line cocycle
$$
                Y_*(g)=\gamma(g)t_0-\tfrac12\gamma(g)^2 z .
$$
Work over the preliminary cyclotomic field, where the line group acts by rotations. This is a cocycle by $g t_0=t_0-\gamma(g)z$. Both it and $\eta$ lie in $z^\perp$, with perpendicular middles, so
$\beta(\eta\cup Y_*)=0$ identically, including the transport. There is an additional property on every line stabilizer:
$$
          \beta(L_0-\ell,Y_*(g))=0 \quad\text{whenever }g\ell=\ell .  \tag{34}
$$
If $\gamma(g)=0$ this is immediate. Otherwise a fixed label under the rotation must be in the $12$ grid by paper/definitepair.tex, equations definitepair:labels and definitepair:rotations. A difference from $L_0=\ell_{12}(0,0)$ in that grid has middle supported on the first two coordinates and has zero top, which proves (34). This check replaces the prime-to-three stabilizer condition used for a different test in paper/negativerank.tex.

## 3. The geometric trace

Use paper/negativerank.tex, paragraph “Cochain comparison,” with $Y_*$ as test and the finite primitive $\mathcal P=0$. We give the comparison explicitly. On the **untwisted** original system choose a continuous cochain $n$ lifting $\eta$ through two layers and a global two-cochain $R_0$ with
$$
                 \partial R_0=\beta((\partial n/\lambda)\cup Y_*).
$$
This is possible by degree-three vanishing over the number field containing $\zeta$. These are fixed before the twist or the auxiliary extensions are chosen. With any scalar twist cocycle $\phi$, the change to the right side is $\phi\cup\beta(\eta\cup Y_*)=0$, so the same $R_0$ works. For local actual geometric lifts $n_w$ the invariant to sum, up to the common sign, is that of
$$
                    R_0-\beta(((n-n_w)/\lambda)\cup Y_*).            \tag{35}
$$
By the geometric construction in paper/basejoint.tex the expression over the direction cover is unramified on the nonboundary open. A change by a coboundary alters it by a coboundary, and a change of frame contributes zero by perpendicularity. At the divisor of a line $\ell$ the geometric lift is the twisted differential of a lift of $L_0-\ell$, by reduction to that line as in basejoint.tex. The only possibly ramified term of (35) is then a scalar cup of $\phi$ with the character (34), hence zero. Thus purity and corestriction through the direction cover and the cyclotomic extension give a Brauer class on the original surface.

Include the ramification of all fixed cochain data, all possible nonzero evaluations of this transferred class, and all original bad places in the initial finite old set of support.md. The sum of (35) at these places, over both directions and their cyclotomic completions, is zero by Brauer–Manin orthogonality. On later copying of the prescribed local fields this sum is multiplied by the common extension degree. The geometric lifts remain available at the new scalar by the local twist identification. This argument uses the two geometric direction data, not independent local points on the neighboring factors.


## 4. Comparing (35) with (31)

A representative of $(R_E,R_W^0)$ in the common lattice through length two exists pointwise because its upper is in $Q^\perp=T_0/\lambda T'$. Project to the original lattice to obtain a cochain $n'$ reducing to $\eta$, by the definition of $p$. At an original old place take the actual geometric common lift through length two, obtained by dividing its common cobounding point once more. It projects on the original lattice to an $n_w$ of (35), and on the neighbor to a pair of elliptic and mixed length-two lifts. Their upper is $X$ after the local identifications. At a good place of unramified twist take an unramified common lift instead. At a new ramified place use the local common representative of result.md §3, dividing the point once more.

The differential of the global common cochain and its differences from all these local common cochains lie in $\lambda T_0$ because the common first reductions agree. Dividing by $\lambda$, the two projections to $M,M'$ consequently have equal middle classes and no top in the respective flags. Pairing on the original side with $Y_*$ therefore agrees on cochains with pairing on the neighbor with $\gamma t$. In particular their global primitives can be taken equal. Replacing the fixed lift $n$ by $n'$ in the geometric formula changes its primitive by the cup of $(n'-n)/\lambda$ with $Y_*$, exactly canceling the corresponding local change.

The local mixed lift from this argument need not itself be the $R_{W,w}$ used in (31) because the global elliptic representatives are fixed. But the comparison of relative.md §1 changes that mixed lift only by a **bottom Kummer** whose $e$-projection cancels the elliptic discrepancy. At an original old place the discrepancy is a multiple of $\tau$, canceled specifically by a multiple of $D_W e$. This Kummer need not be pure $e$. Its cup with the test requires the check in the next paragraph.

For $Y=\gamma t$ the contraction of $D_W e=\tau e-b_0r-\gamma t$ with $Y$ gives $-\gamma\cup\gamma$, which is a coboundary. Thus this correction changes no invariant. At a good unramified place all corrections can be taken unramified and the invariant is zero. At a new ramified place either $\gamma=0$, giving zero local test, or the first two rotation coordinates vanish by (5)–(6), since their sum and difference vanish. In the latter case $\eta=0,\ X=0$ as local cocycles: both elliptic torsion multiples are zero and the $12$ label is fixed. Take the zero local common lift here. The elliptic bottom corrections lie in $\langle\tau\rangle$ since $\psi=0$, so use $D_W e$ as at the original places. This proves the required comparison at every place. In particular no assertion of pure-$e$ local availability is used.

Finally at the extra good places the original (35) has zero invariant. For an unramified twist this is the usual unramified calculation. At a ramified twist with $\gamma=0$ the test vanishes, and with $\gamma\ne0$ the common lift was chosen zero. The fixed cochains $n,R_0$ and $Y_*$ are unramified there in either case. Hence the zero sum of §3 proves (33). The argument persists after C25/variation.md §4: the continued ratio again differs only by simultaneous translation at the seed places, and every new ramified place has $\psi=b_0=0$.

## 5. The resulting test

In the setup above, under finite mixed $\mathrm{Sha}(W/K)[3^\infty]$, a sufficient stopping test is
$$
 \begin{gathered}
 S_P^+\subset \operatorname{pr}_P U+\langle\psi r,b_0 r\rangle,\qquad
              \dim(\operatorname{rad} S/U)\le1,\qquad
                           e\cdot S^-\subset D_0^\epsilon .            \tag{36}
 \end{gathered}
$$
Indeed (31)–(33) give (32). The rank condition puts $X_W$ in the actual image by the two-sign argument of gluing.md §3. The second part of (32) then removes the remaining scalar discrepancy modulo the globally known $D_0$, proving (13). No elliptic rank or elliptic Sha statement enters.

In particular if the full rotation and common-kernel hypotheses of C25/variation.md §6 hold and its seed and elimination probes are used, (31) vanishes on **all positive projected tests with coefficients in the space $H'$ there**. This includes the potentially extra $b_0r$. No conclusion on a projected test with genuinely new coefficients follows from these arguments alone.
