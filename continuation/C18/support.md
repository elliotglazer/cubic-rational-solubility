# How a fixed lower mark changes the answer

C18 continuation, 22 December 2026. Use the notation of [classification.md](classification.md) and [universal.md](universal.md). The following gives a sharp limitation on extending the affine-centre theorem to restricted groups. The example is in the order-nine line action of `aone:action`.

## A restriction on arbitrary subgroups

Let $\mathscr H\subset\mathscr P$ be a closed subgroup surjecting onto $G$ and suppose its frames over $1\in G$ still project onto the scalar group. Let $N$ be its group of pure translations, contained in $\lambda T$. It is stable under $\sigma$ and $R_g$ by conjugation, hence a closed $\mathbf Z_3[\sigma]$-submodule. Choose a scalar generator with translation $(1-\sigma)v$ for $v\in T$, possible since $1-\sigma$ generates the ideal $(\lambda)$. Centre all coordinates at $v$, replacing the translation of a triple by
$$
                      Z=W-(1-\sigma^i R_g)v.
$$
The chosen scalar now has zero translation. Conjugation by any triple above $g$ sends this generator to the scalar $\sigma^{\chi_g}$ with translation $(1-\sigma^{\chi_g})Z$. Comparison with the chosen scalar power shows this translation belongs to $N$. Hence
$$
              Z\in T'=\lambda^{-1}N\subset T,\qquad
              \eta_g+(\rho_g-1)\bar v\in S=\operatorname{im}(T'\to M).
$$
There is in fact a cocycle $\eta':G\to T'/\lambda T'$ obtained by reducing $Z$. Independently of the choice of lift above $g$, a change by a frame amounts to a scalar action and a translation in $N=\lambda T'$. The scalar action is trivial on this quotient. Thus, after centring, $\mathscr H$ is exactly the full triple group for $(T',\eta')$. For each $g$ all scalar choices and all translations differing by $N$ occur.

Two consequences follow.

* If $N\subset\lambda^2 T$ then $S=0$ and the affine cocycle is a coboundary. By [result.md](result.md) this already gives a surface point.
* If no cohomologous representative of $\eta$ takes values in a proper submodule of $M$, then $S=M$. Nakayama gives $T'=T$ and $\mathscr H=\mathscr P$.

These conclusions concern groups with a free scalar frame. A group already restricted to a fixed scalar twist has no such frame.

## The smallest supports for the order-nine group

Write $(x,d,m,p,q)=(d_f,d_g,m,p_f,p_g)$ in the coordinates of `paper/aone.tex:22–42`. Write $(a,b)=(\alpha,\beta)$ for the two additive line characters. The affine action with an extra homogeneous coordinate $s$ is
$$
(x,d,m,p,q)\longmapsto
(x+a m+a^2p-bq+sab,\ d+bp+sa,\ m-ap+sb,\ p,\ q-sa).
$$
Define the linear functional
$$
             L_u=d-u m+(1+u^2)q,\qquad u\in\mathbf F_3.
$$
Its increment is $(b+ua)(p-us)$. At a centre with $p=u$, the span of all affine increments is precisely
$$
                          S_u=\{p=0,\ L_u=0\}.
$$
Indeed the $ab$ term supplies the first axis by taking a mixed difference. Modulo that axis the coefficients of $a,b$ are independent, since their $(m,q)$ coordinates are $(-u,-1),(1,0)$. They are killed by $L_u$. Thus $\dim S_u=3$, and each such support is attained. The scalar is compatible with fixing up to two independent linear conditions at the first affine stage.

For the geometric labels in this marking, the three representatives $\ell_{12}(0,0),\ell_{23}(0,0),\ell_{31}(0,0)$ relative to the first have coordinates $(-u,0,0,u,0)$ for $u=0,-1,1$, respectively, by `definitepair:labels`. Indeed the last two differences are $-h-z$ and $h+z$ in the notation there, with top axis $h-z$. The formula for the first mark agrees with the stated $ab$ term since $-(a-b)^2+(-a-b)^2=ab$ modulo three. For each $u$ the nine lines of its orbit are precisely
$$
         p=u,\qquad L_u=0,\qquad
         Q_u=x+u+qm+u q^2=0.
$$
To see this, apply the affine action to the representative and solve $a=-q$, $b=m-uq$. The two equations give the resulting $d,x$. In particular the lines in a fixed $p$ slice span only one affine hyperplane of that slice. In the full five-dimensional translation space the three orbits together have the interpolation property of [residues.md](residues.md).

## An additional test after fixing one odd character

Assume the absolute first equation has been solved over $k$ and write $U$ for its universal difference cochain. Choose $u\in\mathbf F_3$ and put
$$
        D_u=\{(s,w)\in D:p(w)=us\}, \qquad
        \mathscr H_u=\{z\in\mathscr P:U(z)\in D_u\}.
$$
This is a subgroup because $D_u$ is stable. It surjects onto $G$ by the freedom in the first affine frame, and retains scalar frames. It fixes one odd character, the value of $p(U)-u s(U)$, relative to the reference solution. With the sign twist of $D$ restored, $L_u$ defines a $G$-map $D_u\to\mu_3$ by the increment formula. Consequently
$$
        L_u(U)\cup\kappa\ \in\ H^2(\mathscr H_u,\mathcal M)
$$
for every additive cubic character $\kappa$ of $G$.

On any allowed scalar section the scalar coefficient has $p=u$. Its residue is $\kappa$ multiplied by $L_u$ of the centre. This follows by restriction to the scalar subgroup and the cup formula, irrespective of the value of $U$ on the horizontal base. Thus it vanishes on **every geometric line section available to the subgroup**. On the common splitting kernel of the lines, sign, first action digits and $B_0$ all the centres with $p=u$ are available, and some have $L_u\ne0$. These are skew-pair labels. Taking an independent $\kappa$ detects them even at a good unramified prime by Chebotarev.

### A choice with no extension to the full group

For clarity take $k=\mathbf Q$ and the order-nine image independent of the sign, as in the intended example. Choose a good prime $p_0\ne3$, split for the sign and unramified for the finite cochain data including $B_0$, at which $b+ua$ on Frobenius is nonzero. This is possible by Chebotarev. Take $\kappa$ from the cubic subfield of $\mathbf Q(\zeta_{p_0})$. It is ramified at $p_0$. Let $h$ be an inertia element with $\kappa(h)\ne0$, and let $F$ lift Frobenius there. By good reduction inertia acts trivially on $T$, and the scalar coefficient action on $\mathcal M$ is unramified at $p_0$.

If this test extended to a class on $\mathscr P$, even modulo inflation, write $q_h(w)$ for its scalar residue on inertia. This is **affine linear on the entire space $M$**. Indeed use the proof in [universal.md](universal.md) over the positive line stabilizer. The quadratic part contains $d\mathbb B_h$, which is zero since $h$ acts trivially on both $T$ and the coefficients. Alternatively the restriction to the product of inertia with the whole frame group reads a character of the abelianized frame on each inertial element. On the slice $p(w)=u$ the residue is prescribed because $B_0$ and the first digits vanish on inertia. Thus
$$
                    q_h(w)=\kappa(h)L_u(w)+c(p(w)-u)
$$
for some constant $c$.

This contradicts conjugation by $F$. Indeed conjugating the section at $w$ by a lift of $F$ in the triples sends it to the section at $F*w=\eta_F+\rho_Fw$, up to a change of centre lift. The scalar and $\mu_3$ signs of $F$ are trivial. For any centre the residue on inertia is an ordinary character of exponent three, so it kills wild inertia. On tame inertia Frobenius conjugation raises to $p_0\equiv1\bmod3$. It follows that $q_h(F*w)=q_h(w)$ for every $w$. But the right hand side in the displayed formula for $q_h$ changes by
$$
               \kappa(h)(b(F)+u a(F))(p(w)-u),
$$
nonzero off the prescribed slice. This proves nonextendability. The example has a direct consequence for the application in [c14.md](c14.md). Once one odd row has been fixed in advance, unrestricted replacement of available line sections by arbitrary allowed affine sections can violate a genuine new test. Any such replacement must account for its value, or take place before the mark is frozen.

## Checks and scope

The script `python3 -B check_support.py` verifies all 243 centres and nine elements, including the homogeneous increment formula, the ranks of the three supports, all three line orbits and the absence of fixed centres for nonidentity elements. The subgroup theorem applies to closed subgroups of the full profinite triple group and hence to inverse images of finite-precision subgroups. The example gives one missing test, without claiming that it exhausts the tests on a restricted subgroup.
