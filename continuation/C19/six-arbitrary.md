# Six arbitrary branch points at a split active prime

Here the branch orbits may have any degrees, including three and six. The local input is at a single split prime away from three. The ground field $k$ is a number field, $K/k$ quadratic, $F=K(\zeta)$, $\zeta=\zeta_3$, with $\tau$ extending the ordering involution and fixing $\zeta$. Put $\mathcal O=\mathbf Z[\zeta]$, $\lambda=\zeta-\zeta^2$.

**Proposition.** Let $b\in K^\times,\ c\in k^\times$. Assume there is a place of $F$ with completion $\mathbf Q_p$, $p>7$, such that
$$
             v(b)=v(c)\ne v(\bar b)\quad\bmod3.                 \tag{1}
$$
Here the equality and inequality are both modulo three. If the cube class of $T\in k(t)^\times$ has between one and six geometric branch points, the two curves
$$
       E_{bT},\quad E_{cT},\qquad E_a:\ y(y+a)=x^3
$$
cannot both have nontorsion sections over $F(t)$.

For instance take the rational denominator setting $b=qP,\ c=1/q$. At a split active rational prime $p>7$, choose the ordering with $\psi=\alpha$, so that the first two valuations in (1) are $-v(q)$ and the third is zero modulo three. This proposition concerns generic sections and makes no inference about the ranks of individual members. It uses no assumption on the degrees of fields of definition of the branches. [The preceding bound](six-branches.md) applies without (1) when these degrees are prime to three.

## 1. Rational projectors and the last line

Suppose the sections exist and put $C:w^3=T(t)$ in its smooth projective model. The three constants
$$
                       b_1=b,\qquad b_2=\bar b,\qquad b_3=c
$$
have pairwise distinct cube classes in $F$, by (1) and its conjugate. We have three nonconstant maps $f_i:C\to E_{b_i}$ with the deck action $\delta:w\mapsto\zeta w$ acting on their targets by $(x,y)\mapsto(\zeta x,y)$, as in [six-branches.md](six-branches.md) §1. Use conjugate maps for the first two. They yield mutually orthogonal symmetric rational projectors $e_i=f_i^*f_{i,*}/\deg f_i$ on $A=\operatorname{Jac} C$, as in §3 there. Write $L_i$ for the corresponding elliptic factors up to isogeny, or their Tate lines as appropriate. We always use the deck action on divisors to define the $\mathcal O$-action on $A$.

The three elliptic differentials pull back to independent $\zeta$-differentials on $C$, by the product isogeny onto these three factors. For $n_\pm$ branches with multiplicities $\pm1\bmod3$ the dimension of that eigenspace is $(2n_++n_-)/3-1$. Indeed move infinity off the branches and use a polynomial model with $n_+$ simple and $n_-$ double roots. The regular differentials in question are $f(t)\,dt/w^2$, with $f$ a polynomial divisible by the product of the double-root factors and of degree at most $2(n_++2n_-)/3-2$. Thus all six branches must occur and must have multiplicity $+1\bmod3$. The genus is four and the two eigenspace dimensions are $3,1$.

The remaining elliptic line $L_4$ is defined over $F$ by the rational projector $1-e_1-e_2-e_3$, and carries the **inverse** deck action on its differential. In particular it is a $j=0$ elliptic curve over $F$, hence a sextic twist of the reference $E_1$ (the curve with constant parameter one). Conjugation by a lift of $\tau$ exchanges $e_1,e_2$ and fixes $e_3,e_4$. For the last assertion the conjugate third image still has the forward action and is isogenous over $F$ to $E_c$. Its projections to the first two factors vanish by the distinct twists, and its projection to the fourth vanishes by the differential actions. Thus it is the third image, and the symmetric projector is unique.

At every prime of $\mathcal O$ away from three both $e_1,e_2$ are integral on the Tate lattice, by the character argument of [six-branches.md](six-branches.md) §3. In brief, on each such component the first three characters are distinct modulo that prime. A first line with a nonintegral projector would have to share its residual character with the last line, since otherwise Galois operators separating the characters give the integral projector. The same would hold for the conjugate line on that very component, which is impossible. An everywhere integral symmetric elliptic projector would split the principally polarized Jacobian, impossible as in §4 there. Consequently
$$
              e_1,\ e_2\ \text{both fail to be integral at three}.       \tag{2}
$$

## 2. The Hermitian lattice

Put $R=\mathbf Z_3[\zeta]$. The lattice $\Lambda=T_3 A$ is free of rank four over $R$. Fix a trivialization for the values of the alternating Weil form $\Psi$ of the principal polarization. The Hermitian form, linear in the first variable, is
$$
                  H(x,y)=\Psi(\zeta x,y)+(1+\zeta)\Psi(x,y).
$$
It is unimodular because $\Psi$ is, and the coefficient of $\zeta$ in $H$ recovers $\Psi$. The adjoint of $\zeta$ for $\Psi$ is $\bar\zeta$. In particular the rational lines above are $H$-orthogonal. The determinant of $H$ in an $R$-basis is a unit congruent to $-1\bmod3$.

For the last assertion first use integral homology over $\mathbf C$. It is free over the Eisenstein integers since these form a principal ideal domain and there is no deck-invariant part. The same formula defines a unimodular Hermitian form there. Its determinant is a rational integral unit, and negative since the signature is $(3,1)$ or $(1,3)$. In detail, with $I$ the complex structure, the deck action on the two real summands is $-1/2\pm\sqrt3 I/2$; the signs of $\Psi(\zeta x,x)$ there are opposite by positivity of the polarization. The complex multiplicities on these summands are three and one by §1. Transport to $T_3 A$ using the complex torsion description. The choice of a generator for the Tate twist changes the determinant by a fourth power of a unit, and basis changes by norms of units, all one modulo three.

For each $i$ let $v_i$ generate the primitive line $\Lambda\cap L_i$, writing
$$
                      H(v_i,v_i)=3^{a_i}u_i,\qquad
                        u_i\in\mathbf Z_3^\times,\quad a_i\ge0.
$$
Self-duality of $\Lambda$ gives $e_i\Lambda=3^{-a_i}R v_i$, since the pairing of a primitive vector with the lattice fills $R$. Thus $a_1,a_2\ge1$ by (2). Conjugation gives $a_1=a_2$, $u_1\equiv u_2\bmod3$, since a lift of $\tau$ preserves the deck action and its Weil multiplier is one modulo three.

## 3. The first two lines and their discriminant

Let $t_p$ be a tame inertia element at the place (1), chosen so its cubic tame character is nontrivial and any quadratic character there is trivial on it. Only its action on the three-adic realization is needed for now. Since the reference curve has good reduction there, the four characters at this element are roots $r_i\in\mu_3$, with
$$
                            r_1=r_3\ne r_2.                     \tag{3}
$$
This follows directly by untwisting through cube roots for the first three factors and a sixth root for the fourth. On the inverse line use the inverse identification of $\mathcal O$ with the reference scalars. The same roots act on every $\mathcal O$-component away from $p$. For a lift $\widetilde\tau$ of the ordering involution, the element
$\widetilde\tau t_p\widetilde\tau^{-1}t_p^{-1}$
acts on the four lines by $(\zeta,\zeta^{-1},1,1)$, replacing it by its inverse if needed. Call this operator $U$. Since $(U-1)(U-\zeta^{-1})$ is a unit times $\lambda^2 e_1$, and similarly for $e_2$, we obtain
$$
                                a_1=a_2=1.
$$

Let $B=\Lambda\cap(L_1+L_2)$. On these two lines $U-\zeta^{-1}$ is a unit times $\lambda e_1$. Hence $R v_1+R v_2\subset B\subset\lambda^{-1}(R v_1+R v_2)$. The quotient over the first lattice has no coordinate axis by primitivity. It is nonzero since $(U-1)\Lambda\subset B$ projects to $\lambda^{-1}R v_1$. Consequently
$$
                 B=R v_1+R v_2+R w,\qquad
                        w=(v_1+xv_2)/\lambda,\quad x\in R^\times .
$$
Its determinant has three-adic valuation one, and $H(w,w)=u_1+N(x)u_2$ is a unit. The discriminant module $B^\#/B$, where the superscript denotes Hermitian dual, is cyclic isomorphic to $R/3R$. A generator is the class of $z=(v_1-xv_2)/3$. Indeed its pairings with $v_i,w$ are integral by $u_1\equiv N(x)u_2\bmod3$, and $\lambda z\notin B$. The action of $t_p$ on this cyclic module is
$$
                               (r_1+r_2)/2\bmod 3R.             \tag{4}
$$
Subtract this scalar times $z$ from $t_p z$: the difference is a multiple of $w$ since $r_1-r_2\in\lambda R$. In particular (4) is distinct from $r_3\bmod 3R$, by (3) and $v_\lambda(r_1-r_2)=1$.

## 4. The other two lines

Put $D=\Lambda\cap(L_3+L_4)$. The two primitive orthogonal sublattices have isomorphic discriminant modules with the same Galois action: explicitly $\Lambda/(B+D)$ maps isomorphically to each by projection. Projection fills each dual by self-duality of $\Lambda$ and primitivity of the corresponding sublattice, which lets an integral linear functional extend. Thus $D^\#/D$ is cyclic of type $R/3R$ with action (4).

In particular $r_4\ne r_3$, since otherwise $t_p$ acts by $r_3$ on the entire rational complement. The two distinct roots differ by a unit times $\lambda$. Acting by $t_p-r_i$ on $D$ shows, just as for $B$, that
$$
               R v_3+R v_4\subset D\subset\lambda^{-1}(R v_3+R v_4).
$$
We claim the first inclusion is an equality. If strict, the quotient is one line with both components nonzero, so $D$ contains $w'=(v_3+yv_4)/\lambda$ for a unit $y$. Pairing with $v_3,v_4$ forces $a_3,a_4\ge1$. The determinant valuation of $D$ is one, so $a_3+a_4-1=1$ and $a_3=a_4=1$.

This would imply $u_3u_4\equiv-1\bmod3$. In fact the rational determinant in the basis $v_1,\ldots,v_4$ differs from the determinant of $\Lambda$ by a norm. The unit part of a local norm is one modulo three, since $N(\lambda)=3$ and every unit reduces to a square after norm. Also $u_1u_2\equiv1\bmod3$. Thus $H(w',w')=u_3+N(y)u_4$ is divisible by three. All pairings of $w'$ and $v_4$ now lie in $\lambda R$, contradicting the cyclic discriminant module of $D$: in that basis the Gram matrix is zero modulo $\lambda$, so its cokernel needs two generators.

Therefore $D=R v_3+R v_4$ and $a_3+a_4=1$. If $a_3=1$, the discriminant module would have scalar $r_3$, contrary to (4). Consequently
$$
                     a_3=0,\qquad r_4\ne r_3.                    \tag{5}
$$
In particular $e_3$ is integral at three.

## 5. Integrality of the third projector everywhere

Away from three and $p$, (5) separates the third and fourth residual characters by $t_p$. The first two are already separated from the third by their cubic ratios. The character argument of §1 makes $e_3$ integral on every such component.

At $p$ one has $p\equiv1\bmod3$ because $\mathbf Q_p$ contains $\zeta$. The reference curve has good reduction. On its two $p$-adic components the inertia characters are the trivial and cyclotomic characters, in some order. Indeed one of the prime factors of $p$ in $\mathcal O$ acts on the good model with unit differential, so its power kernels are étale and the corresponding Tate module is unramified. The determinant is cyclotomic by the Weil pairing. On a fixed component the third and fourth lines use **opposite** reference characters since their deck orientations are opposite. After multiplication by twist characters of order dividing six the residual characters remain distinct: the mod-$p$ cyclotomic character of inertia over $\mathbf Q_p$ has order $p-1>6$. Thus $e_3$ is integral here too.

We have obtained an everywhere integral symmetric elliptic projector on the Jacobian, the contradiction of §1. This proves the proposition.
