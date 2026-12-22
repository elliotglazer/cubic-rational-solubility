# The old lower comparison on the two scalar reference twists

This continues fano-additive-vanishing.md §§1–6, for \(n=v_3(a)=2\), initially over the rational field. We work with an everywhere locally soluble member of the generic rational radical Hesse case. The computations are on the fivefold J, without requiring Kummer membership on the complementary fourfold.

## 1. Reference and output

Use \(\delta=-1,+1\) here to index the two twists \(\tau=\delta d\), independently of the earlier sign convention in the Hesse reduction. For the positive twist assume for the moment that \(\theta\) is unramified at the tame places. In particular \(\theta=0\) locally at any such place where d ramifies. Write \(f\) for the index 2 on the negative twist and 1 on the positive twist, so \(E_f\) has scalar d. Set
\[
  y=e-e_2=e_1-e\bmod Q,\qquad Q=e_1+e_2+e,\qquad
  \lambda t=B+\lambda^2 b^*,\qquad B\equiv b\bmod\lambda.
\]
Choose orientations as in fano-additive-fourfold. In particular \(\lambda e_i,\lambda e\) all reduce to z on J. More precisely \(Q\in\lambda T_J\) and \(\lambda e_1=w\), \(\lambda e_2=w'\).

Form a global two-layer cochain \(X_2^0\) with first coordinate \(\eta\) by the following choices.

* On C take the genuine torsion lift of \(\delta b^*\). Its upper coordinate on C is \(d b^*+\delta Lb-\delta\theta e\).
* On \(E_f\) take the lift of \(\delta\theta\) from the actual point in fano-additive-fourfold §5. This works on both twists because the scalar is d.
* On B take \(d-\delta L\) with an arbitrary global lower lift. Such a lift exists by \(d\cup L=0\) in cohomology. Indeed the local cups vanish at three since the cyclotomic sign is nontrivial. Off three the two classes are unramified, or proportional when d ramifies, or d is zero at ramification of L alone. These assertions follow from fano-additive-vanishing §2 and the local cube test there. Restriction to the cyclotomic extension and Brauer reciprocity give the global vanishing.

To interpret the first two prescriptions take enough layers in their own lattices, at least three, and then read the sum in the J lattice. Its first image on the neighbor lies in \(Q^\perp\), so the lifts indeed give integral J cochains. Adding the B cochain leaves this property unchanged. Modulo \(\lambda T_J\) the difference from \(\eta\) is \(r_0 z\) for an odd global character \(r_0\), by the common lattice and the middle coordinates. Subtract \(w r_0\), using any lift of that scalar. Thus the only possible differential left at length two lies in the direction \(\lambda z\).

For each v we choose an actual Kummer lift \(X_{2,v}\) of \(\eta\) on J such that
\[
                  \lambda U_v=X_{2,v}-X_2^0,\qquad
                  U_h=U_{b^*}=0 .
\]
Consequently \(P_v=U_b-U_{b^*}=U_b\) and \(U_y\) are additive characters. In fact the residual action on \(h^\perp\) is trivial modulo z, and the differential error is along z. We obtain
\[
 \sum_v{\rm inv}_v(d\cup P_v)
 \ \begin{cases}
 \ne0 &\delta=-1,\\
 =0 &\delta=1 .
 \end{cases}
\]
For the negative twist one can also ensure \(P_v z\) is a first Kummer on the opposite sign at every v. All assertions persist by restriction to an extension of degree prime to three for these old data.

## 2. Local recipe

Replace the sum \(B(d-\delta L)-w r_0\), with its chosen lower lifts, by the sum of

* the true elliptic B lift with first \(c_B\),
* the true \(w,w'\) lifts with first \(c_1,c_2\),
* a lift via \(\lambda F\) with first \(\alpha t+\beta e\) on F,

where all four inputs are locally Kummer. The conditions on characters are
\[
       c_B+\alpha=d-\delta L,\qquad c_1+c_2+\beta=-r_0 .
\]
A term via \(\lambda F\) can be taken on a common finite isogeny diagram, as for the elliptics. The complete sum is locally Kummer on J since it is the image of actual Kummer data. For the first two fixed prescriptions one uses the map \(\lambda\) from the first neighbor to J at length three and shortens to length two by their common-lattice condition. Explicitly on representatives the numerator after applying that map lies in \(\lambda T_J\), so the same local cobounding point supplies the shorter Kummer lift. This argument also keeps the representative of the first cocycle fixed.

The change has no h or \(b^*\) lower coordinate. Indeed in \(T_J/\lambda^2 T_J\) the upper t term contributes \(B\alpha\), the lower t term only \(\lambda b\), and all lower first-neighbor e terms contribute only \(\lambda z\). The residual displacement from the e terms is read by subtracting \(\lambda e_1\) from \(\lambda e,\lambda e_2\). Since \(e-e_1=-y\bmod Q\) and \(e_2-e_1=y\bmod Q\),
\[
                        U_y=c_2-\beta.
\]
In particular \(U_y-r_0=c_1-c_2\) in characteristic three.

