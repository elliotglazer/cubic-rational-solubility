// Finite check for real-Weyl.md based on Weyl-prime-to-three.mjs. No dependencies, input, or file I/O.
// Run: node real-Weyl.mjs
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


const invs=W.all.filter(x=>key(mul(x,x))===key(I)&&key(x)!==key(I));
assert(invs.length===891, 'involutions');
for (const name of ['I','V','H','A','C9','B']) {
    const S=groups[name], gens=types[name];
    const N=W.all.filter(x=>normalizes(x,gens,S.keys));
    assert(N.length===sizes[name], 'normalizer size');
    let bad=0, good=[], seen=new Set();
    for(const t of invs) {
        if (seen.has(key(t))) continue;
        for (const w of N) seen.add(key(conj(w,t)));
        if (normalizes(t,gens,S.keys)) continue;
        const G=subgroup([...gens,t]).all;
        if (G.length%(3*S.all.length)===0) { bad++; continue; }
        assert(name==='I' && G.length===48,'unexpected survivor');
        const pos=subgroup([z,conj(t,z)]);
        assert(pos.all.length===24,'unexpected even subgroup');
        const n=G.filter(x=>normalizes(x,gens,S.keys));
        const neg=n.filter(u=>!pos.keys.has(key(u)));
        assert(n.length===12 && neg.length===6,'normalizing coset');
        const inversion=neg.every(u=>order(u)===2 && key(conj(u,z))===key(pow(z,2)));
        const central=neg.every(u=>[4,12].includes(order(u)) && key(conj(u,z))===key(z));
        assert(inversion || (central && neg.some(x=>order(x)===4)), 'normalizing coset orders');
        good.push({t:key(t), size:G.length, negativeOrders:neg.map(order).sort((a,b)=>a-b), inversion});
    }
    assert(seen.size===891,'all conjugacy classes considered');
    assert(name!=='I'||(good.length===2&&good[0].inversion!==good[1].inversion),'I cases');
    log({name,largerThreePart:bad,survivors:good});
}
