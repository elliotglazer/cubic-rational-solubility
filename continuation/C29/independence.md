# Independence of the second additive cost

Use the ordered diagonal model in §§102–103 over the original field $\mathbf Q$, with its tangent and sign completions of degree prime to three. Use the adjusted frame of C29/result.md §4, in which $\beta$ is unramified at three. Assume the tame inertia statements of scalaraway:all, aone:oppaway, the original scalar and marked memberships, the two deep gaps for ramified $\alpha$ at three and the coefficient restriction of C29/wild.md. Use $E,\Pi,G,C$ as in C14/result.md §1, in particular
$$
    C(p)=[m]\in G/E,\qquad (m,p)\in L,\qquad p\in FD.
$$
The hypotheses here include $FD\subset\Pi$ on the original local summands so these costs are defined. Let $\sigma=\tau+\rho$, so the torsion row gives $C(f\alpha)$ equal to a nonzero multiple of $[\sigma]$. Additional old places or a further common twist do not affect the argument provided the indicated original local hypotheses still hold at one retained completion over each original prime.

**Claim.** The two vectors $[\sigma]$ and $C(f\beta)$ are linearly independent modulo the span of $C(g\beta)$. More generally one can quotient by every vector whose components vanish at all tame ramified-$\alpha$ sites and at all original ramified-$\alpha$ completions above three. This latter version does not require any statement about purity at other sites.

**Proof.** At a tame prime where $\alpha$ ramifies, pass to an original comparison completion with sign split. The two additive characters belong to the scalar line, so $\beta=r\alpha$ locally. By scalaraway:all and the computation of C14/result.md §4, the local ramified part of the first Kummer condition imposes
$$
                 m(I)=-(A/t)\,p_f(I),\qquad
                 A=\alpha(I)\ne0,\quad t=\tau(I)\ne0.
$$
Thus $C(f\alpha)\ne0$. Here $g\alpha$ is pure by the mark, hence $C(g\beta)=0$. If $\alpha$ does not ramify at a tame prime, $\beta$ cannot ramify there either. For $\alpha\ne0$ this follows from the scalar line. For $\alpha=0,\beta\ne0$ use aone:oppaway and the skew rank argument of C29/reciprocity.md. The two independent additive characters cannot both be unramified outside three. Indeed over $\mathbf Q(\zeta)$ the only additive classes with that property are the multiples of $[\zeta]$ by the norm-Euclidean ideal calculation of C29/wild.md §1. This proves there is a tame prime of the first type and in particular $[\sigma]\ne0$.

A dependence would now give constants $c,k$ for which
$$
                   C(f(\beta+c\alpha)-kg\beta)=0
$$
at all the sites under consideration. In particular $r=-c$ at every tame place of the first type. Because ramification persists under the original prime-to-three extensions, $\delta=\beta+c\alpha$ over $\mathbf Q$ is unramified outside three. It is nonzero by independence. Hence $\delta$ is a multiple of the cyclotomic character and ramifies at three. Since $\beta$ is unramified there in this frame, $c\ne0$ and $\alpha$ ramifies there.

Pass to the sign field of an original such completion over three. It is $H=K$ or $K(i)$ with $K=\mathbf Q_3(\zeta)$. The first space over $H$ decomposes on $e+f,e-f,g$ with respective scalar conditions
$$
               \mathscr D(C_0+h),\quad\mathscr D(C_0-h),
                           \quad\mathscr D(-C_0)
$$
in one order on the first two axes, by alocal:deep. Here $C_0$ denotes the scalar coefficient class, unrelated to the cost map. The $g$-space is $\mathscr D(C_0)$ by alocal:deepfull, so $g\beta$ is pure. The inner intersection is
$$
                        \mathscr D(C_0+h)\cap\mathscr D(C_0-h)=U
$$
for the unramified line $U$. For $K$, C29/wild.md excludes $0,\pm h$ and the finite table in alocal:deepfull leaves two ramified coefficients up to sign, both outside $\langle h\rangle$. One inner scalar space is $\langle h,U\rangle$, the other that of a nonzero unramified coefficient. Those planes are distinct and both contain $U$, as in C14/wild-change.md §1. For $K(i)$ the two surviving nonsplit-sign coefficients are $\pm(0,0,1,2,0,0)$ in the six-coordinate table and give the same intersection by C15/wild.md §1. Equivalently for the required exclusion one may use the last membership test of scalarkummer:ramified: $h$ cannot belong to both inner conditions at these coefficients. All unit coefficients include $U$.

The displayed dependence requires $f\delta$ pure, so $\delta$ belongs to the inner intersection. This contradicts its ramification. The proof also treats arbitrary extra zero-on-these-sites costs, since the $g\beta$ term was zero in each calculation.

**A consequence for primary tests.** Suppose $b=t\rho$ over $\mathbf Q$. Consider a first opposite row
$$
       (C\alpha+D\beta,\ f E' y+g F' y)
$$
after subtraction of the torsion rows. The map $(C,D,E')\mapsto(C+tD,E'-D)$ of C15/dependent.md is injective on the projected coefficient space of such rows. Indeed a nonzero kernel vector can be normalized to $(-t,1,1)$. At each tame ramified-$\alpha$ site $b(I)=0$ and the marked comparison imposes $y(I)=r\tau(I)$, as in C14/result.md (6). The same ramified relation above forces $r=-t$. Thus $\beta+t\alpha$ is cyclotomic, $t\ne0$, and $\alpha$ ramifies over three. At such a completion $\beta\in U$. Subtracting the pure two-letter $g\alpha$ trial of alocal:deepfull from the marked comparison puts $(\beta,fy)$ in the first condition in the opposite grade. Since $e\beta$ already lies in both inner spaces, $y\in U$. On the sign field the alleged kernel row thus implies a pure middle $-t\alpha$, again contradicting the same inner intersection. If $gy$ is impure anywhere then the passage to projected triples has no kernel either. This last argument uses no purity of $g\alpha$ at the tame coupled primes beyond the **first** letter.
