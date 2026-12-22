# C10. First and primary stopping bounds with both signs

Use the two-sign $H_3$ setting of notes/h3-twosigns §§1–2 and C26/pair.md, retaining disjointness from the degree-108 line field. Use the signed lattice whose first residual group is $M=J[\lambda]$, the opposite residual group $M'=M\chi$, and the orthogonal flag
$$
       U\subset V=U^\perp\subset M .
$$
Here $U$ has basis $u=w_1,z=(w_2-w_3)/2$ on reduction, and $w_1+w_2+w_3=0$ there. The characters on $U$ are $\chi\sigma,\chi$, the middle is $\sigma$ and the upper is dual to $U$. Indeed the three upper readings $\psi,\psi+\alpha,\psi-\alpha$ transform by minus interchange under $\sigma$, and the middle vector $q_C=(w_1+w_2+w_3)/\lambda$ gains the cyclotomic sign. Throughout, assume a single scalar with the actual mark in the first Selmer.

Write $A=\operatorname{Sel}(M), B=\operatorname{Sel}(M')$ and $A_T,B_T$ for the *projected local-condition Selmers* on the corresponding upper modules. Write $A_U,B_U$ for the inverse local-condition Selmers on the lower modules. Let $R_A,R_B$ denote the primary radicals for the two length-two lifting pairings. Consider a set $\mathcal P$ of places, each a completion $\mathbf Q_p$, for active split poles $p$ of result.md §4 with normalized scalar $t=0$. Put $h=\#\mathcal P$. In the numerator branch let $j$ be the number of selected cyclotomic completions $\mathbf Q_3(\zeta)$ with $t=\pm\psi$ as in wild.md, otherwise take $j=0$.

**Bounds.** With the lattice and local computations in stopping.md and wild.md one has
$$
             \dim A+\dim B\ \ge\ 2+2h+6j,\qquad
             \dim R_A+\dim R_B\ \ge\ 2h.                         \tag{1}
$$
The first bound remains valid adding two for each additional split pole with $t=-\alpha$. There is no restriction on the remaining local conditions. These are bounds for the actual fivefold, not for a separated product.

## 1. Lower systems

The residual maps from the product of the two exchanged primitive pure elliptic axes identify its first modules with $U,U\chi$, since the reductions of those axes form a basis. The product has its own principal polarization (with permutation of the factors). Denote its two first Kummer systems on these modules by $L^0_A,L^0_B$. Functoriality puts these inside the inverse systems $L^U_A,L^U_B$ of the fivefold. The two product systems are exact duals under their product pairing. In particular if $e_A,e_B$ are their global Greenberg–Wiles differences then $e_A+e_B=0$. Comparing this pairing with the actual pairing between bottom and top on the fivefold is unnecessary.

At a pole in $\mathcal P$, choose the ordering so that $\psi=\alpha$. The three pure first digits are $-\alpha,-\alpha,0$ in order. For the third axis the first Kummer condition is unramified, and for the other two it is the line of $\alpha$, by torsion and the local dimensions. Thus on the lower plane the product condition is
$$
          \langle \alpha w_2, u_0 w_3\rangle
$$
with $u_0$ unramified. The inverse condition is exactly
$$
          \langle \alpha w_1,\alpha w_2,u_0 w_3\rangle.           \tag{2}
$$
Indeed the three displayed vectors are independent and the dimension is three by stopping.md. The other orientation interchanges the last two axes. Both signs agree at these places. At the optional $t=-\alpha$ poles the inverse dimension is again three and the product dimension two. At a selected cyclotomic place at three these dimensions are seven and four respectively by wild.md. Write $d_A,d_B$ for the sums of the local excesses of the inverse over the product systems, on each side. In particular $d_A,d_B\ge h+3j$.

The lower groups inject globally into the first Selmers. Indeed $H^0(M/U)=0$ by the characters. For the opposite module the only possible upper invariant is on one line, and is displaced in the middle by the full two-dimensional positive displacement. No middle invariant remains by independence of signs. Thus $H^0(M'/U\chi)=0$ as well. Applying Greenberg–Wiles to the lower systems, using orthogonality to the projected opposite upper systems, gives
$$
       \dim A_U=\dim B_T+e_A+d_A,\qquad
       \dim B_U=\dim A_T+e_B+d_B.
$$
The mark provides a nonzero element both of $A_T$ and of $A/A_U$. This proves the first bound.

## 2. A subspace that survives the primary pairing

Let $G_A,G_B$ be the lower Selmers with product conditions at every place outside $\mathcal P$ and with the full inverse conditions on $\mathcal P$. These inject as above; the dual conditions contain the corresponding projected upper systems because the original lower conditions have only been shrunk. Hence
$$
          \dim G_A\ge\dim B_T+e_A+h,\qquad
          \dim G_B\ge\dim A_T+e_B+h.                            \tag{3}
$$
We show that $G_A$ annihilates the kernel of the map $A\to A_T$ in the primary pairing, and likewise on the opposite side.

First note a local fact at each place of $\mathcal P$. The action on the first kernel factors through cyclic inertia of order three with nonzero displacement and trivial Frobenius in a suitable splitting, by stopping.md. Its invariant space on $M$ has dimension three: the two fixed lower vectors and one upper direction with middle chosen to cancel its skew displacement. The local first Kummer dimension is thus three. Its upper image has dimension one. The local image of (2) in $H^1(M)$ has dimension two, since the kernel from $H^0(M/U)$ has dimension one: the invariant middle and one invariant upper give $\dim H^0(M/U)=2$, and $\dim M^G-\dim U^G=1$. Thus every zero-top local Kummer is cohomologous to a lower cocycle. In particular, when represented by a cocycle on $V$, its middle component is a multiple of $\alpha$, because that is the middle component of any coboundary on $M$ at this place.

Now take $x\in G_A$ represented on $U$, and $y\in A$ of zero top represented on $V$. Lift $x$ to a length-two cochain $X$ on the pair lattice, included in the fivefold. Its differential divided by $\lambda$ lies in $U\chi$, so the cup with $y$ is identically zero. In the usual cochain formula for the primary obstruction (notes/h3-twosigns §3) one can therefore take the global primitive to be zero. The only contributions are the local differences between a Kummer lift and $X$, divided by $\lambda$, cupped with $y$.

Outside $\mathcal P$, use a local pair Kummer lift, matching the first cocycle literally by adjusting by a lifted pair coboundary. The difference after division is still lower, hence pairs trivially with $y$. At a pole use the three actual axis Kummer lifts in (2). The first values on $U$ match literally because $U$ is locally trivial. The difference lies in the saturated pure lattice $C=\langle w_1,w_2,w_3,q_C\rangle$, and its division by $\lambda$ reduces into $V\chi$. Its middle coordinate is a multiple of $\alpha$: the only term that can introduce $q_C$ is replacing $w_1$ by $\lambda q_C-w_2-w_3$, and its first coefficient is a multiple of $\alpha$. Thus the local pairing is a multiple of $\alpha\cup\alpha$, zero in cohomology. This proves the asserted annihilation. The same proof with both signs changed applies to $G_B$.

At most $\dim A_T$ dimensions of $G_A$ can now fail to lie in $R_A$, and similarly on the other side. Summing (3) proves the second bound of (1).

## 3. Application to the rank construction

In C26/pair.md as written each active rational pole supplies $2nd$ places in $\mathcal P$, and in the numerator branch $j=2n$. Hence the sums in (1) are at least
$$
           2+4nd\,\#\{\text{active poles}\}+12n,
                       \qquad 4nd\,\#\{\text{active poles}\},
$$
respectively, in the numerator branch. At least one active pole exists there since $q$ is a unit at three, all other possible prime valuations of $q$ not divisible by three are active poles by the residual restrictions, and $\alpha\ne0$. If instead the two local scalar values in a pair at a pole are $0,-\alpha$, the first bound is unchanged, and the stated primary contribution of that pole is halved. The construction gives a lower bound four on the total free rank and, at fresh scalar inertia, only one torsion Kummer dimension from the two invariant spaces of dimensions zero and one. Consequently these rank lower bounds cannot force a dimension stop at first or primary level. This does not prevent a later stop or a criterion targeting just the marked class.

## 4. Keeping an inert local extension and using the other pole scalar

The same bounds use any completion of degree prime to three over an active split pole, counted once. All the local inputs in stopping.md persist there. This matters for the modification suggested by C26 after writing pair.md. Taking one completion of degree $nd$ above each active rational pole, followed by the split last quadratic step, removes the factor $nd$ from that pole count. The numerical bounds in §3 concern the fully split choice as written.

Here is the exact change in the primary estimate when the second scalar is used. Let $\mathcal P_0,\mathcal P_-$ denote the sets of selected poles with scalars $0,-\alpha$, respectively, and put $h_i=\#\mathcal P_i$. Let $r_A,r_B$ be the ranks of the middle localization maps at $\mathcal P_-$ on the zero-top first Selmers. These maps are well defined after choosing global lifts to $V,V\chi$. On the opposite side there can be an ambiguity from global invariant top vectors. One may take the ranks on **all** these lifts for a choice-free bound. In both signs each local target is the line of $\alpha$, by the local argument of §2, which applies to both scalars. Then
$$
     \dim R_A+\dim R_B
           \ \ge\ 2(h_0+h_-)-r_A-r_B .                            \tag{5}
$$

Indeed work where $\psi=\alpha$, so the exceptional axis is $w_3$. At $t=-\alpha$ the pure first digits are $\alpha,\alpha,-\alpha$. The product condition is $\alpha U$, of dimension two. The full inverse condition adds $u_0w_3$ where $u_0$ is unramified. The following verifies this last assertion and the required correction. The inertia-fixed part of the full integral Tate lattice has rank one over the Eisenstein ring. In fact the pure characters are all ramified, and the two mixed inertia lines have digits $0,\alpha$ and inertia order dividing three by stopping.md. Take a primitive invariant vector $v$. The reduction of the unramified cocycle with Frobenius value $v$ is locally Kummer. Such a compatible cocycle exists by unramified cohomology on the inertia invariants, and all integral Tate-module classes at a finite place of residue characteristic different from three are completed point classes: the Tate module of the local Weil–Châtelet group vanishes by local duality and the finite three-primary part of the local point group. The first reduction is a nonzero unramified class because the Frobenius of stopping.md acts trivially on the residual group. It has zero top by the one-dimensional ramified upper condition, and an inertia-fixed vector of $V$ lies in $U$. Pairing with the local upper of the mark now forces the reduction to lie on $w_3$, by local duality. Rescale $v$ to give precisely that reduction.

Write $e=(v-w_3)/\lambda$. It reduces into $V$: indeed the invariant $v$ is orthogonal to all three ramified pure axes, and the pairings of $w_3$ with those axes are divisible by three. For an inertia generator $c$ with $\alpha(c)=1$,
$$
                    (c-1)\bar e=-m_3(c)w_3\ne0.
$$
Thus the middle component of $\bar e$ is nonzero. For comparison with the lifted pair cochain of §2 the extra unramified class therefore contributes a nonzero multiple of $u_0$ in the middle of the divided difference. For the two product directions it contributes zero. This calculation holds for any choice of the global pair lift since changing it changes the divided difference only in $U$. The relevant Frobenius is trivial modulo $\lambda^2$, so the chosen unramified lift really has the claimed constant second digit on powers of Frobenius.

Use the modified lower systems as in §2, now retaining the full inverse at both sets. The primary pairing on their images against zero-top classes factors through exactly the indicated middle localizations at $\mathcal P_-$, by the same compact-support comparison. In the count following (3) one loses at most $r_A,r_B$ additional dimensions. This proves (5). In particular the adverse bound from a $t=0$ pole has no unconditional counterpart of the same strength at $t=-\alpha$, since the latter can see middle ramification already in the primary pairing.

## 5. The secondary contribution at a zero-scalar pole

Here is a more precise formula under an explicit global lifting hypothesis. Use only $\mathcal P_0$ as the poles in the enlarged lower groups of §2; use the exchanged pair elsewhere. Order locally so that $\psi=\alpha$ and the unramified third axis is $w_3$. Normalize inertia at a selected place by $\alpha(c)=1$, and choose a Frobenius $f$ as in stopping.md. The latter proof gives
$$
             f=\rho I\pmod{\lambda^3 T},\quad
             \rho\equiv 1+\lambda^2 R\bmod\lambda^3,
           \qquad R=(\#\kappa_v-1)/3\bmod3 .
$$
For the last equality use $\rho\bar\rho=\#\kappa_v$, as in raylift.md. Use the same Frobenius convention throughout. At a completion of degree prime to three over $\mathbf Q_p$, $R=0$ precisely when $p\equiv1\bmod9$.

For $x\in G_A$ write $x_v=x_v^0+e_v\alpha w_3$ on the lower module at each selected place, with $x_v^0$ in the product condition. This is unambiguous by (2). Define $G_A^{(2)}$ by imposing the following additional requirement:

* There is a global length-two cocycle on the **product** of the two exchanged axes lifting $x$, Kummer there outside the selected places. At each selected place it is the sum of a local product Kummer and the cocycle $e_v\alpha w_3$ taken literally modulo $\lambda^2$. The latter makes sense since $w_3$ has trivial action modulo $\lambda^2$ at this place. Cohomology suffices in this definition.

Then $G_A^{(2)}\subset R_A$. For $y\in R_B$ of zero upper projection take a global representative on $V\chi$ and write
$$
       y(c)=c_vq_C\bmod U\chi,\qquad y(f)=b_vw_3.
$$
The second equality follows from §2 since the only unramified lower Kummer direction is $w_3$ and the Frobenius acts trivially. Use the local identification of the signs consistently, and put $d_v=\operatorname{inv}_v(u_0\cup\alpha)$ with $u_0(f)=1$. This weight accounts for having normalized inertia by $\alpha(c)=1$ at each place. The secondary pairing of $x\in G_A^{(2)}$ with $y$ is, up to one common orientation sign,
$$
               \boxed{\displaystyle
               \sum_{v\in\mathcal P_0} d_v e_v(R_v c_v-b_v)} .     \tag{6}
$$
The analogous assertion holds interchanging the two signs. In particular a pole congruent to one modulo nine can still contribute via its unramified reading.

**Local lift.** The only extra calculation is for the cocycle $\alpha w_3$ in the product. Its first image on the original lattice is the literal coboundary $d q_C$. Indeed $w_1,w_2$ have inertia character $\zeta$, while $w_3$ is inertia fixed and
$$
     (c-1)q_C=((\zeta-1)/\lambda)(\lambda q_C-w_3).
$$
The scalar $(\zeta-1)/\lambda$ reduces to $-1$. Thus on the original lattice the two-layer difference $\alpha w_3-d q_C$, divided by $\lambda$, is a first cocycle with values in $V$, zero on $f$ and with middle a multiple of $\alpha$. Kill that middle by a coboundary of a lifted upper vector $h$, using the nonzero inertia displacement. The remaining inertia value belongs to $U$, so is obtained from the two pure torsion Kummers on $w_1,w_2$ of nonzero digit. Their residual Frobenius values vanish. These cocycles factor through the indicated tame inertia and Frobenius at the first two layers. We have therefore constructed a three-layer Kummer continuation of the form
$$
              X_{3,v}=d q_C+\lambda d h+\lambda Y ,
$$
where $Y$ is a combination of the two pure torsion Kummers, matching $\alpha w_3$ literally through two layers. Adding the ordinary local product lifts proves the first assertion.

**Divided difference.** Choose any global cochain lift $X_3$ on the product of the given two-layer cocycle. Its differential divided by $\lambda^2$ lies in $U$, so the global primitive in the secondary obstruction test against $y$ can be zero, as in §2. The local divided differences $E_v=(X_{3,v}-X_3)/\lambda^2$ reduce to cocycles on $M/U$ and give the entire pairing by their cups with $y$. Outside $\mathcal P_0$ the divided differences are lower. At a selected pole one can disregard product terms after matching the old cocycles by a lifted pair coboundary, since changing a product lift through three layers gives only a lower term. Thus, for computing the coefficient of $e_v$, use the extra continuation above with product cochain values $X_3(c)=w_3,X_3(f)=0$.

At $f$ one obtains $E_v(f)=R q_C\bmod U$, since $\lambda d h(f)=0\bmod\lambda^3$, and $\lambda Y(f)$ takes values in $\lambda^2$ times the span of the pure axes. At $c$ one obtains
$$
                 \langle E_v(c),w_3\rangle=1.
$$
Indeed pair with $w_3$ before division. The coboundary terms at $c$ pair to zero because $w_3$ is fixed and the multiplier is one. The other axes are orthogonal to it. The product lift pairs with $w_3$ to its norm three, giving $-3/\lambda^2=1$ in the divided difference.

**Tame cup.** Put $Q=\#\kappa_v$, abbreviate $E=E_v$ and denote cocycle evaluations by subscripts. In the unramified-times-ramified convention the invariant, divided by $d_v$, is the central exponent comparing $fc$ with $c^Qf$ in the extension for the cocycle $\langle E_g,g y_h\rangle$. Explicitly this exponent is
$$
  \langle E_f,y_c\rangle
   -\sum_{i=0}^{Q-1}\langle E_{c^i},c^i y_c\rangle
   -\langle E_{c^Q},c^Qy_f\rangle .                              \tag{7}
$$
This follows by multiplying the two words with zero central coordinates on the generators. It is unchanged by a change of lifts since $Q=1\bmod3$, and gives one for the cup $u_0\cup\alpha$, hence agrees with the normalized invariant by one-dimensionality. The cocycles in this computation factor through tame inertia and Frobenius. Both $M/U$ and $V\chi$ have $(c-1)^2=0$, so $E_{c^3}=0$ and $E_{c^Q}=E_c$. The first term is $-R c_v$ since $\langle q_C,q_C\rangle=5\equiv-1$. The last signed term is $-b_v$. The sum has $R$ full blocks modulo three and a zero leftover. Each block is
$$
 \langle E_c,c y_c\rangle+\langle E_c+cE_c,c^2y_c\rangle
    =\langle E_c,(c^2-c)y_c\rangle=c_v
$$
since $(c-1)y_c=c_v w_3$. Thus (7) equals $-2R c_v-b_v=R c_v-b_v$, proving (6).

**Reciprocity on the pair.** If $y$ comes from the ordinary opposite pair Selmer and lies in $R_B$, its lower representative gives $c_v=0$, and $\sum d_v e_v b_v=0$ by reciprocity with $x$ using the product pairing. The pair's residual form in the exchanged basis is a common unit times the identity, by permutation. Outside the selected places both classes satisfy the ordinary dual conditions. More generally if $y\in G_B\cap R_B$, then
$$
         \sum d_v e_v^x b_v^y=\sum d_v b_v^x e_v^y .
$$
Thus on these two enlarged lower spaces the secondary pairing is controlled by the unramified readings of enlarged pair classes. The unramified term in (6) cannot in general be dropped solely because $R_v=0$.

## 6. First comparison with a global pair point

Use the exchanged pair product with first modules $U,U\chi$ as in §1. Write $P_A,P_B$ for its two ordinary first Selmers, and $P_A^{\rm rad}$ for the primary radical of the product. Write $\ell_B:P_B\to\mathbf F_3^{\mathcal P_0}$ for the unramified readings on the respective good axes, and use the pairing $\sum d_v e_v b_v$ on this coordinate space. Then
$$
    0\to P_A\to G_A\xrightarrow{e}(\operatorname{im}\ell_B)^\perp\to0 .
                                                                  \tag{8}
$$
This is the change-of-local-conditions sequence on the pair, since the new directions in (2) are $\alpha w_3$, tested precisely by the opposite unramified readings. Equivalently one can prove containment by reciprocity and equality by the change of Greenberg–Wiles dimensions.

For $z\in P_A^{\rm rad}$ take a global pair length-two Kummer-system lift $Z_2$. Denote its unramified second readings on the good axes by $\beta_v(z)$, using a fixed linear section of the reduction of that axis through length two. If the first reading vanishes there the result is canonical relative to the lift. Changing the global lift changes this vector by $\operatorname{im}\ell_B$, by exactness of the Kummer conditions. Then
$$
  0\to P_A^{\rm rad}\to G_A^{(2)}
    \xrightarrow{e}
   \big(\operatorname{im}\ell_B+\beta(P_A^{\rm rad})\big)^\perp\to0 .
                                                                  \tag{9}
$$
Here and below, in making the second-reading comparison when the first reading is nonzero, use a basis of the good Tate line and take the coefficient of $\lambda$ in $\mathbf F_3[\lambda]/(\lambda^2)$. This is the coordinate compatible with the literal $\alpha w_3$ in §5.

To see (9), the obstruction to lifting $x\in G_A$ as in §5 lies in $P_A^*$, by Poitou–Tate for the lower length-two kernel with ordinary local corrections. Its restriction as a map on $P_A$ is the ordinary product primary pairing. Therefore after varying $x$ by $P_A$ the only remaining obstruction is evaluation against $P_A^{\rm rad}$, using the alternating primary pairing. For such a test choose $Z_2$ as above. Its global existence allows the usual compact-support obstruction to be evaluated by pairing the prescribed local lifts of $x$ with $Z_2$ at length two and summing the invariants. Indeed for a global cochain lift $X$ of $x$, use the primitive obtained from the length-two cup of $X$ with $Z_2$, whose differential is the first cup of $dX/\lambda$ with $z$ up to the common sign of the connecting map. At ordinary places the two Kummer lifts pair to zero. The remaining terms are from the literal $e_v\alpha w_3$, which pair with the second good-axis readings $\beta_v(z)$ by the product Weil pairing, up to one common nonzero factor. This last assertion follows also from alternation on the basis $w_3,\lambda w_3$ of the good axis through length two. Both split axes have the same normalization by permutation. This gives (9).

Now let $z$ be the projection of the mark by the primitive pair adjoints. Suppose this projection is globally Kummer, as in C26/pair.md. Its first good-axis readings are zero. Then on the **original fivefold** the primary pairing satisfies
$$
        B_A(x,\eta)=\text{constant}\cdot
          \sum_{v\in\mathcal P_0}d_v e_v^x\beta_v(z),
                   \qquad x\in G_A,                              \tag{10}
$$
with a single nonzero constant. In fact one can lift $x$ globally as a cochain on the pair. Its differential after division is lower, so its pairing with the mark is exactly the product pairing with the adjoint projection. The local product lifts are original Kummer through two layers by §5, including the literal extra cocycle there. This identifies the compact-support comparison with the obstruction evaluation just computed. In particular
$$
        B_A(G_A,\eta)=0
                 \quad\Longleftrightarrow\quad
        \beta(z)\in\operatorname{im}\ell_B .                     \tag{11}
$$
No finiteness hypothesis or total dimension stop is required in this equivalence.
