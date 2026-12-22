
# An outer derivative gives all the missing partner entries

Research proof for audit, 21 December 2026. Use the assumptions of fano-nilpotent-partners, except now $B=\theta=0$. Use the initial supports, marked lifts, and fixed-row calculation of fano-middle-brauer, and assume the full $E$ digit algebra over $G_L$ as before.

## 1. Statement and derivative

In the semilinear coordinates $E\oplus\chi U$ of the neighbor, denote its first digit over $G_L$ by $A_g$ on $E$ and $c_g1$ on $U$. Over $G_K$ its first digit on $v$ is still $c_g v$, and its first digit on $E$ takes values in $E+\langle v\rangle$. Write
$$
              R_gv=(1+\lambda c_g)v+\lambda^2 j_g
                               \pmod{\lambda^3},\qquad
              b'_g=(j_g)_E\qquad(g\in G_K).
$$
The $u$ component of $j_g$ is zero by isotropy and the nonzero value of $\beta(u,v)$. The projected $b'$ is additive on $G_K$ by multiplication of matrices and has negative sign over $G_L$ in a gauge where the negative involution acts diagonally modulo $\lambda^3$. This gauge is available by averaging lifts of the sign spaces under the order-two image in the finite semilinear quotient (choose an involutive lift there by taking a power). Start with the constant hyperbolic lifts diagonalizing the sign through first order. All scalar twists leave $b'$ unchanged. In particular an evaluation on $G_L$ with specified $A,c,b'$ can always be taken with $\xi=0$ by projecting onto its negative-sign part.

**Claim.** The point conclusion of fano-middle-interpolation follows if there is no $w\in E$ such that
$$
                    b'_g=(A_g-c_g1)w\qquad(g\in G_L).          \tag{1}
$$

Indeed, use the abstract word algebra of fano-interpolation §6, recording the first-digit generators by evaluation types so equal first digits evaluated at different types are separate symbols. Their ordinary representations are the literal evaluation on both grades of $M'$ and on the scalar systems. Adjoin a representation on a single copy of $\langle v\rangle_+\oplus E_-$ by
$$
  g\in\operatorname{Gal}(L/k)\mapsto \chi(g)1,\qquad
  F_j\mapsto
              \begin{pmatrix}c_j&0\\ b'_j&A_j\end{pmatrix}.     \tag{2}
$$
Write $\partial W$ for the lower left block of a word polynomial $W$, with the identical convention on matrices of words. This is an ordinary off-diagonal derivative from $v_+$ to $E_-$. No assertion of independence between $b'$ and the first digits is needed.

Under the failure of (1) there is a word sum $W$ with all ordinary representations zero and $\partial W\ne0$. Otherwise (2) factors through the simultaneous ordinary image. That image is semisimple, since $E_+,E_-$ are absolutely simple and the remaining summands are scalar. Complete reducibility gives an invariant complementary line to the submodule $E_-$ in (2), exactly (1) with one choice of sign for $w$. By left multiplication of $W$ using full $E_-$ action, any value of $\partial W$ is attainable. This remains true with $\xi=0$ on digit types by the negative-sign observation above.

## 2. Local and global derivative formula

For positive classes $x$ purely in $v$, $y$ purely in $E$, the fixed-block argument of fano-fixed-block §1 applies with $U$ there equal to the line $\langle v\rangle$ here. The stream of global cochains has zero correction because $v$ and $E$ are orthogonal and the first digit preserves $v$. This is valid with the signs interchanged, since the gauge makes the two-layer lift of the line stable under the full group. Use global lifts with values in the line through two layers and exact local Kummer lifts; old contributions stay unchanged when the localization of each class is unchanged under the local cube identifications.

At any fresh ramified prime split in $L$, with scalar valuation one, let the normalized inertia values be $m v$ and $n\in E$. The local entry is
$$
                        \epsilon\, \beta(b'_q m,n)              \tag{3}
$$
for a common nonzero factor $\epsilon$ in the transported conventions. Indeed a local lift of $x$ is the differential of the division of the rational torsion point represented by $\lambda^{-1} m v$ in the appropriate grade, now using $\lambda^{-3}m v$. After removal of the global two-layer line lift its $E$ component is unramified with Frobenius value $m b'_q$, since inertia acts by scalars. Cup with $y$ gives (3). The normalized scalar action is identical at every site. Pairings between two $v$ classes have zero new contribution since $j_g$ has no $u$ component.

Apply the free effective system of fano-interpolation §§5–6, with $h_0$ given by the trivial-line negative gauge inertia so that $b'_{h_0}=0$ and all classes under consideration have zero gauge reading. Use the scheme with
$$
   \mathcal P=\mathcal P^0+\operatorname{diag}(F_i),\qquad
               F_i=f'_{a_i}
$$
in ordinary meaning, here $a_i$ is the digit **type** (not a rotation). The $b'$ coordinate of each type is fixed by its old scalar evaluations because it is additive on $G_L$ and may be included in the old data. Extend the same $\mathcal P$ by (2), so $\partial\mathcal P=\operatorname{diag}(b'_{a_i})$. Suppose the active old correction is zero in every ordinary representation. At the effective test types $h_i$ let $r_x$ be the list of scalar $v$ evaluations of $x$, $r_y$ the list of $E$ evaluations of $y$.

The sum of (3) over physical sites, divided by $\epsilon$, is exactly
$$
   \left\langle\mathcal P_{E_+}^{-1}r_y,
             (\partial\mathcal P)\mathcal P_{v_+}^{-1} r_x\right\rangle
           =-\left\langle r_y,(\partial\mathcal P^{-1})r_x\right\rangle .
                                                               \tag{4}
$$
Indeed the diagonal responses $p=R_{h_0}$ in §6 vanish, so the two sites of types $a_i\pm h_i$ have opposite residues equal up to sign to the effective antidiagonal response. The sum of their two $b'$ readings is $2 b'_{a_i}$. The two physical duplicates in §5 give another factor two, hence $4=1$. Padding with zero $h_i$ gives zero antidiagonal response. All auxiliary sites of types $h_0,0$ have $b'=0$. This accounts for every site even if the unknown self blocks are nonzero. For the last identity of (4), $\mathcal P_{E_+}^{\dagger}=\mathcal P_{E_-}$; apply the inverse formula to (2). All classes continue purely in their respective spaces since over $L$ the ordinary scheme preserves $E$ and each scalar line, and corestriction preserves these submodules.

Take the inverse corner realization of $W,W^*$ in §6, with nonzero test types only at the two indicated corners. In ordinary representations both corners give zero, and the same-half blocks of the inverse are zero. Hence all old effective corrections are zero. In representation (2) the corner still computes the indicated word with its derivative. To see this directly use the unit-upper-triangular word paths and the off-diagonal matrix with this path matrix and its adjoint in reverse positions. The directed corner uses the forward path only; the symbols on that path have exactly (2) in their defining order. The scalar congruences diagonalizing the symmetric pairs and the matching transformations of test rows preserve this inverse formula, with negative or scaled symbols evaluated by the same signed or scaled types. Sums of words may be made by separate paths with the same endpoint test types.

Choose the incoming type giving any scalar $v$ reading on a prescribed subspace of pure $v$ classes, killing all pure $E$ readings there, by using the negative part under the sign. Choose the outgoing type with any desired private middle reading on pure positive $E$ classes, killing all pure $v$ readings, by the positive part. Here private middle readings are provided by the pure $E$ growth and may kill $\xi$ as in fano-middle-brauer §7. The $v$ readings span the full dual because a $\chi$-character vanishing over $L$ vanishes identically. The reverse corner never contributes to (4). Thus the entries on pure $v$ classes against the private pure $E$ classes can be varied **arbitrarily**. The symbol $\partial W$ may be chosen nonzero in the desired direction by §1. All choices are simultaneous since direct sums of these systems have zero effective corrections and (4) adds.

## 3. Completion

Here $H,F$ are as in fano-nilpotent-partners §2, but write
$$
                          D_v=\ker(d|_F).
$$
All $d(F)$ vanish at the axial inertias by (3) there, whereas $d_*$ does not. Add $n>\dim(F/D_v)+2$ inverse pairs on the axis of zero $N_i$. They give $n$ independent members $\kappa_j v$ of $D_v$. A newly allowed $d$ could previously have failed to lift globally with the required $v$ component. For the needed bound choose $n$ larger than the dimension of the original finite space of $\chi$-characters unramified outside the original set plus two. The new $d$ all belong to this fixed space. Arrange opposite parity by adding at most one inert trivial-line gauge-type site (zero mark increment), costing at most one further $d$ dimension.

Use usual pure $E$ growth with suitable parity to give odd positive and even negative dimensions, large positive mobile space relative to $H$, and a subspace $Y$ of pure positive $E$ classes with private readings of dimension at least $\dim D_v$. Take the usual private $E$ observations on all mobile classes in both grades. Neither operation changes the dimensions on pure $v$, the entire plane or its affine hidden version, or the $d$-readings at old protected sites. In particular the $e$ characters of the continued $\kappa_j v$ stay independent modulo $d(F)+\langle d_*\rangle$ by the retained inertias. Choose a basis of $Y$ with private $E$ readings and include its witnessing good Frobenii among the protected places before the derivative operation, as well as the other private $E$ and character readings needed at the terminal step. These Frobenii are available by Chebotarev with fixed embeddings on the joint cohomology data over $K$. At a protected split site one retains the actual cochain value, since there the classes restrict to homomorphisms. The new derivative operation continues all these witnesses with zero effective correction and unchanged localizations. It also preserves the $Z$ condition and the hidden-row comparison as in §7 of fano-middle-brauer, with $\xi=0$ on all new types and the marked projection on $U$ supported in $u$.

By §2 make $C_+(D_v,Y)$ of full row rank. At the terminal switch first zero the marked row on $H$ by the companion's fixed-row argument. This may be done using ordinary $U$ readings that have zero middle coordinate on $Y$ (take their negative-sign parts). The mark against hidden classes has no middle commutator because $N,X$ are diagonal, so these readings suffice. In particular the full row rank just obtained persists.

Consider $F_0=\{f\in F:C_+(f,Y)=0\}$. The map $d$ is injective on it by this rank. Formula (5) of fano-nilpotent-partners, with $\omega$ killing $d_*$, keeps all these $Y$ entries and can set the pairing of $F_0$ with the $n$ indicated $\kappa_j v$ continuations arbitrarily. Indeed their respective $d$ and $e$ character subspaces are independent modulo the marked character by the axis tests. Since $\dim F_0\le\dim(F/D_v)<n$, make this pairing injective on $F_0$. Thus $F$ has injective rows against $F+Y$. As in fano-diagonal-partners §6, this suffices to complete both matrices by the private middle commutators. The parity and original $Z$ condition finish the proof as there.

If (1) holds, replace the lift of $v$ by $v-\lambda w$ to cancel $b'$ on $G_L$. Its new restriction to $G_K$ is a negative-sign character vanishing over $L$, hence zero. Such a lift has to be made isotropic by an order-two digit change if necessary; this does not affect the $E$ projection being canceled. The present method gives no derivative in this remaining case.
