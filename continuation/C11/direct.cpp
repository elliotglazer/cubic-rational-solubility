// Enumerate F_7 parameter pairs by exact interpolation in F_343.
#include <array>
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <vector>
using namespace std;
using u=uint8_t;
using w=uint16_t;
constexpr int q=343,N=57,L=171,K=16807,M=176,MAXD=106;
using Vec=array<u,M>;
w timesq[q][q],plusq[q][q],invq[q],p16[q],val[K][N],form[N][q],pt[N],in[N][q][q];
u dij[q][3],f[17][MAXD+1],invs[7]={0,1,4,5,2,3,6};
alignas(128) Vec interp[N][q];
w powq(w x,int n){w h=1;for(;n;n/=2,x=timesq[x][x])if(n&1)h=timesq[h][x];return h;}
#include "direct.h"
void setup(){
    for(int i=0;i<q;++i){dij[i][0]=i%7;dij[i][1]=i/7%7;dij[i][2]=i/49;}
    for(int i=0;i<q;++i)for(int j=0;j<q;++j){
        int a[5]={},h=0;
        for(int k=2;k>=0;--k){
            h=7*h+(dij[i][k]+dij[j][k])%7;
            for(int l=0;l<3;++l)a[k+l]+=dij[i][k]*dij[j][l];
        }
        plusq[i][j]=h;
        timesq[i][j]=(a[0]+2*a[3])%7+7*((a[1]+2*a[4])%7)+49*(a[2]%7);
    }
    int n=0;
    for(int i=1;i<q;++i){
        invq[i]=powq(i,q-2);p16[i]=powq(i,16);assert(timesq[i][invq[i]]==1);
        if(n<N&&i<powq(i,7)&&i<powq(i,49))pt[n++]=i;
    }
    assert(n==N);
    int A[L][2*L]={};
    for(int j=0;j<N;++j){
        int x=pt[j],p=1;
        for(int k=0;k<L;++k,p=timesq[p][x])for(int t=0;t<3;++t)A[3*j+t][k]=dij[p][t];
        for(int v=0;v<K;++v){
            int h=0;
            for(int d=2401;d;d/=7)h=plusq[timesq[x][h]][v/d%7];
            val[v][j]=h;
        }
        fast[j]=setupForm(j,x);
    }
    for(int i=0;i<L;++i)A[i][L+i]=1;
    for(int i=0;i<L;++i){
        int k=i;while(k<L&&!A[k][i])++k;assert(k<L);
        swap(A[i],A[k]);
        int t=invs[A[i][i]];
        for(int a=0;a<2*L;++a)A[i][a]=A[i][a]*t%7;
        for(int j=0;j<L;++j)if(j!=i){
            int z=A[j][i];
            for(int a=0;a<2*L;++a)A[j][a]=(A[j][a]+(7-z)*A[i][a])%7;
        }
    }
    for(int j=0;j<N;++j)for(int y=0;y<q;++y)for(int k=0;k<L;++k){
        int a=0;for(int t=0;t<3;++t)a+=A[k][L+3*j+t]*dij[y][t];interp[j][y][k]=a%7;
    }
}
int degree(const u*a,int d){while(d>=0&&!a[d])--d;return d;}
bool possible(const Vec &h){
    int d=degree(h.data(),L-1);
    if(d<=10)return true;
    // gcd degree >= ceil((d-10)/2) is necessary.
    int goal=(d-9)/2;
    Vec a0=h,b0={};
    u *a=a0.data(),*b=b0.data();
    int n=d,m=d-1;
    for(int i=0;i<L-1;++i)b[i]=((i+1)*h[i+1])%7;
    m=degree(b,m);
    while(m>=goal){
        while(n>=m){
            u c=7-(a[n]*invs[b[m]])%7;
            u *x=a+(n-m);
            for(int i=0;i<=m;++i)x[i]=(x[i]+c*b[i])%7;
            n=degree(a,n-1);
        }
        swap(n,m);swap(a,b);
    }
    return m<0;
}
int eval7(int a,int s){
    int v=0;for(int d=2401;d;d/=7)v=(s*v+a/d%7)%7;return v;
}
bool monic(int a){while(a>=7)a/=7;return a==1;}
#include "seven_odd.h"

int total=0,kept=0;
void visit(){
    int a=0,b=0;
    for(int i=4;i>=0;--i){
        int g=0,h=0;
        for(int j=0;j<n;++j)g+=v[j]*B[j][i],h+=v[j]*B[j][i+5];
        a=7*a+g%7;b=7*b+h%7;
    }
    assert(a||b);++total;
    Vec A{};
    for(int j=0;j<N;++j){
        if(j==40)for(auto &x:A)x%=7;
        int y=fast[j]?in[j][val[a][j]][val[b][j]]:evalDirect(j);
        const auto& row=interp[j][y];
        for(int k=0;k<M;++k)A[k]+=row[k];
    }
    for(auto &x:A)x%=7;
    for(int i=8*dmax+1;i<L;++i)assert(A[i]==0);
    if(!possible(A))return;
    if(oddpart(Poly(A.begin(),A.end())).size()>11)return;
    printf("%d %d ",a,b);for(int i=0;i<n;++i)putchar(48+v[i]);putchar(32);
    for(int i=0;i<L;++i)putchar('0'+A[i]);
    putchar(10);++kept;
}
void search(int z,int k){
    if(k==n){if(z)visit();return;}
    for(v[k]=0;v[k]<(z?7:2);++v[k])search(z||v[k],k+1);
}
int main(){
    auto start=chrono::steady_clock::now();
    int d;int c=scanf("%d%d",&n,&d);assert(c==2&&n>0&&n<=10&&d<=18);
    for(int j=0;j<n;++j)for(auto &x:B[j]){int r=scanf("%d",&x);assert(r==1&&x>=0&&x<7);}
    dmax=d;
    for(int i=0;i<n;++i)for(int j=i;j<n;++j)for(int m=0;m<6;++m)for(int k=0;k<=d;++k){
        int h;int r=scanf("%d",&h);assert(r==1&&h>=0&&h<7);bil[i][j][k][m]=bil[j][i][k][m]=h;
    }
    setup();
    fprintf(stderr,"fast %ld ",std::count(fast,fast+N,true));
    search(0,0);
    fprintf(stderr,"dim %d degree %d tested %d odd survivors %d time %g\n",n,d,total,kept,chrono::duration<double>(chrono::steady_clock::now()-start).count());
}
