# Additive wild Hesse branch

The [all-valuation supplement](additive.tex#L89) now treats the remaining rational parameters. Start with [the hypotheses and conclusion](additive.tex#L66), then see [the order of choices](additive.tex#L4490) and [the prime assertion](additive.tex#L4588). The supplement uses the entire valuation-two manuscript, including its conventions and geometric descent. The latest [review and builds](../review/wild-builds.md) distinguish the fields permitted in the two statements.

## Valuation two

The source to review is [wild.tex](wild.tex), which builds to 54 pages. It is a self-contained TeX file once assembled. This version has repository SHA-256 prefix 204f120fb5a8 and refers to cubic-solubility snapshot 8983a79. The theorem applies to an everywhere locally soluble smooth cubic surface over the rationals with the displayed Hesse form over the cyclotomic quadratic field and $v_3(a)=2$. It constructs a single final scalar twist over a field of degree prime to six, and a Kummer lift of the line class. For $D=9z^3$ the displayed point on the Hesse surface gives a separate shortcut to rational solubility.

## Inputs and scope

The two arithmetic inputs are the trace-zero specialization of the prime-ideal product assertion in §10 and finiteness of the three-primary Shafarevich–Tate group of the final polarized fivefold over the quadratic extension. The latter implies the signed finiteness used in §11 by restriction and isogeny. The statement quantifies over all possible terminal fields and scalars to avoid presupposing which one the construction will select. In addition the proof uses the cited Fano, duality, Torelli and closed-point descent results. It requires no assumed elliptic points, no assumed marked axes, no density of specializations, and no excluded smooth parameters of this valuation.

Reduction of a general cubic to the indicated parameter and proof of the finiteness hypothesis lie outside this draft. The proposed [analytic supplement](norm-supplement.tex) is now incorporated in Appendix A of the all-valuation paper. The companion files here are independent checks or source fragments. The integrated TeX takes precedence over preliminary research notes.

## Reading and construction order

1. §§1–2 (c09intro.tex) state the theorem and specify the two lattices, projections, residual characters, twists and Kummer conventions.
2. §3 (C16/c16geometry.tex) constructs the marked 27 lines and the three norm-three axes, including the degree-nine map and its integral lift on the actual pencil. §4 (c09descent.tex) identifies the elliptic and genus-two models, computes the constant in the character by the compact-type degeneration at 7 and verifies the common twist and rational descent.
3. §5 (c09local.tex) provides the two wild references, the marked odd completion and a single usable toric direction. Choose the field, signature and old local profiles using §8 (C24/c24dim.tex) before invoking §6.
4. §6 (c09first.tex) constructs one global two-layer class, preserving the old prescriptions. §7 (C16/c16move.tex) moves the scalar spaces while retaining the class above. The two possible exceptional residues require both the old reciprocity contributions and the common pivot. §8 checks the dimensions, the movement hypotheses and the needed Kummer exclusion.
5. §9 (C16/c16row.tex) arranges the primary ranks and the projected third coefficient. Fix all data of §11 before applying the prime input of §10. §10 (c09norm.tex) produces an actual elliptic point on the ordered norm, with the prescribed three digits on the repeated axis and the required two-layer and primary data. The stronger correction of C22 is unnecessary for this local profile.
6. §11 (C16/c16end.tex) proves the terminal Kummer assertion from opposite primary tests and the finite pairing. §12 (c09finish.tex) trivializes the Albanese torsor and returns to the cubic.

## Checks and further review

Run the following from this directory with Python 3 and Tectonic. The assembly check reads the current C16 and C24 sibling sources. The distributed wild.tex compiles on its own.

    python3 geometry_check.py
    python3 checks.py
    python3 assemble.py
    tectonic --untrusted --keep-logs wild.tex
    tectonic --untrusted --keep-logs norm-supplement.tex

The finite test outputs are [geometry_check.txt](geometry_check.txt) and [checks.txt](checks.txt). Exact rational arithmetic tests include the discriminants, two Cardano classes, degree-nine identity and differential, three direct examples and the two CM orientations at seven. Further checks cover the affine tensor calculation, a soluble example with a positive tame residue, the degree-27 local filler and the one-direction residue calculation. They check individual computations. They cannot certify the geometric, duality, or analytic arguments.

The next independent review should check the passage from the fiber to the integral third axis (§3), the orientation at seven and rational descent (§4), the pivot and old pairing terms (§7), and the order of the frozen tests at the final norm (§§10–11). The earlier C22 and C23 reviews of the arithmetic refer to earlier section numbers. C22 and C03 also checked the geometric construction. The optional geometric-checks.md gives a separate calculation of the projective automorphisms.
