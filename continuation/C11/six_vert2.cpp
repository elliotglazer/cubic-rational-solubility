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
// Split M into a separable form and a form in z^2. Each has low-genus factors.
int normalize(Sextic& A,int d){
    while(d>=0&&!A[d])--d;
    if(d<=0)return d;
    int off=0;while(!A[off])++off;
    for(int i=0;i<=d-off;++i)A.c[i]=A.c[i+off];
    d-=off;
    B g=A[0];
    for(int i=1;i<=d&&g!=1;++i)g=gcd2(g,A[i]);
    if(g!=1)for(int i=0;i<=d;++i)A.c[i]=div2(A[i],g);
    for(;;){
        u z=0;for(int i=0;i<=d;++i)z|=A[i];
        if(z==1||(z&AA))break;
        for(int i=0;i<=d;++i)A.c[i]=compact(A[i]);
    }
    return d;
}
int split(Sextic& A,int d,Sextic& Q){
    // D=0 and constant and leading coefficients nonzero.  Q denotes gcd(A_even,A_odd).
    u U,V;
    assert(!resultant(A,d,U,V));
    if(!A[1]&&(d<3||!A[3])&&(d<5||!A[5])){
        for(int i=0;i<=d/2;++i)Q.c[i]=A[2*i];
        A.c[0]=1;return d/2;
    }
    int h=1;
    if(U){
        auto g=gcd2(U,V);
        Q.c[0]=div2(V,g);Q.c[1]=div2(U,g);
    }else if(d==3){
        auto g=gcd2(A[0],A[2]);Q.c[0]=div2(A[0],g);Q.c[1]=div2(A[2],g);
    }else{
        assert(d>=5&&A[5]);
        Q.c[0]=A[1];Q.c[1]=A[3];Q.c[2]=A[5];
        B g=gcd2(gcd2(A[1],A[3]),A[5]);
        for(int i=0;i<3;++i)Q.c[i]=div2(Q[i],g);
        h=2;
    }
    assert(Q[h]&&Q[0]);
    // Synthetic exact division over F2[u]. Do not change u powers in Q yet.
    B rem[7]={};
    for(int i=0;i<=d;++i)rem[i]=A[i];
    for(int i=d;i>=2*h;--i){
        u x=div2(rem[i],Q[h]);assert(x<(1<<21));
        A.c[i-2*h]=x;
        for(int l=0;l<h;++l)rem[i-2*h+2*l]^=prod(x,Q[l]);
    }
    for(int i=0;i<2*h;++i)assert(!rem[i]);
    return h;
}
#include "six_as.hpp"
int judge(Sextic A,int d,int depth=0){
    d=normalize(A,d);
    assert(d>=0&&depth<8);
    if(d<2)return d;
    u U,V;
    B D=resultant(A,d,U,V);
    if(!D){
        Sextic Q;
        int h=split(A,d,Q);
        int a=judge(A,d-2*h,depth+1);
        if(a>=7)return a;
        return max(a,judge(Q,h,depth+1));
    }
    if(excess(A,d,D,U,V,false))return 7;
    if(excess(A,d,D,U,V,true))return 8;
    reverse(A.c,A.c+d+1);B D1=resultant(A,d,U,V);
    assert(D1==D);
    if(excess(A,d,D1,U,V,true))return 8;
    if(total_conductor(A,d,D)>2*d)return 9;
    return d;
}
#include "six_contact2.hpp"
struct Trial2:Bundle{
    long long counts[16]={};
    int vertical(const Sextic& A){
        u g=0;int upper=-999,lower=999;
        for(int m=0;m<=6;++m)if(A[m]){
            upper=max(upper,degree(A[m])+m);
            lower=min(lower,3*__builtin_ctzll(A[m])-m);
            g=gcd2(g,A[m]);
        }
        assert(g&&upper<=2*(be+j)&&lower>=-2*v);
        g>>=__builtin_ctzll(g);
        bool one=false;
        while(!__builtin_parityll(g)){g=div2(g,3);one=true;}
        if(g!=1)return 12;
        bool infinity=upper<2*(be+j),zero=lower>-2*v;
        if(one&&infinity)return 13;
        if((one||infinity)&&zero)return 14;
        if(one||infinity||zero)return 15;
        return 0;
    }
    void evaluate(int id){
        int m=basis.size();Sextic z;fill(counts,counts+16,0);
        for(int i=1,h=0;i<(1<<m);++i){
            int j=__builtin_ctz(i);
            z^=V[j][j];
            for(int f=h&~(1<<j);f;f&=f-1)z^=V[j][__builtin_ctz(f)];
            h^=1<<j;
            int r=judge(z,6);
            if(r<7)r=max(r,supported(z));
            if(r<7)r=max(r,vertical(z));
            counts[r]++;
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
