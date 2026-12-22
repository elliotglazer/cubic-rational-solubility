# Review record for the wild additive branch

All versions are research drafts. The first is retained for the two reviews with numbered line references. The first three rows preserve the earlier arithmetic and geometric readings. The table records historical builds. The current sources are listed below.

| Source | Pages | SHA-256 |
| --- | ---: | --- |
| [Reviewed arithmetic version](wild-39.tex) | 39 | `e8dc4157714a962ade493c3bc80de351a41c34715e09a19165fc20dfb53f5be5` |
| Successor with descent section (historical build) | 43 | `ecc876dcffce4862a60e7e2d696f1c8f695009fd3c9a3d16a273d4b5475fbd65` |
| Marking and descent (historical build) | 53 | `fc3aae9f8a7863c7d3ebb349a93aa4ce53f6c1704dbd55c22bb7a7ae45ee7643` |

The first row links to the archived source. The next two hashes identify earlier builds of the [valuation-two paper](../C09/wild.tex). The linked paper is a later revision. Appending one newline restores the authors’ reviewed files with hashes beginning `f5920eb65ee9`, `bb7b5e6eeabd` and `9c9169eeca5a`, respectively. I compiled the three complete sources locally with Tectonic, with the cache only, in untrusted mode. The final logs had neither unresolved references nor overfull boxes. The [assembly check](../C09/assemble.py) compares the fragments in the working version without rewriting the paper.

* [C22 review](../C22/wild-review.md) checks the field, signature, supports, ordering and proof assumptions. Read the comment on split tame places with vanishing $d$.
* [C23 review](../C23/wild-integrated.md) checks the old choices, simultaneous Frobenius conditions, norm and final return. The [identity tests](../C23/wild-integrated-check.py) and [replay](../C23/wild-integrated-check.txt) include 13,824 signed cochain triples.
* [C16 check](../C16/repair_check.py) and [output](../C16/repair_check.txt) concern pivots, commutators and a projected pairing. [The earlier warning](two-site.md) explains the pivot restriction.
* [C22 second reading](../C22/wild-review-2.md) treats the 53-page version, including the geometric construction and the use of three-primary finiteness. It explains its scope. [The supplementary prime argument](../C09/norm-supplement.tex) postdates this reading.

The earlier builds of the Hesse argument (53 pages), the prime supplement (7 pages) and the norm–trace pencil (24 pages) produced no compiler warnings. See [the current pencil](../C21/pencil.tex) for the later text. Running the checks and reading the arguments do not establish the finiteness hypotheses or the simultaneous-prime conjecture in the separate pencil paper.

The [independent analytic review](../C23/norm-audit.md) covers the 53-page argument and the 7-page supplement. The latter's reviewed source has SHA-256 prefix `fc94e647fa7d` and the repository copy has prefix `377274acf125`. These differ by whitespace only. The alternative [three-prime change](../C22/three-prime.tex) is a supplement. To reproduce the 56-page test build, insert the fragment before the end of the document in a copy of the 53-page paper. The main text is unchanged.

## All valuations

The following standalone sources were compiled again. The second uses the first mathematically. Both current sources passed page text, final log, reference and label checks. The frozen review copy explains line references in the audits.

| Source | Pages | Repository SHA-256 | Review SHA-256 prefix |
| --- | ---: | --- | --- |
| [Valuation two, revised](../C09/wild.tex) | 54 | `204f120fb5a87dd720e8a8ecfc911fcb4a5dd818c0691e7652059a2698be480d` | `6a19e278f649` |
| [Other valuations, current](../C09/additive.tex) | 60 | `d9a3e043675f8a897d2523ab83964eba57960685188bac2a97f059ecd530d275` | `48199967b66a` |
| [Earlier all-valuation review copy](../C09/review-272d1b.tex) | 60 | `bcedbcca75db0594094bde1ec94d02308200ba8b069ed8c7080b15bfab09811d` | `272d1b539fc7` |

For both current papers the review source has a second final newline. In the older review copy two lines (1477 and 1536) also had trailing spaces, trimmed here. Adding that newline restores the digest cited within the supplement. All numbered references with prefix V cite the revised valuation-two text.

* [Section 13 audit](../C22/supplement-review.md) explains the correction to the explanatory value of $B'$. As in the [§§12–16 review](../C18/audit-additive.md), at the earlier auxiliary sites in §15 the newly inserted class is zero. The fixed contributions must be included before tuning. The current source also distinguishes the positive-field tangent lines from their signed descent.
* [Independent review of §5 and Appendix A](../C25/c09-audit.md) identifies the precise Artin and conjugation requirements. [Twisted cochain checks](../C24/twisted_check.txt), [ordered products](../C24/ordered_check.txt), [both slopes](../C18/check_additive.txt), [negative comparison](../C16/comparison_check.txt), [profile checks](../C24/profiles_check.txt) and [extension tests](../C09/extension_checks.txt) were run separately. Those finite checks do not prove the geometric inputs or the global specialization.
* The standing finiteness in [§1](../C09/additive.tex#L89) runs over fields of degree prime to three disjoint from the composite of the line field and the cyclotomic quadratic, including even degrees. It concerns the three-primary Tate–Shafarevich group of the Fano fivefold over the cyclotomic extension of the final working field. The construction uses one terminal scalar. This scope is wider than the fields quantified in the valuation-two theorem.
