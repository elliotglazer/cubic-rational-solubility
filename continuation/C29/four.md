# A scalar formula for the outstanding tame fourth test

Work in the equal reduced norm signed graph of §§102–103 over $\mathbf Q$, in the ordered frame. Use the old tangent and sign completions, of degree prime to three. This calculation concerns the case where $\beta|_3=0$ and **every** exceptional tame $\alpha=0,\beta\ne0$ rank-one inertia has $\psi(I)=0$. The odd character $\psi$ is defined in C29/reciprocity.md. Write $b$ for the normalized second $e,g$ digit, as in aone.tex, and $a$ for the additive cyclotomic character, normalized by
$$
            q_0=1+\lambda^2 a\bmod\lambda^3
$$
on the scalar Tate line above the positive group. Thus $a=(\chi_{3^\infty}-1)/3\bmod3$ on that group by the norm identity for the scalar action and $\lambda^2=-3$. Here $q_0$ refers to the reference coefficient, not to the local marked choice unless stated.

At tame places where $\alpha=0,\beta\ne0$, use an **unramified** graph comparison with the actual unramified scalar first digit nonzero. Such a comparison exists by C29/exceptional.md §1 with the same construction on inertia invariants at the new scalar coefficient. At unramified nonzero $\alpha$ similarly use unramified comparisons. At tame ramified $\alpha$ retain the compatible comparison, or use the choices of C29/tame.md. No comparison enters the calculation at a place where $\beta=0$ locally.

The sum in aone:four on $\beta$ for these choices is the sum of a single family of symbols, up to the common multiplicity of the original local copies, the common sign-extension degree where appropriate, and harmless convention units:
$$
 \boxed{\ \sum_{\substack{v\nmid 3\\\beta\text{ ramified}}}
        \operatorname{inv}_v\big(\beta\cup(V-l_v j_v\beta^2)
                                               +b\cup a\big),\qquad
       dV=\psi\cup\alpha,\quad
       \psi_v=l_v\beta_v,\quad \alpha_v=j_v\beta_v .\ }              \tag{1}
$$
Here $V$ is an odd cochain taken unramified outside three and the ramification of $\psi,\alpha,b,\beta$. One may work throughout over $\mathbf Q(\zeta)$ and divide the result by two. At the original tame places all formulae restrict to the given finite completions by degree multiplication. At an added place over a prime of the old set where the lines split only after extension, impose the multiplicity convention in C15/result.md §1 on the constant primitive. Additional fresh primes with the lines split give zero. Repeated coupled copies for the graph may be taken in triples, so their contribution is zero. There are no extra global twist choices in (1).

## 1. Normalized fourth cochains

Work on the positive group, so both coefficient signs identify. The normalized threefold action $R$ has first digit with vanishing $g$ row and column, normalized second $e,g$ and $f,g$ entries $b,\beta$, and normalized third $g,g$ entry $\psi$. Thus the second $g,e$ entry is $-b$ by isometry. In the normalized graph action on $T$, the top $p$ does not move through first order. The bottom $g$-entry is obtained by dividing the discrepancy of the scalar and threefold planes by $\lambda^2$ and multiplying by the metric $G$. Its action on an input with $p_f=0$ is
$$
       d_g\longmapsto d_g+\lambda(bm-\psi p_g)\pmod{\lambda^2}.
$$
Use the fixed lifts of the equal reduced norm graph in which the plane metric is diagonal, as in aone.tex. No lift of a residual coefficient introduces a carry modulo $\lambda^2$.

For $X=(d_X,m,fy-gY)$ in aone:four put $E=(d_X)_g-Y$, so $E$ is an odd cochain. Using the bottom $g$-entry just computed, the residual $D_{gf}=\beta$, and $dY=-\tau\cup\alpha$ gives
$$
 \begin{split}
        dE&=-b\cup\beta-\psi\cup\alpha-\beta\cup y,\\
        [x_\beta\cup X]&=-\beta\cup E+\beta^2\cup y .              \tag{2}
 \end{split}
$$
Indeed the $\tau$-term on the first line cancels because the mark has bottom $g$ entry $\alpha$. In the second line take $x_\beta= ((-\beta^2,-\beta)^t,0,-g\beta)$. The two terms $-\beta^2\cup y$ coming from the dual plane and the action on the bottom combine to $+\beta^2\cup y$. Superscript squares are pointwise.

Take global odd primitives
$$
                   dU=b\cup\beta,\qquad dV=\psi\cup\alpha.
$$
They exist by local degree-two injection. Indeed the second cup is locally zero by the tame computation of reciprocity.md and then reciprocity over the rational base at three. The first is locally zero at every tame place: at ramified $\alpha$ both factors are proportional to it, at other places with $\beta\ne0$ both are unramified by the tame inertia argument. At three it is zero by assumption. The primitives may be taken unramified outside the set stated in (1): after restriction to the sign field the Eisenstein integers have class number one, so degree-two injection for the group unramified off that set follows by the same class-group argument as in basejoint.tex. Project to signs by averaging. Thus $\Lambda=\beta\cup(U+V)$ has the required differential in aone:four. The class we must sum is represented locally by
$$
                    \beta\cup(E+U+V)-\beta^2\cup y .                 \tag{3}
$$

At tame $\beta$ unramified nonzero all the old characters and primitives used here are unramified under the hypotheses. At $\alpha=0$, this uses aone:oppaway, vanishing of the skew second inertia digit and the assumption on $\psi$. At $\alpha\ne0$ it uses the rank-one exclusion in reciprocity.md. Formula (3) therefore gives zero with the chosen unramified comparison there. At $\beta=0$ it vanishes literally.

## 2. The local Bockstein and the disappearance of $U$

At a tame place with $\beta$ ramified write
$$
         b=u\beta,\qquad \psi=l\beta,\qquad
         \alpha=j\beta,\qquad y=s\beta .
$$
All proportionalities follow by the scalar conditions and C29/tame.md. In particular the comparison implies $\psi(Q)=0$ on the Frobenius lift killing $\alpha$. Put
$$
        U'=U-u\beta^2,\quad V'=V-lj\beta^2,\quad
                     E'=E+(u+lj+s)\beta^2.
$$
These are characters by $d(\beta^2)=\beta\cup\beta$. If $B(\beta)$ denotes the ordinary mod-three Bockstein for the trivial $\mathbf Z/9$ extension, then
$$
         B(\beta)=-(\beta\cup\beta^2+\beta^2\cup\beta),
                 \qquad [B(\beta)]=[\beta\cup a].
$$
The first equality uses the symmetric lifts $0,1,-1$ and is immediate by substitution. For the second use the exact sequence with middle coefficients $\mu_9$. Its connecting class is zero since the map on Kummer classes is onto. With the same lifts it differs from the ordinary Bockstein by $a\cup\beta$. Thus (3) has invariant equal to that of
$$
                         \beta\cup(E'+U'+V'+s a).
$$

One can remove $U$ using the globally closed cochain
$$
                \beta\cup U-(\beta b)\cup\beta+b\cup\beta^2 .
$$
Indeed $d(\beta b)=-\beta\cup b-b\cup\beta$, giving the asserted cancellation. At the localizations considered in this section this cochain equals $\beta\cup U'+u B(\beta)$. At all other places its invariant is zero by the same unramified or vanishing argument as for (3). Subtract its global reciprocity sum. The expression remaining at each tame ramified-$\beta$ prime is
$$
                       \beta\cup\big(E'+V'+(s-u)a\big).           \tag{4}
$$

## 3. Computing $E'(Q)$ on a convenient actual lift

Let $I$ be a tame generator and put
$$
 A=\alpha(I),\quad P_0=\beta(I),\quad B=b(I),\quad T_0=\tau(I).
$$
All of $A,P_0,T_0$ are nonzero. Take $Q$ as before. Write $r=P_0/A$. By C14/result.md (6), $y(I)=rT_0-B$. First note
$$
                         \psi(I)=-B P_0/A .
$$
Indeed normalized inertia has distinct first eigenvalues $0,\pm1$, and the eigenline with zero first eigenvalue has actual eigenvalue one. Its primitive generator reducing to $g$ can be written $g+\lambda(c e+d f)\bmod\lambda^2$. The first normalized digit on $e,f$ is off-diagonal $-A$. The two second-order equations give $c=P_0/A,\ d=B/A$. The third $g$-equation is $\psi(I)-Bc-P_0 d=0$, as claimed.

Here is an explicit torsion representative for the reduced graph mark. In graph coordinates take
$$
 d_x=(L f+D g)/\lambda,\qquad m_x=M/\lambda,\qquad
 p_x=F f-(A/T_0)g/\lambda ,
$$
with lifts of the following residues:
$$
                 M=-P_0/T_0,\qquad F=P_0/A-B/T_0,\qquad D=0.
$$
To check $(I-1)x$, the coefficient of $\lambda^{-1}$ is zero by $A M+P_0A/T_0=0$. At order zero the top is $-Ag$, the middle and bottom $g$ entries are respectively
$$
        T_0M-A F-BA/T_0=P_0,\qquad
        T_0D+B M+P_0F+\psi(I)A/T_0=A .
$$
Choose $L$ to solve the remaining bottom $f$ entry, where its coefficient is $T_0\ne0$. Thus the inertia value is integral with the desired reduction.

On $Q$, normalized threefold Frobenius is $R(Q)=1+\lambda^3 B_Q$ by C29/tame.md. Its third digit preserves $g$ and has zero $g,g$ entry by the marked comparison, so its whole $g$ row and column vanish modulo $\lambda$. Moreover the normalized diagonal $g,g$ entry of $R(Q)-1$ is divisible by $\lambda^5$: the fourth digit there is zero by isometry, since the first two digits vanish and the third diagonal value has already vanished. Hence the nonscalar contribution to $(Q-1)x$ is integral with zero reduction, and its bottom $g$ contribution even vanishes modulo $\lambda^2$. Explicitly the contribution on the bottom is
$$
             -q_C(Q)\lambda G\pi_F B_Q(\lambda m_x e+p_x).
$$
Only the term from $p_{x,g}$ has negative valuation inside the parentheses and the $g,g$ entry of $B_Q$ is divisible by $\lambda^2$. The scalar part has $q_C(Q)=1+\lambda^2a(Q)\bmod\lambda^3$, since the twisting character vanishes at $Q$. Thus the Frobenius value is integral with zero reduction, proving $x\bmod T$ is a local torsion point with the required residual Kummer. Its bottom $g$ and top $g$ coefficients at $\lambda$ are $0,-a(Q)A/T_0$ respectively. Therefore
$$
                 E'(Q)=E(Q)=-a(Q)A/T_0.
$$
This convenient representative may be used in (3) by aone:cyclicchange with $\beta=r\alpha$. Finally $s-u=A/T_0+B/P_0$. Thus the character $E'+(s-u)a-u a$ vanishes at $Q$; its cup with the ramified $\beta$ has zero invariant. Inserting into (4) proves (1).

## 4. Scope

The symbol (1) is an explicit reduction, not an identity setting it equal to zero. One may normalize $\Lambda$ by subtracting the globally closed cochain in §2, so that the local summand is already the simplified one. All original invariant sums here are taken before the auxiliary switches on which $\beta=0$. In particular no independent choices of a final twist, an elliptic point and the cochains $U,V$ are required.

The special gain of the formula is that **only one primitive** with differential $\psi\cup\alpha$ remains. Its ambiguity by a global odd character with the stated ramification cancels by reciprocity when that character is unramified at nonramified-$\beta$ sites with $\beta\ne0$. Formula (1) targets the case where the original tangent comparison has $\tau=0$ at an exceptional rank-one place with $\psi(I)=0$. Merely switching there to unramified nonzero $\tau$ and assuming the old tangent fourth value is unchanged is unjustified. When some exceptional $\psi(I)\ne0$ one can instead use C29/exceptional.md §3.

## 5. A single alternating primitive

There is a cleaner equivalent of (1). The two characters $\beta,\psi$ are proportional at every place over the sign field where $\beta\ne0$, by the assumptions in this note. Their cup therefore vanishes locally everywhere. Choose a global odd cochain
$$
                      dK=\beta\cup\psi-\psi\cup\beta.
$$
Its restriction to each positive local group in the calculation is an **actual character** since the alternating product is identically zero there. One may use the same old set. Then (1) is
$$
                         \boxed{\sum_v\operatorname{inv}_v(K\cup\alpha).}       \tag{5}
$$
This equality is over the original sign field; divide by two if returning to the original rational invariants. The primitive may be changed by any global character, since its ambiguity cancels by ordinary reciprocity.

Indeed the global cochain
$$
              \beta\cup V+(\beta\psi)\cup\alpha-K\cup\alpha
$$
is closed. Its differential has coefficients $-1-1-1=0$ on $\beta\cup\psi\cup\alpha$ and $-1+1=0$ on $\psi\cup\beta\cup\alpha$. The first two terms vanish at $\beta=0$ and are unramified at unramified $\beta\ne0$ in the present setting. At a ramified site, $\psi(I)=-BP_0/A$ in §3 gives $l j=-u$. Therefore
$$
   \beta\cup V+(\beta\psi)\cup\alpha
      =\beta\cup V'+l j(\beta\cup\beta^2+\beta^2\cup\beta)
      =\beta\cup V'+u B(\beta) .
$$
Its invariant is the one in (1). Summing proves (5). In particular the unresolved vanishing is now a single triple linking symbol involving the fixed characters $\beta,\psi,\alpha$. The construction makes no claim that arbitrary such symbols vanish.
