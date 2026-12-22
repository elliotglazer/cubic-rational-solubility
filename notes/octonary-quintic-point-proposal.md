# A route to a quintic point on a general cubic sixfold

Provisional research argument, 21 December 2026. For independent checking. This argument gives a point of degree prime to three and does **not** supply the final descent to the rationals.

## Proposed proposition

Assume the finiteness of the Tate–Shafarevich groups in [Swinnerton-Dyer, Theorem 1](https://www.numdam.org/item/10.1016/s0012-9593%2801%2901080-1.pdf#page=3) over number fields. There is a nonempty Zariski open in the space of cubic forms in eight variables over \(\mathbf Q\) such that, for each rational form \(F\) in this open, everywhere local solubility of \(X=(F=0)\subset\mathbf P^7\) implies that \(X\) has a point over a field of degree one or five. In particular \(X\) has a zero-cycle of degree one.

We work throughout with sufficiently general \(F\), meaning that finitely many Zariski open conditions must hold. Smoothness is among them. We show why each condition holds geometrically generically. The term “degree one” for a zero-cycle permits negative coefficients. No claim that the particular open contains all smooth forms is made.

## Orthogonal binary sections

Write \(B(x,x,x)=F(x)\) with \(B\) symmetric trilinear on \(V=\mathbf Q^8\). For \(U=\langle u,v\rangle\) a vector two-plane put
\[
M_U=\{z:B(u,u,z)=B(u,v,z)=B(v,v,z)=0\}.
\]
For general \(U\), this has dimension five. The quadrics \(B(u,z,z),B(v,z,z)\) on \(M_U\) have smooth common zero locus \(Z_U\subset\mathbf P^4\), a del Pezzo surface of degree four. For every two-plane \(W\subset M_U\) giving a line on \(Z_U\), the mixed terms vanish. Provided \(U\cap W=0\), the section on \(U\oplus W\) is the sum \(f_U+f_W\) of the binary restrictions. Each separable binary cubic \(f\) becomes diagonal over the extension adjoining \(\sqrt{-3\operatorname{disc}(f)}\), since the two zero directions of its Hessian are the axes in diagonal coordinates. For example, over the algebraic closure a separable binary cubic is equivalent to \(x^3+y^3\) by triply transitive projective changes of coordinate. Its Hessian has exactly the two axes as zero directions. The discriminant of the Hessian is \(-3\operatorname{disc}(f)\) up to a square, by this example and covariance.

We will use a rational \(U\) with the following properties.

1. Its 16 lines \(W\) are conjugate, as are all 64 choices of \(W\) and orderings of the two pairs of axes. The field \(K\) of a marked choice has degree 64 and does not contain a primitive cube root of unity.
2. At every completion of \(K\) the corresponding diagonal surface has a point.
3. At one place away from 3 the coefficients, up to changes by cubes and a common scaling, have two unit coefficients in the same cube class and two coefficients of valuation one in different cube classes.

These hypotheses give a \(K\)-point by [Swinnerton-Dyer, Theorem 1(iii) and §6, case (iii)](https://www.numdam.org/item/10.1016/s0012-9593%2801%2901080-1.pdf#page=21). In his case (iii) one simply puts the two nonunits in positions 1 and 3. Equal classes for the unit pair and distinct classes for the other pair give the two auxiliary nonsolubilities. The construction of \(U\) is the main point of this argument.

## 1. A degeneration and its parameters

Work first in characteristic zero. We mark \(u,v\) such that
\[
 F(u)=a\ne0,\qquad F(v)=B(u,v,v)=B(u,u,v)=0,
\]
and the three functionals defining \(M_U\) are independent. Here \(v\in M_U\). The restrictions \(B(u,-,-)\), \(B(v,-,-)\) descend to forms \(q_1,q_2\) on \(R=M_U/\langle v\rangle\), a four-space. Require \(q_1\) nonsingular and \(C=(q_1=q_2=0)\subset\mathbf P(R)\) smooth of dimension one. The two rulings of \(q_1\) each give a double cover from \(C\) to a projective line. They have four simple ramification points apiece, by adjunction and Riemann–Hurwitz. The two lists are disjoint since the two ruling directions at a point are distinct. A ramification point is a point \([w]\in C\) whose tangent line \(\langle w,d\rangle\) lies on \(q_1\). Thus
\[
q_1(w)=q_2(w)=q_1(w,d)=q_2(w,d)=q_1(d)=0,\qquad q_2(d)\ne0.
\]
We use the same notation for quadrics and their symmetric bilinear forms. The last inequality holds since \(C\) contains no line. Lift vectors to \(M_U\). The value of \(F(w)\) is independent of adding a multiple of \(v\) since \(q_2(w)=0\).

For general \(F\) the marked incidence of \((u,v,w)\) as above has a component on which \(F(w)/a\) is not geometrically a cube. Also, at the general point of this component, \(F\) is nonzero at **all eight** ramification points. Here projective evaluations mean chart representatives, which change the ratio only by cubes. We verify these assertions by finding a simple zero.

Take a basis \(u,v,w,d,t,r,s,h\). Prescribe
\[
 B(v,v,-)=s^*,\quad B(u,v,-)=h^*,\quad B(u,u,-)=u^*.
\]
Then \(M_U=\langle v,w,d,t,r\rangle\). In the indicated coordinates \(w,d,t,r\) of \(R\), take
\[
 q_1=2wt+2dr,\qquad q_2=2wr+d^2+t^2+r^2.
\]
The determinant of \(q_2-\lambda q_1\) is \(\lambda^4-\lambda^2-1\), giving a smooth intersection. The indicated \(w\) is ramified with tangent \(d\). Set \(F(w)=0,\ B(w,w,d)=B(w,d,d)=1\). Other coefficients of \(F|_R\) can be chosen to keep \(F\) nonzero at the other seven ramification points. Indeed any other point not equal to \(w\) can be separated by the cube of a linear form in \(d,t,r\).

The incidence of \(u,v\) maps smoothly to the form parameters here. The three equations have independent derivatives in the vector variables by the independence of the three displayed functionals. Marking a simple ramification point is étale. With \(F\) fixed, vary \(u\) infinitesimally by \(w\), keeping \(v\) fixed. This preserves the three equations to first order. Write \(\dot w,\dot d\) for the resulting changes in the marked tangent flag. The equations for \(M_U\) and \(C\) give \(\dot w=\alpha d\) modulo \(\langle v,w\rangle\). Differentiating \(q_2(w,d)=0\) and \(q_1(d)=0\) gives
\[
 \alpha+r^*(\dot d)=0,\qquad 1+2r^*(\dot d)=0.
\]
Here \(B(v,w,-)|_R=r^*\) and \(B(u,d,-)|_R=r^*\), and the components of \(\dot d\) in \(s,h,u\) vanish by the defining equations of \(M_U\). Thus \(\alpha=1/2\) and the derivative of \(F(w)\) is \(3/2\). This is a simple zero even on the fibre with \(F\) fixed.

Consequently the simple-zero locus with these open conditions projects dominantly to form space, by the smoothness criterion. For all \(F\) in a nonempty open we obtain a geometric component of the marked incidence with a simple zero and with all other values nonzero there. On this component \(F(w)/a\) is not a cube in the geometric function field. Moving off the zero keeps all eight values nonzero on a dense open. All assertions use conditions defined over \(\mathbf Q\), or can be imposed by taking a Galois-invariant open inside a dense constructible locus.

## 2. Local calculation at the degeneration

Choose one such marked configuration with all eight values nonzero and let \(b=q_2(d)\ne0\). Choose \(z\in V\) satisfying
\[
B(v,v,z)=b/3,\qquad B(u,v,z)=B(u,u,z)=0.
\]
Deform \(v\) to \(v_\epsilon=v+\epsilon^2z\), leaving \(u\) fixed. Then \(F(v_\epsilon)=\epsilon^2 b+O(\epsilon^4)\), while \(B(u,u,v_\epsilon)=0\) and \(B(u,v_\epsilon,v_\epsilon)=O(\epsilon^4)\). Trivialize the moving \(M\) using bases regular in \(\epsilon^2\), with a lift \(v_0=v_\epsilon+O(\epsilon^2)\) in \(M\) of its former vertex and lifts of \(R\). The two quadratic forms \(Q_1=B(u,-,-)\), \(Q_2=B(v_\epsilon,-,-)\) on the moving \(M\) restrict to \(q_1,q_2\) modulo \(\epsilon\). Their pairings of \(v_0\) with the lifted \(R\) are \(O(\epsilon^2)\). By the equations of \(M\),
\[
 Q_1(v_0)=O(\epsilon^4),\qquad Q_2(v_0)=-\epsilon^2 b+O(\epsilon^4).
\]
For instance \(B(v_\epsilon,v_\epsilon,v_0-v_\epsilon)=-F(v_\epsilon)\). The determinant of the moving pencil divided by \(\epsilon^2\) reduces to
\(-b\mu\det(\lambda q_1+\mu q_2)\) for the pencil \(\lambda Q_1+\mu Q_2\). This has five simple roots since \(q_1\) is nonsingular.

A line close to the old vertex and a direction \([w]\) is written as
\[
 W=\langle w', v_0+\epsilon d'\rangle
\]
where \(w'\) is normalized in the lifted \(R\) and \(d'\) is taken modulo \(w'\). The two isotropy conditions each give three equations. Divide their mixed equations by \(\epsilon\) and their last equations by \(\epsilon^2\). On reduction one obtains
\[
q_i(w')=q_i(w',d')=0\quad(i=1,2),\quad q_1(d')=0,\quad q_2(d')=b.
\]
These have sixteen simple solutions. The first four equations select a point of \(C\) and a vector in its tangent direction modulo \(w'\). The fifth selects the simple ramification points and the last fixes two possible nonzero scales. For the fifth condition, in coordinates on a smooth quadric \(\mathbf P^1\times\mathbf P^1\) the quadratic form on tangent directions is proportional to the product of the two component velocities. Exactly one vanishes simply at each ramification point. Thus Hensel lifting gives all sixteen lines by power series over the respective residue extensions. In particular \(\epsilon\mapsto-\epsilon\) exchanges the two branches over each \(w\).

This calculation also works over unramified extensions of \(\mathbf Q_p\) for integral data of sufficiently good reduction, setting \(\epsilon=p\). There are just finitely many bad primes for any fixed algebraic configuration. For \(v'=v_0+\epsilon d'\) put \(\delta=v'-v_\epsilon\). The exact identities
\[
B(v_\epsilon,v_\epsilon,\delta)=-F(v_\epsilon),\qquad
B(v_\epsilon,\delta,\delta)=F(v_\epsilon)
\]
give \(F(v')=F(v_\epsilon)+F(\delta)=p^2 b+O(p^3)\). Further,
\(B(v',v',w')=O(p^2)\), \(B(v',w',w')=O(p)\).
Thus both binary restrictions diagonalize locally with one unit coefficient and one coefficient congruent to \(p^2 b\bmod p^3\). Here is an explicit diagonalization check. For a pair \(x,y\) with \(F(x)=A\) a unit, \(F(y)=p^2 b+O(p^3)\), \(B(x,x,y)=p\gamma\), \(B(x,y,y)=p^2\beta\), take the new axes \(x+\lambda y,y+p\mu x\). Divide the two mixed equations by \(p,p^2\). Their reductions are
\[
\gamma+\mu A=0,\qquad \beta+\lambda b+2\mu\gamma+\mu^2 A=0.
\]
The Jacobian is invertible, so the axes exist and the leading coefficient residues are unchanged.

At **every** one of the sixteen lines the two small coefficients agree modulo cubes, giving local solubility. At a distinguished lifted line rational over \(\mathbf Q_p\), if \(F(w)/a\) is a noncube modulo \(p\), the unit coefficients are in different cube classes. Multiplying by \(p\) and rescaling the two small-coefficient variables by \(1/p\) gives exactly the condition in part 3 of the proposal. All these conclusions persist in a sufficiently small \(p\)-adic neighbourhood of the deformed pair. They concern simple lifts, nonzero discriminants, and open cube classes. 

## 3. Monodromy and the field of definition

We record why the covers used below are geometrically connected for general \(F\). Begin with \(F\) and \(U\) both variable in characteristic zero. Once the three independent linear functionals specifying \(M\) are fixed, and \(f_U\) is nonconical, the two quadrics on \(M\) are arbitrary independent quadratic forms. Indeed \(U\cap M=0\), and the coefficients with just one input in \(U\) on \(U\oplus M\) are free. In coordinates for moving \(U,M\), the unused parameters are independent affine coordinates, so the universal monodromy is that for a generic pair of quadrics in five variables.

For completeness, write the pair on a splitting chart as \(\sum a_i x_i^2,\ \sum a_i\lambda_i x_i^2\), with distinct \(\lambda_i\), and put \(P(T)=\prod_i(T-\lambda_i)\). All lines are
\[
 \langle x,Tx\rangle,\qquad T=\operatorname{diag}(\lambda_i),\qquad
 x_i=\pm(a_iP'(\lambda_i))^{-1/2}.
\]
Indeed if \(W\) is a common isotropic two-space, \(W+TW\) lies in its three-dimensional orthogonal for the first form. Hence some nonzero \(x\in W\) has \(Tx\in W\), and these vectors are independent since no eigenvector is isotropic. The four moment equations \(\sum_i a_i\lambda_i^j x_i^2=0\) for \(0\le j\le3\) give precisely the displayed values up to common scale by Vandermonde interpolation. Thus there are sixteen choices, indexed by signs modulo a common sign.

The universal monodromy is \(G=(\mathbf F_2^5/\langle{\bf1}\rangle)\rtimes S_5\). The eigenvalues may be permuted arbitrarily, as is also seen by parametrizing the pair by an arbitrary change of basis and independent \(a_i,\lambda_i\), then permuting the ordered basis and the corresponding parameters. Independent sign changes occur over this parametrizing field since the independent \(a_i\) make the five radicands independent modulo squares. No other permutations occur since changing eigenbases only scales and permutes the eigenvectors.

Over the algebraic closure of the field of form coefficients the monodromy as \(U\) varies is a normal subgroup of \(G\). This subgroup is nontrivial by the ramified deformation in §2, applied to geometric generic \(F\), whose moving pencil is smooth over the punctured formal arc. The inertia of the quadratic extension with parameter \(\epsilon^2\) acts nontrivially. Every nontrivial normal subgroup of \(G\) contains the translation group. Indeed this group is the irreducible even-sum module of \(S_5\) over \(\mathbf F_2\) (take a nonconstant vector, subtract its transposition, and permute). A normal subgroup meeting it trivially would commute with it and hence would lie in it by faithfulness. Consequently the sixteen-sheeted cover over \(U\) is geometrically connected.

The two axis orderings give two independent quadratic extensions even geometrically. Here is a check of the necessary branch divisors. In the incidence of disjoint \(U,W\) with vanishing mixed terms, take \(f_U\) with a double but not triple root and \(f_W\) separable. Such configurations exist generically in \(F\), with smooth pencil on \(M_U\) and simple vanishing of \(\operatorname{disc}(f_U)\) on the incidence. To see this, prescribe the double root \(v\) of \(f_U\), with \(F(v)=B(u,v,v)=0,\ B(u,u,v)\ne0\). Arrange the three functionals independent by choosing the normal derivatives freely. In particular \(B(v,v,-)\ne0\), so varying \(v\) changes \(F(v)\) to first order and varying \(u\) can independently change \(B(u,v,v)\). The marked-double-root incidence therefore maps smoothly to form space here, and the discriminant vanishes simply by the transverse variation of \(F(v)\). The two quadrics on \(M_U\) and \(F|_{M_U}\) are free, so the pencil can be smooth and all sixteen binary restrictions separable. The cover is étale at these choices. Swapping \(U,W\) gives the other divisor.

For this symmetry argument the full disjoint incidence on a general \(F\) has just one geometric component. Over variable \(F\) it is a vector bundle over disjoint pairs in the two Grassmannians, with twelve independent linear conditions on \(F\). Its relative dimension over form space is twelve. The closed complement of the good sixteen-sheeted locus has relative dimension at most eleven at the generic form, while each component of a fixed fibre has dimension at least twelve by its twelve defining equations. Thus the connected étale open proved above is dense in the full incidence and the symmetry applies.

The two simple branch divisors prove independence of the discriminant square classes, so the 64-sheeted ordered cover is geometrically connected. These conclusions pass to a nonempty Zariski open of forms by spreading out the finite étale locus and geometric irreducibility of the generic fibre. One works over the open of the Grassmannian with nondegenerate binary restrictions and smooth pencil. Markings there are finite étale of the stated degrees.

## 4. A prime with the required local pattern

For a fixed rational \(F\) in the open just obtained, choose a closed point of the incidence of §1 such that the ratio \(F(w)/a\) is not a cube in its residue field \(L\) and all eight values are nonzero. Here is the arithmetic justification. Take the irreducible rational component through a simple geometric zero and restrict to a chart with all values nonzero. Adjoining a cube root is a degree-three field extension by the simple-zero calculation. Apply Noether normalization after shrinking, then Hilbert irreducibility to the composite cover to affine space. A full-degree irreducible fibre gives such a point. Include representatives and \(d\) over \(L\), as one may by linear algebra. The ratio remains a noncube over \(L(\zeta_3)\). In a Galois closure choose an element fixing \(L(\zeta_3)\) and acting nontrivially on the cube root. Chebotarev supplies arbitrarily large primes \(p\) at which the marked data have a degree-one place, \(p\equiv1\bmod3\), and the residue ratio is not a cube. Exclude the finitely many bad reductions of the configuration and all its eight ramification points. The marked line lifts over \(\mathbf Q_p\) by the choice \(b=q_2(d)\). Every other line lifts over an unramified extension, by the same simple-root calculation. We have thus obtained the open local condition of §2 on a rational matrix of two columns.

## 5. The other places and the simultaneous sieve

For general \(F\) the following bad sets of \(U\) in the Grassmannian have codimension at least two.

* \(f_U\) is a cube up to a scalar, including the zero form. The binary cube locus has codimension two in binary cubics, and restriction from all forms is surjective.
* There is a disjoint \(W\) with vanishing mixed coefficients and \(f_W=0\). Over the 24-dimensional space of disjoint ordered pairs of two-planes these give sixteen independent linear conditions on \(F\). The dimension at a general fixed \(F\) is therefore at most eight, versus twelve for \(U\).

Take their closures, using the closed projection of the full projective incidence with the first bad locus included. If \(U\cap W\ne0\), a nonzero vector in that intersection is a vertex direction for \(f_U\), already included in the first bad locus. Pull back to the sixteen entries of the two-column matrix and include matrices of rank less than two. These loci still have codimension at least two. After excluding finitely many primes, the same codimension estimate holds on reduction and the equations detect all the indicated degeneracies, by projectivity and spreading out.

At any large remaining prime avoided by the matrix, every lifted \(W\) over any completion of its number field has good reduction **as a plane in the Grassmannian**, using saturated integral bases. Its reduction is disjoint from the reduction of \(U\), has vanishing mixed terms, and has nonzero binary restriction. The reduced surface \(f_U+f_W=0\) is geometrically integral. A cubic factorization would contain a linear factor. A pure \(U\)- or \(W\)-factor is ruled out by the two nonzero restrictions, and a mixed linear factor forces both binary cubics to depend on just one linear coordinate by substitution, contradicting the first exclusion. Uniform Lang–Weil with the singular locus removed and Hensel lifting give local solubility. This argument allows the reductions of the sixteen lines to coincide.

At each of the finitely many remaining finite places, except the chosen auxiliary prime, use a local point of \(X\) and a transverse line through it to impose an open condition giving a simple local root of \(f_U\). This is possible by smoothness of \(X\). At the auxiliary prime impose the open condition from §4. All conditions can be expressed on integral two-column matrices by choosing suitable bases. Real solubility is automatic for odd-degree homogeneous forms in this many variables.

The conditions hold simultaneously on a positive-density set of integer matrices in expanding boxes. Indeed the finitely many prescribed congruences have positive density by the Chinese remainder theorem. The product of the remaining local factors is positive since the excluded sets have size \(O(p^{14})\) in \(\mathbf F_p^{16}\) and small primes have already been set aside. The large-prime tail tends to zero by the geometric sieve, e.g. [Poonen–Stoll, Lemma 2](https://math.mit.edu/~poonen/papers/pennstate.pdf#page=2) applied to two coprime polynomials vanishing on the bad locus. Hilbert exceptions are thin and have density zero in these boxes. The pullback of the ordered cover to full-rank matrices is geometrically connected, since the map to the Grassmannian has geometrically integral generic fibre. Apply Hilbert irreducibility to this cover with \(\zeta_3\) adjoined. Geometric connectedness before adjoining \(\zeta_3\) gives composite degree 128 and irreducibility over \(\mathbf Q\). Hence a full-degree fibre supplies condition 1. The local calculations give conditions 2 and 3 for \(K\), since the distinguished marked line and both orderings of its axes have a \(\mathbf Q_p\)-embedding.

## 6. From the selected point to degree at most five

Swinnerton-Dyer gives \(X(K)\ne\varnothing\). The field obtained by forgetting axis orderings is the field of one of the sixteen lines, and going to \(K\) involved at most two quadratic extensions. A point over a quadratic extension on a cubic descends by the line through its two conjugates. All the line fields are conjugate, so \(X\) has a point over **each** line field.

The quintic of singular members of the pencil on \(M_U\) has a root over an extension \(E\) of degree \(1,2,4\) or \(5\), since one irreducible factor has degree prime to three. A rank-four member admits a ruling of planes after a tower of quadratic extensions, by diagonalizing and splitting the rank-four form. In that ruling, the second quadric restricts to a conic on each plane. Exactly four geometric parameters give degenerate conics. Indeed, project the cone from its vertex onto its smooth quadric surface. The vertex is off the other quadric, by smoothness of the intersection. Completing the square in the vertex coordinate gives a double cover branched over a smooth \((2,2)\) curve. The four parameters are the simple ramification points when projecting this curve along the ruling. Hence a parameter is available over an extension of degree 1, 2 or 4. Factoring that conic requires at most one more quadratic extension and gives a line \(W\).

Thus \(X\) has a point over a tower of quadratic and quartic extensions of \(E\). A quartic point on any cubic hypersurface descends in characteristic zero. Its conjugates span a rational space of projective dimension at most three. Enlarge to a rational three-space when necessary, and apply [Alexeev–Schreieder, §6](https://arxiv.org/pdf/2609.15930v3) to the restricted cubic, with the identically zero case immediate. Descending the tower and then the degree 2 or 4 possibilities for \(E\) proves the proposed proposition. A line section of \(X\) gives a zero-cycle of degree three, so a quintic point gives a zero-cycle of degree one by Bézout on the degrees.

## What this still leaves open

If the five conjugates obtained at the last stage span at most a projective three-space, the same surface theorem finishes. For example, a line defined over the quintic extension would suffice. The two-dimensional vector subspace over \(E\) defining it has rational dimension ten, so its coordinatewise trace to \(\mathbf Q^8\) has nonzero kernel. Any nonzero kernel vector then has linearly dependent conjugates. The construction gives points over the quintic field and does not supply such a line, nor a dependence of their conjugates. Also, the open conditions used above have not been removed. No conclusion about the full decision problem follows from the proposed proposition alone.
