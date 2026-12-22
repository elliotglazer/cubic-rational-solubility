// Lift necessary linear constraints jointly for signed degree-six n=1 systems.
// All arithmetic is over the unramified extension modulo 2^64, then binary descent.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using u=uint64_t;
struct E{
    u a=0,b=0;
    E()=default;
    E(u x):a(x),b(0){}
    E(u x,u y):a(x),b(y){}
    explicit operator bool()const{return a||b;}
};
E operator+(E x,E y){return E(x.a+y.a,x.b+y.b);}
E operator-(E x,E y){return E(x.a-y.a,x.b-y.b);}
E operator-(E x){return E(-x.a,-x.b);}
E operator*(E x,E y){return E(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a-x.b*y.b);}
u unit_inv(u a){
    assert(a&1);u b=1;
    for(int i=0;i<6;++i)b*=2-a*b;
    assert(a*b==1);return b;
}
const E lam(1,2),zeta(0,1);
E pow(E x,int n){assert(n>=0);E r(1);for(;n;n/=2,x=x*x)if(n%2)r=r*x;return r;}
E scalar(int t,int d){
    E x=pow(t+d<0?lam:lam*unit_inv(u(-3)),abs(t+d));
    return t%2?-x:x;
}
u bin[128][128];
struct Poly{
    int L=0;
    vector<E> x;
    Poly()=default;
    Poly(E a){if(a)x.push_back(a);}
    Poly(int a){if(a)x.emplace_back(a);}
    Poly(initializer_list<E> a):x(a){trim();}
    void trim(){
        while(!x.empty()&&!x.back())x.pop_back();
        int k=0;while(k<int(x.size())&&!x[k])++k;
        if(k){L+=k;x.erase(x.begin(),x.begin()+k);}
        if(x.empty())L=0;
    }
    int hi()const{return L+int(x.size())-1;}
    bool empty()const{return x.empty();}
    E at(int a)const{return a<L||a>hi()?E():x[a-L];}
};
Poly shift(Poly a,int h){if(!a.empty())a.L+=h;return a;}
Poly operator+(const Poly& a,const Poly& b){
    if(a.empty())return b;
    if(b.empty())return a;
    Poly r;r.L=min(a.L,b.L);
    int h=max(a.hi(),b.hi());
    for(int i=r.L;i<=h;++i)r.x.push_back(a.at(i)+b.at(i));
    r.trim();return r;
}
Poly operator-(Poly a){for(auto& x:a.x)x=-x;return a;}
Poly operator-(const Poly& a,const Poly& b){return a+(-b);}
Poly operator*(const Poly& a,const Poly& b){
    if(a.empty()||b.empty())return {};
    Poly r;r.L=a.L+b.L;r.x.resize(a.x.size()+b.x.size()-1);
    for(size_t i=0;i<a.x.size();++i)if(a.x[i])for(size_t j=0;j<b.x.size();++j){
        r.x[i+j]=r.x[i+j]+a.x[i]*b.x[j];
    }
    r.trim();return r;
}
Poly scale(Poly a,E c){for(auto& x:a.x)x=x*c;a.trim();return a;}
Poly pow(Poly a,int n){assert(n>=0);Poly b(1);for(;n;n/=2,a=a*a)if(n%2)b=b*a;return b;}
const Poly s{0,1},D{1,0,-1};
Poly P[10],F[10],Zs[9],Ws[9];
void init(){
    assert(!(lam*lam+3));
    for(int i=0;i<128;++i)for(int j=0;j<=i;++j)bin[i][j]=(!j||i==j)?1:bin[i-1][j]+bin[i-1][j-1];
    P[0]=pow(D,3);P[3]=Poly{0,-6,0,-3};
    F[0]=P[0]*P[0];F[3]=scale(P[0]*P[3],2);F[6]=P[3]*P[3];F[9]=Poly{0,0,0,4};
    for(int i=0;i<9;++i){
        int j=i%3,r=i<3?0:i<6?1:-1;
        Poly z=r?-(s+r):shift(D,-1);
        Zs[i]=scale(z,pow(zeta,j));
        Ws[i]=scale(pow(z,3)*Poly{1,E(3*r),3},r?E(-1):E(2));
    }
}
using Row=vector<u>;
using Bit=vector<u>;
using Rows=map<int,vector<E>>;
struct Matrix{
    int n,r,maxloss;
    vector<Row> waiting[64],pivot;
    vector<int> piv;
    void init(int m){
        n=m;r=maxloss=0;pivot.clear();piv.clear();
        for(auto& w:waiting)w.clear();
    }
    void push(const Rows& z){
        for(auto& [k,h]:z){
            Row A(n),B(n);u a=0,b=0;
            for(int i=0;i<n;++i){a|=A[i]=h[i].a;b|=B[i]=h[i].b;}
            if(a)waiting[0].push_back(std::move(A));
            if(b)waiting[0].push_back(std::move(B));
        }
    }
    void solve(){
        vector<int> rem;
        for(int i=0;i<n;++i)rem.push_back(i);
        for(int loss=0;loss<64;++loss){
            u mask=~u(0)>>loss;
            for(auto& a:waiting[loss]){
                if(r==n)break;
                for(int i=0;i<r;++i){
                    u c=a[piv[i]];
                    if(c){
                        auto& row=pivot[i];
                        for(int j=0;j<n;++j)a[j]-=c*row[j];
                    }
                }
                u w=0;int pos=-1;
                for(int k=0;k<int(rem.size());++k){
                    u b=a[rem[k]];w|=b;
                    if(b&1){pos=k;break;}
                }
                if(!(w&mask))continue;
                if(pos<0){
                    int e=__builtin_ctzll(w);
                    for(u& c:a)c>>=e;
                    waiting[loss+e].push_back(std::move(a));continue;
                }
                int m=rem[pos];rem.erase(rem.begin()+pos);
                u c=unit_inv(a[m]);for(u& z:a)z*=c;
                for(int old:piv)assert(!(a[old]&mask));
                piv.push_back(m);pivot.push_back(std::move(a));++r;maxloss=loss;
            }
            waiting[loss].clear();
        }
    }
    vector<Bit> kernel(){
        vector<Bit> z;int width=(n+63)/64;
        vector<int> used(n);
        for(int c:piv)used[c]=1;
        for(int j=0;j<n;++j)if(!used[j]){
            vector<int> a(n);a[j]=1;
            for(int i=r-1;i>=0;--i){
                int x=0;
                for(int k=0;k<n;++k)x^=a[k]&(pivot[i][k]&1);
                a[piv[i]]=x;
            }
            Bit b(width);for(int i=0;i<n;++i)if(a[i])b[i/64]|=u(1)<<(i%64);
            z.push_back(b);
        }
        return z;
    }
};
struct Col{int y,t,d;E c;};
int ceil3(int n){return n<0?n/3:(n+2)/3;}
struct Trial{
    int a,b,c,d,be,pp,mm,j,q,w,r,v,N0,N1,S;
    int n,deg,repr[9];
    vector<Col> col;
    Matrix M;
    void start(){
        N0=abs(a)+2*abs(b);N1=abs(c)+abs(d);S=N0+2*N1;
        int h[9]={a,b,b,c,d,0,c,0,d};copy(h,h+9,repr);
        assert(pp+mm==N0+N1-be);
        col.clear();deg=(S+6)/2;
        for(int y=0;y<2;++y)for(int t=0;t<=(S+6-9*y)/2;++t){
            int lo=max({t+3*y-N0-N1-r-j,-N0-j,-N0-j+ceil3(t-N1-v)});
            int hi=be+N1-6*y-t;
            for(int k=lo;k<=hi;++k)col.push_back({y,t,k,scalar(t,k)});
        }
        n=col.size();M.init(n);
    }
    void put(Rows& R,int row,int k,E a){
        if(!a)return;
        auto& x=R[row];if(x.empty())x.resize(n);
        x[k]=x[k]+a;
    }
    void infinity(){
        for(int h=0;h<2;++h){
            int cap=be+N1-(h?abs(b)+abs(d)+w:abs(a)+2*abs(c)+q)/2;
            E Z=-pow(zeta,h);
            Rows R;
            for(int k=0;k<n;++k){
                auto [y,t,e,c]=col[k];
                auto term=[&](int w,int r,int h,E a){
                    for(int l=0;l<=r&&h+r-l+5*w>cap;++l){
                        int row=10000*w+128*l+h+r-l+64;
                        put(R,row,k,a*c*bin[r][l]*pow(Z,r-l));
                    }
                };
                if(!y)term(0,t,e,lam*2);
                else{
                    term(1,t,e,1);
                    for(int t0:{0,3})for(int i=0;i<=6;++i)if(P[t0].at(i))term(0,t+t0,e+i,-lam*P[t0].at(i));
                }
            }
            M.push(R);
        }
    }
    void signs(){
        for(int h:{1,-1}){
            int lim=N0+N1-max(h>0?pp:mm,max(pp,mm)-3);
            Rows R;
            for(int k=0;k<n;++k){
                auto [y,t,e,c]=col[k];
                auto term=[&](int b,int k0,E a){
                    int g=48+k0;assert(g>=0&&g<128);
                    for(int l=0;l<lim-b;++l)put(R,128*b+l,k,c*a*bin[g][l]);
                };
                if(!y)term(t,e,lam*2);
                else for(int t0:{0,3})for(int i=0;i<=6;++i)if(P[t0].at(i))term(t+t0,e+i,(E(h)-lam)*P[t0].at(i));
            }
            M.push(R);
        }
    }
    void jets(int pos){
        int h=repr[pos],m=abs(h);if(!m)return;
        auto z=Zs[pos];vector<Poly> zp(deg+10);
        zp[0]=Poly(1);
        for(size_t i=1;i<zp.size();++i)zp[i]=zp[i-1]*z;
        auto jet=[&](Poly* A,int l){
            Poly g;
            for(int i=l;i<10;++i)if(!A[i].empty())g=g+scale(A[i]*zp[i-l],bin[i][l]);
            return g;
        };
        Poly Y[12];Y[0]=h>0?-Ws[pos]:Ws[pos];auto dd=scale(Y[0],2);
        assert((Y[0]*Y[0]-jet(F,0)).empty());
        Poly dp[24];dp[0]=Poly(1);
        for(int l=1;l<=2*m;++l)dp[l]=dp[l-1]*dd;
        auto ex=[](int j){return max(0,2*j-1);};
        for(int l=0;l<m;++l){
            if(l){
                Y[l]=dp[2*l-2]*jet(F,l);
                for(int i=1;i<l;++i)Y[l]=Y[l]-Y[i]*Y[l-i];
            }
            // Cleared l-jet of Z^t(2 lambda) or Z^t(W-lambda P).
            vector<Poly> A(deg+1),B(deg+1);
            for(int t=0;t<=deg;++t){
                if(t>=l)A[t]=scale(zp[t-l]*dp[ex(l)],lam*(2*bin[t][l]));
                for(int i=0;i<=l;++i)if(t>=l-i){
                    auto g=Y[i]*dp[ex(l)-ex(i)]-scale(jet(P,i)*dp[ex(l)],lam);
                    B[t]=B[t]+scale(g*zp[t-l+i],bin[t][l-i]);
                }
            }
            Rows R;
            for(int k=0;k<n;++k){
                auto [y,t,d,c]=col[k];const auto& Z=y?B[t]:A[t];
                for(int i=Z.L;i<=Z.hi();++i)put(R,i+d,k,c*Z.at(i));
            }
            M.push(R);
        }
    }
    void search(int id){
        start();infinity();signs();
        for(int k:{0,1,2,3,4})jets(k);
        int nr=M.waiting[0].size();M.solve();auto K=M.kernel();
        cout<<id<<' '<<n<<' '<<nr<<' '<<M.maxloss<<' '<<K.size();
        for(auto& row:K)for(auto x:row)cout<<' '<<x;
        cout<<'\n';
    }
};
int main(){
    ios_base::sync_with_stdio(false);cin.tie(nullptr);init();
    int id;Trial t;
    while(cin>>id>>t.a>>t.b>>t.c>>t.d>>t.be>>t.pp>>t.mm>>t.j>>t.q>>t.w>>t.r>>t.v)t.search(id);
    return 0;
}
