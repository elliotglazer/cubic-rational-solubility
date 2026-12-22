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
constexpr int q=343,N=37,L=111,K=16807,M=112,MAXD=30;
using Vec=array<u,M>;
w timesq[q][q],plusq[q][q],invq[q],p16[q],val[K][N],form[N][q],pt[N],in[N][q][q];
u dij[q][3],f[17][MAXD+1],invs[7]={0,1,4,5,2,3,6};
alignas(128) Vec interp[N][q];
w powq(w x,int n){w h=1;for(;n;n/=2,x=timesq[x][x])if(n&1)h=timesq[h][x];return h;}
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
        int c[17]={};
        for(int i=0;i<=16;++i)for(int k=MAXD;k>=0;--k)c[i]=plusq[f[i][k]][timesq[c[i]][x]];
        for(int t=0;t<q;++t){
            int h=0;
            for(int i=16;i>=0;--i)h=plusq[c[i]][timesq[h][t]];
            form[j][t]=h;
        }
        for(int a=0;a<q;++a)for(int b=0;b<q;++b){
            in[j][a][b]=!a?timesq[c[16]][p16[b]]:timesq[p16[a]][form[j][timesq[b][invq[a]]]];
        }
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
int main(int argc,char **argv){
    auto start=chrono::steady_clock::now();
    int mode=atoi(argv[1]),q1=atoi(argv[2]);
    int lim=argc>=4?atoi(argv[3]):1000000000;
    for(auto &g:f)for(int i=0;i<=(mode==3?MAXD:24);++i){int h;int r=scanf("%d",&h);assert(r==1);g[i]=h;}
    setup();
    int count=0,kept=0;
    for(int a=1;a<K&&count<lim;++a)if(monic(a)&&!(mode==1&&a%7)&&!(mode==2&&!(a%7))){
        array<w,N> av{},bv{};bool isA=(mode==0||mode==3);
        for(int j=0;j<N;++j){
            av[j]=!isA?val[a][j]:timesq[val[a][j]][plusq[pt[j]][6]];
            bv[j]=!isA?1:plusq[pt[j]][1];
        }
        int s1=2*invs[q1]*eval7(a,1)%7,s2=2*eval7(a,6)%7;
        int first=!isA?0:(7-a%7)%7,step=!isA?1:7;
        for(int b=first;b<K&&count<lim;b+=step){
            if(mode==2&&(eval7(b,1)!=s1||eval7(b,6)!=s2))continue;
            if(mode==3&&((q1+1)*eval7(b,q1)-(q1-1)*eval7(a,q1))%7)continue;
            ++count;
            Vec A{};
            for(int j=0;j<N;++j){
                int y=in[j][av[j]][timesq[bv[j]][val[b][j]]];
                const auto& row=interp[j][y];
                for(int k=0;k<M;++k)A[k]+=row[k];
            }
            for(auto &x:A)x%=7;
            if(mode!=3)for(int i=97;i<L;++i)assert(!A[i]);
            if(!possible(A))continue;
            if(oddpart(Poly(A.begin(),A.end())).size()>11)continue;
            printf("%d %d ",a,b);
            for(int i=0;i<L;++i)putchar('0'+A[i]);
            putchar('\n');++kept;
        }
    }
    fprintf(stderr,"mode %d rho %d tested %d odd survivors %d time %g\n",mode,q1,count,kept,chrono::duration<double>(chrono::steady_clock::now()-start).count());
}
