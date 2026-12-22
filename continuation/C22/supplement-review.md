# Ordered and negative comparisons in the all-valuation supplement

Scope. I checked the cochain argument in Section 13 of C09/review-272d1b.tex, SHA-256 272d1b539fc717a253265299fbcfef57a78e53edf42435b983ba773a5249a217, against Sections 5, 11, 12, 14, 15 and the negative references of V2, V6, V10. The valuation-two reference is C09/wild.tex, digest prefix 6a19e278f649. I used the stated local Kummer profiles, primitive injections and one ordered prime construction. This is an algebraic audit, conditional on those inputs and on the stated finiteness when passing to finite groups.

One correction to the frozen source. Just after the displayed equation with label wildext:localD, at $\psi=P=0$, the text has $B'=0$. In fact $u=-\mu+d^2,\ \tau=-d$ give
$$
      B_\tau=(-\mu-d^2,-d),\qquad
      B'=B=(-\mu,0),\qquad B_*=(\mu-d^2,-d).
$$
Only its second coordinate vanishes in general. Its first entry supplies $V_y\cup\mu$ in the displayed equation, which is correct. I notified C03 and C09.

## 1. The global equations and the supplementary sites

On the positive group the dual action on the pair of pairs $(a,c,b,h)$ is
$$
  g(a,c,b,h)=(a-d_gc-\theta_gb+d_g\theta_gh,\
                     c-\theta_gh,\ b-d_gh,\ h).
$$
For $a_*=j+Z_1+d(x-r_0)$, use the pointwise product rule
$$
 \partial(d(x-r_0))
   =-d\cup(x-r_0)-(x-r_0)\cup d
           +d^2\cup\theta+d\cup(d\theta)-(d\theta)\cup d-\theta\cup d^2 .
$$
Adding $\partial j,\partial Z_1$ from the reference gives
$d\cup(Z_2-r_0)+(r_0-x-m)\cup d-\theta\cup d^2$.
Here $r_0-x-m=d\theta$. This and
$\partial(Z_2-r_0)=-\theta\cup d$ check the claimed dual cocycle $\mathcal D$.
As $\partial U$ has only last coordinate $-d\cup r_0$, the differential of $U\cup\mathcal D$ is $d\cup r_0\cup d$, exactly $\partial V$. The opposite reference error in $Q\cup B'$ has primitive $J_1$, since its differential is $-d\cup r_0\cup\psi$. Thus the global cochain used for $D_w$ is closed.

At an auxiliary split place with $d=\theta=0$, a center with zero $h$ coordinate gives $u'=-p\psi,\ x'=-p_y\psi,\ j'=-p_z\psi-pm$. The extra $L$ entry of the $b^*$ action affects only the dropped $b$ direction. As $P=-\mu-u'$,
$$
     x\cup u'-pm\cup\psi
              =(x+m)\cup u'=r_0\cup u'\sim-r_0\cup P
$$
by unramifiedness of $\mu,r_0$. Including the $-r_0\cup P$ from $-J_1$ gives $-P\cup r_0$ in cohomology. This is the sign required for $U\cup\mathcal D$. These places therefore need no adjustment regardless of their number.

## 2. The tame sum

At negative ramification put $c_2=t d,\ V_y=r_0-c_2,\ \partial V_z=-t\,d\cup d$. Transport of $(-d^2,-d)$ gives the $+(dV_y)\cup d$ correction in $D_w$. In the twisted Weil cup the change of the second elliptic input is $\lambda c_2+\lambda^2u_2$. The first coefficient of the transported conjugate of the first elliptic input is $-u_h+d_gd_h$. This supplies
$$
       u_2\cup d+c_2\cup(\mu-d^2)+(dc_2)\cup d .
$$
Changing the correcting primitive adds $d\cup V_z+d\cup(d(V_y-r_0))$. With the torsion value $u_2=t(\mu-d^2)$ the total change is $t\,d\cup d^2+d\cup V_z$ modulo coboundaries. In $D_w$ the $r_0$ terms cancel by $\partial(d^2r_0)$ and the skew commutation of $\mu,r_0$, leaving
$$
       \mu\cup c_2+t(d\cup d^2-d^2\cup d)+V_z\cup d .
$$
The identity
$\partial(dV_z)=-d\cup V_z-V_z\cup d-t(d^2\cup d+d\cup d^2)$
therefore gives the sum $\mu\cup c_2+t(d\cup d^2+d^2\cup d)$.
For the centered lift $\widetilde d$, the cross term in parentheses is the negative of $\partial\widetilde d/3$. A lift to $\mu_9$ has scalar action $1-6\mu$, so this carry is $2\mu\cup d$ in cohomology. We obtain $-\mu\cup c_2\sim\mu\cup r_0$, as asserted.

When $d=0$ and the scalar is unchanged the same $D_w$ computation leaves $\mu\cup c_2$, zero for the specified unramified $c_2$. At a toric place the ratio of eigenvalues on the saturated line and its quotient is $1-2k\lambda^2\theta$, confirming $k\theta=-\mu$ in the Frobenius convention there. At $d=\theta=0$ with zero mark and arbitrary new scalar, substitution gives $r_0\cup\mu\sim-\mu\cup r_0$, zero by the two shortened surface torsions and the actual scalar point. The valuation-one nontrivial wild term is as in Section 14. In particular the first displayed expression there reduces to wildext:wildfirst by $\partial(\psi j)=-\psi\cup j-j\cup\psi-(\psi\theta)\cup\mu-\theta\cup(\psi\mu)$ and the two shortened elliptic cups. The residual contributions then use the two first Kummers of that section as in C22/inactive.md Section 4.

The local $j_0$ shift at one negative tame ramification changes these two global sums by opposite invariants, since they receive respectively $j_0\cup d$ and $d\cup j_0$. One can select this shift before interpolation because all remaining local terms are independent of the later scalar choices. This argument uses no nonzero cyclotomic digit.

## 3. Ordered transport of the twisted invariant

For the actual norm use $b_0=(d^2,d)$, a cocycle since $\partial d^2=d\cup d$ in characteristic three. The primitive $\partial Z_0=\theta\cup b_0$ is available with old support by the strict injection for the dual of the ordered pair. Indeed if the positive restriction of $d$ is trivial, that of the right side is zero, and trace descends it. Otherwise only the second-coordinate obstruction occurs, the class of $\theta\cup d$, zero by elliptic duality. On the positive subgroup over the cubic field both entries of $Z_0$ are characters, so including them in the lower quotient of Section 5 preserves exponent three there.

As $\partial_AQ=-\theta\cup C$ now, the two-cochain
$$
      \mathcal R=Q\cup b_0-(\theta C)\cup b_0+C\cup Z_0
$$
is closed by the pointwise identity $\partial_A(\theta C)=-\theta\cup C-C\cup\theta$. At an old place take $C=\partial c$. The full tensor frame $Q=\theta\cup c$ satisfies $\theta\cup c-\theta C=c\cup\theta$ on the positive group, giving $\mathcal R=\partial(c\cup Z_0)$. Lifting a local odd coboundary into $Q$ changes this by another coboundary. An allowed last-coordinate shift $l_w$ contributes exactly $l_w\cup d$. At each of the new places $b_0=0,\ C=(\psi,0)$, so the remaining term tests the unramified first coordinate of $Z_0$. This is additive on the line kernel and zero at the old odd Frobenius by inversion and at the two splittings. In Section 5 the final correction over the positive cubic field is in the kernel of the map to this lower quotient, so it preserves these readings. Good places added only for primitive support have unramified conditions, and $Z_0$ may be taken on the original support. Thus $\sum_w\inv_w(d\cup l_w)=0$. This tests the resulting tensor, without requiring $d\in U_z$. The scalar frame preserves the twisted cup, and the lower pair coboundary changes $j$ only by $d,\theta$ multiples, harmless in that cup. Hence the zero twisted sum survives the norm, and the actual first elliptic continuation gives the required terminal vanishing on the second elliptic.

## 4. Integration notes

C22/c22restricted.tex, C22/three-prime.tex, C22/c22rigid.tex and C22/c22inactive.tex are the four supplied supplement sources. A local eleven-page build with the supplement preamble is in C22/c22check.pdf and C22/c22check.log. Cross-references to other sections in that isolated build are external. The valuation-two references were checked against C09/additive-build/wild.aux. The full supplement is assembled separately by C09. The next verification is the final assembled source after the single explanatory correction above.

The assembled C09/additive.tex version with SHA-256 prefix 48199967b66a now has the corrected explanatory value at line 3615. This resolves the only local correction I requested in this review. This statement concerns the reviewed identities, without asserting correctness of all other sections or unconditional solubility.
