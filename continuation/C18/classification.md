# All degree-two classes on the full group of triples

C18 continuation, 22 December 2026. This gives a cochain description of what the level-two tests exhaust. It also shows exactly where a subgroup retaining some previously prescribed marks can differ from the full group.

## Statement

Use the full profinite group of triples $\mathscr P$ of [universal.md](universal.md), with projection $\pi:\mathscr P\to G$, coefficient $\mathcal M=\mathbf Q_3/\mathbf Z_3(1)$, frame kernel $K=\lambda T\rtimes\langle\sigma\rangle$, and pure translations $N=\lambda T$. Assume that the absolute first equation has a solution $B_0$ and that the primitives $a_{\mathbb B}$ exist, as in §1 of `paper/basejoint.tex` at lines 159–199 and 346–352. These assumptions hold under the adelic input of that paper, with $G$ the absolute group of the number field. Write $U$ for the universal $D$-cocycle obtained after subtraction of $B_0$ and $D^*=\operatorname{Hom}(D,\mu_3)$. On $K$ this is $(1,i,\lambda b)\mapsto(i,-b\bmod\lambda)$. It identifies $K^{\rm ab}$ with $D$, since $[K,K]=(\sigma-1)N=\lambda^2 T$.

For continuous cohomology there is an exact sequence
$$
0\longrightarrow H^1(G,D^*)\xrightarrow{\ \ell\mapsto\ell\cup U\ }
\frac{H^2(\mathscr P,\mathcal M)}{\operatorname{inf} H^2(G,\mathcal M)}
\xrightarrow{\ \operatorname{comm}_N\ }
\operatorname{Alt}(N,\mathcal M)^{G,\sigma}
\xrightarrow{\ b\mapsto[E_b]\ } H^2(G,D^*).
$$
Here the last term has no asserted surjectivity. Inflation of the base classes is injective as well. For each $b$ choose a deck-invariant extension $\mathbb B$ to $T$. Its derivative automatically has level at most two. The class $[E_b]$ is the obstruction obtained by the prism formula of `basejoint:prism` for $\mathbb B$. It is independent of the extension. Keeping all such forms and allowing the primitive to vary, the tests
$$
                   \Gamma_{\mathbb B}(W)-e\cup U,\qquad de=E_b
$$
give **every class modulo inflation**. This includes the inflations of arbitrary higher-precision classes with coefficients mapped to $\mathcal M$. It says nothing about cochains which are not closed.

## Straightening over the frame kernel

Use normalized inhomogeneous cochains and suppress inflation in formulas. The key assertion is that if
$$
             dL=A\cup U,\qquad A\in Z^2(G,D^*),
$$
and the restriction of $L$ to $N$ has zero commutator, then modulo a coboundary
$$
               L=\ell\cup U+L_0,\qquad d\ell=A,\quad
               L_0\in Z^2(G,\mathcal M).
$$
The differential vanishes whenever either of its first two arguments is in $K$. Thus $L|_K$ is an honest cocycle. It is cohomologically zero, as follows. The extension over $N$ is abelian, and the cocycle on the compact profinite group factors through a finite quotient. Split the resulting abelian extension by the divisible coefficient group and pull back, giving a continuous lift $t(n)$. Choose an order-three lift of the scalar generator, again by divisibility. Its conjugation on $t$ differs from $t(\sigma n)$ by a continuous character $f(n)$. Correcting $t$ by a character $p$ with $p((\sigma-1)n)=f(n)$ kills this difference. Such an extension exists since $\sigma-1$ is injective with open image and the target is divisible. The extension remains continuous because its restriction to that open image is continuous. The two lifts now split over $K$.

Choose a normalized continuous set section $s:G\to\mathscr P$, for example by locally constant choices of lifts of the finite cocycle $\eta$. Subtract a coboundary to make $L|_{K\times K}=0$, extending any primitive by the decomposition $k s(g)$. Subtract a further coboundary $df$ with $f(k s(g))=-L(k,s(g))$. It makes $L(k,s(g))=0$ and preserves the preceding normalization. The equality $dL(k,k',s(g))=0$ now gives $L(k,x)=0$ for every $x\in\mathscr P$. The two identities $dL(k,x,y)=dL(x,k,y)=0$ then imply
$$
              L(kx,y)=L(x,y),\qquad
              L(x,ky)=L(x,k)+L(x,y),
$$
using normality of $K$. The map $k\mapsto L(x,k)$ is therefore a continuous character of $K$ factoring through $D$ and depending only on $g=\pi(x)$. Define $\ell_g(gU(k))=L(x,k)$. This is well-defined with values in $\mu_3$ because $D$ has exponent three. Now $L-\ell\cup U$ is unchanged by left multiplication of either variable by $K$, since $U(ky)=U(k)+U(y)$. It equals a normalized inflated cochain $L_0$. Comparing differentials with third argument an arbitrary $k\in K$ gives $d\ell=A$ by surjectivity onto $D$, and hence $dL_0=0$. All modifications are continuous. The argument requires no homomorphic section over $G$.

## Exactness and independence

Given a class $\xi$, let $b$ be its commutator on $N$. Conjugation in the extension gives the claimed equivariance. Indeed a lift of $g$ with scalar zero acts on $N$ by $R_g$, and a scalar frame acts by $\sigma$. As shown under “The commutator term” in [universal.md](universal.md), pull back $b$ by $\lambda$ in both entries and divide by three among deck-invariant alternating forms on $T$ to obtain $\mathbb B$. Then $d\mathbb B$ kills $N\times N$, equivalently it kills $\lambda^2 T$ in either slot. The cochain calculation at `basejoint.tex:281–372` gives
$$
 d\Gamma_{\mathbb B}=E_b\cup U,\qquad
 \Gamma_{\mathbb B}|_{N\times N}=\tfrac12 b .
$$
The second formula uses the vanishing of $J^{\rm lin}$ on the splitting kernel and normalization of $a_{\mathbb B}$. Thus $L=\xi-\Gamma_{\mathbb B}$ satisfies the straightening assertion with $A=-E_b$. Taking $e=-\ell$ gives the claimed description. Conversely any $de=E_b$ produces a closed class with commutator $b$. Applying straightening to the difference of two choices of $\Gamma$ for the same $b$ shows the two obstruction cocycles are cohomologous. The same argument on a sum proves additivity of the obstruction map.

For injectivity suppose $\ell\cup U+L_0=df$ with $d\ell=dL_0=0$. Restriction to $K$ makes $f|_K$ a character $a\circ U$ for $a\in D^*$. Subtract $a\circ U$ from $f$ and $da$ from $\ell$, using $d(a\circ U)=da\cup U$. Now $f|_K=0$, and evaluation at $(k,x)$ gives $f(kx)=f(x)$, so $f$ is inflated. Evaluation at $(x,k)$ forces $\ell=0$ after the correction. This proves both injections. Taking the extension zero when $b=0$ proves exactness at the middle quotient.

## Interpretation

In computing local Kummer sums, the divisible part of the level-two forms has zero pure value by `basejoint.tex:240–266`. This is a separate vanishing statement about evaluations. The cohomology sequence itself uses all forms. It gives a structural bound for additional tests on the full triples, including at precision well beyond two. A class defined only after a lower cocycle has been fixed can belong to a different group. The unrestricted conclusion cannot be applied to it without an extension argument.
