# A tritangent triangle produces a marked section of degree sixteen

Work over a field \(k\) of characteristic zero. Let \(\Phi=0\) be a smooth cubic surface \(X\) with a \(k\)-rational tritangent plane \(\Pi\). If the three geometric lines are concurrent, their common point is rational. If one line is rational, this too gives a rational point. Otherwise they form a transitive triangle.

**Claim.** There is a zero-dimensional scheme over \(k\) of length sixteen parametrizing sections with a prescribed order-three symmetry, together with possible concurrent-line degenerations in which a point on \(X\) is already given. Every smooth member has the three intersections with the tritangent lines as a distinguished collinear flex triple. In particular either \(X(k)\ne\varnothing\), or a smooth member is available over an extension of degree at most sixteen prime to three. In the latter assertion the field must be one to which the cubic-surface descent theorem of Alexeev–Schreieder applies.

To see this, choose equations \(X,Y,Z\) of the three lines in \(\Pi\), permuted literally by Galois. This is possible by choosing each equation over the corresponding field of definition. Extend by a common \(k\)-defined complement, writing \(\Pi=(t=0)\). Divide the equation by its leading scalar. Translating \(X,Y,Z\) by scalar multiples of \(t\) kills the three mixed terms of degree two in the plane variables, equivariantly. We have
\[
 \Phi=XYZ+t(AX^2+BY^2+CZ^2)+t^2(d_xX+d_yY+d_zZ)+ct^3.
\]
Here \(ABC\ne0\) by smoothness at the vertices.

Let \(L\subset\Pi\) have equation \(uX+vY+wZ=0\), \(uvw\ne0\), and put \(a=(x,y,z,1)\) with
\[
 x=Cv/w+Bw/v,\quad y=Cu/w+Aw/u,\quad z=Bu/v+Av/u.
\]
The coefficient of \(r\) in \(\Phi(h+ra)\), \(h\in\Pi\) in vector coordinates, is
\[
 (uX+vY+wZ)(AX/u+BY/v+CZ/w).
\]
Its coefficient of \(r^2\) vanishes along \(L\) exactly when
\[
 (yz+2Ax+d_x,zx+2By+d_y,xy+2Cz+d_z)\ \text{is proportional to}\ (u,v,w).
\]
Divide each entry by its corresponding coordinate and multiply by \(uvw\). Thus the first expression is
\[
 BC u^2+A^2v^2w^2/u^2+3ACv^2+3ABw^2+d_xvw.
\]
Subtract the common \(3(BCu^2+ACv^2+ABw^2)\), divide by \((uvw)^2\), and put \(U=1/u,V=1/v,W=1/w\). The equations are precisely equality of the three quartics
\[
 A^2U^4-2BCV^2W^2+d_xU^2VW,
 \qquad B^2V^4-2ACU^2W^2+d_yV^2UW,
 \qquad C^2W^4-2ABU^2V^2+d_zW^2UV .
\]
There is no common equality on any coordinate axis. For example \(U=0\) would give
\(-2BCV^2W^2=B^2V^4=C^2W^4\), so \(VW\ne0\) and squaring the first expression gives four times the product of the other two, impossible. Every projective curve meets an axis. Thus the two quartic differences cut out a complete intersection of length sixteen by Bézout. Their common zero scheme descends to \(k\) by permutation equivariance. Counting with residue degrees and multiplicities, there is a point of degree prime to three.

At any such point, the section on \(\langle L,a\rangle\) is
\[
 \Phi(h+ra)=XYZ|_L(h)+r^3\Phi(a).
\]
The binary form has simple roots since \(L\) avoids the triangle vertices. If \(\Phi(a)=0\), the apex \(a\) is a rational point over the residue field, and one applies prime-to-three point descent for cubic surfaces. Otherwise the section is smooth and geometrically Fermat, with the roots of the binary form as flex points. Indeed each line joining a root to \(a\) has a triple intersection at that root. This proves the claim. The degenerate case consists of three concurrent lines on the section.

**Arithmetic input and limits.** A cyclic triangle over a field containing \(\mu_3\) gives a binary cubic proportional, after a change of coordinates, to \(Y^3-aZ^3\) for a Kummer representative \(a\) of the cyclic extension. To see this, identify the sets of three roots Galois equivariantly and use the unique projectivity carrying one ordered triple to the other. The section is therefore a ternary diagonal cubic with one prescribed coefficient class. The construction alone does not imply local solubility of that diagonal cubic or vanishing of its Tate–Shafarevich class.
