# Sign-trivial alternative and its limitation

This note concerns the exceptional branch of C14/ordered-graphs.md §2, C29/exceptional.md and paper/aone.tex. Only the first-space results below are unconditional under their displayed inputs. Passing to a field containing the cube roots of unity loses the signed parity argument. In particular this approach does not prove a terminal theorem on the arithmetic family.

## 1. Three primes for a Lagrangian move

Let $k$ contain $\mu_3$, fix a generator and use $\mathbf F_3$ throughout. Let $U$ be the sum of the degree-one spaces at a finite set $S$, with its alternating sum of local Tate forms. Require the old relaxed localization to be injective and have image $H=H^\perp$. Include $3,\infty$ and all original ramification in $S$, and use self-annihilating conditions at the earlier auxiliary sites. Let $\tau$ be the current scalar, with a nonzero localization at $S$. Preserve some classes $A\subset H$ literally, with $\tau\notin A$. In particular assume that splitting the residual line field is guaranteed by killing $A$. As in paper/grassmann.tex all prime prescriptions are on the full class spaces unrestricted at the earlier auxiliary sites. Use residue coordinates so reciprocity pairs two local vectors as $u m'-m u'$, where $u$ is unramified reading and $m$ residue.

One can reach any Lagrangian $H'$ containing $A,\tau$ by a succession of three-prime moves, retaining injectivity. It suffices to replace
$$
 H\ \longmapsto\ \ker(F_r|_H)+\langle w\rangle,\qquad
 w\notin H,\quad w\perp A,\tau,\quad F_r(x)=\langle w,x\rangle.
$$
Use the sign convention for $F_r$ making it the evaluation required by reciprocity for a source with old localization $w$. This functional is nonzero on $H$ by self-duality. Taking $w$ in the target outside the current space increases the intersection with the target. Give $w$ zero coordinates at the earlier auxiliary sites, which defines $F_r$ on the full old space.

First choose $r$ with this Frobenius and use Poitou–Tate to get $X_r$ of residue one there, old coordinates as specified and unramified elsewhere. Then choose $p,q$ to have evaluations $\nu,-\nu-F_r$ with $\nu(\tau)=1,\ \nu(A)=0$, and impose $X_r(p)=X_r(q)=0$ by the private ramification at $r$. The summed evaluations vanish on the full old space, so the same Poitou–Tate argument gives a switch $\xi$ zero at all earlier sites and of residue one at each of the three new sites. Impose the lines of $\tau+\xi$. Reciprocity of $X_r,\xi$ gives $X_r(r)=\xi(r)$, hence $X_r$ is itself admissible.

Any new class of residues $m_p,m_q,m_r$ satisfies $m_p=m_q$ by reciprocity against $\xi$. Subtract
$$
             m_p(\tau+\xi)+(m_r-m_p)X_r.
$$
What remains is an old class in $\ker\nu\cap\ker F_r$. These classes, $X_r$, and $\tau+\xi$ are independent at the old sites by $w\notin H,\ \nu(\tau)=1,\ F_r(\tau)=0$. This proves the assertion. In contrast, the two-prime change with evaluations $\nu,-\nu$ preserves $H$ and injectivity exactly, by the same argument with no $r$. Its continuation is
$$
                       x\longmapsto x+\nu(x)\xi .
$$
This latter operation needs no further auxiliary prime. It is useful as the terminal change when the required total Artin reading over a cyclic cubic field vanishes on old base characters.

## 2. A common first-space graph over a sign-trivial field

Here is a precise abstract case. Write $D\subset U$ for the scalar Lagrangian, and $L\subset U^3$ for the threefold Lagrangian with equal reduced norm on $e,f,g$. Let the active part have symplectic coordinates $(d_i,u_i)$, $1\le i\le p$, with $D$ given by $u=0$. The active relations for a vector in $L$ are
$$
 u_e=u,\quad u_f=r u,\quad u_g=s u,\qquad
             d_e+r d_f+s d_g=B u.
$$
The multipliers $r,s$ are diagonal, $B$ symmetric. On the remaining direct part let $L=eG\oplus fD\oplus gD$, with $G$ a Lagrangian there. Thus $E=\{x:(x,0,0)\in L\}$ is zero on the active part and $G$ on the direct part.

Assume $R=\langle\tau,\alpha,\beta\rangle\subset D$ of dimension three, $\sigma=\tau+\rho$ on the middle, and
$$
 t_f=(-\alpha,\tau,0),\quad t_g=(0,0,\tau),\quad
 t_e=(\sigma,-\alpha,0),\qquad G_\alpha=(0,0,\alpha)
$$
in $L$. Assume also $\beta\in E^\perp$. The three characters $\alpha,\beta,\sigma$ have zero active $u$-coordinates. Require the five active $d$-rows
$$
             \alpha,\quad\beta,\quad\sigma,\quad r\beta,\quad s\beta
                                                               \tag{1}
$$
to be independent. Put $N$ equal to their common annihilator in the active $u$-space, and suppose $sN=0$ and $r|_N$ injective. One sufficient profile has two exceptional rank-one axes with $r,s$ nonzero there and opposite at the conjugate site, ordinary coupled axes $s=0,\ r=\pm1$ elsewhere, and $r\beta-\beta+c(\alpha-\sigma)$ supported only at the exceptional sites and independent there from $s\beta$. This last relation follows in the convention $r=\alpha/\tau$ at coupled sites with $\tau=\alpha$ unless $\beta=c\alpha$, up to the relevant sign of $c$. One must check (1) separately.

Assume $\tau,\alpha,\beta,\rho,b$ are globally isotropic fixed letters, with $\rho,b$ having independent projections into the direct part modulo $D$. We use the supplementary sites of C14/result.md §2. There $\alpha=\beta=0$, $\rho$ is nonzero unramified, $b_j=c_j\rho_j$, $\tau_j$ ramified and $G_j=\langle\tau_j+\rho_j\rangle$. Require arbitrarily many such sites of each of the two slopes $c_j=0,1$. In the dependent case $b\in\langle\rho\rangle$ omit that extra independent input. These are hypotheses on the initially chosen sites.

Then there is a Lagrangian $H$ containing the fixed letters such that
$$
 H\cap D=R,\qquad H\cap E=0,\qquad
               H^3\cap L=\langle t_e,t_f,t_g,G_\alpha\rangle.        \tag{2}
$$
The following proof also handles the symmetry of the prescribed graph.

Write $Y_0=\operatorname{ann}\langle\alpha,\beta,\sigma\rangle$ on the active $u$-space. For each basis vector $u$ take $\mu(u)$ with active coordinates $(0,u)$, and on the direct part use only the supplementary $G_j$-lines. Choose those entries to kill $\tau,b$ and give the different $\mu(u)$ independent direct projections modulo $D,\rho,b$. Indeed the two coefficient rows are, up to units at the sites, $1,c_j$. Fresh differences on identical pairs give independent directions and unused pairs of both slopes detect the old inputs. The $\mu(u)$ are mutually perpendicular, kill $\alpha,\beta,\sigma$, and therefore kill $\rho$ too. Extend $\mu$ linearly. Set
$$
 Y=\langle\alpha,\beta,\sigma\rangle+\mu(Y_0),\qquad
 K=Y+\langle\tau,b\rangle.
$$
We have $K\cap D=R$, $K\cap E=0$, using the private direct readings and then (1). In checking the latter, $K\cap E^\perp=Y$, since $\tau,b$ are independently detected on $G$ at the supplementary sites. On the direct part all $G$ entries of $\mu$ are allowed. On the active part $E=0$.

Choose $H\supset K$ with $H\cap D=R$. Such choices are symmetric graphs on the projection
$$
                   W_0=\operatorname{ann}(R)\subset U/D.
$$
The condition of containing $K$ prescribes the graph on $\bar K$, its projection modulo $D$. It is consistent by isotropy. All symmetric changes on $W_0/\bar K$ are available. We can require $H\cap E=0$ and then $H\cap E^\perp=Y$ by dimension. In fact the determinant for $H\cap E=0$ is not the zero polynomial on the symmetric changes. To see existence, reduce by $K$ to $K^\perp/K$. The image of $D\cap K^\perp$ is Lagrangian, and the image of $E\cap K^\perp$ is isotropic. Extend the latter to a Lagrangian and choose a common transverse Lagrangian by a symplectic basis for two Lagrangians. The disjointness $K\cap E=0$ then gives the assertion. The determinant can be taken on the images of $E\cap K^\perp$ and the candidate graph in the reduction, completing the former by this fixed Lagrangian. It is affine in the coefficient of each rank-one symmetric change, by the determinant lemma.

For a vector in $H^3\cap L$ its middle lies in $Y$. Its profile $u$ therefore belongs to $Y_0$. Pairing $f,g$ with $\beta$ gives $u\in N$. Thus $u_g=0$ and $u_f=r u$, with no direct projections modulo $D$. The latter pure active inputs lie in $W_0$ by the active torsion equations $r\tau=\alpha,\ r\alpha=\sigma$. They are independent modulo $\bar K$ by the private direct readings. On these inputs choose graph lifts $x_f(u)$ in $H$. All other $f$-lifts differ by $R$, all $g$-lifts are in $R$, and the allowed middle terms with fixed $u$ differ by $\langle\alpha,\beta,\sigma\rangle$. Testing the last active equation against $v\in N$ therefore requires
$$
                (r v)\cdot d(x_f(u))-v^tB u=0\qquad(v\in N).
$$
This is a symmetric form by isotropy. It can be changed by any symmetric form on $N$ by the independence modulo $\bar K$. Its determinant is another nonzero polynomial affine in each rank-one coefficient. A basis of the symmetric changes consists of rank-one forms by using squares of individual linear forms and sums of pairs. The product of the two determinants has degree at most two in each coefficient, so is nonzero at some $\mathbf F_3$ assignment. This proves both requirements simultaneously. Hence $u=0$. The remaining active equation on $B_0=\langle\alpha,\beta,\sigma\rangle$ in the middle and $R$ on both other axes has rank five by (1) and the torsion relations. Its four-dimensional kernel is exactly (2).

## 3. Local slope constraint and a finite obstruction

In this variant one would like $y=u\alpha+v\beta+w\tau$. At a coupled tame site of slope $r_0=\beta(I)/\alpha(I)$ C14/result.md (6) requires
$$
 u+v r_0+b(I)/\alpha(I)=(r_0-w)\tau(I)/\alpha(I).
$$
At the conjugate site the $b$-term changes sign. The two scalar signs may be chosen separately, as in C29/tame.md. Thus a necessary condition is $(u+v r_0)b(I)=0$. If $b(I)=0$ at every coupled site, $y=\beta+w(\tau-\alpha)$ works with $\tau=\alpha$ there, except that on slope $w$ either sign works. This is a local observation only.

Even with (2), and even after producing an actual point of first character $\alpha$ by an ordered norm plane, one cannot infer that $\beta$ is genuine from finiteness. In a single grade let the finite group be $\mathbf F_3^2$ with its determinant pairing divided by three, and let $\lambda$ be a single nilpotent Jordan block. Then $\lambda^\dagger=-\lambda$, $\lambda^2=-3$, and its kernel has dimension one. Thus this kernel can be accounted for by the remaining scalar first direction. The same issue affects a singleton threefold primary radical. Indeed even a length-three lift does not suffice. On $(\mathbf Z/9)^2$ use the determinant pairing divided by nine and $\lambda(x,y)=(-3y,x)$. This is skew adjoint and squares to $-3$. Its kernel has order three and lies in the image of $\lambda^2$. These are finite countermodels to the inference, not assertions about the actual arithmetic groups. The sign-trivial construction is consequently inadequate without new point or rank input.
