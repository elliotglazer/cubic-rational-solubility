# Homogeneous and affine discrepancies forced by singular probes

Research note, 22 December 2026. Read with fano-jet-affine and fano-stopping. This tests the first mismatch outside $G_L$ and the next linear Tate discrepancy on $G_L$ by the same device. The probes are singular on purpose. The cost in extra residual classes and the compatibility of further stages are separate questions.

## 1. Induction state

Use the conventions $T/\lambda=M$, $X=x+\lambda\xi\bmod\lambda^2$ with $x$ inflated, $w_i=-\xi(\tau_i)$ at split scalar inertia $\tau_i$ acting by $\sigma=1+\lambda+\cdots$. Then $X$ is locally $d u_i$ with $\bar u_i=-w_i$. Take an actual lifted tester $Y$ in the system $T\chi^{m+1}$, and a candidate CM-linear map $\Pi:T\to T\chi^m$. Denote by $R$ the positive action and $R_m=\chi^m R$. Put
$$
 C(g)=R_m(g)\Pi R(g)^{-1}-\Pi,\qquad
 Z=\lambda Y+d_m b-\Pi X .
$$
Use these expressions through precision $\lambda^{r+1}$ for $r\ge2$, where both actual lifts exist through this precision and $b$ is a vector used to change the comparison by a coboundary. We seek to improve
$$
  C,Z\in\lambda^{r-1}\quad\text{on }G_k,\qquad
  C,Z\in\lambda^r\quad\text{on }G_L .                              \tag{1}
$$
For $r=2$ these follow from (14) of fano-jet-affine by taking $\bar\Pi=-P$ and $\bar b=-c$. Indeed on $G_L$ one has $y(h)+P\xi(h)-f(h)c=0$ and $[\Pi,f(h)]=0$; globally $(\chi^m(g)\rho(g)-1)(-c)+P x(g)=0$.

Write $s=\chi^{m+r}$, $t=s\chi=\chi^{m+r-1}$, and
$$
 B(g)=\lambda^{1-r}C(g)\bmod\lambda,\quad
 \alpha(g)=\lambda^{1-r}Z(g)\bmod\lambda,\quad g\in G_k,
$$
$$
 D(h)=\lambda^{-r}C(h)\bmod\lambda,\quad
 z(h)=\lambda^{-r}Z(h)\bmod\lambda,\quad h\in G_L.
$$
Both $B,\alpha$ factor through $G=G_k/G_L$, since
$$
 Z(gh)=Z(g)+R_m(g)Z(h)+C(g)R(g)X(h).
$$
In particular $\alpha$ need not be a cocycle. Both $z,D$ are additive on $G_L$, since $X(h)\equiv0\bmod\lambda$ there. The functions $B,D$ are independent of scalar twisting.

At a split scalar probe $q_i$ with distinguished Frobenius $F_i$ put $f_i=f(F_i)$, $D_i=D(F_i)$. One has
$$
 z(F_i)-f_i z(\tau_i)=-D_i w_i .                                   \tag{2}
$$
Indeed $\lambda Y$ is locally a coboundary: its residual vanishes, and at a ramified scalar site away from three local three-primary torsion is killed by $\lambda$. Thus locally $Z=d_m W+C\cup u_i$ for some vector $W$. Since $C(\tau_i)=0$ and the inertia difference is a uniformizer, $W$ has order at least $r-1$. This gives (2). Conjugating inertia also gives
$$
 z(g\tau_i g^{-1})=s(g)\rho(g)z(\tau_i)
    -\chi(g)\big(\alpha(g)+B(g)\rho(g)w_i\big).                    \tag{3}
$$
Indeed compare $Z(g\tau_i)$ with $Z((g\tau_i g^{-1})g)$. The conjugate inertia acts by $\sigma^{\chi(g)}$, whose difference from the identity is $\chi(g)\lambda$ to first order, and commutes with $\Pi$. The cross term uses $X(\tau_i)=-\lambda w_i$ to first order.

## 2. The scalar probe identity

Use the normalized columns of fano-interpolation with zero scalar unit reading at new sites. Prescribe types $h_i\in G_L$ giving $f_i,D_i,\xi_i=\xi(h_i)$ on the preexisting data. The $w_i$ range over a prescribed affine spanning set of line centres, and $m_i\in M$ are auxiliary tester residues. Write $c_{ijg}$ for row $i,1$ and column $j,g$ of the normalized signed self-adjoint fresh matrix, so $c_{ijg}=\chi(g)c_{ji,g^{-1}}$. Impose
$$
 \begin{split}
 \sum_{j,g} c_{ijg}\chi(g)&=0,\\
 \sum_{j,g} c_{ijg}\chi(g)(\rho(g)w_j+x(g))&= f_i w_i+\xi_i,\\
 \sum_{j,g} c_{ijg}t(g)\rho(g)m_j&= f_i m_i .
 \end{split}                                                       \tag{4}
$$
The first two are the scalar normalization and a geometric first lift (fano-jet-affine (7)). The last is a null vector of the ordinary residual graph in sign $t$. Require the unweighted count and the sums of $w_i,m_i$ to vanish separately for each old type. Use duplicated physical vertices and the simultaneous-color construction so the effective matrix on paired diagonals is as displayed. The two copies introduce a common invertible factor in the summed identities. Use mutually isotropic columns as in fano-jet-affine §2, or the $RZ/2$ correction of fano-interpolation, zero on all three balanced arrays in (4). No invertibility is imposed on these diagonal subspaces.

**Probe identity.** If (1) holds after insertion, then
$$
 \sum_i\beta\left(m_i,
       \sum_{j,g} c_{ijg}\chi(g)(\alpha(g)+B(g)\rho(g)w_j)
                          -D_i w_i\right)=0.                    \tag{5}
$$
Over $L$ pair the character $z$ with the sum of distinguished scalar sources having values $m_i$. By balance this source sum has zero old localization. Only these physical sites and their translates contribute; any later fresh primes must have zero readings on the source combination, as discussed below. The distinguished terms read $\beta(m_i,z(F_i))$. The opposite terms involve source Frobenius evaluations against $z(g\tau_jg^{-1})$, with factor $\chi(g)$ from the transported local invariant. Signed transposition gives equivalently
$$
   \sum_i\beta\left(m_i,z(F_i)-\sum_{j,g}c_{ijg}z(g\tau_jg^{-1})\right)=0.
$$
Now (2), (3), self-adjointness of $f_i$, and the last equation of (4) cancel all readings $z(\tau_i)$, giving (5). No restriction-corestriction division is used.

## 3. Exact rigidity calculation

Let $V$ be the direct sum of the affine column module and $M_t$. The action on a column is
$$
 g(a,w,m)=(\chi(g)a,\ \chi(g)(\rho(g)w+a x(g)),\
                                    t(g)\rho(g)m).
$$
Write $p_i=(1,w_i,m_i)$ and $q_i=(0,f_i w_i+\xi_i,f_i m_i)$. Thus (4) is just $\sum_{j,g} c_{ijg}g p_j=q_i$ with signed-symmetric coefficients. Add as many dummy sites of trivial type as needed to ensure that the $p_i$ span $V$. At such sites $q_i=0$ and $D_i=0$. All copies of a dummy column may be placed in groups of three so balance is automatic.

For any spanning input the criterion for solvability of (4) is
$$
                  \sum_i\Omega(p_i,q_i)=0                        \tag{6}
$$
for every alternating form on $V$ with multiplier $\chi$ for the $G$ action. Here is the linear proof. A tuple of linear forms $u_i$ annihilates the image of the symmetric matrix map exactly when $u_i(g p_j)+\chi(g)u_j(g^{-1}p_i)=0$ for all slots. This is also correct at a single unordered slot fixed by transposition: for a forced-zero slot the equation vanishes identically, and otherwise use invertibility of two. At $g=1$ the equations force $u_i=\Omega(p_i,-)$ for some alternating form, by testing every relation between the $p_i$ on a spanning set. The remaining equations give the multiplier rule. This proves (6).

First use only dummy sites, with repetitions for every spanning vector. The system (4) has right side zero. Program a separate singular packet for each matrix in a basis of its kernel, with the same inputs. The identity (5) for all those packets says that the functional
$$
        \sum_{ijg}c_{ijg}\chi(g)
              \beta(m_i,\alpha(g)+B(g)\rho(g)w_j)             \tag{7}
$$
is zero on that kernel. Hence it factors through the matrix map. Applying the same $g=1$ argument to this factorization gives a not necessarily equivariant alternating form $\Omega$ on $V$, because $\alpha(1)=B(1)=0$. For general $g$ the relation is
$$
 \begin{split}
 \Omega(p_i,g p_j)+\chi(g)\Omega(p_j,g^{-1}p_i)
  ={}&\chi(g)\beta(m_i,\alpha(g)+B(g)\rho(g)w_j)\\
     &+\beta(m_j,\alpha(g^{-1})+B(g^{-1})\rho(g^{-1})w_i).
 \end{split}                                                     \tag{8}
$$
Both sides extend bilinearly to $V\times V$ (multiply each $\alpha$ term by the scalar coordinate of its corresponding affine input). Take the first vector purely in $M_t$, the second purely affine. Write the cross block as
$$
     \Omega((0,0,m),(a,w,0))=\beta(m,S w+a b_0).
$$
Equation (8) gives exactly
$$
 \boxed{ B(g)=S-t(g)\rho(g)S\rho(g)^{-1},\qquad
         \alpha(g)=S x(g)+b_0-t(g)\rho(g)b_0. }                \tag{9}
$$
This calculation applies even when the original $\alpha$ was only an affine cochain. It treats the inflated discrepancy and the additive mismatch together.

## 4. Determining the next discrepancy on the line field

Fix one solution $(S,b_0)$ of (9). For any probe solving (4), substitution into (7), or evaluation of just the cross block of the preceding alternating form, gives
$$
 \sum_i \beta(m_i,S(f_i w_i+\xi_i))
                -\beta(f_i m_i,S w_i+b_0).
$$
The terms containing $\xi_i,b_0$ cancel by the zero sum of $m_i$ at each type. Thus (5) says
$$
     \sum_i\beta(m_i,(S f_i-f_i S-D_i)w_i)=0.                \tag{10}
$$

Here the allowed moments can be computed exactly. At each fixed type one can prescribe **any** tensor $\sum m_i\otimes w_i$, with
$$
 \sum 1=0,\quad \sum m_i=\sum w_i=0,\quad
          \sum m_i\otimes m_i=\sum w_i\otimes w_i=0 .
$$
Indeed for a generator $a\otimes(w-w')$ use three residues all $a$, at one copy of $w$ and two of $w'$, completing each centre count to a multiple of three by zero residues. The allowed centre differences span $M$. Sum the constructions and append dummy spanning columns as before. The pure-block contributions to (6) now vanish by the zero moments. The cross-block condition is precisely
$$
       \sum_i\beta(m_i,(S_0 f_i-f_i S_0)w_i)=0                \tag{11}
$$
for every solution $(S_0,b'_0)$ of the homogeneous version of (9). Indeed (9) with $B=\alpha=0$ says that the cross block has the required multiplier, and conversely a cross block satisfying this can be extended by zero on the pure blocks.

Select finitely many types recording every $(f_i,D_i)$ on the desired finite linear quotient, and one packet per basis functional (11) allows, using the preceding realization. The annihilator of the annihilator in (11) is the subspace of families $([S_0,f_i])_i$ for homogeneous solutions of (9). Consequently (10) implies that after modifying $(S,b_0)$ by a homogeneous solution, one has simultaneously
$$
                     D(h)=S f(h)-f(h)S\quad(h\in G_L).        \tag{12}
$$
This argument does not require independent control of $f$ and $D$. Scalar changes of $f$ commute with every $S$ and therefore do not affect (11)–(12).

For $r$ fixed let
$$
                  \Pi'=\Pi+\lambda^{r-1}S,\qquad
                  b'=b+\lambda^{r-1} b_0 .
$$
Equations (9)–(12) give
$$
   C',Z'\in\lambda^r\quad\text{on }G_k,\qquad
   C'\in\lambda^{r+1}\quad\text{on }G_L.                        \tag{13}
$$
The assertion for $Z'$ follows by subtracting $Sx$ and adding $t\rho b_0-b_0$ to $\alpha$. For $C'$ the residual global term is $B+t\rho S\rho^{-1}-S$, and the new restriction over $G_L$ is $D+[f,S]$. This is a simultaneous improvement even for an inflated nonzero $B$.

All packets for a finite precision bound can be chosen without knowing the later testers or lifts. Use a fixed finite set of Frobenius types detecting every action on the linear lattice at that bound. Take the two possible signs $t$, all spanning dummy-kernel basis matrices, and the basis of allowed combined moments above. They depend on $G,x,f$ and the centres, not $Y$. All probes can be introduced in one operation. Use mutually isotropic old columns (fano-jet-affine §2), a block diagonal matrix on the paired diagonals, and zero cross blocks between different probes. The old readings on the finite linear Tate systems are required in the choice of the fresh Frobenii. For the tests of (5) the sources are then zero at all probes outside their packet. Later balanced packets based solely at old scalar reference inertias also have zero Frobenius readings on these source combinations, **provided the reference is not itself a probe**: their old localizations are zero individually as combinations, and their restrictions to $G_L$ are characters on which the later modifying commutators vanish.

## 5. Further use and limits

1. For (13) alone no centralizer or sign-lift condition is needed. To use a prescribed *self-adjoint* comparison one must also control the adjoint of $S$. The required sign is $S^\dagger=(-1)^{m+r-1}S$. The part of $S$ of this sign automatically solves the matrix equations for $B,D$ when $\Pi$ already has the required sign, by taking adjoints. The opposite part may still have nonzero action on $x$ modulo coboundaries in (9). In the independent $C_9$ case and $r=2$, $m$ even, the ambiguous sign intertwiners are zero because the sign involution is trivial on the lines. In general this extra mismatch must be analyzed. At $r\ge3$ the term $\lambda^{r-1}S$ does not affect reduction modulo $\lambda^2$. Therefore once the first two layers have the adjoint sign, one can run the later tests **without** adjoint requirements on the intervening lifts, and take the correct adjoint part at the final precision without changing the two-layer comparison.
2. To repeat the same argument one needs $Z'|_{G_L}\in\lambda^{r+1}$. The previously invisible additive character $z'=Z'/\lambda^r\bmod\lambda$ there is $z(h)+f(h)b_0-S\xi(h)$. It may not vanish. Since $Y$ is a true deep lift, this character satisfies a one-step lifting condition on $G_L$ through the next layer. Its global counterpart has differential $-C'_r\cup x$ where $C'_r$ is inflated, and the new lift discrepancy at a split scalar site is $-D'_i w_i$. Thus it is natural to seek the analogue of the residual affine-killing method for such inhomogeneous systems. A proof of this additional rank step is not supplied here.
3. The permanent tester identity requires that the scalar sources previously used to test $z$ have zero readings at every later active prime, or that the profile be continued in the enlarged matrix. There is a simple mechanism for keeping (5) through a subsequent balanced packet operation. Insert **three identical copies** of each later block (including all prescribed diagonal and inter-type symbols), with no cross readings between copies, counting the whole group as one binary switch. The old-to-new readings on every old individual scalar source agree by type. Solve the residual graph at the new sites with right side the old tester source readings projected to the relevant sign. When the inverse sends type-constant data to balanced arrays of residues, its continuation has zero old scalar localization, and the old entries of the combined equations (4) are unchanged by reciprocity. Each of the repeated continuations is the same on diagonal slots, since the inverse data are the same there. Thus the three new portions of (5) sum to zero, including the terms with the new $B,\alpha$ and the old-to-new first symbols. In the old portion, terms involving those symbols cancel by zero aggregate of the new centres and the common slot counts, or by the three repetitions with identical readings. The graph of the affine centres in (4) has to include the old support; use the *actual post-probe* old cocycle for the new readings before continuing it. Equivalently at new places the change in the old $\xi$ is exactly the corestriction of the old affine columns. The raw old scalar generator may have a nonzero unit reading at the new place; choose Frobenius lifts with zero total unit reading and keep it on the old side of (4). This changes $f_i$ by a scalar and leaves (12) unchanged. This paragraph assumes the later operations have the stated packet properties; it is not a general invariance under free changes of twist.
4. The probes in §§3–4 may enlarge both residual groups. Their cost is finite for any prescribed precision test and independent of the subsequent number of variable packets, but it must be included in any argument using growth or using a minimal primary residual space. The identity (5) applies to *actual lifts* over a single resulting twist; it is not an assertion that arbitrary lower residual lifts survive through a probe operation.

