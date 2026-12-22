// Degree two on the quotient, b=1 projection.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
using namespace std;
int p,invp[1000];
struct poly {
    int d=-1;
    int a[30]={};
    poly()=default;
    poly(initializer_list<int> s){for(int z:s)a[++d]=(p+z%p)%p;trim();}
    void trim(){while(d>=0&&!a[d])--d;}
    int operator[](int i)const{return i>d?0:a[i];}
};
poly operator+(const poly &x,const poly &y){
    poly t;t.d=max(x.d,y.d);
    for(int i=0;i<=t.d;++i)t.a[i]=(x[i]+y[i])%p;
    t.trim();return t;
}
poly operator*(const poly& x,const poly& y){
    poly t;if(x.d<0||y.d<0)return t;t.d=x.d+y.d;assert(t.d<30);
    for(int i=0;i<=x.d;++i)if(x[i])for(int j=0;j<=y.d;++j)t.a[i+j]+=x[i]*y[j];
    for(int i=0;i<=t.d;++i)t.a[i]%=p;
    t.trim();return t;
}
poly operator*(int c,const poly& x){
    poly t;t.d=x.d;c=(p+c%p)%p;
    for(int i=0;i<=t.d;++i)t.a[i]=c*x[i]%p;
    t.trim();return t;
}
poly divide(poly a,const poly &b,bool rem){
    assert(b.d>=0);poly t;t.d=a.d-b.d;
    while(a.d>=b.d){
        int j=a.d-b.d,c=t.a[j]=a[a.d]*invp[b[b.d]]%p;
        for(int i=0;i<=b.d;++i)a.a[j+i]=(a[j+i]+(p-c)*b[i])%p;
        a.trim();
    }
    if(rem)return a;
    assert(a.d<0);return t;
}
poly pgcd(poly a,poly b){
    while(b.d>=0){poly c=divide(a,b,true);a=b;b=c;}
    return a;
}
poly oddpart(const poly& a){
    if(a.d<1)return a;
    poly b;b.d=a.d-1;
    for(int i=0;i<=b.d;++i)b.a[i]=(i+1)*a[i+1]%p;
    b.trim();
    if(b.d<0){
        for(int i=0;i<=a.d;i+=p)b.a[++b.d]=a[i];
        return oddpart(b);
    }
    poly g=pgcd(a,b);
    if(!g.d)return a;
    poly x=divide(a,g,false),y=oddpart(g),z=pgcd(x,y);
    return divide(x,z,false)*divide(y,z,false);
}
int oddcount(const poly &F){
    int d=oddpart(F).d;return d<0?-1:d+d%2;
}
int main(int argc,char **argv){
    p=atoi(argv[1]);assert(p>=5&&p<1000&&p%3==2);
    for(int i=1;i<p;++i){for(int j=1;j<p;++j)if(i*j%p==1)invp[i]=j;assert(invp[i]);}
    poly H{-9,0,0,1},T{0,0,0,1};
    int count=0,kept=0,exceptions=0;
    for(int a=0;a<p;++a){
        int J=(3*a*a+1)%p;assert(J!=0);
        for(int i=0;i<p*p*p*p;++i){
            ++count;
            poly L{i%p,i/p%p,i/p/p%p,i/p/p/p};
            poly D=H*H+(-12)*(L*L)+(-12*a)*(L*H);
            int d=oddcount(D);
            if(d>4)continue;
            poly B=(6*a)*L+(-1)*H;
            poly C=3*(L*L);
            poly U=T*(B*B+(-J)*C+(-12*J)*B+poly{36*J*J});
            poly V=T*C*(B+poly{-12*J})+(-4*J*J)*H;
            poly N=C*U*U+(-1)*(B*U*V)+J*(V*V);
            int w=oddcount(N);
            if(w>4||(w>0&&d>2))continue;
            ++kept;
            if(D.d<0||L.d<0)continue;
            ++exceptions;
            if(exceptions<36)printf("%d : %d %d %d %d d=%d w=%d\n",a,L[0],L[1],L[2],L[3],d,w);
        }
    }
    printf("p %d tested %d kept %d exceptions %d\n",p,count,kept,exceptions);
}
