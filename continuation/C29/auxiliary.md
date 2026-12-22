# Auxiliary scalars and their coefficients

This follows mordell.md and uses $\delta=\zeta-\zeta^2$, $K=\mathbf Q(\zeta)$. Keep the Kummer sign of generic.md. Write
$$
 U=\zeta^j u,\qquad V=\zeta^k s,\qquad v=U+U^{-1},\qquad
 U_j=[U(U-1)],\quad S_k=[V(V-1)],\quad S=[1+s^3].
$$
The unindexed $U,V$ in this file are elements, not characters. These rotations are independent over $K$, with $V$ generally nonrational. The following identities are for the cyclic model $z^3=C W(W-1)$, where an actual nonzero $W\ne1$ gives a point with prescribed first character at coefficient $[C]=-[W(W-1)]$. Indeed take $z=1$. When $W\bar W=1$, $W$ arises from the rational affine cubic $X^3+Y^3=M Z^3$ by
$$
 W=-\zeta^2\frac{X+\zeta Y}{X+\zeta^2Y},\quad W-1=\zeta\frac{X+Y}{X+\zeta^2Y},
 \quad z=\frac{Z}{X+\zeta^2Y},\qquad C=-1/M .
$$
Conversely choose $F\in K^\times$ with $F/\bar F=-\zeta W$, write $F=X+\zeta Y$ and put $Z=1$. This constructs the rational cubic with $[M]=[W(W-1)]$. In using the table below for $k\ne0$, only the calculation over $K$ is asserted.

## 1. Table of rational functions

Set
$$
 A=U^3-V^3,\quad E=U^3V^3-1,\quad N=U-V,\quad H=UV-1,\qquad
 D_i=Vv-\zeta^i V^2-\zeta^{-i}.
$$
Thus $D_i=(U-\zeta^i V)(UV-\zeta^{-i})/U$. Write
$\beta_j=\beta-j\alpha,\ \psi_j=\psi+jb-j^2\rho,\ \psi_{jk}=\psi_j+k\beta_j$.
The first and second columns of the following table are the two cube characters, with the **negative** of the third column giving the cyclic coefficient class.

| $W$ | $[W]$ | $[W(W-1)]$ |
|---|---|---|
| $A/E$ | $\alpha$ | $[s^3-1]+\rho$ |
| $-A/E$ | $\alpha$ | $[u^3-1]$ |
| $AH^3/(EN^3)$ | $\alpha$ | $\psi_{jk}+\rho+U_j+S_k$ |
| $B=\zeta D_1(V+\zeta^2)/(D_2(V+\zeta))$ | $-\beta_j$ | $S_k-\psi_{jk}$ |
| $B'=B((V+\zeta)/(V+\zeta^2))^3$ | $-\beta_j$ | $S_k-\psi_{jk}-\rho$ |
| $-B$ | $-\beta_j$ | $[(Vv+2V^2-3V+2)/D_0]$ |

The third and fourth rows implement C14's formulas, including independent rotation of $s$. The fifth row gives a second coefficient at the same first character differing by exactly $-\rho$ in the table. All statements require the displayed functions finite with $W\ne0,1$. The last row is optional and uses this additional exclusion.

To prove the table first note that $d=[A],e'=[E]$ satisfy $d+e'=2S$, $d-e'=\alpha$, and $\rho=[1+u^3]-S$. The reindexing in generic.md for $u$ gives $\beta_j,\psi_j$. On subsequently replacing $s$ by $\zeta^k s$, the weighted families there have shifts $-k,k,0,k$ on their indices and constant prefactors $1,\zeta^k,1,\zeta^k$. Hence $\beta_j$ is unchanged by $d+e'+S=0$. The second moments change the third digit by $-2k(\beta_j+[\zeta])-4k[\zeta]=k\beta_j$. In particular
$$
            \psi_{jk}=[3(V+1)D_0/(v-1)].
$$
This identity also follows by dropping the nonzero-index weights of the squared moments and using $d+e'+S=0$.

For the first two rows use $A-E=(1+U^3)(1-V^3)$ and $A+E=(U^3-1)(1+V^3)$. For the third use
$$
 AH^3-EN^3=3UV NH(U^2-1)(V^2-1),
$$
which gives the claimed sum on substitution. For the last three, $[B]=-\beta_j$ is generic.md (1). Direct expansion gives
$$
\begin{split}
 B-1&=\frac{(\zeta-1)V(V-1)(v-1)}{D_2(V+\zeta)},\\
 B'-1&=\frac{(\zeta-1)V(V^2-1)(v+2)}{D_2(V+\zeta^2)^2},\\
 B+1&=\frac{-\zeta^2(V+1)(Vv+2V^2-3V+2)}{D_2(V+\zeta)} .
\end{split}
$$
Use $D_0D_1D_2=w^3(1+V^3)^2$ and $[\zeta(\zeta-1)]=[\delta]=-[3]$, with signs ignored inside cube classes. In particular
$$
 \left[\frac{B'-1}{B-1}\right]
 =\left[(V+1)\frac{V+\zeta}{(V+\zeta^2)^2}\frac{v+2}{v-1}\right]
 =S-[1+u^3]=-\rho .
$$
If $K(W)$ is a Steinberg cochain with differential $[W]\cup[1-W]$, then $K(B')-K(B)$ has differential $\beta_j\cup\rho$. A convention with the reversed cup or negative differential uses the corresponding sign. This constructs a primitive; any link evaluation must retain local normalizations and possible nonzero cochain values.

## 2. Two lifts of the same first class on another scalar

Take $F=\delta^3\zeta^2(u^3-s^3)=X+\zeta Y,\ F'=F/(su^3)=X'+\zeta Y'$. The two rational affine points have the same $M=X^3+Y^3$, since $X+Y=-\delta^3(u^3-u^{-3})$, $X'+Y'=s^2(X+Y)$, $N(F')=N(F)/s^2$. Thus
$$
           [M]=[u^3-1]+\rho,\qquad
           \kappa(X,Y)=\kappa(X',Y')=\alpha .
$$
For the first class, use $-\zeta^2F/\bar F$ and the first two rows of the table. The norm is $3^3$ times a sign times $w^3(1+s^3)^2$, which gives the coefficient claim. This pair admits a divided difference over the opposite scalar grade. The computation in §3 was obtained together with C22.

## 3. An odd class and a sign restriction

Write $G=-\zeta F$, so $G+\bar G=X+Y$. On this model the equation is $G\bar G(G+\bar G)=M$ and inversion in the elliptic group interchanges $G,\bar G$. Let $G_C$ correspond to the third point of the line through $G$ and $\bar G'$. Put $t=(G'-\bar G)/(\bar G'-G)$. The line has equation $\bar G=tG+n$, whence the product of the three $G$ coordinates is $M/(t(1+t))$. Dividing by the conjugate relation gives
$$
     G_C/\bar G_C=t^{-3}\bar GG'/(G\bar G')
                  =\left(t^{-1}u^{-2}\right)^3.
$$
Consequently $G_C=c L^3$ with $c$ rational and $L=u^{-1}(\bar G'-G)$ up to rational scaling. Use
$$
              L=\delta\big((1+s^2)/u+s u^2\big)=l_0+\delta l_1 .
$$
Work on the open set where the displayed line is defined and the quantities below are nonzero.

For concreteness put $T=L+\bar L=2l_0,\ q=N(L),\ r=3q-T^2$. Then $M=-c^3 q^3 T r$, and the Weierstrass coordinate of the third point is $X_W=12c^2q^3$. On the opposite scalar $Y_0^2=X_0^3+16M^2$ take
$$
          X_0=4c^2 q^2 r,\qquad Y_0=\pm24c^3 q^3 r l_1 .
$$
Indeed $4r+T^2=36l_1^2$, and $(X_0^3+64M^2)/X_0^2=X_W$. This is a rational preimage up to sign under the usual degree-three isogeny, with second coordinate $Y_0(1-128M^2/X_0^3)$, as direct substitution verifies. The odd first is therefore given up to its sign and scalar torsion by
$$
        h=\left[\frac{T+6l_1}{2T}\right]=U_2-U_0+\psi_2-\psi_0
          = U_2-U_0-b-\rho .                                     \tag{2}
$$
In fact the left side is the class of $(Y_0+4M)/(8M)$ at one of the two signs. To verify (2), put $v_i=\zeta^i u+\zeta^{-i}/u,\ D^{(i)}=s v_i-s^2-1$. Then
$$
 T=\delta(u-u^{-1})D^{(0)},\qquad
 T+6l_1=2(1-\zeta^2)(\zeta u-u^{-1})D^{(2)} .
$$
Divide and use
$$
 \frac{v_2-1}{v_0-1}=\zeta^2\frac{u+1}{u+\zeta},\qquad
 \psi_2-\psi_0=\left[\frac{D^{(2)}}{D^{(0)}}\frac{v_0-1}{v_2-1}\right].
$$
The remaining factor is $\zeta(u-\zeta)/(u-1)$ up to sign.

At a coupled prime in integral.md §2 let $u\equiv\zeta^j,\ r_0=-j=\beta(I)/\alpha(I)$ and $m=v_\ell(u^3-1)$. Then only $U_{-j}$ has nonzero valuation $m$, $\rho(I)=0$, and
$$
                h(I)=(r_0-1)[M](I)-b(I)
$$
in the compatible inertia coordinate. This gives a genuine odd point with explicitly related inertia profile. In the cochain convention where the scalar first digit is $\tau=[C]=-[M]$, the class $-h+\tau$ gives $r_0\tau+b$ on inertia. The desired lower comparison in C14 instead uses $r_0\tau-b$. When $b(I)\ne0$ the discrepancy matters. No substitution of this scalar in the terminal theorem is asserted.

There is also a direct local obstruction to automatically placing $\beta$ on this latter scalar. At the split place 13 put $s=2,\ u=1+13$ at one embedding and its inverse at the other. Then $R\equiv-((1-8)/(1+8))^2\bmod13$ is a nonzero cube, so the local cross-ratio condition holds. The class $\alpha$ is zero, and $\rho$ is unramified. Taking $\zeta\equiv3\bmod13$, the fourth power of $B$ modulo 13 is 9. Thus $\beta$ is nonzero unramified. Yet $M$ has valuation 1 modulo three, so at this split place the scalar condition is the ramified line and excludes $\beta$. This checks the indicated local conditions only, without global realizability.

The script auxiliary.py verifies 32,400 table entries and (2) in 600 finite specializations. The proofs use the identities directly.
