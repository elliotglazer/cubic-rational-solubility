# A missing term in the two-site movement argument

C23 review, 22 December 2026. The original two-site argument in [the Grassmann calculation](../C16/grassmann.md) needs the additional check described here. The relevant steps are on lines 72, 96 and 98.

For a relaxed additive test $a$ and an odd test $c$, reciprocity gives
$$
0=\sum_{v\ {\rm old}}\operatorname{inv}_v(a_v\cup c_v)
       +\operatorname{inv}_1(a_1\cup c_1)+\operatorname{inv}_2(a_2\cup c_2).
$$
Here the two fresh terms are opposite evaluations of $F(a)$ times their respective residues in the chosen normalization. A nonzero $F(a)$ forces equality of those residues only after canceling the old sum.

The allowed $c$ annihilates the specified $d$ at split old places. A general relaxed $a$ need not be a multiple of $d$ there. The corresponding test on $D$ requires an additive class in the allowed old $z$ space. Subtracting a global primitive $P_D$ makes the difference $P-P_D$ an ordinary character, but it leaves the same need to check the old local sum. This is an undischarged hypothesis in the proof. It does not show that the geometric conclusion is false.

## Replacement under review at 11:58 UTC

The proposed [replacement proof](../C16/c16move.tex) now uses $A_0\subset H\subset V$ and requires $\Phi$ to be nonzero on $H\cap M$. For its $D$ test one can choose $a$ in that same intersection, so the old terms vanish by local orthogonality. The provisional lift puts no graph requirement on its second coordinate at either new site. Pairing with it kills the first new residue of $Q_*$. Subtracting the projected torsion test kills the first new residue of $P$. Two commutators then vary the final obstruction on the remaining residue pair while fixing the tests. This avoids the false assertion that the two $P$ residues must coincide.

The pivot corollary requires $H_*+M=U$ and $\dim H+\dim M-\dim U>\dim A_0$. In the only delicate case $I=H\cap M=H_*\cap M$, pick $i$ in $I$ outside $A_0$. Given $x\in H$ to be replaced, lift its image modulo $M$ to $x_*\in H_*$. Then $x_*-x$ lies in $M\cap V$ and outside $H$. Trade $i$ for this difference, then restore $i$ while retaining $x_*$. Both cuts now meet the restriction.

See [the independent review and countermodel](../C23/wild-audit.md), [finite output](../C23/wild-check.txt) and [the proposed dimension argument](../C24/c24dim.tex). The replacement has passed the first reading of the reviewer who identified the gap. These checks do not by themselves establish all the local inputs, the final ordered norm construction, or the claimed geometric implication.
