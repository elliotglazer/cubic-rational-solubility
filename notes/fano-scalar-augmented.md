# Augmented observables for the scalar rotation

22 December 2026. Proof for audit. This is a direct specialization of **fano-quadratic-tower** (QT), using the projected reciprocity argument of **fano-scalar-odd-jets** (OJ). It supersedes much of **fano-scalar-even-jets** for purposes of the augmented system. In particular no trace computation or Bockstein choice is needed, and there is no forced correction on the coefficient of order $m$.

## 1. Outcome

Assume the independent scalar line group $G=I\times\langle x\rangle$ with $I=\langle z\rangle$ of **fano-scalar** §1. Use $V=\mathbf F_3\oplus M$ with affine transport
$$
                 g(1,w)=(1,\rho_g w+\eta_g)
$$
and write $\mathcal V=V\chi$. References are actual scalar inertias with an affine spanning family of centres, as in QT §6. All scalar supports have trivial line action; one may use inert references over the sign field since only their split-line property is used. Suppose we have reached the shifted comparison (QT (9)), with $\Delta$ of QT §3 inflated from $G$. Use the same hypotheses about the old cohomology projections, the two-layer affine frame, the full-precision lifts at pointed places, and the projected leading inverse as in QT and **fano-jet-affine** (JA).

For **even** $m$ the inflated $\Delta$ has zero class, including the adjoint-symmetry requirement. Indeed $x$ acts by $-1$ on $M'=(\lambda^mT/\lambda^{m+1}T)^*$ and trivially on $V$, so the cohomology vanishes by restriction–transfer or averaging over the central involution.

For **odd** $m\ge3$ the projected terminal norm construction below detects the entire cohomology class of $\Delta$ at degree $2m-2$. This is strictly higher than the bound $2m-3$ on all earlier lifting equations. The resulting functionals can be realized by disjoint paths while preserving the degree-$2m-1$ symbols from JA on other paths. This is a leading-symbol assertion, using QT's reduction of augmented tests as an input. It includes the case where the translation part of $\Delta$ is present and its matrix part is zero. The initial $m=1$ observables require the separate base construction.

## 2. The norm detects every class

Write $M'\simeq M$ by $\beta$ when $m$ is odd. Set $N=\rho_z-1$ and $\mathfrak n=1+z+z^2$ in $\mathbf F_3[I]$. We have $N^2=0$, $N\eta_z=0$, and $\eta_z\notin NM$. Thus $\mathfrak n$ acts by zero on $M,V$, their duals and all sign twists. Moreover
$$
       V\simeq(\mathbf F_3[I]/(\mathfrak n))^3
$$
as an $I$-module: $z-1$ has square zero and rank three on the six columns. Given a cocycle $\Delta\in Z^1(G,\operatorname{Hom}(V,M))$, the expression
$$
        T_\Delta=\Delta_z\,V(z)+\Delta_{z^2}\,V(z^2)              \tag{1}
$$
is the upper-right block of the norm on the extension of $V$ by $M$ with matrices
$$
             \begin{pmatrix}\rho_g&\Delta_g V(g)\\0&V(g)\end{pmatrix}.
$$
If zero, this extension is an extension of modules over $\mathbf F_3[I]/(\mathfrak n)$. Its quotient is free, so it splits. Conversely a split extension has zero norm. Restriction–transfer gives the same conclusion on $G$.

We must check the symmetry condition in QT §5. Suppose the matrix part of $\Delta$ is self-adjoint, and write its coboundary using a possibly nonsymmetric matrix. Its skew part $P$ commutes with $I$. Then $P\eta_z\in\ker N$ and $\beta(P\eta_z,\eta_z)=0$. Since $\ker N=NM\oplus\langle\eta_z\rangle$ with $\eta_z$ nonisotropic, $P\eta_z\in NM$. Consequently the extra translation column from the skew part is a coboundary in $M$. A correction of the constant column produces a trivialization with self-adjoint matrix. This proves that (1) is injective on the required cohomology, with no additional $P\eta$ case.

## 3. Exact polarization identity

Keep the notation $\mathbb B,\mathbb C,b',D^\flat,F^\flat$ of QT §§7–8. Let $Z$ be a homogeneous cocycle change of a full lift $W$. Consider the terms linear in $Z$. On the local side, subtracting
$$
                \tfrac12\partial[\mathbb B_0(W_{01},Z_{01})]
$$
from those terms gives exactly
$$
  \mathbb B_0(W_{01},Z_{12})+b'_{01} Z_{12}
       +K_{012},\qquad
  K_{012}=-\tfrac12\mathbb C_{01}(W_{12}-a_{12},Z_{12}).          \tag{2}
$$
In fact the differential being subtracted before the factor $1/2$ is
$$
       \mathbb C_{01}(W_{12},Z_{12})
          -\mathbb B_0(W_{01}, Z_{12})+\mathbb B_0(Z_{01},W_{12}).
$$
Thus in particular $K$ cannot see the top layer of $Z$, since $W-a$ begins with $\lambda$. The linear change in $D^\flat$ is
$$
             (\mathbb C\cup X+\partial b')\cup Z+\partial K,     \tag{3}
$$
with the matrix slot of the first summand interpreted as $\mathbb C_{01}(X_{12},Z_{23})$. This follows by taking the differential of (2), or directly from QT (9). When $Z=\partial r$ locally, (2) modulo a coboundary is
$$
                  (\mathbb C\cup W+\partial b')r+K .             \tag{4}
$$
For example $\partial[\mathbb B_0(W_{01},r_1)]=\mathbb C_{01}(W_{12},r_2)-\mathbb B_0(W_{01},\partial r_{12})$. The quadratic-in-$Z$ part for a coboundary $Z$ is $\tfrac12\mathbb C_{01}(\partial r_{12},r_2)$ modulo a coboundary. These identities hold also if $\mathbb B$ has a large invariant part. One should apply them before estimating degrees.

For (3) at the mixed highest order, put $s=m-1$, and take a balanced source $Z$ at order $s$ and an affine input $B=(\alpha,w)$ at order one from a disjoint block. Only one precision after $\lambda^s$ is available against $\mathbb C$ of level $m+1$. The action on the two slots may therefore be written in dual numbers as
$$
  R_\epsilon(g)=(1+\epsilon\alpha_g)\rho_g,\quad
  g\epsilon=\chi_g\epsilon,\quad
  X_B=\eta+\epsilon(\alpha\eta-w).
$$
Here $\alpha\eta$ is pointwise, and $s$ is even. The term of $\partial b'$ uses $u_B=u+\epsilon\alpha u$ by the scalar normalization in QT. The pairing of two dual-number slots from $\mathbb C$ is
$$
            \beta(D_g x,v)-\beta(D_g r,y),
       \qquad (x,r),(y,v)\in M+\epsilon M,
$$
where $D_g=\mathbb C_{\rm top,g}$ via $\beta$. A lower digit of any old cochain cannot enter this mixed term: it consumes the extra order without adding the first-block label. Since $\partial u=-D\cup\eta$, direct expansion yields
$$
         D\cup X_B+\partial_\epsilon u_B=-\epsilon\,\Delta\cup B,
         \qquad \Delta_g(a,w)=D_gw+a(u_g-D_g\eta_g).             \tag{5}
$$
For example the coefficient at $(g,h)$ on the left after cancellation is $-D_g\chi_g\rho_g w_h-\chi_g\alpha_h u_g$, exactly the right side. One uses $\partial(\alpha u)=-\chi_g\alpha_h u_g-\alpha_g\rho_g u_h+\alpha_{gh}(\partial u)_{g,h}$, with the obvious pointwise notation.

Consequently the global mixed term after removing the global $\partial K$ in (3) is, up to one fixed nonzero normalization,
$$
                        \beta((\Delta\cup B)\cup Z).            \tag{6}
$$
On the protected places the leading local relative term after (4) is exactly the same formula with the chosen local trivialization $r$ of $Z$ replacing $Z$. There is **no requirement to choose a next-layer primitive of $Z$**. Indeed the coefficient in (5) kills that layer, and $K$ sees only $Z$ through order $s$. An arbitrary cochain lift in the extra layer can be used in the computation. For clarity, the identity (3) can also be checked before eliminating the extra layer by using a cocycle lift satisfying the mixed differential $\partial Z_1=-\alpha\cup Z$, which exists by OJ §3. The resulting expression is visibly independent of $Z_1$ on both the global and local sides. This explains exactly why corrections through that layer do not require any interpolation of further ordinary local conditions.

## 4. Degree bounds in the inflated case

We record the degree argument to specify which terms the polarization calculation must cover. The earlier orders after $\eta$ cost at most $2i-1$ labels at order $i$, with top terms pure sources carrying the chosen local frame primitives, as in JA §6 and **fano-probe** §3. In (3) the coefficient $\mathbb C\cup X+\partial b'$ kills grade $m$ and uses at most one additional scalar change against grade $s=m-1$. The same holds for $K$ after the displayed global adjustment. The two positive orders contributing to degree $2m-2$ must therefore sum to $m$: they are maximal sources. One of them can be the scalar first input in (2)–(5). For $i,j\ge2$ the cross term is directly the projected trilinear cup with $D$ between the two maximal sources, plus the local trivializations. Equivalently apply (2) to the higher of the two slots, using the actual tensor sign induced by $\lambda^\dagger=-\lambda$. Its unit and sign will not matter as those terms vanish below. A single order-$s$ term without a second positive input costs at most $2m-3$, and a term with one more order lost costs less. Pure scalar terms in QT (9) after the indicated simplification do not have greater degree, since each varying scalar costs a precision. More explicitly at the top degree all terms with a positive order-$s$ input have just been computed by (2)–(5); in the remaining global terms containing two other positive-order slots one has the count $2i-1+2j-1\le2m-2$, with equality only when $i+j=m$ and no further varying scalar. A scalar variation with no positive variable slot uses at most $m$ labels by the same level bound, strictly less than $2m-2$ for $m\ge3$.

At ordinary scalar sites $D,u$ vanish on the local group over the sign field when the discrepancy is inflated, choosing $u$ itself inflated as a cochain, and $\eta=0$. Thus the level of $\mathbb C$ there is at most $m$. After restricting to the sign field, write the local lift as $W=d r$ and take the representatives from QT by integration by parts. A coefficient of order $i$ of $r$ costs at most $2i$ labels at an old scalar site: the apparent larger number from order $i+1$ of $X$ is absent on inertia since the leading source has no such old ramification. The total allowed orders of the two centres add to at most $m-2$ because $d r$ costs an extra order. At a variable scalar site one can exclude its own label from this bound, and add one afterwards, by the same reasoning with fresh inertia. Thus the degree here is at most $2m-3$. This also applies at inert sites by restriction and division by two. At a protected site the local transport and coboundary formula (4) gives the relative term stated above, because the leading positive-order local variables are the primitives of the same projected sources. All these calculations use filtered linear extensions of the global primitive and local invariants as in FP §6; terms at the maximal degree considered in (6) are true residual cocycles with the displayed relative primitives.

## 5. Detection by two arms

Use the ordinary long arm $Q_1,P_1,\dots,P_{s-1},Q_s$ of OJ, with its seed and triple templates. Choose a balanced probe $p$ of nonzero squared sum at $Q_s$. Introduce a separate terminal block $H$ of a single reference type, with ordinary paired diagonal graph and a chosen centre $w$. Use physical weights $b$ constant on duplicates and with **nonzero sum**. The activation counts in the whole block are still multiples of three. In particular the scalar twist and every continued class are balanced. Unlike the seed at $Q_1$, this terminal block has no displacement: its actual affine residues are all $r_w=(1,w)$. Use one such path per desired coefficient, with independent copies, introducing all terminal blocks last.

The only special Frobenius choice is OJ (3) at $H$ with powers $b_i$: $\gamma$ lifts $z$ with zero readings on previous regular sources, $\delta$ is the $p$-weighted product of earlier tame inertias at the distinguished vertices of $Q_s$, and the word is $[\gamma,\delta][\gamma^2,\delta]$. Every additional raw cross entry lies in the ideal of $\mathfrak n$. Therefore the projected systems are unchanged and the regular source construction, projected inverse and triple calculations of OJ §§2–3 apply literally. In particular all projected triple transmissions with any $H$ vanish, including at the grade-two transition with affine tensor. A maximal source cannot have a nonconstant $p$ reading at $Q_s$ without traversing all $s$ stages from the grade-one seed, and the resulting value
$$
                      d=Z(\delta)
$$
is any prescribed spanning difference up to a nonzero common factor.

To evaluate (6), take the newest source as reading slot by projected reciprocity, with its indicated old trivializations. For example, with $B$ at $H$, take a primitive of the contraction of $\Delta$ with $Z$ in $V^\vee$. The local-global injection and reciprocity arguments are exactly OJ §3, using that $\Delta$ vanishes on every variable support. The terms at old sites cancel against the chosen local primitives: the difference of the global primitive and the primitive from the source trivialization is locally a cocycle and the remaining source is locally exact. On the new reading block the result is the sum of the unramified primitive readings paired with the tame residues. Baseline readings cancel by balance, and ordinary commutators of earlier private inertias give zero as $\Delta$ vanishes there. The norm interaction is the only surviving term.

In detail, the change of a primitive for the contraction of $Z\cup\Delta$ on $[\gamma,\delta]$ is $(\gamma-1)L(\delta)$ plus $\pm\beta(\rho_\gamma d,\Delta_\gamma(-))$, using $Z(\gamma)=0$, $\Delta_\delta=0$. In the sum of the two commutators the terms on $L(\delta)$ disappear by $\mathfrak n=0$ on the dual. Thus, up to the same nonzero constant and the sum of $b$, the response is
$$
       \beta(zd,\Delta_z r_w)+\beta(z^2d,\Delta_{z^2} r_w)
               =-\beta(d,T_\Delta r_w).                         \tag{7}
$$
The identity uses $\rho_g^{-1}\Delta_g=-\Delta_{g^{-1}} V(g^{-1})$. Nothing discards the first column of $\Delta$: the physical weights on $H$ deliberately have nonzero sum.

All other order splits have no contribution from this link. Indeed the earlier source must have nonzero reading on $\delta$, hence its order is at least $s$. This rules out both orders being at least two. When the first-order affine source is instead on $Q_s$ or elsewhere earlier, its $\delta$ reading vanishes by balance or disjointness. The argument uses only the projected primitive paired with the newest source, not an unbalanced primitive over the splitting field. The complete degree-$2m-2$ symbols are therefore the disjoint path monomials (7). By spanning in both $d$ and $r_w$, their common kernel is exactly (1).

The result uses the entire affine input at $H$ and the weighted, purely linear input at $Q_s$. It is unnecessary to require an additional oriented scalar support with Frobenius $z$, which would be inadmissible for a scalar rotation.

## 6. Interface with other paths

When paths for arbitrary moving tests at degree $2m-1$ are present, the projected transmission templates of JA are untouched because the new raw symbols are zero in the modules used there and the projected triples involving a norm endpoint are zero. In a character with no nonzero degree-$2m-1$ symbol one may therefore use the shifted functional. On the inputs of (7) the symbols of any other templates between disjoint arms are zero by projected reciprocity. Lower-order (through $m-1$) coordinates cost at most $2m-3$ labels, exactly as required for the ordinary box argument. For a list of lower *pure* observables one still has to use QT's bookkeeping to ensure the corresponding bound. This note does not assume that all lower observables are automatically preserved by the terminal change.

If $\Delta$ is nonzero on $G_L$ instead, replacing the norm commutator by $[h,\delta]$ for $h\in G_L$ with prescribed $\Delta_h$ gives the familiar symbol $\beta(d,\Delta_h r_w)$ in exactly the same projected arithmetic calculation. In that case the separate estimates at ordinary **old** scalar sites require care, since $D,u$ need not vanish there. The conclusion proved here at degree $2m-2$ concerns the **inflated** discrepancy.

