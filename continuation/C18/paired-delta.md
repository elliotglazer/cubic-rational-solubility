# Ordering a different additive character in the paired construction

This is the arithmetic input to C15's alternative middle calculation. It extends [one-prime.md](one-prime.md), §§1–2. It retains ordinary Schinzel for one irreducible polynomial and the stated three-primary finiteness assumptions. There is no condition on the value of a second cochain at the unspecified negative prime.

## 1. The two orders

Use the signed graph of $\texttt{aone.tex:10–85}$. Suppose on the old twist the independent scalar first groups are
$$
           A_E=\langle\alpha,\beta\rangle,\qquad
           B_E=\langle\tau,y\rangle .
$$
Both $\alpha,\beta$ are additive, $\tau,y$ odd. Fix $u\in\mathbf F_3$ and put
$$
                             \delta=\beta-u\alpha .
$$
The construction orders the scalar points for $y,\delta$ on the **same** twist. In particular the point for $\alpha$ is no longer ordered. At every old place choose actual local scalar points with ordered first divisions prescribing $y,Z_v$ and $\delta,Y_{\delta,v}$. The prescribed point for $\delta$ can be chosen independently of the local comparison point with first $\alpha$. Scalar duality gives $\delta\cup y=0$ locally and hence globally by Brauer injection.

Apply [two-points.md](two-points.md) with $\delta$ in the role of its nonzero additive character. The fields are $L=k(\theta)$, $\theta^3=d$ for the odd class, $J_\delta/k$ the cyclic cubic of $\delta$, and $M=LJ_\delta$ of degree nine. Take the first ordered division $Q_v$ of the point for $y$, and the point $P_v$ for $\delta$ on the other grade. The second ordered division is $Q_v+P_v$ in the common geometric coordinates. The corresponding $q_v$ is a point of the norm-one torus with connecting character $\delta$, so $q_v=q_*\Phi([a_v])$ for a local vector $a_v\in L_v^\times$. We use $a_v$ in place of the parameter denoted $u_v$ in that note.

It is essential to order also the first division $R_v$ of $P_v$. Fix the geometric lift $\tilde q_*$ of $q_*$ over $J_\delta$ and use $\tilde q_*[a_v]$ to label this division via the torsor isomorphism of [two-points.md](two-points.md). Multiplication by $\theta^i$ cycles its three choices freely and scales the ordered entries for $Q_v,Q_v+P_v$ by the same base scalar $d^i$. Thus one can impose the required $R_v$ independently at each old place. Fix these choices before recording the orders of the local norm vectors, and before selecting the polynomial. Any later base scaling preserves $[a_v]$. The ordered approximation supplies both second letters simultaneously on the sign group. Their only common frame change there is
$$
       (Z_v,Y_{\delta,v})\longmapsto(Z_v+c_v y,Y_{\delta,v}+c_v\delta)
$$
in the parallel coordinates of $\texttt{aone.tex:261–277}$. This also follows from the openness of multiplication by $\lambda$ on local points after matching both first divisions. No third letter of $\delta$ is required.

### Arbitrary second letter at a direct site

At a split tame site with $\alpha=\beta=y=0$, ramified $\tau$ and unramified nonzero $\rho$, one may prescribe **each** of
$$
                    Y_{\delta,v}=c\tau,\qquad Z_v=c'\tau
$$
independently. To see this, use the local first-kernel torsion generator on the first division curve of $P_v$ to change $R_v$ by a multiple. Its first Kummer is $\tau$ up to a unit by division of that generator. One can take $P_v$ very divisible, with a near-zero initial division, and translate this division by the chosen torsion. Equivalently use a local point for $c\tau$ and take its $\lambda$-multiple as $P_v$. Do the same for $Q_v$ on the other grade, identified at this split place. Small sufficiently divisible translations avoid the exceptional fibres while preserving the chosen characters. The preceding kernel action realizes these choices even when $\delta$ vanishes locally. Here the common frame change is zero on both second letters. Prescribing $Y_{\delta,v}$ alone places no constraint on the local $Y_{\alpha,v}$ of an unordered point.

## 2. Terminal transfer of every middle test

Make all graph and auxiliary changes before forming $\delta,y,L,J_\delta$ and before the polynomial step. Assume a negative good place $r$ with ramified $\tau_r$, trivial line action and $\alpha=\beta=y=\rho=b=0$ locally as in [one-prime.md](one-prime.md). Impose zero there also on any odd rows required to stay literal, such as $h$. At $r$ the original local threefold middle line $E_{0,r}$ is the full odd space. Thus every additive middle test $\mu\in\mathcal U$ has $\mu_r=0$. Take zero prescribed scalar points up to divisible translation at $r$ for the new good twist.

Choose $p$ positive as in that note, killing the entire old additive space $H_0$, as well as $y,\rho$ and the other odd characters required to stay literal, and detecting $\tau$. This requires the usual independence of $\tau$ from those odd characters. Obtain $Y_p$ by Poitou–Tate and take the prescribed ratio there with the two scalar points highly divisible. The norm-polynomial step is identical, with the new $M$ and the old orders fixed as in §1. The norm has degree $9[k:\mathbf Q]$ over $\mathbf Q$. The two choices at $r$ of scaling $a_r$ by a base uniformizer preserve both orders of divisions and change the normalized residue modulo three by $-1$. The proof of primitivity and irreducibility in [one-prime.md](one-prime.md) gives one additional negative prime $q$ by the same single-polynomial Schinzel input. Write $\xi=\tau'-\tau$ for the resulting ratio character. It is zero on the old set off $r$, with $\xi_r=-\tau_r$ and $\xi_p=Y_p$ in local cohomology.

For every old additive $X$ the identity
$$
          \operatorname{inv}_q(X_q\cup\xi_q)
                         =\operatorname{inv}_r(X_r\cup\tau_r)
$$
holds by reciprocity. In particular $\alpha,\beta$ and **every** old $\mu\in\mathcal U$ vanish at $q$, independently of their number. The same classes vanish at $p$. Conversely the test at $p$ against $Y_p$ and $\tau_i(p)+Y_p$, $\tau_i=\tau,\tau+\rho$, forces any new admissible additive class to vanish there. It is also unramified at $q$ since its local condition there is zero. The displayed identity gives equality of the old and new allowable additive spaces. Applying this to the pure middle annihilator conditions, unchanged at all other places, shows that the whole $\mathcal U$ is literally preserved.

The odd transfer is
$$
   Y\longmapsto Y+c\xi+
         \left(\frac{Y(p)}{\tau_i(p)}-c\right)Y_p,\qquad
                   c=Y_r/\tau_r.
$$
This is the bijection of [one-prime.md](one-prime.md), §1. In particular $\tau_i$ goes to $\tau_i+\xi$. The character $y$ and each other odd row vanishing at $r,p$ are unchanged globally. A mixed opposite row $(\mu,\Omega)$ need not have its two odd plane entries individually killed at $r,p$ if only the middle $\mu$ is used in the prescribed test. Transfer each plane entry by the displayed rule with $\tau_i=\tau$. The resulting row has the same middle and the same old localizations away from $r$. The first spaces are transferred simultaneously as the new local conditions are direct sums.

The two genuine scalar points and the torsion show $K_B=\mathrm{Sha}_B[\lambda]=0$ and $\dim K_A\le1$. In fact $\mathrm{Sha}_A[3]=K_A$ because $\lambda$ sends its elements to $K_B$. For the finite three-primary group with perfect alternating pairing this dimension is even, so $\alpha,\beta$ both become genuine. Choose an actual first point and continuation over $\alpha$, independently of the already ordered $\delta$. This deduction uses the one-dimensional bound and does not assert that two radical classes alone are genuine.

## 3. A global middle trial

Assume the old local marked comparisons and literal character $y$ in the convention of $\texttt{aone:compare}$. Put
$$
       C_0=-\rho\cup\beta+b\cup\alpha+\alpha\cup y .
$$
It has an old primitive $d\kappa=C_0$. Indeed the given local middle and the scalar duality of $\tau,\beta$ yield local vanishing, so use the degree-two injection of the setup, enlarging the old set before the terminal choice if needed. The genuine scalar cochains satisfy
$$
         dY_\delta=-\tau'\cup\delta,\qquad
         dY_\alpha=-\tau'\cup\alpha.
$$
Use the global middle trial
$$
                   m^0=\kappa+Y_\delta+u Y_\alpha .                \tag{1}
$$
It automatically has $dm^0=C_0-\tau'\cup\beta$. Thus after choosing local threefold Kummers matching the actual scalar letters, the test for a last middle $m$ is exactly
$$
       \sum_{\rm old}\operatorname{inv}_v
          \{\mu_v\cup(m_v-\kappa_v-Y_{\delta,v}-uY_{\alpha,v})\}=0
                        \qquad(\mu\in\mathcal U),                \tag{2}
$$
with one orientation of the common pairing. The omissions at $p,r,q$ are valid by the simultaneous additive vanishing in §2. In particular **no value of a primitive of $\mu\cup\beta$ at $q$ enters (2)**. The common frame change adds $c_v\beta,c_v\delta,c_v\alpha$ to the three varying letters $m_v,Y_{\delta,v},Y_{\alpha,v}$ and cancels by $\delta+u\alpha=\beta$.

On a direct site of §1 where $b=u\rho$, the undetermined $\Delta Y_\alpha=c_0\tau$ is locally corrected on the $g$ axis by $-c_0\lambda$ times the divided $g$ torsion vector. Its change in the last middle is $-c_0 b\equiv c_0u\tau\bmod\langle\sigma\rangle$, with $\sigma=\tau+\rho$ spanning the pure middle. Its off-axis plane entry is zero here since $\beta=0$, and any remaining last $g$ correction is on the pure scalar line. Hence $m_v-uY_{\alpha,v}$ is unchanged modulo the pure middle. A test supported there on $\sigma$ detects a change of $Y_{\delta,v}$ by $\tau$, since $\rho$ pairs nontrivially with $\tau$. An arbitrary family of such tests can be paid if the matrix of these private readings has the asserted rank.

At $p,r,q$ both $\alpha,\beta$ vanish. At $p,r$ the ordered $y$ is locally highly divisible. At $q$ it is zero in local cohomology because the old odd class is unramified and the sign negative. Its additive second letter over zero is zero in the compatible signed frame since the additive scalar space at this ramified twist is zero. The unordered $\alpha$ point has second letter on the local odd line when its first vanishes. The scalar and plane torsion divisions match through the first two action digits on the plane by $\alpha=\beta=0$, just as in $\texttt{aone.tex:448–457}$. At the good negative $r$ one may equivalently take unramified continuations throughout, with any last additive correction unramified. This yields local comparisons without further middle tests at these places.

The actual duties left for this method are to control the unordered $Y_\alpha,W_\alpha$ at the other local comparison places, to arrange the prescribed private readings or allowed last-letter corrections for the remaining tests, and to verify the first-space and terminal pairing hypotheses of the chosen branch. Formula (1) alone does not resolve those conditions.

## 4. Fillers above three when the first additive character vanishes

Here are families supplying **all** the local conditions of [C15's paired argument](../C15/paired-delta.md), §3, at three. Use the rational signed ordered diagonal configuration of [wild.md](wild.md) and assume $\alpha=0$ locally. Take $\mu_i=0$ on these summands as in that argument. The local $\beta$ can be zero or nonzero unramified. Use $y=Y_v=Z_v=W_v=0$. The comparison for the mark requires a lift of $e\beta$ through two letters with zero second plane entries. Multiplying by $\lambda$ gives the required threefold comparison in $\texttt{aone:compare}$ since $\eta_d=0$ locally. If $\beta=0$ the zero Kummer works. There is no separate fourth test in this paired branch.

Over a nonsplit local field $D_0$ write $H=D_0(\lambda)$. In cube classes over $H$ use the ordinary involution and write $\mathscr D^\pm$ for the two eigenspaces of a scalar first Kummer condition. The additive and odd conditions are $D=\mathscr D^-$ and $D^\perp=\mathscr D^+$, respectively. Indeed the cyclotomic character negates the Kummer identification on the additive condition. In both integral cases below the full threefold first space over $H$ is $\mathscr D^3$ in an orthogonal basis. In particular
$$
 L_B=e\mathscr D^+\oplus f\mathscr D^-\oplus g\mathscr D^-,
 \qquad E_0=\mathscr D^+,\qquad \Pi=\Xi=FD .
$$
There is no extra projected input or missing plane dimension. The index formulas are $d_E=\dim D-1$, $d_B=\dim D^\perp+2\dim D-2$, $\Delta=d_B-d_E-[D_0:\mathbf Q_3]=0$. In each case $\beta$ belongs to $D$ and therefore kills $E_0$.

### Two close pairs

Take the unit $s$, integral-label case of [wild.md](wild.md). Then $[y_{\rm label}]=[x_{\rm label}-1]=0$ and both gaps have depth at least six in the normalization $v(\lambda)=1$. Take $D_0=\mathbf Q_3$, $H=K=\mathbf Q_3(\lambda)$ and normalized scalar coefficient $C=0$ in additive cube-class notation. The two internal spaces and the external space all equal
$$
      \mathscr D=\mathscr D_K(0)=\langle[\zeta],U\rangle ,
$$
where $U$ is the unramified line. This follows from the disk decomposition at $\texttt{alocal.tex:392–400}$, which uses the depth condition alone, and [scalar.md](scalar.md). Even the identification of the particular external axis is immaterial since all three spaces agree. They are entirely anti-invariant. Thus $D=H^1(\mathbf Q_3,\mathbf F_3)$ has dimension two and $D^\perp=0$.

For nonzero $\beta$ take any actual local Kummer lift over the opposite first row $e\beta$, which exists by the displayed first spaces. Its two second plane entries are additive characters, since the first digit has no middle-to-plane component at $\alpha=0$. Equivalently restrict to $K$ and project to the indicated signs. Every such pair is in the pure plane $FD$, so subtract $\lambda$ times first Kummers to set both entries to zero. This proves the marked comparison with the stated scalar targets. The unordered $Y$ has no variation because $D^\perp=0$, and the arbitrary last $W$ is allowed by pure $gD$. The local indices are $d_E=1,d_B=2$ with adjusted elliptic contribution $1/2$.

### One isolated integral pair

Take the nonunit $s$, integral-label case, put $\ell=[4]$ and take $C=-\ell$. The cross distances have class $\ell$, giving $\tau=\rho$ and $\sigma=-\rho$ in the normalization of [C14's isolated-pair calculation](../C14/isolated.md). First take $D_0=\mathbf Q_3$. By (3) of [donor.md](donor.md) the three spaces have coefficients $C,-C,C-\ell$, all equal up to inversion to $\ell$. That derivation uses only the indicated depth inequalities and thus also applies over the totally ramified extension below. Over $K$ all three spaces equal $\langle\ell,U\rangle$. We have $D=U$, $D^\perp=\langle\tau\rangle$.

The marked comparison at nonzero $\beta$ follows from §3 of [C14's calculation](../C14/isolated.md) by restricting and projecting to the required signs. Here a shorter version suffices. For each plane basis vector $j$, the second middle of the divided torsion above $j\tau$ is in $\langle\ell,U\rangle$. Indeed at the reference coefficient zero the first digit on $j$ vanishes. The rational class $j/\lambda^2$ over $K$ then gives this same middle component as a first Kummer, and the middle projection at zero is $\mathscr D_K(-\ell)$ by (3) of [donor.md](donor.md). Restoring the scalar leaves this off-diagonal second digit unchanged. Local two-letter isotropy with the divided torsion above $j\tau$ now shows that the $j$ entry of a second lift over $e\beta$ kills $\tau$, since the other term pairs $\beta$ with this middle component. There is no first-action cross term since the first digit is diagonal. The additive annihilator of $\tau$ is exactly $U$. Subtract the pure first Kummers as before.

Also take $D_0=\mathbf Q_3(\sqrt[3]3)$ and $H=K(\pi)$ with $\pi^3=\lambda$. Then $4/(1-\pi^2)^3=1-\pi^8\bmod\pi^9$. The formula of [tower.md](tower.md), §1, with $e=3$, $b=0$ and $a=\pm1$ gives $\mathscr D_H(\ell)=\mathscr D_H(-\ell)=\mathcal U_5$. Its grades are $5,7,8,9$, so $D$ has dimension three and $D^\perp=\langle\tau\rangle$ has dimension one. Restrict the actual comparison from $\mathbf Q_3$. At both degrees every possible change of $Y$ is now $c\tau$. The divided $g$ torsion gives the required two-letter trial for $c\tau$ after subtracting the off-axis $f\beta$ term with a pure plane first Kummer, up to its fixed scalar. The diagonal second entry agrees with the scalar by $\texttt{aone:action}$. The middle correction lies in $E_0$ by the preceding reference argument and restriction, hence pairs trivially with $\beta$. This is precisely the extra cost condition for the unordered $Y$. All remaining $W$ changes are pure. The indices $(d_E,d_B)$ are $(0,1)$ and $(2,5)$, respectively, with adjusted elliptic contributions $-1/2$ and $1/2$.

### Poles with $\alpha=0$

Let $m=-v(x)=-v(y_{\rm label})$ with $v(\lambda)=1$. By [wild.md](wild.md), $m\ge5$, $\beta=0$ and all four cross distances have the same invariant class $\ell=[x]$. There are two isolated internal pairs, on $x,y_{\rm label}$ and $0,1$. The full first space is
$$
         L_H=e\mathscr D_H(\ell-C)\oplus
                 f\mathscr D_H(C)\oplus g\mathscr D_H(C).         \tag{3}
$$
Indeed both pair axes give the entire scalar space by $\texttt{scalarplane.tex:90–110}$. For the remaining axis set $T=xt$. With $v(t),v(t-1)\le0$, both pairs of factors may be collapsed to their squares since the relative errors have depth at least $m>3$. The coefficient of the rescaled equation is $B=[c]+4\ell=C-\ell$. Thus $[t]+[t-1]=B$, and the middle evaluation is $\pm 2([t-1]-[t])$. The divided middle torsion supplies $\ell-C$ since the diagonal middle action is $-[c]-4\ell$. These middle entries generate $\mathscr D_H(-B)$, since replacing a small $t$ by $1/t$ and one near $1$ by $1/(1-t)$ preserves the elliptic point condition and changes the evaluation only by sign and a multiple of $B$. Dimension gives (3).

For $\ell=0$ use all $\mathbf Q_3$ with $C=0$, as for the two integral pairs. For $\ell\ne0$ use the following bounded number of $\mathbf Q_3$ copies. On $K$ an invariant coefficient $A$ has the indicated additive dimension $a(A)$.

| Class | $0$ | Nonzero unit | $v(A)=1\bmod3$ | $v(A)=2\bmod3$ |
|---|---:|---:|---:|---:|
| $a(A)$ | 2 | 1 | 0 | 1 |

The unit columns follow from [scalar.md](scalar.md). For a nonunit the divided torsion supplies the invariant class $A$. Taking $t$ near $1$ with $t(t-1)=z^3/A$ at the first positive permissible depth gives an independent unit class of depth $2$ or $1$, respectively. At depth $2$ its invariant projection is independent of $A$ by valuation. At depth $1$ its anti-invariant projection is nonzero. This proves the table by dimension. By (3) the excess is $a(C)-a(\ell-C)$.

* For $\ell$ a unit or $v(\ell)=1\bmod3$ take $C=-\ell$, giving zero excess and $D^\perp=\langle\tau\rangle$.
* For $v(\ell)=2\bmod3$ take a pair $C=0,\ell$, giving excess $1,-1$ and $D^\perp=0,\langle\tau\rangle$, respectively.

For the remaining degree take repeated cubic completions. If $\ell$ is a nonzero unit it equals $\pm[4]$, so take $\pi^3=\lambda$ and $C=-\ell$ as in the isolated integral case. If $\ell$ has nonzero valuation modulo three, choose a rational $3$-adic unit $a$ with $[\lambda a]=\pm\ell$ in $K$ and set $\pi^3=\lambda a$. Such an $a$ exists since invariant cube classes descend from $\mathbf Q_3$ and $[\lambda]=-[3]$. Now $\ell$ vanishes over $H=K(\pi)$ and $3=-\pi^6\bmod\pi^9$ since $a^2\equiv1\bmod3$. Take $C=[1+\pi^8]$. In both cases $D_0=\mathbf Q_3(\pi^2)$ has degree three and both coefficient spaces in (3) are $\mathcal U_5$ by [tower.md](tower.md), §1. Each cubic copy therefore has $\Delta=0$, $D^\perp=\langle\tau\rangle$ and adjusted elliptic contribution $1/2$.

Every pole copy has the zero mark. Where $D^\perp$ is generated by $\tau$, the divided $g$ torsion supplies its two-letter comparison with no off-axis plane term since $\alpha=\beta=0$. The possible middle cost is unconstrained because $\beta=\mu_i=0$. As before the full $gD$ permits arbitrary last $W$.

### Degree schedule

Retain the hypotheses on the other places and the ability to replace the original completions above three. Use the bounded negative adjustment outside three in $\texttt{scalardonors.tex:443–455}$. For the two close integral pairs take **all** $N$ completions above three equal to $\mathbf Q_3$. For the isolated integral pair take $\lfloor N/3\rfloor$ copies of the cubic completion and $N\bmod3$ copies of $\mathbf Q_3$. For poles with $\ell\ne0$ take one or two of the indicated singletons or pairs of $\mathbf Q_3$ copies to match $N$ modulo three and fill with cubic copies. In every case $N$ can be arbitrarily large and odd prime to three, subject only to the existing congruences away from three. Repeated copies of a completion are obtained by taking distinct close defining polynomials over $\mathbf Q_3$ and approximating their separable product, with an auxiliary Eisenstein prime for disjointness. Distinct residues at three are unnecessary. The adjusted elliptic contribution is unbounded and positive, and the total excess above three is zero. With zero remaining excess, one real place and the other hypotheses of the usual schedule, take enough equal negative decrements to reach $d_E=d_B=0$, reserving a removable negative place as in §2. In particular this choice does not use the fourth primitive from a different branch. It does rely on the freedom to replace the original three-adic comparisons with the ones proved here.

## 5. Nonzero unramified first character at three

Under [C29's classification](../C29/border.md), §1, this leaves exactly the close and distant signs of depth three. The pairing argument of §4 still uses the original hypotheses away from three. In these two cases one can use the **same** degree schedule, regardless of the middle space in the distant case.

First, the pure two-letter conclusion of $\texttt{alocal:sym}$ holds over the supplementary extensions used below. Here is the reason for extending its range beyond the stated original completions. In the proof, the comparison with the symmetric curve is via $\texttt{alocal:transport}$, explicitly valid over all finite extensions and for all simultaneous twists at $\texttt{alocal.tex:189–204}$. Pullback from the symmetric elliptic quotient is an actual map of Jacobians. Its composite with transport therefore carries every scalar two-letter Kummer into the threefold two-letter subgroup also over each extension. The matrix on the two-letter module is geometric, with the same coefficient $w$ as in $\texttt{alocal.tex:313–328}$. For the extensions here take one local negative element fixing the supplementary base $D_0$ and negating $\lambda$. Average with its conjugate, carrying conjugate twists back to the given one. The same averaged map is defined over the original sign field. This kills the plane correction exactly as at lines 330–338. The remaining middle correction is absorbed by one signed choice of frame on the original geometric module. It works simultaneously on $K$ and on $H=D_0K$, descending further to $D_0$ by restriction and norm. Thus every change $r_0$ of the unordered $Y$ admits the required two-letter $g$ trial with $k_v(r_0)=0$, even when the odd scalar condition has large dimension.

Take a bounded positive number $b_0$ of copies of $K=\mathbf Q_3(\lambda)$ as actual completions of the working field, with coefficient $C=0$. The sign splits. By [C29's first-space and comparison calculation](../C29/border.md), §§2–3, each has both pure scalar plane copies, no additional projected inputs, and the actual marked comparison with $y=Z_v=0$. The possible adjusted $\beta$ is a multiple of $\alpha$, and its local middle condition holds by $U\subset E_K$. Both the excess and the adjusted elliptic contribution are zero by split sign. The variation of $Y$ is covered by the preceding paragraph.

Fill the remaining degree with
$$
            D_0=\mathbf Q_3(\sqrt[3]2)\,\mathbf Q_3^{\mathrm{ur},3},
              \qquad [D_0:\mathbf Q_3]=9 ,
$$
where the second factor is the unramified cubic. The ramification index is three since $\sqrt[3]2+1$ has Eisenstein polynomial. The unramified factor kills $\alpha,\beta$ on restriction. On $H=D_0K$ the coefficient and every label difference are cubes at the choice $t=1$ of $\texttt{alocal:donors}$. Indeed the two signs of $\texttt{scalarplane.tex:174–212}$ have their differences generated by $[4]$ and $U$ in the normalized coordinates of [C29](../C29/border.md), §2. The cubic radical kills $[4]$ and the unramified factor kills $U$. Consequently the two-pair proof of $\texttt{alocal.tex:585–629}$ applies with $e=l=3$ and gives the full first space $\mathscr D_H(0)^3$. Its indices are $d_E=6$, $d_B=15$, so the excess is zero and the adjusted elliptic contribution is $3/2$. The zero mark uses both scalar targets zero. The full two-letter comparison proved above applies at this place as well.

Choose $1\le b_0\le 9$ such that $2b_0\equiv N\bmod9$. Then $(N-2b_0)/9$ is a large odd integer for large odd $N$. This gives the required positive contribution and no extra defect. The same outside adjustments and removable place of §4 apply. In particular, under the classification and local hypotheses cited above the paired argument can use every case with $\alpha$ unramified at three, including the two signs of depth three.

### Further signed frame changes

These conclusions also apply after the fixed signed shear of [C15's argument](../C15/paired-delta.md), §6. For $\alpha=0$ the proofs of §4 work verbatim in the new frame. The first digit stays diagonal, $\beta$ is unchanged, and the reference middle components of the plane torsion still lie in the same first middle space. In the borderline cases the first pure $g$ lifts acquire a second middle entry $\pm c r_0$ over $g r_0$, where $c$ is the shear parameter. For $r_0\in D^\perp$ its pairing with the new $\beta$ is zero by scalar isotropy. The $\mu_i$ vanish here. At the original coefficient $C=0$ over $\mathbf Q_3$, the shear changes the middle of the lift above $-g\alpha$ by a multiple of $\alpha$. The pure $eU$ permits the required middle correction since the new $\beta$ is still a multiple of $\alpha$. The full additive plane corrects the last two entries as in [C29](../C29/border.md), §3, with $y=Z_v=0$. Restrict this comparison to $K$. At the supplementary completions both characters vanish and the zero comparison remains available.

## 6. A supplementary choice when $\alpha$ is ramified

Suppose the two gaps have depth at least six with external $g$, $\alpha=\pm[\zeta]$ at $K$ and $\beta$ unramified up to a multiple of $\alpha$, as in [C29's reciprocity calculation](../C29/reciprocity.md). Here the following construction **supplements** the original comparisons at three. Its degree is divisible by three. It cannot replace every original completion.

Put $H=\mathbf Q_3(\zeta_9)$, $\pi=\zeta_9-\zeta_9^{-1}$, $D_0=\mathbf Q_3(\pi^2)$ and $C=[1+\pi^8]$. Then $\pi$ is an anti-invariant uniformizer with $\pi^3+3\pi=-\lambda$, so $3=-\pi^6\bmod\pi^9$. The restriction of $\alpha$ vanishes and that of $\beta$ is unramified. All difference classes are zero at $H$. The scalar and threefold first conditions are $\mathscr D=\mathcal U_5$ and $\mathscr D^3$ there, by [tower.md](tower.md), §1, for both $C,-C$, and the two-pair decomposition of §4. Thus $D$ has dimension three, $D^\perp=\langle\tau\rangle$ has dimension one and the adjusted contribution is $1/2$ with zero excess.

For the marked comparison use the zero scalar targets. If $\beta\ne0$, a two-letter lift of $e\beta$ has additive plane components in $D$ at the second letter. To see this, pair it with each divided plane torsion as in §4. The relevant second middle component of that torsion is a unit. At the reference coefficient zero it is the middle projection of the first Kummer of the corresponding rational $j/\lambda^2$ over $H$, since the first digit vanishes. At this reference coefficient all three first spaces are $\mathscr D_H(0)$, whose members are units by the elliptic equation. Twisting back does not alter the off-diagonal second entry. The unramified $\beta$ therefore pairs trivially with it, so the two plane components of the lift annihilate $\tau$. Their additive annihilator condition is precisely membership in $D$. Remove them using pure first rows and multiply by $\lambda$ as before. The second trial above any multiple of $g\tau$ is supplied by divided torsion after subtracting its $f\beta$ term with a pure plane first Kummer. Its middle pairs trivially with $\beta$ by the same unit argument. Thus arbitrary repetitions of the degree-three completion give positive adjusted contribution, no new projected input or defect and the required two-letter comparison whenever $\mu_i=0$ on these summands. This does not address the graph ranks on the retained ramified-$\alpha$ completions.
