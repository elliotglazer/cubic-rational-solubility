# C10. The arithmetic parameter on the level-nine geodesic

## Scope and inputs

Work on the nonconstant disk with saturated pure lattice
$$
 C=\langle w_1,w_2,w_3,(w_1+w_2+w_3)/\lambda\rangle,
 \qquad h(w_i,w_j)=\operatorname{diag}(9,3,3)_{ij},
 \qquad \lambda=\zeta-\zeta^2 .
$$
The orthogonal complement is split of signature (1,1). Work away from the finitely many exceptional geometric parameters in the chart and away from extra endomorphisms at the geometric generic point. I use the period identification and ordered generic recovery of notes/h3-geodesic.md §§1–5 and the grid interpretation of notes/h3-symmetric-grid.md §§1–6 as inputs. The JS check of the connection passed, including all 85,626 integral evaluations. This checks the polynomial identities, leaving the period identification as a geometric input. The argument below identifies its arithmetic parameter directly. It uses neither a finiteness assertion on Tate–Shafarevich groups nor a conclusion from a search for points. No assertion of rational solubility for every specialization is made.

## 1. The two grid characters force the exchange

The normalization of the ordered locus in the notes is the Fermat curve
$$
 \mathcal E:\quad d^3=1+t^3 .
$$
Indeed $t$ is recovered generically from $(X,Y)$ in (5) of h3-geodesic. Write $m=1+w+w^{-1}$. Over $\mathbf Q(t)$ the element
$$
 m=-3d(t-1)/(d^2+d(t-1)+(t-1)^2)
$$
generates the cubic extension obtained by adjoining $d$. It is nonconstant in the three conjugates, as seen by comparing the coefficients in the basis $1,d,d^2$. Thus the inversion ambiguity on $w$ causes no further extension. Equation (6) is over $\mathbf Q(\mathcal E)$, with the first set of planes $T_i=0$ defined as a set over this field. Indeed the coefficients in $T_i=y+p q_i+\ell/q_i$ are rational there apart from the three conjugates $q_i$. The second direction is the unique other direction of norm three. The two plane triples can be read geometrically from their grids, by the unique totally ramified point of the cubic pencil in h3-symmetric-grid. Hence the generic ordered chart, birational over the complex numbers by the stated recovery, descends over $\mathbf Q$, as does exchange of its two directions. This argument is on the coarse ordered locus, independent of a choice of equations for a twist of an individual cubic.

Over $K=\mathbf C(\mathcal E)$, the first grid has character line
$$
 [r]=[z],\qquad z=(2-t)/(1+t),\qquad r=z(d/t)^3 .
$$
The three linear forms $T_i$ are distinct, so this is the exact splitting field. The valuation support modulo three of $z$ is the triple $t=2$, since the pole at $t=-1$ is triple. The other direction has ramified grid character at every point over $t=1/2$. To see this use the first chart of h3-symmetric-grid and the polynomial $H(U)$ of §7 of h3-geodesic. At those points $J=t^3(2-t)/(2t-1)$ has a simple pole. The parameter $w$ is a unit distinct on reduction from $1,-1,-2,-1/2$ by the formula for $X=R(t)^2$, which is finite nonzero there. Thus the valuations of the four coefficients of $H$ in ascending powers of $U$ are
$$
                   (0,-1,-1,0).
$$
Its three roots $x_i^2$ have respective valuations $-1,0,1$, by the Newton polygon. Adjoining any of the quadratic signs here changes these valuations by a ramification factor prime to three. For any two different indices, $x_i/x_j$ consequently has nonzero valuation modulo three in that extended local field. One may first adjoin the first grid character, which is unramified here. In the notation of §2 of h3-symmetric-grid the normalized first row parameters are
$$
  A\zeta^i+A^{-1}\zeta^{-i},\qquad A^3=x_1/x_2 .
$$
Local inertia necessarily cycles these three labels, since Fourier inversion recovers $A$ and the normalized common sign has order at most two. This is exactly a nonzero displacement of the second grid. Indeed the grid in §4 has the three rows of index zero in the three charts. In the stabilizer of the first grid the rotations have $v_1+v_2+v_3=0$, so the three differences $v_1-v_2,v_2-v_3,v_3-v_1$ agree. The common difference is the displacement on that grid. Equivalently, for this local argument one may pass to the three-part of inertia first. The ordered stabilizer has order 108 with three-Sylow $H_3$, and the subgroup stabilizing the first of the three first-grid labels is its rotation subgroup of order nine.

It follows that exchange is nonidentity and sends $t=1/2$ into $t=2$. On the homogeneous Fermat model $(1:t:-d)$, the only rational involutions are the three coordinate transpositions. For detail, take a rational flex as origin. The only origin-fixing involution is inversion, and a translation cannot have order two since the rational group has order three. Rank zero follows from the descent for $c=1$ in paper/cmaxesell.tex, and the good reductions modulo 5 and 7 have 6 and 9 points. Reduction away from the torsion prime thus bounds the torsion order by three (also exclude 5 using 7 and 7 using 5). The three transpositions exhaust inversion followed by a rational translation. Only the first transposition has the required action at $t=1/2$, because there $d^3=9/8$. Thus exchange and the rational quotient are
$$
 \iota(t,d)=(1/t,d/t),\qquad
 u=\frac d{1+t},\quad D=\frac{3(t-1)}{1+t},\quad
 D^2=-3(1-4u^3),\quad z=\frac{1-D}2 .
$$
The inverse formulas are $t=(3+D)/(3-D),\ d=6u/(3-D)$. The second grid line is $[1-z]$. In particular the two lines are independent over the geometric generic field, by their disjoint valuation supports.

## 2. Comparison with the mixed elliptic amplitude

In paper/cmaxesell.tex write $X_0^3=s_0/27$, using $X_0$ to avoid the coordinate $X$ of the connection. Choose the ordering so that $X_0^\iota=1/X_0$. Set $D'=\lambda(X_0-1)/(X_0+1)$, $q'=(X_0+1)^3/(1+X_0^3)$, $P'=(1-D')/(1+D')$. We claim that up to order
$$
 D'=D,\qquad q'=\frac1{1-3u^3},\qquad P'=\frac{2-t}{2t-1}.
$$

Here are the field and degree details of the comparison. Work first over the generic complex function field of the unordered curve. At a general point an automorphism of the marked surface acting as scalar on the non-CM mixed part can be divided by that scalar deck unit (including projective sign). The remaining action on the discriminant must be trivial. In row III the first column then excludes exchange and forces $\xi_2=\xi_3=1$, and the last diagonal forces $\xi_1=1$. The scalar statement follows since the mixed ppav up to isogeny is the square of a non-CM elliptic curve and the deck centralizer is the quadratic field. Thus there is no generic ambiguity on markings from a projective surface automorphism. In particular the finite markings and relative characters can be read by monodromy, or by descent of the unique surface isomorphisms over the generic field. Using a split ambient space here is unnecessary for monodromy.

Apply the three-torsion and tangent calculations of cmaxesell.tex and cmaxesnine.tex Proposition cmaxesnine:parameter (i),(ii) over the unordered function field with orientation double cover $K$. For clarity, these steps use characteristic zero with $\zeta$ present, and have the following interpretation. The common scalar twist normalizes the mixed determinant to the permutation sign. The volume endomorphism therefore defines the two elliptic quotients over $K$ and exchanges them over the other coset. The two lower unipotent characters in cmaxesell:matrix coincide modulo three by $s\in\lambda^2\mathcal O$. Hence $[s_0]=0$ from cmaxesell:psi, giving an $X_0$ in $K$, with inversion under the other coset after multiplying by a constant cube root. The same matrix gives the line $[q']$ for $\alpha$. Taking the *difference* of the two tangent readings after adjoining $\sqrt[3]{q'}$ gives the line $[P']$ for $\psi$, by the identity for $f l^3$ in cmaxesnine:parameter. Descent from the latter cubic extension uses that $\psi$ is anti-invariant and $\alpha$ invariant. These steps do not use the subsequent local number-field arguments. To see the independence hypothesis directly, on the plane of reductions put $U=\langle \bar w_1,(\bar w_2-\bar w_3)/2\rangle$. In this basis the displacement of $(w_1+w_2+w_3)/\lambda$ is proportional to $(\alpha,-\psi)$, by expanding the three scalar characters. The upper of the mark annihilates this displacement by the order-three norm equation, as in notes/h3-mixed-terminal.md §1. The two grids have independent labels, so their displacement variables span the two-dimensional quotient of $H_3$. The action in paper/definitepair.tex on the remaining middle vector modulo the plane is faithful on that quotient by the two off-diagonal maps. Thus the upper is the skew map, and the grid labels are $\psi+\alpha,\psi-\alpha$ up to a simultaneous scalar and ordering. This also verifies independence of $\alpha,\psi$. Consequently the two Kummer lines are precisely
$$
 [q'/P']=[(1-D')/2],\qquad [q'P']=[(1+D')/2].
$$
Interchanging signs of generators of the two independent lines permutes this unordered pair.

There is a direct bound $\deg D'\le3$. For a given unordered, mutually dual pair of degree-three isogenies, the principally polarized $W^\circ$ with deck action is determined. It is the quotient of the product by the graph on two-torsion (cmaxesdeep.tex), with the degree-three isogeny and its negative dual as the off-diagonal entries of $\lambda$. Changing sign is conjugation by negating one factor. The original lattice $K_W$ in $W$ is also determined. After exactly the enlargement in cmaxesell.tex, its image modulo $\lambda$ in the unimodular mixed lattice is the line of norm $+1$ modulo three, since opposite gluing to $v=(w_2-w_3)/2$ gives the coefficient $-1/2\equiv1$ after division by three. In the split binary plane over $\mathbf F_3$ this is the unique line with that norm. Away from three there is no change, and the form must be rescaled by three on the original lattice.

The possible gluings to the fixed ordered pure lattice number at most 18. Indeed the automorphism group of the mixed discriminant with matrix $\operatorname{diag}(1/3,-1/9)$ over $\mathcal O/3\oplus\mathcal O/9$ has order 972. Write the automorphism matrix as
$$
 \begin{pmatrix}a&b\\3c&e\end{pmatrix}.
$$
There are six possibilities for the unit $a\bmod3$, nine for $c\bmod3$, and 18 for $e\bmod9$ with $Ne=1+3Nc\bmod9$. The norm on the 54 units modulo nine has image the three units congruent to one modulo three, as can be checked on rational units. The equation $a\bar b=c\bar e\bmod3$ then determines $b$ uniquely and gives $Nb=Nc\bmod3$, as required. The 54 diagonal pure unit actions with common residue act freely on the possible anti-isometries. Faithfulness is the first-column and last-diagonal test above. Torelli for the cyclic cubic gives the asserted bound on ordered geometric surfaces for each unordered pair. The rational coordinate $s_0+729/s_0$ specifies the pair by the tangent normal form, and has degree $2\cdot3\deg D'$ on $\mathcal E$, establishing the bound.

Finally put $f=(1-D')/2$ and arrange that its Kummer line is $[z]$. The valuation supports of $f,1-f$ modulo three are the respective disjoint triples $t=2,1/2$. Their poles coincide, hence all have order divisible by three. They each have degree at most three, forcing simple zeros exactly on the corresponding triples and one common triple pole. Therefore
$$
 \frac{f}{1-f}=c\frac{z}{1-z}.
$$
Exchange inverts both ratios, giving $c^2=1$. For $c=-1$ the poles of $f$ would lie above $t=1$, a fibre of three distinct points. This is impossible. Hence $f=z$, proving the comparison. The argument in particular pins down the rational parameter of cmaxesnine:thin on the geometric family, without the cube ambiguity in the choice of an auxiliary elliptic model. It gives no assertion about arbitrary twists of a geometrically exceptional cubic.

## 3. Tests

The small standard-library Python file independent.py verifies the sparse changes from the $T_i$ equation by exact traces in $\mathbf Q[q]/(q^3-r)$. Its first test covers five independent choices of $m,r$, and in each case an interpolating simplex for every ternary cubic coefficient. These sample computations helped check the normalization of (6).

The second test in independent.py is an exact identity check. Clear $m^3 r^6(r+1)^3$. Each $e,M,T$ has numerator degree in $(m,r,q)$ bounded respectively by $(1,1,2),(2,1,2),(1,2,2)$ over denominators $r,r,mr(r+1)$, with $q^3=r$. A summand of the cubic expression contains at most three $T$'s and at most three $e,M$'s. Its degree in $m$ after clearing is at most eight by the types $eMM,eeM$. Its $r$-degree is at most $3+6+4=13$ since at most four powers of $r$ come from the reductions of $q$. The norm term multiplied by $c$, the quadratic and the sparse side all satisfy the same bounds. Thus a 9 by 14 grid of positive integer $m,r$ and 20 ternary evaluations with nonnegative coordinate sum at most three suffice. This passed with exact fractions.

## 4. An exact test at every prime dividing the numerator

This part needs only the explicit family in (6), and the elementary coordinate identification in §1 to read it over the rational base. Write
$$
 u=A/B,\quad \gcd(A,B)=1,\quad Z=1-3u^3,\quad N=B^3-3A^3.
$$
For every rational prime $p\ge 5$ with $p\mid N$, the ordered parameter has a rational local branch near $t=2$. For the cubic (6) at this parameter,
$$
 X(\mathbf Q_p)\ne\varnothing
 \quad\Longleftrightarrow\quad
 \left(3\mid v_p(N)\right)
 \quad\text{or}\quad p\equiv 2\pmod3
 \quad\text{or}\quad 4p=i^2+2187j^2\quad(i,j\in\mathbf Z).
 \tag{7}
$$
Here and below the explicit model is taken on the open set where (6) is defined and gives the surface. For a model identified only after a prime-to-three extension, the obstruction direction still holds by the last paragraph below. At parameters with trivial geometric automorphism group the unique isomorphism descends automatically.

**Proof of the local calculation.** Choose $D^2=1-4Z$ with $D\equiv1\bmod p$, so $t\equiv2$ and $d\equiv3u$, with $d^3\equiv9$. Since $r=z(d/t)^3$ and $z(1-z)=Z$, put $h=v_p(r)=v_p(N)>0$. Write
$$
 C=rc=r(m+1)-m^3(r+1)^2/27,\quad s=m-3,\quad j=2m+3,\quad k=m+3.
$$
The residue of $m$ is $-3d/(d^2+d+1)=-3d(d-1)/8$, a unit. Thus $C\equiv-m^3/27$ is a unit. The only possible vanishing of $s$ occurs for $d=-1$, i.e. at $p=5$.

In (6) set $o=r b$, so the part in $a,b$ alone is
$$
 F_0=a^3+3Cab^2-Cmk(r-1)b^3/9 .
$$
Modulo $p$ and up to a nonzero factor it is
$$
 L^3-m L b^2-m(m+3)b^3/9,\qquad L=3a/m .
$$
Its roots at $b=1$ are $L=e+e^2$, $e^3=m/3$. If $m/3$ is a noncube then this binary form is irreducible, since a rational $L$ would give $e$ degree at most two. If it is a cube the form has a simple root for $m\ne3$ by its discriminant $-m^2(m-3)^2/3$; at $m=3$ the root 2 is simple as well. Hensel lifting with $x=y=0$ gives a local point. This includes all inert primes under consideration.

Suppose now $m/3$ is a noncube. Use effective coordinate valuations
$$
 v(a),\quad v(b),\quad v(x)-h/3,\quad v(y)-2h/3 .
$$
Each monomial of (6) has valuation at least the sum of its effective coordinate valuations, counted with multiplicity. In detail, beyond $F_0$ the terms with equality possible are
$$
 \frac{C s^2}{9r}x^3,
 \qquad\frac{C s^2(-mjk r-27 C)}{9r^2}y^3,
 \qquad\frac{C}{r}\left(-3s a-\frac{2m^2s(r-1)}3 b\right)xy .
$$
The other terms are scalar multiples by integral coefficients of $ay^2/r,xb^2,xy^2/r,b^2 y,by^2/r$, all with strictly larger coefficient valuation than the bound. If $3\nmid h$ the minimum is attained on exactly one of the three blocks $(a,b),x,y$, and after scaling only its leading form survives. Each block is anisotropic. This proves impossibility.

If $h=3l$, substitute $x=p^l X_1,y=p^{2l}Y_1$. The reduction is
$$
 \bar F_0+u_1X_1^3+u_2Y_1^3+\ell(a,b)X_1Y_1
$$
with $u_1u_2\ne0$. If $u_1/u_2$ is a cube, take $a=b=0$ and cancel the two nonzero cubes, a smooth solution. Otherwise Chevalley–Warning supplies a nonzero zero. At a singular point the last two derivatives force $u_1 X_1^3=u_2Y_1^3$, so both coordinates would vanish, contradicting anisotropy of $\bar F_0$. Thus in all cases there is a smooth residue point and Hensel lifting applies.

The obstruction is unchanged in an extension of degree prime to three whenever the indicated branch and surface are defined, because the ramification index preserves $3\nmid h$ and the residue degree preserves irreducibility of the binary cubic. Over the *function field* of the ordered Fermat curve, the valuation at $t=2$ has $h=1$ and residue field $\mathbf Q(\sqrt[3]9)$. Here $m/3$ is a noncube already by reduction modulo 61 at $d=16$, where $16^3\equiv9$ and $(m/3)^{20}\ne1$. The same valuation proof works in characteristic zero. This excludes a generic section even after a finite base extension of degree prime to three (one completed factor has degree prime to three). It does not exclude rational points at specializations which pass the local tests.

## 5. The constant cyclic extension behind (7)

Put $E=\mathbf Q(\zeta)$, $a_0=\sqrt[3]3$, $K_0=E(a_0)$, and
$$
 h_0=3-2a_0=a_0(a_0^2-2),\quad L_0=K_0(\sqrt[3]{h_0}).
$$
For $p\equiv1\bmod3$ dividing $N$, the residue of $3$ is a cube, so $p$ splits completely in $K_0$. At a prime with $d\equiv a_0^2$ the inverse of the class $[m/3]$ is $[h_0]$: use $(a_0-1)^2=(a_0^2-2)(a_0+1)$, giving
$$
 \frac m3=-\frac{a_0^2(a_0-1)^3}{8(a_0^2-2)}
 \quad\text{in the residue field}.
$$
The required cube test is precisely splitting in $L_0$.

In fact $L_0/E$ is cyclic of degree nine and complex conjugation acts by inversion. Indeed $N_{K_0/E}h_0=3$, a noncube in $E$. For $\tau(a_0)=\zeta a_0$ the element
$$
       b_0=1+a_0-\zeta^2 a_0^2/\lambda
$$
satisfies $b_0^3=\tau(h_0)/h_0$ and $N_{K_0/E}b_0=\zeta$ by expansion. Thus the lift of $\tau$ multiplying the cube root of $h_0$ by $b_0$ has order nine. Complex conjugation, using real choices of the roots, acts by an order-two automorphism inducing inversion on the cubic quotient, hence by inversion on the cyclic group. The extension is unramified outside three by the defining equations and norm.

Its conductor divides $27\mathcal O$ by local norms. The ninth powers of $1+3\mathcal O_3$ are exactly $1+27\mathcal O_3$, by the logarithm, and ninth powers are norms. By [Artin reciprocity and the conductor criterion, §§22.3 and 22.5](https://math.mit.edu/classes/18.785/2019fa/LectureNotes22.pdf#page=9) the Artin map is onto and factors through the ray class group modulo 27. Conjugation acts by inversion, so rational ideals prime to three map trivially. As $\mathcal O=\mathbf Z[\zeta]$ is principal, this gives the quotient
$$
 (\mathcal O/27)^\times/\big(\mathcal O^\times(\mathbf Z/27)^\times\big),
 \qquad\text{of order}\quad\frac{486\cdot2}{6\cdot18}=9 .
$$
The quotient therefore maps isomorphically onto the Galois group. The conductor cannot be smaller: for the preceding power $\lambda^5$ the analogous quotient has order three. This also identifies the ring class field of conductor 27. A split prime above $p$ maps trivially exactly when its generator can be multiplied by a unit to be rational modulo 27. Write that generator $(i+27j\sqrt{-3})/2$. Its norm gives the condition $4p=i^2+2187j^2$. Conversely the equation forces $i,j$ of the same parity and gives just such a generator, proving (7). In particular the first admissible split prime of nontriple order is 547, with $4\cdot547=1+2187$.

## 6. A simultaneous norm equation over a fixed cubic field

For the rational parameter $u=A/B$, all tests (7) together are equivalent to
$$
 B-Aa_0\in N_{L_0/K_0}(L_0^\times).                 \tag{8}
$$
Indeed the absolute norm down to $E$ of this element is $N$. For a split rational prime dividing $N$, each prime of $E$ has exactly one factor in $K_0$ with $B-Aa_0$ divisible, with valuation $v_p(N)$. All other factors see a unit. Thus the unramified local norm tests for $L_0/K_0$ at these places are exactly (7). Inert rational primes, including two, split completely over $E$ in $L_0$ since conjugation fixes their ideals and acts by inversion. Units away from three present no condition at an unramified extension. There is only one prime of $K_0$ over three by total ramification of $K_0/E$ there, so global reciprocity gives the last local norm automatically. Apply the [cyclic Hasse norm theorem, Milne VIII, Theorem 3.1](https://jmilne.org/math/CourseNotes/CFTc.pdf#page=243). Equivalently the norm $N$ itself must be a norm in $L_0/E$, by the same local argument. Using the numerator here is essential, since the denominator of $Z=N/B^3$ can meet primes with Frobenius of order nine.

Put $F_0=\mathbf Q(a_0)$ and $M_0=F_0(\sqrt[3]{h_0})$ using real radicals. Equation (8) is also equivalent to the explicit equation
$$
 X^3+h_0Y^3+h_0^2W^3-3h_0XYW=B-Aa_0,
 \qquad X,Y,W\in F_0.                                  \tag{9}
$$
Indeed a norm witness in $L_0$ gives by norm to $M_0$ a witness for the square of the right side. The cube is already a norm of the scalar, so division suffices. The converse follows by base change. This is a single equation for all the split-prime conditions and uses constants independent of the surface. The remaining question is whether the norm witness, possibly together with the local constraints at three and the other places from cmaxesnine and cmaxesdeep, can be used on the actual surface. No such implication has yet been proved.

## 7. Explicit model over the rational parameter

The coefficients in compact.py are integers in $u$ of degree at most ten. They define a cubic $G_u(X,Y,R,W)$, with keys the exponent vectors in that order. Put
$$
 v=u^3,\quad Z=1-3v,\quad D^2=12v-3,\quad z=(1-D)/2,\quad K=2-z,
 \quad n=D/(3u),\quad B_0=1+n+n^2,\quad q_0=\frac{1-n}{B_0t^2z}.
$$
For $t,d$ as in §1, put $m=-3n/B_0$, $r=27vz/K^3$, $c=(m+1)/J$. Writing $F$ for (6), the identity is
$$
 G_u=\frac{(1-n)z}{q_0^3u^2 Z} F(a,x,y,o),
$$
where
$$
 \begin{aligned}
 a&=u q_0(1-z)(X+D Y),&
 x&=\frac{u}{(1+n)t}(X-D Y),&
 y&=\frac{R}{3(1-n^2)},\\
 o&=\frac{9u(1+2v+3v n^3)}{2K^3(1-n^3)}R
             +\frac{27uv(1-v)}{K^3}W .
 \end{aligned}
$$
This is invertible on the specified open locus. In particular the formula produces an ordinary cubic over $\mathbf Q$ for every rational parameter there. A conceptual way of finding the descent is to note that exchange on (6) has the transformation
$$
 (a,x,y,o)\longmapsto
 (\bar c x,a/c,y,t^3(o+m^2(r-1)y/j)),\qquad
 \bar c=-s(m+1)/(jc).
$$
Indeed $\bar m=-3m/j$, $\bar r-1=-t^3(r-1)$, $\bar r/r=t^6/J$. The substitution multiplies $F$ by $\bar c\bar s^2/(9c^3)$. The two terms involving $X\pm DY$ realize this exchange, and $o+m^2(r-1)y/(2j)$ transforms by multiplication by $t^3$.

The exact test in certify.py evaluates all 20 coefficients for 160 distinct integer values $2\le u\le161$ in the quadratic algebra over $\mathbf Q$. The following bounds make this an identity test. Give $u,D$ weights $2,3$, so reducing by $D^2=12u^3-3$ does not increase degree. Numerator and denominator degrees for $m,r,c$ are at most $(6,6),(9,9),(18,18)$. In the coordinate change the respective bounds for $a,x,y,o$ are $(19,15),(10,6),(4,6),(23,18)$, and for the outside multiplier $(51,45)$. These follow on clearing $B_0$ with denominator $(3u)^2$ and $1-n^3$ with denominator $(3u)^3$. In (6) use $m^3(r+1/r)-9m^2-36m-27=-mjk-27c$. A common denominator for the expression uses the denominators of $m,c$ to powers five and two, those of $a,x,y,o$ cubed, and the denominator of $r$ times the square of its numerator, in addition to the outside multiplier. Its weight is at most $228+45=273$. By homogenizing to those degree bounds, the numerator weight is at most $273+3\cdot5+6=294$ (and $G_u$ adds at most 20 to the common denominator weight). After reduction the two ordinary polynomials to compare therefore have degrees at most 147. All 160 checks passed. The modular scripts mixed.py, exchange.py and descent.py are exploratory derivations only.

## 8. An independent norm condition at every prime of the numerator of u

Let $\rho^3-3\rho+1=0$, so $H=\mathbf Q(\rho)=\mathbf Q(\zeta_9)^+$ by the triple-angle identity. Make the change $X=P-Q/2,\ Y=Q/2$ in $G_u$. The resulting polynomial is integral, including at two. At $u=0$ it equals
$$
 \begin{aligned}
 F_{00}&=P^3-3P^2Q+Q^3+3(P^2-PQ+Q^2)R-3R^3\\
 &=N_{H/\mathbf Q}\left(P-(1-\rho)Q+(\rho^2-1)R\right).
 \end{aligned}
$$
Both statements follow by expanding compact.py. Put $U=P-(1-\rho)Q+(\rho^2-1)R$. The power basis has discriminant 81, and the displayed change to it is unimodular. Write
$$
                  G_u=N(U)+uG_1+u^3 G_3(u),
$$
where the last two forms are integral and $G_1(0,0,0,1)=-1$ in the changed coordinates.

At a prime $p\ne3$ with $h=v_p(u)>0$ there is a local point **if and only if**
$$
                 3\mid h \quad\text{or}\quad p\equiv\pm1\pmod9 .
$$
Indeed the latter congruence is complete splitting, so the norm in reduction is a product of three independent linear forms and has smooth zeros. Otherwise the reduction is a field norm, nonzero on every nonzero vector. In a primitive solution $W$ is then a unit, $P,Q,R$ vanish in reduction, and $G_1$ is a unit. Necessarily $v_p N(U)=h$, a multiple of three. Conversely for $h=3l$ write $U=p^l U_1$ and $W=1$. After division by $p^h$, the reduction is $N(U_1)=u/p^h$. This has a smooth solution by surjectivity of the finite-field norm and separability. All smooth solutions lift.

At three with $h=v_3(u)>0$, the exact condition is
$$
                           u/3^h\equiv\pm1\pmod9.
$$
Indeed $\pi=1+\rho$ satisfies $\pi^3-3\pi^2+3=0$, an Eisenstein polynomial. Write $U=L+M\pi+R\pi^2$ where $L=P-2Q$, $M=Q-2R$. Then $v_3 N(U)=\min(3v_3L,3v_3M+1,3v_3R+2)$. For a unit $U$, its norm is $L^3\bmod9$, since the only other surviving terms are $3L^2M-3M^3$, zero modulo nine. Dividing out powers of $\pi$, of norm $-3$, shows that the unit part of any nonzero norm is $\pm1\bmod9$. Moreover for $3\mid L$ the first coefficient of the deformation satisfies
$$
 G_1\equiv-73R^3+42R^2W-21RW^2-W^3
              \equiv-(R+W)^3\pmod9 .
$$
For verification the terms of $G_1$ involving $M$ have coefficients divisible by nine, and those involving $L$ other than $-L^3$ have coefficients divisible by three. A primitive solution has $3\mid L$ by reduction. If $3\mid R+W$, the norm valuation is at least $h+2\ge3$, so all four coordinates would be divisible by three. Thus $R+W$ is a unit, and comparison modulo nine after division by $3^h$ gives the necessity.

Conversely set $U=\pi^h e$ with rational three-adic scalar $e$, and $W=1-R$. After division by $3^h$, the equation is $(-1)^h e^3-u/3^h+9g(e)=0$ with $g$ integral. Choose $e_0=\pm1$ to solve modulo nine, substitute $e=e_0+3j$ and divide by nine. The result is linear with unit slope modulo three, so Hensel applies. In particular for primitive $A,B$ with $3\mid A$, all these tests force $B\equiv\pm1\bmod9$. The unit part of $A$ already has that property by the split-prime tests for $H$.

## 9. Full local classification for the explicit rational model

**Theorem.** Suppose $u=A/B\in\mathbf Q$ is nonzero in lowest terms, on the open smooth locus of §7. The cubic $G_u$ has a point over every completion of $\mathbf Q$ if and only if all three conditions hold.

1. Each prime $p\ne3$ with $3\nmid v_p(A)$ satisfies $p\equiv\pm1\bmod9$.
2. If $3\mid A$, then $B\equiv\pm1\bmod9$.
3. Each prime $p\equiv1\bmod3$ with $3\nmid v_p(B^3-3A^3)$ has $4p=i^2+2187j^2$ for integers $i,j$.

Equivalently (1) says that $A$ is a norm from $H=\mathbf Q(\zeta_9)^+$, and (3) is the fixed-field norm equation (9). To see the equivalence for (1), use the unramified local norm tests outside three and the last place by reciprocity, as in §6.

**Proof.** Sections 4–8 give the exact tests at all primes of $A$, and at primes $p\ge5$ of $B^3-3A^3$. For the latter comparison choose the local branch $D\equiv1$, so the isomorphism of §7 is over $\mathbf Q_p$. A real projective point exists by odd degree. Here are the remaining places.

*Primes $p\ge5$ at units.* Assume $uZ\ne0$ in the residue field. If $D^2=12u^3-3$ vanishes, $(0,0,0,1)$ is a residue point with $X$-derivative $27u/8\ne0$. Otherwise use the binary part at $R=W=0$, written over a splitting field as
$$
 g(X+D Y)^3+g'(X-D Y)^3,
 \quad g=(u-D/3)(1+D)^2/4,\quad g'=g|_{D\mapsto-D}.
$$
The terms of degree two in $X,Y$ are $3Z(X^2-D^2Y^2)R$. If a linear combination of the four partial derivatives with coefficients $(x,y,r,w)$ vanishes, restriction to $R=W=0$ forces $r=0,\ g(x+D y)=g'(x-D y)=0$. The coefficients of $XR,YR$ then force
$$
 x=-2u(1-u^3)w/Z,\qquad y=4u^4 w/Z.
$$
If $gg'\ne0$ the combination is trivial. Otherwise choose the sign with $D=3u$ and $g=0$. We have $1+3u^2-4u^3=0$ and $x-Dy=0$, forcing $w=0$ unless $1-u^3+6u^4=0$. This exceptional system is impossible. The first polynomial is $(1-u)(4u^2+u+1)$, and $u=1$ fails the other. On the quadratic root the second expression is $3(13+9u)/32$, forcing $p\mid640$ by substitution. For $p=5$ the resulting root has $Z=0$, already excluded.

Thus the four partials are independent. Chevalley–Warning gives a nonzero zero. A singular rational zero can be moved to $(1,0,0,0)$, after which the equation is $x_0 Q(x_1,x_2,x_3)+C(x_1,x_2,x_3)$. Independence gives $Q\ne0$, so one can choose arguments where $Q\ne0$ and solve for $x_0$, giving a smooth point. Hensel lifting completes the argument.

*Two at units.* Set $Y=W=0,R=1$, and divide the binary evaluation by two. This gives the integral polynomial
$$
 ((1-u-4v+6uv)X^3+3(1-3v)X^2+6uX-3-u)/2,
 \qquad v=u^3.
$$
For $u\equiv1\bmod4$ use the residue root 0 and for $u\equiv3\bmod4$ use 1. Both are simple.

*Three at units.* For $u\equiv1\bmod3$, $G_u(1,0,-1,0)=1+6u+5v+6uv\equiv0\bmod9$ and the $X$-derivative divided by three is a unit. Replace $X$ by $1+3x$ and divide by nine to get a linear polynomial with unit slope modulo three. For $u\equiv-1\bmod3$, $G_u(1,Y,0,0)/3$ is integral and reduces to a constant plus $Y+Y^3$, which takes every value on the residue field and has derivative one there.

*Denominator primes.* Put $e=1/u$ and
$$
 P_e=eG_u(eX,e^3Y,R,e^3W).
$$
This is integral in $e$. For $e=0,W=0$ it specializes to
$$
 6X^3-72X^2Y-9X^2R+72YR^2-R^3.
$$
For $p\ge5$ use $(X,Y,R)=(0,1/72,1)$ with $Y$-derivative 72, and for two use $(1,0,0)$ with odd $R$-derivative.

For three set $Q_e(X,H,T,W)=P_e(X,H/3+W/4,T-2W,W)$. When $e=9b$ with $b$ integral, the polynomial
$$
 Q_{9b}(X,H,0,w/9)/3
  \equiv 2X^3+X^2H+bH(H+w)^2\pmod3
$$
is integral at three. Use $(X,H,w)=(1,1,-1)$, with $X$-derivative two. For $e=3b$ with $b$ a unit, the polynomial
$$
 Q_{3b}(0,1,b,w/3)/3
$$
is integral at three and reduces to a constant plus $-bw$. These coefficient identities can be checked by direct expansion, or by local_cert.py. In the second identity subtract $(b-b^3)/3$ from the constant before comparing integral polynomials. The degree in $b$ is at most 13 by the displayed substitutions, so the script uses 15 exact samples and reconstructs the rational polynomial coefficients before testing their three-adic reductions. Both lifts passed. This completes the proof.

The theorem concerns local points. A Brauer–Manin family, a global rational point and an effective decision on the passing specializations remain logically distinct questions.

## 10. A limit on solving the cubic by generic norm witnesses

**Proposition.** Take independent variables $u,B$, put $A=uB$, and consider the explicit cubic over $\mathbf Q(u,B)$. It still has index three over the function field of the product of the two generic norm varieties
$$
       N_{H/\mathbf Q}(s)=A,\qquad
       N_{M_0/F_0}(t)=B-Aa_0,
$$
where the second is regarded as a variety over the base by restriction of scalars. One may equally fix $B=1$. This rules out a uniform rational expression in the two norm witnesses producing even a zero-cycle of degree prime to three.

**Proof.** Extend constants to $K_0=\mathbf Q(\zeta,\sqrt[3]3)$, and work over $k=K_0(u,B,D)$. At $u=0$ the quadratic parameter $D$ admits the branch reducing to $\lambda$. The residue field $K_0(B)$ does not contain $H$, since $K_0/\mathbf Q$ has group $S_3$ and $H/\mathbf Q$ is cyclic cubic. Therefore the norm at the start of §8 remains anisotropic. In any finite extension of degree prime to three, take a completed factor of degree prime to three. Its residue degree and ramification index are both prime to three, so the same comparison of $v(N(U))$ to $v(u)$ excludes a point. Intersecting a rational projective line with the cubic supplies a zero-cycle of degree three. Hence the index is three.

The geometric monodromy contains the scalar rotation $I$ in the notation of paper/definitepair.tex. One verification uses §1 and the explicit line labels in C26/result.md. Over $\mathbf C(u,D)$ the group is inside $H_3$, with two independent grid characters because $[z],[1-z]$ have disjoint nonempty valuation supports. The grid characters are restrictions of the two homomorphisms on $H_3$, so the group surjects onto its abelianization and is the whole Heisenberg group. Alternatively, without using the exchange interpretation, the cyclic coordinate permutation arises from $\sqrt[3]z$, and inertia at $t=1/2$ yields a sum-zero rotation with nonzero difference between two labels as in §1. Their commutator is a nontrivial scalar. The scalar has no fixed vector on the rational root space. Consequently the Galois-invariant geometric Picard group is generated by the hyperplane class, which is primitive by intersection with a line and is defined over $k$. This remains true after adjoining function fields of geometrically integral varieties, since the field extensions are regular and all geometric divisor classes are generated by the lines. Therefore $\operatorname{Br} k\to\operatorname{Br} k(X)$ is injective, and likewise over the successive fields below, by the Picard–Brauer sequence.

Use [Colliot-Thélène, Proposition 3.1, Theorem 4.1 and proof of Theorem 5.1](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/hyderabad310305cor1oct2014.pdf#page=4). For completeness, over a current field $k'$, adjoining the function field of a nontrivial Severi–Brauer surface $S$ preserves index three. Otherwise there is an integral proper correspondence $Z'$ dominating $S$ with degree prime to three and mapping to $X$, obtained by taking a closed point of prime-to-three degree over $k'(S)$ and closing it up. Rost's degree formula modulo three for both maps forces $Z'\to X$ also to have degree prime to three, since $\eta_3(S)=1$. The nonzero Brauer class of $S$ then stays nonzero on $k'(Z')$ by the preceding injection and corestriction, contradicting its splitting over $k'(S)$. The split case preserves index by specialization or the same argument with a rational parameter.

Over $k$ the norm varieties reduce to four ordinary cyclic cubic norm equations, since $F_0$ has its three embeddings there and each extension for the second equation is $L_0/K_0$. Adjoin, in succession, the function fields of the corresponding cyclic-algebra Severi–Brauer surfaces. Over the resulting field every norm equation has a solution: the cyclic algebra is split exactly when its parameter is a norm. To recall the latter implication, in a simple three-dimensional representation identify the vector space with the embedded cubic field by a rank-one basis over that field. The cyclic generator must act as a coefficient times the field automorphism. Cubing gives the parameter as the norm of that coefficient. All norm varieties then have dense points by translation and the dominant parametrization $x\mapsto x/\tau(x)$ of the norm-one torus. If a prime-to-three point existed over their product function field, spread its coordinates and finite field over a dense open of the product, shrinking to a finite étale cover of degree prime to three. Specializing at one of these dense points would give a zero-cycle of degree prime to three on $X$ over the final field. This contradicts index preservation.

The argument works for any further finite collection of cubic cyclic norm equations over this same field. It concerns arbitrary algebraic witnesses, without any arithmetic choices of generators or primes. At number-field specializations one may still try to select witnesses with extra arithmetic properties, or to use Selmer and parity information invisible in this generic argument.

## 11. Correction to the dyadic proposition and a global parity barrier

Here $u$ denotes the rational parameter called $t$ in paper/cmaxesnine.tex. Assume the residual parameter of cmaxesnine:thin, after also discarding the cases covered by cmaxes:inert and cmaxesdeep:main. In particular use
$$
 D^2=-3(1-4u^3),\quad q=1/(1-3u^3),\quad
 P=(1-D)/(1+D),\quad X=(\lambda+D)/(\lambda-D).
$$
Let $\chi$ be the sign of $\lambda=\sqrt{-3}$ and $\sigma$ the sign of $D$. At every $p\equiv2\bmod3$ assume $\sigma$ is unramified and $3\mid v_p(q)$. Unramifiedness at two is slightly stronger than even valuation alone and follows on deleting cmaxes:inert, since on inertia the first-kernel determinant of the pure pair is $\sigma$. At three assume $\sigma=\chi$. This is automatic if $v_3(u)>0$ and follows otherwise on deleting the deep case.

**Dyadic check.** For $v_2(u)=0$, $D\in\mathbf Q_2$ and
$$
 (\lambda+D)(\lambda-D)=-12u^3 .
$$
Both factors have valuation one, since they are conjugate up to sign and the product has valuation two. Thus $v_2(X)=0$, even though $h=-v_2(q)>0$. Also $1+X=2\lambda/(\lambda-D)$ is a unit, and $1+X^3=(1+X)^3/q$ has valuation $h$. The $j$-invariants for $s_0=27X^{\pm3}$ are integral. This invalidates the multiplicative-reduction step in cmaxesnine:dyadic. At a numerator prime $v_p(u)>0$, the quantity $1-4u^3$ is a square over $\mathbf Q_p$, also at two by reduction modulo eight. Therefore a completion which splits the axes already contains $\zeta$, preventing the nonsplit-sign step there.

In fact no substitution of a different prime or local extension into that simultaneous odd-rank construction can work on this residual set. The following statement uses the data of cmaxesell and cmaxesnine:parameter, away from the same finite exceptional alternatives. Write $W$ for the mixed surface, and $B$ for the pure pair of axes of norm three. For any number field $k$ and any common cubic twist $T\in k^\times$, under the finiteness assumptions of prymparity:index on the factors and their sign twists,
$$
 \operatorname{rank} B_T(k)\equiv0\pmod2,\qquad
 D\in k\ \Longrightarrow\
 \operatorname{rank} W_T(k)\equiv0\pmod2 .
$$
There is no degree restriction on $k$. The local index assertions used below are unconditional given the lattice and character data.

**Proof.** Work with the product of the two elliptic lattices for $B$, interchanged over the nonsplit ordering, and the principal model $W^\circ$ before scalar normalization. These are allowed by cmaxes:rotation and cmaxesnine:parameter. The product for $B$ can also be formed by taking its geometric elliptic subvarieties with their own principal polarizations and descending their product with permutation of the factors. Addition gives a $k$-isogeny. The index $d_L$ of prymparity:index for $\lambda:A^\chi\to A$, at a local field $L=k_v$ of residue characteristic $p\ne3$, vanishes for split $\chi$. Otherwise put $L'=L(\zeta)$. Modulo two the index equals the three-adic length of $A(L')[3^\infty]$, by taking the difference of lengths on the two sign parts as in cmaxesnine:dyadic. The local pro-$p$ subgroups have zero index contribution since the two isogenies compose to multiplication by three.

If $\chi$ is nonsplit, then $p\equiv2\bmod3$ and $L/\mathbf Q_p$ has odd residue degree. When $\sigma$ is nonsplit over $L$, it equals $\chi$ there by unramifiedness. The two elliptic factors of $B_T$ over $L'$ are exchanged by conjugation, hence have equal lengths. When $\sigma$ splits over $L$, already $D\in\mathbf Q_p$ by the same unramifiedness. Now $q,P$ are cubes in $\mathbf Q_p$. Indeed units are cubes, $v_p(q)$ is divisible by three, and $q=(1+P)^2/P$ forces $v_p(P)=0$ or $|v_p(P)|=-v_p(q)$. By the ratio-character comparison cmaxesnine:parameter(ii) the two pure elliptic factors are then mutually isomorphic over $L'$, including the common twist. Thus $d_L(B_T)$ is even in every case.

Still with $\chi$ nonsplit and $\sigma$ split, consider $W^\circ$ over $L'$. After the scalar normalization $\alpha/\xi_1$ of cmaxesell its two eigencurves have equations
$$
        y^2+3(1+X^{\pm1})xy+qy=x^3 .
$$
Their addition map has degree four. Because $X$ is taken to $1/X$ by conjugation, it is a unit. Scaling by a cube root of $q$ gives $y^2+3Yxy+y=x^3$ with $Y^3=1+X^{\pm3}$. Its discriminant $27X^{\pm3}$ is a unit, so both curves have good reduction. They are isogenous over $L'$ and their finite-field reductions have equal cardinalities. Thus the normalized surface has even three-primary length.

To undo normalization and apply the common twist, the cubic component of the resulting scalar character on $G_{L'}$ is inverted by conjugation over $L$, as in cmaxesdeep:main since both axes are fixed. If unramified it must therefore vanish, since conjugation is trivial on the unramified quotient. If ramified, inertia acts on the normalized Tate module trivially and on the twisted one by a nontrivial cube root. The invariant three-primary torsion is precisely the kernel of $\lambda$, of order nine and rational over $L'$ by cmaxesell:congr. A possible extra scalar quadratic character, if nontrivial, makes even this first kernel have no nonzero invariant over $L'$, hence leaves no invariant three-primary torsion. This gives even parity in all cases. In particular when $D\in k$ all places away from three and infinity have even mixed index.

At three if $\chi$ splits over $L$, either surface has local index $[L:\mathbf Q_3]$, even. Indeed $\lambda^2=-3$ in dimension two gives this valuation for the determinant on the Lie algebra, and the index of an endomorphism equals its determinant index by passing to a common sufficiently small open subgroup. If $\chi$ is nonsplit, then $\sigma=\chi$ over $L$, so the pure pair is a Weil restriction of an elliptic curve over $L'$. On its $L$-points the sign-twisted source identifies with the same elliptic group by projection onto the first factor, with the other factor given by negative conjugation. Thus the local index of $B_T$ is the index of the endomorphism $\lambda$ on that elliptic group over $L'$, namely $[L':\mathbf Q_3]/2=[L:\mathbf Q_3]$. This case does not occur for the mixed assertion when $D\in k$.

Finally $1-4u^3>0$. Indeed every prime $p\equiv2\bmod3$ has even valuation on this number, and the number is a square at three. After removing its power of three, its residue modulo three must be one, which forces positive sign by the prime factorization. Thus $D^2<0$. At a real place $B_T$ is again a Weil restriction from the complex numbers, so the index is $-1$ by surjectivity and kernel order three on the elliptic curve. Complex places give index $-2$ on either surface. Therefore the pure sum has parity
$$
            [k:\mathbf Q]+\#\{\text{real places of }k\}=0\bmod2.
$$
For $D\in k$ all infinite places are complex. The rank claims now follow from prymparity:index.

This blocks an odd rank on the unsplit pure pair, and an odd mixed rank after ordering the axes. It does not exclude positive even ranks, further splitting of the mixed surface over special fields, or constructions using a different Selmer stopping criterion.

## 12. Conditional conclusion on the residual order-108 branch

This section records the later joint argument with C26 and the arithmetic exclusion by C19. Its hypotheses are stronger than those of §§1–10. Assume the order-108 line action, the chart and pure/mixed identifications in §11 and paper/cmaxesell.tex, the project’s signed comparison maps and Fano descent, and the finiteness of the three-primary Tate–Shafarevich groups required for the signed rank statements on the actual twists over the number fields used. Require also the following additional hypothesis for the last arithmetic choice.

> Every irreducible integer polynomial of positive degree with positive leading coefficient and no fixed prime divisor takes infinitely many prime values.

Under these inputs the residual branches $v_3(u)>0$ and $v_3(u)\le-2$ of §11 admit a single global scalar over a number field of degree prime to three on which the original mark is globally Kummer. The rational-point conclusion uses exactly the stated geometric and degree descent inputs. This is a conditional route for this locus alone. It does not give the project-wide conclusion or remove the extra prime-value assumption.

1. Call $p\ne3$ active if $3\nmid v_p(q)$. Such primes split the two signs by §11 and the formula for $D$. In the numerator branch absence of one would make $q$ a rational cube, contrary to the grid action. In the denominator branch write $u=A/B$ reduced, $B>0$. Absence gives $B=3d,\ B^3-3A^3=3C^3$ with $A^3+C^3=9d^3,\ 3\mid d$. The valuations of $d$ at primes $2\bmod3$ are all even by §11, including two. C19/no-active.tex excludes this equation. The independent check noactivecheck.md gives the descent, the 2-adic denominator calculation and a division-polynomial sign contradiction. C19/no_active.py passed its chord, doubling, sixty-triple and sign checks.
2. Fix in advance a comparison exponent $r$ with $\lambda^r T\subset T^\circ,\ \lambda^r T^\circ\subset T$ for the original and separated lattices. Work through a single finite precision $n\ge\max(2,2r+1)$. C26/pair.md constructs the actual exchanged pair by $bY^3-X^3=T_0$ in the quadratic ordering field. The marked pair first readings are the prescribed ones, independent of the first torsion by the full action. The actual point and the even-rank statement of §11 give rank at least two. The mixed and distinguished factors have odd ranks by the indices below. For the required local choices and a common length-two lift see lower.md, marking.md, primary.md and C26/matching.md. For higher precision see angular.md and C26/higher.md, transfer.md, induction.md. In applying that induction use a zero-scalar-class active copy with nonzero good-axis second reading. Such a copy is available even when every active pole is $1\bmod9$ by euler.md §§4,7. The last equation at even steps is then adjustable by local duality. The companion and cross-pairing variants for an absent active copy are unnecessary here.
3. For the actual Euler differences use **the amendments** C26/mixedzero.md §§1–2 at a numerator and denomstop.md §§1–2 at a denominator to the prescriptions in euler.md. In particular include a second active copy with scalar class $-\alpha$, $\alpha=[q]$. This excludes the extra inflated opposite mixed line. There is only one noncyclotomic auxiliary of sign $(-,+)$. The differences of signed first Selmer dimensions on $E_1,B,W$ are $(1,1,0)$ on the final scalar. The odd mixed index in the rank formula differs from the mixed Selmer difference by the invariant dimension contribution one. For the denominator the comparison at three in denomstop.md §2 matches actual first Kummer cocycles and first-kernel derivatives, not only dimensions.
4. At this successful precision restart the family by oneorbit.md with the line field $F=L$, retaining the pair point and the length-$n$ lift. Only now fix the field for the last switches. The single boundary field contains $L$ and has no cyclic cubic subextension over $L$. Thus the old additive evaluations used for the linear choices have independent probes. C26/oneprime.md §1 applies the additional prime-value assumption to the norm polynomial on a rational progression to give exactly one extra scalar prime. Its §§2–4 give the graph matrix with the uniform residue at this extra prime, the two free matrices and their transposes, and the four angular readings. These are simultaneous choices on the same scalar. Use C26/simultaneous.md §§1–4 as amended by C26/mixedzero.md §3 at a numerator, and denomstop.md §§3–5 at a denominator. The latter uses the inverse first-coordinate systems and a union bound in place of an unproved inclusion at three. The final signed first dimensions are
$$
             E_1:(1,0),\qquad B:(2,1),\qquad W:(1,1).
$$
5. Their total dimensions are exactly the rank lower bounds $1,2,1$ plus the total first torsion dimensions $0,1,1$. Hence both signed first Selmer groups on every separated factor are Kummer. Injectivity on the corresponding Tate–Shafarevich groups and composition to multiplication by three force their three-primary parts to vanish. Apply the first comparison to the length-$2r+1$ original lift, take a Kummer representative on the product and map back. The result is the bottom inclusion $\lambda^{2r} X_{2r+1}$ of the original mark, which is then Kummer by bottom exactness. This is the return argument of C26/mixedstop.md §5 with no lost layer.

**Remaining gap without the prime-value input.** C26/bounded.md and C12/fixed.md §§4–5 permit a bounded number of extra primes after the probes. The first dimensions displayed above then control just the subspaces whose residues are proportional to the vector of scalar valuations at the extra primes in the root frames. The quotient injects into $V^a/\{(a_iv)_i:v\in V\}$ if there are $a$ extra primes and $a_i$ are their nonzero scalar valuations modulo three. Thus a bound on the number of primes gives no bound on the exponent of the Tate–Shafarevich groups as the scalar varies. Arbitrarily high finite lifts before the last switches also change field and scalar with their requested precision. Neither statement allows a limit at a single twist. A next test is whether the fixed-field packet moves in paper/properprecision.tex can preserve enough information on the exchanged pair despite the universal even parity of §11.
