# A rank restriction including the two-letter correction

This extends C18/middle-rank.md (1)–(2) to the correction of C14/fifth.md. It concerns the linear strategy of putting every surviving fourth or fifth tester into the original scalar odd span. It does not say that a test outside this span is arithmetically nonzero.

## 1. Data and statement

Use the hypotheses 1–3 of C18/middle-rank.md with $s=y(I)/\tau(I)=r-d,\ d=b(I)/\tau(I)$. For a two-letter local row over $l gy$, take the specified scalar second $l Z$ as reference. Assume the coupled comparison of C14/fifth.md §4 and C15/fifth-terminal.md §4. In full, for
$$
     X=(\lambda m,\; l gy+\lambda(f\delta+g(l Z+\varepsilon))),\qquad
     \delta=A\alpha+B\beta,\quad \varepsilon=C\alpha+D\beta ,
$$
the coupled condition is
$$
      m=(l k-A-Br)\tau,\qquad k=r^2-d^2.                       \tag{1}
$$
The coefficient $l$ appears by linearity, and $\varepsilon$ costs no first middle on these sites. Use (1) only at places where it holds, with the analogous restriction to a coefficient on $\tau$ if working after projection modulo a local pure middle. Suppose $1,r,s,k$ are linearly independent on this list. This occurs in particular if the three rows $d=0,\ r=0,1,-1$ and one row $d\ne0$ occur. Independence follows on the first three rows from interpolation of the polynomial $A+(B+C)r+Dr^2$, then on the last row from $s-r\ne0$.

Let $\mathcal C$ be the space of global Selmer two-letter rows of this shape, modulo $\lambda t_e,\lambda G_\alpha$, with
$$
              t_e=(\sigma,-f\alpha),\quad \sigma=\tau+\rho,\qquad
              G_\alpha=(0,g\alpha).
$$
Here $l$ is a scalar parameter accounting for a change of the ordered odd point in the prescribed comparison. We fix the representatives of the lower letters, using differences over the fixed lift $Z$. Equivalently one can work with the vector space of correction parameters satisfying the indicated local linear tests. Assume the same direct site as C18, with $\alpha=\beta=0$, $\rho\ne0$ unramified, $\tau$ ramified and pure first middle $\langle\sigma\rangle$, unless $\rho=0$ globally. At the active site $\alpha=\rho=\tau=y=0,\ \beta\ne0$, the pure first row $g\beta$ with zero middle is excluded.

Then the middle map on $\mathcal C$
$$
 \pi(X)=[m]\quad\bmod\langle\tau,y,\sigma\rangle
$$
is injective. In fact if $m=M\tau+Ny+P\sigma$, (1) implies $l=B=N=0,\ M+P=-A$. Add $A\lambda t_e$ to remove the first $\alpha$ in $\delta$, and subtract $C\lambda G_\alpha$ to remove the one in $\varepsilon$. The resulting middle is $(P+A)\rho$ and the plane correction is $Dg\beta$. The direct site forces this middle to be globally zero, and the active site now forces $D=0$. The proof also applies when there are additional restrictions on the corrections.

## 2. Accounting for the active correction

Write $\mathcal L=\ker(D:\mathcal C\to\mathbf F_3)$. Suppose the strategy must correct an arbitrary last scalar $g\beta$ at the one active site, and $g\beta$ is locally pure away from it. If it can do so by the stipulated changes, then $D$ is surjective. Indeed subtract two solutions with a unit change of this discrepancy and identical lower data, using the fixed $Z$. Include the corresponding $g\beta$ in their difference at the last letter globally, which preserves membership away from the active place by purity and gives membership there by the matching equation. The resulting correction has $D\ne0$. After the active discrepancy has been fixed, any still available change belongs to $\mathcal L$. The same implication can instead be imposed directly as an assumption about the correction space.

Take a finite vector space $\mathcal W$ of testers containing $\mathcal C$ with its indicated middle map, or any quotient in which this map still descends. It can include ordinary first rows times $\lambda$ and a second lift over $gy$. For any linear map $c:\mathcal L\to\mathcal W^*$, define $\mathcal R=\bigcap_{u\in\mathcal L}\ker c(u)$. Then
$$
 \dim\pi(\mathcal R)
     \ \ge\ \dim\pi(\mathcal W)-\dim\mathcal L
     \ \ge\ \dim\mathcal C-\dim\mathcal L=1.                    \tag{2}
$$
In particular a larger space of independent middle corrections on its own does not put all remaining testers into $\langle\tau,y,\sigma\rangle$, even with the free two-letter shift. This conclusion requires the full rank condition. In the three-slope case with one missing zero-$d$ slope the fifth calculation may instead have $k\in\langle1,r,s\rangle$, which removes the first step of the proof.

The dimension calculation is independent of the alternating signs and any degeneracy of the variation matrix. It does assume a common tester space as in (2), and that the full active displacement has to be possible in the same graph. Prescribing the active displacement earlier, using an additional genuine scalar point, using a further independent kind of shift, or evaluating one mixed test by another argument are all outside this obstruction. The surviving tester in (2) is a statement about the middle projection. No independence of actual scalar secondary values is claimed.
