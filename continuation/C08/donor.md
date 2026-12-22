# C08 • A cubic completion with a full ordinary projection

Use C07 §§2,4,5 and the conductor-three case $d=-2$, $U=-9$, $h=0$. I use the same geometric, analytic prime, cohomological and finiteness assumptions as C07 §4. This gives an additional case of the argument with inert fourth prime and the actual paired points of `reverseconic.tex`. The local calculations here are independent of the global assumptions.

## The local calculation

Let $F=\mathbb Q_3(\pi)$ with $\pi^3=3$, $F'=F(\zeta)$, $\varpi=\sqrt{-3}/\pi$, so $\varpi^2=-\pi$. Both residue fields have order three. Write the curves as
$$
       E=J':y^2=x^3+16,\qquad J:y^2=x^3-480x+4048.
$$
The latter comes from completing the square, translating and scaling by two on $y^2+6xy-y=x^3$. The Vélu quotient of $E$ by the sign line at $x=-4$ has exactly this equation. The coefficient changes are $-5(2\cdot48)$ and $-7(2\cdot(-288))$. Its raw differential multiplier is one, so that of the dual $\phi:J\to E$ is three up to sign.

At the trivial local label $c=0$, $P_+$ in `branch.md` is the $\phi$ condition and $L_+$ is the ordinary scalar condition of $E(1)$. Indeed in the triple lattice the two axes $(2,-1,-1),(0,1,-1)$ give a basis away from two, with the second axis twisted by $\chi$. The diagonal kernel corresponds to $[3]$ on the first factor. The first projection follows by applying $\nu$ to a three-division. The pure inclusion asks for triviality of the class after inclusion of the rational CM kernel into $E$. The sign version uses $\phi^\chi$ and the sign scalar condition.

Write $\ell$ for a local Kummer dimension, $X$ for sign and $Y$ for ordinary scalar conditions. We have
$$
 \ell(\phi,F)=4,\qquad \ell(\phi^\chi,F)=2,\qquad
 \dim X_{E(1)}(F)=\dim Y_{E(1)}(F)=2.                         \tag{1}
$$
Indeed, translate $E$ by $x\mapsto x-1+\pi$. The coefficient valuations in degrees $2,1,0$ are $3,3,4$, with constant $18+3\pi-3\pi^2$. This is split IV* by the leading unit 1 of the constant, Tamagawa three. On $J$ translate by $x\mapsto x-1$, giving coefficients $-3,-477,4527$. Divide by scale $\pi$ to obtain
$$
              y^2=x^3-\pi x^2-53\pi^2 x+503 .
$$
A further translation by $x\mapsto x+1$ gives constant $504-\pi-53\pi^2$ of valuation one, type II with Tamagawa one. The normalized multiplier of $\phi$ has valuation $3-1=2$. The rational kernel contributes one and the Tamagawa ratio one, giving $\ell(\phi,F)=4$ by the isogeny ratio in `reverseeuler.tex`.

Over $F'$ divide the translated $E$ by $\varpi$, obtaining coefficient valuations $4,2,2$. The new constant divided by $\varpi^2$ has residue one. On the final translated $J$ all three coefficients have valuation two and the constant divided by $\varpi^2$ again has residue one. Both are split IV, Tamagawa three. The $\phi$ multiplier has valuation $6+1-2=5$, giving $\ell(\phi,F')=6$. Splitting by the involution gives $\ell(\phi^\chi,F)=6-4=2$.

The ordinary CM isogeny at label $b$ has equations $y^2=x^3+16b^2$ and $y^2=x^3-432b^2$, raw multiplier one. At $b=1$ divide the target by $\pi$ so its constant becomes $-16\pi^3$. Translate by $x\mapsto x+\pi$ and divide again by $\pi$ to get coefficients $\pi^2,\pi,-5$. Translation by $x\mapsto x-1$ gives constant $-6+\pi^2-\pi$ of valuation one, hence type II. The ordinary dimension is $1+2-1=2$ and the sign dimension is $4-2=2$ by local duality.

For $b=(1+\pi)a$, $a$ any rational 3-adic unit, the sign dimension at $b$ or $b/u$ is **one** for every rational $u\ne0$. Since 3 is a cube here it suffices to check $b$. The source translated by $x\mapsto x-1$ has constant $16b^2-1$ of valuation one, type II. In the target divide by $\pi$ and translate by $x\mapsto x+\pi$. The coefficients $3\pi,3\pi^2,\pi^3(1-16b^2)$ have valuations $4,5,4$, with leading residue $-2=1$ in the constant, giving split IV*. The ordinary dimension is $1+1+1=3$. An independent finite check by tangent ratios appears in `cubic3.py`.

Consequently the local conditions are
$$
 P_+=H^1(F,\mathbf F_3),\quad L_+=Y_{E(1)},\quad T_+=0,
 \qquad P_-=L_-=X_{E(1)},\quad T_-=Y_{E(1)}.                  \tag{2}
$$
The ordinary pure first branch condition $P_+$ gains two dimensions. The sign one $P_-$ remains exactly the scalar condition.

Take $m$ sufficiently small in class $1+\pi$, $x=m+1,y=m-1,D=2$, and $A$ in the prescribed class. Both ratios are near $-1$. Thus $c=\gamma=0$, $M=[m]$ and $M_0=M+U=M$ here. The paired points are zero modulo 3 on the respective local curves by taking $m$ tending to zero through its fixed cube class and using openness of the image of $[3]$. For any $w$, choose a geometric $Y$ on $J$ with $gY-Y=-w_gQ$, possible by the full $\phi$ condition. Use $Z_i=i^2 Y$ in triples modulo constants. The index changes only by sign, hence the displacement has $p=q=0$ and gives $z=(-w,0)$. This is compatible with zero paired and unpaired lifts, with first-division offsets absorbed as in `reverselower:obstruction`. The ray data have $x,y$ cubes, $D=2$, $[m^2-1]=0$ and $\gamma-c=0$.

## Application to one further case

Use C07 §4 with $u,U$ independent, $w\ne0$, local solubility, $v_3(u)=1\pmod3$, $[uU]_3=0$ and $w_3$ ramified. The unramified case has a shorter treatment in C07 §6.

Take a totally imaginary degree-ten field with two copies of $F$ and two of $\mathbb Q_3(\zeta)$ at three. At the first two use the local choices just described. At the split copies use C07 §5.1, the ramified-$w_3$ choice with $c=b[\zeta]$, $M=r[\beta]$, $\gamma=0$. Only the local computation there is used. In particular the conditions of $E(\pm c)$ agree in each sign and equal the corresponding pure first branch conditions. The symbols of $x,y$ against $w$ vanish and $w(c)=0$ by isotropy of the anti-invariant plane. At the primes ramifying $w$ away from three take ten rational copies in five pairs as in C07 §4.3. At the remaining prescribed places take unramified choices and completions containing the cyclotomic field if needed. The approximation of polynomials in `reverseconic.tex` gives a single such extension disjoint from any fixed auxiliary extension. This preserves the character independences and the nonsplit global sign.

The rays of C07 §4.3 remain valid. Both $F$ copies and both split copies have $D=2$, and $x,y$ have zero $w$ symbol. The norm-ray terms from $\gamma-c$ vanish at $F$. At the other two places the $c$ terms cancel for $u,U$ by conjugation and vanish for $w$ by isotropy. Insert one good inert site with $m=\pi_v^2$ as in C07 §4.3. Correct all four quadratic signs by the trivial-label choices in `notes/reverse-three.md` §5, so the terminal $q_s$ is inert and the other three linear primes split.

Write $X_e,Y_e$ for the common scalar conditions of $E(c),E(-c)$ before or after terminal primes. Everywhere $P_-=X_e$ and $T_-=Y_e$ locally. Except at the two $F$ copies we also have $P_+=Y_e$ and $T_+=X_e$. At the $F$ places (2) applies. The preterminal indices are
$$
       \dim X_e-\dim Y_e=0,\qquad
       \dim X_0-\dim Y_0=-1,\qquad
       \dim X-\dim Y=-1 .
$$
Indeed the base term is $-1$ for each, each $F$ contributes $2-3/2=1/2$ to the first and $1-3/2=-1/2$ to the last two, and the old inert site contributes $0,1,1$. These are precisely the indices of C07 §4.4 with rank parameter zero.

Apply the three scalar cuts of that subsection to $X_e,Y_e$, $X_0,Y_0$, $X,Y$. All common probes and extra private probes can have zero restriction at the added places. A $\theta$ if needed uses only a place where $\gamma$ fails the ordinary companion condition, and $\gamma=0$ at all added 3-adic places. Thus the private exclusions, simultaneous cuts and terminal evaluations use the very same scalar pairs. No direct cut is imposed on $P_+$. This gives
$$
 X_e=\langle c\rangle,\quad Y_e=\langle\gamma\rangle,\qquad
 X_0=\langle M_0\rangle,\quad Y_0=\langle\gamma\rangle,\qquad
 X=\langle T,c\rangle,\quad \dim Y=2.
$$
Use the lower functional variation, the exceptional $(\gamma,0)$ row and the ordinary companion pairing from C07 §4.5 with no $\alpha_i$. The common sign probes in both branch slots are still admitted everywhere required, since they vanish at both $F$ places. The test $z_1=(\gamma,0)$ is admissible and the same type $r$ tests force the constant subspace to be spanned by $z,z_1,(0,\gamma)$. Thus the lower functional vanishes on the entire test space including $Y_B$, by the full fixed-space comparison of `reverselower:variation`.

By `branch.md`, $X_B$ consists of the two torsion columns. Its pure first group is $X_e=\langle c\rangle$ and the second projection is contained in $\operatorname{Sel}(T_+)\subseteq X_e$. Also $Y_B=Y_1+\langle z\rangle$, $Y_1=\operatorname{Sel}(P_+)$, since its second projection lies in $Y_e$. Here $Y_1$ can be larger than $Y_e$.

Each of $E(\pm c)$ and its sign twist has zero 3-primary Sha by finiteness and the square-order argument of C07 §4.6. The sign group is the torsion line and the ordinary group has dimension one. By the CM isogeny there $[3]$ on $B$ factors through the product of the two elliptic curves, so $\mathrm{Sha}(B)[3^\infty]$ is killed by three. The opposite branch isogeny is injective on 3-primary Sha because $X_B$ is torsion Kummer. Composing gives minus three, hence the forward isogeny vanishes on the full 3-primary group of $B$. Vanishing of the lower functional on $Y_B$ therefore says that $z$ pairs trivially with this *entire* group. Perfection proves $z$ Kummer without any extra dimension hypothesis on $Y_1$.

For an independent check, the radical of the ordinary primary pairing restricted to $Y_1$ is exactly $Y_e$. In the radical identity of `branch.md`, a lift $(y,r)$ on the unquotiented triple has $r$ in the scalar sign condition everywhere, by $r\in L_+^\perp$ at the two $F$ places. Thus globally $r\in\langle c\rangle$ and in particular $r=0$ at both $F$ places. It follows that $y$ is in the scalar condition there and hence everywhere. Conversely each scalar class lifts with second entry zero. The four extra ordinary dimensions are consistent with a nondegenerate alternating pairing.

The companion, omitted-axis and actual-lift implications are now the ones of C07 §4.6 on this same twist. Descent is by the degree-ten extension using the prime-to-three descent input of the project.

**Scope.** The global prime-weight and geometry inputs have not been reproved. The remaining $v_3(u)=2\pmod3$ case with ramified $w_3$ does not follow from the split local profiles used here.
