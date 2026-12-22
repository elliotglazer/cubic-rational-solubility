# Exact monodromy of the other direction along a line

This is a local geometric refinement of `paper/basejoint.tex` and [ramification.md](ramification.md), using the Fano geometry and the residual line identification of `paper/mastergeo.tex`. It concerns all finite lengths on the actual fivefold. No Tate–Shafarevich, global Brauer–Manin, or proposed marked-interpolation assertion enters the monodromy calculation.

## 1. Statement

Let $X:F=0$ be a smooth cubic surface over a number field $k$, let $L$ be a geometric line on it, and work over its field of definition $k_L$. Let $J=J_1$ and $\sigma:z\mapsto\zeta^{-1}z$, $\lambda=\sigma^2-\sigma$. Adopt **$L$ as the origin line** in the marking, so the residual cocycle $\eta$ is zero over $k_L$. Put $T_+=T_3J$, which is $T_\chi$ in `mastersetup.tex`. It is free of rank five over $\mathcal O=\mathbb Z_3[\sigma]$. Write $\mathcal E_L$ for the set of geometric Eckardt points on $L$, $e=|\mathcal E_L|\le2$. Let $\tau_P$ be the Eckardt involution at $P$, lifted to the threefold by fixing $z$. Define
$$
 T_L^-=\bigcap_{P\in\mathcal E_L}\ker(1+\tau_P:T_+\to T_+).
$$
This is a $G_{k_L}$-stable direct summand of $\mathcal O$-rank $5-e$. The empty intersection gives all of $T_+$.

At a general point $Y$ of $L$, one direction of triple contact is $L$ itself. The **other direction** gives a line on $Y_t:F=t z^3$ for a cubic scalar $t$ defined up to cubes, and therefore actual division data as in the opening of `basejoint.tex`. For each $j\ge2$, write
$$
 N_j=T_L^-/\lambda^{j-1}T_L^-,\qquad
 \mathcal H_j=N_j\rtimes \mu_3,\qquad
 (x,a)(y,b)=(x+\sigma^a y,a+b)
$$
in the scalar coordinates $\zeta^a$. The semilinear action on $N_j$ and the cyclotomic action on $a$ preserve this group law. The geometric monodromy of the other direction's scalar and length-$j$ division choices, made in the indicated summand, is **all of $\mathcal H_j$**. Over the full Tate module this means that the missing $e$ directions can be set to zero by change of divisions. No further restriction occurs on the remaining summand.

At a sufficiently large good finite place $v$ with residue field of size $q$ over which $L$ is defined, **every** unramified local $\mathcal H_j$-torsor class occurs on the other direction. Equivalently one can prescribe the scalar reading $a$ and the translation reading $x\in N_j$ at Frobenius, allowing the choices of cube root and divisions in the convention of the draft. With the base line $L$, the length-$j$ cocycle itself is $\lambda x$ in $T/\lambda^j$. For fixed $j$, outside finitely many bad reduction places, the inequality
$$
 q>(22\,|\mathcal H_j|+3)^2,\qquad
 |\mathcal H_j|=3^{1+(j-1)(5-e)}
$$
suffices. No splitting assumption on $\mu_3$, the other lines, or the higher torsion is needed. Moving the ground point transversely to $L$ then allows any nonzero local cubic class parameter on the first sheet, including either ramified valuation class and any unit factor, with the first lift given by the line centre and the other data unchanged to the requested length.

## 2. The Eckardt summand and a residual basis

The tangent-plane map along $L$ is a separable double cover of the pencil of planes containing $L$, by the base-point-free pair of normal quadratics. Every Eckardt point on $L$ is a critical point, hence $e\le2$. For a given $P$ choose coordinates with $P=(1:0:0:0)$ and
$$
 F=x_0^2 l+x_0 Q+C.
$$
Here $l,Q,C$ are forms in the remaining coordinates. The tangent section is three lines through $P$, so $Q$ is divisible by $l$. Completing the square gives an involution negating the new $x_0$; this is intrinsic because its projectivization is the residual-intersection involution with centre $P$. The indicated lift to the threefold is the one given by the reflection in these coordinates leaving $z$ fixed. This choice is independent of coordinates: it is the lift on the original vector space with eigenvalue $-1$ on the centre line and $+1$ on the fixed hyperplane, and preserves $F$.

When there are two such points, take them on $L=\{y=z'=0\}$ as the first two coordinate points. The coefficient linear forms of $x_0^2,x_1^2$ in $y,z'$ are independent. Otherwise the tangent planes at these two distinct critical points of a degree-two map would coincide. Use those linear forms as $y,z'$. The coefficient of $x_0x_1$ is divisible by both $y,z'$ by the two Eckardt conditions, so is zero. Similarly the coefficients of $x_0,x_1$ are divisible by $y,z'$ respectively. Completing the squares independently gives
$$
 F=x_0'^2 y+x_1'^2 z'+C(y,z').
$$
The two involutions commute. They are permuted by $G_{k_L}$, so their common negative projector
$2^{-e}\prod_{P\in\mathcal E_L}(1-\tau_P)$
is integral at three and Galois invariant.

The ten lines meeting $L$ form five pairs $M_i,M_i'$ with $L+M_i+M_i'$ a plane section. In the residual notation $w_M=M-L$ they satisfy $w_{M_i'}=-w_{M_i}$. The five $w_{M_i}$ form a basis of $M=J[\lambda]$. To check this directly take a blowup marking $L=e_6,\ M_i=h-e_i-e_6$. In
$$
 V=\operatorname{Pic}(\bar X)/(H,3\operatorname{Pic}(\bar X)),
 \qquad H=3h-\sum e_i ,
$$
the six classes $r_L,r_{M_i}$ form a basis. Indeed the putative relation
$a e_6+\sum b_i(h-e_i-e_6)=cH$
modulo three first gives $\sum b_i=0$, then $b_i=c$ for $1\le i\le5$. Hence $c=0$ and all coefficients vanish. The five differences are the degree-zero part under the residual identification of the draft.

For an Eckardt point in pair $i$, $\tau_P$ fixes its two lines individually. In every other pair it exchanges the two lines. Indeed the plane containing $L$ and that pair contains $P$, so is stable under the reflection. An invariant line not through $P$ would lie in the fixed hyperplane. Its section on $X$ is the smooth plane cubic $C=0$ in the completed-square model, which contains no line. Smoothness here follows from smoothness of $X$ by setting the reflected coordinate to zero. Thus on the displayed residual basis $\tau_P$ has eigenvalue $+1$ exactly at its own pair and $-1$ on the others. The integral projector therefore has residual image of dimension $5-e$ and this is also its $\mathcal O$-rank. In particular the other pairs give a basis of $T_L^-/\lambda$.

## 3. The actual line lies in the indicated factor

Let $a$ denote the Albanese map of $S_1$. On $L$ omit all intersections with other lines and the two critical points. This removes at most twelve points. On the remaining open $U$ the other direction is distinct and not a line on $X$. In a local frame $v(Y)$ representing it write $c(Y)=F(v(Y))$. Adjoin $s^3=c(Y)$ to obtain the line
$$
 \ell_s:[a':b']\longmapsto[a'Y+b'v(Y):b's]
$$
on $Y_1$. These local covers glue: a change of frame multiplies $s$ by the scalar rescaling $v$, and a multiple of $Y$ in $v$ does not change the line. The cover $\widetilde U\to U$ is geometrically connected because at every non-Eckardt crossing $Y=L\cap M_i$ the coefficient $c$ in a regular frame has order one. Indeed the direction projection is étale there, and on the other sheet the line divisor of $M_i$ meets the pullback of $L$ transversely. Its equation is the coefficient $c$ by the four étale line-deformation coordinates in `mastergeo.tex`. At least three pairs are non-Eckardt.

Put $P(s)=a(L)-a(\ell_s)\in J$. For every Eckardt point $P\in L$, a generic $\ell_s$ and $\tau_P\ell_s$ are distinct lines in the plane they span with $P$. This plane is stable under the reflection, and contains $L$ since it contains $P$ and $Y$. The plane section of $Y_1$ is thus
$\ell_s+\tau_P\ell_s+L$.
It is a genuine plane section because a smooth cubic threefold cannot contain a plane: its two normal quadratics would have a common projective zero. The plane over the branch line $L$ in the projection to $\mathbb P^3$ cuts out $3L$. The two plane-section cycles are rationally equivalent. Their Abel–Jacobi difference vanishes, whence
$$
                  (1+\tau_P)P(s)=0 .
$$
The relation holds on the whole cover by continuation.

Let $J_L^-$ be the image of $\prod(1-\tau_P)$ on $J$, a connected abelian subvariety defined over $k_L$, with Tate module $T_L^-$. The common negative locus can have multiple components, but its quotient by $J_L^-$ is killed by $2^e$, since the product acts as $2^e$ on it. The connected curve $\widetilde U$ maps to one such component. It specializes at a non-Eckardt crossing to $-w_M$, killed by three, since $\ell_s$ specializes to that branch line. Its class modulo $J_L^-$ is killed by both $2^e$ and three, hence is zero. This proves $P(s)\in J_L^-$ without an assumption of a connected full fixed locus.

## 4. The finite covers and their monodromy

Over $\widetilde U$ take divisions
$$
 \lambda^{j-1}b=P(s),\qquad b\in (J_L^-)^{\chi^{j-1}}
$$
using the geometric identification for the sign. This is finite étale. Over $U$ the total cover is a right torsor for the indicated finite étale group $\mathcal H_j$. In geometric coordinates the action is
$$
       (s,b)\cdot(x,a)=(\zeta^a s,\sigma^{-a}(b+x)).
$$
Here $N_j$ identifies with the kernel in the source of the displayed isogeny by the signed convention. Since $P(\zeta^a s)=\sigma^{-a}P(s)$, this preserves the equations. Composition gives the group law in Section 1 and the Galois action respects it, including the cyclotomic inversion of $\sigma$. For a choice of division and cube root the Galois reading is
$$
        a_g=\phi(g),\qquad x_g=\sigma^{a_g}g b-b.
$$
This is the cochain in the twisted lattice, in the bottom inclusion $\lambda:T_\chi/\lambda^{j-1}\to T/\lambda^j$. Thus the fibre really gives the ordinary full local lift at that length.

For the geometric monodromy reduce first to the abelian quotient
$$
          (N_j/\lambda N_j)\oplus\mathbb F_3 .
$$
At a non-Eckardt crossing with a line $M_i$ take the positive local Kummer inertia on $s$. The scalar reading is one. The section $P(s)$ tends to $-w_{M_i}$, and a chosen division extends to a division $b_0$ there by étaleness of the isogeny over the $s$-disk. The inertia value $x$ is therefore $(\sigma-1)b_0$, under the identification of the constant geometric torsion. Its reduction in the first kernel is
$$
 \lambda^{j-2}(\sigma-1)b_0=
       \frac{\sigma-1}{\lambda}(-w_{M_i})=-w_{M_i}
$$
since $(\sigma-1)/\lambda\equiv1\bmod\lambda$. Changing the path to such an inertia conjugates its image, invisible in the abelian quotient. The two crossings of each non-Eckardt pair consequently supply $(-w_{M_i},1)$ and $(w_{M_i},1)$. Their sums and differences span the entire displayed quotient, by the residual basis calculation and invertibility of two.

Let $B_j$ be the image of the geometric fundamental group. Its scalar kernel $K_j=B_j\cap N_j$ reduces onto $N_j/\lambda N_j$ by this quotient calculation. Conjugation by an element of $B_j$ with scalar one acts by $\sigma$ on $N_j$, hence $K_j$ is an $\mathcal O$-submodule. Nakayama, or finite iteration of $N_j=K_j+\lambda N_j$, gives $K_j=N_j$. The scalar image is all of $\mu_3$, proving $B_j=\mathcal H_j$.

At $j=2$, `basejoint:equation` with this origin writes the affine coordinate as $B=(\phi,-x)$. Thus its exact geometric image is
$$
           \langle r_L,\ r_{M_i}\text{ for non-Eckardt pairs }i\rangle
$$
of dimension $6-e$ after the sign identification. At larger lengths the same computation supplies the whole translation summand. No claim is made that a representative with arbitrary nonzero missing components is impossible after a coboundary change. The precise assertion concerns the torsor classes with anti-invariant divisions and their images in the full torsor.

## 5. Local realization and the precise choices allowed

For each fixed $j$ spread the geometrically connected finite étale cover and action out to the good places, deleting finitely many additional places if necessary. The source group scheme is allowed to have nontrivial Frobenius action. Given a desired unramified local class, take its finite-field torsor $Z$ under $\mathcal H_j$ and form the scheme over $U$ of equivariant isomorphisms from $Z$ to the fibre of the constructed cover. Geometrically this is the same connected cover, since $Z$ is geometrically trivial. It is finite étale of degree $n=|\mathcal H_j|$ over $U$, with tame compactification because its geometric Galois group is a three-group and the residue characteristic is not three. Riemann–Hurwitz with at most twelve punctures gives $2g\le10n+2$. At most $12n$ geometric points were omitted. The smooth-curve Hasse–Weil bound therefore gives a point in the open once
$$
                 q+1>(10n+2)\sqrt q+12n ,
$$
in particular at the stated threshold. Such a point realizes exactly the desired isomorphism class. Every element of $\mathcal H_j$ can serve as a Frobenius reading of an unramified cocycle, since the element with Frobenius in the finite semidirect product has finite order. Choosing the fibre point, equivalently the cube root and division, realizes any representative in its twisted conjugacy class.

At the chosen residue point on $L$ the two directions of triple contact are distinct, so Hensel lifting gives two sheets near that point over the local field. On the second the cover is finite étale in this neighborhood, hence its unramified class persists for all lifts in that residue ball. On the first, the parameter for the line $L$ has simple order in a transverse coordinate of the surface. Its value can be specified arbitrarily in the maximal ideal by Hensel's lemma, in particular with any given nonzero cube class or with a sufficiently small nonzero cube representing the trivial class. The first lift uses the branch line centre: after adjoining the cube root the moving line reduces to $L$, so the difference has unique compatible divisions in the kernel of reduction away from three. This is precisely the local comparison used in `basejoint.tex`. The companion prescription is unchanged through length $j$.

Thus these are actual **simultaneous local** lifts from a common nearby surface point. Under the hypothesis that $X(\mathbb Q)$ already has a rational point, [the approximation theorem](conductor.md) can also impose any finite list of such choices at sufficiently large rational primes in an actual global direction pair, with bounded extra support. Without that hypothesis the argument remains local. It does not produce a global twist by itself.
