# Odd-degree extension of the simultaneous incidence count

Use the notation of c24profiles.tex and $n=1$. This concerns the graph only. For odd total degree an inert rational toric place can require a nonsplit copy with $k_F=1$ even when $d=\theta=0$ and $T=1$. Consequently allow a bounded excess $j\ge0$ in $k_F-2h=3-2r+j$, leaving the stated elliptic indices fixed. In the fixed $s=0$ profiles $r=0,1$. We prove that the odd surface acquires exactly $j$ extra rows with all their $2j$ scalar projections independent modulo $B$, including the special $\gamma_-$ in $B$ when present.

## Local supply

With a sign-inert ramification of $d$, one may try the equal split profile $s=0$ since $\theta=0$ at that ramification. Take the two signs on the unramified quadratic copies and a nonsplit extension killing $d,\theta$ on the odd filler. For the latter a cubic over the original inert ramification kills $d$, since $\theta$ vanishes there. At other inert sites take a bounded odd extension killing the two characters. At a tame inert toric site with trivial scalar count its actual increment one in $k_F$. These additions are bounded. The $n=1$ wild index changes discussed with C09 are separate. In particular any changes of these copies by bounded amounts and any bounded number $j$ can be absorbed in the estimates below provided the index equalities hold.

Use $J$ split degree-twelve wild copies $P$ as in c24profiles.tex. If $d$ ramifies at a rational split prime take $8J+O(1)$ split negative copies there, plus $J+O(1)$ positive copies at the chosen $\theta=0$ prime in the two-sign case. Otherwise $\theta$ is tamely unramified, so outside the elementary alternative there is an opposite toric slope. Take $5J+O(1)$ negatives and $J/2+O(1)$ positives at a single inert ramification over its unramified quadratic extension, and $3J+O(1)$ opposite toric copies of degree at most two at a different prime. All fit in $N=12J+O(1)$, including bounded additional copies. The signs and the odd index $j$ may be fixed before increasing $J$.

The original rank-one margin proof works simultaneously on $D_F$ and $K_F$. At each split $P$ the dimension saved on an axis or the opposite slope is seven, the loss on the wild slope also seven. A negative ramification saves one in each diagonal, and the opposite toric copy saves one on the wild slope at a cost one on its opposite. Thus every direction has an arbitrarily large margin. For every nonscalar matrix $G$, even singular, the requirement $Gm$ also to belong to the local condition imposes arbitrarily many independent equations. Indeed preservation of the two distinct scalar lines on a negative ramification requires a diagonal matrix. Preservation of the wild diagonal then requires a scalar. This applies to both signs of the surface by the same local decompositions. Changes of bounded codimension and quotients by fixed rows cost bounded losses only. We take all margins larger than $j+50$ after such losses.

## Simultaneous graph

Put $M\subset(E^\vee)^2$ as in c24profiles.tex, now of dimension $2v+r-j$. If $r=1$, choose one pair $\delta\in M$ with its two components independent modulo the image of $D_1+D_2$, and with $G\delta\notin M$ for every nonscalar matrix. These choices have probability tending to one by the preceding local margins and the coordinate-projection proof in c24profiles.tex. For $r=0$ take no pair. Write $W$ for the space spanned by the selected $2r$ components, $E'=W^\perp,\ w'=w-2r$. Then
$$
  M\cap W^2=\langle\delta\rangle\quad(r=1),\qquad
  C=M^\perp\cap(E')^2,\qquad \dim C=2w'+j.
$$
The dimension follows by the annihilator formula, since $M\cap W^2$ has dimension $r$. Moreover $L_i'=L_i\cap E'$ has codimension $2r$ in $L_i$. In fact the annihilator of $L_i$ in $E^\vee$ consists of the restrictions of $D_i+A$, using $L_i$ the image of $K_i\cap A^\perp$. The chosen components are independent even modulo their sum.

Take the random $v$-plane $Z$ in $E'$ complementary to a fixed $w'$-plane containing the second input, as in c24profiles.tex. The failure probability on the first input is again at most $1/6$, or zero for coincident inputs. A given list of rank $a$ in $E'$ belongs to $Z$ with probability at most $3^{-aw'}$. Thus the expected number of projective lines in $C\cap Z^2$ is at most
$$
                          3^j/2+2\cdot3^{-j-50}.
$$
It has dimension at least $j$. The probability that it exceeds $j$ is at most the displayed expectation divided by $(3^{j+1}-1)/2$. A nonzero rank-one row occurs with probability at most $2\cdot3^{-j-50}$.

Any dependence among the $2j$ components of a basis of $C\cap Z^2$ gives a relation $x(a)=y(b)$, where $x,y$ are the two projections and $a,b$ are linear combinations of the basis rows. If $a,b$ are dependent there is a rank-one row. Otherwise there are two independent pairs sharing an entry. The number of such ordered pairs of combined rank three in $C$ is bounded by
$$
                        |C|\,3^{w'-j-50}
$$
by holding the first pair fixed and using the pure-axis margin for the second. Each such pair survives with probability at most $3^{-3w'}$. For combined rank two and no rank-one row, the second pair equals $G$ times the first for one of fewer than 81 nonscalar matrices. The intersection margin gives at most $81|C|3^{-j-50}$ possibilities with survival probability at most $3^{-2w'}$. Thus all failure probabilities together are less than one.

Finally $M^\perp$ is the image of $K_F\cap(A^\perp)^2$ in $E^2$ by the original mutual-annihilator formula. Hence $C\cap Z^2$ is exactly the extra odd surface space modulo the three fixed directions. Its dimension $j$ forces the additive dimension $2r$ by the Euler identity, with the chosen witness $\delta$ when $r=1$. This proves the assertion. It does not evaluate the terminal fourth tests against the extra odd classes or assert that they are unramified at every new site.
