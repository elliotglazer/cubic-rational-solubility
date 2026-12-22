# Shorter terminal argument at valuation two

This note provides an independent route from V8–V9 to the conclusion of V1.1, using the [supplement](additive.tex) with the [valuation-two paper](wild.tex). Prefix V denotes the latter. The original V paper is unchanged. The assumptions are everywhere local solubility, smoothness, the rational additive Hesse form with $v_3(a)=2$, and the finiteness hypothesis of V1 on the single final twist. The prime assertion is Theorem A.1 of the supplement.

## Precise switch of arguments

Keep the V8 first-space table, its witness when $m=5$, and the conclusion of V9 through the matching of the first elliptic third letter. For the terminal step use Proposition 5.1 and the proof of Proposition 10.1 of the supplement. No opposite primary calculation on $J$ is required. The argument below also explains how §4 supplies the movement in V8 without the Grassmannian pivot condition of V7. The tensor conventions and local lifting rules of V7 are still used in the V9 single-prime calculation.

### Reaching the V8 table

Use the field, local types, first interpolation, indices, fixed intersections and probability argument of V8. The field has degree prime to six. The auxiliary total ramification prime can avoid the sign and line discriminants. In V8 notation,
$$
 A=\langle s,\theta\rangle,\qquad B_0=\langle\tau,d,L\rangle .
$$
The displayed vectors are independent within each sign. At a negative rational place over three, $s=0$, $\theta\ne0$, $\tau=-d$ and $d,L$ are independent. At a positive quadratic copy $s=\theta\ne0$ and $\tau=d\ne0$. Thus the movement hypotheses of Proposition 4.1 hold. Take the recording set after the first lift, including all the class-group and localization primes and the support of that lift. The conditions at subsequent good scalar primes are the common graphs. Proposition 4.1 reaches the target $H_*$ found in V8, since $A\subset H_*\subset B_0^\perp$.

For $m=5$ take $w_0\in(H_*\cap D_2)\setminus A$ and a hyperplane $H_0\subset H_*$ containing $A$ and excluding $w_0$. Take a predecessor $H_0+\langle x_0\rangle$ with $x_0\in B_0^\perp\setminus H_*$. There is room since $\dim(B_0^\perp/H_*)=v>0$ in the V8 graph construction. Apply §4 to the predecessor and then once more with kernel $H_0$ to insert $w_0$. The resulting additive witness $\gamma$ has the prescribed values on the recording set, zero on all previous graph primes, zero at the first and third new sites, and residue one at the second. The tensor coordinate $q$ there satisfies $q(F_2)=\xi_y(F_2), q(I_2)=0$.

At this predecessor $\theta$ belongs to the second additive first space. Take $\partial\kappa_2=-(\tau-d)\cup\theta$ before choosing the three primes. The lift on changing scalar by $\psi$ is $\kappa_2+\psi\theta-q$. The old terms against $\gamma$ are fixed by the old scalar frame. The only variable entry is $\kappa_2(F_2)-\xi_y(F_2)$. On the positive line kernel, $\xi_y$ is the restriction of the odd primitive of $-\tau\cup\theta-d\cup s-\theta\cup d$ computed in V8. The projected commutator with the two readings
$$
 (d,\tau,\theta,s)=(1,-1,0,0),\qquad (0,0,1,-1)
$$
therefore has readings $0,-2$ on $\xi_y,\kappa_2$ respectively, by negative alternation. This odd adjustment preserves the ordinary readings and the additive difference $\xi_b-\xi_{b^*}$. Put it at the second Frobenius and compensate at the third before choosing the columns in §4. This achieves $b_2(\theta,\gamma)\ne0$.

### Matching the terminal scalar

Use V9 in its original local profile. The projected Selmer lift $S_2=(s,A)$ and the local third continuations $X_{3,w}$ have the same first elliptic readings $0,s,A_w$ with $A_w=A$. The primary additive radicals on $E_1,E_2,F$ are $\langle s\rangle,\langle s-\theta\rangle,0$. The odd first spaces are
$$
 \langle\tau,d\rangle,\quad\langle\tau-d\rangle,\quad
 \langle\tau t,dt,(\tau+d)e\rangle .
$$
In particular $U_z=0$. Indeed membership in both odd elliptic spaces restricts it to $\langle\tau-d\rangle$, and the pure additive $e$ condition excludes that character at a negative rational place over three. There $K_{F,e}=K(TD)=K(1)=0$, while $\tau-d=d$.

Apply Proposition 5.1 with these same continuations and $D_{3,w}=B^\dagger X_{3,w}$. Here $\theta$ need not be additive on $E_1$. That hypothesis and the extra comparison $B_D=0$ occur only in the second alternative of (9), used when $U_z$ is allowed to be nonzero. The first alternative applies directly. In particular the simultaneous scalar continuation in §5.2 uses $\theta$ as an additive character and only the local solvability of $\partial Z_\theta=-\psi\cup\theta$, automatic since $\psi$ is locally a coboundary on the old set and $\theta$ vanishes at the fresh primes. The same method continues $S_2$ with the ordered frames. The permitted old $z$ shifts have zero effect through length three on the two required projections by §5.4.

### Finite image of the mark

Drop terminal primes from the notation. The actual ordered point gives a genuine $D_3$. Choose a global length-three cochain over $X_2$ whose two projections $(-w_1^\dagger,B^\dagger)$ equal $(\lambda S_2,D_3)$. They are compatible through length two, and the independent last coordinates are $h,b^*$. Since $f$ reads only these two coordinates on reduction, its image $Y_3$ is a cocycle. It is Selmer by the old projected comparison in §10. The last old torsion discrepancy is a multiple of $\tau(t-\beta_1)$. At fresh sites the two scalar graph differences are first Kummers along $Q,R$. Hence $gY_3=\lambda^2\eta$.

The only odd first classes on the two elliptics are generated by torsions and the genuine $d$ on $E_1$. On $F$ there is at most one odd first class modulo torsions. Since the additive primary radicals have dimensions $1,1,0$, the joined primary image on each factor has dimension at most one. By the signed evenness argument of §10 it is zero. Thus $\lambda$ kills the finite groups and the odd finite groups vanish, including that of $F$ since its odd first space is itself radical by alternation. The image of $gY_3$ in the finite group is zero. This proves that $\eta$ is Kummer on the final twist and V12 gives a rational point.

The shorter route still uses the signed three-primary finiteness input and the distribution result proved in Appendix A. The replacement affects the movement and the terminal proof. The local and arithmetic inputs of V2–V6, V8 and the single-prime step of V9 remain necessary for this route.
