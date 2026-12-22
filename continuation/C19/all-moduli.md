# Full unit congruences at every modulus, with a uniform set of excluded places

The result of [odd.md](odd.md) holds for **every integer $m>1$**, with the prescribed old points orthogonal to the $\gcd(m,6)$-primary part of the Brauer group of $X$. More precisely impose the two-primary sums if $2\mid m$, and the three-primary sums if $3\mid m$. These are also necessary, by projecting the global unit class to the corresponding prime moduli and applying [line-brauer.md](line-brauer.md), §2. The single integral valuation at each of the 27 new primes, the fixed $S_0$ independent of $m$, local realization at **every** place, and the option of splitting all new primes in a prescribed extension of degree coprime to $m$ are unchanged. The point produced is a rational point of the twenty-dimensional unit torus $T$. The image of the surface imposes additional equations.

The obstacle at even $m$ is the division by two in the quadratic test, combined with a possible two-primary obstruction to passing from finite cohomology to a global torus point. We solve both by taking the preliminary linear tests at a larger finite modulus $M$ with the same prime factors as $m$. The enlargement ratio can be bounded independently of $m$. The argument below supplies the even case. Use [odd.md](odd.md) directly in the odd case.

## 1. A quadratic operation over a number field

For this section let $T$ be **any** number-field torus, $N=X^*(T)$, $\Lambda=N^\vee$, $F_j=T[j]$. Suppose
$$
                     \Omega:F_m\times F_m\longrightarrow\mu_m
$$
is a Galois-equivariant alternating pairing. There is an $M$ divisible by $m$, chosen uniformly for these pairings, and a Galois-equivariant finite central extension
$$
           1\longrightarrow\mu_M\longrightarrow \mathcal E_\Omega
             \longrightarrow F_M\longrightarrow 1
$$
whose commutator is $\Omega$ after reduction $F_M\to F_m$, with the natural inclusion into $\mu_M$. We may take $M=m$ for odd $m$, using the bilinear cocycle $\frac12\Omega$. In general it suffices to treat $m=2^r$, since the cross pairings between distinct prime powers vanish and we can take the product of the separate extensions. Use the canonical quotient maps $F_m\to F_{p^r}$ to identify the prime-power factors.

**Construction at $m=2^r$.** Initially allow the central group $C=\mu_{2^\infty}$, and use
$$
               V=T_2T=\varprojlim F_{2^n}
$$
as the quotient. Choose a bilinear $B:V^2\to \mu_m$ through $F_m$ with $B(x,y)-B(y,x)=\Omega(x,y)$, for instance a triangular choice in geometric coordinates. Write the product on $C\times V$ as
$$
              (a,x)(b,y)=(a+b+B(x,y),\,x+y).
$$
A lift of $g\in G_k$ has the form
$$
               (a,x)\longmapsto(g a+c_g(x),gx)
$$
where
$$
            c_g(x+y)-c_g(x)-c_g(y)=B(gx,gy)-g B(x,y).
$$
The right-hand side is symmetric bilinear by equivariance of $\Omega$. In a fixed $\mathbb Z_2$-basis take the sum of its off-diagonal coefficients times $x_ix_j$, $i<j$, and diagonal coefficients times $\binom{x_i}{2}$. This factors through $F_{2m}$, takes values in $\mu_m$, and is continuous in $g$, with dependence only on the lattice and cyclotomic actions at this finite level.

The defect of composition, namely lift of $g$ times lift of $h$ times the inverse lift of $gh$, is a shear by a continuous homomorphism $V\to C$. It defines a two-cocycle with coefficients
$$
          \operatorname{Hom}_{\rm cont}(V,C)=N\otimes\mathbb Q_2/\mathbb Z_2,
$$
with the usual conjugation action. The defect already lies in $N/(2m)$, and is unramified outside the places above two and the ramification of a fixed Galois splitting field $B_0/k$ of $T$. Vanishing of its cohomology class permits changing the lifts by shears to make a Galois action.

At each real place let $c$ be conjugation. The square of its lift is shear by the homomorphism $\ell(x)=-c_c(x)+c_c(cx)$, since it acts by inverse on $C$. This vanishes on $V^c$, so $-\ell$ defines a character on $(c-1)V$. Extend it to a continuous character $u$ on $V$. One way is to pass to $V/2^bV$ for sufficiently large $b$, since the kernel on the closed subgroup is open there, and extend the resulting homomorphism to the finite ambient group by divisibility of $C$. Replacing $c_c$ by $c_c+u$ kills the square defect. Thus the obstruction vanishes on real places, using $C$ as coefficients in the extension.

## 2. Global vanishing of the obstruction

We include the finite-level estimates to justify the quantifiers. Write $A_n=N/2^n$, with transitions by multiplication by two, and $D_n=T[2^n]$, with inverse transitions by multiplication by two. Local and global finite duality below are those of [Milne, Arithmetic Duality Theorems, I.2 and I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf#page=65).

At a finite place $v$, choose $w\mid v$ in $B_0$, and let $2^{b_v}$ be the order of the two-primary roots of unity of $(B_0)_w$. For any $n$ the map $H^2(k_v,A_n)\to H^2(k_v,A_{n+b_v})$ is zero. Its dual is multiplication by $2^{b_v}$ on the higher invariants into the lower, which is zero by splitting the torus over $(B_0)_w$. At every finite place outside the fixed bad set above, the defect class is already zero as an unramified two-class. At real places where its limit is zero, one further step suffices. Indeed $H^2(\langle c\rangle,A_n)=A_n^c/(1+c)A_n$. If $2^h x$ is a norm modulo $2^{n+h}$, say $2^h x=(1+c)z\bmod 2^{n+h}$, then the rational plus projection $z^+=(1+c)z/2$ equals $2^{h-1}x\bmod 2^{n+h-1}N$ for a lift $x\in N$, when $h\ge 1$. Thus $z^+/2^{h-1}\in N^c$ is congruent to $x\bmod 2^nN$, and twice this fixed lift witnesses the norm at level $n+1$. This proves that after increasing the exponent by a fixed $b=\max(1,\max b_v)$ over the bad finite places, the defect belongs to $\mathrm{Sha}^2(k,A_{r+1+b})$.

There is a fixed $a$ with
$$
            \mathrm{Sha}^1(k,D_{n+a})\longrightarrow\mathrm{Sha}^1(k,D_n)
                   \quad\text{zero for all }n.
$$
Choose $z\in G_{B_0}$ acting cyclotomically by $\lambda\ne1$ in $\mathbb Z_2^\times$, and set $a=v_2(\lambda-1)$. This is possible because $B_0$ is a number field. For $d$ a cocycle representing a class in the source, every $g\in G_k$ satisfies $d(g)\in(g-1)D_{n+a}$. Indeed use Chebotarev in a finite quotient recording the action and the cocycle and restrict to a good Frobenius. In particular the cocycle descends to the image of the action, since it is zero on its kernel. In this image $z$ is central, acting by the scalar $\lambda$. Adjust by a coboundary to have $d(z)=0$. Commuting with each element gives $(\lambda-1)d(g)=0$. All these values disappear on projection to $D_n$. This proves the claim. By finite Poitou–Tate duality the dual transition on $\mathrm{Sha}^2(k,A_n)$ into $\mathrm{Sha}^2(k,A_{n+a})$ is zero.

Apply this to the defect. At $M=2^{r+1+b+a}$ it is a coboundary with coefficients $N/M$. Correct by the corresponding finite shears. The resulting action descends to $\mu_M\times F_M$, since the initial $c_g$ already factor through $F_{2m}$, the shears factor through $F_M$, and all values lie in $\mu_M$. The commutator is unchanged. This proves §1 with $M/m$ bounded in terms only of the splitting field. In particular $2m\mid M$ in the even case. The finite data can be found by enumerating finite quotients and checking the explicit cochain identities. This bound is on precision, independent of the varying primes in the construction.


## 3. Residues of the quadratic operation

Let $Q_\Omega$ denote the connecting operation to $H^2(-,\mu_M)$ of the central extension in §1, viewed in the Brauer group. For any two classes $b,b'\in H^1(-,F_M)$ we have
$$
 Q_\Omega(b+b')=Q_\Omega(b)+Q_\Omega(b')
                   +\Omega(\bar b\cup\bar b'),
$$
where bars denote projection to modulus $m$. Indeed take lifts of the two cocycles to the extension and multiply them in that order to lift the sum. In the product of defects the extra commutator is $\Omega(\bar b'_g,g\bar b_h)$. This cup equals the displayed cup by graded commutativity and alternation. In particular an unramified input has zero local value at good places of all the extension data, since its class is inflated from the residue field.

We give a direct formula for a pure uniformizer. Let $r\in\Lambda$ be defined over a field $K$ containing $k$. There is a scalar character $\eta_r\in H^1(K,\mathbb Z/M)$ such that, over every further field and with a common cup convention,
$$
            Q_\Omega(r\kappa_M(t))=\langle\kappa_M(t)\cup\eta_r\rangle.
$$
To see this choose a geometric homomorphism $\sigma:\mu_{M^2}\to\mathcal E_\Omega$ lifting $r$ after projection to $\mu_M$. A lift of the image of one generator has order dividing $M^2$, so this is possible. The differences ${}^g\sigma-\sigma$ have values in the center $\mu_M$, hence give a cocycle in $\operatorname{Hom}(\mu_{M^2},\mu_M)=\mathbb Z/M$ with trivial action. The indicated differences are taken inside the abelian preimage of the cyclic subgroup. Lifting $r\kappa_M(t)$ by $\sigma\kappa_{M^2}(t)$ gives the cup of this character with $\kappa_M(t)$. Reordering the cup includes the corresponding minus sign in $\eta_r$. This proves the formula without choosing a square root of an alternating symbol.

Now return to the cubic surface and the notation $B_L,Z_{L,s},\mathcal A_k$ of [odd.md](odd.md), §§3–4, at the desired modulus $m$. For $\Omega\in\mathcal A_k$ consider $Q_\Omega(\kappa_M(z))$ on the open surface, defined by the central extension applied to the finite étale torsor. At a line over its field of definition write $z=w^{r_L}u$, with $w$ a local parameter and $u$ the unit part. By polarization its residue is
$$
             \eta_{r_L}+\Omega(r_L,\kappa_m(u)|_L).
$$
Here the second term has coefficients $\mathbb Z/m$, included as order-dividing-$m$ characters among the $\mathbb Z/M$ characters. It is independent of the choice of parameter because $\Omega(r_L,r_L)=0$. It is an ordinary constant-field character by the monodromy criterion $\Omega(r_L,-)\in B_L$ of [odd.md](odd.md), §3. These computations also hold at a large tame prime with Frobenius fixing the line. For a local class of residue $r_L$ subtract $r_L\kappa_M(\pi)$ for a uniformizer $\pi$. The remaining input is unramified. The value of the operation consists of the fixed character $\eta_{r_L}$ at Frobenius and the indicated row of the unramified input **only modulo $m$**, with the common tame sign. Thus its discrepancy from the geometric value is exactly the discrepancy of that row at modulus $m$.

## 4. The global construction

Use the fixed $S_0$ and prescribed $S$ of [odd.md](odd.md). Enlarge temporarily to $S'$ to include all bad or ramified data of the finitely many operations, all places above $M$, and all local realization cutoffs at modulus $m$. Choose integral open-surface points at the added primes. On $U$ take the finite additive group generated by the tests
$$
 \langle\kappa_M(z)\cup y\rangle,\quad
       y\in H^1_{S'}(k,N/M),
 \qquad Q_\Omega(\kappa_M(z)),\quad \Omega\in\mathcal A_k(m).
$$
There is no need for the chosen central extensions to be additive in $\Omega$, since each test is used as a generator. They are all killed by $M$. Their line residues are ordinary stabilizer characters by §3. If all line residues of a combination vanish it extends to $X$ by purity. Its class modulo constants has order dividing $\gcd(M,6)$ and so is covered by the prescribed old condition, since $M$ and $m$ have the same prime factors. Away from $S'$ the test evaluates to zero on integral points by good reduction and unramifiedness.

The stabilizer argument of [odd.md](odd.md), §4, now gives 27 reference primes and a class $b^*\in H^1(k,F_M)$, with prescribed old $\kappa_M(z(P_v))$, one line residue at each reference, and no other ramification. The target quadratic sums vanish for the chosen references. Exchange these primes using the scalar characters $\theta_i$ of that note, §5, **at modulus $M$**. Preserve all the reference test readings on replacing primes. The preliminary linear conditions and the scalar choices use modulus $M$ throughout.

The only desired defects at the new primes are the unramified readings on $Z_{L_i,s_i}$ **at modulus $m$**. The pair freedoms and reciprocal reverse readings are exactly those of §6 of that note at modulus $m$. Indeed apply the calculation to the projections of the scalar characters. Their tame residues are still one at separate primes in the splitting field. In the forward choice, the fixed scalar data at $M$ are unramified at every previously chosen fresh prime, so the inertia proof of independence remains unchanged. Use a single splitting field containing $\mu_M$, with the eigenrow and edge formulas interpreted via $\chi_m$. The pool argument and the annihilator in §7 apply to precisely these defects. For any annihilating form apply global reciprocity to $Q_\Omega(b)$ for the actual exchanged class at modulus $M$. By §3 its difference from the reference target sum is exactly the pairing of the defects against this annihilator. The pure uniformizer terms are the same by the Frobenius choice. Thus the annihilator kills the defect, and a transversal with every projected defect zero exists. We have obtained one
$$
                 b_M\in H^1(k,F_M)
$$
whose projection $b_m$ is realized by actual surface points in all the required local conditions.

## 5. Passage to a rational torus point

The higher class $b_M$ itself is locally a **torus** Kummer class at every place. At old places this was prescribed. At good places remove the pure cocharacter times the uniformizer if necessary, leaving an unramified class. Every unramified class at such places comes from an integral torus point. This follows by Kummer over the finite residue field and smooth lifting. The vanishing of finite-field $H^1$ of the torus follows directly because Frobenius minus identity on the geometric torus is an isogeny, with eigenvalues on the lattice given by the residue cardinality times roots of unity minus one.

Thus the image of $b_M$ belongs to $\mathrm{Sha}^1(k,T)$. This group is killed by two by [odd.md](odd.md), §2, since $\mathrm{Sha}^1(k,A)$ is killed by six and has trivial three-part. On projection $F_M\to F_m$ the image in $H^1(k,T)$ is multiplied by $M/m$, even in our even-modulus construction. Consequently $b_m$ is the Kummer class of a single $t'\in T(k)$. The exact valuation adjustment of [odd.md](odd.md), §2, gives the required $t$, without losing any local congruences. This completes the proof.

In particular every finite list of simultaneous moduli may be handled by the least common multiple. The rational torus point and its 27 supporting primes can depend on that list. The statement does not identify any one rational point of $U$ matching these data for all precisions.
