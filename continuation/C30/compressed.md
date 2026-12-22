# First-lift tests on the complement of the contact axis

Work under the hypotheses of `contact.md`, `parameter.md`, and `local_contact.md`, with nontrivial $\delta$ independent of $\chi$. We retain the cited Fano and first-kernel identifications. Here the letter E denotes the residual three-space, not the cyclotomic field. Sections 1–4 treat the initial tests in `basejoint.tex`. Sections 5–6 describe parity and the lattice choices for the later steps.

## 1. The fourfold and its centres

Use the rationally defined elliptic axis f reducing to z, and put $T_f=\ker(f^\dagger:T\to T_{\rm ell})$ with the sign convention of `mastersetup.tex`. This is the saturated Tate lattice of the connected complementary fourfold. The character on the source of f is chosen by descent of the axis. The adjoint is surjective on integral Tate lattices since f is primitive and T has perfect polarization. On the first kernel,
$$
            M_f=Z^\perp=E\oplus Z,\qquad
            E=\mathbf F_3^3,\quad Z=\mathbf F_3 z .
$$
Up to conjugacy the finite joint group is $A\rtimes\langle\chi,\delta\rangle^\vee$ with $A=\{x:\sum x_i=0\}$. This uses `repeatedmixed:group`. The central groups and signs in this note are the actual order-two characters, with the complement to A chosen by coprime splitting. The prime-to-three complement can be taken to fix the base label $\ell_{12}(0,0)$ after changing labels. Indeed the 12-grid is an affine torsor for A, so its action has a fixed point by averaging. Normalize the section $E\to M_f$ compatibly with these signs using the signed permutations of `definitepair:model`. A possible rotation of the signs is removed by rotation conjugation, since the projection of the prime-to-three complement to the translation quotient $V/A$ is a crossed homomorphism and $H^1$ vanishes there as well. The line cocycle based in this grid takes values in $M_f$. Its value modulo Z at a rotation x is $Lx$, where $L=\operatorname{diag}(-1,1,0)$.

Use the following table, with $u=(1,1,1),\ a=(1,-1,0),\ b=(1,1,0),\ c=e_3$.
$$
 \begin{array}{c|cc|ccc|c}
           &u\in A&a\in A&a\in E&b\in E&c\in E&z\\\hline
  \text{sign}&\chi&\chi\delta&\chi&\chi\delta&\chi\delta&\delta .
 \end{array}
$$
Rotations fix Z and send $v\in E$ to $v-(x\cdot v)z$.
In particular
$$
            Lu=-a,\quad La=-b,\quad
         \theta=u\cdot\eta,\qquad m=a\cdot\eta ,
$$
where the last two are characters of signs $\chi\delta,\chi$, respectively. The first detects the row cubic, the second the column cubic.

The repeated-copy problem disappears rationally in $T_f$. The pure part consists of the norm-six axis perpendicular to f inside the repeated plane, and the singleton. For true scalar projections on the complement take $P=g^\dagger|_{T_f}$ and $Y=y^\dagger|_{T_f}$ using the maps in `contact.md`. The latter is the restriction of the singleton adjoint divided by a unit times $\lambda$, since $y=(f'-f)/\lambda$. Hence both are equivariant after the appropriate target twists. Their rows on reduction are u and c up to scalar, with the same sign. In particular
$$
                  P\eta=\theta,\quad Y\eta=0 .
$$
Their two positive characters differ by a nontrivial cube-root character with first digit a nonzero multiple of $x_3$ on A. The whole polarization restricted to $T_f$ need not be perfect. Its first symmetric form is the dot product on E, up to a unit.

Use the affine space $V_f=\mathbf F_3\oplus M_f$, where $g(s,v)=(s,\rho_g v+s\eta_g)$, and the signed $D_f=V_f\chi$ as in `basejoint.tex`. For the scalar reference centres allow all $r_w=(1,w)$ with $w\in M_f$. At their stabilizers take the section
$$
                     (1-R_t)\widetilde w
$$
for an integral lift $\widetilde w\in T_f$. This has first cocycle $\eta$ on the stabilizer, is Kummer at every length, and obeys the same frame comparison as an actual line. These centres span the required augmented space. The nine original line labels in the 12-grid alone would miss the c coordinate. On the old places take smooth local points on the distinguished curve C from `local_contact.md`, avoiding its finite exceptional set. The Kummer lifts of `basejoint.tex` §1 lie in $T_f$, because the points on the twisted Fano fibre map to zero by f and their differences from the fixed base line lie in the connected kernel. Indeed the whole fibre of f through the line is connected by `contact.md`, and the compatible divisions can be chosen in this connected abelian subvariety.

## 2. Linear dual tests

The obstruction in $H^2(k,D_f)$ to the affine equation of `basejoint:equation` is zero assuming the local solutions above. Here $k=\mathbf Q$ or a disjoint working field retaining the indicated signs. To see this, the strict kernel in the dual $H^1(k,V_f^\vee)$ vanishes. By Chebotarev any everywhere locally trivial cocycle descends through the finite line-and-sign group and restricts trivially in cohomology to every cyclic subgroup. It suffices to restrict to A by coprime index.

Write $d$ for the projection to the first coordinate of $V_f$, $w_0$ for the dual of z, and identify $E^\vee$ with E by the dot product. The action on the dual is triangular. In particular
$$
      r_x t=t-(t\cdot Lx)d,\quad
      r_x w_0\equiv w_0+x\bmod d \qquad (t\in E).
$$
A locally trivial cocycle has no $w_0$-component, and its E-component is a linear map $T:A\to E$ carrying each x into $\langle x\rangle$. Thus T is a scalar times inclusion. Subtract a coboundary from $w_0$, then remove an arbitrary remaining d-character using the first identity and injectivity of L on A. This proves the assertion by Poitou–Tate, as in `basejoint:absolute`.

More generally any cocycle on A has zero $w_0$-component. Indeed if that component is the character j, commutativity forces $j(x)y=j(y)x$ for all $x,y\in A$. The allowed linear T then satisfy
$$
                     T(x)\cdot Ly=T(y)\cdot Lx
$$
and are taken modulo multiples of inclusion, by the same calculation. The symmetric condition suffices by using the quadratic scalar correction $-T(x)\cdot Lx/2$. Under the two signs, invariant T send u into $\langle a\rangle$ and a into $\langle b,c\rangle$, automatically satisfying the displayed condition. The inclusion has nontrivial sign $\delta$. Consequently the three invariant classes are represented by
$$
  T(x)=Lx,\qquad T(x)=(u\cdot Lx)u,\qquad T(x)=(u\cdot Lx)c .       \tag{1}
$$
These are exactly the linear residue-free tests for all centres. Indeed on the kernel of the signs and line action the residue of a linear test is its evaluation on $(1,w)$; all vanish exactly when the test inflates. Conversely an inflated linear test vanishes on each stabilizer, since its intersection with A is trivial by injectivity of L there.

### The first two tests

They come from integral equivariant symmetric forms h on $M_f$ obtained by reduction of actual polarized pairings on $T_f$, respectively the full polarization and pullback along P. Write the corresponding dual cocycle as
$$
         Y_h(g)=(-h(\eta_g,\eta_g)/2, h(\eta_g,-)).
$$
The local obstruction pairing of the affine solution against this cocycle sums to zero. Here is an explicit verification that also allows degenerate h. Use a fixed splitting at length two and put $X_2=\eta+\lambda\xi$,
$B=(\phi,\phi\eta-\xi)$, $F_g=f_g+\phi_g$ in the notation of `basejoint:equation`. The true alternating pairing at length two can be written
$$
 [(x,x'),(v,v')]=h(x,v')-h(x',v)+h_1(x,v)
$$
up to an overall fixed sign, with $h_1$ alternating. In a cup evaluation at $(g,j)$, put $v=\rho_g\eta_j$. Then
$$
 \begin{split}
    \langle B\cup Y_h\rangle(g,j)
             &=-\tfrac12\phi_g h(v,v)-h(\xi_g,v),\\
    2\langle B\cup Y_h\rangle(g,j)
             &=[X_2\cup X_2](g,j)
                   +d(h(\xi,\eta))(g,j)+h(f_gv,v)-h_1(\eta_g,v).
 \end{split}                                                     \tag{2}
$$
The second equality follows from $\xi_{gj}=\xi_g+\chi_g\rho_g\xi_j+F_gv$. The last two terms are fixed global cochains independent of the local solution. Subtract (2) for any global affine solution without local conditions. The local Kummer self-cup is zero by local duality, and the global cup has zero sum by reciprocity. This proves the required cancellation.

### The third test

The third cocycle in (1) is $\theta c$ with zero scalar entry. On $T_f$, the actual Y projection has first class zero, hence the second coordinate of $Y X_2$ divided by $\lambda$ is an ordinary first cocycle. In a fixed splitting its value is $c\cdot\xi$ plus a fixed linear function of $\eta$, so subtracting two affine solutions cancels that function. The cup of the global solution with $\theta$ sums to zero.

For the local solutions pass to the fixed field K killing both signs, of degree prime to three. It suffices to prove zero there on the base changes of the same local choices. On the affine curve the projection is the first Kummer of the point $y$ of `contact.md`, with the division $Y X_2/\lambda$ coming from its first class zero. On the scalar targets over K the quotient by the deck action has coordinate the ordinary ordinate of a model $v^2=x^3+d^2$, normalized by d. One can use $d\in K^\times$ since the first kernel is rational. On a cubic twist d scales by the twist parameter or its inverse. The first Kummer value is represented up to inversion by $(v-d)/(v+d)$, since the product of the two factors is $x^3$ and $v-d$ has divisor three times a generator minus three times the origin. Thus on the distinguished curve this is $h_y$ of `contact.md` §4 up to a fixed factor. Equivalently use the ratio of the two nonzero fixed values of $\gamma_y$, normalized to value one at the zero fixed value. This description is unchanged by the scalar twists.

The cyclic algebra $\theta\cup h_y$ is constant on C. Over the cyclic row field $T/K$, the divisor $B_+-B_-$ is linearly equivalent to $\pm(D_1-D_0)$ by `contact.md` §§2–3. Take a function realizing that equivalence over T. Its norm has divisor $3(B_+-B_-)$, as the conjugates of $D_1-D_0$ sum to zero. Thus $h_y$ differs from the norm by a constant, proving the assertion and the zero sum.

These calculations deal only with the **linear** part of the simultaneous conditions. They use a single set of contact local points with compatible divisions.

## 3. Reducing the pure conditions at a residue-free test

Use the group of alternating deck-invariant forms $\mathbb B$ and the level convention of `master:pure` on $T_f$. Retain from `basejoint.tex` the prism, exact-class and residue constructions, which use the deck pairing rule and the affine equation, not unimodularity. Assume that a combination of an exact pure test with $\operatorname{level}(d\mathbb B)\le2$, an affine alternating test $\Omega$ and a linear test has zero residues at **every** centre above.

First, the only possible affine alternating form is a multiple of
$$
                               \Omega=d\wedge a .                 \tag{3}
$$
Indeed the sign table also allows $w_0\wedge\langle b,c\rangle$, but taking differences under A modulo d excludes these two terms since $x\wedge t=0$ for all $x\in A$ forces $t=0$.

Let $G_0$ be the kernel of the line action and signs. All centres are available on $G_0$. In (3) the scalar component of the local line cochain at twist zero is zero. Consequently the affine residue in `basejoint:residue` has degree at most one as a function of w. This also holds for the linear test and the prism and primitive corrections to the pure residue, by their affine dependence at a fixed scalar.

For precision, take the formal scalar generator $s$ acting by $\sigma$ and $g\in G_0$ with no twist. They commute. Use $W=(1-R_t)\widetilde w$. In the commutator evaluation of the pure two-cochain the contribution from $2F^\circ$ is
$$
 \begin{split}
 &\mathbb B(\widetilde w-\sigma\widetilde w,\,
                     \sigma\widetilde w-\sigma R_g\widetilde w)
   -\mathbb B(\widetilde w-R_g\widetilde w,\,
                     R_g\widetilde w-R_g\sigma\widetilde w)\\
 &\hspace{6mm}=\mathbb B(\widetilde w,\sigma\widetilde w)
                       -\mathbb B(R_g\widetilde w,R_g\sigma\widetilde w).
 \end{split}
$$
This uses only alternation and invariance under $\sigma$. To read off the residue one must first kill the restriction to the scalar subgroup, as $g$ need not act trivially on higher roots of unity. Subtract $dp$ with
$$
        p(s^ig)=\tfrac12\mathbb B(\widetilde w,\sigma^i\widetilde w).
$$
Indeed $dp(s^i,s^j)=F^\circ(s^i,s^j)$ by the displayed expansion on scalar arguments. The other terms including the linear and alternating tests restrict to zero there, by normalization and alternation. The corrected commutator contributes
$$
 \tfrac12\{g\mathbb B(\widetilde w,\sigma\widetilde w)
                    -\mathbb B(R_g\widetilde w,R_g\sigma\widetilde w)\}
  =\tfrac12(d\mathbb B)_g(R_g\widetilde w,\sigma R_g\widetilde w).
$$
It now reads the residue character up to the common cup sign, by the scalar edge map in `basejoint.tex`, “Changes of frame”. Since $\sigma$ is an affine linear combination of 1 and $\lambda$ with unit coefficient on $\lambda$, and $R_g$ acts trivially modulo $\lambda$, the resulting quadratic term is a fixed unit times
$(d\mathbb B)_g(\widetilde w,\lambda\widetilde w)$. The symmetric quadratic part on $M_f$ must vanish, by taking the sum at w and $-w$ and subtracting twice the value at zero. Thus $d\mathbb B$ has level at most one on $G_0$.

Its remaining top term is a cocycle on the finite line-and-sign group with values in $\operatorname{Sym}^2(M_f^\vee)$ with trivial output sign, since $\lambda$ cancels the cyclotomic sign from the target. This group has zero first cohomology. To see this restrict to A and decompose into $w_0^2,w_0 E^\vee,\operatorname{Sym}^2 E^\vee$. A cocycle cannot have a $w_0^2$-term since commutativity would give $j(x)y=j(y)x$ for its coefficient j. The $w_0 E^\vee$-term is a linear map t with $x\,t(y)=y\,t(x)$ in the symmetric square. Because A has dimension two this forces t to be a scalar times inclusion, removable by a coboundary from $w_0^2$. The residual cocycle in $\operatorname{Sym}^2 E^\vee$ can be averaged over the signs. There are no equivariant maps from A of signs $\chi,\chi\delta$ to this square of signs $1,\delta$.

Subtracting a level-two alternating form with this top coboundary now reduces $d\mathbb B$ to level one everywhere. Such a form exists by the elementary two-layer expression in (2) for arbitrary symmetric h and $h_1=0$. It contributes zero to the local sum on the contact lifts. Indeed with pure form itself of level two the degree-three cochain $D^\circ(X_2)$ has the global primitive $F^\circ(X_2)$ of `basejoint.tex`, so the pure value is identically zero for every globally compatible change.
Here is a direct check that its universal prism class E is exact. On $D_f\rtimes G$, take
$$
      L=F^\circ(X_2)-J^{\rm lin}(U)-\operatorname{infl}(a_{\mathbb B}),
                     \qquad dL=E\cup U.
$$
On two translations $L$ vanishes, since both $X_2$ inputs are divisible by $\lambda$ and the prism term vanishes there. For $g\in G,r\in D_f$ put
$$
      e_g(r)=L(g,{}^{g^{-1}}\!r)-L(r,g).
$$
Here the superscript denotes the action. Applying $dL$ to the triples
$(g,{}^{g^{-1}}\!r,{}^{g^{-1}}\!t),(r,g,{}^{g^{-1}}\!t),(r,t,g)$
shows that $e_g$ is additive in r. Apply it next to
$(g,h,{}^{(gh)^{-1}}\!r),(g,{}^{g^{-1}}\!r,h),(r,g,h)$
with signs $+,-,+$. The sum gives $de(g,h)(r)=E(g,h)(r)$.
Thus subtracting a level-two test preserves exactness of the pure tests.

The change in primitive, after including the exact correction $e\cup U$, is a two-cocycle on $D_f\rtimes G$. Its restriction to $D_f$ is represented by a Galois-invariant alternating form by divisibility of $\mathbf Q_3/\mathbf Z_3(1)$. Subtract its half cup on the tautological cocycle. The cross term in Hochschild–Serre is a one-cocycle in $D_f^*$, represented by a cup with the same tautological cocycle, and the remaining class is from the base field. The primitive change is therefore absorbed into an affine alternating test, a linear test and a base class. This argument also applies if a different linear choice of e is made.

### Pure forms with derivative of level one

For a form of level n its top coefficient is the pairing after multiplying one entry by $\lambda^{n-1}$. It has target sign $\chi^n$ and is symmetric for n even, alternating for n odd. If $n>1$ and $d\mathbb B$ has level at most one, this coefficient is invariant. For n odd there is no such nonzero coefficient, by the same calculation as (3) with d absent. For n even the space of possibilities is
$$
                    \langle a^2,b^2,bc,c^2\rangle .
$$
Indeed $w_0^2$ is excluded by A and $w_0 E$ by signs. The polarization on the full fourfold and the pullbacks via P and Y supply integral invariant forms with top terms the dot product, $u^2$ and $c^2$. Hence the only extra term, modulo these three, is $u c$.

The term $u c$ cannot occur at level $n\ge4$. Take the symmetric cross pairing of the two scalar targets, using compatible geometric identifications and the usual elliptic pairing. This realizes the top term. On the positive group the two scalar characters differ by a cube-root character with first digit a nonzero multiple of $x_3$. Thus the first derivative at level $n-1$ of the cross pairing is a nonzero multiple of
$$
                             x_3\,u\wedge c .
$$
For instance identify the target Tate lines over $\mathcal O$, use the alternating form
$\langle P v,Yw\rangle+\langle Yv,Pw\rangle$, and expand after multiplying Y by $1+\lambda\psi$ modulo $\lambda^2$. The two terms acquire opposite signs by skew-adjunction of $\lambda$. A lower correction killing this derivative must have a level-$(n-1)$ top coefficient in $\bigwedge^2 M_f^\vee$ with output sign $\chi$. On A every such coboundary is $x\wedge v$ for a fixed $v\in E^\vee$, from the $w_0\wedge v$-term. At $x=a$ this forces v to be proportional to a. At $x=u$, $u\wedge a$ and $u\wedge c$ are independent, a contradiction. Subtracting the three invariant forms successively gives only level two or lower.

The invariant actual polarizations at arbitrary depth have zero local value by local Kummer duality as in `basejoint.tex`. At level two or lower use the primitive observation above. Thus, conditional on the prism and residue identities for this lattice, a residue-free combination reduces to a linear test and (3). In particular the sole quadratic term left to evaluate is (3) with a compatible linear correction. The sign hypotheses and use of all centres are essential in this reduction.

## 4. The remaining affine alternating form is a lifting obstruction

In fact the term (3) imposes no further condition. Use the semidirect product $D_f\rtimes G_k$, with its tautological $D_f$-cocycle, the fixed global affine solution $B_0$, and the resulting universal twisted scalar and two-layer cocycle $X_2$ as in `basejoint:prism`. On this group take the obstruction
$$
        \partial X_2\in H^2(D_f\rtimes G_k,M_f)
$$
to lifting $X_2$ through the third layer. The coefficient module is $M_f$, since the two powers of the sign cancel and the scalar twist is trivial on the first kernel. The linear row a on $M_f$, given by the dot product against $(1,-1,0)$, is equivariant with target $\mu_3$. Consider the class $\mathcal A=a(\partial X_2)$ with its image in $\mathbf Q_3/\mathbf Z_3(1)$.

On the translation subgroup write $U=(\phi,b_0)$ for the tautological cocycle. There $\eta=0,\ X_2=-\lambda b_0$, and the representation acts as $1+\lambda\phi\bmod\lambda^2$. Lift $X_2$ by $-\lambda\widetilde b_0$, using any additive representatives of the residue basis with coefficients in $\{0,1,2\}$. Carries are multiples of $3\lambda$, hence zero in the third layer. The differential divided by $\lambda^2$ on the translations is
$$
                       -\phi(g)b_0(j).
$$
It follows that $\mathcal A$ restricts to the negative of the alternating class (3), in the convention of the half cup. This calculation does not require a global third layer.

Consequently a residue-free test with coefficient on (3) can be reduced by adding the corresponding multiple of $\mathcal A$. Its restriction to translations now vanishes. By the split-extension argument in §3 it is a sum of a linear test and a base class. On every formal scalar centre the universal $X_2$ lifts integrally by $(1-R_t)\widetilde w$, so the restriction of $\mathcal A$ is zero there and no residue condition changes. Likewise $\mathcal A$ evaluates to zero at the actual contact-curve local solutions, by their compatible Kummer lifts. The remaining linear test vanishes in the summed evaluation by §2, and the base class by global reciprocity.

This proves the vanishing of every residue-free combination of the initial tests on the compressed fourfold, subject to the cited geometric, prism and residue inputs. The first affine centre construction can now use the finite list of all $w\in M_f$, with the original nine labels only at the places where they are useful. Spanning, centre lifts and the residue-free assertion are the inputs to the linear algebra in `basejoint.tex`. The observation here does not by itself check the interpolation arguments on the nonperfect lattice. The absolute parities of each of the three components, the later switches, finite precision and the actual finiteness hypotheses remain separate tasks.

## 5. Choosing the three parities

Use the local index computation and field selection of `prymparity.tex`, with the **singleton elliptic curve** $E'$ in the role of its majority elliptic curve. Denote the repeated elliptic isogeny class by $E_0$ and the minority surface by W. These are defined over $\mathbf Q$. Indeed the distinguished axis f is rational as an elliptic subvariety, and the perpendicular line in the repeated plane is rational too. Their elliptic curves are isogenous over $\mathbf Q$. One way to see the last assertion is that their positive Galois scalar is the same. A map between the two exists over the cyclotomic field, and averaging with conjugation gives a nonzero rational map after multiplying by $\lambda$ if necessary. This is unchanged by simultaneous scalar twisting. Thus
$$
                   J_t \sim W_t\times (E_0)_t^2\times E'_t ,
$$
and the four-dimensional complement in `prymparity:main` has parity equal to that of $W_t$.

At all the special local fields used in the parity calculation the line image has two-power order. For the prime three take the preliminary odd-degree extension in the proof of `prymparity:three` killing the three-part of the line image. The subsequent extensions preserve the two-power property, as do the dyadic modifications in the assembly of `prymparity:main`. At infinity it is automatic. A two-group acting on the 12-grid fixes one of the nine lines, since the grid is globally stable. Use this line for the local lift, with the very same uniformizer or other scalar prescribed in that calculation. It has a centre in $M_f$. The special local index computation is a property of the variety and the scalar, independent of the choice of a fixed line for the lift.

Over each such field $E_0$ represented by f and $E'$ are isomorphic compatibly with scalar twists. Indeed their first residual lines are both z, and their positive ratio is the cube-root character factoring through the rotations by `repeatedthree:shape` and `repeatedmixed:group`. Thus their relative character on the cyclotomic extension vanishes. The remaining relative character takes values in $\mu_3$, since the reductions over the local base agree. It is a coboundary by the prime-to-three index. Equivalently take an isomorphism of the two geometric majority elliptic curves, whose Galois multipliers are units of the Eisenstein integers. The first-kernel comparison and the scalar ratio give exactly these assertions. In particular the two local $\lambda$-indices agree.

A direct dyadic choice suffices in this family. At two let $D/\mathbf Q_2$ have odd degree, cutting the line, cyclotomic and the two original second-kernel actions down to a two-group as in `prymparity:inertia`. By the sign table the combined first-kernel representation $U=M\oplus E'[\lambda]$ on this group has characters
$$
                   3\delta,\quad\chi,\quad 2(\chi\delta)
$$
where the coefficients denote multiplicities. Indeed the additional quotient $M/M_f$ is dual to z. Consequently $\Delta=\det U=\chi\delta$. When $\delta$ is unramified at two, inertia fixes all six dimensions and the dyadic reciprocity bit $[\Delta(\mathrm{rec}_D(-3))]$ is zero. Use the ordinary assembly in this case.

When $\delta$ is ramified, choose a square class $\epsilon$ of D outside the span of the classes defining $\delta,\chi$. Such a class exists since D has at least eight square classes, already by restriction from $\mathbf Q_2$ and odd degree. Then $D'=D(\sqrt\epsilon)$ is totally ramified. The cyclotomic character stays nonsplit and $\delta$ stays ramified, since neither $\delta$ nor $\chi\delta$ becomes trivial. Thus $\dim U^{I_{D'}}=1$, and `prymparity:inertia` gives odd combined index at a uniformizer. Use the dyadic-only assembly in this case. In particular the general dyadic resolvent or inertia-group analysis is unnecessary here.

Here are the details of adapting the global field assembly to the contact data. As in `prymparity.tex` fix the finite quotient, all order tests and the finite list of residue-free combinations first. Choose $3^c$, $c\ge1$, killing their values. In the ordinary assembly use $3^c$ repetitions of a special odd-degree local field at each initial place, including the real field at infinity. Take the total degree N odd. In the dyadic-only assembly use $3^c$ copies of $D'$ at two, no special fields elsewhere, and take N even. In either case take N sufficiently large and prime to three. Fill the remaining local degrees by copies of the ground completion with **one identical contact point and frame**. Their count is even and congruent to N modulo $3^c$ at every initial place. Thus their parity contributions cancel and the residue-free sums still vanish by §§2–4. The special contributions vanish in the finite tests by their repeated multiplicity. The order and test data, and the stabilizer images of all the affine centres, are retained by the same disjointness argument as in `prymparity.tex`. One may simply impose a totally ramified field of degree N at a single extra good prime unramified in the entire fixed extension. Any common field would have its full degree at this completion and be both totally ramified and unramified, hence trivial. There are no new exact terms since restriction followed by corestriction multiplies by N. This choice is made before increasing the requested marked precision.

At further good scalar ramification places the parity change is dimension modulo two for negative sign, zero for positive sign, by the local calculation in `properprecision:oddcase`. Consequently the two elliptic parities agree. The combined index calculation of `prymparity:main` gives odd parity for $W_t$ independently of the optional good negative-sign prime. At that prime a Frobenius of two-power order fixes a 12-grid line and all the relevant additive residue characters there vanish. Include it or omit it to make **both** elliptic parities odd. Subsequent split changes preserve all three parities. This reasoning uses the precise local index, disjointness and global duality inputs of those sections, including their finiteness hypotheses if ranks are used.

## 6. Lattices in the marked interpolation and stopping steps

The complementary fourfold, denoted here by B, has the signed Tate lattice $T_f$; its dual lattice $T_f^\#$ comes from $B^\vee$ via the restricted polarization. The first lift in §§1–4 does not make the polarization perfect. To apply the marked machinery on this lattice keep the following distinctions.

* On the initial **marked** lattice, use $T_f^\#$ as partner in every dual testing slot. This is the dual-lattice version explicitly stated at the beginning of `affineswitch:local`. The two residual modules are $M_f$ and its linear dual, with the prescribed twist $\chi$ on a Cartier-dual slot. In higher layers the pairing is the one in `master:setup` between dual lattices, including the sign change at odd powers. Kummer annihilation, the bottom-inclusion preimage property and higher projection hold for an abelian variety and its dual independently of polarization degree. At new scalar places this is also visible from `affineswitch:graph`. The two first-digit operators are adjoints. The continuation, balance and transpose identities use the two opposite lattices on the two sides.
* For “Precision of the pure conditions” in `basejoint.tex`, the alternating forms correspond to self-adjoint maps from $T_f$ into $T_f^\#[1/3]/T_f^\#$, with adjoint taken through the perfect pairing of the two lattices. Lift on an integral basis and average with the adjoint. The Smith and Nakayama arguments on the constraint rows apply unchanged. The divisible part is given by rational equivariant maps. Multiplication by a suitable $3^a$ gives an integral map from the marked lattice to its dual; by the same Tate argument this comes from a homomorphism $B_t^\chi\to(B_t^\chi)^\vee$ tensored with $\mathbf Z_3$. The unramified or local Kummer pure evaluation then vanishes by the Weil pairing of dual Kummer images on $3^a$-torsion. In particular the finite list of pure tests can be fixed before choosing the working field and the later precision.
* In `affineswitch:annihilator` and the matrix argument of `prism.tex`, write every bilinear coefficient as a map $P:M_f\to M_f^\vee$, where the right side is the **ordinary linear dual**. Its adjoint sign means $P^{\rm tr}=(-1)^nP$ for the associated bilinear form. For instance $\beta(d_A,e_B)+(-1)^{n-1}\beta(d_B,e_A)$ is $e_B(d_A)+(-1)^{n-1}e_A(d_B)$. The spanning argument gives $e=P d$ with the same transposition sign. The transport of e uses the dual action. The last identity with first digits reads $P f=f^\vee P$ and the corresponding constant-column term uses $f^\vee$, the first digit on the dual lattice. In `tower.tex`, “Removing affine readings” and `master:deltazero`, lift P to a map $T_f\to T_f^\#$, then average with its signed transpose. Such a lift exists because the pairing between these two lattices is perfect. The displayed alternating correction there uses the pairing of the lift against the original argument. Its level, sign and cancellation are unchanged by this substitution. In particular no inverse of the restricted polarization is used in forming a residual row. All the pure forms themselves are alternating forms on $T_f$.
* For the **terminal factors** use perfect lattices. On W, if K is its integral lattice in the fivefold, the discriminant $K^\#/K$ is cyclic of length four by `repeatedmixed:inertia`. Its middle subgroup is its own annihilator, so $K+\lambda^2K^\#$ is stable and self-dual, realized by quotient by that isotropic subgroup as in `properprecision:lattices`. For both elliptic factors use their ordinary principal polarizations. In particular one need not force a self-dual lattice for the original restricted polarization on B. Take actual isogenies between B and this product, clearing denominators at three, or choose a common $\lambda^r$ in both directions on the rational splitting. These maps preserve Kummers, by the Tate argument in `properprecision:lattices`, with sign $\chi^r$; their composites are $\lambda^{2r}$. The bottom-inclusion proof there uses just this identity and the free-lattice comparison, with $q=2r+1$.
* More explicitly in the conjugate-first convention put $x=\lambda(g-H(f,g)f/3)$, where H is the Hermitian form. This vector is integral since $H(f,g)\in\lambda\mathcal O$, and its norm is 6 by the Gram determinant. Then $x^\dagger|_{T_f}=-\lambda P$, and $f'{}^\dagger|_{T_f}=-\lambda Y$. Thus the coefficients of the elliptic projections on their ordinary lattices have denominators dividing $\lambda$ and $\lambda^3$, respectively, since the norms are 6 and 9. The projection to W lies in $K^\#$, and $\lambda^2 K^\#\subset K+\lambda^2 K^\#\subset\lambda^{-2}K$. One can take $r=3$ in both directions with sign $\chi$, or $r=4$ to avoid any sign change.
* Over $\mathbf Q(\zeta)$ the positive rational order on B spans $M_2(F)\times F\times F$, $F=\mathbf Q_3(\zeta)$, by `partition:minority` for W and the distinct characters on the two remaining elliptics. This uses the initial cyclotomic field itself. Retain the order under disjoint extension as in `partition:four`. One may compute adjoints in the regular order using the product polarization on the three perfect lattices. The similitude identity on the action matrices keeps the order stable under those adjoints. The recording argument in `properprecision:records` uses perfect trace matrices on these **three factors**, the abstract regular order and the dual testing modules; it uses the marked lattice for continuations and comparing the finitely many projected cocycles. Only the unpolarized kernel comparison `packet:kernel` is used on the marked lattice itself. The Hermitian square rows are formed on the three perfect factors. Thus the nonperfect marked lattice enters with its dual as above, not as a fourth factor on which a self-pairing is assumed. Include both marked lattices and every factor in the finite residual field and precision constraints.

Subject to the general interpolation, path extraction, pure-test identities, recording and finite stopping arguments of `basejoint.tex`, `affineswitch.tex`, `tower.tex`, `prism.tex` and `properprecision.tex` with these dual-lattice conventions, §§1–5 therefore supply the inputs to **one common twist** on which the compressed mark is Kummer. In particular use all the 3-primary finiteness assumptions for the twists and signs in those arguments and in `prymparity.tex`. A sufficient hypothesis is finiteness for the resulting signed twists of the original fivefold over the actual working fields, hence also their isogeny factors. The inclusion $B\hookrightarrow J$ takes this mark to the canonical one, giving a point as in `fano:point`. Descend by the stated prime-to-three theorem. This is a proposed conditional positive proof for the remaining nonradical 6,9 variable-sign row. It presupposes the preceding geometric reductions and the arithmetic machinery; it is not an independent proof of their general statements.

**Checks.** `check_compressed.py` and `compressed.log` verify the four finite group computations by generator relations, all 81 affine stabilizers, 2,048 algebraic self-cup comparisons, 6,561 normalized scalar residue checks modulo nine and the first-order obstruction to a deeper scalar cross term. These tests do not verify the period, interpolation or global arithmetic theorems.
