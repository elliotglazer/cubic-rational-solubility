# Retaining a normalizing involution with a real place

Finite reduction, 21 December 2026. Use the notation of [Weyl-prime-to-three.md](Weyl-prime-to-three.md). This removes the need for several of the candidate line-group actions over $\mathbf Q$. No geometric specialization input is used here.

Suppose the original base field has a real place. In the joint image of the cyclotomic character $\chi$ modulo three and the action on the 27 lines, complex conjugation has the form $(t,-1)$ with $t^2=1$. A Sylow three-subgroup has the form $S\times1$. We use the classification in the preceding note.

* If $S$ has type $A,C_9,V,H,B$, then $t$ normalizes $S$. One may pass directly to the field fixed by $\langle S\times1,(t,-1)\rangle$. In particular neither nonmonomial option for $H$, nor the order-four option for $V$, is needed here.
* For $S=I$, either one can use a negative element of order two normalizing $I$, or one can use a negative element of order four **centralizing** $I$. In particular the nonmonomial option of order eight is unnecessary.
* For $S=\mathrm{Rep},P$, the normalizer classification in the preceding note already supplies an element of order two in the joint image of negative sign. For independent sign one may always take $(1,-1)$.

In every case the degree of the indicated fixed field is prime to three because the indicated group contains the original Sylow subgroup. We have not asserted that every such extension retains a real place. Indeed, when the negative elements have order four, it does not.

## Verification

Conjugate $S$ to its listed representative. If $t=1$ or $t$ normalizes $S$ there is nothing to prove. Otherwise consider the subgroup $G_0=\langle S,t\rangle$ of $W(E_6)$, with the sign temporarily forgotten. Its three-part must be the order of $S$, since forgetting the sign has kernel of order at most two. The independent finite calculation [real-Weyl.mjs](real-Weyl.mjs) uses the faithful five-dimensional action and generators from the preceding note. Run it with Node. It enumerates the 891 nonidentity involutions modulo conjugacy by $N_W(S)$, then generates $G_0$ for a representative of every class not normalizing $S$. This suffices since such conjugation preserves all the calculations. The counts are

| $S$ | classes giving a larger three-part | other classes |
|---|---:|---:|
| $I$ | 4 | 2 |
| $V$ | 7 | 0 |
| $H$ | 6 | 0 |
| $A$ | 14 | 0 |
| $C_9$ | 25 | 0 |
| $B$ | 16 | 0 |

The two surviving $I$ cases each give a group of order 48. The image of the sign-positive subgroup of $\langle S\times1,(t,-1)\rangle$ is $G_+=\langle S,tSt^{-1}\rangle$, by writing words with an even number of $t$'s. The computation gives $|G_+|=24$. Thus the sign in this subgroup is determined by the line action. In both cases $N_{G_0}(I)$ has order 12 and exactly six elements outside $G_+$. In the case with representative key $572608546354$ all six are involutions acting by inversion on $I$. In the case with key $572608014913$ two have order four and four have order twelve, and all six centralize $I$. This proves the stated alternatives. The keys encode the matrix entries in base three as in the accompanying script.

If $t$ does not normalize $S$, do not infer that $G_0$ is the entire original line group. Only the existence of a suitable element in the smaller joint subgroup is needed. Nor does this rule out other sign-negative elements of higher order in the full joint group.
