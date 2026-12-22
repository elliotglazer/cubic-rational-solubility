# C14. Removing the wild $N_\beta$ charge by a local change of the ordered row

Use the hypotheses of the signed ordered diagonal case of alocal.tex in the ramified-$\alpha$ branch, and the notation of C15 positive.md. Take $H=K=\mathbf Q_3(\zeta)$ and suppose the initial local comparison is a genuine local Kummer tower on the fivefold $J$, as for the tangent input. In this note $\beta\in U$ denotes the additive line of unramified characters after the single frame adjustment in alocal:deep; its verification is recalled below. Write $h$ for the ramified unit class proportional to $\alpha$, $U$ for the unramified line and
$$
                   D_*=\langle\alpha,U\rangle .
$$
Use the deep separated-pair model and its first-space decomposition from scalarkummer:ramified and alocal:deep. Assume the conclusion of C29 wild.md §4 and the enumeration in alocal:deepfull, namely the scalar coefficient $C$ is ramified in $D_*$ and outside $\langle\alpha\rangle$. Thus $\tau\in D_*$ is also outside that line, and $D(C)=D(-C)=D_*$. The proof below needs this last coefficient range only. All local computations are over the sign field. The metric on $e,f,g$ in these coordinates is the identity modulo 3 as in C14 result.md §3. The cup formulas use the conventions in middlestart:Brauer and aone:action.

**Claim.** If $\beta\ne0$, one can replace the local marked comparison at this very coefficient by one with $y=0$, without changing the local four-letter test aone:four on $\beta$. In consequence the local $N_\beta$ of C15 positive.md can be taken zero here, also for a corrected trial. If $\beta=0$ the two tests have zero testing character here already.

## 1. Inner second letters

Let $q_C$ denote the scalar action on the Eisenstein Tate module and put $R=q_C^{-1}R_P$. The first digit of $R$ on $e,f$ is the symmetric matrix with both off-diagonal entries $-\alpha$ and diagonal entries zero. Indeed $\rho=0$ locally, since $[x\bar x]=0$ for the two deep gaps. On $g$ the first row and column vanish. Denote the two inner axes by $v_\pm=e\pm f$; they are exactly the internal pair differences, up to nonzero units. The first action digits on them, with scalar restored, are $a_\pm=\tau\mp\alpha$. The inner first Kummer spaces $D_\pm$ are the two scalar spaces with coefficients $C\pm h$, in the appropriate order. One is $D_*$, the other is $D(jU)$ with $jU\ne0$ unramified. This latter plane is distinct from $D_*$: in the six coordinates of checks/scalar-plane.py its non-last-unit generator has entries $(0,1,0,0,0,0)$ or $(0,1,0,2,0,2)$ for the two signs of $jU$, whereas the generator of $D_*$ has fourth coordinate 1. This is the same finite scalar calculation as alocal:deepfull. In particular
$$
                 D_+\cap D_-=U,\qquad D_++D_-=U^\perp.
$$
Both are planes of units containing $U$, as is $D_*$. The $g$-axis first space is $D_*$.

We will use two details of the internal-disk calculation in alocal:deep. For a lift of a row $v_\pm x$ represented by differences of points on the indicated pair disk, the second projection to the **other internal** axis is unramified on inertia in the cochain frame. In fact the two external entries $B_i$ in scalarkummer:coord are each constant on inertia during this variation. Their $a_i$'s are fixed. For the external mutual terms the two roots vary relatively to depth at least four, so their $D_{ij}$ are fixed by the calculation in alocal:deep. For each external-first cross term, $l_{ij}=0$, the exponent in the $U$-factor is zero, and the root $\xi$ is one to depth at least four. The class used for $v^3$ agrees with its constant at $\xi=1$ modulo depth three, hence its variation vanishes on inertia. Projection off constants does not affect the difference of these two $B_i$'s. These arguments hold on generators and therefore on their linear combinations. For $x=\beta$ unramified, the change of splitting of the two-letter module adds a linear combination of first entries and hence still vanishes on inertia. In choosing actual cochains use the disk representatives; a further arbitrary first-kernel coboundary at the second letter is not required for this assertion. The second projection on $g$ of every lift with first letter on the inner axes belongs to $D_*$ by alocal:deep in the adjusted frame. The same calculation holds at $C=0$, with both inner planes then equal to $D_*$.

For the frame convention one can see $\beta\in U$ in this same frame by using the **reference coefficient** $C=0$, where $q_0=1\bmod\lambda^2$. The first-kernel point represented by $f/\lambda$ is a linear combination of the two inner branch differences. Its two-letter Kummer $(q_0R-1)f/\lambda$ has first letter $-e\alpha$, and second $g$-entry a unit times $\beta$ by aone:action. The disk lifts of those branch differences have unramified second $g$-entry in the cochain frame, as in alocal:deep. They can be taken at the branch points by locally constant Kummer evaluation and approximation inside the disks. The constant frame term $c_f$ of that proof disappears since the first $f$-component is zero, and $c_e$ is killed by its signed adjustment. There is no remaining $g$-component from a two-letter coboundary since the first $g$ row at $C=0$ is zero. This is the frame observation of C29.

In the rest of the proof assume $\beta\ne0$, so $U=\langle\beta\rangle$. Let
$$
                  P_\pm=v_\pm\beta+\lambda P_{\pm,2}
$$
be actual Kummer lifts constructed by those internal disks. Write $S_\pm$ for their second coefficients along $v_\pm$, projected using the orthogonal splitting. Thus $d S_\pm=-a_\pm\cup\beta$. The two-letter Kummer self-pairing has vanishing invariant. The first letter is on just one axis, the first action is diagonal there and the norm of that axis is 2. Therefore the same determinant calculation as middlestart:unram gives
$$
                        S_\pm\cup\beta\equiv a_\pm\cup(\beta^2).       \tag{1}
$$
The symbol $\equiv$ between two-cochains means their difference is a coboundary; the terms separately need not be closed. Indeed the diagonal expression is $-2S_\pm\cup\beta-a_\pm\cup(\beta^2)$ modulo a coboundary and $-2=1$ in the coefficient field.

For the lift $(P_+-P_-)/2$ of $f\beta$, write $M$ for its second middle and $F$ for its second $f$-coefficient. The off-axis inner terms in these coefficients pair trivially with $\beta$, by the unramified assertion above. Taking the difference and sum of (1), respectively, gives
$$
       M\cup\beta\equiv-\alpha\cup(\beta^2),\qquad
       F\cup\beta\equiv\tau\cup(\beta^2).                             \tag{2}
$$
In particular $dM=\alpha\cup\beta$. Any other actual lift with these exact first cochains changes $M,F$ by projections of first Kummers, which are units and pair trivially with $\beta$.

## 2. A fivefold Kummer shifting $y$

Take a scalar Kummer $\beta+\lambda Y_\beta$. Its self-pairing gives $Y_\beta\cup\beta\equiv\tau\cup(\beta^2)$. Hence $F-Y_\beta$ is a character in $U^\perp$. This equals the $f$-projection of the first threefold Kummer. The second $g$-coefficient of the lift above belongs to $D_*$, the pure $g$-space. Adding $\lambda$ times first threefold Kummers therefore realizes a lift with middle $\lambda M$ and plane $f(\beta+\lambda Y_\beta)$. Here $M$ denotes the adjusted coefficient and still satisfies (2).

Pair this threefold tower with the scalar pair of towers with $f$-component $\beta+\lambda Y_\beta$ and $g$-component zero, choosing all higher letters from the corresponding local points. Their planes agree modulo $\lambda^2$, and the middle on the threefold is divisible by $\lambda$. The same lattice and saturation argument as at the end of scalarassembly.tex now gives an actual local fivefold Kummer $Q$ with residual representative
$$
                              (d_Q,M,f\beta).                        \tag{3}
$$
In particular adding $\lambda Q$ to the marked tower changes $y$ by $\beta$ without changing the mark. The old $y$ is in $U$: by alocal:deepfull and subtraction of the pure $g\alpha$ lift, $(\beta,fy)$ is first Kummer locally. The pure middle $\beta$ occurs on both inner axes, so that $fy$ is first Kummer and $y\in D_+\cap D_-$. Thus a suitable multiple of this change makes $y=0$.

## 3. A torsion comparison detecting the possible fourth cost

On the column $g$ of the normalized action write
$$
 (R-1)g
   =\lambda^2(e b+f\beta)+\lambda^3(e B_e+fB_f+g\psi)
                                      \pmod{\lambda^4}.               \tag{4}
$$
Here the $\lambda^2$ coefficients use ordinary integral lifts of residues, which create no carry at $\lambda^3$. The $f$ sign is from $-D_{fg}=\beta$ and the $g$ coefficient at $\lambda^2$ is zero by aone:action. We need
$$
                         b=0,\qquad B_f\cup\beta\equiv0.               \tag{5}
$$
Both facts follow at the reference coefficient $C=0$, since $R$ does not depend on the common scalar. The scalar action $q_0$ is identity modulo $\lambda^2$ by the rationality of the full three-torsion over $K$, as in C29 wild.md §1. Hence $g/\lambda^2$ represents a rational threefold torsion point there. Its Kummer cocycle $(q_0R-1)g/\lambda^2$ has first letter $e b+f\beta+g a$, where $a=(q_0-1)/\lambda^2\bmod\lambda$, and second $f$-coefficient $B_f$. At this coefficient the first space is $D_*^3$, so $b,a\in D_*$. The former character is odd over $\mathbf Q_3$, thus invariant in cube classes, whereas $D_*$ is anti-invariant. This gives $b=0$. It follows also that $B_f$ is a character: the only possible product in its differential in (4) is a multiple of $\alpha\cup b$.

To prove the second assertion, pair that torsion Kummer with an actual two-letter lift over $f\beta$ at $C=0$. The second $g$-entry of the latter belongs to $D_*$, and so pairs trivially with $a$. Its second $f$-entry pairs trivially with $\beta$ by (2) at $\tau=0$ (or by its self-pairing). Here the construction of (2) works with both inner spaces $D_*$. The first-digit term of the mixed pairing is zero: the first digit sends $f\beta$ into the middle only and the other first letter has zero middle. All that remains is $B_f$ against $\beta$, proving (5).

Return to the given coefficient. Use on the threefold the Kummer of the kernel torsion point $g/\lambda$, namely $(q_C R-1)g/\lambda$. Use on the scalar pair the $g$-torsion as well, plus an $f$-component $\lambda(\beta+\lambda Y_\beta)$ extended from the chosen scalar point. By (4), their planes agree through the first two letters, and the threefold middle is divisible by $\lambda$. As in §2 we obtain a fivefold local Kummer $T$, with first residual cocycle
$$
 T=\left(\binom{Y_\beta-B_f-(\tau\beta)}{-\psi},
                                 \ 0,\ g\tau\right).                  \tag{6}
$$
In particular $\psi$ itself need not be evaluated. The scalar second letter $Y_\beta$ in (6) is the ordinary scalar Kummer one above $\beta$.

## 4. The fourth variation is zero

Write $\beta=c\alpha+d\tau$ for $c,d\in\mathbf F_3$, possible since $\tau,\alpha$ span $D_*$. The variation of the fourth test at $\beta$ when adding $\lambda Q$ is, up to sign, the invariant of $[x_\beta\cup Q]$. Both $\eta$ and $T$ are local Kummer, so they pair trivially with $Q$. It is sufficient to use $x_\beta-c\eta+dT$ as the first argument instead. Its top is zero and its middle is $-c\beta$. Its first bottom coordinate is
$$
    -\beta^2-c\alpha\beta+d(Y_\beta-B_f-\tau\beta)
                    =\beta^2+dY_\beta-dB_f ,
$$
where in this paragraph $d$ multiplying a letter denotes the scalar coefficient, and $\partial$ denotes cochain differential. Thus from (3) and the action of aone:action the desired cup is
$$
  (\beta^2)\cup\beta + dY_\beta\cup\beta-d B_f\cup\beta
                    -c\beta\cup M+c(\alpha\beta)\cup\beta .           \tag{7}
$$
The last summand comes from the middle action on $Q$, which adds $-\alpha(g)\beta(h)$ on the ordered pair $(g,h)$. Use $Y_\beta\cup\beta\equiv\tau\cup(\beta^2)$ and (5). The first two terms of (7) reduce to
$$
      (\beta^2)\cup\beta+\beta\cup(\beta^2)-c\alpha\cup(\beta^2).
$$
The sum of the first two is an unramified two-cocycle and thus a coboundary. Since $\partial M=\alpha\cup\beta$, one has
$$
 \partial(\beta M)=-\beta\cup M-M\cup\beta+
                 (\beta\alpha)\cup\beta+\alpha\cup(\beta^2).
$$
The whole expression in (7) now becomes $c(M\cup\beta+\alpha\cup(\beta^2))$ modulo coboundaries, zero by (2). This proves the fourth invariance.

Take the changed local comparison with $y=0$ from §2. Its next letter $Z$ lies in $D_*$ by division. A local corrected two-letter trial on $gy$ is now $\lambda(\nu,f\delta+gZ)$ with its divided first letter locally Kummer; the $gZ$ part is pure. For this part alocal:deepfull gives a two-letter continuation agreeing on $g$ with the scalar continuation. For the remaining inner row the second $g$-entry lies in $D_*$ by alocal:deep. Consequently the third $g$-difference of the corrected trial annihilates $\beta$. This proves the claimed zero $N_\beta$ at the site without any assumption on the initial value of the charge or any later need for a genuine global scalar $\beta$.

This proof concerns precisely the $H=K$ coefficient range specified at the start. It uses the tangent comparison solely for an actual Kummer with the original mark and the old four-letter invariant, so can be applied site by site. It does not resolve the unramified-$\alpha$ or $\alpha=0$ cases. C15 treats the nonsplit quadratic coefficient case separately.
