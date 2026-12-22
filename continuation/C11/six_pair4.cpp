#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
using namespace std;
constexpr int q=121,p=11;
int plusq[q][q],mulq[q][q],invq[q],nq[q];
int pq(int a,int k){int w=1;for(int i=0;i<k;++i)w=mulq[w][a];return w;}
struct Poly{
    int d=-1,a[30]={};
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
    Poly t;if(f.d<0||g.d<0)return t;t.d=f.d+g.d;assert(t.d<30);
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
int main(){
    for(int i=0;i<q;++i)for(int j=0;j<q;++j){
        int a=i%p,b=i/p,c=j%p,d=j/p;
        plusq[i][j]=(a+c)%p+p*((b+d)%p);
        mulq[i][j]=(a*c+7*b*d)%p+p*((a*d+b*c)%p);
    }
    for(int i=0;i<q;++i){invq[i]=pq(i,q-2);nq[i]=mulq[i][10];if(i)assert(mulq[i][invq[i]]==1);}
    Poly R{1,0,3},K=6*R+Poly{2},N=7*(R*R*R);
    int ct=0,bad=0;
    for(int i=0;i<q;++i)for(int j=0;j<q;++j)for(int k=0;k<q;++k){
        Poly Y{i,j,k};
        if(!eval(Y,11)||!eval(Y,110))continue;
        ++ct;
        Poly X=64*Y+R,A=X*X*X,B=Y*Y*Y,L=A+K*B;
        Poly F=X*(A*L*L+N*B*B*B);
        if(possible(F)){
            if(++bad<=20)printf("%d %d %d\n",i,j,k);
        }
    }
    printf("p=11^2 tested %d retained %d\n",ct,bad);
}
