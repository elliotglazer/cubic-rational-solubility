# C21. Matching primary signs and the normic tangent construction

This note and [normic.md](normic.md) build on [result.md](result.md) and [exceptional.md](exceptional.md). They give a further **conditional decision**, allowing a finite obstruction on the primary side. The new input beyond the project's usual elliptic (E) is **ordinary Schinzel for pairs of irreducible integral polynomials of degree nine**, in addition to the degree-three pairs in result.md when invoking that case. We also use the precise nonabelian theorem on one cubic norm plane in paper/normprimes.tex (NP), as an explicit project input. We never require nonabelian Schinzel on the two outputs.

## Scope

Use $H=ps^3+s+r,\ G=H-1,\ J=H+\operatorname{disc}(H)/(27p^2)$, and take H, G, J and D to be cubic fields. Require $h=\delta$, with $b_H,w$ independent. Write $j=\chi hg$. Assume

* there is a prime splitting D and G completely with J irreducible,
* if $g=\chi\delta$, there is a prime splitting D and H completely with J irreducible.

These conditions are finite Galois group tests. They are automatic if $\delta\notin\{1,\chi\}$ and $g\ne\chi$, by comparing the signs $j,\delta,g$ in the first case and $j,\delta,h$ in the second. The test primes may be required to split the sign fields and the cyclotomic field as well. The case $J$ reducible has the separate geometric treatment of C17.

Under the stated inputs, the existence of a rational point is equivalent to the finite local test below. The necessity is unconditional. The construction makes no use of a finite list of geometric classes and does not change the working elliptic finiteness premise to one over varying extensions.

## The finite test

Start with local solubility of X. Choose S as in result.md, enlarging by fixed lattice and small prime exceptions of NP for H, and all primes up to 50. Use local smooth sections with $s$ finite and $H(s)\ne0,1$. The primary and dual groups are as in (2) of result.md.

* If an old locally soluble section fails the primary condition on $b_H$, accept by exceptional.md. All other old places use any locally soluble section.
* Otherwise $b_H$ belongs to the primary condition on every locally soluble section. This also holds outside S. At an H-prime the existence of a simple H-root forces vanishing of $b_H$ locally, and the good and G-primes have the required inclusion directly. Form the explicit lifting test $B(b_H,w)$ below and accept if and only if a simultaneous choice on S makes its sum zero.

For the lift, work over $K=\mathbf Q(\zeta_3,\sqrt\delta)$. The quotient $A'_a$ is the curve $E_{1-a}^{\,\chi\delta}$ from result.md, with its coordinate-flex isogeny identified with $\nu$ up to the choice of generator. Indeed in the Fourier coordinates of that note the map to the triple
$$
                        (x^3:y^3:(1-a)T^3)
$$
has image $E_{1-a}$ since the sum of these coordinates is $3Txy$. It has degree three by the invariants $x^3/T^3,y^3/T^3,xy/T^2$ of the rotation, takes $P_0$ to a coordinate flex, and takes $R$ to another. The cyclotomic involution exchanges x and y, adding the sign $\chi$ on the quotient. This proves the identification.

Thus interchange the two curves in exceptional.md and use $m=a=pN(s-t)$, with t an H-root. Since $b_H$ satisfies the primary condition at every chosen place, the same local cup argument proves that p is the norm of a fixed $d_H$ in $K(t)/K$. Take the explicit lift F of $b_H$ using $U_i^3=d_{H,i}(s-t_i)$ as in that note. Enlarge S for the support of $d_H$. Define the test on S by summing the local invariants of $F_v-\partial_3 P_v$ against $w_v$ over the places of K above S, with $\partial_\phi P_v=b_{H,v}$. The difference is read through the submodule $V^*$ of $A'_a[3]$. This is the same well-defined expression as in exceptional.md with the curves interchanged.

Outside S every contribution is zero for any global specialization satisfying both primary conditions. At an H-prime w is zero. At a G-prime the radicands are units and the local toric lift used in exceptional.md is unramified, as are w and the correction class. At a good prime the unramified argument there applies, including poles. Consequently the test is necessary for a rational point. Indeed a rational point on the smooth surface gives a rational point on its open set of smooth sections by unirationality of smooth cubic surfaces with a point. The class w is then globally Kummer and the lifting pairing is alternating, as proved below.

The test involves only finite local data. For example the norm element is found by enumeration once the norm condition holds. The local subgroups and the possible triples of local Kummer cocycles can be tested in the first-order theory of the corresponding finite extensions of $\mathbf Q_v$. More explicitly, the required finite point and radical data lie in Galois extensions of bounded degree, bounded by the orders of their permutation groups. One can use the compositum of representatives of all such extensions locally, enumerate actions, and express all displayed field equations and cocycle identities in coordinates over $\mathbf Q_v$. This includes the sections over the base field that give points on X, and the existence of division points for each tested Kummer condition. Local cohomology of each order-three module and its cup products are finite and computable by adjoining $\zeta_3$, taking valuations and unit classes modulo cubes, and using the local norm-residue pairing. The sum test is then a finite disjunction over local values. Alternatively, the nonzero obstruction gives an unconditional negative certificate when every old selection fails.

## The alternating form and the scalar switches

For either Selmer group use the lifting form B over K as in exceptional.md. For any locally allowed class a global lift through the appropriate ternary torsion exists over K, since its obstruction on the kernel is locally zero and that kernel is isomorphic to $\mu_3$ over K. The form is bilinear, and a global Kummer class is in its left radical. It is alternating. To see this, pair a global ternary lift F with itself by the Weil pairing and sum invariants. Globally the sum vanishes. Locally write $F_v=\partial_3 P_v+d_v$. The ternary Kummer image is isotropic by Tate duality, and so is the one-dimensional kernel supporting $d_v$. The two cross terms agree by graded commutativity and alternation of the Weil pairing. Thus twice the self-pairing in B vanishes. In particular B descends to an alternating form on the image in the corresponding Sha kernel over $\mathbf Q$, since the global classes and local points were restricted to K. No finiteness over K is used.

Fix accepting old parameters and shrink their balls to keep the test constant. Perform the cuts of result.md modulo the invisible classes. The spaces can be cut to
$$
       U=\langle w,b_H\rangle,\qquad
       U^*=0\ \text{or}\ \langle b_G\rangle ,
$$
with the latter possibility only for $g=\chi\delta$. If needed, insert the extra H-prime of exceptional.md splitting D,H, with J irreducible. This gives $U^*=\langle b_G,y\rangle$, with a choice between two roots still reserved. If present, fix the dual norm lift as in that note and prescribe good sections at any extra support primes before the new steps. Include all primes prescribed so far in a finite set $S_0$.

Choose two fresh primes $\ell_1,\ell_2$ splitting D,G,K, with J irreducible, where every current dual class vanishes, and having identical Frobenius elements, in suitable embeddings, on the finite extension cut out by all dual classes unramified outside $S_0$ and the named fields. Such primes exist. The potential additional y is ramified at its private H-prime, chosen outside the named root fields' ramification, so its reading can be set to zero without changing the named fields' Frobenius. If $b_G$ occurs it vanishes by splitting G. Lift the resulting Frobenius to the whole finite extension and use Chebotarev twice.

There is a class $x\in H^1(\mathbf Q,V)$ ramified at both $\ell_i$, zero at $S_0$, unramified everywhere else. In fact take the Selmer conditions zero at $S_0$, unramified elsewhere. Opposite nonzero ramification readings at the two split primes, in matching local identifications, annihilate the relaxed dual group by the identical Frobenius condition. Poitou–Tate gives x. Impose G of order one at both sites. This grows the primary space by two, leaving the dual unchanged. Cut back one primary dimension by an H-prime splitting H,D and the x class, with nonzero reading on the unwanted fourth generator. The same independence argument as in result.md applies. Now
$$
                    U=\langle w,b_H,x\rangle .
$$
All old $x$-localizations are zero except at the $\ell_i$. The w-localizations at both these sites are zero. At each $\ell_i$ the parameter is close to a G-root, and a is close to one.

We will obtain these exact conditions up to the familiar terminal torsion classes. At $\ell_1$ the switch of exceptional.md with the curves interchanged gives a nonzero change in $B(b_H,x)$, since x is ramified and the J-polynomial for the reversed pair $(1-H,-H)$ has the negatives of the original roots. Indeed if the monic constants of H,G are B,C as there, the reversed constants are C,B in that order, so the expression for the monic J constant changes sign. Its splitting field is unchanged.


This switch does not affect $B(b_H,w)=0$ since w vanishes at $\ell_1$. The possible earlier H-switch changes $B(b_G,y)$ as before, independently of the G-switch since y vanishes at both $\ell_i$, and x,w vanish at the H-switch. All further choices at good places with no new ramification of x,y contribute zero. Thus one can prescribe both nonzero entries while preserving $B(b_H,w)=0$.

## The remaining entry and an auxiliary norm condition

We want $B(w,x)=0$. The following identity reduces this to controlling integral coordinates on a threefold, independently of the order-three lifting class. Let
$$
 k=\mathbf Q(\sqrt\delta),\qquad L=kD,\qquad
 Z:\quad N_D(Y)=H(S,T)
$$
where the right side denotes the binary homogenization. The field k is $\mathbf Q$ for $\delta=1$, and $L/k$ is cyclic of order three. The aim is to choose the final $s=S/T$ from a rational point on Z. This imposes **no trace requirement** on Y.

Denote the old primes by $S_1$, including the cuts and the two $\ell_i$. Assume the following for the moment.

1. The prescribed old choices and the two new terminal prime properties in result.md hold. In particular x is zero at all H-primes. At the $\ell_i$, all three coordinates of $Y/T$ are local cubes.
2. Outside $S_1$ and the H-primes, either Y is integral of unit norm in one fixed global homogeneous scaling, or x is locally zero and $H(S,T)$ has valuation divisible by three. The specified scaling may be integral only away from $S_1$.

The cohomology class $w\cup x$ in $H^2(\mathbf Q,\mathbf F_3)$ vanishes. Indeed at $S_1$ one of the two classes is zero, and elsewhere both are unramified. Apply restriction to K and Brauer reciprocity. Choose a cochain c with
$$
                             dc=w\cup x .
$$
Take it unramified outside $S_1$. To justify this, off $S_1$ its restriction to inertia is a homomorphism, invariant under the decomposition group since w,x are unramified there and the coefficient is trivial. A nonzero one is possible only at primes $q\equiv1\bmod3$, and is removed by a multiple of a cubic Dirichlet character of conductor q. The finitely many adjustments do not change the displayed differential. Choose representatives of w,x vanishing on local groups over K whenever their local class vanishes there.

Over K use additive Kummer notation $\lambda=\kappa(a)$. As in the explicit lift, a global ternary lift of w has the form $wR+\alpha Q$, now on $A'_a$ with $d\alpha=-\lambda\cup w$. The cochain
$$
                           \alpha\cup x-\lambda\cup c
$$
is a global 2-cocycle. Identify its coefficients with $\mu_3$ over K. At every place where x vanishes, the form $B(w,x)$ has zero contribution, and c is a local character. At a G-prime $\lambda=0$, the toric lift gives the local term $\operatorname{inv}(\alpha\cup x)$, up to the same harmless scalar in the global pairing convention. A change of the radical to the one near one alters this term by a multiple of $w\cup x$, zero locally. Elsewhere at good reduction away from the old primes, the difference between the global 2-cocycle and the local pairing term is an unramified 2-cocycle. Indeed choose an unramified local ternary lift of w and use the same differential. This includes poles since their order in a is a multiple of three. Global reciprocity yields, up to sign,
$$
        B(w,x)=\sum_{v\,:\,x_v=0}\operatorname{inv}_v(\lambda_v\cup c_v).
                                                                    \tag{6}
$$

Restrict c to $KL$, where it is a character. At places with $x_v=0$, projection gives the corresponding term of (6) by pairing $c|_{KL}$ with Y and summing over the places above v. Indeed $N_{KL/K}(Y)=H(S,T)=aT^3$. At all other places outside $S_1$, Y has unit norm and is integral by condition 2, so the lifted local pairings vanish by unramifiedness. At the $\ell_i$ the ratios $Y/T$ are cubes, and the common scalar T contributes zero. To see the latter, over a split place the three conjugate characters have the form $c_v,c_v+x_v,c_v-x_v$ in some order, by $dc=w\cup x$, so their sum vanishes. These are all remaining places where x can be nonzero. Reciprocity over $KL$ now gives $B(w,x)=0$.

## Completion assuming the normic construction

The two required properties are proved in [normic.md](normic.md) using NP and ordinary Schinzel for the two degree-nine polynomials. At the terminal H-prime for $\delta=1$, the splitting argument must include x and $b_H$. Indeed both are ordinary cubic characters in this case. For $b_H$ this follows directly from an H-root, and for x the local cyclic algebras with a vanish elsewhere by x being zero on the old set except for the $\ell_i$ where a is a cube. The old adjustments and any H-primes other than the last have x zero. At all remaining unramified places a is a unit modulo cubes. Reciprocity forces x to vanish at the last H-prime. The new dual torsion line is again $[a]$. For $\delta=\chi$ the terminal G-prime adds just the primary torsion line $[1-a]$. Both are independent by their fresh valuations.

The dual Sha kernel has dimension zero if the dual switch was unnecessary and two otherwise, since its pairing is then nonzero. The primary test has a nonzero entry $B(b_H,x)$ and zero w-row. Its Sha kernel has dimension at least two, at most three, and even by the perfect Cassels–Tate pairings under (E). It therefore has dimension exactly two. The Kummer subspace, containing any torsion line just mentioned, is exactly the radical of the primary test by dimensions. This puts w in the Kummer subspace and gives the desired rational point on one section of X. Zero of $B(b_H,w)$ alone would have been insufficient, as an isotropic kernel could lie inside the image of the dual isogeny on higher-exponent Sha.
