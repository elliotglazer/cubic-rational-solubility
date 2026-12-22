# Second-digit entries through singular first-digit interpolation

Proof for audit, 21 December 2026. This note continues **fano-middle-interpolation.md** and **fano-middle-brauer.md** in the scalar exceptional case of **fano-diagonal-partners.md** §7. Use the full elementary rotation group, the independent sign, the full middle algebra over the line and sign field, and all the initial comparison and finiteness hypotheses there. We give a sufficient extra arithmetic condition in terms of a second digit of the neighbor. This is a primary Cassels–Tate calculation using the actual division of a local torsion point. It does not assume any general theorem of independence of higher digits.

## 1. Statement

Write $k$ for the base after the quadratic enlargement of the initial preparation, $K=k(\mu_3)$, $L$ for the field splitting both the lines and the sign. As in the companions take the residual module of the neighbor to be
$$
 M'=E\oplus\chi U,\qquad U=\langle u,v\rangle,\qquad
 \beta|_E=I,\qquad \beta(u,v)=-1,\qquad u^2=v^2=0.
$$
Suppose $B=p I$ with $p=\pm1$ and $\theta=0$. The last condition can be checked on $G_L$, since any additive $\theta$ over $K$ is sign-negative whereas the rotations have positive sign. Put
$$
                w=p u+v,\qquad l=p u-v,\qquad W=E+\langle l\rangle .
$$
These two lines in $U$ are nondegenerate and orthogonal. The neighbor first digit $f$ over $G_K$ preserves $\langle w\rangle$ and $W$ separately and acts on $w$ by $c$. Over $G_L$ it is $\operatorname{diag}(A,c I_U)$. These statements follow by substitution in (1) of **fano-middle-interpolation.md**.

In coordinates as in **fano-middle-brauer.md**, write the semilinear action for elements $g\in G_K$ through three digits as
$$
       R_g=1+\lambda f_g+\lambda^2 J_g,\qquad
       D_g=(J_g w)_E\in E .
$$
First-digit entries may be lifted by rational integers since $3=-\lambda^2$. We impose
$$
 \text{there is no single } r\in E\text{ such that }
            D_g=(A_g-c_g I)r\qquad(g\in G_L).                     \tag{1}
$$
Then the rational-point conclusion holds.

The map $D$ is additive over $G_K$: the mixed term $f_g f_h w$ lies on the $w$ line. It is unchanged by scalar twisting. On $G_L$ the condition (1) is independent of lifts of a basis, since a basis change congruent to one modulo $\lambda$ changes this block by $(A-c I)r$. Moreover $D|_{G_L}$ is sign-negative. For example one can choose lifts on which a chosen negative-sign involution on the finite three-digit image is represented by the diagonal sign matrix composed with scalar conjugation. Take equivariant lifts of the basis by averaging with that involution over the integers modulo the required power of three. Such an involution exists since the residual image is of order two and the kernel a three-group. The sign on $D$ then follows at once by conjugation. In other lift coordinates the additional character $(A-c I)r$ is also sign-negative. All these maps are additive characters on $G_L$, and may be included among the old unramified-outside-$S$ scalar data. The gauge inertia with first digit identity has $D=0$, since the action there is purely scalar.

## 2. A cross entry with no global primitive term

Use the positive grade and assume that $x$ is a pure $w$ Selmer class, and $y$ is a pure $E$ Selmer class with **zero** localizations at the old places. Suppose the new sites are good line-split and sign-split primes of scalar twisting valuation one, normalized as in **fano-interpolation.md**. Denote by $m_{x,i}w$ and $m_{y,i}$ their respective inertia residues there. At the old places and elsewhere outside these new primes use the usual old local and unramified conditions. Then
$$
             \psi_+(x,y)=
          c_0\sum_i m_{y,i}^{t} D(\mathrm{Fr}_i)m_{x,i}            \tag{2}
$$
for a single nonzero convention factor $c_0$.

Indeed calculate over $K$ and divide by two at the end. The residual cocycles there are honest characters. In the two-layer torsion lift of $x$ with upper digit zero the global defect stays on $w$ since $f$ preserves that line. Its product with $y$ via the residual pairing vanishes identically, so take zero global primitive. This argument uses the two-layer module identified with a vector space over $\mathbf F_3$, since $\lambda^2=-3$. At the old places $y$ is literally zero over $K$. Away from the old and new places all cochains may be taken unramified. At a new place take the local point represented by $m_{x,i}w/\lambda$ using an integral lift of $w$. Its division once gives the stated Kummer, and twice gives its local lift by the differential of $m_{x,i}w/\lambda^3$. In this differential the $E$ part of the second digit is the unramified character $m_{x,i}D$, since the scalar twist leaves $D$ unchanged.
 Cupping with the residue of $y$ now gives (2). Use the indicated single choice of lifts throughout, both for the global zero-upper-digit lift and for these local divisions. At the conjugate place over $K$ the inertia normalization changes by the sign, as does the chosen identification of the coefficient pairing with the local invariant. Equivalently the local equation (2) is computed downstairs at a split place using one chosen embedding. Explicitly the conjugate $D$ has opposite sign, the $w$-residue has the same sign in normalized coordinates because its coefficients are $\chi$, and the $E$-residue has the opposite sign. The terms agree.

## 3. A word invisible to both ordinary signs

Take the free algebra on the regular constant generators and the first-digit symbols $[g]$ with $g\in G_L$. We need only finite lists at any stage. A first-digit symbol may be *labeled by its actual evaluation*, so two symbols can have identical first-digit value but different $D$. Each may be required to have $\xi(g)=0$ in the sense of **fano-middle-brauer.md** §7. Indeed the joint first-digit and $D$ readings over $G_L$ are sign-negative while the restriction of $\xi$ is sign-positive. Write $\mathrm{ev}_\pm$ for the two evaluations of this free algebra on $M'$ from **fano-interpolation.md** §§2 and 6. Their joint image is
$$
       \operatorname{End}(E_+)\times\operatorname{End}(E_-)
                       \times\mathbf F_3\times\mathbf F_3,
$$
with the last two factors scalars on $U_+,U_-$. This is precisely the density calculation of **fano-middle-interpolation.md** §3, here with no off-diagonal first-digit blocks at all.

In addition evaluate on the triangular module
$$
  \begin{pmatrix}
     \mathrm{ev}_-|_E & \partial\\
     0 & \mathrm{ev}_+|_w
  \end{pmatrix},\qquad
   [g]\longmapsto\begin{pmatrix} A_g&D_g\\0&c_g\end{pmatrix}.
$$
The regular constants have zero off-diagonal block, using their ordinary actions for the two indicated types. In particular the sign involution acts by $-1$ on **both**. The off-diagonal entry of a word is given by the usual sum over single insertions of $D$, using the negative middle evaluation to its left and the positive scalar to its right.

The values of $\partial$ on the joint kernel of $\mathrm{ev}_+,\mathrm{ev}_-$ exhaust $E$. Otherwise they vanish, because they are stable under the full left matrix algebra. The triangular module would then factor through the displayed semisimple algebra and its invariant submodule $E_-$ would have a stable complementary graph. Applying the first-digit symbols to a generator of that graph gives $D_g=(A_g-c_g I)r$ with one fixed $r$, contrary to (1). In particular we have an expression $R$ with
$$
           \mathrm{ev}_+(R)=\mathrm{ev}_-(R)=0,\qquad
                           \partial R=e_1 .                       \tag{3}
$$
All equalities in (3) include both plane components on each grade, since the plane acts by scalars. Sums and scalar multiples of words suffice. No group relation is assumed on a first-digit symbol beyond its two selected evaluations and its triangular evaluation.

## 4. Reading the derivative at the actual primes

Use the gauge of **fano-middle-brauer.md** §7, a protected negative-sign, identity-line place of scalar ramification at which the chosen $d_*$ has zero reading. Its normalized tame inertia gives the old functional $h_0$. In particular all classes of the gauge complement have $R_{h_0}=0$. Choose a word matrix $T$ evaluated in the system
$$
                  \mathcal P=\begin{pmatrix}0&T^*\\T&0\end{pmatrix}
                                                               \tag{4}
$$
of **fano-interpolation.md** §12. Suppose a pure positive $w$ class $x$ in the gauge complement continues with unchanged old localizations, using effective residue coordinates $(z,0)$ in (4), with the common coefficient $w$ suppressed. Suppose a new positive pure $E$ class $y$ with old data zero has effective coordinates $(0,b)$ there. Then the contribution to (2) is precisely
$$
                          c_0 b^t(\partial T) z .                 \tag{5}
$$
Here $\partial$ acts on each word entry and the coordinates of $b$ are $E$-vectors. We check (5) because the effective rows in (4) are not the actual sites and, in particular, arbitrary freedom on the scalar diagonal cannot be used.

* At the physical doubling stage of §5 of that note, the antidiagonal responses are zero. The zero and auxiliary types have $D=0$. Each diagonal site occurs twice with identical residues and $D$ values, multiplying (2) by two.
* At the constant-removal stage of §6 there, a pair of types $a_i\pm h_i$ is used for each desired diagonal first-digit symbol of type $a_i$. The two physical residue coordinates before doubling are the diagonal part plus and minus the antidiagonal part, respectively. The diagonal part is zero for both classes since it is $R_{h_0}$ on the input; the zero effective old output ensures the input is the original old class.
 Thus the products of the two residues coincide at the two sites and the $D(h_i)$ terms cancel. This multiplies the formula by another two and uses exactly the desired $D(a_i)$ on that diagonal. All padding antidiagonals and all the $D$ values of auxiliary gauge types are zero. The total multiplier is four, i.e. one. The notation $D(a_i)$ is evaluation of the old character by the prescribed linear functional, as for the entries of $f$.
* The scalar congruences for putting each symmetric pair of first-digit symbols on the diagonal apply also to the derivative entries: the same linear combination of the types is used, and $D$ is linear on them. Thus undoing the congruence pairs a $y$ value at one end with the $D$ insertion on the $x$ value at the other. The two orientations of an occurrence have the same insertion, and in the ordering of (4) only the lower-left position contributes. Scalar constant entries can always use zero type.
* More explicitly, linearize $T=T_0+V H^{-1} Q$ by
$$
                     \widetilde T=\begin{pmatrix}T_0&V\\-Q&H\end{pmatrix}
$$
with $V,Q,T_0$ scalar and $H$ unit upper triangular with negatives of individual generators. The added test types are zero. The upper $x$ vector becomes $(z,H_+^{-1}Qz)$, where the subscript $+$ means evaluation on $w$. The row carried by $y$ is $(b^t,-b^t V H_-^{-1})$, where the subscript $-$ is evaluation on $E$. This **opposite sign** follows from the adjoint in (4). Consequently the insertion in the expanded matrix produces
$$
             -b^t V H_-^{-1}(\partial H) H_+^{-1} Qz
                          =b^t(\partial T)z,
$$
which proves (5). The scalar endpoints cover arbitrary word sums as in the cited linearization.

## 5. Deterministic partners for every pure $w$ class

Let $C_\pm$ be the gauge complements and $Z_w$ the subspace of $C_+$ consisting of pure $w$ classes. Every element of $Z_w$ is given by a scalar character of negative sign. Their restrictions over $L$ and even on the additional kernel of $\xi$ distinguish all their vectors. Indeed on $G_K$ they are sign-negative whereas rotations and $\xi$ are sign-positive. Thus the allowed functionals $R_h$ give the full dual of $Z_w$, and on the gauge complement adjustment by $h_0$ has no effect. Use one expansion (4) per member of a dual basis with that evaluation $h$.

For one such expansion take
$$
       T=\begin{pmatrix}1&0\\ R'&S\end{pmatrix},\qquad
                    R'=(R,0,0)^t .
$$
Here $S$ acts on three copies and is identity in every evaluation except $E_-$, where it is a rank-eight operator whose kernel and left kernel are spanned by
$$
                             b_0=(e_1,e_2,e_3).
$$
Such a matrix exists: carry the quotient by that vector isomorphically onto the hyperplane annihilated by it. The semisimple product in §3 supplies word expressions for these simultaneous actions. Give only the first coordinate of the lower half of (4) test type $h$; all other test types are zero.

As an ordinary system $R'$ vanishes. Thus in either grade the first coordinate of the upper half receives $\widehat R_h$, the first of the lower half is zero and there is identically zero effective old correction. There is one free positive class $y$ from the lower half, with $b=(0,b_0)$, and one free negative class from the upper half, supported on the three additional coordinates. The two have independent private readings with all three $E$ vectors, by §12 of **fano-interpolation.md**. Both have zero old data and the positive one is pure $E$ even at the actual primes: every actual operation at split sites preserves $E$.

On the positive pure $w$ space the upper residue vector is $z=(R_h(x),0)$ after suppressing $w$. It continues as a pure $w$ class since the new sources have these scalar coefficients, and the old class was pure $w$. No new pure $w$ classes are created: the calculation restricted to the line is everywhere nonsingular with zero output. Formulae (3) and (5) now give
$$
                              \psi_+(x,y)=c_0 R_h(x).            \tag{6}
$$
This holds for the entire dual-basis list at once. The blocks can be combined with ordinary pure middle growth and middle observations. In those additional blocks the designated $y$ has zero response. The pairing (6) therefore remains valid, including after the terminal commutators: the values on $w$ and on $E$ are orthogonal, so (12) of **fano-middle-interpolation.md** contributes zero. In particular this calculation detects $d_*w$ if it is in $Z_w$, despite the fact that terminal scalar forms fixing the marked row cannot in general do so.

The original $Z$-test and the negative $U$-test of the companions remain intact. The scalar part of the effective matrix has invertible ordinary evaluations and zero output. The same is true on the two plane coordinates and separately on the $u$ line. The positive marked class $(Na,d_*u)$ continues with only the scalar adjustment of $d_*$ at the actual places. Every actual site can be required to have $\xi=0$. The digit symbol types were chosen that way, as were the ordinary tests, and all other types are linear combinations or scalar inertias of zero $\xi$. Consequently the fixed-row comparison of **fano-middle-brauer.md** is preserved exactly as in §7 there.

## 6. Completion without a random choice

Here is the order of operations and a direct rank argument. Use the initial twists, inert tests, protected axes, $\xi$ prescriptions and gauge of **fano-middle-brauer.md** §§5–7 and **fano-middle-interpolation.md** §9. Keep the positive marked class
$$
                    x_*=(Na,d_*u).
$$
Ensure opposite parities of the two gauge complements by an identity-line inert place beforehand if necessary. All later axial additions use inverse pairs. As in those notes let $H\subset C_+$ denote the classes with middle character inflated from the rotations and let $F$ denote the pure plane classes there. The negative hidden space is zero, $H/F$ embeds in the diagonal matrices, and $Z_w\subset F$. The protection of the original lower $Z$ test and the negative pure plane test is understood throughout.

Choose an axis $i$ with $N_i\ne0$. Make $n$ independent positive pure $E$ classes $Y_j$ by split growth with zero effective input. Use $n$ inert inverse pairs on that axis as in §4 of **fano-middle-interpolation.md**. This time prescribe middle value $-2p a$ on the matching pair and zero on the others, where $a$ denotes the rotation vector at the chosen Frobenius. With the individual twisting characters $\kappa_j$ of valuation one on each pair and zero at the protected local places, replace $Y_j$ by
$$
                       Y'_j=Y_j+\kappa_j l .
$$
These are Selmer because $l=p u-v$ has middle column $-2p a$. The inverse pair supplies the negated value at the second place. Adjust $d_*$ by $-N_i\sum_j\kappa_j$ as in the companion. Each inverse pair cancels in its contribution to the $\xi$ sum. The $Y'_j$ are independent modulo $H$ by their earlier private middle readings.

Write $s_l$ for the scalar coefficient of $l$ in the plane projection, so $s_l:F\to H^1(k,\mathbf F_3\chi)$ has kernel $Z_w$. The dimension of $s_l(F)$ is bounded independently of $n$. In fact the $l$ character is zero locally at the new inert axis places, since a pure plane residue is confined to $w$ there. At the preceding split growth places the scalar condition with slope $c$ holds on the $l$ coordinate separately. Its global solutions, allowing unrestricted conditions at the finite set before adding the growth places, have bounded dimension. This follows directly from the zero effective correction and invertibility of the scalar system on the growth block, with that unrestricted old condition. Equivalently solve its extra scalar variables first and recover one character unramified outside the fixed earlier set. Thus we may take $n-1\ge\dim s_l(F)$.

Apply the split operations of §§3–5 above for the whole now-current $Z_w$ together with the ordinary middle preparations of the companions, in a single preparation with unchanged old coordinates. The sizes of the two complements can be made respectively odd and even, with at least $\dim H-1$ positive mobile members, by adding further pure middle growth. Both $F$ and $Z_w$ are preserved in dimension. Indeed these same matrix systems on the plane and on the $w$ line are invertible with zero effective output. The continued $Y'_j$ have values in $W$ since this holds before preparation and the operators at every physical place preserve $E$ and act by scalars on $U$. The newly designated pure $E$ partners $y$ of (6) and the $Y'_j$ are independent modulo $H$, by their private readings. For the former, their first-coordinate readings are zero and their three $S$-coordinate readings are the basis of $E$ with the opposite grade in disjoint positions. For the latter one may use the previous unaltered private readings, given by inertia at protected places. As in the companion take all needed pure middle observations on the pre-existing mobile basis, with zero output. In the new classes of (6) these observation readings are zero.

Use the terminal commutators over $K$, first setting the marked row on $H$ to zero by **fano-middle-brauer.md**. We still have arbitrary additions by
$$
                     \omega\otimes\beta_U
$$
on the characters of the $U$ projections modulo $d_*$, as in (16) of **fano-middle-interpolation.md**. Keep the $E$ coordinates of every positive class zero at the group elements used to obtain these changes, using the opposite signs of the characters.

On $F$ against $Y'_j$ this last addition gives exactly
$$
         \beta(l,l)\,\omega\big(\overline{s_l(x)},\overline{s_l(Y'_j)}\big)
                 \qquad (x\in F) ,                               \tag{7}
$$
since the $Y'_j$ have no $w$ part. The bar denotes reduction modulo $d_*$. It is injective on $s_l(F)$, since its characters vanish on the selected axis inertias where $d_*$ is nonzero. The characters $s_l(Y'_j)$ modulo $s_l(F)$ and $d_*$ have joint rank at least $n-1$: on the first inertia of each of the $n$ pairs the $Y'_j$ give the standard basis while $s_l(F)$ vanishes and $d_*$ costs one dimension. Hence the entries (7) on $F/Z_w$ against a list of at least $n-1$ members may be set arbitrarily.

The kernel in $F$ of pairing against all the pure $E$ partners $y$ is a complement of $Z_w$ by (6), and it stays fixed under (7). Choose (7) to make its rows injective against the stated $Y'_j$. Now $F$ pairs injectively against the positive mobile space. Complete the $H/F$ against mobile entries, the mobile block and the negative block as in §10 of **fano-middle-interpolation.md**, preserving the marked row and every row on $F$. These last operations use pure middle private readings in at least one position of every commutator and therefore do preserve those rows. This gives radical $x_*$ on the positive gauge complement and zero on the negative one. The parity and isogeny argument of the companions proves the claim.

If (1) fails, changing a lift of $w$ by $\lambda r$ with suitable sign can eliminate the $E$ discrepancy over $L$. The independent positive-sign discrepancy from $w$ to $l$ is a separate issue. This note does not assert that the remaining mixed entries are nonzero.
