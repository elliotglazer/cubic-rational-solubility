# C11 · Degree twelve with zero class, II. Rational graphs, including a repeated graph

Provisional continuation of `twelve_zero.md`. Assume now that the projected quadratic divisor is the sum of **two distinct** graphs over $r$. We again exclude a nontrivial geometrically constant character. Use the same $j,k,v,c$ as in §1 of that memo.

## 1. Bounds on the graphs

A finite nonzero graph has the form $t=P/Q$ over $r$, of degree $b$. Set $a$ equal to the number of signs at which $t=0$, and $v_B=1$ if $t$ has a pole at $r=\infty$, zero otherwise. Write $B$ for its full hyperelliptic pair and $\epsilon=1$ if that pair splits, zero otherwise. The constant graphs $Z=\infty$ and $Z=0$ on the genus-four curve give $2O$ and $\widehat P+\widehat{-P}$ respectively. For purposes of counting take their $(b,a,v_B)$ respectively to be $(0,2,0)$ and $(0,0,1)$. Then
$$
          \sum a=4-2k,\qquad \sum v_B=v,\qquad
               j=\sum (b-v_B).
$$
Indeed $B.O=b-a$ including the indicated constant graphs by $O^2=-1$. All central intersections at zero come from the vertical correction, which is either zero or $3H_O$ by the argument in `twelve_zero.md`, §2. Use $i=\sum(b-a)+e/3$ and $j=i+4-v-e/3-2k$. Every profile has $j\le4$ and $j\le3$ if $v>0$, directly from $i+2j\le10$ and this relation with $i$.

At least one graph, say graph 1, meets an intermediate chain. This requires $t^3=9$ at a sign. Its pair is irreducible, since for a rational graph over the parameter this contact either gives two branches for the character or an odd root of the quadratic discriminant. A split section cannot meet such a chain by `split.md`. Also $a_1\le1$ and $b_1\ge1$. Constant $t^3=9$ gives four character branches as in `nine_zero.md`, §1.

Apply `twelve_zero.md`, §§3–4 to a graph with $b>0$, now $d=1$. The same proof uses $W_B=5b+3-2a-3v_B$ and degree $W_B$ for the cleared differential after removals. The degree bound needed to exclude identically zero differential holds since $b\le5$ for any such individual graph by the profile bounds. There is no exceptional pole or order loss at a sign. Thus there are at least $W_B-2+2\epsilon$ distinct positive even orders. The zeros of $t$ can account for at most $\lfloor(b-a)/2\rfloor$ and the node at $r=0$ for at most one. An even order at $t^3=9$ accounts for at most one if $a\le1$ and $\epsilon=0$, and none otherwise. Indeed each gives two branches on the irreducible pair. At all other even orders a zero of $c$ is necessary, except for at most one allowed attachment if $\epsilon=1$. At a coincidence of the projected graphs the complete equation is still reduced as a divisor and the same factor argument applies. The two branches of the pair in question already cannot be attached, with the one possible exception for a split pair. Consequently
$$
    j\ge W_B-3+\epsilon-\lfloor(b-a)/2\rfloor
        -\mathbf 1_{\{a\le1,\ \epsilon=0\}}.                 \tag{1}
$$

For graph 1 this proves $b_1=1$. If $b_1=2$ the smallest right side is four, attained only with $a_1=v_1=1$, when $j\le3$. It increases thereafter. For graph 2 the case $b_2\ge2$ is also impossible. The only additional possibility to test is $a_2=2,b_2=2,v_2=1$ with right side three, but $j=2-v_1\le2$. Thus $j\le2-v_1-v_2$. For $a_1=0,v_1=0$ the right side of (1) is four. For $a_1=0,v_1=1$ it is one, forcing $b_2=1,v_2=0$. But $a_2=0$ or $2$, the latter impossible for a nonconstant degree-one graph. The former violates (1) on graph 2.

## 2. Two finite checks

It remains to treat $b_1=a_1=1$. Reverse $r$ if needed to put the zero at $-1$ and the chain contact at $1$. If $v_1=1$ the graph is necessarily $t=\theta(r+1)/2$ with $\theta^3=9$. If $v_1=0$, (1) requires $j\ge2$, equality in all the counting bounds. In particular $t(0)^3=1$. Multiply $t$ by a cube root of unity to arrange $t(0)=1$. Then
$$
              t=\frac{\theta(r+1)}{\theta+(2-\theta)r},
                  \qquad \theta^3=9.
$$
In either case form
$$
       P\big(P^3(P^3-(3+6r^2)Q^3)^2+4(r^2-1)^3Q^9\big).
$$
Remove $(r+1)^4(r-1)^2$ from the first and additionally $r^2$ from the second. The remaining polynomials have degrees four and eight, with at most two odd roots required. The Bezout minor test of `degree12.md`, §2, now uses the basis $1,\theta,\theta^2$ over the integers, with $\theta^3=9$. Run `python3 -B tw_linear.py`; the transcript `tw_linear.txt` gives gcds of minor norms, after removing primes below 61, of $127^3$ and 1 respectively. Since $3^{42}\equiv107\pmod{127}$, neither admits an allowed prime. This excludes every pair of distinct graphs.

## 3. The double graph

Finally suppose the projected quadratic divisor is twice a single rational graph and $\Delta=2B$. The fixed-locus requirement and the preceding sign argument force $k=2$, $a=0$, and $B$ is a rational irreducible pair of degree $b\ge1$ in the $t$ coordinate. As above $j=2(b-v_B)$, and the profile gives $b\le2$. Indeed $i=2b+e/3$, hence $6b-4v_B\le10$. The count of even orders on the **one** graph is at least $W_B-2$ with $W_B=5b+3-3v_B$.

The attachment argument needs justification for this multiple divisor. For any ordinary even root counted in §1, the graph on the signed surface has two distinct local branches and both have multiplicity two in the reduced equation of the family (reduction here refers to reduction of coefficients). If $c$ is a unit there, at each of the three lifted points there must be at least one point of $Y_0$ at which branches over the two distinct image branches are attached. Otherwise group the completed equation factors of `twelve_pair.md`, §2 according to which one of the two branches occurs in their special image. This gives two factors with relatively prime reductions in the factorial sense, each reduction a unit times the square of its respective branch equation. The same comparison of these two factors with their conjugates modulo $\pi^{k_0}$ as in `twelve_zero.md`, §4, contradicts the nonzero first perturbation at that point. This grouping works whether the multiplicity two arises from a doubled component, a component of degree two, or two distinct components over the same image.

If the Kummer preimage of $B$ is connected, at most two vertices of the source lie over it by pushforward of the special cycle. An orbit of three attachments between these vertices is impossible, since a self-attachment gives a circuit and two distinct attachments between the vertices do as well. The singular vertices at these points are nonfixed. Thus all ordinary even roots need zeros of $c$.

If the Kummer preimage splits, the vertices over $B$ form one or two triples. Within a single triple attachment is impossible by the graph argument. Between two triples at most one even root can give such an attachment, as two matchings would give a circuit. But now **no** even root at a sign with $t^3=9$ is possible, since that would branch the Kummer preimage. This compensates for the one possible exception.

In both cases we obtain the very same necessary bound
$$
            2(b-v_B)=j\ \ge\ 5b-1-3v_B-\lfloor b/2\rfloor .
$$
It fails for all $b\ge1$ and $v_B\le1$. This proves the repeated case, completing the zero-class exclusion and hence the provisional proof for degree twelve.
