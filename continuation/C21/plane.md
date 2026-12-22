# C21. A plane for the last coincidence

Retain [result.md](result.md) and [commutator.md](commutator.md). This note treats
$$
        \delta=h=\chi,\qquad J\simeq G,
        \qquad b_H,w\text{ independent},                           \tag{10}
$$
for irreducible H,G,J, in the normalized family. Write $A=E_{H(s)}^\chi,\ B=E_{1-H(s)}$ and $\phi:A\to B,\ \nu:B\to A$ in the original orientation. The primary module is $\mu_3$, the dual one is $\mathbf F_3$. The arithmetic inputs for this case are (E) over $\mathbf Q$ and ordinary Schinzel for two degree-nine polynomials or four polynomials of respective degrees $9,3,3,3$. Local early exits may invoke the degree-three pair case. The norm-plane theorem NP is **not used in this note**.

The necessary old test of primary.md remains sufficient. In particular, the case omitted in (10) where $w$ is proportional to $b_H$ already follows from exceptional.md and commutator.md. Indeed a surviving dual $b_G$ has $g=1$, and then J has a different sign from H.

## 1. The torsor and its nine sections

Use the line sections of C30/phi.md on the **reversed** split pencil B. With $r_i$ the G-roots and $u_i$ the corresponding J-roots, B has equation $N(z)=(1-H(s))(\sum z_i/3)^3$ in split coordinates and line sections
$$
                  z_j=\frac{3(-u_i-r_j)(s-r_j)}{3r_j^2+1/p}.
$$
Denote these by $P_i$. The J-polynomial for the reversed pair has the negative roots. Let Q be the rotation section on B, with identity O the coordinate flex with $z_0=0$. The common cubic Galois closure of G,J acts via
$$
 \sigma P_i=P_{i+1}-Q,\qquad \tau P_i=-P_{-i}
$$
where $\sigma$ rotates both labels forward and $\tau$, when present, fixes 0 and reflects both. The section Q is rational and $P_0+P_1+P_2=0$ by collinearity. For $g=1$ allow any $j\in\mathbf F_3$. For nontrivial g use $j=0$ only. Define an affine descent by
$$
        \sigma_*(Z)=\sigma Z+P_0+jQ,\qquad
        \tau_*(Z)=\tau Z+P_0\quad\text{if present}.                   \tag{11}
$$
The rotation has cube one, the reflection square one, and $\tau_*\sigma_*\tau_*=\sigma_*^{-1}$ when present. For the last equality both linear parts agree and the translations are $-P_2-Q$. The resulting cohomology class is killed by three. For the noncyclic case its restriction to the order-two subgroup is a coboundary since $\tau P_1-P_1=P_0$, and that subgroup has index three. This defines the torsor $\beta_j$ on B, with $\beta_j=\beta_0+j b_G$ if $g=1$. Reversing the computation of secondary.md §1 shows that $\nu\beta_j$ is the image of $b_H$ up to sign. Restrict to the quadratic sign fields for that computation and descend by injectivity. The proof of that section also shows that $\beta_j$ is locally trivial off a fixed finite set for all smooth specializations. In particular at a G-prime the rotation is trivial over the sign field, and at an H-prime the line reduces in the smooth locus of the nodal fibre.

We may further add a translation by $k(\gamma)Q$ for an ordinary cyclic character $k:G_{\mathbf Q}\to\mathbf F_3$. This gives $\beta_j+k$ with the same class under $\nu$. A rational point on the twisted fibre therefore makes $b_H$ primary Kummer. It need not itself make w primary Kummer.

The following nine sections are stable under all these affine descents:
$$
         A_n=nQ,\qquad B_n=P_0+nQ,\qquad C_n=-P_2+nQ
                                 \quad(n\in\mathbf F_3).
$$
For (11) the rotation sends $A_n\to B_{n+j}$, $B_n\to C_{n+j-1}$, $C_n\to A_{n+j+1}$. The reflection exchanges $A_n,B_n$ and fixes $C_n$. A further translation by k adds its value to every subscript.

There is a simple plane model. Over the algebraic closure start with the split smooth cubic surface for the reversed norm–trace pencil. The six sections $B_n,C_n$ are precisely three even permutations at one J-root and three odd at a different J-root. They are skew by the elementary line computation in C17/result.md §4 applied to the reversed pair. The pencil has three base points, the coordinate flexes, disjoint from all six lines. Indeed the line coordinates at $T=0$ are proportional to three nonzero constants unless $S=0$, which would make all zero. Contract the six lines to obtain a projective plane. The pencil becomes a pencil of cubics through nine distinct base points, namely the six centres and the three flexes. The base is reduced by the intersection number nine, since the original pencil has no fixed components. Every smooth member is identified with its plane image. The nine points are exactly the nine sections just listed.

At $s=r_i$ the original fibre has three lines. Each maps to a line since none is contracted and their degrees add to three. The line of component l meets precisely
$$
                           A_l,\ B_{l-i},\ C_{l+i}                     \tag{12}
$$
among the nine base points. Indeed O is on component zero, Q shifts the component forward and $P_0$ is on component i, while negation reverses components. The nine lines for all i are distinct by the absence of fixed components. The same checks show that the irreducible nodal H-fibres map to irreducible plane cubics. Their nodes are away from the base points because the original base and the six sections meet the fibres in their smooth locus.

The descent (11) extended by k descends the plane, not merely the generic fibre. To see this, the action on the base points sends each of the triples (12) to another such triple. For example the rotation sends $(i,l)$ to $(i+1,l+i+1+j)$; the reflection sends it to $(-i,l-i)$. A translation by k adds its value to l. Thus the generic plane cubic's hyperplane divisor class is preserved, as one of these triples cuts it out. The complete linear system of that divisor embeds the generic fibre, so the semilinear map extends uniquely to the plane over $\overline{\mathbf Q}(s)$. It permutes nine constant points, including four in general position. For example take two points each on two different component lines of a triangle, avoiding their intersection. Hence the projectivity is constant. This proves the descent and its compatibility with the parameter s. The resulting plane form is a Severi–Brauer surface. Once the chosen twist has a local point on some smooth fibre at each rational place, the plane is split by Brauer–Hasse–Noether. In rational plane coordinates $v$ the pencil is then $s=S(v)/T(v)$ with cubic forms S,T over $\mathbf Q$ having no common factor. Indeed the pencil and its parameter descend, or equivalently the invariant rational map to the given parameter line is represented by a coprime rational pair of the same degree.

For $k=0$ the nine triangle lines form three Galois orbits of size three. The stabilizer of the root of index zero fixes l by (12). Thus
$$
       H(S,T)=\mathscr H,\qquad G(S,T)=c F_0F_1F_2                  \tag{13}
$$
with $\mathscr H$ irreducible of degree nine, $F_i$ irreducible cubics, c rational nonzero. Here $F_i$ corresponds to the orbit of the line $(0,i)$. Irreducibility of $\mathscr H$ follows from the three conjugate geometrically integral nodal cubics. If k has a private ramified prime outside the G closure, the translations are transitive on l while fixing each root. Then $G(S,T)$ is one irreducible degree-nine form instead.

## 2. Initial cuts

As before, if some old soluble section excludes $b_H$, the simpler case applies. Otherwise primary.md supplies the necessary test $\mathcal B(b_H,w)=0$, with $\mathcal B$ the lifting form B in that note. Choose accepting old parameters and small balls, and perform the ordinary cuts to
$$
                    U=\langle w,b_H\rangle,\qquad
                    U^*=0\ \text{or}\ \langle b_G\rangle .
$$
The latter possibility requires $g=1$. For it the additional dual detector from commutator.md is available since $J\simeq G$ and $h=\chi$ imply that J and H are different when $g=1$. We use this detector later. Take the old set large enough for $\beta_j$, all named root fields, the norm lifts and the elementary small residue-field bounds. In particular the cuts are carried out where $\beta_j$ is locally trivial. They preserve the zero primary pairing.

If one allowed $\beta_j$ is locally trivial at all the old choices, take that j and $k=0$, and go to §4. Local triviality on the required balls may be ensured by smoothness, or by trivializing the torsor on a local analytic neighborhood. Otherwise use §3.

## 3. Cancelling old failures by one cyclic twist

Let the old set S include the cuts. At each old place choose $k_v\in H^1(\mathbf Q_v,\mathbf F_3)$ mapping to $-\beta_{0,v}$ in $H^1(B)$, possible since the image under $\nu$ is the locally zero class of $b_H$. At the added controls use zero. The sum of the local pairings of $k_v$ against w is zero by the accepting primary test, and against $b_H$ by alternation. For this assertion one can take any global smooth parameter approximating the old choices at the old places (without requiring solubility elsewhere). Lift the 3-torsion class $\beta_0$ through $B[3]$ and adjust to project to $b_H$ up to sign. In the definition of the local corrections it represents $\beta_{0,v}$. To compare with the **specific global lift** of primary.md, see the compatibility argument below.

With these two vanishing functionals, realize the $k_v$'s by an ordinary cyclic character k unramified elsewhere except for one fresh large H-prime $\ell$ splitting D,H and the sign fields, where k is ramified. Indeed in Poitou–Tate for zero old conditions and unramified elsewhere, the relaxed opposite consists of primary classes unramified off S. The only linear relations on this space upon restricting to the kernel of the D and H rotations over the sign field are the span of $w,b_H$. Use a Frobenius there giving the required negative functional at $\ell$, fixing a nonzero ramification value. The class k now exists. Prescribe H of order one at that place. There $\beta_0$ is locally trivial and the dual scalar condition is full, so the twist $\beta_0+k$ is locally trivial as well.

The added H-test preserves U and adds a dual generator y ramified at $\ell$. The class y is independent of k modulo the G rotation over the sign fields. Otherwise ramification there would give $y=a k+b b_G$ on the sign fields, $a\ne0$. If $g\ne1$, the term involving $b_G$ has to vanish by signs. In either case restriction descends this equality to $\mathbf Q$, and $y$ being locally dual Kummer would make one of the allowed $\beta_j$'s locally trivial at all old places. This contradicts the branch assumption.

Consequently one can kill y by a G-test splitting G and k, using Chebotarev. It preserves U and the original dual space by the Euler difference. The prescribed local fibre of $\beta_0+k$ is soluble there, since k is zero and $\beta_0$ locally trivial. At every other unspecified good place take any good scalar parameter. The character k is unramified and hence dual Kummer there. Thus the twisted plane splits and the two pullback polynomials are irreducible of degree nine. Any new bad primes for the chosen plane model can now be fixed with good scalar parameters, without altering the groups.

If $b_G$ remains, apply the one-prime dual detector of commutator.md after fixing the plane. Its H-test is compatible with the twist because the dual condition is full there. This gives dual space $\langle b_G,y_0\rangle$ with nonzero pairing. Use Schinzel as in §5 for the two degree-nine polynomials.


**Compatibility of the old functionals.** For this case one can use directly the two finite tests
$$
             \sum_{v\in S}\operatorname{inv}_v(k_v\cup w_v)=0,\qquad
             \sum_{v\in S}\operatorname{inv}_v(k_v\cup b_{H,v})=0.    \tag{14}
$$
They are independent of the lifts by local duality. If a rational point exists, choose one on a smooth section. On that section both w and $b_H$ satisfy the primary condition everywhere in the branch considered. The global lift through $B[3]$ used above computes the two displayed totals up to a fixed nonzero factor, since $\beta_0$ is locally trivial outside S. Thus (14) is necessary by global Kummer orthogonality and alternation. Conversely these are exactly the two vanishing conditions used in the preceding construction. The second is automatic even for prescribed old choices, since the simple H-root gives zero localization of $b_H$ at every other H-prime, so a global smooth parameter approximating the old choices has $b_H$ in the primary Selmer group. To compare the first with the old formula of primary.md, under the stated degree-three pair Schinzel input first choose a global parameter approximating all those balls with all new H-primes of negative $\chi$-sign by the terminal procedure of result.md. This gives w and $b_H$ in the primary Selmer group on the same section, without requiring a rational point on it. Both formulas now compute the same pairing up to overall sign and fixed degrees, and both have no contributions outside S. Thus the comparison does not assume success of the later degree-nine construction. Alternatively use (14) from the outset.

## 4. Three G factors and two independent rows

Suppose $k=0$. The chosen $\beta_j$ has old local points. The plane splits as above, and we obtain (13). Add any needed bad primes for its rational coordinates with good scalar choices. If the old dual line $b_G$ remains, first use commutator.md to get a private H-prime $\ell_0$ and a new dual character $y_0$ ramified only there and zero at the old places, with nonzero pairing against $b_G$. This test specifies the H-root. In this notation an ordinary cyclic character ramified only at a large prime $\ell$ has conductor $\ell$. Its Frobenius reading elsewhere is a fixed nonzero linear map on $\mathbf F_\ell^\times/\mathbf F_\ell^{\times3}$ by cyclotomic class field theory.

Insert two more large H-primes $\ell_1,\ell_2$, splitting H,D and all the opposite relaxed classes in the sense of commutator.md. Choose each prime also splitting all earlier detectors. At each choose any H-root and require valuation one. They add two dual characters $y_i$, each ramified only at $\ell_i$ with zero localization at every earlier prescribed place, by Poitou–Tate. No primary class is lost. Every $\ell_i$ is chosen split in the sign fields, so has residue field containing $\mu_3$. At each of these sites, **including** $\ell_0$ when present, the two residues of $F_0,F_1$ modulo cubes can be prescribed independently, with s near the specified H-root. This assertion concerns the forms themselves, viewed on any affine chart of the projective plane; a change of representative scales them by a cube.

Here is a proof. Work geometrically on the nodal H member and its normalization. Each of the triangle lines meets this cubic exactly in its three base points (12), with multiplicity one by degree. None is the node. The Galois orbit of $(0,i)$ under the rotation consists of component indices
$$
                    l_0=i,\qquad l_1=i+1+j,\qquad l_2=i+2j
$$
at the three G-roots, by (12). Thus the orders of $F_i$ on the three base points $A_n$ are given by the counts of $l_0,l_1,l_2$. For $j=0$ the two rows for $i=0,1$ are $(2,1,0),(0,2,1)$; for $j=1$ they are $(1,0,2),(2,1,0)$; for $j=2$ they are $(2,1,0),(0,2,1)$. They have rank two modulo three. Trivializing the cubic line bundle by any cube of a linear form changes these orders by multiples of three. Hence the two corresponding rational functions on the normalization are independent modulo cubes over the algebraic closure. For sufficiently large residue fields the same computation holds after reduction. The cover adjoining cube roots of these two functions, with any prescribed nonzero scalar twists, is geometrically integral of degree nine. The Weil bound on its smooth projective model gives points off the bounded exceptional locus. The genus is bounded independently of the large prime by the tame ramification formula, since only the nine base points can ramify. This works whether or not the G-roots split. The resulting local directions lift to order exactly one on H by a transverse variation at a smooth point away from the base. The value of $F_2$ modulo cubes is then forced by $G(S,T)\equiv -T^3$ and c.

By these independent choices make the two rows $y_1,y_2$ on the three prospective G output primes linearly independent. Also make the row $y_0$ zero there if present. More explicitly, for each $F_j$ divide its output by the rational product of prescribed prime powers and the real sign. At the $\ell_i$, all $F_j$ are units, so these adjustments are fixed independent of the residue choices there. The first two entries of the row can be prescribed at will. The three entries sum to zero. Indeed $y_i$ is zero at the other prescribed primes and $-G(s)$ is a cube at $\ell_i$; its other valuations outside the output primes are multiples of three, apart from the prescribed support. Equivalently this is global reciprocity against the torsion boundary. The same conclusion is unaffected by a later H-only harmless sign adjustment. Thus the two intended rows can for example have first two entries $(1,0),(0,1)$, and all entries of the $y_0$-row can be zero. The original $b_G$, when present, is already zero at every G-prime by the existence of a G-root.

## 5. Simultaneous specialization and parity

In both branches use a line $v=v_0+Nv_1$ in the rational plane and the local choices above. At an assigned place where the specified smooth torsor fibre has a point, it has infinitely many local points by smooth local density, so one can avoid the base points. Use the prescribed residue choices at the private places in §4. The directions have open neighborhoods preserving all stated conditions. The fixed-content and Hilbert argument of normic.md §4 now applies to all the factors together. Indeed away from the fixed coordinate exceptions the product has degree eighteen, so an integral vector giving all unit values exists. Choose $v_0$ first, then choose $v_1$ to avoid the finitely many additional divisors of that product at $v_0$ by setting $N=1$. Impose Hilbert irreducibility on the direction, then the harmless H-only sign adjustment using odd degree nine. This adjusts none of the fixed G valuations. After stripping the prescribed contents Schinzel gives the two or four large distinct prime values. Thus the new H-prime has negative cyclotomic sign and is harmless.

Each new G-prime drops the dual local condition by one, and enlarges the primary condition dually. In §3 there is one such prime. The new torsion boundary $[1-a]$, ramified there, forces primary growth by one, leaving the dual unchanged. In §4 there are three such primes. The two independent rows remove precisely $y_1,y_2$ and leave the other dual classes. The primary space therefore grows by exactly one, again given by the independent torsion boundary. In both cases the final spaces are
$$
  U=\langle w,b_H,[1-a]\rangle,\qquad
  U^*=0\ \text{or}\ \langle b_G,y_0\rangle .
$$
In the second case the dual pairing remains nonzero by commutator.md. Its only private contribution is fixed at the selected H-root, and the $F_i$-residue choices there do not alter it. The dual Sha kernel consequently has dimension zero or two.

The plane specialization gives a rational point on the twisted fibre by construction. Its image under $\nu$ makes $b_H$ a primary Kummer class. The other known Kummer line is the torsion boundary. The primary Sha kernel has dimension at most one and must be even by the square-order argument under (E). It is zero. Hence w is Kummer and the original surface has a rational point.

This proves the claimed conditional decision in (10). In particular no secondary pairing of w with an arbitrary extra class is required. The plane is used to construct a specialization with one class already Kummer, while controlling the additional G factors by two scalar readings.
