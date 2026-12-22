# C08 • Mixed Frobenius readings at inert norm primes

Here is the modification of the cochain argument of [spin.md](spin.md) needed for the all-inert schedule. It provides the individual induced characters for [C07/level.md](../C07/level.md) §3 and the signed input in [maynard.md](maynard.md). It makes no assertion concerning the simultaneous rank test on factors of the third output $G$.

## 1. Assumptions

Retain the fixed independent $w,\gamma$, $E=L_wL_\gamma$, $K=k(\zeta)$ and notations of spin.md. Work with its grid with $H,P$ exchanged. All terminal primes of $P_i,H_j$ are now inert in $K/k$, split completely in $E$, and simple, with disjoint supports between different norm choices. Assume all choices give the same prescribed local input classes at the finite old set $S$. Old Kummer comparisons below use sufficiently close local inputs and the same local branch and omitted lift conditions. Assume a reference global second Selmer lift for $c_{00}=[H_0/P_0]$ satisfying the lower matching at $S$. Write
$$
     t_i=[P_0/P_i],\qquad s_j=[H_j/H_0],
             \qquad c_{ij}=c_{00}+t_i+s_j .
$$
For a fixed finite space $\mathcal X$ of old sign classes unramified off $S$, the first copies $(a,0)$ of its elements must satisfy the opposite branch conditions at $S$. At the new inert primes these classes automatically vanish. The hypotheses to use their Cassels–Tate evaluations as the full obstruction to an actual branch lift remain those of spin.md or [C06/projection.md](../C06/projection.md).

The following are **marked prime conditions**. A mark designates a prime of $E$ above the degree-one prime of the relevant cubic root field, and, for $P_i$, a further relative-degree-one lift to the field $W$ below. They are part of the prime counts.

* On $P_0,P_i$ choose matched lifts to
$$
                   W=E(\sqrt[3]{a_1},\ldots,\sqrt[3]{a_m})
$$
for a basis of $\mathcal X$. Use sufficiently deep matched rays on $W$ and on $k$ from spin.md. On $H_0,H_j$ use matched lifts to $E$ and sufficiently deep rays on $E,k$. The conditions on a ratio are imposed by equality of the individual lifted classes to their reference classes, and similarly for the generators of the base prime quotients. The norm products must be compatible with the input congruences in the sense of normprimes:product. The modulus can be kept on a fixed set, independent of the number of input choices, after the old sign space is fixed.
* Enlarge $S$ with unit detectors and to kill the strict global sign space (unramified off $S$ and zero at $S$). This last kernel is contained in the fixed finite group of classes with every finite valuation divisible by three, and can be killed by testing that group at finitely many primes. Make all subsequent ratio choices close enough to one at these places too.

For clarity $W$ does **not** include $K$. Over $K$ the sign Kummer classes are independent of the ordinary classes, by the two eigensigns. Thus $[W:k]=3^{2+m}$ and its embeddings over any one embedding of $E$ are indexed by $\mathbf F_3^m$. At an inert prime splitting $E$ the affine action on this fiber is $\boldsymbol n\mapsto-\boldsymbol n+\boldsymbol a_g$. It has exactly one fixed point. In particular the required relative-degree-one lift to $W$ exists and is unique once its marked $E$ prime is given. Use a non-Galois norm from $W$ here. Taking the norm from its Galois closure would introduce residue degree two.

If the inputs themselves are to be chosen without any prior mark at the reference, imposing identical lifted rays still requires compatibility. This note checks the mixed comparison *given* the indicated marks. It does not prove compatibility of an arbitrary list of additional prime prescriptions with them.

## 2. Correcting the grid

The ray conditions give an element $\alpha_i\in W^\times$ of norm $(P_0/P_i)^e$ with $e\equiv1\bmod3$, near one at $S$ and with divisor on the matched $W$ lifts. Here polynomial values denote representatives, and norm equality uses the same unit adjustment as spin.md. To explain this adjustment when the field degree is $3^d$, take a generator of the matched divisor near one. Its norm divided by the specified norm ratio is a unit of $k$ (with any fixed fractional factors canceled). Require this unit to be a $3^N$-th power locally at enough additional places to make it such a power globally, with $N$ much larger than $d$. One can do so since the group of units modulo such powers is finite. The injection into the power classes over $k(\mu_{3^N})$ follows by inflation-restriction, as a central element acts on $\mu_{3^N}$ by inversion, killing the relevant first cohomology. Chebotarev then gives the detectors. At old places force the ratio sufficiently close to one that its $3^N$-th roots are near local roots of unity of $3$-power order. Taking a $3^{N-d}$-th power of the correcting base unit kills those roots and corrects the norm without disturbing the old near-one requirements. The same construction gives $\alpha'_j\in E^\times$ for $s_j$. Individual matched prime quotients downstairs have near-one generators.

Use the relative norm primitives for $(w,\gamma)$ in the two lower entries, as in spin.md. They define global changes $(p_i,\pi_i)$ for the $t_i$ direction, and $(p'_j,\rho_j)$ for the $s_j$ direction. At each matched inactive prime cancel the valuation of the total second lift model there by adding the appropriate multiple of the corresponding quotient generator, separately in each entry. This corrects ramification and is zero in local sign classes at the old set. It adds ramification only at the corresponding active prime.

At the fresh primes, both $w,\gamma$ are zero. On restriction to $K$ the unramified value of **every sign cocycle** unramified at the original inert prime is zero. Indeed an inert Frobenius $g$ acts by $-1$, so the value on $g^2$ is zero. This applies as well to $\pi_i,\rho_j$ on local decomposition groups where $\gamma=0$, since their differentials are $t_i\cup\gamma,s_j\cup\gamma$. The full local sign group over $k$ at such a prime is one-dimensional and any nonzero valuation spans it. At an active prime the ramified branch line on each lower entry is therefore the whole sign group, by the split ramified line calculation after restriction and the degree-two norm. The omitted line also contains it. At an inactive prime the corrected entries are unramified and the branch is unramified. These arguments give precisely the same additive grid of second Selmer lifts as in spin.md, **without** the $\Delta$ corrections or any near-one requirements at the primes of the other norm. The latter simplification is specific to inert primes.

## 3. The reading at a marked prime

Fix a nonzero $a\in\mathcal X$. For one row omit $i$ and use
$$
     d\pi=t\cup\gamma,\qquad dR=a\cup t,\qquad
                             dU=a\cup\pi+R\cup\gamma.                 \tag{1}
$$
For the raw norm primitive of $t$ take the norm of $\alpha_i$ to $L_\gamma(\sqrt[3]a)$ and use the weighted roots in spin.md (3). The formulas there work for the non-Galois field $W$ because they use only the affine action on the embeddings. Adding the valuation corrections to $\pi$ requires adding to $U$ a primitive of $a$ cupped with those corrections. Each cup is zero locally, as $a$ vanishes at the inert places, the correcting classes vanish at $S$ and the remaining local cups are unramified. Restriction to $K$, Brauer injectivity and corestriction give such a primitive. Choose it unramified off $S$ and the row supports. Indeed outside that set its inertias have finite support, and the obstruction to cancelling them by an ordinary character with unrestricted old values is the strict sign space, killed in §1. This follows from the same middle Poitou–Tate sequence used for the localization argument of reverseupper.

Let $q$ be a matched terminal prime of the **column**, including a reference prime with its negative valuation. Use the decomposition group giving the designated prime of $E$ and the unique fixed cube root of $a$ over it. Equivalently the embedding labelled by $(m,n)=(0,0)$ for $(\gamma,a)$ is the designated one. In the second column change $\rho=\rho^0+$ corrections, the raw inertia of $\rho^0$ at this prime is zero. Indeed the defining norm divisor is on the designated lift only, of $\gamma$ index $m=0$, and the weighted primitive multiplies that valuation by zero. The product-cocycle correction also vanishes since $\gamma=0$ locally. Hence
$$
            \rho|_{I_q}=\kappa_q\,s|_{I_q},
$$
where $\kappa_q$ is the fixed coefficient of the individual matched-generator correction in §2 in the oriented quotient. This coefficient is determined by the reference lift and the reference mark. It is the same at the active and inactive ends of the oriented quotient.

Over $K$ at this prime one has $a=t=\pi=\gamma=0$ pointwise. Therefore the mixed global cocycle of spin.md (4), and its local comparison, leave only
$$
                             U\cup s-R\cup\rho .
$$
Its invariant is the evaluation, up to a fixed nonzero scalar and the valuation of $s$, of
$$
                      U-\kappa_q R                                 \tag{2}
$$
on Frobenius at the designated prime of $E(\sqrt[3]a)$. In fact restriction to $K$ uses the square of this Frobenius, which doubles both ordinary values. The $\rho-\kappa_q s$ term is unramified and its cup with $R$ is zero. At the row terminals the column changes $s,\rho$ are unramified sign classes and vanish over $K$, as does $a$. At old places the near-one calculation $R=-j_t a$ and the mixed reindexing are unchanged. At all remaining places the relevant terms are unramified. Thus the analogue of spin.md (5) sums (2), with the oriented valuations over the column supports. In particular the reference terms are constants for each row.

No condition $R(q)=0$ is needed. Formula (2) also explains why it is important to use the marked lifts in both the analytic and cohomological comparisons. If an embedding whose marked divisor has index $m$ is used instead, the raw inertia becomes $m s$ and the coefficient subtracted from $U$ becomes $m+\kappa_q$. An unmarked trace of $U$ alone need not give the desired reading.

## 4. Induction and zero mean

On the subgroup fixing $E(\sqrt[3]a)$, $a=\gamma=0$ as cochains. Both $U$ and $R$ in (1) restrict to ordinary characters. Thus (2) is a ray character on a field of degree at most $27$ over $k$. One may include different fixed ray requirements at the marked $E$ prime by restriction to this same field, weighted by the indicator of the original ray class downstairs. At an inert input prime this lift is unique for each designated $E$ prime, so summing (2) over exactly the permitted marks is the induced-character calculation of C07/level.md §3. There is no need to assert that the readings are constant on the unmarked $E$ orbit. The distinction here is that the prime weight counts marks. When computing second moments the same actual mark must be used for both factors of a conjugated product.

For a Fourier test use the single corresponding $a=\sum f_l a_l$. The weighted-root calculation or linearity of the pairing and (1) permits the cochains for this $a$ to be computed separately. Comparing two rows for this same test requires only the single field $E(\sqrt[3]a)$. Even two arbitrary nonzero tests at a time need degree at most $81$ if the two root choices are independent. At inert primes their prescribed fixed roots always agree on dependencies when the root of a product is chosen multiplicatively.

For the vanishing of the mean take $g,h$ fixing $EK$ and having the independent sign evaluations $a(g)=1$, $t_i(h)=1$, $a(h)=t_i(g)=0$, killing the other row differences under consideration. These choices are possible from private row ramification and the sign of $a$. Choose $\sigma$ fixing the cubic input field $L_{w-\gamma}$ and $K$, with $\gamma(\sigma)=w(\sigma)=1$ and zero on the indicated sign classes. By (1),
$$
                      z=[[g,h],\sigma]
$$
fixes all the lower readings, including $R$, and changes $U_i$ by a unit and the other $U$ readings by zero. It is invisible to every abelian ray over $E$, since $[g,h]$ belongs to the commutator over $E$ and that subgroup is normal in $G_k$. It is also a commutator over the cubic input field. It fixes $a$ and $E$, so preserves the mark and the unique inert fixed root. Multiplication by $z$ permutes the compatible Frobenius elements in the marked count and cycles the value of (2). Equivalently the corresponding character on $E(\sqrt[3]a)$ has a nontrivial value on an element invisible on all the specified lower ray data. Its conditional mean is zero, for the difference of two rows as well. This assertion requires that no further condition imposed on the prime obstructs this translation. In particular one cannot prescribe the whole ray over a field already containing the mixed character.

This gives the bounded inducing degree and the cancellation required in (7) of maynard.md for the mixed readings, conditional on the indicated product and old ray compatibility. It does **not** identify the moving $G$ readings with these characters.
