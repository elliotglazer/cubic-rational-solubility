# Negative valuations of the additive Hesse parameter

Use C24/n1.md §§1–4,6 and C16/additive.md. The following gives the wild first surface identity and the simultaneous subspace choices, including the case of just one toric slope. The existence of the required initial lifts and subsequent primary and terminal operations remain separate inputs.

## 1. The two elliptic quotients at three

Suppose $n_0=v_3(a)<0$ and put $c=3/a$, so $v_3(c)\ge2$. Then $D\sim2,\ L_3=\theta_3=0$, and the coordinate change scaling $z$ by the cube $c^3$ replaces the roots by
$$
                    r'_1=(1+c)^3,\qquad r'_2=-(1-c)^3.
$$
The common cube scaling is absorbed into $X$. On every finite extension $K/\mathbf Q_3$ the two first Kummer images of the resulting surface coincide with those for the roots $1,-1$, in the labeled coordinates. Indeed $v_3(r'_1-1),v_3(r'_2+1)>3/2$. For any finite extension and any $z$ off the branch locus, if it reduces to either root, translate it by the difference between that root and the corresponding new root. Its critical difference is unchanged, and the other two nonzero readings $z,z-r'_i$ change by unit ratios of depth $>3/2$, hence cubes. Away from both roots retain $z$, with the same conclusion. The inverse construction works equally well. Thus solubility in the $X$ coordinate and both Kummer readings are preserved on points over the same field. Closed-point norms give the same images on divisors. Branch points and infinity may be handled by continuity, or by moving representatives off the branch locus using the rational point at infinity and Riemann–Roch.

For the resulting curve $TX^3=z-1/z$ put $Y=z+1/z$. Then $Y^2=T^2X^6+4$. There are two degree-two maps to elliptic curves. With the scalar model $Y_0(Y_0+U)=X_0^3$ they are
$$
\begin{array}{c|ccc}
 &U& X_0 &Y_0\\\hline
 t&T&1/X^2&(Y/X^3-T)/2=1/(zX^3)\\
 e&4/T&X^2&(Y-2)/T=X^3(z-1)/(z+1).
\end{array}
$$
These are the quotients by $(X,Y)\mapsto(-X,-Y)$ and $(X,Y)\mapsto(-X,Y)$. The involutions differ by the hyperelliptic involution, acting by $-1$ on the Jacobian. The pushforwards therefore kill the other elliptic pullback and multiply their own by two. On functions the first reading is the inverse of the $t$ reading and the second is the $e$ reading, modulo cubes. Consequently, with signs in the individual coordinates harmless,
$$
                          K_F(T)=K(T)t\oplus K(4/T)e .               \tag{1}
$$
This applies also to both eigenspaces on adjoining the sign by functoriality.

For rational coefficients in the two references the table of C24/n1.md §6 thus holds. For the degree-27 field $K_\circ$ the three dimensions of each filler are unchanged from C24/c24dim.tex, since $4$ is a cube there. On the $T=\pi,\pi^2$ fillers the two additive surface axes are disjoint. Their intersection is zero, and their dimensions are 13 and 14, of sum 27 in the 28-dimensional additive space. Here and below only the trivial intersection is used. The first surface axis equals $D_1$, and the second satisfies $D_{F,e}\cap D_1=0$. In particular one cannot use a nonzero $s$ on these fillers. Indeed $s\in D_1$, and the $e$ coordinate of the projected lift forces $s\in D_{F,e}$ since $d=\theta=0$ there.

## 2. Fixed spaces, indices and repeated copies

Use the rational multiplicities of C24/n1.md §6 in its unit-noncube case, conditional on the availability of those reference lifts. Use the same two tame signs above one ramification of $\theta$, and the same six $L$-exclusion copies. At a toric prime reserve arbitrarily many split copies killing $d,\theta$, with additive surface diagonal $x(t+k e)$ for its slope $k=\pm1$. Use six copies with the unramified mark $s\ne0$ there, as in C16/additive.md §2. If both slopes are available, mark both. The two elliptics have the unramified line. Such a toric prime exists by applying the same difference-of-valuations argument to the two integers $A\pm 3^{1-n_0}B$ for $a=3^{n_0}A/B$ in lowest terms with $A,B$ prime to three.

The two elliptic fixed intersections and the three odd intersections remain as in C24/n1.md (2). Independence of $s,\theta$ uses the negative and positive tame copies. For the additive surface a negative tame copy at ramification of $\theta$ excludes $\theta e$. Each marked split toric slope with $\theta=0$ requires the two coefficients of $s$ to lie on that slope. Thus the fixed intersection $R_F=A^2\cap D_F$ is contained in
$$
                   \langle\theta t,\ s(t+k e)\rangle .              \tag{2}
$$
The second term is absent if both slopes were marked. In the one-slope case it is present if the other sites have the ordinary direct conditions of the reference and their $s$-marks on both additive surface axes. Indeed on negative tame ramified sites $s=0$, on positive ones $s=\theta$ lies on both axes, on wild sites it lies on the $t$ axis by (1) and the $e$ axis by the projection hypothesis, and at the remaining ordinary direct places the same membership holds. At a toric site of the single slope the combination is on the diagonal itself. At a site with $d=0,\ \theta\ne0$ carrying this diagonal, $\theta t$ is excluded independently of this combination. Write $r=\dim R_F\in\{0,1,2\}$.

Set
$$
        k_1-h=-1,\quad k_2-h=-4,\qquad k_F-2h=3-2r.                 \tag{3}
$$
Use the bounded difference $7-2r-c_0$ of C24/n1.md §6, together with arbitrarily many equal pairs of the $T=\pi,\pi^2$ fillers before the final padding by $T=1$. The latter padding makes the signature feasible. At three use two negative and three positive rational copies as in §6. At each original tame prime take two negative rational copies, the marked replacements in multiples of six and the three identical defaults of odd extension degree filling the remaining degree. These last defaults can be taken over an unramified extension. Include their actual bounded nonsplit contributions in $c_0$. Their dimensions do not depend on the growing counts once the residual degrees at tame primes are fixed modulo six. Such congruences, if needed, can be fixed by adding multiples of eighteen copies in the growing blocks. Keep growing repetitions away from any unintended exceptional toric contributions.

The reachability and torsion exclusions use the same arguments as C24/n1.md §6. The negative rational copy rejects $\tau-d$ on the $e$ projection. Many negative quadratic copies save one each on $M_z^\perp$. Keep at least one positive and negative copy of the chosen tame ramification of $d,\theta$, and arbitrarily many if needed for the elliptic separation.

## 3. Independent surface witnesses

The simultaneous target has
$$
 \begin{array}{c|cc}
 &+&-\\\hline
 E_1& A+\langle\gamma\rangle&\langle\tau,d\rangle\\
 E_2& \dim 5,\ A_2\cap A=\langle s-\theta\rangle&\langle\tau-d\rangle\\
 F& R_F+\langle\delta^1,\dots,\delta^r\rangle&
             \langle\tau t,dt,(\tau+d)e\rangle .
 \end{array}
$$
All $2r$ coordinates of the $\delta^i$ are independent modulo $A+\langle\gamma\rangle$. If desired they can be required to be independent even modulo $H\cap D_1$ together with $H\cap D_2$, by the strengthening at the end of this section.

Use the same reduction to $Z$ and $M$ as C24/n1.md §3. The dimensions are $w-1,w-4$ on the two odd inputs, and $2v+r$ on $M$, where $v=n-h-3,\ w=h-2$. Take a random graph missing a fixed $w$-plane containing $L_1$, at cost less than $1/162$ to miss $L_2$ as well. For any fixed ordered list of rows in $E^\vee$ of span dimension $j$, the probability that all vanish on $Z$ is at most $3^{-jv}$. This follows by restriction to that fixed $w$-plane, as in c24dim.tex.

Use $C=30$ as a fixed margin. The repetitions may be chosen so the following bounds hold.
1. In each of the four rank-one directions, the corresponding subspace of $M$ has dimension at most $v-C$. For the axes use the unmarked toric copies. For the diagonals each negative quadratic copy saves one and every pair of $T=\pi,\pi^2$ fillers saves at least 26. The two filler rows have zero net axis cost, since $D_{F,t}=D_1$ and the two $e$ dimensions are exchanged. All bounded losses can be absorbed as in §3 of n1.md.
2. For each nonscalar $G\in\operatorname{GL}_2(\mathbf F_3)$ the space of $x\in M$ with $Gx\in M$ has dimension at most $2v+r-C$. At a toric diagonal every nonscalar diagonal matrix moves the line and eliminates the entire two-dimensional input. At a $T=\pi$ filler, any nondiagonal matrix forces one of the two input coordinates to vanish because the two axes have zero intersection. This saves at least 13 dimensions. These constraints hold on the lifts themselves since $A$ is zero on the unmarked copies used. Restricting to the odd-annihilator subspace and dividing by the old input can restore at most $3+r$ dimensions.
3. For every nonzero row of coefficients on one or two pairs, requiring the corresponding linear combination of their coordinates to belong to $D_1$ loses at least $C$ dimensions on $M$ or $M^2$, respectively. One can even replace $D_1$ by $D_1+D_2$. Indeed take one pair with nonzero coefficient. At the unmarked toric copies its pure $t$ component ranges freely while $D_1=D_2$ is unramified. If there is an $e$ coefficient, use the $T=\pi$ copies where the $e$ plane is disjoint from $D_1=D_2$. Fixing all other pairs cannot increase the kernel dimension. Allow for at most $2(3+r)$ losses when passing to $M^2$.
The multiplicities just used can be taken in multiples of six. The axis requirement is met first by increasing the toric count, and the other two requirements and diagonal bound are then met by adding paired wild fillers. Signature padding does not affect these savings.

The expected number of projective lines of $M\cap(Z^\perp)^2$ is less than $3^r/2+2\cdot3^{-C}$, by bound 1. Its dimension is at least $r$. The probability of exceeding $r$ is at most
$$
         (3^r/2+2\cdot3^{-C})\big/\big((3^{r+1}-1)/2\big).
$$
Exclude all nonzero dependent pairs separately at cost $2\cdot3^{-C}$. When $r=2$, consider two independent pairs in the intersection. If their four rows span only two dimensions then the second pair is a nonscalar invertible transform of the first. By bound 2 the probability is at most $48\cdot3^{r-C}$. If the four rows span three dimensions then some nonzero coefficient pair on the second pair gives a linear combination equal to a combination from the first. There are fewer than 81 possible relations. For fixed first pair the kernel for the second has dimension at most $v-C$ by bound 1. Thus the probability is at most
$$
                  81\cdot3^{2v+r+v-C}3^{-3v}=81\cdot3^{r-C}.
$$
Finally for $r$ independent surface pairs with all $2r$ rows independent, bound 3 and the $2r$-row probability give cost at most $81\cdot3^{r^2-C}$ for any nonzero combination landing in $D_1+D_2$. For $r=0$ skip this condition. The sum of all bounds is less than one. The same copies can secure the elliptic separation of C24/n1.md §5. This proves the stronger independence modulo $(H\cap D_1)+(H\cap D_2)$ when the elliptic entries are interpreted at the simultaneous target.

## 4. Last movement

One hyperplane now suffices. Give its normal value one on $\gamma$. If the $\theta t$ test is needed give value one on the $t$ coordinate of its chosen surface witness and zero on its $e$ coordinate. For the mixed test give zero on the other $t$ coordinate and one on the other $e$ coordinate. Omit the absent witnesses, and give value zero on $A$. The independence in §3 allows these prescriptions. Use $\gamma\in D_1\subset M_z$ as the inserted vector exactly as in C24/n1.md §4. The unramified restrictions of the retained rows at the two new sites are zero. This supplies the first-space and residue part of the proposed two-entry calculation. The mixed-charge comparison and its transport are separate requirements.
