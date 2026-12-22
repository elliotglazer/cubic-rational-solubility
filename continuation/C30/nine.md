# The second splitting field from the plane equation alone

Assume the hypotheses of `row.md`, with the two cubic characters independent over $K=\mathbf Q(s,\zeta)$. Write $L=K(\omega)$ for the row field and $D=9-8h^3$. We prove
$$
                        C(\mathbf Q(\sqrt[3]{D}))\ne\varnothing .
$$
The proof constructs a degree-nine pencil and its cubic cover on the explicit equation. It uses no period-lattice assumption. The point field here is cubic. The result does not give prime-to-three descent to a rational point.

## 1. Three functions and two twisted sections

Use the normalized plane of `row.md` §1. Divide its equation by $A_*$ and put $c=A_0/A_*=D,\ a=A_1/A_*,\ b=A_2/A_*$, so
$$
        c Z^3+a x^3+b y^3=3Zxy,\qquad a+b+c=3 .
$$
The chords are $C_i=Z+\zeta^{-i}x+\zeta^i y$. Put $l=(c+\zeta a+\zeta^2 b)/3,\ r=(c+\zeta^2a+\zeta b)/3$. The normalized tangents and three functions are
$$
   L_i=l C_{i+1}+r C_{i-1},\qquad t_i=L_i/C_i,\qquad
   \mathcal N=cab-1=-\frac{(D-1)^2}{D-8}.
$$
Then
$$
         \sum t_i=-3,\qquad\prod t_i=\mathcal N,\qquad
             3D(D-8)lr=(D-1)^2(D^2-9D+9).
$$
The first identity is the weighted derivative calculation in `row.md`. For the second expand $\prod L_i$, use the first identity and $l^3+r^3-3lr=cab-1$. In particular $lr\ne0$, since $D$ is rational and $D=1$ is excluded.

Set $Y=\omega^2/(2h)$, so $Y^3=s(2s-1)/(2-s)$. The row generator sends $Y$ to $Y/\zeta$ and the indices of all the $C_i,L_i,t_i$ forward by one. Write $\ell'_i=k_i\ell_i/q_0=T_*+e_i C_i$ as in `row.md` (the $e_i$ in that formula will not be used separately), and let $n=\prod_i\ell'_i$. This is a section of $3H_C$ over K, with reduced divisor the nine grid points. Here $H_C$ is the plane class. The degree-six pencil identity is
$$
                             \sum_i t_i\ell'_i=0 .
$$

For a primitive cube root w define
$$
 \begin{split}
 p_0&=2w-(4+3w)s-(4+w)s^2-2w s^3,\\
 p_1&=2+6w+(5+7w)s+(1-w)s^2-(2+2w)s^3,\\
 p_2&=4+(4-4w)s-(1+2w)s^2-(1-2w)s^3,\\
 v(w,u)&=\frac{p_0+p_1u+p_2u^2/s}{2(s-1)(s+w)^2}.
 \end{split}
$$
The denominator at $s=-w$ corresponds to $D=6,\ H=3/8$, impossible for rational h. Put
$$
 \begin{split}
 d_i&=v(\zeta,Y\zeta^{-i}),\qquad b_i=d_i+l,\qquad
 a_i=(d_i b_{i+1}+l^2)/r,\\
 Q_i&=C_{i+1}(t_i+a_i)+b_i C_{i-1}.
 \end{split}
$$
Define the sharp quantities by the same formulae replacing $\zeta$ by $\zeta^{-1}$, interchanging $l,r$, and reversing the indices of C and t. Thus $d_i^\sharp=v(\zeta^{-1},Y\zeta^i)$ and $Q_i^\sharp=C_{-i-1}(t_{-i}+a_i^\sharp)+b_i^\sharp C_{-i+1}$. This substitution is a formal operation on the formulae.

The coefficient identities needed are
$$
            \prod_i d_i=\mathcal N,\qquad
            d_i a_{i+1}=r^2+l(a_i-3),                            \tag{1}
$$
and their sharp versions. See §4 for exact verification. Substitution using $\sum t_i=-3$ gives
$$
           d_iQ_{i+1}=t_{i+1}Q_i,\qquad
           d_i^\sharp Q_{i+1}^\sharp=t_{-i-1}Q_i^\sharp .
$$
For example in the first formula replace $L_{i+1} t_i$ by
$l C_{i-1}(-3-t_{i+1}-t_{i-1})+r L_i$, and compare the resulting $C_i,C_{i-1}, C_{i-1}t_{i+1}$ terms.

The rational linear section $Q_0$ has a simple pole at $D_1$, vanishes at $D_0$, and is regular elsewhere by $\operatorname{div}(t_0)=2D_0-D_1-D_2$. It therefore defines a section of $H_C+D_1-D_0$, with zero divisor $B_+$ in that bundle. Likewise $Q_0^\sharp$ defines $B_-$ in $H_C+D_2-D_0$. In particular
$$
           S=\frac{t_1}{t_0}Q_0^3,\qquad
           S'=\frac{t_2}{t_0}(Q_0^\sharp)^3
$$
are ordinary cubic sections with divisors $3B_+,3B_-$, and
$B_\pm\sim H_C\pm\tau$ for $\tau=[D_1-D_0]$. They are nonzero and independent. Equality up to scalar would give $2\tau=0$.

## 2. The degree-nine identity and twist

Put
$$
 \begin{split}
 G&=1+\frac{d_2^\sharp}{d_0}
             +\frac{d_2^\sharp d_1^\sharp}{d_0d_1},\\
 T&=\frac{(s^2-s+1)^4(2s^2+3s+2)^2}
                {(s+1)^2(2s-1)(2-s)(2s^2+s+2)}.
 \end{split}
$$
The additional denominator $2s^2+s+2=0$ corresponds to $D=3,\ H=3/4$, also excluded. We have the exact identities
$$
 \boxed{\qquad n=\alpha S+\beta S',\qquad
           \alpha\beta=\frac{D}{H}\left(\frac{GT}{108}\right)^3 .
                         \qquad}                                 \tag{2}
$$
Here $\alpha,\beta\in L$ are the unique coefficients in the first identity. The polynomial check of both identities is given in §4. Since n has nine simple zeros, neither coefficient vanishes and the two sections have no common zero. They define the degree-nine pencil.

Each summand in (2) is defined over K. Indeed the row rotation $\rho$ sends $S$ to $\mathcal N S/d_0^3$, and $S'$ to $(d_2^\sharp)^3 S'/\mathcal N$, by the recurrences in §1. Uniqueness in (2) then gives the assertion. Moreover
$$
           \widehat Q=\frac{TG}{108h}\frac{Q_0Q_0^\sharp}{t_0}
$$
is a section of $2H_C$ over K with divisor $B_++B_-$. In fact $\rho G=(d_0/d_2^\sharp)G$, and the other factor transforms by the inverse. Thus for $v=\alpha S$ we have
$$
                    v(n-v)=D\mathcal N\,\widehat Q^3.             \tag{3}
$$

## 3. The two maps on the cubic cover

Use the smooth cyclic cover $\pi:\widetilde C\to C,\ W^3=n$, with building line bundle $H_C$. It has nine ramification points over the grid, and genus ten. For $m\in K^\times$ use the elliptic curve
$$
          E_m:\quad X_0+X_1+X_2=0,\qquad X_0X_1X_2=m Z_0^3
$$
with a fixed point for $Z_0\mapsto\zeta Z_0$ as origin. The maps in the indicated projective coordinates are
$$
 \begin{split}
 g:\widetilde C&\longrightarrow E_{\mathcal N},&
             &(t_0\ell'_0,t_1\ell'_1,t_2\ell'_2,W),\\
 y:\widetilde C&\longrightarrow E_{D\mathcal N},&
             &(n,-v,v-n,W\widehat Q).
 \end{split}
$$
They extend from the dense open by properness. The first is defined over K up to a target translation, since the cyclic coordinate permutation has no geometric fixed point on $E_{\mathcal N}$ and is therefore a translation. The second is defined over K. The maps commute with the deck rotations. Their degrees are six and nine by the degrees on the quotients, since source and target quotient maps both have degree three.

On the Jacobians the mixed homomorphism $g_* y^*$ is zero. Indeed it is defined over K, while $\operatorname{Hom}_K(E_{D\mathcal N},E_{\mathcal N})=0$. After adjoining $\sqrt[3]D$ the curves are isomorphic, and their geometric endomorphisms are defined over K on either model since $\zeta\in K$. The relative cubic twisting character is nontrivial by independence. It follows that after identification over $K'=K(\sqrt[3]D)$, both maps $g\pm y$ have degree fifteen.

For completeness choose the fixed origin for y to be $X_0=0$, and choose the target labels $0,Q,-Q$ so g sends the reduced row $\widetilde\Delta_i$ to $iQ$. All nine branch points go to zero by y. As in `contact.md` §6,
$$
 g^*[Q-0]=[\widetilde\Delta_1-\widetilde\Delta_0]+\pi^*\tau,\qquad
 y^*[Q-0]=\pm\pi^*\tau.
$$
These follow directly from the divisors in §§1–2 and the equality between the ramification divisor and $\pi^*H_C$ in the Picard group. Choose $k=g\pm y$ giving cancellation. Its three fixed target fibres downstairs have divisors $\Delta_i+3D_i^k$, $\deg D_i^k=4$. Indeed the maps are equivariant and at a branch point the local degree is $1\bmod3$, since a uniformizer on source and target has the same deck character. Therefore $\pi^*[D_1^k-D_0^k]=0$, and similarly for the other differences by translating the labels. Pullback is injective on degree-zero classes by the decomposition of $\pi_*\mathcal O_{\widetilde C}$ into $\mathcal O_C,\mathcal O_C(-H_C),\mathcal O_C(-2H_C)$. The common degree-four class is invariant over $K'$ since the three divisors are permuted there. Its difference with $H_C$ is a rational point of $\operatorname{Pic}^1(C)$, and hence a $K'$-point of C. Restricting the field to $\mathbf Q(\sqrt[3]D)$ costs a degree prime to three. The norm of this point divisor and the plane class give a degree-one class over that cubic by Bézout, proving the claim.

## 4. Exact polynomial verification

The dependency-free script `check_nine.py` implements the following verification, with recorded output in `degree-nine.txt`. Run `python3 check_nine.py 600`. The coefficients below involve only $s,Y,\zeta$ with $\zeta^2+\zeta+1=0,\ Y^3=s(2s-1)/(2-s)$. For integer specializations the script uses the six-dimensional algebra in basis $1,\zeta,J,\zeta J,J^2,\zeta J^2$, where $J=(2-s)Y,\ J^3=s(2s-1)(2-s)^2$. No inversion in the J factor is used. These calculations remain valid even when the specialized algebra has zero divisors.

To check (2), multiply $n,S,S'$ by $L_0 C_0^2 C_1 C_2$. The resulting homogeneous degree-eight forms are
$$
 \begin{split}
    n L_0 C_0^2 C_1 C_2,\qquad
    L_1 C_2\big(C_1(L_0+a_0C_0)+b_0 C_0 C_2\big)^3,\qquad
    L_2 C_1\big(C_2(L_0+a_0^\sharp C_0)+b_0^\sharp C_0 C_1\big)^3 .
 \end{split}
$$
Reduce the three forms using $c Z^3=3Zxy-a x^3-b y^3$, giving 24-entry coefficient columns $U,V,W'$. For the first two entries use the minors $P=[U,W'], Q=[V,U], R=[V,W']$. The script verifies $R U=P V+Q W'$ in every entry, and
$$
             P Q=\frac{D}{H}\left(\frac{GT}{108}\right)^3 R^2 .
$$
The minor R is nonzero at the integer samples, hence nonzero in the generic field. These identities therefore prove the two statements in (2) generically. They also hold on using any other pair of entries, by the same generic identities in the field. Clearing denominators then specializes them at every allowed parameter, where some pair has nonzero minor by independence.

Here are explicit bounds ensuring this is an exact identity test. Give $s,J$ weights $1,2$. Reduction of $J^3$ cannot increase weighted degree. Record bounds $(u,v)$ for numerator weighted degree and denominator degree in s over $\mathbf Q(\zeta)$. The entries $a,b,c,l,r$ have common denominator $6s(s^2-1)$ and bounds $(4,3)$. The $d_i$ have common denominator $2s(s-1)(s+\zeta)^2(2-s)^2$ and bounds $(7,6)$. The $b_i$ have bounds $(10,9)$ and $a_i$ have bounds $(20,19)$. For the latter use the squared denominator of $d_i$, the common denominator of $l,r$ and the numerator of r. This is a common denominator with the same bounds for $a_i,b_i,l,r$. Sharp versions obey the same bounds. The formulae in (1) are within these bounds after the indicated multiplication and clearing, with degree less than 60.

For $\ell'_i$ use the expressions in `row.md` in the form
$$
 \begin{split}
 B&=1+Y^{-3}=1+(2-s)/(s(2s-1)),\qquad X_i=sY\zeta^{-i},\\
 t_Z&=(1+s^3)(1-1/c),\qquad
      t_x=(a-1)B X_0^2,\qquad t_y=(b-1)B X_0,\\
 \ell'_i&=t_ZZ+t_x x+t_y y+
                   (1+s^3+B(X_i+X_i^2)-t_Z)C_i.
 \end{split}
$$
A common denominator is the product of $s(2s-1)(2-s)^2,\ 6s(s^2-1),\ 2(1+s)^2$, giving $(14,9)$. Thus the degree-eight forms have bounds $(46,30),(64,60),(64,60)$. Each reduction of a monomial of Z-degree at least three decreases that degree by at least two. Three simultaneous rounds suffice, each increasing the bounds by at most $(4,4)$. The resulting U therefore has bounds $(58,42)$ and each of $V,W'$ has bounds $(76,72)$. The relation $R U=P V+Q W'$ clears with degree at most $58+76+76=210$.

Finally use $G=1+(d_2^\sharp d_1d_2+d_2^\sharp d_1^\sharp d_2)/\mathcal N$ and the explicit $\mathcal N$. The common denominator of the numerator terms uses the square of each of the d and sharp-d denominators. This gives bounds $(30,28)$ for G and $(128,104)$ for $D(GT/108)^3/H$, since T has bounds $(12,6)$ and $D/H=16(s+1)^2/((2s-1)(2-s))$. The two sides of the product identity after clearing denominators have degrees at most
$$
        2(58+76)+2\cdot72+104=516,\qquad
        4\cdot76+2\cdot42+128=516 .
$$
The 600 distinct integers $s=3,\ldots,602$ exceed all these bounds. The checks use exact integer coefficients and common rational denominators at each integer. Thus they prove the required identities over the function field, not just at a list of numerical examples.
