# A third-letter obstruction to the flexible inner-defect examples

Use the notation of C18/flexible.md. Assume the signed deep ordered diagonal case of §§102–103 with $\alpha$ a nonzero multiple of $[\zeta]$, $\beta=0$, two gaps of depth at least nine in $K=\mathbf Q_3(\lambda)$, and external $g$. Thus the gap depths in $H$ are at least 27. Write $v_H(\pi)=1$, $v_H(\lambda)=3$, $\lambda=\pi^3(1+O(\pi^4))$, $\lambda^2=-3$. Write $\mathcal U_i(F)$ for the classes represented by units one to depth $i$ for the normalized valuation of the field $F$.

**Claim.** None of the three examples in C18/flexible.md permits the marked comparison aone:compare through three letters, even allowing arbitrary $y$. In fact take any
$$
 C=1+[a]\pi^8,\quad a\ne0,\qquad
 h'=1+[b]\pi^7+O(\pi^9),\quad b\ne0,
$$
where brackets on residues denote unramified lifts, and $h'$ represents $\alpha$. Assume the first-space descriptions of C18/flexible.md for $C,C^{-1}$, including $\mathscr D(C^{\pm1})\subset\mathcal U_4(H)$. The same obstruction applies. For a second-letter comparison the two available scalar corrections at grade four are the lines
$$
 R_+=\mathbf F_3\sqrt{1+a},\qquad R_-=\mathbf F_3\sqrt{1-a},
$$
where a missing root means the zero subspace. They have trivial intersection since $a\ne0$. A second-letter match requires $b\in R_++R_-$. But any such match forces a nonzero third discrepancy at grade one. The proof gives both claims.

## 1. Second coordinates after killing $\alpha$

Let $J=H(\sqrt[3]{h'})$. A uniformizer is
$$
             \omega=(\sqrt[3]{h'}-1)/\pi^2.
$$
Indeed the root minus one has $H$-depth $7/3$. Its cubic equation gives
$$
 \pi=[b]^{-1}\omega^3-[b]^{-3}\omega^7+O(\omega^9).
$$
The factor $3=-\pi^6(1+O(\pi^4))$ changes neither displayed coefficient. Consequently the restriction of $\mathcal U_4(H)$ is contained in $\mathcal U_{16}(J)$. On genuine grades four and sixteen the induced map is
$$
                          x\longmapsto c_b x,\qquad c_b=-4b^{-6}\ne0.
                                                               \tag{1}
$$
For the computation substitute in $1+[x]\pi^4+[x']\pi^5$ modulo $\pi^6$. Remove the terms of $\omega$-degrees twelve and fifteen by cubes. This does not change degree sixteen as $v_J(3)=18$. In particular the restriction of $\mathcal U_5(H)$ has zero digit there.

Normalize the first letters to $\alpha$ and $g\alpha$ by common negation where needed. We claim that the restrictions to $J$ of the second scalar and second threefold $g$-entries are classes in $\mathcal U_{16}(J)$, with respectively the following possible digits there for a common unit $\epsilon\in\mathbf F_3^\times$:
$$
            c_b(\epsilon b+R_+),\qquad
            c_b(-\epsilon b+R_-).                              \tag{2}
$$
These second coordinates are indeed characters on this subgroup since the first character vanishes and the first $g$ action has no cross term. We verify (2) with explicit sections. No assertion about equality of the two scalar first spaces is needed.

For either $B=C,C^{-1}$ use $T=(1+\sqrt{1+4z^3/B})/2$, $v_H(z)=1$, $z/\pi\bmod\pi=b$, with $[T]=\alpha$ in the local cube classes. This is possible by the expansion in C14/five-lift.md §2, unchanged modulo $\pi^{10}$ by the new $\lambda$. Subtract the section at $T^\circ$ given by that formula with any $z^\circ$ of depth five. Then $T^\circ-1$ has depth fifteen, $T^\circ$ is a cube, and its root near one has $H$-depth nine after subtracting one. On the scalar curve the two sections have first-coordinate difference $(\alpha,-\alpha)$.

Use $L(w)=(1-\zeta w)/(1-\zeta^2w)$ and $w_B=\sqrt[3]T$, $w_B^\circ=\sqrt[3]{T^\circ}$. On $G_J$ the character at the first label $0$ is zero for both sections. Thus $D_{01}$ of scalarkummer:coord is the class of $L(w_B)$ or $L(w_B^\circ)$ respectively. The other label has the same character at the two sections. By the two-cochain identity of alocal:beta, $D_{10}$ varies oppositely. The second scalar entry is therefore, up to a fixed unit, the class of $L(w_B)/L(w_B^\circ)$ on $J$.

Now $L(w_B^\circ)/L(1)$ is one to $H$-depth at least six, and $L(1)$ is a cube in $J$. The other root agrees with the reference root $w_1$ for $B=1$ to depth five, since the two values of $T$ agree to depth eleven. As $v_H(w_1-1)=1$, the corresponding $L$-values agree relatively to depth at least six. At the reference coefficient we may use instead the reversed ordered pair by the same two-cochain identity. Its argument is $-z/w_1$, and its value is
$$
              L(-z/w_1)=1+\frac{\lambda z}{w_1+\zeta^2 z}
                          =1+\lambda z-2\lambda z^2+O(\pi^6),
$$
since $w_1=1+z+O(\pi^2)$. The error already has $J$-depth at least eighteen. This gives the nonzero digit $c_b\epsilon b$ in (2) by (1).

For the threefold take the same two sections of the opposite coefficient $B=C^{-1}$. The paired factors differ relatively to depth at least twelve even at $T^\circ$, so the corresponding Picard sections exist. The four first classes duplicate the two scalar classes. On $G_J$ the internal terms on each pair sum to a constant by the two-cochain identity. Each external term with the index near zero first gives the same $L$-value as in the scalar calculation, and the reversed terms again vary oppositely. In fact for the first index near zero the inputs are units agreeing to depth at least 27, hence their roots agree to depth at least 21. The loss in $L$ is at most three. The leading character for each such ordered pair is zero. The same root choices work by the product constraint as in C14/five-lift.md §4. Thus the second $g$ coordinate is doubled relative to the identification of the first, giving the other sign since $2=-1$. The two-layer identification has the same unit at both layers by the deck operator. Frame changes add first differences, which are zero on $G_J$.

All other lifts with these first letters differ in the indicated second projections by first Kummer classes in $\mathscr D(C)$ or $\mathscr D(C^{-1})$, respectively, by division of their differences and the threefold first-space decomposition. Formula (1) therefore gives exactly the bound (2).

If the second entries agree, write their common restriction as $Y$. Equation (2) forces $b\in R_++R_-$. Moreover
$$
                        Y\in\mathcal U_{16}(J)
                            \setminus\mathcal U_{17}(J).        \tag{3}
$$
Indeed if its sixteenth digit were zero, then $b$ would belong to both $R_+$ and $R_-$, impossible. This is where a second-letter agreement imposes an additional constraint on the third.


## 2. The scalar first-space bound in $J$

For either $B=C,C^{-1}$,
$$
                            \mathscr D_J(B)\subset\mathcal U_9(J).   \tag{4}
$$
Indeed $B$ is one to depth at least twenty-four in $J$. For integral unit $T$, set $V=2T-1$, so
$$
                V^2=1+4z^3/B\equiv(1+z)^3\bmod\omega^{18}.
$$
If $m=v_J(V)\ge9$, then $T$ agrees with $1/2$, hence with $-1$, to depth at least nine. Otherwise $3v_J(1+z)=2m$. The latter implies the valuation of $1+z$ is even, and its leading coefficient is a square. Choose a square root $p$ of $1+z$, with sign making $v_J(V+p^3)=m$. Then $v_J(V-p^3)\ge18-m\ge10$, so $T$ agrees with $((1+p)/2)^3$ to depth at least ten. For integral nonunit $T$, pass to $1-T$ using $[T]+[1-T]=-[B]$. For nonintegral $T$ use $T'=T/(T-1)$, which is a unit and satisfies $T'(T'-1)=T(T-1)/(T-1)^3$. Its class is $2[T]+[B]$. This proves (4), including the endpoint classes by approximation.

Over $J$ the two gap classes are trivial. The full first threefold space is now
$$
       e\mathscr D_J(C)+f\mathscr D_J(C)+g\mathscr D_J(C^{-1}).
$$
This is the same disk argument as in C18/five.md, since the ratios used there remain cubes and the three scalar dimensions exhaust the first space. For any inner first row the second $g$ reading is in $\mathcal U_9(J)$. Indeed C14/five-lift.md §1 gives an unramified character on explicit internal disk lifts in the cochain frame. The fixed linear change of splitting on first letters and the possible differences of lifts all have this bound by (4). The argument uses no equality between the opposite scalar spaces.

## 3. Sections near the critical residue

Extend the scalar and threefold Kummers of the supposed comparison to $J$ and divide by $\lambda$. This is allowed by the disappearance of the first letter. We obtain actual two-letter Kummers with scalar first $Y$ and threefold first $gY$ plus a possible inner term. The second $g$-entry has to equal the scalar second entry, since the adjustment by $\alpha$ in aone:compare vanishes on this extension. By §2 we may remove the inner term at a cost in $\mathcal U_9(J)$. Thus it suffices to compare one pair of lifts over $Y,gY$ modulo $\mathcal U_9(J)$.

Here is an explicit section for each $B=C,C^{-1}$ with $[T]=Y$, and another with $[T^\circ]=0$, both reducing to $-1$. Put $s$ a unit in $J$ and set
$$
        v=1-s^2,\qquad z=-1-\pi^2 v,\qquad
        T=(1+V)/2,\qquad V^2=1+4z^3/B.
$$
For $B=1+[a_B]\pi^8+O(\pi^{10})$, $a_B=\pm a$, the expansion in C18/flexible.md, now allowing $s$ variable over $J$, gives
$$
   V^2=\pi^6 s^6+\pi^8([a_B]+1-s^2)+O(\pi^9),\qquad
   V=\pi^3s^3+\pi^5\frac{[a_B]+1-s^2}{2s^3}+O(\pi^6).
$$
The errors are integral analytic expressions on each unit residue disk, with the indicated powers of $\pi$ factored out. For example $1-(1-s^2)^3=s^6+O(3)$, and the square-root series at a unit has integral coefficients here. Hence
$$
   \frac{-T}{(1+\pi s)^3}=1+\pi^5 F_B(s),\qquad
      F_B(s)=\frac{[a_B]+1-s^2}{2s^3}+O(\pi).
$$
The reduction of $F'_B$ is $1/(2s^2)$, a unit. Fix any unit residue for $s$. A representative of the class $Y$ may be multiplied by a cube $(1+u\omega^5)^3$ to give any required digit at depth fifteen. Choose this digit so that the quotient after subtracting one and dividing by $\pi^5$ has the prescribed residue $F_B(s)$. Hensel's lemma then realizes that representative exactly. The same argument works for the trivial class. This proves the section assertion.

## 4. The discrepancy after a second cubic extension

Choose $Y_0$ representing $Y$ with $v_J(Y_0-1)=16$, and set
$$
           N=J(\sqrt[3]{Y_0}),\qquad t=\sqrt[3]{Y_0}-1.
$$
By (3), $v_N(t)=16$ and $N/J$ is totally ramified cubic. Thus $v_N(\lambda)=27$. For either coefficient use the sections from §3. We have $\sqrt[3]T=w(1+t)$ with $w\in J$ a unit reducing to $-1$, and $\sqrt[3]{T^\circ}=w^\circ\in J$ with the same residue. On $G_N$ the label-zero character is zero and the character at one is the same at both sections. The same two ordered terms as in §1 show that the scalar second entry is the class, up to a fixed nonzero unit, of
$$
          \frac{L(w(1+t))}{L(w^\circ)}
             =\frac{L(w)}{L(w^\circ)}
                \frac{1-A_1 t}{1-A_2 t},\qquad
             A_j=\frac{\zeta^j w}{1-\zeta^j w}.
$$
The first ratio belongs to $\mathcal U_9(J)$ as both denominators are units and $v_J(\lambda)=9$. For the second one,
$$
     \frac{1-A_1 t}{1-A_2 t}
            \equiv 1+\frac{\lambda t}{4}
                                      \pmod{\text{depth }44\text{ in }N}.
                                                                  \tag{5}
$$
Indeed $A_2-A_1=-\lambda w/((1-\zeta w)(1-\zeta^2w))$ has leading coefficient $\lambda/4$, independent of $B$ and of the section. Its product with $t$ has depth exactly $43$.

For the threefold use the duplicated sections for $C^{-1}$. All four label differences now have unit values and the gap estimates in §1 are stronger than needed. The internal pair sums still cancel, the projected first letter on $g$ is $Y$, and the second $g$-reading is twice the opposite scalar entry on $G_N$. Thus the threefold minus scalar difference has the nonzero digit (5), up to a common unit and a restriction from $\mathcal U_9(J)$.

To see this cannot vanish, take $\theta=t/\omega^5$, a uniformizer of $N$, and write $Y_0=1+\omega^{16}u$ for a unit $u\in J$. Then
$$
         \theta^3=\omega u-3\omega^{-10}\theta-3\omega^{-5}\theta^2
                           \equiv\omega u\pmod{\theta^{25}} .
$$
Write $u$ as a series in $\omega$ with unramified coefficients and invert the series $\omega u$, whose derivative is a unit at zero. Hence $\omega$ is a series in $\theta^3$ modulo depth 25. For terms of $\omega$-degree at least nine the resulting error has $\theta$-depth at least $25+3\cdot8=49$. Every class of $\mathcal U_9(J)$ therefore restricts to a cube modulo depth 44, as $v_N(3)=54$ and the residue field is perfect. But a nonzero digit at 43 with no earlier digits cannot be a cube modulo depth 44. This contradicts the required agreement in §3.

In particular the possible third $g$-difference over $H$ cannot lie in $\mathcal U_5^-$, whose restriction is contained in $\mathcal U_{17}(J)$ by (1). In the signed comparison this difference is anti-invariant and the only available lower grade is one. This proves the stronger claimed location of the error. The proof uses no nondegeneracy hypothesis on global pairings. It also explains why an extra terminal test or changing the last $W$ inside the available local scalar lifts cannot repair this family.


## 5. Remedy by a cubic extension and a second ramification

Here is the positive consequence of the calculation for the higher ramification proposed by C04. Impose $b\in R_++R_-$, as in all the finite choices of C18/flexible.md, and keep $\beta=0$ and $\alpha$ cyclotomic. In this section $G_3$ denotes a third-coordinate **character**, distinct from the plane metric $G$.

**The second match exists.** Take any scalar two-letter lift of $\alpha$ and threefold two-letter lift of $g\alpha$ in the signed grades. The difference of their second $g$ entries is an odd character, because the first $g$-row agrees with scalar on the $g$-axis. Over $H$ it is therefore an invariant cube class. From (2) its restriction to $J$ is in $\mathcal U_{16}(J)$. Consequently it is in $\mathcal U_4(H)^+$. To see this directly, the only possible lower invariant classes come from valuation or grade two. The valuation class represented by $\pi$ restricts to a unit of leading $\omega$-degree four after dividing off the cube $\omega^3$ and the unramified unit $[b]^{-1}$, which may be chosen Teichmüller. An invariant class of grade two restricts with leading degree ten after removing the degree six term of $\pi^2$ by a cube. Neither degree can be removed, and the two cannot cancel. This uses the same expansion as (1).

Thus $b\in R_++R_-$ allows the entire difference to be removed by second-letter corrections, because the sum of the two invariant scalar first spaces has the prescribed degree-four image and contains $\mathcal U_8(H)^+$. There are no further invariant grades strictly between four and eight. The correction on the threefold can be made purely on $g$ by its outer first space. For descent, the indicated invariant classes on the sign field give odd characters on $D_0$ by normalized restriction and trace.

The pure two-letter trial $g(\alpha+\lambda Y)$ so obtained, with both other coordinates zero, is Kummer. Indeed subtract the actual two-letter lift with the same first and second $g$ entries. Its remaining second coordinates give only an inner first-character vector. Pair the actual lift with any Kummer over an inner first row. The second $g$-reading of the latter belongs to $\mathcal U_4(H)$ by the internal disk argument and the three first-space bounds. It pairs trivially with $\alpha$, since $\mathcal U_7(H)$ lies in each of those Lagrangian scalar spaces. Equivalently sum this assertion over the two inner and one outer spaces and use the fact that their second $g$ changes are unramified or linear combinations of such first characters. The first action is block diagonal on $g$ versus the inner axes, so the only remaining term is the inner second vector against that arbitrary inner first row. The inner first space is self-annihilating on the two inner axes. The vector can therefore be removed by adding $\lambda$ times an actual pure inner first Kummer. This argument first concerns the full sign field and then descends by normalized trace. It applies to the needed literal cocycles, allowing local coboundaries as usual. The resulting $Y$ is the second coordinate of a genuine local scalar lift.

**The $f$ difference has no low digit.** Take actual continuations of this common two-letter pair to length three. The third $f$ coordinate $F_3$ of the threefold is an additive character. Indeed the second action digit from the first $g$ to $f$ is a multiple of $\beta=0$, and the other two first and second entries are zero. The $g$ difference, including the required fixed multiple of $\alpha$ in the mark, is another additive character $G_3$, by $D_{gg}=0$. Both are anti-invariant as cube classes on $H$. Here signs may be imposed on the continuations by descent in their respective grades, keeping the pure comparison through two letters.

We have
$$
                          F_3\in\mathcal U_5(H)^-.                    \tag{6}
$$
Indeed after restriction to $J$ and division by $\lambda$, the threefold is a two-letter Kummer with first $gY$ and second $f$-reading $F_3|_J$. The scalar $Y$ belongs to $\mathscr D_J(C)$ by the same division. Test against lifts of pure $f x$ for $x\in\mathscr D_J(C)$, using specifically the two internal disks. Their second $g$ entries belong to $\mathscr D_J(C)$, as the disk calculation gives an unramified entry plus a multiple of $x$. The unramified line lies in every such scalar space by first-space isotropy and the unit bound (4). There is no need to include arbitrary second $g$ changes in these chosen tests. Thus $Y$ kills their second $g$-entries. The first action on $g$ is scalar, without cross terms with $f$. Isotropy implies that $F_3|_J$ annihilates $\mathscr D_J(C)$, hence lies in that space and so in $\mathcal U_9(J)$. But any anti-invariant class in $H$ outside $\mathcal U_5(H)^-$ has grade one. Under the uniformizer expansion of §1 its leading degree three in $\omega$ is removable by a cube, leaving nonzero degree seven. Higher input grades do not affect this degree. This proves (6).

**The extension.** From §4, $G_3$ has a nonzero grade-one digit $c$. Choose a unit $A$ representing $G_3$ with $\iota A=A^{-1}$, where $\iota$ negates $\pi$. Such a representative comes from projecting to the anti-invariant class, and can be chosen with residue one. Put
$$
   H_1=H(\sqrt[3]A),\qquad
   \omega_1=\frac{\sqrt[3]A-(\sqrt[3]A)^{-1}}{2[c^{1/3}]},
       \qquad H_2=H_1(\omega_2),\qquad \omega_2^3=\omega_1 .
$$
Both extensions are totally ramified cubic, and their displayed uniformizers can be taken anti-invariant under the extended involution by inverting $\sqrt[3]A$ and negating $\omega_2$. In fact $(A-A^{-1})/2=[c]\pi+O(\pi^3)$ by the odd parity. Cubing the displayed formula gives $\pi=\omega_1^3(1+O(\omega_1^6))$. The original degree of the fixed field over $\mathbf Q_3$ has thus been multiplied by nine.

On $H_2$ the third $g$-difference is zero. The third $f$-difference restricts to depth at least $45$ by (6). For the first-space description over $H_2$ use the higher ramification calculation of C04. **The only extra local assertion needed for this lift is** that both inner scalar spaces contain $\mathcal U_{45}(H_2)$. Consequently the difference is a pure $f$-first Kummer and can be removed at the last letter, without changing the middle. Again the correction descends by normalized trace. With common negation restored we obtain aone:compare with $y=Z=0$, the chosen actual scalar $\alpha+\lambda Y+\lambda^2 W$, and the required threefold projection through three letters. The middle $m$ is whatever the genuine threefold lift gives. Both the $g\alpha$ and $gy$ trials of §102 are actual local Kummers. Higher local continuations exist by taking the Kummer towers of these points, and the graph gluing uses the usual saturation step of scalarassembly.tex.

This last argument provides the higher comparison on the further extension. The separate first-space calculation at index $e=27$ determines whether the prescribed dimensions, including the missing direction on $f$, are retained there. The foregoing calculation does not assert those dimensions merely from the matching of the points.
