# C06 AO. The obstruction on the common sign space

Use the common sign schedule of [AN](power.md) and its hypotheses, with actual paired points given by the linear factors in [C27/power.md](../C27/power.md). We use the branch and axis directions of reversebridge:cochains and reversebridge:axiscochains, and the third branch displacement of [C08/spin.md](../C08/spin.md). All cochains in the calculations below are restricted to $K$, with the indicated scalar identification of coefficients. We write cup products as $\cup$ and pointwise products of one-cochains by juxtaposition. The factors $\pm1$ in the two separate pairing conventions can be absorbed by normalizing each pairing to the local scalar formula below, but the sign in the simultaneous change of lower lifts must be kept.

## 1. The exact linear condition

Assume the final groups (AN6), the branch calculation [Y](projection.md) and finiteness as there. Assume nondegenerate primary forms on the common $\Delta$ on both sign kernels, including that on the omitted curve. Assume the initial lower comparisons have been solved with global second Selmer lifts, and that $z=(-w,-\gamma)$ is Kummer on the branch. The omitted $\gamma$ is Kummer by AN. Keep the paired *actual* points and their two global second cocycles fixed, writing $b_\pm$ for the latter bottom entries. Put
$$
 k=b_++b_-,\qquad l=b_+-b_-,\qquad
 \beta_0=\gamma,\quad\beta_\pm=\gamma\pm c,\qquad
 m_0=M+U,\quad m_\pm=M\pm w .
$$
Use $p,q$ for the two branch bottom entries and $b_0$ for the omitted one. The equations are
$$
\begin{gathered}
 dp=c\cup w+U\cup\gamma,\quad dq=c\cup\gamma,\qquad
 db_i=-m_i\cup\beta_i,\quad b_0+k=-p-wc,\\
 dk=M\cup\gamma+w\cup c,\qquad dl=M\cup c+w\cup\gamma.       \tag{AO1}
\end{gathered}
$$

All changes of the two remaining global second lifts retaining (AO1) and the local Selmer conditions, up to bottom coboundaries, have the form
$$
                     (p,q;b_0)\longmapsto(p+a,q;b_0-a),
                    \qquad a\in\Delta .                       \tag{AO2}
$$
Here and below the statements about changes are for the two exact fixed top cocycles. Indeed the respective differences are in
$$
 X_B=(\Delta,0)+\langle(c,0),(U,c)\rangle,\qquad
 X_0=\Delta+\langle M_0\rangle .
$$
The coefficient of $M_0$ vanishes by inertia at the inert prime of $G_*$ and that of $c$ by inertia at $H_*$. The remaining $U$ is independent of $\Delta$ by the private supports. This proves necessity. Each actual change in (AO2) is possible by the local isogeny diagrams, since both sign classes belong to the opposite Selmer groups. Bottom cocycles can be compared over $K$ where the bottom actions are trivial, and the changes descend by the quadratic eigensigns.

For a fixed choice of simultaneous second lifts let $J_B,J_0\in\Delta^*$ be the third obstruction functionals, evaluated at $a'\in\Delta$ by summing
$$
                       \operatorname{inv}_v(a'\cup(B-B_v))
                         \quad(v\text{ of }K),                \tag{AO3}
$$
where $B$ is the bottom third cochain for the relevant coordinate and $B_v$ comes from an actual local lift. For the branch use the second bottom direction. For the omitted axis use its single bottom direction. These are the cochain Cassels–Tate comparisons of C08/spin §“The third coordinate”, with the ordinary/sign directions for the CM isogeny on the axis. Existence of $B$ follows from actual local lifts and the Brauer local-global injection. Summing over $K$ multiplies the normalized ground-field functionals by two. The pairings with arbitrary generators of $\Delta$ detect the entire image of each second lift in Sha because the respective first tops are Kummer and the opposite sign kernels are nondegenerate and represented by $\Delta$.

Define $C_B,C_0:\Delta\to\Delta^*$ by the changes of $J_B,J_0$ under *addition* of the relevant first sign classes on each side separately. They are the nondegenerate primary forms in the normalizations of (AO3). Thus the exact criterion for simultaneous **actual** lifts of these two entries is
$$
                    J_0+C_0 C_B^{-1}J_B=0 .                 \tag{AO4}
$$
Indeed the branch change must be $a=-C_B^{-1}J_B$, and the omitted change is its negative. In particular when the sign primary forms are prescribed so that $C_0=\varepsilon C_B$, $\varepsilon=\pm1$, it suffices to compute $J_0+\varepsilon J_B$. Nondegeneracy without a matching prescription does not give this last simplification.

## 2. Summing all three elliptic third lifts

Write $\kappa=\kappa_9$ for the cyclotomic character on $K$ modulo nine, in the convention $1+3\kappa$. For any character $a$ use integer representatives $\widehat a=0,1,-1$ and write $\operatorname{carry}(a)=d\widehat a/3$ modulo three. With $x=\lambda$ one has $x^2=-3$. The CM Tate module has rank one over $\mathbf Z_3[\zeta]$. This follows by torsion-freeness over this discrete valuation ring and the underlying rank two. On the untwisted model the action is trivial modulo $x^2$ over $K$ by reversebridge:model. Modulo $x^3$ it is $1+\kappa x^2$. Indeed the determinant is the cyclotomic character by the Weil pairing, and the norm of $1+\theta x^2$ is $1+3\theta$ modulo nine. Terms divisible by $x^3$ do not affect the norm modulo nine since their trace is divisible by nine. For the label $m$, the twist multiplies by
$$
                  \rho^{-m}=1+m x-m^2 x^2 \pmod{x^3},
$$
as follows from $\rho=(-1+x)/2$. Thus in successive basis vectors $V,xV,x^2V$ in the third division module, $3V=-x^2V$. Writing a lift as $\widehat\beta V+b xV+B x^2V$ gives
$$
              dB_i=\operatorname{carry}(\beta_i)
                    -\kappa\cup\beta_i+m_i^2\cup\beta_i
                    -m_i\cup b_i .                           \tag{AO5}
$$
In particular this uses the same linear term $db_i=-m_i\cup\beta_i$ as (AO1).

The paired points are actual, so choose actual global third lifts on those axes, also using them locally. Set
$$
            B_\Sigma=\sum_{i=0,+,-} B_i-
                 \frac{\widehat\beta_0+\widehat\beta_++\widehat\beta_-}{3}
                        \pmod3 .
$$
The subtracted cochain is defined since $\sum\beta_i=0$, and its differential is precisely the sum of the three carries. Its local versions are the same. The paired actual lifts therefore contribute nothing to (AO3), and $B_\Sigma$ computes $J_0$.

Substitution in (AO5) gives
$$
\begin{split}
 dB_\Sigma={}&(U^2-MU-w^2)\cup\gamma+Mw\cup c\\
              &+(M+U)\cup(p+wc)+U\cup k-w\cup l.               \tag{AO6}
\end{split}
$$
Indeed the sum of the three quadratic coefficient terms is $(U^2-MU-w^2)\cup\gamma+Mw\cup c$ and the last linear terms sum to $-M\cup(b_0+k)-U\cup b_0-w\cup l$. In particular the entire $M^2$ contribution disappears.

## 3. Combined third cochain

With the notation $\xi$ of C08/spin the branch formula there reads
$$
             dB_B=-\operatorname{carry}(\gamma)-\xi\cup\gamma
                              -c^2\cup\gamma-c\cup q .
$$
Choose a lift of $\gamma$ to a cocycle with values in $\mu_9$ over $K$. This exists by the surjection $K^\times/K^{\times9}\to K^\times/K^{\times3}$. Write it as $\widehat\gamma+3f$. Its differential gives $df=-\operatorname{carry}(\gamma)-\kappa\cup\gamma$. Subtract this same $f$ from the global and all local cochains. Thus when $C_0=\varepsilon C_B$, the single cochain
$$
                       \mathcal J=B_\Sigma+\varepsilon(B_B-f)
$$
computes precisely (AO4) by (AO3). Its differential is
$$
\begin{split}
 d\mathcal J={}& (U^2-MU-w^2)\cup\gamma+Mw\cup c
                  +(M+U)\cup(p+wc)+U\cup k-w\cup l\\
               &+\varepsilon\big((\kappa-\xi)\cup\gamma
                                      -c^2\cup\gamma-c\cup q\big).
                                                               \tag{AO7}
\end{split}
$$
The cochain formula clarifies where the higher comparison remains. For instance replacing $M$ by $M+m$ with $c,\gamma,p,q$ fixed gives
$$
 d(\delta\mathcal J)=-(mU)\cup\gamma+mw\cup c+
            m\cup(p+wc)+U\cup\delta k-w\cup\delta l,\qquad
 d(\delta k)=m\cup\gamma,\quad d(\delta l)=m\cup c.             \tag{AO8}
$$
No quadratic term in $m$ survives. When $c$ also varies, the last two terms of (AO7) in the branch parentheses are essential. Nothing here proves that a proposed array of prime values varies the actual functional freely. In particular (AO8) requires the same $p,q$ and actual paired lower entries, not merely the same local top classes.
