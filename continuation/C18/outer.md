# The deep external direction and a small index adjustment

**Update.** Use [unit.md](unit.md) for the choice of the local field and coefficient. It supplies a single missing direction before any auxiliary inputs and works even if the two local additive characters are independent. The reciprocity observations below remain applicable. The older multi-input choice in the subsequent sections provides only a count after auxiliary adjustments.

C18 supplement to [C29 reciprocity](../C29/reciprocity.md), [C14](../C14/scalar-audit.md) and [C15](../C15/ordered-alpha.md). Assume the signed order-nine graph, original tangent and sign completions, local Kummer conditions and the tame statements used in C29. Suppose the two gaps $y,x-1$ have depth strictly greater than three with $\nu(\lambda)=1$ and $g$ is the external axis, the difference of the two pair sums on $(0,y),(1,x)$. We discuss how to arrange the local fields at three when the global graph can allow **one** missing input in the $g$ direction. This is a schedule and a calculation of the linear inputs, separate from proving that any particular terminal construction tolerates this missing input.

## Reciprocity in the unramified case

Write $K=\mathbf Q_3(\zeta)$, $U$ for the unramified character line and $D_*=\langle[\zeta],U\rangle$. As $\alpha$ is a multiple of $h=[y]=-[x-1]$, a nonzero unramified $\alpha$ gives $h\in U$. Then $\beta\in U$ by `alocal:beta`. In the cases with $\alpha=0$ one also has $\beta\in U$. In these cases the gaps have depth at least six. In fact a unit representing either zero or the unramified class has valuation divisible by three, and the gap depths exceed three.

Here is the extension to the unramified case of the argument of [C29 wild](../C29/wild.md), §4. At the reference coefficient $C=0$, the first Kummer spaces on the two inner axes are $\mathscr D(h),\mathscr D(-h)$ and on the outer one $D_*$. If $h\ne0$ is unramified, the inner intersection is exactly $U$, by (3) of [scalar.md](scalar.md) with $d=1$. For $h=0$ both inner planes are $D_*$. In either case all three planes consist of units.

Write $q_0=1+\lambda^2 a+\lambda^3 q_3$ through the third digit for the reference elliptic character and $R$ for the threefold action divided by that scalar. The normalized first $g$ row and column vanish, and $D_{gg}=0$. The rational torsion point represented by $g/\lambda^2$ has first Kummer
$$
             e b+ f\beta+g a
$$
in the unit normalization, and second $g$ entry $q_3+\psi$, with $\psi$ the normalized third diagonal character. Since $\beta$ belongs to both inner spaces, $b$ belongs to their intersection. It is odd over $\mathbf Q_3$, hence invariant in cube classes, whereas $U$ and $D_*$ are anti-invariant. Thus $b=0$. An inner lift over $f\beta$ has second $g$ entry in $D_*$ by the inner-disk computation of `alocal:deep`, which here uses only the gap estimate and the fact that frame corrections on this row are multiples of $\beta\in U$. A change of lift adds an element of the first $g$ space $D_*$.

For $ga$ the outer comparison of C29 §2 still gives second $g$ entry $2q_3$ modulo $D_*$. The two sections near $-\zeta,-\zeta^2$ have constant first difference on each pair, and the inner gap characters vanish on $G_{K^{\rm nr}(\sqrt[3]\zeta)}$ since $h$ is unramified. The two copies of each exterior term agree there by the estimates of C29, since both gaps have depth at least six. Thus the same comparison applies without requiring all the first inner planes to equal $D_*$. Subtracting the two calculations yields
$$
                         \psi\equiv q_3\pmod{D_*}.
$$
The sign forces equality, as in C29. Here $q_3$ has nonzero valuation in cube classes. It pairs nontrivially with $U$.

The tame calculation in [C29 reciprocity](../C29/reciprocity.md) proves that $\alpha\cup\psi$ has zero local invariant away from three. Therefore a nonzero unramified $\alpha$ is impossible in this configuration. Applying the same argument to $\beta$ shows that $\beta\ne0$ unramified at three requires an exceptional tame prime with $\alpha=0$, $\beta\ne0$ locally and normalized rank-one unipotent inertia whose third digit is nonzero. The same conclusions for ramified $\alpha$ in the adjusted frame use the original ramified proof of C29. In summary,
$$
         \alpha|_K\in\langle[\zeta]\rangle,\qquad
         \beta|_K\in U,
$$
and nonzero $\beta|_K$ forces that exceptional prime. At a tame nonsplit sign prime the stable primitive isotropic line of such inertia would have all three residual coordinates nonzero, impossible for the signed Frobenius, so the indicated exceptional prime is sign-split.

## A local field of small residue degree

Put $H_1=K(\sqrt[3]\zeta,\sqrt[3]4)$. This has degree nine over $K$ and is totally ramified. Indeed the two classes have successive first nonzero depths one and two. Their span has no nonzero unramified class, since the unramified line has depth three. Thus the two cyclic radicals are independent and their composite cannot contain an unramified cubic subfield. This proves the assertion since any nontrivial residue degree in this elementary abelian extension would give such a subfield. The field is stable under conjugation. Put
$$
       l=1\ \text{if }\beta|_K=0,\qquad
       l=3\ \text{otherwise},\qquad
       H=H_1 K^{\rm ur,l},
$$
where $K^{\rm ur,l}/K$ is the unramified extension of degree $l$. Take the fixed field $D_0$ of a Sylow two-subgroup of $\operatorname{Gal}(H/\mathbf Q_3)$. Then $D_0$ has ramification index $e=9$, residue degree $l$, and $H=D_0(\lambda)$. The two additive characters vanish over $H$ and therefore over $D_0$ by restriction and corestriction. The local line field has degree at most $3l$ over $\mathbf Q_3$. In particular the degree of $D_0$ over this field is divisible by three. This ensures that the restriction of the constant primitive in the fourth test has zero invariant there, by the degree precaution of [C15](../C15/result.md), §1.

All finite label differences are cubes over $H$, since $[x]=[y-1]=0$, $[y]=-[x-1]$ is a multiple of $[\zeta]$, and $x-y=s^3$. Also $2$ is a cube there. For $v_{D_0}(t)=-1$ the argument of `scalarcluster:main`, or the first row of `scalardonors:main`, applies. The inner two axes are $e,f$ and have the ordinary scalar space, the outer $g$ has the inverse-coefficient space. With $b_0=(e-1)/2=4$ the local data are
$$
       d_{D_0}(E)=5l-1,\qquad
       \Delta_{D_0}=-l,\qquad
       \dim X_g=4l,\qquad \dim Z_g=5l.
$$
Indeed the two scalar spaces intersect only in their common valuation line, invariant under the sign. The anti-invariant dimensions of the ordinary and inverse scalar spaces are $5l,4l$ by the surviving unit grades of `scalarcluster.tex:71–92`. Their additive intersection is zero, giving the indicated counts for the $g$-projection into $W$ and its missing part in $gD$. The scalar $\tau$ belongs to both opposite spaces, and the marked and auxiliary additive characters and $y$ can all be taken zero on this new place. The inclusion $gD\subset L_B$ is absent here.

## Reducing the deficit to one

For $l=1$ the difference $\dim Z_g-\dim X_g$ is one already. For $l=3$ take **two** additional copies of the unramified extension of degree nine at the exceptional tame prime forced above. This kills the two additive characters and the constant primitive, preserves the sign splitting, and leaves the nontrivial inertia unchanged. Keep $\tau=0$ at these additional places. The local calculation of [C29 exceptional](../C29/exceptional.md), §1, then gives
$$
               L=z^\perp\otimes{\rm unr}
                   +\langle z\rangle\otimes{\rm ram},
$$
with each coordinate of $z$ nonzero. The line action being now trivial, take zero comparison, $y=\gamma=0$, and the zero local higher trials. Each new place gives no index difference and no plane defect. Its plane quotient has one new input, the ramified line on $(z_f,z_g)$, and this input has nonzero $g$ coordinate. It is in $P_0$ since $y=\tau=0$. It is independent of all the donor inputs since its scalar source is on a new summand. The two copies thus yield $l-1$ independent extra inputs with $g$ component.

More explicitly, in the notation of [C14](../C14/result.md), §7, choose the graph map $M$ on the $4l$ donor inputs to send them injectively into $Z_g$. Use the $l-1$ additional inputs to give arbitrary independent images in the complement since $z_g\ne0$. Prescribe these outputs using only the scalar $D$ coordinate of the donor. As $fD$ is pure at this donor, the accompanying $f$-components impose no unwanted condition. The resulting span has codimension one in $Z_g$. This assertion concerns the linear map before completing the global graph. The dimensions and pairing requirements for that completion remain separate.

## Degree and index schedule

Use a split filler at three from $H$, with scalar coefficient class zero. At such a place the three axes carry $\mathscr D(0)$ by the deep two-pair computation of `alocal:donors`. In fact the two gaps have depth at least six over $K$, so all the corresponding errors are cubes and no divisibility of the residue degree is required for that argument. Thus the filler contributes zero excess and zero adjusted elliptic index. Its degree is $18l$. Add two identical large odd places of `alocal:donors` with arbitrarily large adjusted elliptic sum and zero excess, making each degree a multiple of $9l$ by odd unramified enlargement. The total supplementary degree at three before split filling is an odd multiple of $9l$. At the exceptional prime the two copies have total degree 18, even and divisible by three. There all further fillers can be taken in the sign-split field with the same local line splitting, since its line action is unramified of degree at most three. If a larger fixed odd divisor is required there, enlarge both copies by that unramified odd factor, retaining unchanged inertia.

With the other places following `scalardonors.tex:394–465`, take an odd common multiple of the required odd filler degrees and three, sufficiently large, for the degree beyond the retained original tangent and sign copies. This provides a total degree prime to three. Equal decrements give the numerical targets $d_E=1$, $d_B=1-l$, namely $0$ or $-2$ for the second index. This supplies the local field and input counts for a one-dimensional residual deficit. A proof of the terminal theorem must still handle that deficit in the simultaneous first-space graph and on the single final twist.
