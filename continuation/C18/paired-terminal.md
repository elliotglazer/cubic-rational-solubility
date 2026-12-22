# The mixed calculation conditional on a nine-dimensional field prime input

This is a conditional repair of the scalar inference in $\texttt{aone:mixed}$, not a proof of its stated hypotheses. It uses [two-points.md](two-points.md) and replaces the terminal product theorem on a cubic plane by the following stronger, **unproved** input. There is no change to the field $k$, the old graph, either auxiliary switch or the finiteness assumptions.

## Required prime input

Use the number field $k$, Kummer class $d$ of the final odd character $y$, cyclic cubic $J/k$ of $\alpha$, nonnormal cubic $L=k(\sqrt[3]d)$, $M=LJ$, and the linear space in [two-points.md](two-points.md)
$$
        U=\{z\in M:\operatorname{Tr}_{M/L}z=
                                   \operatorname{Tr}_{M/J}(b z)=0\},
                       \qquad b\notin L^\times J^\times .
$$
It is enough to assume the conclusion of $\texttt{normprimes:product}$ for $U\subset M$ with Frobenius prescriptions over $M$. Concretely, given a sufficiently large finite set $S$, local vectors $z_v\in U_v\cap M_v^\times$ there, and the fractional ideal $I$ determined by those vectors on $S$ and trivial elsewhere, require a vector $z\in U$ arbitrarily close at the specified finite places with
$$
                  (z)=I\mathfrak P\mathfrak Q
$$
for two further primes of absolute degree one, distinct on $k$. Allow prescribed Frobenius representatives $g_p,g_q$ up to conjugacy over $M$ in a fixed finite Galois field over $k$, subject to the product condition of $\texttt{normprimes:eq1}$ **over $M$**. Include compatible real signs by prescribing an archimedean neighborhood up to positive rescaling. The required instances have positive representatives over $M$ and the elementary abelian and commutator data below. There is no request for mutual residue symbols of $\mathfrak P,\mathfrak Q$. Only fields, cochains and local data fixed before invoking the prime input occur in these instances.

## Conditional application

Take the hypotheses of $\texttt{aone.tex:877–925}$ and the remaining arithmetic inputs of its proof, including its auxiliary switches, after replacing the terminal prime input by the one above. The two switches of $\texttt{aone.tex:928–1048}$ arrange the $\beta$ gauge and nonzero mixed charge $\mathcal N$. They have no norm restriction. In what follows $\tau,y,h$ and the prescribed local comparisons are the resulting ones.

The classes $\alpha,y$ satisfy $\alpha\cup y=0$ globally by local scalar duality and global Brauer injection. They are nonzero, respectively additive and odd. Hence the degree-nine construction applies. Choose the common sign for the prescribed difference $\alpha$. At each old place take the ordered division $Q$ of the local odd point and take $P$ on the other scalar grade with the specified letters $\alpha,Y,W$. Both are actual local points as required in $\texttt{aone:compare}$. The geometric second division is $Q+P$. The two divisions give the same ordered affine character $y$, and their difference is $P$. By the exact parameterization in [two-points.md](two-points.md), choose $u_v$ and the associated $z_v$ realizing this pair up to common scaling and arbitrarily small divisible translations. Use the kernel action there to order the first division of $P$ as well. Thus the resulting **single twist** has both prescribed second letters in the compatible frame. The last $W$ can differ by a multiple of $\tau$ on the sign group, harmless by the pure $t_g$ torsion at split places and killed by additive projection at nonsplit places. In particular the $Y$-gauges from $\texttt{aone.tex:408–436}$ do not need separate Frobenius readings. Any finite extra old support for the coordinates, the norm constant or the prime input may be added with the original good conditions, keeping the old scalar classes and cochains unramified there.

The scalar formula has $-N_{L/k}(w)/2=\kappa N_{M/k}(z)$ for a fixed constant $\kappa\in k^\times$ by the normalized norm calculation in [two-points.md](two-points.md). Include its support in the old set. Simultaneous rescaling of $w,w'$ changes the twist by a cube. The extraction of $u$ from $z$ is a fixed linear inverse on $U$, integral at good places up to the chosen old denominators.

### The terminal primes

Use the auxiliary site $o$ and $X_o,Y_o$ of $\texttt{frozen:split}$ after choosing all old data. At $o$, $\alpha=y=0$ locally and the lines split. Prescribe the desired scalar ratio $Y_o$ by using sufficiently divisible local points on this twist in the same ordered pair construction. Take $S$ to include $o$. The two output primes are to satisfy the usual requirements
$$
       H_0(p)=H_0(q)=0,\quad H_1(q)=0,\quad
       y(p)=h(p)=\rho(p)=0,\quad \tau(p)\ne0,\quad
       X_o(p)=-X_o(q)\ne0,\quad Y_o(q)\ne0 .
$$
Both representatives are positive and fix $M$. On the positive subgroup this fixes precisely $\alpha=y=0$ among the old elementary readings. Indeed the Galois closure of $M$ over $k$ has group $S_3\times C_3$, with positive subgroup $C_3\times C_3$ acting by $y,\alpha$. In particular $\beta$ and all additive duals modulo $\alpha$ are still available, as are the odd readings modulo $y$. Independence of $\tau$ from the other indicated odd characters is among the hypotheses.

The product condition over $M$ has the correct additive evaluations. To check them use any global approximation to the old vectors and $z_o$ with the given signs. The ideal away from $S$ is the ideal of its norm times the fixed constant there. Pairing the scalar ratio with an old additive class gives total valuation reading zero away from $S$ by reciprocity, since the old ratio is locally a cube and the old additive characters vanish at $o$. For $X_o$ first subtract $Y_o$ from the scalar ratio, using that $Y_o$ is trivial on the old set and unramified away from it and $o$. This proves the zero total additive reading also on $X_o$. These are the evaluations of the Artin class over $M$ by compatibility with norm. One may make its sign positive by including an unused good finite place with negative sign, multiplying the local parameter $u$ by a uniformizer there when necessary. This multiplies $z$ by the same uniformizer and its norm by a ninth power, so it changes only the required sign among these readings. Such a place can be chosen before $o$ with the old scalar data, using local approximation and the same scaling.

Choose the first representative in the positive subgroup fixing $M$ with the desired elementary readings. Choose the second with the remaining total Artin class in the abelianization over $M$. Its sign and additive readings are correct. On the elementary quotient of the positive subgroup, commutation with a negative element fixing $M$ multiplies odd readings by $-2$ and additive ones by zero. This supplies all remaining odd corrections modulo $y$ without changing the Artin class over $M$. The private ramification of $X_o,Y_o$ gives the extra independent readings as in $\texttt{frozen:split}$. Higher changes use commutators of positive elements fixing $M$, described next. All prescriptions are made before the prime input.

At $p,q$ the norm coordinate has one simple prime factor. The two base primes split completely in the normal closure of $M$. With the ordered embedding fixed by the prime of $M$, the relative norm down to $L$ has order one at the sheet $0$ and zero at both other sheets. The ordered vector $w$ therefore has exactly this pattern. The second scalar letter $Z$ is zero there by $\texttt{aone.tex:329–337}$. The new twist ratio has residue one at each prime in the common convention. Hence $\texttt{frozen:split}$ preserves all the required first spaces and middle tests, with the same continuations of the odd rows.

### Remaining gauges and the scalar kernel

The ordered point gives the genuine odd class $y$, and the difference point gives a genuine additive $\alpha$. In formulas, the two global divisions have the same rule $sQ=\chi(s)(Q+y(s)T)$, so their difference transforms by $\chi$, defining the desired point on the other grade. Its first class is $\alpha$ by construction. The local approximation already fixes $\alpha,Y,W$ and $y,Z$ at the old sites up to common frame transport. The torsion and $y$ generate $B_E$, so $K_B=\mathrm{Sha}_B[\lambda]=0$ on the scalar factor. Since $\lambda^2=-3$, this implies $K_A=\mathrm{Sha}_A[3]$. By the assumed finiteness and perfect alternating pairing its dimension is even. It is at most one since the two-dimensional $A_E$ already contains a nonzero genuine class. Hence $K_A=0$ and **both** $\alpha,\beta$ are genuine. This avoids the invalid inference identified in [C14](../C14/scalar-audit.md).

The remaining middle gauges use the cochains of $\texttt{aone.tex:363–406,438–492}$. Their primitives have
$$
                    dz_\mu=\mu\cup\beta+a\cup\alpha+b'\cup y.
$$
The choices of $a,b'$ there still work by the old hypotheses. Restriction to the group fixing $M$ leaves just $\mu\cup\beta$, since the chosen stabilizer has $y=0$ as a cocycle and $\alpha=0$. Thus on the terminal representatives the readings are conjugacy invariant over $M$, as $\mu,\beta$ vanish there. Positive commutators dual to $\beta$ and to a basis of the remaining $\mu$ modulo $\alpha,\beta$ vary the readings independently. They can kill all old odd data and the private elementary data. The $\alpha$ test is automatic by the torsion row, and the $\beta$ gauge was arranged before the terminal operation. The private alternating block of the $w_i$ is then prescribed by positive commutators dual to their middle entries modulo $\alpha,\beta$, preserving all the preceding tests. None of these operations needs a commutator with an element detecting $\alpha$ or $y$. In particular the absence of such elements over $M$ is harmless. At $o,p,q$ the scalar and plane matching is the one of $\texttt{aone.tex:448–457}$ and the mixed charge is unchanged since $\beta=h=0$ locally. The rest of $\texttt{aone.tex:1067–1084}$ now has its required genuine scalar $\beta$ for the last-letter subtraction.

Thus the stronger degree-nine prime statement, together with the other stated hypotheses, suffices to repair the terminal step of the mixed argument. This is an alternative conditional route alongside the single-radical construction of C14 and C15. Neither the degree-nine prime statement nor a reduction of it to the already available cubic product theorem has been proved here.
