# No generic simultaneous classes with the four labels and one pair of Klein fixed points as support

This supplements fano-scalar-supported.md. The proof uses the explicit finite matrix calculation fano-scalar-six.py in this folder. Throughout, $k=\overline{\mathbf C(h)}$ for transcendental $h$, and $L$ is the field of the genus-two cover in fano-scalar-monodromy.md. A class is unramified if all orders on that cover are multiples of three. The claim concerns this geometric function field and does not preclude arithmetic solutions after specialization.

**Proposition.** Let $T$ be represented by a rational function of $u$ over $k$, whose orders outside the four fixed labels $0,1,h,\infty$ and the two fixed points of one chosen nontrivial element of their Klein four group are all multiples of three. Then the following two requirements cannot both hold.

* The scalar cubic $E_T:X^3+Y^3=T Z^3$ realizes both $p,q$ in its $\lambda$-Kummer image.
* The matching Picard factor realizes the three-coordinate alternating mark, with zero middle and last two entries $\pm(q,p)$ as in fano-scalar-onepoint.md.

In fact we need only that the entire Picard class be unramified, with last two entries giving a nonzero alternating component modulo the movement. If the Klein element is $u\mapsto h/u$, unramifiedness of the middle can be omitted.

## 1. Change of labels and finite calculations

The case of support on the four fixed labels alone was proved in fano-scalar-supported.md. Otherwise renumber the fixed labels by a Möbius change so the specified involution is $u\mapsto h/u$, and write $r^2=h$. The Picard model
\[
         W^3=\frac{P_h(z)P_h(u)}{T(z-u)},\qquad P_h(u)=u(u-1)(u-h)
\]
is preserved up to cubes. Indeed a Möbius change with denominator $cu+d$ contributes $(cu+d)^{-4}$ to the binary quartic, and the difference in the denominator cancels one power for each variable. All remaining constants lie in $k$. Likewise the three-dimensional space of testing ratios is intrinsically the difference space for the four fixed branch points. The two independent classes $p,q$ span the image of the four-label units modulo cubes, whatever the ordering. The genus-two cover becomes $s^3=R(u)$ with two branch exponents $1$ and two $-1$ on those four labels.

Use exponent strings in order $(-r,0,h,r,1)$, with exponents modulo three and the exponent at infinity determined by the degree. The possible strings for $R$, up to inversion, are
\[
                    01102,\quad 01201,\quad 01202 .
\]
The last is the original order. As in §4 of fano-scalar-monodromy.md the Picard rank over the Eisenstein integers is bounded by summing parabolic finite-monodromy dimensions over the three strings for $P_h(u)R^j/T$, with $j=0,1,2$. We have zero trace, since around at least one of $\pm r$ the scalar monodromy is nontrivial and the base cover unramified. For any of these strings compute the five $u$ matrices by multiplying $(I,A_1,A_2,I,A_3)$ by the five corresponding cube roots of unity. Use the three pairs of braid words given there, with the $r$ coefficient scalars omitted since they are roots of unity. The script computes exactly the same upper bounds as there from stable kernels of the cubes minus identity, checking that the squares of those differences vanish. Among the 216 exponent strings involving at least one of $\pm r$ the only nonzero bounds are below.
\[
\begin{array}{c|r|c}
  P_h R^j/T& \text{bound}& T\ \text{up to powers of }R\\\hline
  00010&1&01121\\
  10000&1&21101\\
  10011&3&21120\\
  11110&3&20021\\
  12212&4&22222\\
  20020&2&11111
\end{array}
\]
Rank zero excludes the desired Picard class. Indeed before reordering, the projected torsion rows in §2 of fano-scalar-monodromy.md are two scalar diagonal rows with component $-[T]$ and the movement $(-p,q)^t$. As $T$ is ramified, these are independent and hence span modulo $\lambda$ when the rank is zero. Only the movement is unramified among their combinations, up to scalar.

We now use the analogous upper bounds for the scalar cubic and then handle the exceptional last row on the Picard factor.

## 2. The scalar cubic

There is no constant contribution to the rank of $E_T$ since $T$ is ramified. Its torsion over $L$ consists of the three first-kernel points, since torsion on the constant cubic is constant and the twisting group is nontrivial. Their Kummer image contains $[T]$. Thus whenever the Eisenstein rank is at most one, the unramified part of the first Kummer image has dimension at most one, excluding simultaneous $p,q$.

After adjoining a cube root of $T$ the elliptic points correspond to maps to the constant equianharmonic cubic $E_*:w^3=v(v-1)$, with the twist generator acting by $w\mapsto\zeta w$. Up to isogeny the corresponding maps of Jacobians split into the three contributions from
\[
                         Q^3=T R^j,\qquad j=0,1,2
\]
over the $u$-line. Indeed decompose by the characters of the two cyclic radicals, or use the three projectors for the kernel subgroups fixing the three $Q$'s. The three relevant characters on differentials have exponent $1$ for the action $Q\mapsto\zeta Q$, since $dv/w^2$ has that character. Each such contribution is bounded by its holomorphic dimension
\[
                     \frac13\sum_i(-a_i\bmod 3)-1,
\]
where the $a_i$ are the six exponents including infinity. This follows by writing differentials as rational multiples of $du/Q^2$ and imposing regularity at every place. Independence of elliptic quotient maps over the Eisenstein field gives independence of the pullbacks of a nonzero invariant differential, since otherwise the joint image would be a proper abelian subvariety of a power of $E_*$ and would be killed by some nonzero combination.

A second bound counts the finite monodromy part of the character cohomology of $Q^3=T R^j$, since maps to the constant elliptic curve defined over algebraic functions of $r$ have finite orbit. The script repeats precisely the same parabolic cohomology calculation on the $u$ punctures with coefficients of rank one over the Eisenstein field and with the $z$ braid omitted. These upper bounds concern both types of elliptic quotient, since a quotient of the opposite differential character supplies a class of the desired character by pulling back the conjugate differential instead.

For $T$ equal to 21120 or 20021 the explicit output gives at most one nonzero contribution for each choice of $R$, and that one is for 22222 with holomorphic dimension one. For 22222 itself the same holds unless $R$ is 01202.

For $T=01121$ take $T=P_h(u)/(u-r)$. The case 21101 follows by negating $r$. The terms with $j=1,2$ have holomorphic bound zero. At $j=0$ we have a cyclic genus-three curve with involution
\[
                  (u,Q)\longmapsto (h/u,-rQ/u).
\]
It has one fixed point above $r$ and three above $-r$, hence elliptic quotient. The invariant and anti-invariant parts are stable under the deck action, which has zero invariant subspace on the original Jacobian because the base is rational. The elliptic quotient is thus equianharmonic. The two-dimensional complementary part has no equianharmonic quotient. Indeed if it did, the sum of all such factors would be stable under the deck action. A remaining elliptic factor would have to be equianharmonic as well by absence of invariants. But isogeny of the full Jacobian to a constant abelian variety would imply constancy of the polarized Jacobian and hence of the curve by Torelli. Finite subgroups of a constant abelian variety in characteristic zero and homomorphisms of constant abelian varieties are constant. A constant genus-three curve has finite automorphism group, so has only finitely many possible branch configurations for cyclic trigonal maps, whereas the four among the five branch points coming from $0,1,h,\infty$ have varying cross ratio. This proves the required rank bound.

## 3. The two exceptional strings

Put $T_0=P_h(u)(u^2-h)$, with string 11111. For 22222 and $R=01202$ we have $T=T_0^{-1}$ modulo cubes. The $j=0$ finite-monodromy bound is two. It is entirely accounted for by the two maps from $Q_0^3=T_0$ with
\[
                v_1=-\frac{u(u-h)}{h(u-1)},\qquad
                v_2=-\frac{u(u-1)}{u-h}.
\]
Indeed $v_i(v_i-1)$ is $T_0$ divided by $h^2(u-1)^3$ and by $(u-h)^3$ respectively. Their differential pullbacks are proportional to $(u^2-2u+h)du/Q_0^2$ and $(u^2-2hu+h)du/Q_0^2$, hence independent. These have the opposite character to the one needed for $Q=1/Q_0$. Their conjugate differentials already fill the finite-monodromy bound for that character, so there is no holomorphic contribution of the required character.

For $j=1,2$ the holomorphic dimensions are each one, giving total rank at most two. There is another ramified Kummer class independent of $[T]$. Indeed the 21020 string gives the same class over $L$ as $T$, and is represented by $1/(t^2(t^2-1))$ with $t=u/r$. Set
\[
      v=\left(\frac{t-1}{t+1}\right)^2,\qquad
                v(v-1)t^2(t^2-1)=-4\frac{t^3(t-1)^3}{(t+1)^3}.
\]
This gives a point of $w^3=T^{-1}v(v-1)$, with $v$-Kummer evaluation $[v]+[T]$ from the leading term at infinity. The residues of $[v]$ at $\pm r$ are opposite and nonzero, those of $[T]$ equal and nonzero. Hence the unramified part has dimension at most one, as needed.

Finally take $T=T_0$. The sole nonzero Picard bound is two in the unshifted sector. The two divisor classes in §3 of fano-scalar-monodromy.md have opposite residues at $\pm r$, spanning a two-space at $r$, independently of the choice of $R$. In detail, in the reordered coordinates the two ratios $(z-h)/(z-1),z$ have evaluations $(\kappa,\kappa)$ and $(-\kappa,\kappa)$ with $\kappa=[(u-r)/(u+r)]$. The third testing ratio $(z-1)(z-h)/z$ has zero class on both divisors by evaluating the displayed cubics $f_i$ there at $1,h,0,\infty$. Thus the opposite-residue assertion holds on the intrinsic three-dimensional testing space, even when the original pair partition differs from the reordered one. All branch torsion gives equal residues for the two places, since the only term away from the four labels involves $T_0$ itself. These two free classes and the three first-kernel classes therefore span modulo $\lambda$. Any unramified class comes from the branch torsion, already excluded. In the original partition one need only test the two specified axes to reach the same conclusion. This proves the proposition.
