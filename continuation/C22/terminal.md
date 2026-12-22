# C22. Higher scalar coefficients in the last norm comparison

Snapshot 8983a79. This appendix uses the notation of C09/terminal.md and C16/terminal.md, and the first-space hypotheses of C24/grassmann.md. It is independent of the alternative choices in §6 of C24/grassmann.md. The input prime theorem and frozen lemma are `paper/normprimes.tex` and `paper/frozensplit.tex`. All assertions below are conditional on those inputs, the actual signed axes, the preliminary first spaces, and the specified old lifts. No new prime theorem or estimate is needed.

**Main result.** One can meet the compact comparisons of C16/terminal.md simultaneously even when $H=s\cup v-\theta\cup q$ has nonzero local invariant at some $d=0$ places. In particular it is unnecessary to avoid the marked split toric copies on this account. A stronger version continues the *two-layer* $s$ on its elliptic curve literally at old places, with the scalar frames fixed by the ordered $d$-norm. Under the minimal first spaces one may also prevent any independent old $\theta y$ shift when solving the final affine pair. This gives a direct proof with the two actual elliptic maps, bypassing the lower comparison on the other neighbor factors. Section 7 gives a direct reduction of every opposite first test to $vz+ub$ modulo known Kummers under the odd scalar bound of C24. All the norm prescriptions are imposed on **one** pair of primes, after the auxiliary site has been fixed.

## 1. Datum and compact identity

Let $K=k(\mu_3)\ne k$, $L=k(\sqrt[3]D)$ the odd cubic plane field, and $G^\dagger=G_{KL}$. Let $d\in Z^1(k,\mathbf F_3(\chi))$ define this cubic labeling as in C09. Write $\psi=\tau'-\tau$ for the oriented change of scalar, a Kummer character with values in $\mu_3$. Here the sign convention is incorporated in the exponent on the parameter, so $\psi=\kappa_3(A)$ with $A=(T'/T)^{\pm1}$. At each old place of the norm problem we have a specified local root of $A$ (the scalar frame). With a common global geometric cube root write its ratio to that local choice as $\zeta^{c_v}$, so that $\psi=\partial c_v$ locally and transport to the new coordinates is $1-\lambda c_v$ at first order. At any old split place with $d=0$, this root must still be chosen. Only the pair of local parameter and root, up to changing by a global choice of geometric root, matters. The approximation of the ordered plane fixes this pair to any prescribed finite precision. In checking that fact one includes the base rescaling used in C09 §2 in the local root. A unit sufficiently near one has a cube root near one. This follows by Hensel, also above three.

Let $\mathcal H$ be a finite-dimensional space of normalized two-cocycles with **trivial** $\mathbf F_3$ coefficients, spanned by products of old additive characters. Our applications use $s\cup v-\theta\cup q$, or $s\cup v,\theta\cup a$. Include all their input characters in the original finite data before choosing the two primes. At the fresh places $o,p,q_{\rm pr}$ all the inputs vanish locally. All old additive characters under consideration are split there by the frozen prescriptions. Here $q_{\rm pr}$ is a prime, distinct from the test variable $q$.

For $H\in\mathcal H$ let $T_H$ be any global two-cochain with
$$
                   \partial T_H=-\psi\cup H.
$$
Such a cochain exists by cohomological dimension at three. We may use a fixed finite ramification set containing all the prescribed places and fresh sites, as in the usual relative pairing. For the applications one can take the displayed cochains of C16 or §4 below. Assume $T_H$ is zero at the fresh sites and unramified away from the prescribed and fresh sites. The desired compact value is
$$
                 e(H)=\sum_{\rm old}\operatorname{inv}_v
                             (T_H+c_v\cup H).
                 \tag{1}
$$
Throughout, terms at places outside the finite list are zero by unramifiedness. Enlargements of that list with old unramified data are discussed in §3. Any two such choices have the same value by reciprocity. It suffices to work over $K$ and sum over its places, since this multiplies the value over $k$ by two. In particular $\psi$ is literally zero on old positive local groups.

Take $N=3^a$, for $a$ sufficiently large. For every $H\in\mathcal H$ we can fix *old* cochains
$$
 W_H\in C^1(k,\mathbf Z/N),\qquad
               \partial W_H=(N/3)H .                               \tag{2}
$$
Indeed the finitely many nonzero local classes of $H$ map to zero in $H^2(k_v,\mathbf Z/N)$ for large $a$. By local duality the dual map is $\mu_N(k_v)\to\mu_3(k_v)$, raising to $N/3$, eventually zero at each finite place. At infinity use odd order. Global degree two injects into the product for these coefficients. By Poitou–Tate the kernel is dual to the locally trivial subgroup of $H^1(k,\mu_N)$, which is zero. A locally trivial cocycle factors through the cyclotomic quotient by Chebotarev on its kernel. This quotient is cyclic for $3^a$, so a Frobenius generating it detects the remaining class. This proves (2). There is no assertion that $W_H$ itself has order three. Choose it on a basis and use integer coefficients for combinations.

Lift the **actual** scalar by $\widetilde\psi=\kappa_N(A)$ using an $N$-th root whose $N/3$ power is the given geometric cube root. Pair $\mu_N$ with $\mathbf Z/N$ by exponentiation, in additive notation, and write $i:\mu_3\hookrightarrow\mu_N$. Then
$$
                   i T_H-\widetilde\psi\cup W_H                     \tag{3}
$$
is closed. Indeed the differential of the second term before the minus sign is $-i(\psi\cup H)$. The embeddings of coefficient groups preserve Brauer invariants. Reciprocity for (3) gives
$$
\begin{split}
 e(H)={}&\sum_{\rm old}\operatorname{inv}_v
             (\,i(c_v\cup H)+\widetilde\psi\cup W_H\,)\\
        &+\sum_{\rm fresh}\operatorname{inv}_v
                          (\widetilde\psi\cup W_H).                 \tag{4}
\end{split}
$$
Each parenthesis in (4) is closed separately. The old sum is fixed by the old local parameter and root choices. In fact changing a local representative of $\widetilde\psi$ by $\partial t$ changes $c_v$ by the projection of $t$ to $\mu_3$. The change of the parenthesis is $\partial(t\cup W_H)$ by (2). At a prescribed old point, replacing $A$ by $A b^N$ with $b$ close to one replaces the chosen local root by its product with $b^{N/3}$, giving the same value. Thus arbitrarily small open neighborhoods can fix the old sum even if $A$ is a local cube but *not* a local $N$-th power. In particular there is no requirement of a global choice matching local cube roots independently.

At a fresh place $W_H$ is an unramified character since every input in $H$ vanishes there. Its contribution is the valuation of $A$ times $W_H(\operatorname{Frob})/N$, up to a common local reciprocity sign. At $p$ the multiplier is a unit modulo three. On restricting to $K$ both places above $p$ contribute the same value. Frobenius conjugacy over $L$ introduces no ambiguity in $W_H$ on elements killing the inputs of $H$, by its differential (2).

## 2. The available corrections

Split off
$$
 \mathcal H_0=\{H:[H]|_{G^\dagger}=0\}.
$$
For these tests use the following prescription before adjoining any $W_H$. Over $K$ the cyclic relative Brauer formula gives $H=d\cup h+\partial Z$ for an odd character $h$ and ordinary cochain $Z$ over $k$, with coefficients understood. Indeed first use the relative kernel for $KL/K$ and identify the mod-three coefficients over $K$. Average the representing character to its odd component since $d$ is odd and $H$ is invariant, descend by the index two isomorphism onto invariants and use injectivity of restriction on cohomology. Take $Z$ normalized. Then C16 (3), rewritten here with $P$ as in C09 §4, is
$$
          T_H-\psi\cup Z+(P-\psi d)\cup h,\qquad
              \partial(P-\psi d)=\psi\cup d.                        \tag{5}
$$
Here $\psi d$ is pointwise. The expression is closed and its old invariants equal those in (1), since on the positive group at old places $P=c_v d$. Its fresh invariants vanish. At the fresh sites $d=P=0$ by the ordered norm identity, and $Z$ vanishes by the old Frobenius choices. Indeed $Z$ restricts to a character where all the inputs and $d$ vanish. At the sign-odd commutator $\widehat\delta$ of C09 §7, conjugation by the involution gives inversion and leaves $Z$ unchanged because the input readings and $d$ are zero there. This also follows immediately from $\partial Z=H-d\cup h$, as $H$ has additive inputs and the involution can be normalized for odd characters. The other two Frobenii are trivial in this old quotient. Thus $e(H)=0$ for all $H\in\mathcal H_0$.

Adjoin to the old quotient the cochains $h,Z$ just used and all required old additive input characters. On $G^\dagger$ take its image $O$. **The required hypothesis is that $O$ has exponent three.** This is C09 §§3,7 for the original choices. It persists for $h,Z$ because $d=0$ on this group and the other differential is bilinear in characters. The private characters at $o$ are of exponent three as well. It is important not to impose a full higher Tate action, or a Frobenius reading of the preliminary $X_3$, on this quotient.

Now adjoin the $W_j=W_{H_j}$ for representatives $H_j$ of a basis modulo $\mathcal H_0$. On $G^\dagger$ denote the enlarged image by $U$ and put
$$
                 D=\ker(U\to O),\qquad C=D\cap[U,U].
$$
These are finite groups. One can take the quotient given by the old readings and the $W_j$, because (2) is a function of old inputs. The $W_j$ restrict to characters on $D$, and on $C$ their values lie in $(N/3)\mathbf Z/N$ by the bilinear differential.

**Claim.** The $W_j|_C$ are linearly independent over $\mathbf F_3$. Indeed if an integral combination $W$ kills $C$, then $W|_D$ defines a character on the image of $D$ in $U^{\rm ab}$. It extends to a $\mathbf Q_3/\mathbf Z_3$-valued character of $U$ by divisibility. Use the embedding $x\mapsto x/N$ and subtract this character. The result is constant on cosets of $D$, since the inputs to $H$ vanish on $D$. It descends to a cochain $w$ on $O$, with differential the corresponding combination of the $H_j$ divided by three. For any $g\in O$, the sum of the differential at $(g,g)$ and $(g^2,g)$ equals $3w(g)$, since $g^3=1$. It is zero by bilinearity and $1+2=0\bmod3$. Thus $w$ has values in the subgroup of order three. It gives an ordinary $\mathbf F_3$-primitive on $G^\dagger$, contrary to the independence modulo $\mathcal H_0$. This proves the claim, including when some old primitives have the same polar part as the new ones.

Consequently multiplication of the $p$-Frobenius by an element of $C$ can alter the last line of (4) by **any** tuple in $(\tfrac13\mathbf Z/\mathbf Z)^j$, without changing earlier readings. It does not change any total Artin class over $L$, because the correction is a product of commutators over $KL$. The inverse is immaterial since both signs are available. In particular the controls are simultaneous and have no effect on (5).

## 3. Order of the arithmetic choices

Start with a fixed original set $S_0$ including the primal and dual data and the class-group places. Take all the candidate test characters unramified outside $S_0$. This is a finite list. Enlarge to $S$ by the supports in (2) and (5) and the old plane comparison. At the extra places retain the **unramified** condition on the tests and on the corrections, rather than adding new strict equalities. Put all unrestricted characters for this enlarged $S$ in the exponent-three quotient. The original test list does not grow, by these unramified conditions and frozen:split. The old local plane choices at added places may be made from the same old local divisions, changing the local points in their open neighborhoods and rescaling to match the ordered lift as in C09 §2. This fixes the additional summands in (4). At $o$ choose complete splitting even on the enlarged data and then form the two private characters. The commutator corrections preserve both of their values.

Let $G\to G_0$ be the quotient of the two finite Galois groups **over $L$**, forgetting only the $W_j$. All prior Frobenius tests are those in $G_0$, including (5). Their total Artin class in $G_0^{\rm ab}$ satisfies C09 §§2–3,7. Prescribe the neighborhoods at $S$ small enough for the complete conductor in $G^{\rm ab}$ and for the old terms of (4). There is now some required total class in $G^{\rm ab}$, possibly of order greater than three. It maps to the already attained total in $G_0^{\rm ab}$. Any two chosen lifts of the earlier Frobenii can be corrected to that total: the map
$$
             \ker(G\to G_0)\longrightarrow
                      \ker(G^{\rm ab}\to G_0^{\rm ab})
$$
is surjective since commutators lift. Thus no order-nine Artin vanishing is asserted or required.

For any such preliminary pair the values (4) belong to $\tfrac13\mathbf Z/\mathbf Z$. One way to see this without any hidden divisibility assertion about the old terms is to use existence in `normprimes:product` for that pair: (4) equals (1), which is three-torsion. The value in (4) depends only on the fixed old data and the two Frobenius prescriptions, not on a realization, nor on a mutual symbol of the two primes. Now use the claim to make (4) zero for every basis member. Apply the product theorem for this final pair. This is one terminal switch. The preliminary existence argument is not an additional change of twist.

## 4. A scalar relative lifting lemma

Let $x$ be any one of a finite list of old additive global characters, so $x=0$ at the three fresh sites. We claim the norm pair can be chosen so that there exist cochains $Z_x$ of odd sign with
$$
 \partial Z_x=-\psi\cup x,\qquad
 (Z_x)_v=-c_v\cup x\quad(v\in S_0).                                 \tag{6}
$$
At the three fresh places require any given cosets of the scalar graph of $\tau'$. The cosets may differ for different $x$. At additional places require unramified cochains. This statement assumes the graphs are the common good graphs used in `frozen:split`. At $S_0$ the equality is literal on the positive local subgroup. If a literal equality over a nonsplit place is needed, see the choice of representatives below.

Indeed absolute solvability follows from the local primitives and Brauer injection for $\mu_3$ with the indicated support. The latter is immediate for the full group. For restricted ramification take the original set killing the relevant class groups as in C09 §5, or subtract characters carrying the finitely many extra inertia terms by the same class-group argument. Choose an absolute primitive $B_x$. The remaining problem is a localization problem for odd characters. Its Poitou–Tate tests are precisely additive characters unrestricted at $S_0$, unramified elsewhere except for the fresh graphs there. By `frozen:split` they are old characters $v$ unramified outside $S_0$, vanishing locally at every fresh place. In particular the prescribed cosets produce zero fresh contribution even if they depend on the realized primes. The old obstruction up to sign is
$$
             \sum_{\rm old}\operatorname{inv}
                       (B_x\cup v+c_v\cup x\cup v).
$$
This is (1) for $H=x\cup v$, $T_H=B_x\cup v$. Include all these products at once in $\mathcal H$. Equations (4)–(5) give the desired vanishing. Thus (6) holds up to old odd coboundaries, which vanish on the positive subgroup. Over a nonsplit completion the remaining odd coboundary is an allowed change of a local representative. In the affine pair in §5 it is important to lift this coboundary in the pair rather than imposing an independent lower equation.

For $x=s$ this is the desired transport of two-layer lifts of the scalar additive letter. In the notation $\partial S=-\tau\cup s$ for its lower digit, take $S'=S+Z_s$. Equation (6) means precisely the old frame comparison. At the fresh sites choose the cosets so that $S'$ belongs to the scalar graph, since its upper reading vanishes. At other places the conditions are unchanged. Thus $s'_2$ is a genuine Selmer lift, locally equal to the prescribed old $s_2$ after the scalar transport, up to coboundaries. This uses no norm over the cubic field cut out by $s$ and no comparison on a varying neighbor.

For $x=\theta$, in C09 §4 write the second pair $Q=(q_0,l)$, $C=(\psi,P)$. In the notation of that section we need $\partial q_0=-\theta\cup\psi$. The cochain
$$
                    Z_\theta=\theta\psi-q_0
$$
has differential $-\psi\cup\theta$. The local target $q_0=\theta\cup c_v$ on the old sites transforms to exactly (6) by $\psi=\partial c_v$. The fresh top coordinate has a coset of a scalar graph. Thus the *upper* equation for $Q$ can be solved with no old independent shift by $\theta y$.

## 5. Application with the small first spaces

For this part assume the first-space hypotheses of C24/grassmann.md (1) on the preliminary twist and the same controls defining $K_z,U_z$ in C09/terminal.md. Assume there is a negative rational wild copy with $K_F=\langle d t\rangle$, $\tau=-d$, $d\ne0$. Then
$$
                              U_z=0 .
$$
Indeed $U_z$ is contained in the intersection of the two odd elliptic first spaces, thus in $\langle\tau-d\rangle$. Its $e$-projection condition from $F$ at that wild copy kills the latter generator. This is independent of the additive second elliptic dimension.

After solving $q_0$, the last equation for $l$ is scalar of additive sign. Its right side, written with ordinary scalar differentials, is
$$
             -d\cup q_0-\theta\cup P-(\theta d)\cup\psi .
$$
It is closed by the tensor equations of C09 §4. At old places take the full tensor coboundary from the norm comparison in that section. If $q_0$ differs from the chosen upper witness by an odd coboundary, change the witness by the differential of a vector in the second pair lifting that zero-cochain. This is a local change of division, with no change of scalar frame. In particular there is no extra $\theta y$ shift. Allow $K_z$ on the remaining coordinate. At the fresh sites the two coordinate conditions are independent scalar graphs on $y,z$ with the prescribed cancellations of old values. Off this set unramified solvability follows from cohomological dimension one. Absolute solvability now follows by scalar degree-two injection for trivial coefficients. The remaining localization tests are odd classes with the $K_z^\perp$ conditions at $S_0$, unramified at additional places and meeting the fresh graphs. They vanish by `frozen:split` and $U_z=0$. This proves the stronger C09 affine comparison with only $z$ corrections, on the very same assignment on which (6) holds for $s$.

Here is its use in the terminal comparison. Assume the original **preliminary** lift $X_3$ of C16, the local ordered plane matching of $D_3=B^\dagger X_3$ in that note, and the two-layer norm output $X'_2$ with $D'_2=B^\dagger X'_2$. Use the two true integral maps
$$
                   \Pi=(-w^\dagger,B^\dagger):J\to E_1^2,
$$
with the indicated signs, so that $\Pi X_2=(\lambda s,D_2)$ and $\Pi X_3=(\lambda s_2,D_3)$ in the axis convention of C16. The shortened first entry is an actual two-layer Selmer lift. By §4 and the genuine norm point there is a global three-layer cocycle
$$
                       V'_3=(\lambda s'_2,D'_3)
$$
extending $\Pi X'_2$ literally. On the positive local groups at old sites $V'_3$ matches, up to the final $\tau$-multiple checked in §6, the projection of a local Kummer lift $X'_{3,v}$ of $X'_2$ through length three. In fact the $s_2$ comparison and the true $D_3$ comparison match the uncorrected transported terms. A lower $z$-correction from $K_z$ uses $w,w'$ or $\lambda F$, with either composition into the two coordinates divisible by $\lambda^2$ or zero. The lower injection already costs one further $\lambda$, so these changes disappear. Old local coboundary corrections do not affect the invariants: lifting a zero-cochain may be done with projected last digit as desired by surjectivity of $\Pi$ on reduction, and in particular a change from the second pair along $y,z$ can be lifted with zero projection. For the latter, $y=e-e_2$ and a lift of $z$ via $w'$ are orthogonal to both true axes $w,B$. The marked projection on the first elliptic uses $w$; the $w'$ axis has the same residual $z$. One can also carry out the entire invariant comparison over $K$, where the possible upper odd coboundaries in (6) vanish.

Suppose as proved under the separate hypotheses of C16/terminal.md or C23/result.md §10 that it suffices to test the opposite primary radical modulo known Kummers using representatives
$$
                         W=vz+ub
$$
with $v,u$ additive on $k$ and vanishing at the three fresh sites. In the latter use of C23, (8) implies the fresh vanishings by the common scalar graphs, then the additive frozen lemma. The following argument only needs those vanishings, not a comparison of the projected lower coordinate on the neighbor. Use $\Pi^\dagger$ to write $W=\Pi^\dagger(-v,u)$ up to the fixed axis units. Since $\Pi$ surjects on reduction (it reads $h,b^*$), correct the last digit of an arbitrary global length-three cochain lifting $X'_2$ so that it projects to $V'_3$. Its differential is zero on projection. In the relative lifting formula the global cup with $W$ is therefore zero. The local cups are zero at old places by the just-proved comparison and at fresh places by $v=u=0$. Elsewhere use unramified choices. Equivalently this is the simultaneous projection form of C23/result.md §5, allowed even if neither component of $W$ by itself is Selmer. It proves
$$
                           o_2(X'_2,W)=0.
$$
Thus the terminal first lift annihilates the opposite primary radical. If $\lambda^2\mathrm{Sha}(J)^+=0$ on this twist with the finite groups and signs of C16, the perpendicular argument there gives the Kummer conclusion. For $m=5$ the required rank on the second additive elliptic still needs its own construction. This argument does not derive $\lambda^2\mathrm{Sha}(J)^+=0$ from the absence of the odd first kernel on $Y$ alone.

## 6. Folding the projected-letter adjustment into the norm

The following strengthens §§4–5. A preliminary **global** $X_3$ is unnecessary, even in the direct proof with $\Pi$. We can omit the separate one-prime adjustment of C16/oneprime.md. We use its identification of the obstruction with a row on the pure $z$-tests, and the computation of that row on the two first elliptic spaces. The local third-digit prescriptions of C09/terminal.md §8 are still needed.

Choose old local Kummer lifts $X_{3,v}$ of the actual $X_2$, initially without any global matching. Use their $B^\dagger$ projections as the ordered-plane local prescriptions. Let $A_v$ be the lower letter of the shortened $-w^\dagger$ projection, and choose any global $A$ with $\partial A=-\tau\cup s$, possible by local solvability and Brauer injection with the old support. On the **entire** space $V_0$ of additive characters unramified off $S_0$, define
$$
                     L(v)=\sum_w \operatorname{inv}_w
                                ((A-A_w)\cup v).
$$
Use the indicated fixed local choices. On the subspace with $zv$ Selmer this is independent of those choices by local duality. Its equality there with the obstruction of $X_2$ against $zv$ follows by lifting $X_2$ arbitrarily and prescribing its $h$ error coordinate to make its projected lower letter $A$. It follows that $L(\theta)=0$ since $\theta z$ is a coboundary. Also $L(s)=0$ by alternation of the first elliptic primary form. On the second elliptic additive first space $A_2$,
$$
                            L(v)=b_2(s-\theta,v)
                            \quad (v\in A_2),                         \tag{7}
$$
with the same orientation of all primary forms as in the definition of $L$. For this identity use the other axis $-{w'}^\dagger$ instead. It induces the same residual $z$-test because $w,w'$ reduce to the same $z$. See also C16/oneprime.md §1. The extension from the pure-test subspace to all $V_0$ is a fixed linear functional, with no assertion that it is canonical.

In (6) for $s$, now ask that $A+Z_s$ have the prescribed old values $A_w-c_w s$ rather than $A-c_w s$. The PT equations become
$$
              e(s\cup v)=-L(v),\qquad e(\theta\cup v)=0
                                      \qquad (v\in V_0).              \tag{8}
$$
The second equations allow us to use the stronger affine comparison of §5. Include all these products, and all scalar primary pairs to be retained or programmed, in $\mathcal H$. First choose the Frobenius prescriptions giving $e=0$ by §§1–3. No term of $A$ need be read on the chosen Frobenii. Only its differential and its fixed local choices enter the calculation.

Let $N_0=\ker(\chi,d,\theta)$, the positive line kernel of the marked reflection, and multiply the $p$-Frobenius by products of commutators of elements in $N_0$. They are commutators over $L$ and preserve every required Artin class. They fix the old additive and odd characters, the private characters at $o$, and the old $X_2$ readings, since the latter restrict to characters on $N_0$. The old ordered-plane moment also restricts to a character there. The C09 §5 dual primitives on the two affine pairs restrict to characters there since $d,\theta$ vanish. The earlier chosen $Z,W_H$ readings need no longer be zero. These are the readings being varied. No prescribed vanishing of a full higher Tate action is used. On a commutator of $g,h\in N_0$ the change of $W_{x\cup v}$, after identifying $(N/3)\mathbf Z/N$ with $\mathbf F_3$, is up to one fixed sign
$$
                            x(g)v(h)-x(h)v(g).
$$
This follows by expanding (2); for a character product with an ordinary primitive the same identity follows directly. It also follows for tests in $\mathcal H_0$ from (5), since the $d$ term vanishes on $N_0$. Equivalently choose the $W_H$ for *every* basis vector of $\mathcal H$ in advance and use (4) for the changes, even on $\mathcal H_0$. In enlarging the quotient by these further cochains use the same total Artin lifting argument and keep the correction subgroup of §2 in the quotient that forgets those extra readings. Formula (4) uses the fixed local parameter and root neighborhoods throughout.

The only additive characters trivial on $N_0$ are multiples of $\theta$. Indeed the other generator $d$ is odd and the group of order two has no additive character. Hence the available changes span *every* alternating form on $V_0/\langle\theta\rangle$. By $s\notin\langle\theta\rangle$ and the two vanishings of $L$, one can prescribe the row on $s$ to be $-L$. The $\theta$ row stays zero. This proves (8) simultaneously. All remaining alternating entries of the common additive change are free on a complement modulo $s,\theta$.

For clarity, the change of a scalar primary pairing on additive first classes $x,v$ is exactly $e(x\cup v)$ in our normalization. Choose arbitrary global lower primitives before and after the switch and subtract. Their differential is $-\psi\cup x$ and the transported old local change is $-c_w x$, yielding (1). At the fresh sites the test vanishes. Thus (7)–(8) leave $s-\theta$ in the new second elliptic radical. Under C24's first dimensions $A_1=\langle s\rangle,\ A_F=0$, so there is no conflicting additive rank condition. The odd first spaces modulo torsion have dimension at most one each and their primary forms are zero. For the case $\dim A_2=5$ assume the nonzero old primary row of $\theta$ obtained in C24/grassmann.md by the separate witness construction. That row is unchanged. After dividing by $s-\theta$, pair $\theta$ with a partner of nonzero value. On a complement orthogonal to this pair the two remaining coordinates inject into $V_0/\langle s,\theta\rangle$, so the free entries make that alternating block nonsingular. The final additive radical of $E_2$ is exactly $\langle s-\theta\rangle$, as for the one-dimensional case. By the parity and finiteness argument of C24 §5 it consists of Kummers and $\lambda H_Y=0$ for the joined finite groups. In particular the terminal sign used in §5 has $\lambda^2\mathrm{Sha}(J)^+=0$. Alternatively the weaker return of C23/result.md §10 uses genuineness of $s-\theta$ alone under its other hypotheses.

**The local third-letter ambiguity.** The global norm division in C09/terminal.md §8 can differ from the fixed local division by a last multiple of $\tau$. In §5 it suffices that the discrepancy pair to zero against $u$. This follows without the full neighbor comparison (2) of C16. On the terminal twist take local two-layer elliptic Kummer lifts $S_2,S'_2$ of $s,s-\theta$. Form
$$
                    \frac{w S_2-w'S'_2+\partial\widetilde{b^*}}
                         {\lambda}
$$
with the orientation of C16 §4. The numerator has vanishing first cochain since $\partial b^*=-\theta z$. By the local preimage property this is a first Kummer on the original sign. Its $h$ coordinate is zero and the $b^*$ coordinate is $\tau'$ up to the fixed unit. Indeed the divided axis terms lie on the first neighbor, with residual middle in $y,z$; the latter coefficient comes from the first scalar digit on $b^*$ in the lifted coboundary. This is the local version of the torsion term in C16 §4. Pairing with $vz+ub$ gives $\tau'\cup u=0$ locally. On the old positive groups $\tau'=\tau$. This is also immediate from C23 (8) since the torsion images $\tau,\tau t$ annihilate the two pieces of $u$. Thus the direct proof requires no global old third digit and permits exactly the ambiguity left in the ordered-plane comparison.

**Alternative with no higher coefficients.** Under C16's additional local condition (1) one can apply just the commutator adjustment above directly to C16 (3). Use arbitrary $A$ in the global cochain of C16/oneprime.md §5. Its local differences in the three relevant projected entries are *all* $A-A_w$, so C16 (4) gains $L(v)$ only. The $q$-coefficient is unchanged since the two discrepancies cancel. The commutators vary C16 (3) on $s\wedge v-\theta\wedge q$ by the $s\wedge v$ term alone, as needed. That variant still uses C16's lower projected tester calculation. The argument with (2)–(4) removes that restriction and the need for a special local profile.

## 7. Removing the lower neighbor test entirely

Here is the part of C23/result.md §10 that suffices, expressed using only the two actual lattices. Assume the small first spaces of C24, including its scalar bound for the odd projected conditions (5), on the terminal twist. For **any** opposite first Selmer class $W$, its image on $F$ is in the zero additive Selmer. The coefficients are additive characters, so its $h,b^*$ coordinates vanish literally. Write the remaining representative as $yr+bu+zv$. For the moment $v$ need not be a character.

At each place take just a local Kummer lift $W_{2,v}$ through length two. Its image under $f$ has first cochain zero. Shortening by one layer gives a local first Kummer on $Y$. In the notation $Q=e_1+e_2+e,\ R=t-\beta_1$, this cochain has the form
$$
                          r(e-e_2)+a Q+p R .
$$
Indeed multiplication by $\lambda$ on the lifted $y=e-e_2$ gives that first term after division, and $z,b$ can be lifted by $w,B$, divisible by $\lambda$ on $Y$. The unknown second digit contributes exactly a combination of $Q,R$ by the reduction of $f$. This proves (7) of C23 directly, with local witnesses only. The assumed scalar bound now puts $r$ in $\langle\tau',d\rangle$. Subtract the genuine opposite Kummer constructed by shortening $w D'_2+\partial\widetilde y$, and a coboundary of $h$, to remove these two components as in C23. The former has a nonzero $\tau'$ coefficient, detected by a retained scalar inertia. This leaves $W=ub+vz$ with both characters additive.

At every fresh place $u,v$ themselves meet the scalar graphs. Inertia acts by $\sigma$, the residual representation is split, and the Frobenius graph operator on the two true axes $w,B$ reduces to the same scalar $\tau'$ by their common elliptic source. Thus each first Kummer with readings in the span of $b,z$ has the same scalar graph separately on each coordinate. The additive frozen lemma puts $u,v$ in the old space with zero fresh readings. This proof applies to all opposite first classes, without a global lift of the tester through length two. Together with §6 it also gives local $\tau'\cup u=0$ without any global lower projection. Hence the direct comparison of §5 kills every opposite first test and supplies a global length-three Selmer lift of the specified $X'_2$ by relative duality. For the Kummer conclusion the weaker opposite-radical statement suffices.

## 8. Independent audit of C09/terminal.md §§2–5,8

The ordered norm comparison checks out in the stated sign conventions, with one support repair explained below.

* On $E:y^2=x^3+T^2/4$ direct chord addition gives
$$
 x(\lambda Q)=-\frac{x(Q)^3+T^2}{3x(Q)^2},\qquad
 x(Q\pm T_0)=\frac{\mp T(y(Q)\mp T/2)}{x(Q)^2}.
$$
The first formula uses the difference of the two nonidentity cube-root translates with equal $y$; the sign of $\lambda$ does not affect $x$. This proves the plane cubic and the ratio in C09 §2. Conversely on an ordered trace-zero vector with distinct nonzero entries, choose $x(Q)=T'/w'_0$. Exactly one sign of $y(Q)$ gives the second and third entries in the prescribed order. They are the other roots by the first formula applied to $Q\pm T_0$, and changing sign exchanges them. Collisions would make the cubic inseparable. Equivariance of all three ordered $x$-coordinates now gives $gQ=\chi_g(Q+d_g T_0)$ since the two possible signs are separated. Consequently $P=\lambda Q$ is rational with the specified first Kummer. This proof works even if the local labeling action is trivial. It is important to use the global ordering at every place, including at the last pair where the ramified coordinate is $j=0$.
* In the sum and moment quotient $g(a,b)=(\chi_g a,b+d_g\chi_g a)$. For $D_2=dR_0+Y T_0$, $\partial Y=-\tau\cup d$, and $\partial(d\tau-Y)=-d\cup\tau$. With $\tau=-\epsilon_0\kappa(T)$, the claimed sum is $\kappa(T)$ and on positive elements killing $d$ the moment is $\epsilon_0 Y$ by the second chord formula and $(y-T/2)(y+T/2)=x^3$. On the positive subgroup the discrepancy is then a multiple of $d$, hence a coboundary of the sum coordinate. The index-two injection proves the full identity. This justifies the use of the diagonal exact sequence and a single old $w^0$ in the elementary Artin argument.
* On $N_0$ the old $X_2$ and the dual cochains in §5 restrict to characters. Conjugation by the sign involution gives additive sign on the old $h,b,b^*$ lower coordinates because their first sign was odd. The affine extra term from conjugating $X_2$ is zero at this precision since $\eta(c)=0$ and $R(n)-1$ is divisible by $\lambda$ for $n\in N_0$. For positive $d=0$ the lift of $y$ via $(w'-w)/\lambda$ has the exact common scalar there. The difference between its first-neighbor expression $e_2-e_1$ and $e-e_2$ is $3e_2-Q\in\lambda T_J$. The remaining old $X_2$ term sums to zero over $g,g^2,1$ because the residual unipotent has square-zero difference from one. This verifies the exponent-three assertion independent of the multiplicities. The scalar primary primitives of C09 §7 need not be characters on $N_0$; they must be included in the second step of its Frobenius choice.
* The sign toggling by the cube of a uniformizer has odd valuation after norm down by degree three. The elementary three-tests remain unchanged. Reserve the sign-inert good place in advance. At $o$ the unit $u$ adjusts the unramified part since $N(\pi u,1,-1-\pi u)=-\pi u(1+\pi u)$, with $1+\pi u$ a cube. Use common orientations for tame generators and private residue readings. The total product constraint on $X_o$ is the reciprocity of $X_o,Y_o$, because $X_o$ is trivial at every older site. The private odd reading and the old odd commutator are invisible over $L$ in the abelianization. At $p,q_{\rm pr}$ choose representatives of the Frobenius classes over the specified prime of $L$, preserving the label $j=0$. The other two coordinates are units and their ratio reduces to $-1$, a cube, so the moment there is literally zero on the split group. The old moment vanishes by the $b^*$ reading. This proves $C=(\psi,0)$ at all three fresh sites.
* In C09 §5 the relative primitive $J=(\theta C)\cup b_0-C\cup Z$ satisfies $\partial J=-\theta\cup C\cup b_0$ by the displayed product rule there. For $C=\partial c_v,\ Q_v=\theta\cup c_v$, the local difference $Q_v\cup b_0-J$ equals $\partial(c_v\cup Z)$. At fresh sites only $Z_r$ remains. It vanishes on the odd Frobenius since its sign is additive on the common kernel. The one-stage statement that this old quotient is elementary on $N_0$ must not be used after adding the §7 primitives.
* **Support repair for §5.** For restricted ramification, a strict dual class need only be locally trivial at the places of $S$. Chebotarev on the absolute group alone does not kill its restriction to the splitting kernel. From the outset add enough places to kill the $S$-class group modulo three also over $KL=k(\mu_3,\sqrt[3]D)$, and one unramified place with Frobenius generating its positive subgroup of order three. Retain the ordinary unramified conditions there. A strict dual character on the splitting kernel is now unramified everywhere and split above $S$, hence zero by class groups. The resulting class on the quotient vanishes by restriction to the indicated cyclic group and index-two corestriction. This proves the needed degree-two injections for both $A,A^*$. For the smaller first spaces the scalar argument in §§4–5 bypasses this extra condition.
* The local point for a prescribed $D_{3,v}$ can be moved by a $\lambda^3$-multiple while keeping its chosen cocycle, avoiding the finite excluded set. After scaling the ordered plane by $b_v$ and using the local root of $T'/T$ near $b_v$, the ordered $x$-coordinates of the new $Q'$ approach those of the old $Q_v$. The wrong local sign exchanges two disjoint neighborhoods, hence cannot occur. A local inverse branch for $\lambda^2$ then gives the prescribed third Kummer cochain; translating by Galois elements preserves the branches up to the original torsion differences, by uniqueness on disjoint neighborhoods. The global division has the same $\lambda^2$-image $Q'$, so it differs by $E[\lambda^2]$, not arbitrary $E[\lambda^3]$. Its extra local coboundary on the positive group is just a last multiple of $\tau$. The orthogonality in §6 is exactly what removes this ambiguity.

## 9. Checks and limits

[terminal_check.py](terminal_check.py) checks an exact central-extension example for §§1–2. Its class-two group of order $19683$ has four additive entries $s,\theta,v,u$, a central exponent-three primitive of $s\cup\theta$, and two order-nine primitive coordinates for $3s\cup v,3s\cup u$. Each of the latter two corresponding commutators is the inverse cube of a central generator. Consequently no order-three primitive of the uncompensated cup can exist on this group. The joint correction image has order nine while the old quotient has exponent three. The script checks every element against the generating set, and every value of both independent corrections. It also checks the chord, moment and inverse-label identities of §8 on all nondegenerate triples over the nine listed finite prime fields, with counts in [terminal_test.txt](terminal_test.txt). These computations test algebraic identities only, with no claim of scalar prime distribution or existence of an arithmetic twist.

The precision-$N$ correction above is linear in the scalar switch, with a **fixed** old two-cocycle $H$. It does not, by itself, control a term containing the same new scalar twice. In particular it would be incorrect to use §2 with a primitive chosen only after the two norm primes are known. The proof controls a secondary scalar ambiguity here through the actual ordered $d$-point, ordinary two-layer transport of the independent $s$, and the two true integral axis maps. The new $d$ is what supplies the actual elliptic rank input. Marked retention on a preliminary twist alone does not imply that input.

One next test, if a different ordered model is needed, is a joint prescription with a fixed old additive first coordinate $a$ and an unknown odd second coordinate of another genuine point. The preceding argument controls prescribed *Selmer* second digits with the scalar frames fixed. It proves no equality with *Kummer* second digits on a scalar system with a remaining finite opposite first image. The latter distinction is precisely why the unresolved $\gamma$ correction in C29/exceptional.md §4 is different.
