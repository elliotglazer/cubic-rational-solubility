from sift import divisors,remove,surviving
def extra(ab):
    A,B=ab
    return all(p==3 or p%9 in [1,8] or v%3==0 for p,v in divisors(abs(A))) and (B%3==0 or B%9==1)
if __name__=='__main__':
    import sys
    H=int(sys.argv[1])
    pairs=sorted((t for t in surviving(H) if extra(t[0])),key=lambda w:max(map(abs,w[0])))
    print(len(pairs),sum(y%3==0 for (x,y),_,_ in pairs))
    for ab,n,m in pairs[:40]:
        print(ab,n,m,list(divisors(abs(ab[0]))),list(divisors(ab[1])))
