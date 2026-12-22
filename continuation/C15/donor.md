# One missing coordinate over an explicit degree-nine completion

This is a self-contained finite certificate for the donor used in C14 ordered-graphs.md §1. It is independent of the general residue-degree argument under study by C04. Use the local square relation, branch point evaluation and restriction-norm conventions of paper/scalarcluster.tex and scalarkummer:ramified.

## 1. Hypotheses and output

Use the ordered signed configuration of aone:action and scalaratthree.tex over the rational ground field. Assume the unit $s$ two-pair case oriented so that $x$ is close to $1$, the other label $y_0$ to $0$, and the internal plane axis is $f=(1,1)$, leaving $g=(1,-1)$ external. Thus $p=-q$. Necessarily both gaps are strictly deeper than three in $K=\mathbb Q_3(\zeta)$ with $v_K(\lambda)=1$. Indeed the depths are at least three by the norm condition, and at depth three $[x/\bar x]$ would be nonzero in the last unit line, contradicting $p+q=0$. In this note $y$ without subscript denotes the odd scalar character.

Let
$$
 H=\mathbb Q_3(\zeta_9,a),\quad a^3-a-1=0,\quad
 \pi=\zeta_9-\zeta_9^{-1},\quad D_0=\mathbb Q_3(\pi^2,a).
$$
The cubic is irreducible and separable modulo three. Conjugation fixes $a$ and reverses $\pi$. This gives $e=l=3$ for $D_0$, $[H:D_0]=2$, $v_H(3)=6$, $v_H(\pi)=1$. In the additive notation for coefficient classes set
$$
               C=[(1+\pi^4)^{-1}].
$$
At this completion the scalar space $D=D(C)$ and the threefold first space satisfy
$$
 \dim D=4,\qquad
 L_B=e D^\perp\ \oplus\ fD\ \oplus\ g D',\qquad
 D'=D(-C)\subset D,\quad \dim D'=3 .
$$
Here $D^\perp$ has dimension six. Thus the raw defects are $z=1,h=0$. The local indices are $d(E)=4-1=3$, $d(P)=6+4+3-2=11$, giving $\Delta=11-3-9=-1$.

All additive classes from $\mathbb Q_3$ die in $D_0$. On restriction to $K$ these are the anti-invariant classes spanned by $[\zeta]$ and the unramified line, both killed in $H$, and the final quadratic restriction is injective. In aone:action the entire line group is therefore trivial. In particular $\alpha=\beta=0$. All finite label differences are cubes over $H$, since $x,1-y_0$ are cubes already over $K$, $x-y_0=s^3$ and $p,q$ die. The opposition vanishes by scalarzero:opposition. Prescribe $\gamma=y=0$ here. When using an inherited invariant test with $\beta$ at the ground field, its local contribution after making $\beta$ zero also vanishes after restriction by the remaining degree three, as in the usual split-filler procedure.

One can prescribe $C$ freely by choosing $t$ with $[(2t)^{-1}]=C$. There is **no requirement that 2 be a cube** for this calculation. The normalized scalar equation has coefficient $4t^2$, in this same class. Since all finite differences are cubes, the branch matrix on the zero-sum space has only its scalar coefficient term. The first scalar matching therefore gives this same class for the Picard coefficient, exactly as in scalarcluster.tex before scalarcluster:main. The choice of twist can absorb a fixed elliptic ground coefficient locally.

## 2. Scalar certificate

Over $H$ the full curve $z^3=c u(u-1)$ gives the classes $[u]$ with the parameter class $[c]$ from branch torsion. Its Kummer space has dimension $1+[H:\mathbb Q_3]/2=10$. Put $c_\epsilon=(1+\pi^4)^\epsilon$ for $\epsilon=+1,-1$ and $b=a+2a^2$. In addition to $[c_\epsilon]$, use the following nine values of $z$:
$$
 \pi a^2,\quad \pi a,\quad
 \begin{cases}2 &\epsilon=+1,\\ \pi&\epsilon=-1,\end{cases}\quad
 a,\quad a(1+\pi),\quad b,\quad
 \pi^2a^2,\quad \pi^2a,\quad \pi^2 .
$$
For each take a unit root of $u(u-1)=z^3/c_\epsilon$. For $z$ nonunit choose $u\equiv1$. In the cases $a$, $a(1+\pi)$, $b$ the square root of $1+4z^3/c_\epsilon$ can be chosen with respective residues $2+2a+a^2,2+2a+a^2,2a+a^2$, taking $2u=1+\sqrt{\cdot}$. At $z=2$ the discriminant has valuation four and a square unit part, with square root chosen to have leading coefficient $2$ at depth two. These statements also follow by direct reduction using $a^3=a+1$ and $\pi^6+6\pi^4+9\pi^2+3=0$.

The table displays cube-class coordinates for these ten rows. Remove the residue by dividing by its lift to the 27th power, then strip successive leading coefficients at depths $j=1,\ldots,9$ using products of $1+\pi^j a^k$ for $k=0,1,2$, with exponents $0,1,2$. At $j=3,6$ strip instead by cubes at $j/3$, possible uniquely on leading residues. At depth nine retain only the $a^2$ coordinate, since $3/\pi^6\equiv-1$, the remaining cube image is $w^3-w$, and the trace vanishes on $1,a$ and is nonzero on $a^2$. Units at depth ten are cubes by logarithms. This gives independent multiplicative generators modulo cubes by the unit filtration. The table suppresses the identically zero grades $1,5$ and keeps grades $2,4,7,8,9$ in that order, with each triple in basis $1,a,a^2$.

| row | $\epsilon=+$ | $\epsilon=-$ |
|---|---|---|
| parameter | 000 100 000 000 0 | 000 200 000 000 0 |
| 1 | 000 000 210 000 0 | 000 000 122 000 0 |
| 2 | 000 000 200 000 0 | 000 000 120 000 0 |
| 3 | 200 000 000 000 0 | 000 000 200 000 0 |
| 4 | 000 101 000 220 0 | 000 202 000 210 0 |
| 5 | 000 101 100 220 2 | 000 202 010 210 2 |
| 6 | 000 020 000 210 0 | 000 010 000 120 0 |
| 7 | 000 000 000 001 0 | 000 000 000 001 0 |
| 8 | 000 000 000 010 0 | 000 000 000 010 0 |
| 9 | 000 000 000 100 0 | 000 000 000 100 0 |

For direct reproduction run Python 3 with the option -B on unit9.py in this directory. The ring is $(\mathbb Z/27)[a,\pi]/(a^3-a-1,\pi^6+6\pi^4+9\pi^2+3)$, which has precision $\pi^{18}$. Dividing the exceptional discriminant by $\pi^4$ still leaves precision fourteen. Unit square roots are Newton lifted and checked through depth ten. No random sampling is used in the rank certificate.

Each column has rank ten by inspection, so exhausts its Kummer space. On all the displayed grades conjugation fixes the even generators and reverses the odd ones modulo cubes, since the latter start at depth seven. Consequently the anti-invariant parts are exactly the subspaces in grades $7,9$. At sign $+$ these have grade-seven vectors in the span of $1,a$ and arbitrary last coordinate, of total dimension three. At sign $-$ all four coordinates occur. Thus $D(-C)\subset D(C)$ has codimension one. The anti-projection of row 1 at sign $-$ supplies an explicit nonzero class $z_*$ in the quotient.

## 3. Threefold and schedule

For the two inner axes use $T=y_0 u$ and $T=1+(x-1)u$ with the scalar points of coefficient $C$. All other factors differ from their reference values by units of depth strictly greater than nine. Writing $k=[1-u]$ and reducing modulo the branch coefficient rows, the three evaluations from scalarcluster.tex give $(-k,-k,-k)$ and $(-k,k,k)$. The classes $k$ and $C$ span the scalar image, since $[u]+[1-u]=-C$. This supplies independent copies of $\mathscr D(C)$ on $e,f$. For the outer axis use $T=1/u$ with $u$ integral and $1-u$ a unit. Via $u\leftrightarrow1-u$ the same list of scalar points for $-C$ gives all $[1-u]$ needed. The pairs may be collapsed modulo cubes since the gaps are deeper than nine and $1-u$ is a unit. Then $c T^2(T-1)^2$ is a cube precisely at the points of the inverse elliptic coefficient. The row is $(0,k,-k)$. The three full dimensions sum to 30. Taking sign invariants on $e$ and anti-invariants on $f,g$ now gives the asserted first condition.

The original split completions contribute zero adjusted index and excess. Use one of the present donors, together with two identical odd donors of alocal:donors of arbitrarily large residue degree divisible by three and absolute ramification index divisible by three. The latter have no defects and zero excess. The adjusted elliptic contribution is then $-3/2+l_{\rm large}$. With one real place and bounded equal decrements elsewhere the scalar index can be brought down to one by the extra common decrements of tamebalance:indices. This gives $d(P)=0$ provided the other places have zero excess. The degree can be made compatible with the standard schedule. At three split fillers of degree 18 can be taken over $H$ itself with $C=0$, where the same argument gives all three equal scalar spaces. For this coefficient one may represent arbitrary elliptic classes by integral $u$, using inversion if needed, and interchange $u,1-u$ for the outer disk. The new odd degrees add to an odd multiple of nine. Choose the desired total excess degree over the retained split copies an odd multiple of nine and of all odd filler degrees at the other places, enlarging it by twice this multiple as necessary. The difference at three is now a nonnegative multiple of eighteen. This keeps the total degree prime to three when the original number of degree-four copies is prime to three. The usual paired-copy adjustment at other places is unchanged.

These are local and index assertions. The separate pairing use of the missing coordinate requires the precise gauge argument in g-defect.md.
