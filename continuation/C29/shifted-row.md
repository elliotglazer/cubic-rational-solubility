# Local membership of a shifted middle row

Use the coherent frame of [generic.md](generic.md), with the signed global choice $u\equiv\pm1\bmod\lambda^3$ at three, and the ramified, direct and active local alternatives of C14/single-active.md. Keep the signs of that note. Denote the marked scalar odd first letter by $y_{\rm m}$, reserving $x,y$ without a subscript for the ordered labels. Write $C_{\rm mid}$ for the middle cost in the threefold first space, $E$ for the pure middle and $D$ for the scalar first condition. Consider
$$
 H'=(y_{\rm m}+b,-f\beta+k'g\beta).
$$
The statements here concern the first local memberships and the actual two-letter existence of a lift of this row. They do not imply the global fourth or fifth test. They also do not assert that every list of the permitted local root residues is realized by one pair of rational labels.

## 1. Tame coupled and direct inputs

At a split coupled place use $r=\beta(I)/\alpha(I)$, $t=\tau(I)=\pm\alpha(I)$, and $B=b(I)$. With Frobenius chosen to kill $\alpha$, the normalized first and second digits vanish there, as in [tame.md](tame.md). Thus $\rho=0,\ \beta=r\alpha$ and $b$ lies on the ramified line. The comparison gives $y_{\rm m}(I)=rt-B$ with zero normalized Frobenius reading. The middle required by $-f\beta$ is $r\tau$, and $g\beta$ is pure. This proves the indicated first membership with no relation between $r,B$. The trial on the ramified line is a combination of the first torsion rows, so admits actual lifts.

At an old tame place where $\rho(I)\ne0$, one has $\alpha=\beta=0$ by the opposition and commutation calculations of C14/scalar-audit.md §3. In addition $b$ is a multiple of $\rho$ locally. To see this choose $Q$ with $\rho(Q)=0$, and let $R$ be the normalized threefold. Write $A_I=\operatorname{diag}(\rho(I),0,0)$, $R(Q)=1+\lambda^2 B_Q+\cdots$. In the tame relation $R(Q)R(I)R(Q)^{-1}=R(I)^q$ the $eg$ entry of $R(I)^q-R(I)$ vanishes modulo $\lambda^4$. Indeed $3\mid q-1$, and at degree three only a multiple of $A_I$ and one of $A_I^3$ can enter, both diagonal. Comparing degree three therefore gives $[B_Q,A_I]_{eg}=-\rho(I)b(Q)=0$. Use $\tau=\rho,\ \sigma=\tau+\rho=-\rho$ and $y_{\rm m}=0$. Then $E$ contains $\sigma$ by the first torsion from $e$, and $H'$ is pure middle. Both scalar and middle lines here are ramified. This argument works on the positive field, then by sign projection. It applies also if a prior extension kills the inertia of $\rho$, by restricting the character relation and resetting the scalar as appropriate.

When both $\rho(I)$ and $\alpha(I)$ vanish, the normalized second inertia digit vanishes by the skew and rank-one argument in C14/scalar-audit.md §3. Thus $b,\beta$ are unramified. At good old inputs take an unramified scalar and $y_{\rm m}=0$, with unramified lifts. At a rank-one old split input other than the retained active one take $\tau\ne0$ unramified. The full unramified first space is available by [toric-lifts.md](toric-lifts.md) (2), since the determined inertia coefficient for any integral $W$ has valuation at least two. At a nonsplit input the odd unramified classes vanish after descent. The claim for an unramified pure $f\beta,g\beta$ uses the ordinary hypotheses on their local memberships; the old exceptional inputs being changed here are split. At any direct supplementary site with $\rho\ne0$ unramified and $\tau$ ramified, write $b=c\rho$, take $y_{\rm m}=c\tau$ and use $\alpha=\beta=0$. Then $y_{\rm m}+b=c\sigma$ is pure middle. At the split supplementary sites with $b=\rho=0$ and the common line $E=D$, any $y_{\rm m}$ on the common line works.

## 2. The coefficient at a retained active place

Take $\alpha=\rho=\tau=y_{\rm m}=0$, $\beta\ne0$, with rank-one normalized inertia. Put $z=(e_*,f_*,1)$ on the toric line as in C23/triple.md §1. The desired unramified row must lie in $z^\perp$. Thus the unique coefficient is
$$
                       k'= f_*-e_* b/\beta .                    \tag{1}
$$
The quotient uses unramified characters. In particular $k'$ can equal zero. Every row with (1) has an unramified actual lift through arbitrary length by lifting to the integral orthogonal complement in toric-lifts.md (2). For nonzero unramified $y_{\rm m}$, replace $b$ by $b+y_{\rm m}$ in (1). The concomitant marked letter must be $Y=e_*\beta+f_*y_{\rm m}$. This permits $y_{\rm m}=-b,\ Y=0$ when the coefficient in (1) was zero, since $e_* b=f_*\beta$ and $e_*^2=f_*^2=1$. It gives $k'=f_*$, but then $gy_{\rm m}$ is no longer a pure first row.

Here is the complete coefficient classification using the rational label coordinates. Let $m=v(u)$, $n=v(s)$. Both are nonzero, with $e_*=-\operatorname{sgn}m,\ f_*=-\operatorname{sgn}n$. Inverting $u$ negates $b$ and fixes $\beta$; inverting $s$ fixes $b$ and negates $\beta$, by (1) of generic.md. The criterion $k'=0$ is therefore unchanged by either inversion. In the following normalize $m,n>0$ with the characters in these coordinates. With $a=[\zeta]$ and $t_0=u/s$ put
$$
 D^{(1)}=\left[\frac{t_0-\zeta}{t_0-\zeta^2}\right].
$$
The other three first weighted sums in generic.md are all $-a$, since their terms reduce to $\pm\zeta^i$. Thus
$$
 b=D^{(1)}+a,\qquad \beta=-D^{(1)},\qquad k'=-1+b/\beta .
$$
For $m<n$ this gives $\beta=0$, so the place cannot be active. For $m>n$, $D^{(1)}=-a$, giving $b=0$ and $k'=-1$ if active. For equal valuations with an active character, $k'=0$ holds exactly if $D^{(1)}=a\ne0$. In particular the residue cardinality is $4$ or $7\bmod9$ in this last case. The remaining active equal-valuation cases have $k'=1$ when $a=0$ and $k'=-1$ when $D^{(1)}=-a\ne0$: all the symbols being compared are unramified.

In the equal-valuation case $1-t_0^3$ is a cube locally. Indeed the cross-ratio cube condition is
$$
      \frac{(t_0^3-1)(s^6t_0^3-1)}{t_0^3(1+s^3)^2}\in K_v^{\times3}.
$$
If $t_0$ reduces to a cube root of unity, then $D^{(1)}=a$. At residue $1$ this follows from $(1-\zeta)/(1-\zeta^2)=-\zeta$. At residue $\zeta^i$ for $i=1,2$, the class of $t_0-\zeta^i$ is $-[3]-2ia$ by the cube condition, and $[\zeta-\zeta^2]=-[3]$. This also gives $D^{(1)}=a$.

A concrete **local** example is $p=7,\ s=7^3,\ u=s(1-7^3/3)$ at a split embedding. The conjugate component of $u$ is its inverse. In this example $1-t_0^3\in7^3(1+7\mathbf Z_7)$, so the cross-ratio condition holds. The first two labels and zero form a triple, with the second label closer to zero. The triple edge has positive thickness, hence nontrivial rank-one monodromy by the semistable description of C23/triple.md §1. The first normalized characters vanish, since $1+s^3,1+u^3$ are cubes and $u^3-s^3$ is also a cube. The normalized third inertia entry $\psi(I)$ vanishes by $\psi=[3(s+1)(u-s)(us-1)/(u^2-u+1)]$ since $v(u-s)=6$. Meanwhile $D^{(1)}=a\ne0,\ b=\beta\ne0$, and $k'=0$. This demonstrates a local possibility only, without realizing a global cubic surface.

## 3. A vanishing criterion for $b$ above three

Normalize $s$ by inversion to have nonnegative valuation. Put $K=\mathbf Q_3(\zeta)$ with $v(\lambda)=1$. The following calculation uses $j=3(u-1)/((\zeta-\zeta^2)(u+1))$, as in C15/labels.md, so its square-root convention is explicit. Set $H=s^2-s+1$. In the adjusted coherent frame
$$
 b=\left[
 \frac{2s(1-j^2)+H(1+j^2/3)(1+j)}
      {2s(1-j^2)+H(1+j^2/3)(1-j)}
 \right] .                                                     \tag{2}
$$
This follows by expanding the three factors in generic.md, or directly by C15/labels.md (2). The exceptional denominator $u=-1$ is excluded by $u^3\ne-1$; see [characters.md](characters.md) §5.

When $u\equiv1\bmod\lambda^3$, $v(j)\ge4$. The common leading term of the numerator and denominator is $s^2+s+1$, a unit except at $s\equiv1\bmod3$, where it has depth two. At that exception $v(j)\ge6$ by the gap calculation of [border.md](border.md) §1. In all cases the quotient differs from 1 to depth at least four, so $b=0$.

When $u\equiv-1\bmod\lambda^3$, set $t=1/j$, of depth $v(u+1)-1\ge2$. After division by $Hj^3/3$, the two entries of (2) are
$$
               L\pm(1+3t^2),\qquad
         L=t(1-6s/H)+t^3(3+6s/H).
$$
For $s\equiv-1\bmod3$ one has $6s/H\equiv1\bmod3$, so $v(L)\ge4$ and the quotient differs from $-1$ to that depth. At the other residues $6s/H$ is divisible by three and $v(L)=v(t)$. This vanishes as a cube-class discrepancy except when $v(u+1)=3$, since $v(u+1)$ is odd. In that last case the quotient has nontrivial rational principal-unit class, a multiple of $[4]$. The labels then have
$$
                      v(x)=v(y)=-5,\qquad \alpha=\beta=0
$$
by their formulas and border.md §1. Thus in every case except this pole, $b=0$ on the entire original wild group. In particular this applies at all ramified-$\alpha$ wild inputs.

At $b=0$, the required wild memberships are the ordinary ones with $y_{\rm m}=0$ or in $E$, using the pure $f\beta,g\beta$ where needed. This covers the unramified borderline choices of border.md, the internal-$g$ depth-six choice there when $C=0$, and the ramified choices of C14/paired-graph.md §1. It uses the separate hypothesis excluding the ordinary adjustable exceptional case $\psi(I)\ne0$ when relying on border.md to restrict the possible nonzero wild $\beta$.

## 4. The pole and its supplementary completions

At the depth-five pole, use $C=0$ and $y_{\rm m}=0$. On the positive field $K$ or $K(i)$ the two original pair axes admit all of $\mathscr D(0)$ purely. Indeed $x-y=s^3$ with $v(s)\ge0$, and $[x]=[y]=[1-y]$. In the two disks substitute $T=v_0$ and $T=y+s^3v_0$ respectively, with $v_0$ integral, $v_0(v_0-1)$ a cube. Both distant factors have fixed class $[y]$, as the relative errors have depth at least five. Their product times the Picard coefficient is a cube by $C=0$. Each such evaluation thus gives points on the threefold model, and differences against the reference in the same disk with $v_0$ a sufficiently small nonzero cube give the pure difference of the two labels in that disk. These differences realize every scalar first class, using integral evaluations by inversion on the elliptic model. The two axes span $F$, so the full $F\mathscr D(0)$ is pure. It also exhausts the plane projection by first-space duality.

The torsion point represented by $g/\lambda^2$ is rational over the positive local field: the first action column on $g$ is zero at $C=0$. Its first Kummer is $eb+f\beta+g a_0$, where $a_0$ is the reference scalar second digit. By [wild.md](wild.md) §1 it belongs to $\mathscr D_K(0)$ and remains in the corresponding space on restriction. Since $\beta=0$, subtraction of the pure $g a_0$ proves $b\in E$. Projection to the signed grade is by the degree-two idempotent.

At a supplementary pole place of C18/unit.md, $e=3$ with $v_H(3)=6$. The restricted rational principal unit $b$ belongs to $\mathcal U_7^+$, as its depth-six digit can be removed by the cube of a depth-two unit. The middle space over the positive field is $\mathscr D(C^{-1})$. Its minus part lies in $\mathcal U_7^-$ by that note (1). The plus part is its annihilator in the plus space by scalar duality, because the Hilbert pairing is perfect between opposite signs and zero within a sign. Since $7+7>9$, Hilbert unit orthogonality gives $b\in\mathscr D(C^{-1})^+$. Alternatively, in the two-pair splitting with $C=0$ and first plane pure one can use $g/\lambda^2$ directly on the supplementary field just as above. This includes the split zero-coefficient fillers. These statements use the respective splitting hypotheses of the donor constructions. They do not require adjoining both independent cube roots of $b,\rho$.
