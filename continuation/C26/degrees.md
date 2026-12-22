# Smaller fields in the simultaneous construction

Use all the hypotheses of pair.md and centers.md. The following refinements are independent. The first avoids an extra cubic extension for the denominator branch; the second fixes the interpolation degree.

## A closer comparison at three

In the final section of tworanks.md take $D_0=D_b=\mathbf Q_3(\pi)$ with $\pi^3=3/2$, omitting the root $r$. Let $D'$ still be its unramified quadratic extension. The same conclusions with normalized scalars $1,q$ hold over this field of degree six. The proof changes only the depth in the comparison.

Indeed $a=-1/(2(1-\pi)^3)$ has $v(a-1)=4/3$. In particular the integral depth is four, prime to three and below the critical depth, so $[q]=[a]\ne0$. The same trace-one element over $D'(\zeta)$ now has valuation $-1/9$. The proof of paper/cmaxesdeep.tex, Lemma cmaxesdeep:comparison, works with a comparison modulo $I_b$ whenever $b-\epsilon>3/4$, where $-\epsilon$ is the trace-one valuation. Indeed the averaging is into logarithmic coordinates at depth $b-\epsilon$ and division by $\lambda$ uses depth $b-\epsilon-1/2>1/4$. The kernel comparison uses the same division at depth $b-1/2$. We take $b=1$.

For $U=Y,Y/X$ in the nearby equations of cmaxesdeep use $c_0^3=1/4, w_0^4=3$, and translate the good coordinates slightly:
$$
 x=-c_0+w_0^2 x_0+\delta,\qquad
 y+(3Ux+1)/2=w_0^3 y_0,\qquad \delta=U/(2c_0).
$$
Writing $A=-c_0+w_0^2x_0$, the difference of the two right sides before division by $w_0^6$ is
$$
 (A+\delta)^3+(3U(A+\delta)+1)^2/4-(A^3+1/4).
$$
Its terms linear in $U$ sum to $3UA(A+c_0)/(2c_0)$, with coefficient valuations at least $1+4/3+1/2$. Every higher term also has valuation at least this large. Thus the good equations agree to depth at least $4/3$ after division. The translation makes no change on special fibres. It respects descent to the required depth, since $X$ is locally rational and every conjugate of $\delta$ differs by a cube root of unity. The old abscissa descent multiplier is likewise a cube root of unity, so any discrepancy in the translated good coordinate is of valuation at least $4/3+1/2-1/2=4/3$. The completed ordinate still transforms by the old sign. The endomorphism and graph-quotient comparison now works modulo $I_1$ by the same rigidity argument. In particular the additional scalar descent by $q$ is covered. Finally $1-1/9>3/4$, proving the comparison and the assertion.

Thus the denominator construction of pair.md may always use $d=8$, and the field for the corresponding two odd ranks in tworanks.md may also have degree eight. The admissible local pair there still uses $3/2=\pi^3$ and $-1/2$ of class $[q]$.

## Fixed interpolation degree

The polynomial specialization in pair.md can use **degree eight**, yielding $[k:\mathbf Q]=16d$, with $d=8$ or $20$, even with all the conclusions of centers.md. In particular the total degree is at most 320 and still prime to three. The fixed degree does not restrict disjointness from a prescribed finite extension.

Use the same degree-nine polynomial $g$. At each prescribed finite place choose the local degree-eight polynomial as in pair.md with these modifications.

* At the completion furnishing the one odd mixed pair use **one** root near the special input and seven roots near a second input giving two identical classes. In the numerator case the second pair can be two trivial classes since the lines split over the local cyclotomic field. In the denominator case the second pair may have both classes $[q]$, using $X=0,bY^3=q$ and perturbing. At other old places the ordinary repetitions give even sums. The affine line interpolates the two needed input vectors at zero and one locally by the same invertible two-point interpolation used at the optional place. Approximation to the Eckardt center preserves both choices.
* At the optional place in the search using order two, take one root close to the order-two input, the other seven near the unit input. In the other search take all eight near the unit input. The local norm quotient in pair.md §5 now has valuation two. This preserves the designated Frobenius sign and changes the distinguished parity by one, as required.
* At any desired active pole and at the additional cyclotomic place at three, the irreducible degree-eight prescription of pair.md §7 may be used. Choose the additional Eisenstein prime unramified in the prescribed Galois data. This gives disjointness of the interpolation field by total ramification, regardless of its degree. Retain the extra prime of ramification for the last quadratic extension, chosen split in those data.

For degree eight the evaluation map to the degree-nine root field is a linear isomorphism already in degrees zero through eight. Thus the unique power-basis representative of the ray generator gives the desired polynomial directly, with local coefficients as close as required by continuity of the inverse. Its leading coefficient is nonzero since it is near one at the prescribed places, and it is integral outside them by the same discriminant exclusions. No adjustment by a polynomial multiple or approximation at infinity is needed since the working field is totally imaginary. The homogeneous resultant and primitivity arguments still apply: vanishing of an output at the specialized root is impossible because $g$ is irreducible of larger degree. The remaining open nonvanishings in pair.md, including the discriminant of the residual quadratic, also follow from their local prescriptions. This proves the fixed-degree assertion.
