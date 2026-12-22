// Obstruction to neighboring self-dual Hermitian lattices. Run with node.
// The matrix representation and root generators are as in Weyl-prime-to-three.mjs.
// Entries are in F3. Basis h,e1,e2,e3,z of R/3Lambda, column action.
const log = typeof console === 'undefined' ? text : x => console.log(JSON.stringify(x));
const assert = (v, message) => { if (!v) throw Error(message); };
const I = Array.from({length: 25}, (_, i) => +(i % 6 === 0));
function mat(entries) {
    const a = I.slice();
    for (const [ij,v] of Object.entries(entries)) a[5*(+ij[0])+(+ij[1])] = (3+v)%3;
    return a;
}
function mul(a,b) {
    const c = [];
    for (let i=0; i<5; ++i) for (let j=0; j<5; ++j)
        c.push((a[5*i]*b[j] + a[5*i+1]*b[5+j] + a[5*i+2]*b[10+j]
                + a[5*i+3]*b[15+j] + a[5*i+4]*b[20+j]) % 3);
    return c;
}
const prod = (...args) => args.reduce(mul,I);
function key(a) { let n=0; for(const v of a) n=3*n+v; return n; } // 3^25 < 2^53.
const pow = (a,n) => n===0 ? I : n===1 ? a : n%2 ? mul(a,pow(a,n-1)) : pow(mul(a,a),n/2);
function order(a) {
    let b=I;
    for(let j=1;j<=100;++j) { b=mul(a,b); if(key(b)===key(I)) return j; }
    throw Error('unexpected element order');
}
function subgroup(gens) {
    const all=[I],keys=new Set([key(I)]);
    for(const x of all) for(const y of gens) {
        const c=mul(x,y), k=key(c);
        if(!keys.has(k)) { all.push(c); keys.add(k); }
    }
    return {all,keys};
}
const r=[1,2,3].map(i=>mat({[i+'0']:-1,['4'+i]:-1,'40':-1}));
const b=[1,2,3].map(i=>mat({[i+''+i]:-1}));
const h=mat({'00':-1,'04':-1}); // root reflection at h
const p=mat({11:0,22:0,33:0,21:1,32:1,13:1});
const s=mat({'00':-1,44:-1,11:0,22:0,33:-1,12:-1,21:-1}); // negative (12)
const W=subgroup([...r,...b,h]);
const M=subgroup([...r,...b,p,s]);
assert(W.all.length===51840 && M.all.length===1296,'order');
assert(M.all.every(x=>W.keys.has(key(x))),'monomial subgroup');
const inv=new Map(W.all.map(x=>[key(x),pow(x,order(x)-1)]));
const conj=(x,y)=>prod(x,y,inv.get(key(x)));
const normalizes=(x,gens,keys)=>gens.every(y=>keys.has(key(conj(x,y))));
const z=prod(...r), a=mul(r[0],pow(r[1],2)), g=mul(r[0],p);
const types = {
    support1:[r[0]], support2:[mul(r[0],r[1])], I:[z],
    Zero:[r[0],r[1]], Rep:[z,r[0]], A:[z,a], C9:[g],
    V:r, H:[z,a,p], B:[z,a,g], P:[...r,p]
};
const sizes={support1:432,support2:216,I:1296,Zero:432,Rep:216,A:324,C9:54,
             V:1296,H:1296,B:162,P:324};
const groups = Object.fromEntries(Object.entries(types).map(([name,gens])=>[name,subgroup(gens)]));



// Encode integer vectors by base 3 with first coordinate least significant.
const digits = n=>Array.from({length:5},(_,i)=>Math.floor(n/3**i)%3);
const V=Array.from({length:243},(_,i)=>digits(i));
const enc=v=>v.reduceRight((n,x)=>3*n+((x%3)+3)%3,0);
const pp=v=>v?Math.min(v,enc(V[v].map(x=>-x))):0;
const plus=V.map((u,i)=>Uint8Array.from(V,v=>enc(u.map((a,j)=>a+v[j]))));
const neg=Uint8Array.from(V,x=>enc(x.map(a=>-a)));
const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0)%3;
const dual=V.map(a=>Uint8Array.from(V,u=>dot(a,u)));
const mv=(a,v)=>enc(Array.from({length:5},(_,i)=>dot(a.slice(5*i,5*i+5),V[v])));
const A=W.all, n=A.length, ids=new Map(A.map((w,i)=>[key(w),i])), id=w=>ids.get(key(w));
const orders=Uint8Array.from(A,order), inverses=Uint16Array.from(A,w=>id(inv.get(key(w))));
const gens=[...r,...b,h].map(id), cols=gens.map(i=>Uint8Array.from(V,(_,v)=>mv(A[i],v)));
const perm=new Array(n), eta=new Uint8Array(n);
perm[0]=Uint8Array.from(V,(_,i)=>i);
// Left action via w*l-l on l=(e1-e2)/lambda_d, zero on e1,e2,e3 negative conjugations and h reflection.
const d=[enc([0,-1,0,0,-1]),enc([0,0,1,0,1]),0,0,0,0,0];
for(let i=0;i<n;i++)for(let j=0;j<gens.length;j++){
 const y=id(mul(A[gens[j]],A[i]));
 const e=plus[cols[j][eta[i]]][d[j]];
 if(perm[y]) {assert(eta[y]===e,'line cocycle');continue}
 eta[y]=e;
 perm[y]=perm[i].map(v=>cols[j][v]);
}
const L=[...new Set(eta)], index=new Map(L.map((l,i)=>[l,i]));
assert(L.length===27&&L[0]===0,'line count');
const lines=Array.from({length:n},(_,i)=>Uint8Array.from(L,v=>index.get(plus[perm[i][v]][eta[i]])));
const base=[];
let rem=Array.from({length:n},(_,i)=>i);
while(rem.length>1){
 let j=0,c=rem.length;
 for(let h=0;h<27;h++){const m=rem.filter(i=>lines[i][h]===h).length;if(m<c){c=m;j=h}}
 rem=rem.filter(i=>lines[i][j]===j);base.push(j);
}
const Bc=base.map(i=>Uint8Array.from(lines,row=>row[i]));
const table=new Uint16Array(27**base.length);
function sig(a,i){
 const k=(((a[Bc[0][i]]*27+a[Bc[1][i]])*27+a[Bc[2][i]])*27+a[Bc[3][i]]);
 return base.length===4?k:27*k+a[Bc[4][i]];
}
assert([4,5].includes(base.length),'unexpected base '+base);
for(let i=0;i<n;i++)table[sig(lines[0],i)]=i;
for(let i=0;i<n;i++)assert(table[sig(lines[0],i)]===i,'encoding');
const m=(i,j)=>table[sig(lines[i],j)], cc=(i,j)=>m(i,m(j,inverses[i]));
const ALL=Array.from({length:n},(_,i)=>i);
let tick=0;const mask=new Int32Array(n);
function close(gens,max=n,univ){
 ++tick;
 let all=[0];mask[0]=tick;
 for(let o=0;o<all.length;o++)for(let j=0;j<gens.length;j++){
   let u=m(all[o],gens[j]);
   if(mask[u]===tick)continue;
   if((univ&&!univ[u])||all.length>=max)return;
   all.push(u);mask[u]=tick;
 }
 return all;
}

const gram = x=>enc([2*V[x][0]+V[x][4],2*V[x][1],2*V[x][2],2*V[x][3],V[x][0]]);
const Xproj=V.map((_,i)=>i).filter(i=>i&&pp(i)===i);

function rrefadd(K,v){
 const x=v.slice();
 for(let i=0;i<x.length;i++){
   if(x[i]===0)continue;
   const y=K[i];
   if(y){for(let j=x.length-1;j>=i;j--)x[j]=(x[j]+(3-x[i])*y[j])%3;}
   else{if(x[i]===2)for(let j=i;j<x.length;j++)x[j]=2*x[j]%3;K[i]=x;return true}
 }
 return false;
}
function kernel(K,w){
 let out=[];
 for(let i=0;i<w;i++)if(!K[i]){
   let x=new Uint8Array(w);x[i]=1;
   for(let j=w-1;j>=0;j--)if(K[j])x[j]=2*dot(x,K[j])%3;
   out.push(x);
 }
 return out;
}

function normalInvol(name){
 let gs=types[name].map(id), S=close(gs), T=new Set(S), N=ALL.filter(t=>gs.every(y=>T.has(cc(t,y))));
 let D=N.filter(t=>orders[t]===2||t===0);
 let marked=new Set(),res=[];
 for(let t of D){
   if(marked.has(t))continue;
   let C=N.filter(v=>cc(v,t)===t), Z=N.filter(v=>T.has(m(t,cc(v,t))));
   for(let v of N)for(let s of S)marked.add(m(s,cc(v,t)));
   res.push({name,gs:gs.concat(t),S,T,N,C,Z,t});
 }
 return res;
}
const ze=81,ue=enc([0,1,1,1,0]), De=[ze,ue,pp(plus[ze][ue]),pp(plus[ze][neg[ue]])];
const plus2=(a,b,c)=>plus[plus[a][b]][c];
function candidates({name,t,C,Z}){
 let ls=name==='H'?De:[ze],res=[[ze,ue]],seen=new Set();
 for(let v of ls){
  if(pp(perm[t][v])!==v||seen.has(v))continue;
  for(let h of Z)seen.add(pp(perm[h][v]));
  res.push([v]);
 }
 return res;
}
function setup(W){
 let U=W.slice(),orth=Xproj.filter(x=>W.every(u=>!dual[gram(u)][x])),R=[];
 for(let u of W)assert(rrefadd(R,V[u]),'dep U');
 for(let x of orth)if(rrefadd(R,V[x]))U.push(x);
 let r=W.length;assert(U.length===5-r,'orth');
 let N=[],H=[];
 for(let i=0;i<r;i++)for(let j=i;j<r;j++)H.push([i,j]);
 N=H.slice();for(let i=0;i<r;i++)for(let j=r;j<U.length;j++)N.push([i,j]);
 const C=new Array(243);for(let i=0;i<3**U.length;i++){
    let d=V[i].slice(0,U.length),x=0;
    for(let l=0;l<d.length;l++)for(let j=0;j<d[l];j++)x=plus[x][U[l]];
    C[x]=d;
 }
 const rho=(g,sign)=>{
   let J=U.map(v=>C[perm[inverses[g]][v]]);
   return N.map(([a,b])=>N.map(([i,j])=>sign*(J[a][i]*J[b][j]+(i===j?0:J[a][j]*J[b][i]))%3));
 };
 return {U,N,H,rho};
}
function obrep({name,t,gs,S,T},W){
 if(!t)return [0,0,0,0];
 let {U,N,H,rho}=setup(W);
 let d=gs.length*N.length,n=N.length,h=H.length, G=close(gs);
 let R=[],graphs=new Map(),sig=g=>T.has(g)?1:2;
 graphs.set(0,Array.from({length:n},()=>Array(d).fill(0)));
 for(let g of G){
    let q=rho(g,sig(g)),e=graphs.get(g);
    for(let j=0;j<gs.length;j++){
       let b=m(g,gs[j]),D=e.map((r,i)=>r.map((w,l)=>Math.floor(l/n)!==j?w:(w+q[i][l-j*n])%3));
       if(!graphs.has(b))graphs.set(b,D);
       else for(let i=0;i<n;i++)rrefadd(R,D[i].map((w,j)=>(w+3-graphs.get(b)[i][j])%3));
    }
 }
 let P=[],Q=[],Nker=kernel(R,d);
 const pr=v=>v.filter((u,i)=>i%n<h);
 for(let l=0;l<n;l++){
    let v=gs.flatMap(g=>rho(g,sig(g)).map((a,j)=>(a[l]+(l===j?2:0))%3));
    rrefadd(P,v);rrefadd(Q,pr(v));
 }
 let n1=0,n2=0,B=[];
 for(let e of Nker){
    if(rrefadd(P,e))n1++;
    if(rrefadd(Q,pr(e))){n2++;B.push(pr(e).join(''))}
 }
 let v1=perm[t][W[0]]===W[0]?1:2, v2=0;
 if(W.length===2){
   if(pp(perm[t][ze])===ze){v1=perm[t][ze]===ze?1:2;v2=V[perm[t][ue]][1]}
   else{v1=1;v2=2}
 }
 return [n1,n2,v1,v2,B];
}

function dimco(G,gs,rho,d){
  let K=[],C=new Map(),t=gs.length*d;
  C.set(0,Array.from({length:d},()=>Array(t).fill(0)));
  for(let g of G){
    let q=rho(g),x=C.get(g);
    for(let j=0;j<gs.length;j++){
        let h=m(g,gs[j]);
        let Y=x.map((v,i)=>v.map((a,k)=>(a+(Math.floor(k/d)===j?q[i][k-j*d]:0))%3));
        if(C.has(h))for(let i=0;i<d;i++)rrefadd(K,Y[i].map((w,j)=>(w+3-C.get(h)[i][j])%3));
        else C.set(h,Y);
    }
  }
  const P=[];for(let j=0;j<d;j++)rrefadd(P,gs.flatMap(g=>rho(g).map((v,i)=>(v[j]+(j===i?2:0))%3)));
  let Z=kernel(K,t),B=P.map(v=>v.slice()),basis=Z.filter(v=>rrefadd(P,v));
  let can=v=>{let w=Array.from(v);for(let i=0;i<t;i++)if(w[i]&&B[i]){let a=3-w[i];w=w.map((x,j)=>(x+a*B[i][j])%3)}return w};
  return {K,B,Z,basis:basis.map(can),can,dim:basis.length,d};
}
function qb(U){
  let T=U.slice(),K=[];for(let v of U)rrefadd(K,V[v]);
  for(let j=0;j<5;j++)if(rrefadd(K,V[3**j]))T.push(3**j);
  let C=[];for(let i=0;i<243;i++){
    let a=0;for(let l=0;l<5;l++)for(let j=0;j<V[i][l];j++)a=plus[a][T[l]];
    C[a]=V[i].slice(U.length);
  }
  const W=T.slice(U.length);
  const rho=g=>W.map((_,i)=>W.map(v=>C[perm[g][v]][i]));
  const vec=a=>a.reduce((v,x,j)=>plus[v][x===0?0:x===1?W[j]:neg[W[j]]],0);
  return {rho,C,vec,W};
}
function linemark({name,t,gs,S,T},U){
   let z=U[0];assert(perm[t][z]===neg[z],'sign');
   let G=close(gs),{rho,C,W,vec}=qb(U),h=dimco(G,gs,rho,4);
   const e=h.can(gs.flatMap(g=>C[eta[g]]));let f=w=>gs.map((g,j)=>dual[gram(z)][vec(w.slice(4*j,4*j+4))]);
   let cc=qb([]), hh=dimco(G,gs,cc.rho,5);
   let hbas=[],B=[];rrefadd(B,e);
   for(let w of hh.basis){
     let z=h.can(gs.flatMap((g,j)=>C[enc(w.slice(5*j,5*j+5))]));
     if(rrefadd(B,z))hbas.push(z);
   }
   let extras=[];for(let w of h.basis)if(rrefadd(B,w))extras.push(w);
   return {name,t,z,h:h.dim,h0:hh.dim,c:e.join(''),b:f(e).join(''),old:hbas.map(x=>[x.join(''),f(x).join('')]),extras:extras.map(x=>[x.join(''),f(x).join('')])}
}

function linemark2({name,t,gs,S,T},U){
   let z=U[0];assert(perm[t][z]===neg[z],'sign');
   let G=close(gs),{rho,C,W,vec}=qb(U),h=dimco(G,gs,rho,4);
   const e=h.can(gs.flatMap(g=>C[eta[g]]));let f=w=>gs.map((g,j)=>dual[gram(z)][vec(w.slice(4*j,4*j+4))]);
   let B=[];rrefadd(B,e);
   let extra=h.basis.find(v=>rrefadd(B,v)),proj=qb([81,39]),hh=dimco(G,gs,proj.rho,3);
   if(!extra)return;
   if(f(extra).some(Boolean)){
     let j=f(e).findIndex(x=>x!==0),a=f(extra)[j]*f(e)[j]%3;
     extra=extra.map((x,k)=>(x+(3-a)*e[k])%3)
   }
   const p=hh.can(gs.flatMap((g,j)=>proj.C[vec(extra.slice(4*j,4*j+4))]));
   return {name,t,z,extra:extra.join(''),f:f(extra).join(''),p:p.join('')}
}

const ConjAll=id(prod(...b)), Swap=id(s), Both=cc(m(id(p),id(p)),m(ConjAll,Swap));
const reps=[0,ConjAll,Both,Swap];
let count=0;
for(let name of ['P','B','C9','H']){
 for(let X of normalInvol(name)){
   const {N,S,T,t}=X;
   const tx=reps.find(k=>N.includes(k)&&N.some(a=>T.has(m(cc(a,k),t))));
   assert(tx!==undefined,'normalizer cover');
   X.t=tx;X.gs[X.gs.length-1]=tx;
   X.Z=N.filter(v=>T.has(m(tx,cc(v,tx))));
   for(let U of candidates(X)){
      let [b1,b2]=obrep(X,U);
      let out={group:name, x:['1','b','bs','s'][reps.indexOf(tx)], U:U.length===2?'D':U[0]===81?'z':'u',n:b1,o:b2};
      if(U.length===1&&perm[tx][U[0]]===neg[U[0]]){
         let Y=linemark(X,U),Q=linemark2(X,U);
         assert(Y.b.split('').some(Number),'mark pairing zero');
         assert(Y.h===b1,'line consistency');
         out.eta=Y.h;
         out.lift=1+Y.old.length;
         if(Q)out.extra_projects=Q.p.split('').some(Number);
      }
      log(out);count++;
   }
 }
}
assert(count===23,'row count');
