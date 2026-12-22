# A monodromy lemma for the private primary pairings

Use moving-arithmetic.md and moving-geometry.md. The result here concerns the obstruction at the nodal parameters. It does not by itself assert that all final Selmer dimensions have been controlled.

## 1. Data and normalization

Let k be a number field not containing $\zeta=\zeta_3$. Use $A=E_a^\chi,\ A'=E_{1-a}$ in pencil.tex and write $m=1-a$. Here $a=a(u)$ is rational, with simple zeros at a set $\mathcal H$ of points of odd degree, and with pole orders divisible by three. Let $\mathcal G$ be the zeros of m and suppose $u=0,\infty$ are smooth. Let
$W\subset k(u)^\times/k(u)^{\times3}$
be a finite-dimensional space supported at $\mathcal G$ modulo cubes, having primary Kummer image at the fibre $u=0$ at every place. Suppose each restriction to $k(h)$, for $h\in\mathcal H$, becomes a cube in the compositum with a fixed cubic $k(P)$ of sign $\chi$, linearly disjoint from $k(h)$ there. Use a cubic substitution $u=F(x)/G(x)$ as in moving-arithmetic.md. In particular every inverse h-fibre is identified over $k(h)$ with the three conjugates of P. We permit enlarging k by an extension of degree prime to three retaining all indicated degrees and signs, as well as prescribed disjointness.

For $z\in W$ we use a lift Z of its pullback to $H^1(k(x),A'[3])$ through
$$
                 0\longrightarrow\mathbf F_3\longrightarrow A'[3]
                             \longrightarrow\mu_3\longrightarrow0 .
$$
The extension is given up to sign by $[a]$, using the flex $R(\sqrt[3]a)$ of pencil.tex in the reversed orientation. After adjoining $\zeta$, the obstruction is the cup of a and z. Its residues vanish, since at an inverse h the second factor is a cube, at a zero of m the first is one, and at a pole of a the order is divisible by three. Hence the obstruction is constant by Brauer purity on the projective line. Its specialization at zero vanishes by the assumed local Kummer condition, local ternary lifting and Brauer reciprocity. Descent follows by transfer through the quadratic extension.

The lift may be normalized as follows. At all points off $\mathcal H,\mathcal G$, including poles in their smooth coordinates, require Z unramified. At an inverse root of $\mathcal G$, split the exact sequence by the unique cube root of a congruent to one, and require the scalar part of Z unramified. Such normalization is possible, since the scalar inertia errors are elements of
$\mathbf F_3(-1)^{G_{\kappa(t)}}$.
Those finitely many nonzero errors can be corrected by a single scalar character. Indeed over $k(\zeta)$ prescribe their divisors modulo three by Kummer theory. The total degree modulo three vanishes by the anti-invariant sign of the prescribed divisor, so rational functions on the line realize it. Project to the required sign and descend by the index-two transfer. At an inverse h we have z locally trivial by Hensel and the prescribed splitting. Its scalar preimage is unique there because that residue field is of odd degree and $\mu_3$ has no invariants. The scalar preimage is unramified by the same sign argument. All these assertions are about the characteristic-zero discrete valuations of the function field.

For an inverse nodal root R over $r\in\mathcal G$, denote the resulting scalar character at R by
$b_R(z)\in H^1(k(R),\mathbf F_3)$.
The lift can be chosen linearly on W. These are precisely the local readings of the alternating lifting form at large, split-sign primes of first order at R. Indeed there the chosen flex lies on the identity component in the split triangle of $E_m$. In the notation of pencil.tex its coordinates reduce to $z_i=1-\zeta^{-i}$, so $z_0=0$ and the other coordinates are nonzero. This identifies its kernel line with the $\mu_3$ of Tate uniformization. The period is a cube because of the rational component generator. Thus the whole ternary Kummer image equals the $\mu_3$-summand and the scalar component gives exactly the local correction. The same conclusion by transfer holds without first adjoining signs. The field-valued readings specialize at all large primes with the indicated congruence by spreading the unramified finite étale data, including the cube root branch congruent to one. Near an inverse h the scalar preimage lies in the full local dual condition. At every other good prime the lift is unramified. These statements allow a fixed finite exceptional set for each chosen substitution and its lifts.

## 2. Difference formula

Let K contain $\zeta$, all the original h and r, their needed cube roots $z(h)^{1/3}$, and the roots of P. Work over a further splitting field of all the inverse roots. Write $t_{h,l}$ for the three roots of $F-hG$, indexed compatibly with their P labels. In each residue field $k(t_{h,l})$ there is a *unique* cube root of $z(h)$. Under the three embeddings fixing h these give values $\xi_{h,l}$. Compare them with any common choice $\xi_h$, writing
$$
              \xi_{h,l}/\xi_h=\zeta^{\lambda_{h,l}} .
$$
For each h the three exponents are either constant or all distinct. They are constant exactly when $z(h)$ is a cube over $k(h)$. Their sum is zero in $\mathbf F_3$.

Fix one nodal target r and two of its inverse roots $R_i,R_j$. On the common splitting field, identify cyclic characters with Kummer classes using $\zeta$. Then, up to a uniform choice of sign and the common term (2) below,
$$
 b_{R_i}(z)-b_{R_j}(z)=
       \sum_{h\in\mathcal H}\sum_{l=0}^2
         \lambda_{h,l}\left[\frac{R_i-t_{h,l}}{R_j-t_{h,l}}\right].
                                                        \tag{1}
$$
In this formula all geometric h are used. To verify it choose one lift on the original u-line over K by the same unramified obstruction calculation. Normalize its scalar ramification off the original h, allowing arbitrary residues over h to meet any degree constraint. Compare the pulled-back lift with Z using the same cocycle for the projected Kummer class z. The difference is a scalar character, defined modulo the character $[a]$, and is unramified except at the inverse h. To see its residues there, locally trivialize z by a chosen cube root of its unit value. Replacing that trivialization by a factor $\zeta^e$ changes the scalar trivialization by the connecting class $\pm e[a]$ of the split quotient generator, by the extension sequence in §1. Consequently at $t_{h,l}$ the scalar difference has residue $d_h\pm\lambda_{h,l}$, with $d_h$ independent of l, since a has simple order there. This uses the unique residue-field trivialization before base extension for Z, and a fixed common one on the original line. The difference therefore comes, up to a constant and $[a]$, from the product of the corresponding powers of $x-t_{h,l}$. At each nodal root $a=1$. The original lift takes the same scalar value at the two inverse roots of r. For the common exponent $d_h$ the product of ratios is $G(R_i)/G(R_j)$, since $F(R)-hG(R)=(r-h)G(R)$. The sum of the $d_h$ need not vanish, so we retain the common extra term
$$
                         d\,[G(R_i)/G(R_j)] .            \tag{2}
$$
Thus (1) is to be read modulo the single term (2). The proof below even gives independence modulo this term, without any degree assumption on the original h residues.

## 3. Independent valuation tests

Over the geometric parameter space of cubic F,G with $F(0)=0$, the splitting covers of the cubics $F-cG$ for distinct nonzero targets c in $\mathcal H\cup\mathcal G$ have joint group the product of their symmetric groups $S_3$. Indeed each polynomial has four independent coefficients, since $c\ne0$. Its discriminant is an irreducible divisor distinct from those for the other targets, and the generic inertia along it is a transposition in precisely its factor. To see distinctness choose $F-cG$ with a double nonzero root and vary G freely keeping its constant term prescribed. At any different target this gives a general cubic with prescribed nonzero constant. Thus conjugating the separate transpositions in each surjective projection gives the full product. The same labelled geometric cover is used for the descended labelling schemes, since twisting the labels does not change the geometric assertion.

Consider now the divisor where F and G have one common simple root $x_0\ne0$. Generically write
$F=(x-x_0)F_2,\ G=(x-x_0)G_2$
with $F_2(0)=0$, all reduced target polynomials having simple roots away from the common root and from one another. The labelled cover is unramified here. Exactly one label of every target specializes to $x_0$, and these labels can be chosen independently by the preceding product group. For two different targets their chosen roots differ to order exactly one, all other differences having order zero. This follows either by the simple resultant or by varying F by a multiple of x and differentiating at $x_0$. In that variation the derivatives of the colliding roots are
$-x_0/(F_2(x_0)-cG_2(x_0))$, all distinct.

Choose the colliding label of r to be i. The valuation of the right side of (1) is the sum over h of the single $\lambda_{h,l}$ whose label collides. The valuation of (2) is independent of these choices. Changing just one h label therefore detects the difference between any two of its three exponents. Consequently the right sides of (1), as z ranges over any basis on which the joint triangle restrictions are injective, are independent modulo cubes and modulo the extra class $G(R_i)/G(R_j)$. This is true even over algebraically closed constants. The same valuations show the latter class itself is nonzero.

By the closed-point lemma of moving-arithmetic.md, retain the full inverse-root groups of the unlabelled targets, the desired constant fields, and these Kummer degrees by Hilbert specialization over a field extension of degree prime to three. In applying Bertini one uses the finite covers over the open of the labelling component with ordinary coprimality and no collisions, and keeps their geometric degrees there. The original rational boundary point need only belong to the closure in the smooth labelling space. A general complete-intersection curve through it preserves the connected covers on the open, for example by the usual Bertini irreducibility theorem applied to their finite normalizations with that finite base locus. No value of the arithmetic constant d in (2) enters this choice.

## 4. A commutator at the private prime

Fix the specialized field and choose any functional on the space of z considered above. By the Kummer independence there is an element $\alpha$ fixing the full inverse-root and constant splitting field with the prescribed readings on the differences (1) and zero reading on (2). Choose $\gamma$ carrying $R_i$ to $R_j$ over the original target, and put
$\omega=\gamma^{-1}\alpha\gamma\alpha^{-1}$.
Then $\omega$ fixes all the inverse roots, kills every character on the base Galois group, and reads the specified functional up to sign on the $b_{R_i}(z)$, by equivariance. In particular it gives zero on every relaxed scalar character of the opposite, cyclic module in Poitou–Tate. By Chebotarev it therefore supplies a prime split in all the root fields carrying the prescribed local readings. The private primary class can be chosen ramified there, zero at earlier places and unramified elsewhere by the scalar prescription lemma of pencil.tex. This realizes arbitrary simultaneous local alternating-form entries against the classes of W at such a nodal prime.

A final global pairing statement still has to account for the terminal nodal primes. A primary class unramified there pairs trivially with the unramified scalar readings just constructed. Mutual entries between different private characters are not controlled by this argument and need not be zero for a nondegenerate paired block.


## 5. Keeping the moving target orthogonal to the other old classes

A separate check is needed for $\mathcal B(w,z')$ when both w and $z'$ depend on the parameter. The unramified scalar readings against the *ramified* terminal values cannot simply be discarded. Here is a trace argument for all classes in the span of $w,\rho,\sigma,z$ of moving-geometry.md and the torsion $m$.

Take a normalized lift of w after substitution. Define
$$
            T(w,z)=\sum_{R\in\mathcal G_{\rm new}}
                 \operatorname{ord}_R(z)\,
                      \operatorname{Cor}_{k(R)/k} b_R(w)
                       \in H^1(k,\mathbf F_3)
$$
where the sum runs over closed points, and z denotes the pure extra class $[AB/c_*]$ after substitution. This trace is zero. It suffices to check after adjoining a root of A, since that is a *non-Galois* cubic extension and restriction is injective on cyclic characters of order three. Over that field the pure z has a lift already on the original u-line. Its obstruction is constant by its vanishing at the original triangle points. That constant vanishes by evaluation in the henselization at the chosen A-root, since $a=1$ in the residue field so a is locally a cube. No inference about a degree-three restriction on the Brauer group is needed.


Normalize the original lift as in §1, then pull back. At every nodal preimage it gives the same scalar reading restricted from its target r. At triangle points the scalar corrections can be taken unramified. In particular z is locally trivial there. Apply residue reciprocity to the Weil cup of the w and z lifts on the x-line. At a nodal point the extension is split, both scalar parts are unramified, and the residue consists up to one common sign of the two cross terms
$$
                  \operatorname{ord}_R(z)b_R(w)
                   +\operatorname{ord}_R(w)b_R(z).
$$
At a triangle point both projected classes are locally trivial, so the cup vanishes by the isotropic kernel. Elsewhere it is unramified. The sum of corestrictions of these residues vanishes by the Faddeev sequence. The second term has trace zero because it is the pullback of its original reading by a map of degree three, unramified at the nodal targets. This proves the assertion.

Now prescribe all old local x near zero, including every place bad for the original or new parameters, for the lifts and all characters, and for their restrictions and readings. Include places at which $x=0$ does not have good reduction or fails integrality in these presentations. At any other finite place q, the contribution to the alternating lifting form of w against $z'=z+\rho'$, where $\rho'$ is constant, is zero except at a nodal reduction. There it is, up to the same cup convention,
$$
 \sum_{R}\operatorname{ord}_R(z)
     \sum_{v\mid q}\operatorname{inv}_v
                 \bigl(b_R(w)\cup[x-R]\bigr).
$$
This counts precisely the valuations of $x-R$ when integral, by the simple nodal-root model and the unramified readings. When x is a pole, all these valuations agree and the total is zero by the trace assertion. The same expression is zero outside the old set at $x=0$. By ordinary global reciprocity over the finitely many root fields and local constancy at the old places, the sum over all other places is still zero at the specialization. Thus
$$
                      \mathcal B(w,z')=\mathcal B(w_0,z'_0).
$$
The same conclusion for a constant comparison class requires no trace calculation, and adding w or m is harmless by alternation and torsion.

At the endpoint one has $w_0=[a\ell^2]$, $m_0=[ab'\ell]$, $w_0+\overline w_0=m_0$, and $z_0-\overline z_0=[a/b']=-w_0+2m_0$. Thus $w_0$ is odd modulo the torsion Kummer line. The even part of any comparison class pairs trivially with it by the original quadratic symmetry. For the row character one can use the explicit row points on the contact curve in C30. Their differences are the flex translations generating the same order-three subgroup. Hence the contact torsor is represented by the row up to sign modulo the primary Kummer image, so its pairing with the row vanishes by alternation. The column is even. When a combination is admissible, its even and odd parts are separately admissible by symmetry. These arguments can be carried out before the degree-prime-to-three working extension, since local admissibility descends place by place and the form on restricted classes is multiplied by the extension degree. They show zero endpoint pairing with every surviving class in this span.
