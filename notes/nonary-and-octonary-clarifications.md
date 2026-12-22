# Clarifications to the nonary Hasse and octonary quintic proposals

21 December 2026, following a second agent's independent read. This note supplements the unchanged original drafts. The arguments remain proposals for outside scrutiny.

## Nonary §3

In the smoothness check off \(F(w)=0\), the calculation \(t^2a+2t\beta h=0\) uses \(D_k(u)=0\), since \(D_k\) is proportional to \(D_v\) and \(D_v(u)=0\).

For the projection to the ordered diagonal axes \((u,w)\), a general \(u\) gives an integral quadric of dimension six on \(\mathbf P(\ker D_u)\). There is no additional fourteen-dimensional component over nongeneral \(u\). Indeed \(F(u)\ne0\) on the separable locus and the restricted rank is \(r_u-1\). When \(r_u\ge2\), the \(w\) still vary in dimension six, so the total above nongeneral \(u\) is at most \(7+6=13\). Rank one gives at most \(2+7=9\) by the ambient bound. This verifies the dominance used for the noncube assertion.

## Local calculation in both proposals

The mixed-term estimate \(B(v',v',w')=O(p^2)\) follows exactly from
\[
 B(v',v',w')=B(\delta,\delta,w'),\qquad
 B(v_\epsilon,v_\epsilon,w')=B(v_\epsilon,v',w')=0 .
\]

After rescaling, choose the labels for which the four coefficient valuations are \(1,0,1,0\), with \(a_2/a_4\) a local cube and \(a_1/a_3\) a local noncube. The printed §6 case (iii) of Swinnerton-Dyer illustrates the other ordering of equal cube classes. The exact orientation needed here follows directly from [his Theorem 3, p. 910](https://www.numdam.org/item/10.1016/s0012-9593%2801%2901080-1.pdf#page=20).

In his Condition 2 take \(C_p=a_2\). Both equations (17) have solutions using the unit terms alone. Elsewhere Condition 2 follows from local solubility and density on the smooth diagonal surface. In each equation (32) the three term valuations modulo three are \(2,0,2\), so a solution would require the two valuation-two coefficients to have cube ratio, by cancellation of the lowest terms and Hensel lifting. Their ratio classes are
\[
 \frac{a_3^2}{a_1a_2a_3a_4 a_2}\equiv \frac{a_3}{a_1},
 \qquad
 \frac{a_1^2}{a_1a_2a_3a_4 a_2}\equiv \frac{a_1}{a_3}
 \pmod{K_p^{\times3}}.
\]
Both are noncubes. Thus Theorem 3 applies with the same place serving for both auxiliary insolubilities. No interchange of valuation classes is assumed.