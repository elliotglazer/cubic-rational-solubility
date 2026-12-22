'use strict';
// Exact finite rank computation for Weyl subgroups on degree-two label functions.
// All arithmetic is modulo three. No dependencies.
const n3=(x)=>((x%3)+3)%3, range=(n)=>Array.from({length:n},(_,i)=>i);
const unit=(n,i)=>range(n).map(j=>+(i==j)), zero=n=>unit(n,-1), I=n=>range(n).map(i=>unit(n,i));
const add=(x,y,t=1)=>x.map((a,i)=>n3(a+t*y[i])), dot=(x,y)=>n3(x.reduce((a,b,i)=>a+b*y[i],0));
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j])), mm=(A,B)=>{const T=tr(B); return A.map(r=>T.map(v=>dot(r,v)))};
const msum=(A,B,t=1)=>A.map((r,i)=>add(r,B[i],t)), mv=(A,x)=>A.map(r=>dot(r,x));
const rref=rows=>{const basis=new Map();for(let r of rows){for(;;){let i=r.findIndex(Boolean);if(i<0)break;
 if(basis.has(i)){r=add(r,basis.get(i),-r[i]);continue}
 for(let [j,w] of basis)if(r[j])r=add(r,w,-r[j]);
 if(r[i]==2)r=add(r,r);
 for(let [j,w] of basis)if(w[i])basis.set(j,add(w,r,-w[i]));
 basis.set(i,r); break;}}
 return basis};
const nullbasis=(rows,n)=>{let B=rref(rows);return range(n).filter(j=>!B.has(j)).map(j=>{let v=unit(n,j);for(let [i,r] of B)v[i]=n3(-r[j]);return v})};
const sizes=[1,5,15], pairs=range(6).flatMap(i=>range(6).slice(i).map(j=>[i,j]));
const frames=xs=>xs.flatMap((x,i)=>[x,...xs.slice(i+1).map(y=>add(x,y))]);
const na=(a,z)=>{let [i,t,x,y,w,u]=z,r=[x,y,w];return [i,t,...add(r,a,t),n3(u-dot(a,r)+dot(a,a)*t)]};
const T=a=>tr(I(6).map(z=>na(a,z))), rot=tr(I(6).map(([i,t,x,y,w,u])=>[i,t,w,x,y,u]));
const e=I(3), b=T(e[0]), rep=T([0,1,1]), theta=T([1,1,1]), d=T([1,2,0]), g=mm(b,rot);
const cases={s1:[b],s2:[rep],I:[theta],Zero:[b,T(e[1])],Rep:[b,rep],A:[d,theta],C9:[g],V:e.map(T),H:[d,rot],B:[d,g],P:[b,rot]};
const letters='itxywu';
const compute=(gens,monomials,degree=9)=>{
 const d=monomials.length, n=gens.length*d;
 const ev=z=>monomials.map(([i,j])=>n3(z[i]*z[j]));
 const poly=A=>{let B=I(6);for(let s=1;s<degree;s++)B=mm(B,A);
 if(String(mm(A,B))!=String(I(6)))throw Error("wrong order");
 let linear=tr(B).map(ev);
 return monomials.map(([i,j])=>i==j?linear[i]:add(add(ev(add(tr(B)[i],tr(B)[j])),linear[i],-1),linear[j],-1))};
 const G=gens.map((g,j)=>({g,h:poly(g),val:range(d).map(i=>unit(n,d*j+i))}));
 const Z={g:I(6),h:I(d),val:range(d).map(()=>zero(n))};
 const H=new Map([[String(Z.g),Z]]);
 const rel=[],tests=[],cyclic=[];
 for(let r of H.values()){
  const fix=frames(nullbasis(msum(r.g,I(6),-1),6));
  tests.push(...fix.map(z=>mm([ev(z)],r.val)[0]));
  cyclic.push(...nullbasis(tr(msum(r.h,I(d),-1)),d).map(z=>mm([z],r.val)[0]));
  for(let s of G){
   const t={g:mm(r.g,s.g), h:mm(r.h,s.h), val:msum(r.val,mm(r.h,s.val))};
   let k=String(t.g);
   if(H.has(k)){let l=H.get(k);if(String(t.h)!=String(l.h))throw Error('inconsistent');rel.push(...msum(t.val,l.val,-1));}
   else { H.set(k,t); if(H.size>81)throw Error("unexpected group order") }
  }
 }
 let cob=tr(G.flatMap(s=>msum(s.h,I(d),-1))),cb=rref(cob).size;
 if(mm([...rel,...tests,...cyclic],tr(cob)).some(row=>row.some(Boolean)))throw Error("bad relation");
 let h1=n-rref(rel).size-cb, invisible=n-rref([...rel,...tests]).size-cb, locallyTrivial=n-rref([...rel,...cyclic]).size-cb;
 let basis=[];
 if(invisible)for(let v of nullbasis([...rel,...tests],n))if(rref([...cob,...basis,v]).size>cb+basis.length)basis.push(v);
 let aspol=v=>gens.map((_,i)=>monomials.map(([k,l],j)=>v[i*d+j]?(v[i*d+j]==1?'+':'-')+letters[k]+letters[l]:'').join('')||'0');
 return {order:H.size, h1,invisible,locallyTrivial,basis:basis.map(aspol)};
};
const all={};
for(let [name,gens] of Object.entries(cases))all[name]=[pairs.slice(0,1),pairs.slice(1,6),pairs.slice(6)].map(m=>compute(gens,m));

console.log(JSON.stringify(all,null,2));
