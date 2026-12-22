# Odd jets against the other inflations of a scalar rotation

Proof for audit, 22 December 2026. Read with **fano-jet-affine** (JA), **fano-jet-general** (JG), and **fano-jet-inflations** (JI). This is a modification of their physical blocks. The raw cross symbols are **not** all zero; the nonzero ones lie in the common kernel of the scalar, residual, and six-dimensional affine representations. This distinction is essential. I use the leading inverse, degree bounds and binary extraction of those notes, with the changes justified below.

## 1. Claim

Let the joint line and sign group be $G=I\times\langle x\rangle$ of **fano-scalar** §1, $I=\langle z\rangle$, and put $N=\rho(z)-1$ on $M$, so that
$$
 N^2=0,\qquad N^\dagger=-N,\qquad N\eta(z)=0,\qquad
 \ker N/\operatorname{im}N=\langle\eta(z)\rangle .
$$
Write $V=\mathbf F_3\oplus M$ for the affine module with action $(a,w)\mapsto(a,\rho(g)w+a\eta(g))$, and $D=V\chi$. Use any of the equivalent signs of $\eta$ and the second coordinate. The regular norm
$$
                   \mathfrak n=1+z+z^2
$$
annihilates every sign of $M,V$ and the scalar modules, and their duals. This follows from $(z-1)^2=0$ on each, using $N\eta(z)=0$.

Suppose the ordinary positive Selmer has been cut to inflations and a positive lift of $\eta$ through length $n$ has been made, with an affine spanning collection of centres at scalar references as in JA §§1 and 9. Let $n\ge3$ be odd. Then by a scalar switch supported at split good places one can retain all lower equations and the pointed old two-layer data, preserving both residual Selmers, and make **every** ordinary next obstruction zero. This assertion concerns ordinary lifting with the same previously retained data as JA, not exact higher-pointed lifting at the original places. The essential output, independent of the Selmer cut, is the following variation of degree $2n-2$ on positive inflated tests $y$:
$$
          y\longmapsto \beta\big(y(z),N d\big),                  \tag{1}
$$
where $d$ ranges over affine differences. These fill the dual to the inflation group modulo $\eta$, since $H^1(I,M)=M/NM$ and the form on $M/\ker N$ induced by $N$ is perfect. The obstruction on $\eta$ itself is zero by alternation as in fano-stopping §1: when $n$ is odd the Weil–Châtelet image projected from a length-$n$ lift to the first layer is a power of $-3$ times the same class. Here and below all finiteness and duality inputs are as in the earlier notes.

## 2. The only change in the raw symbols

Use $n-1$ inverse blocks $Q_1,\dots,Q_{n-1}$ and $n-1$ scalar blocks $P_1,\dots,P_{n-1}$, one list per path. At $Q_1$ use the seed with two scalar references from JI §2 (or JA §4, line 1). Its first-lift probe evaluates one desired difference $d$, possibly after reversing sign. At every other block use a single scalar reference and ordinary paired-diagonal matrix. No Type 3 endpoint is needed. Take balanced probes $p_j$ on paired diagonal vertices of $Q_j$ and weights $b_j$ on $P_j$ as in JA §7. Thus $p_1$ pairs nontrivially with the seed displacement and kills constants on each reference type, each other $p_j$ has sum zero and $p_j^t p_j\ne0$, and $\sum b_j\ne0$. Use the ordinary triple templates
$$
        T_{Q_{j+1},P_j,Q_j}=p_{j+1} b_j p_j,\qquad
                           1\le j\le n-2,                        \tag{2}
$$
at the distinguished orientations, with all alternating exchanges, conjugate prescriptions and zero other templates, **before** introducing any terminal block $P=P_{n-1}$. All current raw cross matrices vanish. There are no pair templates. As in JA one can keep all centres geometric by use of the two-reference version with displacements zero or one.

Construct all terminal blocks last, in any order. Write $Q=Q_{n-1}$ of the same path. Take $\delta$ to be the product of distinguished private tame inertias at vertices of this $Q$, raised to the coefficients of $p_{n-1}$. Choose a positive lift $\gamma$ of $z$ acting with zero readings on the earlier regular source cocycles $B_q$. This is possible by multiplying by transported earlier inertias: each of the latter adjusts exactly one coordinate, since the sources have the specified independent private inertia. A choice may be made anew for each newest block. Take
$$
               c=[\gamma,\delta][\gamma^2,\delta],\qquad
              [g,h]=ghg^{-1}h^{-1}.                              \tag{3}
$$
Against all old data $c$ is trivial, because $\delta$ is. Against every earlier projected source in $M$, $V$ or a sign, or any scalar, the change is zero because the coefficient there is
$$
              (\rho(z)-1)+(\rho(z)^2-1)=\mathfrak n.
$$
The raw regular change is the norm, usually nonzero. At the distinguished Frobenius of vertex $i$ in $P$ use the common baseline, times $c^{(b_{n-1})_i}$. Set the baseline equal to the assigned scalar reference on all earlier data, including the projected primitives in §§3–4. As in JG §4 the earlier source values there are zero using unramified reference columns, and raw primitive readings on this baseline are constant across the new block. Within the block prescribe cross symbols using its earlier tame inertias. They do not disturb the indicated earlier fields.

Thus the new raw cross matrix is zero except on this terminal link, where it is a scalar multiple of the regular norm with physical weights $b_{n-1}p_{n-1}^t$, and its signed adjoint. The reverse block also vanishes in every projected representation, since the norm is adjoint to itself. The raw matrix still kills the scalar sign array. The duplicate-pair and antidiagonal selections are unchanged: the weights are constant on duplicates, and the additional cross block acts only on their paired diagonals. For self-colour selection take the same large supplies by subtype as in JG §4. In particular the raw change can be imposed before learning the self colours.

The residual operators, old outputs, scalar twist, affine first lift and projected cross matrices therefore have exactly the properties used by JA §§3–6. For the affine first lift this uses the actual six-dimensional affine module, not just the scalar and $M$ individually. All full residual classes continue by the same formula, since their residues transform through $M$ or $M\chi$. The leading inverse and all degree estimates use only these projected matrices. A separate check is needed for the arithmetic *symbols* of the higher stages, since one cannot use the assertion that raw sources vanish on every other block.

## 3. Projected reciprocity replaces raw reciprocity

Work over $k$ for symbols with a terminal link. A projected balanced source in a module $U$ is the sum of the regular sources at physical vertices, projected by assigning the distinguished residue $r_q\in U$ and the conjugate residues $g r_q$, with $\sum r_q=0$ in each reference type. Here $U$ can be $M$, its sign, the scalars, $D$, or the corresponding duals. Such a source has zero local class at every old place, and is literally zero at other blocks by §2. This applies also to the scalar twist component $A_i$ of one block and to the affine increment $B_i$ of JA §6: the paired-diagonal displacements have zero sums per reference type.

We use the following elementary fact for any of these modules. Enlarge the old set once so that local vanishing at the allowed places detects every degree-two class unramified outside them. Indeed the strict dual kernel in degree one restricts over $L$ to characters everywhere unramified and trivial at the places above the old set. They are zero after the old class-group enlargement. It therefore inflates from $G$, and is zero by adding an old prime with Frobenius $z$ and restriction–transfer from $I$. This remains true with any subset of the fresh blocks allowed. Poitou–Tate gives the desired degree-two assertion. In all uses below take cochains on the stated allowed group, so that the primitive can be chosen unramified outside the listed arguments and old places.

Suppose $U_1,U_2,U_3$ have a $G$-invariant trilinear evaluation to $\mu_3$, and the three inputs are projected balanced sources of three distinct blocks. Use, at later transitions, the tensor for the scalar, the preceding $M$ coefficient with its sign, and the dual $M$ tester. At the transition from grade one to grade two use the tensor obtained from
$$
         D\otimes D\longrightarrow M,\qquad
              (a,p),(b,q)\longmapsto a q-b p
$$
and its pairing with the dual of $M$. Equivariance follows from cancellation of the two affine translations. This is precisely the projected cup formula for JA (12), up to its fixed unit and a differential whose primitive is zero on an unused site.

Contract the cup of two inputs to the dual of the third. The cup has a global primitive by the fact above: it is locally zero in cohomology, using the old trivializations and the zero **projected** cross readings at all fresh sites. For each ordering evaluate a primitive on the Frobenii of the third block against its residues. This sum is independent of the primitive. A changing cocycle has its accidental inertias in the first two blocks removed by the usual projected sources; their cross readings are zero. The remaining old cocycle has constant readings by reference type. Alternatively use the global reciprocity argument in the next paragraph.

These sums agree up to the usual signs under cyclic exchange of the three inputs. Explicitly, for projected cocycles $a,b,c$ and primitives $dL_{ab}=-a\cup b$, $dL_{bc}=-b\cup c$ with the tensor contractions understood, apply reciprocity to
$$
                    L_{ab}\cup c + a\cup L_{bc}.                 \tag{4}
$$
The differential is zero. At old places $a=d t$, so the local class is that of $(L_{ab}+t\cup b)\cup c$, which is zero since $c$ is locally a coboundary. At the middle block $a=c=0$, while at the other two blocks the unramified primitive pairs with tame residues, giving the indicated sums. Reversing the first two entries uses the pointwise cup homotopy, zero at the third block. This proves the assertion including for the grade-two formula with the affine tensor. There is no use of a primitive for a single distinguished unprojected source with nonzero raw cross readings.

It follows that in studying any triple with at least one terminal block, we may take the newest block as reading slot. Let $L$ here denote the primitive of the other two projected inputs. The distinguished Frobenius change (3) has zero value on $L$: the two input cocycles vanish on $\gamma$, at most one has nonzero value on $\delta$, and the formula for the differential on these words therefore gives
$$
                   L(c)=\mathfrak n L(\delta)=0.
$$
For example, if the first input is supported on $Q$, the second is zero on both $\gamma$ and $\delta$, so the differential is identically zero on the subgroup they generate. All resulting dual output modules are annihilated by the norm. Baseline readings cancel by balance in the newest block. Hence **every triple involving any terminal block is zero**. Those involving only earlier blocks are unchanged from (2).

For the leading inverse on an unused block, the actual primitive $Y$ of the projected input and a primitive chosen unramified away from the earlier arguments differ by a residual cocycle over $k$. Its accidental inertias are removed exactly by subtracting the represented Frobenius matrix as in JA (10), because all other projected cross blocks vanish. The remaining old cocycle has constant readings by reference type. Thus the projected triple calculations determine the same Frobenius arrays modulo type constants as in JA, by duality with all balanced arrays on the unused block. All balance and propagation conclusions for the leading symbols there continue to hold. In particular no additional leading term can enter through an unprojected raw norm.

## 4. The pair with an inflation

For an inflated positive $y$ and an earlier projected source $Z_j$ of grade $M\chi$, let
$$
                      dR_j=-\beta(Z_j\cup y).
$$
Existence follows as before, since $Z_j$ is locally a coboundary at the old sites and $y$ is zero at every split support. This primitive takes values in $\mu_3$. The leading differential $A_i\cup Z_j$ at the final stage pairs against $y$ by the sum of $R_j(F_q)$ over $q$ in $i$, up to one fixed nonzero scalar, as in JG §7. This only uses the projected reciprocity (4). To see the special old-place point, if $A_i=d t_i$ then the actual old discrepancy in that argument is $L_{ij}+t_i Z_j$; its pairing is precisely the local class of (4). Conversely if $j$ is the newest block, one may take as its test the primitive of $A_i\cup y$ evaluated against the residue vector of $Z_j$. The old-place terms pick up no further correction: at old places with $Z_j=d h_j$ the difference from the previous evaluation is the differential of the cup homotopy with these trivializations. Equivalently use the compactly supported classes of $A_i,Z_j$ with their local primitives. Here is a direct verification of this exchange, to avoid any ambiguity about pointed local representatives.

Work with $\mu_3$ evaluation and the bilinear scalar action, so the products below use the indicated signed modules. Let $dL=-A_i\cup Z_j$. The pointwise product $P(g)=A_i(g) Z_j(g)$ obeys
$$
                   dP=-A_i\cup Z_j-Z_j\cup A_i .
$$
Then $L'=P-L$ satisfies $dL'=-Z_j\cup A_i$. Locally, with $A_i=d t_i$ and $Z_j=d h_j$,
$$
                L+t_i Z_j+L'+h_j A_i=d(t_i h_j).
$$
Thus the sum of the two transported old discrepancy pairings vanishes. Using (4) once for each ordering proves the claimed exchange up to the universal sign. The local trivializations used here can be the ones in the actual scalar transport; changing one by a local invariant has zero cup against the remaining locally trivial input.

For two nonterminal blocks this pair symbol is zero. The baseline readings are constant across the newest block, and the imposed commutators of two earlier inertias have no effect because $y$ vanishes on both inertias. The same argument applies to distinct pairs involving a terminal block except for its own link in (3). On the link, put $v=y(\gamma)=y(z)$ and $m=Z_Q(\delta)$, the latter being the $p_{n-1}$-weighted sum of its residues. Since $Z_Q(\gamma)=0$ and $y(\delta)=0$, the identity
$$
       R_Q(gh)=R_Q(g)+g R_Q(h)+\beta(Z_Q(g),g y(h))
$$
gives
$$
 R_Q(c)=-\beta(zm,v)-\beta(z^2m,(1+z)v)=-\beta(v,Nm).          \tag{5}
$$
Indeed all the $R_Q$ values on the individual generators in each commutator cancel, since $\chi(\gamma)=\chi(\delta)=1$. In expanding the two terms use $N^2=0$, $N^\dagger=-N$. The power of $c$ multiplies (5) by $(b_{n-1})_i$. Multiplication on the baseline introduces no cross term because $y(c)=0$. Summing gives a nonzero multiple of (5). If instead the newest block is the **source** $Z_P$, use the exchanged primitive of $A_Q\cup y$. Now $A_Q(\delta)=0$ by the zero sum of $p_{n-1}$, and $A_Q(\gamma)=0$ by preparation. The change therefore vanishes by the norm identity on its value module. This also explains why the link affects the desired orientation only.

## 5. Degree and extraction

Use JA §6 on the lifted leading inverse with the modified projected symbols. At grade $r$ the cochain bound is $2r-1$. The first correction is the affine action of the seed. Leading cochains for $r\ge2$ are balanced source arrays. Here no inverse at the final $P$ has an incoming probe because all triples with this block are zero. All other highest arrays are the propagation in (2), modulo constants by type. More explicitly, a differential at a scalar slot is constant as a function of the vertices of its block. In (2) it must then use a $P_j$, since each $Q$ probe is balanced. The two terms of the affine tensor at the first transition have the same rule. A transition at a $Q$ yields its probe times a vector, with a possible type constant. A type constant killed by the probes cannot propagate unless an inverse at the seed turns it into a new probe reading; starting at such a later stage will not leave enough slots to reach the terminal. An incoming probe at the seed would require a traversal from a nonconstant reading elsewhere before the seed was used, impossible with distinct labels. These are precisely the balance assertions of JA §7.

On an inflation, *every* last-grade residual source has old output pairing zero, since $y$ restricts to zero on every physical Frobenius. Thus the bound on the tested obstruction is $2n-2$. This statement includes terms coming from lower-order inputs to the final inverse. In the lifted formal series, output depending on the final inverse variable in grade exactly $n$ is source output at that grade and is killed; remnants of a source of grade at most $n-1$ use at most $2n-3$ labels, since it already includes its own inverse variable. Old local transports or further differentials acting on the previous grade are exactly the weight-one changes used to compute (4) at the final stage. The projected strict error has no highest contribution because the relevant global differential is a coboundary. Earlier coordinates have bound at most $2n-3$.

Consequently each term of degree $2n-2$ tested against $y$ is a final differential on a maximal preceding source symbol. Since $n\ge3$, the direct second-order action on the initial mark is already included in the first transition (2). By §4 the term survives only if that differential is at $P_{n-1}$ and the preceding source has a nonconstant $p_{n-1}$ reading at $Q_{n-1}$. This requires exactly the entire path starting at grade one at $Q_1$ and proceeding through (2), from $Q_j$ to $Q_{j+1}$. Each ordinary probe contracts with itself with nonzero squared sum, while each scalar weight has nonzero sum. The seed contraction gives $d$ up to sign. Equation (5) therefore gives a nonzero multiple of (1), with no terms of this degree crossing paths. Terms of smaller degree can depend on the unprescribed higher data, which does not affect the extraction.

Take disjoint copies of each required path and apply the binary extraction of JG and JA. The degree $2n-2$ correlations vanish for every nontrivial character of the selected last quotient, while every earlier equation has degree at most $2n-3$ and is satisfied at the origin. As in those notes the bound is on additive filtered summands before digit extraction. This gives all the values claimed in §1, with the original pointed two-layer data and ordinary first Selmers retained.

The use of a norm link depends on the affine module as well as $M$ being annihilated by the norm. With signs coupled it also matters that the chosen commutator has positive-sign action and that the given inflation classes are detected by the restrictions used. This note makes no general assertion for other line actions.

