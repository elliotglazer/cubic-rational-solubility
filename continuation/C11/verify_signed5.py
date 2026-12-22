from verify_branch import rest
from verify_seven import main as check7
from five_rows import rows
assert rest==rows()
rem=check7(rest)
from verify_finish import finish
finish(rem)
print('all geometrically branched degree-five systems checked')
