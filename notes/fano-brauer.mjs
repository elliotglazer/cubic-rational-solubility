// No imports. Run with "node fano-brauer.mjs". All finite arithmetic is integral.
const mod = (x,m=3) => ((x % m) + m) % m;
const mod3 = a => a.map(x=>mod(x));
const vector = (n,fn=()=>0) => Array.from({length:n},(_,i)=>fn(i));
const unit = (d,j) => vector(d,i=>+(i===j));
const eye = d => vector(d,i=>unit(d,i));
const plus = (v,w,a=1) => v.map((x,i)=>x+a*w[i]);
const dot = (v,w) => v.reduce((u,x,i)=>u+x*w[i],0);
const transpose = A => vector(A[0].length,j=>A.map(v=>v[j]));
const mul = (A,B) => A.map(v=>transpose(B).map(c=>dot(v,c)));
const add = (A,B,s=1) => A.map((v,i)=>plus(v,B[i],s));
function check(ok) { if (!ok) throw Error("verification failed"); }
function reduce(A,n=A[0]?.length) {
  const rows=A.map(mod3), pivot=[], free=[];
  for (let i=0;i<n;i++) {
    const k=pivot.length, l=rows.findIndex((v,j)=>j>=k&&v[i]);
    if (l<0) { free.push(i); continue; }
    const v=mod3(rows[l].map(x=>x*rows[l][i]));
    rows[l]=rows[k]; rows[k]=v; pivot.push(i);
    for (let j=0;j<rows.length;j++) {
      if (j!==k && rows[j][i]) rows[j]=mod3(plus(rows[j],v,-rows[j][i]));
    }
  }
  const kernel=free.map(i=>{
    const v=unit(n,i);
    pivot.forEach((j,k)=>v[j]=mod(-rows[k][i]));
    return v;
  });
  return {basis:rows.slice(0,pivot.length),kernel};
}
const rank = A => reduce(A).basis.length;
const kernel = (A,n) => reduce(A,n).kernel;

// g = (c_0,c_1,c_2,p) means multiplication by zeta_d^c then cyclic
// permutation in matrix notation n_c * permutation^p (the right factor acts first).
const key = g=>g.join("");
const rotate = (c,i)=>c.map((_,j)=>c[mod(j-i)]);
const product = ([a,b,c,p],[d,e,f,q]) => [...mod3(plus([a,b,c],rotate([d,e,f],p))),mod(p+q)];
const one=[0,0,0,0], a=[1,0,0,0], b=[0,1,0,0], c=[0,0,1,0];
const p=[0,0,0,1], g=[1,0,0,1], u=[1,2,0,0], v=[0,1,2,0];
const cases={I:[[1,1,1,0]], Rep:[[1,1,0,0],c], A:[u,v], V:[a,b,c],
             C9:[g], H:[u,p], B:[u,g], P:[a,p]};
function group(gens) {
  const elts=[one],seen=new Set([key(one)]);
  for (let n=0;n<elts.length;n++) for (const h of gens) {
    const z=product(elts[n],h);
    if (!seen.has(key(z))) { elts.push(z); seen.add(key(z)); }
  }
  return elts;
}

// Integral basis over Z_3: h=(1,1,1)/lambda_d, e_0,e_1,e_2,z_0,z_1,
// z_i=lambda_d e_i, z_2=-3h-z_0-z_1. Project by identifying z_i mod 3 Lambda.
const h=unit(6,0), E=[1,2,3].map(i=>unit(6,i)), Z=[unit(6,4),unit(6,5),[-3,0,0,0,-1,-1]];
function matrix([a,b,c,p],m=3,d=6) {
  const n=[a,b,c].map(x=>x===2?-1:x), half=(m+1)/2, ee=E.slice(), zz=Z.slice();
  let hh=h.slice();
  n.forEach((t,i)=>{
    if (t) {
      hh=plus(hh,plus(Z[i],E[i],t),half);
      ee[i]=plus(E[i],Z[i],-t).map(x=>-half*x);
      zz[i]=plus(Z[i],E[i],3*t).map(x=>-half*x);
    }
  });
  const A=transpose([hh,...rotate(ee,-p),...rotate(zz,-p).slice(0,2)]).map(v=>v.map(x=>mod(x,m)));
  if (d===6) return A;
  check(m===3 && d===5);
  return [...A.slice(0,4),mod3(plus(A[4],A[5]))].map(v=>v.slice(0,5));
}
const project = z => z.filter((x,i)=>i%6!==5).map((x,i)=>i%5===4?mod(x+z[6*Math.floor(i/5)+5]):x);
// eta(g) lifted to R mod 3R from the projected line (1,-1,0)/lambda_d.
function eta(x) {
  const p=x[3],w=[1,-1,0],v=rotate(w,p),s=p===1?-1:p===2?1:0;
  let out=h.map(t=>s*t);
  for (let i=0;i<3;i++) {
    out=plus(out,Z[i],-(v[i]-w[i]-s)/3);
    if (x[i]) out=plus(out,plus(Z[i],E[i],x[i]),-v[i]);
  }
  return mod3(out);
}
const lines=vector(27,n=>[Math.floor(n/9),Math.floor(n/3)%3,(Math.floor(n/9)+1)%3,n%3]);
const fixedLines = x=>lines.filter(([i,r,j,s])=>!x[3]&&!x[i]&&!x[j]);
// Pair w in R with (zeta^a e_i-zeta^b e_j)/lambda_d.
function evaluate(w,[i,a,j,b]) {
  const z=[w[4],w[5],0];
  return mod((b*b-a*a)*w[0]+a*w[i+1]-b*w[j+1]+z[i]-z[j]);
}

// Unknown cocycle evaluated on generators. Propagate along all edges of the
// Cayley graph. Non-tree edges impose precisely the cocycle equations.
function cohomology(gens,d,condition="") {
  const n=d*gens.length, rows=[], Y={}, elts=group(gens);
  const ev=vector(gens.length,j=>vector(d,i=>unit(n,j*d+i)));
  Y[key(one)]=vector(d,()=>vector(n));
  for (const x of elts) {
    const v=Y[key(x)],A=matrix(x,3,d),diff=add(A,eye(d),-1);
    for (let i=0;i<gens.length;i++) {
      const k=key(product(x,gens[i])), w=add(v,mul(A,ev[i])).map(mod3);
      if (!Y[k]) Y[k]=w;
      else rows.push(...add(Y[k],w,-1));
    }
    const fixed=fixedLines(x);
    if (condition==="good") {
      const etaTrivial=rank([...transpose(diff),project(eta(x))])===rank(diff);
      check(etaTrivial===(fixed.length>0));
      if (etaTrivial) rows.push(...mul(kernel(transpose(diff),d),v));
    }
    if (condition==="lift") for (const L of fixed) rows.push(mul([eye(6).map(w=>evaluate(w,L))],v)[0]);
  }
  const cocycles=kernel(rows,n);
  const boundaries=reduce(transpose(gens.flatMap(x=>add(matrix(x,3,d),eye(d),-1)))).basis;
  check(rank([...cocycles,...boundaries])===cocycles.length);
  return {dim:cocycles.length-boundaries.length,cocycles,boundaries};
}

// R_Q^G=0 in all eight cases. Integral classes are (x mod R) fixed in
// (1/|G|)R/R. Enumerate by lifting through powers of 3.
function integral(gens) {
  const size=group(gens).length,digits=vector(729,i=>vector(6,j=>Math.floor(i/(3**j))%3));
  let vectors=[vector(6)],step=1;
  const rows=m=>gens.flatMap(x=>add(matrix(x,m),eye(6),-1));
  while (step<size) {
    const A=rows(3*step),next=[];
    for (const v of vectors) for (const u of digits) {
      const w=plus(v,u,step);
      if (A.every(a=>dot(a,w)%(3*step)===0)) next.push(w);
    }
    vectors=next; step*=3;
  }
  const A=rows(3*step);
  return {count:vectors.length,reductions:vectors.map(w=>mod3(A.map(a=>dot(a,w)/step)))};
}

function checkGroup(gens) {
  const elts=group(gens);
  for (const x of elts) for (const y of gens) {
    const z=product(x,y);
    for (const d of [5,6]) {
      const M=add(mul(matrix(x,3,d),matrix(y,3,d)),matrix(z,3,d),-1);
      check(M.every(v=>mod3(v).every(x=>!x)));
    }
    check(mod3(plus(eta(z),plus(eta(x),matrix(x).map(v=>dot(v,eta(y)))),-1)).every(x=>!x));
  }
  const m=cohomology(gens,5), good=cohomology(gens,5,"good");
  const lifts=cohomology(gens,6,"lift"), ints=integral(gens);
  const dim=vs=>rank([...m.boundaries,...vs])-m.boundaries.length;
  const C=lifts.cocycles.map(project), R=ints.reductions.map(project);
  check(dim([...good.cocycles,...C])===good.dim);
  check(dim([...C,...R])===dim(C));
  check(3**dim(R)===ints.count);
  check(dim([project(gens.flatMap(eta))])===1);
  return {order:elts.length,goodElements:elts.filter(g=>fixedLines(g).length).length,
          H1:m.dim,good:good.dim,lifts:lifts.dim,C:dim(C),integral:dim(R),Pic:dim(R)-1};
}
for (const [name,gens] of Object.entries(cases)) console.log(name,JSON.stringify(checkGroup(gens)));
