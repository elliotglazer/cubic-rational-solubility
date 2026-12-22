// Horizontal rational components of t-degree four, fixed by Frobenius.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
using namespace std;
constexpr int p=11;int invp[1000];
struct poly {
    int d=-1;
    int a[64]={};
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
    poly t;if(x.d<0||y.d<0)return t;t.d=x.d+y.d;assert(t.d<64);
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
constexpr int q=121;
int add[q][q],mul[q][q],inv[q],neg[q],fro[q],Hs[3];
int powq(int a,int z){int b=1;for(;z;z/=2,a=mul[a][a])if(z&1)b=mul[b][a];return b;}
int quo(int a,int b){assert(b);return mul[a][inv[b]];}
void setup(){

    for(int i=0;i<q;++i)for(int j=0;j<q;++j){
        int a=i%p,b=i/p,c=j%p,d=j/p;
        add[i][j]=(a+c)%p+p*((b+d)%p);
        mul[i][j]=(a*c+7*b*d)%p+p*((a*d+b*c)%p);
    }
    int n=0;
    for(int i=0;i<q;++i){
        inv[i]=powq(i,q-2);if(i)assert(mul[i][inv[i]]==1);
        neg[i]=mul[10][i];fro[i]=powq(i,11);if(i<p)invp[i]=inv[i];
        if(powq(i,3)==9)Hs[n++]=i;
    }
    assert(n==3&&Hs[0]<p&&Hs[1]>=p&&Hs[2]==fro[Hs[1]]);
}
int moeb(int x,int a,int b){
    // fixes +/-rho: [[a,7b],[b,a]]
    return quo(add[mul[a][x]][7*b%p],add[mul[b][x]][a]);
}
bool rep(int x){
    if(x<p||x==p||x==10*p)return false;
    for(int i=0;i<=p;++i)if(moeb(x,i==p?1:i,i==p?0:1)<x)return false;
    return true;
}
using Row=array<int,10>;
using Mat=vector<Row>;
Mat kernel(Mat T,int n){
    int r=0;
    vector<int>P;Mat H;
    for(int j=0;j<n;++j){
        int k=r;while(k<(int)T.size()&&!T[k][j])++k;
        if(k==(int)T.size()){Row v{};v[j]=1;H.push_back(v);continue;}
        swap(T[k],T[r]);int c=invp[T[r][j]];
        for(int m=j;m<n;++m)T[r][m]=T[r][m]*c%p;
        for(int i=0;i<(int)T.size();++i)if(i!=r){
            int h=T[i][j];
            for(int m=j;m<n;++m)T[i][m]=(T[i][m]+(p-h)*T[r][m])%p;
        }
        P.push_back(j);++r;
    }
    for(auto &x:H){
        int j=find(x.begin(),x.end(),1)-x.begin();
        for(int i=0;i<r;++i)x[P[i]]=(p-T[i][j])%p;
    }
    return H;
}
int ctr[4][5],passed[4][5];
void printq(poly X){for(int i=0;i<5;++i)printf("%d ",X[i]);}
bool possible(const poly& F){
    int d=F.d;
    if(d<=4)return true;
    int goal=(d-3)/2,m=d-1;
    unsigned char a0[64]={},b0[64]={};
    for(int i=0;i<=d;++i)a0[i]=F.a[i];
    for(int i=1;i<=d;++i)b0[i-1]=i*a0[i]%11;
    while(m>=0&&!b0[m])--m;
    auto a=a0,b=b0;
    while(m>=goal){
        while(d>=m){
            int c=11-a[d]*invp[b[m]]%11;
            auto x=a+d-m;
            for(int k=0;k<=m;++k)x[k]=(x[k]+c*b[k])%11;
            do{--d;}while(d>=0&&!a[d]);
        }
        swap(d,m);swap(a,b);
    }
    return m<0;
}
struct Trial{
    int d,k,I;
    poly V,W,K,S,B;
    Mat H;
    void visit(const Row& r){
        poly X,Y;
        X.d=Y.d=k;
        for(int i=0;i<=k;++i){X.a[i]=r[i];Y.a[i]=r[i+k+1];}
        X.trim();Y.trim();
        if(X.d<0||Y.d<0||max(X.d,Y.d)<k||pgcd(X,Y).d!=0)return;
        ++ctr[d][k];
        auto A=X*X*X,C=Y*Y*Y,L=A*S+K*C;
        poly F=X*(A*L*L*S+(-4)*(B*C*C*C));
        if(!possible(F))return;
        int z=oddcount(F);
        if(z>4)return;
        ++passed[d][k];
        printf("%d %d %d %d ",d,k,I,z);printq(V);printq(W);printq(X);printq(Y);putchar(10);
    }
    void search(int j,bool any,Row r){
        if(j==int(H.size())){if(any)visit(r);return;}
        for(int i=0;i<(any?p:2);++i){
            search(j+1,any||i,r);
            for(int t=0;t<=2*k+1;++t)r[t]=(r[t]+H[j][t])%p;
        }
    }
    void trial(const vector<int>&a,int mask){
        I=mask;d=a.size();
        vector<int> P{1};
        for(int x:a){
            vector<int> Q(P.size()+1);
            for(int t=0;t<(int)P.size();++t){
                Q[t]=add[Q[t]][mul[neg[x]][P[t]]];Q[t+1]=add[Q[t+1]][P[t]];
            }
            P=Q;
        }
        for(k=4;k<=4;++k){
            Mat T;int j=0;
            for(int h=0;h<3;++h)if(mask&(1<<h)){
                Row g{},u{};int x=a[j++],w=1;
                for(int i=0;i<=k;++i){
                    int y=mul[neg[Hs[h]]][w];g[i]=w%p;u[i]=w/p;g[k+1+i]=y%p;u[k+1+i]=y/p;
                    w=mul[w][x];
                }
                T.push_back(g);T.push_back(u);
            }
            H=kernel(T,2*k+2);
            if(H.empty())continue;
            for(int c=0;c<=(d==1?0:p);++c){
                int m=c==p?1:c+p;
                if(d==1)m=1;
                V=W=poly{};V.d=W.d=d;
                for(int h=0;h<=d;++h){
                    int z=mul[m][P[h]];
                    V.a[h]=z%p;W.a[h]=(p-z/p)%p;
                }
                W.trim();V.trim();assert(pgcd(V,W).d==0);
                S=W*W;auto R=S+3*(V*V);K=6*R+(-9)*S;B=R*R*R;
                search(0,false,{});
            }
        }
    }
};
int main(int argc,char**argv){
    int choose=atoi(argv[1]);
    assert(argc==2&&1<=choose&&choose<=3);
    setup();Trial T;
    fprintf(stderr,"H roots %d %d %d\n",Hs[0],Hs[1],Hs[2]);
    if(choose==1)T.trial({p},1);
    for(int x=p;x<q;++x)if(rep(x)){
        if(choose==2)T.trial({p,x},6);
        if(choose==3)for(int y=p;y<q;++y)if(y!=p&&y!=fro[p]&&y!=x&&y!=fro[x])T.trial({p,x,y},7);

    }
    for(int d=choose;d<=choose;++d)for(int k=4;k<=4;++k)
        fprintf(stderr,"d=%d k=%d tested %d kept %d\n",d,k,ctr[d][k],passed[d][k]);
}
