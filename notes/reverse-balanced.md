# Balanced upper ranks and the moving ordinary character

Draft, 22 December 2026, modifying reverse-rank.md. This version has no old mismatch hypothesis. It still assumes \(w\ne0\), independence of \(u,U,h\), and an eligible nonsplit bad place away from 3 for reverse-euler.md. The global bottom test is a separate problem.

## 1. The change of targets

Omit the two extra inert places of reverse-euler.md §4, keeping its two odd completions at the bad place. Then in the notation of reverse-rank.md
\[
        \dim X-\dim Y=0,\quad \dim X_0-\dim Y_0=0,\quad
        \dim X_B-\dim Y_B=1.
\]
Our goal is
\[
\begin{array}{ll}
 X_f=\langle T,c\rangle, &Y_f\text{ of dimension 2 with nondegenerate primary pairing},\\
 X_{0,f}=\langle T+U+u\rangle,&Y_{0,f}=\langle\gamma\rangle,\\
 X_{B,f}=\langle(c,-h),(U,c)\rangle,&Y_{B,f}=\langle z\rangle.
\end{array}                                                       \tag{1}
\]
The subscript \(f\) denotes the final groups. The lower two lines are desirable because their full opposite Selmer groups consist of torsion boundaries, so that any Selmer second digit with a given marked primary boundary differs from a literal Kummer lift by a **rational point** correction. As in reverse-euler.md §1, assuming the needed finiteness, the paired nondegeneracy in the first line implies that \(c\) is Kummer too. No condition on the paired elliptic product's Tate–Shafarevich group is claimed.

Make a dichotomy.

* Case A: at some original old place \(\gamma\) is not in the local condition of \(Y\). Choose \(\theta\in X\) as in reverse-rank.md §2.
* Case B: otherwise do not choose \(\theta\) or \(p_\theta\), and drop conditions on them. In this case the local condition \(\gamma\in Y\) will continue to hold, meaning that the given local \(\gamma\)-values are in the local conditions. 
  Indeed every added local assignment has \(\gamma=0\) or \(\gamma=-T\) at the selected component. The final \(\gamma\) will therefore itself be a global member of \(Y_f\).

## 2. Probes

Keep \(\nu,P,\Delta,\psi_0\) and the nonzero-\(w\) tests of reverse-rank.md §§2–3 with their auxiliary choices. All rank considerations up to the scalar cutting step use the same \(B\)-indices as before.

**An extra sign probe \(\xi\).** Take a generator of a split prime \(p_\xi\) with the generator locally trivial at the preceding sites. Require
\[
 u=w=h=0,\quad U\ne0,\quad P,\Delta,\psi_0,\theta,\nu_1,\nu_2=0
\]
in local evaluation notation. These requirements are compatible by private supports, abelian rays and independence as in reverse-rank.md §2. Assign type \(x\) with \(T=c=\xi-U\). This puts \(\xi\in X_0\), excludes it from \(X\), and puts it in the projected local first-coordinate group of \(X_B\) everywhere: at the new prime \((U,c)\) and \((c,0)\) span that first coordinate. Thus, if \(X_\pi\) denotes the scalar sign structure dual to the pure second ordinary axis of \(Y_B\), we have \(\xi\in X_\pi\cap X_0\) prior to the terminal primes. This uses that the primary kernel's residual bilinear form pairs the two axes with each other and the second axis is isotropic. The projection assertion uses local groups; it does not assert that \(\xi\) is a first coordinate of a global pair in \(X_B\).

There is no new hidden direction in (6) of reverse-rank.md on adding \(\xi\) to that span. At \(p_\xi\), a pair \((a\xi,b\xi)\) must be in the span of \((c,0),(U,c)\), with \(\xi=c+U\). Its second coordinate forces \(b=0\) since \(U\) is nonzero unramified while \(c\) is ramified. Then the first gives \(a=0\).

**Extra ordinary probes.** In case A choose two probes \(\eta_1,\eta_2\); in case B choose just \(\eta_1\). Each uses a pair of new places, both of type \(s\), with \(u=w=0,\ U\ne0\). Require vanishing there of all preceding protected ordinary and sign classes (including \(\xi\) and excluding the stated nonzero \(U\)). Choose the pair with identical evaluation on all sign classes unramified away from the preceding set of places. By the Poitou–Tate prescription of reverse-rank.md §3 take a character \(\eta_i\) with opposite nonzero ramification coordinates, unramified otherwise and trivial at every preceding place. Set \(T=\eta_i\) locally using the sign identification. Then \(\eta_i\) is in \(Y\), outside \(Y_0\) because \(T+U\) spans a different line, and excluded in either coordinate of \(Y_B\) by ramification where \(B\) is good.

We can make the five eventual evaluations of \(\eta_i\) all zero. At both local places take \(x\) of cube class zero, \(s\) small, so \(y\sim -x,\ d\sim2x,\ r\sim x^2 N A\) in cube classes. Since \(u=0,\ c=0\) we have \([s]=[d]+T\) and \(r\) is a cube. The two local pairings against \([2]\) cancel by identical sign evaluations and opposite inertia, and the local pairings against \(T\) are zero. Reciprocity gives the claimed vanishing, provided all subsequent auxiliary places split the probes.

## 3. Cutting with the new prescriptions

Preserve all probes at further auxiliary places. The branch cutting of reverse-rank.md §4 is unchanged. The protected ordinary evaluation exclusions in (5) gain the \(\eta_i\), but the old intersection with \(Y_B\) is still just \(P^2\) by the private type \(s\) sites. The excluded sign space gains \(\xi\), and (6) still holds by the calculation at \(p_\xi\). In case B one simply omits the original \(\theta\). Independence of \(U,h\) modulo the excluded sign space again follows by private supports. We reach
\[
                      Y_B=P^2,\qquad X_B=\Delta^2+\langle\nu\rangle .
\]

For scalar cutting put \(I=\langle\eta_i\rangle\). The targets before the last five primes are
\[
 \begin{array}{c|cc}
 &\text{case A}&\text{case B}\\ \hline
 Y & P+I\ (5)&P+I\ (4)\\
 X &\Delta+\langle\theta,\alpha\rangle\ (5)&\Delta+\langle\alpha\rangle\ (4)\\
 Y_0 &P+\langle\psi_0\rangle\ (4)&P+\langle\psi_0\rangle\ (4)\\
 X_0 &\Delta+\langle\xi\rangle\ (4)&\Delta+\langle\xi\rangle\ (4).
 \end{array}                                                       \tag{2}
\]
The label \(\alpha\) here is simply an eventual extra basis vector in \(\ker L\), where \(L\) is as in reverse-rank.md §2. In A this is possible because \(L(\theta)\ne0\), and in B because \(L(X)=0\) by local duality. In both cases \(L(X_0)=0\).

Use further type \(s\) sites with \(P,I,\psi_0,\Delta,\xi,\theta\) locally trivial, omitting \(\theta\) in B. A scalar ordinary space still too large has a member outside the ordinary excluded span, by the private ramification tests of \(\psi_0\) and \(I\). Impose nonzero evaluation for each such oversized space. On the sign side \(X\) always has an available nonzero evaluation: \(\xi\notin X\) by \(p_\xi\), and \(\Delta+\langle\theta\rangle\) or \(\Delta\) alone is strictly smaller than \(X\). If \(X_0\) is oversized, there is also such an evaluation on \(X_0\), since \(\theta\) when present is not in \(X_0\). Avoid at most two proper linear subspaces on each side as before. The oversized groups decrease as in reverse-rank.md §5. When \(X_0\) is already exactly \(\Delta+\langle\xi\rangle\), its evaluation is zero by design, but so is that of \(Y_0\). The unit of \(T\) at this site is free. At most one value of the new unpaired Kummer slope can match a nonzero new valuation, since all relaxed ordinary classes with that valuation differ by an old class of zero evaluation. Avoid that value. Thus the spaces at the target dimensions stay fixed.

Clear remaining constant directions of \(X\) as before, using a nonzero evaluation on the constant combination under test. The span \(\Delta+\langle\xi,\theta\rangle\) has zero intersection with the constant space \(\langle u,U,h\rangle\) by private ramification. At each such step avoid the one prohibited slope for \(Y_0\). This proves (2).

## 4. Terminal evaluations

Use the three split linear sites \(q_x,q_y,q_d\) with independent evaluations on \(\Delta\), trivial on \(u,U,h\) and if desired on \(\xi\). At \(q_s\) take the functional zero on \(\Delta,u,U,h\) and nonzero on both \(\xi\) and \(\alpha\). These are two nonvanishing conditions on a vector space, each feasible by the clearing step. The ordinary evaluations use (4) of reverse-rank.md and the \(\psi_0\)-row there, with every \(\eta_i\) evaluating to zero as above. In particular all the \(\Delta,\xi\) tests available in \(X_\pi\cap X_0\) vanish at \(q_r\) by the \(L(X_0)=0\) argument.

The terminal evaluation ranks are now
\[
\begin{array}{c|c|cc}
 &\text{slots}&\text{sign}&\text{ordinary}\\ \hline
 B &8&7&6\\
 0 &5&4&4\\
 \text{companion, A}&5&5&3\\
 \text{companion, B}&5&4&3 .
\end{array}
\]
Use the old kernel plus the annihilator of the opposite evaluation, as in reverse-rank.md §6. This forces all the dimensions and spaces in (1), with
\[
                Y_f=\begin{cases}
                      \langle\eta_1,\eta_2\rangle &\text{in A},\\
                      \langle\eta_1,\gamma\rangle &\text{in B}.
                    \end{cases}
\]
In case B, \(\gamma\) supplies the new valuation at \(q_r\) and is independent of the old probe. The checks in this paragraph hold before choosing any central Frobenius data.

## 5. Central prescriptions for ordinary characters

In either case take an independent pair \(r_1,r_2\) of ordinary characters, equal to \((\eta_1,\eta_2)\) in A and \((w,\eta_1)\) in B. Their cup in \(H^2(k,\mathbf F_3)\) vanishes. Indeed the ramification supports are disjoint and at every ramification site of one the other vanishes. At other places both are unramified, and we use the same local-global injectivity as in reverse-rank.md §7. Fix a primitive \(E\) of \(r_1\cup r_2\), before taking the final primes.

At a split linear prime where both \(r_i\) vanish, the value \(E(\operatorname{Frob})\) can be prescribed in addition to the earlier requirements. The proof is the ordinary-character variant of relative-heisenberg.md. In its notation take the group \(H_0\) alone over \(k\) with its full elementary abelian quotient, adjoining any fixed ordinary coordinates in that quotient if desired. There is no sign involution on those coordinates. For a Fourier term with nonzero central frequency use the character induced from \(y_1=0\), now of index 3. At a prime vanishing on the two inputs, that induced value equals three times the desired central exponential (or times the indicated linear character if included). The degree-three relative field is cyclic, and conjugating a Frobenius with \(y_1=0,\ y_2=1\) gives two degree-one primes of the same norm with distinct cubic values. Thus relative-heisenberg.md §1 applies.

For simultaneous sign-linear values, tensor the induced character construction with the sign-field induction for the anticyclic linear test. In detail, the ordinary Heisenberg field and the sign-field extension are disjoint: the latter has group \(V\rtimes\{\pm1\}\) with inversion, whose only abelian quotient is of order two. Thus it has no nontrivial common quotient with a 3-group. For a nonzero anticyclic frequency the product of the two induced characters is induced from the product of the respective subgroups, of index 6. The same two degree-one primes for §1 are obtained by taking trivial sign-field Frobenius in the conjugation argument. The zero central terms reduce to the earlier anticyclic counts. If a site is not required to see a central test, use the previous argument there. In either case the ordinary input vanishing, wherever used, is forced by rays. We can therefore compare two searches with one common exceptional prime, the same sign restrictions, and the central value changed only at \(q_x\). Include all extra ramification of the fixed primitive among the places of fixed congruence. In A the four linear sites have both inputs zero; in B we use the central test at \(q_x,q_y,q_d\) only.

## 6. The paired lift removes the moving input

In A, the Cassels–Tate comparison of reverse-rank.md §7 on the companion opposite group applies directly, with multiplier difference \(\Delta T\) and ordinary inputs \(\eta_1,\eta_2\). Thus changing the central test at \(q_x\) alone changes the pairing by a nonzero unit.

In B the new ordinary character \(\gamma\) depends on the exceptional prime, but is the same global class for the two searches since the input \(v_1\) is fixed and the multiplier is a cube. We must not require a prime theorem with the conductor of \(\gamma\) growing. Instead, use the paired **actual point lifts** as follows.

Compare over \(K\), which multiplies the pairing by 2. Identify the two-digit CM sequences with the same split model, using the same basis. With \(\rho\) acting as before there is a common nonzero scalar \(j\) such that a first-coordinate cocycle \(v\) lifted with lower coordinate \(p\) has differential in the lower line
\[
                          dp+j\,\tau\cup v
\]
at label \(\tau\). This follows by multiplying the unipotent matrices on 3-torsion: the model at label 1 multiplicatively has full rational 3-torsion over \(K\), and twisting by \(\tau\) uses \(\rho^{-\tau}\). The two marked points on the pair have global Kummer lifts through this sequence. Write their lower coordinates as \(p_+,p_-\), with first coordinates \(\gamma+c,\gamma-c\), respectively. In particular
\[
               d\big((p_++p_-)/2\big)
                   =-j\big((T+u)\cup\gamma+w\cup c\big).
\]
Use \(p=(p_++p_-)/2\) as the lower coordinate of a **cochain**, with top \(\gamma\), on the companion. The cochain's differential is exactly
\(-j(u\cup\gamma+w\cup c)\). For the second search its differential therefore changes only by \(-j w\cup\Delta c\). The moving \(\gamma\) has cancelled. These are literal cochain equalities on \(G_K\) since first-coordinate coboundaries vanish there.

For the pairing against \(\eta_1\), take \(dE=w\cup\eta_1\). Up to the common scalar the change in the required primitive is
\[
         \Delta c\cup E-(w\cdot\Delta c)\cup\eta_1 ,
\]
where the dot denotes pointwise product. Its differential is \(w\cup\Delta c\cup\eta_1\), by the ordinary cup rule and \(d(w\cdot\Delta c)=-w\cup\Delta c-\Delta c\cup w\) over \(K\). Use the local formula in [Morgan–Smith, Definition 3.2](https://arxiv.org/pdf/2103.08530#page=11). At the fixed places \(\Delta c=0\); also \(\eta_1=0\) there except at the two private sites of that probe and any additional good congruence places. At its private sites \(u=w=0\), so the paired half-sum is itself a local Kummer lift for the companion. At additional good places and away from all supports the lifts and local data are unramified. More explicitly, on good 3-torsion at a place not over 3, division of a local point is unramified and the local restriction of its global division cocycle is unramified as well.

At all final prime sites \(\eta_1=0\) literally, including at the common exceptional prime. At the exceptional prime and at a site only of type \(s\), \(\Delta c\) is unramified, so the primitive difference has zero invariant there. At the remaining sites the difference is, up to sign and the nonzero common scalar, the sum of \(v_q(\Delta c) E(\operatorname{Frob}_q)\). Again the two components give equal contributions. The \(x,y,d\) valuations of \(c\) are \(1,1,-1\); only the \(x\) value of \(E\) was changed. This proves nonzero variation and hence nondegeneracy in at least one search.


We thus obtain (1) without any growing conductor in the prime lemmas. In case A the test may also be used independently of central data of the form \(w\wedge r\), since \(\eta_1\wedge\eta_2\) is linearly independent of \(w\wedge V\) for a space \(V\) of ordinary characters. In case B this independence is not available; simultaneous lower control must account for the value on \(w\wedge\eta_1\). Nothing above proves the global condition (4) of cyclic-induced-bottom.md.

## 7. The inert fourth linear output

Here is the version to use for the lower compatibility test. Suppose in addition that there is a multiplicative place \(q\nmid 3\) with \(\chi_q\ne1\). This variant removes the possibility of a new ordinary valuation at the terminal \(q_s\), whilst keeping the final Euler indices and targets (1). The three multiplicative completions below are the observation of the birational worker.

In reverse-euler.md §3, let the first local field have degree \(a_1\) as there, with \(u,U,h,w\) killed and cyclotomic sign retained. Replace the pair of local fields by three: two copies of the first and a totally ramified extension of the first of degree 22. The added total degree \(24a_1\) is unchanged. All three have the nonsplit sign, and multiplicative reduction is retained. The scalar model of §2 there now uses \(m=\varpi^3\) in the first copy and \(m=\varpi^6\) in the other two. Hence \(c=T=T+m_0=\gamma=0\) in all three. The sums of the valuations of \(x,y,d,s\), respectively, have parities \(0,0,0,1\). Indeed at any of the three sites \(x,y\) are units, \(d=2,\ s=2m\); the sum of the valuations of \(2\) is even.

The three branch indices total \(3(1-2)=-3\) by cyclic-induced-parity.md §2. The other hypotheses of the approximation argument are unchanged. Before the five terminal primes,
\[
  \dim X-\dim Y=-1,\qquad
  \dim X_0-\dim Y_0=-1,\qquad
  \dim X_B-\dim Y_B=1.
\]
Here sign classes are listed first in all three differences. The fresh prime of \(s\) is forced inert by quadratic reciprocity, in contrast to the other four terminal primes. There need be no sign Frobenius prescriptions on \(q_s\). The two opposite conditions at this site are easy to describe. The ordinary condition switches from the full unramified line to zero. The sign condition switches from zero to the full line. Indeed \(T,T+m_0\) ramify here, the 3-power inertia-fixed torsion is the residual kernel, and the two kernel characters differ by the cyclotomic sign. The extra \(+1\) in each sign index gives exactly the same final indices as in §§1–6. In particular no new ordinary valuation appears at \(q_s\). For \(B\) there is no switch there, since \(c=0\).

## 8. Inert rank recipe

Omit \(\xi\) and its prime altogether. Keep the probes \(P,\Delta,\psi_0,\nu,\theta\) and the \(\eta_i\) as before, omitting \(\theta\) in case B. If needed, augment each \(\eta_i\) by the following prescription for the lower test.

* Add two type \(x\) sites with \(w=u=0,\ U\ne0\), satisfying the same preceding vanishing conditions as the type \(s\) pair. Take opposite inertias there as well and prescribe them simultaneously with the previous pair. This uses the sum of two vectors each annihilating the old unramified evaluation by equal Frobenius. Require \(T=c=\eta_i\) locally under the split identification. As at the common probes, choose \(y\) a unit with trivial cube class, choose \(b\) with the same local cube class at the two places, and require equal evaluations of \([2],[3]\). Then the row of \(\eta_i\) on the five terminal primes still vanishes. Indeed \(d,s\) have the class of \(y\) up to a sign, \(r\) has class \(3b^2y^2\), and the class of \(x\) is determined by \(T\). The pairing against \(T\) at these two places is zero, and the pairings against the same remaining unit classes cancel. The half-sum argument of §6 still applies at these additional private places since \(u=w=0\).
* This also ensures that a pure second ordinary test \((0,\eta_i)\) cannot be in the sum of the branch local condition and the second-axis image of \(Y_0\). Indeed at such an \(x\)-site, pure second vectors in the branch plane vanish because \(U\ne0\) is unramified and \(c\) is ramified. The \(Y_0\) line has slope \(T+U\), distinct from \(\eta_i=T\). The same exclusion holds with any first component locally zero there.

Run the branch cut unchanged. For the scalar cut the target now is (2) with \(\alpha,\xi\) omitted. Every ordinary space above target has a nonzero evaluation subject to the same exclusions, and its sign partner does too, since the dimension of that partner is then strictly larger than the protected sign span. 

For a pair already at target, both evaluations vanish and the one potentially growing slope is avoided as in §3. There is no need to clear constants after reaching target. This proves the preterminal assertions.

Finally impose the three sign evaluations on \(q_x,q_y,q_d\) as in §4 and the ordinary rows on all five from there, still determined by the old local symbols. At an inert prime the usual evaluation formula against an ordinary ray character still applies to a principal ideal of \(k\); no splitting in \(K\) is used to compute that row. On the branch space the ranks remain 7 and 6 in eight slots. On the two scalar groups they become
\[
\begin{array}{c|cc|cc}
 &\text{sign slots}&\text{ordinary slots}&\text{sign rank}&\text{ordinary rank}\\\hline
 0&4&5&3&4\\
 \text{companion, A}&4&5&4&3\\
 \text{companion, B}&4&5&3&3 .
\end{array}
\]
Here the slots count the dimensions of the **old** local Kummer lines. For either structure the final dimension is at most its old dimension minus its rank, plus the number of opposite slots minus the opposite rank. This follows from global reciprocity with the opposite preterminal classes, or by Poitou–Tate after relaxing the five primes. The resulting bounds are exactly (1). They are attained by the same exhibited classes as in §4. At \(q_s\), \(\gamma\) still vanishes: reduction of \(F_1/\bar F_1\) gives \(\bar A/A\), and \(w+w/2=0\). Thus the central comparison in §§5–6 is unchanged. In case A the additional central test at \(q_s\) only uses ordinary characters, so that the prime symbol argument there is independent of the imposed quadratic sign.

This proves the variant of (1). It also shows that in the lower test any new ramification of an ordinary coordinate is confined to \(q_x,q_y,q_d,q_r\), and none to \(q_s\).
