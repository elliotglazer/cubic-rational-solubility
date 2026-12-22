# The singular members of the second moving family

Assume the nonradical 6,9 setting of C30/parameter.md, so the surface has no Eckardts and its nine grid-12 lines are separately a Galois orbit under the order-nine rotation group. Use C21/moving.md. Here $k=\mathbf Q(\sqrt\delta)$ with $\delta=(1-8H)(9-8H)$, and $\chi$ remains nontrivial there. Assume no point over the base, hence none over any extension of degree prime to three by descent on the cubic surface. The last assertion can instead be kept as a separate hypothesis if only the elementary quadratic case is to be used.

## The triangle polynomial is separable

After the substitutions in moving-arithmetic.md let the equation be
$$
             A x^3+B y^3+D p^3+3Jpxy=0,\qquad T=ABD+J^3.
$$
Here $A,B,D$ have respective degrees 3,3,6. None vanishes together with J, since that would give three concurrent lines or a nonreduced section. The possible simultaneous zeros of two of $A,B,D$ do not affect the triangle argument.

Both endpoint fibres $u=0,\infty$ are smooth contact sections. At zero take $y\mapsto uy,\ p\mapsto up$ in moving.md. In unshifted coordinates $M=x,\ N=-\alpha p/K,\ q=y/\ell$ at zero, giving an invertible transformation. At infinity use the conjugate calculation exchanging x and y. Thus T has degree twelve with nonzero constant and leading coefficients. At every T-root all three coefficients and J are nonzero by the assertion about J. The corresponding fibre is a triangle. At each node one has $Ax^3=By^3=Dp^3=-Jpxy\ne0$. If $T'=0$, the derivative of the displayed cubic in the parameter would vanish at each of the three nodes by logarithmic differentiation. Since the surface is smooth, its tangent at each node is the member plane. Thus the first variation of the plane must vanish at all three nodes. They span that plane, whereas the derivative of $q-uM-vN-jp=0$ is nonzero modulo the plane by its coefficients of q and M. Hence T is separable.

## Identification of the twelve planes

No pure tritangent of the 12-grid belongs to this family. Indeed in the original notation $A_{\rm old},B_{\rm old}$ of moving.md a row plane restricts on the contact plane to the functional
$$
                U+tX+(t^2/R-1)q ,
$$
where t is a root of $t^3-3Rt-RA_{\rm old}$. The column uses $B_{\rm old}$ instead. Thus the conic condition $\ell uv=1$ of moving.md gives
$$
        \ell R^2(t^2+Ct+R)+\Delta(R-t^2)^2=0 .
$$
Using the cubic relation, the left side reduces to
$$
        R\{ K(t^2+R)+((K-\Delta)C+\Delta A_{\rm old})t\}.
$$
This is a nonzero quadratic over k since K is nonzero, whereas the root has degree three. The same argument applies to a column.

Recall the 45 tritangents of the standard three-grid model. Eighteen pure ones are the rows and columns in each grid, and the other 27 contain one line in each grid. Each mixed tritangent has orbit size at least nine since its unique 12-line has orbit size nine. Each pure one in the other grids has orbit size three under the rotations. The sign automorphism interchanging the first two coordinates exchanges grids 13 and 23. It preserves the family by $u\mapsto v=1/(\ell u)$ and interchanges x and y in the unscaled coordinates. Hence the number of pure tritangents used in the two other grids must be equal. The alternative of nine mixed ones and three pure ones is impossible, so the twelve triangle members are exactly the pure rows and columns in those two grids.

Use additive coordinates $x_1=c+d,\ x_2=c-d,\ x_3=c$ on the rotation plane, where d reads the row class $\rho$, and c the column class $\sigma$. The stabilizers of pure triples in grid ij are given by $x_i\pm x_j=0$. Thus their four orbit characters up to signs are $\rho,\rho,\rho+\sigma,\rho-\sigma$. In particular none is the column. Over k the reflection of sign $\chi$ preserves each triple orbit. The corresponding cubic fields have nontrivial sign $\chi$. The k-line field L after adjoining $\zeta_3$ is generated there by the row and column cube roots.

The orbit calculation also follows directly from the equation, using [C30/axes.md](../C30/axes.md) §1 alone. In its notation the twelve outside tritangents are indexed by $\epsilon,\nu\in\{1,-1\}$ and $b\in\mathbf F_3$. Their three lines have $\rho_k$ and permutations $\pi(i)=\epsilon i+\nu k+b$ as k varies. Indeed all three parameters must be distinct and the three permutations distinct of the same parity by the incidence calculation there. These descriptions exhaust the twelve tritangents, since six contain only grid lines, 27 contain one grid line and the other twelve contain none. A row and column rotation $(r,c)$ acts by $b\mapsto b+(1-\nu)c-\epsilon r$, as both the $V_j$ and $\rho_k$ labels are translated by c. The sign involution fixing $\zeta_3$ negates i only and exchanges the two $\epsilon$'s. The cyclotomic involution fixing s negates all three indices, preserving both slopes and negating b. This gives precisely the four rotation characters claimed above. No period classification is needed for this calculation.

For a root t of T, the class of the plane is $w=[A/B]$. Its restriction to $k(\zeta_3,t)$ is the rotation of the lines of that triangle up to sign. Indeed at $p=0$ the intersection labels read $y/x$, whose cube is $-A/B$, and the three intersections are distinct. Each such rotation is nonzero, because every line of the grid has orbit size nine. The two row orbits are exchanged by the original $\delta$-involution fixing $\zeta_3$, which negates w by exchanging A and B, and fixes $\sigma$. Thus the two readings of w over the row field are opposite nonzero multiples of the column. The two row orbits together detect w and the column independently. Any one mixed orbit also detects the row. In particular
$$
   \langle w,\rho,\sigma\rangle_{\mathbf F_3}
       \longrightarrow \prod_t k(\zeta_3,t)^\times/k(\zeta_3,t)^{\times3}
$$
is injective. The extra class z of moving-arithmetic.md maps to zero by the polynomial certificate. The same joint restriction is injective on every subspace of $\langle w,\rho,\sigma,z\rangle$ consisting of classes admissible at the endpoint, by the pure-z exclusion there.

## Remaining nodal issues

A or B reducible would immediately give a k-point, at the coordinate point of that member. Likewise a factor of D of degree prime to three gives a point over that extension. Thus the only issue beyond irreducible A,B,D is a decomposition of D into two cubic factors, possibly repeated. A and B cannot coincide at a root, since both would then vanish at the same parameter and $a b'\ell=1$, contrary to smoothness at the endpoint. A shared root with D and the possibility of two cubic factors of D are addressed separately. The triangle argument uses none of these extra exclusions.


## No common or repeated factors at nodal parameters

Put $\tau=K/\Delta,\ g=\tau-1$, and use the rescaled coordinate $y=\ell\beta u/d$ in moving.md, writing $b=b'$. Then
$$
              r=d(y-1)/K,\qquad s=d(1+g/y)/K,\qquad
                      g=-ab\ell .
$$
Thus the monic sextic proportional to $y^3D_1$ is
$$
  d_6(y)=y^6-3y^5-3gy^4+\kappa y^3
                 -3(b/a)g^2 y^2+3(b/a)g^2 y+(b/a)g^3,
$$
where $\kappa=((b-a)(1-3\tau)+\gamma d\tau^2)/a$.
Since $A=a+a^2y^3/(bg^2)$, at a root of A we have $y^3=-(b/a)g^2$. The remainder of $d_6$ modulo this irreducible cubic has coefficient of y equal to $3(b/a)g^2(g+1)$, nonzero. This excludes common roots with A, and conjugation does the same for B.

If all irreducible factors of D have degrees divisible by three, a repeated factor would give
$d_6=(y^3+r y^2+s y+t)^2$.
Coefficient comparison gives
$$
   r=-3/2,\quad s=-3(4g+3)/8,\quad
   t^2=(b/a)g^3,\quad 2st=3t^2/g,\quad s^2+2rt=-2st.
$$
In particular $s\ne0$ and substituting $t=2sg/3$ into the last identity gives $s(3+4g)=6g$. Hence $(4g+3)^2=-16g$ and
$$
                   b/a=t^2/g^3=(4g+3)^2/(16g)=-1,
$$
contradicting $a+b=1$. Thus the remaining split branch consists of two distinct irreducible cubics.
