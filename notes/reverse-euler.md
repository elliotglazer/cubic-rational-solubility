# Simultaneous Euler indices in the transposed construction

Draft, 22 December 2026. This adds Euler control to reverse-local.md, using cyclic-induced-parity.md §2 at a bad place. It is **not** a Selmer-rank theorem.

## 1. Statement

Suppose the branch Jacobian \(J\) has a bad finite place \(q\nmid3\) with \(\chi_q\ne1\). Besides the upper labels and lower local compatibility in reverse-local.md one can arrange
\[
       \kappa_{\rm companion}=2,\qquad
       \kappa_0=-2,\qquad \kappa_B=-1 .
\]
Indices are dimensions of the primary Selmer groups minus those of the opposite groups. The primary kernels are respectively \(\chi,\mathbf1,\mathbf1^2\). At the extra places constructed below both the unpaired label \(\gamma\) and the branch label \(z\) vanish. The four final linear output primes in the prime-value argument can all be made split in \(K/k\).

These are useful numerical targets. For instance if the respective pairs of Selmer dimensions could be made
\[
                   (2,0),\qquad (1,3),\qquad (1,2)
\]
and on the second opposite group the primary Cassels–Tate form had rank 2, the three upper requirements would follow assuming the needed finiteness of Tate–Shafarevich groups. The first has the torsion label and \(c\), and the last opposite group has the two torsion columns, independent by the new support. Indeed in each case the primary kernel on Tate–Shafarevich groups has dimension at most 1, and the opposite kernel has nondegenerate restricted pairing. Write \(A,A'\) for the two finite 3-primary Tate–Shafarevich groups. Both have square order by their nondegenerate alternating pairings, and the two isogenies \(\lambda,\mu\) are adjoints up to sign, so their images have equal order. Thus
\[
 \frac{|\ker(\lambda:A\to A')|}{|\ker(\mu:A'\to A)|}
                         =\frac{|A|}{|A'|}
\]
is a square. The opposite kernel has even dimension by its nondegenerate restricted pairing. The primary kernel, of dimension at most one, therefore vanishes. This suffices for the marked primary class to be Kummer. No vanishing of the full primary group is needed or deduced here. These dimensions or pairings are **not** supplied by this calculation.

## 2. Local scalar model

At a nonsplit place away from 3 the extension \(K/k\) is unramified quadratic. If \(w=0\), choose a local scalar \(A\) of the class \(u\) in the conic of reverse-conic.md. Thus \(b=0\) locally, which is harmless since only approximation is used; the global coefficient will be nonzero. Setting \(x=m+1,\ y=m-1\) gives
\[
       H=H'=m-1,\quad \gamma=0,\quad c=[m-1],\quad
       T=c+[m]-u,\quad T+m_0=c+[m]+U .
\]
Here cube classes of the ground field are identified by normalized valuation modulo 3. When \(c\ne0\) we require \(T\ne0\), so that \(c\) is in the companion Kummer line. There is no further upper requirement. On the paired factors the conic points are opposite on identical twists after restriction to \(K\); choose compatible cube roots of the two coefficient changes. In the local scalar model this means simply using \(A=\bar A\) before comparing with the fixed frame. The sum of opposite divisions vanishes, so the lower test has zero discrepancy over \(K\) with the zero lifts on the branch and omitted-0 factor. The conclusion descends by quadratic corestriction. As in §3 of reverse-local.md one prescribes the local cube root used to pass to the fixed \(A\)-model when making the global approximation.

The ray sums with \(w\) vanish here. For the ray conditions on \(F_1=A m\), the \(u,U\) symbols vanish over the quadratic extension because both arguments are in the ground field, and conjugation reverses the primitive cube root of unity. Thus none of these data needs to be inserted in triples merely for the cubic symbols.

## 3. Two odd completions at \(q\)

First take an odd local extension of degree \(a_1\) killing \(w\). In the multiplicative case also kill \(u,U,h\) by cube roots. In the additive case take an unramified extension to kill \(w\), retaining additive inertia of order 3. In either case at a dyadic place further increase the ramification degree by 7 (an odd degree prime to 3) so \(v(2)\ge7\). Take as second field the unramified extension of degree 23 of the first. These choices preserve \(\chi\ne1\), and their sum of degrees is \(24a_1\). In the additive case \(U\ne0\) locally since the action on \(J[3]\) is a nontrivial unipotent. The formulas below are identical in the two fields on the given cube classes, as the valuations do not change.

Use §2 as follows, writing \(\varpi\) for local uniformizers.

* In the first completion take \(m=\varpi^r\) with \(r>0\) even and \(r\equiv u\bmod3\). Thus \(c=T=0\) while \(T+m_0=m_0\).
* In the second take \(m=1+\varpi^s\) with \(s=2\) or \(4\), giving \(c=j=s\bmod3\ne0,\ T=j-u,\ T+m_0=j+U\). If \(m_0=U+u\ne0\) choose \(j=-U\), which is possible because this is the additive case. Then \(T\ne0,\ T+m_0=0\). If \(m_0=0\) choose any \(j\ne0,u\); here both \(T\) and \(T+m_0\) are nonzero.

It follows that exactly one completion contributes a ramified \(T\) and exactly one a ramified \(T+m_0\). The \(B\)-condition dimensions are 1 and 0 in the multiplicative case and 0 and 1 in the additive case, respectively, by cyclic-induced-parity.md §2.

For the quadratic sign rays, the local valuations of \(x,y,x-y,x+y\) in the two completions must sum to an even number separately for each expression. Write \(d=v(2)\). The four valuations in the first completion are \((0,0,d,d+r)\). In the second they are \((0,s,0,0)\) if \(d=0\) and \((s,s,d,d)\) if \(d>0\), using \(d>s\). This proves the assertion.

To realize the local fields take the standard eightfold data of reverse-local.md, adding these two completions over \(q\) and \(3a_1\) copies of the standard eightfold algebra at every other old place. The added copies do not affect any of the cubic sums. The total degree \(8+24a_1\) is prime to 3.

## 4. Two more inert places and the indices

After fixing this extension choose two more good inert places of large residue characteristic with \(w=0\). Such places exist by Chebotarev since the quadratic and cyclic cubic characters are independent. Both \(u,U\) are zero as local classes here because they are units and \(\chi\ne1\) is unramified. Use §2 with \(m=\varpi^2\), giving \(c=0\) and ramified \(T=T+m_0\). All four linear valuations are even and the cubic rays are unaffected.

Carry out the approximation and prime steps of reverse-local.md. At every other prescribed place the four quadratic sign contributions vanish since the old places were split or the four outputs are units at the newly added good places. At the latter places the character is unramified. Therefore reciprocity forces each final linear ideal to split in the quadratic extension, and we impose the needed relative cubic conditions as usual. The exceptional prime under the quadratic-field output has already been taken split.

Finally the contributions of the split places, including the archimedean and 3-adic ones, to each local sum of the Greenberg–Wiles formula total zero. This follows by the same differential and kernel calculation as in cyclic-induced-parity.md §1 and cyclictrace.tex, since **all** places above 3 and infinity split. At a nonsplit place off 3 the elliptic contribution is \(+1\) for ramified \(T\) in the companion and \(-1\) for ramified \(T+m_0\) in the omitted-0 factor, and otherwise zero. On \(B\) the two odd completions have combined contribution \(1+0-4=-3\); all other nonsplit places make zero contribution. Inserting the global kernel differences yields
\[
                 -1+3=2,\qquad 1-3=-2,\qquad 2-3=-1 ,
\]
as claimed. This calculation leaves open the case when there is no such bad place off 3.
