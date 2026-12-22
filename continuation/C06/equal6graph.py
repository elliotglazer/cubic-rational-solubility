"""Higher-precision reproduction of C08/acgraph_b.py, using only the label needed here."""
from pathlib import Path
import os,sys
sys.path.insert(0,str(Path.cwd()))
os.chdir('../C08')
sys.path.insert(0,str(Path.cwd()))
import neutral
source=Path(neutral.__file__).read_text().replace('MOD=3**21','MOD=3**29')
exec(compile(source,neutral.__file__,'exec'),vars(neutral))
import acgraph_b
acgraph_b.check(1,0)
