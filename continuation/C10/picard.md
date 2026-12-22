# C10. Explicit Picard model of the ternary neighbor and the residual class

Use the generic hypotheses of generic.md. Work over the ordered field with $D,\zeta$, and keep the same letters for reduction of the Tate lattice and the first kernel using a fixed generator. Write
$$
 \tau=\frac{3+D}{3-D},\quad d_0^3=1+\tau^3,\quad a=d_0/(1+\tau),
 \quad z_0=\frac{1-D}2=\frac{2-\tau}{1+\tau}.
$$
Thus $\alpha-\psi=[z_0],\ \alpha+\psi=[1-z_0]$. Use $t$ exclusively for the scalar digit as in generic.md, and $b$ for a representative of $m_1=t-\alpha$.

**Claim.** On the open generic family the ternary factor of the first principal neighbor of notes/h3-mixed-terminal.md §4 is the Jacobian of
$$
         W^3=b^{-1}x(x+1)(x-\tau^3)(x-(1-\tau)^3).               \tag{P}
$$
This identification uses the same Torelli and period inputs as the neighboring calculations. Its first-kernel letters in the basis $Z,E,Y$ of notes/h3-branch-neighbor.md §1 are, up to one common sign,
$$
 \begin{array}{c|cccc}
 x &0&-1&\tau^3&(1-\tau)^3\\ \hline
 P_x-P_\infty&Z&w_{-1}&w_1&w_0
 \end{array}
 \qquad w_i=Y+iE+(1+i^2)Z .
$$

## 1. Curve and norm-three map

The ternary factor has signature $(2,1)$. Its unique pure rational CM axis is generated integrally by $Z=w_1^{\rm pure}/\lambda$ of norm three, as the displayed basis in the neighbor note shows. Here uniqueness uses absence of extra generic CM factors on the mixed surface. The principal polarization is indecomposable. Indeed cycling three elliptic factors gives invariant homology, and a decomposition with stable factors must have a definite summand, lying in the pure part and necessarily a norm-one axis. Thus the Picard description of paper/picardrestriction.tex, subsection *The five branch points*, applies. In particular it is a Jacobian of a cyclic cover with four finite branch points of exponent one and a singleton of exponent two at infinity. The four finite letters relative to infinity have sum zero, span the first kernel and have pairings zero on the diagonal and one off the diagonal. This follows also from their identification with the four coordinate vectors after projection away from the constants in the negative dot product. The ordered branch points descend since the residual representation is trivial and their permutation representation is projectively faithful. The additional Torelli sign is trivial for the same reason, leaving the cubic scalar to determine.

The adjoint of the elliptic embedding $Z$ gives a degree-three deck-equivariant map from the curve to $E_b:y(y+b)=s^3$, sending $P_\infty$ to the origin. The degree is three by composing pullback and pushforward, since the degree of the polarization on the embedded elliptic curve is three. The induced map on quotient lines has degree three. Above $y=\infty$, the singleton contributes local degree two because its tangent character is the opposite of that on the elliptic curve. A finite branch point contributes degree one. The remaining three finite branch points must all occur over one other branch value because nonbranch preimages over a branch value contribute in multiples of three. The last value has one unramified-for-the-cover point of quotient degree three. Choose the sign to make that value zero.

Put the finite point over infinity at $v=0$, the triple preimage over zero at $v=1$. The quotient function is
$$
               y=b A(v-1)^3/v .
$$
The original curve is consequently
$$
                w^3=b^2 A v(A(v-1)^3+v)=c v\prod_{i}(v-r_i),
                         \qquad c=b^2 A^2 .
$$
The pullback of an elliptic branch difference between infinity and zero gives the letter at $v=0$, since the pullback of zero is a complete deck orbit. Thus this letter is $Z$ up to sign. In the ternary first-kernel coordinates the Gram matrix has $Z^2=0,E^2=Y^2=1, Z\cdot Y=1$, with the other entries zero. The three isotropic letters pairing to one with $Z$ are exactly the $w_i$ above. Label the roots accordingly.

## 2. Root differences and the parameter

For clarity, the first digit on this factor is
$$
        D_3=\begin{pmatrix}
              m_1&-\psi&-\alpha\\
              0&m&-\psi\\
              0&0&m_1
             \end{pmatrix}.
$$
Evaluate the branch functions $v,v-r_i$ on a difference between another finite branch and infinity. At infinity the leading coefficient of $v$ in the local parameter $v/w$ is $1/c$. The readings are therefore $[c r_j]$ and $[c(r_j-r_i)]$ for $j\ne i$. These are the pairings with $D_3 w_j$ up to a common sign, by the Weil-pairing evaluation as in notes/h3-mixed-terminal §1. Now $[r_i]=[A]$ since $A=-r_i/(r_i-1)^3$. Thus the first reading is $-m_1$, fixing the common sign to be negative. One may first make this comparison with a variable common scalar and then specialize it. For the second reading, use
$$
             D_3w_j=m_1w_j-(j\alpha+\psi)E-(\alpha+j\psi)Z .
$$
Consequently
$$
       [r_j-r_i]-[A]=(1+ij)\alpha+(i+j)\psi.                     \tag{2}
$$

Let $s=(r_1-1)/(r_{-1}-1)$. The three $r_i-1$ sum to zero, and $\prod_i r_i=1$. Solving gives
$$
  r_{-1}=\frac{-1}{s(s+1)},\quad r_1=\frac{-s^2}{s+1},\quad
  r_0=\frac{(s+1)^2}{s},\qquad
  A=\frac{-s^2(s+1)^2}{(s^2+s+1)^3}.
$$
Equation (2) reads
$$
 [s^3-1]=0,\qquad [(2s+1)(s^2+s+1)]=\alpha+\psi,\qquad
 [(s+2)(s^2+s+1)]=\alpha-\psi .
$$
Over the complex numbers $s$ is a function on the ordered Fermat curve by the ordered branch descent. It is nonconstant by the last equation. The first equation gives a morphism to the elliptic Fermat curve $h^3=s^3-1$, which is étale by Riemann–Hurwitz. In the last equation the support of the left side modulo three consists precisely of the three points over $s=-2$ pulled back along that morphism. The other two roots lie under triple ramification of the $s$-map, and the poles have order three. On the right the support is the three points over $\tau=2$. Therefore the morphism has degree one. The other equation similarly identifies the fibers $s=-1/2$ and $\tau=1/2$. The quotient $(2s+1)/(s+2)$ now differs from $(2\tau-1)/(2-\tau)$ by a constant, by comparison of their ordinary divisors. Hence $-s$ is a Möbius function of $\tau$, fixing $2,1/2$ and permuting the three cube roots of $-1$. The six Möbius functions permuting those roots are $\zeta^i\tau^{\pm1}$, so only the identity works. Thus $s=-\tau$.

Take $x=s(s+1)v$. The four roots become $0,-1,\tau^3,(1-\tau)^3$ in the indicated order. The new leading coefficient has class
$$
             [c]-4[s(s+1)]=-m_1
$$
since $[A]=-[s(s+1)]$. This proves (P). All the expressions are identities in the generic field and specialize wherever the Picard and lattice identifications extend and the branch roots remain distinct.

As a direct check, put $p=-\tau(1-\tau)$ and $K=\tau^2-\tau+1$. The cubic in the last three roots satisfies
$$
             (x+1)(x-\tau^3)(x-(1-\tau)^3)=(x-p)^3-K^3x .
$$
The norm-three quotient on (P) is given by
$$
        y=-b(x-p)^3/(K^3 x),\qquad s=b(x-p)W/(K^2x),
                         \qquad y(y+b)=s^3 .
$$

## 3. First projection as explicit cube tests

For a nonbranch point $R=(x,W)$ on (P), the four branch readings of $R-P_\infty$ are
$$
 [x/b],\quad[(x+1)/b],\quad[(x-\tau^3)/b],\quad[(x-(1-\tau)^3)/b].
$$
The same formulas with multiplicative norms apply to traces of points and with inverse powers to subtraction. This follows from the evaluation functions and the leading coefficient at infinity above. In particular for $t=\alpha+\psi$ take $b=P$. The residual class $\alpha Z$ of generic.md §4 requires the readings
$$
                         (0,\alpha,\alpha,\alpha)
$$
up to a common sign. A single-point sufficient test is thus the system
$$
      x=P u^3,\qquad x+1=Pq^\epsilon v_-^3,\qquad
      x-\tau^3=Pq^\epsilon v_+^3,\qquad
      x-(1-\tau)^3=Pq^\epsilon v_0^3,\qquad \epsilon=\pm1 .
$$
The product ensures that (P) holds. Failure of this test on points alone would not exclude an arbitrary divisor. The class on the ternary factor is only the first neighbor projection, so success would still require the corrections in notes/h3-mixed-terminal §5.

## 4. A local obstruction to realizing a fresh scalar by one Picard point

Suppose $a=A/B$ is rational in lowest terms, $3\mid A$, and there exists an active pole $p\ne3$ of $q$, that is, $v_p(q)<0$ of order prime to three, with $p\equiv1\pmod3$. Work over any finite extension of $k_0=\mathbf Q(\zeta,D)$ of degree prime to three, assuming the preceding Picard identification. Assume the common scalar ramifies at a fresh place: the valuation of $M=m_1=[b]$ there is nonzero modulo three, while $q,P$, the finite nonzero branch points and all their differences are units. Then **the ternary projection is not given by one point of (P) relative to infinity, up to multiplication by a nonzero first digit and addition of torsion**. This concerns point representatives only.

Write $h_a,h_b,h_c,h_e$ for the classes
$$
             [x],\quad [x+1],\quad [x-\tau^3],\quad [x-(1-\tau)^3].
$$
Here the subscripts are just the ordered letters. The four readings are these classes minus $M$. The required target $(0,-\alpha,\psi)$ in the ternary coordinates pairs with those letters as $(\psi,\alpha,-\alpha,-\psi)$. The torsion readings come from $D_3(zZ+dE+yY)$, since $M$ is independent of $\alpha,\psi$ and the triangular matrix has no constant kernel vector. Thus for some $s=\pm1$ and $z,d,y\in\mathbf F_3$ the following equations are necessary:
$$
\begin{split}
 h_a&=(1+y)M+s\psi,\\
 h_b&=(1+z-d)M+(s+d-y)\alpha+(y-d)\psi,\\
 h_c&=(1+z+d)M+(-s-d-y)\alpha+(-d-y)\psi,\\
 h_e&=(1+z-y)M-y\alpha+(-s-d)\psi .
\end{split}                                                     \tag{3}
$$
A branch point itself is torsion, whose pairing with $Z$ is a multiple of $M$, so it cannot give the target.

The four local valuations at the fresh place are all equal if $x$ is nonintegral. Otherwise at most one is nonzero since the branch points are distinct there. Their sum is the valuation of $M$ modulo three. Consequently the coefficient vector of $M$ in (3) must be a coordinate vector or $(1,1,1,1)$. Solving gives
$$
\begin{array}{c|rrr}
\text{support} & y&z&d\\ \hline
 a&0&-1&0\\
 b&-1&1&1\\
 c&-1&1&-1\\
 e&-1&-1&0\\
 \text{all}&0&0&0
\end{array}
$$

At the pole take both orderings of $D$ and over each a place of local degree prime to three. The two choices have $\psi=\alpha,-\alpha$ in some order, with $\alpha$ of nonzero valuation modulo three. Here $\tau,\ 1+\tau^3$ are units, since $D$ reduces to $\pm1$ and $\tau$ to $2$ or $1/2$. The row $a$ requires $h_b=s\alpha,h_c=-s\alpha$ although the difference of the two arguments is a unit. This contradicts the valuation triangle modulo three. In row $b$, $h_a=s\psi, h_c=-s\alpha$ give the same contradiction at $\psi=\alpha$. In row $c$ use $h_a=s\psi,h_b=s\alpha$ at $\psi=-\alpha$.

For the last two rows choose a place over three of local degree prime to three. Normalize the valuation by $v(\lambda)=1$. The ground completion is $\mathbf Q_3(\zeta)$, $\alpha=0$, and $\psi=[\zeta]$ up to sign by wild.md. In the selected extension no unit of depth strictly greater than one from 1 can have nonzero class in $\langle\psi\rangle$. Indeed a cube differing from 1 to depth exactly one would require the cube root to differ from 1 to depth $1/3$, by expansion, impossible since the ramification index is prime to three. We also have
$$
 v(1+\tau^3)=v(d_0^3)=6v_3(a)+3,\qquad
 (1-\tau)^3+1=z_0 d_0^3,
$$
where $z_0$ is a unit. In row $e$ one has $h_a=s\psi$ and $h_b=-\psi,h_c=\psi$. Since $v(x+1)\le1$ by the depth observation applied to $-x$, the ratio of the arguments for $h_c,h_b$ differs from 1 to depth greater than one, a contradiction.

In the final row $h_b=h_c=M,\ h_a=M+s\psi,\ h_e=M-s\psi$. Since $h_e-h_b$ is nonzero on the line $\langle\psi\rangle$, the ratio again forces $v(x+1)\ge v(d_0^3)-1$. Thus $-x$ is a cube by Hensel, and $M=-s\psi$. Set $T=(x+1)/d_0^3$, so that $[T]=[T-1]=-s\psi$ and $[T-z_0]=s\psi$. Write $T=\zeta^i U^3,T-1=\zeta^i V^3$ with $i\ne0\bmod3$. The equation $U^3-V^3=\zeta^{-i}$ forces $v(U)=v(V)\le-1/2$. In fact if both valuations were greater than $-1/2$, then
$$
                 (U-V)^3+3UV(U-V)=\zeta^{-i}
$$
would force $v(U-V)=0$ by comparison of valuations, and the second term would have valuation greater than one. The depth observation applied after dividing by $(U-V)^3$ excludes this. If one valuation is at most $-1/2$, equality of the two follows by cancellation. Consequently $v(T)\le-3/2$ and $(T-z_0)/T$ differs from 1 to depth at least $3/2$, contradicting the two distinct classes on the line. This completes all five cases.

The proof does not exclude an arbitrary class in the Jacobian. In particular it gives no obstruction to taking a trace of several points on the same twist. The local impossibility uses no assumption about the rank or finiteness of a Tate–Shafarevich group.
