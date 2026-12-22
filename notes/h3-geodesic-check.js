// Verify the two projective-connection calculations of h3-geodesic.md.
// Plain ECMAScript, node h3-geodesic-check.js. No imports, packages, network or file writes.
'use strict';
// Part I. Construct potential dual Jacobian-reduction coefficients by interpolation.
const Fmat=(p)=>{
const I=new Int32Array(p);I[1]=1;for(let i=2;i<p;i++)I[i]=p-Math.floor(p/i)*I[p%i]%p
const mod=q=>((q%p)+p)%p, inv=q=>I[mod(q)]
const D=[1,8,64,512], Monos=n=>{let R=[];for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)for(let k=0;k<=n-i-j;k++)R.push(i+8*j+64*k+512*(n-i-j-k));return R}
const C=Monos(3),W=Monos(4),Q=Monos(6)
const Ci=C.reduce((m,v,i)=>(m[v]=i,m),{}),Qi=Q.reduce((m,v,i)=>(m[v]=i,m),{})
const der=(m,i)=>(m/D[i])&7
const T=Array.from({length:4},(_,i)=>W.map(w=>[C.map(m=>Qi[w+m-D[i]]),der(w,i),Ci[w-D[i]]]))
const S=Array.from({length:4},(_,i)=>D.map(w=>C.map(m=>Ci[w+m-D[i]])))
const F=(A,B,C)=>{let r=new Int32Array(20),L=[A,B,C];r[Ci[3]]=1;r[Ci[8+64+512]]=12
for(let i=0;i<3;i++){let e=D[i+1],j=(i+1)%3,k=(i+2)%3;
 r[Ci[2*e+1]]=mod(-3);r[Ci[1+D[j+1]+D[k+1]]]=mod(-3*L[i])
 for(let d=0;d<3;d++)r[Ci[e+2*D[d+1]]]=mod(3*L[i])
 r[Ci[3*e]]=mod(L[j]*L[k]-L[i])}
 return r}
const sub=(a,b)=>a.map((x,i)=>mod(x-b[i]))
const add=(a,b)=>a.map((x,i)=>mod(x+b[i]))
const delta=(d,a,n=1)=>a.map((x,i)=>mod(x+(i===d?n:0)))
const solve=(m,n,r)=>{
 let a=m.length,t=0;for(let j=0;j<n;j++){
 let k=t;while(k<a&&!m[k][j])k++
 if(k===a)return null
 let v=m[k];m[k]=m[t];m[t]=v;
 let z=inv(v[j]);for(let i=j;i<n+r;i++)v[i]=v[i]*z%p
 for(let s=t+1;s<a;s++){let w=m[s],b=w[j];if(b){for(let i=j+1;i<n+r;i++)w[i]=(w[i]+(p-b)*v[i])%p;w[j]=0}}
 t++}
 for(let i=0;i<r;i++)for(let s=n;s<a;s++)if(m[s][i+n])throw Error("inconsistent system")
 let out=Array.from({length:r},()=>new Int32Array(n))
 for(let j=n-1;j>=0;j--)for(let i=0;i<r;i++){
 let v=m[j],q=v[n+i];for(let k=j+1;k<n;k++)q-=v[k]*out[i][k];out[i][j]=mod(q)}
 return out}
const dot=(a,b)=>{let t=0;for(let i=0;i<a.length;i++)t+=a[i]*b[i];return mod(t)}
const evalF=h=>{
 let f=F(...h),fl=h.map((_,i)=>sub(F(...delta(i,h)),f))
 let arr=[],dF=[]
 for(let i=0;i<4;i++){let d=f.map((x,j)=>x*der(C[j],i)%p);dF.push(d)
 for(let s of S[i]){let v=new Int32Array(24);for(let j=0;j<20;j++)if(d[j])v[s[j]]=d[j];arr.push(v)}}
 for(let i=0;i<3;i++){let v=new Int32Array(24);v.set(fl[i]);v[20+i]=1;arr.push(v)}
 let l; for(let j=5;j<6&&!l;j++){let v=new Int32Array(24);v[j]=1;v[23]=1;l=solve(arr.map(x=>x.slice()).concat([v]),20,4)}
 if(!l)return null
 arr=[]
 for(let i=0;i<4;i++){let d=dF[i];for(let [s,r,j0] of T[i]){let v=new Int32Array(88);for(let j=0;j<20;j++)if(d[j])v[s[j]]=d[j]
 if(r)for(let j=0;j<4;j++)v[84+j]=r*l[j][j0]%p;arr.push(v)}}
 let u=solve(arr,84,4);if(!u)return null
 return {l,u,f,fl}}
return {S,T,W,D,der,evalF,Ci,C,Q,Qi,inv,mod,solve}}
;
const interpolate=(p=1000003,n=8,shift=11)=>{
 let G=Fmat(p), {mod,inv,solve,evalF}=G
 let D=n**3,H=Array.from({length:4*104},()=>new Int32Array(D))
 let X=Array.from({length:n},(_,i)=>i+shift),V=X.map((x,i)=>{let y=1,a=[];
 for(let s=0;s<n;s++){a.push(y);y=mod(y*x)}
 return a.concat(Array.from({length:n},(_,s)=>+(s===i)))})
 let M=solve(V,n,n)
 for(let d=0;d<D;d++){
 let x=X[d%n],y=X[Math.floor(d/n)%n],z=X[Math.floor(d/n/n)]
 let f=evalF([x,y,z]);if(!f)throw Error("bad pos "+d)
 let nn=mod(x*x+y*y+z*z-x*y*z-4),a=mod(mod(mod(nn*nn)*(x*x-4))*(y*y-4));a=mod(a*(z*z-4))
 for(let q=0;q<4;q++){
 let r=f.l[q],b=f.u[q],s=q===3?nn:a
 for(let i=0;i<20;i++)H[q*104+i][d]=mod(r[i]*s)
 for(let i=0;i<84;i++)H[q*104+20+i][d]=mod(b[i]*s)}
 }
 for(let d of [1,n,n*n])for(let v of H){let g=new Int32Array(D)
 for(let i=0;i<D;i++)if(Math.floor(i/d)%n===0)for(let j=0;j<n;j++)for(let k=0;k<n;k++)g[i+j*d]=(g[i+j*d]+M[k][j]*v[i+k*d])%p
 v.set(g)}
 return H.map(x=>Array.from(x).map((v,i)=>[v,i%n,Math.floor(i/n)%n,Math.floor(i/n/n)]).filter(r=>r[0]))};
// The modular coefficients are only a means of supplying candidate polynomials.
// Test every required equation over the integers including the closed formula for Gamma.
const certify=(h)=>{
 let G=Fmat(1000003),{C,Ci,Q,Qi,S,T,W,D,der}=G
 let add=(...x)=>{let z={};for(let p of x)for(let j in p){z[j]=(z[j]||0)+p[j];if(!z[j])delete z[j]}return z}
 let sc=(k,p)=>{if(!k)return {};let z={};for(let i in p)z[i]=k*p[i];return z}
 let mul=(...x)=>x.reduce((a,b)=>{let c={};for(let i in a)for(let j in b){let k=+i + +j;if(((i&15)+(j&15)>=16)||(((i>>4)&15)+((j>>4)&15)>=16))throw Error("degree cap");let q=(c[k]||0)+a[i]*b[j]; if(!Number.isSafeInteger(q)||!Number.isSafeInteger(a[i]*b[j]))throw Error('overflow');if(q)c[k]=q;else delete c[k]}return c},{0:1})
 let c=x=>x?{0:x}:{},e=[1,16,256],Y=e.map(a=>({[a]:1}))
 let delta=add(...Y.map(t=>mul(t,t)),sc(-1,mul(...Y)),c(-4)),nu=mul(delta,delta,...Y.map(t=>add(mul(t,t),c(-4))))
 let f=C.map(()=>({}));f[Ci[3]]=c(1);f[Ci[8+64+512]]=c(12)
 for(let i=0;i<3;i++){
 let v=D[i+1],j=(i+1)%3,k=(i+2)%3;
 f[Ci[2*v+1]]=c(-3);f[Ci[1+D[j+1]+D[k+1]]]=sc(-3,Y[i])
 for(let d=0;d<3;d++)f[Ci[v+2*D[d+1]]]=sc(3,Y[i])
 f[Ci[3*v]]=add(mul(Y[j],Y[k]),sc(-1,Y[i]))}
 let df=(p,i)=>Object.fromEntries(Object.entries(p).filter(([k])=>Math.floor(k/e[i])%16).map(([k,v])=>[k-e[i],v*(Math.floor(k/e[i])%16)]))
 let fl=Y.map((t,i)=>f.map(p=>df(p,i))),dot=(p,q)=>add(...p.map((t,i)=>mul(t,q[i])))
 let check=(p,k)=>{if(Object.keys(p).length)throw Error(k+":"+JSON.stringify(p).slice(0,300))}
 let all=[]
 for(let k=0;k<4;k++){
 let mat=h.slice(k*104,(k+1)*104).map(p=>Object.fromEntries(p.map(([x,a,b,c])=>[a+b*16+c*256,(x*6+500001)%1000003-500001])))
 let l=mat.slice(0,20),u=mat.slice(20)
 for(let i=0;i<4;i++){
 let d=f.map((p,t)=>sc(der(C[t],i),p))
 for(let s of S[i])check(dot(d,s.map(j=>l[j])),"L"+[k,i])
 for(let [s,r,j] of T[i])check(add(dot(d,s.map(t=>u[t])),sc(-r,l[j])),"U"+[k,i])}
 for(let i=0;i<3;i++)check(add(dot(l,fl[i]),sc(-6*(i===k),nu)),"FL"+[k,i])
 check(add(l[5],sc(-6*(k===3),delta)),"l5")
 let conn=[]
 for(let i=0;i<3;i++)for(let j=i;j<3;j++){
 let p=dot(l,fl[i].map(x=>df(x,j)))
 let t=add(...fl[i].flatMap((x,a)=>fl[j].map((y,b)=>mul(x,y,u[Qi[C[a]+C[b]]]))))
 let v=add(p,sc(-1,t))
 if(k===3)check(v,"conn")
 if(k<3){
 let X=Y[k],A=Y[(k+1)%3],B=Y[(k+2)%3],Z=add(mul(X,X),c(-4))
 let R,V
 if(i===j&&i===k){
   R=sc(-1,add(sc(11,mul(X,X,X)),sc(-8,mul(X,X,A,B)),sc(5,mul(X,A,A)),sc(5,mul(X,B,B)),sc(-44,X),sc(12,mul(A,B))))
   V=Z
 }else if(i===j){
   R=sc(-1,mul(Z,add(sc(2,X),sc(-1,mul(A,B)))))
   V=add(mul(Y[i],Y[i]),c(-4))
 }else if(i===k||j===k){
   R=sc(2,add(mul(X,Y[3-i-j]),sc(-2,Y[i===k?j:i])))
   V=c(1)
 }else{
   R=sc(-1,Z)
   V=c(1)
 }
 check(add(mul(delta,V,v),sc(-2,mul(R,nu))),"Gamma "+[k,i,j])}
 conn.push(v)}
 all.push(conn)}
 return {all,nu,delta}
};
certify(interpolate());
// Part II. Exact pullback calculation using integer jets modulo the three-root polynomial.
const pullback=(w,J,r)=>{
 const mul=(A,B)=>[A[0]*B[0],A[1]*B[0]+A[0]*B[1],A[2]*B[0]+2n*A[1]*B[1]+A[0]*B[2]]
 const m=(...u)=>u.reduce((a,b)=>mul(a,Array.isArray(b)?b:[b,0n,0n]),[1n,0n,0n])
 let l=[w-1n,1n,0n],q=[2n*w+1n,2n,0n],p=[w+2n,1n,0n],W=[w,1n,0n],s=[w+1n,1n,0n]
 let [N,Np,Npp]=m(-1n,l,l,q,q,p,p),[D,Dp,Dpp]=m(27n,W,W,s,s),A=Np*D-N*Dp,Ap=Npp*D-N*Dpp
 let L=6n*(N-D)*(J-1n)*J*(J*N-D),
 B=J*(J*N-D)*(5n*J*(J*N-D)+(5n*N+D+(7n*D-13n*N)*J)*r)+(N-D)*(((8n*J*J-7n*J)*N-5n*J*D+4n*D)*r*r+2n*(N-D)*r*r*r)
 let dw=D*N,ddw=(Dp*N+D*Np)*dw,dJ=(r-J)*A,ddJL=(A*B-dJ*L)*A+(r-J)*Ap*dw*L
 if(A===0n)throw Error("A")
 const jt=(v)=>[v[0],v[1]*dw,(v[2]*dw**2n+v[1]*ddw)*L],weighted=(j,k)=>[j[0]+k[0]*J,j[1]+k[1]*J+k[0]*dJ,j[2]+k[2]*J+2n*k[1]*dJ*L+k[0]*ddJL]
 let [S,Sp,Spp]=weighted(jt(m(3n,W,W)),jt(m(l,l,q))),[P,Pp,Ppp]=weighted(jt(m(3n,W,W,W,W)),jt(m(l,l,W,W,W,p))),[T,Tp,Tpp]=jt(m(W,W,W,W,W,W))
 let H=w*w+w+1n,U=(J-1n)*(w-1n)**4n*H,Y=(1n-J)*(w*w-1n)**3n,C=(D/w)*N
 const add=(...a)=>a.reduce((s,z)=>Array.isArray(z)?s.map((t,i)=>t+z[i]):[s[0]+z,s[1],s[2]],[0n,0n,0n])
 const sc=(a,u)=>[a*u[0],a*u[1],a*u[2]]
 function times(a,b){
 if(!Array.isArray(a))return sc(a,b)
 if(!Array.isArray(b))return sc(b,a)
 let r=a[2]*b[2],t=a[2]*b[1]+a[1]*b[2]+S*r
 return [a[0]*b[0]+T*t,a[1]*b[0]+a[0]*b[1]+T*r-P*t,a[2]*b[0]+a[1]*b[1]+a[0]*b[2]-P*r+S*t]}
 const M=(...a)=>a.reduce(times,[1n,0n,0n]),tr=a=>3n*a[0]+S*a[1]+(S*S-2n*P)*a[2],
 adj=a=>{let r=tr(a),aa=M(a,a);return add(aa,sc(-r,a),(r*r-tr(aa))/2n)}
 let x=[0n,1n,0n],xm=add(x,-1n),xp=add(x,1n),b=[P,-2n*S,3n],K=M(2n,x,b),
 n=[Tp,-Pp,Sp],n1=[Tpp,-Ppp,Spp],nx=[-Pp,2n*Sp,0n],K1=[0n,2n*Pp,-4n*Sp],Kx=[2n*P,-8n*S,18n]
 let sig=add(M(2n*w**3n,add(M(x,x),-1n)),M(-1n,x,xm,adj(xp))),K0=adj(K),n0=adj(n)
 let a=add(M(add(M(n1,b),M(L,nx,n)),K),M(-L,n,add(M(K1,b),M(Kx,n))))
 let V=add(M(3n*U,x,xm,K0,a),M(L,b,xm,sig,add(M(K0,add(M(6n*C,n,K),M(-9n*C*C,K,K))),M(2n,K,K,n0))),M(-2n*L*U,x,xp,b,K0,n,n),M(-2n*L*Y,x,xm,b,K,K,n0))
 // n²-(3CK−n)²=6CKn−9C²K².
 let Z=M(3n*L*U,x,xm,b,K,K0,n)
 return [V,Z,V[0]*Z[1]===V[1]*Z[0]&&V[0]*Z[2]===V[2]*Z[0]&&V[2]*Z[1]===V[1]*Z[2]]
};
for(let w=2n;w<=202n;w++)for(let j=2n;j<=72n;j++)for(let k=0n;k<6n;k++)
 if(!pullback(w,j,k)[2])throw Error('failed at '+[w,j,k]);
console.log('Passed exact dual Jacobian reduction and 85626 integral connection evaluations.');