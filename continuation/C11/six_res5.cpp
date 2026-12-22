// Degree five. Horizontal rational components fixed by Frobenius.
// The low-degree odd class of the second factor is tested on P1(F_121).
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr int p=11,q=121,NS=55;
using elem=uint8_t;
using row=array<elem,6>;
using values=array<elem,NS>;
int add[q][q],mul[q][q],inv[q],neg[q],fro[q],Hs[3],chi[q];
elem tests[q+1][q][q];
int powq(int a,int z){int b=1;for(;z;z/=2,a=mul[a][a])if(z&1)b=mul[b][a];return b;}
int quo(int a,int b){assert(b);return mul[a][inv[b]];}
int eval(const row& f,int x){int y=0;for(int i=5;i>=0;--i)y=add[f[i]][mul[x][y]];return y;}
values evaluate(const row& f){values r;for(int i=0;i<NS;++i)r[i]=eval(f,p+i);return r;}
void setup(){
    for(int i=0;i<q;++i)for(int j=0;j<q;++j){
        int a=i%p,b=i/p,c=j%p,d=j/p;
        add[i][j]=(a+c)%p+p*((b+d)%p);
        mul[i][j]=(a*c+7*b*d)%p+p*((a*d+b*c)%p);
    }
    int n=0;
    for(int i=0;i<q;++i){
        inv[i]=powq(i,q-2);if(i)assert(mul[i][inv[i]]==1);
        neg[i]=mul[10][i];fro[i]=powq(i,p);
        chi[i]=!i?0:powq(i,60)==1?1:2;
        assert(!i||powq(i,60)==(chi[i]==1?1:10));
        if(powq(i,3)==9)Hs[n++]=i;
    }
    assert(n==3&&Hs[0]==4&&Hs[1]==64&&Hs[2]==75);
    // P = X^3 (X^3 S + (6R-9S) Y^3)^2 S -4R^3 Y^9.
    // Set [V:W] = [v:1] or [1:0] since P is homogeneous of even degree six.
    for(int v=0;v<=q;++v){
        int S=v==q?0:1,R=v==q?3:add[1][mul[3][mul[v][v]]];
        int K=add[mul[6][R]][mul[2][S]],L=mul[7][powq(R,3)];
        for(int x=0;x<q;++x)for(int y=0;y<q;++y){
            int C=add[mul[powq(x,3)][S]][mul[K][powq(y,3)]];
            int P=add[mul[mul[powq(x,3)][S]][mul[C][C]]][mul[L][powq(y,9)]];
            tests[v][x][y]=chi[P];
        }
    }
}
int moeb(int x,int a,int b){
    return quo(add[mul[a][x]][7*b%p],add[mul[b][x]][a]);
}
bool rep(int x){
    if(x<p||x==p||x==10*p)return false;
    for(int i=0;i<=p;++i)if(moeb(x,i==p?1:i,i==p?0:1)<x)return false;
    return true;
}
int deg(const row& a){
    for(int i=5;i>=0;--i)if(a[i])return i;
    return -1;
}
bool prime(row a,row b){
    int d=deg(a),e=deg(b);
    while(e>=0){
        while(d>=e){
            int c=p-a[d]*inv[b[e]]%p;
            for(int j=0;j<=e;++j)a[d-e+j]=(a[d-e+j]+c*b[j])%p;
            d=deg(a);
        }
        swap(a,b);swap(d,e);
    }
    return d==0;
}
row mult(const row&a,const row&b){
    row r{};int d=deg(a),e=deg(b);assert(d+e<=5);
    for(int i=0;i<=d;++i)for(int j=0;j<=e;++j)r[i+j]=(r[i+j]+a[i]*b[j])%p;
    return r;
}
row raw(int x){
    row r{};for(auto& c:r){c=x%p;x/=p;}assert(!x);return r;
}
vector<row> proj(int d){
    vector<row> r;
    for(int i=0,n=1;i<=d;++i,n*=p)for(int j=n;j<2*n;++j)r.push_back(raw(j));
    return r;
}
struct Num{
    row X;
    values Xv;
    int lo,hi;
    Num(row x):X(x),Xv(evaluate(x)){
        lo=x[0]+p*x[1]+q*x[2];hi=x[3]+p*x[4]+q*x[5];
    }
};
vector<Num> numer[4];
using Bits=array<uint64_t,23>;
Bits cubic[14][81];
int lin[NS][3];
void classes(){
    const auto L=proj(1),Q=proj(2),C=proj(3);
    assert(L.size()==12&&Q.size()==133&&C.size()==1464);
    for(auto x:L){
        for(auto y:Q)numer[1].emplace_back(mult(x,mult(y,y)));
        for(auto y:C){
            row z{};for(int i=1;i<4;++i)z[i-1]=i*y[i]%p;
            if(deg(y)>=2&&prime(y,z))numer[3].emplace_back(mult(y,mult(x,x)));
        }
    }
    assert(numer[1].size()==1596&&numer[3].size()==15840);
    for(int i=0;i<int(L.size());++i){
        auto z=evaluate(L[i]);
        for(int h=0;h<NS;++h){
            lin[h][0]|=1<<i;
            lin[h][chi[z[h]]]|=1<<i;
        }
    }
    for(int i=0;i<int(C.size());++i){
        auto z=evaluate(C[i]);
        for(int b=0;b<14;++b)for(int a=0;a<81;++a){
            bool ok=true;
            for(int j=0,c=a;j<4&&4*b+j<NS;++j,c/=3){
                if(c%3&&c%3!=chi[z[4*b+j]])ok=false;
            }
            if(ok)cubic[b][a][i/64]|=uint64_t(1)<<(i%64);
        }
    }
}
struct Aux{
    row y;
    values val;
    Aux(row a):y(a),val(evaluate(a)){}
};
long long tested[4][4],loose[4][4],kept[4][4];
void print(const row& x){for(auto z:x)printf(" %d",z);printf(" |");}
struct Trial{
    int d,nv;
    row V[12],W[12];
    values vv[12];
    vector<Aux> shift;
    vector<Aux> lo,hi;
    void interpolate(const vector<int>& a){
        // Y = Y0 + (monic product of marked quadratics) * arbitrary polynomial.
        // Y0 is determined by Y0(x_i) = X(x_i)/h_i for all marked points.
        int m=2*d,T[6][12]={};
        row P{1};
        for(int i=0;i<d;++i){
            int x=a[i],y=fro[x],h=Hs[d==2?i+1:i];
            if(d<3)P=mult(P,row{elem(mul[x][y]),elem(neg[add[x][y]]),1});
            for(int j=0,w=1;j<6;++j,w=mul[w][x]){
                int z=quo(w,h);
                if(j<m){T[2*i][j]=w%p;T[2*i+1][j]=w/p;}
                T[2*i][m+j]=z%p;T[2*i+1][m+j]=z/p;
            }
        }
        for(int j=0;j<m;++j){
            int k=j;while(k<m&&!T[k][j])++k;assert(k<m);
            swap(T[j],T[k]);int u=inv[T[j][j]];
            for(int l=0;l<m+6;++l)T[j][l]=T[j][l]*u%p;
            for(int i=0;i<m;++i)if(i!=j){
                u=p-T[i][j];
                for(int l=0;l<m+6;++l)T[i][l]=(T[i][l]+u*T[j][l])%p;
            }
        }
        for(int i=0;i<d;++i){
            int x=a[i],h=Hs[d==2?i+1:i];
            if(d<3)assert(!eval(P,x));
            for(int j=0;j<6;++j){
                row col{};
                for(int l=0;l<m;++l)col[l]=T[l][m+j];
                assert(mul[h][eval(col,x)]==powq(x,j));
            }
        }
        shift.clear();lo.clear();hi.clear();
        int n=1;for(int j=m;j<6;++j)n*=p;
        for(int j=0;j<n;++j)shift.emplace_back(mult(P,raw(j)));
        for(int x=0;x<q*p;++x){
            row l{},h{},u=raw(x);
            for(int i=0;i<m;++i)for(int j=0;j<3;++j){
                l[i]=(l[i]+T[i][m+j]*u[j])%p;
                h[i]=(h[i]+T[i][m+3+j]*u[j])%p;
            }
            lo.emplace_back(l);hi.emplace_back(h);
        }
    }
    void init(const vector<int>& a){
        d=a.size();nv=d==1?1:12;
        row P{1};
        for(int x:a){
            row Q{};
            for(int j=0;j<=deg(P);++j){
                Q[j]=add[Q[j]][mul[neg[x]][P[j]]];Q[j+1]=add[Q[j+1]][P[j]];
            }
            P=Q;
        }
        for(int c=0;c<nv;++c){
            V[c]=W[c]=row{};int m=d==1||c==p?1:c+p;
            for(int i=0;i<=d;++i){
                int z=mul[m][P[i]];V[c][i]=z%p;W[c][i]=(p-z/p)%p;
            }
            assert(prime(V[c],W[c]));
            for(int x:a)assert(quo(eval(V[c],x),eval(W[c],x))==p);
            auto t=evaluate(V[c]),u=evaluate(W[c]);
            for(int j=0;j<NS;++j)vv[c][j]=u[j]?quo(t[j],u[j]):q;
        }
        interpolate(a);
    }
    template<int s>
    inline bool possible(const values& v,const values& x,const values& y,const values& z){
        if constexpr(s==3){
            int b=4095;
            for(int i=0;i<NS;++i){
                int w=add[y[i]][z[i]];
                b&=lin[i][tests[v[i]][x[i]][w]];
                if(!b)return false;
            }
            return true;
        }else{
            Bits B;B.fill(~uint64_t(0));
            for(int i=0;i<14;++i){
                int a=0;
                for(int j=min(NS-1,4*i+3);j>=4*i;--j){
                    int w=add[y[j]][z[j]];
                    a=3*a+tests[v[j]][x[j]][w];
                }
                uint64_t u=0;
                for(int j=0;j<23;++j)u|=B[j]&=cubic[i][a][j];
                if(!u)return false;
            }
            return true;
        }
    }
    template<int s>
    void run(const vector<int>& a){
        for(auto& U:numer[s]){
            bool okay=true;
            for(int x:a)if(!U.Xv[min(x,fro[x])-p])okay=false;
            if(!okay)continue;
            auto& l=lo[U.lo];auto& h=hi[U.hi];values y;
            for(int i=0;i<NS;++i)y[i]=add[l.val[i]][h.val[i]];
            tested[d][s]+=shift.size()*nv;
            for(int c=0;c<nv;++c)for(auto& Z:shift){
                if(!possible<s>(vv[c],U.Xv,y,Z.val))continue;
                ++loose[d][s];
                row Y{};
                for(int i=0;i<6;++i)Y[i]=(l.y[i]+h.y[i]+Z.y[i])%p;
                if(max(deg(Y),deg(U.X))<5||!prime(Y,U.X))continue;
                ++kept[d][s];
                printf("d %d s %d |",d,s);
                print(V[c]);print(W[c]);print(U.X);print(Y);putchar(10);
            }
        }
    }
    void search(const vector<int>& a){
        init(a);run<3>(a);run<1>(a);
    }
};
int main(int argc,char**argv){
    assert(argc==2);int d=atoi(argv[1]);assert(1<=d&&d<=3);
    setup();classes();Trial T;
    if(d==1)T.search({p});
    for(int x=p;x<q;++x)if(rep(x)){
        if(d==2)T.search({p,x});
        if(d==3)for(int y=p;y<q;++y)if(y!=p&&y!=fro[p]&&y!=x&&y!=fro[x])T.search({p,x,y});
    }
    for(int s:{1,3})fprintf(stderr,"d=%d s=%d tested %lld loose %lld kept %lld\n",d,s,tested[d][s],loose[d][s],kept[d][s]);
}
