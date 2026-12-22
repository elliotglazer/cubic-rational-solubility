"""Small prime check for the single-tame-prime test in height-split.md."""
from height_full import shape, prime_table
from wild_central import reversed_weight, weighted9
for exponent in (5,7):
    for p in prime_table(30000):
        if p%9!=1 or not shape(p,exponent):continue
        reverse=reversed_weight(p)
        forward=weighted9(p) if reverse==0 else None
        print(exponent,p,reverse,forward)
        if reverse==forward==0:break
    else:raise AssertionError("no survivor below 30000")
