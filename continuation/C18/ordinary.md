# Ordinary coupled places and a paired index-zero argument

Use the signed ordered configuration of $\texttt{aone.tex:10–85}$. The following is an alternative to the extra scalar character and secondary pairing in [C15's one-radical argument](../C15/positive.md) in part of the ordinary case, with **no active exceptional prime**. It uses the local torsion costs twice. One extra threefold first row has a plane component outside the scalar Selmer space. A single fourth test eliminates precisely this forbidden correction. The argument requires ordinary Schinzel for the single polynomial of [one-prime.md](one-prime.md), the specified first-space realization and comparison hypotheses and three-primary finiteness. It uses no third-test hypothesis.

## 1. Hypotheses and local costs

Use the graph notation $U,U^*,D,E=E_0,\Pi,\Xi,H,J,W,P,T,G,C$ of [C14's graph](../C14/result.md), §2, including the metric equal to one modulo $\lambda$ and injective relaxed realization of one orthogonal pair $H,J$. Use $d_E=d_B=0$ and the availability of arbitrarily many split direct supplementary places, the first scalar twist, the preliminary $\beta$ switch, and the removable negative place of [paired-delta.md](paired-delta.md). Assume $\rho\ne0$ globally. Assume $FD\subset\Pi$, $\Xi\subset FD$, $gD$ pure and $gD^\perp$ pure in the respective grades. Assume that the $m$ inputs in $P=\Pi/FD$ are the independent $f$-inputs at ordinary split tame coupled places. Off these places take the pure scalar plane copies on $f,g$ in each grade and the complementary direct middle. Require $\alpha,\beta$ independent and in the scalar first condition, killing $G$.

Use the compatible local marked comparisons with $y,Z_v$, $\alpha,Y_v,W_v$ and $m_v$ as in [paired-delta.md](paired-delta.md), with its local two-letter condition for changes in $Y$ and $\beta$ annihilating their costs. At each place assume local lifts
$$
  (\lambda k_y,g(y+\lambda Z_v)),\qquad
  (\lambda k_\beta,g(\beta+\lambda Y_{\beta,v})),
$$
where $Y_{\beta,v}$ may be any scalar second letter. The first cost is odd and lies in $G$, and the second is additive and annihilates $G$. Away from the coupled sites suppose the first cost lies in $E$ and the second annihilates the middle projection $T=G$. This holds, for example, with both costs zero. At a supplementary place with $\rho\ne0$ unramified, $b=0$, $\tau$ ramified and $\alpha=\beta=0$, use $y=\tau$ to put $y$ outside $T$. The marked comparison there uses $\lambda$ times divided $f$ torsion, allowing its actual middle correction. The $g$ torsion lift there has zero second cost. Take $y=0$ at the other supplementary places.

At a coupled place choose the Frobenius with the four readings $\alpha,\beta,\tau,b$ zero, as in [C14](../C14/result.md), §4. On inertia put
$$
 A=\alpha(I),\quad t=\tau(I),\quad B=b(I),\quad
 r=\beta(I)/A,\quad d=B/t,\quad s=y(I)/t=r-d .
$$
Here $t=\pm A$, $\rho=0$. Write $\sigma=\tau+\rho$. The ramified and unramified $f$ inputs have respective middle coefficients $-A/t$ and $t/A$, by the torsion row and local orthogonality. In particular $E=0$ here. The costs of the above two trials on the coupled sites are
$$
         k_y=\ell\,\tau,\qquad k_\beta=j\,\alpha,\qquad
             \ell=r^2-d^2,\qquad j=r(r+d).                    \tag{1}
$$
Indeed for a first $c\tau$ use the divided $g$ torsion. Its middle and off-axis second differences are $cb$ and $cf\beta$. Subtract the off-axis term using its middle cost $-cr\tau$. This leaves $c(b+r\tau)$. Put $c=s$ and $c=rA/t$ respectively. Later changes on the scalar second letter are on the pure $g$ first line.

Require the three ranks over $\mathbf F_3$ on these $m$ entries
$$
   \operatorname{rk}(1,r,s)=3,\qquad
   \operatorname{rk}(1,r,\ell)=3,\qquad
   \operatorname{rk}(1,r,s,j)=4 .                              \tag{2}
$$
The first implies $B\ne0$ somewhere, hence independence of $b,\rho$ by $\rho=0$ at each coupled place. For example $(r,d)=(0,1),(0,-1),(1,0),(-1,0)$ satisfies all three ranks. The last two ranks are additional restrictions, not consequences of the first.

Finally assume the one initial test $\texttt{aone:four}$ for $\beta$ and preservation of that sum for the local scalar and comparison choices below. A sufficient condition is that at every old site $\beta$ is a local multiple of $\alpha$ or the relevant first graph lifts and their changes are unramified. This uses $\texttt{aone:cyclicchange}$ and $\texttt{aone:unramchange}$ and the original tangent input of [C15](../C15/result.md), §1. The condition allows independent unramified $\beta$ at tame sites with good scalar and threefold action and unramified local comparisons. Each introduced site has $\beta=0$ locally. The condition must be checked separately if $\beta$ is independent locally at three.

## 2. A first graph retaining one additional input

Choose the coordinates of $P$ by sending the $i$-th unramified $f x_i$ to $u_i=\operatorname{inv}(x_i\cup\tau_i)$. The two scalar readings are $1,s$, and the middle readings of $\alpha,\beta,k_\beta$ are $1,r,j$ up to a common sign. Indeed the middle of this input is $h_i=(t_i/A_i)x_i$. By (2) choose a column $u$ with
$$
        1\cdot u=s\cdot u=r\cdot u=0,\qquad j\cdot u=1.          \tag{3}
$$
Take an additive vector $x$ with precisely these unramified entries on coupled sites and zero elsewhere at first. It kills $\tau,y,\rho,b$ in the sum, the last since $d=r-s$. Extend it by opposite scalar entries on a fresh pair of direct supplementary sites with $y=b=0,\rho\ne0$, killing the same rows and giving a nonzero reading on $E$. In each direct pair the common coefficients are normalized so opposite entries cancel. The plane $f x$ thus belongs to $\Pi$, and $C(fx)$ has representative $h_o$ with the displayed unramified coupled entries and zero elsewhere. It pairs trivially with $\alpha,\beta,x$ by (3) and alternation.

Write $P_0=\ker(1,s)$, of dimension $m-2$. The functional $\beta$ on its middle is nonzero by (2). Choose $m-4$ more tests $\mu_i$ so that their middle readings together with $\beta$ cut out the single line $\langle u\rangle$ on $P_0$. Choose their old coordinates supported on the coupled places and ramified there. The independent middle entries allow these choices. They kill $G$ locally and each kills $\tau,y,\rho,b$ in the sum. As in [C15](../C15/paired-delta.md), §1, give each a separate pair of direct places with $b=y=0$ and opposite nonzero readings on $\sigma$, meaning that the additive entries are opposite normalized multiples of $\sigma$. They kill $E$ there and pair nontrivially with $\tau$ on each individual coordinate. All new pairs are disjoint.

Choose two further tests $\theta,\mu$ on the coupled places with **unramified** entries there, killing $\sigma$ and dual to $C(f\beta),k_y$ respectively. This is possible by (2) since the three rows in ramified coordinates are $1,-r,\ell$. They kill $h_o$ because the entries of that vector are unramified. Extend to annihilate $y$ by the supplementary place where $y\notin T$, using an additive multiple of $\sigma$ there. Use other direct places to annihilate $\tau,b$ by the two independent coefficient rows $1,b/\rho$ as in [C14](../C14/result.md), §2. These additions are still multiples of the direct middle $\sigma$ at their sites, so they annihilate $E$ locally and $\rho=\sigma-\tau$ globally. Give each a separate fresh opposite pair for independence modulo $D$. Put
$$
           \mathcal U_0=\langle\alpha,\beta,\mu_1,\ldots,
                                   \mu_{m-4},\theta,\mu\rangle .
$$
Its dimension is $m$ and $\mathcal U_0\cap D=R=\langle\alpha,\beta\rangle$. It annihilates $E,h_o,\sigma,y,\tau,b$. All its members except $\theta$ kill $C(f\beta)$, and all except $\mu$ kill $k_y$.

Here are the details of the section choice. Use $H=R+\operatorname{graph}(M)$ on $W^0=\ker(\tau,y\mid U/D)$ with the prescribed lifts of $\mathcal U_0$ and $x$. These prescriptions have independent inputs modulo $D,R$ in the sense that the images of the $m-2$ extra tests are independent by their private supports, and $x$ has no such supports and has nonzero coupled input. Require $H$ to annihilate $\sigma,b$ in addition to $\tau,y$. Require $H/\mathcal U_0\to E^*$ an isomorphism. For the verification take the old set to include the site with $y\notin T$. On other supplementary places write $U_j=A_j\oplus B_j$, $A_j=D_j$, $\sigma_j=A_j^*$ and $\tau_j=B_j^*$ in duality coordinates. The two conditions $\sigma,b$ on supplementary $A_j$ have independent coefficient rows $1,c_j=b_j/\rho_j$. Before choosing those $A_j$ entries the readings
$$
              E_o,\quad \sigma_o,\quad b_o-\sum_j c_j B_j^*
$$
are onto in the old additive coordinates and the supplementary $B_j$ subject to $\tau_o+\sum B_j^*=y_o=0$. This follows from $y_o\notin T_o$, $\sigma_o\notin E_o$ and independence of $1,c$. The old subscript excludes the supplementary pairs. Modulo the image of $D_o$ the readings are already onto on $W^0$. Use sufficiently many fresh differences of equal-type $B_j$ inputs in the common kernel of $1,c$ to assign arbitrary needed $D_o$ images. This preserves the previously assigned lifts, on which all displayed readings vanish, including $x$ since its opposite pair has equal type and $E_o$ kills the old coupled entries. Now solve the two constraints on $A_j$. The other $A_j$ coordinates complete the isomorphism by dimension, since $\dim H=w$, $\dim E=w-m$. Specifically the prescribed lift of $x$ already gives one nonzero vector in the free coordinates by its opposite pair, and is independent modulo $\mathcal U_0$. Extend that vector to a basis on the remaining kernel of the constrained readings. This proves $J\cap E=0$ and $H\cap E^\perp=\mathcal U_0$ for $J=H^\perp$.

Consequently $A_E=R$, $B_E=\langle\tau,y\rangle$. Among $\Pi\cap FH$ the projection to $P_0$ is onto with kernel $FR$. It lifts to $B_P$ precisely when its cost annihilates $\mathcal U_0$. The $\beta,\mu_i$ restrict the input to $\langle u\rangle$. The row $fx$ lifts because its cost $h_o$ annihilates $\mathcal U_0$. Its actual lift is $X=(h,fx)$ for $h\equiv h_o\bmod E$, unique since $J\cap E=0$. Among $FR$, $\theta$ excludes $f\beta$ and all remaining directions lift. Thus
$$
 B_P=\langle t_e,G_\alpha,G_\beta,X\rangle,\qquad
 A_P=\langle t_f,t_g,v=(0,gy),M=(\mu,\omega)\rangle,
                    \qquad G_a=(0,ga).                       \tag{4}
$$
For the existence of $M$ one has to allow the lift in $FH$ of a general $P_0$ input to have a ramified $fD$ component with nonzero $\mu$ reading. It is the actual section, including these components, that enters the duality test.

For each input $v_0\in P_0$ the cost of any lift in $\Pi\cap FH$ paired with $\mu$ gives a linear functional on $P_0$, well defined since $\mu$ kills $FR$. It vanishes on $u$. The functional is therefore a linear combination of the readings of $\beta,\mu_i$ on $P_0$. Subtract that combination from $\mu$ and denote the result again by $\mu$. It retains the exact readings on $C(f\beta),k_y,\sigma$ since the subtracted rows kill $G$. The revised $-\mu C$ kills $\Pi\cap FH$ and extends to a functional on $FU/FH$, hence an odd plane vector $\omega$ in $FJ$ by duality. This gives $M$ and proves (4) by independence and the index. The simultaneous graph is realized with the usual $\texttt{grassmann:formula}$ retaining $\alpha,\beta,\rho,b$ as in [C14](../C14/result.md), §2. On graph-switch sites new conditions are direct and $b,\rho,\alpha,\beta$ vanish. All new first rows are interpreted as the actual global lifts after this operation.

## 3. Terminal transfer and the two primary entries

Arrange the preliminary $\beta$ gauge as in $\texttt{aone.tex:928–969}$ and [C15](../C15/result.md), §4. Use the ordering $\delta=\beta$, possible with the scalar coefficient $u$ of that ordering zero since $b,\rho$ are independent. The first spaces of (4) and the entire $\mathcal U_0$ transfer under the preliminary switch and then the paired norm operation by [paired-delta.md](paired-delta.md), §§1–3. Every additive middle test and the extra additive character $x$ vanish at the new terminal places. Explicitly, $x_r=0$ at the reserved negative place was assigned in §2 and retained in the section and all later switches. Also the local plane condition there is zero. The two components of $X$ use the additive transfer for $x$ and the odd transfer with $\tau+\rho$ for $h$. No fixed reading of $h$ at the new sites is needed. Similarly the components of $\omega$ are transferred using $\tau$. All prescribed old entries away from the removed place stay the same, except for the permitted compatible frame changes of the actual lifts. On the graph-switch sites the continued $y$ may be nonzero, but $b=\rho=\alpha=\beta=0$ there. Hence $k_y$ can be taken zero there by divided torsion. A second trial over $\beta=0$ also costs zero since a scalar second over zero is in $D^\perp$ and $gD^\perp$ is pure. The same facts hold at the auxiliary and terminal sites. These facts apply on the full recorded set, including any additional good places, where unramified continuations suffice.

The ordered points supply genuine $y,\beta$, and hence $\alpha$ by the scalar one-dimensional parity argument. Use a global two-letter trial on $G_\beta$ using the actual scalar letters and zero middle. The cocycle condition holds because $g$ has the scalar first column. Its local differences from Kummer trials have only second middle $k_\beta$, up to a fixed sign. Similarly use the scalar $y$ and zero middle for $v$. Therefore, up to nonzero constants from the metric and cup order,
$$
 \begin{split}
  \mathcal C_B(G_\beta,X)
   &\sim \sum_v\operatorname{inv}_v(k_\beta\cup h)=\pm j\cdot u\ne0,\\
  \mathcal C_A(v,M)
   &\sim \sum_v\operatorname{inv}_v(\mu\cup k_y)\ne0 .            \tag{5}
 \end{split}
$$
The middle $h$ need be known only modulo $E$, by $k_\beta\in E^\perp$. The second entry is unchanged by the revision of $\mu$ at the end of §2. Formula (5) is valid independently of any second trial on $X,M$. Both costs refer to **local** second lifts.

## 4. Solving the last middle and preserving the one fourth test

Use $m^0=\kappa+Y_\beta$ from [paired-delta.md](paired-delta.md), §3. Before the norm operation set the tests for $\mu_i$ by independent local orders of $Y_\beta$ at their private direct pairs. On the coupled sites every unknown change of $Y_\alpha$ is on $\tau$. Its correction on $g$ has middle on the same line by the argument for (1), so the coupled ramified entries of $\mu_i$ kill that change. At their private pairs $b=0$, hence their other relevant changes cost zero. On later graph-switch sites each $\mu_i$ is on the common line, and the torsion corrections have zero cost. Elsewhere the original $\mu_i$ are zero. Thus the private prescription is exactly [C15's calculation](../C15/paired-delta.md), (5)–(6). The known target includes the prescribed $Z_v$ as part of its local comparison. The two orders are independent.

After obtaining the terminal scalar letters, the $\beta$ test remains the prepaid one since all local variations of $Y_\alpha$ have costs annihilated by $\beta$. The $\alpha$ test follows by the torsion argument of $\texttt{aone.tex:468–475}$ for the final matched two-letter lift. To pay the two outstanding tests add
$$
                    c_1\lambda g(y+\lambda Z)+c_2\lambda^2 f\beta
                                                                  \tag{6}
$$
on **both** planes. Both additions are genuine on the scalar side. On the threefold the first can be realized locally with middle shift $\lambda^2c_1 k_y$ and the second with middle shift $\lambda^2c_2 C(f\beta)$ modulo the allowed middle. The first change is the local two-letter lift multiplied by $\lambda$, and the second is a first lift multiplied by $\lambda^2$. The middle differential is unchanged and $v$ is a global first row. Thus all the former tests stay zero and the matrix on $\mu,\theta$ is invertible by §2. Choose $c_1,c_2$ accordingly. Poitou–Tate supplies the last middle, giving a length-three Selmer lift $P_3$ of the mark (up to the usual sign). The two scalar shifts in (6) leave unchanged the bottom discrepancy defining $\eta_d$.

For the fourth test use the **actual corrected** local lifts in $\texttt{aone.tex:576–588}$. All scalar shifts in (6) have genuine continuations, so the computation applies to these final local and global cochains. The hypothesis at the end of §1 gives
$$
                       \langle[P_3],G_\beta\rangle=0 .             \tag{7}
$$
In the sufficient cyclic or unramified case this comparison of fourth sums uses no pure two-letter assumption over $g\beta$. At cyclic places $\texttt{aone:cyclicchange}$ compares the resulting graph Kummers directly with the initial ones. At the unramified places use $\texttt{aone:unramchange}$. The lifts used here are local graph Kummers because the plane matching through two letters gives the integral recombined class as at the end of $\texttt{scalarassembly.tex}$, with bottom residual entry fixed by the literal plane discrepancy at order two. At newly introduced places $x_\beta=0$ and the old primitive is unramified. Thus there is no additional contribution. In particular the unordered $Y_\alpha$ and the late choice of $c_1$ introduce no independent third test.

## 5. Why the extra row needs no scalar realization

Write $D_A,D_B$ for the finite three-primary obstruction groups and $K_i=D_i[\lambda]$. The first radicals there are $K_i\cap\lambda D_{i'}$ by adjointness. The two torsion rows on $A$ are genuine, so (4)–(5) make its first radical zero. Hence $\lambda D_B[3]=0$ and $D_B[3]=K_B$. This has even dimension by perfect alternating duality. By (4)–(5) its dimension is two or three and its pairing has rank two. Thus it has dimension two and zero radical. The mark belongs to that radical by its length-three lift, so its first class is genuine. Both groups are killed by $\lambda$, since any nonzero image of either map would by successive applications give a nonzero final image in a first radical, using $\lambda^2=-3$ and finiteness.

The image of the particular $P_3$ therefore lies in the nonsingular plane spanned by the images of $G_\beta,X$. By (7) it is a multiple of $G_\beta$. Subtract the corresponding $\lambda^2G_\beta$ from the threefold and the same genuine last scalar $g\beta$ correction. In particular the coefficient of the nonscalar $fx$ is **zero**, which is why $x\notin A_E$ is harmless here. The original graph recombination and prime-to-three descent now apply.

This proves conditional matching under §§1–2 and the arithmetic hypotheses of the paired norm argument. The construction does not cover all rank-three arrays. For instance with only two slopes, one value of $d^2$ at each slope, $\ell$ lies in $\langle 1,r\rangle$ and the test with $v$ cannot be obtained by this choice. The availability of the initial fourth invariant and its stability on the necessary field degrees is a separate requirement.

## 6. Finite checks

The independent script `python3 -B check_ordinary.py` enumerates subsets of the nine ordered local types $(r,d)$. At sizes four through nine the numbers meeting (2) are $72,114,84,36,9,1$. For 19 models with four to sixteen coupled sites, including repeated inputs, it constructs an exact graph over $\mathbf F_3$ with supplementary coordinates as in §2. It checks the first dimensions, the dual lifts and both nonzero entries of (5). In sixteen cases revising $\mu$ modulo the other duals is necessary for that section. The checks use only linear algebra and assume the indicated local Kummer spaces.

## 7. A separate simplification of the corrected third test

For comparison with the [one-radical branch](../C15/positive.md), the following direct extension of $\texttt{aone:vtransfer}$ also applies outside the coupled sites. Work over the sign field. Suppose there is an actual marked comparison $P_3$ as in $\texttt{aone:compare}$ and a local Kummer
$$
             V_2=(\lambda\nu,\ g(y+\lambda Z)+\lambda f\delta_1)
$$
with the **same** scalar $y,Z$, $\delta_1\in D$ and $\operatorname{inv}(\beta\cup\nu)=0$. In particular the latter holds for $\nu\in G$ when $\beta$ kills $G$, and also after a scalar multiple of $y$ is added. Let $c_v$ be the third $g$ difference of an actual continuation of $V_2$ from a scalar continuation above $y+\lambda Z$.

Pair $P_3$ with this continuation and subtract the corresponding scalar pairing on the $g$ axis, including its sign and metric. Use the coefficient of $\lambda^2$ as in $\texttt{aone.tex:827–834}$. Both local pairings have zero invariant. The first threefold action has zero off-axis entries on the $g$ row and column, and the $gg$ action agrees with the scalar through order two. Thus the terms remaining, up to the fixed signs of the pairing, are
$$
        G_{gg}\alpha\cup c_v,\qquad
         \alpha\cup y,\qquad
         \beta\cup\nu,\qquad G_{ff}y\cup\delta_1 .
$$
Indeed the second term is the bottom $g$ discrepancy of the mark, and the last two come from the second-letter product on the other two axes. No action correction to those axes occurs since both first letters are on $g$. The last three terms have zero invariant, by scalar isotropy and the stated condition. Consequently $\operatorname{inv}(\alpha\cup c_v)=0$. This proves the local third summand vanishes for every test proportional to $\alpha$, without requiring a pure second lift of $g\alpha$. At a tame coupled site any $\nu$ on the ramified line satisfies the needed condition. The independent Frobenius proof in [C14's ordinary audit](../C14/ordinary.md), §1, proves the same conclusion at these places.
