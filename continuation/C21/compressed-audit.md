# Audit of the contact complement, initial tests and parity

I checked C30/local_contact.md and C30/compressed.md §§1–6 against the cited papers. I found one correction in the first version of §3. It is needed over a nontrivial higher cyclotomic field, and it restores exactly the desired quadratic residue. I found no remaining obstruction to the proposed reduction, subject to the cited geometric identifications, general interpolation and stopping arguments, and the stated finiteness hypotheses. This audits the application of those results. It does not reprove all of them.

## Local points on the distinguished curve

The identities in local_contact.md give, after dividing by $P=1-t$, the contact normal form in [moving.md](moving.md). The ternary cubic $aM^3+bN^3+3qMN+wq^3$ is smooth away from 3 when $abw(1+abw)\ne0$. Indeed multiplying its three partial derivative equations gives $abw=-1$ if all coordinates are nonzero. A zero coordinate would force all three zero. Here $a b=-RP^2/(Q^2-4RP^2)$, $w=W/P$. This gives precisely the indicated unit conditions. At $H=0\bmod p$, the leading coefficients of $P,Q,R,W$ after scaling by $H,H,H,1$ are $56/9,-8,9,-72$. They give the stated reduction and the root $(u,v)=(0,-1)$ has nonzero v derivative for every $p\ge5$. At $D=0$, $Q$ is divisible by D and $P=1\bmod p$, so the linear coefficient $-3H$ survives. At $3-8H=0$, the simple root $-A$ has derivative $9R$. These cases do not impose any conditions on the remaining unit reductions. At $P=0$ with discriminant a unit the linear test has slope $-3Q$.

The only exceptional dyadic case has $g=8H$ odd. The constant in the scaled equation is $(g+1)/2\bmod2$, while the cubic and linear coefficients are $(9-g)/2,1\bmod2$, respectively. Use $u=0$ if $g=3\bmod4$ and $u=1$ if $g=1\bmod4$. The derivative is one in both cases. At three put $n=3j>0$. After the division by $3^{2n+2}$, the orders from $PU^3,-3PRX^2U,3qPU^2,3qPRX^2,-3qQXU$, with unit $u,v$, are
$$
             2,\quad j+1,\quad j+1,\quad 2j-1,\quad 1.
$$
Hence after fixing the unit v, the additional division by 3 leaves a simple linear equation in u, including $j=1$. The unscaled constant and the $v^3$ term both have order zero after the first division. The first draft used the point over the singleton field from C30/contact.md §6 in the local cube cases. The revised local_contact.md removes this dependency correctly. At negative h-valuation the normalized $f(-2)$ has order exceeding twice the derivative order at every odd prime, including the derivative order two at three. At two with $v_2(h)\le-2$, $v_2(r)=3$ and the two factors $448-264x-72x^2,64-120x+63x^2$ both have order six, giving the simple reduction $w^3+1$. For integral h at two the indicated two reductions follow from the parity of $Q/P$. For a unit at three the normalized derivative of $u^3+u^2$ at $-1$ is one modulo three. At $p\ge5$ dividing by $p^j$ retains the value of the smoothness test exactly when $j=2m$ and its remaining factors are units. The explicit linear and simple-root cases outside that test cover the coincidence at seven. Thus this local assertion now applies to the entire nondegenerate parameter family.

## The affine module and the ordinary first tests

Primitivity of the axis f means its first-kernel map has nonzero image Z. The adjoint on the fivefold Tate lattice surjects because the polarization there is perfect, so reduction of the connected complementary lattice is indeed $M_f=Z^\perp$. The connected fibre of the Fano surface through the base line, via contact.md §1 and fano-hecke-three.md §§3–4, maps into the identity component of this kernel. In particular compatible local divisions are available there. For scalar references the formal centre $(1,w)$ works for every $w\in M_f$, since $(1-R_t)\widetilde w$ is an actual coboundary and on the affine stabilizer reduces to $\eta$. No line is needed for those auxiliary primes. The implication from Kummer to a point uses only the original class after inclusion into the fivefold, by mastergeo.tex.

In coordinates $(d,a,b,c,z)$ the action of a rotation $x=i u+j a$ on an augmented vector is
$$
       (d,A,B,C,Z)\longmapsto
       (d,A-id,B-jd,C,Z+jA+iB-iC-ij d).
$$
The sign complement acts diagonally by $1,\chi,\chi\delta,\chi\delta,\delta$. This proves the two advertised row readings and the conjugation rules. Because $L$ is injective on the rotation plane, every stabilizer meets it trivially. The strict cyclic kernel of $H^1(G,V_f^\vee)$ vanishes by removing the linear multiple of the inclusion, then the remaining scalar component. The three classes in (1) of compressed.md are independent since their invariant matrix parts give all of $(u\mapsto a)$ and $(a\mapsto b,c)$, whereas the inclusion has nontrivial sign. The first and second are the polarization and P pullback, as claimed.

In the self-cup formula write $p=\chi_g\rho_g\xi_j$, $v=\rho_g\eta_j$, $b=\eta_g$, $t=(f_g+\phi_g)v$. Expanding the differential of $h(\xi,\eta)$ gives
$$
 h(\xi_g,b)+h(p,v)-h(\xi_g+p+t,b+v).
$$
The alternating cup contributes $h(b,p+t)-h(\xi_g,v)+h_1(b,v)$. Adding and cancelling the fixed terms gives exactly $-2h(\xi_g,v)-\phi_g h(v,v)$. The difference between any two affine solutions therefore has the asserted evaluation. Restricting a polarization from the fivefold or pulling back from an elliptic target preserves the vanishing of the local self-cup even for a degenerate form on $M_f$.

For the third test $Y\eta=0$ literally. On a local Kummer division $\lambda b_2=a(L_0)-a(L)$ the projection gives $\lambda Y b_2=-Y(a(L)-a(L_0))$. The right side is a rational point on the twisted target after killing the signs. Thus $Y X_2/\lambda$ gives the first Kummer of that point. On $v^2=x^3+d^2$ the ratio $(v-d)/(v+d)$ gives this reading up to the choice of generator. Normalization at the zero fixed value removes the constant factor in the quotient coordinate. The divisor comparison in contact.md §§2–3 gives over the row field a function of divisor $B_+-B_-\mp(D_1-D_0)$. Its norm has divisor $3(B_+-B_-)$. This proves that the tested cyclic algebra is constant, hence the required sum vanishes by reciprocity. One may enlarge the initial support to include the finite ramification of the constant. Killing both signs has degree prime to three, so this calculation detects the original sum.

## Correct normalization of the pure residue

Let $\mathcal M=\mathbf Q_3/\mathbf Z_3(1)$. Even on the kernel of the signs and line action, $g$ may act nontrivially on $\mathcal M[9]$. Consequently $c(s,g)-c(g,s)$ at commuting elements does not on its own compute the residue of a general representative. Changing c by the differential of a cochain p changes that difference by $(1-g)p(s)$ when s is the formal scalar generator.

On the centre section put $w=\widetilde w$. The pure part has restriction to the scalar subgroup
$$
 \tfrac12\mathbb B(w-\sigma^i w,\sigma^i w-\sigma^{i+j}w)
             =p(s^i)+p(s^j)-p(s^{i+j}),
 \qquad p(s^i)=\tfrac12\mathbb B(w,\sigma^i w).
$$
All other terms of the normalized test vanish on the two scalar arguments. Extend p to the section via its scalar coordinate, and subtract $dp$. The representative then vanishes on the scalar subgroup. The commutator now computes the mixed edge character, by the normalized Hochschild–Serre description or by comparing with the cup of the scalar coordinate and an ordinary character. Indeed any further coboundary with zero restriction to two scalars has restriction a character of the scalar subgroup, valued in $\mu_3$ and fixed by g. The quadratic contribution to the corrected commutator is
$$
 \tfrac12\{g\mathbb B(w,\sigma w)
                  -\mathbb B(R_g w,R_g\sigma w)\}.
$$
Since $g$ fixes the mod-three sign and $\sigma=-(1+\lambda)/2$, this is $-\tfrac14(d\mathbb B)_g(R_gw,\lambda R_gw)$. Its dependence is only on $w\bmod\lambda$ by the level-two bound. The remaining prism, linear and $d\wedge a$ terms are affine in w. Polarizing gives exactly the vanishing of the top symmetric coefficient on the splitting kernel required in §3.

A concrete test of the correction uses $T=\mathbf Z_3[\sigma]$, $\mathbb B$ the coefficient determinant divided by 9, and $R_g$ multiplication by a unit congruent to 1 modulo $\lambda$. Its multiplier on the target is the norm of that unit, so $d\mathbb B=0$. At $R_g=-2,w=1$ the uncorrected commutator is proportional to $1-4$ modulo nine. The normalized one is zero.

## Exactness at level two and higher levels

There is an elementary argument for the indicated exactness. For $\mathbb B$ itself of level two work on $D_f\rtimes G$ with
$$
 L=F^\circ(X_2)-J^{\rm lin}-\operatorname{inf}(a_{\mathbb B}),
 \qquad dL=E\cup U .
$$
The restriction $L|_{D_f^2}$ is zero literally. The inputs are both $\lambda$-multiples and $J^{\rm lin}$ vanishes there. For $r\in D_f$ put
$$
     e_g(r)=L(g,g^{-1}r)-L(r,g)
$$
where $g^{-1}r$ denotes the action. The differential on triples with two translations proves additivity in r. On $(g,h,(gh)^{-1}r),(g,g^{-1}r,h),(r,g,h)$ it gives $de(g,h)(r)=E(g,h)(r)$. Hence the projected E really is exact. The residual correction $L-e\cup U$ is a two-cocycle and its mixed component can be absorbed among the affine tests, as stated in §3.

The top derivative now descends to $G=A\rtimes C_2^2$. In $H^1(G,\operatorname{Sym}^2 M_f^\vee)$ the $z^{*2}$ coefficient is zero by commutativity on A, and the mixed $z^*E^\vee$ coefficient is a scalar inclusion, removable by a coboundary. The remaining sign types $1,\delta$ in $\operatorname{Sym}^2E^\vee$ exclude any equivariant map from A. At even higher levels the extra candidate $u c$ produces $x_3 u\wedge c$ in the first derivative. Any cancellation would require $x\wedge v$ for fixed v. Evaluation at $x=a,u$ first forces $v$ proportional to a and then contradicts linear independence of $u\wedge a,u\wedge c$. The three invariant polarizations actually used have vanishing local evaluation at every allowed precision by functoriality and duality.

The only possible affine alternating form is $d\wedge a$ with the stated target sign. The translation restriction of the obstruction $a(\partial X_2)$ is $-\phi\cup a(b_0)$. Carries from representatives of $-\lambda b_0$ are multiples of $3\lambda$, zero modulo $\lambda^3$. Thus the image in $H^2(D_f,\mathcal M)$ gives the negative of that alternating form under the half-cup convention. Both the actual local divisions and the centre sections lift integrally. This removes the last alternating term without changing the residues or local sum.

## Parity and a dyadic simplification

The first-kernel comparison of f and the singleton $f'$ shows that their relative isomorphism character takes values in $\mu_3$. On the positive group it factors through the line rotations. At a special field the line image is a two-group, so that character is trivial after killing the sign, and trivial in cohomology already by restriction and corestriction. Since both elliptics have the same deck type, the local isomorphism respects the common twist. At three the initial odd-degree extension in prymparity.tex already cuts down the line action to a two-group, and the subsequent extensions retain that property. A two-group acting on the stable grid of nine labels fixes a label, giving a valid local centre independent of the line used in the local index proof.

On a two-group the six signs for the combined parity module are $\delta,\delta,\delta,\chi,\chi\delta,\chi\delta$, so $\Delta=\chi\delta$. At two, over the odd special field D, the invariant dimension on inertia is 6 if $\delta$ is unramified. Both the inertia parity and the bit of $\Delta(\operatorname{rec}(-3))$ then vanish. If $\delta$ ramifies, choose $\epsilon$ outside $\langle\delta,\chi\rangle$ in the square classes of D, which have size at least eight. Pass to $D(\sqrt\epsilon)$. The extension is totally ramified, $\chi$ stays nonsplit and $\delta$ stays ramified. Indeed otherwise $\delta$ would become either trivial or equal to the sole nontrivial unramified quadratic character $\chi$. The inertia invariant dimension is one. The uniformizer comparison of prymparity.tex therefore gives an even-degree special factor with odd parity. Its proof requires only odd relative residue degree. No quartic switch is needed here.

Use this dyadic factor alone in the ramified case, with a multiple of $3^c$ copies of odd multiplicity. Otherwise use the ordinary odd-degree factors at all initial places and the quadratic product formula. In each case the contact copies filling out the degree have even multiplicity and a constant multiplicity modulo $3^c$, so they vanish in parity and preserve the initial sums. The total degree is prime to three and can be taken arbitrarily large of the required parity. Disjointness preserves the order, the images of all centre stabilizers and the finite residue tests. On an extra good scalar place of nonsplit sign the two elliptic parity changes both equal one and the even factor's parity is unchanged. At split sign all changes vanish. Hence one optional nonsplit site suffices to force both elliptic parities odd. Subtracting the repeated pair from the fourfold rank leaves the desired odd rank on the minority surface, since the two repeated elliptic axes are rationally isogenous and stay so after twisting.

## Lattice substitutions and stopping

The initial lattice must be paired with $T_f^\#$, not identified with its own dual. On residual inputs the perfect pairing is between $M_f$ and its ordinary dual, with the extra cyclotomic sign in the Cartier-dual slot. On higher inputs the sign change at odd powers is exactly as in mastersetup.tex. This supplies the opposite local conditions on the two lattices, including the Kummer preimage under bottom inclusion and the lifting under projection. At split scalar sites the explicit graph gives both directly. The adjoint first digits on the two sides and the transposed inverse in affineswitch.tex give the endpoint form $e_B(d_A)+(-1)^{n-1}e_A(d_B)$. Since the $d_A$ span $M_f$, the annihilator is $e_A=P d_A$ with $P:M_f\to M_f^\vee$, $P^{\rm tr}=(-1)^nP$. The transport uses the contragredient on outputs. This is also exactly the replacement needed in prism.tex at the row/column and matrix symmetry steps. In tower.tex the signed symmetric lift of P exists by lifting to $T_f^\#$ and averaging with its transpose. No inverse of the restricted polarization is required.

For the terminal minority lattice K the cyclic length-four discriminant has a unique length-two subgroup, isotropic and self-annihilating, giving $K+\lambda^2 K^\#$. The two actual elliptic factors have their principal polarizations, so the three terminal lattices are perfect independently of the polarization on the marked fourfold. The rational action algebra over the original cyclotomic field is the product claimed in §6 by partition:minority and distinctness of the two remaining characters. Retain the order by a finite precision condition before selecting the working field. The induced adjoint on the regular order preserves it by the similitude identity. The matrix and Hermitian elimination in properprecision.tex concern only the three perfect factors. In its final comparison on the original mark only the raw continuation and old equations through $q=2r+1$ are needed. These are packet:kernel, before the Hermitian row identification, and use the ordinary dual for the residual strict tests. The comparison of actual cocycles uses the fresh graph, the injectivity on old residual cocycles, and original and terminal actions to sufficient precision.

Choose r large and even clearing the rational splitting denominators in both directions. The two maps compose to $\lambda^{2r}$ and respect Kummer conditions by the integral Tate comparison in properprecision:lattices. If the projections of the length-q mark become Kummer, their composite on the mark is the bottom inclusion of its first class. The first class is therefore Kummer on the compressed variety. Inclusion into the fivefold gives the canonical class there. The last descent uses the degree-prime-to-three result cited in the paper.

## Reproduction

[compressed_audit.py](compressed_audit.py) uses the full inhomogeneous cocycle equations on the 36-element group, including all cyclic restriction conditions, independently of C30's generator calculation. [compressed_audit.txt](compressed_audit.txt) records the invariant and cohomology dimensions, 81 stabilizers, and 4,374 scalar commutators modulo nine, of which 1,944 exhibit the missing cyclotomic correction before normalization. Of these, 2,187 have action reducing to the identity, and 972 of that subset require the correction. The examples and counts supplement the arguments above. They do not establish the imported geometric or global arithmetic inputs.
