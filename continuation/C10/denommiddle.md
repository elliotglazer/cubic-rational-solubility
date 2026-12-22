# C10. The middle first condition in the denominator case

Use the geometric identifications and signed conventions of C10/wild.md and C10/denomstop.md. In particular $M_J=J[\lambda]$ denotes the original marked module with flag $U\subset V=U^\perp$, and $\chi,\sigma$ are independent globally. The middle condition $L^M$ means the image in $H^1(V/U)$ of the inverse first Kummer condition on $V$. Work in the residual denominator branch $n=-v_3(u)\ge2$ with the local square condition at three.

Take $K=\mathbf Q_3(\pi,r)$ of absolute degree nine, $K'$ its unramified quadratic, and $M=K'(\zeta)$, where
$$
      \pi^3=3/2,\quad a=-1/(2(1-\pi)^3),\qquad
      r^3+3(r-1)=a .
$$
Then $M$ has absolute ramification index eighteen and residue degree two. Use the two scalar classes $T=1,q$. Write $H=M^\times/M^{\times3}$ and $L_c$ for the ordinary first local Kummer space of the short curve $y^2=x^3+c^2$ as in paper/mixedpairthree.tex. Use the indicated signs on descending to $K'$.

**Claim.** In both cases the middle local condition over $M$ is
$$
                           L^M=L_{qT/2}.                         \tag{1}
$$
This is the common first plane of the two exchanged axes. In particular it need not be the distinguished plane $L_{T/(2q)}$. The assertion on either sign over $K'$ follows by restriction, taking the appropriate eigenspace, and dividing corestriction by two.

## 1. Reduction through the first principal neighbor

The mixed-terminal lattice and coordinates in notes/h3-branch-neighbor.md give the first principal neighbor $T'$ with reduction $N$ in the basis
$$
  x_2=w_2/\lambda,\quad x_3=w_3/\lambda,\quad
  Z=w_1/\lambda,\quad E=e_1/\lambda,\quad Y=(Z+e_2)/3 .
$$
One has $\lambda T'\subset T_{\rm orig}$, and $\lambda T_{\rm orig}\subset T'$ with image modulo $\lambda T'$ the plane
$$
                    Q(b,c)=(b+c,b-c,0,-c,b).
$$
The two unit axes split off and the last three coordinates are denoted by $C'$. Over $M$ the first module $N$ has trivial action. In $M_J$ the element $q_C=(w_1+w_2+w_3)/\lambda$ projects to a generator of the middle. Thus a Kummer on $T'$ with first cocycle $l q_C$ gives $l\in L^M$. Indeed a full Kummer lift then takes values in $T_{\rm orig}$ because $\lambda T'\subset T_{\rm orig}$. This lift is Kummer on the latter lattice by saturation: after multiplication by three it is so by functoriality, and the Tate-module quotient by completed points injects into the torsion-free Tate module of the local Weil–Châtelet group. The same reasoning applies to a full Kummer lift on any of the neighboring lattices below taking values in the desired lattice.

In the displayed coordinates $q_C=x_2+x_3+Z$. The pair first planes both equal $B=L_{qT/2}$ since $\psi=0$ here. It suffices to show
$$
                  ZB\subset L_{C'}.                             \tag{2}
$$
Indeed then the product gives the Kummer with the required first cocycle for each $l\in B$. Both $L^M$ and $B$ are self-annihilating planes by the local duality argument of C10/stopping.md, so the inclusion proves equality. One can choose literal cocycles because $N$ is trivial over $M$.

To prove (2), compare the lattices
$$
 D_0=\langle w_1/\lambda,e_1,e_2\rangle,\qquad
 D'=\lambda C'=\langle w_1,e_1,(w_1+\lambda e_2)/3\rangle .
$$
Here multiplying $C'$ by $\lambda$ includes the corresponding sign change. The first lattice is the product of the distinguished elliptic and the normalized mixed surface. The map $\lambda:D_0\to D'$ on reductions maps the first coordinate to the $Z$ direction in $D'$, the third to its negative, and the second to zero. Thus $Z A$ lies in $L_{C'}$ for $A=L_{T/(2q)}$, by functoriality. The same holds with $A$ replaced by the projection of the first mixed Kummer onto $e_2$. In the central comparison this latter space is $L_{q/(2T)}$. This proves (2) immediately when $T=1$.

## 2. The comparison through two layers

At $T=q$, the two central parameters on the normalized mixed surface are $q^2/2$ and $1/2$. The first is a cube in $K$, and the second is also the distinguished parameter. The second mixed component is the **opposite deck orientation** of the same elliptic curve as the distinguished component. This follows from the diagonal and antidiagonal of the common central operator in C26/tworanks.md. Equivalently its majority coefficient is $q/T$ while the first mixed coefficient is $qT$. The opposite deck orientation will matter for the second digit.

Here are details on precision. The comparison of C10/denomstop.md §2 applies through $\lambda^2$, not merely through $\lambda$, at these degree-nine fields. The translated good-coordinate models of C26/degrees.md agree with descent and operators modulo depth $b=4/3$ for $v(3)=1$. The trace-one loss is $\epsilon=1/27$ as in C26/tworanks.md. For a torsion point killed by $\lambda^2$, lift its reduction to the other model at depth $b$, then correct its image by two successive formal inversions of $\lambda$, at depths $b-1/2,b-1$. The last is greater than $1/4$. No nonzero $\lambda^2$-torsion has depth greater than $1/4$, by applying the corresponding first-kernel assertion twice. The lift is unique to this accuracy, equivariant for Galois and compatible with $\lambda$. For a point over $M$, first match points by the same averaging argument as in denomstop.md, with depth $b-\epsilon$. Division twice then gives accuracy $b-\epsilon-1=8/27>1/4$. The division points can be taken over any needed finite field. Their Galois differences agree with the canonical torsion match by uniqueness. Reversing the comparison proves equality of the length-two Kummer images. The kernel comparison commutes also with the involution over $K'$, since the integral descent comparisons do.

The comparison carries the second central axis into $e_2$ through both digits, up to a unit. For the first digit this follows from the distinct operators on the two lines: their first nontrivial coefficients are $2\alpha,0$ respectively, with $\alpha\ne0$ on the local group over $M$. To see that a possible additional $\lambda e_1$ term is zero, use the simultaneous negative involution over $K'$. On the first two mixed coordinates it acts by the same sign modulo $\lambda$ as in denomstop.md. In the local choice of the global gluing basis, the $e_1$ coefficient of its action on $e_2$ is divisible by $\lambda^2$. Indeed $Y=(Z+e_2)/3$ has no displacement toward $E$ modulo $\lambda C'$. To check this directly, the image of $\lambda T_{\rm orig}$ is $Q$, and the projection of $Q$ onto the two unit axes is an isomorphism. The involution acts by signed interchange on those axes, so the equal-coordinate vector $Q(1,0)$ remains on its line. The axis $Z$ is individually stable. Thus a coefficient of order one in $\lambda$ from $e_2$ to $e_1$ would give a nonzero coefficient from $Y$ to $E$, impossible. The involution negates $\lambda$, so equivariance of the comparison kills the additional $\lambda e_1$ term. The same argument applies to the inverse identification. Only the transfer from the second central axis to $e_2$ is needed below.

## 3. The second digit of the equianharmonic reference

Write $A=L_{1/2}$, $B=L_1$ now. Use the equation $E_*: y(y+1)=x^3$ for the distinguished curve. Over $M$ its three-torsion is rational, with independent points $P=(0,0), R=(-1,\zeta)$. For its length-two Kummer write $x_0+\lambda x_1$ in any compatible Tate generator. The linear relation
$$
                  D:A\longrightarrow H/A,\qquad
                  x_0\longmapsto x_1\bmod A
$$
is well defined by bottom exactness. Changes of generator give a common scale and a multiple of the first coefficient on the second, which are irrelevant. The second coefficient can be read up to a nonzero scale and addition of a multiple of the first coefficient by the function
$$
                      f_R=y-\zeta+\lambda(x+1),
$$
the tangent at $R$. Indeed its divisor is $3R-3O$, and the analogous tangent at $P$ is $y$. The two functions give the two independent first-three-division readings by the Weil pairing and their leading coefficients at infinity are cubes. In these coordinates
$$
                  \ker D\ \subset\ A\cap B.                    \tag{3}
$$

Here is the calculation. Use integral valuation on $M$ with $v_M(3)=18$. We have $[1/2]=[a/r^3]$, with $a/r^3-1$ of depth 26. By the elementary unit calculation of paper/mixedpairthree.tex, the subspace $B$ is all classes of depth at least 14, whereas $A$ has the one-dimensional exceptional grade 13, a one-dimensional grade 14, and agrees at every higher grade. If the first reading is outside $A\cap B$, then at a representing affine point $v_M(2y+1)=13$. Indeed the proof of that lemma, after scaling the short parameter by the cubing factor, gives depth at least 14 when $v_M(2y+1)<13$, and equality to 13 in valuation when it is at least 13. Scaling uses a unit and does not change that valuation. The excluded flexes have first readings in $B$.

Now $v_M(x+1)\ge6$, since
$$
                 x^3+1=((2y+1)^2+3)/4
$$
has valuation eighteen and a smaller value of $v_M(x+1)$ would give the strictly smaller cube valuation. Therefore
$$
      f_R=(-\lambda/2)\bigl(1-2(x+1)-(2y+1)/\lambda\bigr)
$$
has cube-class depth four. The parenthesis has that exact depth because $v_M(\lambda)=9$, and the constant has class in $\langle[2]\rangle$ by $\pi^3=3/2,\ \lambda^2=-3$, hence depth at least 26. Depth four is prime to three and below the critical depth. This class lies outside $A$, proving (3).

The image of $D$ in $H/A$ annihilates $\ker D$ under the Hilbert pairing. This follows by pairing the two length-two Kummers of the curve, whose first and second coordinates pair crosswise under the Weil pairing. By dimension it is the full annihilator. Since $B$ is isotropic and contains $\ker D$ by (3), we obtain
$$
                         B\subset A+\operatorname{im}D          \tag{4}
$$
where the right side denotes the preimage in $H$.

## 4. Passing through the ternary lattice

Take any $x_0\in A$ and a Kummer lift $x_0+\lambda x_1$ on the distinguished axis in $D_0$. On the normalized mixed surface take the class from the same point of the second central axis through the comparison of §2, identifying the two central curves. The reversal of the deck changes the sign of the second coefficient relative to the first. Independent unit changes alter it only by a multiple of $x_0$, so after matching the first coefficients the mixed $e_2$ coordinate has form $x_0+\lambda(-x_1+c x_0)$, and the $e_1$ coordinate is zero through both digits. The identification of the two curves can be made over $M$, where the supplementary sign is trivial. Any choice differing by a fixed automorphism has the same effect up to the harmless scaling just described.

Take arbitrary compatible full local Kummer lifts on $D_0$. The first and third coordinate cochains can be made literally equal modulo $\lambda$, since their residual actions are trivial. The specified two digits on those two axes are also unambiguous over $M$: their common first nontrivial character is zero at $T=q$, and the off-diagonal action has order at least two. A change by a coboundary on the $e_1$ component can be undone by lifting its primitive. Write the coefficients of the resulting cochain as $X_p,X_e,X_w$ in the basis $w_1/\lambda,e_1,e_2$. It takes values in $D'$, since
$$
        X_p w_1/\lambda+X_e e_1+X_w e_2
              =\frac{X_p-X_w}{\lambda}w_1+
                    X_e e_1-\lambda X_w\frac{w_1+\lambda e_2}{3}.
$$
Its first class there is $Z(2x_1-c x_0)$. It is locally Kummer by saturation as in §1. Since $ZA$ is already available, (4) proves (2). This finishes the proof of (1).

Only first conditions were computed. The middle equality at the ordinary completion $\mathbf Q_3(\zeta)$ is not claimed by the degree-nine comparison.

## 5. Two smaller completions

These use a simpler argument independent of §§2–4. In the same denominator case take $T=q$. At every ordered cyclotomic completion the middle contains $A\cap B$, where $A=L_{1/2}$ and $B=L_{q^2/2}$. Indeed take the same first scalar Kummer on all three pure axes, lift compatibly, sum, and divide by $\lambda$. The common term is $q_C$ times the shared first reading and all further corrections are lower. Saturation gives the assertion. Also the middle contains $\alpha=[q]$ by taking the coboundary of an upper vector whose evaluation on $u$ is one. Its middle displacement is $\alpha$ since $\psi=0$. This is a valid lift to $V$ of a local first Kummer class, namely zero.

* At $F=\mathbf Q_3(\zeta)$, $A=\langle[\zeta],u_0\rangle$ by C10/wild.md, the full negative eigenspace on cube classes. The class $\alpha=[9]$ has nonzero valuation modulo three. The plane $B$ contains $\alpha$ by its first torsion. The other occupied grade of $B$ is one by paper/mixedpairthree.tex, since $q^2/2$ has valuation $1\bmod3$ in rational normalization, thus $2\bmod3$ in $F$. More precisely the internal grade in **integral valuation on $F$** is two. The corresponding digit is positive, not negative. Therefore the two-plane argument using a negative grade at this ordinary completion would be invalid. The bounds from the preceding paragraph alone still follow. The centered scalar Euler contribution here is zero by self-duality, independently of which plane occurs.
* For $K_0=\mathbf Q_3(\pi)$ of degree three, $K''=K_0(\sqrt3)$ and $M_0=K''(\zeta)$, the two short parameters have classes $[1/2]$, zero. By C10/euler.md §2 the former has exceptional internal grades four and five of dimension one and higher full grades seven and eight, while the latter has full grades five, seven and eight. Both have the top grade. Since the cube plane is the whole unit space of depth at least five, their intersection has codimension one in each. In the ordinary cube-class involution of $M_0/K''$, the cube plane has four negative dimensions by the same grade count, hence the intersection has at least three. The centered value on the scalar sign $s=\chi\sigma$ is the negative dimension minus $1+3$ by euler.md (4). In particular the middle value on this sign is **at least $-1$**, as needed in the proposed rank comparison.

These bounds neither require nor assert the length-two Kummer comparison of §2 at the smaller fields.
