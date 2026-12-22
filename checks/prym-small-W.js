// Run with node prym-small-W.js. Exact arithmetic modulo three, no dependencies.
"use strict";

const M=x=>((x%3)+3)%3;
const range=n=>Array.from({length:n},(_,i)=>i), vec=n=>range(n).map(()=>0);
const add=(v,w,a=1)=>v.map((x,i)=>M(x+a*w[i])), mul=(a,v)=>v.map(x=>M(a*x)), dot=(v,w)=>M(v.reduce((s,x,i)=>s+x*w[i],0));
const unit=(n,i)=>range(n).map(j=>i==j?1:0);
const rref=A=>{A=A.map(v=>v.slice()); const piv=[]; for(let i=0;i<(A[0]?.length||0);i++){let k=A.findIndex((v,j)=>j>=piv.length&&v[i]!=0);if(k<0)continue;let j=piv.length;[A[j],A[k]]=[A[k],A[j]];A[j]=mul(A[j][i],A[j]);for(let t=0;t<A.length;t++)if(t!=j&&A[t][i])A[t]=add(A[t],A[j],-A[t][i]);piv.push(i)}return {A:A.slice(0,piv.length),piv}};
const nullsp=A=>{let {A:E,piv}=rref(A);return range(A[0].length).filter(i=>!piv.includes(i)).map(i=>{let v=unit(A[0].length,i);for(let j=0;j<piv.length;j++)v[piv[j]]=M(-E[j][i]);return v})}
const rank=A=>rref(A).piv.length;
const rel=[[0,0,0],[1,1,1],[2,2,2],[3,3,3],[4,4],[3,4,3,3,4]];
for(let i=0;i<3;i++){rel.push([4,i,4,i],[3,i,3,3,(i+1)%3,(i+1)%3]);for(let j=0;j<i;j++)rel.push([j,i,j,j,i,i])}
const act=(g,z)=>{let [i,t,a,b,c,u]=z;if(g==4)return [i,M(-t),a,b,c,M(-u)];if(g==3)return [i,t,c,a,b,u];if(g<3){let zz=z.slice();zz[2+g]=M(z[2+g]+t); zz[5]=M(u-z[2+g]+t);return zz}throw Error("g")};
// Generators 0,1,2 translate the parabolic radical. 3 rotates coordinates. 4 realizes simultaneous inversion.
const actW=(w,z)=>w.reduceRight((x,g)=>act(g,x),z);
const vars=['i','t','a','b','c','u'];const mons=range(6).flatMap(i=>range(6).filter(j=>j>=i).map(j=>[i,j]));
const seq=n=>range(3**n).map(i=>range(n).map(j=>Math.floor(i/3**j)%3));
const all=seq(6), idx=z=>z.reduce((s,x,j)=>s+x*(3**j),0);

const cases=seq(3).flatMap(x=>range(3).map(j=>[...x.flatMap((a,i)=>Array(a).fill(i)),...Array(j).fill(3)]));

const basis=(I,tw)=>{
let n=I.length;
const Ev=z=>I.map(([i,j])=>M(z[i]*z[j]));
let vtest=I.map(([i,j])=>i==j?unit(6,i):add(unit(6,i),unit(6,j)));
const inv=(g,z)=>g==4?act(g,z):act(g,act(g,z));
const val=(w,z)=>{let c=vec(5*n),sg=1;for(let g of w){let ev=Ev(z);for(let j=0;j<n;j++)c[g*n+j]=M(c[g*n+j]+sg*ev[j]);z=inv(g,z);if(tw&&g==4)sg=-sg}return c};
// Derivation relations and principal derivations on the five generators.
let cond=rel.flatMap(w=>vtest.map(z=>val(w,z)));
let cob=range(n).map(k=>range(5).flatMap(g=>I.map(([i,j])=>{let f=z=>M((tw&&g==4?-1:1)*Ev(inv(g,z))[k]-Ev(z)[k]);return i==j?f(unit(6,i)):M(f(add(unit(6,i),unit(6,j)))-f(unit(6,i))-f(unit(6,j)))})));
let co=rref(cob).A; if(co.some(x=>cond.some(r=>dot(x,r))))throw Error('cob');
let Z=nullsp(cond),B=[]; for(let c of Z)if(rank([...co,...B,c])>co.length+B.length)B.push(c);
const evalb=(w,z)=>{let a=val(w,z);return B.map(v=>dot(a,v))};
// Evaluate every representative on each order-3 subgroup element and each fixed label.
let tests=[],tests2=[];for(let w of cases){let seen=new Set();for(let z of all){if(seen.has(idx(z)))continue;let y=z,r=vec(B.length),zz=0;while(!seen.has(idx(y))){seen.add(idx(y));r=add(r,evalb(w,y));y=actW(w,y);zz++}if(r.some(a=>a)){tests.push(r);if(zz==1)tests2.push(r)}}}
let out=B.map(v=>[0,1,2,3,4].map(g=>I.map(([i,j],k)=>v[n*g+k]?((v[n*g+k]==1?'+':'-')+vars[i]+vars[j]):'').join('')||'0'))
return {dimension:B.length,tests:rank(tests),testsFix:rank(tests2),out,inv:nullsp(tests.length?tests:[vec(B.length)]),evaluate:evalb};
};

const exp=[[1,0,2],[1,3,3]];
for(let t=0;t<2;t++){
 let j=0;
 for(let sub of [mons.slice(0,1),mons.slice(1,6),mons.slice(6)]) {
    const r=basis(sub,t);
    if(r.testsFix!==exp[t][j]||r.dimension!==r.testsFix)throw Error("Dimension or detection disagrees");
    console.log({twist:t,component:j,dim:r.dimension,detected:r.testsFix,basis:r.out});
    j++;
 }
}
