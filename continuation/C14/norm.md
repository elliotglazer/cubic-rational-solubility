# A norm criterion for the transferred fourth pairing

The original tangent comparison and the comparison after changing the active places must be distinguished. Under the original Brauer–Manin hypothesis the former vanishes by [C15/result.md](../C15/result.md) §1. At a split tame active place with vanishing third inertia digit, an initial scalar with $\tau=0$ can have an arbitrary fourth reading on the mark by [C29/toric-lifts.md](../C29/toric-lifts.md) §3. The replacement by nonzero unramified $\tau$ removes that freedom. This note derives a norm criterion for the resulting sum. It does not assert that the change is necessary for solubility.

## 1. The intrinsic surface class of the original test

Suppose the full line image is the rotation group
$A=\{(v_1,v_2,v_3):\sum v_i=0\}$, using the markings and sign of paper/definitepair.tex, with $R,\Lambda,\lambda_d,\zeta_d$ as there. Write $P=\operatorname{Pic}(\bar X)$, $v=\alpha(e_1-e_2)-\beta u$ and $\ell_0=(e_1-e_2)/\lambda_d$. Then
$$
  y(v)=(r_v-1)e_3/\lambda_d\in R
$$
is an integral lift of $x_\beta$ in aone:four. Indeed
$$
 y(v)\bmod 3\Lambda=\beta e_3-\beta^2 z
     =-\beta^2 z-\beta u-\beta g,\qquad g=u+e_1+e_2 .
$$
Also $(r_v-1)\ell_0$ gives precisely
$\alpha\beta z+\alpha u+\beta(e_1-e_2)-\alpha g$ modulo $3\Lambda$, so the stated representative of the mark uses this very origin. Every $y(v)$ is perpendicular to every translate of $\ell_0$.

The class of $y$ generates $H^1(A,P)\cong\mathbf F_3$. The action on $R_{\mathbf Q}$ has no invariants, giving $H^1(A,R)=(R_{\mathbf Q}/R)^A$. For each coordinate a rotation nontrivial there and zero on a different coordinate shows that an invariant coset must have all coordinates in $\lambda_d^{-1}\mathcal O_d$. Indeed a vector in $R$ with one zero coordinate is integral in the other two. The converse follows by subtraction. In the sequence $0\to R\to P\to\mathbf Z\to0$ the degree-one connecting class is $\ell_0\bmod R$, generating $\Lambda/R$. Hence
$$
                 H^1(A,P)=\lambda_d^{-1}\mathcal O_d^3/\Lambda,
$$
detected by the sum of numerators modulo $\lambda_d$. Restriction to the central rotation $I=\ker\alpha$ is nonzero. In fact $R_{\mathbf Q}^I=0$, so restriction on $H^1(R)$ includes the invariant cosets and the same subgroup $\Lambda/R$ is factored out. These cohomology statements hold for the corresponding Galois groups by inflation, since the lattice has no nonzero continuous homomorphism from the splitting kernel.

Under the integral direction-surface identification of [C19/line-brauer.md](../C19/line-brauer.md) §3, the tangent pairing in aone:four consequently gives, modulo constants and normalization by a unit, the pullback of this generator. To see the identification take $B=(\phi,\phi\eta-X)$ of basejoint:equation and an absolute solution $B_0$ over the ground field. The coordinate on $V^*$ attached to an integral root vector $y(v)$ evaluates on $(s,m)$ by the pairing with $s\ell_0+m$. The first contribution is zero by perpendicularity, and so is the extra $\phi\eta$ term including in the translated second slot. Thus $-[x_\beta\cup X]$ is the cup of $y\bmod3$ against $B$, up to the sign converting positive root norm to intersection. Subtracting the constant cochain $\Lambda_\beta+\langle y\cup B_0\rangle$ with the same sign leaves the cup against $B-B_0$. The constant difference is closed because both remaining classes are closed. Interchanging the two degree-one inputs changes only the overall sign in cohomology. This is precisely the test of C19. In particular the local class on $\ker\alpha$ does not disappear by the restriction calculation. This observation alone does not determine the set of local evaluations on actual tangent directions.

## 2. Bicyclic norms and the Bockstein correction

Let $K$ be a number field containing $\zeta$, a primitive cube root. Identify cube classes with additive characters via this root. Suppose $\alpha,\beta$ are independent and globally defined, and $\psi=[\Psi]$. Assume at each place the three local characters are proportional, including the cases of zero characters. Let $a=[\zeta]$, write $(\alpha,\beta,\psi)_v=(r_v,s_v,t_v)U_v$, and define
$$
 T=\sum_v\operatorname{inv}_v(K_{\beta\psi}\cup\alpha),\qquad
 dK_{\beta\psi}=\beta\cup\psi-\psi\cup\beta,\qquad
 C=\sum_v r_v s_v t_v\operatorname{inv}_v(U_v\cup a).
$$
The primitive restricts to a character everywhere and its global ambiguity cancels by reciprocity. The correction is independent of the choices of $U_v$, with zero terms where any input vanishes. Let $F/K$ be the cyclic cubic cut out by $\beta$, let $F_\alpha/K$ correspond to $\alpha$, and put $L=FF_\alpha$. Then
$$
 \boxed{\qquad T-C=0\quad\Longleftrightarrow\quad
                          \Psi\in N_{L/K}L^\times .\qquad}     \tag{1}
$$
More precisely, $T-C$ is a sum of weighted local norm symbols as given below. The condition is independent of the choice of representative of $[\Psi]$. The local hypotheses imply that $\Psi$ is a local norm at every place because the local extensions have degree at most three.

We use the Brauer–Hasse–Noether sequence as in paper/ellipticaxis.tex, including existence for a finitely supported family of local invariants of sum zero. For a cyclic cubic extension defined by $x$ the relative Brauer group is given by $z\mapsto [z]\cup x$ with kernel the norm group. This follows by inflation-restriction and Hilbert 90, since the periodic cyclic resolution gives $H^2(C_3,E^\times)=k^\times/N_{E/k}E^\times$ for $E/k$ cyclic. The cup is the cyclic algebra under the chosen sign convention, as is also seen by taking a cube root of $z$ and the integer lifts $0,1,2$ of $x$ in the inhomogeneous cocycle. We will use this both over $K$ and over $F$.

Since $\psi\cup\beta$ vanishes everywhere, take $\nu\in F^\times$ satisfying $N_{F/K}\nu=\Psi$. For $\sigma$ with $\beta(\sigma)=1$ put
$$
                R=\sigma\nu\,(\sigma^2\nu)^2,\qquad
                   \sigma R/R=\nu^3/\Psi .
$$
Choose $h^3=\Psi,\ z^3=R$, and for $i=0,1,2$ put $P_i=\prod_{j=0}^{i-1}\sigma^j\nu/h^i$, so the rule is periodic modulo three. Define
$$
            gz/z=\zeta^{D(g)}P_{\beta(g)} .
$$
Since $gP_i=\zeta^{-i\psi(g)}P_{i+\beta(g)}/P_{\beta(g)}$, this gives $dD=\psi\cup\beta$. Consequently $K_{\beta\psi}=D-(\beta\psi)$ is the required alternating primitive, with parentheses denoting the pointwise product.

At a place with $\beta_v\ne0$, write $\alpha_v=j\beta_v,\psi_v=l\beta_v$. For $[B]=\beta_v$, let $b^3=B,\sigma b=\zeta b$ in the completed cubic. Then $\nu=b^l c\,\sigma\theta/\theta$ for $c\in K_v^\times$ by Hilbert 90 and the norm equation. The weighted products for $b,c,\sigma\theta/\theta$ are respectively
$$
             \zeta^2 B,\qquad c^3,\qquad \theta^3/N\theta.
$$
On the local splitting kernel the primitive agrees with $[R]$. On the local base group it therefore agrees with $-l a-[N\theta]$ up to multiples of $\beta_v$. The norm term pairs trivially with $\alpha_v$. Hence the contribution to $T$ is exactly $lj\,\operatorname{inv}_v(\beta_v\cup a)$. Summing the nonsplit places gives $C$.

Now let $\beta_v=0$ and enumerate the embeddings of $F$ over $K_v$ by $w_i=w_0\circ\sigma^i$ for $i=0,1,2$. Put
$$
 R_i=\operatorname{inv}_v([w_i\nu]\cup\alpha_v).
$$
Their sum is zero by the norm equation, so $\sum iR_i$ does not depend on $w_0$. Here $K_{\beta\psi}$ is just the character of $w_0R$. Thus
$$
                      T-C=\sum_{\beta_v=0}\sum_{i=0}^2 iR_i.   \tag{2}
$$
All but finitely many $R_i$ vanish. In particular replacing $\Psi$ by $q^3\Psi$ and $\nu$ by $q\nu$, for $q\in K^\times$, leaves (2) unchanged.

By Hilbert 90, $\Psi$ is a global norm from $L$ exactly when $\nu\,\sigma z_0/z_0$ is a norm from $L/F$ for some $z_0\in F^\times$. At a nonsplit place of $F/K$ the character $\alpha$ restricts to zero, so there is no test there. At the split places, writing $c_i=\operatorname{inv}_v([w_i z_0]\cup\alpha_v)$, the required equations are
$$
                    R_i+c_{i+1}-c_i=0 .
$$
These have local solutions with $\sum c_i=\sum iR_i$, the latter identity following by weighted summation. At places with $\alpha_v=0$ take every $c_i=0$, and likewise when all $R_i$ vanish. By Brauer–Hasse–Noether over $F$ the remaining prescribed $c_i$ come from a single Brauer class if and only if (2) is zero. This class restricts to zero over $L$ because all its nonzero invariants are at places of degree three in $L/F$. The relative cyclic description supplies a single $z_0$ giving the prescribed family, and a second application to $\nu\,\sigma z_0/z_0$ proves (1).

## 3. Application and scope

For the hypotheses of [linking.md](linking.md) take $K=\mathbf Q(\zeta)$ with the signed ordered frame there. Formula (1) of linking.md and (1) above show in particular
$$
    \sum_v\operatorname{inv}_v(K_{\alpha\beta}\cup\psi)=0
           \quad\Longleftrightarrow\quad
                        \Psi\in N_{L/K}L^\times .
$$
When the correction $C$ is zero the transferred fourth vanishing is exactly this norm condition. This applies, for example, if every coupled place with $\beta$ ramified has $b(I)=0$, using C29/four.md §3, the tame unramified cases, and $\beta|_3=0$. With nonzero correction the target in (2) is $-C$. Thus replacing the full test by the bare norm principle in every case would lose a term. Neither the bicyclic norm principle nor its failure for the specific label value $\Psi$ has been established uniformly. The original signed calculations include the factor $1/2$ on returning from $K$ to $\mathbf Q$.

A useful next test is to relate $\Psi$ to norms of evaluations of tritangent-plane functions on the actual surface. Its nine-element line orbits have splitting field $L$ over $K$. The intrinsic Brauer calculation of §1 is only a statement modulo constants. It does not identify the constant of a particular unramified local substitution.


## 4. A short reciprocity identity for arbitrary local norm values

The weighted formula actually holds without any assumption on the local proportionality of $\psi$ to $\alpha,\beta$. Only local proportionality of $\alpha,\beta$ is needed. Let $dK_{\alpha\beta}=\alpha\cup\beta-\beta\cup\alpha$. It exists by local cyclicity and Brauer injection. For $X\in K^\times$ put
$$
  h_{\alpha,\beta}(X)=\sum_v\operatorname{inv}_v(K_{\alpha\beta,v}\cup [X]).
$$
The ambiguity again cancels by reciprocity. If $X=N_{F/K}z$ where $F=K_\beta$, then
$$
        h_{\alpha,\beta}(X)=
        \sum_{\beta_v=0}\sum_i i\,\operatorname{inv}_v([w_i z]\cup\alpha_v).
                                                               \tag{3}
$$
Indeed $K_{\alpha\beta}|_{G_F}$ is a global character. Apply reciprocity over $F$ to its cup with $z$. At a nonsplit place the local character comes from $K_v$ and the projection formula gives precisely the local term of $h$. At a split place use $w_i=w_0\circ\sigma^i$, with $\beta(\sigma)=1$. The corresponding restriction of the character, expressed in the $K_v$ coordinates based at $w_0$, is
$$
 K_{\alpha\beta}(\sigma^{-i}g\sigma^i)
       =K_{\alpha\beta}(g)-2i\alpha(g)=K_{\alpha\beta}(g)+i\alpha(g).
$$
This follows by expanding the differential twice and using $\beta(g)=0$. The first piece sums to the term of $h$, while the second sums to the negative of the right hand side of (3) by skew-symmetry. This proves (3).

If $X$ is a local full norm everywhere, a cyclic preimage always exists. In that case the local linear argument following (2) proves $h_{\alpha,\beta}(X)=0$ exactly for full norms. For arbitrary $X$ the function $h_{\alpha,\beta}(X)$ is alternating and bilinear in $\alpha,\beta$ within the given two-dimensional character space, as is clear directly from its definition. For a cyclic preimage where $X$ need not be a local full norm one can still use (3), provided the split-place coordinates are chosen coherently. In the latter statement $X=N_{F/K}z$ already implies $\alpha_v\cup [X]=0$ at nonsplit places. At split places there is a subtlety: changing the local embedding changes the restriction of the primitive by a character, so the value of $h$ there can depend on the choice. For this reason the intrinsic assertion for $h$, and in particular changes of basis used below, will be made for local full norms.
