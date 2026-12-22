# C10. Removing the active zero-pole primary obstruction on the C26 twist

Assume the arithmetic and line identifications in C26/pair.md and the two-sign lattice hypotheses of C10/twosign.md. Write $\alpha=[q],\psi=[P]$, with the two signs $\chi,\sigma$ of $\zeta,D$. Use every active rational pole $p\equiv4,7\bmod9$ twice with normalized scalar class zero, with the two equal second readings of C26/auxiliary.md §1. Use both scalar classes zero also over each active rational pole $p\equiv1\bmod9$, as specified below. At the active poles use the single initial local field and the single degree-$n$ local interpolation field as in pair.md §7. The two final local factors have the same degree prime to three.

**Claim.** On one and the same twist and field as the three conclusions of C26/pair.md one can arrange in addition
$$
                    B_A(G_A,\eta)=0 .
$$
Here $G_A$ uses the full lower condition at every active pole of scalar class zero and the ordinary exchanged pair condition everywhere else. There is no change to the finiteness hypotheses for the rank consequences in that note. The claim about the primary pairing is independent of them. It is only a partial primary test.

## 1. The required opposite readings

By C10/twosign.md (11) it suffices to obtain an ordinary opposite pair Selmer class with its unramified readings on all the specified good axes equal to those of the projected marked point through length two. The latter readings, up to a single common unit, are
$$
                        R_v=(\#\kappa_v-1)/3\bmod3 .
$$
For $p\equiv4,7\bmod9$ this is C26/auxiliary.md §1. For $p\equiv1\bmod9$ use the input of pair.md §2 near $X=1,Y=0$, so the two branches are near $X=1,-1$ respectively and the two classes are zero. On the good axis the two points of pair.md §1 then reduce to first-kernel torsion in the normalized curve. Since $E_*[9]$ is rational over the residue field by the Frobenius calculation of C26/centers.md §2, both classes vanish modulo three. Thus their second readings equal zero, as required. For the sign convention choose the embedding of the ordering field at each pole with $\psi=\alpha$, so the good coefficient is $q/P$, and choose the ordered points so their first readings are $\psi+\alpha,\psi-\alpha$. Negation on the second curve is then uniform. In particular the torsion generators used to measure the second readings there are the same up to a single common sign. The length-two point cocycle descends with the signed permutation of the two ordered generators, or can be averaged over the two signs after choosing them compatibly.

We produce this class by restriction from $\mathbf Q$. The opposite first pair module over $\mathbf Q$ is a sum
$$
      N_+=\mathbf F_3(w_2-w_3),\qquad
      N_-=\mathbf F_3(\sigma)(w_2+w_3).
$$
We use the bases indicated, suppressing the common coefficient sign from passing to the opposite module. At an active rational pole $p\equiv4,7\bmod9$, put $R_p=(p-1)/3\bmod3$ and prescribe an unramified class whose Frobenius value in the ordered pair is
$$
                      R_p w_3 ,
$$
i.e. the values $-R_p/2,R_p/2$ on $N_+,N_-$ respectively. The ordering is fixed by $\psi=\alpha$ as above. Upon restriction the unramified value is multiplied by the residue degree, exactly giving $R_v$. At all other primes of a fixed finite set $S$ prescribe zero. Include in $S$ all the original bad and old primes, three, infinity, and all active poles. Extra optional primes can be chosen later.

## 2. Two global additive characters

We first construct $y_+$ on $N_+$, then $y_-$ on $N_-$. Each satisfies the above prescriptions, is unramified away from $S$ and one auxiliary prime, and ramifies at that prime. Choose the two auxiliary primes $p_+,p_-$ mutually distinct, arbitrarily large, with line Frobenius an involution of signs
$$
             (+,-)\quad\text{and}\quad(-,-)
$$
respectively. Require also $y_+(p_-)=0$. At $p_+$ the other character is automatically zero since it is unramified with negative ordering sign.

Here is the simultaneous solvability check. For $N=N_+,N_-$ the Tate dual is $N^*=\mathbf F_3(\chi)$ or $\mathbf F_3(\chi\sigma)$ respectively. At the corresponding new prime $l$, $N^*$ is trivial. Let $D_N$ be the space of global $N^*$-classes unramified outside $S$. The Poitou–Tate condition for the prescribed classes $y_{S}$ and a prescribed nonzero residue of $y$ at $l$, with its unramified part there free, is
$$
     \sum_{v\in S}\operatorname{inv}_v(y_v\cup z_v)
         + r z(\operatorname{Frob}_l)=0
                            \qquad(z\in D_N) .                    \tag{1}
$$
Indeed take local conditions zero at $S$ and unramified elsewhere, then enlarge them to full at $S$ and at $l$. The dual of the initial system is exactly $D_N$. By local duality any $r\ne0$ can be used by specifying the residue in the corresponding basis.

The only classes in $D_N$ inflated from the line field are multiples of $\alpha$ for $N_+$, or of $\psi$ for $N_-$. This follows by restricting to $H_3$, whose abelianization has the two different signs $\chi,\chi\sigma$, and using that the sign group has order prime to three. On these classes the new Frobenius evaluation is necessarily zero, since it is an involution with trivial action on $N^*$. The old term is zero as well. In either case, up to one common factor, it is
$$
                \sum_{p\text{ active}} v_p(q)(p-1)/3\bmod3 .    \tag{2}
$$
At each pole the local pairing of an unramified additive character with the Kummer class of $q$ is its Frobenius value times the valuation, up to reciprocity convention, and the chosen ordering gives the same formula for $P$. The primes congruent to one modulo nine contribute zero. For (2), the three-adic unit part of $q$ is a cube, by $q=(1-3u^3)^{-1}$ and $v_3(u)>0$ or $v_3(u)\le-2$. Every non-three valuation of $q$ not divisible by three is at a split active pole by the residual hypotheses. Apply the homomorphism from three-adic units sending $a$ to $(a^2-1)/3\bmod3$, which on $p\equiv1\bmod3$ is twice $(p-1)/3$.

On the quotient of $D_N$ by inflated classes the Frobenius readings are arbitrary even after fixing the desired involution on the line field. Indeed the restrictions to the line kernel are additive characters, independent on any basis of this quotient. Multiplying a fixed lift of the involution by elements of that kernel changes the readings by every tuple. In the second construction the additional condition $y_+(p_-)=0$ is independent since $y_+$ ramifies at $p_+$ while the line field and $D_{N_-}$ are unramified there. Choose a prime with the resulting Frobenius by Chebotarev, using a place over it for the ordering of the data. Equation (1) now holds. This proves the assertions.

## 3. Using the same scalar for the new tests

In the pair construction take the initial field split completely at these two primes. Also choose the interpolation polynomial locally split at these primes, and prescribe the following classes on **all** branches of the final projection there.

* At $p_+$ use the ramified scalar class corresponding to $y_+$ under an identification of $\mathbf F_3$ with $\mu_3$. Choose the sign to give valuation one modulo three.
* At $p_-$ use a uniformizer.

Over the local ordering field both signs split and the old coefficients are cubes by the involution hypothesis. The ordinary first Kummer line on both axes in either sign is the line of the ramified scalar, by the first-kernel torsion Kummer and the local dimension. At $p_+$ our two ordered readings lie on that line by choice. At $p_-$ the negative ordering character has zero unramified cohomology over $\mathbf Q_{p_-}$. Its local cohomology has dimension one by local duality, since it equals the cyclotomic character there, and the uniformizer generates that line. The positive ordering character vanishes by construction. Thus the required local pair conditions hold after restriction to the ordering field, hence also before restriction by degree two.

The two prescribed branches are available by C26/auxiliary.md §2. The contributions to the two parity sums are even in total at these primes because each local scalar class is repeated twice. Use the adjustment at $p_+$ in §3 there to require negative ordering sign at the unique newly designated scalar prime of pair.md. Choose the optional negative-cyclotomic parity prime with both additive classes zero as well as the required involutive line Frobenius. To see existence, over the line kernel the two additive characters are independent by ramification at their separate auxiliary primes. One can therefore adjust a lift with the required signs to give zero readings on both. The same applies to any other optional prime requiring nontrivial scalar ramification. There is no need to fix the cyclotomic sign of the designated prime separately.

At the designated prime the negative-ordering character is zero by unramifiedness and that sign. The positive character is zero there by reciprocity for
$$
                      (y_+|_k)\cup [T],
$$
where $k$ is the final field and $T$ the scalar of pair.md. At the old zero-scalar poles the scalar vanishes as a cube class. At all other original old primes $y_+$ vanishes. At $p_+$ the cup is zero by proportionality and alternation, and at $p_-$ and the optional parity prime the character is zero. At all remaining places outside the designated one the two classes are unramified. The designated scalar valuation is one modulo three, so the vanishing of the last invariant forces the unramified positive character to be zero there.

Away from these places both characters are unramified on good factors, and at the zero-scalar poles the chosen readings are ordinary pair Kummers. Consequently $(y_++y_-)|_k$ belongs to $P_B$ with the required localization up to the common unit. This proves the claim by (11).

The construction controls the lower group $G_A$, not the whole of $A$. Additional lower directions at wild or other non-pole places, as well as middle and top tests, have not been handled by this argument. Alternatively, at each active pole $p\equiv1\bmod9$ one may use two classes $-\alpha$ by C26/centers.md. The same conclusion applies with that pole omitted from the enlargement of $G_A$.
