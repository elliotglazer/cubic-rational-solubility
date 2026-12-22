# Simultaneous separated first minima with five outputs

Use quadratic.md and its analytic assumptions. This note concerns the full order-108 two-sign case, on one fixed totally imaginary number field $k$ of degree prime to three over the rationals. We retain the normalized factor identifications of C10/euler.md, the actual first line mark and the active local descriptions of C10/stopping.md. No prime-value hypothesis for a high-degree polynomial is needed in this note. We do not claim a lift on the original fivefold.

## 1. Statement and old local hypotheses

Write $K=k(D)$, $L/k$ for the line field, $\chi,\sigma$ for the cyclotomic and ordering signs and $s=\chi\sigma$. Use the three rows
$$
\begin{array}{c|cc}
 &A&B^\mathrm{opp}\\\hline
 E_1&s&\sigma\\
 B&(s,\chi)&(\sigma,1)\\
 W&(\sigma,\chi)&(s,1)
\end{array}
$$
with the **mixed row reversed** from simultaneous.md. The signs in each column refer to the residual coefficient modules. A pure inverse local condition on a coordinate means that the other coordinate is zero. The dual condition is the opposite projection allowing an arbitrary other coordinate. All old conditions are Kummer and the two full systems are exact local orthogonal complements.

Take the scalar of quadratic.md written
$$
 T=\frac{C E N}{16a^2d^2},\qquad w=a+dD,\quad C=a-d,\quad E=a+d,\quad N=w\bar w .
$$
Use the letters $V=[w/\bar w]$ for the resulting sign-$s$ class and $H$ for the actual point class $[s_0]$ of quadratic.md modulo torsion, with $s_0$ denoting its rational function there. The anti-invariant component of $H$ on the ordered pair is $V/2$ plus a fixed multiple of $\psi$, and its invariant component is
$$
          [E]-[a]-[d]+[N]/2+\text{constant}.
$$
Both claims follow by expanding $s_0=L_-w/(2ad\bar\nu)$, since $L_-=-qE/2$. In particular neither of the two variable parts is zero.

Assume local scalar classes at the original places for which the line mark is locally Kummer. Every new place of noncube scalar order in this note has line Frobenius of order one or two, so the inflated line class is locally zero in cohomology there. Require the following.

* At least one active place has scalar class $t=0$ and $V$ nonzero unramified. A further active place has $t=-\alpha$. Here $\alpha=[q]$ and active means $3\nmid v(q)$ at a split prime different from three. Take all active places split for both signs. The conditions used at these two places are those of simultaneous.md §1 and mixedzero.md §3.
* Including the five outputs specified in §2 below, the required Euler differences in the displayed orientations are $(1,3,0)$. The rows on the first coordinate satisfy one of the following two hypotheses. Either both inverse scalar conditions on the pair and the mixed surface are contained in the respective distinguished conditions, or the inverse Euler differences satisfy
$$
 e^i_{W,s}=1-d_0,\qquad e^i_{W,\sigma}=-1-d_0,\qquad
 e^i_{B,s},e^i_{B,\sigma}\le-20                         \tag{1}
$$
for $d_0\ge0$, with the two mixed inverse systems dual if $d_0=0$. Use C10/denomstop.md §3 for these definitions. Formula (1) refers to the final first systems, including the output signs.

The requirement on $V$ is realizable locally at any active pole after sufficiently large unramified degree prime to three. Choose $D\equiv1$ after ordering and put $z=(a-d)/(a+d)$ in the residue field. Then $V$ reduces to $[1/z]$ and $T$ to $(z/(1-z^2))^2$. Choose $z$ a noncube with $1-z^2$ in the same cube class. For example choose a fixed noncube $c$ and impose $z=c x^3,\ 1-z^2=c y^3$ with both variables units. The curve $1-c^2x^6=c y^3$ is geometrically integral and smooth on this open set in residue characteristic prime to six, with bounded genus, so the usual finite-field curve bound suffices. Other local scalars are available near $a=d$ as noted in quadratic.md.

**Conclusion.** Subject to these hypotheses the three first dimensions can be achieved on one scalar, in the respective pairs
$$
                 (1,0),\qquad (3,0),\qquad (1,1).            \tag{2}
$$
Under the stated rank parities and three-primary finiteness these exhaust the Kummer images. The exchange row uses the independent point of quadratic.md and the fact that its rank is even, hence at least two. The other two rows have odd rank. The total first torsion dimensions are respectively zero, one and one by the sign modules, since a new split ramification kills higher torsion. As in simultaneous.md §5, vanishing of the first kernels on Tate–Shafarevich groups on both signs implies vanishing at three by composition.

## 2. Output signs and two private characters

Use the single prime outputs $r_a,r_d,r_C,r_E,r_N$ of quadratic.md with respective signs
$$
         (+,-),(+,-),(+,-),(-,+),(-,+).                    \tag{3}
$$
The last prime is under the output prime of $K$. At all five insist that the lift to the line group has order two. The matrix construction also uses an arbitrarily large but fixed collection $Q$ of selected primes splitting completely in $L$, each at a root of label $a,d,C$ with that form of order one, the others and $N$ units. The unramified scalar reading at such a place can be chosen arbitrarily since the order in the scalar is a unit modulo three. Crucially
$$
                              V|_Q=0                         \tag{4}
$$
since the three specializations of the ratio are $-1,1,P^{-1}$ up to ordering and $P$ becomes a cube. The same convention applies to all auxiliary pivots.

We give details ensuring the rays and the extra first-layer constraints. Choose two private primes splitting in $L$ and in the field of the cube root of two, with one character
$$
             h_0\in H^1(k,1),\qquad h_\sigma\in H^1(k,\sigma)
$$
respectively ramified with nonzero inertia at just its own private prime outside the original support. Each vanishes at the original places and at the other private prime. Indeed choose the first prime split on all dual classes unramified off the original set. Poitou–Tate gives the character with prescribed nonzero inertia, unrestricted Frobenius, zero old local classes and unramified elsewhere. Choose the second similarly with the first prime and character included. At each prime take $d$ near zero and $a$ a unit, with scalar ramified on precisely the line of the character there. Thus the individual characters lie in every corresponding inverse old condition, and (4) holds at both private primes as well. Here one can arrange the order of $d$ to be one since only the line matters.

At all selected primes impose $h_0=h_\sigma=0$. At the outputs arrange
$$
 \big(h_0(F_{r_j})\big)_{j=a,d,C,E,N}=(1,1,1,1,2),\qquad
 h_\sigma(F_{r_E})=1,\qquad h_\sigma(F_{r_N})=0 .             \tag{5}
$$
For $h_0$ use the common local scaling of $(a,d)$ at its own prime. Indeed the five forms there have classes
$$
                (u,u+t,u,u,2u)
$$
for a freely chosen unit class $u$. This uses $[2]=0$ there. The class $t$ cups trivially with $h_0$, while $u$ can give any invariant. Global reciprocity applied to the five forms gives exactly the first prescription after choosing $u$ with the appropriate sign. The character $h_\sigma$ pairs with $V$. All its local pairings away from the quadratic output vanish, by its old zeros, (4) and unramifiedness. Thus its last reading is forced to be zero, since $V$ has nonzero inertia there. The value at $r_E$ is unrestricted by abelian reciprocity over $k$, since $\sigma$ is a nontrivial sign. One selects it in a frame over the ordering, so only nonvanishing is needed.

The quadratic sign rays in (3) can be set independently before the private primes are chosen. At an additional good place have one linear form of order three and all others, including both components of $w$, units. This changes precisely the two sign conditions on its output, by the signs of the added place, which can be chosen independently by Chebotarev. For $r_N$ use a place split in $K$ with one component of $w$ of order three and all linear forms units, toggling the cyclotomic sign over $K$. All these changes have trivial scalar inertia. Include the new places in the original set before computing the private characters. Contributions from the later private and selected primes to the quadratic sign conditions are trivial since they are split. The finite initial support can first include all small and bad primes of the analytic theorem. Later extensions of the Frobenius data below ramify only on the already fixed support or at selected primes, where the local inputs are prescribed.

Here is the freedom in the remaining fixed Frobenius conditions, used below. At the three positive outputs $r_a,r_d,r_C$, choose arbitrary evaluations on any independent set of sign-$\chi$ global classes unramified outside the old and selected places, modulo the inflated line $\alpha$. These evaluations are read in chosen frames, as usual for conjugacy classes. On $\Gamma_L$ the indicated restrictions are independent. Their added kernel in the fixed Galois data is a vector space with conjugation sign $\chi$, on which the relevant Frobenius has sign positive. A lift over the order-two line element can therefore be modified freely there. The added kernel has no abelian quotient for the full action. Similarly $h_\sigma$ at $r_E$ is adjustable. More explicitly the only additional one-dimensional restrictions in these data are those on $h_0,h_\sigma$ and the chosen Kummer classes. The line field itself has abelianization the two signs since $(-,+)$ inverts both positive abelianization coordinates. Thus over $k$ the abelian rays see just the signs and $h_0$. Over $K$ they see the cyclotomic sign, $h_0$ and $h_\sigma$ since the remaining involution still inverts both positive coordinates and the Kummer classes. Their forced values were exactly checked in (5), equivalently by reciprocity over $K$ with $w$ and restriction of the two characters. The required finite groups have normal three-subgroup and elementary abelian two-quotient, so quadratic.md applies. The selected primes, their sources and all fields in these assertions are chosen **before** the analytic search. No symbol between two outputs is prescribed.

## 3. The full linear problems and two eliminations

Let $S$ be the old finite set, including the private primes. Include beforehand enough good places to kill the class groups modulo three of the sign field and line field with these places removed. At the additional old good places take inputs with all factors units and the usual unramified conditions. Write $R$ for the five outputs. For any row with first module $U$ take the map
$$
 H^1_{S\cup Q\cup R}(k,U)\longrightarrow
       \bigoplus_{v\in S\cup Q\cup R} H^1(k_v,U)/\mathcal L_v .     \tag{6}
$$
The notation on the left means unramified elsewhere. We use (6) also on the inverse scalar systems with their opposite projected conditions. The kernel is the required Selmer group. The cokernel identifies by local duality with the dual of the opposite Selmer group. This follows from Poitou–Tate since a class unramified elsewhere and locally zero at $S\cup Q\cup R$ is zero. Indeed after the sign extension of degree prime to three this last assertion follows from the class-group choice. The same choice makes the unrestricted residue map outside $S$ onto arbitrary finitely supported inertia values, with the necessary local signs, by Kummer over the sign field and restriction-corestriction.

At $Q$ each coordinate of the local condition is the scalar graph
$$
                          f=t(F)m,                               \tag{7}
$$
where $f,m$ are Frobenius and inertia and scalar inertia is one. At a positive output only $1,\chi$ have local cohomology, with the same graph. These descriptions follow after passing to the at-most-quadratic splitting of the lines and using the first-kernel torsion calculation of C10/euler.md §1. At the two negative outputs, $s,\chi$ have only an inertia coordinate, with full local condition. The other two signs $\sigma,1$ have only Frobenius, with local condition zero.

First consider an $s$ coordinate. Pair it with $h_\sigma$ globally. The old $S$-pairing descends to the target of (6) since $h_\sigma$ is in the appropriate pure opposite conditions there. All $Q$ pairings are zero. By (5) the output contribution is a nonzero fixed multiple of the inertia at $r_E$. Hence (6) has a pivot on this residue. Restrict to zero residue there and remove the corresponding old equation. Likewise for a $\chi$ coordinate use $h_0$. With the order of the five output residues as in (5), the resulting restriction is
$$
           c=(c_a,c_d,c_C,c_E,c_N),\qquad
                    c_a+c_d+c_C+c_E-c_N=0.                     \tag{8}
$$
Remove the corresponding old equation. These two operations preserve the kernel and cokernel, since the residues were freely available. They remove no graph equations at $Q$ or the three positive outputs. In particular a functional on the surviving target can be tested there by the ordinary opposite inertia entries. One may adjust by the removed old functionals to identify it with an annihilator on (6), leaving exactly those entries unchanged.

Put $\Sigma=S\cup Q$. The remaining $s$ classes in the domain are uniquely
$$
             x+hV,\qquad x\in H^1_\Sigma(k,s),\quad h\in\mathbf F_3,
                                                                    \tag{9}
$$
since the nonzero residue of $V$ outside $\Sigma$ is at $r_N$ alone. A prime factor of the multiplier $\beta$ in quadratic.md contributes zero modulo three. The remaining $\chi$ classes are uniquely
$$
 y+Z(c),\qquad y\in H^1_\Sigma(k,\chi),\qquad
                 Z(c)=c_a[a]+c_d[d]+c_C[C]+c_E[E]+c_N[N].         \tag{10}
$$
For the mixed $\sigma$ coordinate the domain remains $H^1_\Sigma(k,\sigma)$ since no output has available inertia. Its Frobenius constraint at $r_N$ is a fixed linear combination of its old local values by pairing with $V$ using (4). Its Frobenius functional at $r_E$ may be fixed arbitrarily on a basis of this space with value one on $h_\sigma$ and with a choice of frame. Indeed there is no inflated $\sigma$ class, and adding these characters to the field prescribed at $r_E$ leaves the abelianization over $k$ unchanged. They need not be prescribed at the quadratic prime.

We give the graph defects of (10) explicitly. At root type $i=a,d,C$ subtract $c_i t$ from $Z(c)$. The remaining expression is regular there. The common local scaling cancels by (8), at both selected and output primes. Since $[1-D^2]=2[2]-\alpha$ and $\alpha$ is locally zero there, the readings are those of the following fixed old characters:
$$
  R_a=(c_N-c_a)[D^2]+c_a[2],\qquad
  R_d=c_d[2],\qquad
  R_C=(c_C+c_E-c_N)[2].                                      \tag{11}
$$
Indeed at $a=0$ take $d=1$, giving $C=-1,E=1,N=-D^2$. At $d=0$ take $a=1$. At $C=0$ take $a=d=1$, giving $E=2,N=1-D^2$. The factor in $t$ from the denominator sixteen is $-[2]$ modulo three. Substitution gives (11). Thus the graph equations on this coordinate are
$$
   y(F_i)-t(F_i)y(\tau_i)+R_i(F_i)=0\quad (i\in Q),\qquad
   y(F_{r_i})+R_i(F_{r_i})=0\quad(i=a,d,C).                    \tag{12}
$$
In the first formula the subscript of $R$ denotes the selected label. The second formula involves no unknown scalar unit, since $y$ is unramified there. The $s$-coordinate graph depends only on $x$ in (9) by (4).

## 4. The available matrices

For each of the three labels $a,d,C$ take sufficiently many selected primes in $Q$ so that their reference evaluations span the full dual of the old additive space on $\Gamma_L$ unramified off $S$, modulo the two directions $h_0,h_\sigma$ which are required to vanish. This uses Chebotarev as in oneprime.md §3. In particular it tests all old signed classes on restriction, except these two and the inflated $s,\chi$ lines $\psi,\alpha$. The latter description follows from the positive abelianization of the line group. The same spanning is imposed for each label **separately**.

Let $m$ denote the number of these selected primes before insertion and elimination of auxiliary pivots. With the bases and identifications of (6)–(12) one can add the following arbitrary matrices to the linear problems, simultaneously on all systems.

* A square matrix $C_s$ of size $m$ acts from the selected inertias of $x$ in (9) into its selected graph equations. Its transpose acts on the $\sigma$ coordinate from its selected inertias into its selected graphs.
* Independently, a matrix $C_\chi$ of size $(m+3)\times m$ acts from the selected inertias of $y$ in (10) into the selected and the three positive output graphs (12). This is the **same** matrix on the pair and on the mixed rows as oriented in §1.

Here are details of the variation, including what is held fixed. Choose bases of the old global spaces and a source for each selected scalar residue as in oneprime.md §3, using paper/affineswitch.tex. Their old local readings are fixed by the chosen scalar columns before the actual primes are chosen. One can equally take each source by projecting the regular source to the given sign. The coefficients of $V,Z(c)$ at $S$ are fixed by the old local inputs. The two eliminated old equations are fixed by (5). In (11) the readings at selected primes are fixed old readings. The two negative Frobenius functionals on the mixed $\sigma$ coordinate are fixed as in §3, since the old coordinates of the sources are fixed.

The mutual symbols of the selected sources can be varied exactly as in oneprime.md §3. Their private inertia allows arbitrary prescribed cross readings in one direction by Chebotarev. Reverse entries have the signed transpose law up to fixed terms from the old columns. The four sign evaluations on the regular group ring are independent, as is already seen on the complement of order four. Thus off-diagonal entries in the two sign matrices are arbitrary. For the diagonal use the identity-reference auxiliary pivots of that proof, all with label $d$. They have zero old column, zero readings in (11) and (4), and zero references on the old data. Set to zero their $\chi$-source readings at the positive outputs and their $\sigma$ readings at $r_E$. Their latter readings at $r_N$ are automatically zero by (4) and their zero old columns. A scalar unit makes both pivot values nonzero since at most two values are forbidden. Three such candidate pivots on one main diagonal of one sign pair give two identical nonzero increments by pigeonhole, using the indicated cross entries equal to one in both orientations of that pair and zero in the other. Keep zero, one or two to give any desired increment. Since old and output rows and the extra columns of (9)–(10) do not meet these pivots, the elimination introduces no further change. A residue vector on the main coordinates vanishing on a particular sign then has zero auxiliary entries on that sign as well in either kernel.

Finally at each of the three positive outputs one may demand zero readings on **all old** $\chi$-classes, hence also zero in (11), and arbitrary readings on the $m$ main $\chi$-sources. They are independent of the old classes modulo the inflated line by their separate private residues. This is precisely the last freedom of §2. These rows need no reciprocal reading calculation at a selected prime, since (10) already supplies the four-dimensional output lift by actual functions. This proves the asserted rectangle, independent of $C_s$. All matrices concern differences from one fixed linear problem, so constant terms in signed exchange require no choices of self symbols.

## 5. Scalar-coordinate minima

Call a kernel element invisible on the variable columns if its input vector for the currently variable matrix is zero, and a cokernel element invisible on the variable rows if its functional on those graph rows vanishes. These descriptions are invariant under the pivot eliminations of §4.

For $E_1$ an invisible kernel element is of form $x+hV$ in (9) with $x$ unramified outside $S$. Its evaluations at $Q$ vanish by (4) and (7), so $x$ is a multiple of $\psi$ by the spanning references. Indeed on $\Gamma_L$ the only excluded directions have signs $1,\sigma$, different from $s$. At the retained active zero-scalar place the distinguished condition is the ramified line and $V$ has nonzero unramified component. Hence $h=0$. The entire invisible kernel is the marked line. An invisible cokernel element corresponds to an opposite $\sigma$-class with zero residues on $Q$. No residue is possible on $R$, leaving an old class. By (7) its evaluations on $Q$ vanish, so it is a multiple of $h_\sigma$. The value at $r_E$ in (5) excludes this class. Thus the invisible cokernel is zero.

We recall the elementary matrix bound used here. Consider a fixed map plus $Q_1^{\rm t} C P_1$ for a uniform rectangular matrix $C$ over $\mathbf F_3$. Quotient its fixed right and left kernels invisible under $P_1,Q_1$, of dimensions $a_0,b_0$ respectively. Then on the quotients there is no right kernel in $\ker P_1$ and no left kernel in $\ker Q_1$. The full-rank calculation of simultaneous.md §4 applies. If the original difference between dimensions of domain and target is $e$, the surplus of rows in the quotient is $j=a_0-b_0-e$. For $j\ge0$ the probability of a right kernel exceeding the invisible one is at most $3^{-j}/2$, and at $j=0$ it is at most $4/9$. This follows by reducing to a uniform rectangle and bounding its rank failure by the tail of $\sum 3^{-i}$. In the square case success is at least $(1-1/3)(1-\sum_{i\ge2}3^{-i})=5/9$.

The distinguished row therefore attains $(1,0)$ with probability at least $5/9$. If both inverse systems on the two other rows are contained in the distinguished ones, the following conditions then hold simultaneously:
$$
  A^i_{B,s}=A^i_{B,\sigma}=0,\qquad
  A^i_{W,s}=\langle\psi\rangle,\qquad A^i_{W,\sigma}=0.        \tag{13}
$$
Here we use notation $A^i_{F,l}$ for the inverse Selmer on the indicated sign, independently of which orientation has that sign. The pair cannot have a pure $\psi$ by the good exchanged axis at the active zero-scalar place, whereas $\psi$ on the mixed marked line is present.

Under (1) instead, the same random matrix $C_s$ works. In an inverse $s$-system the invisible kernel is as before, except that $V$ is excluded also on the pair by its inverse condition zero at the retained active place. Thus its size is as desired in (13). For the projected $s$-system on $W$, the same argument still excludes $V$, since both coordinates have ramified-line conditions there. On the pair the projected invisible $s$-space has dimension at most two, from $V,\psi$. The invisible $\sigma$-kernel is zero on every system, inverse or projected, by the same argument with $h_\sigma$. This reasoning applies to the opposite systems as well, since the transpose variations and (6) give the corresponding dual calculation. Thus the two inverse mixed systems each have surplus $d_0$. For $d_0=0$ the two events coincide by duality, and otherwise their failure probabilities sum to at most $1/3$. For the pair each surplus is at least eighteen. The union bound $4/9+4/9+3^{-18}<1$ gives (13) together with the distinguished minimum. More generally **any** inverse differences for which the same events can be achieved suffice for the following step.

## 6. The common rectangular matrix

Fix $C_s$ giving (13) and the distinguished minimum. An invisible kernel on the $\chi$-columns of §4 has its $y$ in (10) unramified outside $S$. Equations (12) on each label separately give
$$
      y=-R_a=-R_d=-R_C\quad\text{on }\Gamma_L .
$$
Again the two omitted character directions have different signs. Both $[2]$ and $[D^2]$ are nonzero on $\Gamma_L$. Indeed neither is a multiple of $\alpha$ on $k$, since the active split pole has nonzero valuation of $q$ modulo three and both constants are units there. The two rational classes themselves are noncubes, using the valuation at two for the first and $v_3(D^2)\equiv1\pmod3$ for the second. These facts persist over the prime-to-three field, and only the inflated $\alpha$ could vanish on the line kernel on this sign. Now (8) gives
$$
         R_d-R_C=(c_a-c_d)[2],\qquad
         R_a-R_C=(c_N-c_a)[D^2]+(c_d-c_a)[2].
$$
It follows that $c_a=c_d=c_N$, leaving exactly the plane spanned by
$$
              (1,1,1,1,1),\qquad (-1,-1,0,1,-1).
$$
The first is supplied by the torsion Kummer and the second by $H$, on taking the $\chi$ coordinate. In fact each of these global classes has zero selected $y$-residues in the decomposition (10), directly by its formula.

On the pair subtract the corresponding multiples of the torsion Kummer and $H$. The remaining $\chi$ coordinate is inflated by the same evaluations, hence a multiple of $\alpha$. Subtract the marked line to remove it. What remains is a pure $s$ class, zero by (13). Conversely all three subtracted classes are in the invisible kernel and independent by quadratic.md §1.

On the mixed side first subtract the torsion reading. A nonzero multiple of the second vector would then give the same multiple of the $\chi$ coordinate of $H$ up to an inflated $\alpha$. This has nonzero unramified reading at the retained active zero-scalar place. Indeed its companion $s$ coordinate is $V/2$ modulo $\psi$ and these unramified readings must cancel on the ramified axis of the actual pair. On the mixed row both coordinates there have ramified conditions, so this is impossible. The remaining inflated $\alpha$ on the $\chi$ coordinate is excluded by the extra active $t=-\alpha$ place, where the projection onto that coordinate is unramified by mixedzero.md §3. We are left with a pure $\sigma$ class, zero by (13). The invisible kernel has dimension one.

Finally, on either opposite system invisibility under the selected and positive-output $\chi$-graph rows means that the sign-$1$ inertia is zero on those primes. The negative outputs allow no such inertia. The sign-$1$ class is therefore unramified outside $S$. Its selected evaluations must vanish by the scalar graphs, leaving only $h_0$, and (5) excludes it at the negative outputs. Thus the opposite invisible spaces are the pure pair $\sigma$ and pure mixed $s$ systems in (13), of dimensions zero and one.

After removing these invisible kernels and cokernels the remaining maps on both rows are square by the assumed Euler differences. The same rectangular matrix $C_\chi$ gives either minimum with probability at least $5/9$. Their intersection is nonempty. This proves (2), conditional on the stated local, analytic and geometric hypotheses. In particular the point and all three sets of first dimensions hold on the **same** scalar.

## 7. A variant with just one active zero-scalar place

The proof of §5 admits another useful range of differences:
$$
        e^i_{B,s}=0,\qquad e^i_{W,s}\le-3,\qquad e^i_{W,\sigma}\le-4 .
$$
Indeed the inverse pair $s$ event has probability at least $5/9$. Its success gives a zero opposite projected $\sigma$ space by its zero index, hence zero inverse $\sigma$ automatically. The mixed inverse events have surplus at least three in each direction, so $4/9+4/9+3^{-3}<1$ suffices.

For a denominator with a prime dividing its numerator besides three, one may arrange the following local counts, subject to the identifications in C10/euler.md and C10/denomstop.md. Use two degree-eighteen completions $K'$ of C10/denomstop.md §1 with scalars $q,1$, and pad with cyclotomic completions to a total degree prime to three. The centered contributions at these two places, in the order $(E_1,B_s,W_s,W_1)$, are
$$
                        (0,-1,0,-1),\qquad(-1,0,0,0).
$$
Here the pure pair $s$ is the signed diagonal on two identical axes after adjoining $\zeta$, since $\psi=0$ there. Its parameter is $qT/2$. For the mixed row use the coordinate comparison of C10/denomstop.md §2, now also at $T=1$ where the two first digits are opposite and nonzero, hence distinct. The two short parameters are $q/(2T),qT/2$. The cube has centered value $-1$, both noncubes of the line generated by $[q]$ have centered zero by the exceptional grades thirteen and fourteen over $K'$. These grades have opposite signs independently of which of the two possible lines occurs, since the involution at this unramified quadratic base acts by the parity of the grade. At all cyclotomic copies at three the pure pair coordinates still agree, so there is no further pure pair deficit. At a numerator prime use sufficiently many cyclotomic local completions killing $\psi$, with scalar zero. Both inverse mixed conditions on the indicated sign coordinates are zero by the split torus computation in C10/wild.md §1 and each gives a deficit one there. Both pure axes are good and identical. At a single active zero-scalar place the pair inverse deficit is one and all other active places can use $t=-\alpha$. Counting the two negative outputs and global invariants now gives the required three Euler differences and $e^i_{B,s}=0$, with arbitrarily large inverse mixed deficits. One can retain a supplementary completion of degree prime to three if the extension killing $\psi$ requires degree three, using there the nonzero unramified scalar of simultaneous.md §1.

This last variant does not cover the denominator numerator $-1$. The main proof with many active zero-scalar places does cover the first dimensions in that case under (1), but the number of such active places matters for a proposed separate return to the original lattice.
