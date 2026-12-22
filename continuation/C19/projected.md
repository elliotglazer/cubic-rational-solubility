# A rank-twelve projection for the Heisenberg case

This note gives an unconditional geometric calculation and a **conditional** fixed-support converse. The latter uses the $p$-adic Schanuel conjecture. Nothing in [no-active.md](no-active.md), [slow.md](slow.md), [cm.md](cm.md) or [transfer.md](transfer.md) uses that conjecture. The present problem resembles the conditional simultaneous exponential local-global principle of [Bacik, Theorem 29](https://arxiv.org/pdf/2609.16392#page=18), but requires several unknown exponents and geometric fibres. We give the argument directly.

## 1. The projection and its curves

Let $X/\mathbf Q$ be a smooth cubic surface with line field $B$, group $G$, line complement $U$, and normalized unit torus map $z:U\to T$ of [absolute.md](absolute.md). Suppose $G$ has a normal subgroup $\langle s\rangle$ of order three whose nine orbits on the 27 lines are tritangent triples. Suppose **fewer than six** of the nine triples are concurrent. Let
$$
       N'= (1-s)N,\qquad T'=T_{N'},\qquad f:U\to T'
$$
be the corresponding projection of the unit map. Here $N$ consists of all integral relations on the lines modulo the geometric Picard group, $T_{N'}$ has character lattice $N'$, and $\Lambda'=X_*(T')$. The projection is defined over $\mathbf Q$ because $1-s^{-1}$ has the same lattice image. No saturation is needed.

**Claim.** The torus $T'$ has dimension twelve. On **every** geometric irreducible curve in $U$ the multiplicative group of its restricted characters modulo constants has rank at least two. In particular $f$ is quasi-finite and its constructible image contains no dense open of a positive-dimensional torus coset.

Here is a certificate for the finite part. Write $v_L\in\Lambda'$ for the projected line valuation. For any two distinct tritangent triples $P,Q$, the only rational relations among columns with labels in $P\cup Q$ are the full $s$-triple sums contained there. [scalar_columns.py](scalar_columns.py) uses the 3-Sylow of [strict_check.py](strict_check.py), of order 81 as certified in [six-primes.md](six-primes.md), §3. Every order-three element can be relabelled into it. For each of its eight elements with the indicated tritangent orbits we check all 990 pairs. The counts by $(|P\cup Q|,\#\text{ contained full triples})$ are
$$
       (5,0):162,\quad (5,1):108,\quad
       (6,0):468,\quad(6,1):216,\quad(6,2):36.
$$
The computation uses an integral basis $n_1,\ldots,n_{20}$ of line relations as in [twenty.md](twenty.md). The column at $L$ has coordinates $((n_i)_L-(n_i)_{sL})_i$, up to replacing $s$ by its inverse. The script checks each full triple gives an integral zero sum and obtains the matching rank lower bound modulo 101. It also obtains rank twelve for the full matrix. For the upper bound, the line permutation space has $s$-fixed dimension nine, and the Picard space has $s$-fixed dimension one since the nine orbit sums all have the same Picard class and taking invariants is exact over $\mathbf Q$. The nonfixed part of the relation space therefore has dimension twelve.

On the normalization of the closure of a curve in $U$, consider a boundary contact with multiplicities $m_L>0$ at the lines containing its image. Its valuation on the projected units is $\sum m_L v_L$, supported within a tritangent triple since any two meeting lines span one and every line through the point is in its tangent plane. The finite calculation shows the vector is zero precisely at a concurrent $s$-triple with all three multiplicities equal. Each $s$-triple must be met, since its sum is a hyperplane section. Thus some valuation is nonzero.

If the valuation space had rank one there would be two opposite directions, both occupied by the degree-zero divisor identity. For two contacts of opposite directions, positive rational multiples of their vectors sum to zero. The relation on their two tritangent supports forces their combined weights to be constant on each $s$-triple. A nonzero contact cannot itself have constant positive weights on any full triple, since this would exhaust its support and give zero. Consequently two opposite contacts meet **exactly the same set of $s$-triples**. This holds for all nonzero contacts by comparison with an opposite one. At most three $s$-triples are thus met by nonzero contacts. Each remaining triple must be concurrent, contrary to the hypothesis. This proves the rank assertion, since on a proper curve zero divisor means constant.

A positive-dimensional fibre would contain a curve of rank zero. If a dense open of a positive-dimensional torus coset occurred in the image, choose a one-dimensional subcoset meeting this open. Its inverse image contains a curve mapping into that subcoset, of rank at most one, also impossible. This proves the claim.

**Fibre degree.** For a tritangent plane $P$ use its divisor $d_P$ as in [unit-equations.md](unit-equations.md). Fix an $s$-stable tritangent $P_0$. The characters
$$
                      d_P-d_{sP}=(1-s)(d_P-d_{P_0})
$$
generate $N'$ integrally, by the plane generator calculation there. Their readings are ratios of the plane equations up to fixed constants. Each prescribed fibre in $U$ is consequently the intersection of $U$ with a linear subspace. For a rational prescribed target this space is rational by equivariance, using all pairs $P,sP$ and $P,s^{-1}P$. If the fibre has points at every finite completion it gives a rational point of $X$. Indeed quasi-finiteness forces the subspace to be a point or line, since a plane section meeting $U$ has a positive-dimensional open part. A line section has degree three, and a single cubic orbit cannot have points at all finite places by Chebotarev. As in [cm.md](cm.md), the rational point produced need not be in $U$ if a boundary point is among the intersections.

## 2. The representation hypothesis

Assume in addition that $G$ contains a normal Heisenberg subgroup $H$ of order 27 and exponent three with centre $\langle s\rangle$. Let complex conjugation $c\in G$ invert $s$. These hypotheses can be checked on the lines. For the order-108 configuration of [C26](../C26/result.md), the two signs act on the abelianization through simultaneous negation and interchange. Inversion of the centre follows when the ordering sign at infinity is negative, by taking determinants on the abelianization. Transitivity then makes the nine scalar triples either all concurrent or all nonconcurrent, so that the geometric restriction in §1 only excludes the former.

Over $\overline{\mathbf Q}$ write the cocharacter representation as
$$
                          V=\Lambda'_{\overline{\mathbf Q}}
                               =\bigoplus_\rho \rho^{m_\rho}.
$$
Every constituent has central eigenvalues the two primitive cube roots, with equal multiplicity, since $c$ exchanges their eigenspaces. Their dimensions are multiples of three. Indeed on a nontrivial central eigenspace any two Heisenberg generators commute up to a primitive cube root, so the second permutes the three eigenspaces of the first transitively. Consequently
$$
                       \dim \rho^c=\tfrac12\dim\rho\ge3 .
$$
Put $L=\operatorname{Hom}(\mathcal O_B^\times,\mathbf Q)$, with the evident rational $G$-action. By the logarithmic unit theorem the multiplicity of $\rho$ in $L_{\overline{\mathbf Q}}$ is $\dim \rho^c$. This is the permutation representation on archimedean places minus one trivial constituent. In particular
$$
        \Gamma=T'(\mathbf Q)_{\mathrm{integral\ everywhere\ finite}},
       \qquad
        \Gamma\otimes\mathbf Q
              =\operatorname{Hom}_G(L,\Lambda'_\mathbf Q)
$$
has rank six. Choose generators $\gamma_1,\ldots,\gamma_6$ for its free part and write $A_i$ for the corresponding equivariant linear maps. If $e$ denotes an independent generic vector of $L$, the span $W_e$ of the columns $A_i e$ has dimension six.

Two useful facts about this generic span are as follows.

1. For any two independent algebraic vectors of $V$, their images modulo $W_e$ are independent.
2. If an algebraic linear map $A:L_{\overline{\mathbf Q}}\to V$ satisfies $Ae\in W_e$ generically, then $A$ is equivariant.

For each $\rho$, its $\dim\rho^c$ input copies supply that many independent generic vectors in $\rho$. In each output copy of $\rho$, $W_e$ is exactly their span $U_\rho$, independently in the different output copies. The codimension of $U_\rho$ is at least three. To prove (1), in a single output copy two independent projected inputs remain independent modulo a generic $U_\rho$. If every projection to one copy has rank at most one, each nonzero image survives in that copy. The joint rank two is then preserved. To prove (2), first vary all the other input types independently. Their contributions to that output copy must vanish, since the intersection of the generic $U_\rho$ is zero. Scale each input vector in the $\rho$-type independently. The contribution from each lies in every generic span containing that input vector, hence lies on its own line. A linear map carrying every vector to its line is scalar. This proves equivariance. The same proofs work whenever each constituent has $\dim\rho-\dim\rho^c\ge2$, with no trivial constituent.

## 3. A conditional local conclusion

For this section assume the $p$-adic Schanuel inequality. In the unit form needed here, for local units $u_i$ in a finite extension of $\mathbf Q_p$, the transcendence degree over $\mathbf Q$ of the $u_i$ and their $p$-adic logarithms is at least the rational linear rank of the logarithms. This follows from the usual statement on an exponential disc by taking common powers.

Fix $t\in T'(\mathbf Q)$. If $P_p\in U(\mathbf Q_p)$ and $y=f(P_p)/t$ lies in the local closure of $\Gamma$, then $y$ lies in the **division hull** of $\Gamma$. More precisely $y^m\in\Gamma$ for some $m>0$, with the coordinates viewed in a geometric splitting.

Choose a place of $B$ over $p$, a basis of the free part of $\mathcal O_B^\times$, and let $e$ be the vector of their logarithms. The logarithms are rationally independent because the logarithm kernel on local units is torsion. By the hypothesis the entries of $e$ are algebraically independent. Thus $e$ realizes all the generic facts in §2. The vector $w=\log y$ lies in $W_e$, by taking the closure of the free generators and ignoring finite torsion.

Write $s_0=\dim L$. Let $d$ be the rank of the coordinates of $w$ modulo the rational span of the entries of $e$. There is a rational $d$-plane $D\subset\Lambda'_\mathbf Q$ and a rational linear map $A:L\to\Lambda'_\mathbf Q$ such that $w-Ae\in D$ after extending scalars. Take $D$ to be the annihilator of the exact rational relations modulo that span. Put $a=\operatorname{trdeg}_\mathbf Q y$, so $a\le2$. The affine linear conditions $w\in W_e\cap(Ae+D)$ imply
$$
   s_0+d\ \le\ \operatorname{trdeg}_\mathbf Q(e,w,y)
        \ \le\ s_0+\dim(W_e\cap D)+a .                               \tag{1}
$$
The first bound is the conjectural one. The second follows by ordinary linear elimination over the field generated by $e$. Every character annihilating $D$ takes an algebraic value at $y$. Indeed its logarithm is a rational combination of logs of global units, and after clearing denominators the remaining local unit is torsion.

If $a=2$, the point is generic on the two-dimensional image. There are no nontrivial constant characters on that image by the inclusion of $N'$ into the line relations. Hence $d=12$, contradicting (1) since $\dim W_e=6$. If $a=1$, the algebraic locus is a curve, and it lifts to an algebraic curve in $U$ by quasi-finiteness and constructibility. By §1 it carries at least two independent nonconstant unit directions, so $d\ge2$. By §2 the image of $D$ modulo $W_e$ has dimension at least two, contradicting (1). Hence $a=0$, and then (1) and §2 force $d=0$. We have $w=Ae$ and §2 gives $A\in\operatorname{Hom}_G(L,\Lambda'_\mathbf Q)$. Expressing $A$ in the rational basis $A_i$, clearing denominators and killing the remaining torsion proves the conclusion.

There are only finitely many possible geometric $y$ of this kind, independently of $p$. Here one uses the finite-rank unit equation theorem of [Evertse–Schlickewei–Schmidt](https://annals.math.princeton.edu/2002/155-3/p04). For each Laurent equation defining the closure of $f(U)/t$, partition a vanishing sum into minimal vanishing subsums. The theorem gives finitely many values for their monomial ratios on the division hull, after division by one term of each subsum. Intersecting these conditions leaves finitely many torus cosets inside the closure. If infinitely many points of the constructible image remained, apply the same argument to their Zariski closure. Each positive-dimensional irreducible component on which they are dense is a torus coset generically in the image, contrary to §1.

## 4. Why a finite list forces one rational torus point

The following argument is unconditional and applies to any torus $T'/\mathbf Q$ with integral subgroup $\Gamma$ as in §2. Let one tuple at the finite places be in the closure of the diagonal $\Gamma$, in the product of local integral groups. Suppose at primes of density one the tuple belongs geometrically to a fixed finite subset $\mathcal Y$ of the division hull of $\Gamma$. Then the tuple is diagonal, given by a single member of $\Gamma$.

Write $\gamma_1,\ldots,\gamma_r$ for a basis modulo torsion. Compactness gives a torsion element $\xi\in\Gamma$ and $\alpha\in\widehat{\mathbf Z}^{\,r}$ whose evaluations $\xi\prod\gamma_i^{\alpha_i}$ realize the entire tuple, since all local integral groups are profinite. Take $M$ killing the torsion and sufficiently divisible that
$$
                  y^M=\prod_i\gamma_i^{a_{y,i}},
             \qquad a_y\in\mathbf Z^r,\quad y\in\mathcal Y.
$$
At each prime of the indicated density-one set there is therefore some $y$ with
$$
                  \prod_i\gamma_i^{M\alpha_i-a_{y,i}}=1              \tag{2}
$$
in local split coordinates.

For a free basis $u_1,\ldots,u_b$ of $\mathcal O_B^\times$ modulo torsion consider the Kummer homomorphism
$$
  \kappa:G_{B(\mu_\infty)}
               \longrightarrow \widehat{\mathbf Z}(1)^b
$$
recording their compatible divisions. Its image projects to a full-rank subgroup in $\mathbf Z_\ell(1)^b$ at every prime $\ell$. Here is a proof. In the cyclotomic image of $G_B$, choose an element acting on the $\ell$-power roots by $c\ne1$ and let $h=v_\ell(c-1)$. If a product $u^a$ has an $\ell^n$-th root in $B(\mu_\infty)$, its Kummer cocycle descends to the abelian cyclotomic group. There $c-1$ kills its class: compare the cocycle on the two orders of a product with the chosen element, obtaining a coboundary. Hence $\ell^h a\in\ell^n\mathbf Z^b$, since an $\ell^n$-th root of a unit lying in $B$ is a unit. By finite duality the image at level $n$ contains the $\ell^h$-multiples. Compactness proves the assertion. Finite torsion in the coordinates of the $\gamma_i$ is immaterial because all its roots are cyclotomic.

Fix any $\sigma\in G_{B(\mu_\infty)}$ and any modulus $m$. Chebotarev supplies primes of the density-one set with Frobenius equal to the chosen element in a finite normal quotient recording $B$, $\mu_m$ and the $m$-th divisions of all coordinates of the $\gamma_i$. Use a chosen geometric prime above the rational one, and avoid the finite bad set. The prime splits $B(\mu_m)$ at this level. Reducing (2) modulo $m$-th powers shows that $\kappa(\sigma)\bmod m$ annihilates all coordinate exponents of the corresponding $M\alpha-a_y$. This argument uses only ordinary integer representatives of profinite exponents modulo $m$. A subsequence along factorials fixes $y$, so for each $\sigma$ one of the finitely many $y$ works simultaneously at every modulus.

If $M\alpha-a_y\ne0$, choose an $\ell$-component on which it is nonzero. Some coordinate exponent combination in the basis of global units is nonzero over $\mathbf Z_\ell$, by independence of the $\gamma_i$ modulo torsion. The set of $\kappa(\sigma)$ annihilating that combination has zero Haar measure in the compact image, by the full-rank assertion. Finitely many such sets cannot cover the image. Thus $M\alpha=a_y$ for one $y$, forcing $\alpha\in\mathbf Z^r$ since $\mathbf Q\cap\widehat{\mathbf Z}=\mathbf Z$ in the finite adeles. This proves the diagonal assertion, including the original single torsion element $\xi$.

## 5. Fixed-support consequence

Assume §§1–2 and the $p$-adic Schanuel inequality at a density-one set of rational primes. Suppose one tuple $P_v\in U(\mathbf Q_v)$ admits global Kummer matches for $f(P_v)$ at every order on a cofinal divisibility sequence and that its number of visible valuation places is bounded on that sequence. It suffices to suppose these conditions on the full unit torus since they project. Then $X(\mathbf Q)\ne\varnothing$.

Indeed §1 of [cm.md](cm.md) before using the CM hypothesis applies to the torus $T'$ unchanged. It gives exact valuation matches at every finite place for representatives at every factorial modulus. Divide by one of these rational representatives $t$. The finite tuple $f(P_v)/t$ is now in the closure of $\Gamma$ in the product of local integral groups, since each finite quotient is killed by a sufficiently divisible factorial. Section 3 places every component at the density-one set in the same finite subset of the division hull. Section 4 therefore gives a single diagonal value. The fibre argument of §1 gives the rational point. This is a converse for a **bounded** support condition. Neither the geometric calculations nor the conjectural inequality provide a bound on the locations of the supporting primes.

The same method treats any action where $\Lambda$ itself has no trivial constituent, every irreducible constituent has minus dimension at least two under complex conjugation, and the total minus dimension is at least three. One uses the full torus and [unit-equations.md](unit-equations.md), §§1–2, in place of §1 here. A curve in $U$ with at most one independent unit would be contained in a one-dimensional torus coset, hence its open image would be dense in such a coset. The 18 three-term identities then force the compared units constant by independence of monomials. More explicitly, beginning with any two skew line pencils as there, a ternary identity $\ell_k=A\ell_i+B\ell_j$ on the coset forces the three plane ratios constant relative to each other. In each pencil use all its triples of planes. Every two tritangent planes are connected by a chain of common pencils because the line intersection graph is connected. Thus all plane ratios are constant, impossible for a curve by the closed immersion. Here the final diagonal target already gives a rational point in $U$.
