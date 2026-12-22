# Ordering a different additive scalar point to pay arbitrarily many middle tests

This is an alternative to the two-copy argument of paired.md §5. It uses the same ordinary Schinzel, three-primary finiteness, sign, ambient graph and descent hypotheses, including the removable negative site of C18/one-prime.md. There is **one** active exceptional place. No enlargement by a further branch field and no donor deficit are used in the construction below. The price is control of local second trials on the $g$ axis. The rank-three argument is in §§1–4 and the rank-two replacement is in §§5–6. The calculations refer to the norm-one signs of aone:compare, aone:differentials and C14/result.md §4. All the assertions here are conditional on the stated local inputs.

## 1. A first graph with only one active place

Use $D,E,T,G,C,\Pi,\Xi,U,U^*,H,J,W$ from C14/result.md §§1–2. Write $\sigma=\tau+\rho$. Use $d_E=d_B=0$, $R=\langle\alpha,\beta\rangle$, $FD\subset\Pi$, $\Xi\subset FD$, and
$$
       P=\Pi/FD=P_f\oplus\langle x_*\rangle,\qquad
       m=\dim P_f,\qquad p=m+1 .
$$
For the most concrete version take $P_f$ to consist of the individual inputs at the $m$ ordinary tame coupled places. There $\alpha(I)=A\ne0,\ \beta(I)=r A,\ \tau(I)=t=\pm A,\ b(I)=B,\ \rho=0$. Choose Frobenius killing $\alpha,\beta,\tau,b$ as in C14/result.md §4. The actual comparison has $y(I)=rt-B$, and $y$ is in the scalar ramified line. Use the rank hypothesis
$$
                 1,\qquad y(I)/t,\qquad r
            \quad\text{are independent as vectors of length }m. \tag{1}
$$
In particular $m\ge3$. The unramified $f$ input at one such place has middle reading proportional to the same unramified character, with coefficient $t/A$ in this normalization. Indeed the ramified inner relation is $x_e=-(A/t)x_f$, and orthogonality to that line gives the unramified relation. The corresponding unramified $f$ input pairs with $\tau,y$ and its middle with $\beta$ in the ratios $1,y(I)/t,r$, up to a common choice of sign for the last row. Also $E_v=0$, $G_v$ is the ramified scalar line there. Thus $\alpha,\beta$ kill $G_v$. In this argument no condition $B=-rt$ is imposed.

Take one active split tame exceptional site with $\alpha=\rho=\tau=0$, $\beta\ne0$ unramified, giving $x_*$, as in C14/paired-graph.md §4. Use the choice
$$
               y=-(z_e/z_f)\beta\ne0,\qquad Y=W=0
$$
of C29/exceptional.md §1. The ramified input has direction $(z_f,z_g)$ with $z_f z_g\ne0$, so $gy$ detects it. Here $C(f\beta),C(g\beta)$ are nonzero unramified classes and $E_v=0$. At all remaining places assume no further projected inputs, the two ordinary scalar first classes, $\alpha,\beta$ killing $G$, and pure $gD$. The actual old comparisons and the additional two-letter condition of §3 below are required. Require also the old torsion and mark, compatibility with the Grassmann construction of C14/result.md §2, and the usual available direct supplementary places and index schedule. No assertion of the existence of the exceptional place follows from (1).

The kernel of all the plane evaluations of $\tau,y$ is $P_0=P_f\cap fW^0$ with $W^0=\ker(\tau,y\mid W)$. Indeed the $gy$ evaluation removes $x_*$. The dimension of $P_0$ is $m-2$, and $\beta$ on its middle cost is nonzero by (1). Choose $m-3$ further tests $\mu_i$ initially supported on the coupled sites, **ramified multiples of $\tau$ there**, whose readings together with $\beta$ form a basis on $P_0$. This is possible since the individual unramified middle readings have nonzero coefficients. These $\mu_i$ kill $G,\tau,\rho,b,y$ separately at each such place. They are initially zero at the active exceptional place.

Fix $u\in\mathbf F_3$, taking $b=u\rho$ if the two global odd characters are dependent, otherwise taking $u=0$. Here $\rho\ne0$ and the direct supplementary prescriptions below must be compatible with the old line kernel. For each $\mu_i$ reserve a private pair of direct split places with $\alpha=\beta=y=0$, $\rho$ unramified nonzero, $b=u\rho$ and $\tau$ ramified. Use $D=\langle\tau\rangle$, $E=\langle\sigma\rangle$. Add to $\mu_i$ nonzero multiples of $\sigma$ at this pair, with their $\tau$ pairings cancelling. Thus the $\rho,b$ pairings cancel too. This supplies disjoint private coordinates modulo $D$, without changing the readings on $P_0$ modulo $G$. No other nonzero coordinates of $\mu_i$ are needed.

On the old places $\sigma,y,C(f\beta),C(g\beta)$ are independent modulo $E$. First restrict to the coupled sites, where the first three have readings $1,y(I)/t,-r$ in units of $\tau$, and $C(g\beta)=0$. Then use the active site. Choose $\theta_f,\theta_g$ dual to the two costs, killing $E,\sigma,y$. Extend them to kill $\tau,b$ and add disjoint private coordinates as in C14/paired-graph.md §4. Set
$$
       {\cal U}=\langle\alpha,\beta,\mu_1,\ldots,\mu_{m-3},
                                    \theta_f,\theta_g\rangle .
$$
Its dimension is $m+1=p$, and its intersection with $D$ is $R$.

Complete the relaxed graph by C14/result.md §2, using the independent supplementary rows there for $\tau,\rho,b$ as needed. More explicitly the section over $W^0$ is prescribed on the $p-2$ independent images of the $\mu_i,\theta_j$ with values these same tests. Each already kills the fixed odd readings. The old $E,\sigma$ readings subject to $y=0$ are onto by the independence just proved, and the supplementary coordinates impose $\tau,b$ as in C14/paired-graph.md §4. Additional free supplementary pairs, disjoint from those of all the tests, leave the old $D$-values unrestricted for completing the old $E$-readings. The remaining supplementary $D_j$ coordinates complete the map $H/{\cal U}\to E^*$ to an isomorphism since $\dim H=w=\dim E+p$. Thus $J\cap E=0,\ H\cap E^\perp={\cal U}$, $A_E=R,\ B_E=\langle\tau,y\rangle$. This use of the completion assumes the relaxed graph and index hypotheses of that reference.

The middle tests $\beta,\mu_i$ exclude every nonzero input of $P_0$ since they kill $G$. Of the four plane rows over $R$, $f\beta,g\beta$ are excluded independently by $\theta_f,\theta_g$, and $f\alpha,g\alpha$ lift by torsion and the mark. The lifts are unique by $J\cap E=0$. Consequently
$$
            B_P=\langle t_e,(0,g\alpha)\rangle,\qquad
            A_P=\langle t_f,t_g\rangle                            \tag{2}
$$
using the zero index. In particular the number of middle tests can be arbitrarily large while the first threefold groups stay two-dimensional.

## 2. Order $\delta=\beta-u\alpha$

Arrange the $\beta$ gauge by the preliminary $y\mapsto y+\xi$ switch of paired.md §5. At the new direct sites $\alpha=\beta=\rho=b=0$ and every additive test is zero, including each $\mu_i$. All lower requirements there are supplied by scalar and threefold torsion. Use the paired family of C18/two-points.md and C18/one-prime.md **with $\delta$ replacing $\alpha$ as the additive difference only**. The mark and threefold action still use $\alpha$. Since $\delta,y$ are scalar first classes of opposite signs, their cup vanishes by scalar local isotropy and degree-two injection. They can be used in that family, with the ordered first division of the difference. Write $\Delta$ for its second letter. The local choices of $\Delta_v$ at the private pairs are independent of the local choice of the ordered $y,Z_v$. As usual take actual local scalar points and small divisible translations to avoid exceptional fibres, before recording the local norm orders. The argument at the terminal negative prime still kills **both** $\alpha,\beta$, by the additive transfer, even though only $\delta$ has been used in the paired norm.

After the terminal switch the two odd scalar generators are genuine and so is $\delta$. The additive first kernel on the finite obstruction group has dimension at most one and is even by scalar-audit.md, hence is zero. Thus $\alpha,\beta$ are both genuine. Take actual scalar letters $\alpha+\lambda Y+\lambda^2 W$. At the sole active exceptional place, $\alpha=0$ and the new $Y$ is in the scalar unramified line. Adding a global multiple of $\lambda(y+\lambda Z)$ sets $Y=0$ there since $y\ne0$ there. This choice need not fix $Y$ at any other place.

Take an old primitive
$$
                 d\kappa=-\rho\cup\beta+b\cup\alpha+\alpha\cup y .
$$
It exists by the old local middle equations, scalar isotropy of $\tau,\beta$, and the degree-two injection. An actual global trial for the middle on the terminal scalar $\tau'$ is
$$
                    m^0=\kappa+\Delta+uY .                       \tag{3}
$$
Indeed $d\Delta=-\tau'\cup\delta$, $dY=-\tau'\cup\alpha$. This formula avoids every new Frobenius reading of a primitive of $\mu_i\cup\beta$.

## 3. Local dependence on the unordered $Y$

At each old place write $Y_v,W_v,Z_v,m_v$ for the assigned comparison. The ordering gives the indicated $Z_v$ up to the common frame. Transport the local comparison and the ordered $\Delta_v$ in that frame. Where $gD$ is pure impose the following explicit extra hypothesis. For any $r_0\in D_v^\perp$, the two-letter scalar lift $r_0+\lambda R_0$ admits a local threefold lift
$$
                       (\lambda k_v(r_0),g(r_0+\lambda R_0)).
                                                                    \tag{4}
$$
The choice of $R_0$ does not matter by purity of $gD$. Require the middle cost in (4) to annihilate $\beta$ locally. At places with $\mu_i=0$ this is the only additional cost requirement. The change $r_0=Y-Y_v$ is in $D_v^\perp$ by division of the difference of the two actual scalar classes. Using the negative of $\lambda$ times (4) leaves a required middle $m_v-k_v(r_0)$ modulo $E_v$, with the actual $Y,W$. At the active place $Y=Y_v=0$, and $W-W_v\in D_v=\langle\beta_v\rangle$. Here the additional $g$-plane correction projects with unramified middle, annihilated by $\beta$ and by every $\mu_i$. A pure $g\beta$ is unnecessary.

On a coupled site $r_0=c\tau$, and (4) holds with
$$
                        k_v(c\tau)=c(b+r\tau).
$$
This is the scalar torsion on $g$ with second corrections $b,f\beta$, subtracting the $f\beta$ plane via its coupled middle cost $-r\tau$. See C14/result.md §4. It is in the ramified line, so both $\beta$ and $\mu_i$ annihilate it. On a private supplementary site $r_0=c\tau$, the same torsion has no $f\beta$ term and
$$
                k_v(c\tau)=c b=c u\rho\equiv-u r_0\pmod {E_v} .
$$
Thus, at every place,
$$
               \operatorname{inv}_v\big(\mu_i\cup
                             (k_v(r_0)+u r_0)\big)=0.             \tag{5}
$$
At the new terminal sites the zero readings and direct comparison of C18/one-prime.md §3 suffice. At the positive and removed places all old ordered targets above zero can be taken divisible. Even though $Y$ is now unordered, its local change at the positive prime is a torsion multiple, and its $g$-lift has zero second correction because $b=\beta=0$. At the removed negative good place and the negative new place use the sign projection and unramified or ramified scalar lines, respectively. All the additive tests vanish there.

## 4. Paying the tests

By (3)–(5) the $\mu_i$ discrepancy is exactly
$$
        \sum_{\rm old}\operatorname{inv}_v\!
           \left(\mu_i\cup(m_v-\kappa-\Delta_v-uY_v)\right).     \tag{6}
$$
A change of common frame adds $c\beta,c\delta,c\alpha$ to $m_v,\Delta_v,Y_v$ respectively and leaves (6) fixed. At a private supplementary place all these first characters vanish, so there is no ambiguity even in $\Delta_v$. Fix $Y_v=W_v=Z_v=m_v=0$ there. Vary $\Delta_v$ through all multiples of $\tau$ by choosing a local point over zero and its ordered division. Since $\mu_i$ is a nonzero multiple of $\sigma$ there, (6) changes by a nonzero multiple of $\operatorname{inv}_v(\rho\cup\tau)$. Distinct private pairs give independent changes, without changing the $\beta$ gauge or any lower comparison. These choices are made **before** the terminal prime-value operation. The actual $Y$ may depend on all of them, but (5) removes that dependence.

The test against $\alpha$ is automatic by torsion as in aone.tex:468–475. The $\beta$ test is the old gauge since all extra local costs in §3 pair to zero with $\beta$ and the new additive readings vanish. The two remaining tests against $\theta_f,\theta_g$ are paid by adding $\lambda^2(c_f f+c_g g)\beta$ on both planes as in paired.md §5. The matrix of these changes is invertible by construction. The $\mu_i$ kill $G$, so these changes do not affect (6). Poitou–Tate now gives the last middle. By (2), opposite torsion and the one-dimensional parity argument, the threefold obstruction groups vanish and this matched lift is genuine. This uses precisely the same descent and finiteness inputs as paired.md §5.

**Scope.** At sites outside the explicit computations of §3 the full local two-letter input (4) is required. First-letter purity alone is insufficient. The choice of only one active exceptional place is also essential because only one multiple of $y$ was used to fix $Y$. Rank (1), the common field and index schedule, the relaxed graph construction, the removable negative place and the ordinary prime-value conjecture remain assumptions for §§1–4. The next construction replaces (1).

## 5. The case $b(I)=0$ at every coupled site

Use the same ordinary places, with $r$ taking at least two distinct values. Now $y=r\tau$ at every coupled place. Keep the one active exceptional place and put $k=z_f/z_g$, $l=f+kg$. In addition to the local inputs of §§1–3 require the first rows
$$
                   H_1=(-y,l\beta)\in B_P,\qquad
                   U_1=(\beta,-l y)\in A_P                         \tag{7}
$$
locally. These are not extra constraints at the coupled or active sites. Indeed on a coupled site the inner part of $H_1$ is $-r t_e$, and that of $U_1$ is $-r t_f$, with the remaining $g$-components pure. At the active site the two unramified vectors pair against the isotropic $z$ by
$$
              -z_e y+2z_f\beta=0,\qquad z_e\beta-2z_f y=0 .
$$
Here $z_e^2=z_f^2=1$ and $y=-(z_e/z_f)\beta$. In particular the $g$-terms in **both** rows are needed. At a supplementary site with $\rho\ne0$ take $y=0$. At the other direct sites one can use zero data or the common unramified axes as appropriate. The preliminary switch for the $\beta$ test also preserves (7), since on its new summands $\rho=b=\alpha=\beta=0$ and $y$ lies on the common scalar line.

The space $P_0$ has dimension $m-2$ as before. Choose $m-2$ tests $\mu_i$, by the same construction with coupled ramified and private direct coordinates, dual to all these inputs. The evaluations $\sigma,y$ are independent modulo $E$ by the two distinct slopes. The cost $C(g\beta)$, zero on the coupled places and nonzero at the active site, is independent of them. Take one $\theta$ killing $\sigma,y,E$ and detecting this cost. Complete the graph exactly as in §1 with
$$
                  \mathcal U=\langle\alpha,\beta,
                                  \mu_1,\ldots,\mu_{m-2},\theta\rangle.
$$
The dimension is again $m+1=p$. The $\mu_i$ kill $G$ and remove all nonzero inputs, while $\theta$ removes $g\beta$. By (7) and the zero index the exact threefold spaces have bases $t_e,(0,g\alpha),H_1$ and $t_f,t_g,U_1$. The scalar first groups are unchanged. Do the preliminary $\beta$ switch now.

### An additional private pair

Choose primitives over the current old set
$$
\begin{split}
 d\kappa&=-\rho\cup\beta+b\cup\alpha+\alpha\cup y,\\
 dK_U&=-\rho\cup\beta-\alpha\cup y,\qquad
 dK_H=\rho\cup y+\alpha\cup\beta .
\end{split}                                                       \tag{8}
$$
The last two differentials are the middle second-letter equations on (7) after removing the scalar part. Their local solubility follows from the first Kummers (7) and local scalar continuations. Put $R_0=K_U-\kappa$, so
$$
                         dR_0=-b\cup\alpha+\alpha\cup y .
$$
Apply the construction of aone:privatepair after the preliminary switch, taking the two positive primes $q_1,q_2$ with equal readings on all old odd characters, $\tau=\rho=1,\ y=0,\ b=u$ on Frobenius, and killing all additive characters. This uses the independence of $\tau,\rho,y$ and of $b$ modulo those three when $b$ is independent of $\rho$. The readings of the auxiliary characters and the cross-links are as in aone.tex:636–665. Require just
$$
                          R_0(q_1)\ne R_0(q_2) .                  \tag{9}
$$
The commutator of positive elements dual to $\alpha,y$, killing $b$ in the $y$-direction, changes this reading by a unit. This uses the independence of $y$ from $b$. All ordinary character readings and both cross-links are unchanged. Thus this variant of the private pair also applies for $b=0$. There is no requirement of two independent primitive readings as in the original lemma.

After the switch $\tau\mapsto\tau+s_1+s_2$ of that proof the direct lines at these two primes are given by $\tau,\tau,\sigma$ in the new notation. The elementary residue equations of aone.tex:676–709 add precisely one $n=s_1-s_2$ to the odd pure middle and one $\mu_0$ to the opposite pure middle and to $\mathcal U$. The old $\mu_i,\theta$ are unchanged. The new characters vanish on the old set and are opposite multiples of $\sigma$ on the two new summands with opposite residues. Thus the new threefold bases are
$$
     t_e,(0,g\alpha),H_1,(n,0),\qquad
     t_f,t_g,U_1,(\mu_0,0).                                      \tag{10}
$$
The two scalar spaces continue with the same generators and the changed torsion. Neither $y$ nor the primitives (8) change. The $\beta$ test is preserved as its first character vanishes at both new places and the old primitive terms there are unramified. Require $n=0$ at the positive terminal prime, possible by the two private residues as in the lemma. Then $n$ remains literal throughout the terminal transfer.

### Two independent primary entries

Use the ordered $\delta$ construction of §§2–4, including (6) for the new $\mu_0$ as well as the old $\mu_i$. At $q_1,q_2$ take the designated $Y_v=W_v=m_v=0$. Here $Z_v$ can be any multiple of $\tau$, since its only effect on the comparison is the allowed last shift $f Z_v$ on the direct plane. The freedom in $\Delta_v$ at the two primes, independent of $Z_v$, pays (6) for $\mu_0$. There is only one final middle test modulo these and $\alpha,\beta$, namely $\theta$, paid by $\lambda^2 g\beta$ on both planes. This gives the matched length-three lift with the actual $Y,W$.

For the $A$ pairing with test $(\mu_0,0)$, a global second middle on $U_1$ is
$$
                            K_U+\Delta+uY.
$$
The other coordinates can be supplied by local liftability and degree-two injection. At every old place except $q_1,q_2$ the test vanishes. At these two primes $U_1=0$, so use zero local continuations there. The pairing is therefore, up to the common unit,
$$
              \sum_{i=1}^2\operatorname{inv}_{q_i}
                          \big(\mu_0\cup(K_U+\Delta+uY)\big).
$$
One must include the possible $uY$ term in this expression. It vanishes in the sum only after the following check. The characters $Y_v$ designated in (6) are zero, but the actual $Y$ at the private pair need not be zero. Consequently (6) alone replaces $\Delta$ by $-\kappa$ in the sum. It leaves the additional contribution $\sum\operatorname{inv}(\mu_0\cup uY)$. In particular the following conclusion uses **$u=0$**, or a separate prescription making the full sum nonzero. When $u=0$ the entry is exactly the difference (9) up to a unit. In this case the same comparison that paid the extra middle test also preserves the required nonzero $A$ entry.

For the $B$ pairing with test $(n,0)$ the global second middle on $H_1$ is $K_H-Z$. Again $H_1$ vanishes at the private pair, so zero local continuations give the pair of readings of $K_H-Z_v$ against $n$, up to sign. The test vanishes everywhere else on the old set. Change $Z_v$ at $q_1$ by a multiple of $\tau$. Since $n$ is a nonzero multiple of $\sigma=\tau+\rho$, this changes the sum by a unit times that multiple. Fix a value giving a nonzero entry. This change leaves all (6) fixed and is made simultaneously with the local $\Delta_v$ choices before the paired norm operation. Both tests vanish at the terminal primes. At any additional good unramified places the pairing can be taken zero by unramified continuations.

Thus for $u=0$ both displayed pairs in (10) away from torsion and the mark are nonsingular. The matched lift makes the mark radical. As in paired.md §4, the finite radical on $A$ is zero, and on $B$ it has dimension at most one and is even, so is zero. The remaining last-letter shifts along $H_1,(n,0)$ have plane projections multiples of $l\beta$ and zero respectively, both allowed since $\beta$ is genuine. This gives genuine matching under the stated hypotheses. If $b$ is a nonzero multiple of $\rho$, so $u\ne0$, the preceding proof does not by itself prescribe the $A$ entry.

### Scope of the two rank calculations

When the original additive $\alpha,\beta$ are independent over $\mathbf Q$ and both unramified at three, at least two tame slopes occur under the scalar-line and inertia hypotheses of C15/result.md §2 and C29/independence.md. Indeed all tame inertia of $\beta$ occurs where $\alpha$ is ramified, and a single slope would make $\beta-r\alpha$ unramified everywhere. If a coupled site has $B\ne0$, use both choices of $t$ on two copies of that site whenever the degree schedule permits, as in C29/tame.md. Their $r$'s agree and their $y(I)/t=r-B/t$'s differ. A site with a distinct $r$ then gives (1). Thus after such duplication the rank-two case left by (1) has $B=0$ at every coupled site, precisely the situation of this section. This reasoning requires preservation of the local inertia readings in the working field.

## 6. A signed frame with $u=0$

The apparent restriction $u=0$ at the end of §5 can be arranged **before** selecting the graph and local choices if $b=u\rho$ and the local hypotheses hold after the following coordinate change. This applies in particular to the coupled and active places just treated and to the deep sites with $\alpha=0$, full additive scalar and plane first spaces and zero odd scalar space. It is not a claim about the deep ramified-$\alpha$ frame.

Work with the actual graph lattice of aone:action and the notation of middleprobe:digits. Only the reduction $G=I$ of the diagonal metric is used. Let the column coordinates of the threefold projection be $(\lambda m,p)$, and the scalar projection $p+\lambda^2G^{-1}d$. Write $\ell_g$ here for the $g$-component of the middle row of middleprobe:digits, so $\ell_g=\lambda b\bmod\lambda^2$. For $c\in\mathbf F_3$, lifted to an ordinary integer, make a threefold basis change old $=S$ times new, with
$$
 S=I+\lambda X+\tfrac12\lambda^2 X^2\pmod{\lambda^3},
                 \qquad X=c(e g^t+g e^t).
$$
The indicated matrix itself is invertible. If orthonormal unit lifts are used on the two axes, the Cayley transform $(I+\lambda X/2)(I-\lambda X/2)^{-1}$ gives an exactly unitary lift. In any case the first kernels and their pairings are unchanged. With unequal diagonal unit lifts use the adjoint entry for $X_{ge}$, which has the same reduction. In the $(m,p)$ variables the off-diagonal changes are $c g^tp$ and $\lambda^2 c g m$; the change commutes with sign conjugation at the needed orders. The scalar basis is unchanged.

In residual graph coordinates this gives
$$
 \widetilde p=p,\qquad \widetilde m=m-cp_g,\qquad
 \widetilde d=d+cg m-\tfrac12c^2g p_g .                          \tag{11}
$$
Indeed $p_{\rm old}=p_{\rm new}+\lambda^2(cg m_{\rm new}
+c^2g p_g/2)\bmod\lambda^3$, and the scalar projection is the same in either frame. Equation (11) also preserves the reduced graph pairing. Conjugating the residual action yields the same form as aone:action with
$$
             \widetilde\alpha=\alpha,\qquad
             \widetilde\beta=\beta-c\alpha .
$$
The new middle row on $g$ modulo $\lambda^2$ is
$$
             ac+\ell_g-c\phi_{gg}
                   =\lambda(b+c\rho)\pmod{\lambda^2},
$$
where $a=1+\lambda(\tau+\rho)$ and $\phi_{gg}=1+\lambda\tau$. Hence $\widetilde b=b+c\rho$, with $\rho,\tau$ unchanged. These are identities on the full signed group since the transformation in the $(m,p)$ variables has invariant coefficients modulo $\lambda^2$.

For the old mark (11) gives middle $\beta+c\alpha$ and bottom
$(\alpha\beta,\alpha+c\beta+c^2\alpha/2)$. Add the coboundary of the top vector $-cf$ in the new frame. Its middle is $c\alpha$ and its bottom is $(-c\alpha^2,-c\widetilde\beta)$. The resulting middle is $\widetilde\beta$, the bottom is $(\alpha\widetilde\beta,\alpha)$ since $1+1/2=0$ in $\mathbf F_3$, and the top is $-g\alpha$. Thus it is precisely the required mark. On the scalar projection the lifted coboundary adds the division of $-cf$, changing $y$ by $-c\tau$ in the transported local comparison. In particular the forced coupled value is $(r-c)\tau$ when $B=0$, as it should be. At the active site $\tau=\alpha=0$, neither $\beta$ nor $y$ changes. At a site with $\alpha=0$, full additive planes and zero odd scalar, the possible extra second plane entry from the middle is a pure first Kummer and $Y$ has no ambiguity. At the fresh direct sites $\alpha=\beta=0$, choose zero comparisons directly in the new frame. This last choice is why the change must precede the private-pair construction.

If $b=u\rho$ take $c=-u$, and restart the argument with these tilded characters, renaming them as usual. The new $b$ is zero, distinct slopes remain distinct and $\alpha,\widetilde\beta$ have the same span as the original characters. At the private pair the required $u$ in the new notation is zero, so the extra unknown term in §5 is absent. If $b$ is independent of $\rho$, no frame change is needed and the prescribed Frobenius at the private pair has $b=0$ by choice. In either case, for the local situation just specified, one may order the second additive character of the chosen frame itself.

## 7. The same argument when $\alpha$ ramifies at three

Use the original ramified-$\alpha$ hypotheses of C14/paired-graph.md §1 and C29/independence.md, including the deep signed frame, the actual tangent comparison and the coefficient restrictions there. For the positive supplementary places use C29/reciprocity.md and C18/paired-delta.md §6. The following verifies the modification to the ranks, to the $\mu_i$ and to the signed shear of §6. It only concerns the case with one usable active exceptional tame place. It needs no fourth-value prescription.

### The original wild input

Before the shear, retain just one original degree-two completion **of the working field** above three. The two possibilities are as follows.

* For split sign take $K=\mathbf Q_3(\zeta)$ itself. The scalar first space is $D=\langle\alpha,U_{\rm nr}\rangle$ with $U_{\rm nr}$ the unramified line. The two inner spaces have intersection $U_{\rm nr}$, sum of dimension three and one of them equals $D$. Hence $FD\subset\Pi$, $G=D$, $E=U_{\rm nr}$, and the $g$-axis is the scalar one. There is exactly one extra $f$-input. The $f\tau$ reading there is nonzero since $\tau\notin U_{\rm nr}$ and $\tau$ is not in the pure inner intersection. This place has zero adjusted indices.
* In the nonsplit case with sign field $K(i)$, take the quadratic field fixed by the actual negative involution. For the surviving coefficients $\pm(0,0,1,2,0,0)$ of C15/wild.md, the first nonzero coefficient is on $\lambda i$, so the involution negates **both** $\lambda$ and $i$. The base is $\mathbf Q_3(\sqrt3)$. The additive condition is $D=\langle\alpha,U_{\rm nr}\rangle$, the odd scalar is $\langle\tau\rangle$, the two inner axes are exchanged and their intersection is $U_{\rm nr}$, entirely additive. Thus $E=0$ and the $f$-projection is all of the three-dimensional additive cohomology, with pure part $U_{\rm nr}$. The $g$-axis is again scalar. This gives exactly one extra $f$-input with nonzero $f\tau$ reading. The local first dimensions are $2,5$ on scalar additive and threefold grade $B$, giving indices $1,3$ and zero excess.

In either case $\rho=0$ by the deep differences, $\beta\in U_{\rm nr}$, and both pure $e\beta$ in the opposite grade and pure $f\beta,g\beta$ are present. Thus $\beta$ kills every middle cost at this place, including the new input. The class $\alpha$ kills $G$ by $t_f$. Subtracting the pure two-letter $g\alpha$ lift of alocal:deepfull from the marked comparison gives the opposite first row $(\beta,fy)$. It follows that $y\in U_{\rm nr}$ in the split case and $y=0$ in the nonsplit case. In particular the $fy$ reading on the extra input is zero, $[y]=0\bmod E$, and the two rows (7) are present in the original frame. No change of $y$ at this place is needed. The full $g$ two-letter assertion of alocal:deepfull gives (4) with zero middle in this frame, by sign projection when necessary.

### Rank and support of the tests

In §1 include the extra $f$-input in $P_f$ and in the count $m$. Its row for the three readings, normalized by the $f\tau$ reading, is
$$
                              (1,0,0).
$$
The corresponding old readings of $\sigma,y,C(f\beta)$ modulo $E$ have the same normalized values. At least one tame ramified $\alpha$ site has $r\ne0$, since the nonzero original $\beta$ is unramified at three and its other ramification is on coupled sites. If some coupled $B\ne0$, use two copies with the two signs there. Their first two coordinates span the two different readings at that same slope. In combination with two different slopes, counting the wild row as slope zero, this gives rank three. If all $B=0$, the two different slopes, again counting the wild row, give the rank-two configuration of §5.

Since $f\tau$ is nonzero on the single wild input, the projection of $P_0$ to just the tame coupled inputs is injective. Therefore the individual tame middle functionals used in §§1,5 already span $P_0^*$. Take the $\mu_i$ to be zero at the wild place. All prescribed supports and the private changes (6) remain the same. The $\theta$'s can use the original wild place, since their readings are paid by the genuine last shifts independently of the realized $Y$. In particular no new local control of an unordered $Y$ by the private pairs is being assumed.

### Compatibility with the shear

At this original place $\sigma=\tau$. After the shearing parameter $c$ of (11), the tilded values are
$$
              \widetilde y=y-c\tau,\qquad
              \widetilde\beta=\beta-c\alpha .
$$
In the three-readings matrix this subtracts $c$ times the first column from each of the other two, **also** on the wild row. Indeed $t_f=(-\alpha,f\tau)$ identifies the $\alpha$ middle evaluation with the $f\tau$ reading. Both ranks and $P_0$ are unchanged. The two rows (7) change by $c t_e-ck(0,g\alpha)$ and $c t_f+ck t_g$, respectively, so their membership is preserved. The old pure $g$ two-letter lift of $r_0\in D^\perp$ acquires precisely the second middle $-c r_0$, by the inverse matrix of §6. Its pairings against $\alpha,\widetilde\beta$ vanish by scalar duality. The private $\mu_i$ vanish at this place. Thus the exact hypotheses needed for (4)–(6) hold after shear even if the tilded second character is ramified here. No assertion of a pure two-letter lift in that final frame is used.

### Common degree

With the hypotheses on the three-adic parameters in C18/paired-delta.md §6, take the remaining $N-2$ local degrees at three to be copies of $\mathbf Q_3(\zeta_9)^+$ of degree three, with $C=[1+\pi^8]$ there. They have $\alpha=0,\ \beta$ unramified, full scalar planes, zero marked scalar targets, and the local second trials required for (4). The pure $e\beta$ in the opposite grade and the two planes over $\beta$ give (7) if needed. Their total adjusted scalar contribution is $(N-2)/6$, with zero excess.

This degree choice is compatible with the ordinary schedule taking $N$ large odd and $N\equiv2\bmod3$. For instance retain total original degree $8$ at each of the other prescribed places (two copies of the degree-four tangent and sign algebra), and take $N-8$ a sufficiently large odd multiple of all odd filler degrees and three. Further copies for a local sign choice need not carry a fixed fourth sum. An active split exceptional site uses just one copy with $\tau=0$; use the nonzero unramified scalar choice of C14/paired-graph.md on its other copies. All remaining bounded off-three contributions, disjointness, one real place and equal negative decrements are handled as in the original schedule, reserving the negative place required for the paired norm. These choices require the same simultaneous degree, comparison, initial scalar, graph and local realization inputs as C18/paired-delta.md. Under them §§1–6 apply with the one extra wild input just described. This is a single paired terminal operation, with no missing plane donor in either rank.
