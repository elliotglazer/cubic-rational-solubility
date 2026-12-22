# An exploratory comparison for extra odd surface classes

This note concerns the search for odd-degree alternatives to the valuation-one profiles of C09/additive.tex. It is separate from that paper. I isolate an algebraic obstruction, then give a pre-norm movement lemma under explicit restrictions. The extra comparison through the ordered point and the needed support restrictions for all profiles are **not** supplied by this argument.

## 1. Why minimizing the primary radical alone does not suffice

Use the notation $f,g,J,Y$ of C09/wild.tex V2 and the three-layer projected cocycle of C16/c16additive.tex. Suppose $F$ has acquired an even number $j>0$ of extra odd first classes, and one has made their primary matrix nonsingular. The same evenness argument gives $\lambda G_F=0$. It no longer gives $G_F^-=0$, since the $j$ extras can represent a nonsingular length-one defect. Even the fact that the two-layer images from the original fivefold miss all these extras does not alone suffice.

For example take $G_F^-=\mathbf F_3^2$ with $\lambda=0$ and $G_F^+=0$. On $J$ take $G^\circ=(\mathbf Z/9)^2$ and $G^\chi=(\mathbf Z/3)^2$, with $\lambda$ reduction from the former to the latter and minus three times inclusion back. Use the perfect alternating determinant pairings divided by the respective moduli, declaring the two signs orthogonal. Then $\lambda^2=-3$ and $\lambda^\dagger=-\lambda$. Let $f$ from $G^\circ$ to $G_F^-$ be reduction and $g$ from $G_F^-$ to $G^\circ$ minus three times inclusion. Put both maps zero on the other signs. We have $f^\dagger=-g,\ gf=fg=\lambda^2$ on the respective groups and both maps commute with $\lambda$. Nevertheless $fG^\circ[\lambda^2]=0$ while $gG_F^-=\lambda^2G^\circ\ne0$. A nonzero element of the latter space admits a two-layer preimage in $G^\chi$ pairing trivially with $G^\chi[\lambda]\cap\lambda G^\circ=0$. Thus V11's opposite-primary calculation alone cannot bypass the $F$ summand of the terminal comparison. This is an example in the finite-group formalism only.

## 2. Variation of the primary matrix

Suppose the old additive and odd spaces are those of a zero-projection profile except for $j$ extra odd surface pairs $\gamma_i=x_i t+y_i e$. Require all $2j$ scalar coordinates to be independent modulo $\tau,d,L$ and all other retained odd coordinates. The row of $dt$ is zero by the actual two-layer projection $fX_2$. We can prescribe the alternating matrix on the extras.

Use the identity construction of C09/identity.tex with $A=-I_3$, zero additive readings and all $w_i=w^0$. Give $w^0$ value one on $\tau$ and zero on the other indicated odd entries. Thus the $\gamma_i$ remain literal, with zero localizations at the three new places. For each pair take an additive primitive
$$
               \partial\kappa_{ij}=-x_i\cup x_j+y_i\cup y_j .
$$
It exists by scalar degree-two injection and local Kummer isotropy in the surface metric on split places, with degree-two vanishing at nonsplit places. On the positive group a lower continuation of $\gamma_i$ changes by $Z$ with $\partial Z=-\psi\cup\gamma_i$ in each component. Hence
$$
           -Z_t\cup x_j+Z_e\cup y_j-\psi\cup\kappa_{ij}
$$
is closed. The local frame terms at old places have zero invariant by the same local isotropy. Reciprocity gives the primary variation by the three new readings of $\kappa_{ij}$, up to the common unit.

For simultaneous control change only the first Frobenius by commutators of elements of $N=G_{\mathcal L}$ dual to $x_i,x_j$, where $\mathcal L$ is the joint line and sign field. The independence after restriction follows from the hypotheses since only $d$ is lost in that sign. A commutator changes the corresponding reading by a unit with all other chosen readings unchanged. It is invisible in the entire old elementary quotient on $N$ used for the scalar and tensor columns. Include the extra finite support before choosing the primes. The additive $\theta$ entries are unchanged since their same-sign primitives are additive on $N$ and the three old Frobenius functionals sum to zero there. In the inactive profile this prescription can be made within the last three-prime change for $x$ of C09/negative-secondary.tex, by requiring the odd coordinates to have zero readings there. The extra commutators use only the first Frobenius and do not affect the primary $R(F_2)$ or the second-moment freedom in that proof. This establishes the primary assertion under the stated independence hypothesis.

## 3. A third-letter variation formula

Write $\alpha=\tau-d,\ \alpha'=\alpha+\psi$, and use $Y_2=(-\theta,a)$ on the second elliptic in the profile $s=0$, with $\partial a=\alpha\cup\theta$. On a scalar change retaining the full old data up to tensor coboundaries put
$$
 a'=a+b,\qquad b=q-\psi\theta,\quad
         \partial q=-\theta\cup\psi,\quad \partial b=\psi\cup\theta .
$$
Here $\psi\theta$ is a pointwise product. Let $R,R'$ be global absolute third continuations of these two layers. As in the previous scalar computations the common carry and the common cyclotomic digit cancel, giving
$$
 \begin{split}
 z&=R'-R,\qquad h=-a-\alpha\theta,\\
 \partial z&=-\alpha\cup b-\psi\cup(a+b)
                      +(\alpha\psi+\psi^2/2)\cup\theta ,\\
 \partial h&=\theta\cup\alpha,\qquad
 \partial(z-\alpha b)=b\cup\alpha+\psi\cup h-\psi\cup b
                                     +(\psi^2/2)\cup\theta .
 \end{split}
$$
The last equation follows by expanding
$\partial(\alpha b)=-\alpha\cup b-b\cup\alpha+(\alpha\psi)\cup\theta+\psi\cup(\alpha\theta)$.

Let $y$ be the $e$ entry of one of the held odd pairs. We impose the additional hypotheses
$$
   [\alpha\cup y]=[\theta\cup y]=0\quad\text{everywhere locally},
 \qquad
   [h\cup y]=0\quad\text{wherever }\theta=0.
$$
The last cup uses a local character $h$ at those places. These hold, for example, if $y=0$ at all old places with $d\ne0$ or $\theta\ne0$, the other original support of $y$ uses $X_2=0$ and trivial scalar, and elsewhere only unramified conditions or common scalar graphs occur. Choose
$$
  \partial M=\alpha\cup y,\qquad
  \partial H=\theta\cup y,\qquad
  \partial V=h\cup y+\theta\cup M .
$$
The first two follow from local vanishing. For the third, the right side is closed and its class vanishes after restriction to the cyclic extension killing $\theta$ over the positive field. At a nonsplit local extension where $\theta$ is nonzero the degree is three and the local invariant disappears. If $\theta$ is already zero use the last local hypothesis. The relative cyclic Brauer group thus writes the class as $\theta\cup m$. Projection to the proper sign and subtraction of the additive character $m$ from $M$ give $V$. This is the same descent by index two as V9.

In the construction below there is a primitive
$$
                        \partial V'=b\cup y+\psi\cup H .
$$
Then the following scalar two-cochain is globally closed:
$$
 \mathcal C=(z-\alpha b)\cup y+b\cup M+\psi\cup V+
                         (\psi^2/2)\cup H-\psi\cup V' .
$$
In fact the derivative of the first three terms is precisely
$-\psi\cup b\cup y+(\psi^2/2)\cup\theta\cup y$. The last two terms cancel this, using $\partial(\psi^2/2)=-\psi\cup\psi$. The sign of $\mathcal C$ is odd as required for a scalar invariant.

At an old site use the frame $1-\lambda c+\lambda^2 c^2/2$. There $\psi=0,\ b=c\theta$ on positive elements, and the local third continuation changes by $-ca-c^2\theta/2$, up to any additional local correction explicitly pairing trivially with $y$. Thus $\mathcal C$ has the same local invariant as
$$
               (z+ca+c^2\theta/2)\cup y.
$$
Indeed the difference is $c\partial V-(c^2/2)\partial H$. For the tensor changes the lower coboundary on the $y$ basis of $J$ contributes only a multiple of $\alpha\cup y$ on the second elliptic. The $b+b^*,z$ basis vectors can be lifted with zero effect on that projection through this precision, up to a final coboundary. At new places take $\theta=y=H=0$. The term $b\cup M$ has zero invariant since both entries are unramified there, and only $\psi\cup(V-V')$ remains. In particular, controlling the latter sum controls the displacement of the signed global-minus-local third-letter sum against $y$. This calculation does not assign an invariant to a nonclosed product in isolation.

## 4. Obtaining the adjustable higher readings

Here are details for the simultaneous variation over a finite independent list of such $y$'s. In this paragraph use only the three-prime construction preceding the ordered norm. A dummy identity change with $A=-I_3$, zero old additive readings, zero on the held odd entries except $\tau$, and the tensor targets of C22/three-prime.tex provides a prior split graph site $w$ where all the relaxed additive classes and the held odd $y$'s vanish and the new $\tau$ has residue one. The new $X_2$ is zero there. Take $H$ for each $y$ before inserting this dummy block so $H$ is unramified there. Its equation depends just on the retained $\theta,y$. Choose $M,V$ on the scalar after this insertion. Enlarge the finite supports, using unramified conditions at any added good sites. The auxiliary site $w$ lies outside the initial recording set.

In the next identity change use the same upstairs functional $F_i$ at each of the three new places, given by a fixed oriented inertia at $w$. On the old elementary characters this has additive value zero and odd value one on $\tau$ and zero on the other required entries, including $y$. It kills $\Delta$ by the dummy tensor target. Take identical upstairs local tuples $h_i$, unramified and supported at a single place over $w$, representing the functional with the fixed cup orientation. Their sum is zero. To obtain the additive scalar sources $X_i$ in C22/three-prime.tex, allow arbitrary old values on the initial recording set, but impose the earlier scalar graphs outside that set, including at $w$. Choose $w^0$ on the recording set representing the inertia functional on the old relaxed odd classes. Such a vector exists by injectivity of their localization. Its evaluations are one on $\tau$ and zero on all the held odd rows. The induced additive corestriction of the column can be corrected by an old additive character to have this recording tuple and to satisfy all earlier graphs. Indeed, with graph values left free in these local lines, Poitou–Tate tests the correction exactly against the old odd characters satisfying the earlier graphs. On those tests the new residue reads the prescribed functional by construction, with the compensating orientation in the old cup. The old correction is fixed before choosing the candidate. In particular the corrected value at $w$ is allowed to be a multiple of the ramified old graph there. The column sums of the response matrix are still $-\tau(F_i)=-1$ by reciprocity against $\psi$, which vanishes at all old sites. Prescribing off-diagonal zero gives $A=-I_3$. The new additive graph equation forces every new residue zero, and the transpose equation against the corrected sources proves odd injectivity. Earlier graph terms in the latter comparison vanish by local orthogonality. Thus both first images persist.

Let $\Gamma=\operatorname{Gal}(\mathcal L/k)$. On $N$ write the scalar columns as $a_i$, residue one at $\nu_i$, with the above localizations $h_i$ over the old set. Write $a_\Sigma=\sum_i a_i$ and use the change $U=\operatorname{cor}(a_\Sigma\otimes r)$. The two coordinates $(\psi,q)$ have action $\chi(g)\begin{psmallmatrix}1&0\\\theta_g&1\end{psmallmatrix}$. The column $(H,y)$ is a cocycle for the dual action with scalar output in $\mathbf F_3$. Their contracted cup is precisely $\psi\cup H+b\cup y$. For each $i,g$ choose upstairs primitives
$$
       \partial P_i=a_i\cup H,\qquad
       \partial Q_{gi}=(g a_i)\cup y .
$$
All right sides are locally trivial. At the old places the only possible nonzero scalar is unramified at $w$, where $H$ is unramified and $y=0$. At the new places $y,H$ vanish on the whole local group by the Frobenius prescriptions and the conjugation law
$$
                    gH=\chi(g)(H+\theta_g y)\quad\text{on }N.
$$
Elsewhere use unramifiedness. The upstairs class group condition gives the requisite degree-two injection, with support enlarged initially as necessary. For each candidate the choices can be made without dependence on the other candidates.

Take $V'=\sum_i\operatorname{cor}P_i$ up to a term linear in the scalar columns. To check this at cochain level, let $\widetilde a$ be the induced cocycle for the permutation module on cosets of $N$ lifting $a_\Sigma$ by the usual coset section. The map sending a coset $g$ to $gr$ gives the displayed $(\psi,q)$ by transfer. The dual applied to $(H,y)$ is a permutation-module cocycle whose identity entry on restriction to $N$ is $H$. It differs from the induced lift of $H$ by a fixed coboundary. The contracted cup of the two induced lifts is exactly the corestriction of the cup, by the coset formula. The extra coboundary changes its primitive by a fixed linear evaluation of $\widetilde a$. On $N$ this correction is a fixed linear combination of the $g a_i$. Its fresh readings are therefore among the ordinary diagonal and edge data.

For the remaining terms use the scalar projection formula on the sum over new places. Up to the common invariant sign the contribution of the corestrictions to $\sum\psi\cup V'$ is the sum over $i,j,g$ of
$$
           \chi(g)\sum_{\rm new}\inv((g a_i)\cup P_j)
$$
upstairs. For $i\ne j$ group the term $i,j,g$ with $j,i,g^{-1}$. Put
$$
                   P_{gi}=\chi(g)gP_i-\theta_g Q_{gi} .
$$
Then $\partial P_{gi}=(g a_i)\cup H$. The two-cochain
$$
    (g a_i)\cup P_j-P_{gi}\cup a_j+(g a_i)\cup(H a_j)
$$
is closed by expansion. At the fresh sites $H=0$, hence the last term is zero and the second can be interchanged by graded commutativity. At the old places the entire expression is fixed by the old local cochains of the two candidates. More precisely only places with the common unramified scalar columns above $w$ matter. One may fix $P_i,Q_{gi}$ there modulo their unramified primitives and the finitely many local characters. These are finite colors. In the term with $g^{-1}$, transport by $g$ multiplies the invariant by $\chi(g)$ in the upstairs scalar convention. Reciprocity on the displayed two-cochain therefore leaves, modulo those fixed colors,
$$
              \chi(g)\theta_g
                   \sum_{\rm new}\inv(a_j\cup Q_{gi}).
$$
For $j$ later than $i$ the only varying high reading here is $Q_{gi}(F_{\nu_j})$, up to the tame unit. Its value at $g\nu_i$ involves the fixed inertia of $Q_{gi}$ and the already prescribed ordinary reverse symbol for $a_j$. Other terms are unramified. For $g$ with $\theta_g\ne0$, change the future Frobenius by a commutator of the oriented inertia at $g\nu_i$ and a positive element of $N$ dual to the chosen $y$'s. The differential of $Q_{gi}$ shows the corresponding reading changes by a unit. On the other earlier columns the same commutator has zero effect by disjoint inertia. It preserves all ordinary edge symbols and old data, since every fixed old datum is unramified at $g\nu_i$. Thus the high readings are independent of the ordinary edge prescriptions and independently adjustable for the held $y$'s. The independence of the $y$'s on $N$ is part of the hypothesis.

The diagonal terms $i=j$, the lift corrections, and the old cochains just mentioned require only finitely many colors per candidate. First prescribe the forward arrays with all ordinary and high symbols by Chebotarev and the finite-pool argument of C22/three-prime.tex. Freeze the colors, solve the ordinary equations, then solve the independent higher equations on one edge. The unramified $V$ readings can be prescribed identically by the common Frobenius choice. This gives the third-letter variation just computed.

### Remaining limits

The terminal ordered transfer and existence of the restricted supports for the odd surface entries in the general odd-degree profile are further requirements. In particular this note does not replace the existing even-degree proof.
