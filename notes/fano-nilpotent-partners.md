
# Nilpotent upper digit and diagonal second digit

Proof for audit, 21 December 2026. This treats the elementary rotation case of fano-middle-interpolation.md with diagonal $B$ (including $B=0$ or a nonzero scalar) and **nonzero** $\theta$. Assume the geometric, comparison and interpolation inputs stated there and in fano-middle-brauer.md, the independent sign, and generation of $\operatorname{End}(E)$ by the $A$-digits over the line-and-sign field $L$. Three-primary Tate–Shafarevich groups are assumed finite.

## 1. A second family of alternating changes

Use $K=k(\mu_3)$ and $M'=E\oplus\chi U$, $U=\langle u,v\rangle$ hyperbolic. On $G_K$ the first digit of the neighbor is as in (1) of fano-middle-interpolation, with $b=B a$ and $B$ diagonal. On $G_L$ the first digit is block diagonal, with $U$-block
$$
                         c\,1+\theta\,T,\qquad Tu=0,\quad Tv=u.
$$
Its restriction $\theta|_{G_L}$ is nonzero whenever $\theta|_{G_K}$ is nonzero, since $\theta$ has negative sign and the rotation characters positive sign. Scalar twists do not change it. A representative with nonzero $\theta$ may be taken in the kernel of the extra positive character $\xi$ by taking the negative part of the evaluation.

As in §3 of fano-middle-interpolation, the pure $E$ projectors are available in each grade individually. Subtracting the opposite $E$ projector from the appropriate sign idempotent yields the pure $U$ projector in each grade individually. Sandwich the indicated first digit by the positive $U$ projector, subtract its scalar multiple of this projector and divide by its nonzero $\theta$. Thus $T$ supported on positive $U$ alone belongs to the simultaneous word algebra. Its restrictions to both scalar systems are zero since the digit is $c$ there.

Write a class $y\in C_+$ in the inert-identity gauge complement as $(y_E,d_y u+e_y v)$. The restrictions $d_y,e_y$ to $G_K$ are actual characters of negative sign. Besides the two pure $E$ observations in the companion we may form recorded positive observations
$$
                        e_y(g)\,u
                        \qquad(g\in G_L,\ \xi(g)=0)               \tag{1}
$$
with zero observation in the opposite grade. Apply §§12–13 of fano-interpolation.md, $D$ unit triangular, using off-diagonal block $T$ on one test row. For classes in $C_+$ the gauge reading is zero, so the adjusted reading is the ordinary one. These rows have zero effective correction and are invertible also on the $U$ and pure $u$ systems. The actual reading is by a product of normalized inertia powers of total exponent zero, hence in $G_L$ with zero first digit and killing the negative classes.

Before observation include as protected good split primes a basis of the old $\chi$-scalar readings on $C_+$ with $\xi=0$. Such readings exist by the independent sign. Indeed any scalar linear combination vanishing on $G_L\cap\ker\xi$ is positive-sign (a combination of $a$ and $\xi$), hence zero. Use Chebotarev in the joint abelian data over $K$, with fixed local embeddings. The triangular observations preserve these localizations. Thus (1) can be used with these old coordinates, retained also as ordinary Frobenius readings on the new classes. Take all observations in a single triangular stage following growth. Every effective test type and digit may be chosen with $\xi=0$ as in §7 of fano-middle-brauer. The whole $U$ system and both pure $u$ systems continue by the zero outputs and invertibility. Continued hidden classes have changed scalar components only and continued $u$-only classes are still $u$-only. The same holds for the $u$-component of the mark with fixed middle $Na$.

At the terminal commutator step in §7 of fano-middle-interpolation take one of the recorded elements in (1) and an element giving a retained old reading at $h$. The pairing change on positive classes is, up to a fixed nonzero factor,
$$
                     e_y(g)e_z(h)-e_z(g)e_y(h) .                \tag{2}
$$
This follows from $\beta(u,u)=0$, $\beta(u,v)\ne0$ and $\beta(u,E)=0$. It is zero on the marker $x=(Na,d_*u)$ and on the entire opposite grade. Thus we obtain arbitrary alternating changes in the **old $e$-coordinates**, even when some of them equal $d_*$.

## 2. Preparatory supports and parity

Use the initialization for diagonal $B$ of fano-middle-brauer §§5–7, the inert tests at all three axes, the negative $U$ test, and a gauge of trivial line Frobenius, negative sign, with marked inertia zero. Keep the original $Z$ condition (5) of fano-middle-interpolation and the $\xi$ conditions of fano-middle-brauer. The hidden positive classes are
$$
 H=\{(Xa,d u+e v)\in C_+\},\quad X\text{ diagonal},\qquad
 F=\ker(X:H\to\operatorname{End}E),\qquad D=\ker(e|_F).
$$
All dimensions and conditions refer to the gauge complement. As in §9 of the companion, the negative hidden space is zero. At every retained inert axial prime on axis $i$,
$$
                   X_i=-d(\tau)+B_i e(\tau),\qquad
                   d_*(\tau)=-N_i ,                           \tag{3}
$$
where $N$ has three distinct diagonal entries. In particular $d_* \notin d(D)$. The map $d:D\to H^1(k,\chi)$ is injective.

Fix an axis $i$ with $N_i=0$. Insert $n>\dim D+2$ inverse pairs of inert Frobenii on this axis, with respective scalar twists $\kappa_j$ of valuation one on their pair and locally cubic at the original places. Pairwise unramified sign characters vanish locally at the other inert pairs. Each pair therefore supplies
$$
              \kappa_j\,(B_i u+v)\in F ,\qquad 1\le j\le n.       \tag{4}
$$
Indeed at the pair the condition is exactly (3) with $X=0$. The marked character is unchanged since $N_i=0$, and the $D$ space is unchanged since the old and new allowed inertia on pure $u$ are both zero. Each $\kappa_j$ gives independent new $e$-readings, linearly independent modulo $d(D)+\langle d_*\rangle$ by the chosen prime of its pair. This persists under the following additions since the same vanishing in (3) holds on the old pairs for any member of the enlarged $D$.

Make $\dim F$ even, using at most a spare pair and a triple on this same axis. Pull back the positive Kummer conditions to the full coefficient plane $U$, using zero localization at the gauge. At a new inert axial prime the old condition is zero and the new condition is the single inertia line $\langle B_i u+v\rangle$. Choose an inverse pair, imposing the ray condition and including all finite data of the current dual plane Selmer. If a parity change is then needed, choose three further primes identical to the first of this pair on the data from **before** the pair, and identical to one another on the enlarged ray data. This is possible by lifting a chosen element to the enlarged finite Galois group. The dual plane Selmer after the spare pair is contained in the previous one and annihilates the new line at the first prime of that pair. Hence it annihilates the three new lines by the identical evaluations. Poitou–Tate gives growth of exactly three on $F$. The triple is trivial in the elementary ray quotient, and all marked increments are still zero. This step does not change $D$.

If the two grades do not yet have opposite parities, add one inert identity-line place with Frobenius of two-power order on the protected ray and current dual plane Selmer data. Its dual evaluations are zero, so $F$ grows by exactly two by the same calculation. $D$ increases by at most one. The difference of grade dimensions changes by $2-3=-1$. Assign zero increment to the marked character. None of these steps spoils the original $Z$ condition or the negative plane condition, since the unramified condition on those trivial coefficients cannot become larger at an inert prime. The new marked lifts at all of them are provided by the top-zero lines, so the residue computations in fano-middle-brauer are unchanged.

Now perform pure $E$ growth to make $\dim C_+$ odd, $\dim C_-$ even and the positive mobile complement of $H$ at least $\dim H-1$. The invertible zero-correction operations preserve $F$ and $D$, with the same old localizations. Protect old scalar readings and make the pure $E$ and nilpotent observations of §1. The old $e$-readings still induce an injection on $F/D$ and vanish on the continued $D$.

## 3. Completion

Combine all the following choices in the single terminal switch of §7 of fano-middle-interpolation. First zero the row of $x$ against $H$, using the annihilator test (15) of that note with the fixed-row calculation in fano-middle-brauer §7.

Write $y_j$ for the continuation of (4). On old retained readings before observation the lists
$$
             d_*,\quad d(D),\quad e_{y_1},\ldots,e_{y_n}
$$
are independent (using a basis for $D$). For $d_*$ and $d(D)$ use the old axis of nonzero $N_l$ and injectivity in (3). For the rest use the $i$-axis inertias. The last $n$ entries of this list may differ from $\kappa_j$ after pure middle growth, but their old inertia readings still suffice. Since the retained scalar evaluations span the whole dual of the old character space, we can impose any alternating form $\omega$ in these characters that annihilates $d_*$, via the changes
$$
                 \omega(d_y,e_z)+\omega(e_y,d_z) .               \tag{5}
$$
Indeed this is the scalar part of the terminal commutator formula on pairs of retained ordinary Frobenii. These elements have trivial line action and hence zero middle readings on $H$. Formula (5) therefore holds on $H\times H$, and when $\omega$ is chosen to kill $d_*$ it fixes the row of $x$. Choose the entries $\omega(d(D),e_{y_j})$ so the resulting pairing of $D$ against the $y_j$ has full row rank, possible since $n>\dim D$.

It follows that the alternating form on $F$ now pairs $D$ injectively into $F^*$. By (2) one may add any form on $F/D$ without changing these rows. Since $\dim F$ is even, choose it to make the resulting form on $F$ nonsingular. Explicitly split off a nondegenerate summand of the restriction to $D$. In its orthogonal complement the remaining radical of $D$ has independent rows, hence admits a complementary list of partners. Their span together with that radical is nonsingular regardless of the partner-partner block. The leftover space has even dimension, projects injectively to $F/D$ independently of the partner directions, and its block can now be prescribed freely.

Finally split off $F$ by orthogonalization. This leaves the marked row against $H$ zero. The private middle commutators change no entry involving $F$ and prescribe all remaining entries of $(H/F)$ against mobile classes, because the $X a$ coordinates span the dual of $H/F$. They can therefore set the whole marked row to zero, pair every other basis member of $H/F$ with its own mobile partner, and prescribe the mobile block to leave precisely the marked radical. Use the remaining private readings to make the negative complement nonsingular. These last two steps are exactly the matrix completion from §§8–9 of fano-middle-interpolation. The parity argument and the preserved $Z$ condition then give global Kummer membership of the original mark.

The argument supplies no change (2) when $\theta=0$.
