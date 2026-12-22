# Reducing the dependent fourth test by a rational-function character

Use C29/generic.md in its indicated frame $\lambda=\zeta^2-\zeta$, C29/four.md §5 and the normalized matrix of C23/triple.md §§1–2. Work over the sign field $K=\mathbf Q(\zeta)$, with additive notation for cube classes, before any auxiliary extension. Assume $b=0$ globally, $\beta|_3=0$, the marked local comparisons at tame ramified $\alpha$, and that no tame toric place with $\beta\ne0$ has $\psi(I)\ne0$. Assume the deep chart $u,s\equiv1\bmod(\zeta-\zeta^2)^4$ at three. The formula below reduces the residual test to the third character at three, a sum with the constant $[3]$ at triple collisions, and evaluations at an explicit exceptional set of the label chart. It does not show the sum vanishes.

Put $w_0=[3]$, and use local normalized coordinates
$$
             H=[(u-s)/(us-1)],\qquad
             \xi=R_{3,fg},\quad \phi=R_{3,eg}.
$$
Then $H$ is additive because $\bar u=1/u$, $\xi$ is an odd **global character** by $d\xi=\alpha\cup b=0$, and $d\phi=\alpha\cup\beta$. The equalities below compare invariants on $K$, so the same common factor $1/2$ is needed on returning to the rational ground field.

## 1. The tame coupled sites

At a ramification of $\alpha$, write $s\equiv\zeta^k,\ u\equiv\zeta^j$ as in C29/characters.md §2. The inertia formula for $b$ and $b=0$ give $k=0$. The marked comparison gives $\psi=0$ on the whole local group: on inertia use C29/four.md §3 and on Frobenius killing $\alpha$ use C29/tame.md. But
$$
                 \psi=[3s(s+1)A_0],\qquad
                 A_0=(u-s)(us-1)/(s(u^2-u+1))
$$
also gives $\psi=-w_0$ there. For $j\ne0$, the residue of $A_0$ is $3/2$, so $3s(s+1)A_0\equiv9$. For $j=0$, write $D_i=[u-\zeta^i s], E_i=[us-\zeta^i]$ as in C29. Then $D_1+D_2=E_1+E_2=[3]$ and $d+e'=2S=[4]$. Thus $[A_0]=D_0+E_0=[4/9]$ and $\psi=[8/3]$, again $-w_0$. These are split primes and are odd as in that reference. In particular **3 is a local cube at every tame ramification of $\alpha$**.

Also $H=0$ for $j\ne0$ and $H=\alpha$ for $j=0$, using $d-e'=\alpha$. At a Frobenius killing $\alpha$ the entire normalized third $g$ column is zero by C29/tame.md, so $\xi$ is proportional to $\alpha$ and $\operatorname{inv}(\xi\cup H)=0$.

## 2. The toric sites

Write $m=v(u),n=v(s)$. These are the sites with $mn\ne0$, as in C23/triple.md §1. Put $e_*=-\mathrm{sgn}(m), f_*=-\mathrm{sgn}(n)$ in $\mathbf F_3$. The following identity holds for **full local characters**, even in the tie case:
$$
                     H=e_* f_*(\psi-w_0).                      \tag{1}
$$
In fact $\psi-w_0=[(s+1)(u-s)(us-1)/(u^2-u+1)]$. For $m,n>0$ its difference from $H$ is a principal unit up to sign, since the factor $(us-1)^2(s+1)/(u^2-u+1)$ reduces to one. For $m>0,n<0$ its sum with $H$ is the class of $(u-s)^2(s+1)/(u^2-u+1)$, a principal unit times $s^3$. Replacing $u$ by $u^{-1}$ fixes $\psi$ and negates $H$, proving (1) in all cases.

At a toric site under consideration $\alpha=\rho=0$ by preservation of the isotropic image of inertia. If $\psi(I)=0$, all the third entries on inertia are zero, by the rank-one assertion of C23/triple.md. Both $\phi\cup\psi$ and $\xi\cup H$ have zero invariant. If $\psi(I)\ne0$, the hypotheses give $\beta=0$, and C23/triple.md §2 gives
$$
               e_*\phi+f_*\xi+\psi=-b_3,\qquad b_3=-w_0 .
$$
Here $b_3$ is the reference scalar third digit. Its sign can be checked at the prime over seven with $\zeta\mapsto2$. Then $\lambda\mapsto2$, the Frobenius $(-1-3\lambda)/2$ has vanishing differential and gives $b_3=1/2=-1\bmod3$, whereas $3^{(7-1)/3}\equiv\zeta$. The fact that the two characters are proportional is C29/wild.md §1. The same sign also follows at the deep chart from $\psi=b_3$ and C29/generic.md (2).

Substitution of (1) into the toric eigenvalue identity yields $\phi=-e_*f_*\xi-f_*H$. Consequently
$$
       \boxed{\operatorname{inv}(\phi\cup\psi)
             =-\operatorname{inv}(\xi\cup H)
                +e_*\operatorname{inv}(\psi\cup w_0).}           \tag{2}
$$
Indeed $\psi=e_*f_*H+w_0$, and $\phi(I)=e_*\psi(I)$ when the last factor is unramified. The second term involves no matrix reading.

One can compute its ramified coefficient without $\phi$. At $mn\ne0$,
$$
                        v(\psi)=\min(|m|,|n|)\bmod3.
$$
For instance when $m,n>0$, the product formula used in (1) gives $v(u-s)$; any excess in a tie is a multiple of three by the unramified $\alpha=S-d$. For $m>0,n<0$ the same computation gives $2n+\min(m+n,0)$, with any tie excess killed by $e'=S+\alpha$. The negative $m$ cases follow by reflection.

## 3. The other places

At a tame ramification of $\rho$, one has $\alpha=\beta=0$ locally by C14/scalar-audit.md §3. In particular $\xi$ is unramified. To see the last assertion directly, normalized inertia $R(I)-1$ has rank one by the argument of scalaraway:all, its $ee$ entry has exact depth one, the $fe$ entry depth at least two, and the $eg$ entry depth at least three since $b=0$. The minor with these entries shows that the $fg$ entry has depth at least four.

At such a place $u$ is a unit. If $v(s)\ne0$, necessarily $u\equiv-\zeta^j$ by $\rho=c-S$. Here $j=0$ by $b(I)=j\rho(I)$ up to sign. When $s$ is a unit, if $S$ has nonzero valuation modulo three, the valuations of $d,e'$ coincide with it modulo three. This again forces $u\equiv-\zeta^j,\ s\equiv-\zeta^k$. The formula for $b$ now gives $b(I)=j(c-S)(I)$. If $S$ has zero valuation modulo three, a ramification of $\rho$ requires $c$ ramified, and the same conclusion holds. Thus $u\equiv-1$ in all cases. When $s\equiv-1$, necessarily $v(u+1)>v(s+1)$: equality would make $\rho$ unramified, and the strict reverse inequality would make $d-S$ ramified. Now the product formula for $\psi$ reduces to $[(s+1)^3]$ after cancellation, and $\psi=0$. Also $H$ is unramified. This argument includes a nonunit $s$, by dividing the factors by their dominant powers of $s$.

At the remaining tame places away from the toric sites, $\alpha,\rho$ are unramified and the normalized inertia is trivial by scalaraway:all and the absence of a triple collision. Hence both $\phi,\psi$ have no inertia readings. The only contribution to $\xi\cup H$ may come from $H$ ramified. If just one of $u,s$ is a nonunit, the valuations of $u-s,us-1$ are equal. If both are units, their valuations in the $D_i,E_i$ families can be nonzero modulo three only when $S$ has nonzero valuation modulo three. Thus all remaining contributions belong to
$$
 \mathcal B=\{\,u\equiv-\zeta^j,\ s\equiv-\zeta^k,\quad
           j,k\ne0,\quad v(1+s^3)=\ell\not\equiv0\bmod3,
           \quad \alpha,\rho\text{ unramified}\,\}.
$$
Here $v(H)=jk\ell\bmod3$ because the indices are $j-k,j+k$. This finite set is a genuine qualification. Good reduction of the specialized curve alone does not annul this term. If $p=2$, the signs $+$ and $-$ in these residue congruences coincide, and the same argument still applies since cube roots of unity remain distinct.

At three, $H=\alpha$ under the stated depth hypothesis. Indeed the ratio
$(u^2+us+s^2)/(u^2s^2+us+1)$ differs from one by $-(u^2-1)(s^2-1)/(u^2s^2+us+1)$ of depth at least six, hence is a cube. The invariant of $\xi\cup\alpha$ here vanishes by global reciprocity: at tame coupled places it vanishes by §1, at toric places $\alpha=0$, and at every other place both characters are unramified or the $\alpha$ entry is zero.

## 4. The remaining sum

At each place $\alpha,\beta$ are proportional, and
$K_{\alpha\beta}=2\phi+(\alpha\beta)$ is the alternating primitive of C23/triple.md §5. The pointwise product in this formula drops out at every potentially contributing place, since $\psi=0$ at coupled ramification, $\beta=0$ at three and $\alpha=0$ at toric or $\rho$-ramified sites. The cyclic Bockstein correction vanishes as in that reference. Consequently C29/four.md (5), divided by the common unit two, equals
$$
 \operatorname{inv}_3(\phi\cup\psi)
   +\sum_{mn\ne0} e_*\operatorname{inv}(\psi\cup[3])
   +\sum_{\mathcal B}\operatorname{inv}(\xi\cup H).
$$
This uses reciprocity on the **global characters** $\xi,H$ and (2). The first term is the one studied in C23/phi.md. For the second, the weights and valuations in §2 show that the contributing ideal in the Eisenstein integers has numerator $\gcd((U),(PQ))$, where $u=U/\bar U$ in locally reduced form away from three and $s=P/Q$ in lowest terms. The denominator is its conjugate, with inverse according to the chosen cup order. In particular if every prime in this gcd of exponent prime to three splits the cube root of three, that term is zero. The last term requires new information about the unramified third reading $\xi$ at the singular label chart. This note supplies neither a cancellation of the three displayed terms nor a proof of their individual vanishing.
