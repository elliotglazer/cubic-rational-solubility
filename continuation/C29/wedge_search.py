"""Exploratory search for other Steinberg products. The variables b and psi are candidate expressions only."""
from stein import *
rows={}
def ins(v,w):
    while v:
        i=min(v)
        if i not in rows:
            rows[i]=(mul(v[i],v),mul(v[i],w))
            return {},{}
        v,w=sub(v,mul(v[i],rows[i][0])),sub(w,mul(v[i],rows[i][1]))
    return v,w
def circuit(x,y,z,key):
    ins(wedge(sub(x,y),sub(z,y)),e(key))
for t in [a,p,q,l]+C+S+D+E: ins(wedge(rel,t),e('R'+str(t)))
ins(wedge(l,a),e('la'))
for i in range(3):
    for h,x,y in [(C,q,{}),(S,p,{}),(D,q,p),(E,add(q,p),{})]:
        circuit(x,add(mul(i,a),y),h[i],str(h[i]))
        j=(i+1)%3
        # difference of parallel affine terms = ζ^i(1−ζ)y, [1−ζ]=[λ]−a? λ=ζ−ζ²=ζ(1−ζ)
        circuit(h[i],h[j],add(mul(i-1,a),l,y),'d'+str(h[i]))
        j=(i-1)%3
        circuit(h[i],h[j],add(mul(i+1,a),l,y),'dneg'+str(h[i]))
    for j in range(3):
        k=(i-j)%3
        circuit(C[i],add(S[j],mul(k,a)),D[k],'cd'+str(i)+str(j))
        k=(i+j)%3
        # s C_i−ζ^i S_j=us−ζ^(i+j)
        circuit(add(p,C[i]),add(S[j],mul(i,a)),E[k],'ce'+str(i)+str(j))
print('rank',len(rows))
def rem(v):
    w={}
    while v:
        i=min(v)
        if i in rows:v=sub(v,mul(v[i],rows[i][0]))
        else:w[i]=v.pop(i)
    return w
def combos():
    for i in range(3):
        bt=add(beta,mul(i,a))
        print(i,'alpha-beta',len(rem(wedge(alpha,bt))),'rho-beta',len(rem(wedge(rho,bt))))
        for j in range(3):
            ps=add(psi,mul(j,l))
            print(' ',j,'bp',len(rem(wedge(bt,ps))),'ap',len(rem(wedge(alpha,ps))))
combos()
T,U=[[e(ch+str(i)) for i in range(3)] for ch in 'TU']
for x,H,J in [(p,S,T),(q,C,U)]:
    for i in range(3):
        circuit(x,mul(i,a),J[i],f'n{i}'+str(x))
        j=(i+1)%3
        circuit(J[i],J[j],add(mul(i-1,a),l),f'n{i}d'+str(x))
        for j in range(3):
            # ζ^j + ζ^i = -ζ^(-i-j) if distinct, 2ζ^i else
            circuit(H[i],J[j],mul(-i-j,a) if i!=j else add(e('2'),mul(i,a)),f'n{i}{j}'+str(x))
for i in range(3):
    ins(wedge(T[i],rel),e(f'RT{i}'))
    ins(wedge(U[i],rel),e(f'RU{i}'))
    for j in range(3):
        k=2*(j-i)%3
        circuit(add(p,D[i]),E[j],add(mul(i,a),T[k],S[k]),f'det{i}{j}1')
        k=2*(i+j)%3
        # u D_i+ζ^i E_j=u²−ζ^(i+j)
        circuit(add(q,D[i]),add(mul(i,a),E[j]),add(U[k],C[k]),f'det{i}{j}2')
ins(wedge(e('2'),rel),e('R2'))
ins(wedge(e('2'),l),e('2l'))
print('extended rank',len(rows))
combos()
forms=dict(A=alpha,B=add(beta,a),P=rho,b=b,Y=psi,L=l,a=a)
for x,y in combinations(forms,2):
    r,s=ins(wedge(forms[x],forms[y]),e(x+y))
    ks={k:v for k,v in s.items() if len(k)==2 and k[0] in forms and k[1] in forms}
    if ks: print('new relation',ks)
