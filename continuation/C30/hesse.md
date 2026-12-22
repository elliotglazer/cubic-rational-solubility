# A direct Hesse point and the missing radical inertia implication

C30. All labels refer to the cubic snapshot 8983a79. The first statement is an elementary identity. The last two statements are reductions using the cited inputs.

## 1. The point

Over a field of characteristic zero write the radical Hesse form of `negative:form` as
$$
 D x^3+D^2 y^3+U^3-h V^3+
 \frac D4\big[(a^2-9)V-(a^2+3)U\big]xy=0,\qquad
 D=2a(a^2+27),\quad h=\frac{a^2-9}{a^2+27}.
$$
If $3D$ is a cube, say $D=9z^3$, then
$$
                        (x,y,U,V)=(-1,0,2a,3z)
$$
lies on the surface. In fact $-D+8a^3-27hz^3=0$. A change of $D$ by a cube is absorbed in $x,y$. Replacing $D$ by $1/D$ additionally interchanges $x,y$ and rescales them. If the form and point are available only over $E=\mathbf Q(\zeta)$, this still gives a rational point on the original rational cubic by joining conjugate points.

For the additive reflection $a\in\mathbf Q$, $v_3(a)=2$, one has $v_3(D)=2+3=5$. If $v_p(D)\equiv0\bmod3$ for all $p\ne3$, then $D=9z^3$ over $\mathbf Q$, including for negative $D$. This removes the no-tame-$d$ case of the wild branch without any rank or pairing choice. For instance $a=9$ gives $D=1944=9\cdot6^3$ and the point $(-1,0,18,18)$.

Two more immediate tests use $(U,V)=(1,1)$. If either $-36/((a^2+27)D)$ or $-36/((a^2+27)D^2)$ is a cube, take its cube root on $x$ or $y$ and set the other coordinate to zero. In the second test the cube class is that of $9a$ since $D=2a(a^2+27)$.

## 2. Exhausting the two radical cases of the genus computation

Assume $m=2$, Sylow multiplicities $(2,1)$, the radical case $u\cdot v=0$ of `repeatedthree:shape`, and scalar action on the repeated space over $E$. Normalize inertia away from three by dividing by the repeated character. Write $\xi\ne1$ for the value of the singleton ratio at a generator of the pro-three inertia image, when this ratio is ramified. The remaining simple case of `repeatedgenus:list` (iii) is then **automatic** assuming `inertiadefinite:pair` and its proof.

Indeed the repeated rank-two lattice $L_0$ has reduction $\langle z,u\rangle$ and pairings divisible by three. Both norms are so divisible by residual isotropy and rationality. The cross term is divisible by $\lambda^2$ because $(w'-w)/\lambda$ is perpendicular modulo $\lambda$ to the other repeated generator and $w'$ is orthogonal to the repeated plane. Thus `inertiadefinite:deep` holds for that plane. The inertia element maps to a rotation of support two by `repeatedthree:shape`, since a nonconstant sum-zero $v$ has three different entries and $x\cdot v$ vanishes on $I$. In particular $(R-1)^2\ne0\bmod\lambda$ on the total lattice.

The proof of `inertiadefinite:pair` excludes a double eigenvalue one on the rational three-dimensional complement to the repeated plane. In its notation the other eigenvalues are $\alpha,\beta$, one equal to $\xi$. The other is on the mixed surface, which contains also the one-dimensional fixed space. Thus the mixed action is semisimple since its two eigenvalues are distinct. If $\alpha=\beta=\xi$, the **whole** operator would satisfy $(R-1)(R-\xi)=0$, contradicting its nonzero squared difference on reduction. Hence the eigenvalues on the mixed surface are exactly $1,\xi^{-1}$. This proves the advertised implication, giving also the hypotheses of `repeatedmixed:radicalhecke`. If the ratio is unramified over $E$ outside three, the other alternative `repeatedgenus:list` (ii) applies directly. These two alternatives therefore exhaust the radical scalar-positive case subject to the cited inertia argument.

## 3. The unramified alternative at the residual Hesse level

Assume the nontrivial positive line group is $A$ as in `repeatedthree:shape`, the positive repeated action is scalar in the radical case, and the ratio is unramified outside three over $E$. By `repeatedmixed:group` the sign $\delta$ is trivial on $G_E$. Indeed if not, the positive characters on the repeated axes are distinct. Then $\epsilon=\chi$, and the permutation on $G_E$ is trivial since its order divides both three and the prime-to-three index of $A$. The full positive line image is $A$. At a prime away from three the pro-three inertia cannot give a nonidentity element of the kernel $I$ of the ratio by `inertiadefinite:pair`. Thus the entire positive line field is unramified outside three.

Its two-dimensional Kummer space over $E$ is therefore exactly $\langle[\zeta],[3]\rangle$, by unique factorization and $\lambda^2=-3$. If $\delta=1$, negative conjugation inverts both rotation labels by `repeatedmixed:group`. Both Kummer classes would have to be fixed under conjugation, a one-dimensional subspace. Consequently $\delta=\chi$.

Now suppose the generic identification of the Hesse level $d_0=9,\ m'=3$ with $a\in\mathbf Q$ is available, with its two nonzero rotation radicals $D$ and $v=(a+3\lambda)/(a-3\lambda)$, as in `notes/fano-rational-genus-two.md` §4. The class of $D$ is a nontrivial power of 3 and $[v]$ a nontrivial power of $[\zeta]$. For $n=v_3(a)$, $v_3(D)=3n$ if $n\le1$, and $n+3$ otherwise. Hence $n\ge2$ and $3\nmid n$. If $n\ge4$, then $-v\equiv1\bmod\lambda^{2n-3}$ with $2n-3\ge5$, impossible for the class of $\zeta^{\pm1}$ even modulo $\lambda^2$, where unit cubes are signs. It follows that $n=2$. Section 1 applies. This recovers the parameter restriction in the cited note and supplies an actual point instead of two local directions.

These arguments do not treat the residual tame-ramified ratio cases or the finite geometric exceptions in the Hesse identification.
