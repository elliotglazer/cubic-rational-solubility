# Symmetric cubic coordinates for two norm-three axes in the mixed H3 case

Calculation, 22 December. Sections 1–4 start on the open stratum with smooth torsion plane sections and nonzero parameter b in the tangent-field argument. Sections 5–6 give a deformation argument for removing these qualifications. The remaining parameter constraint m_0=9 and the rational point problem still have to be dealt with. Use fano-hecke-three §§3–4 and fano-hecke-ramification §§1–6. In the residual H3 case the three pure axes have norms 9,3,3 and reduce to three distinct directions in the isotropic plane. Pass to a field k retaining the positive group H3 and containing ζ, of degree prime to three. We can use an additional extension of degree prime to three to discard sign choices.

## 1. Statement

The first norm-three direction gives three cyclically conjugate triples of planes. On the indicated open locus the cubic has the following form. There are cyclically conjugate numbers $x,y,z$ in a cyclic cubic field $L/k$, all nonzero, and $P=(P_1,P_2,P_3)$ runs over the three conjugates of a variable in $L$. Put
\[
        h_1=x+1/x,\quad h_2=y+1/y,\quad h_3=z+1/z .
\]
With $a$ a scalar variable in $k$ the equation is
\[
 \begin{split}
 0= &a^3-3a\left(\sum_iP_i^2+\sum_{i=1}^3 h_iP_jP_k\right)
     +3\left(\sum h_iP_i\right)\left(\sum P_i^2\right)\\
    &+\sum_{i=1}^3 (h_j h_k-4h_i)P_i^3+12P_1P_2P_3,\qquad
        \{j,k\}=\{1,2,3\}\setminus\{i\}.                         \tag{1}
 \end{split}
\]
The three coordinate planes $P_i=0$ are the planes of the three torsion sections. Write $w^3=xyz$. For the second norm-three direction we can choose the marking so that necessarily one of
\[
 \begin{split}
 F_1&=x^2+y^2+z^2-2xyz-1=0,\\
 F_3&=x^{-2}+y^{-2}+z^{-2}-2/(xyz)-1=0,\\
 F_2&=(w+2)F_1-(2w+1)w^3 F_3=0                               \tag{2}
 \end{split}
\]
holds, for some choice of the cube root. If only the last alternative holds, then $w$ is rational over k, since the equation is linear with a unique root there. In this last case $s=(x+y+z)/w$, $t=w(x^{-1}+y^{-1}+z^{-1})$ satisfy
\[
       w(w+2)(s^2-2t)-(2w+1)(t^2-2s)=3(w^2-1).                 \tag{3}
\]
This conic passes through $(s,t)=(3,3)$.

## 2. The first chart

Choose the marking with first grid $\ell_{12}(a_1,a_2)$, in the coordinates of definitepair.tex. The three grids are obtained by cyclic permutation $12,23,31$. The row and column labels of the first grid are $i=a_1-a_2,\ j=a_1+a_2$. We can use the Fourier change of marking of the root lattice to place the chosen direction in this position, since the monomial and Fourier normalizer of H3 acts transitively on the four directions. More explicitly the scalar I is central, the four planes above it in H3 are the four index-three subgroups, and the diagonal rotation of support one fixes the first and cycles the other three, while Fourier exchanges the cyclic permutation with a noncentral diagonal rotation in A. We use the second freedom to choose the second direction in §4.

Use the tritangent configuration of fano-hecke-ramification §5, with $b$ scaled to 1. The normalized coordinate on the parameter projective line is intrinsic up to simultaneous negation. Indeed the pencil of binary cubics through the two triples contains the cube of the linear form at infinity. It cannot contain two cubes unless the associated degree-three map is cyclic, in which case $b=0$: a pencil of two cubes has just the two totally ramified values whereas $T^3-3T$ has two additional simple ramification points. Once infinity is fixed, the translation and common scale are normalized up to sign. For the roots of the two triples and the auxiliary triple use
\[
 \begin{split}
 u_i&=A\zeta^i+A^{-1}\zeta^{-i},&
 v_j&=B\zeta^j+B^{-1}\zeta^{-j},&
 r_l&=C\zeta^l+C^{-1}\zeta^{-l}.
 \end{split}
\]
The six geometric labels are prescribed and the auxiliary label $l$ is the third index in fano-hecke-ramification §6. Each Fourier expression follows from the common quadratic coefficient and pairwise product sum. Put $A=p/q,\ B=pq,\ C=o$ and
\[
 x=p^3,\quad y=q^3,\quad z=o^3,\quad w=pqo,\qquad
 H(s)=s+1/s,\quad E(s)=s-1/s.
\]
Use $U_i,V_j$ equal to three times evaluation of the ambient cubic polynomial at $u_i,v_j$, divided by the corresponding derivatives of the monic cubics. Then
\[
 \sum U_i=\sum V_j=3a,\quad
 \sum u_iU_i=\sum v_j V_j=3t_z,\quad
      d\prod U_i=f\prod V_j,
\]
where $d=H(z)-H(x/y)$ and $f=H(z)-H(xy)$. These formulae follow by interpolation and the ratio in §6 of that note, since the two products of derivatives are minus the respective discriminants. Write
\[
 U_i=a+\zeta^{-i}X+\zeta^i X',\qquad
 V_j=a+\zeta^{-j}Y+\zeta^j Y',\qquad AX+X'/A=BY+Y'/B=t_z .
\]
Under a matching with auxiliary index $l$ the ratio of two coordinates for matched labels is
\[
                     U_i / V_j=(r_l-v_j)/(r_l-u_i).
\]

## 3. The other two charts and descent

For the grid 23 let $h=a_2-a_3$ and $h'=a_2+a_3$ be its tritangent parameters. For fixed $h$ the three lines have $l=a_3,\ a_2=h+l$; they give matchings $j=i-a_2$. Their tritangent equation, in the coordinates $(a,X,Y,Y')$ after eliminating $X'$, is
\[
       M_h=a+\zeta^{-h}X_1+\zeta^{h}X'_1,\quad
       (X_1,X'_1)=(X,Y,Y')\,D(C),
\]
where
\[
 D(c)=\frac{1}{(AB)^3-1}
 \begin{pmatrix}
 B(A^3-c^3)/c^2 & -A^2 B^2(A^3-c^3)/c\\
 0&A((AB)^3-1)/c\\
 A^2((Bc)^3-1)/c^2& AB(A^3-c^3)/c
 \end{pmatrix}.
\]
The tritangent equation $N_{h'}$ for fixed $h'$ has the same formula with $C$ replaced by $1/C$. One direct verification is to reduce at each matching modulo the two forms
\[
 r_l X-A X'-a/A-\zeta^{a_2}(r_lY-BY'-a/B),\quad
 r_l X'-X/A-Aa-\zeta^{-a_2}(r_lY'-Y/B-Ba),
\]
obtained by Fourier summation of the matching equations. Alternatively §4 below gives the same forms up to scaling.

On the second chart the coordinates are normalized as in §2 with the same $a$ and
\[
           A_1=q/C,\quad B_1=q C,\quad
           t_x=(q/C)X_1+(C/q)X'_1 .
\]
Indeed the displayed linear combination agrees with its counterpart from $N$ with $C$ replaced by $1/C$, by expanding $D$. Comparing the product polynomials for this chart gives the auxiliary constant $H(x)$. For example write the new ratio as $\prod M/\prod N$ and compute it from the coefficients of $a^3,aX^2$ on the two charts. It is
\[
            \frac{(A^3-C^3)((BC)^3-1)}
                 {(B^3-C^3)((AC)^3-1)}
          =\frac{H(x)-H(yz)}{H(x)-H(y/z)} .
\]
This uses $(H(x)-H(y/z))\prod M=(H(x)-H(yz))\prod N$. None of the denominators vanish since the three first-chart triples are disjoint, each having distinct members.

Similarly for grid 31 the labels $a_3-a_1,a_3+a_1$ use the rule for $23$ with $A$ inverted, $X,X'$ interchanged, $p,q$ interchanged and the first tritangent index negated. This follows by negating the old row parameter, giving the first Fourier pair of the second chart in reverse order. Put $t_y$ equal to the common second sum with $A_2=C/p,\ B_2=Cp$.

For the explicit descent, the rotation $(v_1,v_2,v_3)$ of sum zero multiplies $A,B,C$ by $\zeta^{v_1-v_2},\zeta^{v_1+v_2},\zeta^{v_3}$. Over the cyclic cubic field of the grid and after discarding the quadratic signs this fixes $x,y,z$ and $t_x,t_y,t_z$. The lift of the cycling permutation permutes the triples and therefore these three coordinates cyclically. To check the orientation of $C_1$, its cube plus its reciprocal is $H(x)$, so $C_1$ is $p$ or $1/p$ up to cube roots. The character of the rotations on its labels is $v_1$, excluding $1/p$. Here $p$ denotes the root coordinate, not a rational prime. Hence the triple $(p,q,o)$ is carried to $(q,o,p)$ up to factors of cube roots and signs. The signs can all be removed by passing to the Sylow field of the joint finite marking, and the normalized first sums $a$ agree. The second sums also agree under this action: given a chart with normalized coordinates $a,t$, the plane coordinates of each of the two triples are unique after the prescribed ratios of roots up to their common scalar. In fact the two relation vectors are uniquely normalized up to common scale because the six ratios in the projective line are distinct. The equality of the first sums on changing chart thus fixes the scale. It follows that $a$ and $(t_x,t_y,t_z)$ are rational linear coordinates in the stated sense.

Here is the direct algebra giving (1). Put $U=AX-X'/A,\ V=BY-Y'/B$. Substitution of the two matrices gives
\[
 \begin{split}
   d U &= E(x)t_x-E(y)t_y-E(x/y)t_z,\\
   f V &= E(x)t_x+E(y)t_y-E(xy)t_z .
 \end{split}
\]
Write
\[
 B_0=\begin{pmatrix}2&h_3&h_2\\h_3&2&h_1\\h_2&h_1&2\end{pmatrix},
 \qquad (t_x,t_y,t_z)^t=B_0(P_1,P_2,P_3)^t .
\]
Then $\det B_0=-2df$, and $t_x,t_y,t_z$ are independent by the two preceding equations and $E(x)E(y)\ne0$. In the first product one has
\[
 8\prod U_i=8a^3-6a(t_z^2-U^2)
   +H(x/y)(t_z^3+3t_zU^2)-E(x/y)(3t_z^2U+U^3).
\]
Use the analogous formula replacing $U,x/y$ by $V,xy$ in the second. Subtracting with weights $d,f$ and dividing by $8E(x)E(y)$ yields (1). Also the plane of the first section is given by the vanishing of the leading coefficient of the interpolation polynomial, or equivalently
\[
    H(x/y)t_z-E(x/y)U=H(xy)t_z-E(xy)V .
\]
Substitution gives $P_3=0$; the other two follow by cyclic symmetry.

## 4. The second norm-three test

After changing the marking as above, a second norm-three plane of grids has one grid formed by the lines $\ell_{12}(a,a),\ell_{23}(a,a),\ell_{31}(a,a)$ with $a$ arbitrary. Indeed this is the orbit for the scalar rotation and the cyclic permutation, and changing the initial phases can move the chosen coset to this one. The two triples of tritangent forms are $U_0,M_0,N'_0$ (the primes here refer to an extra set of forms for grid 31), and
\[
    W_\omega=(r_l-u_0)U_0-(r_l-v_{-l})V_{-l},
        \qquad \omega=\zeta^l .
\]
The latter are given by the common matched pair of those lines with third index $l$. Write
\[
 \begin{split}
 D_\omega&=(1-\omega/(AB))/(1-1/(AC\omega)),\\
 f_\omega&=1/((C\omega-A)D_\omega),\\
 K&=-\frac{3B^2(A^2 BC-1)}{C((AB)^3-1)(BC-1)},\\
 \kappa&=-\frac{3B^2(AC^2-B)}{A(B^3-C^3)(BC-1)} .
 \end{split}
\]
Then up to scale
\[
 M_0=K U_0+\sum_\omega f_\omega V_{-l}
     =\kappa U_0-\sum_\omega\frac{f_\omega W_\omega}{r_l-v_{-l}} .
\]
For verification, on the line indexed by $s$ in the 23 triple substitute $U_i=(r_s-v_{i-s})V_{i-s}/(r_s-u_i)$. There is just one relation on the $V$'s, obtained by summing $U_i-V_{i-s}$. At coordinate $-l$ with $s\ne l$ its coefficient is
\[
 \frac{u_{s-l}-v_{-l}}{r_s-u_{s-l}}
   =\frac{A\zeta^s-B}{\zeta^s(C\omega-A)}D_{\zeta^{-s-l}}.
\]
This is proportional to $f_\omega$ since the three indicated indices are distinct. At $l=s$ the requisite correction is exactly $K U_0$, as follows from
\[
 K=(D_\omega^3/\prod D-1) f_\omega(r_l-u_0)/(r_l-v_{-l}).
\]
Summing gives the expression for $\kappa$. The formula for $N'_0$ is the same with $A$ inverted.

Thus the two linear relations on these six forms have coefficient ratios normalized to $\infty,0,1$ on the first triple and
\[
 V_\omega=
  -\frac{(AB-C^2)(A\omega-B)(AC\omega-1)^2}
         {(C\omega-A)^2(\omega-AB)(AC^2-B)}
\]
on the other triple, by taking the quotient of the two expressions for $f_\omega/\kappa$. For any configuration as in §2 these ratios agree up to a common projective transformation with the six roots, since all relations on the original six evaluations are spanned by the two written in §2. In particular the cubic pencil with the two triples as fibres must contain a cube. Equivalently, with $\xi=\prod V_\omega,\ \eta'=\prod(1-V_\omega)$ one must have
\[
                   (1-\xi-\eta')^3=27\xi\eta'.
\]
Indeed a monic cube $(T-r)^3$ in the pencil has $r^3=\xi,\ (1-r)^3=\eta'$ by evaluation at 0 and 1. This implication suffices. Explicitly
\[
 \xi=\frac{(A^3-B^3)(AB-C^2)^3((AC)^3-1)^2}
 {(A^3-C^3)^2((AB)^3-1)(AC^2-B)^3},\qquad
 \eta'=\frac{A^3(A^2-1)^3(B^3-C^3)^2(C^6-1)}
 {(A^3-C^3)^2((AB)^3-1)(AC^2-B)^3}.
\]
After cancellation in $(1-\xi-\eta')^3/(27\xi\eta')-1$, the numerator up to a nonzero constant is
\[
              (BC-1)^2\, A^9 w^3\,C^{6}\,F_1 F_3 F_2
\]
up to a sign. Here is also a way to check the factorization ignoring monomial units. The three nonunit factors in addition to $(BC-1)^2$ are
\[
 \begin{split}
 &A^6B^3-2A^3B^3C^3+A^3C^6-A^3+B^3,\\
 &A^6C^6-A^3B^3C^6+A^3B^3-2A^3C^3+C^6,\\
 &A^6B^4C^4+2A^6B^3C^3-2A^6BC^7-A^6C^6
       -2A^3B^4C-3A^3B^3C^6-A^3B^3\\
 &\hspace{3em}+A^3 BC^{10}+3A^3 BC^4+2A^3C^9
                         +B^4C^4+2B^3C^3-2BC^7-C^6.
 \end{split}
\]
Substituting $A=p/q,B=pq,C=o$ gives (2). The factor $BC-1$ is excluded by disjointness.

## 5. Sufficiency of the cubic-pencil test over the complex numbers

This also removes two open-locus issues. The following proof uses the ball description of the cyclic threefold period map and the independent tangent bundle calculation in negativehesse.tex (the paragraph about the map of normal quadrics).

Fix one nine-line grid. For any general Cayley–Salmon surface for which the test holds, put the totally ramified point at infinity on the line of ratios and normalize as in §2, so $u_i^3-3u_i=c_1$ and $v_j^3-3v_j=c_2$. In the interpolation model write
\[
       \Phi(P)=\prod P(u_i)-t\prod P(v_j)
\]
where $P$ runs over cubic polynomials including lower degrees. Let $C$ be the plane section $\deg P\le2$. For the general parameter this is smooth: on the plane of quadratics the two products give an ordinary cubic pencil with nine distinct simple base points (the quadratics with one root of each kind), so use Bertini. The same argument or the auxiliary cubic gives a smooth surface generically.

For the threefold $\Phi(P)=Z^3$ take the family of lines
\[
       \left\langle (P,0),(TP,Z)\right\rangle,\quad
            P\in C,\qquad Z^3=(c_1-c_2)\prod P(u_i) .
\]
Here $T$ is the polynomial variable. Substitution checks the incidence. This parameter curve is a smooth complete intersection of two cubics in $\mathbf P^3$, of genus ten. Its Plücker coordinates are quadrics without a common zero. Its image on the Fano surface is smooth: away from the nine ramification points one recovers $P$ by intersection with $Z=0$, and the three choices above $P$ give distinct lines. At a ramification point the Plücker coordinates involving $Z$ give a nonzero tangent vector, and the nine images are the nine distinct lines of the grid.

The differential for the hyperplane given by the coefficient of $T^2$ vanishes on the image curve. To verify, put
\[
    \mathcal R(D)=\sum D(u_i)/P(u_i)-\sum D(v_j)/P(v_j).
\]
It kills multiples of $P$ with multiplier of degree at most two since the first two power sums agree. It also kills $\dot P$ tangent to the section. For a general quadratic $P$ on this curve write its roots as $\ell,m$. Then
\[
         \mathcal R(T^2\dot P)=(\ell+m)\mathcal R(T\dot P).
\]
The latter factor $\mathcal R(T\dot P)$ is nonzero generically: partial fractions give opposite nonzero contributions at the two roots for a nonzero tangent on the smooth plane curve (avoid critical values for each root). Equivalently their coefficients are the logarithmic derivatives at the two roots of $(T^3-3T-c_1)/(T^3-3T-c_2)$. Both roots vary since $C$ is not a line. The three normal quadrics are independent there: taking a normal variation in $Z$ gives the square of the second coordinate of the line. The constant and mixed coefficients for variations in $P$ are proportional respectively to $\mathcal R(D)$ and $-\mathcal R(TD)$, independent by the two preceding readings. In line coordinates $(a,b)$ the quadratic from the variation of the first generator has mixed and square terms proportional to
\[
       -ab\mathcal R(T\dot P)+b^2\mathcal R(T^2\dot P).
\]
Indeed the coefficient of $b^2$ uses the product of the other two roots at each evaluation, i.e. $u_i^2-3$ or $v_j^2-3$. The tangent bundle formula therefore takes the point $(a:b)=(\ell+m:1)$ on the line. Its polynomial $(\ell+m+T)P(T)$ has zero $T^2$ coefficient.

Thus the abelian subvariety generated by the differences of points of this curve is proper. Quotienting by it gives a nonconstant map of the Fano surface contracting a curve of square zero (adjunction gives $18-18=0$). Its image must be a curve by the Hodge index theorem. The Stein base has genus one: genus zero is impossible for a nonconstant map to an abelian variety, and the injection on exterior squares of differentials for the Fano surface excludes higher genus. The contracted curve is the full support of its fibre, by connectedness and self-intersection zero. It occurs once since the hyperplane for the differential misses the general line in the grid in the sense of not containing it: a whole grid line consists of polynomials divisible by $(T-u_i)(T-v_j)$, so the $T^2$ coefficient does not vanish identically. The differential is consequently nonzero at the corresponding point of the Fano surface. The deck action preserves this fibre; the target differential has majority type. The projection to the resulting elliptic curve has norm three by the minimal-class degree calculation $K_S\cdot F=6\langle w,w\rangle$, so this produces an actual primitive norm-three axis. Its reduction is the unique isotropic direction of first-kernel vectors whose pairing is constant on this grid. Indeed in the grid 12 the line differences span the reductions of $e_1,e_2,\lambda e_1$ in the internal Eisenstein root coordinates. The first two of these modulo the bottom line are two independent definite basis directions. Hence the annihilator is the bottom line and a further nonisotropic direction modulo it. Equivalently this follows directly by pairing the nine weights. In particular the marked grid determines the direction. The same existence statement holds at smooth specializations of the configurations, by local finiteness of positive norm-three hyperplanes in the ball. To see this, choose a local marking of the polarized lattice; the Hodge metric on any compact neighborhood bounds the fixed Euclidean norms of all these vectors, since a Hodge vector has positive norm unchanged by that metric.

## 6. Necessity and the cyclic degeneration

In the indefinite unimodular Eisenstein lattice of signature $(4,1)$ the primitive vectors of norm three form one unitary orbit. Here are details. The orthogonal lattice has elementary discriminant $\mathcal O/3$, opposite to that of $(3)$. It contains an integral hyperbolic plane. Indeed the rational form has an isotropic vector by Meyer on the underlying rational form in eight variables. At three the orthogonal lattice has a unimodular rank-three part with isotropic nonzero reduction. Lift a nonsingular zero of that ternary form by Hensel to obtain a local primitive isotropic vector of divisibility one. Approximate its projective point by rational isotropics using rationality of the isotropic quadric. Clear denominators and make the vector primitive. Its divisibility is one away from three by unimodularity there, and at three by construction. Complete to a hyperbolic plane using surjectivity of trace.

The remaining positive binary lattice has determinant three. A shortest vector of norm $n$ and reduction modulo its multiples give $3\ge2n^2/3$ by the covering radius of the Eisenstein integers. If $n=1$ this is $(1,3)$, with the wrong discriminant form: scaling by a unit cannot negate the coefficient of $1/3$ modulo $\mathcal O$ since its norm reduces to one. For $n=2$ the off-diagonal has norm at most $4/3$, hence one by the determinant, giving $(\begin{smallmatrix}2&1\\1&2\end{smallmatrix})$. This proves uniqueness, and the gluing is unique because all units modulo three lift to units. Nonprimitivity of a norm-three axis would give a norm-one axis, impossible on an indecomposable intermediate Jacobian.

The Cayley models in §5 have three moduli: the two triples modulo projectivities of their parameter line have two parameters after choosing the unique totally ramified point, and the ratio of the two products has an additional parameter. A fixed surface gives only finitely many such marked grids. They therefore dominate the three-dimensional irreducible Heegner locus of norm three, by the single-orbit calculation and the ball period theorem. The statement also holds with the axis marked since that is the quotient of the axis hyperplane by its stabilizer. Its associated three grids are locally constant in a topological marking. In fact specifying the isotropic axis reduction determines the partition by the values of the first-kernel pairing. On the general member these are all grids, by the nine-line identification above and the cyclic change of chart of §3 (or directly by the weight pairing). Each satisfies the closed pencil condition from §4. Thus the same holds on every smooth specialization where the six planes have the required linear general position, as in the absence of Eckardts. This argument requires no smoothness of the three specialized torsion sections.

For completeness a cyclic pencil ($b=0$ in the notation of fano-hecke-ramification) cannot occur for these three grids. In a smooth marked specialization take a family from the open part with ratios $u_i,v_j$ and auxiliary roots $r_l$. All nine parameter points remain distinct on the common projective line: for the last three this follows from the distinct outside lines for every matching with the two equations independent as in fano-hecke-ramification §6, using the homogeneous coordinate at infinity also. The degree-three maps of the pencil specialize without loss of degree. If the first grid becomes cyclic, all three do by the H3 Galois permutation. Normalize in the degeneration by placing one of the totally ramified points at infinity and suppressing the quadratic term, making the first three values fibres of $T^3-3bT$. This can be done with all nine parameters finite and distinct at the limit. Indeed a totally ramified value cannot contain any of the three unramified triples. The new $b$ tends to zero, since the second totally ramified point of the limit requires this. Hence in the normalization $b=1$ each $H(A^3),H(B^3),H(C^3)$ has a pole of the same positive order. The affine intercepts have distinct nonzero finite limits before division by $b^{3/2}$; use a local root of $b$. Thus precisely one of $x,y$ has order zero and the other has nonzero order, while $z$ has nonzero order. On the adjacent charts $H(x)$ and $H(y)$ are the corresponding auxiliary constants by §3, so both would have to have poles. This is a contradiction. We may consequently use the open parametrization for the H3 orbit.

Finally $F_1,F_3$ in (2) cannot occur for the lattice with just the two norm-three axes. Either equation is unchanged on shifting one of the original coordinate labels by a constant, that is, rotating by one coordinate of the full positive Sylow group outside H3. This shift preserves H3 and cycles the three other index-three subgroups. The test of §4 would therefore produce a norm-three direction from each of the other three grids by §5. The four directions are distinct by the kernel of the label displacement, whereas the actual definite lattice has only the two norm-three directions: a combination using the third generator $(w_1+w_2+w_3)/\lambda$ with nonzero residue there has norm at least $(9+3+3)/3=5$, and without it the axis count is immediate.

The outstanding arithmetic issue is still (1) under (3), using also the further constraint on the ninth-degree direction. The double cover for the cyclic orientation can be written explicitly. Put $s=3+\ell(t-3)$ in (3) and discard the constant solution. Then
\[
 t-3=\frac{2(w^2+8w+3-(3w^2+8w+1)\ell)}{w(w+2)\ell^2-2w-1}.
\]
Up to squares the discriminant of the cubic with roots $x/w,y/w,z/w$ is
\[
 -(\ell^2w^2-4\ell^2w+6\ell w-4w+1)
  (3\ell^2w^2+8\ell^2w+4\ell^2-4\ell w^2-10\ell w-4\ell+4w^2+8w+3).
\]
