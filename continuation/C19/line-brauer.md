# Which Brauer classes occur in the linear tests?

**Result.** For a smooth locally soluble cubic surface $X/k$ over a number field, the linear classes in `basejoint:quad` on the direction surface $Q$ with integral root-lattice input already include the pullback of every class of $(\operatorname{Br}X/\operatorname{Br}_0X)[3]$. The identity holds on a **single sheet**, modulo a constant class. Their transfers give exactly the three-primary quotient on $X$. There is also a single modulus-six version on the unit torus giving the whole Brauer quotient, including its two-primary part.

This identifies the reach of the tests. It does not prove that their vanishing suffices for a rational point.

## 1. Lattices and conventions

Use $A=\operatorname{Pic}(\bar X)$, $H=-K_X$, $R=H^\perp$, $P=\mathbb Z^{\mathcal L}$ on the 27 geometric lines, and
$$
 s:P\longrightarrow A,\quad [L]\longmapsto L,\qquad
 N=\ker s,\qquad
 i:R\longrightarrow P,\quad x\longmapsto\sum_L(x\cdot L)[L].
$$
The five tritangent pairs through $L$ sum to $5(H-L)$. Including the self-intersection $-1$ gives $\sum_M(L\cdot M)M=5H-6L$. Thus
$$
                   s\,i=-6\ \text{on } R .
$$
The map $H^1(k,R)\to H^1(k,A)$ is surjective since $A/R=\mathbb Z$ by degree and $H^1(k,\mathbb Z)=0$. Moreover $H^1(k,P)=0$ by Shapiro, so the identity implies $6H^1(k,A)=0$.

Use the divisor convention identifying a Brauer class represented by a rational-function two-cocycle $c$ with $\operatorname{div} c=dE$ with the Picard class of the divisor one-cochain $E$. This determines signs. For a smooth proper geometrically integral variety the map on algebraic Brauer classes modulo constants is injective. One can see this directly: if $E$ is a coboundary modulo principal divisors, adjust $E$ by the coboundary of a divisor and a principal one-cochain to make it zero, which makes the representing two-cocycle constant up to a coboundary. The choice of $E$ has no effect since $H^1$ of the divisor permutation module vanishes. The divisor description and Hochschild–Serre sequence are in [Colliot-Thélène–Skorobogatov, The Brauer–Grothendieck group, Props. 4.3.2 and 4.3.4 and Remark 4.3.5](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf#page=110). On $\bar X$ the Brauer group vanishes by rationality. The construction below also directly realizes every class of $H^1(k,A)$.

In all cochain calculations we write multiplicative coefficient groups additively. For $m=2,3,6$, put $T=T_N=\operatorname{Hom}(N,\mathbf G_m)$, $T_R=\operatorname{Hom}(R,\mathbf G_m)$. Define
$$
       p_m:T[m]\to T_R[m]
$$
by the dual $R/m\to N/m,\ x\mapsto i(x)\bmod mP$. This makes sense since $s i=-6$, $s$ is surjective and $A$ is torsion-free. The dual is injective because the lines generate the unimodular Picard lattice and $R$ is primitive. At $m=3$ the target is $D$ under the identification $R/3=V^\vee$ by intersections. This is exactly the map $p$ of [absolute.md](absolute.md).

## 2. One torus class gives every Brauer element

Set $U_X=X\setminus\bigcup\mathcal L$. By [absolute.md](absolute.md), §2, local solubility gives a rational origin of the unit torus torsor. Hence we have an equivariant homomorphism $u:N\to\bar k[U_X]^\times$ taking each relation to a function with that divisor, and an evaluation map $z:U_X\to T$. Put $\tau_m=(p_m)_*\kappa_m(z)$. It is a class on $U_X$ with coefficients $T_R[m]$.

Let $y\in Z^1(k,R)$ and write $x\in H^1(k,A)$ for its image. Then
$$
       \Theta_m(y)=\langle\tau_m\cup(y\bmod m)\rangle
$$
extends to $\operatorname{Br}X$ and has class
$$
                  \boxed{\qquad [\Theta_m(y)]=-(6/m)x .\qquad}
$$
In particular the modulus-six family realizes the entire quotient. The modulus-three version has class $-2x$, equal to $x$ on the three-primary part and zero on the two-primary part. The modulus-two version has class $-3x$, equal to $x$ on the two-primary part and zero on the three-primary part.

**Proof.** Choose a $\mathbb Z$-linear lifting $a:R\to P$ of the inclusion into $A$, without requiring Galois equivariance. Then $n=i+6a:R\to N$ represents the dual of $p_m$. The cochain $E=a\cup y$ is a divisor one-cochain, supported on the lines, with class $x$ and differential in $N$. The integral lift of the coefficient paired with $\kappa_m(z)$ is $n\cup y$, with
$$
                   d(n\cup y)=6\,dE .
$$
Here $a$ and $n$ are zero-cochains of homomorphisms. Choose a geometric $m$-division $s_0$ of $z$. The differential of $s_0\cup(n\cup y)$ gives
$$
    [\Theta_m(y)]=-\left[(6/m)\,u(dE)\right]
                    \quad\text{in }\operatorname{Br} k(X).
$$
The displayed two-cocycle has divisor $-(6/m)\,dE$. It is unramified, either by the divisor formula or by the line calculation below, and the Picard convention gives the result. For the line calculation, $i y$ is a $P$-cocycle and hence $i y=d w$ with $w\in P$. Its $L$-coordinate on the stabilizer of $L$ is zero. This is exactly the residue of the cup, since the residue of $\kappa_m(z)$ evaluates each character by its order at the line. All other residues vanish on $U_X$. Purity applies.

At a skew difference $x_0=A_1-A_2$ use $a(x_0)=[A_1]-[A_2]$. Since $d_A$ cuts out the five tritangent planes through $A$, its divisor on $X$ has coefficient five on $A$ and one on each meeting line. Consequently
$$
       \operatorname{div}(d_{A_1}/d_{A_2})=
                      i(x_0)+6([A_1]-[A_2]).
$$
Thus $\tau_6$ in geometric root coordinates uses the ratios of the two pencil quintics from [bracket-lift.md](bracket-lift.md), §1, up to the constants of the chosen normalization. The differences of evaluations use no such constants.

## 3. The affine test on the individual direction surface

Let $q:Q\to X$ be the direction surface, let $B_0$ be any absolute solution of the first equation as supplied by [absolute.md](absolute.md), and set $U=B_{\rm geom}-B_0$ on $k(Q)$. Write $Y\mapsto\Lambda$ for a triple direction, $D_L\subset Q$ for directions equal to the branch line $L$, and $p_A=[A,\Lambda]$ for the Plücker section in [bracket-lift.md](bracket-lift.md). There is an equality of divisors
$$
 \boxed{\qquad \operatorname{div} p_A=3q^* A+
                         \sum_M(A\cdot M)D_M .\qquad}
$$
For the $D_M$ this follows from the exact orders $0,1,2$ of §3 of that note and the order one of $q^*A$ along $D_A$. Off the $D_M$ the proof there gives the exact order $3\operatorname{ord} q^*A$. Indeed one can choose a tritangent plane containing $A$ with the other two lines avoiding the generic point in question, even above an Eckardt point. The other two brackets and the cubic direction coefficient are units there. This proves the equality also on exceptional curves.

For each integral root-lattice cocycle $y$ as above, form the linear test
$$
                     \alpha_y=\langle U\cup(y\bmod3)\rangle .
$$
It is unramified since $i y=d w$ integrally. Its exact class modulo constants is
$$
          \boxed{\qquad [\alpha_y]=-q^* x
                    \quad\text{in }\operatorname{Br}_1 Q/\operatorname{Br}_0Q .
                   \qquad}
$$
Here $x$ is viewed in the Brauer group of $X$ by the same convention. The formula is compatible with $y$ having arbitrary three-primary image. For a two-primary image it entails $q^*x=0$. In fact every two-primary Brauer class of $X$ vanishes modulo constants after this pullback. Thus the individual linear tests give exactly the pullback of the three-primary quotient.

**Proof.** Use the same lifting $a:R\to P$ as above. For each $b\in R$, write $a(b)=\sum_A n_A[A]$. Then $\sum n_A=0$ by degree. The products $f_b=\prod_A p_A^{n_A}$ are rational functions on $\bar Q$, multiplicative in $b$. The divisor identity says
$$
                \operatorname{div} f_b
                 =3q^*a(b)+\sum_M (b\cdot M)D_M.
$$
Here $q^*a(b)$ regards each basis vector as its actual divisor on the surface. Over geometric Galois the class $U$ in the $b$-coordinate is the Kummer character of $f_b$. The residues agree by the displayed identity, and there is no unramified geometric cubic character by [bracket-lift.md](bracket-lift.md), §2.

Choose a multiplicative system $s_b$ of cube roots of $f_b$ by choosing roots on a basis of $R$. Regard it as a zero-cochain $s_1$ with values in $T_R(\overline{k(Q)})$. Then $j=d s_1-U$ restricts to zero on geometric Galois and is a one-cocycle, hence inflates from $k$ with values in $T_R(\bar k(Q))$. We have $3j=d f$ in additive notation. The term $\sum_M(b\cdot M)D_M$ in the divisor formula is equivariant in $b$, so
$$
            \operatorname{div}j=d(q^* a)
$$
as divisor-valued homomorphisms, using that divisors are torsion-free. In $\operatorname{Br} k(Q)$ the class of $U\cup y$ equals that of $-j\cup y$ after subtracting $d(s_1\cup y)$. Its representing two-cocycle therefore has divisor $-d(q^*a\cup y)$, giving exactly $-q^*x$.

In particular $3\alpha_y=0$ and the equality applies also to an integral $y$ lifting a two-primary $x$. This gives $q^*x=0$ on that part because the orders are coprime. Equivalently the divisor identity puts $3q^*$ on $R$ through a permutation lattice, so $3q^*H^1(k,A)=0$ directly. The three-primary pullback is injective since transfer after restriction is multiplication by two on the function fields and on constant classes. This completes the proof.

For every place admitting one rational direction, the evaluation of this integral family depends only on the surface point up to the same constant on $Q$. For a direction defined over the quadratic algebra, the sum over the two sheets has class $-2x$ modulo constants. Constants cause no change to a global sum of local invariants. Thus the draft's linear tests include the full three-primary Brauer condition, even though the absolute equation alone needs only local solubility. A vanishing for an individual class in the strict kernel is compatible with nonzero Brauer evaluations of other linear tests.

## 4. Arbitrary linear tests with zero line residues

For $y_3\in H^1(k,R/3)$, the vanishing of all line residues is equivalent to $i y_3$ mapping to zero in $H^1(k,P/3)$, by Shapiro. Choose $w\in P/3$ with $d w=i y_3$ there. Then $s w$ is invariant modulo three and the transferred class on $X$ is given by
$$
           \boxed{\qquad \partial_3(s w)\in H^1(k,A)[3].\qquad}
$$
This is well defined: changing $w$ by an invariant permutation vector adds the reduction of an integral invariant, and a coboundary change to $y_3$ changes $w$ by an $i$-image, invisible under $s$ modulo three.

To verify it, the transferred first solution $\operatorname{cor}U$ and $\tau_3$ differ by a constant on $X$ by their identical geometric residues, as in [bracket-lift.md](bracket-lift.md), §5. Their cups with $y_3$ agree modulo constants. Lift $w$ integrally to $\widehat w\in P$, and lift $p_3^\vee y_3$ to an integral $N$-valued one-cochain $v$. Then $B=(d\widehat w-v)/3\in C^1(k,P)$ satisfies $dB=-d v/3$. The differential calculation in §2 represents the cup by the two-cocycle $u(dB)$, whose divisor is $dB$. Its Picard one-cochain is $s B=d(s\widehat w)/3$, proving the assertion. When $y_3$ lifts integrally, use $i y=d\widehat w$ in $P$ to get the result $-2x$ of §§2–3 again.

## 5. Checks and limits

[Finite check](line_brauer_check.py) tested the surjectivity in §4 over all 50 subgroups of one Sylow three-subgroup of the line action. It uses [strict_check.py](strict_check.py) and [strict_pic.py](strict_pic.py) for matrices and the integral invariant Picard lattice. The dimensions of the Bockstein image and of $H^1(G,A)[3]$ agreed in every case, including dimension two at four cyclic subgroups of order three. No enumeration is required in the proof.

The assertion about arbitrary linear tests in §4 is on their **transfer**. The stronger single-sheet identity in §3 used an integral lift and makes no claim on the anti-invariant part of a test lacking one. None of these identities handles all the quadratic terms, all changes of local fields in the later construction, or the final rational point decision outside the classes treated in the draft.
