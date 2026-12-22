# Conditional arithmetic assembly for an irreducible sextic

This uses moving.md, moving-geometry.md, moving-arithmetic.md and moving-monodromy.md with the conventions and arithmetic inputs of pencil.tex. We assume the normalized nonradical 6,9 model and the line and sign actions as in those notes, including nontrivial independent row and column characters over $k_0=\mathbf Q(\sqrt\delta)$ after adjoining $\zeta_3$. We assume the contact cubic is smooth and everywhere locally soluble, with the explicit row points inducing the flex translations as in C30. We assume here that the nodal sextic D is irreducible over $k_0$. The other two nodal cubics A and B can be taken irreducible since a linear factor would give a point over the quadratic field, and they cannot have a common root since $a b'\ell=\mathcal U\ne1$.

## 1. The space to retain

Use the same notation for original and pulled-back characters. Write
$$
 w=[A/B],\qquad m=[1-a]=[ABD],\qquad z=[AB/c_*],\qquad
 \rho=\text{row},\qquad \sigma=\text{column}.
$$
Let $W\subset\langle w,m,z,\rho,\sigma\rangle$ consist of those classes jointly admissible in the primary Selmer conditions at the contact endpoint. The endpoint map means specialization at $u=0$. We have $w,m\in W$, by local solubility and the torsion formula. Write $C=W\cap\langle\rho,\sigma\rangle$, $c=\dim C$, and write e for the dimension of the valuation image of W at the three nodal polynomials A,B,D. The three valuation vectors are
$$
                  (1,-1,0),\quad(1,1,1),\quad(1,1,0)
$$
for w,m,z. Thus $e=2$ or 3, and $\dim W=c+e$. By moving-arithmetic.md pure z is not in W. By moving-geometry.md the joint triangle restrictions are injective on $W/\langle m\rangle$, where m restricts to zero.

Choose a single cubic substitution as in moving-monodromy.md with all the asserted degrees, fields and independent scalar readings. Denote its working field by k. The same W is obtained after base change, by transfer for the Kummer conditions. The three pulled-back nodal polynomials are irreducible of degrees $9,9,18$. The four triangle polynomials are irreducible of degree nine. Their preimage fields contain the corresponding triangle field and one column root, and all their roots lie in the line field enlarged by $\zeta_3$. All local and global classes used in the monodromy argument can now be fixed.

## 2. Initial controls

Take a finite set of old places containing all exceptional places for these data, including those for the trace calculation of moving-monodromy.md §5. Choose the scalar parameter x sufficiently close to zero there. This fixes the local conditions and all values of W, including every local lifting correction entering the proposed pairings. Start the scalar primary and dual spaces with these old conditions, unramified elsewhere as in pencil.tex. The primary characters are Kummer classes and the dual characters are ordinary cyclic characters.

Cut the primary space to C by successive triangle tests splitting the full line field and $\zeta_3$. The only primary characters killed by restriction to that splitting field are spanned by the row and column. Thus Chebotarev gives each required cut. At these tests w and m are zero, the pure z is zero by its triangle identity, and both constant characters are zero. Cut the dual space to zero by successive tests with a simple root of the pulled-back A. No nonzero cyclic character is forced to vanish on its root stabilizer. Indeed the original cubic is non-Galois, and the cubic over that root given by the substitution has full $S_3$ by the preserved degrees. A cyclic cubic subfield of the degree-nine root field would make the latter relative cubic Galois. All nodal tests admit every primary class. These dimension changes are the elementary Poitou–Tate changes of pencil.tex, with each cut leaving the opposite dimension unchanged.

If $e=2$, add one prescribed dual character y as follows. Choose local dual Kummer classes at the old places pairing to zero in total with both row and column and nontrivially with the old values of z. This is exactly the dual of the assertion that no translate of z by row and column is admissible at the endpoint. Set these local prescriptions to zero at all previous controls. A single additional triangle prime splitting the two characters and the signs suffices to prescribe y with nonzero ramification there and no other ramification off the assigned set. Indeed in the scalar prescription lemma the annihilator of the chosen Frobenius subgroup on the relaxed opposite space is precisely the span of the two constant characters. This adds exactly the one dual line y and leaves C unchanged. At that prime choose a simple triangle value, so all characters of W vanish. If $e=3$, omit this step.

## 3. Private pairings

Put $d=\dim W-2$, and take a basis $w,m,v_1,\ldots,v_d$ of W. Use moving-monodromy.md §4 successively to choose d private primary characters $p_i$. Each has nonzero ramification at one fresh nodal test for A, is zero at all earlier prescribed places, and unramified everywhere else. The Frobenius commutator kills the entire relaxed cyclic character space, hence y if present. Thus each test adds one primary line with no dual loss. Choose its reading so that
$$
       \mathcal B(w,p_i)=0,\qquad
       \mathcal B(v_j,p_i)=\mathbf1_{i=j}.
$$
Here and below the entries are for the final specialization. The basis restrictions needed for §4 are independent modulo m. At every earlier prescribed place $p_i=0$. At other new nodal places it is unramified and the normalized scalar readings are unramified. At a later triangle test of negative cyclotomic sign it is zero, and at all remaining good primes the entries vanish. Hence only its own nodal prime contributes. Mutual entries between private characters are unrestricted.

## 4. The seven terminal primes

Apply the prime specialization argument of pencil.tex §11 to the seven pulled-back polynomials. Use the ordinary univariate Schinzel hypothesis on their norm-composed forms of degrees $9,9,18,9,9,9,9$ multiplied by $[k:\mathbf Q]$. Their total degree is $72[k:\mathbf Q]$. At each triangle output arrange negative cyclotomic sign by the preliminary negative-sign probes as in that argument, possible since each triangle field has odd degree. These probes are made away from all previous places. The local primary unramified condition is already zero at that sign, so nothing changes on either side. The entire W and all private characters meet the triangle conditions. At nodal outputs all primary conditions are full.

If $e=3$, all three nodal outputs add primary dimensions. If $e=2$, the dual character y is cut by at least one of them. Indeed pair y globally with the pure z. Its prescribed old sum is nonzero, it is zero at the earlier cuts and private primes, z is zero at the ramification triangle, and it pairs trivially at all other nonterminal primes by unramifiedness or the negative sign. Therefore a terminal nodal output has nonzero y. The three outputs together add exactly two primary dimensions in this case.

The final dual space is zero. The primary space equals
$$
                   W\oplus\bigoplus_{i=1}^d\mathbf F_3 p_i .
$$
Indeed its dimension is $c+d+e$ by the preceding changes. The displayed characters belong to it and are independent by the nodal terminal valuations followed by the private valuations and the independence of C. The trace calculation and endpoint argument of moving-monodromy.md §5 give $\mathcal B(w,W)=0$.

## 5. Conclusion

The block on the $v_i,p_i$ need not be nonsingular merely from the indicated off-diagonal pairing if the $v_i$-block is nonzero. In this setting the $v_i$-block vanishes. To see this, the constants in C pair via the endpoint by the same unramified specialization argument. The row and column have opposite signs there. If one $v_i$ is the extra translate of z, pair it against each constant using its own normalized lift. The constant is unramified at all nodal places, so once again only the endpoint matters. At the endpoint the odd part of the extra translate is a combination of $w_0$ and the row, hence a multiple of the row modulo Kummer. Its even part can pair nontrivially only with the column. If the column were admissible at the endpoint, the extra translate could be adjusted by it. Its odd correction by the row is harmless if the row is admissible. In fact whenever such a translate survives and the column is admissible, the odd part of z itself is already admissible by $z_0-\bar z_0=-w_0+2m_0$, and subtracting the column correction from the admissible even part forces pure z admissible. This contradicts moving-arithmetic.md. Thus no such even column needs to be paired with the translate, and the remaining constant row pairs trivially as claimed.

Consequently the alternating form on that block is nonsingular. Its radical is precisely $\langle m,w\rangle$. The torsion class m is Kummer. Under finiteness of the relevant elliptic three-primary Tate–Shafarevich groups over k, the primary Sha kernel has even dimension since the dual kernel is zero. Its dimension lies between $2d$ and $2d+1$, so it is $2d$. Both radical lines are Kummer. Thus the chosen smooth section has a k-point. The degree of k over the original base is prime to three. Apply the degree-prime-to-three descent theorem for cubic surfaces to obtain a point over the original base.

The field extension, Schinzel calls and elliptic finiteness assumed here are distinct from the fourfold route of C30. The remaining geometric branch of the present proof is the possibility of two cubic factors of the nodal sextic over the initial sign field.
