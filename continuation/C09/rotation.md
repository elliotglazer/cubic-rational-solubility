# Two rotated tangent curves over the sign field

This uses the positive-group lattice of V2 and the generic comparison in [the tangent note](tangent.md). It produces additional sufficient tests for the same original line mark. Their arithmetic success is a separate issue.

## The identities

Write $K=\mathbf Q(\zeta)$ with $\zeta=(-1+\ell)/2$, $\ell^2=-3$. Work first over $K(a)$ with $a$ indeterminate, so that identities obtained on the rational generic pencil may be pulled back by any invertible change of its parameter over $K$. For $i=0,1,-1$ set
$$
 \omega=\frac{3-a}{3+a},\qquad \omega_i=\zeta^i\omega,\qquad
 a_i=3\frac{1-\omega_i}{1+\omega_i},\qquad
 \alpha_i=\frac{1+\omega}{1+\omega_i}.
$$
Use the subscript $i$ for the corresponding formulas of the tangent note, including the formal expressions with $\ell$ and $-\ell$ while keeping $a_i$ fixed. In particular $\overline\Lambda_i$ below means this formal expression, irrespective of any actual arithmetic involution.

The following formulas are immediate:
$$
 \begin{gathered}
  3+a_i=\alpha_i(3+a),\quad a_i-3=\alpha_i\zeta^i(a-3),
       \quad D_i=\alpha_i^3D,\quad (r_j)_i=\alpha_i^3 r_j,\\
       p_i=p,\qquad q_i=q,\qquad (v_i,M_i,A_i)
          =(\alpha_i v,\alpha_i^3 M,\alpha_i^4 A),\\
       (L_i,N_i)=(\zeta^i\alpha_i^4L,\alpha_i^4N),\qquad
       S_i=\alpha_i^{12} S,\qquad T_i=\alpha_i^{15}T .
 \end{gathered}
$$
Here $L,N$ denote the two tangent linear terms, $S=L^3+N^3$, $T=DS$, and $r_1,r_2$ are the branch constants on the genus-two curve. It follows that the two elliptics of parameters $T_i,S_i$ and the surface factor of parameter $T_i$ are identified with the original ones over $K(a,v)$. On the curve of the surface the coordinate change is $(z,X)\mapsto (\alpha_i^3 z,\alpha_i^{-4}X)$ towards the rotated curve. It preserves the two raw readings exactly modulo cubes.

Using cube classes in brackets, we have
$$
      [\Theta_i]=[\Theta]+i[D],\qquad
      [(h_0)_i]=[h_0]+i[\Theta]-i^2[D].
$$
Indeed
$$
      \Theta=\zeta\frac{1-\zeta^2\omega}{1-\zeta\omega},\qquad
      h_0=-\frac{\omega}{1+\omega+\omega^2},\qquad
      D\sim1-\omega^3.
$$
Likewise, if $\chi_0=\overline\Lambda/\Lambda$ and $\phi=\chi_0/\Theta$, then
$$
   [(\chi_0)_i]=[\chi_0]+i[S],\qquad
                 [\phi_i]=[\phi]+i[TD].
$$
For example when $i=1$ the three linear factors $(L+N,\Lambda,\overline\Lambda)$ are cyclically permuted, each multiplied by $\alpha_1^4\zeta^2$. The formula for $i=-1$ follows by inversion of the permutation. The rotated covers thus prescribe $\phi(TD)^i$ to be a cube. Over the rational $v$-line they are distinct degree-three covers since the omitted member of the three cubic branch factors is different.

## The isogeny on the original lattices

Use common conventions over the generic pencil with
$d=\epsilon\kappa(D)$, $\theta=\nu\kappa(\Theta)$,
$\tau=\epsilon\kappa(T)$ and $\lambda=\sigma-\sigma^2$.
Put $c=i\nu/\epsilon$ in $\mathbf F_3$. The new letters are $d,\tau,\theta+cd$. We identify the repeated elliptic units, the second elliptic unit and the surface by the isomorphisms above. We may align the first digits of bases by common signs. The fixed raw readings and the common ratio of their two marked orientations give the same reduction on $t,e$ for the surface identification. In more detail, the first digits of the surface action are $\tau,\tau+d$ on $t,e$, so any compatible first identification is diagonal. The off-diagonal second digit on both ordered pairs is $-\theta$. The $e,t$ digit is given in V2. To see the $t,e$ digit, translate $e$ in the basis $(B,b^*,e)$ and use that the translate stays perpendicular to $B$ and that its $B$ coefficient starts at $-\lambda\theta$. The $b^*$ coefficient is minus three times the $B$ coefficient, so in the $(t,e)$ basis the $t$ coefficient starts at $-\lambda^2\theta$. Comparing the $\theta$ part in the rotated model forces the same two diagonal signs since $\theta,d$ are independent. A common sign on the surface may be removed by its negation.

Write $(t',e')$ for the rotated units expressed in the unrotated basis. With the common sign so chosen,
$$
    t'=t+\lambda(u t-c e)+O(\lambda^2),\qquad
    e'=e+\lambda(c t+v_0e)+O(\lambda^2).
$$
Indeed conjugating the first diagonal digit by $1+\lambda M$ adds $d M_{et}$ to the second $e,t$ entry and $-d M_{te}$ to the $t,e$ entry. Their new common value is $-\theta-cd$. This also explains why it suffices to know the surface identification through its effect on the first two digits.

On the repeated elliptics choose the following integral map, with integer lifts of all coefficients:
$$
         e_1'\longmapsto e_1-\lambda c\beta_1,\qquad
         \beta_1'\longmapsto \beta_1+\lambda(-c e_1+u\beta_1).
$$
On the remaining elliptic use $e_2'\mapsto(1-\lambda v_0)e_2$. These expressions are interpreted after alignment of the Tate generators through $\lambda^2$. Such alignment on each elliptic is achieved by a deck unit and a sign as in V2. The map $P$ so defined on the product neighbor $Y'\to Y$ has determinant a unit at three. Only the congruences through $\lambda^2$ enter the following calculation.

The original lattices are generated by
$$
     h=(e_1+e_2+e)/\lambda,\quad b^*=(t-\beta_1)/\lambda,
     \quad y=e-e_2,\quad z=\lambda e_1,\quad b=\lambda\beta_1
$$
and their primed analogues. They contain $\lambda\Lambda_Y$ and $\lambda\Lambda_{Y'}$, respectively. In the rational common space
$$
\begin{split}
    Ph'&=h+c(t-\beta_1)+v_0(e-e_2)+O(\lambda\Lambda_Y),\\
    P(b^*)'&=b^*+c(e_1-e)+u(t-\beta_1)+O(\lambda\Lambda_Y).
\end{split}
$$
Both are integral, since $e_1-e=\lambda h-3e+e-e_2$ and $t-\beta_1=\lambda b^*$. The other generators are manifestly integral. Consequently $P$ induces a true map $\widetilde P:J'\to J$. Indeed $gPf'$ maps the full three-adic Tate lattice into $\lambda^2\Lambda_J$, so it kills $J'[3]$. It factors through multiplication by $-3=\lambda^2$, as asserted. Here $J'$ means the rotated original fivefold, rather than the intermediate neighbor also denoted by a prime in V. Reduction of $\widetilde P$ is triangular with unit diagonal in the indicated order, so the isogeny has degree prime to three.

For the marked generators modulo $\lambda$ one has
$$
 \begin{split}
   (b^*)'&\longmapsto b^*+c y+u_b b+u_z z,\qquad
     y'\longmapsto y+c b+v_z z,\\
   b'&\longmapsto b,\qquad z'\longmapsto z
 \end{split}
$$
for constants $u_b,u_z,v_z$. Use here $\lambda e_1,\lambda e_2,\lambda e$ all reducing to $z$, and $\lambda t,\lambda\beta_1$ reducing to $b$. The marked class in the rotated basis is $d(b'+(b^*)')+(\theta+cd)y'-d(\theta+cd)z'$. Its image minus the original mark $\eta$ has coefficients
$$
       2cd\,y+c\theta\,b-cd^2z+(u_b+c^2)d\,b+
                        (u_z d+v_z(\theta+cd))z.
$$
The first three terms are exactly the coboundary of $2ch$. The last $z$ terms are coboundaries of combinations of $y,b^*$. The remaining multiple of $db$ is a genuine first Kummer by the actual point of reading $D$ on $E(T)$. Thus on these scalars the transferred mark equals the required mark modulo genuine first classes.

## The two additional tests

Let $x_i$ be the parameter of the degree-seven model for the rotated $a_i$, so
$$
 p^2(\alpha_i v)^3=
 \frac{(a_ix_i+3)((a_i+3)x_i-3(a_i-1))((3-a_i)x_i-3(a_i+1))}
      {x_i^2-1}.
$$
The tangent comparison now implies that it suffices to realize
$$
       \left(2(x_i^2-1),\
            \frac{((a_i+3)x_i-3(a_i-1))(x_i-1)}
                 {((3-a_i)x_i-3(a_i+1))(x_i+1)}\right)
$$
as a joint first reading of the original $F_T$, up to a first reading on the original $E(T)$ in the first coordinate and first readings on the original $E(T),E(T/D)$ in the second. The original line mark is then genuine over the field of definition including $K$. A field of degree prime to three over $K$ gives the desired prime-to-three descent.

For clarity on specialization, perform the comparison and the map first on the rational generic pencil over $K(a)$ as above, where the change of $a$ is an automorphism. The simultaneous scalar and curve identifications are ordinary algebraic morphisms. The expression for $\widetilde P$ uses the two actual elliptic copies and the surface identification, followed by descent through the finite kernel of multiplication by three. All extend at the generic point of every smooth parameter fibre with $a\ne0,\pm3$ where the original V marking and the tangent construction apply. In particular $\omega_i^3\ne1$ and $1+\omega_i\ne0$ for these rational parameters, the three displayed factors remain distinct, and no exchange of signs under an arithmetic involution of the specialized field is required. Equivalently one can specialize just the established relation of finite-level Kummer classes on the original $J$ using good reduction and the finite étale division torsors. This gives the two tests with the indicated common signs.

One can also see the new upper entries directly. On the rotated cover the surface lower formerly called $\rho$ equals $\theta-c(\tau+d)$. Choose $s=c(\tau+d)$ on the first elliptic using its point and torsion. The second elliptic upper is $s-\theta=-\rho$. Add $-c$ times the lower translation from the $e$ torsion of upper $\tau+d$ to the surface lift. This makes the required lower $s+\theta$. Thus the rotation permits a nonzero common first elliptic entry even before analyzing the last pair. Successful arithmetic specialization remains to be shown.


## A local exclusion on the two rotations

Suppose $n=v_3(a)\ge6$, $3\mid n$, and $D$ is a noncube over $\mathbf Q_3$. On either rotated cover, neither the mixed test nor the actual marked class can succeed at a good parameter over an extension of $K$ of degree prime to three. For the assertion on the mark we use the non-elementary range and the local calculation of C16, [the unramified tester](../C16/tangent-mark.md), Sections 1--4. That calculation is on the original curve with its two close branch constants. Only the parameter valuation check changes on these rotations.

Choose a place above three of local degree prime to three, write $w(3)=1$ and let $e_L$ be the absolute ramification index. Put $b_0=a_i$ and $x=x_i$ for $i=\pm1$. Then $w(b_0)=3/2$ since $1-\omega$ has depth $n-1$ and $1-\zeta^i$ has depth $1/2$. Put
$$
       Z=\frac{x(x^2-9)}{x^2-1},\qquad Y=\frac{b_0Z}{3}.
$$
The parameter identities give
$$
 \begin{split}
        p^2(v_i/3)^3&=1-b_0^2+(1-b_0^2/9)Y,\\
        U_i=2(x^2-1)&\sim 2(Z^2+27),\\
        T\sim T_i&\sim D^2 b_0^2 (Z^2+27)(b_0Z+27).
 \end{split}
$$
Indeed $(x^2-1)^2(Z^2+27)=(x^2+3)^3$, and the locus $x^2+3=0$ is excluded.

Normalize $D$ modulo cubes to $D_0=1+3c\bmod9$ with $c=\pm1$ in $\mathbf Q_3$. This is possible because $v_3(D)=n+3$ and $D$ is not a cube. The first right side times $D_0$ is a cube, including zero. A cube close to one of positive depth at most one has depth in $(3/e_L)\mathbf Z$. Indeed its cube root is congruent to one and the leading term of its cube minus one is the cube of the first error. Thus $w(Y)>1$ is impossible. When $0<w(Y)<1$ we obtain $e_Lw(Y)\equiv0\bmod3$, and for $w(Y)<0$ this follows directly by valuation. When $w(Y)=1$, cancellation of the depth-one digit forces $Y/3\equiv-c$ in the residue field.

Consequently $w(Z)=w(Y)-1/2\le1/2$ and $1+27/Z^2$ is a cube. Hence
$$
        e_L w(U_i)\equiv 2e_Lw(Y)-e_L\ne0\bmod3,\qquad
        T\sim D_0^2(1+9/Y).
$$
This representative of $T$ has depth exactly one. For $w(Y)<1$ its digit is $2c$, and for $w(Y)=1$ its digit is $2c-c=c$. All first readings on $E(T)$ and all first $t$ readings on the original surface have valuation divisible by three, by the product equations with unit parameters and unit branch constants. For the surface, if the order of the ordinate $z$ is nonzero, the equation gives either $w(z)$ or $-w(z)$ as three times an integral valuation in normalized integral units. Move any divisor away from exceptional points and take norms. This already rules out the mixed test in the first coordinate.

For the mark itself, the transferred genuine class differs from the original mark, modulo genuine classes and coboundaries, by $c_b b+c_z z$ with $c_b=\pm\kappa(U_i)$ modulo $d,\tau$. The local construction in C16 requires the branch separation to have order $n\ge6$, nonzero $d$, local degree prime to three and the chosen depth-one representative of $T$. All hold in the original model. Its opposite first Kummer has zero $h$ coefficient and nonzero unramified $b^*$ coefficient. Thus its pairing with the residual class detects precisely the nonzero valuation of $U_i$ modulo three. The terms $d,\tau$ are unit classes there. Local Kummer orthogonality gives the claimed exclusion of the actual mark.

At $v_3(a)=2$ a different argument in C16, [the rotated second-coordinate obstruction](../C16/rotated-obstruction.md), excludes the mixed test on both rotations with arbitrary local ramification. It uses the original $\Theta$ and the two simultaneous readings $D$ and $\Theta D^i$ on the elliptics. That result leaves open whether other lifts can realize the actual mark on isolated scalars in this latter range.
