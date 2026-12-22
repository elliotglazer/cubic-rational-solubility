# C06 AN. Scalar ranks for the moving linear factors

Use [C27/power.md](../C27/power.md) §§1–2, $d=-2$, $U=[-9]$, $u$ independent of $U$, $v_3(u)=2\bmod3$ and $w_3$ ramified. We treat the scalar cuts, including a variant with all opposite sign directions common to the branch and the omitted curve. This note is conditional on simultaneous local patches, the indicated terminal prime properties, the local upper memberships and the old ray and support requirements. It does not prove the prime theorem, control the lower pairing, or turn the higher sign comparisons into actual simultaneous points.

Write the four linear output forms as
$$
 H_*=\operatorname{Im}(Bt^3 F),\quad
 P_1=\operatorname{Re}(B^{1/2}z^3F),\quad
 P_2=\operatorname{Im}(B^{1/2}z^3F),\quad
 G_*=\operatorname{Im}((t\bar s)^3\bar F),\qquad s=z^2.
$$
A base rescaling of $s$ is irrelevant to the cube classes. Denote their classes by $h,p_1,p_2,g$ and write $r=[N F]$, $\gamma=-[F N F]$. Then
$$
 c=h-p_1-p_2-r-[2],\qquad
 M=h+p_1+p_2+g+r+[2],\qquad
                         M+c=2h+g .                            \tag{AN1}
$$
Use $T=M-u$, $M_0=M+U$. All three scalar pairs, on $e$ (the common CM condition on $\pm c$), $0$ and $T$, use the sign and ordinary conventions of [AH](twostage.md).

## 1. Terminal conditions

Assume four distinct fresh inert primes, one for each linear form, and one further fresh split prime for $N F$, with simple valuations and no other new supports. Write $R$ for the latter prime. The same reasoning applies separately to any fixed member of a finite family, since unused primes carry the old unramified conditions. Assume $w=0$ at the first three inert terminals and no extra divisors of the coefficients there. At $H_*$ one has $\gamma=w$ by reality of $Bt^3 F$ in the residue field, ignoring the scalar norm. At $P_1,P_2$ one has $\gamma=-w$ by reality of $Bs^3 F^2$ up to the scalar factor $-1$. The vanishing at $G_*$ gives $\gamma=0$. Thus $\gamma$ is zero at all four. The sign labels $c,M_0,T$ ramify at the first three and only the last two ramify at $G_*$.

At $R$ choose the component where $F_1$ has positive valuation, with $F_2$ a unit. The leading terms of $H_*,2P_1P_2,G_*$ respectively are
$$
  -B_2t_2^3F_2/(2j),\qquad
  -B_2z_2^6F_2^2/(2j),\qquad
          t_1^3s_2^3 F_2/(2j).
$$
Here $j^2=-3$ and we assume units at these coefficient positions. Hence
$$
              \gamma=[F_1]-[F_2],\qquad c=-\gamma,\qquad M=\gamma+w.
$$
Require $u=w=-U$ on this component, allowing all three to vanish. Then $M_0=T=\gamma$. All three local sign and ordinary conditions are the ramified line of $\gamma$ on identifying the coefficient systems.

## 2. Two index schedules

Take $q=f+4$ rational completions above three and $f$ copies of $F_0=\mathbf Q_3(\sqrt[3]3)$, where $f\ge11$ and $f\not\equiv2\bmod3$. Use a totally imaginary base of degree $4f+4$ prime to three. Put $c=\gamma=0$ at all these places as in AH. Assume all other old places have zero sign-minus-ordinary local index contribution. In particular use split places for old ramification. Denote the sign dimensions at the two last scalar labels by $(d_0,d_T)$.

* **Minimal schedule.** Use the rational rows of AH with multiplicities $5,10,f-11$ at $M=u,-U,-U+[4]$, respectively, giving $(2,0),(0,1),(1,1)$. At every $F_0$ use the row $(1,1)$ of AH. Put $n=0$.
* **Common sign schedule.** Put $n=2q$. At all rational completions take $M=u$ if $u|_{F_0}=0$. Otherwise take $M=u$ at five rational completions and $M=u+[4]$ at the other $f-1$. Thus $d_0=2$ everywhere rational, and $d_T=0$ or $1$ respectively. At $f-1$ copies of $F_0$ use $M=0$, giving $d_0=2$ and $d_T=2$ if $u|_{F_0}=0$, otherwise $1$. At the last copy take $M=\pm[4]$ different from $u|_{F_0}$, giving $(1,1)$. The local ratios near $-1$ with both tops zero allow these profiles by C27/power §2. Where $M=0$ at $F_0$, the omitted sign space itself contains the full $P_X=X(0)$ permitted for the branch, as required for a local comparison when both paired points are held fixed.

In both schedules the sign dimensions for $e$ are $0,2$ at the rational and cubic completions respectively. These dimension calculations use [C07/result.md](../C07/result.md) §4.1 and [C08/mwlocal.md](../C08/mwlocal.md). The index constant including infinity is $-1-(q+3f)/2$. The sums at three for $e,0,T$ are $2f,2f-1+n,2f-1$, so their respective indices *before* the five terminals are
$$
                         -3,\quad n-4,\quad -4.                   \tag{AN2}
$$
The four inert switches add $3,4,4$, and the split switch adds zero.

## 3. Ordinary generators and their terminal readings

Use three common ordinary characters $\psi_1,\psi_2,\psi_3$, one $\psi_0$ on the omitted group and one $\eta$ on the companion. All vanish at the earlier old places. At their private primes impose $w=\gamma=0$, and take all other protected characters zero there except for the prescribed $u,U$. Later characters vanish at earlier private places. The following are recipes for their local data and for the four terminal readings. For each character the reading on a linear output with one fresh prime is the negative of the sum of its local symbols with that form at the old places. The rows below are up to nonzero scalar depending on the chosen inertia orientation. For the two-prime recipes keep a common local pairing convention.

### Local coordinates

At the split private place take $F=d$ a scalar unit and normalize
$$
 Bt^3=(X^3,1),\qquad B^{1/2}z^3=(Y^3,1).
$$
This is possible since $B,B^{1/2}$ are cubes there. The four classes are $[d]$ plus the classes of
$$
 \frac{X^3-1}{2j},\qquad \frac{Y^3+1}{2},\qquad
 \frac{Y^3-1}{2j},\qquad \frac{X^3-Y^6}{2j}.                      \tag{AN3}
$$
A type $P$ means $Y$ near $1$ or $-1$ with precisely one small $P$ form and the other three units. Here $g=h$ and $M=-c$. A type $G$ means $X$ near $Y^2$ with $Y$ a unit and $Y^3\not\equiv\pm1$, giving $c=0$, $M=2h+g$. In both cases varying the leading term at the small factor freely prescribes the desired ramified class of $c$ or $M$. These are open prescriptions. They apply with common profiles across all members of a finite family. Type $P$ or $G$ with unit $d$ can use arbitrarily large positive valuations in a prescribed nonzero residue class modulo three.

### Common characters

For each $\psi_i$ use just one private prime with $u=U=0$ and also $[2]=0$ there. Then $[j]=U=0$. Give $c$ the line of $\psi_i$ by a type $P$ choice. All three scalar lines coincide with it. The possible rows include
$$
  \begin{array}{c|rrrr}
      &H_*&P_1&P_2&G_*\\\hline
 \psi_1&1&0&1&1\\
 \psi_2&1&1&0&1\\
 \psi_3&1&1&1&1
  \end{array}                                                     \tag{AN4}
$$
For the first row take $Y$ near $1$, $d=1$ and $h$ nonzero unramified. For the second take $Y$ near $-1$ with the same requirements. The unknown reading at the small factor is forced by pairing with $c$, using (AN1). A unit $X$ with $X^3-1$ a noncube exists in the residue field. Indeed if the cube set including zero were stable under subtraction of one its cardinality $(Q+2)/3$ would be divisible by the residue characteristic, impossible for residue size $Q$ of characteristic greater than three. For the third take $X=-1$, $Y$ near $1$, with $d$ a noncube unit. Then $h,p_1,g$ all have class $[d]$, and the reading on $p_2$ agrees by the same calculation. The three rows are independent on the first three columns and span the hyperplane where the last entry equals the first.

### Omitted character

Use two private places for $\psi_0$ with $u=0$ and $U\ne0$ unramified. Choose type $P$ at the first and type $G$ at the second. At each take the line of $\psi_0$ to be the line of $M_0$. This excludes it from $e,T$ at the first place. At the second place
$$
                      g-h=M=M_0-U .
$$
Thus the sum of its local symbols with $g-h$ is nonzero, since exactly the second place contributes and $U$ there is nonzero unramified. Its terminal row supplies the fourth independent direction.

### Companion character

Use two further private places for $\eta$, now with $u=U\ne0$ unramified, type $P$ at both. Take $Y$ near $1$, $d=1$ and $X=-1$ in (AN3). Give $T=-c-u$ the line of $\eta$. This excludes $\eta$ from $e$ and $0$, since $u$ and $u+U$ are both nonzero. Here $g=h=-U$, $p_1=0$. The total symbol with $p_2$ vanishes by (AN1), since the symbols with $T$ vanish locally and those with $u,U,2$ vanish in total by reciprocity. Thus all four terminal readings are zero. At $R$ the same follows by reciprocity with $T$, since $\eta$ is unramified there and $T$ ramifies there. Equivalently $r=[N F]$ has zero pairing at both private primes and no other contributions outside $R$.

The character globalizations in these recipes use the ordinary two-prime construction of [C27/freeM.md](../C27/freeM.md) §2. In the one-prime case prescribe zero at all earlier places and inertia one at the new split prime. The sign readings at that prime are all zero by the reciprocity prescription, including $u,U,2$ if those supports were included initially. For the two-prime cases choose the first split prime with the stated readings and the second with sign readings dual to the first local prescription. In particular $u,U$ obey the same indicated zero and equality relations at the second prime. The $w$ and earlier ordinary readings can vanish independently by the opposite Galois signs. The value of $\gamma$ here is prescribed later by the local $F$. The two required sign vectors for the first private primes use independence of $u,U$.



## 4. Common opposite signs and the scalar cuts

Require at least one old split place with $w=u=-U\ne0$ unramified, $c=-\gamma$ ramified and $M_0=T=\pm c$. This is the old type $r$ of C27/freeM §1 or the profile at $R$ above copied at a fixed old place. It excludes $w$ from all three old ordinary groups. Also every multiple of $c$ belongs to both the pure first opposite branch condition and the omitted sign condition there.

In the common sign schedule construct a space $\Delta$ of dimension $n=2q$ with the following sign representatives. For each basis vector prescribe its values at the rational completions to give an ordered basis of their full sign cohomology. Take zero at all the pure cubic completions and at all old sites except the specified type $r$ place. There use the unique multiple of $c$ cancelling the total pairing with $w$ from the rational places. Realize the sign generator with one fresh private split prime with $w=U=0$ and $u\ne0$. At each step have every earlier character except $u$ vanish there, and take the new sign generator zero at earlier private sites. For the earlier ordinary readings this follows from the specified localizations by reciprocity, since the ordinary testers are zero at the rational and type $r$ places. For the sign readings, use their independence from the ordinary prescriptions over $K$ and the independent private supports, as in C27/freeM §§2,8. Equivalently one prescribes Frobenius on the sign and ordinary fields, then uses Poitou–Tate with only the new inertia allowed. One may choose extra harmless old places in advance to make the strict kernels zero. At the new prime use a type $P$ profile with $c$ on the generator's ramified line, so $M_0=-c$ and $T=-c-u$. This is compatible with $\gamma=0$ there. Use $\Delta=0$ in the minimal schedule.

At the rational places the sign generators belong to the pure first opposite branch condition and to $X_0$, since both are full there in the common sign schedule. The former assertion uses [C07/direct.md](../C07/direct.md) and the local calculation referenced there. The remaining local conditions hold by construction. The classes fail the companion condition at their own private primes. Their values at rational places modulo the common scalar $X_e=0$ are independent.

Let $\Psi=\langle\psi_1,\psi_2,\psi_3\rangle$. The targets before the terminal primes are
$$
\begin{array}{c|cc}
             &X&Y\\\hline
 e&0&\Psi\\
 0&\Delta&\Psi+\langle\psi_0\rangle\\
 T&0&\Psi+\langle\eta\rangle .
\end{array}                                                    \tag{AN5}
$$
Intersections with the protected lists $\langle\Delta,u,U\rangle$ and $\langle\Psi,\psi_0,\eta,w\rangle$ are exactly these targets. Indeed the first private places of $\psi_0,\eta$ exclude the two coefficients of $u,U$ successively for each sign group because those classes are unramified whereas all scalar lines there ramify. The rational and the private readings then exclude $\Delta$ from $e,T$ respectively. The old type $r$ and the private ordinary sites give the stated ordinary intersections.

Cut $e$ first at further type $P$ split places with $u=U=w=\gamma=0$ and zero protected readings. If oversized, both sides have extra classes by (AN2) and independent nonzero readings can be imposed on the two sides, by their opposite eigensigns. The change from the unramified line to the ramified line cuts both dimensions by one, by local duality and reciprocity. Next cut $0,T$ at further type $G$ split places with the same zero requirements. The $e$ structure is unchanged at these sites. If both are oversized, avoid at most two proper subspaces on each side to have nonzero readings on both pairs. If only one is oversized, the pair already at target forbids at most one slope, by C27/freeM §5. Type $G$ allows the other slopes. The cuts terminate and retain $\Delta$ also in the old pure opposite branch condition.

## 5. Terminal ranks

First impose the inert switches. An inert place admits no new ordinary inertia. Its new ordinary condition when the label ramifies is zero, so the rank drops are precisely the row ranks computed in §3. For the branch scalar use the first three columns. For the other two use all four. The ordinary dimensions become $0,0,1$, with $\eta$ surviving on $T$. By (AN2) the sign dimensions become $0,n,1$ respectively, with $\Delta$ surviving on $0$ by inertness.

Now change the conditions at $R$. On either side of each pair the dimension can increase by at most one, by the new inertia. The unramified kernel is contained in the old group. All of $\Delta$ vanish there. Indeed $\gamma$ has nonzero inertia at $R$ and pairs trivially with each generator at all other places. At the rational places it is zero, at the type $r$ place it lies on the same line, and at the private places of the generators it is zero. Thus reciprocity gives the assertion. By the terminal and old local memberships the final groups are
$$
\begin{array}{c|cc}
             &X&Y\\\hline
 e&\langle c\rangle &\langle\gamma\rangle\\
 0&\Delta+\langle M_0\rangle &\langle\gamma\rangle\\
 T&\langle T,c\rangle &\langle\gamma,\eta\rangle .
\end{array}                                                    \tag{AN6}
$$
The independence of $T,c$ uses a ramification site of $G_*$ where $c$ is trivial. The ordinary independence on $T$ follows by inertia at $R$.

Assume the local branch top $z=(-w,-\gamma)$ qualifies, with $P_X/X_e$ of dimensions two at the rational places and zero elsewhere, as in C07/direct. Then [Y](projection.md) §1 gives the entire pure first sign group as $\Delta+\langle c\rangle$ in the common sign schedule. Each generator qualifies by construction and the dimension is exact. On the branch the primary alternating form is nondegenerate on $\Delta$ under the same local inputs. For the omitted axis the analogous nondegeneracy on $\Delta$ is an additional requirement. If it holds, the entire primary Sha kernel on the omitted sign side is represented by $\Delta$. Indeed its alternating matrix there has full rank and the other sign direction is the torsion class. The ordinary kernel has dimension at most one, hence is zero by the square orders and adjointness under the finiteness assumption. Thus $\gamma$ is Kummer on the omitted axis. The corresponding actual lower equality requires a further comparison on these common sign directions.

## 6. Scope

The terminal requirements in §1 include compatibility of the old symbols with $w(H_*)=w(P_1)=w(P_2)=0$ and $u=w=-U$ at $R$. All private tester places have $w=0$, and all private places besides the sign and ordinary testers in the scalar cuts also have $u=U=w=0$. The prescriptions of $F$ at the private places in §§3–4 are scalar units, so $N F$ is a square of a unit there. At a place where $u,U$ are unramified this contributes zero to their sums with $N F$. The chosen profiles do not balance the symbols at the original old places. Nor do they control nonabelian Frobenius requirements on individual linear forms, possible additional support from the coefficients of the forms, or the compatibility of row-dependent changes with the displayed common profiles.
