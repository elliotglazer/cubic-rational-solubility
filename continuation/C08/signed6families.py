import signed6low as lo
import signed6one as so
import signed6exact as se
from collections import Counter
import signed6disc as sd
def families():
    case={}
    for k,idx,l,P,bound in lo.data(6):
        if k<6 or not bound or bound==1:continue
        if idx in (52,60,449,450,451,460,461,462) and idx not in case:case[idx]=l,P
    return case
def display():
    se.start()
    for idx,(l,P) in families().items():
        m=lo.solve(l,P)
        print(idx,l,P,len(m))
        for i,(a,b) in enumerate(m):
            print('ab',i,dict(a),dict(b))
        for i,x in enumerate(m):
            for j,y in enumerate(m):
                if i>j:continue
                print('M',i,j,lo.norm(l,P,x,y))
if __name__=='__main__':display()
