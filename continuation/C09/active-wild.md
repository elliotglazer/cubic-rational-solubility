# The valuation-one wild term in the negative comparison

Use C16/equal.md §§3–6 with C24/twisted.md. This note evaluates the remaining wild invariant in the all-negative, active profile. The signs on the surface and its torsions agree with C22/inactive.md §4, whose two local Kummers are especially useful here.

At the rational wild place with $n=1$, the reference and prescribed scalar characters are $0,\psi$, respectively, with $T'=9$. Both local surface conditions on the additive sign are the same diagonal of slope $k$. Since $d=0$, the first surface torsion on $t$ shortens on the reference to the true first Kummer $(\mu,-\theta)$. Thus $\theta=-k\mu$. On the prescribed class the projection of $fX'_2$ gives $(u',\theta)$ since $s=0$. Hence $u'=-\mu=u$, and $P=0$.

Let $x,j$ be the reference lower $y,z$ letters and $x',j'$ their prescribed replacements in the initial local Kummer with $A'_1=0$. Put $a'=-x'$, so $Y'_2=(-\theta,a')$ is a true local two-layer Kummer on the second elliptic, equal here to the first. The reference point on the second elliptic is $(-\theta,a_0)$. Thus
$$
 x=a_0+m,\qquad r_0=a_0-m,\qquad
 \partial j=\partial j'=-\theta\cup\mu,\qquad
 \partial a'=\psi\cup\theta.
$$
Here $m$ is the common third digit from $t$ to $e$ on the reference surface. Since $d=0$, it is the same on both reference choices. Write $r$ for the third entry of the **negative** first elliptic torsion, and $r'_w$ for a true local continuation on the new scalar.

## The ordered comparison

Let $D_w$ denote the local value of C16/equal.md (7) after removing $2\theta\cup(r'-r'_w)$. In that identity one has
$$
 C=(\psi,0),\qquad Q=(x+a'+\psi\theta,j'-j),\qquad
 B'=(-\mu,\psi),\qquad B_*=(\mu,0).
$$
The primitive $W$ of C22/ordered-extra.md (1) is $-2(r'-r)=r'-r$ here. The $Z_1$ terms in $\mathcal I$ and $U\cup\mathcal D$ cancel, $J_1=0$, and $V=\mu\cup r_0$. The resulting expression is
$$
 D_w\sim -x\cup\mu-a'\cup\mu+(\psi\theta)\cup\mu
       +(j'-j)\cup\psi-\psi\cup j
       -\theta\cup(r'_w-r)+\mu\cup r_0.
$$
Throughout this note $\sim$ concerns a closed expression modulo local coboundaries. Individual terms may be nonclosed. By elliptic Kummer isotropy of $(-\theta,a')$ with $(-\mu,r'_w)$ and the analogous comparison on the reference,
$$
 \theta\cup r'_w\sim a'\cup\mu+(\psi\theta)\cup\mu,\qquad
 \theta\cup r\sim a_0\cup\mu .
$$
Apply also $\partial(\psi j)$. This gives
$$
 D_w\sim\mu\cup r_0-m\cup\mu+a'\cup\mu
                      +j'\cup\psi+(\psi\theta)\cup\mu
                      +\theta\cup(\psi\mu).                 \tag{1}
$$

## An auxiliary pair of first Kummers

Write $r_+=-r$ for the third entry of the positive first elliptic torsion on the reference, and $h_e$ for the third entry on the $e$-diagonal of the reference surface. As in C22/inactive.md §4, the two third off-diagonal entries are $m,-m$, the $t$ diagonal is $r_++L$, and the other second off-diagonal entry is $-\theta$. Applying the Weil cup to the two shortened surface torsions separately gives
$$
      m\cup\theta\sim-(r_++L)\cup\mu\sim h_e\cup\mu,
                             \qquad \mu\cup r_+\sim0.          \tag{2}
$$
The last assertion uses the shortened elliptic torsion.

On the new scalar form the sum of the three genuine torsion Kummers on $e_1,e_2,e$ in $Y$ and add $\lambda(\theta,-a')$ on $\beta_1$. Through two layers it is supported on $Q=e_1+e_2+e,\ R=t-\beta_1$. Apply $g=\lambda$ and shorten twice on $J$. Exactly as in C22/inactive.md §4 the resulting original first Kummer is
$$
 V_0=\psi h+(-a'-m-\psi\theta)b+(h_e-r_+)z.
$$
For the opposite first Kummer $W_0$, subtract from the actual $X'_2$ the genuine lift along $e_2-e_1$ of $(\theta,-a')$ and shorten. Here $e_2-e_1=y-\lambda(h+z)$ modulo $\lambda^2$, so the three relevant coordinates are
$$
        (W_h,W_{b^*},W_z)=(\theta,-\mu,j'+\theta).
$$
Transport of $h$ contributes $-\theta b$ in the cup. Since the pair has zero invariant, $\beta(h,z)=-1,\ \beta(b,b^*)=1$, and $[\theta\cup\psi]=0$, we obtain
$$
       j'\cup\psi\sim-\theta\cup(h_e-r_+)
                +\mu\cup(a'+m+\psi\theta)+(\mu\theta)\cup\psi.
                                                               \tag{3}
$$
Substitute (3) into (1) and use
$$
 \partial(\mu a')=-\mu\cup a'-a'\cup\mu
                   +(\mu\psi)\cup\theta+\psi\cup(\mu\theta).
$$
The remaining six symmetric terms are the negative differential of the pointwise triple product $\mu\theta\psi$. Thus (2) gives
$$
 D_w\sim\mu\cup r_0+m\cup\mu-\theta\cup h_e
             \sim\mu\cup r_0-\theta\cup L.                      \tag{4}
$$
Indeed $m\cup\mu\sim\theta\cup L$ and $\theta\cup h_e\sim-\theta\cup L$ since $\theta=-k\mu$.

## Global sign and degree checks

Formula (4) persists by restriction, in particular on the quadratic wild copy. On any filler of degree divisible by three killing both $d,\theta$ the zero choice has $D_w\sim-\mu\cup r_0$ by C16/equal.md §6. This and the right hand side of (4) have zero invariant by restriction of the rational data. The split wild copies of degree twelve likewise have positive local degree divisible by three. At tame negative ramification the total $D_w+I_{\rm tw}-I_*$ is $\mu\cup r_0$ by C16/equal.md (10), which is the invariant of $\mu\cup r_0-\theta\cup L$ because $\theta,L$ are proportional. At tame toric places $\mu\cup r_0\sim\theta\cup L$ from the inertia and Frobenius signs there, and both the tested invariants vanish. At the other tame sites use unramifiedness or the zero cost at the supplementary sites. Thus the total over all places equals the reciprocity sum of $\mu\cup r_0-\theta\cup L$, hence is zero. The common one-dimensional adjustment of C16/equal.md §§4–6 then kills both required comparisons.
