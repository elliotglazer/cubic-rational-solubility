# Simultaneous graph with an auxiliary elliptic scalar

This is a first-space result for the calculation of C22/auxiliary-middle.md. It addresses the one-active configuration with arbitrary $b(I)$, including the possibility that $y/\tau$ is not affine in the coupled slope. It does **not** settle the auxiliary third obstruction in equation (3) of that note.

## 1. A linear completion lemma

Let $D\subset U$ be finite-dimensional vector spaces over $\mathbf F_3$, let $J_0\subset U^*$, $L=J_0^\perp$, and let $G_0\subset L$ be prescribed. Put $R=G_0\cap D,\ W^0=\pi L\subset U/D$. Complete $G_0$ to
$$
 G_0\subset\mathscr H\subset L,\qquad
        \mathscr H\cap D=R,\qquad \pi\mathscr H=W^0 .
$$
For each of two given subspaces $Q_i\subset U$ suppose that
$$
 \dim R+\dim W^0-\dim(G_0\cap Q_i)
                      = \dim L/(L\cap Q_i).
$$
Then one can simultaneously ensure $\mathscr H\cap Q_i=G_0\cap Q_i$ for both $i$.

To prove this, independently lift a complementary basis of $W^0/\pi G_0$ uniformly in its allowed fibres in $L$. For a given $i$, project the lifts to $V_i=L/(L\cap Q_i+G_0)$. Their number equals $\dim V_i$ by the displayed hypothesis. Their fixed images modulo the image of $L\cap D$ already span the quotient. Choose a new basis among linear combinations of the lifts to put these fixed images in pivot form. The remaining combinations corresponding to the kernel are still uniform independent in the image of $L\cap D$. Thus a failure of full rank has probability
$$
        1-\prod_{j=1}^{r_i}(1-3^{-j})
                         \le \sum_{j=1}^{r_i}3^{-j}<1/2,
$$
where $r_i$ is the dimension of that image. The union bound proves the claim. There is no independence assumption between the two failures. This argument avoids a possible compatibility gap in completing two separate prescribed local subspaces.

## 2. Data and supplementary profiles

Use the notation of single-active.md §5. We assume $d_E=1,d_B=0$ in the ordinary or single missing-$g$ versions there. For the second scalar write $D'$ for its additive local condition and $d'_E=2$, with first character $\sigma'=\tau+\psi$. On all original comparison summands put $\psi=0$ and $D'=D$. At one of the good negative decrements put $\psi=-\tau$, changing additive dimension from zero to one. At the split prime for the ray correction of $\psi$ use $\alpha=\beta=\rho=b=\tau=0$, take zero $y,\gamma,h,\nu$ there, and include it in the direct summands. There $D$ is unramified, $D'$ is ramified and the dimensions agree. Use the arithmetic inputs of C18/auxiliary.md, with the extension of the freedom in $\psi$ on direct sites explained below.

Take $b,\rho$ independent. This follows when $b(I)\ne0$ at some coupled place with $\rho=0$ and $\rho\ne0$ globally. Use one active summand $v_*$ of single-active.md with $y=0$, and prescribe an old **independent** odd $h$ representing the middle of
$$
 H=(h,-f\beta+k g\beta),\qquad
                 C(f\beta)=-[h]+k C(g\beta),\qquad k=z_f/z_g.
$$
At $v_*$, $h=0$, whatever the value of $b$ there. On the coupled summands use $h=r\tau,\ y=r\tau-b$. Away from the coupled, active and supplementary summands assume the ordinary memberships, with $h=0$ whenever $f\beta$ is pure. In particular require $h\in(D')^\perp,\ h\in G,\ \alpha,\beta\in D'$, and $\alpha,\beta$ killing $G$. Require the two independent $f\tau,fy$ readings on $P$, $g\tau,gy$ pure, and $[\sigma],C(f\beta),C(g\beta)$ independent on the original $G/E$, $\sigma=\tau+\rho$. These are the rank inputs of ordinary.md §2 with the one active summand. At the spare toric summand or raw donor take the zero first letters of single-active.md. Keep the same $Z$ and extra middle reading $h_0$ at the spare toric summand as there. No such $h_0$ is used at a raw donor.

Use sufficiently many direct places of result.md §2 with $\rho\ne0$ unramified, $\tau$ ramified, $\alpha=\beta=0$, in all the indicated types. Take $A_j^*=\sigma_j,\ B_j^*=\tau_j$, so $\rho_j=A_j^*-B_j^*$ and $E_j=\langle A_j^*\rangle,\ D_j=\ker B_j^*$. Prescribe
$$
 b_j=c_j\rho_j,\quad y_j=d_j\tau_j,\quad
 \psi_j=a_j\rho_j,\quad h_j=s_j\sigma_j,\quad
 \nu_j=d_jc_j\rho_j+n_j\sigma_j .
$$
Allow $a,c,d,n$ arbitrary, using $s=0$ except when $a=1,c=d=0$, where $s$ is free. Then $D'_j=\ker(a_jA_j^*+(1-a_j)B_j^*)$, $h_j$ is in the auxiliary odd condition and the pure middle, and $\nu_j$ is the required second middle of the $gy$ trial modulo $E_j$ by divided $g$-torsion. Also $h_j\cup b_j$, $h_j\cup\nu_j$ vanish in local cohomology. A direct $c\ne0,d\ne0,a=1$ site ensures $\nu$ does not belong to the auxiliary odd first condition. The extra freedom $a=0,-1$ in the ray prescription is allowed by the same argument as C18/auxiliary.md since the additive line characters vanish identically at all these places. The new positive prime is chosen before any later auxiliary additive characters are globalized.

On the ordinary old places take $\nu$ representing the middle cost $k_y$ for $V_2=(\lambda\nu,g(y+\lambda Z))$. In particular take the same value on each identical pair used for $\gamma$, zero at $v_*$, and zero at the spare toric summand or raw donor, where this trial is only formal. At the coupled places it is $(r^2-b(I)^2)\tau$ using normalized inertia. Require also $\nu$ to annihilate $\alpha,\beta$ and the prospective $\gamma$, as in ordinary.md. The direct $d,c$ values allow arbitrary nonzero $y$ outside $T$, although the proof does not require this separately.

For $\gamma$ use the ordinary opposite coupled pair procedure and a private direct pair $a=1,c=d=n=s=0$, with normalized opposite entries in $D$. Thus $\gamma$ is detected on $E$ and is outside $D'$. Introduce two new additive vectors $\xi,\chi$, each on its own private direct pair with $a=-1,d=n=s=0$, and $c$ fixed on each pair. Use opposite entries on $D'$, i.e. vectors with $(A_j^*,B_j^*)$ values $(-1,1),(1,-1)$. These annihilate $\tau,y,\rho,b,\psi,h,\nu$ in the global sum, and have nonzero independent $E$ readings. They are outside $D$. One can use either value $c=0,1$, independently on the two pairs. All private coordinates are disjoint. The $\gamma$-selection conditions on higher pairings are separate, as in single-active.md.

## 3. Simultaneous conclusion

Under these hypotheses one may arrange
$$
\begin{array}{ll}
 A_E=\langle\alpha,\beta,\gamma\rangle,& B_E=\langle\tau,y\rangle,\\
 A'_E=\langle\alpha,\beta,\xi,\chi\rangle,& B'_E=\langle\sigma',h\rangle,\\
 B_P=\langle t_e,G_\alpha,H,G_\gamma\rangle,&
 A_P=\langle t_f,t_g,v=gy,M\rangle .
\end{array}                                                     \tag{1}
$$
Here $M$ is the spare middle-test row or the raw donor row of single-active.md. Also $J\cap E=0$, where $J=\mathscr H^\perp$, and $\nu\in J$. In particular at $v_*$ the unknown $W$-correction is paid by $\lambda^2 f\beta$ since the change of middle $-h$ is globally available and the remaining active coefficient $k$ is nonzero. This holds without any alignment of $y$ with $r\tau$.

To prove this put
$$
 J_0=\langle\tau,\sigma,b,\psi,y,h,\nu\rangle,\qquad L=J_0^\perp.
$$
Three facts follow from the supplementary profiles:
$$
 J_0\cap D^\perp=\langle\tau,y\rangle,\quad
 J_0\cap(D')^\perp=\langle\sigma',h\rangle,\quad J_0\cap E=0 .
$$
For the first, evaluate on $A_j$ to obtain the independent rows $1,c,a,s,dc+n$ from $\sigma,b,\psi,h,\nu$. For the second, the normalized $D'_j$ vector $(a-1,a)$ gives $a,a-1,-c,-a,ad,0,-dc+n(a-1)$ on the displayed generators of $J_0$ in order. Thus the only relations are the two indicated ones. For the third, evaluating on $B_j$ gives $1,0,-c,-a,d,0,-dc$. This leaves just $\sigma,h$, independent modulo $E$ on the original summands. In particular all seven displayed generators are independent.

Prescribe the additive middle tests $\mathscr Y$ as in single-active.md §5, replacing $[y]$ by $[h]$ in the list of costs to be killed on $G/E$ and dropping the cost $k_y$ from that list. The latter is paid by the required global $\nu$ itself, using the supplementary components. Explicitly take $\alpha,\beta$, the $p-3$ duals completing $\beta$ on $P_0$, and the two tests for $C(g\beta),C(f\gamma)$, plus the third test for $h_0$ in the spare toric version. Use $B_j$-components to pay all five constraints $\tau,b,\psi,y,\nu$ by the independent rows of the preceding paragraph. The $\sigma,h$ constraints already hold. Give the additional tests distinct private coordinates modulo $D$ on disjoint identical direct pairs with $a=0$, using opposite $B_j$ values. This makes these tests independent also modulo $D'$. Avoid all $\gamma,\xi,\chi$ pairs. Keep $\mathscr Y$ away from the raw donor if needed, as in single-active.md.

Set
$$
 G_0=\mathscr Y+\langle\gamma,\xi,\chi\rangle .
$$
Then $G_0\cap D=\langle\alpha,\beta,\gamma\rangle,\ G_0\cap D'=\langle\alpha,\beta,\xi,\chi\rangle,\ G_0\cap E^\perp=\mathscr Y$ by the private coordinates. Choose $\mathscr H$ by §1 for $Q_1=D'$ and $Q_2=E^\perp$. In detail $w=\dim U/D,\ \dim U/D'=w-1,\ \dim\mathscr H=w+1$, and $\dim\mathscr H-4=w-3=\dim L/(L\cap D')$. Also $\dim\mathscr H-\dim\mathscr Y=\dim E=\dim L/(L\cap E^\perp)$ by the two versions of the index formula in single-active.md. This proves both scalar assertions and $J\cap E=0$.

For the raw donor one more prescribed lift is needed, the active projected input whose donor value is zero. In the local model take this projected additive vector to be supported only on the active place, with zero donor value, and use the following refinement if it is not already a permissible input of $G_0$. Its readings on $\tau,\sigma,\psi,y,h$ vanish and its reading on $b$ may be nonzero. The $\nu$ value also vanishes. Pay $b$ on direct sites by a $D_j$-combination with $a=0,d=n=s=0$ annihilating $\sigma$, using distinct $c$. Add an opposite pair at $a=0,c=d=n=s=0$ for an independent $E$-reading. This lift has new independent image modulo $D$ and modulo $D'$ by the old private coordinates and its active entry. Include it in $G_0$, with unchanged intersections for the two $Q_i$. If one needs a nonzero donor entry on another section value to realize the private $\xi_{\rm donor}$ of ordered-graphs.md, use a fresh $B$-pair with $a=c=d=n=s=0$, a fresh opposite $A$-pair of the same type, and the desired donor vector. When the donor has no nonzero $\tau,\rho,b,\psi,y,h,\nu$ readings on that vector, this specifies the lift directly. If $\tau$ is nonzero at the donor, it still annihilates the vector because that vector is in $D$. The opposite $A$-pair ensures the required independent $E$-reading. The rank lemma again applies unchanged.

The exact threefold intersection and primary of $v,M$ now follow by the projection argument of single-active.md §5. The middle cost of the formal $gy$ trial modulo the appropriate lifted global $\nu$ is detected only on the spare site or missing donor. On the first scalar plane the only survivors besides $f\alpha,g\alpha,g\gamma$ are the stated combination of $f\beta,g\beta$; the input duals and $C(f\gamma)$ test supply the other exclusions. The one common Grassmann realization must retain the old elementary $\psi$ as well as $\rho,b,\alpha,\beta$. This is possible by the initial choice of $J_0$ and the same sign argument as result.md. At switching sites the two scalar lines agree since $\psi=0$ there. For the ordered temporary selection use the same local characters in the first operation and retain the realized $\gamma,\xi,\chi,h,\nu,y$ in the second as needed. At the new temporary sites $D'=D$ and $E=D^\perp$, so the three supplementary independence tests are unchanged. This is only a graph argument. The old comparisons and order of any shifts producing higher cochain conditions must be supplied separately.

## 4. Residual obstruction

Even in (1), an auxiliary nondegenerate primary on $A'_E$ forces the first $h$ to be genuine but does not force the specified second $h+\lambda R$ to be genuine. Its change by $\lambda z$, $z\in A'_E$, contributes $b_{\sigma'}(z,\beta)$ to the compact third comparison. This is exactly [C22/auxiliary-middle.md](../C22/auxiliary-middle.md) (3). Thus the simultaneous rank result proves no such higher vanishing. Using the moving torsion in place of the fixed $h$ restores the coefficient of $\tau\cup m$, and taking only $\beta$ genuine leaves its third local terms against the sites where $h\notin(D')^\perp$. These are genuine additional difficulties.


## 5. Checks

[check_auxiliary.py](check_auxiliary.py) runs 24 finite models with both active signs, three possible active $b$-values and both supplementary configurations. The coupled slopes are $0,1,2,1,1$ with $b(I)/\tau(I)=0,0,0,1,1$, so the affine-slope condition fails. All 24 satisfy the two auxiliary scalar ranks, the threefold ranks in (1), the enlarged middle tests and the nonzero $v,M$ primary cost. The maximum number of independent random section completions in one sample was eight. The toric case models the negative dimension contribution by one formal $D=L=0$ summand. The tests only verify the linear claims. The input coordinates use $A_j^*=\sigma,\ B_j^*=\tau$; when adding a private pair with both prescribed $A_j^*,B_j^*$ evaluations, the two are independently assigned, even if they occur at the same two sites.
