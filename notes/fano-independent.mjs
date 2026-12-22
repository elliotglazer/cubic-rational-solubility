// H1_eta of a Sylow 3-subgroup of W(E6) and its subgroups.
// Standalone. Entries in F3, reduced to 0..2. Basis h,e1,e2,e3,z.
// The last column is the affine translation vector (g-1)ell where
// ell = (e1-e2)/D, D = zeta_d - zeta_d^-1.
// (zeta - 1)/D = -zeta^2 = -1 - D mod 3 (since zeta^2=(-1-D)/2).
const log=typeof console==='undefined'?text:x=>console.log(JSON.stringify(x));
const seq=n=>[...Array(n).keys()], zero=n=>Array(n).fill(0);
const mod=x=>((x%3)+3)%3, eye=n=>seq(n).map(i=>seq(n).map(j=>+(i===j)));
const add=(v,w,k=1)=>v.map((x,i)=>mod(x+k*w[i]));
const dot=(v,w)=>mod(v.reduce((a,x,i)=>a+x*w[i],0));
const tr=a=>a[0].map((_,i)=>a.map(r=>r[i]));
const mul=(a,b)=>a.map(r=>tr(b).map(c=>dot(r,c)));
const prod=(...m)=>m.reduce(mul,eye(6));
const key=m=>m.flat().join(''), diff=(a,b)=>a.map((r,i)=>add(r,b[i],-1));
const nulls=(a0,n)=>{const a=a0.map(v=>v.slice()),piv=[];
for(let j=0;j<n;j++) {
  let i=piv.length,h=a.findIndex((r,k)=>k>=i&&r[j]);
  if(h<0) continue;
  [a[i],a[h]]=[a[h],a[i]];
  a[i]=a[i].map(x=>mod(x*a[i][j]));
  for(let k=0;k<a.length;k++) if(i!==k&&a[k][j])a[k]=add(a[k],a[i],-a[k][j]);
  piv.push(j);
}
return seq(n).filter(j=>!piv.includes(j)).map(j=>{
  let x=zero(n); x[j]=1; piv.forEach((u,i)=>x[u]=mod(-a[i][j]));return x;
});};
const linear=x=>x.slice(0,5).map(r=>r.slice(0,5)), shift=x=>x.slice(0,5).map(r=>r[5]);
const r=[1,2,3].map(j=>{
  let x=eye(6);x[j][0]=x[4][0]=x[4][j]=2;
  const val=[0,2,1,0][j];x[j][5]=x[4][5]=val;return x;
});
// (p-1)ell = (-1,2,-1)/D = -h - D e2.
let p=eye(6);p[0][5]=p[4][5]=2;
for(let j=1;j<=3;j++){p[j][j]=0;p[1+j%3][j]=1;}
const z=prod(...r),a=prod(r[0],r[1],r[1]),g=prod(r[0],p);
const types={support1:[r[0]],support2:[prod(r[0],r[1])],I:[z],Zero:[r[0],r[1]],
 Rep:[z,r[0]],A:[z,a],C9:[g],V:r,H:[z,a,p],B:[z,a,g],P:[...r,p]};
for(const [name,gens] of Object.entries(types)){
  const n=5*gens.length;
  const rows=[],conds=[],ranks={},occ={};
  const one=eye(6), els=[one], vals={[key(one)]:seq(5).map(()=>zero(n))};
  for (let x of els) {
    let X=vals[key(x)];
    const annih=nulls(tr(diff(linear(x),eye(5))),5);
    const ok=annih.every(v=>!dot(v,shift(x)));
    const k=annih.length;
    ranks[k]=(ranks[k]||0)+1;
    if(ok){
       occ[k]=(occ[k]||0)+1;
       conds.push(...mul(annih,X));
    }
    gens.forEach((y,j)=>{
      let xy=mul(x,y),Z=X.map((row,i)=>add(row,zero(5*j).concat(linear(x)[i],zero(n-5*(j+1)))));
      if(vals[key(xy)])rows.push(...diff(Z,vals[key(xy)]));
      else {els.push(xy);vals[key(xy)]=Z;}
    });
  }
  const d=gens.flatMap(x=>diff(linear(x),eye(5))),s=nulls(d,5).length;
  const coc=nulls(rows,n),forced=nulls(rows.concat(conds),n),eta=gens.flatMap(shift);
  if(rows.concat(conds).some(r=>dot(r,eta)))throw Error('eta discrepancy');
  const etaNonzero=nulls(tr(d),n).some(v=>dot(v,eta));
  const nx=6*gens.length;
  // Lift to the contragredient of Lambda/3Lambda, paired in M by trace.
  const form=[[2,0,0,0,1],[0,2,0,0,0],[0,0,2,0,0],[0,0,0,2,0],[1,0,0,0,0]];
  const t0=seq(6).map(()=>zero(nx)),tt0={[key(one)]:t0};
  const rls=[];
  for (let x of els) {
    const lhs=tt0[key(x)], trInv=tr(els.find(y=>key(mul(x,y))===key(one)));
    gens.forEach((y,j)=>{
       const xy=mul(x,y),xx=lhs.map((r,i)=>add(r,zero(6*j).concat(trInv[i],zero(nx-6*(j+1)))));
       if(tt0[key(xy)])rls.push(...diff(xx,tt0[key(xy)])); else tt0[key(xy)]=xx;
    });
  }
  const rels=rls.concat(conds.map(cond=>{
    // Inverse form for taking a functional back to a vector.
    const inv=[[0,0,0,0,1],[0,2,0,0,0],[0,0,2,0,0],[0,0,0,2,0],[1,0,0,0,1]];
    return gens.flatMap((_,j)=>mul([cond.slice(5*j,5*j+5)],inv)[0].concat([0]));
  }));
  const liftcoc=nulls(rels,nx), ds=liftcoc.map(x=>gens.flatMap((_,j)=>x.slice(6*j,6*j+5)));
  const rankl=n-nulls(ds,n).length-(5-s);
  const bps=list=> list.map(v=>gens.flatMap((_,j)=>mul([v.slice(5*j,5*j+5)],form)[0]));
  const etaLift=nulls(ds,n).every(v=>!dot(v,bps([eta])[0]));
  if(!etaLift)throw Error("expected lift of eta");
  log({name,rankl,etaLift,size:els.length,s,h1:coc.length-5+s,constrained:forced.length-5+s,etaNonzero,ranks,occ});
}
