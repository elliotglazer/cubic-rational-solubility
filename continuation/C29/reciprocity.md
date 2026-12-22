# The third outer character and reciprocity at three

Use the signed ordered diagonal graph of paper/aone.tex and the original rational data of alocal.tex, before any auxiliary extension. The two additive characters are $\alpha,\beta$, the normalized first middle digit is $\rho$, and at every original completion there is an actual tangent comparison (after the indicated local extensions of degree a power of two). We use the scalar first membership of $\alpha,\beta$, the inertia inputs in scalaraway:all and the semistable alternative used there, and equal reduced norms on $e,f,g$. The ramified case at three means the two deep gaps of C29/wild.md, with its single signed adjustment, so $\beta$ is unramified there.

**Claim.** If $\alpha$ is ramified at three then over $K=\mathbf Q_3(\zeta)$ it is a nonzero multiple of the cyclotomic character $a=[\zeta]$, with **zero** unramified component in the decomposition $D_*=\langle a,U\rangle$. In the same case $\beta$ is zero locally at three unless there is an exceptional tame prime where $\alpha=0,\beta\ne0$ locally, the normalized inertia is nontrivial unipotent of rank one, and the first nonzero digit of its difference from the identity is exactly the third.

## The character

Write $R$ for the threefold Tate representation divided by the elliptic scalar, working over $K_0=\mathbf Q(\zeta)$. Take the common signed orthogonal frame of C29/wild.md. For elements $s$ of the absolute Galois group over $K_0$ put
$$
  \psi(s)=\lambda^{-3}\pi_g((R(s)-1)g)\pmod\lambda .
$$
Indeed every entry in the first $g$ row and column of $R-1$ is divisible by $\lambda^2$, and the diagonal entry there is divisible by $\lambda^3$ by $D_{gg}=0$. Thus the contribution to that diagonal from a product of two differences is divisible by $\lambda^4$, proving additivity. By the signed frame and $\bar\lambda=-\lambda$, the character is odd over $\mathbf Q$. In particular its Kummer class is invariant. In wild.md (2), the reference third scalar digit $b_3$ is also odd and $D_*$ consists entirely of additive characters over $\mathbf Q_3$. Hence the congruence there is an exact equality
$$
             \psi|_K=b_3|_K,\qquad b_3\in\mathbf F_3^\times[3].
$$
Here $[\lambda]$ and $[3]$ represent the same line since $\lambda^2=-3$.

## Tame vanishing

At every prime of $K_0$ outside three we have
$$
                   \operatorname{inv}(\alpha\cup\psi)=0 .
$$
The same is true for $\beta\cup\psi$ except possibly at the exceptional primes in the claim. These assertions are unchanged by restriction to the original local comparison field containing the sign, since the extension degree is prime to three. Equivalently the invariants are multiplied by an invertible factor there.

* If $\alpha$ is ramified, the scalar Kummer line implies that $\beta$ is a local multiple of $\alpha$. At a Frobenius $Q$ killing $\alpha$, the marked comparison forces $\psi(Q)=0$ by the necessity part of C29/tame.md. Here the local scalar choice has first digit a nonzero multiple of $\alpha$ since the reference twist has good reduction. Thus $\psi$ is proportional to $\alpha$, giving the assertion for both cups.
* If $\alpha\ne0$ is unramified, again $\beta$ is locally proportional to it. For a tame generator $I$, $R(I)$ has first digit $\mathrm{diag}(\rho(I),0,0)$. Since the residue cardinality $q$ is one modulo three, $R(I)^{q-1}=1\bmod\lambda^3$. The tame relation therefore forces this first digit to commute with the first digit
$$
            N(Q)=\begin{pmatrix}\rho(Q)&-\alpha(Q)&0\\
                          -\alpha(Q)&0&0\\0&0&0\end{pmatrix}.
$$
This gives $\rho(I)=0$. By scalaraway:all, applied to normalized inertia, $R(I)=1$ or $R(I)-1$ has rank one and square zero. In the second case let $z$ be a primitive generator of its saturated image. The image is isotropic, so all three coordinates of its reduction are nonzero by equality of the three reduced norms. Its line is stable under $R(Q)$, hence by saturation under $(R(Q)-1)/\lambda$. But $N(Q)\bar z$ has zero $g$ entry and nonzero $f$ entry, impossible. Thus $\psi$ is unramified, as required.
* At $\alpha=0$ there is only the case $\beta\ne0$ to consider. By aone:oppaway, $\rho$ is unramified. Again $R(I)-1$ is zero or square zero of rank one. Its second digit would be skew adjoint, and no nonzero skew-adjoint matrix has rank one. Thus the second digit vanishes, so $\beta$ is unramified by the graph formula. If $\psi(I)\ne0$, the third digit is necessarily of the form $\kappa zz^t$ with all entries of $z$ nonzero and $\kappa\ne0$, by the rank, isometry, isotropy and common norm. Conversely such a digit gives $\psi(I)\ne0$. This is exactly the indicated exception. The raw third $f,g$ reading on $I$ is then $(z_f/z_g)\psi(I)\ne0$.

These arguments use the normalized action, so unramified scalar twists do not change the conclusions. At the tame places the normalized residual sign is trivial after going to $K_0$. Hence its inertia is pro-three on the Tate module, and the usual tame relation applies even at two.

## Reciprocity and consequences

Over $K_0$ there is only one place above three. Global reciprocity gives $\operatorname{inv}_K(\alpha\cup b_3)=0$. The same reciprocity applied to the two global reference characters $a,b_3$ gives $\operatorname{inv}_K(a\cup b_3)=0$, since both are unramified outside three. The unramified line $U$ pairs nontrivially with $b_3$ by its nonzero valuation. As $\alpha|_K\in D_*$, this proves the first claim. Applying the argument to $\beta$ gives the second, since $\beta|_K\in U$.

Suppose in particular that a fixed $t$ has $\beta(I)=-t\alpha(I)$ at every tame place where $\alpha$ ramifies, with $\alpha,\beta$ independent over $\mathbf Q$. Then $\beta+t\alpha$ is unramified outside three by the other two cases above. It is nonzero and additive, hence a multiple of $a$ by the Eisenstein class calculation in wild.md §1. Since $\beta$ is unramified at three, $t\ne0$, $\alpha$ ramifies there, and the first claim forces $\beta|_K=0$, even without excluding exceptional sites. Also at every tame prime $p$ where $\alpha$ ramifies, $a$ is locally zero, since $\beta+t\alpha$ is proportional to $\alpha$ and unramified. Such a prime splits the sign and has $p\equiv1\bmod9$.

This calculation does not replace the ordered local Kummer choices, the graph construction, or the global single-twist and finiteness assumptions of §102. It restricts the characters at the original places. The next test is whether a nonzero $\beta$ at three, which now requires nonzero exceptional tame third readings, allows simultaneous adjustment of the higher comparison sums.

## Extension to the unramified and zero deep cases, with the same outside $g$ direction

Suppose at three the two gaps still have depth at least six and $g$ is their outside direction (constant on each of the two pairs, with opposite constants), but $h$ is unramified nonzero or zero. Retain the signed graph and scalar coefficient normalization of wild.md. The calculation of $\psi$ still holds. Consequently **nonzero unramified $\alpha$ is impossible** in this case, and when $\alpha=0,\ \beta\ne0$, some exceptional tame inertia has nonzero third digit. The outside-direction condition matters when both first directions vanish and it is not intrinsically determined by their line.

Here are two ways to see the required local assertion. At the reference coefficient $C=0$, the Kummer of $g/\lambda^2$ has first $g$-letter $a$ and second $g$-letter $b_3+\psi$, as in wild.md §4. The outer elliptic space is $D_*$ as before. The two neighboring unit sections used in wild.md §2 to realize $a$ have the same external factor computation twice. The roots of the internal gaps are already over the unramified field in the present case, and all the previous depth inequalities are unchanged. In particular the second $g$-letter over the pure $ga$ is $2b_3$ modulo $D_*$. A change of splitting on the first $ga$ adds a multiple of $a$, harmless modulo $D_*$.

The remaining first part is inner. Its two axes are subject to $\mathscr D(h)$ and $\mathscr D(-h)$, both unit spaces. By the internal-disk argument of alocal:deep their second $g$-reading is unramified in the coherent cochain frame. The calculation uses only the separation and the gap depths once the $g$ direction is specified. It applies verbatim at $h=0$ with those gaps, since it makes no division by a nonzero character. Passing to the signed frame adds a linear combination of unit first entries. Changing a lift adds a $g$-entry in $D_*$. All these terms annihilate $U$. Thus, already without any further frame claim,
$$
         \operatorname{inv}_K(U\cup \psi)
             =\operatorname{inv}_K(U\cup b_3)\ne0 .
$$
Alternatively, in the adjusted frame the inner part is $e b+f\beta$ in the notation of the graph. Here $\beta\in U$ by alocal:beta. If $h\ne0$ is unramified, $b$ lies in $\mathscr D(h)\cap\mathscr D(-h)=U$, from the same scalar table as C14/wild-change.md. For $h=0$ one gets $b\in D_*$. Both are additive spaces while $b$ is odd, so $b=0$. Then the second $g$-reading over $f\beta$ lies in $D_*$ even after the frame change, giving $\psi=b_3$ exactly by parity of the characters.

If $\alpha\ne0$ lies in $U$, its global cup with $\psi$ has only this one nonzero invariant, impossible by the tame calculation and reciprocity. For $\alpha=0,\beta\ne0$ at three, $\beta\in U$ and the global cup with $\beta$ requires an exceptional nonzero tame invariant. This proof does not address the alternate placement where the outside direction is $f$.
