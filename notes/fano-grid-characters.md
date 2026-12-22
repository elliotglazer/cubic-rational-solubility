# Characters of the two contact grids

Research note, 22 December 2026. This continues fano-grid-converse.md and fano-gale-transverse.md. Coordinates here are **Gale coordinates**, not the coordinates of the Picard curve. Everything in the character calculation is geometric, over the complex function field. Fixed constants and prime-to-three signs require separate attention over a number field.

For alternative (III) in fano-gale-transverse.md write
\[
 h=rx,\qquad m=rx^3,\qquad D=(h+2)m-(2h+1),\qquad
 s=D/(h-1),\qquad o=(h^3-m)/(m-1).
\]
The relative cubic character of the two majority elliptic axes, in the orientation below, has class
\[
                  [\psi]=[m s].
\]
Where the characters agree, the remaining determinant on the rank-three summand, modulo its sign, has class
\[
                  [\rho]=[o/s].
\]
The latter identifies the usual first-order opposition whenever the three diagonal entries have first digits $a,h',h'$ and opposition is $a-h'$ in characteristic three. Inverting all characters changes neither vanishing criterion. After adjoining $R$ with $R^3=r$, the three cube roots of $m,s,o$ therefore include the two character covers.

The descent in §3 uses a rank computation for the infinitesimal period map, so it requires no witness with prescribed arithmetic image.

## 1. One contact grid

Take monic triples with roots $u_i,v_j$ of $T_0^3-3T_0-A,T_0^3-3T_0-B$. Let
\[
 Z_i=P(u_i)/(3u_i^2-3),\quad W_j=P(v_j)/(3v_j^2-3),\qquad
 F=\alpha\prod Z_i-\beta\prod W_j.
\]
By the converse note, in the cyclic threefold $F=w^3$ the axis is given by the form extracting the quadratic coefficient $q$ of $P$. The resulting elliptic subsystem is flat. For example the curves of the converse note give a relative abelian subvariety on a dense smooth-stratified open by taking sums of the images of the Jacobians of their normalized components after a finite cover. The quotient is unique by the prescribed one-form. It descends as a line of the local system and extends across omitted smooth fibres by local constancy. Its monodromy consists of units of the Eisenstein integers since it comes from a polarized rank-one subsystem with the cubic action.

Our convention records a line with connection $-d\log K/3$ by $[K]$, so that a horizontal section is obtained by multiplying by $K^{1/3}$. For sixth-root monodromy we use the cubic part, namely the square of the character followed by inversion. Then
\[
                    K_F\ \sim\ (A-B)(\beta-\alpha)/(\alpha\beta)
                    \tag{1}
\]
where $\sim$ denotes equality modulo cubes. This holds also for triples normalized to a common linear coefficient $-3b$, $b\ne0$. Rescaling a parameter by a square root of $b$ changes $A-B$ by a cube and rescales the six weights in the first two relations by a common scalar, whose cube is absorbed in the equation. Pullback to an extension of degree prime to three detects the character.

Here are exact details and a calculation certificate. Write
\[
 P=p(T_0^3-3T_0)+qT_0^2+yT_0+z,\qquad
 S=z+pA,\quad L=z+pB,\quad \Delta_A=4-A^2,\quad\Delta_B=4-B^2,
\]
\[
 N_A(q,y,S)=A^2q^3-3Aq^2y-3AqyS+Ay^3+9q^2S+6qS^2-3y^2S+S^3.
\]
Then $F=-\alpha G/(27\Delta_A)$ where
\[
 G=N_A(q,y,S)-T N_B(q,y,L),\qquad T=\beta\Delta_A/(\alpha\Delta_B).
\]
The character for $G$ is represented by
\[
 K_G=T^2(T\Delta_B-\Delta_A)(A-B)\sqrt{\Delta_A\Delta_B}.
 \tag{2}
\]
Equivalently interpret the right side by computing its square, then inverting the class modulo cubes. To verify this, the only possible finite branch divisors in the three parameters $A,B,T$ are
\[
 A=\pm2,\quad B=\pm2,\quad A=B,\quad T=0,\quad T\Delta_B=\Delta_A,
 \quad T(B\pm2)=A\pm2 .
\]
Indeed away from the first four conditions the six forms are distinct evaluations, any four independent. The product equation is smooth at points with some vanishing factor by this independence. At a singular point with none zero, Lagrange multipliers in the two relations
$\sum Z_i=\sum W_j,\ \sum u_i Z_i=\sum v_j W_j$ give
$1/Z_i=\mu+\nu u_i,\ 1/W_j=\mu+\nu v_j$.
For $\nu=0$ this requires $\alpha=\beta$. Otherwise at $b_0=-\mu/\nu$ the equality of sums says the two monic cubics have equal logarithmic derivatives. Their difference is constant nonzero, so $b_0=\pm1$. The equality of products now gives one of the last two conditions.

The character is determined by small meridians around these irreducible divisors. Equivalently a Kummer class in the rational function field unramified elsewhere is a monomial in the listed factors modulo powers. The three lines
\[
 (A,B)=(5,3),\quad (B,T)=(3,7),\quad (A,T)=(3,7)
\]
meet each listed divisor at least once, with a simple point on just that divisor. Here and below this means the union of the lines meets all the divisors. For a varying parameter $t$ on a line, solve
\[
 q G_t=\sum_{i=1}^4 B_i G_i,\qquad
 \sum_{i=1}^4\partial_i B_i=q\,\partial_t\log(K_G^2)/6,
\]
with four quadrics $B_i$ in $(q,y,S,L)$ and $G_i$ the corresponding partial derivatives. The script fano-grid-characters.py checks these identities over the univariate rational function fields. The first linear system has rank 34 in 35 coefficient rows, and the script checks that adjoining the right sides does not increase it, then checks all four linear coefficients of the divergence. By pole reduction for the residue of $q\Omega/(G-w^3)^2$ this gives the claimed character. Explicitly differentiation contributes the numerator $-2qG_t$ at pole order three and subtracting an exact form gives the negative divergence at pole order two. The identification of the residue numerator with the normal-boundary linear form can also be seen from the local lifts $q\,\partial_i/G_i$ in the normal sequence. On a double intersection their difference contracted with the residue volume is the Čech one-cocycle obtained by taking local primitives of the double-pole part. For general background see [Movasati, §9.9](https://w3.impa.br/~hossein/myarticles/hodgetheoryII-old.pdf#page=121).

Scaling the equation by $c$ changes $K$ by $c^5$ because $w=c^{1/3}w'$ takes the chosen residue form to $c^{-5/3}$ times the old one. A linear coordinate change or rational change in the chosen generator of the line only contributes a cube. Substitute $c=-\alpha/(27\Delta_A)$ in (2) to get (1), first over the square-root extension and then over the base.

## 2. Determinant

The discriminant of $G$, up to constant, is
\[
  T^{14}(A-B)^6(\Delta_A\Delta_B)^3(T\Delta_B-\Delta_A)^2
               (T(B+2)-A-2)(T(B-2)-A+2).
\]
The preceding singularity calculation bounds its support. The same script checks the multiplicities on the three transverse lines by the [Macaulay determinant formula, Theorem 1.8](https://msp.org/jsag/2018/8-1/jsag-v8-n1-p03-s.pdf#page=5), with common constant $3^{32}$ for the resultant of the four partial derivatives. The rows are indexed by quintic monomials. For a row $M$ use the first index $i$ whose variable square divides $M$ and the coefficients of $(M/X_i^2)G_i$. Divide by the determinant indexed on both sides by the rows having two such indices.

On arbitrary smooth cubic forms in four variables, the cubic part of the determinant character of the Eisenstein local system is $-[\operatorname{disc} F]$. Indeed the discriminant divisor is irreducible by the incidence over singular points, and the determinant monodromy consists of units. Thus the class is a multiple of the discriminant class. Scaling $F$ by $c$ acts on the local system via the deck character, contributing $5$ copies of the same class $[c^5]$ computed above, hence $[c]$. Since the discriminant is homogeneous of degree 32 the multiplier is $-1$. Here the determinant is in the Eisenstein embedding selected by the majority residue, so the deck scalar is the same on the full five-dimensional eigenspace.

In the first grid take $\alpha=1,\ \beta=(d-B)/(d-A)$ with $d=r+1/r$. Substitution gives
\[
        K_1\sim ((d-B)(A-B))^{-1},\qquad
        \operatorname{disc} F\sim (A-B)(d^2-4)/(d-B).
\]
The discriminant is computed in the coordinates of $G$ with its scaling. Any coordinate change in the surface variables multiplies by a cube by the transformation law, with determinant exponent $3\cdot 32/4=24$. If the two characters agree, the remaining determinant is represented by
\[
       \big((\operatorname{disc} F)K_1^2\big)^{-1}
       \sim (A-B)/(d^2-4)\sim o/s .
\]
The last equality follows from the factorization in §3. The determinant identity is unaffected by isogeny gluing since it holds on rational local systems.

## 3. Descent of the second character

Let $r,x$ be independent and abbreviate
\[
 c=r^2x^3,\quad B=c+1/c,\quad d=r+1/r,\qquad
 A=-\frac{r^2 x-3r^2 x^3+2r-2rx^4+3x-x^3}{D}.
\]
The identities
\[
\begin{split}
 A-2&=-(r-1)(x-1)^2(2rx^2+rx+x+2)/D,\\
 A+2&=(r+1)(x+1)^2(2rx^2-rx+x-2)/D,\\
 A-B&=-(h-1)(h+1)^3(m-1)^2/(cD),\\
 A-d&=-(r^2-1)(h-1)(m-1)/(rD),\\
 B-d&=(h-1)(m-1)(h^2+h+1)/c
\end{split}
\]
show that the surface family is smooth off the eighteen irreducible divisors defined by
\[
 r,\ x,\ 2rx^2-rx+x-2,\ 2rx^2+rx+x+2,\ D,\ x\pm1,\
 r\pm1,\ c\pm1,\ rx^3-1,\ h\pm\zeta^j\ (0\le j<3).
\]
This list may overestimate the bad set. The two linear-in-$r$ factors have coprime coefficients. The binomials are irreducible by primitivity of their exponent vectors. For $D$ viewed as quadratic in $r$ the discriminant is $4x^2(x^4-x^2+1)$, not a square.

Take $R^3=r,\ C=R^2x,\ U^6-AU^3+1=0$. The $U$ extension has Galois group $S_3$. In fact $A^2-4$ has a simple zero at $r=1$, and at $D=0$ the two roots $u$ of $u+1/u=A$ have order one and minus one, precluding cubes. The $R$ extension is disjoint, since $S_3$ has no quotient of order three. These extensions are unramified off the listed divisors.

The first elliptic axis exists on the parameter space, by §1. The second one exists on a dense open of the labelled cover by the grid equations and the converse note. The required nondegeneracies hold generically, as also checked below. It differs from the first axis because the two fibres have different sets of fixed lines and share three such lines. Its Galois conjugates correspond to shifts $U\mapsto\zeta U$ alone. Indeed $R\mapsto\zeta R,\ C\mapsto\zeta^2 C$ merely rotates the label $j$ in the matches, while $U\mapsto U^{-1}$ interchanges the two outside triples by replacing $i$ by $-i$ in formula (1) of the transverse note. The grid plane forms determine the contact fibre. In these presentations even the relations are the same up to reindexing and interchanging $N_+$ and $N_-$. The cube in the pencil is unique generically since the normalized first triple has nonzero common linear parameter. To see this, in coordinates where one cube gives a constant, another cube would have a nonconstant cubic part, zero quadratic term and nonzero linear term, which is impossible.

We claim that the first axis and all the conjugate second axes lie in a single flat two-plane. For this it suffices that the infinitesimal periods have rank at least two. In the degree-four socle of the Jacobian ring of $G$ in four variables the multiplication of degrees one and three is a perfect pairing, since the four derivatives form a quadratic regular sequence. For the cyclic threefold the separate variable $w$ adds the relation $w^2=0$ and does not affect this summand of the ring. By Griffiths residues, the image of each infinitesimal cubic deformation on majority linear numerators, modulo the Hodge filtration, is given by this multiplication. Hence two independent deformations modulo the Jacobian ideal leave at most a two-dimensional common kernel among the four majority numerators.

Here is a rank certificate. The 19 cubics $G_i X_j$ for $i,j$ running in row-major order through the four variables $X_j=q,y,S,L$, followed by $G_A,G_B,G_T$, are linearly independent at $r=2,x=3$, i.e.
\[
 (A,B,T)=(650/419,11665/108,866087424/56994713411).
\]
The determinant of their coefficient rows on the first 19 degree-three monomials in descending lexicographic order is 57 modulo 1009. Also $B$ and $d$ are independent parameters as $c=r^2x^3$ and $r$ are independent, and $T=(d-B)\Delta_A/((d-A)\Delta_B)$ recovers $d$ generically. This gives the required rank two on the family.

The resulting flat two-plane is positive definite by the polarization on the majority holomorphic part. Monodromy preserves the first line and therefore acts diagonally on the two-plane in an orthogonal basis. Its permutation action on the conjugate second lines is abelian. It factors through the $S_3$ just computed, and the inversion transposition fixes one such line. As the orbit is transitive and an abelian action fixing one point fixes them all, the second line is invariant. This proves that its cubic character is defined over $\mathbf C(r,x)$ and unramified outside the eighteen divisors. It is enough to work on any smooth Zariski open when constructing the lines. Across additional omissions where the ambient family is smooth, a flat invariant subsystem has trivial local monodromy by restriction.

## 4. Computing the second character

Use the notation (1)–(3) of fano-gale-transverse.md. Write
\[
 X_0=-Z_0,\quad X_1=N_+/\alpha_+,\quad X_2=N_-/\alpha_-,\qquad
 Y_j=-P_j M_j/(\alpha_+(r_j-v'_j)).
\]
Then $X_0+X_1=\sum Y_j,\ X_0+X_2=\sum s_j Y_j$ and
\[
 F=A_X X_0 X_1 X_2-A_Y\prod Y_j,
\]
where
\[
\begin{split}
 A_X&=\frac{-3r^2(c-u)(x-U)(cu-1)(xU-1)}
               {U^2(c-r)^2(U^2-1)^2(h-1)^2},\\
 A_Y&=\frac{-27r^3(x-U)^3(cu-1)(h^2+h+1)}
               {(c-r)^2(h-1)^2(ru-1)^2}.
\end{split}
\]
For example $Z_0=0$ gives $A_Y=(d-B)\alpha_+^3/((d-A)\prod P_j)$. For the other formula set $Z_0=1$ and $W_j=0$ for all $j$. Then $M_j/(r_j-v'_j)=A_j=(r_j-u_0)/(r_j-v'_j)$. The two relations give $Z_1+Z_2=-1$ and $u_1Z_1+u_2Z_2=-u_0$, hence $Z_1 Z_2=-(u_0^2-1)/(4-u_0^2)$. Thus
\[
 A_X=\frac{(d-B)\prod A_j/(d-A)+(u_0^2-1)/(4-u_0^2)}
 {(1-\sum A_jP_j/\alpha_+)(1-\sum A_jQ_j/\alpha_-)} .
\]
Substitution gives the stated expressions.

In the second Gale parameter $t$, with $X_0,X_1,X_2$ corresponding to $1,0,\infty$, write
\[
 \prod(t-s_j)=(t-e)^3+k\, t(t-1).
\]
The formulas from the transverse note give $e=(X+\nu)/(1-\nu)$ for
$X=\prod s_j,\ Y=\prod(1-s_j),\ \nu=(1-X-Y)/3$, and $k=3e-\sum s_j$. To check generic nondegeneracy, at $(r,x,U)=(2,9,195)$ modulo 1009 one gets $e=578,k=584$. The discriminant of the displayed cubic is 842 and $e^2-e+1=537$ in that field. Neither $e$ nor $1-e$ vanishes there. Thus the six parameters are distinct and after the next coordinate change the linear coefficient of the depressed first triple is nonzero generically.

Under $t\mapsto1/(t-e)$ the weights become
\[
 (1-e)X_0,\ -e X_1,\ X_2,\qquad (s_j-e)Y_j .
\]
The new first and second monic cubics differ by the constant $1/(k e(1-e))$, as follows by substituting $t=e+1/T_0$. Their depressed parameters thus have difference $-1/(k e(1-e))$. The product coefficients become $-A_X/(e(1-e))$ and $A_Y/(k e(1-e))$. By (1),
\[
                   K_2\sim 1/(k A_X)+1/A_Y.
\]

The remainder of the proof is a small finite rank computation. We give the justification for using it over the complex field. The class $K_2/K_1$ on $\mathbf C(r,x,U)$ comes from $\mathbf C(r,x)$ by §3. Hence on the former field it is a monomial in the eighteen factors above times a cube. The formulas for $s_j$ may be computed in the cubic algebra $z^3=r$ as
\[
       s(z)=\frac{x-U}{xU-1}\frac{(z-hU)(z-U)^2}{(Uz-h)(Uz-1)^2}
\]
and $X,Y,\sum s_j$ are obtained by norms and trace. Thus no $R$ is needed. The cover by $U$ is geometrically integral. All the functions and factors are defined over $\mathbf Q(\zeta)$, so equality modulo cubes over the complex function field implies equality modulo cubes and a **single constant** over the indicated number field. Indeed a cube root of a rational function defined over the complex function field and algebraic over the original one can already be taken over the algebraic closure of the constants by geometric integrality. Its Galois ratios are cube roots of unity and a constant adjusts them by Hilbert 90.

Now reduce at the split prime $1009$ with $\zeta=374$. At any of the sample points of the accompanying script all denominators and tested functions are units and $U$ is a simple root. Evaluation of the preceding equality gives a relation on cubic residue characters, with one unknown constant column. For precision, a rational cube root in the identity can be evaluated even if a chosen expression has an apparent pole. In the regular local ring on the smooth model at the point its cube is a unit after clearing the valuation of the constant. That valuation is divisible by three by the same identity at the vertical prime and can be absorbed in the cube. The rational cube root and its inverse are then integral and belong to the local ring by normality. This proves the validity of the residue test.

The script takes 200 such points, encoding the cubic residue class by the exponent of 374 in the $336$th power. The columns of the eighteen factors and the constant have rank 19 over $\mathbf F_3$. The ratio column equals the sum of the $r,D$ columns minus the $h-1$ column. Thus the geometric class is $[rD/(h-1)]=[ms]$. Since $S_3$ has no cubic quotient, the pullback from $\mathbf C(r,x)$ to the $U$ field loses no cubic character. This proves the claim without assuming that arbitrary finite-field observations lift to identities.

The exact verification script has SHA256 1C842D6AD7BFBF693D06DA54AE87C5BF7BAA76696D7AE9094BA6A2F6794AB8C3.
