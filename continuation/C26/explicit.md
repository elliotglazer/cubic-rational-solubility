# Two explicit global first Selmer twists

Assume the residual and arithmetic hypotheses of C26/rm.md, including the local tests of C10 §9 and the identifications of the actual Fano mark and the signed lattice used there. No numerator prime in any particular residue class is needed here. Set
$$
 D^2=12u^3-3,\quad k=\mathbf Q(D),\quad z=(1-D)/2,\quad
 Z=z(1-z)=1-3u^3,\quad q=1/Z,\quad P=z/(1-z).
$$
Denote the initial normalization of the literal compact model by
$$
               \nu=u(1-3u^3)(1+3u^2-4u^3)/(1-4u^3),
$$
as in C26/discriminant.md. Over $k$, **both actual twists**
$$
              G_u=\nu z\,w^3,\qquad G_u=\nu(1-z)\,w^3
$$
put the line mark in the first Selmer group of the corresponding fivefold. Equivalently, the Albanese torsor of each of the two Fano surfaces has a point everywhere locally over $k$. This is independent of any Tate–Shafarevich finiteness assumption. The two twists are conjugates, not independent choices on separate factors.

**Proof.** Their further scalar classes after normalization are $[z]=\alpha-\psi$ and $[1-z]=\alpha+\psi$, writing $\alpha=[q],\psi=[P]$ additively.

At numerator places, $\alpha=0$ and both choices work by C26/rm.md, §Exact choices for the mark at numerator places. At a pole of $q$ off three with order prime to three, $\psi=\pm\alpha$. The two choices are $0,-\alpha$, both allowed in C10/stopping.md, §A split pole and the choice of twist. For a direct check use the same cyclic torsion proof as in C26/rm.md for the first choice. Multiplying by the second scalar still fixes the Frobenius in the calculation, because the Frobenius lift fixes $\sqrt[3]q$. The stable radical is still annihilated by the torsion form. The digit on $w_1$ becomes $-2\alpha(g)$, still nonzero, so the binary quotient is nonsingular as before. At every other place away from three the normalized model has good reduction and both scalar classes are unramified. Indeed $3\mid v(Z)$ there, and $z(1-z)=Z$ implies $3\mid v(z),v(1-z)$ by considering zeroes and common poles. The infinite places are complex.

At three in the denominator branch put $n=-v_3(u)\ge2$, necessarily even. Here $\psi=0$ because $P$ is within valuation $(3n-1)/2$ of $-1$, and $\alpha=[9]$ since $q$ differs from $-1/(3u^3)$ by a principal unit of depth $3n-1$. Both choices are thus $[9]$. At $n=2$ use C26/denom.md. For $n\ge4$ use the small root of the same quadratic as in the final section of C26/rm.md. In the notation there its constant term after division by $3a$ has valuation at least two. Indeed the terms with one $z$ contribute $-2l+(16/9)l^2$ up to higher terms, of valuation at least two by $v(l)=2$. The only terms with no $z$ have an extra factor $h/(3a)$ of valuation at least one and remaining factor $c_{0120}+2c_{0210}l+3c_{0300}l^2$ of valuation at least two. Thus the simple zero root modulo three lifts to $s\equiv0\bmod9$. On $(s,ms+l,1,0)$ both first coordinates are multiples of nine. The cubic is $-9\bmod81$ because $c_{0030}=-9+27a^2$, $c_{1020}=-18a^2$, and $c_{0120}=72+18a^6$. This gives exactly the required tangent class, completing the proof.

**Further switches.** One may multiply either twist by any global element locally a cube at the listed exceptional places and ramified elsewhere only where there is a local line. This preserves the first Selmer assertion. In fact at a good place away from three and the supporting set this last restriction on new ramification is necessary. Over the cyclotomic completion the old mark is unramified. With nontrivial scalar ramification, inertia on the old good Tate module is scalar of order three, so the invariant three-power torsion is exactly the first kernel. Its local Kummer classes inject into the inertia readings by the scalar formula. The only unramified Kummer class is zero. The positive line group is $H_3$; the mark is nonzero in cohomology on every nontrivial cyclic subgroup, by its nonzero upper on noncentral generators and nonzero middle modulo the lower on a central generator. Thus the local positive line action must be trivial. At a negative place the full local action then has order at most two, hence fixes a line by odd cardinality, as required. This argument applies after any base extension retaining the indicated line-module identification.

The first Selmer conclusion does **not** imply that the mark is globally Kummer. The obstruction after passage to the first principal neighbor on these dependent twists is studied in C10/generic.md and C10/picard.md. The point construction still needs to overcome that obstruction and the further integral gluing.
