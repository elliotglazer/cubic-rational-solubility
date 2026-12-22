// Joint line and cyclotomic tests for the five-space. Run with node.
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
const width=[], allowed=[], fixed=[];
for(let i=0;i<n;i++){
 const I=[];for(let x=1;x<243;x++)if(perm[i][x]===x&&pp(x)===x)I.push(x);
 fixed.push(I); width.push(Math.round(Math.log2(2*I.length+1)/Math.log2(3)));
 // The Gram matrix in h,e1,e2,e3,z has diagonal (2,2,2,2,0) and h.z=-2.
 allowed.push(I.length===1&&dual[enc([2*V[I[0]][0]+V[I[0]][4],2*V[I[0]][1],2*V[I[0]][2],2*V[I[0]][3],V[I[0]][0]])][eta[i]]===0);
}
const tags={};for(let i=0;i<n;i++)if(width[i]===1){let t=orders[i]+':'+allowed[i]; tags[t]=1+(tags[t]||0)}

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
function enumerate(name){
 const gs=types[name].map(id), S=close(gs), Sset=new Set(S);
 const N=ALL.filter(t=>gs.every(y=>Sset.has(cc(t,y))));
 assert(N.length===sizes[name],'normalizer size');
 let U=new Uint8Array(n);
 let T=new Set([0]);for(let x of S)for(let j=0;j<n;j++)T.add(cc(j,x));
 const pow3=i=>{let u=i;while(orders[u]%2===0)u=m(u,u);if(orders[u]%5===0)u=m(m(u,u),m(u,m(u,u)));return u};
 const possible=Uint8Array.from(ALL,i=>+T.has(pow3(i)));
 const seen=new Uint8Array(n);
 let nq=0;
 for(let x=0;x<n;x++){
  if(seen[x]||!possible[x])continue;
  ++nq;
  let G=close(gs.concat(x),640*S.length,possible);
  const win=G&&G.length%(3*S.length)!==0;
  for(let y of N){
    let b=cc(y,x);if(seen[b])continue;
    for(let u of S)for(let v of S){const c=m(u,m(b,v));seen[c]=1;if(win)U[c]=1}
  }
 }
 const Uall=ALL.filter(i=>U[i]);
 const active=[], bySize={};let ncall=0;
 const add=(gens,all)=>{
   let rec=bySize[all.length]||(bySize[all.length]=[]);
   let pre=0;for(let i of all)pre+=orders[i];
   for(let H of rec){
     if(pre!==H.pre)continue;
     for(let t of N)if(gens.every(y=>H.s.has(cc(t,y))))return;
   }
   let s=new Set(all);
   let obj={gens,all,s,pre};
   active.push(obj);rec.push(obj);
 };
 add(gs,S);
 for(let G of active){
  if(640*S.length<2*G.all.length)continue;
  let s=new Uint8Array(n);
  for(let i of G.all)s[i]=1;
  let NG=N.filter(t=>G.gens.every(y=>G.s.has(cc(t,y))));
  for(let x of Uall){
    if(s[x])continue;
    ++ncall;
    let H=close(G.gens.concat(x),640*S.length,U);
    if(H&&H.length%(3*S.length)!==0)add(G.gens.concat(x),H);
    const dc=(t)=>{
      // Mark G t G. Only one whole right coset for each new left factor.
      for(let u of G.all){let y=m(u,t);if(s[y])continue;for(let v of G.all)s[m(y,v)]=1;}
    };
    for(let t of NG){let y=cc(t,x);if(s[y])continue;dc(y);dc(inverses[y])}
  }
 }
 const sizesCount={};for(let [k,q] of Object.entries(bySize))sizesCount[k]=q.length;
 return {name,nG:active.length,nq,nU:Uall.length,ncall,sizesCount,gens:active.map(H=>H.gens)};
}

const gram = x=>enc([2*V[x][0]+V[x][4],2*V[x][1],2*V[x][2],2*V[x][3],V[x][0]]);
const co=Array.from({length:n},(_,i)=>fixed[i].length===1?dual[gram(fixed[i][0])]:null);
const Xproj=V.map((_,i)=>i).filter(i=>i&&pp(i)===i);

function signatures(gs){
 let G=close(gs), H=new Set(G);
 let N=ALL.filter(t=>normalizesID(t,gs,H));
 let T=[],seen=new Set();
 for(let j=0;j<2**gs.length;j++){
    if(gs.some((x,i)=>orders[x]%2&&(j>>i&1))||seen.has(j))continue;
    let chi=new Uint8Array(n);chi[0]=1;let ok=true;
    for(let y of G){for(let i=0;i<gs.length;i++){
      const z=m(y,gs[i]),v=(j>>i&1)?3-chi[y]:chi[y];
      if(!chi[z])chi[z]=v;else if(chi[z]!==v){ok=false;break}
    }if(!ok)break}
    if(!ok||j!==0&&!G.some(i=>orders[i]===2&&chi[i]===2))continue;
    T.push({char:j,chi});
    for(let u of N)seen.add(gs.reduce((t,x,i)=>t+((chi[cc(u,x)]-1)<<i),0));
 }
 return T;
}
const normalizesID=(t,gs,H)=>gs.every(y=>H.has(cc(t,y)));
function narrow(gs,G,chi){
 const a=G.filter(i=>allowed[i]&&chi[i]===1);
 const reps=[],taken=new Set();
 for(let i of a){
   if(taken.has(i))continue;
   for(let x of G)taken.add(cc(x,i));
   reps.push(i);
 }
 let orbs=[],used=new Set();
 for(let v of Xproj)if(!used.has(v)){
    let orb=[...new Set(G.map(i=>pp(perm[i][v])))];
    for(let w of orb)used.add(w);
    const bits=reps.map(i=>orb.some(w=>co[i][w]!==0)?1:0).join('');
    orbs.push({v,n:orb.length,bits});
 }
 const min=orbs.filter(({bits},i)=>!orbs.some(({bits:b},j)=>Array.from(b).every((c,l)=>c<=bits[l])&&(b!==bits||j<i)));
 return {cnt:a.length,reps,min,orbs};
}

const minus=[], zeros=[], linefix=[];
for(let i=0;i<n;i++){
 let r=0,ok=false;for(let x=0;x<243;x++){if(neg[perm[i][x]]===x)r++;if(plus[x][neg[perm[i][x]]]===eta[i])ok=true}
 minus.push(Math.round(Math.log(r)/Math.log(3)));
 zeros.push(ok);
 linefix.push(lines[i].some((y,j)=>y===j));
}
const balance=(G,chi,char,good)=>[...new Set(G.filter(i=>(!char||chi[i]===2)&&good[i]).map(i=>minus[i]-width[i]))].sort((a,b)=>a-b);
const baltype=z=>{
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 let d=z.reduce(gcd,0),sign=z[0]<0?(z.at(-1)>0?'±':'−'):z.at(-1)>0?'+':'=';
 return sign+d;
}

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
function cocycles(gs,G,chi,extra){
 const I=gs.length,d=5*I;
 let C=new Array(n),R=[];C[0]=Array.from({length:5},()=>new Uint8Array(d));
 const B=[];
 for(let j=0;j<5;j++)rrefadd(B,Uint8Array.from(gs.flatMap(g=>V[plus[chi&&chi[g]===2?neg[perm[g][3**j]]:perm[g][3**j]][neg[3**j]]])));
 const b=B.filter(Boolean).length;
 if(extra)assert(rrefadd(B,Uint8Array.from(gs.flatMap(g=>V[eta[g]]))),'eta zero');
 const maxRank=d-b-(extra?1:0);
 let rank=0;
 for(let g of G){
   const s=chi?chi[g]:1;
   for(let j=0;j<I;j++){
    let h=m(g,gs[j]);
    if(C[h]===undefined){
     C[h]=C[g].map((x,i)=>{
      let out=x.slice();for(let l=0;l<5;l++)out[5*j+l]=(x[5*j+l]+s*A[g][5*i+l])%3;
      return out;
     });
    }else{
     for(let r=0;r<5;r++){
       const row=C[g][r],col=C[h][r];let eq=new Uint8Array(d);
       for(let i=0;i<d;i++)eq[i]=(row[i]+3-col[i])%3;
       for(let i=0;i<5;i++)eq[5*j+i]=(eq[5*j+i]+s*A[g][5*r+i])%3;
       if(rrefadd(R,eq)&&++rank===maxRank)return {dim:d-maxRank-b,basis:[]};
     }
    }
   }
 }
 const h=kernel(R,d);
 const basis=[];
 for(let v of h)if(rrefadd(B,v))basis.push(v);
 return {dim:h.length-b,basis,evalAt:(i,v)=>enc(C[i].map(row=>dot(row,v)))};
}

function blind(c,ws){
 if(!c)return 0;
 const B=[];
 for(let i of ws)rrefadd(B,Uint8Array.from(c.basis,v=>co[i][c.evalAt(i,v)]));
 return c.basis.length-B.filter(Boolean).length;
}
function check(names,get,details=false){
 const conclusions=[];
 for(let name of names){
  let count={}, data=[], short={};
  for(let [j,gs] of get(name).entries()){
   const G=close(gs);
   let c0,d0;
   c0=cocycles(gs,G,null,true);
   for(let {char,chi} of signatures(gs)){
    d0=char===0?null:cocycles(gs,G,chi,false);
    const q=narrow(gs,G,chi), k=name+"."+j+"."+char;
    let t=q.cnt===0?'none':q.min.some(e=>!e.bits.includes('1'))?'blind':q.min.some(e=>q.min.some(f=>![...e.bits].some((a,i)=>a==='1'&&f.bits[i]==='1')))?'apart':'pass';
    let cdim=c0.dim,ddim=d0?.dim||0,b0=blind(c0,q.reps),b1=blind(d0,q.reps);
    const B=[];for(let i of G)if(allowed[i]&&chi[i]===1)rrefadd(B,V[fixed[i][0]]);
    let defect=5-B.filter(Boolean).length;
    assert((defect>0)==(t==='none'||t==='blind'),'defect');
    const neg=balance(G,chi,char,zeros),negL=balance(G,chi,char,linefix);
    assert(neg.join()===negL.join(),'negative residual vs line choices');
    const row=[k,G.length,t,q.cnt,defect,cdim,ddim,b0,b1,neg];
    if(t==='pass')assert([25920,51840].includes(G.length)&&cdim===1&&ddim===0,'full-case test failed');
    if(t==='apart')assert([576,1152].includes(G.length),'unexpected separated class');
    if(G.length>=25920)assert(t==='pass','missing large group');
    count[t]=(count[t]||0)+1;
    if(b0)count.h0=(count.h0||0)+1;
    if(b1)count.h1=(count.h1||0)+1;
    if(cdim-1>b0||ddim>b1)count.det=(count.det||0)+1;
    let typ=[t,defect,cdim,ddim,b0,b1].join(".");
    short[typ]=(short[typ]||0)+1;
    data.push(row);
    if(details)log({k,gens:gs.map((i,l)=>key(A[i])*(char>>l&1?-1:1)),row});
   }
  }
  log({name,n:data.length,count,short});
  conclusions.push(data);
 }
 return conclusions;
}

// char=0 denotes independent sign. A nonzero char is a bitmask on generators.
// Each output row is [key, order, mobile test, admissible elements, blind
// dimension, H^1 regular, H^1 opposite, unseen regular after eta, unseen
// opposite, list of raw negative jumps]. The group generators have signed
// matrix codes. In independent cases adjoin a negative central involution.
const selected=['I','Rep','A','C9','V','H','B','P'];
assert(allowed.filter(Boolean).length===12609&&allowed.every((ok,i)=>!ok||linefix[i]),'width one');
const summary=check(selected,name=>enumerate(name).gens,true);
assert(summary.flat().length===232,'joint count');
