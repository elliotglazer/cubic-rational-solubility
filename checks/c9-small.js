/*
Enumeration for the order-nine reduction argument, q = 2,5.
The three plane sections x_i=0 are conjugate products of three lines.
Write A=F_(q^3), C=F_(q^2), B=A[s]/(s^3-ls-n), D=A⊗C.
Inputs and outputs use base q digits, least significant first.
*/
"use strict";
function enumerate(q) {
 const Q=q**3, T=q*q;
 const assert = (b)=>{if(!b) throw Error("identity failed");};
 const arr=(n,f)=>Array.from({length:n},(_,i)=>f(i));
 // The first root-free monic depressed cubic over the indicated field.
 const cubic=(q,add,mul)=>{
  for(let l=0;l<q;l++) for(let n=1;n<q;n++)
    if(!arr(q,x=>mul(mul(x,x),x)==add(mul(l,x),n)).some(Boolean)) return [l,n];
  throw Error("No cubic");
 };
 function extend(q,l,n,add,mul){
  const digits=x=>[x%q,Math.floor(x/q)%q,Math.floor(x/(q*q))];
  const mk=(a,b,c)=>a+q*(b+q*c);
  const sum=(x,y)=>{let [a,b,c]=digits(x),[d,e,f]=digits(y);return mk(add(a,d),add(b,e),add(c,f));};
  const prod=(x,y)=>{
   let [a,b,c]=digits(x),[d,e,f]=digits(y);
   let c4=mul(c,f),c3=add(mul(c,e),mul(b,f));
   return mk(add(mul(a,d),mul(n,c3)),add(add(mul(a,e),mul(b,d)),add(mul(l,c3),mul(n,c4))),
    add(add(mul(a,f),mul(c,d)),add(mul(b,e),mul(l,c4))));
  };
  return [sum,prod];
 }

 const ps=(x,y)=>(x+y)%q,pm=(x,y)=>x*y%q;
 const [l,n]=cubic(q,ps,pm);
 const [as0,am0]=extend(q,l,n,ps,pm);
 const tab=(N,f)=>arr(N,x=>arr(N,y=>f(x,y)));
 const S=tab(Q,as0),M=tab(Q,am0);
 const plus=(x,y)=>S[x][y],times=(x,y)=>M[x][y];
 const [l3,n3]=cubic(Q,plus,times);
 const [add,mul]=extend(Q,l3,n3,plus,times);
 function pow(m,x,b){let r=1; for(;b>0;b>>=1,x=m(x,x)) if(b&1) r=m(r,x);return r;}
 const dbl=(q,add,mul)=>{
  const sum=(x,y)=>add(x%q,y%q)+q*add(Math.floor(x/q),Math.floor(y/q));
  const product=(x,y)=>{
   let a=x%q,b=(x-a)/q,c=y%q,d=(y-c)/q;
   let neg=mul(mul(b,d),q0-1);
   return add(mul(a,c),neg)+q*add(neg,add(mul(b,c),mul(a,d)));
  };
  return [sum,product];
 };
 const q0=q;
 const [dadd,dmul]=dbl(Q,plus,times);
 const [cadd,cmul]=dbl(q,ps,pm);
 const Cadd=tab(T,cadd), Cmul=tab(T,cmul);
 const w3=arr(T,w=>cmul(cmul(w,w),w));
 const roots=arr(T,a=>w3.filter(x=>x===a).length);
 const normC=x=>{let a=x%Q,b=(x-a)/Q;assert(a<q && b<q);return a+q*b;};
 const frobD=x=>pow(dmul,x,T*T);
 const traceD=x=>{let y=frobD(x),z=frobD(y);return normC(dadd(x,dadd(y,z)));};

 const helper=x=>arr(Q,r=>traceD(dmul(x,r)));
 const points=[];
 for(let x=1;x<Q*Q;x++){
  const d0=x%Q,d1=(x-d0)/Q;
  const leading=[1,q,T].map(t=>Math.floor(d0/t)%q+q*(Math.floor(d1/t)%q)).find(Boolean);
  if(leading!=1)continue;
  const y=frobD(x),z=frobD(y),yz=dmul(y,z), y2=dmul(y,y);
  points.push([d1===0,helper(y2),helper(yz),helper(dmul(y2,y)),helper(dmul(yz,y)),helper(dmul(yz,z)),normC(dmul(x,yz))]);
 }
 assert(points.length==1+T+T*T);
 assert(points.filter(p=>p[0]).length==1+q+T);
 const out=[];
 const line=x=>[x,pow(mul,x,Q),pow(mul,x,Q*Q)];
 const sum3=f=>add(f(0),add(f(1),f(2)));
 const base=Q*Q;
 const traceS=sum3(i=>line(Q)[i]);
 assert(traceS===0);
 const ts2=sum3(i=>line(base)[i]);
 assert(ts2<Q);
 const s2=add(base,mul((q===2?1:3),ts2)); // s²−Tr(s²)/3
 const first=arr(Q,x=>add(Q,mul(s2,x))).concat([s2]);
 for(const a of first)for(const k of [1,4,7]){
  const b=pow(mul,a,q**k),p=line(a),r=line(b);
  assert(sum3(i=>p[i])===0 && sum3(i=>r[i])===0);
  const A=sum3(i=>mul(p[i],p[(i+1)%3]));
  const B=mul(mul(p[0],p[1]),p[2]);
  const C=mul(q-1,sum3(i=>mul(p[i],r[i])));
  const D=sum3(i=>mul(r[i],mul(p[(i+1)%3],p[(i+2)%3])));

  const E=sum3(i=>mul(p[i],mul(r[(i+1)%3],r[(i+2)%3])));
  assert([A,B,C,D,E].every(t=>t<Q));
  const n1=arr(q,()=>0),n2=arr(q,()=>0),nY=arr(q,()=>roots[1]);
  for(const [rational,a1,c1,b1,d1,e1,t] of points){
   const U=Cadd[a1[A]][c1[C]], V=Cadd[b1[B]][Cadd[d1[D]][e1[E]]];
   for(let c=0;c<q;c++){
    const v=Cadd[V][Cmul[c][t]];
    for(let w=0;w<T;w++){
     const f=Cadd[Cadd[w3[w]][Cmul[U][w]]][v];
     if(f===0){
      n2[c]++;
      if(rational && w<q)n1[c]++;
     }
     nY[c]+=roots[f];
    }
   }
  }
  for(let c=0;c<q;c++)if(n1[c]===q*q+q+1 && n2[c]===T*T+T+1){
    let btrace=(nY[c]-(1+T+T*T+T**3))/(2*T);
    out.push({a,k,c,A,B,C,D,E,btrace});
  }
 }
 const Families3=new Map();

 for(const f of out){
  if(f.btrace!== (q===2?1:7))continue;
  const key=[f.A,f.B,f.C,f.D,f.E].join(".");
  if(Families3.has(key)){f.n3=Families3.get(key)[f.c];continue;}
  const cnt=arr(q,()=>0);
  const terms=arr(3,i=>[f.A,f.B,f.C,f.D,f.E].map(x=>pow(am0,x,q**i)));
  const poly=arr(Q,U=> {
    const d=arr(Q,()=>0);
    for(let w=0;w<Q;w++)d[S[M[w][M[w][w]]][M[U][w]]]++;
    return d;
  });
  function evalP(x,y,z){
    let u=0,v=0;
    const xyz=M[M[x][y]][z];
    for(let i=0;i<3;i++){
      const [A,B,C,D,E]=terms[i], yy=M[y][y],yz=M[y][z];
      u=S[u][S[M[A][yy]][M[C][yz]]];
      v=S[v][S[M[B][M[y][yy]]][S[M[D][M[y][yz]]][M[E][M[z][yz]]]]];
      [x,y,z]=[y,z,x];
    }
    for(let c=0;c<q;c++)cnt[c]+=poly[u][S[v][M[c][xyz]]];
  }
  for(let y=0;y<Q;y++)for(let z=0;z<Q;z++)evalP(1,y,z);
  for(let z=0;z<Q;z++)evalP(0,1,z);
  evalP(0,0,1);
  Families3.set(key,cnt); f.n3=cnt[f.c];
 }


 const mCu=(x,y)=>cadd(x,y);
 const dC=arr(T,x=>cmul(x,x));
 const nonsq=q===2?0:dC.findIndex((_,i)=>!dC.includes(i));
 const [a4,m4]=((q===2)? ((xx,yy)=>{
   // z²+z+ξ=0 over F4, ξ=2
   const sum=(x,y)=>mCu(x%T,y%T)+T*mCu(Math.floor(x/T),Math.floor(y/T));
   const mul=(x,y)=>{let a=x%T,b=(x-a)/T,c=y%T,d=(y-c)/T;
     return mCu(cmul(a,c),cmul(2,cmul(b,d)))+T*mCu(mCu(cmul(a,d),cmul(b,c)),cmul(b,d));};
   return [sum,mul];
 })():(()=>{
   const sum=(x,y)=>mCu(x%T,y%T)+T*mCu(Math.floor(x/T),Math.floor(y/T));
   const mul=(x,y)=>{let a=x%T,b=(x-a)/T,c=y%T,d=(y-c)/T;
     return mCu(cmul(a,c),cmul(nonsq,cmul(b,d)))+T*mCu(cmul(a,d),cmul(b,c));};
   return [sum,mul];
  })());
 const L=T*T, As=tab(L,a4), Mt=tab(L,m4);
 const P=(x,y)=>As[x][y],M4=(x,y)=>Mt[x][y];
 const w43=arr(L,w=>M4(w,M4(w,w)));
 const c3=arr(L,w=>w43.filter(x=>x===w).length);
 const roots_by=arr(L,x=>[]);
 for(let i=0;i<L;i++)roots_by[Mt[i][i]].push(i);
 const response=arr(L,U=>null);
 for(let U=0;U<L;U++){
  if(response[U])continue;
  const data=arr(L,v=>{
    let s=0,t=0;
    for(let w=0;w<L;w++){let f=P(v,P(w43[w],M4(U,w)));s+=c3[f];t+=f===0;}
    return [s,t];});

  for(let r=1;r<L;r++){
    const g=Mt[U][Mt[r][r]];
    if(!response[g]){
      response[g]=arr(L,()=>0);
      for(let v=0;v<L;v++)response[g][Mt[w43[r]][v]]=data[v];
    }
  }
 }
 const aim=q===2?1:7;
 const seen=new Set(),representatives=[];
 for(const f of out.filter(x=>x.btrace===aim)){
   let key=[f.A,f.B,f.C,f.D,f.E,f.c].join(".");
   if(seen.has(key))continue;
   representatives.push(f);
   for(let i=0;i<3;i++)for(let r=1;r<Q;r++){
      let s=pow(am0,r,q);
      const [A,B,C,D,E]=[f.A,f.B,f.C,f.D,f.E].map(x=>pow(am0,x,q**i));
      const invariants=[M[A][M[r][r]],M[B][M[r][M[r][r]]],M[C][M[r][s]],M[D][M[r][M[r][s]]],M[E][M[s][M[r][s]]],M[f.c][pow(am0,r,1+q+q*q)]];
      seen.add(invariants.join("."));
   }
 }
 const [aa,mm]=extend(L,l,n,P,M4);
 const raw=x=>x%q+L*(Math.floor(x/q)%q)+L*L*Math.floor(x/T);
 const conj=[0,1,2].map(i=>[1,L,L*L].map(x=>pow(mm,x,L**i)));
 function scale(x,u){const a=x%L,b=Math.floor(x/L)%L,c=Math.floor(x/L**2);return M4(a,u)+L*(M4(b,u)+L*M4(c,u));}
 function lin(x,co){return aa(scale(co[0],x%L),aa(scale(co[1],Math.floor(x/L)%L),scale(co[2],Math.floor(x/L**2))));}

 const tcoef=r=>[1,q,T].map(i=> {
    const u=M[r][i];
    return (3*(u%q)+2*l*Math.floor(u/T))%q;});
 const tapply=(co,x)=>P(M4(co[0],x%L),P(M4(co[1],Math.floor(x/L)%L),M4(co[2],Math.floor(x/L**2))));
 for(const f of representatives){
   f.fco=[f.A,f.B,f.C,f.D,f.E].map(tcoef);
   f.X4=0;f.Y4=3;
 }
 function evalX(x){
   let y=lin(x,conj[1]),z=lin(x,conj[2]);
   let yy=mm(y,y),yz=mm(y,z),yyy=mm(yy,y),yyz=mm(yz,y),yzz=mm(yz,z),xyz=mm(x,yz);
   assert(xyz<L);
   for(const f of representatives){
      let [A,B,C,D,E]=f.fco;
      let U=P(tapply(A,yy),tapply(C,yz)), V=P(P(tapply(B,yyy),tapply(D,yyz)),P(tapply(E,yzz),M4(f.c,xyz)));
      const [ny,nx]=response[U][V];
      f.Y4+=ny;f.X4+=nx;
   }
 }
 for(let y=0;y<L;y++)for(let z=0;z<L;z++)evalX(1+L*(y+L*z));
 for(let z=0;z<L;z++)evalX(L*(1+L*z));
 evalX(L*L);
 for(const f of representatives){f.Y4trace=(1+L+L*L+L**3-f.Y4)/(2*L);delete f.fco;}

 let freq={};
 for(const {btrace} of out)freq[btrace]=(freq[btrace]||0)+1;
 return {q,l,n,l3,n3,freq,out,representatives};
}

for (const q of [2,5]){
 const {freq,representatives}=enumerate(q);
 const p4counts={};
 for(const r of representatives)p4counts[r.Y4trace]=(p4counts[r.Y4trace]||0)+1;
 console.log({q,freq,p4counts});
}

