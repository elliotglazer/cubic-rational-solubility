#include "six_berl.hpp"
struct Wide{
    B l=0,h=0;
    Wide()=default;
    Wide(B l,B h=0):l(l),h(h){}
    Wide& operator^=(Wide a){l^=a.l;h^=a.h;return *this;}
    int bit(int j)const{return j<128?(l>>j)&1:(h>>(j-128))&1;}
    Wide shift(int i)const{
        if(!i)return *this;
        if(i>=128)return Wide(h>>(i-128));
        return Wide((l>>i)^(h<<(128-i)),h>>i);
    }
};
Wide wp(B a,B b){
    B x=prod(u(a),u(b)),y=prod(u(a>>64),u(b>>64)),z=prod(u(a),u(b>>64))^prod(u(a>>64),u(b));
    return Wide(x^(z<<64),y^(z>>64));
}
Wide masks[202];
void initMasks(){
    for(int i=0;i<=200;++i)for(int h=i;h<=200;++h)if((h&i)==i){
        if(h<128)masks[i].l|=B(1)<<h;
        else masks[i].h|=B(1)<<(h-128);
    }
}
B simplemod(Wide x,B m){
    int d=degree(m);
    while(x.h){
        int n=128+degree(x.h)-d;
        if(n>=128)x.h^=m<<(n-128);
        else{x.h^=m>>(128-n);x.l^=m<<n;}
    }
    return rem2(x.l,m);
}
B hasse(Wide x,int h,B m){
    assert(h<=200);
    x.l&=masks[h].l;x.h&=masks[h].h;
    return simplemod(x.shift(h),m);
}
template<size_t L,size_t K>
Wide numerator(const Sextic& A,const unsigned char (&terms)[L][K]){
    static_assert(K<=10&&K%2==0);
    Wide x;
    for(auto& t:terms){
        B a=1,b=1;
        for(int j=0;j<int(K)/2;++j){
            a=prod(u(a),A[t[j]])^(prod(u(a>>64),A[t[j]])<<64);
            b=prod(u(b),A[t[j+K/2]])^(prod(u(b>>64),A[t[j+K/2]])<<64);
        }
        x^=wp(a,b);
    }
    return x;
}
Wide berl(const Sextic& A,int d){
    switch(d){
    case 2:return numerator(A,terms2);
    case 3:return numerator(A,terms3);
    case 4:return numerator(A,terms4);
    case 5:return numerator(A,terms5);
    case 6:return numerator(A,terms6);
    }
    assert(false);return {};
}
struct Parts{
    int n=0;
    pair<B,int> t[16];
    void add(B a,int m){
        if(a!=1){
            assert(n<16);
            t[n++]={a,m};
        }
    }
};
Parts parts(B D){
    Parts r;
    if(D==1)return r;
    B a=gcd2(D,der(D)),b=div2(D,a);
    if(a!=1){
        auto j=parts(sqrt2(a));
        for(int i=0;i<j.n;++i){
            auto [f,h]=j.t[i];
            B g=gcd2(f,b);
            r.add(div2(f,g),2*h);r.add(g,2*h+1);
            b=div2(b,g);
        }
    }
    r.add(b,1);return r;
}
u inverse(u a,u m){
    assert(a&&a<m);
    u x=1,y=0,z=m;
    while(a!=1){
        assert(a);
        if(a<z){swap(a,z);swap(x,y);}
        int h=degree(a)-degree(z);
        a^=z<<h;x^=y<<h;
    }
    return rem2(x,m);
}
int local(B D,Wide N,B mod,int e){
    if(e==1){
        B a=hasse(N,1,mod),b=hasse(N,0,mod),c=rem2(der(D),mod);
        B v=simplemod(wp(c,c),mod);
        Wide z=wp(a,a);z^=wp(b,v);
        B m=simplemod(z,mod);
        return 2*(degree(mod)-degree(gcd2(mod,m)));
    }
    assert(degree(mod)<=50);
    Mod M(mod);
    auto sq=[&](u a){return u(M.times(a,a));};
    u dp[102]={},cp[202]={};
    for(int h=0;h<e&&e+h<=degree(D);++h)dp[h]=sq(hasse(Wide(D),e+h,mod));
    u b=inverse(dp[0],u(mod));assert(M.times(b,dp[0])==1);
    for(int j=0;j<2*e;++j){
        u a=hasse(N,j,mod);
        for(int h=1;h<=j/2;++h)if(dp[h])a^=M.times(dp[h],cp[2*e-j+2*h]);
        cp[2*e-j]=M.times(b,a);
    }
    int deg=0;
    u f=u(mod);
    for(int j=2*e-1;j>=1&&f!=1;j-=2){
        u a=cp[j];
        for(int h=2*j;h<=2*e;h*=2)a=sq(a)^cp[h];
        if(a){
            u g=gcd2(f,a);
            deg+=(j+1)*(degree(f)-degree(g));f=g;
        }
    }
    return deg;
}
int atInfinity(B D,Wide N,int maxdeg){
    int h=degree(D),e=maxdeg-h;
    if(e<=0)return 0;
    int cp[202]={};
    for(int j=0;j<2*e;++j){
        int x=N.bit(2*maxdeg-j);
        for(int k=1;k<=min(h,j/2);++k)if((D>>(h-k))&1)x^=cp[2*e-j+2*k];
        cp[2*e-j]=x;
    }
    for(int j=2*e-1;j>=1;j-=2){
        int x=cp[j];
        for(int h=2*j;h<=2*e;h*=2)x^=cp[h];
        if(x)return j+1;
    }
    return 0;
}
int total_conductor(const Sextic& A,int d,B D){
    int h=0;
    for(int i=0;i<=d;++i)h=max(h,degree(A[i]));
    int maxdeg=(d-1)*h;assert(maxdeg<=100&&degree(D)<=maxdeg);
    auto P=parts(D);Wide N=berl(A,d);
    int a=atInfinity(D,N,maxdeg);
    for(int i=0;i<P.n;++i){
        if(a>2*d)return a;
        auto [m,e]=P.t[i];a+=local(D,N,m,e);
    }
    return a;
}
struct AutoMasks{AutoMasks(){initMasks();}} autoMasks;
