"""Check that all numbered sections assemble to the reviewed source. No writes."""
from pathlib import Path
root = Path(__file__).resolve().parent
sections = ['c09intro.tex', '../C16/c16geometry.tex', 'c09descent.tex', 'c09local.tex', 'c09first.tex', '../C16/c16move.tex', '../C24/c24dim.tex', '../C16/c16row.tex', 'c09norm.tex', '../C16/c16end.tex', 'c09finish.tex']
parts = []
for path in sections:
    s = (root / path).read_text().rstrip()
    parts.extend(["% BEGIN " + path, s, "% END " + path])
parts.append(r"\end{document}")
if "\n\n".join(parts) + "\n" != (root/"wild.tex").read_text():
    raise ValueError("The sections and combined manuscript differ.")
print("Exact agreement with wild.tex")
