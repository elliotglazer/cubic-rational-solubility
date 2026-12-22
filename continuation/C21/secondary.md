# C21. A second lift when D is cyclic and J has the field of H

This note continues [commutator.md](commutator.md). Retain irreducibility of H,G,J, the normalized pencil $H=ps^3+s+r,\ G=H-1,\ J=H+\operatorname{disc}(H)/(27p^2)$, and the arithmetic inputs stated in [primary.md](primary.md). Here
$$
               \delta=1,\qquad J\simeq H,\qquad g=\chi .
$$
D is a cyclic cubic field. The working fields are
$$
 K=\mathbf Q(\zeta_3,\sqrt h),\qquad T=K_H=K_J,\qquad U=TK_G .
$$
Subscripts denote splitting fields over K. The conclusion includes the case D is isomorphic to H and even the case H,G,J have the same cubic field. No further noncube test or extra arithmetic input is needed.

The aim is again a finite test, with no additional assumption on finiteness of Sha over varying fields. This proof has two features distinct from the first lift. A class represented by a line section gives a second row against the primary group. The row is defined even when the original dual class has vanished globally, in which case it must be an ordinary primary row. This distinction is what makes the dimension argument work.

## 1. The class from lines

Use the line formulas of C30/phi.md. Take the J-roots $u_i$ in equivariant correspondence with the H-roots, and choose $\sigma\in\operatorname{Gal}(T/K)$ translating the labels by one. Over $T(s)$ let $P_i$ be the point of $A=E_{H(s)}$ with coordinates
$$
            z_j=\frac{3(u_i-t_j)(s-t_j)}{3t_j^2+1/p}.
$$
These have trace three and lie on the curve. They are collinear for fixed s since all coordinates are affine in $u_i$. Hence their sum in the elliptic group is zero. With Q the rotation point,
$$
                    \sigma P_i=P_{i+1}-Q.
$$
It follows that $N_{T/K}P_0=0$ in the group of sections. Define the cocycle Z trivial over T and taking the value $P_0$ on $\sigma$. Its class $\beta\in H^1(K(s),A)$ is killed by three.

This class descends to $\mathbf Q(s)$. Indeed a lift of any sign automorphism fixing $t_0,u_0$ acts on $P_0$ by h and conjugates $\sigma$ to $\sigma^h$. The resulting cocycle has the same class since the value on the generator is read modulo $(\sigma-1)A(T(s))$. Average by restriction and corestriction through the degree of K, which is prime to three. The same argument applies to every smooth specialization. Local triviality over K at all places over a rational place therefore implies local triviality there over $\mathbf Q$.

The image $\phi\beta$ is, up to sign, the class of $b_G$ in $H^1(A')$. Indeed the second line triple $P'_i$ for $(1-H,-H)$ satisfies
$$
              \phi P_i=\epsilon(P'_{i+1}-P'_{i-1}),\qquad
              \tau P'_i=P'_{i+b_H(\tau)}-b_G(\tau)Q'
                          \qquad(\tau\in G_K)
$$
with $\epsilon=\pm1$ by C30/phi.md. The first expression telescopes under the rotation. More precisely choose $W=-\epsilon P'_1$. Its coboundary on a lift of $\sigma$ is $\epsilon(P'_1-P'_2)+\epsilon b_G Q'$, and on $G_T$ it is just $\epsilon b_G Q'$. This proves the claim, also if the H and G fields coincide over K.

The specialized $\beta$ is locally trivial outside a fixed finite set, for all smooth parameters. At an H-prime a simple root gives splitting of T over K by the killed signs. At good reduction the cocycle is unramified with values integral on the abelian scheme, so trivial by the finite-field Lang theorem and smooth lifting. This includes poles. At a G-prime $P_i$ reduces to a smooth point on the nodal cubic. Indeed equality of the three coordinates would require
$$
          3(u_i-X)(s-X)-(3X^2+1/p)
$$
to vanish at all three H-roots. Comparing coefficients forces $s=-u_i$ and $3u_i^2+1/p=0$, impossible by separability of J away from the fixed bad set. Thus the cocycle takes values in the identity component of the Néron model even for higher-order G-primes, since Q also reduces smoothly. Unramified cohomology of that component is again zero by the same argument.

## 2. The old-place alternative

Choose initial old parameters as before, requiring w in the primary condition and using section balls away from $a=0,1$. If $b_G$ fails a dual condition the former arguments suffice. Otherwise $\phi\beta$ is locally trivial. At the old places regard $\beta_v$ as a class modulo the primary Kummer condition in $H^1(\mathbf Q_v,V)$, where $V=\mathbf F_3$. If $h=1$, also allow replacing $\beta$ by $\beta+j b_H$, in the sense of adding the image of that scalar class in $H^1(A)$, for $j\in\mathbf F_3$. This changes $P_0$ in the construction to $P_0+jQ$. When $h\ne1$, take only $j=0$. Such changes preserve the image under $\phi$ and local triviality off the old set.

If **none** of these choices is locally trivial at every old place, the dual detector can be made directly. Choose local dual Kummer classes $y_v$ at the old places giving nonzero total local pairing with $(\beta_v)$, but zero total pairing with $b_H$ if $h=1$. This is exactly finite-dimensional duality applied to the stated alternative. First make all primary and dual cuts modulo the distinguished classes as in primary.md. At the added places take $y_v=0$. Denote all these places by S. A single extra H-prime splitting D and H produces a dual class y with these local data. In detail, apply Poitou–Tate to the dual module with zero conditions on S and unramified conditions elsewhere. Its relaxed opposite consists of scalar characters unramified outside S. The functional on these characters given by the old $y_v$ vanishes on w, and on $b_H$ when $h=1$. Restricting to the kernel of the D and H rotations over the sign field, these are exactly the relations on the scalar characters. Choose a Frobenius there giving the negative functional with the prescribed nonzero ramification at the new prime. Chebotarev and Poitou–Tate now give y. The valuation-one H-test adds precisely this line.

The form $B(b_G,y)$ equals the sum of those local pairings up to a common nonzero scalar. In fact lift the ternary class $\beta$ to $H^1(A[3])$ and adjust the global ternary boundary to project to $b_G$ up to sign. Its local differences in the definition of B then represent $\beta_v$ modulo the primary Kummer condition. Thus $B(b_G,y)\ne0$. This is exactly the missing nonzero dual entry of exceptional.md. All later primary detections can be chosen to split y by the commutator construction. The original decision on the w-row, including the finite $B(b_H,w)$ test if an independent $b_H$ is present, therefore applies.

In the remaining case fix a locally trivial choice of $\beta+j b_H$ as allowed above. Denote it again by $\beta$, and put $P=P_0+jQ$. For any specialization matching the old balls, $\beta$ belongs to $\mathrm{Sha}(A)[3]$, including all the later fresh primes. We now produce a computable extra functional on the primary Selmer space.


## 3. A lift and its functional

Use $T/K$ for the constant field extension, and $(S,B)$ for the binary parameter, so $s=S/B$. The second coordinate B here is denoted T in normic.md. Denote the primary alternating form of primary.md in this note by $\mathcal B$.

There is a global lift $\widetilde Z$ of the specified Z through $\nu:A'\to A$ over $K(s)$ whose restriction over $T(s)$ is
$$
                 \kappa\big(d(s-t_{1-j})\big)Q',\qquad d\in T^\times.      \tag{8}
$$
Here is the reason for the constant and the exponent one, with details in C30/secondary.md. For coordinates $z_i$ of P, the boundary under $\nu$ is $\kappa(z_2/z_1)$, and
$$
 \frac{z_2}{z_1}=C_j\frac{s-t_{2-j}}{s-t_{1-j}} .
$$
For the three preimages of the consecutive conjugates of P use cube roots $X_i^3=\sigma^i(z_2/z_1)$. The condition that their sum be zero fixes their product to exactly one constant $c_j\in K^\times$, a cube root of $NC_j$. This follows since changing one radical by $\zeta$ adds $Q'$, and Galois permutes the three choices of preimage equations. The obstruction to lifting Z is the cyclic algebra of $T/K,c_j$, up to inversion, by concatenating the chosen preimages. At every completion choose a locally soluble old parameter for $\beta$, at other places any allowed smooth section. Local triviality of $\beta$ splits this constant obstruction. Hence $c_j=Ne$ for some $e\in T^\times$. Choose d with $\sigma d/d=C_j/e^3$ by Hilbert 90. For $X^3=d(s-t_{1-j})$ take the preimage of P with radical $e\widetilde\sigma X/X$, where $\widetilde\sigma$ lifts $\sigma$. This defines the lifted cocycle on the generator together with (8) on the subgroup. The conjugation relation is the identity for $z_2/z_1$, and the cube relation follows from the product $c_j\widetilde\sigma^3X/X$. Only these fixed constants and a smooth specialization are used in (8).

For a specialization let $\widetilde\beta$ be the class of a lift over K. Locally it maps to zero under $\nu$, so choose $c_v\in H^1(K_v,V^*)$ mapping to it. For z in the primary Selmer space over $\mathbf Q$, set
$$
                     \eta(z)=\sum_{v\text{ of }K}
                                  \operatorname{inv}_v(c_v\cup z_v).
$$
Local duality makes this independent of the local representative. Global reciprocity makes it independent of the global lift. This functional has two properties.

1. It vanishes on global $\phi$-Kummer classes. Indeed $\widetilde\beta$ is killed by nine, since $\nu\widetilde\beta=\beta$ is killed by three. Choose a global lift to $H^1(A'[9])$. Locally this differs from $c_v$ by a 9-Kummer class. Pair against the 9-Kummer class of a rational $P'\in A'(\mathbf Q)$. The latter class pairs trivially with the difference by local Kummer isotropy. Pairing $c_v$ with that 9-Kummer class is exactly its pairing with $\partial_\phi P'$ up to a fixed scalar, by compatibility of the Weil pairings and $\nu\partial_3 P'=\partial_\phi P'$. Thus the sum is zero by global reciprocity.
2. If $b_G$ is globally $\nu$-Kummer, $\eta$ is a row of the ordinary primary form $\mathcal B$, up to sign. Indeed the descended $\beta$ then belongs to $\mathrm{Sha}(A)[\phi]$. Choose a primary Selmer representative over $\mathbf Q$. Lifting this representative through $A'[3]$ over K as in primary.md gives precisely a $\nu$-preimage of $\beta$, and the local corrections in the definition of $\mathcal B$ represent that preimage.

## 4. Moving the pole terms to prescribed places

In (8) the exponent one is essential. At a pole of s the radical may ramify. For any one global homogeneous pair $(S,B)$ add to the lift the global kernel character $\kappa(B)Q'$. Its restriction over T is now
$$
                          \kappa\big(d(S-t_{1-j}B)\big)Q'.            \tag{9}
$$
There is no change to $\eta$. Enlarge the fixed old set for all constants in (8), and include good small places as needed. Outside it assume the binary pair is integral primitive, except possibly where all primary characters being evaluated are zero.

At an H-prime every z being evaluated is zero by the strict local condition. At all other new primes where the pair is primitive the radicand in (9) is a unit. The lift is unramified because inertia is contained in $G_T$ and the restriction there is unramified. At good reduction the local correction $c_v$ can be taken unramified. This follows either by lifting the unramified local trivialization of Z through the étale isogeny or by vanishing of unramified cohomology of the good abelian scheme. The same holds at a G-prime. There Z is unramified with values in the identity component as proved in §1. Choose its unramified local trivialization in that component, then lift through the component-quotient isogeny $\nu$ over the maximal unramified field. This is surjective there by split Tate uniformization. These assertions include the two terminal primes, regardless of whether z vanishes at G. Thus every unprescribed contribution to $\eta$ vanishes, since z is unramified at the remaining places.

Consequently one can control $\eta$ by the local homogeneous scales. At a prescribed place, scaling $(S,B)$ by $\theta\in\mathbf Q_q^\times$ leaves s fixed and adds $\kappa(\theta)Q'$ to the correction. For z restricted from $\mathbf Q$, the change in the total over this rational place is the ordinary local cup with z multiplied by $[K:\mathbf Q]$ and a fixed unit modulo three. Indeed $V^*=\mu_3$ over $\mathbf Q$, with $\zeta\mapsto Q'$ a Galois-module isomorphism. All the local terms are constant in small neighborhoods. One can see this on the finite equations for (8) and a local point on the twist defined by Z, lifted through a finite étale isogeny in a local analytic neighborhood. Use (9) with the **same global B** throughout. This does not assert that rescaling a fixed global pair changes the functional. The specialization allows independent local scales while the new poles are left free. Their contributions for the unadjusted lift are precisely what the global correction transfers to the prescribed terms.

## 5. Realizing the prescribed scales with the scalar pairing constraints

Run the primary cuts, keeping $\langle w\rangle$ and also $b_H$ if $h=1$, it is independent, and it survived the local choices. The dual space prior to the terminal prime is $\langle b_G\rangle$. The local obstruction $\mathcal B(b_H,w)$ from primary.md must be zero if that row is present. This is the same necessary finite test and is unaffected by the following good places.

**When the second primary line $b_H$ is present**, use two good places with the two vectors of unramified readings on $w,b_H$ independent, by Chebotarev. Choose any good sections there, with H and G units. Scaling by powers of the local prime allows one to arrange
$$
                            \eta(w)=0,\qquad \eta(b_H)\ne0 .
$$
The other local contributions are fixed first. Ordinary degree-three Schinzel realizes the data with no normic construction: use a line $(S,B)=v_0+Nv_1$ in the binary plane with the prescribed balls, using the unit-at-zero-or-one argument of normic.md §4 for absence of any other common contents. A nonconstant projective line gives two irreducible cubics after excluding the finitely many directions with bad leading coefficient. The familiar sign adjustment at the G output gives the harmless sign. No other new contribution to $\eta$ occurs.

**When the only retained primary line is w**, add a single G-prime $\ell$ splitting D,H,G and K, with zero readings on all relaxed classes opposite the primary module for the already specified places. As in commutator.md, but simply using complete splitting, this gives a primary class x ramified only at $\ell$ and zero at all earlier places. The dual $b_G$ vanishes there. Thus the new primary space is $\langle w,x\rangle$. At another good site chosen in advance require w nonzero unramified, x zero, and good reduction. Use its local uniformizer to tune $\eta(w)=0$. At $\ell$, w is zero and the ramification of x pairs nontrivially with the unramified unit cube classes. Thus use a local unit to tune $\eta(x)\ne0$.

It remains essential to make the ordinary pairing $\mathcal B(w,x)$ zero. If $D\simeq H$, w is the H-root class. Choose $\ell$ also splitting the finite radical data at a G-root for the ordinary primary lift of $b_H$ in exceptional.md with the two curves interchanged. This makes that ordinary local contribution zero. At every other old place x vanishes, and all new terms vanish as there. The ordinary degree-three line construction again suffices.

Otherwise apply normic.md, in its version for arbitrary distinct cubic fields with D cyclic. All hypotheses hold. In particular $w,x$ are independent of the H rotation over the sign field, by the nonisomorphism and private ramification. The point on the auxiliary norm equation at $\ell$ is required to have all coordinates $Y/B$ cubes, which is possible since H is close to one there. The argument of primary.md §“The remaining entry” gives $\mathcal B(w,x)=0$. This is compatible with **all** the just prescribed scales. Indeed use local target Q and tangent base point P at the same $S,B$, with $Y_P=Y_Q/R$ as in normic.md. At direction $v=Q-P$, the actual projection formula there gives
$$
                          Q(v)=N(Y_P)N(R-1)\,Q.
$$
This holds also on projecting v to the chosen complement of P, since adding a multiple of P to v does not change $Q(v)$. Scaling both P,Q locally by $\theta$ multiplies the resulting vector $Q(v)$ by $\theta^4$, hence changes its scale by $\theta$ modulo cubes. One can therefore set the output scale arbitrarily before the auxiliary norm-plane choices. This preserves $Y/B$, all section and pairing data, and the abelianization test since H scales by a cube. The central condition of normic.md is imposed only after choosing these balls. The prescribed tangent directions can then be approximated as closely as needed. At the possible extra denominator prime d, both w and x are zero. At all other unspecified primes the binary pair is primitive by the two resultant orders, so §4 applies.

**Terminal check.** In either construction all primary characters survive the sole new H-prime. For w use cyclic norm reciprocity, for $b_H$ simply an H-root, and for x use reciprocity since x was zero at the old places except at $\ell$ where a is a cube, and every other nonterminal H-prime has x zero. Thus the H-prime adds only the dual torsion line $[a]$, independent by its fresh valuation. The G-prime is harmless. This proves existence of one specialization with primary space $\langle w,z\rangle$, dual space $\langle b_G,[a]\rangle$, and
$$
               \mathcal B=0,\qquad \eta(w)=0,\qquad \eta(z)\ne0 .
$$
Here z denotes $b_H$ or x, respectively.

## 6. Parity and the conclusion

Since $\mathcal B=0$, property 2 of §3 and the nonzero $\eta(z)$ show $b_G$ is not globally Kummer. The dual Sha kernel therefore has dimension exactly one. The primary kernel is odd-dimensional by the square-order argument of result.md and at most two-dimensional. Thus its dimension is one. The primary Kummer line is killed by $\eta$ by property 1 and must be precisely $\langle w\rangle$. This proves rational solubility.

Combining the two branches of §2, the only negative tests needed here are local solubility and the previously defined finite $\mathcal B(b_H,w)$ test if an independent $b_H$ survives at all old local choices. In particular there is no further constraint involving the ratios of differences between H-roots and G-roots. The residual primary coincidence $\delta=\chi,\ J\simeq G$ of commutator.md is a different case.
