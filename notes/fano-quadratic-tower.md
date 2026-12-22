# A quadratic tower of obstructions for the Fano method

22 December 2026. This research note seeks the general induction from the affine path formula in fano-jet-affine and the initial rigidity construction of fano-universal-jet. Terms are proposed proofs for internal audit.

## 1. The normalized vertical problem

Let $\mathcal P=\mu_3\rtimes G_k$. Use $T=\chi T_3(J)$ with the old Galois action and the deck action by the scalar $\sigma$ for a generator, and put $A=\lambda T$. Pull back to the ground field by $g\mapsto(\phi(g),g)$ for the candidate scalar twists. Fix a continuous lift $a$ of $\eta$ to a cochain in $T$ on $G_k$ and pull back by projection. Set $k=-\partial a$, a $2$-cocycle on $\mathcal P$ with coefficients in $A$. The letter $k$ for this cocycle will be distinguished from the field by context. A positive lift $X_{d+1}$ of $\eta$ is equivalent to
$$
               v=X-a\in C^1(A_d),\qquad \partial v=k\bmod\lambda^d A,
               \qquad A_j=A/\lambda^j A.
$$
Use the local lifts provided by geometry for the original places, modulo coboundaries in $A_d$ and scalar conjugacy. At other places use ordinary Kummer conditions. We will arrange that every added ramified place has a fixed residual affine centre for $\eta$ (for example a rational line), and that the local $X$ is an actual coboundary with that centre modulo $\lambda$. Its higher centres can be arbitrary lifts of the specified one. At places of good reduction without scalar ramification take unramified local lifts to all further precisions. These conventions ensure availability of actual local lifts $V$ with $\partial V=k$ through any required precision.

Use homogeneous indices so $v_{ij}$ denotes the transported value along the edge $ij$. Thus $v_{01}+v_{12}-v_{02}=k_{012}$. Use $\mathscr M=\mathbf Q_3/\mathbf Z_3(1)$ and write $A^*$ for continuous homomorphisms to $\mathscr M$. 


## 2. Tangent obstruction and its integration

Let $B$ be an alternating biadditive form on $A_{d+1}$ to $\mathscr M$, invariant by the scalar and equivariant at its leading residual coefficient. For such a form the adjoint rule is $\lambda^\dagger=-\lambda$. Let $b$ be a $1$-cochain on $\mathcal P$ valued in $A_{d+1}^*$. Use the notation
$$
 C_{01}=B_1-B_0,\quad H_{012}=B_0(k_{012},-),\quad L=\partial b+H .
$$
Require $C,L$ to have level at most $d$, that is, to factor on $A_d$ (in either input for $C$). Then
$$
                   y_{01}= b_{01}+B_0(v_{01},-)
                          \quad\text{on }\lambda^d A_{d+1}
$$
is a residual test cocycle. Conversely every affine test $y$ on the universal twists, in the sense of fano-jet-affine §8, admits such a presentation. In fact its linear part on $v_1$ is the leading coefficient of a scalar-invariant alternating form precisely for the adjoint sign of that formula. One may lift any such matrix over the unramified coefficient vector space, respecting adjoint by averaging, and correct any remaining dependence on $\mathcal P$ by lifting $b$. The test being a cocycle gives the condition on $L$, since the differential is $L_{012}+C_{01}(v_{12},-)$. The lifting of $b$ can be chosen to restrict to a cocycle on $\mu_3$ (any value on its generator obeys the norm relation). More precisely make $b(s,g)=b(s,1)+s b(1,g)$ for $s\in\mu_3$ and $g\in G_k$. Indeed $k((s,1),(1,g))=(1-s)a(g)$ need not be zero, so **this last choice must instead be made with the correction for $H$ given below**.


The corrected formula is $b(s,g)=b(s,1)+s b(1,g)+B((1-s)a(g),-)$. This makes $L((s,1),(1,g))=0$. The corresponding property mod the leading projection follows from the condition on $L$.

Consider the following local functional on a true lift and the indicated global $3$-cochain:
$$
\begin{aligned}
 F_{012}(V)&=\tfrac12 B_0(V_{01},V_{12})+b_{01}V_{12}
                  +\tfrac12 H_{012} V_{02},\\
 D_{0123}(v)&=\tfrac12 C_{01}(v_{12},v_{23})+ L_{012}v_{23}
       +\tfrac12 C_{01}(k_{123}, v_{13}-k_{013})\\
 &\hspace{18mm} +\tfrac12(H_{123}k_{013}-H_{012}k_{023})-b_{01}k_{123}.
\end{aligned}                                                     \tag{1}
$$
Here $D$ only needs $v$ through level $d$. For a true full local lift $V$, $\partial F(V)=D(v)$. Indeed the differential of the first term gives the $C(v,v)$ term and half of $H_{012}v_{23}+B_0(k_{123},v_{01})$. To these terms add the differential of the second term, $\partial b\, v-b k$, and half of
$$
 \partial(H_{012}v_{02})=C_{01}(k_{123},v_{03})
                  + H_{123}(k_{013}-v_{01})+H_{012}(v_{23}-k_{023}).
$$
The pieces combine as in (1), since $v_{03}-v_{01}=v_{13}-k_{013}$.


For a cochain lift $U$ of the global $v$, put $K=\partial U-k$ in the top layer. One has the more precise identity
$$
 \partial F(U)-D(v)=
 -\tfrac12(K\cup y+y\cup K)
            +\tfrac12\partial\big((b_{02}-H_{012})K_{012}\big).       \tag{2}
$$
Indeed, relative to the exact expansion above, the extra terms are
$$
 \tfrac12\{B_0(K_{012},U_{23})-B_0(U_{01},K_{123})\}-b_{01}K_{123}
                      +\tfrac12(H_{123}K_{013}-H_{012}K_{023}).
$$
Since $C$ kills the top input, $B$ may be transported freely on these terms. Subtracting the stated cup terms and multiplying by two leaves
$$
 b_{23}K_{012}-b_{01}K_{123}+H_{123}K_{013}-H_{012}K_{023}.
$$
The first two terms are $\partial(b_{02}K_{012})+H_{013}K_{123}-H_{023}K_{012}$, since $\partial b=-H$ on the top. The four $H,K$ terms sum to $-\partial(H_{012}K_{012})$ by the two cocycle identities and transportability against $K$. This proves (2). In particular $D(v)$ is a cocycle over the base and has a global primitive by cohomological dimension two.


Suppose $V$ is an allowed full local lift of $v$, and let $h=U-V$ in the top layer. Subtraction in $F$ gives
$$
 F(U)-F(V) = \tfrac12(y\cup h-h\cup y)
               +\tfrac12(b_{02}-H_{012})K_{012}
               -\tfrac12\partial(b_{01}h_{01}).                      \tag{3}
$$
For the last term use $\partial(b_{01}h_{01})= -H_{012}h_{02} + (b_{01}+b_{12})K_{012}-b_{01}h_{12}-b_{12}h_{01}$ and $b_{01}+b_{12}=b_{02}-H_{012}$ on the top. Equations (2),(3) identify the local-global sum
$$
                 \mathcal I(B,b)=\sum_v\operatorname{inv}_v(F(V_v)-P),
                    \qquad \partial P=D(v),                         \tag{4}
$$
up to a common sign, with the obstruction to lifting $v$ one layer tested by $y$. Indeed the cone relative class has components $K,h_v$, and the two cup orders agree after the usual degree signs. Use cochains unramified outside a finite set throughout. If $y$ annihilates the allowed top local differences this does not depend on the choices at those places.


## 3. Two leading coefficients

Extend $B$ to a scalar-invariant alternating form $B^+$ on $T$ of level $m+2$ where $m=d+1$. Such an extension exists by writing the form as a Hermitian matrix against the polarization and lifting, or by the formula with both arguments multiplied by $\lambda$ followed by an integral lift and division by $3$. Its restriction to $A$ is the original form. Similarly $C^+=\partial B^+$ has level at most $m+1$. Extend the first variable of $B$ for pairing with $a$ via this convention.

Write
$$
     b(s,g)=B^+(a(g),-)+(\partial\Omega)(s,g)+s u(g)
                    \qquad\text{in } A^* .                         \tag{5}
$$
Here $\Omega\in A^*$ has level $\le m+1$, $u(g)$ has level $\le m$, and on the right the sum must have level $\le m$. Indeed the restriction to the scalar is a cocycle and $\sigma-1$ on the divisible group $A^*$ is surjective with kernel $A_1^*$, giving $\Omega$. The choice at $(s,g)$ in §2 gives the expression with $u(g)$. Now
$$
        L=(C^+\cup a)|_{A}+\partial(su).
$$
Applying this to $((1,g),(s,1))$ proves the bound on $u$ since the second term is $(1-s^{\chi(g)})u(g)$ and the first vanishes. Conversely (5) with these bounds automatically gives the required scalar normalization. It remains to impose the leading cancellation $L\le m-1$ on $G_k\times G_k$. On these inputs the condition says
$$
   d u_{\rm top}(g,h) = - C^+_{\rm top}(g)(\rho_g\eta(h),-)
$$
where the second slot of the right hand side is the bottom layer $\lambda^m T/\lambda^{m+1}T$.


To be precise let $M'=(\lambda^mT/\lambda^{m+1}T)^*$, $C_g(x)=C^+_{\rm top}(g)(x,-)\in M'$, $u_g=u_{\rm top}(g)$ and $N_g=u_g-C_g(\eta_g)$. On $V$ of fano-universal-jet, let
$$
         \Delta_g(a,w)=C_g(w)+aN_g .
$$
Then $\Delta$ is a $1$-cocycle valued in the subspace of $\operatorname{Hom}(V,M')$ whose matrix part satisfies $C_g(z)(\lambda^m x)=(-1)^{m+1} C_g(x)(\lambda^m z)$. Indeed $u_{gh}=u_g+g u_h+C_g(\rho_g\eta_h)$ implies $N_{gh}=N_g+g N_h-(g C_h)\eta_g$, precisely the action on this space.

Changing $B^+$ by a form of level $m+1$ and $\Omega$ by an element of level $m$ changes $\Delta$ by an arbitrary coboundary without changing $y$. In fact if the new top coefficients are $C'$ and $\omega$ then $C_g$ changes by $gC'-C'$, $u_g$ by $-C'\eta_g-\partial\omega(g)$ and $N_g$ by $-(g C')\eta_g-\partial\omega(g)$. Use this to choose $C_g=N_g=0$ if the class vanishes. In this situation one may set the entire $u=0$, since the lower terms are immaterial for $y$ and $L\le m-1$ automatically. We obtain
$$
              C^+\ \text{of level at most }m,\qquad
              b=B^+(a,-)+\partial\Omega .
$$
In particular the test has the form $\lambda y=\Pi X_2$ in cohomology, with the indicated adjoint and equivariance through two layers. The scalar restriction of a test with (14) of fano-jet-affine forces $\Delta|_{G_L}=0$. It remains to vary obstructions detecting **inflated** $\Delta$.


## 4. Program for an inflated leading discrepancy

The following sections are prospective. We seek the leading degree for a simultaneous induction, including every filtered combination of tests necessary for higher obstructions.

Suppose $m\ge 3$, $C^+$ has level $\le m+1$ on $T$, and $\Delta$ is inflated from $G$ (line group and sign). Use the gauge in (5), choosing $u$ as any lift of $u_{\rm top}$ factoring through $G$ as a set map. At old places outside the splitting field, point the local lift through all layers, including the nonsplit supports of fano-universal-jet §9. At other old scalar sites allow ordinary Kummers. At every new place the line group and sign split. Only the latter vary in this calculation.

Use the alternating exponential of order two in the initial affine equation. All test cases have $G$ acting by the affine rule on column $r_l$. A positive lift with variation from a set of binary blocks has its $j$th coefficient after the mark, $j=1,\ldots,m-1$, of support $\le 2j-1$. A term of support $2j-1$ is a fresh source, corestricted from the line field $L$, and at $j=1$ includes the scalar and is the full affine column. An order-$j$ term of support $2j-2$ is a fresh source plus a primitive on the regular module of a scalar character cupped with the maximum-support term at $j-1$. At $j=2$ use the bracket on affine columns, with its half-pointwise correction as in fano-secondary. The leading old local primitive of each fresh source is its actual Shapiro transport, after subtracting any old unramified outputs. There is a bounded number of old error coordinates independent of the number of blocks. We may retain these as outputs, cf. fano-jet-affine. All these assertions for terminal degree computations need only be made on the particular prescribed templates.


### Anticipated weight calculation

At that leading level, (1) in positive-grade slots is a sum of the following types.
* Two terms in distinct slots $i,j\ge1$, $i+j=m$, coupled by $C_g$. Their maximal degree is $2m-2$. At that degree the inputs are sources at distinct blocks. The invariant is zero if the cross symbols are all zero, since $\Delta$ is inflated. At degree $2m-3$, two top sources may share a label and hence a cross **within one block**. The other possibilities at this degree are a top and a second term in disjoint slots, or one additional scalar multiplier applied to two leading terms at $i+j=m-1$.
* One in grade $m-1$ times an old term, of degree $\le2m-3$, including the mixed discrepancy $u_{\rm top}$. Counting scalar variation in the latter term as a first slot, its contribution belongs to the same pattern as above.
* Local terms at places split in $L$ lose one layer because the leading discrepancy vanishes identically there. There is a degree $2m-4$ bound at old split sites as in fano-probe. At new sites with scalar reference inertia as Frobenius all discrepancies vanish (choose $u$ to factor through $G$ as a map).

Proposed template: one arm of $2m-3$ variables into a hub (a fresh block). The high input of grade $m-1$ at the hub has prescribed tangent vector $a_i$ on each of its vertices. The grade-one input on the same hub is the affine column $r_i$. Keep only identity-orientation triple symbols for all transmissions, with extra zero-average vectors on intermediate slots. Choose the internal cross symbols $h_{ij,g}$ of the hub so that the paired response vectors of both these inputs are unchanged, but the reciprocity expression
$$
                      \sum h_{ij,g}\langle a_i,\Delta_g(g r_j)\rangle       \tag{6}
$$
is nonzero. The vanishing criterion for all such stresses should be precisely that $\Delta$ is a coboundary.


## 5. Hub stress algebra

Use two disjoint classes of duplicate pairs at the terminal block. The rows, labelled $i$, have the same scalar reference site. Choose vectors $a_i$ spanning the full $M$, and row weights $p_i,u_i$ constant on pairs, each of total zero, with $p_i^tu_i=1$ and $u_i^tu_i=0$. For instance $u_i$ is one on three paired copies and $p_i$ a rescaled difference on one such pair and a spare. The columns, labelled $j$, have reference centres $w_j$ giving all 27 columns $r_j$, with vectors $b_j$ of total one, supported on that type. Keep type sizes divisible by three. Use cross blocks $u_i b_j^t$ multiplied by the regular group elements with coefficients chosen so that the affine response from column $j$ to row $i$ is weighted by $h_{ij,g}g r_j$. Use their signed transposes on reversal. The resulting operator has cube zero by the $u_i$-isotropy. Impose
$$
         \sum_{j,g} h_{ij,g}\,g r_j=0,\qquad
         \sum_{i,g} h_{ij,g}\,\chi(g)^{m+1}\rho_g^{-1}a_i=0.        \tag{7}
$$
The first keeps scalar and affine answers exactly unchanged. The second makes the coupled response on grade $m-1$ to row inputs $p_i a_i$ unchanged, since the transport is $\chi^{m-1}\rho$ and one sign in the adjoint cancels the sign in the initial weighting. Thus the local direction remains geometric. All type-constant inputs are sent to balanced inputs, since the only correction lies on the $u_i$'s. A path transmitting the prescribed terminal row input has no terminal old output. No return path can start at the hub via this arm since $p_i$ has total zero on the common row type.


If (6) vanishes identically on (7), its coefficients are of the form
$$
       \alpha_i(g r_j)+\chi(g)^{m+1} b'_j(\rho_g^{-1}a_i).
$$
At $g=1$ the expression is zero. By spanning, the $\alpha_i$ and $b'_j$ are evaluations, with opposite signs, of one bilinear form on $M\times V$. Thus $\Delta$ is a coboundary in the full $\operatorname{Hom}(V,M')$. Conversely every such coboundary vanishes on (7). There is a minor distinction from coboundaries in the required symmetry submodule: the matrix of a trivialization can have one summand $P$ of opposite symmetry $(-1)^m$. That summand has to be equivariant. After a permitted change the discrepancy therefore has
$$
                 C_g=0,\qquad N_g=u_g=\pm P\eta_g,
                 \qquad P^\dagger=(-1)^m P .
$$
In this case the test $y$ is a sum of a test of smaller discrepancy and the inflated $P\eta$ in the current grade. Its remaining symbol is expected to be the ordinary length-$(m-1)$ path with endpoints contracted by $P$. Indeed the obstruction term $P\eta\cup\phi\cup z_{m-1}$ can be integrated by using $\partial z_1=-\phi\cup\eta$ on changes of the first lift. This leaves a term $P z_1\cup\phi\cup z_{m-2}$ of degree $2m-3$, with both polarizations adding. Such a term cannot be cancelled by lower actual test outputs if $P\eta$ is not a coboundary: the identification of all lower endpoints with the matrix $P$ would force that coboundary by line 2 of fano-jet-affine §1. The details including the off-locus equations require proof.


## 6. An induction avoiding the long descent problem

**Key:** maintain additional scalar tests in advance. In this way the cost is at most two extra layers, independent of the desired total height. Fix a finite precision $N$. At a level $j$ where $X_j$ has been produced, impose the vanishing of (4) **also for all the higher forms** $B$ for which (1) only uses the current $X_j$. In a higher form $B,b$ may have the full precision needed for $N$ in $F(V_v)$. The bounds on $C,L$ alone ensure (1) factors. The higher local values have canonical meanings at the pointed old places (prescribed geometric transport). At the added scalar supports only centres modulo $\lambda^{j-1}$ are fixed by $X_j$, and the change under varying their higher lifts must be zero. Hence we restrict horizontally to forms satisfying that local constancy. In the important case of a pure $B^+$ with $C^+$ of level $\le j$, this constancy follows by the integration-by-parts formula on full $T$ and the fact that $X$ is a local coboundary: the only extra condition is on the leading $C^+\eta$ at that site. One can point every added **nonsplit** support from the very beginning. At split sites $\eta=0$.

Let $j=m+1$. A pure observable of level $j$ is the following. Take a fixed form $B^+$ on full $T$ of any level $\le N+2$, with $\partial B^+=C^+$ of level $\le m+1$. Then $\frac12 B^+_0(W_{01},W_{12})$ has differential $\frac12 C^+_{01}(X_{12},X_{23})$ depending only on $X_{m+1}$. Here $W$ is a true local lift as in §1. Reexpress by (1) on $A$ (equivalently change coordinates and integrate by parts), initially allowing $C,L$ of level $\le m$ in the $A$ coordinates.


The pure observable must be imposed **at the same time as lifting $X_m$ to $X_{m+1}$**, by adjoining it as an extra linear equation on the top layer. In this variable it is affine-linear, the leading coefficient on a global change $Z$ being represented by $C^+_{\rm top}\cup\eta$ with its local primitives. If a character of these new equations is nonzero on the homogeneous space of the top change, it presents no difficulty. Otherwise relative Poitou--Tate gives a primitive $z$ satisfying $dz=-C^+_{\rm top}\cup\eta$ with the right local prescriptions. This is precisely the $u_{\rm top}$ needed in (5), allowing $C,L$ to have level only $m-1$. Thus the remaining obstruction belongs to (4) on the already available $X_m$. Simultaneous characters on the actual lifting equations add the ordinary raw obstruction for some test $y$, unrestrained at the originally pointed old places. Equivalently this construction is the dual of the **augmented** top linear system. The signs and the transport of this test space require checking explicitly (including strict duals). The nonaffine raw tests have degree $2m-1$, by fano-jet-affine. The order of the added tests after the lowering is at most $2m-2$ assuming the pointed and prime normalization is as in the previous sections.

For simultaneous affine tests we are now at the data (5) with $C^+$ of level $m+1$ and $u$ of level $m$ on $A$. The additional precommitted $B^+$ may be much larger in its invariant part. Work by the leading discrepancy $\Delta$.


1. $\Delta$ nonzero on $G_L$. Anticipated degree $2m-2$. A pair template with Frobenius modified by $[h,\tau]$ for $h\in G_L$ reads $\Delta_h$. It pairs a grade-one affine endpoint with a top slot of grade $m-1$. Only this and zero other symbols are needed along the path. One expects arbitrary mixed moments by changing affine endpoint types. In particular $u_{\rm top}$ may **not** be inflated even when the $C$ discrepancy is.
2. $\Delta$ inflated. Use the stress and the extra path of §§4–5. The degree $2m-3$ case may compete with the preceding ordinary lifting conditions which have the same degree, so the annihilator must be treated simultaneously as in §5. The comparable preceding *augmented* equations after ordinary leading tests have degree at most $2m-4$. 
3. $\Delta$ is a coboundary in its required symmetry submodule. Modify by lower cochains to $C^+$ of level $\le m$ and $u=0$. The resulting observable is exactly a **pure observable of level $m$**, already annihilated at the preceding stage. This may be achieved in the binary extraction by imposing every preceding equation at its value at the origin. Thus no arbitrary-length successive loss of support estimates or precision, and no need to force separate lifting of $u$ through further layers. For $m=2$ the initial rigidity proof and the symmetry of the stress pair directly provide the augmented calculation, to be checked. For $m=1$, or pure observables descending to the initial scalar choice, it is enough to solve the initial linear and quadratic and residue system on $Q$ via the BM inputs of fano-universal-jet.

This description is a program: in particular we still need a fixed parametrization of the dual of the augmented system as the twist varies, precise leading-symbol calculations at the two degrees in items 1 and 2, and a separate finite stopping argument.


### Simplifying restriction

Use **only actual scalar inertia references** $\delta_i$, one at an old split support of each line centre. This imposes $C^+(\delta_i)=0$ at every precision. A general relative top test $z$ satisfies $dz=-C^+_{\rm top}\cup\eta$ and ordinary homogeneous local equations plus a term involving the linear discrepancy on its Frobenius at scalar sites. At a newly added site with Frobenius $\delta_i$ that term vanishes. Consequently $z$ continues by exactly the ordinary residue inverse as in fano-jet-affine, with input $z(\delta_i)$. For the top $2m-1$ path use **only** lines 1 and 2 of fano-jet-affine §1; these force $z(\delta_i)=P w_i+c$ with the right symmetry and group compatibility. Change the form by an additional level $m+2$ form as in §3. Then $u_{\rm top}(\delta_i)=0$ and one may use the same $u$ throughout, since its new-site equation is satisfied with zero correction. The remaining tests, including the previously mobile tests detected by line 3 of fano-jet-affine §1, are now exactly of class 1 in the list above. This allows arbitrary $h$ **only in commutator changes to scalar references**, preserving literal scalar Frobenii in every fixed field and all higher prime simplifications. In particular, at new split places the entire $C^+$ and $u$ vanish. The same strategy for leading paths with no nonaffine data must still maintain branch centres of line type (use §9 of fano-jet-affine).


## 7. Algebraic reduction of the augmented linear system

Let $m\ge2$, $X_m$ an actual global solution with its local comparisons. Consider the problem of finding an allowed $X_{m+1}$ annihilating the pure observables of level $m+1$: forms $\mathbb B$ on $T$ of a fixed finite sufficient level with $\mathbb C=\partial\mathbb B$ of level $\le m+1$. A pure observable means the scalar sum given by
$$
        F^\circ(W)=\tfrac12\mathbb B_0(W_{01},W_{12}),\qquad
        D^\circ(X)=\tfrac12\mathbb C_{01}(X_{12},X_{23})
$$
in (4), with local $W$ through the full precision of the form and global $X=X_{m+1}$. It depends only on $X_{m+1}$ with its pointed local data. At pointed places higher choices change $W$ by a coboundary of level at least $m+1$, and integration by parts kills the change since $\mathbb C$ has level $\le m+1$. At an added ordinary scalar place split in $L$ one has $W=dw$ with $X_1=0$ and $\mathbb C$ unramified. Integration by parts leaves only $-\frac12\mathbb C_{01}(w_1,W_{12})$ up to cup order and a coboundary. Here $w$ need only be known modulo $\lambda^m$ since $W$ is divisible by $\lambda$. The inertia value of $X_{m+1}$ determines this precision because $\sigma-1$ is a uniformizer. At good unramified places the prescribed local contributions are zero. Use actual local lifts (rather than changing the global cochain representatives independently at old places) throughout.


For $\mathbb B$ take $B=\mathbb B|_{A\times A}$ and $b^{(0)}=\mathbb B(a,-)|_A$, with no bound on their levels. Then $H=B(k,-)$ as above. For an actual full lift $V=W-a$ one has
$$
 F^\circ(W)=F_{B,b^{(0)}}(V)+\tfrac12\partial[\mathbb B_0(a_{01},V_{01})]+R(V),
$$
where
$$
 R(V)_{012}=\tfrac12\big\{\mathbb B_0(a_{01},a_{12})
        -\mathbb B_0(a_{01}+a_{12},k_{012})
        -\mathbb C_{01}(a_{12},V_{12})\big\}.
$$
Indeed expand using $a_{02}=a_{01}+a_{12}+k_{012}$ and $V_{02}=V_{01}+V_{12}-k_{012}$. The term $R$ is defined globally on $X_{m+1}$, so it contributes neither to the sum nor to the compatibility issue. In particular one can use (4) with $F_{B,b^{(0)}}$. One may add to $b^{(0)}$ any cochain of level $\le m$ on $A$ and any coboundary $\partial\Omega$, since the former changes $F$ by a term defined on $X_{m+1}$ and the latter by a coboundary minus the global $\Omega k$. Likewise one can change $\mathbb B$ by any form with restriction to $A\times A$ of level $\le m$ (on $T$ of level $\le m+2$), **provided one works in the shifted coordinates and keeps $b$ unchanged modulo those same freedoms**. The change of $F_{B,b}$ at fixed $b$ is again defined through $X_{m+1}$. This proviso matters since the pure observable of a level-$m+2$ form need not be defined at level $m+1$.


### Variation on the top homogeneous space

Fix $\mathbb B$ first. Suppose $X_{m+1}$ exists. Its allowed changes by the top layer are global cocycles $Y$ in $U_m=\lambda^m T/\lambda^{m+1}T$, with the following local equations. At pointed places require $Y=d r$ in $U_m$, retaining the variable $r$ as part of the solution. At good places require unramified. At ordinary scalar sites split in $L$ require the ordinary Kummer image, using the preimage property on the $1$-step inclusion. There $Y$ can be represented by $d r$ with $r$ in $\lambda^{m-1}T$ since the new $W$ also represents a coboundary, and the possible change in its centre has order at least $m-1$ by scalar inertia. At pointed places use a lift of $r$ in $\lambda^mT$ instead. We may always take local changes $W\mapsto W+\partial r$ with this choice. At unramified places choose arbitrary unramified lifts.

Let $E=\mathbb C_{\rm top}\cup\eta$ in $U_m^*$, a cocycle, independent of the scalar twist. Then $D$ in shifted coordinates (1) for $B,b^{(0)}$ changes by exactly $E\cup Y$: both $C$-terms kill the last layer and $L=(\mathbb C\cup a)|_A$. Modulo coboundaries the change of $F^\circ$ is
$$
 \tfrac12\mathbb C_{01}(W_{12},r_1+r_2)
                         -\tfrac12\mathbb C_{01}(r_1,\partial r_{12}).
$$
This follows by integration by parts on the actual local cocycles. The second term vanishes since $2m-1\ge m+1$. Subtract the change of $R$ for the shifted functional. At a pointed place we obtain exactly $E_{012}r_2$. This formula holds also when $\partial r=0$ residually, because the higher-pointed comparison can change.


At an ordinary scalar place the condition $a=0$ on the splitting kernel is arranged once and for all by choosing $a$ on $G$. Then $R=0$ and $W$ is divisible by $\lambda$. The above expression reduces to $\mathbb C_{01}(W_{12},r_1)$. In the local invariant, this equals
$$
                      (l_q\cup Y)_{012},\qquad
                   l_q(g)=\mathbb C_{{\rm top},g}(w_q,-),
$$
where $w_q$ is the first centre with $W=(1-R)w_q^{\rm lift}$ in the positive convention. Indeed $\mathbb C$ is unramified, and on a normalized inertia $W(\tau)\equiv-\lambda w_q\bmod\lambda^2$ while $Y(\tau)=(\sigma-1)r$. Move $\lambda$ across $\mathbb C$ with a minus sign. In fact this computation only uses the value of $W_{12}$ on inertia, since the preceding $1$-cochain is unramified. Equivalently use that $r\bmod\lambda^m$ is invariant and $W\bmod\lambda^2$ is a cocycle in $\lambda T/\lambda^2$ on this subgroup. At a good place all quantities are unramified.

Thus the change of a pure observable is a linear functional of the homogeneous variations, using the local differences above and subtracting a primitive of $E\cup Y$. Its vanishing on all homogeneous variations is equivalent by Poitou--Tate to the existence of a global cochain $z$ in $U_m^*$ with
$$
            \partial z=-E,\quad
            z+l_q\text{ locally Kummer at every ordinary scalar site},        \tag{8}
$$
unramified at other good places outside the old set, and unrestricted at pointed places. Here Kummer means the dual Kummer condition. At auxiliary good places unramified is interpreted via the fixed $a,\mathbb C$ and the procyclic quotient. Sufficiency follows immediately by taking the primitive $-z\cup Y$. Necessity is the compact-support lifting sequence with local unknowns at the pointed places, or its ordinary finite-set version as below.


First take $Y=0$ and $r$ any local invariant at a pointed place. Vanishing gives local exactness of $E$ there by local duality. It is already zero at the split sites and exact on the procyclic groups. Use a finite set $S$ containing the indicated places, all coefficient ramification, all archimedean places and those over three. To see global exactness take $Y$ in the strict kernel for $G_{k,S}$, with $Y=dr$ locally. The functional just computed is, up to sign, precisely the compact-support pairing of $E$ with this strict kernel. Indeed $E=0$ at the split sites, where $Y$ is a local coboundary and gives zero in the $l_q$ term. Thus $E$ is exact on $G_{k,S}$ by duality. Choose one primitive $z$ as in the first equation of (8). Subtraction of $-z\cup Y$ leaves the conditions on ordinary scalar sites and any auxiliary unramified local conditions at $S$, evaluated against global $Y$ satisfying those conditions and locally trivial at the pointed places. The ordinary localization sequence gives exactly the correction of $z$ by a global cocycle. This proves (8).

Given $z$, add the $s u(g)$ of (5) with $u$ any lift of $z$ to level $m$ on $A$. Its differential cancels the top $E$ and we obtain (1) on $X_m$. On actual lifts this leaves (4) unchanged, by the freedoms above. Moreover (8) gives the well-definedness on changing the local choice of full $W$ above $X_m$ even without a global $X_{m+1}$. At a pointed place the two extra terms become $E r+z\cup d r=-d(z r)$, and at an ordinary scalar place the change is represented by $(l_q+z)\cup Y$ of zero invariant. Other choices of $z$ add exactly the ordinary lifting tests by (2)–(3), since their differences are the global dual Selmer space.


## 8. A controlled representative of the shifted functional

In (5) take $B^+=\mathbb B$ of arbitrary high level and $\mathbb C$ of level $\le m+1$. Use $b=\mathbb B(a,-)+d\Omega+s u$. The exact term may be deleted by the global $\Omega k$ adjustment. Use §7 with only the first two terms of $R$ as global adjustment. This gives, writing $b'=s u$ in inhomogeneous notation,
$$
\begin{aligned}
 F^\flat &= F^\circ(W)+ b'_{01} V_{12}
                      +\tfrac12\mathbb C_{01}(a_{12},V_{12}),\\
 D^\flat &= \tfrac12\mathbb C_{01}(X_{12},X_{23})
      +(\partial b')_{012}v_{23}-b'_{01}k_{123}
      +\tfrac12\partial[\mathbb C_{01}(a_{12},v_{12})] .
\end{aligned}                                                     \tag{9}
$$
In the differential take $X=a+v$ with $\partial v=k$ and simplify before reducing. The result is (1) with the first two $C,L$ terms unchanged, the linear term $\frac12 C_{01}(k_{123},v_{13})$ and constant terms
$$
          \tfrac12\mathbb C_{01}(a_{12},a_{23})
          -\tfrac12\mathbb C_{01}(a_{12}+a_{23},k_{123})
          -b'_{01}k_{123}.
$$
Here 'constant' means in $v$, allowing dependence on the scalar twist. Indeed the last coboundary in (9) cancels the cross term $\frac12\mathbb C(v_{12},a_{23})$ and doubles $\frac12\mathbb C(a_{12},v_{23})$. Thus $D^\flat$ is defined on $X_m$, and each scalar change occurring in it costs at least one $\lambda$-order. There is no uncontrolled scalar-only cochain of high level.

