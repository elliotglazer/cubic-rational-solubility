// Finite check for Weyl-prime-to-three.md. No dependencies, input, or file I/O.
// Run: node Weyl-prime-to-three.mjs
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
for(const [name,gens] of Object.entries(types)) {
    for(const [other,grp] of Object.entries(groups)) {
        if(name>=other || groups[name].all.length!==grp.all.length) continue;
        assert(!W.all.some(x=>normalizes(x,gens,grp.keys)),name+' conjugate to '+other);
    }
}
assert(W.all.some(x=>normalizes(x,[p],groups.support2.keys)),'pure p');
assert(W.all.some(x=>normalizes(x,[z,p],groups.A.keys)),'I times p');
const labels=new Map();
for(let j=0;j<8;++j) for(let i=0;i<3;++i) for(let t=0;t<2;++t) {
    const signs=b.map((_,m)=>j&(1<<m)?'-':'+').join('');
    const x=prod(...b.filter((_,m)=>j&(1<<m)),pow(p,i),pow(s,t));
    labels.set(key(x),signs+['','p','p2'][i]+(t?'s':''));
}
for(const [name,gens] of Object.entries(types)) {
    const N=W.all.filter(x=>normalizes(x,gens,groups[name].keys));
    assert(N.length===sizes[name],'normalizer of '+name);
    const seen=new Set(), classes=[];
    for(const x of N) {
        const ord=order(x);
        if(![2,4,8].includes(ord) || seen.has(key(x))) continue;
        const cls=new Map(N.map(y=>{const w=conj(y,x);return [key(w),w];}));
        for(const k of cls.keys()) seen.add(k);
        const monLabels=Array.from(cls.keys(),k=>labels.get(k)).filter(Boolean);
        const scalarImage=key(conj(x,z));
        const scalarAction=scalarImage===key(z)?'+':scalarImage===key(pow(z,2))?'-':'other';
        const oddPowers=[1,3,5,7].filter(j=>cls.has(key(pow(x,j))));
        classes.push({ord,size:cls.size,monLabels,scalarAction,oddPowers,
                      nonmonomialRepresentative:monLabels.length?undefined:key(x)});
    }
    log({name,order:groups[name].all.length,normalizer:N.length,
         monomialNormalizer:N.filter(x=>M.keys.has(key(x))).length,classes});
}
