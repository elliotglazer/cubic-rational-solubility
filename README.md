# Deciding whether a cubic has a rational zero

**Research snapshot, 22 December 2026. The full problem remains open in this work.** The target is an algorithm that takes one polynomial of total degree at most three over $\mathbb Q$, in any finite number of variables, and decides whether it has a rational zero. Equivalently, we seek a computable bound for the height of a smallest solution whenever one exists. Nothing here justifies declaring a cubic insoluble because a point search ran out of time.

**Start with [the 12-page reduction](output/pdf/cubic-cyclic-covers-draft-B.pdf)** and [the open cases](OPEN.md). The [587-page working compilation](output/pdf/cubic-solubility-working-2026-12-22.pdf) contains the longest argument and the subsequent case analyses. Use the [source and notebook index](INDEX.md) to find individual calculations.

## Cubic surface cases

**23 December 2026.** Green indicates a draft argument for the stated case. The proofs still need independent verification. The [full case ledger](continuation/C30/result.md) lists the assumptions for each case.

The numbers describe the [decomposition of the abelian fivefold](paper/partition.tex) associated with the cubic surface. The first number gives the dimension of the factor containing the distinguished one-dimensional tangent eigenspace. This distinguishes $3+2$ from $2+3$. The last row covers all geometrically cyclic surfaces.

| Case | Status |
| --- | --- |
| **5** — irreducible | 🟢 Conditional proof drafted |
| **4+1** | 🟢 Conditional proof drafted |
| **3+2** — distinct, separately preserved elliptic factors | 🟢 Conditional proof drafted |
| **3+2** — exchanged or repeated factors | 🔴 Partially resolved |
| **2+3** | 🟡 Many subcases resolved conditionally |
| **1+4** — noncyclic | 🟢 Geometric argument drafted |
| **Geometrically cyclic surfaces** | 🔴 Partially resolved |

See the [remaining obstacles](continuation/README.md#cubic-surface-cases) and the [conditional result for surfaces with symmetry](continuation/README.md#conditional-coverage-for-surfaces-with-symmetry).

## The idea

For a smooth cubic surface $X$ given by $F(x)=0$, vary the cubic threefold $F(x)=t z^3$. The surface of lines on that threefold has an Albanese torsor. If that torsor has a rational point, the proposed argument gives a zero-cycle of degree 20 on the surface of lines. At least one closed point then has degree prime to three. Its line meets $X$, and the argument invokes [Alexeev and Schreieder](https://arxiv.org/pdf/2609.15930v3) to descend solubility. See [the geometric argument](paper/mastergeo.tex).

This turns the hard arithmetic step into finding a **single twist** on which a specified class is a Kummer class. Choosing a different twist for each constituent, or for each depth of the lifting argument, would leave a gap. The drafts use Selmer groups and Cassels–Tate pairings to address this. They treat the relevant finiteness assertions for Tate–Shafarevich groups as explicit inputs. The [strategy](paper/masterplan.tex) and [case split](paper/partition.tex) explain the scope.

## Reading order

| Draft | Pages | What to look for |
| --- | ---: | --- |
| [A](output/pdf/cubic-rational-points-draft-A.pdf) | 98 | **Superseded research draft.** Draft B replaced the marked-section and Prym approach for the full line group. The [TeX archive](output/pdf/cubic-rational-points-draft-A-tex.zip) is retained for comparison. |
| [B](output/pdf/cubic-cyclic-covers-draft-B.pdf) | 12 | Cyclic covers, the large line groups and the conditional [reduction from affine cubics](paper/decision.tex). |
| [C](output/pdf/cubic-three-torsion-draft-C.pdf) | 17 | A finite irreducibility test on the three-torsion of the cover. |
| [D](output/pdf/cubic-selmer-draft-D.pdf) | 75 | Proposed proof when the Galois action generates the full matrix algebra on the rational 3-adic module over the local Eisenstein field. |
| [Working compilation](output/pdf/cubic-solubility-working-2026-12-22.pdf) | 587 | The argument in D together with extensions to decomposable fivefolds and unresolved cases. |

These research drafts were developed with OpenAI agents. The mathematical claims still need independent checking. The notes include earlier versions, negative tests and competing approaches. A heading such as “complete” in a notebook refers to the argument being pursued there. The [reading log](checks/reading-log.md) records intermediate assessments.

## How to reproduce this copy

From `paper/`, run `pdflatex -no-shell-escape -halt-on-error snapshot.tex` three times. The [wrapper](paper/snapshot.tex) adjusts contents spacing and a PDF bookmark for [extended.tex](paper/extended.tex). The four earlier PDFs have matching source ZIPs in [output/pdf](output/pdf). Their entry points are `main.tex`, `fano.tex`, `general.tex` and `master.tex`, respectively.

[Checks](checks) and [notes](notes) contain the original finite calculations and exploratory scripts. They have different purposes and assumptions. Check the accompanying note before using a result. From this directory, `sha256sum -c SHA256SUMS` verifies the saved files. Those hashes establish file integrity only.
