# Arbitrary local Kummers and additive valuations

This reviews C09/universal.tex against C09/wild.tex (9c9169eeca5a), and records a simplification and some local consequences. The conclusions about cochain tests assume the same marked lattices, Hermitian convention and true maps, on the positive group. They do not on their own give the later dimensions, primary pairings, or norm switches.

## 1. The remaining linear test is automatic

Let $X'_2$ be any true local lift on a scalar with first digit $\tau'$. Denote its $h$-coefficient after one division by $q$. The projections of wild.tex §2 give the additive first Kummers $q,q-\theta$ on $E_1,E_2$ and the odd first Kummer $d$ on $E_1$. The torsion Kummers on the two elliptics are $\tau',\tau'-d$. Thus, in local cohomology,
$$
 [q\cup\tau']=[q\cup d]=[(q-\theta)\cup(\tau'-d)]=0 .
$$
It follows that $[\theta\cup\tau']=[\theta\cup d]$. In fact the latter vanishes by the Steinberg relation, since $v=(a+3\ell)/(a-3\ell)$ satisfies $v(v+1)=D/(a-3\ell)^3$. Restriction to the quadratic sign extension is injective on three-torsion. Alternatively the sum of these local invariants is already zero by reciprocity for the two old global characters. Thus **no residual scalar condition is needed** in the universal lemma, even when using a different initial global scalar $\tau^0$.

## 2. Audit of the second coefficient

Write $X=X^0$, $c=b^*$, and $D=PX-\partial c$ in the notation of that lemma. Its reduction is zero because $P\eta=\partial c$ modulo $\lambda$. Moreover $D/\lambda$ has no $h$ coefficient. Indeed $X$ takes values in $T'$ since its $h$ entry is divisible by $\lambda$. On $T'$ the operator $P$ is $-\lambda$ times the difference of the orthogonal elliptic projections, and $\partial c$ lands in $\lambda T'$ since the positive residual action is trivial there. Hence $D/\lambda$ lies in $T_J\cap T'$, as required.

For the cochain $\mathcal K$ of C09/universal.tex the terms in its differential are $H(\partial X\cup D)+H(D\cup\partial X)$ by skew adjunction. The potential coefficient of $\lambda^2$ vanishes because the error is on $z$ and $D/\lambda$ has zero $h$ coefficient. Changing the lift by $\lambda^2 W$ similarly has cross terms $\lambda^2(H(W\cup D)-H(D\cup W))$, zero modulo $\lambda^3$. All three initial terms have zero reduction, so the even part divided by $\lambda^2$ is a genuine additive coefficient with no lift ambiguity. The cyclotomic multiplier permits this extraction.

For a true local Kummer continue to $\lambda^4=9$, adjusting by a lifted coboundary to retain the original two letters. Then the two $\partial c$ terms are a coboundary. On the positive group the odd coefficient of $H(v,\lambda Pw)=-\lambda H(v,Pw)$ modulo nine is the negative even part of $H(v,Pw)$. This odd coefficient is the ordinary Weil form up to a fixed unit from the choice of Hermitian normalization. Both $X'$ and $\lambda PX'$ are local Kummers, so that cup vanishes. The map from $H^2(k_v,\mu_3)$ into $H^2(k_v,\mu_9)$ is injective, equivalently by surjectivity of the cube map $H^1(k_v,\mu_9)\to H^1(k_v,\mu_3)$ on Kummer classes. Thus the asserted coefficient-two local invariant vanishes.

I checked the substitution in the expansion term by term. In the notation there, subtract $\Omega(U_g,gU_h)+U_g\cdot gy_{0,h}-y_{0,g}\cdot gU_h$ from the coefficient change. The terms still involving $p,q$ cancel. Using $[K_2]_1=r_g-r_{gh}$, $[K_1]_1=-[H(x,A)]_1-\beta(x,\rho_gY_h)-r_h$ and $[H(x,A)]_1+r_g=-2a_g-\beta(x,Y_g)$, what remains is
$$
 s r_g+t r_h-(s+t)r_{gh}
 -t a_g-s a_h+(s+t)\partial a(g,h)
 -\tfrac12(s^2l_h+t^2l_g)-st(l_g+l_h).
$$
This is precisely $\partial(s(r+a)+s^2 l/2)$. In the first linear comparison the term $-t\beta(x,z_1)$ has the stated sign, since the first cup factor has twist $D_s$ and the second $D_{s+t}$ acted on by conjugation. The same argument after projection to $B$ is valid because the first error on $z$ is killed there. These checks verify the universal comparison.

## 3. Local consequences beyond valuation two

Let $n=v_3(a)$. The tame residue checks of wild.tex §6 for an everywhere locally soluble Hesse surface do not use $n=2$. They imply that $\theta$ annihilates $3$ at the tame primes, hence also at three. In the quadratic field normalized by $v_3(3)=1$, the radical of $\theta$ up to sign has first departure from unity at depth $|n-3/2|$. For $n=0,3$ this gives a nonzero unramified character by the final unit grade, impossible. For $n=1,2$ comparison with $a=\pm3^n$ shows $a/3^n\equiv\pm1\bmod9$, as in wild.tex §8. At $n=1$ the comparison values give primitive cube roots, since $(1+\ell)/(1-\ell)=\zeta$. At $n=2$ they give primitive sixth roots.

At $n=1$ write $a=3u$. Then $D=54u(u^2+3)$ is a local cube, and after interchanging and common cube scaling the roots of $F$ have $r_2=1,\ v_3(r_1)\ge6$. For $T=1$ the first Kummer on $F$ over any finite extension is the toric graph up to the orientation sign. Indeed take
$$
             3/2<v_3(z)<v_3(r_1)-3/2 .
$$
Both $1-r_1/z$ and $1-z$ are cubes by the principal-unit logarithm. The radicand is a cube and the readings are $z,-z$ modulo cubes. The interval contains both valuations 2 and 3 and permits arbitrary units. Integral multiples of the valuation uniformizer in that interval generate the valuation classes modulo three even in extensions, since the interval contains consecutive integral valuations in the extension's normalization. Thus these readings span the full graph, and equality follows by local duality over the sign extension and trace. On the original surface $x_0=-1/\sqrt[3]D,\ y_0=V=0,\ U=1$ gives the tangent direction varying $V$, hence a line on the scalar $-h_0$, with first elliptic parameter $-1$. One can also take the actual divided elliptic axis giving $q=-\theta$ locally on a split copy, since $\theta$ is an additive Kummer at $T=1$.

For $n\le-1$, $D\sim2,\ h_0\sim1,\ \theta=0$ locally. The point $x_0=y_0=0,\ U^3=h_0 V^3$ has the two coordinate tangent directions giving lines on scalars $D,D^2$. Here the base elliptic parameter is $1/h_0$, and changing the scalar by $c$ multiplies the parameter by $c$ under the convention $Z^3\mapsto c Z^3$. This follows by the substitution $Y'=cY,\ X'=cZ$ in $Y(Y+T_b)=c Z^3$. At $T=D$ one has $K_1=\langle d\rangle,\ K_2=0,\ K_F=\langle dt,de\rangle$ over $\mathbf Q_3$. Indeed the roots scale by a common cube to units with distinct reductions $1,-1$. For any closed point, a strictly positive or negative valuation of $z$, or a strictly positive valuation of one $z-r_i$, must be divisible by three in the integral normalization by the curve equation. Thus all norms of both readings are units modulo cubes. The two torsion readings are nonzero unit classes in the two separate directions, giving equality. The same unit valuation argument and torsion suffice for $K_1$.

## 4. Restricted first interpolation at $s=0$ or $s=\theta$

Assume $d,\theta$ nonzero, the signed lattice and class group hypotheses of C09/wild.tex, and one global two-letter trial $X^0$ with error confined to $\lambda z$ and $h$-projection $s=0$ or $s=\theta$. The corresponding negative or positive reference of §6 is such a trial. Prescribe true local lifts $X'_2$ on any local scalars $\tau'$, with the same fixed $s$. There is one additional scalar sum to check. It can be computed entirely from the elliptic projection which is zero in the first letter.

Write $A_{i,v}$ for the local second letter on $E_i$ obtained by lifting $X'_2$ locally through length three and projecting as in §2. If $s=0$, $A_{1,v}$ is an odd first Kummer on $E_1$. If $s=\theta$, $A_{2,v}$ is an odd first Kummer on $E_2$. The extra sum is respectively
$$
             \sum_v \operatorname{inv}_v(A_{1,v}\cup\theta),
                 \qquad
             \sum_v \operatorname{inv}_v(A_{2,v}\cup\theta).
$$
Its vanishing suffices for first interpolation with that fixed $s$. The first sum vanishes whenever $\theta$ belongs everywhere to the additive first condition on $E_1$, and the second under the analogous hypothesis on $E_2$. At a place with $d=0$ both sums always have zero local term since the two scalar conditions coincide and one projection supplies $\pm\theta$.

**Proof.** Use $V_0=\langle r,y,b,b^*,z\rangle$ instead of $V$ in the affine argument. Its dual is the quotient of the original dual by $\langle z\rangle$ in the polarized identification. On positive elements take half the difference of the readings at each order-three generator and its inverse. By the signs the $d$-reading in the dual is a combination of $h,b,b^*$, and the $\theta$-reading a combination of $y,r^\vee$. Commutation kills the $h$ coefficient since $N_\theta h=-b$ while $N_d y=0$ in the quotient. The coboundary of $y$ removes $\theta r^\vee$. The resulting three independent dual cocycles are
$$
     (-d^2/2,db),\quad (-d^2/2,db^*),\quad
                        (\theta^2/2,\theta y).
$$
They are literal cocycles by the displayed action in §6 and their sum is the old $\eta$-test. All kill $z$. The universal lemma settles the first and the sum. Thus only the third needs checking.

Let $s'$ denote the *change of scalar* $\tau'-\tau^0$, retaining $s$ for the fixed $h$-projection. In the third test the $s'_g\theta_g\theta_h$ term from transport cancels the pointwise term of the affine lower correction. The resulting cup is
$$
              s'\cup\theta^2/2+(\xi'_y-\xi^0_y)\cup\theta.       \tag{1}
$$
Indeed $\beta(y,y)=-1$ and $\beta(\eta_g,y)=-\theta_g$. On the first neighbor the lower coefficients on $e_1,e_2,e$ of a local continuation are $a-d\theta,a-\xi'_y,a+\xi'_y$ for the same unknown last $h$-letter $a$, using integral lifts compatible with the displayed basis. Thus
$$
       A_{1,v}-A_{2,v}=\xi'_y-d\theta,\qquad
       \partial(\xi^0_y-d\theta)=-\tau^0\cup\theta-d\cup(s-\theta)
$$
on positive groups. For the second formula one may subtract the lower $e$ reading from the $e_2$ reading to eliminate the common pole. The reference error on $\lambda z$ is invisible modulo the second neighbor letter in these entries. Explicitly $\partial \xi_y^0=-\tau^0\cup\theta-d\cup s-\theta\cup d$, and subtracting the differential of the pointwise $d\theta$ gives the displayed equality.

For $s=\theta$ take a global scalar trial on $E_1$ with upper $\theta$, lower $\xi^0_y-d\theta$. For $s=0$ take a global trial on $E_2$ with upper $\theta$, lower $\xi^0_y-d\theta$. In the second case the appropriate local scalar continuation is the *negative* of the actual one on $E_2$. The scalar differential just proved gives a cocycle in either case. Compare it with the true local trial on the new parameter by the linear self-cup calculation of C09/universal.tex. With upper $x=\theta$ and lower difference $v$, the invariant of
$$
                          s'\cup\theta^2/2+v\cup\theta
$$
sums to zero by reciprocity and Kummer orthogonality. This is also seen directly from the dual cup for $(-x^2/2,x)$ on the norm-one elliptic. Subtracting it from (1) leaves $-A_{2,v}\cup\theta$ when $s=\theta$ and $A_{1,v}\cup\theta$ when $s=0$. A change of local continuation adds the same scalar first Kummer on both elliptics, annihilated by $\theta$. This proves the asserted criterion, including its independence of lifts.

For the supplementary-prime step the equivariant alternating forms on $V_0$ are precisely $r^\vee\wedge\pi_b,r^\vee\wedge\pi_{b^*}$. Indeed the signs permit $r,y$ against $b,b^*,z$. Invariance under $\theta$ forces the $y,b$ and $y,z$ entries zero and the $y,b^*$ entry equal to the $r,z$ entry. Invariance under $d$ forces the sum of these last two to vanish. The first remaining form is the restriction of the old $\Omega$, since $P$ on the restricted lower space has image in $z$; the second is the old torsion form. Both tests thus vanish by the universal and torsion calculations. The affine columns $(1,p)$ now range over $p_h=0$, spanning the restricted module, and the graph and color arguments apply unchanged. This keeps $s$ literally fixed at all new sites and globally.
