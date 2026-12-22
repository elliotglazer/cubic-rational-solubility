// Reproduce the real-place refinement of Weyl-prime-to-three.md (21 December).
// Run with node real-Weyl-lifts.mjs. No file I/O or dependencies.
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


const involutions=W.all.filter(t=>order(t)===2);
assert(involutions.length===891, "involutions");
// If a generated subgroup and its assigned generator signs work, return
// its signed element list. Discard a negative involution in N_W(S),
// an inconsistent sign, or a 3-part strictly larger than S.
function candidate(gens,S,N2) {
    const l=[[I,1]], d=new Map([[key(I),1]]);
    for(const [u,e] of l) for(const [v,f] of gens) {
        const y=mul(u,v), k=key(y), sign=e*f;
        if(d.has(k)) { if(d.get(k)!==sign)return; continue; }
        if(sign===-1&&N2.has(k))return;
        d.set(k,sign);
        l.push([y,sign]);
    }
    if(l.length%(3*S.all.length)===0)return;
    return {l,d,gens};
}
for(const [name,genes] of Object.entries(types)) {
    if(["support1","support2","Zero"].includes(name)) continue;
    const S=groups[name], N=W.all.filter(x=>normalizes(x,genes,S.keys));
    assert(N.length===sizes[name],"normalizer size");
    const N2=new Set(N.filter(x=>order(x)===2).map(key));
    const seenX=new Set(), reps=[];
    for(const x of N) {
        const ord=order(x);
        if(ord<=2||ord&(ord-1)||seenX.has(key(x)))continue;
        // Conjugate by N and replace x by any generator of <x>.
        for(const y of N) for(let i=1;i<ord;i+=2)seenX.add(key(conj(y,pow(x,i))));
        const T0=subgroup([...genes,x,...N.filter(y=>key(mul(x,y))===key(mul(y,x)))]);
        const seenT=new Set(), examples=[];
        let count=0;
        for(const t of involutions) {
            if(seenT.has(key(t)))continue;
            ++count;
            // T0 preserves S and its coset Sx by conjugation.
            for(const q of T0.all)seenT.add(key(conj(q,t)));
            const signed=genes.map(u=>[u,1]).concat([[x,-1],[t,-1]]);
            const H0=candidate(signed,S,N2);
            if(!H0)continue;
            examples.push({t:key(t),order:H0.l.length});
            reps.push(H0);
        }
        assert(seenT.size===involutions.length,"t orbits");
        log({name,ord,x:key(x),n_t:count,examples});
    }
    if(name!=="I") {assert(!reps.length,"non-scalar exception");continue;}
    // Enumerate signed supergroups. For each new generator it suffices
    // to test one member of a double coset, with both assigned signs.
    const signatures=new Set();
    const sig=U=>U.l.map(([y,d])=>key(y)*d).sort().join(",");
    for(const U of reps)signatures.add(sig(U));
    for(const U of reps) {
        const seen=new Set(U.d.keys());
        for(const y of W.all) {
            if(seen.has(key(y)))continue;
            for(const [u] of U.l)for(const [v] of U.l)seen.add(key(prod(u,y,v)));
            for(const sign of [-1,1]) {
                const T=candidate([...U.gens,[y,sign]],S,N2);
                if(!T||signatures.has(sig(T)))continue;
                signatures.add(sig(T));reps.push(T);
            }
        }
        assert(seen.size===W.all.length,"double cosets");
    }
    const bySize=new Map();
    for(const U of reps) {
        const orig=bySize.get(U.l.length);
        if(orig) {
            assert(N.some(n=>U.gens.every(([w,d])=>orig.d.get(key(conj(n,w)))===d)),
                   "multiple signed groups of same size");
            continue;
        }
        bySize.set(U.l.length,U);
        const four=N.filter(y=>U.d.get(key(y))===-1&&order(y)===4);
        assert(four.length>0&&four.every(y=>key(conj(y,z))===key(z)),"negative fourths");
        const fixed=four.find(y=>key(mul(y,y))===key(s));
        assert(fixed,"representative squaring to negative transposition");
        const n3=U.l.filter(([w])=>order(w)===3).length;
        const nc=subgroup(U.l.map(([w])=>conj(w,z))).all.length;
        assert(n3===8&&nc===24,"order-three statistics");
        log({order:U.l.length,gens:U.gens.map(([w,d])=>[key(w),d]),n3,nc,
             negativeFour:four.length,representative:key(fixed)});
    }
    assert([...bySize.keys()].sort((i,j)=>i-j).join(",")==="48,96,192","group sizes");
}
