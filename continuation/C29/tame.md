# C29. Both tame scalar signs are available at the original completions

This strengthens the marked comparison part of paper/middledirections.tex in the ordered diagonal case of §102. It concerns the original split local field, without first extending its residue field. It uses existence of a marked comparison on *one* scalar choice, as supplied by the tangent direction. It does not imply that both signs satisfy the additional pure two-letter requirements.

Let a tame place be split in the sign, with $A=\alpha(I)\ne0$ on an inertia generator. Assume $\beta=r\alpha$ locally, as is necessary when both nonzero additive characters lie on the same scalar line. Fix a Frobenius $Q$ with $\alpha(Q)=\beta(Q)=0$. Work with the signed graph and equal reduced norms $e,f,g$ of C14 §4. Denote the threefold lattice by $P$ and the graph by
$$
 T=\{(m e+p/\lambda,\ p/\lambda+\lambda G^{-1}d)\}.
$$
In particular the second projection is the scalar pair. Let $R$ denote the actual inertia on $T$. Write $q_C$ for the actual scalar Frobenius on either elliptic copy, and $Q_P$ for the Frobenius on $P$. At each candidate scalar choice prescribe
$$
                     \tau(I)=t\in\{A,-A\},\qquad\tau(Q)=0 .
$$
These are independent local cubic prescriptions; in particular $q_C=1\bmod\lambda^2$, and the inertia eigenvalue on the pair is a cube root $s_t$ with $(s_t-1)/\lambda\equiv t$. Normalizing by the scalar removes all dependence on this choice in the threefold operators.

## A sign-free Frobenius test

Assume the tame inertia facts of scalaraway:all, as in C14 §4. The first digit on $P$ after scalar normalization is
$$
 N=\begin{pmatrix}0&-A&0\\-A&0&0\\0&0&0\end{pmatrix}.
$$
Indeed the two nonzero eigenvalues of the block have product $-A^2=-1$ in the residue field and come from cube roots, so are $1,-1$ and the opposition digit is zero. The three distinct eigenvalues of the normalized inertia are precisely the three cube roots. Thus $R^3=1$ also on $T$, and the fixed space $V$ over the fraction field is one-dimensional, lying on $P$. Frobenius commutes with inertia since the residue cardinality is one modulo three. Its normalized first digit has the form $\operatorname{diag}(\rho(Q),0,0)$ and commutes with $N$, hence vanishes. Its normalized second digit is skew adjoint by the common similitude and commutes with the self-adjoint $N$ of simple spectrum, hence vanishes too. Put
$$
                   q_C^{-1}Q_P=1+\lambda^3 B .
$$
The integral operator $B$ is independent of $t$, and $B\bmod\lambda$ commutes with $N$. In particular it sends $g$ to a multiple of $g$. Write $B_{gg}$ for that multiple modulo $\lambda$.

**Claim.** The mark $\eta$ is locally Kummer for a candidate sign exactly when $B_{gg}=0$. In particular if either sign works, both do.

Take a primitive inertia-fixed $v\in P$. Its reduction belongs to the kernel of $N+t$, with nonzero $f$ component and zero $g$ component. The primitive fixed vector in $T$ is $(\lambda v,0)$, with coordinates $m=\lambda v_e,\ p=\lambda^2v_F,\ d=-Gv_F$. It reduces to the bottom $f$ line. This vector pairs trivially modulo $\lambda$ with $\eta(I)$, whose top is $-Ag$. By unimodularity, lift $\eta(I)$ to a $Y\in T\cap V^\perp$. On $V^\perp$, $R^2+R+1=0$, so define
$$
               x=-(R+2)Y/3,\qquad (R-1)x=Y.
$$
Write $x=(d_x,m_x,p_x)$ in graph coordinates. Then $\lambda^2x$ is integral with reduction
$$
               (R-1)\eta(I)\in\mathbf F_3 f_{\rm bottom}
$$
by aone:action. In particular $\lambda^2 m_x=0\bmod\lambda$ and $\lambda p_x$ is integral. Applying the equation for $Y$ on the elliptic pair gives
$$
 \lambda(p_x+\lambda^2G^{-1}d_x)
      =\frac{\lambda}{s_t-1}(p_Y+\lambda^2G^{-1}d_Y),
       \qquad \lambda p_x\equiv-Ag/t\bmod\lambda .
$$

Now $(Q-1)x=(q_C-1)x+q_C(\lambda^3B(m_x e+p_x/\lambda),0)$. The first term is integral and reduces to the bottom $f$ line. Write $z=q_C\lambda^3B(m_x e+p_x/\lambda)\in\lambda P$. The term $(z,0)$ has graph coordinates $m=z_e,p=\lambda z_F,d=-Gz_F/\lambda$. Hence it too is integral and reduces to the bottom vector
$$
           -G\pi_F B\big(\lambda^2m_x e+\lambda p_x\big)
                        = (A/t) G_{gg}B_{gg} g \pmod{\lambda}.
$$
Changing the lift $Y$ within the indicated congruence and perpendicularity makes no change to this last expression.

If $B_{gg}=0$, the discrepancy $(Q-1)x\bmod\lambda$ is along the fixed generator. Add to $x$ a suitable rational vector in $V$ to kill that remaining discrepancy. This is possible because $Q-1$ is invertible on $V$; otherwise there would be invariant vectors on the rational Tate module over the local field, contradicting finiteness of local three-primary torsion. The correction leaves $(R-1)x=Y$ unchanged. The class $x\bmod T$ is a local torsion point. Its Kummer cocycle $(h-1)x$ agrees with $\eta$ modulo $\lambda$ on inertia and $Q$, hence everywhere. This gives all required higher continuations by the graph projection, including the fourth letter.

Conversely, the local Kummer condition away from three is generated by three-primary torsion, as in middledirections:coupled. A torsion representative $x'$ for the mark may be changed by a member of $T$ so its cocycle agrees *literally* with $\eta$ modulo $\lambda$. Take $Y=(R-1)x'$. Then $x'$ differs from the above $x$ by a member of $V$. The difference of Frobenius discrepancies is integral and in $V$, and so reduces to the bottom $f$ line. Since $\eta(Q)=0$, the bottom $g$ term must vanish. This proves necessity.

## Consequence for the local pure trials

Under the original scalar memberships, the given tangent comparison has one of the candidate signs. Indeed the split scalar Kummer line contains both the ramified $\alpha$ and the scalar torsion character $\tau$; if $\tau=0$ the scalar is the good reference case and has an unramified line, impossible. Thus $B_{gg}=0$, and the sign may be chosen as desired. The four-letter local value for $\beta$ is unchanged by aone:cyclicchange because $\beta=r\alpha$.

In the graph notation of C14 §4 put $B_0=b(I)$. The scalar divided $g$ kernel and the threefold divided $g$ kernel agree at first order. Their second difference on the threefold has middle $b$, plane $f\beta$, with zero Frobenius, using the vanishing first and second normalized Frobenius digits above. It belongs to the first threefold Kummer space exactly when
$$
                            B_0=-rt .
$$
This is the ramified relation of middledirections:coupled, and in this case the whole difference is $-r t_e$ locally. Subtracting its multiple by $\lambda$ gives a pure two-letter trial for the scalar torsion. Thus **every** scalar two-letter Kummer has a pure $g$ trial: its first letter is a multiple of the scalar torsion, and any change of second letter is a multiple of the local scalar line on $g$. At split places the grades identify. In particular this treats $g\alpha,g\beta,gy$ simultaneously using the actual comparison letters. Subtraction of the $g\alpha$ trial gives the required first row $u_*=(\beta,fy)$ on the opposite grade. The initial scalar sign prescriptions are local data for a later common twist, not separate terminal twists.

Combining with result.md (2)–(3), the necessary condition $j+c_0=0$ if and only if $k=0$ at every tame place with $A\ne0$ is sufficient for these original *local* pure trials and compatible marked lifts, when the scalar memberships and the one marked tangent comparison hold as above. This does not treat the non-coupled primes, the original completions above three, or the remaining global simultaneous conditions.
