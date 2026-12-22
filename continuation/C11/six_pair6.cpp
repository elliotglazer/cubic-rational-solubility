#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdint>
using namespace std;
constexpr int q=121,p=11;
int plusq[q][q],mulq[q][q],invq[q],nq[q];
int pq(int a,int k){int w=1;for(int i=0;i<k;++i)w=mulq[w][a];return w;}
struct Poly{
    int d=-1,a[40]={};
    Poly()=default;
    Poly(initializer_list<int> t){for(int u:t)a[++d]=u;trim();}
    void trim(){while(d>=0&&!a[d])--d;}
    int operator[](int i)const{return i>d?0:a[i];}
};
Poly operator+(const Poly &f,const Poly& g){
    Poly t;t.d=max(f.d,g.d);
    for(int i=0;i<=t.d;++i)t.a[i]=plusq[f[i]][g[i]];
    t.trim();return t;
}
Poly operator*(const Poly &f,const Poly &g){
    Poly t;if(f.d<0||g.d<0)return t;t.d=f.d+g.d;assert(t.d<40);
    for(int i=0;i<=f.d;++i)if(f[i])for(int j=0;j<=g.d;++j)t.a[i+j]=plusq[t[i+j]][mulq[f[i]][g[j]]];
    return t;
}
Poly operator*(int c,const Poly& f){
    Poly t;t.d=f.d;for(int i=0;i<=f.d;++i)t.a[i]=mulq[c][f[i]];t.trim();return t;
}
int eval(const Poly &f,int x){
    int y=0;for(int i=f.d;i>=0;--i)y=plusq[mulq[x][y]][f[i]];return y;
}
bool possible(Poly f){
    int d=f.d;
    if(d<=4)return true;
    Poly g;g.d=d-1;
    for(int i=0;i<d;++i)g.a[i]=mulq[f[i+1]][(i+1)%11];
    g.trim();
    int m=(d-3)/2;
    while(g.d>=m){
        while(f.d>=g.d){
            int j=f.d-g.d,a=nq[mulq[f[f.d]][invq[g[g.d]]]];
            for(int i=0;i<=g.d;++i)f.a[i+j]=plusq[f[i+j]][mulq[a][g[i]]];
            f.trim();
        }
        swap(f,g);
    }
    return g.d<0;
}
int chi[q],Rval[q];
uint8_t test[q][q][q];
using Mask=array<uint64_t,4>;
Mask masks[q][3];
bool linear(const array<int,q>& x,const array<int,q>& y,int c){
    Mask M;M.fill(~uint64_t(0));
    for(int i=0;i<q;++i){
        int u=plusq[y[i]][mulq[c][Rval[i]]];
        auto& r=masks[i][test[i][x[i]][u]];
        uint64_t a=0;
        for(int j=0;j<4;++j)a|=M[j]&=r[j];
        if(!a)return false;
    }
    return true;
}
bool prime(Poly f,Poly g){
    while(g.d>=0){
        while(f.d>=g.d){
            int j=f.d-g.d,a=nq[mulq[f[f.d]][invq[g[g.d]]]];
            for(int i=0;i<=g.d;++i)f.a[i+j]=plusq[f[i+j]][mulq[a][g[i]]];
            f.trim();
        }
        swap(f,g);
    }
    return f.d==0;
}
int main(){
    for(int i=0;i<q;++i)for(int j=0;j<q;++j){
        int a=i%p,b=i/p,c=j%p,d=j/p;
        plusq[i][j]=(a+c)%p+p*((b+d)%p);
        mulq[i][j]=(a*c+7*b*d)%p+p*((a*d+b*c)%p);
    }
    for(int i=0;i<q;++i){invq[i]=pq(i,q-2);nq[i]=mulq[i][10];if(i)assert(mulq[i][invq[i]]==1);}
    Poly R{1,0,3},K=6*R+Poly{2},N=7*(R*R*R);
    for(int i=0;i<q;++i)chi[i]=!i?0:pq(i,60)==1?1:2;
    for(int z=0;z<q;++z){
        int a=eval(K,z),b=eval(N,z);Rval[z]=eval(R,z);
        for(int x=0;x<q;++x)for(int y=0;y<q;++y){
            int L=plusq[pq(x,3)][mulq[a][pq(y,3)]];
            test[z][x][y]=chi[plusq[mulq[pq(x,3)][pq(L,2)]][mulq[b][pq(y,9)]]];
        }
        for(int i=0;i<=q;++i){
            int e=i==q?1:chi[plusq[z][nq[i]]];
            for(int j=0;j<=1;++j){
                int idx=2*i+j;
                uint64_t bit=uint64_t(1)<<(idx%64);
                masks[z][0][idx/64]|=bit;
                if(e)masks[z][j?3-e:e][idx/64]|=bit;
            }
        }
    }
    int ct[2]={},loose[2]={},bad[2]={};
    for(int i=0;i<q;++i)for(int j=0;j<q;++j)for(int k=0;k<q;++k){
        Poly X{i,j,k,1};
        if(!eval(X,11)||!eval(X,110))continue;
        Poly Y0=invq[64]*Poly{plusq[i][mulq[7][k]],plusq[j][7]};
        for(int z:{11,110})assert(eval(X,z)==mulq[64][eval(Y0,z)]);
        int sf=prime(X,Poly{j,mulq[2][k],3});
        array<int,q> x,y;
        if(sf)for(int z=0;z<q;++z){x[z]=eval(X,z);y[z]=eval(Y0,z);}
        for(int c=0;c<q;++c){
            ++ct[sf];
            if(sf&&!linear(x,y,c))continue;
            ++loose[sf];
            Poly Y=Y0+c*R;
            if(!prime(X,Y))continue;
            Poly A=X*X*X,B=Y*Y*Y,L=A+K*B;
            Poly F=X*(A*L*L+N*B*B*B);
            if(possible(F)){
                if(++bad[sf]<=20)printf("%d %d %d %d\n",i,j,k,c);
            }
        }
    }
    for(int i=0;i<=1;++i)printf("s=%d tested %d loose %d kept %d\n",2*i+1,ct[i],loose[i],bad[i]);
}
