#define main norms_driver
#include "six_norm2.cpp"
#undef main
// Polynomial binary arithmetic. The modulus has degree 1 to 100.
struct Mod{
    B z;
    u g;
    int n;
    Mod(B K):z(K),n(degree(K)){
        assert(n>0&&n<=110);
        B v=K>>max(0,n-63);int m=min(n,63);
        B X=B(1)<<(m+63);g=0;
        for(int j=degree(X)-m;j>=0;j=degree(X)-m){
            X^=v<<j;g|=u(1)<<j;
        }
        assert(g>>63);
    }
    B times(B x,u y)const{
        B p=prod(u(x),y),q=prod(u(x>>64),y);
        u high=u(p>>(n-1))^(n>64?u(q>>(n-65)):n==1?0:u(q<<(65-n)));
        u quotient=prod(high,g)>>64;
        B t=p^(q<<64)^prod(quotient,u(z))^(prod(quotient,u(z>>64))<<64);
        assert(!(t>>n));
        return t;
    }
};
u compact(u a){
    a&=0x5555555555555555ULL;
    a=(a|(a>>1))&0x3333333333333333ULL;
    a=(a|(a>>2))&0x0f0f0f0f0f0f0f0fULL;
    a=(a|(a>>4))&0x00ff00ff00ff00ffULL;
    a=(a|(a>>8))&0x0000ffff0000ffffULL;
    return (a|(a>>16))&0xffffffffULL;
}
B sqrt2(B a){
    assert(!der(a));return compact(a)|(compact(a>>64)<<32);
}
B radical(B a){
    assert(a);
    if(a==1)return a;
    B b=gcd2(a,der(a)),u=div2(a,b);
    if(b==1)return u;
    B c=radical(sqrt2(b)),g=gcd2(u,c);
    return div2(prod(uint64_t(u),uint64_t(c)),g);
}
// Return true if more than d distinct base values carry smooth ramification.
bool excess(const Sextic& f,int d,B D,u U,u V,bool all){
    if(!U)return false;
    B K=sqfreeodd(D);
    if(!all&&degree(K)<=d)return false;
    if(all){
        B a=gcd2(D,der(D));
        B b=radical(sqrt2(a));
        B h=div2(b,gcd2(K,b));
        K=prod(u(K),u(h))^(prod(u(K>>64),u(h))<<64);
    }
    K=div2(K,gcd2(K,U));
    if(degree(K)<=d)return false;
    Mod M(K);
    B J=0,H=1;
    for(int j=d;j>=0;--j){
        u g=(f[j]&AA)>>1;
        J=M.times(J,V)^M.times(H,small(g,g));
        if(j)H=M.times(H,U);
    }
    return degree(K)-degree(gcd2(K,J))>d;
}
B resultant(const Sextic& A,int n,u& U,u& V){
    u a=A[0],b=A[1],c=A[2],d=A[3],e=A[4],f=A[5],g=A[6];
    auto triple=[](u a,u b,u c){return small(small(a,b),c);};
    switch(n){
      case 6:
        U=triple(f,f,c)^triple(f,e,d)^triple(g,d,d)^triple(g,b,f);
        V=triple(f,f,a)^triple(f,e,b)^triple(g,b,d);
        return A.halfdisc();
      case 5:
        U=small(c,f)^small(e,d);V=small(a,f)^small(e,b);
        return prod(V,V)^prod(U,small(a,d)^small(c,b));
      case 4:U=d;V=b;return triple(a,d,d)^triple(c,d,b)^triple(e,b,b);
      case 3:U=d;V=b;return small(a,d)^small(c,b);
      case 2:U=c;V=a;return b;
    }
    assert(false);return 0;
}
struct Trial2:Bundle{
    bool sawzero=false;
    long long counts[8]={};
    int classify(Sextic A){
        int d=6;
        while(d>=0&&!A.c[d])--d;
        if(d<0)return 0;
        int m=0;while(!A.c[m])++m;
        for(int j=0;j<=d-m;++j)A.c[j]=A.c[j+m];
        d-=m;
        if(d<=1)return 1;
        bool power=false;
        for(;;){
            bool odd=false;
            for(int j=1;j<=d;j+=2)if(A.c[j])odd=true;
            if(odd)break;
            power=true;
            d/=2;for(int j=0;j<=d;++j)A.c[j]=A.c[j*2];
            if(d<=1)return 1;
        }
        u U,V;
        B D=resultant(A,d,U,V);
        if(!D)return 2;
        if(excess(A,d,D,U,V,false))return 6;
        if(excess(A,d,D,U,V,true))return 7;
        reverse(A.c,A.c+d+1);
        B D1=resultant(A,d,U,V);
        assert(D1==D);
        if(excess(A,d,D1,U,V,true))return 7;
        return power?3:d<6?4:5;
    }
    void evaluate(int id){
        int m=basis.size();Sextic z;fill(counts,counts+8,0);
        for(int i=1,h=0;i<(1<<m);++i){
            int j=__builtin_ctz(i);
            z^=V[j][j];
            for(int f=h&~(1<<j);f;f&=f-1)z^=V[j][__builtin_ctz(f)];
            h^=1<<j;
            counts[classify(z)]++;
        }
        cout<<id<<' '<<m;
        for(u z:counts)cout<<' '<<z;
        cout<<'\n';
    }
};
int main(){
    init();
    ifstream inp("six_max2.in"),out("six_max2.out");
    int id;Trial2 t;
    while(inp>>id>>t.a>>t.b>>t.c>>t.d>>t.be>>t.pp>>t.mm>>t.j>>t.q>>t.w>>t.r>>t.v){
        t.start();t.read(out,id);t.evaluate(id);
    }
    return 0;
}
