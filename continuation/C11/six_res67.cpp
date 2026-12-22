// Degrees six and seven. Horizontal rational components fixed by Frobenius.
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
using row=array<elem,8>;
using values=array<elem,NS>;
int add[q][q],mul[q][q],inv[q],neg[q],fro[q],Hs[3],chi[q];
elem tests[q+1][q][q];
int powq(int a,int z){int b=1;for(;z;z/=2,a=mul[a][a])if(z&1)b=mul[b][a];return b;}
int quo(int a,int b){assert(b);return mul[a][inv[b]];}
int eval(const row& f,int x){int y=0;for(int i=7;i>=0;--i)y=add[f[i]][mul[x][y]];return y;}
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
    for(int i=7;i>=0;--i)if(a[i])return i;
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
    row r{};int d=deg(a),e=deg(b);assert(d+e<=7);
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
struct Num{uint16_t lo,hi;};
struct Batch{
    vector<Num> indices;
    vector<values> Xv;
    void addnum(const row& a){
        indices.push_back({uint16_t(a[0]+p*a[1]+q*a[2]+p*q*a[3]),uint16_t(a[4]+p*a[5]+q*a[6]+p*q*a[7])});
        Xv.push_back(evaluate(a));
    }
};
Batch numer[5];
values L[1331],H[121];
template<int B>
struct Masks{
    using Bits=array<uint64_t,B>;
    Bits m[14][81];
    void build(int b){
        auto C=proj(b);
        assert((int(C.size())+63)/64==B);
        for(int i=0;i<int(C.size());++i){
            auto z=evaluate(C[i]);
            for(int h=0;h<14;++h)for(int a=0;a<81;++a){
                bool ok=true;
                for(int j=0,c=a;j<4&&4*h+j<NS;++j,c/=3){
                    if(c%3&&c%3!=chi[z[4*h+j]])ok=false;
                }
                if(ok)m[h][a][i/64]|=uint64_t(1)<<(i%64);
            }
        }
    }
};
Masks<1> lin;
Masks<3> quad;
Masks<23> cub;
Masks<252> quart;
void classes(int k){
    for(int s=k%2;s<=4;s+=2){
        auto A=proj(s),B=proj((k-s)/2);
        for(auto x:A){
            if(s>0){
                row z{};for(int j=1;j<=s;++j)z[j-1]=j*x[j]%p;
                if(deg(x)<s-1||!prime(x,z))continue;
            }
            for(auto y:B)numer[s].addnum(mult(x,mult(y,y)));
        }
        fprintf(stderr,"k=%d s=%d X=%zu\n",k,s,numer[s].indices.size());
    }
    for(int i=0;i<1331;++i)L[i]=evaluate(raw(i));
    for(int i=0;i<121;++i)H[i]=evaluate(raw(i*1331));
    if(k==6){quad.build(2);quart.build(4);}else{lin.build(1);cub.build(3);}
}
row decode(Num n){
    auto x=raw(n.lo),y=raw(n.hi);
    for(int i=0;i<4;++i)x[4+i]=y[i];
    return x;
}
void print(const row& x){for(auto z:x)printf(" %d",z);printf(" |");}
long long denom,matched[5],tested[5],loose[5],kept[5];
using six=array<elem,6>;
struct Tables{
    six a[14641];
    void fill(const int T[6][13],int n,int offset){
        a[0]={};
        for(int j=0,b=1;j<n;++j,b*=p)for(int i=b;i<p*b;++i){
            for(int l=0;l<6;++l)a[i][l]=(a[i-b][l]+T[l][offset+j])%p;
        }
    }
};
struct Trial{
    int d,k;bool full;
    row V,W,D,shifts[11];
    values v,w;
    Tables low,high;
    void interpolate(const vector<int>& a){
        // Y=D*y with y quartic, or cubic for full common cubic poles in degree six.
        // Impose y(x_i)=X(x_i)/(h_i D(x_i)).
        int m=2*d,n=full?4:min(m,5),T[6][13]={};
        row J{1};
        for(int i=0;i<d;++i){
            int x=a[i],y=fro[x],h=mul[Hs[d==2?i+1:i]][eval(D,x)];
            assert(h);
            J=mult(J,row{elem(mul[x][y]),elem(neg[add[x][y]]),1});
            for(int j=0,z=1;j<=k;++j,z=mul[z][x]){
                int u=quo(z,h);
                if(j<n){T[2*i][j]=z%p;T[2*i+1][j]=z/p;}
                T[2*i][n+j]=u%p;T[2*i+1][n+j]=u/p;
            }
        }
        for(int j=0;j<n;++j){
            int i=j;while(i<m&&!T[i][j])++i;assert(i<m);
            swap(T[j],T[i]);int u=inv[T[j][j]];
            for(int l=0;l<=n+k;++l)T[j][l]=T[j][l]*u%p;
            for(int i=0;i<m;++i)if(i!=j){
                u=p-T[i][j];
                for(int l=0;l<=n+k;++l)T[i][l]=(T[i][l]+u*T[j][l])%p;
            }
        }
        if(d==3){
            bool any=false;
            for(int j=0;j<=k;++j)any|=T[5][n+j]!=0;
            assert(any);
        }
        low.fill(T,4,n);high.fill(T,k-3,n+4);
        shifts[0]={};
        if(d==2)for(int i=1;i<p;++i)for(int j=0;j<5;++j)shifts[i][j]=i*J[j]%p;
        // Verify a basis of the interpolation kernel before any character tests.
        int pivot=-1,f=0,g=0,det=0;
        if(full){
            for(f=0;f<=k;++f){
                for(g=f+1;g<=k;++g){
                    det=(T[4][4+f]*T[5][4+g]+121-T[4][4+g]*T[5][4+f])%p;
                    if(det)break;
                }
                if(det)break;
            }
            assert(det);
        }else if(d==3){pivot=0;while(!T[5][5+pivot])++pivot;}
        for(int j=0;j<=k;++j){
            row X{},Y{};X[j]=1;
            if(full){
                int a=(121+T[4][4+g]*T[5][4+j]-T[5][4+g]*T[4][4+j])%p;
                int b=(121+T[5][4+f]*T[4][4+j]-T[4][4+f]*T[5][4+j])%p;
                X[f]=(X[f]+quo(a,det))%p;X[g]=(X[g]+quo(b,det))%p;
            }else if(d==3)X[pivot]=(X[pivot]+p-quo(T[5][5+j],T[5][5+pivot]))%p;
            int i0=X[0]+p*X[1]+q*X[2]+1331*X[3],i1=X[4]+p*X[5]+q*X[6]+1331*X[7];
            for(int i=0;i<5;++i)Y[i]=(low.a[i0][i]+high.a[i1][i])%p;
            for(int i=0;i<d;++i){
                int x=a[i];
                assert(mul[mul[eval(Y,x)][eval(D,x)]][Hs[d==2?i+1:i]]==eval(X,x));
                if(d==2)assert(!eval(shifts[1],x));
            }
        }
    }
    template<int B>
    inline bool pass(const values& x,const values& y0,const values& y1,const Masks<B>& mask){
        typename Masks<B>::Bits bits;bits.fill(~uint64_t(0));
        for(int i=0;i<14;++i){
            int a=0;
            for(int j=min(NS-1,4*i+3);j>=4*i;--j){
                int u=mul[w[j]][add[y0[j]][y1[j]]];
                a=3*a+tests[v[j]][x[j]][u];
            }
            uint64_t r=0;
            for(int j=0;j<B;++j)r|=bits[j]&=mask.m[i][a][j];
            if(!r)return false;
        }
        return true;
    }
    template<int s>
    inline bool compatible(const values& x,const values& y0,const values& y1){
        if constexpr(s==4){
            for(int j=0;j<NS;++j){
                int u=mul[w[j]][add[y0[j]][y1[j]]];
                if(tests[v[j]][x[j]][u]==2)return false;
            }
            return true;
        }
        if constexpr(s==3)return pass(x,y0,y1,lin);
        if constexpr(s==2)return pass(x,y0,y1,quad);
        if constexpr(s==1)return pass(x,y0,y1,cub);
        if constexpr(s==0)return pass(x,y0,y1,quart);
    }
    template<int s>
    void run(const vector<int>& a){
        auto& batch=numer[s];
        for(size_t j=0;j<batch.indices.size();++j){
            auto u=batch.indices[j];
            const auto& l=low.a[u.lo];const auto& h=high.a[u.hi];
            if((l[5]+h[5])%p||(full&&(l[4]+h[4])%p))continue;
            ++matched[s];
            auto& x=batch.Xv[j];
            bool good=true;
            for(int z:a)if(!x[min(z,fro[z])-p])good=false;
            if(!good)continue;
            int r=d==2?p:1;
            tested[s]+=r;
            for(int i=0;i<r;++i){
                auto& g=shifts[i];row y{};
                for(int t=0;t<5;++t)y[t]=(l[t]+h[t]+g[t])%p;
                if(!compatible<s>(x,L[y[0]+p*y[1]+q*y[2]],H[y[3]+p*y[4]]))continue;
                ++loose[s];
                auto Y=mult(D,y),X=decode(u);
                if(max(deg(X),deg(Y))<k||!prime(X,Y))continue;
                ++kept[s];
                printf("d %d k %d s %d |",d,k,s);
                print(V);print(W);print(X);print(Y);putchar(10);
            }
        }
    }
    void factor(const vector<int>& a,const row& e){
        ++denom;D=e;
        assert(deg(D)<=k-4+full);
        w=evaluate(D);
        interpolate(a);
        if(k==6){run<4>(a);run<2>(a);run<0>(a);}
        else{run<3>(a);run<1>(a);}
    }
    void search(const vector<int>& a){
        row P{1};
        for(int x:a){
            row Q{};
            for(int j=0;j<=deg(P);++j){
                Q[j]=add[Q[j]][mul[neg[x]][P[j]]];Q[j+1]=add[Q[j+1]][P[j]];
            }
            P=Q;
        }
        for(int c=0;c<12;++c){
            V=W=row{};int m=c==p?1:c+p;
            for(int i=0;i<=d;++i){
                int z=mul[m][P[i]];V[i]=z%p;W[i]=(p-z/p)%p;
            }
            assert(prime(V,W));
            for(int x:a)assert(quo(eval(V,x),eval(W,x))==p);
            auto t=evaluate(V),u=evaluate(W);
            for(int j=0;j<NS;++j)v[j]=u[j]?quo(t[j],u[j]):q;
            if(d==k-4){factor(a,W);continue;}
            assert(d==3&&k==6);
            if(full){
                bool split=deg(W)<3;
                for(int z=0;z<p;++z)if(!eval(W,z))split=true;
                if(!split)factor(a,W);
                continue;
            }
            if(deg(W)<3)factor(a,W);
            for(int z=0;z<p;++z)if(!eval(W,z)){
                row E{};
                for(int i=2;i>=0;--i)E[i]=(W[i+1]+z*E[i+1])%p;
                assert(mult(E,row{elem((p-z)%p),1})==W);
                factor(a,E);
            }
        }
    }
};
int main(int argc,char**argv){
    assert(argc==3||argc==4);int d=atoi(argv[1]),k=atoi(argv[2]);
    assert((d==2||d==3)&&(k==6||k==7)&&d>=k-4);
    setup();classes(k);Trial T;T.d=d;T.k=k;T.full=argc==4;assert(!T.full||(d==3&&k==6));
    for(int x=p;x<q;++x)if(rep(x)){
        if(d==2)T.search({p,x});
        if(d==3)for(int y=p;y<q;++y)if(y!=p&&y!=fro[p]&&y!=x&&y!=fro[x])T.search({p,x,y});
    }
    fprintf(stderr,"d=%d k=%d denominator choices %lld\n",d,k,denom);
    for(int s=k%2;s<=4;s+=2)fprintf(stderr,"s=%d matched %lld tested %lld loose %lld kept %lld\n",s,matched[s],tested[s],loose[s],kept[s]);
}
