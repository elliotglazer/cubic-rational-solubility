# C14. One missing additive plane coordinate, and the exceptional four-test graph

References are to C14 result.md §§2,7,9 and scalar-audit.md §4, C15 positive.md, C29 independence.md and exceptional.md. All statements below concern exact first spaces and the indicated local compatibility or primary entries. They are conditional on availability of those inputs, not independent constructions of ordered prime systems.

## 1. A single pure $g$-defect

Use $d_E=1,d_B=0$ and $R=\langle\alpha,\beta,\gamma\rangle$. Assume the ordinary one-radical inputs of scalar-audit.md §4, including $q=1,2$ the rank of the two $f\tau,fy$ readings on the plane image $P$ in $F(U/D)$, and put $d=2-q$. In this section require $C(f\beta)$ independent of $[\sigma]$ as in C29 independence.md and $C(f\gamma)$ independent of these by the opposite coupled copies of scalar-audit.md. Take the prescribed odd scalar $y$ outside $T$ using a supplementary place. The case $b=t\rho$ only requires one supplementary coefficient row in the graph step; the pairing adjustments are those of C15. Choose the old $\gamma$-detection pair and the auxiliary $n_i^0$'s on separate supplementary coordinates.

The ordinary places have $FD\subset\Pi,\ \Xi\subset FD,\ gD$ pure and $\Pi\subset fU+gD$. The last inclusion follows at a split place from the purity of $gD$ and isotropy; at nonsplit sites include the corresponding opposite inclusion as an input. One may include ordinary zero-defect separated fillers. In addition take a line-split donor with zero $\alpha,\beta,\gamma,y$, and with
$$
            L_v=E_v\oplus fD_v\oplus gD'_v,\qquad
                     D'_v\subset D_v,\quad [D_v:D'_v]=3.
$$
This is the raw $z=1,h=0$ case. In particular the whole global image $P$ lies on $f$, $Z=g(D_v/D'_v)$, and $X=0$. At the donor use zero local comparison, but permit the $f$-component of the ordered $Z_y$ to be any prescribed element of $D_v$.

Before any further private pairs one can achieve the following **exact** first spaces:
$$
\begin{aligned}
 A_E&=R,&B_E&=\langle\tau,y\rangle,\\
 B_P&=\langle t_e,G_\alpha,G_\beta,G_\gamma,\
                           (n_i^0,0)_{1\le i\le 1+d}\rangle,\\
 A_P&=\langle t_f,t_g,v_*,(0,g\xi), W_0,\
                 (0,f\ell)\text{ for the }d\text{ relations on }P\rangle.
\end{aligned}                                                        \tag{1}
$$
Here $W_0=(\beta,fr)$, $r\in\langle\tau,y\rangle$, if $\beta|_{P_0}=0$, or $W_0=(\mu_0,0)$ with a private additive $\mu_0$ otherwise. As usual $P_0$ is the joint kernel of the two readings. The middle tests satisfy $\mathcal U\cap A_E=\langle\alpha,\beta\rangle$. The extra odd character $\xi$ kills $D$ away from the donor, kills $D'_v$ there and is **nonzero on $D_v/D'_v$**. It can be made independent modulo $\tau,\rho,b,y,n_i^0$ and any extra constrained cost row used as in C14 §5. The $n_i^0$'s are odd pure middle directions at the specified private direct sites.

### Proof of the graph

Take $J=H^\perp$ with $H/D$ denoting the image in $W=U/D$, namely $W^0=\ker(\tau,y)$. Require $H\cap D=R$ and $J\cap E=N^0=\langle n_i^0\rangle$ as in result.md §7. Every projection from $P_0$ is on the $f$ axis and thus lifts to $\Pi\cap FH$ for **every** section of $H$; the missing coordinate on $g$ never occurs. In particular $D_M=0$ and its cokernel is all of $Z$. Thus one needs $p-q$ tests on $P_0$, without any subtraction for $z$. The map to $T/G$ is injective on this whole space since $X=0$.

Set $u=1$ if $\beta|_{P_0}\ne0$, otherwise $u=0$. Use in $Y=H\cap E^\perp$ the following basis:
* $\alpha,\beta$;
* $p-q-u$ tests killing $G$, completing $\beta$ where nonzero to duals on $P_0$;
* two tests on $G/E$ killing $[\sigma]$ and dual to $C(f\beta),C(f\gamma)$;
* when $u=1$, one private $\mu_0$ killing $T$.

Their number is $p+4-q=p+2+d$. This is exactly $\dim H-\dim E+\dim N^0$, since
$$
         \dim H=w+1,\qquad \dim E=w-1-p+1=w-p .
$$
If there is an independent prescribed $\nu$ as in scalar-audit.md §4, choose the two duals to kill it as well. The ordinary supplementary-coordinate proof there and in result.md §2 applies without any $D_M$ requirements: prescribe all test lifts, choose the section on the old complements, and prescribe enough private $A_j$-components to impose $\sigma,\rho,b$ as appropriate and the $N^0$ conditions, then complete $H/Y$ isomorphically onto $(E/N^0)^*$. All the $n_i^0$'s are on fresh zero-input places. This excludes every nonzero input in $P_0$ and both unwanted $f$-rows over $\beta,\gamma$, leaving the asserted $B_P$. The donor has zero entries of $R$, so $FR$ has not lost any dimensions.

For the extra opposite row let $D_g=D$ off the donor and $D_g=D'_v$ there. The entire pure $g$-space of $L^\perp$ is $g D_g^\perp$, by the assumption on the $g$-projection and the donor formula. One has
$$
        \dim(J\cap D_g^\perp)
          =\dim U-\dim H-\dim D_g+\dim(H\cap D_g)=3,
$$
because $H\cap D_g=R$. Its intersection with $D^\perp$ is precisely $\langle\tau,y\rangle$. Choose $\xi$ in this space outside that plane. Equivalently fix the dual nonzero functional on $D/D_g$; it kills $R$, so extends over $D+H$ by zero on $H$ and then to $U$. This gives the promised detection and uniqueness modulo $\tau,y$.

To ensure the stronger stated independence, before completing the graph choose a fresh difference $w=B_j-B_k$ on supplementary sites with the same $b_j/\rho_j$, disjoint from every used input. It belongs to $W^0$. Prescribe the donor $D_v$-component of its section to be a vector with value one under the functional on $D/D_g$, and no other old $D$ component. This disjoint choice is legal since the surjectivity completion of result.md §2 uses arbitrarily many further fresh differences. The supplementary $A$-components chosen later to impose the graph constraints belong to $D_g$. Consequently $\xi(w)=-1$ while $\tau,\rho,b,y,n_i^0$ and the other specified cost rows all vanish on $w$. This proves independence. The $W_0$ row is obtained by the factorization in result.md §9. The rows indicated on $A_P$ are independent and number $5+d$, exactly $\dim B_P$, proving (1). All first-space assertions survive the graph switches as in scalar-audit.md since the $\gamma,y$ globalization procedure fixes their zero entries at the donor and the new sites have the common direct scalar line.

### How the ordered $y$ deals with the single missing coordinate

Order $y$ as in aone:criterion and prescribe at the donor an arbitrary second letter $Z_y=z_*\in D_v$ with $\xi(z_*)\ne0$. This is a legitimate scalar lift over zero by multiplication by $\lambda$. On the threefold, the corresponding marked comparison through three letters has at that place just $\lambda^2 f z_*$ on the plane and zero middle. It is admissible by the full pure $fD_v$. The local comparison may also be obtained on the fivefold by the lattice argument. An undetermined actual third letter $W_\alpha$ above the two prescribed zeros is in $D_v$. Changing $Y_\alpha$ by a scalar multiple of the genuine odd point $y$ changes $W_\alpha$ by the same multiple of $z_*$, while $Y_{\alpha,v}$ remains zero at this particular place. Therefore exactly one coefficient corrects the $g$-defect at the donor. This argument needs **raw** $\dim D/D_g=1$. Having only a one-dimensional cokernel of a graph map is insufficient for this local assertion.

In the primary computation $v_*=(0,gy)$ pairs nontrivially with $(0,g\xi)$ once the contribution at the other places has been normalized or avoided. More precisely, use a corrected trial over $gy$ as in C15 positive.md, locally Kummer away from this donor and with prescribed $\nu=0,\delta=0$ there. It is a global two-letter cochain satisfying the equations; only its local Kummer membership fails at the donor. The local actual lift over zero can be taken zero. The full primary entry on $g\xi$ is then a nonzero unit times $\xi(z_*)$, by the ordinary primary cochain formula. The mixed primary entries of these two $g$-rows against subsequently inserted private $\mu_i$'s vanish when $y=\xi=0$ on the corresponding pair, since the first coupling from $g$ into the middle is zero. The odd readings on $\xi$ can be killed together with the other odd rows by the independence above.

The intended further count is $1+d$ additional private pairs. The $1+d$ older pure middle $n_i^0$'s and the $1+d$ new ones form an even-dimensional alternating block. The $1+d$ opposite new additive rows pair against the $d$ relations and $W_0$ as in C15 positive.md, while $g\xi$ and $v_*$ are paired as just explained. This leaves only the marked line on the $B$ side when the $G_\beta,G_\gamma$ primary entry is nonzero. The higher simultaneous $m$ and fourth tests still require the corrected cochain argument of C15; they are not established by the dimension calculation alone.

## 2. Exceptional sites with a nonzero $y$ and four independent tests

This is a different conditional first-space graph, for the input of C29 exceptional.md §§1–2. Here the ordered-$\alpha$ terminal strategy has a separate scalar $Z_y$ ambiguity modulo $\gamma$; this graph calculation does not resolve it. It is included to state the exact first-space options without relying on that strategy.

Assume $d_E=1,\ d_B\le-2$ even. Keep $R=\langle\alpha,\beta,\gamma\rangle$. At split tame rank-one sites with $\tau=0$, take the local input of C29 exceptional.md §1, so $Y=W=0,\ y=-(z_e/z_f)\beta\ne0$. Take disjoint opposite coupled and opposite exceptional copies for $\gamma$ using $\pm\alpha$ and $\pm\beta$ respectively, and also the ordinary independent direct pair. This gives the four independent vectors
$$
           C(f\beta), C(g\beta), C(f\gamma), C(g\gamma)
                  \pmod{\langle[\sigma]\rangle}
$$
by the indicated rank result. Only the first ordinary $g\alpha$ mark is retained on that plane. Assume as before that $FR\subset\Pi,\ \alpha,\beta$ kill $G$ and $y\notin T$. In this variant the $g$-costs need not vanish on the whole scalar space. The three readings $f\tau,fy,gy$ on $P$ have rank $q=2$ or $3$, with $g\tau$ zero. Let $P_0$ be their common kernel. These conditions are consistent with the two types of copies: $\tau$ is zero at the exceptional sites but nonzero at the tame coupled sites. The hypothesis $gy$ impure holds at every nonzero exceptional input.

For defect donors use the setup in result.md §7, except that the defect may be on **any** one axis, allowing a sum of such donors on different axes. The local $X$- and $Z$-defects on each donor are on the same nonisotropic axis, with $\dim X_v\le\dim Z_v$ and $\alpha,\beta,\gamma,y$ zero there. For simplicity assume no other defects. Because $\alpha=0$ locally on those donors, all four scalar readings vanish on their contributions to $P$. Thus $X\subset P_0$. Choose the initial section $M$ in result.md §7 separately on the disjoint $X_v$ inputs, in the donor $D_v$ components, so $D_M$ is injective there. There are two independent directions on the remaining paired copies: $f$ from the tame coupled inputs, and $z_F=z_f f+z_g g$ with $z_g\ne0$ from the exceptional ones. Taking differences on identical pairs keeps the tensor in $P_0$. The domain inputs on different pairs are independent, and these two directions times $D$ together span the whole of $Z$. As in middlegraph.tex this lets one make $D_M:P_0\to Z$ onto. Fix the $D$ components on these inputs first, using as many extra copies as needed. Hence
$$
         K_0=\ker D_M,\qquad \dim K_0=p-q-z,\qquad K_0\hookrightarrow T/G .
$$
If $\beta$ is nonzero on $P_0$, retain one witness in $K_0$. It may be taken on ordinary places, since all donor terms are zero on $\beta$ and already satisfy the three readings. Choose zero old donor $D$ entries of $M$ on its coordinate inputs, so the witness has zero defect. Use disjoint *additional* pairs in making $D_M$ onto. A witness on earlier copies is unchanged under extension by zero. If new differences create a witness not previously present, it suffices first to take two more copies of each type already present: the $\beta$ functional and the three readings all take identical values on identical copies, so a kernel sum supported on arbitrarily many copies is the corresponding sum on one of each type. Write $u=1$ if $\beta|_{P_0}\ne0$, else $u=0$.

Take $J\cap E=0$, giving $\dim Y=p-z+2-d_B$. Use the following basis:
* $\alpha,\beta$;
* $p-q-z-u$ further duals killing $G$, completing $\beta$ when nonzero on $K_0$;
* four tests on $G/E$ killing $[\sigma]$ and dual to the four displayed costs;
* $q-4+u-d_B$ additional private pure additive rows $\mu_i$.

The last number is nonnegative under the stated bound on $d_B$. Extend all these tests, as before, to kill $\tau,\rho,y$ and $b$, using the available supplementary coordinates. All new test inputs in $W^0$ have distinct private $B_j$-components, so the partial choice of $M$ does not constrain them. Complete the old and supplementary section as in result.md §2. The earlier partial choice on the old coordinates does not affect the proof of surjectivity there: it still holds modulo the $D_{\rm old}$-image, and new disjoint supplementary inputs fill that image. In passing to a final graph any paired $\gamma$ inputs, including its direct pair, remain fixed.

Then **before the private pairs** the exact spaces are
$$
\begin{split}
 B_P={}&\langle t_e,G_\alpha\rangle,\\
 A_P={}&\langle t_f,t_g,\
      (0,f r_1+g r_2)\text{ for }3-q\text{ pure relations},\
      W_0\text{ if }u=0,\
      (\mu_i,0)_{1\le i\le q-4+u-d_B}\rangle.
\end{split}
$$
Here $r_1,r_2\in\langle\tau,y\rangle$, using a basis modulo the $g\tau$ relation. If $u=0$ then $W_0=(\beta,fr_1+gr_2)$ for some such pair by factorization of the $\beta$-functional through the three readings on $P$. All pure relations given by this kernel are local Kummer by the definition of the plane projection. The four cost tests exclude the four unwanted plane rows, while the other duals on $K_0$ exclude the remaining projected inputs. This gives the displayed $B_P$, and the $A_P$ list has dimension $2-d_B$, so is exact. After subtracting the torsion rows the mixed triples $(C,D,E')$ obtained from $(C\alpha+D\beta, fE'y+gF'y)$ have injective projection from the coefficient space, because $gy$ is not pure. C29 independence.md verifies the extra injectivity condition in the dependent $b=t\rho$ case with its stated hypotheses.

This removes both forbidden $g$-tests at the level of first spaces. It does not itself prove that a genuine prescribed scalar $Z_y$ gives the desired middle lift. In particular if $Z_y$ is determined only modulo the three scalar additive characters, the $\gamma$ part cannot be dropped: it can be detected by the very $C(f\gamma)$ test used in the graph.

## 3. Finite verification

Run $\texttt{python3 -B check_ordered.py}$ in this directory. For seeds 7,23,101 the code builds simultaneous finite-field witnesses and checks the entire intersections with the local spaces and their orthogonal complements. In §1 the ranks $q=1,2$ give respective triples
$$
                (\dim Y,\dim A_P,\dim B_P)=(8,6,6),(7,5,5).
$$
In §2 the ranks $q=2,3$ give $(12,4,2)$ at $d_B=-2$. The raw-donor witnesses include the extra odd row on $g$, test its detection on $D/D_g$ and check independence of the prescribed odd rows. These are finite models of the subspace problem. Arithmetic existence of the donors and the terminal prime inputs must be verified separately.

## 4. Keeping an arbitrary number of independent mixed rows at the exceptional sites

Continue with §2, with all four costs independent there. A useful variant is to keep $r=0,1,2$ independent prescribed linear combinations of $f\beta,f\gamma$ by giving them global middle terms. More generally this works for any $r$-plane of the four-dimensional space generated by $f\beta,g\beta,f\gamma,g\gamma$, including $r=3,4$. Keep the preceding values of $d_E,d_B,q,u$, the hypothesis $y\notin T$, and all donor hypotheses including $F R\subset \Pi$. Write $p_i$ for an ordered basis of the desired plane and complete to $p_1,\ldots,p_4$. Assume each $C(p_i)$ for $i\le r$ annihilates the three scalar additive inputs, including $\gamma$. This condition for $\alpha,\beta$ follows from their killing $G$. For $\gamma$, use the opposite identical copies of §2 and the independent direct pair. On coupled or exceptional supports of $\gamma$, each $p_i$ is a combination of the two axes with common local scalar coefficient proportional to $\alpha$ or to $\beta$. The local costs can be taken proportional to that coefficient, hence annihilated by $\gamma$ by cyclic isotropy. On the direct pair take zero cost. In particular representatives $h_{i,o}\in G_o$ can be chosen orthogonal to $\gamma$, as well as to $\alpha,\beta$. The subscript $o$ denotes the set before the fresh direct coordinates below are added.

Prescribe $h_i$ by these old entries and fresh entries $a_{ij}\sigma_j$ on direct sites, with the coefficient rows $(a_{ij})_j$ independent modulo the constant row and $(b_j/\rho_j)_j$ when the latter row is needed. Take the new coefficients zero on all private sites already assigned to $\gamma$, and use as many *additional* direct coordinates as necessary. Choose the duals on $G/E$ of §2 only for $C(p_i),\,i>r$, annihilating the first $r$ costs and $[\sigma]$. Replace the $r$ omitted duals by $r$ further private additive tests killing $T$. In particular the private additive count is now $q-4+u-d_B+r$. As in §2, each new test kills the $h_i$ including the supplementary entries, since its constraints on $G$ were chosen as stated and the supplementary components annihilate $E$. Impose $h_i$ among the odd annihilators in completing the graph. The proof of result.md §2, equation (5) and the two paragraphs following it, applies to all $r$ rows at once. Its two requirements are independence of $h_{i,o},\sigma_o$ modulo $E_o$ and independence of the assigned $r$ coefficient rows together with those already used. They hold by the four-cost hypothesis and construction. In particular $J\cap E=0$ still, and each $h_i$ can be made independent of $\tau,y,\rho,b$ and of the other assigned odd rows, using the fresh coefficients. If $\rho,b$ are dependent, this is independence modulo their span.

The new exact first space on $B$ has the $r$ additional generators $(h_i,p_i)$, $i\le r$. They are the unique middle lifts of those projections. On $A$ there are exactly the $r$ additional pure private additive rows just specified. Indeed the same $K_0$ duals remove the plane projections outside $FR$, and the remaining cost tests exclude exactly the $4-r$ unselected directions. All listed $A$ rows belong to the opposite space and the dimension count is immediate. The Grassmann step realizes these $h_i$ in the same way as the single $h$ of result.md §2, first prescribing their simultaneous local vectors and then retaining the resulting genuine global characters in all further graph steps.

In particular the choice $p_1=f\beta,p_2=f\gamma$ gives
$$
                  B_P=\langle t_e,G_\alpha,
                                 (h_\beta,f\beta),(h_\gamma,f\gamma)\rangle
$$
before any private paired additions. This makes the scalar $\gamma$ ambiguity harmless for the existence of the third-letter Selmer lift. The ambiguity still adds the class of $(h_\gamma,f\gamma)$ at the last threefold letter and can change a fourth test against $(h_\beta,f\beta)$. This is a statement about first spaces only.
