# Arithmetic and source checks, 22 December 2026

These 32 checks were run in the second continuation review. All returned success. They check the listed finite models, examples or source fragments. Several share arithmetic routines with their authors’ calculations. Passing these checks is separate from validating the reduction from a general surface.

In the relevant directory, use `python3 -B filename.py` for a Python file. The two compiled graph calculations are described in [C11, §§6 and 8](../C11/inert.md). For the [four TeX inserts](../C22/verify.py), Tectonic must have the base LaTeX files locally. That check verifies references against the snapshot and compiles an isolated test document with labels supplied for external statements.

| Directory | Checked targets |
|---|---|
| C06 | [local_scalar.py](../C06/local_scalar.py) |
| C07 | [hopts.py](../C07/hopts.py), [q3split.py](../C07/q3split.py) |
| C11 | [bound.py](../C11/bound.py), [constant.py](../C11/constant.py), [graph4.c](../C11/graph4.c), [graph5.c](../C11/graph5.c), [graph_height.py](../C11/graph_height.py), [transfer.py](../C11/transfer.py), [graph4.py](../C11/graph4.py) for the second part of the graph4 check |
| C12 | [digitcheck.py](../C12/digitcheck.py), [divisortest.py](../C12/divisortest.py) |
| C15 | [deep.py](../C15/deep.py) |
| C17 | [picard_checks.py](../C17/picard_checks.py) |
| C18 | [check_scalar.py](../C18/check_scalar.py), [check_support.py](../C18/check_support.py) |
| C19 | [conductor_checks.py](../C19/conductor_checks.py) |
| C20 | [check_wild.py](../C20/check_wild.py) |
| C22 | [lengths.py](../C22/lengths.py), [verify.py](../C22/verify.py) |
| C23 | [check.py](../C23/check.py) |
| C25 | [variation_check.py](../C25/variation_check.py) |
| C26 | [larger.py](../C26/larger.py), [progression.py](../C26/progression.py) |
| C27 | [deep.py](../C27/deep.py), [local9.py](../C27/local9.py), [localram.py](../C27/localram.py), [unresram.py](../C27/unresram.py), [unrestricted.py](../C27/unrestricted.py) |
| C28 | [norm.py](../C28/norm.py), [phase_check.py](../C28/phase_check.py) |
| C30 | [check_brauer.py](../C30/check_brauer.py), [check_nonradical.py](../C30/check_nonradical.py) |

Both compiled graph runs reproduced the stored transcripts, including the empty list for degree four and the four zero counts for degree five. The five C27 local transcripts also matched. The C27 deep calculation imports four routines reproduced from the companion source, so that checking it does not require executing the example in the companion file.

The crossed-product check covers 531,441 comparisons of exponents and pairs and 729 cocycle identities. It does not verify the geometric identification on a smooth surface. The C20 check at three uses finite precision. The C26 examples include exact arithmetic comparisons of cubic forms and finite-field checks of smoothness and line markings. These do not decide rational solubility.
