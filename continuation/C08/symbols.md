# C08 • The degree-three symbols in the moving conductor case

These are leading-term diagnostics for C07/result.md and C08/spin.md. They do not assert a reduction of the actual higher Cassels–Tate pairing to the analytic weights of C08/octahedron.md. In particular the second-digit choices, remaining lower-degree terms, and all local normalizations matter.

## Normalization and identities

Over $K=k(\zeta)$ put $F=X+jY$, $A=a+bj$ and $D=bX-aY$, $S=bX+aY$. The capital letters here refer to the raw linear forms, with $j^2=-3$. Work modulo cubes. The original labels are
$$
             c=[X]+[Y]-[D]+R+[2u],\qquad
             M=c+[S]-[D],\qquad
             \gamma=w+\tfrac12([F]-[\bar F]),\qquad R=[N F].
$$
For this symbolic calculation scale $F$ by $N F$. This adds $R$ to all four linear-form classes, leaves $c,M,\gamma$ unchanged and makes the new norm a cube. Denote the new classes by $X,Y,D,S$ below. Ignore fixed sign constants only in this calculation. Then $F=\gamma-w$, $A$ has ordinary class $w$ and
$$
        A_0=X+Y,\qquad c=A_0-D,\qquad m=S-D,\qquad M=c+m.
$$

Use $V$ over $\mathbf F_3$ with basis $X,Y,D,S,w,\gamma$. Keep only the part of $V\otimes\Lambda^2V$ with two sign and one ordinary occurrence, via a projection $p$. The sign symbols are the first four basis vectors. For example the term $c\cup q$ with $dq=c\cup\gamma$ in (1) of spin.md has the symbol
$$
                         T=c\otimes(c\wedge\gamma).
$$
Such symbols satisfy the alternating relation, i.e. they lie in the **kernel** of exterior multiplication. One must not divide by the cyclic Jacobi tensor. In characteristic three that tensor belongs to the kernel and can be nonzero.

For a Steinberg pair $[z]=a,[1+z]=b$ define $U(a,b)=p(a\otimes(a\wedge b))$ and $V(a,b)=p(b\otimes(a\wedge b))$. These symbols have explicit higher primitives before projection. Indeed with $Y_i$ as in reverselower:flat, $P=-\sum iY_i$ and $Q=-\sum i^2 Y_i$ give
$$
                       dP=a\cup b,\qquad dQ=a^2\cup b+a\cup P
$$
by reindexing the three factors. The other orientation applies to $-1-z$ with the two labels interchanged.

Let $L=(X,Y,D,S)$ indexed from zero, $b_i=(0,0,w,-w)_i$ and $f=\gamma-w$. Define
$$
 C_{ij}=U(L_i-f+b_j,L_j-f+b_i),\quad
 B=C_{02}-C_{03}+C_{12}-C_{13}-V(m-w,\gamma-D).
$$
The $C_{ij}$ come from the linear relations on $L_i,L_j,F$, since the determinant of $L_i,F$ has ordinary component $b_i$. The final term uses $z_1=m/(\bar A/A)$ of reverselower. Write
$$
  H_0=U(c+\gamma,m+w-\gamma),\qquad H_1=V(c+\gamma,m+w-\gamma)
$$
using the paired tangent ratio and one plus that ratio. For sign vectors $x,y$ set
$$
 Q(x)=x\otimes(x\wedge w),\qquad
 J(x,y)=w\otimes(x\wedge y)+x\otimes(y\wedge w)+y\otimes(w\wedge x),
$$
and $Z=S\otimes(c\wedge w)+w\otimes(c\wedge S)$. Direct expansion gives
$$
\begin{aligned}
 T &= B-H_0+Q(A_0)-Q(D)+J(A_0,D),\\
 T+M\otimes(M\wedge\gamma)&=B+H_0-H_1-Q(A_0)+Q(D)+Z,\\
 T-M\otimes(M\wedge\gamma)&=B+H_1-J(A_0,D)-Z.
\end{aligned}
$$
The latter two combinations are relevant if one uses a common excess of sign classes on the branch and omitted elliptic axis. The first identity has both symmetric interactions between $X,Y$ and antisymmetric interactions between $X,D$ and $Y,D$. In the original variables one must replace $A_0$ by $[X]+[Y]-R$ and $D$ by $[D]+R$. This restores terms involving the moving $R$.

## Why further universal Steinberg pairs alone do not remove all interactions

Project the wedge factor to the tame residues at the linear zeros $X,Y,D,S$ in the function field of the conic, then take the ordinary projection of the residue in $K^\times/K^{\times3}$. Normalize by $w$. On $L_i\wedge w$ the result at $L_j$ is $\delta_{ij}$ up to one common sign. On $L_i\wedge\gamma$ it is $\delta_{ij}g_j$, where
$$
                           (g_X,g_Y,g_D,g_S)=(1,1,-1,0).
$$
These values follow by substitution into $F/\bar F$ at the four linear zeros. Neither $F$ nor its conjugate vanishes there. Changing the projective normalization above does not alter these residues, since its scaling factor is a unit at all four and is sign-invariant. The outer factor is projected to its four valuations. Consequently every Steinberg pair used in the wedge, even with more rational punctures, gives zero. The same holds for any wedge admitting a global primitive over the rational function field. Projection onto the indicated part does not change this assertion when carried out by conjugation, followed by residue on the fixed linear zeros and the outer valuation. In particular each of the displayed $B,H_0,H_1$ maps to zero.

For $T$ the resulting four-by-four coefficient matrix is
$$
              \begin{pmatrix}
                 1&1&1&0\\1&1&1&0\\-1&-1&-1&0\\0&0&0&0
               \end{pmatrix}.
$$
For $M\otimes(M\wedge\gamma)$ it has all four rows equal to $(1,1,-1,0)$. No linear combination with coefficient one on $T$ has only diagonal entries. Thus replacing the displayed explicit pairs with more such pairs cannot by itself produce a sum of unmixed single-output symbols. This does **not** exclude a relation after specialization, after pairing with a particular sign character and applying reciprocity, or with additional nonuniversal constructions. Nor does it identify the lower-order terms of such a relation.

Run `python3 symbols.py` to check all three identities and the three residue matrices. The older exploratory scripts `massey.py`, `hesse3.py`, `cross3.py` quotient incorrectly by the cyclic tensor and are superseded. The calculation in `free3.py` is exploratory. The present check uses only direct equality of tensors.
