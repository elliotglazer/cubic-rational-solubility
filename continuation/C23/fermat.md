# C23. Exact toric reading from the residual Fermat cubic

This completes the true tie in C23/triple.md, including a toric prime where the reference third scalar digit vanishes. Use the frame and formulas of C29/generic.md, with $\lambda=\zeta^2-\zeta$ for the **point** deck transformation $Y\mapsto\zeta Y$. The order of the finite labels is $x,y,0,1$. Let $u^3=x/(1-y)$, $s^3=x-y$, $u\bar u=1$, and take the rational $r$ with
$$
         r^3=-\frac{(1-s^3/u^3)(1-u^3s^3)}{(1+s^3)^2}.
$$
The existence of $r$ is the cross-ratio cube condition. The formulas assume the scalar normalization and graph identification used in those notes.

At a tame toric place as in §§1–2 of triple.md, assume the normalized first and second matrices vanish locally. This includes all the toric places with nonzero third monodromy in the dependent case of C29/four.md by triple.md §1 and the exclusion of the exceptional $\beta$ readings. Write $m=v(u)$ and $n=v(s)$, both nonzero. In this note $Q$ means arithmetic Frobenius, $q$ the residue cardinality and $F$ the residue field. The **full local characters** satisfy
$$
       \boxed{\qquad
           \phi=[u]+\operatorname{sgn}(m)\big(\psi+[3(1+r)]\big).
            \qquad}                                                   \tag{1}
$$
The sign at the conjugate place uses the fixed signed frame for $g$ through two letters. As in triple.md the equality remains valid if the third monodromy vanishes but the saturated toric line exists and the first and second matrices vanish. In that instance all the third entries are unramified.

## 1. The true tie

First take $m=n>0$ with $t=s/u$ reducing to an element with $t^3\ne1$ in $F$. Put $V=-r$ in the residue field. Thus $t^3+V^3=1$ and $t,V$ are units. The triple labels are $0,x,y$. With coordinate $X=T/x$ they reduce to $0,1,h$ where $h=1-t^3$. The genus-one component has an elliptic coordinate
$$
                       Y_E=(h-1)X/(X-h)
$$
taking the labels $0,x,y$ to $0,-1,\infty$ and the three attachments over $X=\infty$ to $-t^3$. In these coordinates its equation is the reference curve
$$
                     E:\quad X_E^3=Y_E(Y_E+1).
$$
Indeed the twist is trivial since the three attachments are rational and $Y_E(Y_E+1)=-t^3 V^3$ at them. The deck acts on $X_E$ by $\zeta$. Let $P=(0,0)$, so the three labels are $P,-P,O$ as points on $E$. Choose $A_0=(-tV,-t^3)$ as attachment, and $A_i=\zeta^i A_0$. On the outer rational component write $B_i$ for the corresponding nodes.

Recall from triple.md §2 that $q\equiv1\bmod9$ and the normalized $C(Q)$ has eigenvalue $c=-b_3(Q)$ on $z=(-1,-1,1)$. Here $b_3=-[3]$ in the convention of this note. For the sign, the reference curve is good outside three, so this odd character is a multiple of $[3]$ by the Eisenstein class calculation of C29/wild.md. At the prime $\zeta\mapsto2\bmod7$, Frobenius has trace $-1$ and norm seven by counting on $E$. The eigenvalue as an Eisenstein endomorphism is $(-1-3\lambda)/2$ since this choice vanishes on tangent space modulo that prime, while the other does not. This gives $b_3(Q)=1/2=-1$ as opposed to $[3](Q)=1$.

Let $\mathscr F:T^3+V^3=1$ be the smooth Fermat cubic, with origin $O_F=(1,0)$ and $R=(0,1)$. Let $X_F=(t,V)-O_F$. The morphism
$$
                  (T,V)\longmapsto(-TV,-T^3)
$$
to $E$ sends $O_F$ to $-P$. Translating its image by $P$ gives an isogeny $\pi:\mathscr F\to E$ of degree three with kernel the three points $V=0$. The automorphism $V\mapsto\zeta V$ fixes $O_F$, and $\pi$ intertwines it with the deck on $E$. In particular the kernel is $\mathscr F[\lambda]$. There is an equivariant isomorphism $\iota:\mathscr F\to E$ over $F$ such that
$$
                  (\zeta-1)\pi=3\iota,\qquad
                  \pi=-\zeta\lambda\iota .
$$
Indeed the left side of the first equality has degree nine and kills $\mathscr F[3]$, and the second follows from $\lambda=\zeta(\zeta-1)$ and $\lambda^2=-3$. Here $\pi(R)=-P$, so $\lambda\iota(R)=P$.

Write $L=(1-T)/(1-V)$. Its divisor on the Fermat cubic is $3(O_F-R)$, and its regularized values at $O_F,R,(1:-1:0)$ have classes $-[3],[3],0$, respectively, by expansion at those flexes. The goal is the equality
$$
                       (\phi+\psi)(Q)=-[L(t,V)](Q).              \tag{2}
$$
It suffices on Frobenius since $\phi(I)=-\psi(I)$ by the toric matrix.

### When $[3](Q)\ne0$

The result of triple.md §4 says $A_0$ differs by a point of order prime to three from one of $P,-P,O$. Write it as $jP$ modulo prime-to-three points. The three cases $j=1,-1,0$ give the pairs $x,y$ or $y,0$ or $x,0$ in the table of §3 there. Thus $(\phi+\psi)(Q)=-j[3](Q)$. Each of the three indicated Fermat flexes maps to $-P,P,O$ respectively under the untranslated morphism. The difference of $(t,V)$ from the corresponding flex maps under $\pi$ to a point of order prime to three. Its three-primary part therefore belongs to $\mathscr F[\lambda]$, hence is divisible by three in $\mathscr F(F)$ since the full $\lambda^3$-torsion is rational there. Evaluation of $L$ modulo cubes is the same on two points with difference divisible by three, by its divisor formula and Weil reciprocity. The three displayed flex values prove (2).

### When $[3](Q)=0$

Here both $E[9]$ and $\mu_9$ are rational. The generalized Jacobian $G$ of the special fiber has torus kernel and elliptic quotient $E$. The divisibility of triple.md §4 gives
$$
     D=A_1-A_0=(\zeta-1)\pi(X_F)=3\iota(X_F)\in\lambda^3 E(F).
$$
Hence $\iota(X_F)\in\lambda E(F)$: after dividing the indicated identity by three the possible $E[3]$ discrepancy is itself in $\lambda E(F)$ since $E[\lambda^3]$ is rational. Thus the ordinary three-Kummer character of $\iota(X_F)$ takes values in $E[\lambda]$.

Take $U\in E[9]$ with $\lambda^3 U=-P$ and $W\in G[9]$ above $U$, over an algebraic closure. The residual vector $w=P_0-P_x$ has coordinates $(1,0,1)$ and specializes to $P-(-P)=-P$ in $E$. Consequently $\lambda^3 W$ equals $w$ up to the toric line. As $q_0(Q)=1\bmod\lambda^4$ and $C(Q)z=0$, the element $(Q-1)W$ equals the residual vector $C(Q)w$. This lies on the toric line and its $g$ coordinate is $k=(\phi+\psi)(Q)$ by symmetry.

We verify this coefficient and its sign by gluing. Use gluing scalars from the elliptic fibers to the rational fibers at corresponding nodes, and take the character given by the ratio of the scalars at nodes one and zero. The class $z=P_1-P_\infty$ has character value $\zeta$, since on the rational component a function with that divisor is $Y/T$ in the reduction $Y^3=T^3(T-1)$, and the two nodes are related by the deck. The convention here uses the gluing of the divisor line bundle $\mathcal O(P_1-P_\infty)$ after multiplying by this function on the rational component. If a rational divisor $D_U$ represents $U$ away from the nodes and $\operatorname{div} f_U=9D_U$, the ninth power of the gluing ratio for the lift $W$ equals $f_U(A_1)/f_U(A_0)$. Applying Frobenius to this ratio therefore gives
$$
          \zeta^k= e_9(U,\kappa_9(D)(Q))
                  =e_3(3U,\kappa_3(\iota(X_F))(Q)).
$$
The first equality uses the convention in triple.md §4: the character on a point $T$ is $H(B+T)/H(B)$ for $\operatorname{div} H=[9]^*D_U$. The second equality follows also from the same function definition, since $\kappa_9(3Y)=\kappa_3(Y)$ in $E[3]\subset E[9]$, and restricting the former pairing to this subgroup uses $3U$.

Now $\lambda(3U)=-\lambda^3U=P=\lambda\iota(R)$. Since $E[\lambda]$ pairs trivially with itself under $e_3$, we may replace $3U$ by $\iota(R)$. Transporting to the Fermat cubic yields the Tate evaluation for $R-O_F$, the **inverse** of $L$ normalized at $O_F$. Its normalizing value $1/3$ is a cube in this case. This proves (2) also here.

## 2. The other cases and the local formula

For all $m,n>0$ put $t=s/u$ before reducing. The formula of C29/generic.md gives
$$
                       \psi=[3u(1-t)]
$$
as local classes, since the remaining units reduce to cubes. Thus (2) proves (1) in the true tie. For the remaining cases use
$$
            1+r^3=\frac{t^3(1+u^3)^2}{(1+s^3)^2}.
$$
The classes of $\zeta$ and $-1$ are zero locally, and $[1-\zeta^i]=-[3]$ for $i=1,2$ since $q\equiv1\bmod9$.

* If $m<n$ then $t$ is small, and $[1+r]=-[3]$. For $r\to-1$ use the displayed identity divided by $1-r+r^2$ reducing to three. For the two other limits use $[1-\zeta^i]$. Thus $[(1-t)/(1+r)]=[3]$.
* If $m>n$ then $t$ has a pole, $r/t$ reduces to a cube root of unity, and $[(1-t)/(1+r)]=0$.
* If $m=n$ and $t^3$ reduces to one, then $r$ is small. The equality for $r^3$ implies that $1-t^3$ is a cube. Thus $[1-t]=-[3]$ by the same two possibilities as in the first bullet.

These are exactly the three rows of §3 of triple.md with $e_*=-1$, proving (1) for $m,n>0$. At $m>0,n<0$ permute the pairs and also exchange both within-pair labels to make $s$ into $s^{-1}$ with $u$ unchanged. This replaces $T$ by $(x-T)/s^3$, sending the old labels $0,1,x,y$ to the new order $x',y',0',1'$. The residual signs on $e,g$ are both reversed, so $\phi,\psi$ are unchanged. The expression for $r^3$ is unchanged as well. The normalized third digit has no transport ambiguity under such relabelings here, since the lower matrices are zero. Finally $m<0$ follows by conjugation: $\phi$ is additive and $\psi$ odd as characters, so their Kummer representatives are anti-invariant and invariant respectively. Thus (1) follows at every indicated toric place.

Equation (1) gives the toric contribution in a form suitable for the reciprocal comparisons of C29 and C15. It imposes no restriction yet on the total of the off-support corrections.
