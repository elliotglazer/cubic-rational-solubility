# Higher jets on an inflated mark against mobile tests

Research draft, 22 December 2026. Read after fano-jet.md and fano-jet-general.md. This calculation uses the affine first-lift idea of fano-secondary.md. It replaces one of the ordinary ends of the $2n-1$ variable path by an affine input of degree one. The resulting path has $2n-2$ inputs. No acyclic auxiliary prime and no irreducibility hypothesis on the first Tate digit occur here.

## 1. Statement

Use the notation and hypotheses of fano-jet-general, allowing any finite splitting group $G=\operatorname{Gal}(L/k)$ containing the sign quotient. Fix a residual cocycle $x$ inflated from $G$ and a genuine Kummer lift through length $n\ge2$. In sign $s$ the first two layers have form
$$
                         X=x+\lambda \xi .
$$
The characteristic is three through these two layers. Take one or more reference elements $\delta_j\in G_L$ as in that note, products of old scalar inertia with Tate action $\sigma=1+\lambda+\lambda^2/2\bmod\lambda^3$. Write
$$
                            w_j=\xi(\delta_j).
$$
Let $y$ be a test in the residual dual grade $s\chi^{n+1}$, and require $y(\delta_j)=0$ on all the reference elements used. This last restriction will apply to the output coordinates we prescribe. It does not apply to the other test classes in the lower equations. Use the same adjoint coefficient form $\beta$.

The following are available generators of the output on the $y$'s in the sense of fano-jet-general §1, for $g\in G$, $\gamma\in G_L$:
$$
 \begin{split}
              &\beta(w_i-w_j,y(\gamma)),\\
              &\beta(\rho_s(g)w_i-x(g)-w_i,y(\gamma)).
 \end{split}                                                      \tag{1}
$$
Any system of output coordinates whose restrictions to the span of (1) are onto can be prescribed. The lower obstructions on $x$ are kept zero and the previously chosen first lift is kept on the old set up to local transport and coboundaries. The residual Selmer groups are identified in both signs, with all the stated test representatives retained literally.

When the $w_i$ include all line centers and the cited zero readings hold for the requested tests, the first line of (1) gives the entire dual on these tests modulo inflations, since the differences span $M_s$. With only a single reference site the second line retains the affine displacement from it. Nothing here proves the vanishing of exceptional entries on inflated tests.

## 2. Modified physical blocks

Use the scalar-source construction, notation and signed orientation of fano-jet-general §§2–4. A block may now have several **reference types** $j$, according to which element $\delta_j$ its physical places read on the old data. Each type has a number of physical places divisible by three, grouped in duplicate pairs. The same columns $h_j$ occur at each member of a type. They are unramified columns and mutually orthogonal including all their $G$-translates. The balanced condition on arrays means coordinate sum zero across the physical primes **of each reference type** at each fixed orientation $g$. In particular arrays constant on each type are balanced and comprise the annihilator of the balanced arrays for the signed scalar pairing. All statements about balanced contractions in §§3–4 of the preceding note hold with this refinement. The baseline primitive readings are constant on each reference type. All cross matrices between different blocks are zero.

Most blocks are ordinary, single-type blocks exactly as in that note. In a distinguished initial block, called a seed here, modify only the paired diagonal of the raw Frobenius matrix $C$; on the complementary antidiagonal use the same invertible padding as before. Write $\mathbf 1$ for the array constant one. All the following physical weights are constant within each duplicate pair.

For the first line of (1) use three types $i,j,0$, with type $0$ allowed to be an extra copy of either of the others, imposing balancing separately. Let $b$ be supported in $i,j$ with sums $1,-1$ respectively. Let $u$ be supported in type $0$ with
$$
                u\ne0,\qquad u^t\mathbf1=u^tu=0.
$$
For example use value one on three duplicate pairs and zero elsewhere. Set
$$
               C=(u b^t+b u^t)\otimes 1                         \tag{2}
$$
on the paired diagonal, where the identity is on the regular representation. Here matrices on physical weights use the ordinary dot product on physical vertices, counting both members of each duplicate pair.

For the second line use a single reference type $i$. Take $u$ as before and $b$ disjoint from $u$ with sum one. Let $\Delta$ be the regular-equivariant operator whose distinguished output reads $\chi(g)$ times the $g$-coordinate minus the identity coordinate. On the conjugate rows translate this prescription. Write $\Delta^*$ for the signed adjoint. Use
$$
              C=u b^t\otimes\Delta+b u^t\otimes\Delta^*.          \tag{3}
$$

In both cases this is signed self-adjoint. The indicated paired-diagonal operator has cube zero since $u^tu=u^tb=0$. It kills the array constant $\chi(g')$ on each $g'$-orientation: in (2) the sum of $b$ is zero, and in (3) $\Delta$ kills this sign array. Hence the total scalar twisting character $A$ of the block has zero Frobenius readings. All these matrices can be realized as stated. In fact they have zero diagonal blocks on the individual duplicate pairs since $u,b$ are disjoint. The self colors, Frobenius adjustment and antidiagonal completions are exactly as in fano-jet-general §2. Each subtype of physical weights can be padded with large counts preserving the required counts modulo three as in §4 there.

Write $P_s=1-C_s$ on the represented module in the correcting grade. For any array constant by reference type, $P_s^{-1}$ sends it to itself plus an array of the form $u m$, with $m$ a vector. This follows immediately from (2) or (3), since $C_s^2$ on the given array is zero. The result is balanced. Thus the residual continuity argument for (2) of fano-jet-general still gives the original Selmer spaces and old localizations, and literal persistence for all classes with zero gauge readings. A scalar $Z$ test with the analogous graph and zero gauge reading, when needed, is likewise unchanged.

## 3. Continuing the first lift

We index a physical prime by $q$ with reference type $j(q)$. Its scalar upstairs source at the distinguished place induces a cocycle $B_q$ over $k$ with values in the regular representation $\mathbf F_3[G]$, supported over $S$ and $q$. On restriction to $G_L$ its coordinates are exactly the translated scalar sources. Use the linear maps
$$
           A(e_g)=\chi(g),\qquad
           P_m(e_g)=\chi(g)(\rho_s(g)m-x(g)).
$$
The pair takes values equivariantly in the affine linearization
$$
        D=\{(a,p)\},\qquad
        g(a,p)=\big(\chi(g)a,\ \chi(g)(\rho_s(g)p-x(g)a)\big).
$$
For each block $b$ choose vectors $m_q$ below and put
$$
 (A_b,P_b)=\sum_{q\in b}(A,P_{m_q})(B_q),\qquad
              L_b=P_b+A_b x,
                                                               \tag{4}
$$
where $A_b x$ is pointwise. Thus $dP_b=x\cup A_b$ and $dL_b=-A_b\cup x$. With binary inputs $a_b$ the first lift continues as
$$
                       x+\lambda\left(\xi+\sum_b a_b L_b\right).
                                                               \tag{5}
$$
Indeed this has the required differential for the scalar-twisted representation.

The conditions on each block are as follows:

* The array $m$ must be balanced by type. Then $(A_b,P_b)$ is locally a coboundary at the old places. This follows by corestriction since each source has the same old column in its type and both the sum of the $m_q$ and the number of places vanish there. If $(A_b,P_b)=d(c_b,p_b)$ in $D$, then locally $L_b=d p_b-c_b x$, using the twisted first-grade action on $p_b$. This agrees with old transport to the new scalar twist up to a coboundary.
* At the distinguished place $q$ the new inertia reading of the first correction is $m_q$. The reading at $F_q$ is
$$
             w_{j(q)}+
               \sum_{q',g} C_{q,q'g}\chi(g)
                                  \big(\rho_s(g)m_{q'}-x(g)\big),
                                                               \tag{6}
$$
since $x$ is identically zero on $G_L$. These two readings must agree on the active input by the local Kummer graph. At inactive sites the correction is unramified. No other block affects either reading.

In ordinary blocks take $m_q=w_{j(q)}$. In the seed take
$$
      m_q=w_{j(q)}+u_q v,\qquad
      v=\begin{cases}
         w_i-w_j &\text{for (2)},\\
         \rho_s(g) w_i-x(g)-w_i &\text{for (3)} .
         \end{cases}                                           \tag{7}
$$
These solve (6) by the definition of $C$. In (3) the transposed part has input a constant plus $u$ times a constant, both killed by the $u^t$ reading. This verifies both requirements. On $G_L$ each $L_b$ is literally a balanced array of source characters, with coefficient $\chi(g)(\rho_s(g)m_q-x(g))$ at the transported place. At every other block it vanishes locally.

## 4. Cochain equations and degrees

Use the global cochain equations and the old and strict-coordinate projections of fano-jet-general §5, with one simplification. **Retain every old local equation as an output**, solving none of them in the inverse. The selected equations are the projection to global coboundaries and the fresh graphs. Thus there is no old feedback (6) of that note. The right inverse first solves the global projected equation by a fixed complement to the global cocycles, then corrects the fresh equations by
$$
             (1-a_b C_s)^{-1}
                       \{r_b-Y(\tau_b)+a_bY(F_b)\}.
                                                               \tag{8}
$$
This is affine on the binary inputs. All unselected old equations are in a space of fixed size, independent of the new primes. If all vanish, the first-error argument there gives actual Kummer lifts. At the last stage the obstruction on a test $y$ is the same fixed linear combination of old errors and strict degree-two error as there. Requiring unprojected old quotient errors to vanish through earlier grades is stronger than merely requiring their obstruction classes to vanish. It holds at the origin, which is all the extraction argument needs.

Start the lifted inverse with the chosen old lift plus arbitrary cochain lifts of $\lambda\sum_b a_b L_b$ in (5). Their fresh evaluations may be chosen to have zero at every other block. Use the same exact lifting of (8) as in fano-jet-general. By (5), all errors begin in grade at least two. The affine input itself has degree one in grade one. The weight-$j$ changes of the equations have degree at most $j$, counting the number of distinct variables before taking digits. The initial errors in the fresh equations use only the variable of the block in question. Thus the cochain family in grade $r\ge1$ has degree at most $2r-1$, by the affine inverse. The unselected outputs have this same bound. When tested against the specified $y$ at the last grade $n$, the degree bound improves to **$2n-2$**. To see this, choose the lifted leading old linear correction of all source representatives to pair to zero against these tests exactly. This is possible because the residual source columns pair to zero by the reference readings, and we may lift into that same kernel. The strict coordinate projection is zero on all leading sources as well. Thus no final inverse toggle is charged in the requested output. The global part of the inverse is independent of the toggles. As in fano-jet-general, one still counts only the last filtration layer once, since the unselected outputs at lower grades have degree at most $2n-3$.

In the grade-two part the only contribution of degree two **before** the inverse in (8) comes from distinct blocks $i,j$. Its global differential term is
$$
              H_{ij}= A_i\cup L_j + A_j\cup L_i
                                      +(A_i A_j)\cup x,         \tag{9}
$$
where the last product in parentheses is pointwise. This includes the mixed second digit of the scalar action, not just the two first-order terms. The corresponding old scalar transports are checked below. For grades $r\ge3$, the maximal term before (8) uses one fresh first differential on the preceding top symbol, as in fano-jet-general. To reach the final degree $2n-2$, every intermediate stage from grade two through $n-1$ must use its extra toggle.

## 5. The special second-order equation

Put $B_i^*=(A_i,P_i)$ with the $D$-action of §3 and use the equivariant alternating map
$$
               F((a,p),(b,q))=a q-b p\ \in M_s.
$$
Then
$$
 \begin{split}
 U_{ij}&=A_iA_j x+(A_iP_j+A_jP_i)/2,\\
 H_{ij}+dU_{ij}&=K_{ij}
     =\tfrac12\left(F(B_i^*\cup B_j^*)+F(B_j^*\cup B_i^*)\right).
 \end{split}                                                      \tag{10}
$$
All the products in the first line are pointwise. For a check, write $a_i=A_i(\sigma')$, $b_i=\chi(\sigma')A_i(\tau')$ at the input pair $(\sigma',\tau')$. After expanding the left side, the part indexed by $i,j$ in the symmetrized sum is half
$$
       a_i\,\sigma'P_j(\tau')-P_i(\sigma') b_j
                                       -a_i b_j x(\sigma').
$$
This is precisely the stated $F$ with transport in $D$.

The class of $K_{ij}$ vanishes globally. Each $B_i^*$ is the corestriction of a **balanced** upstairs array on distinguished places, with coefficients $(1,m_q)$, by §3. The cup with $B_j^*$ therefore vanishes by the projection formula, since the restricted cup is locally zero everywhere upstairs and only uses primes in $S,i,j$. This proves existence of a primitive already on that allowed group. Consequently the grade-two correction before the fresh toggle has a genuine differential $-H_{ij}$. Restricted to $G_L$ this reads simply
$$
                     -A_i\cup L_j-A_j\cup L_i,
$$
so the leading response on every later unused inverse block is given by the two ordinary triple symbols of fano-jet-general. The $U_{ij}$ term cannot be omitted in a calculation downstairs. No argument by dividing by $[L:k]$ is valid here.

When $n=2$ this is the **last** equation. Here are the additional details computing its top output. Write $Y$ for the correction with $dY=-H_{ij}$ and $Y'=Y-U_{ij}$, so that $dY'=-K_{ij}$. At an old place put $B_i^*=d t_i$, $t_i=(c_i,p_i)$, with the analogous definition for $j$. To compare (5) to the scalar-transported old class, use the coboundary of $\lambda\sum a_i p_i$ for the twisted representation. In the mixed term the old cochain to subtract from $Y$ is
$$
          J_{ij}(g)=c_i c_j x(g)
                   + A_i(g)\,g p_j + A_j(g)\,g p_i ,
$$
where the action on $p_j$ in this line is the ordinary $\chi\rho_s$ action. Indeed the mixed term in $\sigma^{-\sum a_i c_i}$ is $c_i c_j$, and the two other terms are the mixed terms from the local coboundary.

One has the identity
$$
   J_{ij}-U_{ij}=
       -\tfrac12\left(F(t_i,B_j^*)+F(t_j,B_i^*)\right)
                            +\tfrac12 d(c_i p_j+c_j p_i).        \tag{11}
$$
To check, at $g$ write $b_i=\chi(g)c_i$, $q_i=\chi(g)\rho_s(g)p_i-b_i x(g)$. Thus $A_i(g)=b_i-c_i$, $P_i(g)=q_i-p_i$. After moving the two $F$ terms to the left, it is
$$
       b_i b_j x(g)
           +(b_i q_j+b_j q_i-c_i p_j-c_j p_i)/2
$$
as required. Hence the tested old local discrepancy is $Y'$ less the first term on the right of (11).

Choose $H_j(y)$ with $dH_j(y)=-B_j^*\cup y$, and analogously for $i$. Existence, with ramification only at $S$ and block $j$, follows as above using corestriction of the balanced arrays and the zero readings of $y$. Extend the notation $F$ to contract the resulting $M_s$ value with $y$'s coefficient module using $\beta$.

The cochain
$$
 \beta(Y'\cup y)
 +\tfrac12\big(F(B_i^*\cup H_j(y))+F(B_j^*\cup H_i(y))\big)
                                                               \tag{12}
$$
is closed. At the old places (11) makes the correction of the first term into the other two terms modulo coboundaries, by differentiating $F(t_i,H_j(y))$ and its mate. All fresh values of $y$ are zero. Consequently the total obstruction is, up to a unit, the sum of the last two terms of (12) at the fresh places.

In particular consider a pair template of fano-jet-general with distinguished coefficients $T_{q,r}(y)$ for $q$ in block $i$ and $r$ in $j$, no mixed orientations, and conjugate templates elsewhere. At the distinguished places $q$ of $i$ we obtain half the contraction of
$$
                        \beta(m_r-m_q,T_{q,r}(y)).               \tag{13}
$$
Indeed the two $D$ values are $(1,m_q),(1,m_r)$ in $F$. This is a contraction of balanced arrays since both the ones and the $m$ values are balanced by type. The primitive ambiguity at Frobenius is killed by this same balance. The reversed term at $j$ gives the same contribution because $F$ and the symbol both change sign. This proves (13) with unit coefficient, taking the scalar invariant convention into account.

## 6. Paths and their degree

For a single path take $n-1$ inverse blocks $Q_1,\ldots,Q_{n-1}$ with $Q_1$ the seed, and $n-1$ ordinary scalar blocks $P_1,\ldots,P_{n-1}$. The seed supplies its own variable already at first order. On $Q_1$ take a probe $d_1$ supported in the same reference subtype as $u$ and with
$$
                           d_1^t\mathbf 1=0,\qquad d_1^t u=1 .
$$
Use a paired difference from one place-pair of $u$ and one spare pair and rescale. For the other $Q_j$ use ordinary balanced probes $d_j$ constant on duplicates and with $d_j^t d_j\ne0$. On the $P_j$ use weights $e_j$ with nonzero sum, as in the preceding note.

Use one pair template on $(Q_{n-1},P_{n-1})$ with physical weights $d_{n-1},e_{n-1}$ and value $y(\gamma)$, and triples on $(Q_{j+1},P_j,Q_j)$ with weights $d_{j+1},e_j,d_j$, $1\le j\le n-2$. All templates concern the distinguished orientations, with changes of order and conjugates as required. Other free entries are zero. Use the construction in §4 of fano-jet-general, including the padding of each physical weight type, now sorting independently by reference type as well. All count requirements on the weights can be preserved modulo three while padding.

For $n=2$ formula (13) gives a unit times $\beta(v,y(\gamma))$ by (7): the type-constant values in $m$ are killed by the probe sum zero.

For $n\ge3$ the first stage uses (5). In computing the top symbols the grade-two stage uses (10); every later differential before the terminal stage uses (7) of fano-jet-general with balanced previous input. At each nonterminal inverse the variable part is the array of the resulting primitive readings after accidental inertia subtraction, acted on by $P^{-1}$ for that block. As in §6 of fano-jet-general these readings before the inverse are determined modulo constants by reference type, using the balanced scalar symbols. Here are details ensuring no extra high-degree terms enter.

1. A scalar differential slot in a triple always contracts with a constant-in-type array, so it must use the $P_j$ slot. A previous source in a $Q$ slot contributes only through its probe reading. A type-constant change to a source disappears in this contraction. This also handles the two terms in (9) after restriction. Every ordinary $Q$ response is a multiple of its probe plus a constant. The inverse acts by identity there. An ordinary $P$ response is constant only.
2. An inverse at a seed with no incoming probe can change its type constants into an array constant by type plus $u m'$ by (2)–(3). This is balanced. An incoming probe at a seed would have to come from its own adjacent ordinary $Q_2$. But a nonconstant reading there already needs a nonconstant reading of a $Q$ in that same path, tracing back to the seed.
   No repeated index is possible at maximal degree. Thus (8) never needs to act on an incoming probe at a seed in these terms. This proves inductively that all the required source arrays are balanced.
3. The terminal expression for $n\ge3$ is that of fano-jet-general §7. It needs a nonconstant reading at $Q_{n-1}$ in the path of its $P_{n-1}$ slot. The preceding argument shows that only traversal from $Q_1$ along that very path can contribute. There are exactly enough variables for that traversal and no spare steps. In particular a $u m'$ generated by the inverse at a **later** stage, as opposed to $u v$ in (7) at the first stage, cannot reach the terminal slot in time. There are no mixed highest terms between two disjoint paths.

The first contraction is therefore $d_1^t u=1$. Subsequent probe contractions are the nonzero squared sums, and each scalar contraction uses a nonzero sum. The last reading pairs with $y(\gamma)$. This gives a nonzero fixed unit times the claimed expression in (1) at degree $2n-2$, with no reverse traversal, since the initial mark was inflated. There is no factor from the degree of the splitting field.

The extraction from fano-jet §8 applies with $2n-2$ groups, since the earlier errors have degree at most $2n-3$ and are zero at the origin. For precision about the old output, take coordinates of the unselected old equations adapted to the terminal tests that vanish at every reference inertia. Keep the entire unselected error vector through grade $n-1$ but at grade $n$ only the specified scalar tests. As before strict errors are included in lower grades and evaluated by the fixed old comparison when present at grade $n$. Binary extraction is on this fixed filtered quotient, before splitting any integral carries. This proves the assertion of §1.
