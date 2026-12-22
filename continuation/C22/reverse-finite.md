# The two-letter kernel of the graph map and the positive donor

Work in the lattices of scalarassembly.tex, with the group conventions of [finite-graph.md](finite-graph.md). This is an independent calculation for the proposed reversed positive donor with $d_E=1,d_B=2$. The two-letter kernel assertion is general. The final model tests formal finite implications, without claiming that those groups are arithmetically realizable.

## 1. Exact kernel by matching

Write $Y=P\oplus E^2$ in the grades indicated there, $J$ for the fivefold, $\varphi=\psi:J\to Y$ for the integral lattice map and $\varphi^\dagger=3\psi^{-1}:Y\to J$. Work on the three-primary Tate–Shafarevich groups $D$. Then
$$
 K=\ker(\varphi^\dagger:D_Y\to D_J)
$$
is exactly the set of classes represented by two-letter global Selmer cocycles $z$ of $Y$ whose leading middle is zero and whose two planes agree cochain by cochain modulo $\lambda^2$. Both grades are allowed. The two layers on the scalar side need only be Selmer.

Indeed $K\subseteq D_Y[3]$ follows from the composite. Take a two-letter Selmer representative $z$ and any Tate-cochain lift, denoted by the same letter. For a class in $K$ write
$$
 \varphi^\dagger z=j+\partial u+\lambda^2 c
$$
with $j$ an integral completed Kummer cocycle of $J$. This follows from the Kummer sequence at three. Then $y'=(\varphi j+\partial\varphi u)/\lambda^2$ is an integral cocycle of $Y$, genuine by saturation of the completed Kummer subgroup, since its quotient is a Tate module. As $\lambda^2=-3$, one has $z+y'=-\varphi c$. Thus this new representative lies pointwise in the image lattice. Its two-letter conditions are precisely those claimed by scalarassembly.tex. Conversely any such representative has $\varphi^\dagger z\equiv0\bmod\lambda^2$ by the same lattice description. These statements are valid on the sign field and descend by the two idempotents.

## 2. Application to the four-dimensional threefold $B$ group

Assume the proposed first spaces
$$
\begin{split}
 A_E&=\langle\alpha,\beta,\gamma\rangle,\quad B_E=\langle\tau,y\rangle,\\
 A_P&=\langle t_f,t_g,v=(0,gy)\rangle,\quad
 B_P=\langle t_e,G_\alpha,F=(0,f\gamma),Q=(0,g\gamma),R=(0,g\xi)\rangle.
\end{split}
$$
Here $\xi$ is the extra projection of C18/reverse.md, independent modulo $A_E$. The scalar images $\beta,\gamma$ are a symplectic primary pair and the other displayed scalar first classes are genuine. Assume $G_\alpha$ genuine, with the marked Selmer $X$ through three giving common-plane agreement of its first two letters with genuine scalars. Assume $F,Q,R$ independent in the finite group, $Q,R$ a primary symplectic pair and $F$ primary radical. Let $T$ be the specified Selmer two-letter lift of $v$, pairing nontrivially with $F$. Thus $D_{P,B}$ has symplectic basis from $T,F,Q,R$ after elementary adjustments, and $D_{P,A}$ has symplectic basis $a,b$, with $b=v$. Here we assume the finite dimensions $4,2$, respectively, and exponent three as supplied by the proposed reduction.

On $D_{Y,B}$ write $u,V,x,Z$ for the scalar classes $f\beta,f\gamma,g\beta,g\gamma$, with signs chosen so matching first planes gives sums. From §1,
$$
 \begin{split}
 K_B&=\langle u,\ F+V,\ Q+Z,\ T+s\rangle,\\
 K_A&=\langle b\rangle ,
 \end{split}                                                      \tag{1}
$$
where $s$ is the scalar correction matching the second plane of $T$. It exists since the leading $gy$ is genuine and the displayed second differences in the proposal are scalar first classes. Formula (1) does not require that $s$ itself be genuine.

To see the upper bound on $K_B$, the leading $P$ first class is in $A_P$ and has zero middle. Thus $t_f$ is excluded. Subtract the matched lift of $v$. The lift over $t_g$ uses the divided $g$-torsion on both sides. Their second plane discrepancy is a unit times $f\beta$, by the $f,g$ entry of the second normalized action and the zero $g,g$ entry. Adding the scalar first $f\beta$ at this second letter gives the $u$ of (1). This is also the bottom coboundary in C14/scalar-audit.md §2. The remaining top is zero, so division by $\lambda$ gives a first pair with equal planes. The $R$ term is excluded by $\xi\notin A_E$, while $t_e,G_\alpha$ give no finite contribution. Each displayed generator gives an actual matched representative in the sense of §1. For $K_A$ the leading plane must be a liftable additive scalar first and hence a multiple of $\alpha$ on each axis. The zero-middle condition excludes $t_e$, leaving $G_\alpha$, for which $X$ supplies a two-letter representative with finite image at most a multiple of $v$. The vanishing-top remainder gives only $v$, and $v$ is itself matched by $gy$. This proves (1).

## 3. The finite groups do not force coisotropy

Assume the zero $N_\gamma$ in the proposal means $(Q+Z,T+s)=0$. Then $C=\langle u,F+V\rangle$ is symplectic and the two-dimensional remaining radical in $K_B$ has basis $q=Q+Z,t$, where $t$ is $T+s$ up to $C,\langle q\rangle$ and scaling. Make $t$ orthogonal to $R$ by a multiple of $q$. Normalize $F,R$ and the bases so that
$$
 D_{Y,B}=C\perp D\perp\langle t,F\rangle\perp\langle q,R\rangle,
 \qquad
 \lambda_A a=F,\qquad \lambda_B t=b.
$$
Here $D$ is the remaining orthogonal plane. All pairings are positive determinants in the displayed consecutive pairs divided by their orders, and omitted images of $\lambda$ are zero. This normalization is possible since $F$ pairs nontrivially with $t$, $R$ with $q$, and both are orthogonal to $C$. Both products $D_{Y,A},D_{Y,B}$ have exponent three.

The annihilator $K^\perp=\operatorname{im}\varphi$ need not lie in $K$. The relevant composite is multiplication by three on $D_J$, whose exponent need not divide three. Here is an explicit system. Set
$$
 \begin{split}
 D_{J,A}&=\langle a',b'\rangle_3\perp\langle e,h\rangle_3,\\
 D_{J,B}&=D'_9\perp\langle t',F'\rangle_3\perp\langle q',R'\rangle_3.
 \end{split}
$$
The subscript on a determinant plane gives each cyclic order. Define $\varphi$ by $a'\mapsto b,\ t'\mapsto t,\ q'\mapsto q,\ D'_9\to D$ by reduction, and zero otherwise. Its adjoint sends $a\mapsto-b',\ F\mapsto F',\ R\mapsto R'$, and $D\to D'_9$ by multiplication by three. On $D_J$ set
$$
 \lambda_B t'=a',\qquad
 \lambda_B:D'_9\to\langle e,h\rangle_3\ \text{by reduction},\qquad
 \lambda_A b'=-F',\qquad
 \lambda_A:\langle e,h\rangle_3\to D'_9\ \text{by multiplication by }-3.
$$
All omitted maps vanish. Then $\lambda^2=-3,\ \lambda^\dagger=-\lambda$, both composites of the graph maps are $3$, the maps commute with $\lambda$, and their kernels agree with (1). In particular
$$
 \varphi(D_{J,A}[\lambda])=\langle b\rangle,\qquad
 \varphi(D_{J,B}[\lambda])=\langle q\rangle.
$$
This gives the required first projection onto $v$ and the common pure $g\gamma$, without requiring a first projection to $F+V$. The script [reverse-finite.py](reverse-finite.py) checks the maps, adjunctions and first images. The model leaves $D_{J,B}[3]$ of rank six and $D_{J,B}[\lambda]$ of rank five. A separate bound on these groups or a further higher pairing could make a difference. The matching count alone does not.
