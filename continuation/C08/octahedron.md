# C08 • Three simultaneous pair weights on a single linear relation

This analytic observation addresses the correlations left in the secondary pairing under discussion with C07. It uses the uniform Hecke weight bound in C07/spin.md §2, the linear-forms estimates of reverseprimes, and the ordinary fixed-field prime theorem in the same sense as that note. These are inputs. It works for a single family of three scalar linear forms. It does not currently handle a second correlated family or an exceptional prime input.

## The calculation

Write $n=[k:\mathbb Q]$, $L=\log N$ and $H=L^A$, with $A$ arbitrarily large and fixed. Put $T=(\log H)^B$ with $B$ sufficiently large depending on the fixed field. The three outputs after rescaling by nonzero fixed constants are
$$
                 x_1+x_2+x_3=0.
$$
In the conic case take $(x_1,x_2,x_3)=(bX,-aY,-D)$ for $D=bX-aY$. Require $x_i=\delta_i p_i$ where $\delta_i$ is a selected generator of one small prime from the $i$-th pool. Assume the pools disjoint, one generator per ideal, coprime to all fixed exceptional primes, of all archimedean sizes comparable to $H^2$, and cardinalities $\gg H^{2n}/\log H$. Congruences and classes are as in C07/spin.md. In particular choosing all $\delta_i$ congruent to one at the fixed finite places keeps the appropriate old conditions.

Write $p_i$ in fixed fractional ideals, all contained in $I$ for a common fixed fractional ideal $I$. They may generate prime ideals times prescribed fixed factors. On each such prime sum over the degree-one lifts to a fixed extension $W/k$, using the measure $\log N\mathfrak p$ per lift. Permit restrictions on the lift in bounded weights. We consider a correlation with the following factors.

* Arbitrary factors of the small tuple $\delta=(\delta_1,\delta_2,\delta_3)$ alone.
* Arbitrary pair factors in $(p_i,\mathfrak P_i),(p_j,\mathfrak P_j)$, independent of all small primes. Here $\mathfrak P_i$ denotes the selected lift.
* Arbitrary factors of $\delta_i,(p_j,\mathfrak P_j)$ for $i\ne j$.
* Products of factors of $\delta_i,(p_i,\mathfrak P_i)$ of the form $\psi_{i,\delta_i}(\mathfrak P_i)$. At least one index has the ramification test of C07/spin.md §1. The characters have polylogarithmic conductor in a fixed field. At each small prime of the distinguished pool the corresponding character has nontrivial restriction to norm-one square units, and the characters of other generators of that pool are unramified there.
* Arbitrary further bounded factors of fixed scalar linear forms in the $x_i$ not proportional, modulo their linear relation, to any $x_i$. These factors may depend on the small tuple. This allows the fourth linear output, box cutoffs in two independent coordinates, and ordinary congruences.

All bounds here may be $O(L^{C_0})$ with $C_0$ independent of $A$. Assume the output box has archimedean size at most $N L^{C_0}$ and determines the support by two independent bounds. One may also allow linear forms with polylogarithmic coefficients and inverses in the last item, with exponents independent of $A$.

On a selected set of good small tuples of density $1-o(1)$ described below, normalize the sum by $N^{2n}$ and the small-prime weights as in C07/spin.md. More explicitly the sum over $\delta,x$ with $\delta_i\mid x_i$ (in the fractional ideal conventions above) has denominator
$$
            N^{2n}\prod_i\sum_{\delta_i}(N\delta_i)^{-1},
$$
where $N\delta_i$ denotes the absolute ideal norm, and the three pool sums include all tuples before the good-tuple restriction. Under the given analytic inputs this average is $O_R(L^{-R})$ for any fixed prescribed $R$, choosing $A$ sufficiently large. We need no saving of this size for the bad small tuples. They are removed in the definition of the weight, with an $o(1)$ relative loss in its zero-frequency density.

## Small matrices

Let $\Lambda=\ker(\delta:\mathcal O_k^3\longrightarrow\mathcal O_k)$. The map is onto by coprimality of the primes. The covolume of $\Lambda$ in its $2n$-dimensional real span is comparable to $H^{2n}$. Indeed the normal determinant is the product over archimedean embeddings, with complex multiplicities, of the Euclidean lengths of the row vectors of coefficients, and the image lattice is fixed.

Except for $O(H^{6n}T^{-2n})$ triples in the full box, $\Lambda$ has shortest vector at least $H/T$ in the maximum archimedean norm, up to a fixed factor. To see this, normalize a short nonzero $w\in\mathcal O_k^3$ projectively to have content ideal in a fixed set of representatives and maximum size comparable across all embeddings by units. Its multiplicative projective height is at most a fixed multiple of $(H/T)^n$. For normalized size in a dyadic range $Q$ there are $O(Q^{3n})$ possible vectors. The lattice of integral $\delta$ orthogonal to one such vector has covolume comparable to $Q^n$ and covering radius $O(Q)$. The latter follows by taking the independent vectors $w_i e_j-w_j e_i$ for one $i$ with $w_i\ne0$, multiplying by a fixed integral basis. Thus at most $O(H^{4n}/Q^n)$ triples in the box occur per vector. Summing the dyadic ranges proves the bound, which gives the claimed density for sufficiently large $B$.

For each remaining tuple there is an integral matrix $W_0$ with three rows $v_1,v_2,v_3\in\mathcal O_k^2$ of size $O(H T^{C})$, whose columns form a basis of $\Lambda$ and whose signed two-row minors satisfy
$$
              \det(v_2,v_3)=\delta_1,\quad
              \det(v_3,v_1)=\delta_2,\quad
              \det(v_1,v_2)=\delta_3.
$$
Here and below $C$ can increase by a fixed amount from line to line. The successive-minima bound first gives two $k$-independent columns $x,y$ in $\Lambda$ of size $O(H T^{2n-1})$. Their minors are $\lambda\delta_i$ with $\lambda\in\mathcal O_k$ by coprimality, and $\lambda,1/\lambda$ have archimedean sizes $O(T^C)$ by the product formula. In these column coordinates let $M$ represent $\Lambda$. Then $\mathcal O_k^2\subset M\subset h^{-1}\mathcal O_k^2$ for an integer $h=O(T^C)$ by the index bound from covolumes. Write $J=\operatorname{pr}_1M$, $I_2=\{u:(0,u)\in M\}$. Their product is the determinant ideal of $M$, hence $J I_2=\lambda^{-1}\mathcal O_k$. For this last equality localize at any finite place. Some $\delta_i$ is a unit there and deletion of row $i$ identifies $\Lambda$ with the free lattice of rank two.

Choose $a$ with $J=\mathcal O_k+\mathcal O_k a$ and archimedean size $O(1)$, using the Chinese remainder theorem for $J/\mathcal O_k$ and a bounded fundamental domain. Choose two columns in $M$ with first entries $1,a$ and bounded second entries by subtraction of integral elements. If their determinant is $d$, change the second entries by $u,v\in I_2$ with $v-au=1/\lambda-d$. Such a choice exists by $J I_2=I_2+aI_2$, and one may take $u$ bounded by $O(h)$ by subtracting multiples of $h\mathcal O_k$, since $ha$ is integral. Then $v$ is bounded by $O(T^C)$ too. The new determinant gives a basis by the same localization. Returning to the original coordinates proves the matrix claim.

Use all such bases in a fixed sufficiently large box, weighting by inverse multiplicity, a function of the small matrix only. Each tuple has at most $O(T^C)$ such bases by the shortest-vector bound. For each basis all allowed $p$ occur uniquely as
$$
                  p_i=v_i z,\qquad z\in I^2 .
$$
Indeed tensor the split kernel sequence with $I$. The size of $z$ is at most $N H^{-3}T^C L^{C_0}$ by the two-row inverse bound. Conversely for any three small rows, their three signed minors give the candidate small tuple. Accept exactly those with the stipulated conditions and basis multiplicity. The total size of the unrestricted four boxes for the three rows and $z$ is $O(N^{2n}T^C L^{C})$, with the last exponent independent of $A$. Also $(\sum_{\delta_i}(N\delta_i)^{-1})^{-1}\ll\log H$ for each pool. Hence passing to normalized box averages costs only powers of $\log H$ and $L$ with exponents independent of $A$.

## The eight-vertex comparison

Fix $z$ temporarily. The $i$-th independent variable consists of $v_i$ and the lift over $p_i=v_i z$. Use the uniform box probability on rows times the above lift measure, of mass $O(L^C)$. Each uncontrolled pair factor involves at most two variables. This includes the third kind of factor above, since $\delta_i$ is a function of the two rows other than $i$. Apply the elementary box Cauchy--Schwarz inequality in the three variables, then average over $z$ using Hölder. The eighth power of the correlation is bounded, up to a factor $L^C$, by the average over $z$ and two copies of each variable of the conjugated product at the eight vertices of the remaining factors. In detail, in each variable pull out all factors independent of it, bound those trivially, square and duplicate that variable. Factors not yet removed keep their missing variables after duplication. The lift measures depend only on $z$ and their own variable and cause at most the stated mass losses. The small tuple and basis weights are retained at all vertices.

Now fix the six rows and sum on the lifts. For a given distinguished index $i$ and copy $e=0,1$ its four appearances have **one shared lift**. Thus their product is the character
$$
       \prod_{f,g\in\{0,1\}}
              \psi_{i,\delta_i^{fg}}^{(-1)^{e+f+g}},
       \qquad \delta_i^{fg}=\det(v_j^f,v_k^g)
$$
at the single argument $v_i^e z$, with $i,j,k$ in cyclic order. For pairwise distinct ideals of the four determinants, it is nontrivial on norm-one square units over one of the small primes, exactly as in C07/spin.md §2. Its conductor is still polylogarithmic. All other lift sums are bounded by $O(L^C)$. The remaining ordinary scalar weights have arguments linear in $z$, with fixed coefficients once the small rows are fixed.

Aside from a proportion $O(H^{-1} T^C)$ of the six-row box, the four determinants are distinct and the distinguished form $v_i^e z$ is independent of every other scalar argument in the final product. For the first assertion, one generator per ideal turns a coincidence into a polynomial equality. The determinant differences are nonzero polynomials, since the copies of the rows are independent variables. For the second, independence of different rows is generic, and each additional scalar form at its vertex has nonzero coefficients on at least two independent directions. If the distinguished row occurs at that vertex, nonproportionality follows directly by the three-minor relation and the assumption on that scalar form. If it does not occur, the row is an independent variable. Apply the elementary polynomial zero bound in fixed integral bases in all cases. We count only vertices with nonzero small weights. All six-row exceptions cost $O(H^{-1} T^C L^C)$ by the trivial bounds.

On every remaining tuple the uniform relative-weight estimate and generalized von Neumann step of C07/spin.md §2 give arbitrary logarithmic saving in the $z$ average. Indeed all maps and scales have coefficients and inverse-size losses at most powers of $L$, now allowed to depend on $A$. Parallel nondistinguished maps can be combined, or one may use only their individual independence from the distinguished argument in the Cauchy--Schwarz proof. Taking the eighth root proves the assertion.

## Scope

This removes three simultaneous uncontrolled pair interactions between the three large outputs of **one linear relation**, provided their decomposition has the stated form. It does not remove an arbitrary function of the full two-dimensional input. In particular $F=X+jY$ can require its own prime or Frobenius condition. The ordinary multiplier covariance calculation of reverseprimes would produce two families of three forms, not the single family used here. This is still an obstacle. A separate calculation is also needed to verify exactly which pair interactions arise from the third branch pairing.
