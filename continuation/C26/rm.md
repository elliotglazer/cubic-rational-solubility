# Half-rank parity for the mixed surface with a norm-one scalar

Use the residual case of C26/result.md and the arithmetic identification and lattice of paper/cmaxesell.tex and paper/cmaxesnine.tex. Write $k=\mathbf Q(D)$, $D^2=-3(1-4u^3)$, $F=k(\zeta)$, $u=A/B$ in lowest terms. We assume the two global signs are independent. Assume $|A|>1$, and choose any prime $p\mid A$, including three. This includes all four small examples in result.md and the entire branch $v_3(u)>0$. There is a common initial cubic normalization of the factors over $k$, as described below. Denote the resulting principally polarized mixed surface by $W$.

**Proposition.** There is a quadratic extension $L/k$ disjoint from $F$ and a finite set of places $S$ of $k$ such that for every $T\in L^\times$ with
$$
             N_{L/k}T=1,\qquad
             T\in L_w^{\times3}\quad (w\mid S),
$$
the cubic twist satisfies
$$
                  \operatorname{rank} W_T(L)\equiv2\pmod 4
$$
under finiteness of $\mathrm{Sha}(W_T/L)[3^\infty]$. The conclusion also holds on the original isogenous mixed lattice with the same total scalar twist. The auxiliary field has degree four over the rationals and can avoid any prescribed finite extension over $k$. This is a positive even rank result. It does not provide the required global Kummer class of the line mark.

## Half-rank test

Let $(\mathcal A,\mu)$ be a principally polarized abelian variety over a number field $k$ and $R$ a symmetric endomorphism with $R^2=3$. Let $U\subset\mathcal A[R]$ be a Galois-stable Lagrangian for the alternating commutator pairing of $\mu R$. Write $a:\mathcal A\to\mathcal B=\mathcal A/U$, $ba=R$. Then under finiteness of $\mathrm{Sha}(\mathcal A/k)[3^\infty]$,
$$
 \frac12\operatorname{rank}\mathcal A(k)
      \equiv \sum_v \operatorname{ord}_3
        \frac{\#(\mathcal B(k_v)/a\mathcal A(k_v))}{\#U(k_v)}\pmod2.       \tag{1}
$$
For the idea of factoring a real multiplication isogeny compare [Shnidman, §4](https://arishnidman.github.io/SubmissionIMRNstyleRevision.pdf). We give the argument here for this field and dimension.

There is a symmetric isomorphism $\nu:\mathcal B\to\mathcal B^\vee$ with $a^\vee\nu a=\mu R$. Indeed transport the alternating integral Riemann form of the symmetric homomorphism $\mu R$ on the complex lattice to the larger lattice for the quotient by $U$. The integral dual of the old lattice modulo that lattice is $\mathcal A[R]$ with its discriminant pairing. Isotropy is exactly integrality on the new lattice and maximality gives unimodularity. The type $(1,1)$ condition persists. Thus the transported rational homomorphism is integral, and descends by uniqueness. Ampleness is not needed. We have $a^\vee\nu=\mu b$.

The finite three-primary Tate–Shafarevich groups for the two varieties have perfect alternating pairings via the indicated symmetric self-dualities. Indeed finiteness is invariant under isogeny, and [Poonen–Stoll, Corollary 6](https://arxiv.org/pdf/math/9911267) gives antisymmetry for every invariant Néron–Severi class, which suffices on the odd part. The maps on these groups are adjoint, hence their kernel orders have the same parity of valuation. As in paper/prymparity.tex, Lemma prymparity:index, subtract the two isogeny Selmer dimensions for $a,b$. Greenberg–Wiles gives the difference of the rational kernel dimensions plus the sum on the right of (1). Modulo two the global Kummer contributions give the same rational kernel terms plus the sum of the free cokernel lengths for $a,b$, since the difference of the two torsion lengths occurs twice. These free lengths sum to the valuation of the determinant of $R$ on the free part, namely half the ordinary rank by $R^2=3$. This proves (1).

## The endomorphism and its factorization

The enlargement giving $W^\circ$ in cmaxesell descends before normalization by cmaxesnine:parameter. On $G_F$, apply the normalization $\alpha/\xi_1$ of cmaxesell. It is cubic on this group because the line image is a three-group and the Tate image above it is pro-three. Its exponent is negated by the nontrivial coset over $k$ by semilinearity on the individually stable pure axes. Thus its Kummer class descends to $k$ by restriction and corestriction. Use this single scalar twist, on all factors. On the resulting $W$ there is an anti-deck involution $j$ over $F$ as in cmaxesell. Its two elliptic eigencurves are interchanged up to scalar isomorphism by the negative coset, since $X=(\lambda+D)/(\lambda-D)$ is inverted and their invariants differ by their pole orders at $p$. As in cmaxesdeep:main, this coset sends $j$ to $-\zeta^i j$, so replace $j$ by $\zeta^a j$ with $2a=i\bmod3$. Now $j$ and $\lambda$ both change sign by $\chi$. The involution preserves the polarization by the orthogonal eigencurve description. Consequently
$$
                   H=\lambda j,\qquad H^\dagger=H,\qquad H^2=3
$$
is a symmetric endomorphism over $k$ inverting the deck action. Its kernel $W[\lambda]$ has dimension two over $\mathbf F_3$ and is trivial over $F$ by cmaxesell:congr. Thus it has a $k$-stable line $C$, which is unchanged by every cubic twist.

Write $\tau$ for the nontrivial element of $\operatorname{Gal}(L/k)$. On $\mathcal A=\operatorname{Res}_{L/k}W_T$, take the descended product polarization. Over $L$, its two factors have twists $T,T^{-1}$. The off-diagonal maps given by $H$ define a symmetric endomorphism $R$ over $k$ interchanging them. Explicitly use a cube root of $T$ and its inverse to trivialize the two twists. Changing the root conjugates the matrix by $\operatorname{diag}(\zeta^i,\zeta^{-i})$, which commutes with it, and exchanging the factors commutes with it as well. This proves descent, symmetry and $R^2=3$. The subgroup $U=\operatorname{Res}_{L/k} C$ is Lagrangian. On the two copies of $W[H]$ the discriminant pairing of $R$ is zero on either factor and between them is the alternating discriminant pairing of $H$, as is seen directly from the off-diagonal Riemann form. It therefore vanishes on the two copies of the same line. The order is the required nine.

In (1) the quotient is the restriction of scalars of $f_T:W_T\to W_T/C$. The rank is $\operatorname{rank}W_T(L)$, and the local sum is simply the sum of the indices for $f_T$ over all places of $L$. The required finiteness follows by Shapiro, also for each product of local completions.

## Local computation

Choose a place $v_0\mid p$ of $k$. Its completion contains $\zeta$ since $1-4u^3$ is a local square, also at two where it is one modulo eight. We have $v_p(X)=\pm3v_p(u)$, with valuation extended from $\mathbf Q_p$. Indeed put $d=D/\lambda$. Then $(1+d)(1-d)=4u^3$, and the smaller factor valuation is zero at odd primes and one at two by the sum and reduction. Interchange the curves to make $X$ small. With $h=v_p(u)>0$, $s_0=27X^3$, the two invariant formulas in cmaxesell give
$$
 v_p(j_+)=3v_p(3)-9h<0,\qquad
 v_p(j_-)=3v_p(j_+).
$$
For example at three one has $v_p(s_0)=3+9h$ and uses the two formulas with $s_0,729/s_0$. Both curves are split multiplicative already. Indeed a potentially multiplicative elliptic curve is a quadratic twist of a split Tate curve. Over a field containing $\zeta$, the Tate curve has both composition factors on its three-torsion trivial, also in residue characteristic three. A nontrivial quadratic twist cannot have a rational point of order three, whereas each eigencurve has the rational line of kernel points of $\lambda$ over this field by cmaxesell:matrix.

Let $S$ contain $v_0$, all places above three, all infinite places, and all places of bad reduction of $W$. Choose $L/k$ nonsplit at $v_0$ and split at every other place of $S$ by weak approximation. A new ramified prime outside any prescribed discriminant ensures disjointness. Every term over $S\setminus\{v_0\}$ occurs twice by local triviality of the twist.

At the single place above $v_0$, put $K=L_w$. The index of $f_T$ there is odd. It suffices to compute on the product of two split Tate curves because their addition to $W$ is a degree-four isogeny, inducing an isomorphism on three-torsion and on the corresponding local cohomology at three. The group $C$ is rational. The local quotient is the kernel of
$$
      H^1(K,C)\longrightarrow H^1(K,E_+\times E_-).
$$
Here the source has dimension two away from three and $2+[K:\mathbf Q_3]$ at three by Kummer theory. Both are even since $K$ contains $\zeta$. Use Tate uniformization, with period lattice $\mathbf Z^2$ in a split torus. If $C$ is toric the map factors through the torus and is zero by Hilbert 90. Otherwise the map is injective. Indeed its composite to $H^2(K,\mathbf Z^2)$ is induced by the map from $C$ into $(\tfrac13\mathbf Z/\mathbf Z)^2$ recording the exponents of the cube roots of the two periods. This follows by cubing a chosen lift of a generator into the torus. Some coordinate is nonzero, and the associated connecting map is injective by $H^1(K,\mathbf Z)=0$. Subtracting the rational kernel dimension one proves the assertion.

Away from $S$, both $W$ and its quotient have good reduction. Where $v_w(T)$ is divisible by three the twist is unramified and the local index is zero. At every remaining place the underlying place of $k$ splits in $L$, by the norm-one condition. The two indices are equal. Indeed on either good variety $V=W,W/C$, inertia after either twist acts through the full scalar group of order three on the three-adic module. Thus the inertia-fixed three-power torsion is exactly $V[\lambda]$, on which the twist is trivial. The index at a prime away from three is the difference of the lengths of the rational three-primary torsion groups, so is independent of which of the two ramified twists is used. All these contributions cancel modulo two. This proves the proposition.

The twist set is infinite even modulo cubes. For example, prescribe a nonzero valuation of $x$ at one place of a fresh split pair and zero at its conjugate, and make $x$ close to one at $S$. Use $T=x/\tau x$, avoiding all previously used supports when selecting the fresh pair.

## Compatibility with the pure axes

The following limitation applies to the method even if the local triviality requirement on $T$ is dropped and the fields are enlarged. Assume the residual inert and three-adic hypotheses of C10/result.md §11. Let $k'\supset k$ be any number field, $L/k'$ quadratic, and suppose $N_{L/k'}T$ is a cube. With the common initial normalization as above and the shifts of notes/h3-descent §1, **each pure elliptic factor has even rank over $L$** under the three-primary finiteness hypotheses of prymparity:index on the factors and their sign twists.

Indeed use the model $\mathscr E_b:y^2+b y=x^3$ with $b=aT$, $a=q^{-1},qP,q/P$, up to the harmless $\chi$ twist and isogeny. For the local indices of prymparity:index, the three-adic places all contain $\zeta$, so contribute in total $[L:\mathbf Q]/2$, canceled by the complex places. Away from three every place containing $\zeta$ has index zero. At a remaining place $w$ over a rational prime $p\equiv2\bmod 3$, both $q,P$ are local cubes. Indeed the sign of $D$ is unramified over $\mathbf Q_p$ and must split there because $D\in L_w$ but $\zeta\notin L_w$. The rational unit group consists of cubes, and $3\mid v_p(q)$ implies $3\mid v_p(P)$ by $q=(1+P)^2/P$. If $3\mid v_w(T)$ then the curve has good reduction since a unit parameter gives discriminant $-27b^4$ a unit. Otherwise the place of $k'$ below $w$ splits in $L$, by the norm requirement. Both places contribute the same parity. Over each cyclotomic quadratic extension the three-power torsion fixed by inertia is precisely the rational order-three kernel of $\lambda$, so both indices have odd parity by the local torsion formula in C10 §11. This proves the claim.

There is also an obstruction to descending individual scalar parameters on the two exchanged axes. If $[L:k]$ is prime to three then neither of $[q P^{\pm1} T]$ in $L^\times/L^{\times3}$ can be represented by an element of a subfield $K\subset L$ not containing $D$. Indeed its norm to $k$ is $[qP^{\pm1}]^{[L:k]}$, noninvariant under conjugation over $\mathbf Q$ by nontriviality of $[P]$. But the norm of an element of such a $K$ would be rational, by linear disjointness from $k$. Thus even arranging an auxiliary symmetry to descend one axis independently encounters a restriction.

The uncovered numerator case in the mixed proposition is $A=-1$ since $3\mid B$ requires $A\equiv-1\pmod3$. It is not empty at the arithmetic-filter level. For example $B=324$ gives $B^3+3=3\cdot11337409$ and $B^3+4=4\cdot8503057$. The odd factors displayed are primes split modulo three and the former is represented by $4p=i^2+2187j^2$. These checks and the dyadic sign are immediate by the trial divisions and congruence tests in result.md.

## A local restriction on the line mark

There is a stronger issue with applying this rank result to the mark. Use the signed lattice and upper labels of notes/h3-mixed-terminal §§1,4. Under those identifications, for **any** scalar $T$ and **any** completion $K$ over a numerator prime $p\mid A$ of any extension of $k$, local Kummer solubility of the mark requires
$$
                    [P]\in\langle[T]\rangle
                      \quad\text{in } K^\times/K^{\times3}.            \tag{2}
$$
Here $T$ measures the further scalar after the common normalization. In particular if the completion has degree prime to three over the completion of $k$, then
$$
 \begin{cases}
 [P]=0,& p\ne3,\ p\equiv\pm1\pmod9,\\
 [P]\ne0,& p=3\text{ or }p\not\equiv\pm1\pmod9.
 \end{cases}
$$
In the second case a norm-one scalar cannot work at a nonsplit place of $L/k$, since the quadratic involution fixes $[P]$ and negates $[T]$. This restriction applies even without a local triviality hypothesis on the scalar.

To verify (2), let $\Lambda$ denote the original signed lattice and use the projection
$$
              \lambda^3\operatorname{pr}_W:\Lambda\longrightarrow
                 \mathcal O e_1+\mathcal O e_2.
$$
On the gluing generators $(v+e_1)/3,(\ell+\lambda e_2)/9$ of h3-mixed-terminal §4, this has values $-\lambda e_1,e_2$. On the other generators it vanishes after reduction. The second coefficient modulo $\lambda$ is precisely the upper evaluation at $w_1$, up to a unit. Indeed the norm of $w_1$ is nine and the axes are orthogonal, so its pairing with the second gluing generator is a unit and with all others vanishes modulo $\lambda$. Thus the residual mark maps to a nonzero scalar multiple of $\psi e_2$, with $\psi=[P]$. The field $K$ contains $\zeta$, so the signs here are trivial. Projection by the indicated integral Tate map preserves Kummer classes by the argument of paper/properprecision.tex, §Changing the lattice, or by taking the globally defined isogeny projector with three-adic unit denominators cleared.

Pass to $K(\sqrt[3]T)$. Undoing the scalar has no effect on the first kernel. The two summands of the kernel under the eigencurve decomposition are the two eigenspaces of $j$, and $e_2$ has nonzero projection onto both because $j$ interchanges $e_1,e_2$ up to units. On the product of split Tate curves the two components of $\lambda$ are dual cyclic three-isogenies up to sign. One component has nontoric kernel, since the two invariant pole orders are in ratio three and the toric quotient triples the pole order. Its connecting image is zero, by the injectivity calculation using the period lattice above, valid also at three. Consequently $\psi$ must vanish after the cubic extension. This is exactly (2) by Kummer theory.

For the cube calculation, write $d=D/\lambda$, so $d$ approaches one of $\pm1$ with $v_p(d\mp1)=v_p(2)+3v_p(u)$. At $d=1$, $(1-\lambda d)/(1+\lambda d)=\zeta^2$, and at $d=-1$ it is $\zeta$. The quotient of the actual value by the limiting value is a principal unit, also at two since $v_2(1\pm\lambda)=1$. At three its difference from one has valuation at least $3v_3(u)+1/2$, sufficient for a cube by Hensel. The class of $\zeta$ in $\mathbf Q_p(\zeta)$ is trivial exactly when $p\ne3$ and $p\equiv\pm1\bmod9$, by the residue field order off three and the degree of the ninth cyclotomic field at three. The class persists through extensions of degree prime to three.

## Removing local restrictions at split pairs

The half-rank proposition allows arbitrary local norm-one twists at all places of $k$ split in $L$. Indeed at a completion $K$ containing $\zeta$, put $V=W_T$ and let $C'=jC$ in the untwisted first kernel, identified with $V[\lambda]$. Write $f,f'$ for the two line quotients on $V$. The map $j:W_{T^{-1}}\to V$ identifies the other member of the pair with the second quotient. The two local indices agree. To see this, let $\mu_V$ be the principal polarization. The discriminant pairing of $\mu_V\lambda$ on its kernel annihilates $C\times C'$, by the alternating pairing of $\mu H$ on $C\times C$, after trivializing the scalar. Thus $\mu_V\lambda=(f')^\vee i f$ with $i:V/C\simeq(V/C')^\vee$. As above this follows by integrality of the bilinear form on the two enlarged lattices, then equality of degrees. For a local field containing $\zeta$ the index of $\lambda$ equals the sum of the indices of $f'$ and $(f')^\vee$. Indeed the latter sum by local Tate duality and Euler characteristic for an order-three module is zero off three at finite places, $[K:\mathbf Q_3]$ at three, and $-2$ at a complex place. These are precisely the indices for $\lambda$ in dimension two. By composition the indices for $f,f'$ agree, as asserted. At places not containing $\zeta$ the normalized $W$ has good reduction by the calculation of C10 §11, so the earlier ramified scalar argument applies without any additional restriction.

In particular, choosing a nonsplit numerator place with $p\equiv\pm1\bmod9$, one can allow $T=P,P^{-1}$ modulo cubes at each other split pair of numerator places where (2) requires a nonzero class. This observation handles only (2), a necessary condition. It does not ensure the full local or global Kummer lifting. Among the four smallest examples only $-57/64$ has such a numerator prime, namely 19.

## Exact choices for the mark at numerator places

The necessary condition at the nonsplit ninth-cyclotomic primes can be complemented by existence of local lifts of the actual mark. In the following assertions take the completion of $k$ above each numerator prime, and impose the local solubility tests of C10 §9. For the explicit cubic and its line-mark identification, the following choices work.

* If $p=3$ or $p\not\equiv\pm1\bmod9$, both classes $[T]=\pm[P]$ make the mark Kummer, and they are the only two.
* If $p\equiv\pm1\bmod9$, the trivial normalized twist makes the mark Kummer.

Here is the proof. The initial normalization already descends from $\mathbf Q$ in cube classes. Indeed the Kummer exponent of $\alpha$ over the cyclotomic field is that of $q$ up to a sign, and the cubic component of $\xi_1$ is on the distinguished scalar axis stable over $\mathbf Q$. Its exponent is negated by the negative coset by semilinearity on the Eisenstein Hom lattice. Quadratic descent gives the assertion. Thus passing from the scalar of a tangent direction in paper/fano.tex, Lemma fano:first, to $T$ amounts to the same rational translation in the cube classes at each direction and commutes with conjugation.

For $p=3$ or inert $p\not\equiv-1\bmod9$, the completion $K=\mathbf Q_p(\zeta)$ is quadratic. At every $\mathbf Q_p$-point off the lines, the two tangent directions of fano:first must form a conjugate pair over exactly $K$. Indeed a direction over a trivial or different quadratic field would give a Kummer scalar in that field. In its compositum with $K$ this scalar is fixed by the involution which negates $[P]=[\zeta^{\pm1}]\ne0$, contrary to (2). The two directions over $K$ give Kummer scalars by the tangent-line construction, and they must be opposites by conjugation and (2). There exist points off the lines by smoothness and local density. In particular **no rational local scalar over $\mathbf Q_p$** can produce the required mark at these primes despite local solubility of the surface. The tangent assertion equivalently says that the determinant of the Hessian of the cubic is of square class $-3$ on every such point. Indeed in a basis consisting of the point, a transverse vector and two remaining tangent vectors, the Hessian pairs the point only with the transverse vector, so its determinant is minus a square times the determinant of the binary quadratic. The script `tangent.py` checks sample Hensel disks at two and three in all the displayed examples of result.md, using twelve lifts each to precision 50. These checks are supplementary.

For split $p\not\equiv1\bmod9$, the local test forces $v_p(u)=3l>0$. Write $c=u/p^{3l}$. In C10 §8 coordinates, put $U=p^l U_1$ and divide by $p^{3l}$; reduction gives $N(U_1)-\bar c W^3$, with norm from the unramified cubic residue extension. Take any smooth torus point with $W=1$, and lift it. In the residue splitting coordinates write its three nonzero entries as $z_i$. Tangent directions with last entry zero have coordinates $z_i h_i$, with $\sum h_i=\sum_{i<j}h_ih_j=0$. Thus their two lines are represented by $(1,\zeta,\zeta^2)$ and $(1,\zeta^2,\zeta)$ in the $h_i$. Frobenius cycles the three coordinates and fixes $\zeta$, so both projective directions are rational and distinct. For rational representative vectors let $h_0=s$ on each. Then $s^p/s$ on the two is $\zeta,\zeta^{-1}$ in some order. The two values of the residue cubic on these representatives are $\bar c s^3$, whose quotient is a noncube. Both tangent directions lift by Hensel since the binary roots are simple. Scalar ratios are preserved in cube classes by all coordinate changes and normalizations. Hence the two resulting local Kummer scalars are distinct, proving the assertion by (2).

Finally suppose $p\equiv\pm1\bmod9$, and use $T=1$. Both $q,P$ are cubes. Thus the pure part has good reduction, by its isogeny to an equianharmonic product. We check that the mark is unramified after the gluing. On the lattice $V=T_3W$ of the unimodular mixed model the inertia differences are multiples of the Tate monodromy operator $N$ with elementary divisors $9h,27h$ on its image in its saturation as a $\mathbf Z_3$-module, where $h=v_p(u)$. Indeed on each split Tate curve the action on division points of a unit parameter is unramified, while a uniformizer gives the full tame character. The two period valuations are $9h,27h$, and the degree-four isogeny preserves the three-adic lattices. The operator is $\mathcal O$-linear since the deck is defined over the completion. Its rank is one over $\mathcal O$, so its only nonzero elementary divisor over $\mathcal O$ has $\lambda$-valuation $5+2v_3(h)$, by the index just calculated. In particular inertia differences land in $\lambda^5 V$. The mixed projection of the glued lattice $\Lambda$ lies in $\lambda^{-3}V$ and $\lambda V\subset\Lambda$. Hence inertia is trivial on $\Lambda/\lambda\Lambda$. The line action is faithful there, so the mark is unramified.

Moreover the upper of the mark is zero since $\alpha=\psi=0$ locally. Thus its values lie in $U^\perp$ for the plane of pure axes $U$. This is the image of the pure residual kernel: the saturated pure lattice has rank three, and each of its generators pairs to zero modulo $\lambda$ with the three axes by the pure lattice formula. Consequently the unramified mark lifts from the unramified cohomology of the pure kernel, which is Kummer by good reduction. This completes the proof. In particular the admissibility at the numerator places is compatible with the half-rank test when the chosen nonsplit numerator prime is $\pm1\bmod9$ and every other numerator place splits in $L$.

## The poles of $q$ and the first Selmer conclusion

For the remaining primes away from three the normalized twist $T=1$ always works under the residual and local hypotheses. We use the following slightly more general observation. For $p\ne3$ and $v_p(u)\le0$, $X$ is a unit and $Y=(1+X)/\sqrt[3]q$ is integral over the local compositum with $\zeta,\sqrt[3]q$, by the same valuation calculation as in result.md (the calculation does not require $p$ inert). The two mixed equations there have discriminants $27X^{\pm3}$, hence good reduction. The pure factors have good reduction once $q,P$ are cubes, by the models $\mathscr E_b$. If $3\mid v_p(q)$, the two cube roots can be adjoined unramified since $q=(1+P)^2/P$, and the cyclotomic extension is also unramified. Thus the fivefold has good reduction and the mark is unramified and Kummer, by the good reduction criterion and faithfulness on the lines.

Otherwise $p$ is split and $q$ has a pole of order prime to three. Indeed a zero would have order divisible by three, and the residual hypothesis excludes the inert primes. Here $p\ge7$, $D\equiv\pm1$ locally and the completion of $k$ is $K=\mathbf Q_p$. We have $\psi=\pm\alpha\ne0$, since $P$ or its inverse is small. Also $4p=i^2+2187j^2$ by the local solubility criterion.

**The Frobenius estimate.** The normalized equianharmonic curve $E_*:y^2+y=x^3$ over $\mathbf F_p$ has Frobenius $a+b\lambda$ with $a\equiv1\bmod3$ and $b\equiv0\bmod27$ in $\mathbf Z_3$. Indeed Frobenius commutes with the automorphism given by $x\mapsto\zeta x$ (of order three). Its centralizer in the rational endomorphism algebra is the Eisenstein field, since the centralizer on the rational three-adic module has dimension two and endomorphisms inject after tensoring. Hence Frobenius is an Eisenstein integer of norm $p$, one of the associates of $(i+27j\lambda)/2$ or its conjugate. All three-torsion is rational, by the points $(0,0),(-1,\zeta)$. The congruence to one modulo three selects the associate with no nontrivial cube-root factor, proving the estimate.

The extension $K'=K(\sqrt[3]q)$ is totally ramified cubic and kills both characters. Over this field the two mixed elliptic curves reduce to $E_*$, since $Y,Y/X$ reduce to zero. The pure factors are copies of $E_*$ over this field. Thus on each of the five elliptic Tate modules any arithmetic Frobenius lift in $G_{K'}$ acts by the same rational scalar $a$ modulo 27. This holds on the mixed model by the degree-four isogeny. It holds on the pure lattice as well, since the action on the three independent axes is the same scalar Eisenstein character. Moving to the glued lattice loses at most four $\lambda$-powers by the two gluing generators, the mixed projection in $\lambda^{-3}V$ and the inclusion $\lambda V\subset\Lambda$. As $27$ supplies six powers, Frobenius therefore acts trivially on $\Lambda/\lambda^2\Lambda$. Inertia over $K'$ acts trivially by good reduction. The local second-kernel group thus factors through the cyclic quotient of order three.

**Matching the mark.** Apply the form $B_g$ of paper/cmaxes.tex, Lemma cmaxes:cyclic, for a generator of this quotient. The radical of the residual fixed space is the axis $w_2$ or $w_3$ with digit zero. Indeed the displacement on $(w_1+w_2+w_3)/\lambda$ spans that line by $\psi=\pm\alpha$, and the fixed-space assertion follows by the orthogonal unipotent calculation of cmaxesnine:local. This axis lifts stably, so $B_g$ annihilates the radical. The marked functional also annihilates it by its upper labels. On the binary nonsingular quotient, take the image of $w_1$, an isotropic vector, and a partner with nonzero residual pairing. The first row of $B_g$ there is the residual row of $w_1$ multiplied by the nonzero digit $-\alpha(g)$, by its stable lift. In particular the symmetric matrix has zero upper left entry and nonzero off-diagonal entry, hence is invertible. Thus already $T=1$ matches the functional. This proves local Kummer solubility of the mark, via first-kernel torsion as in that lemma.

**Global corollary.** Assume $v_3(u)>0$, all the stated residual and local hypotheses, and some prime $p\mid A$ with $p\equiv\pm1\bmod9$. Assume the order-108 line group, including the action of the two signs, and the arithmetic identification in these notes. One can arrange simultaneously
$$
               \eta\in\operatorname{Sel}_\lambda(J_{\nu T}/L),
        \qquad \operatorname{rank}W_T(L)\equiv2\pmod4
$$
with the same scalar twist on all factors. Here $\nu$ denotes the original common normalization, the Selmer notation means the sign and first kernel carrying the mark, and only the rank statement assumes the three-primary finiteness above. The field $L$ can be taken quadratic over $k$ and disjoint over $k$ from any prescribed finite extension. This applies, for example, to $-57/64$ with $p=19$, subject to the stated geometric identification.

To see this, take the nonsplit numerator place over $p$ and split $L$ at every other member of a finite set $S$ containing all places used above, all bad reduction and all line ramification. Require disjointness from the line field. Prescribe $T$ trivial at the nonsplit place, and inverse local choices on each split pair using the numerator calculations and the trivial choice at other bad places. The half-rank test applies by the split-pair refinement.

Write $T=x/\tau x$. Choose $x_0\in L^\times$ giving all required local classes by weak approximation. Write $\mathfrak a$ for the part of its principal ideal away from $S$. Take a ray modulus on the places over $S$ deep enough that elements congruent to one are local cubes. The ray class field modulo cubes is disjoint over $L$ from the field of the lines. Indeed the latter has group $H_3\rtimes C_2$ with the involution negating both generators of the abelianization of $H_3$, and hence no quotient of order three. By Chebotarev take a fresh prime $\mathfrak p$ of the class of $\mathfrak a$ modulo ray cubes which splits completely in the lines. Thus $\mathfrak p/\mathfrak a=(y)\mathfrak b^3$ with $y\equiv1$ at the modulus. Take $x=x_0 y$. Outside $S$ the only possible extra ramification of the scalar is at $\mathfrak p,\tau\mathfrak p$; there the mark vanishes by splitting. Everywhere else outside $S$ it remains unramified at good reduction. This proves the corollary.

This is a first Selmer and rank assertion only. In particular it gives neither a compatible second lift nor a rank lower bound on the pure axes. The next local issue in extending this statement is the denominator case at three.

## Denominators of valuation at least four at three

The same global corollary holds in the branch $n=-v_3(u)\ge4$ with $1-4u^3$ a three-adic square, still assuming a numerator prime $p\equiv\pm1\bmod9$ and all the other hypotheses. The only additional ingredient is the following local tangent calculation using the absolute normalization of C26/discriminant.md.

Set $e=1/u$, so $e=-a^2$ with $a\in9\mathbf Z_3$. This follows from the square hypothesis since $1-4u^3=-4u^3(1-1/(4u^3))$. Use C10 §9 coordinates and take
$$
 H_a(X,H,r,z)=\frac e3 G_u\left(eX,e^3(H/3+W/4),3r-2W,e^3 W\right),
                        \qquad W=z/(3a).
$$
The normalization class of $H_a$ is trivial. Indeed the formula in discriminant.md and the scaling by $e/3$ give
$$
 [\nu_{H_a}]=\left[\frac{(1-3u^3)(1+3u^2-4u^3)}
                              {3(1-4u^3)}\right]=0
$$
because the first factor divided by three is close to $-u^3$ up to a principal unit of depth at least two, and the last quotient is one up to that same depth.

Write $c_{ijkl}$ for the four-variable coefficients of $H_a$, and let $b=v_3(a)\ge2$. The coefficients are integral. The following terms suffice, with $O_m$ denoting valuation at least $m$:
$$
\begin{array}{ll}
 c_{0003}=O_{3b-2},&c_{0102}=2+O_{4b},\\
 c_{1002}=3/2+O_{2b-1},&c_{0012}=9/4+O_{4b},\\
 c_{2001}=O_{3b},&c_{0021}=O_{5b},\\
 c_{1101}=-4a+O_{3b-1},&c_{0201}=16a/3+O_{5b-1},\\
 c_{1011}=12a+O_{7b},&c_{0111}=-6a+O_{7b}.
\end{array}
$$
At $z=0$ the entire cubic is $2X^3-8X^2H\bmod9$. These follow by substitution; `deepcoeff.py` gives the complete expansions in $a$ by interpolation. The degree bound twenty and absence of negative powers follow from the weights in discriminant.md and the cancellations for the terms involving $W$ in the displayed substitution, or directly by expansion of compact.py.

Choose $(X,H,r,z)=(0,h,0,1)$, with $h=O_{3b-2}$ solving the equation by Hensel at the simple zero modulo three. A tangent vector $(s,ms+l,1,0)$ has
$$
                 m=-3/4+O_3,\qquad l=-9/8+O_4
$$
by the first derivatives. Its quadratic coefficient in the expansion at the point, divided by $3a$, is integral and reduces to
$$
                  2s^2+10s+9/2\pmod3.
$$
For detail, the terms with exactly one $z$ give after division by $a$ the polynomial
$$
    -4s(ms+l)+\tfrac{16}{3}(ms+l)^2+12s-6(ms+l)
               =6s^2+30s+27/2\pmod9.
$$
Contributions from $z=0$ have a factor $h$ and after division by $a$ still vanish modulo nine since $2b-2\ge2$. The simple root $s=1\bmod3$ lifts. On this tangent vector the cubic has value $8s^3\bmod9$ by the $z=0$ formula, hence is a nonzero cube over $\mathbf Q_3$. Thus the normalized twist $T=1$ has a line on its cyclic threefold and the required local mark is Kummer. This proves the extension of the corollary. The calculation uses $b\ge2$; it does not treat $n=2$.
