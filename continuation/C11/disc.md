# C11 · A whole-disc strengthening at an isolated simple pole

Provisional continuation of `pole.md`, 22 December 2026. Assume exactly the simple inverse-disc hypothesis of §2 there. The disc is over a finite unramified extension of $\mathbf Q_3$ but here **all its geometric points** are considered. Keep $g=1/(3u)$, $R=z/u$, $\delta=3g^2$, $\sigma=1+\delta$, $J=1/D=\delta/\sigma$, $H=R^3/\sigma^2-1$, $t=\sigma/R$.

There is no pole of $t$ anywhere in the open disc $v(g)>-1/2$, i.e. $v(u)<-1/2$, including the centre $g=0$. More precisely in the first case of `pole.md` we have $R\sim1$ throughout this disc. In its second case $v(R)<0$ throughout, allowing poles. No degree bound is assumed. The proof uses the availability of $g$ itself as disc coordinate and does not give this conclusion for an arbitrary ramified component over the disc.

## 1. A residue obstruction for a varying elliptic chart

A rational residue line over $k=\overline{\mathbf F}_3$ cannot support a nonconstant pair in
$$
                 Y^2=aX^3+bX,\qquad ab\ne0,
$$
since this is smooth elliptic. Nor can it support a solution in $k(G)$ of
$$
                 Y^2=aX^3+bX+cG,\qquad abc\ne0 .              \tag{1}
$$
Indeed the generic affine coordinate ring in the second case is factorial by eliminating $G$ and localizing $k[X,Y]$. Infinity is its only omitted point. Hence the projective elliptic curve has trivial degree-zero divisor class group over $k(G)$ and only its point at infinity is rational. These arguments also apply with an additive constant on the right, by translating $X$ over $k$.

The signed equation gives the square up to the fixed scalar three
$$
\begin{split}
  Q(H,J)&=N(S-1)-\operatorname{Tr}(S-1)^2/4\\
        &=H^3+\tfrac34H^2+9J(1+H)(1+3H/2)
                                      -\tfrac{81}{4}J^2(1+H)^2 .
\end{split}                                                     \tag{2}
$$
Thus $Q$ is a square after extending constants. We use geometric Gauss valuations on discs. Scaling by $3^d$ for rational $d$ means any consistent choices of powers over the algebraic closure.

In the following argument, if a function has valuation $\nu$ at a disc and a nonconstant residue after scaling, and the incoming direction has nonzero value or a pole, each zero of the residue gives a finite direction entering valuation $>\nu$. We will use such a direction to find a zero of $Q$ in a specified open subdomain. Here is a justification of the elementary maximum-principle step. Take the component of the strict inequality for the coordinate in question inside that direction. The boundary points are radii where the valuation is again equal to the threshold with nonconstant residue, including the given incoming boundary. On these radii the displayed leading polynomial for $Q$ has constant valuation, but the valuation inside is strictly larger. If $Q$ had no zero there then its inverse would violate the maximum principle. Equivalently one may take the finite tree spanned by the zeros and poles of the coordinate and of $Q$, with the Gauss boundary added. The valuation of $Q$ is affine between its branching points, and the sum of its outgoing slopes is zero away from zeros and poles by the divisor formula on the rational residue lines. It cannot have an interior maximum above its common boundary value without a zero. The functions have only finitely many zeros and poles in the disc under consideration, whose closure lies in the analytic coordinate chart. This also justifies the argument with several deleted subdiscs.

## 2. The band $-1/2<v(g)<0$

The central Gauss valuation at each radius $b=v(g)$ in this band satisfies
$$
            3v(R-1)\ne l=1+2b\in(0,1)
$$
by `pole.md`, §3. We show the same strict side persists throughout the geometric points in this annulus. If not, in a nonzero finite direction of a central Gauss valuation there is a first crossing with $3v(R-1)=l$ and nonconstant residue of the scaled $R-1$. Throughout this direction $\delta$ has constant leading term. The incoming value of the scaled coordinate is zero or infinity. The residue of $H/3^l$ therefore has the form $C^3+c_0$ with $C$ nonconstant, $c_0\ne0$, and takes zero in a finite direction. Here (2) has valuation $3l$ at the crossing, and in the component $v(H)>l$ it has larger valuation. All its boundaries have the same generic valuation $3l$, since $J$ has fixed valuation $l$. By §1 there is a point $P$ inside this component with $Q=0$.

At $P$, comparing terms of (2) shows
$$
  v(H_P)=h=(2+l)/3<1,\qquad
  v(Q_H)=1+h,\qquad v(Q_J)=2 .
$$
Consider the concentric discs around $P$ and the first threshold reached as they expand, among
$$
       v(H-H_P)=n=(1+h)/2,\qquad
       v(J-J_P)=m=3n-2=(1+l)/2 .
$$
These are strictly above $l$, and at least one threshold is reached by the boundary of the component. In particular the variation of $J$ up to this point is a linear term to leading order in $g-g_P$, since $v(g-g_P)>b$ in this direction. Explicitly $v(J-J_P)=1+b+v(g-g_P)$. If its threshold is reached the scaled residue $G$ of $J-J_P$ therefore generates the residue field of the disc.

Expand (2) and divide by weight $3n$. The leading terms are the cube and a nonzero linear term in the scaled displacement $X$ of $H$, and a nonzero multiple of $G$ if present. Indeed the quadratic coefficient in the displacement of $H$ has valuation at least one, and $1+2n>3n$. The mixed and higher $J$ terms have greater valuation. The result is (1) or its constant version. At least one of the scaled variables is nonconstant by the incoming slope at first contact, impossible by §1.

This reasoning also works for a side direction at $v(g)=0$ by the simpler calculation of `wild.md`, §1. There the threshold $v(R-1)=1/3$ with constant nonzero $\bar g$ and nonconstant scaled residue of $R-1$ would immediately yield a nonconstant rational map to a smooth elliptic curve.

## 3. The band $v(g)>0$

At every central Gauss valuation with $b=v(g)>0$, the inequality $v(R-1)\ne1/3$ follows from `pole.md`, §1. Suppose there is a first crossing with nonconstant scaled reduction on a side disc of the central valuation. On this disc $g$ has fixed leading term and $v(g-g_P)>b$ for any centre $P$ in it. Choose $r_0^3=1/4$, so $v(r_0-1)=1/3$. The scaled residue of $R-1$ at the crossing takes the leading value of $r_0-1$ in a finite direction, by the same incoming argument.

It is useful to clear the square in (2) in a different way. Up to a nonzero square over the extended constants it is
$$
 \mathcal F=(1-R^3)^2(1-4R^3)+2(1-3R^3)E+E^2,
 \qquad E=9g^2(1+2R^3)+27g^4+27g^6 .
$$
This follows by expanding $(\sigma^3+3(2\sigma-3)R^3)^2-4R^9$. At the crossing $\mathcal F$ has valuation three, and in $v(R-r_0)>1/3$ the valuation is larger. Indeed there $v(1-R^3)=1$, $v(1+2R^3)=1$ and $v(1-4R^3)>1$. At every boundary with nonconstant scaled displacement and $v(R-r_0)=1/3$ the first term has valuation three and the correction terms have greater valuation. Thus §1 supplies a point $P$ in this component with $\mathcal F=0$.

Now expand on concentric discs about $P$ to first contact with
$$
                   v(R-R_P)=1/2\quad\text{or}\quad
                   v(g^2-g_P^2)=1/2 .
$$
The first threshold is above $1/3$ and must be reached on the way to the boundary unless the other occurs first. At the second threshold the variation of $g^2$ is linear to leading order in $g-g_P$ and hence generates the rational residue field after scaling. If $b\ge1/4$, this threshold cannot occur in the open side disc.

With $X$ the displacement of $R$ scaled to weight $1/2$, the leading displacement of $R^3$ at weight $3/2$ has both a nonzero cubic and a nonzero linear term in $X$. Multiplying by $-4(1-R_P^3)^2$ gives the terms of weight $7/2$ in the first summand of $\mathcal F$. Changes in the square factor have higher weight since $v(1-4R_P^3)>1$. The only possible further term of weight $7/2$ comes from $9(1+2R_P^3)(g^2-g_P^2)$ in $E$ multiplied by $2(1-3R_P^3)$, whose coefficient after scaling is nonzero. All terms involving a further factor of $g_P^2$ or of its displacement have larger valuation. Again the reduction gives the contradiction of §1.

## 4. Conclusion

In the first case of `pole.md`, the central Gauss inequalities are $3v(R-1)>1+2b$ for $-1/2<b<0$ and $v(R-1)>1/3$ for $b\ge0$. They therefore hold on every side disc by §§2–3. Thus $R\sim1$ throughout the disc, including the centre by continuity. In the second case the opposite strict inequalities hold, in particular $R-1$ never vanishes. Its inverse is analytic throughout the open disc, also at poles of $R$. At the bounding Gauss valuation $v(g)=-1/2$, $v(R)<0$ by the high-pole alternative there. Applying the maximum principle to $1/(R-1)$ yields $v(R-1)<0$ throughout. This gives the asserted whole-disc alternatives and the absence of poles of $t$.
