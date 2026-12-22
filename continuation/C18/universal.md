# A level-independent form of the affine-centre theorem

C18 continuation, 22 December 2026. The conclusion of [residues.md](residues.md) holds for **every continuous class of degree two on the full group of triples**, with coefficients $\mathcal M=\mathbf Q_3/\mathbf Z_3(1)$. This includes all finite precisions after inflation. The theorem concerns actual classes on the indicated group. A primitive with a nonzero differential or a class given only on a subgroup of triples needs a separate extension argument.

## Theorem

Write $T$ for the free $\mathbf Z_3[\sigma]$ Tate lattice in `basejoint.tex:8–13`, $M=T/\lambda T$, $\lambda=\sigma^2-\sigma$, and write $G$ for the absolute Galois group acting through $R$ on $T$. Let
$$
 \mathscr P=\{(g,i,W):i\in\mathbf F_3,\ W\in T,\ W\bmod\lambda=\eta_g\}
$$
with multiplication using $\chi_g$ on the scalar and $\sigma^iR_g$ on translation. For $r=(1,w)$ let $H_r$ be its stabilizer under the affine action. Restrict a class $\xi\in H^2_{\mathrm{cts}}(\mathscr P,\mathcal M)$ to
$$
                (i,g)\longmapsto (g,i,(1-\sigma^iR_g)\widetilde w),
                \qquad (i,g)\in\mu_3\rtimes H_r.
$$
Modulo inflation from $H_r$, this is the cup of the scalar with an ordinary character $\alpha_r$ of $H_r$ with values in $\mathbf F_3$, by the split cyclic argument of `basejoint.tex:399–422`. Changing the lift conjugates by a translation in $\lambda T$ and has no effect. If all 27 geometric line characters are zero then **all 243 characters are zero**.

## Proof of the polynomial property

Fix a line $A$ and $H=H_A\cap\ker\chi$. Put $a=w_A$. Subtracting $(1-\sigma^iR_g)\widetilde a$ from $W$ identifies the inverse image of $H$ in $\mathscr P$ with
$$
             U\rtimes(\langle s\rangle\times H),\qquad
             U=\lambda T,\quad s\text{ acts by }\sigma .
$$
Denote the resulting translation cocycle by $Z$. At the centre $a+d$, its section is $Z=(1-\sigma^i R_g)v$, where $v$ lifts $d$. We show that the scalar characters at fixed $d$ extend to degree at most two polynomials $q_g(d)$ obeying
$$
                  q_{gh}(d)=q_g(\rho_h d)+q_h(d).             \tag{1}
$$

**The commutator term.** On the subgroup $U$ the coefficient action is trivial, and the commutator of the extension defined by $\xi$ gives a continuous alternating form $b:U\times U\to\mathcal M$. It is invariant under $s$ and equivariant under $H$. There is an alternating deck-invariant form $\mathbb B:T\times T\to\mathcal M$ restricting to $b$. Indeed pull $b$ back by $\lambda$ in both entries, obtaining $b'$ on $T$. Divide $b'$ by three in the group of deck-invariant alternating forms. To justify divisibility, use the unimodular deck-invariant Tate form $e$ to write $b'(x,y)=e(Px,y)\bmod\mathbf Z_3(1)$ for $P:T\to T[1/3]/T$. Deck invariance implies $P$ is $\mathbf Z_3[\sigma]$-linear. Lift on a free basis to $\widetilde P:T\to T[1/3]$. The alternating part of $e(\widetilde P x,y)/3$ gives the required $\mathbb B$ modulo $\mathbf Z_3(1)$. In fact
$$
       \mathbb B(\lambda x,\lambda y)=3\mathbb B(x,y)
                    = b'(x,y)=b(\lambda x,\lambda y)
$$
by $\lambda^\dagger=-\lambda$. Thus $\mathbb C=d\mathbb B$ kills two inputs from $U$, equivalently it has level at most two. This bound comes from commutator invariance, with no bound on the initial class or form.

Consequently $F=\tfrac12\mathbb B_0(Z_{01},Z_{12})$ is a cocycle and its commutator on $U$ is $b$. Its scalar-first character at a fixed $d$ is
$$
                   q^{F}_g(d)=\tfrac12\mathbb C_g(R_gv,\lambda R_gv).
$$
For clarity, taking $D_i$ to be the transport of $v$, the differential of $\mathbb B_i(D_i,D_j)$ gives $2F\equiv\mathbb C_{01}(D_1,Z_{12})$. At $(i,g),(j,h)$ on the section this is $\mathbb C_g(R_gv,R_gv-\sigma^jR_{gh}v)$. Modulo inflation only $-j\mathbb C_g(R_gv,\lambda R_gv)$ remains, since $h$ fixes $d$ and $\mathbb C$ has level at most two. Switching cup order proves the formula. For arbitrary $d$ its right hand side is independent of lift and quadratic, with values in $\mu_3$. It satisfies (1) by $\mathbb C_{gh}=\mathbb C_g+g\mathbb C_h$ and the choice of $H$.

**The split translation term.** The class $\xi-F$ defines an extension whose inverse image of $U$ is abelian. Choose a continuous homomorphic lift $u\mapsto t(u)$. Such a lift exists since a continuous cocycle on the compact translation group factors through a finite quotient. The resulting abelian extension of a finite abelian group by a divisible group splits by lifting cyclic generators and correcting their orders. Pull this splitting back to $U$. Choose also a lift $\widehat s$ of order three, possible by divisibility and the trivial scalar action on $\mathcal M$.

Initially $\widehat s\,t(u)\,\widehat s^{-1}=f_s(u)t(\sigma u)$ for an additive continuous $f_s$ with values in $\mathcal M$, written multiplicatively as a factor. Changing $t$ by a character $p$ with $p((\sigma-1)u)=f_s(u)$ kills this factor. Such $p$ exists since $\sigma-1$ is injective on $U$ with open image and $\mathcal M$ is divisible. Extending a continuous character from an open subgroup in this way preserves continuity. This step uses the full Tate lattice even when the original class comes from a finite quotient.

For lifts $\widehat g$ of $g\in H$ write
$$
 \widehat g\,\widehat s\,\widehat g^{-1}=c_g\widehat s,\qquad
 \widehat g\,t(u)\,\widehat g^{-1}=f_g(u)t(R_g u).
$$
Here $c_g\in\mu_3$. The factors are independent of the choice of lift. Commuting the two conjugation actions shows $f_g(\sigma u)=f_g(u)$. Therefore $f_g$ factors through $U/(\sigma-1)U$ and takes values in $\mu_3$. Since $H$ fixes $\mu_3$ the composition rules, now additive, are
$$
             c_{gh}=c_g+c_h,\qquad f_{gh}(u)=f_g(R_hu)+f_h(u).
$$
Take $S(v)=t((1-\sigma)v)\widehat s$. It has order three, and conjugating by $t(u)$ sends $S(v)$ to $S(v+u)$. Conjugation by $\widehat g$ sends $S(v)$ to $(c_g+f_g((1-\sigma)v))S(R_g v)$. If $\rho_gd=d$ then $v-R_gv\in U$ and $t(v-R_gv)\widehat g$ lifts precisely the section value at $(0,g)$. Its conjugation on $S(v)$ therefore has the same central factor. With the scalar in the first slot the commutator has the opposite sign, giving
$$
                 q^{\rm lin}_g(d)=-c_g-f_g((1-\sigma)v).
$$
This expression for all $d$ is affine linear and satisfies (1). Hence $q=q^F+q^{\rm lin}$ proves the polynomial assertion.

The rank-21 and rank-9 calculations and the norm argument in [residues.md](residues.md), under “Two interpolation calculations and the norm”, now prove the theorem. The scalar character on a negative element or on a pair interchange is recovered from any power of exponent prime to three, so the use of $H$ loses no cases. This proof applies verbatim after inflating any class on the corresponding finite-precision triples.

## Exact scope

The result removes the derivative-level restriction for an actual continuous two-cocycle on the full group. In particular it applies to any higher formula which descends to that group, even if its given presentation involves derivatives of higher level. On the translation subgroup the commutator is automatically invariant, forcing the effective derivative bound after choosing a representative. By contrast a higher pairing defined only on triples satisfying $W\bmod\lambda^m=X_m(g)$ for an already fixed lower cocycle has a smaller translation group. The splitting over the stabilizer of $A$ and the availability of all scalar sections then need fresh justification. The theorem alone gives no license to vary a lower mark or to prescribe a second local Kummer row. These are distinct hypotheses in the proposed applications.
