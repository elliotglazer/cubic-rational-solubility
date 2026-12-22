# C29. A residue test for the two hidden local digits in §§102–103

Working note, snapshot 8983a79. The conclusions below concern the ordered signed scalar graph assumed in paper/aone.tex and paper/alocal.tex, over the original rational field before the auxiliary base change. They use the Picard comparison and explicit two-letter Kummer coordinates of paper/scalarassembly.tex and paper/scalarkummer.tex. The main new calculation reads the two normalized **second** digits at a tame coupled place from two cube-root residues in the original label field. It gives a rigidity condition and a conditional independence result for use with C14/result.md and C15/index-zero.md. It does not prove that the hypotheses are always realizable.

## Current status and companion results

The first obstruction remains that pointed sites fix both additive characters, as in §1. In the coherent cochain frame the new general formula in **generic.md** identifies all three characters $b,\beta,\psi$ with explicit Kummer classes already on a two-parameter open before imposing the cross-ratio condition. In particular the first equality in (2) below has **no independent character ambiguity** in that frame. The companion **characters.md** gives a separate residue check for $\beta$, an alternating Steinberg primitive, and the exceptional-denominator calculation. **tame.md** checks the two local signs under the marked comparison. **wild.md**, **reciprocity.md**, **independence.md** and **exceptional.md** discuss the original local hypotheses used in later graph arguments.

**border.md** now classifies the unramified $\alpha$ cases at three. Nonzero unramified $\alpha$ is confined to depth $3$ or $-3$ after reordering. In both cases the coefficient $C=0$ gives both full plane directions by the eight exact local checks in border.py. The comparison follows by correcting the residual bottom over $\mathbf Q_3$, where every additive class is available on that plane. With no active tame exception, unramified $\alpha$ and nonzero $\beta$ in the original adjusted frame force the internal-$g$ depth-six case. Sections 5–8 and C15/internal.md give no-defect replacements there. In particular §§6–7 show that $x_\beta$ is already a first graph Kummer for every unit coefficient at the internal depth-six place. Section 8 checks the first spaces and pure lifts over the finite unramified extensions used in this argument. Keeping the original coefficient as in C14/ordinary.md §5 is another option. These results are local inputs for C14/ordinary.md and the paired construction.

**toric-lifts.md** gives the exact necessary and sufficient linear relation for the Frobenius and inertia coordinates of all local Kummer towers at an active rank-one place. A single active place with $\psi(I)\ne0$ can give the ordinary branch's fourth adjustment after all active places are given nonzero unramified scalar coefficients. With $\psi(I)=0$, the zero scalar coefficient has an arbitrary fourth test at fixed earlier data, whereas the nonzero unramified coefficients have fixed fourth pairing term zero. This last contrast is specific to the test on $\beta$; the corresponding higher threefold tests on locally Kummer mixed rows include a cancelling middle term. The exact Witt lattice checks in toric_lifts.py cover 324 marked and 324 trial lifts.

The earlier route through a fourth test leads to the triple symbol of **four.md** §5. In the dependent case $b=0$ in a suitable frame, **reciprocal.md** §4.6 gives a conditional reduction of the tame part to split opposition primes $p\equiv4,7\bmod9$ with two nonzero explicit root indices. A distinct wild term survives in the local calculation of C23/phi.md at gap depth nine. The cancellation is open. These statements concern this route only. C14/ordinary.md uses the original tangent fourth test when there is no active exceptional place. C14/paired-graph.md, C14/branch-field.md and the paired terminal work of C15 and C18 pursue a bypass using two ordered scalar points on a single twist when an active exceptional place is available. Consequently the residue in reciprocal.md is not presently a demonstrated obstruction to the whole program.

## 1. Pointed sites cannot supply missing slopes

In the notation of aone:action, the linear action fixes the top quotient pointwise and its middle shift is $-\alpha f^tp$. The marked affine translation has top $-g\alpha$ and middle $\beta$. Thus a fixed affine centre requires $\alpha=0$ and then $\beta=0$. Conversely both zero give all 243 fixed centres. This applies to every Frobenius of the line image $A$, including its action after any base change. Consequently the extra pointed good primes permitted by C18/residues.md do not provide new nonzero slopes $\beta_v/\alpha_v$, no matter how their centres are assigned. At such a prime the two additive characters are literally zero locally, so changing the centre cannot make the cost $C_v(g\beta_v)$ of C14 §1 nonzero. These assertions need only the residual action and are independent of the validity of higher interpolation.

## 2. Root changes in the cochain frame

Use $K_0=\mathbf Q(\zeta)$, label order $x,y,0,1$, and write $\bar x=1-y$. After interchanging $x,y$ if necessary assume $p=-q\ne0$ using the notation of scalaratthree:rank. Thus
$$
 x-y=s^3,\qquad x/(1-y)=u^3,\qquad
 s\in\mathbf Q^\times,\quad u\in K_0^\times,\quad u\bar u=1 .
$$
The second equality follows from $p+q=[x/\bar x]=0$; taking norms gives the third assertion about $u$. Write
$$
 e=(1,1,-1,-1),\quad f=(1,-1,1,-1),\quad g=(1,-1,-1,1).
$$
These are orthogonal for the dot product and have norm one over $\mathbf F_3$. The middle is $e$, and $f$ is the direction of the first off-diagonal digit $(-p,q)$ on the two pair axes. The labels in the two sets $I=\{2,3\}, J=\{1,4\}$ have internal differences spanning $e,f$.

Choose global roots $d_{ij}^3=t_i-t_j$ with $d_{ji}=-d_{ij}$, $d_{12}=s,d_{34}=-1,d_{13}/(-d_{24})=u$. For the action exchanging $1,2$ and $3,4$, use $d_{\pi i,\pi j}=-\bar d_{ij}$, with complex conjugation on the chosen closure. This can be done for the cross pair $13,24$ since each change $d_{13}\mapsto\zeta d_{13}$ multiplies the ratio by $\zeta^2$. The remaining choices are independent. In scalarkummer:coord, changing $d_{ij}\mapsto\zeta^{n_{ij}}d_{ij}$ with $n_{ij}=n_{ji}$ changes the second evaluation by
$$
                   B'_i-B_i=\sum_{j\ne i}n_{ij}(a_i-a_j).       \tag{1}
$$
Indeed for $n=-1$ both variables $(\xi,b')$ of that formula are multiplied by $\zeta$. Here $b'$ denotes the auxiliary cube root, unrelated to the odd character $b$. Replace the cube root $v$ by $v U_1(\xi,b')$; the cubes agree by direct multiplication. With $A=a_i-l_{ij}, B=a_j-l_{ij}$, use
$$
 U_A(\xi,b')U_1(\zeta^A\xi,b')=U_1(\xi,b')U_A(\zeta\xi,b'),\qquad
 U_A(\zeta\xi,\zeta b')=\zeta^{-A}U_A(\zeta\xi,b').
$$
The resulting change of $D_{ij}$ is $A-B$, giving (1) by its negative sign in the formula. Iteration proves the general assertion. It applies to differences of points and survives the projection off constants.

The signed first coordinates transform under the indicated conjugation by minus the label permutation, and the second by the label permutation, up to an overall common sign. Indeed $T\mapsto1-\bar T$ permits the roots of label factors to go to minus their conjugates and preserves the prescribed product after the coefficient root is chosen accordingly. The variables $\xi,b'$ are then simply conjugated. Take the reciprocal conjugate of $v$; conjugation sends $U_A$ to the reciprocal of $U_{-A}$ at these variables, so $D$ has no sign change while $a,l$ are negated. This proves the assertion on differences of evaluations, and on the geometric module by the surjectivity in scalarkummer:cochains. A common deck change can add a scalar multiple of a first entry to its own second entry only. Thus the correction from a signed adapted frame in the second $g$ coordinate is a fixed linear expression in the first entries, and its coefficient on the first $f$ is **zero**: the permutation negates both $f,g$, and the two layers have opposite signs. Its coefficient on the first $e$ can be killed by one global signed change $g\mapsto g+\lambda c e$ with the orthogonal adjustment of $e$ in alocal:sym. We use this frame below. In an arbitrary original signed frame retain one fixed multiple of the first $e$ entry. This discussion is made with the common diagonal norms, and the nonzero common unit between the cochain and Tate coordinates is allowed throughout.

## 3. Tame inertia formula

Let $v\nmid3$ with $A=\alpha(I_v)\ne0$ on a tame generator. The place splits the sign. Then $y,x-1$ have positive valuations and $x,1-y$ are units congruent to one. To see this, put $a=v(x),d=v(y)\bmod3$. The valuations of $y-1,x-1$ modulo three are $a,2a-d$, and $a\ne d$. If $a\ne0$, negative valuation of $x$ would force $2a-d=a$, so $x$ has positive valuation and $d=2a\ne0$. Now the two nonzero valuations of $y,y-1$ must be equal and negative, impossible. Thus $a=0,d\ne0$. Negative valuation of $y$ would contradict $v(y-1)=0\bmod3$, and likewise for $x-1$. This proves the assertion. In particular the opposition is zero on inertia, and the common scalar can be normalized to $C=0$ with $c=1$.

Define $j,k\in\mathbf F_3$ at the selected embedding by
$$
                        u\equiv\zeta^j,\qquad s\equiv\zeta^k
                       \pmod{\mathfrak p_v}.
$$
There exist fixed units $a_1,a_2\in\mathbf F_3^\times$ such that, simultaneously at every such $v$,
$$
              \boxed{\quad b(I_v)/A=a_1 k,\qquad
                      \beta(I_v)/A=a_2(j+c_0).\quad}             \tag{2}
$$
Here $c_0=0$ in the adjusted frame of §2; $c_0$ is a single constant in any fixed signed frame. A different cube root $u$ shifts all $j$'s by a constant. The two units account for the fixed choice of norm, generator and signs. They do not depend on the place. At the conjugate embedding $k$ is negated and $j$ unchanged, as required by the two characters.

**Local calculation.** Take the four cross roots (between $I$ and $J$) to reduce to their underlying signs $1,-1$, and use local points close to the two branches of a single pair. For a difference within its disk, the second $g$ reading in these local cochain coordinates vanishes on inertia. Here is a verification. The two external linear-factor classes are constant and their roots can be chosen near the corresponding signs. For the two internal labels the sum $a_i+a_j$ is constant. The identity
$$
            D_{ij}+D_{ji}+(a_i-l_{ij})(a_j-l_{ij})=\text{constant}
$$
on the two-label base, used in alocal:beta and alocal:deep, shows the internal sum of the two $B$-entries is unchanged except for the cross terms. Indeed the squared terms and the mutual terms combine into $(a_i+a_j)^2/2$ up to constants. For a cross term starting in the external pair $a_i-l_{ij}=0$, and $\xi\equiv1$ by the choice of roots. Thus the cube defining $v$ is a unit and the term is unramified; the reverse term follows from the same two-label identity. The remaining external pair has $\xi,b'$ of equal negative valuation. The ratios of the two values of these variables between points are principal units, and the same holds for the ratios of $1-\zeta^m\xi$. Thus the values of $U$ agree relatively modulo the maximal ideal. Take the root of the ratio of the defining cubes of the two $v$'s near one. The two $D$'s agree since different cube roots of unity have different residues. The rest of the external summands are constant. This proves the assertion for the $g$ coordinate, the difference of the two pair sums. Branch differences themselves can be used by taking points arbitrarily close to each branch in the smooth local parameter; the Kummer images modulo three stabilize by openness of multiplication.

Return to the global roots in §2. The exponents relative to the local roots satisfy $n_{12}=k,n_{34}=0,n_{13}-n_{24}=j$, taking the comparison over a common algebraic closure. The formula (1) gives
$$
       g\cdot L_n e=n_{13}-n_{24}=j,\qquad
       g\cdot L_n f=n_{12}-n_{34}=k,
       \qquad (L_na)_i=\sum n_{ij}(a_i-a_j).
$$
The internal edges do not appear since $g$ is constant on either pair. The first-kernel points corresponding to $e,f$ are fixed linear combinations of the two internal branch differences. This identification follows from the branch labeling and the invariant dot product as in scalarzero:opposition. At $C=0$, their first Kummers on inertia are respectively a fixed nonzero multiple of $A f$ and of $A e$. Their second $g$ readings are unambiguous: the $g$ row of the first digit is zero here, so changing lifts by a coboundary has no effect. The second readings are the second digits of the threefold action from $e,f$ to $g$, by dividing the kernel vectors. By the isometry, the former is minus the middle-from-$g$ second digit up to a nonzero metric factor (the first $g$ row and column vanish); the latter is a fixed unit times $\beta$ by aone:action and the graph identification. This proves (2).

## 4. The frame at three and a conditional independence result

If $\alpha$ is unramified at three, $\beta$ is unramified there in every frame by alocal:beta. If $\alpha$ is ramified, normalize the pairs globally as in scalarkummer:ramified, so $p=-q$ and $y,x-1$ have depth at least six over $K=\mathbf Q_3(\zeta)$, in depth with $v(\lambda)=1$. The normalizations only change the labeling once for the whole problem. Choose the global $u$ to be the cube root of $x/(1-y)$ close to one to depth at least four. This is possible since the argument is one to depth at least six. Likewise $s$ is the unique rational cube root of $x-y$ and is close to one to depth at least four. Choose the signed frame of §2 with $c_0=0$. **In this frame $\beta$ is unramified at three as well.**

In fact take $C=0,c=1$ and the $f$-kernel point, which is a combination of the two internal branch differences as above. In the local roots of alocal:deep its second $g$ reading is unramified. To check the depth bounds for this particular assertion: in a cross term starting from the external label one can take $\xi$ one to depth at least four, so the defining cube ratio relative to its value at one is one to depth at least three. Its root is in the unramified extension by the last-unit residue equation. The reverse term follows by the two-label identity. Between external labels both $\xi,b'$ have depth at most $-2$ and ratios varying only at relative depth at least four. The corresponding fractional linear ratio varies at depth greater than three and changes the $U$ factors by relative depth greater than one, so all the differences of $D$'s vanish on inertia. Internal sums cancel as in §3. The root change to the global frame contributes zero since $n_{13}-n_{24}=0$ by the choice of $u$. Again the first $f$ and $g$ entries of this divided kernel point vanish, and its $g$ coboundary ambiguity vanishes. This proves the assertion. The frame is precisely an allowed adjustment in alocal:deep: for any inner row the local second $g$ coordinate is unramified modulo the scalar Kummers in these coordinates, and the correction on $e$ was killed. At a conjugate completion the same choice works by equivariance.

Assume in this frame the scalar local memberships of $\alpha,\beta$ and the pure two-letter $g\alpha$ trials at every original tame coupled place. Suppose the original local degrees are prime to three, as in the tangent and sign schedule. Since $\beta\ne0$ is an additive character over $\mathbf Q$, it must ramify at some tame place (otherwise its cyclic cubic field is unramified at all finite primes, impossible by the discriminant bound). There $\alpha$ ramifies too: if unramified nonzero, both would not fit on the scalar line, and if zero, aone:oppaway and the inertia argument of C15/result.md §2 give $\beta(I)=0$. By C14 §4, writing $r=\beta(I)/A,t=\tau(I)$, a pure two-letter $g\alpha$ requires $b(I)=-rt$, and $t\ne0$. Hence $b(I)\ne0$ and $\rho(I)=0$. Since $\rho\ne0$ by the Fermat argument in scalarassembly.tex, the two odd characters are independent globally, including after any prime-to-three extension.

More explicitly (2) gives a simultaneous necessary condition, in a chosen global frame, at all tame coupled places,
$$
                        j+c_0=0\quad\Longleftrightarrow\quad k=0. \tag{3}
$$
If $k\ne0$ the scalar choice is forced to be $t=-b(I)/r$, one of the two signs of $A$. If $k=0$ and $j+c_0=0$, either sign passes this local equation. This calculation alone does not settle the marked comparison or the other local trials.

## 5. A secondary obstruction which is fixed by pointed switches

For a literal pure row $F=(0,f\beta)$ in C15/index-zero.md and the pure two-letter $V_2=(0,g(y+\lambda Z))$, write $C_v$ for $G_{ff}$ times the third $f$ coordinate in a local continuation. Then $d C_v=-\beta\cup y$ by aone:action. With $z=-\beta^2/2$, $dz=\beta\cup\beta$, the obstruction against $F$ is, up to a unit,
$$
               \sum_v\operatorname{inv}_v(\beta\cup C_v-z\cup y).
$$
Indeed replace the global primitive $C$ in the difference formula of C15 §4 using the global closed cochain $\beta\cup C-z\cup y$ and reciprocity. Every pointed site of §1 contributes zero. Hence such operations with the old local comparisons unchanged cannot vary this entry. C15 §5 absorbs an arbitrary value by using a private odd row, avoiding a need to prove separate vanishing.

Condition (3) is necessary for the literal pure trials considered here. It has not been deduced from the general label conditions. If it fails, these trials require genuine corrections, since adjoining pointed sites cannot change (3). More flexible graphs need not require (3). For the current arithmetic test see the companion results above, especially reciprocal.md §§4–5. Next checks are the common frame across the tame and wild computations, the global residue in (9) there, and which branches still require that test after the paired construction. No assertion of an unconditional single twist or a global decision algorithm is made.
