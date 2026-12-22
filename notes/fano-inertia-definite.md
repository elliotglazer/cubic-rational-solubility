# A local inertia test for a deeply glued definite pair

Proof draft, 22 December 2026. Uses the line model of paper/definitepair.tex and the normalization explained in paper/scalarell.tex. The test is local at residual characteristics other than three. It does not prove rational solubility.

## 1. Statement

Use a local field $F_0$ of characteristic zero with residue characteristic $p\ne3$, containing $\mu_3$. In the conventions of paper/mastergeo.tex take the principally polarized $J$ of the cyclic cubic threefold and write $T=T_3J$ with coefficients $\mathcal O=\mathbb Z_3[\sigma]$, $\lambda=\sigma^2-\sigma$, and $M=T/\lambda T$. Use the unimodular Hermitian form $\mathcal H$ normalized to have signature $(4,1)$, positive on the majority elliptic line. Its reduction is minus the form $(\, ,\,)_d$ of paper/definitepair.tex by the determinant comparison of paper/scalarell.tex. For convenience take $\mathcal H$ linear in its first argument. On the geometric residue fibre the same normalization is understood by specialization of Weil pairings.

Assume the positive local Galois action has pro-three image on $T$ and on the lines. Assume a stable nondegenerate two-space $C$ over $F=\mathbb Q_3(\mu_3)$ comes from a definite CM surface and put $W=C^\perp$. Let $L=T\cap C$, $L_W=T\cap W$. Suppose
$$
   D=L/\lambda L=Z+\langle u\rangle,\qquad
   Z=\langle z\rangle,\quad u=(1,1,1),\qquad
   \mathcal H(L,L)\subset 3\mathcal O.                                    \tag{1}
$$
Write $w\in L$ for a lift of $z$. Its norm divided by three modulo three is independent of the choice of lift by (1). Indeed the scaled form on $L$ is integral.

Suppose inertia has nonzero line action a rotation $r_v$, with $\sum v_i=0$, and acts by scalars on $C$. Then:

* The rotation cannot have $v=\pm u$.
* In the remaining case $v$ is a permutation of $(1,-1,0)$ up to sign. Necessarily $\mathcal H(w,w)/3\in\mathbb Z_3^\times$. If the local decomposition group contains the scalar line rotation $r_u$ induced by an element acting scalarly on $C$, then this case too is impossible.

The scalar hypothesis holds on the whole sum-zero rotation group in the repeated-character case, and in the distinct-character nonsplit case with $D$ as in (1). In the latter case the ratio character is read faithfully on the unipotent plane $D$, on which sum-zero rotations act trivially.

In particular, for an exchange of two distinct axes with common reduction $z$ and saturated plane $D=Z+\langle u\rangle$, both axis norms have valuation at least two at three. The Gram calculation in Remark definitepair:depth gives (1) and $9\mid\mathcal H(w,w)$. Hence **no nonzero sum-zero rotation can occur as an inertia generator away from three** in such a model. In the repeated case satisfying (1), a local decomposition group equal to $A$ is impossible away from three, independently of the axis norm. The qualification on the chosen marking matters if applying this at several places.

## 2. Inertial normal form

Wild inertia acts trivially since the image is pro-three. Choose a generator of the tame three-part of inertia, written $\tau$. Its action on $C$ is a finite scalar since the equianharmonic curve has potential good reduction and the accompanying Artin action is finite. Thus the scalar belongs to $\mu_3$. By a local cubic twist, which does not change the line action or $M$, we can and do remove it. Write $R$ for the resulting inertia operator, $N=R-1$. Inertia preserves $\mathcal H$ since the cyclotomic multiplier here is unramified.

Reduction of $N$ has rank two in both cases, since
$$
    \bar N h=-v-(v\cdot v)z,\qquad
    \bar N x=-(v\cdot x)z\quad(x\in E),\qquad
    \bar N z=0 .
$$
Thus $\bar N^2 h=(v\cdot v)z$. Write $T^\tau=\ker N$. The rational rank of $N$ is two or three. Rank three is impossible. Indeed projection of $T$ onto $W$ is exactly $L_W^\#$ by unimodularity and primitivity. Hence $N L_W^\#\subset L_W$. The length of $L_W^\#/L_W$ equals that of $L^\#/L$, at least four by (1) and the elementary gluing exact sequence. This forces $v_\lambda(\det(N|_W))\ge4$ in rank three. But every eigenvalue of $R$ is a three-power root of unity by quasi-unipotence and the pro-three hypothesis, so each nonzero eigenvalue of $N$ has valuation at most one. This is a contradiction.

Consequently the rational rank is two, $N(T)$ is saturated and $T^\tau/\lambda T^\tau=\ker \bar N$. The space $W$ contains a one-dimensional fixed space. Its other two eigenvalues under $R$ are cube roots of unity, since any primitive ninth root or higher would have degree at least three over $F$. By [SGA 7, Exposé IX, 3.3, 3.5, 3.6](https://grothendiecksga.com/read/sga7/en/9-3.html), a unipotent power of $R$ has square-zero difference from the identity. If all eigenvalues are one then $N(T)$ is isotropic, of $F$-rank two in the nondegenerate three-space $W$, impossible. We distinguish the simple and double eigenvalue-one cases on $W$.

## 3. Simple eigenvalue one

Suppose the other two eigenvalues on $W$ are $\alpha,\beta\in\mu_3-\{1\}$, allowing a Jordan block if they coincide. First take $v=\pm u$. Then $\bar N$ has image $D$ and kernel $D^\perp$. We have $L_W/\lambda L_W=D^\perp$, and the form on $L_W$ has one unit elementary divisor and two others of valuations at least two by gluing. Write in an integral basis
$$
   L_W=\mathcal O e\perp L_0,\qquad
   \mathcal H(e,e)\in\mathbb Z_3^\times,\qquad
   \mathcal H(L_0,L_0)\subset\lambda^2\mathcal O .
$$
Then $Ne\in\lambda L_W$, and $N L_0\subset\lambda^2 L_W$ since $N L_W^\#\subset L_W$. All two by two minors on $L_W$ vanish modulo $\lambda^3$, in contradiction with the second characteristic coefficient $(\alpha-1)(\beta-1)$ of valuation two.

Now let $v$ have support two. Choose an integral lift $h_0$ of $h$ and set
$$
      n_0=(R-\alpha)(R-\beta)h_0,\qquad c=(1-\alpha)(1-\beta).
$$
Then $n_0\bmod\lambda=2z$. The operator in this formula is $c$ times the orthogonal projection onto the rational fixed space, including in the Jordan case. Indeed the non-one primary spaces are perpendicular to the fixed space by invariance. Thus $\mathcal H(n_0,n_0)=\bar c\mathcal H(n_0,h_0)$ with $\mathcal H(n_0,h_0)\equiv1\bmod\lambda$, and its valuation at three is precisely one.

Put $n=-n_0$, reducing to $z$. Integrally $T^\tau=\mathcal O n\perp B$ since $\mathcal H(n,T^\tau)\subset3\mathcal O$. The reduction of $B$ is a nondegenerate plane, as $\ker\bar N=\langle z\rangle+v^\perp$ with $v^\perp$ in the three middle coordinates. Take $w$ lifting $z$ as above, and $w_u\in L$ lifting $u$. Write $w=c_0 n+\lambda l$, $w_u=c_1 n+x$ with $l,x\in B$. Here $c_0\equiv1\bmod\lambda$ and $\bar x$ is nonzero isotropic. By (1), $\bar l$ is perpendicular to $\bar x$ and hence is a multiple of it. It follows that
$$
          \mathcal H(w,w)/3\equiv\mathcal H(n,n)/3\ne0\pmod3.
$$
More precisely the displayed value is one when $\alpha\ne\beta$, and minus one when $\alpha=\beta$, by the formula for $c$.

Suppose a member of the decomposition group induces $r_u$ and acts scalarly on $C$. Divide its action on $T$ by its scalar on $C$, a unit congruent to one, and call the resulting operator $Q$. It normalizes inertia, preserves $T^\tau$ and acts trivially on $L$. Therefore
$$
       (Q-1)T^\tau\subset W^\tau\cap T.
$$
Modulo $\lambda$ the left side contains $z$: the functional $u\cdot-$ is nonzero on $v^\perp$ since $u\notin\langle v\rangle$. Choose $w'\in W^\tau\cap T$ reducing to $z$. Since $w'$ pairs to zero with $w_u$, the preceding calculation gives $w'=c'_0 n+\lambda l'$ with $\bar l'$ a multiple of $\bar x$. Hence $\mathcal H(w,w')/3\equiv\mathcal H(n,n)/3\ne0$ modulo three, contradicting orthogonality.

## 4. Double eigenvalue one

In this case $R|_W$ has a Jordan block of length two at one and one further eigenvalue $\alpha\in\mu_3-\{1\}$. Write $X_0\subset T$ for the primitive line in the image of $R^3-1$ over $F$. It is isotropic. The fixed lattice for $R^3$ is $X_0^\perp$, and $R$ acts trivially on $X_0$. In particular $N(T)\subset X_0^\perp$. Put $x=X_0/\lambda X_0$ inside $M$. Since $N(T)$ is saturated,
$$
               x\subset \operatorname{im}\bar N\cap\ker\bar N.
$$
For $v$ of support two this gives $x=Z$. For $v=\pm u$ we get $x\subset D$. In both cases $\bar N(x^\perp)\subset x$. For the latter assertion in the scalar case use the skew operator $\bar N$ with image $D$ and kernel $D^\perp$. The induced alternating form $(a,b)\mapsto(\bar N a,b)_d$ on $M/D^\perp$ vanishes on the one-dimensional subspace $x^\perp/D^\perp$. This proves the assertion.

By the semistable reduction theorem pass to a finite Galois extension giving semistable reduction. Its inertia is open in the original inertia. The toric, fixed, and abelian lattices in the three-adic representation are respectively
$$
                  X_0,\qquad X_0^\perp,\qquad
                  T_3 B=X_0^\perp/X_0 ,
$$
where $B$ is the abelian part of the connected geometric special fibre. Indeed the inertia invariants for semistable reduction are the indicated fixed lattice and its perpendicular gives the toric lattice by [SGA 7 IX, 2.3–2.5](https://grothendiecksga.com/read/sga7/en/9-2.html). The torus has rank two over $\mathbb Z$ and $B$ is a threefold.

The principal polarization induces a principal polarization on $B$ with the indicated quotient pairing, by the duality of the abelian parts ([SGA 7 IX, 5.3–5.4](https://grothendiecksga.com/read/sga7/en/9-5.html)) applied to the given isomorphism to the dual. For positivity, the effective theta divisor extends by closure on the identity component of the Néron model. On the semiabelian special fibre $G$ it gives a line bundle with a nonzero section since the closure contains no component of the special fibre. Every such line bundle on $G$ is pulled back from a line bundle on $B$ modulo the characters of the split torus. This follows by realizing $G$ as the fibre product over $B$ of punctured line bundles from $\operatorname{Pic}^0 B$, applying homotopy invariance and localization. The direct image of $\mathcal O_G$ is the sum of their character powers, so one lift to $B$ is effective. The associated homomorphism is exactly the above isomorphism: the Poincaré formula $m^*\Theta\otimes\mathrm{pr}_1^*\Theta^{-1}\otimes\mathrm{pr}_2^*\Theta^{-1}$ extends over the identity component by uniqueness of line-bundle extension modulo the principal irreducible special fibre. On $G\times G$ the ambiguity of a lift from $B\times B$ is by separate character powers on the two factors, which do not affect its normalized correspondence. An effective line bundle defining an isogeny on an abelian variety is ample.

Deck and inertia act on $B$ preserving this polarization and the action on $T_3B$ is the indicated quotient. This follows by functoriality of the Néron model and the inertia descent action over the semistable extension. Write $a$ for the automorphism induced by $R$. The relation $\bar N(x^\perp)\subset x$ says $a$ acts trivially on $B[\lambda]$. It acts on $T_3 B[1/3]$ with just a single $\alpha$-line and the other eigenvalues one, since the Jordan block is removed.

Thus $e=(a-1)/(\alpha-1)$ is an actual symmetric idempotent on $B$. Here $\alpha$ denotes the appropriate deck power. Indeed $a-1$ factors through the isogeny $\alpha-1$ since it kills its entire étale kernel, and the idempotence and adjoint assertions can be read on rational Tate modules by unitary diagonalization and faithfulness. Hence $B$ splits as a polarized product with a principally polarized elliptic factor $E=eB$.

The Lie action of the deck on this elliptic curve has the majority type. On the generic tangent space the multiplicities are $(4,1)$, unchanged in the connected special fibre because the two characters remain distinct in characteristic $p\ne3$ and the two idempotents split the Lie bundle. The toric summand accounts for one of each by the integral rank-two character lattice and $1+\sigma+\sigma^2=0$. This proves the assertion. The first-kernel line of $E$ therefore has Hermitian norm one modulo three, in the same normalization as in the generic fibre. One way to verify the comparison, including at $p=2$, is to lift the elliptic curve with its specified deck action. The quotient by the order-three group is a projective line with three totally ramified points by the order-three first kernel and Hurwitz. Tameness and the identical local tangent characters identify the cover geometrically with $y^3=t(t-1)$, with appropriate choice of generator, by the Kummer description. This smooth projective cubic with its origin at infinity lifts with good reduction. The Weil pairing and characters specialize unchanged, giving the principal majority sign.

But the image of $N(T)$ in $T_3 B$ is contained in $T_3 E$, by applying $a-1$ rationally or by inspecting the eigenspaces. Its reduction is a nonzero line because $\operatorname{im}\bar N$ has dimension two and contains $x$. For $v=\pm u$ this is the isotropic line $D/x$, impossible. For support two it is the image of $v$ in $Z^\perp/Z$. Its Hermitian norm is $v\cdot v=2$, again impossible. This finishes the claim.


## 5. Application to a repeated pair with a third definite axis

Use the situation of fano-repeated-three §§1,3. On the positive pro-three subgroup assume the line group is
$$
                      A=\{r_v:\ \textstyle\sum v_i=0\}.
$$
The definite CM part has rank three with characters $B,B,B'$ over the positive global field and its completion $F_0$, where the first two are equal, $B$ comes from the plane $C$ of (1), and the ratio character for $B'$ takes values in $\mu_3$. The two distinct global characters have orthogonal eigenspaces, remaining perpendicular even where the local characters coincide. Denote generators of the repeated saturated lattice by $w,w_u$ and the third by $w'$. Assume
$$
 \bar w=\bar w'=z,\qquad \bar w_u=u,\qquad
       y=(w'-w)/\lambda\in T,\quad \bar y=e_1-e_2 .
$$
Reductions are modulo $\lambda$. Use $d(r_v)=v_2-v_1$, $\theta(r_v)=v_3$. We have
$$
   (\rho_{B'}/\rho_B-1)/\lambda\bmod\lambda=d,\qquad
    (\eta,u)_d=-d,\qquad (\eta,\bar y)_d=-\theta .
$$
Here $\eta(r_v)=(-v_1,v_2,0)\bmod Z$ with the usual base line. The sign in the formula for $u$ depends only on using minus dot product. Orthogonality of $w'$ to the repeated lattice and $(\bar y,u)_d=0$ give (1). Indeed $\mathcal H(w,w_u)$ is divisible by $\lambda^2$, and all diagonal norms on that lattice are divisible by three.

**Local reduction.** Suppose $X(F_0)$ is nonempty and $p\ne3$. Put $T'=\ker\mathcal H(-,w)$ and $M'=T'/\lambda T'$ inside $M$, so that $M'=Z^\perp$ and the chosen $\eta$ takes values there. For some local scalar twist the class of $\eta$ vanishes in
$$
                  H^1(F_0,T'[1/3]/T').
$$


### 5a. Conventions and auxiliary facts

Write $r_w(x)=-\mathcal H(x,w)$, and similarly for other vectors in the chosen definite spaces. These are equivariant maps from $T$ to rank-one modules with characters $\rho_B,\rho_{B'}$ as appropriate, also after any scalar twist. Indeed the Hermitian multiplier on a given Galois element is the common norm of its eigenvalues on the elliptic lines. Write $\gamma=(\rho_B-1)/\lambda\bmod\lambda$ for the first character of the twisted $B$, so the corresponding character of $B'$ is $\gamma+d$. We use $\sigma=\zeta^{-1}\equiv 1+\lambda\bmod\lambda^2$. Any local additive character can be prescribed for $\gamma$ by Kummer twisting.

In what follows put $V=T[1/3]/T$ (a discrete torsion group). Use $x\mapsto x/\lambda$ modulo the lattice for the embedding $M\hookrightarrow V$. Locally away from three, the mark is Kummer on $J$ if and only if there is $P\in V$ satisfying
$$
                     (g-1)P=\eta(g)/\lambda.                         \tag{2}
$$
Here and below notation such as $\eta(g)/\lambda$ means lift arbitrarily to the lattice and divide. This assertion follows by decomposing the finite-index pro-$p$ subgroup and the finite three-primary torsion in the local points, or just by the bijectivity of $\lambda$ on the quotient by three-primary torsion.

For a solution of (2), let $\widetilde P\in T[1/3]$ represent $P$. Then
$$
    A_w(g)=r_w((g-1)\widetilde P)\bmod\lambda
$$
is defined because $r_w\eta=0$ in the first kernel. Its value is unchanged by an integral adjustment of $\widetilde P$. Similarly $A_{w'}$ is defined. The adjoints give
$$
      A_{w'}-A_w=\theta,\qquad
      d,A_w\in L_B,\quad A_{w'}\in L_{B'} ,                           \tag{3}
$$
where $L_B,L_{B'}$ are the first Kummer lines of the elliptic curves. The first identity follows immediately from $\bar\lambda=-\lambda$ in the adjoint, using $r_y(\eta)=-\theta$ in the residual calculation. For the other assertions apply $r_{w_u}$ to (2) or observe directly that $A_w/\lambda$ is the coboundary of $r_w(\widetilde P)/\lambda$ modulo the rank-one lattice. The elliptic lines are one-dimensional by finiteness of the local three-primary torsion and rationality of the first kernel. The first line is spanned by $\gamma$ when that character is nonzero, by taking the first division of a generator of the rational first kernel. If $\gamma$ is zero, the line is unramified: inertia acts by a cube root on this rank-one lattice, necessarily one in this case, so (2) on that lattice has unramified right-hand side. The same statements apply with $\gamma+d$ to the other line.

Finally, local solubility of $X$ gives (2) on some twist over an extension of degree at most two. Take a local point off the lines with nondegenerate second fundamental form by Zariski density, and a null direction over at most a quadratic extension. The resulting asymptotic line on the appropriate $Y_t$ gives the Kummer assertion by the Fano Albanese construction in paper/basejoint.tex.

### 5b. Nontrivial inertia on the lines

By §§1–4, the inertia rotation has support two and the local line group is cyclic. Write $v=(v_1,v_2,v_3)$ for the rotation at $\tau$; then $d_\tau=d(\tau)=v_2-v_1\ne0$. Choose a Frobenius $\Phi$ with trivial line action. Use as reference twist $\gamma=0$, so $\tau$ acts trivially on the repeated plane. Its third definite eigenline has eigenvalue $\sigma^{d_\tau}$. The remaining two-space, orthogonal to all three definite lines, must have one fixed dimension, since the inertia rank on $T$ is two. It cannot have a unipotent rank-one block at one by §4. Its other eigenvalue must equal $\sigma^{-d_\tau}$: there is no possible Jordan block now, and a single repeated nontrivial eigenvalue of a semisimple operator would give $\bar N^2=0$. Thus $R=\rho(\tau)$ on this twist is of order three.

Lift $h$ to $h_0$ and take
$$
  T=U\perp B_0,\qquad
  U=\langle h_0,Rh_0,R^2h_0\rangle_{\mathcal O}.
$$
Indeed these three generators reduce to a basis of the nondegenerate space $\langle h,v,z\rangle$ by the line formula, so $U$ is a unimodular regular summand for $\langle R\rangle$ and $R$ acts trivially on $B_0$. Frobenius commutes with $R$ by the tame relation and $q\equiv1\bmod3$ for the residue cardinality $q$; it need not preserve this splitting. Both nontrivial rational eigenlines of $R$ lie in $U[1/3]$ and have primitive generators reducing to nonzero multiples of $z$ by the regular summand calculation.


Test now the two twists $\gamma=b d$, $b=\pm1$, so inertia becomes $R_b=\sigma^a R$ with $a=b d_\tau$, while $\Phi$ is unchanged. Write $\eta(\tau)=\bar N\bar x+\bar t$, with $x\in U$ and $t\in B_0$. Such a decomposition exists since the $U$ component in $\langle v,z\rangle$ is in $\operatorname{im}\bar N$. The elementary dot product gives
$$
       r_w(x)\equiv -d_\tau\theta(\tau)\pmod\lambda.
$$
In fact the coefficient of $v$ in that component of $\eta(\tau)$ is $(-v_1^2+v_2^2)/2=d_\tau\theta(\tau)$, and the coefficient of $v$ in $\bar N\bar x$ is minus the coefficient of $h$ in $\bar x$.

The general solution of the inertia equation in (2) is
$$
  P=x/\lambda+Y_b+P_b+t_0/\lambda,\qquad
  Y_b=\frac{t}{\lambda(\sigma^a-1)},\qquad
  P_b\in V_b,\qquad t_0\in B_0,                                         \tag{4}
$$
where $V_b$ is the image of the rational $R$-eigenline with eigenvalue $\sigma^{-a}$ in $V$. Indeed $R_b-1$ on $U$ has saturated image by rank two modulo $\lambda$, so its fractional kernel is exactly $V_b$. The other equation in (2) is $\Phi P=P$. On $V_b$ the map $\Phi-1$ is surjective, since otherwise there would be infinite rational three-primary torsion on this twist. On $V[\lambda]$ Frobenius is the identity. Therefore (2) is possible if and only if
$$
                  (\Phi-1)Y_b\in V_b[\lambda]=Z .
$$

The condition is identical for $b=1$ and $b=-1$ since $Y_{-b}=-\sigma^a Y_b$. At least one works. Indeed over the auxiliary extension of degree at most two from §5a, $d$ stays ramified. The Kummer line must be $\langle d\rangle$ by (3), so $\gamma=\pm d$ there. This twist is the restriction up to cubes of one of the two being tested, by Kummer theory. The restricted (2) implies (2) by restriction and corestriction of the class in $H^1(F_0,V)$. Hence both work.

Evaluate $A_w(\tau)$ on the two solutions. The $x/\lambda$ term in (4) contributes
$$
             a\,r_w(x)\equiv-b\theta(\tau)\pmod\lambda ;
$$
the $Y_b$ term contributes $r_w(t)/\lambda$ independently of $b$, while $P_b$ and $t_0/\lambda$ contribute zero. For $b=-1$ inertia acts trivially on the $w'$ target, so $A_{w'}(\tau)=0$ and $A_w(\tau)=-\theta(\tau)$ by (3). For $b=1$ this gives $A_w(\tau)=0$. As $r_w(R_b-1)=(\sigma^a-1)r_w$ has scalar of valuation one, $r_w(\widetilde P)$ is integral for this last twist. Since $r_w$ is primitive, we can therefore represent $P$ by an element of $T'[1/3]$. The map $T'[1/3]/T'\to V$ is injective, so this proves the required local assertion.


### 5c. Trivial inertia on the lines

If the local line group is trivial, $\eta=0$. Otherwise $d,\theta$ are unramified and at least one is nonzero. Use reference twist $\gamma=0$ as before. Then $R$ fixes the whole definite three-space, denoted $P_3$. The lattice of $P_3$ reduces to $\langle z,u,\bar y\rangle$: indeed it contains those three independent reductions. Its orthogonal two-space $W_2$ has lattice reducing to the totally isotropic $\langle z,u\rangle$.

On $W_2$ every eigenvalue of $R$ belongs to $\mu_3$. A semisimple $R$ has all eigenspaces split off integrally in $T$: use the distinct eigenvalues modulo $\lambda$ of $(R-1)/\lambda$. Thus no nonidentity eigenvalue can occur, since then a nonzero unimodular summand would have totally isotropic reduction. A double nontrivial eigenvalue with a Jordan block is impossible as well. Write $L_2=T\cap W_2$. Then $(R-1)L_2^\#\subset\lambda L_2$, by projection from $T$. This forces determinant valuation at least four on $W_2$ instead of two. Hence $N=R-1$ has square zero and rank at most one.

Write $V'=T'[1/3]/T'$. If $N=0$, (2) holds in $V'$ on the reference twist by surjectivity of $\Phi-1$ there, again by finiteness of rational torsion. Otherwise write
$$
         NT=\lambda^s\mathcal O n,\qquad
         NT'=\lambda^{s+\nu}\mathcal O n ,
$$
with $n$ primitive in $L_2$, $s\ge1$ and $\nu\ge0$. The second image is nonzero since $L_2\subset T'$.

Test twists with $\gamma$ unramified. The component map is
$$
          (V')^\tau\longrightarrow \mathcal O n/NT',\qquad
                        P\longmapsto N\widetilde P\bmod NT' .
$$
It is surjective by the definition of $n$, with divisible kernel coming from the rational kernel of $N$ on $T'[1/3]$. The operator $\Phi-1$ is surjective on that kernel by the same finiteness argument. On the target Frobenius acts by $q^{-1}\Phi$ by the tame relation. Thus (2) holds in $V'$ if the component of $\eta(\Phi)/\lambda$ lies in the image of $q^{-1}\Phi-1$. Choose the unramified scalar twist so this last multiplier on $\mathcal O n$ has valuation one. This is possible since it vanishes residually and twisting adds any first digit. The component is killed by $\lambda$, so the assertion follows if $s+\nu\ge2$.

If $s=1,\nu=0$, the component group maps isomorphically to the analogous one for $V$. Use the auxiliary extension of degree at most two. The locally soluble twist there must have $\gamma$ unramified: for $d\ne0$ this follows from (3), and for $d=0$, $\theta\ne0$ a ramified $\gamma$ would put $A_w,A_{w'}$ on the same ramified line, again contradicting (3). On this extension the component thus has order three, with trivial Frobenius action, and solubility of (2) forces the image of $\eta(\Phi)/\lambda$ to be zero there. More explicitly, inertia is replaced by $\tau^e$ with $e$ prime to three and the unramified Frobenius value of $\eta$ is multiplied by the residue degree $f$ prime to three. Hence the component is multiplied by $ef$ after identifying the target with the original one, independently of the unramified twist. It was already zero over $F_0$. This finishes the local reduction.


### 5d. Boundaries of this assertion

The projection-as-Kummer argument uses only integral Tate maps. In particular no rational positive splitting of the original principal polarization is asserted. The proof supplies no local Kummer assertion in $T'$ at primes over three. It does not establish the simultaneous global scalar and cochain conditions for the modified mark or the vanishing of the associated higher geometric observables. If those can be obtained, passage from the reduced lattice $T'$ to the original $T$ at the end is in the favourable direction by the inclusion, with no loss of a power of $\lambda$.

For clarity on §§3–4, the divisibility $\mathcal H(n,T^\tau)\subset3\mathcal O$ follows from $n=-c\,\operatorname{proj}_{T^\tau[1/3]}h_0$. The element $Q$ normalizes the untwisted inertia because $q\equiv1\bmod3$ and the removed scalar has order dividing three. The containment of $N(T)$ in the elliptic factor after passing to $X_0^\perp/X_0$ follows since the image of the Jordan block lies in $X_0[1/3]$ and the sole remaining image is the $\alpha$-eigenline.

