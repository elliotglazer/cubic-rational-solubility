# Integral Prym comparison and first Kummer coordinates from one line

This refines `paper/prymparity.tex`, Lemma `prymparity:prym`, and `notes/fano-prym-parity-extra.md` §1. The determinant description, genera, incidence relation and isomorphism at three are already there. The refinements here are the exact integral kernels, the formula for a moving line under the polarized adjoint, and the full residual Kummer matrix including the scalar direction. They apply for zero, one or two geometric Eckardt points on the chosen line. They explain the companion monodromy in [companion.md](companion.md) by ordinary curve geometry.

## 1. The curves and comparison maps

Fix a number field over which $L\subset X$ is a line, let $Y_t:F=t z^3$ and take $L$ as origin for its Fano Albanese $J=J_t$. Let $e$ be the number of geometric Eckardt points $P$ on $L$. The tangent-plane map $L\to B_0$ to the pencil of planes through $L$ is a degree-two cover. Denote its involution by $\iota$. In a pencil plane write $u=0$ for $L$ and $F=uQ$. Let $b,d$ be the determinants of the restriction $Q|_{u=0}$ and the whole ternary form $Q$ in compatible coordinates. They have degrees two and five in the pencil parameter. Completing the square on the binary block leaves $h=d/b$ as the coefficient of $u^2$ in $Q$. The graph plane $z=s u$ cuts the threefold in $L$ and a pair of lines precisely for $t s^3=h$ on this open chart. Their intersections with $L$ are the two roots of $Q|_{u=0}$, and they are exchanged by $\iota$ preserving $s$. The other direction at each intersection is thus exactly the companion of [companion.md](companion.md). Scaling $u$ only changes the scalar equation by a cube.

Let $B$ be the smooth completion of $t s^3=h$ over $B_0$ and $D$ the smooth completion of its pullback to $L$, with $\pi:D\to B$ of degree two. The simple roots of $b$ are the two branch parameters of $L\to B_0$. The simple roots of $d$ are the five tritangent planes through $L$. Indeed a singular residual conic is two distinct lines, as a double line would make the tangent-plane map on that line constant. Each pair of the ten other lines meeting $L$ supplies one such parameter. The common roots of $b,d$ are precisely the Eckardt planes at the $e$ points. Cancel those factors. The remaining cubic cover has $7-2e$ branch points on $B_0$, and its pullback to $L$ has $2(5-e)$ simple zeros and $2-e$ double poles up to cubes. Hence
$$
 g_B=5-2e,\qquad g_D=10-3e,\qquad
 \#\mathrm{Ram}(\pi)=2+2e,\qquad
 \dim P_0=5-e,\quad P_0=(1-\iota)\operatorname{Jac}D .
$$

At a common root complete the square in the rank-one binary form. The vertical residual conic becomes
$$
        a(x+c' u)^2+(c-t s^3)u^2=0,\qquad ac\ne0 .
$$
The mixed coefficient lies in the rank-one image by the determinant condition, and $c=0$ would give a double line on the surface. The components are parametrized by the elliptic curve
$$
             E_P:\ V^2=a(t s^3-c)
$$
with origin at infinity, corresponding to $L$. Its involution is $V\mapsto -V$. This is also the curve of lines through $P$ on the threefold. Indeed the tangent hyperplane section at $P$ is the cone over the smooth plane cubic of directions through $P$, by the Eckardt equation in [companion.md](companion.md), §2. Its three branch lines include $L$.

Put $E=\prod_{P}E_P$, with its natural permutation descent. Write
$$
 A_0=\operatorname{Jac}D\times E,\quad A=P_0\times E,\quad
 \Psi:A_0\longrightarrow J
$$
for the component-line homomorphism, with sign $a(\ell)-a(L)$. Give $A_0,J$ their principal polarizations. The component sum relation for the three lines of a plane section, compared with the section $3L$, shows that $\Psi$ kills $\pi^*\operatorname{Jac}B$.

Recall the incidence calculation. The reduced curve of lines meeting $L$ is covered birationally on its components by $D$ and the $E_P$. A line other than $L$ determines its plane with $L$. In the parameter plane of those planes, the determinant has the graph component and a simple vertical factor at each common root. The general rank-two conic has two distinct components, chosen étale locally by the two roots on a transverse line. The finite rank-one locus supplies no additional curve and the plane over $L$ cuts out $3L$. For the incidence class on the Fano surface use [Roulleau, Proposition 9](https://arxiv.org/pdf/0804.1861#page=4) and [Theorem 11(c)](https://arxiv.org/pdf/1001.4855#page=4), which use the closure of the lines distinct from $L$ meeting $L$. Its class is half the restriction of theta. The Fano class on $J$ is $\theta^3/3!$, as recalled in [Beauville, §3](https://arxiv.org/pdf/1304.5588#page=3). Thus the total curve class in $J$ is $2\theta^4/4!$. Integrating any pair of one-forms against this class gives twice the alternating form of the principal polarization. On the component Jacobians the same integral is the sum of the canonical alternating forms on the pullbacks of those one-forms. Equivalently
$$
                 \Psi\Psi^\dagger=2_J.
$$
All these correspondences are over the line field and deck-equivariant.

## 2. Exact kernels, including at two

The pullback $\pi^*\operatorname{Jac}B\to\operatorname{Jac}D$, writing $\pi^*$ also for the map from $\operatorname{Jac}B$, is injective. Indeed $\pi_*\mathcal O_D=\mathcal O_B\oplus N^{-1}$ with $\deg N=(2+2e)/2>0$, by the trace splitting and Euler characteristics. A nontrivial degree-zero bundle on $B$ therefore cannot acquire a section on $D$. The dual norm has connected kernel, equal to $P_0$ by dimensions. The orthogonal complement of $P_0$ is the pullback. Their intersection is exactly $\pi^*\operatorname{Jac}B[2]$, since norm after pullback is two. Thus the restricted polarization $\theta_A$ on $A$ has degree $2^{2g_B}$.

Let $u=\Psi|_A$ and let $v:J\to A$ be the factorization of $\Psi^\dagger$, which takes values in $A$ by orthogonality. Then $uv=2_J$. Since $A$ has dimension five, both are isogenies and $vu=2_A$. With $\lambda_\theta$ denoting the polarization attached to a divisor class $\theta$, adjunction gives
$$
 u^\vee\lambda_{\theta_J}=\lambda_{\theta_A}v,\qquad
 u^*\theta_J=2\theta_A,\qquad v^*\theta_A=2\theta_J .
$$
Taking degrees gives
$$
             \deg u=2^{5+g_B}=2^{10-2e},\qquad
             \deg v=2^{5-g_B}=2^{2e}.
$$

Each elliptic component maps injectively to $J$ by the Albanese embedding, with $L$ as origin. For $e=2$ the two embedded curves meet only at $L$, since no other line contains both points of $L$. In characteristic zero this says that $u|_E$ is an embedding. Identify $E$ with its image. The equality $vu=2_A$ now puts $E[2]$ in $\ker v$, and the degrees prove
$$
          \ker v=E[2],\qquad J/E[2]\simeq P_0\times E .
$$

Put $J^- = E^\perp$ for the connected polarized complement. This agrees with $J_L^-$ in [companion.md](companion.md), by the reflection eigenspaces there. In fact $u(P_0)$ is orthogonal to $E$ by the pullback polarization and has the required dimension. The moving-line argument in §3 of that note puts its differences in $J_L^-$, and the dimensions coincide. Since $E\hookrightarrow J$ is an embedding, its polarized dual has connected kernel $J^-$. The restriction $\theta_J|_E$ is twice the product principal polarization, so
$$
             J^-\cap E=E[2].
$$
In particular $v|_{J^-}:J^-\to P_0$ has kernel of order $2^{2e}$, where the target follows also from $vu=2_A$. It follows that $u|_{P_0}$ has degree $2^{2(5-e)-2e}=2^{2g_B}$. Its kernel already contains the pullback two-torsion. Therefore
$$
 \ker(u|_{P_0})=\pi^*\operatorname{Jac}B[2],\qquad
 \boxed{\quad
 0\longrightarrow\operatorname{Jac}B\xrightarrow{\pi^*}\operatorname{Jac}D
 \xrightarrow{\Psi_D}J^-\longrightarrow0,\qquad J^-\simeq P_0^\vee .
 \quad}
$$
Indeed $\operatorname{Jac}D$ is the sum of the invariant and negative subvarieties, and the latter kernel is contained in the former. The quotient by the invariant part identifies with the dual of $P_0$ by the principal polarization. These identities are integral. In the case $e=0$, $v$ is an isomorphism and the restricted polarization on the Prym is twice the transported principal polarization.

## 3. Individual line classes

Take a point $Z$ of one of the normalized components and write $\ell_Z$ for its line. Use $\iota$ also for the involution on a vertical elliptic component. Then
$$
  \boxed{\quad v(a(\ell_Z)-a(L))=[Z-\iota Z]\quad}
$$
in that component of $A$, with zero in the others. To see this, apply $u$ on the right. The plane-section relation gives $2(a(\ell_Z)-a(L))$. Thus the difference in the formula takes values in the finite kernel of $u$, killed by two, and is constant on each connected component. On every component there is a branch pair $Z_i,\iota Z_i$ corresponding to the two other branch lines $M_i,M_i'$ in a tritangent plane. Their line differences from $L$ are killed by three, and $[Z_i-\iota Z_i]$ is also killed by three because the fibres of the cyclic cubic map to the relevant projective line are $3Z_i,3\iota Z_i$. So the constant vanishes.

In particular, with $w_i=a(M_i)-a(L)$ one has exactly $v(w_i)=[Z_i-\iota Z_i]$. The five such $w_i$, one per pair, form a residual basis as shown in [companion.md](companion.md), §2. The sign in that note's moving section is the opposite one.

## 4. The full first Kummer matrix

Use a field splitting the lines and containing $\mu_3$. Let $\langle w,Q\rangle_3\in k^\times/k^{\times3}$ denote the three-Kummer pairing of $Q\in J(k)$ against $w\in J[3](k)$ via the principal polarization. Fix the convention on Jacobians which evaluates a function of divisor $3D$ on a degree-zero divisor representing the point when $w=[D]$. Reversing the Weil convention inverts every entry. This computes the first $\lambda$-digit against the residual basis up to the fixed sign convention, since $\lambda^2=-3$ and the annihilator of $J[\lambda]$ on $J[3]$ is $J[\lambda]$. The pairing convention fixes the scalar in what follows.

On a component use coordinate $x$ on its cubic-cover base ($x=V$ in the vertical case) and $\iota$ for the induced involution. For a branch pair choose a function $R_i$ of divisor $[x_i]-[\iota x_i]$ on that projective line. Then $C_i=R_i(x)R_i(\iota x)$ is constant. For a moving line $\ell_Z$ on the same component with coordinate $x$ away from that pair,
$$
 \langle w_i,a(\ell_Z)-a(L)\rangle_3
                   = C_i R_i(x)\pmod{k^{\times3}} .
$$
On any other component the answer is one. Indeed $v^*\theta_A=2\theta_J$, so computing in $A_0$ on $v(w_i),v(a(\ell_Z)-a(L))$ squares the desired value. The function $R_i$ on the component has divisor $3(Z_i-\iota Z_i)$ and its evaluation gives
$$
          R_i(x)/R_i(\iota x)=R_i(x)^2/C_i .
$$
This is the square of $C_iR_i(x)$ modulo cubes. Scaling $R_i$ does not affect the result. At $x=x_i$ use the leading coefficient of $R_i$ in a uniformizer at $Z_i$, with the transported uniformizer at $\iota Z_i$. This gives the same rule by the local leading-term version of function evaluation. One can deduce that version directly by moving the divisor off the branch pair using a rational function and applying Weil reciprocity with tame symbols. The local factors contributed by the moving function occur to powers divisible by three, and the signs are cubes.

For explicit coordinates over an extension of degree at most two arrange $\iota x=-x$ on $L$ with its fixed points at $0,\infty$. The extension does not lose cube information by restriction-corestriction. Orient the $5-e$ pairs as $a_i,-a_i$. In an invariant scalar frame on the pencil one may write
$$
   t s^3=h(x)=C x^{-2b_0}\prod_{i=1}^{5-e}(x^2-a_i^2),
$$
where $b_0=1$ if the fixed point at zero gives an uncancelled pole and zero otherwise. Take $R_i(x)=(x-a_i)/(x+a_i)$, so $C_i=1$. For a companion point at $x$ the reading is just $R_i(x)$. In particular the first-digit matrix of the five residual points, with entries $\langle w_i,w_j\rangle_3$, has main block
$$
 \boxed{\qquad
    i\ne j:\ \frac{a_j-a_i}{a_j+a_i},\qquad
    i=j:\ \frac{t}{2a_i h'(a_i)}
       =\frac{t}{4C a_i^{2-2b_0}\prod_{j\ne i}(a_i^2-a_j^2)} .
       \qquad}
$$
The diagonal follows by taking $s$ as uniformizer, since $x-a_i$ starts with $t s^3/h'(a_i)$. On a vertical component $V_i^2=-ac$, giving $R_i=(V-V_i)/(V+V_i)$, same constant one, and diagonal
$$
                 \frac{at}{4V_i^2}=-\frac{t}{4c}.
$$
Every mixed entry between different components is one. Thus the matrix is symmetric in cube classes and changing $t$ multiplies every diagonal entry by the same scalar ratio, as required. The test from `notes/fano-plucker.md` computed the trace-free digit by bracket ratios. The present formula gives the scalar part as well, and uses just the pencil through one line. For any vectors $z=\sum n_iw_i,\ z'=\sum m_iw_i$ the corresponding test is the product of the entries raised to $n_im_j$, so in particular this applies to the distinguished bottom vector in that note.

The formulas are independent of Tate–Shafarevich finiteness. Their field of construction is important. A line chosen only after a degree divisible by three does not give a rational origin downstairs, and a split-data computation of Kummer characters does not decide whether the original Albanese torsor has a point.
