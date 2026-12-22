# Opposite index adjustment and what it costs

This concerns the external-$g$ case not covered by fifth.md §§6–7, where C18/excess.md prevents obtaining $d_B=0,d_E=1$ without a missing $g$-direction. Here is the simultaneous graph for the suggestion of C15, followed by its remaining obstruction. No new prime theorem or scalar genuineness conclusion is assumed implicitly.

## 1. The unavoidable projected input with the old scalar ranks

Change the raw negative donor of single-active.md to a positive one, so at that summand
$$
 L=eE+fD+gD_g,\qquad D\subset D_g,\qquad \dim D_g/D=1 .
$$
This holds for the reversed unit example of C18/unit.md, with the two inner axes giving the scalar space. Suppose that elsewhere $gD$ is pure except at a single active rank-one place $v_*$ with $\beta$ generating its unramified line. If $B_E=\langle\tau,y\rangle$ and $g\tau,gy$ both satisfy the opposite condition, the extra $g$-projection cannot be eliminated by arbitrary choices of the graph. Indeed $D_g$ annihilates both $\tau,y$ at the donor. A vector supported there giving the new input in $D_g/D$ therefore lifts to an element $\xi$ of $\mathscr H$ because the image in $U/D$ is the joint kernel of $\tau,y$. Its active entry is unramified. Subtract the suitable multiple of $\beta$ to make it zero. Then $g\xi$ is a pure global first threefold row independent of the rows with scalar projections in $D$. In particular a desired rank count omitting this row is false even when it was designed to have the correct numerical difference.

## 2. Additional scalar odd rows can detect that input

Suppose instead $d_E=-1,d_B=0$. Adjust by the positive donor just described and the requisite ordinary equal decrements. Use
$$
 A_E=\langle\alpha,\beta,\gamma\rangle,\qquad
 B_E=\langle\tau,y,z,w\rangle .
$$
Retain the no-defect, rank-three coupled, and active hypotheses of fifth.md §6. Let $P$ have dimension $p$, now including the new pure $g$ input and the active projected input, and let $X\subset P$ denote the former one-dimensional subspace. Thus $P/X$ maps isomorphically onto $T/G$. The new $z,w$ have the following local data.

* Give $z$ a component on the donor in $D^\perp$ detecting the new $D_g/D$, and $w$ a nonzero unramified component at $v_*$. The crossed components are zero. Also $y=0$ on these two summands.
* Choose $z,w$ on disjoint identical coupled pairs by opposite multiples of $\tau$. Each pair is disjoint from all the $\gamma$ pairs. Use a sufficient number of copies of the comparison places to arrange this. Then $1,r,s,z/\tau,w/\tau$ have rank five on these old projected readings. If a wild input was needed for $1,r,s$, interpret it as in fifth.md §6. The two additional readings on the opposite pairs are independent without affecting that argument.
* Give both new rows private direct coordinates, supported on sites with $\rho\ne0$ unramified, $\tau$ ramified and $\alpha=\beta=0$, using $z_j=d_j\tau_j,\ w_j=e_j\tau_j,\ y_j=0$. Vary $d_j,e_j$ independently of the unramified $b_j/\rho_j,\psi_j/\rho_j$ readings. These are the supplementary sites of fifth.md §6. Take $d_j=e_j=0$ on the original private $\gamma$-detection pairs.

Then the joint kernel $K_0\subset P$ of the scalar plane readings has codimension six. The $g$-readings for $z,w$ exclude the new and active input separately, and on the rest $f\tau,fy,fz,fw$ give the four independent readings indicated above. In particular $X\cap K_0=0$. The functional of $\beta$ on $K_0$ is nonzero, by the additional independent $r$-reading. Thus $K_0$ injects into $T/G$.

Write $u=\dim U/D$. Here $\dim E=u+1-p,\ \dim\mathscr H=u-1$, so for $J\cap E=0$ the desired $\mathscr Y$ has dimension $p-2$. Take
$$
   \alpha,\ \beta,\quad p-7\text{ further duals completing }\beta
          \text{ on }K_0,\quad
   \theta_{f\beta},\theta_{g\beta},\theta_{f\gamma}.
$$
As in fifth.md the further duals kill $G$, and the three last tests on $G/E$ kill $[\sigma],[y]$ and are dual to the specified costs. Use the private supplementary components with readings $1,c_j,q_j,d_j,e_j$ to kill $\tau,b,\psi,z,w$, where $b_j=c_j\rho_j,\psi_j=q_j\rho_j$ and redundant $\psi$-rows are omitted. Disjoint opposite-pair coordinates give independence of the tests modulo $D$. The prescribed annihilators $J_0=\langle\tau,\sigma,b,\psi,y,z,w\rangle$ meet $E$ trivially by the same five rows and independence of $[\sigma],[y]$. Their intersection with $D^\perp$ is precisely the desired four-dimensional scalar row space by the rows $1,c_j,q_j$ on $D_j$. Thus §1 of auxiliary.md for the single rank $Q_1=E^\perp$ completes the graph, with the prescribed subspace $\mathscr Y+\langle\gamma\rangle$. At $K_0$ inputs the further duals and $\beta$ force vanishing. The three cuts on $FR$ leave exactly
$$
 A_P=\langle t_f,t_g,v=gy\rangle,\qquad
 B_P=\langle t_e,G_\alpha,G_\gamma\rangle.
$$
The enlarged middle test condition still holds at $v_*$ because the separate $C(g\beta)$ dual has been retained. These statements use the same Grassmann and temporary $\gamma$ selection conventions as fifth.md. The extra $z,w$ can be included at the first operation since all the specified additive scalar characters annihilate them, and no further restriction on the two supports arises at later common-line sites.

## 3. Why this is not yet a fifth-letter solution

One can seek the alternating primary entry on $z,w$ to be nonzero, using the independent commutator of these two odd characters over the ordered $y$ kernel. This leaves only the genuine $\tau,y$ in that radical. With the usual scalar primary on $\beta,\gamma$, the parity argument makes $\alpha$ genuine. But a gauge-prescribed scalar second $Y_0$ over $\alpha$ can still differ from a genuine one by a linear combination of all four odd scalar first classes. Only the $\tau,y$ shifts are known to be genuine. In fact the $z$-shift is detected by the new $g$ input and the $w$-shift by the active one. Such a shift changes the second letter of $P$ itself. The final $\lambda^2 f\beta$ correction cannot absorb a failed second letter.

In terms of the scalar obstructions it is necessary to control both $\mathcal O_E(\alpha+\lambda Y_0,z)$ and $\mathcal O_E(\alpha+\lambda Y_0,w)$ once the other entries are fixed. The primary on $z,w$ identifies precisely these two coordinates of the discrepancy. This is the same specified-lift issue as in C22/auxiliary-middle.md §4. The first ranks and literal matching of a formal $Y_0$ do not address it.


## 4. The smaller graph if $\alpha$ is ordered

This variation, suggested by C04, uses
$$
 A_E=\langle\alpha,\beta\rangle,\quad
 B_E=\langle\tau,y,z\rangle,\quad
 A_P=\langle t_f,t_g\rangle,\quad
 B_P=\langle t_e,G_\alpha\rangle .
$$
Keep $d_E=-1,d_B=0$ and the positive donor. Omit $\gamma,w$, and at the active site put $y=-(z_e/z_f)\beta$ with the entries of the isotropic generator denoted by $z_e,z_f,z_g$, so that $Y=0$ there. Use $z$ as in §2, zero at the active site. Then $gy,gz$ exclude the active input and positive donor input separately. The remaining $f$-readings of $\tau,y,z$ have rank three, and $\beta$ detects the joint kernel by the independent $r$-reading. There are $p-5$ remaining projected inputs and $\dim\mathscr Y=p-2$. Use $\alpha,\beta$, the $p-6$ duals completing $\beta$, and two independent tests of $C(f\beta),C(g\beta)$ modulo $[\sigma],[y]$. The latter independence holds by restriction first to the counted coupled inputs, then to the active one. As before use independent private direct profiles $1,c_j,q_j,d_j$ and the same completion. This gives exactly the displayed first ranks.

With a genuinely ordered $\alpha$, one *sufficient* further scalar condition is zero primary on $y,z$ and secondary $(\beta,z)\ne0,\ (\beta,y)=0$. Indeed both primary radicals modulo torsion and $\alpha$ have dimension at most one on the additive side and two on the odd side. The nonzero secondary forces both finite radicals nonzero, and the odd one is odd by the parity calculation in middleprobe.tex. Thus it is one-dimensional and its secondary kernel is zero. This forces $y$ genuine. A difference over $y$ in its next letter then lies in $\langle\alpha,\beta\rangle$ on the scalar side, permitting the final $f\beta$ correction of scalar-audit.md §2. This argument presupposes appropriate local matching of that letter modulo the stated global first group. A general prescription of those secondary entries has not been established.

## 5. Finite checks

[check_opposite.py](check_opposite.py) verifies 24 models for §2 and another 24 for §4. Each includes independent supplementary $b,\psi$ readings, the positive $g$ input, the active site and rank-three coupled inputs. It tests the actual subspace ranks, both graded groups and the middle cost cuts. It does not address scalar secondary or genuine-lift restrictions.


## 6. Replacing the two extra odd rows by a different pair of primary tests

Here is the first graph for C22's variant, preserving the ranks of §2. It uses two positive donors $X_1,X_2$ as in §1 and one negative donor $N$ with $D_g\subset D$ of codimension one. Assume the indices $d_E=-1,d_B=0$, no other plane defects, the rank-three coupled array of §2, and a single active place. For the following construction take a tame coupled zero pair $r=d=0$, enough copies, and retain the independent $\alpha,\beta,b,\rho$ and any additional $\psi$ on the same terms as in §2.

Use
$$
 A_E=\langle\alpha,\beta,\gamma\rangle,\quad
 B_E=\langle\tau,y,z,w\rangle,\quad
 A_P=\langle t_f,t_g,U=(0,gz)\rangle,\quad
 B_P=\langle t_e,G_\alpha,F_\gamma=(0,f\gamma)\rangle .
$$
Give $y,w$ mutually independent detections of the two new $g$ inputs by putting them on the respective positive donors in $D^\perp$, nonzero against the indicated $D_g/D$, with the crossed entries zero. As in §4 use $y=-(z_e/z_f)\beta$ at the active place. There $z=w=0$, and $z=0$ at all donors. Give $\gamma$ a nonzero component in $D/D_g$ at $N$, its own private direct detection pair, and zero elsewhere. Thus $f\gamma$ is pure but $g\gamma$ is excluded already by the plane projection. The conditions of §2 on supplementary coordinates still apply, with the $z,w$ coefficients independent and zero on the $\gamma$ pair. When a prescribed coefficient of $z$ is nonzero on a direct site one can take $b=0$ there, using other direct sites for the required independent $b$ profile. Give $w$ an opposite pair on identical coupled sites.

For a fixed nonzero $B$ put $z=c\tau$ at the coupled sites. Choose the sign on every $d\ne0,r\ne0$ site so $d=r$. Then $r+d\ne0$ whenever $r\ne0$. The equation
$$
                           c(r+d)=B r
$$
is soluble at every site. Take $c=0$ where $r=0,d\ne0$, and choose differing values on identical zero pairs. This gives rank five on $1,r,s,c,w/\tau$, since the $w$ pair can use constant $c$ at a different pair of copies. This local equation describes the second middle cost of $gz$ after adding $fB\beta$: the divided $g$ torsion gives $c b$ in the middle and $c f\beta$ off-axis, and removing the excess $f(c-B)\beta$ costs $(c-B)r\tau$. This uses the coupled normalizations of single-active.md. At the active site a local second with first zero and second plane $fB\beta+gM$ requires $M=-k B\beta$. These checks concern the indicated local slope conditions only.

Let $p$ include the two new pure inputs and the active projected input. The plane readings $f\tau,fy,fz,fw,gy,gw$ have rank six. Their kernel $K_0$ contains an input with active ramified component. Indeed take that component, correct any $f$-readings by coupled inputs, then correct $gy,gw$ by the two pure $g$ inputs. Its middle can be chosen so the $\beta$ reading is nonzero, since the independent $r$ row on the coupled part permits free change of that reading. The two pure inputs meet $K_0$ trivially. Every $K_0$ input has an actual lift in $F\mathscr H\cap\Pi$: correct the possible $g$ defect at $N$ uniquely with a multiple of $g\gamma$. Thus there is no further section kernel to cut out. On $T/G$ the map from $K_0$ is injective.

Now $\dim E=u+2-p$ and $\dim\mathscr Y=p-3$. Use $\alpha,\beta$, another $p-7$ readings completing $\beta$ on $K_0$, and two cuts on $C(f\beta),C(g\beta)$. The other readings kill $G$, so neither the lift nor the negative correction above affects them. Independence of the cuts modulo $[\sigma],[y],[z],[w]$ follows first from the five coupled readings for $C(f\beta)$, then the active reading for $C(g\beta)$. Dually $\sigma,y,z,w$ are independent modulo $E$ on the coupled part. The direct profiles and private coordinates of §2 therefore give the same completion, with $\gamma$ already detected on its private pair. On $FR$ only $f\alpha,g\alpha,f\gamma$ lift globally. The opposite rows displayed above are present and the index proves exactness. One may retain an independent $H=(h,f\beta)$ by removing the first cut, imposing $h$ with the corresponding cost and a fresh independent direct profile, and adding one private pure additive test. This adds the opposite private row as in ordered-graphs.md §4.

[check_opposite.py](check_opposite.py) verifies 24 additional models, using all three zero-$b(I)$ slopes and one nonzero-$b(I)$ slope at each of the three possible $r$'s. The script tests the unaugmented case, with $H$ excluded. In each model the two input directions, single missing direction, coupled slope condition and exact simultaneous first groups are checked. No higher global prescription is inferred. In particular, when $\alpha$ is ordered and $Z_0$ is a prescribed formal second over $y$, the unknown $\beta$ coefficient in $Z_{\rm true}-Z_0$ may be detected by the fourth comparison against $F_\gamma$ through the nonzero scalar primary on $\beta,\gamma$. The bottom coboundary does not give a free global Selmer shift by $f\beta$ in this graph. Also the availability of $gz$ as a first row does not make the correction $\lambda gz$ genuine on the scalar side when $z,w$ have nonzero scalar primary.

## 7. A general lower bound for the pure $g$ rows

The forced input of §1 is part of a dimension constraint for *any* number of direct positive and negative places. Use $D\subset U$ as before, and put
$$
              D_g^0=\{x\in U:(0,gx)\in L\}.
$$
The superscript denotes purity, as opposed to membership in the plane projection. Assume $D_g^0=D$ away from the following summands:

1. Direct positive summands, where $D_g^0\supset D$ with total extra dimension $x$.
2. Direct negative summands, where $D_g^0\subset D$ with total missing dimension $n$.
3. Active split rank-one summands, each with $D$ unramified of dimension one and $D_g^0=0$. Write $a$ for their number.

The same argument uses only the resulting dimensions. Write $X=(D+D_g^0)/D,\ Z=D/(D\cap D_g^0)$. Thus $\dim X=x,\ \dim Z=n+a$. Let
$$
 R=A_E,\quad B=B_E,\quad r=\dim R,\quad b_0=\dim B,\quad
 \ell=\operatorname{rank}(B\to X^*),\qquad
 S=\mathscr H\cap D_g^0 .
$$
The middle cost does not occur in this calculation. Put $X_0=X\cap\operatorname{ann}(B)$. The projection of $\mathscr H$ to $U/D$ is the entire annihilator of $B$ there, by $B=\mathscr H^\perp\cap D^\perp$. For $p\in X_0$ choose lifts $u\in\mathscr H,\ v\in D_g^0$. The difference $u-v\in D$ defines a canonical linear map
$$
          \Delta:X_0\longrightarrow Z/\operatorname{im}(R).
$$
It is well defined because the two choices vary by $R$ and $D\cap D_g^0$. Its kernel is precisely the image of $S$, since vanishing of the difference modulo these two subspaces lets one make the lifts equal. Thus for $c=\dim\operatorname{im}(R\to Z)$,
$$
 \dim S=(r-c)+(x-\ell)-\operatorname{rank}\Delta
              \ \ge\  r+x-\ell-n-a.                            \tag{6}
$$
The excess over this lower bound is the cokernel dimension of $\Delta$.

In the external-$g$ geometry of C18/excess.md, when $d_B-d_E=x-n$, this reads
$$
                   \dim S\ \ge\ d_B+b_0-\ell-a.               \tag{7}
$$
For one active place, $d_B=0$ and only $G_\alpha$ pure, one necessarily needs $\ell\ge b_0-2$. Every scalar odd $q$ with $gq$ pure in the opposite first group is in the kernel of $B\to X^*$ by local duality. Thus there can be at most two independent such scalar rows, including $g\tau$. If in addition $gy$ is pure, the two fill that kernel and all other odd scalar directions must be detected by the positive inputs. In particular, for §2 adding more negative donors together with a balancing number of positive donors cannot make the two extra odd corrections both pure. For the rank profile of §6, with $gz$ pure, it is $y,w$ which must give independent detections. A change $Y\mapsto Y+c y$ alone therefore cannot absorb an arbitrary nonzero $w$ shift at second order. The count is independent of the graph section, the choice of direct profiles and the number of additional pure middle rows.

More generally, suppose $y$ is ordered, the other odd scalar first rows form a nonsingular primary block modulo $\tau,y$, and the only pure $g$ threefold row in grade $B$ is $G_\alpha$. With the same indices and one active place, a prescribed $Y$ over $\alpha$ modulo all scalar odd first rows is insufficient for a correction by *all* their possible variations if $b_0\ge4$. At least $b_0-2$ independent rows are detected on $X$, while the genuine adjustments by $\tau,y$ have rank at most one on $X$ since $g\tau$ is pure. A detected difference changes the second plane and cannot be repaired solely by third-letter shifts. This does not assert that the discrepancy actually takes all those values. It identifies the minimum information beyond an unconstrained formal second lift.
