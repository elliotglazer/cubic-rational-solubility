# C06 AJ. The equal labels at conductor three

Assume the normalized reflected case of reversebridge:notation over $\mathbf Q$, with $d=-2$, $U=-9$, $u=U$ as cube classes and $w\ne0$. Put $K=\mathbf Q(\zeta)$ and $A=A_1$. Then $N_{K/\mathbf Q}A$ is a cube, so $[A]$ is anti-invariant on $K$ and
$$
               [\bar A/A]=-2[A]=[A].
$$
Suppose first that $w$ is unramified away from three. At every prime of $K$ outside three the valuation of $A$ is divisible by three by Kummer theory. The unique prime above three is fixed by conjugation, so anti-invariance gives the same conclusion there. The Eisenstein integers are principal and their units are the sixth roots of unity. Hence $A$ is a cube times $\zeta$ or $\zeta^{-1}$. Swapping $x_1,x_2$ and rescaling those conjugate coordinates makes $A=\zeta$. Compensating by the inverse product scaling on $x_0$ preserves $d,U$ and gives $u=-9$ literally.

There is then a rational point already on the branch cubic, given in the conjugate coordinates by
$$
               x_0=1,\qquad x_1=\zeta-1,\qquad
               x_2=\bar\zeta-1,\qquad Z=0 .
$$
Indeed $x_1x_2=3$ and $\zeta(\zeta-1)^3=3(\zeta^2-1)$ has trace $-9$. The three terms in the equation of reversebridge:notation are $-9,-9,18$. This argument requires no finiteness assumption.

If $w$ ramifies away from three, the preceding reduction to a unit is unavailable. At such a rational prime $p$ the nonzero ordinary ramification forces $p\equiv1\bmod3$. The condition of local solubility in [C07/result.md §4.3](../C07/result.md) with $u=U$ forces $U_p=0$ in the local cube group. Thus this case uses the last split ramified row $M=w,\ c=\gamma=-w$ of [AH](twostage.md). On the paired component with trivial label $M-w=0$ the combined top $\gamma-c$ vanishes, while $\gamma$ and $c$ individually are ramified. This row does not supply the unramified auxiliary places $u=w=-U\ne0$ of AH.

## The ramified-at-three profile

Suppose now $w$ ramifies both at three and away from three. The purpose of this part is to extend the **inputs** of [C07/direct.md](../C07/direct.md) and the cuts of [C27/freeM.md](../C27/freeM.md) to equal labels. It leaves the final global argument for the exchanged class open, as in C27 §9. No large-degree auxiliary field above the first selected $k$ is needed except the fixed cubic $L_w$ in the rank argument.

Take $f$ rational completions and $f$ pure cubic completions $F_0$ at three as in the first table of [AH](twostage.md), including the one $M=u$ row and both $M=-U$ rows. Add exactly one copy of [X](wild.md), and one copy of [Y](equal6.md). Both are split above three, of degrees $24,6$. Use $f$ odd, large and prime to three, giving totally imaginary degree $4f+30$ prime to three. At each ramified rational prime of $w$ away from three one may use $4f+30$ rational completions, with the orientation of the first paragraph of this note. Choose the field by the usual polynomial approximation with an Eisenstein auxiliary place. Presence of rational three-adic factors ensures the global quadratic extension is nontrivial. Rational characters retain their independences by restriction and corestriction.

At $X$ and $Y$ identify both signs through the chosen component and put
$$
            A=W(M_0)+W(M+w)+W(M-w).
$$
The branch test for the first lower entry is membership in the affine coset of $A$ prescribed by the axes, as in [C08/freeM.md](../C08/freeM.md) §2. This does not prescribe a choice of eventual actual points on those axes. It uses the full local freedom of their lifts. A compatible branch lift exists locally at $X$ by (X4), at $Y$ by (AK1). We need $w\in A$ for the ordinary primitive in the first-stage comparison. This follows from the difference of the two torsion classes $M+w,M-w$.

The split place $X$ supplies three other properties. First, $w\notin W(c)$ there and $c\notin W(M_0)$, the latter by (X4) and $c\in I$. Second, there is
$$
        a\in W(c)\cap W(M_0)\quad\text{with}\quad w\cup a\ne0.       \tag{AJ1}
$$
Indeed use the notation of X, with $\kappa=V^3\theta^4-V\theta^6+O(\theta^8)$ and $D=1+\theta^2+O(\theta^6)$. Represent $M_0$ by $-C\kappa D^{-1}$ of valuation four and take the small root $S$ of
$$
                 S(1-S)=-C\kappa D^{-1} Z^3
$$
for a unit $Z$ lifted from the unramified subfield. Then $[1-S]\in W(M_0)$ has depth four with no digit at five. Its leading coefficient $v^3\bar Z^3$ ranges over the nonzero residues. Thus it belongs to $W(c)$ by X §2. The complementary grades four and five pair by a nonzero multiple of the trace of the product, so some choice gives (AJ1). Third, the modified lower test space
$$
                W_B+(0,A^\perp)
$$
does not contain $(0,w)$ at $X$. Indeed $a\in A\cap P$ by (AJ1), so $(a,0)$ annihilates the modified space but not $(0,w)$.

At $Y$ one has $U\notin P=W(c)$, and $c,\gamma$ are excluded from $W(M)$. At the ramified places away from three, $\gamma$ and $c$ are separated in the exchanged group as noted above. These three exclusions replace the previous uses of $u=w=-U\ne0$.

## First-stage changes

Prescribe $\gamma=0$ on the rational and pure cubic factors and at $X$. At $Y$ choose the value of [AK](equal6.md), and at the ramified places off three take the required orientation above. Globalize $\gamma$ by one additional split supporting prime with $U=w=0$. The sign requirement at this prime is compatible since $U\cup\gamma=0$ at the prescribed sites, at $Y$ by the scalar condition for $T=U$. Explicitly impose the ordinary values on the old set by the usual Poitou–Tate construction with one split prime of inertia one. Its required evaluations on old sign classes are exactly the sums of the opposite pairings with the prescribed values. Over $K$ the extra zero reading of $w$ is independent of this sign prescription. At the new prime take $c=M=-\gamma$ as in AH. The resulting $\gamma$ is independent of $w$, already by the two split places at three.

The pure first sign quotient by the scalar condition has dimension $2f+10$, the ordinary quotient the same. The increase of ten in each is at $X$, by the calculation $\dim P=23,\ \dim W(c)=13$. At $Y$ both quotients vanish. For each sign basis vector prescribed in C07/direct §2, now including ten new basis vectors at $X$, adjust its $X$ entry by a multiple of (AJ1) to cancel the total symbol with $w$. This preserves the quotient and all symbols with $\gamma$. At $Y$ give every sign vector zero. Then $U$ is excluded from every scalar combination with the sign tests at $Y$, since its local grade is two, outside $W(c)$. There is no separate coefficient $u$ to exclude. As before, private and switch primes have $w=\gamma=u=U=0$. Thus the scalar cuts in C07/direct §3 apply unchanged, since split three-adic completions contribute zero to the scalar index. The localizations of the scalar generators $c,\gamma$ are in the annihilators of the opposite pure projections at both added places. At $X$ this uses $\gamma=0$ and the torsion column, and at $Y$ it follows from $P=I=L$. This gives the two rank counts in C07/direct §5 with $2f+10$ replacing $2f$.

For the first lower comparison of C07/direct §4 keep the original restrictions at the rational and pure cubic factors. At $X,Y$ require the local affine coset of $A$ for the first lower entry. The dual space is $W_B+(0,A^\perp)$ there. The ordinary primitive
$$
                        dR=t\cup w+r\cup\gamma
$$
is locally unobstructed since $w\in A$. In transporting local roots the change of the first entry belongs to $A$ for this same reason. The only constant tests in the kernel of the commutator tensor are combinations of $z,(\gamma,0),(0,w)$. Indeed expanding $t\wedge w+r\wedge\gamma$ on the span of $w,\gamma$ ties the coefficient of $w$ in $r$ to that of $\gamma$ in $t$. The last vector is excluded at $X$ by (AJ1). This suffices even if other constant vectors with nonzero commutator tensor are admissible. The automatic vanishing on the first two vectors is exactly C07/direct §4. The mixed comparison uses local root transport as there and the same count $2f+10$ of sign tests. This describes the changes required to the first stage.

## Second-stage changes

All scalar indices of [AH](twostage.md) and both $M$ indices of [AI](cycliclocal.md) stay unchanged, because at a split three-adic place of absolute degree $n$ each scalar dimension is $1+n/2$, and the local invariant group has dimension one. This holds over the local factors of the cubic extension as well. In C27/freeM §2 use for the two private $\eta$ places
$$
           w\ne0,\quad U=u\ne0,\quad c=\gamma=0
$$
with $w,U$ unramified. Keep the same two-prime construction, taking the two evaluations of $w,U$ identical on the chosen components, and putting $T$ on the ramified line of $\eta$. Both $M=T+U$ and $M_0=T-U$ now differ from that line. The paired lines of $M+w,M-w$ are distinct, so their pure ordinary intersection is zero. Thus the pure ordinary part of the local lower test (4) of C08/freeM is precisely $Y_0$, excluding $\eta$ as required. The same site excludes $\eta$ from $Y_M$ and from the dual of the auxiliary $A$ structure of AI, since the latter is the unramified line. The further split places with nonzero unramified $w$ and ramified $M$ now need only one nonzero $U$ evaluation in place of the two independent evaluations. The old $X,Y$ exclusions and the pairing separation away from three apply exactly as described above. This gives the protected intersections needed for $V$, the omitted and companion pairs, and the unshifted $M$ pair. The private $\alpha_i$ construction needs both $u,U$ nonzero, which is compatible with equality.

For the auxiliary structure write $A^{\rm cyc}$ to distinguish it from the branch adjustment space. At either added split three-adic field $F$ the nonzero $w$ gives a cyclic cubic field $N/F$. For any $b$ in $A^{\rm cyc}_F$ one has $\sigma z/z=b t^3$ after possibly changing $z$ by a group-ring unit, hence $b=\zeta^i/(N_{N/F}t)$. As $w$ kills $\zeta$ this still implies $w\cup b=0$. The claim about $\zeta$ follows already over $\mathbf Q_3(\zeta)$ from the expression of $w$ as a multiple of $[\zeta]$ plus an unramified class. If $n=[F:\mathbf Q_3]$, then
$$
     \dim A^{\rm cyc}_F\le
      1+\left\lfloor\frac{1+3n/2}{2}\right\rfloor .
$$
Indeed the kernel of restriction is the line of $w$, and the invariant part of $yX_N$ has one dimension per Jordan block of length at least two on the space of dimension $1+3n/2$. Thus the preterminal index $a$ of this structure is at most $1+6+2=9$.

It is unnecessary to ensure $\gamma$ and $c$ are excluded from this last pair. In C27/freeM §8 cut it first until at least one side lies in its protected span. The protected sign intersection has dimension at most one, since the private $\alpha_i$ are excluded. The protected ordinary intersection has dimension at most two since $\eta$ is excluded. The same split switches with $w=0$ thus give
$$
        \dim A^{\rm cyc}_X\le\max(1,a+2)\le11
$$
before the terminal, without any lower bound on $a$. This remains true through the other cuts. At $w\ne0$ the auxiliary condition does not change. At $w=0$ at least one of the two sides made small is entirely protected and evaluates to zero. If the other side evaluates nontrivially then new inertia on the small side is impossible. If the other side also evaluates to zero then at most one slope introduces new inertia on the small side. Avoid it in the same three-oversized-pair step as C27. Thus the small side remains protected with its dimension fixed, and the bound is preserved by the index. At most one sign dimension is added at the inert terminal.

These are modifications of the local and rank inputs. In particular they do not infer a lower bound on the primary pairing rank from a Selmer index, the issue raised by C27 §9.
