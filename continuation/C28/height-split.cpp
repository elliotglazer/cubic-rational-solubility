// Independent direct sector sweep for height-split.md. Compile as C++17.
// H=10^12, all arithmetic exact. sqrt is used only to seed a corrected integer root.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
using Z=int64_t;
using Wide=__int128;
constexpr Z H=1000000000000, limit=1414214, cap=20000;
vector<int> primes;
bool composite[limit+1], admissible[cap+1];
Z root(Z n){
    Z r=sqrt(double(n));
    while(r*r>n)--r;
    while((r+1)*(r+1)<=n)++r;
    return r;
}
bool shape(Z p){
    if(p%3!=1)return false;
    for(Z b=1;243*b*b<p;b++){
        Z d=p-243*b*b;
        if(root(d)*root(d)==d)return true;
    }
    return false;
}
using Factors=vector<pair<Z,int>>;
Factors factors(Z n){
    n=abs(n);
    assert(n>0 && n<=2*H);
    Factors f;
    for(Z p:primes){
        if(p*p>n)break;
        if(n%p)continue;
        int e=0;
        do{n/=p;e++;}while(n%p==0);
        f.emplace_back(p,e);
    }
    if(n>1)f.emplace_back(n,1);
    return f;
}
bool inert(const Factors& a){
    for(auto [p,e]:a)if(p%3==2 && e%3)return false;
    return true;
}
Z power(Z x,Z n,Z p){
    Z y=1;
    for(x%=p;n;n/=2,x=Wide(x)*x%p)if(n%2)y=Wide(y)*x%p;
    return y;
}
int logarithm(Z q,Z p){
    Z z=power(q,(p-1)/3,p);
    assert(z>0);
    if(z==1)return 0;
    // Orient each cubic residue logarithm by the smaller integer root.
    return z<Wide(z)*z%p?1:2;
}
using Row=vector<int>;
bool orthogonal(const Row&a,const vector<Z>&S,const Factors&F,bool powers,bool plus=false){
    for(auto [q,e]:F){
        if(q==3 || (plus && q==2) || (powers && e%3==0))continue;
        if(find(S.begin(),S.end(),q)!=S.end())continue;
        int x=0;
        for(int i=0;i<int(S.size());i++)x+=a[i]*logarithm(q,S[i]);
        if(x%3)return false;
    }
    return true;
}
struct Stats{
    Z count=0, unit_inert=0, rank=0, beforeplus=0, final=0;
    array<Z,8> supports{};
};
void check(bool units,Z P,Z Q,Stats &s){
    s.count++;
    if(!units && !inert(factors(Q)))return;
    if(!units)s.unit_inert++;
    auto plus=factors(P+Q);
    vector<Z> possible;
    for(auto [p,e]:plus)if(e%3&&shape(p))possible.push_back(p);
    if(possible.size()<(units?2:1))return;
    auto minus=factors(P-Q);
    for(int mask=1;mask<(1<<possible.size());mask++){
        vector<Z>S;
        for(int j=0;j<int(possible.size());j++)if(mask>>j&1)S.push_back(possible[j]);
        if(units && S.size()<2)continue;
        s.supports.at(S.size())++;
        vector<Row>vectors;
        int size=1;
        for(auto p:S)size*=3;
        for(int j=0;j<size;j++){
            Row a(S.size());
            int k=j;
            for(int &x:a){x=k%3;k/=3;}
            if(orthogonal(a,S,minus,true))vectors.push_back(a);
        }
        if(units && vectors.size()<9)continue;
        if(units)s.rank++;
        auto fP=factors(P),fQ=factors(Q);
        if(units && !(inert(fP)&&inert(fQ)))continue;
        if(units)s.unit_inert++;
        bool pending=false, survived=false;
        for(auto &a:vectors){
            if(find(a.begin(),a.end(),0)!=a.end())continue;
            if(!orthogonal(a,S,fP,false)||!orthogonal(a,S,fQ,false))continue;
            pending=true;
            if(orthogonal(a,S,plus,true,true))survived=true;
        }
        s.beforeplus+=pending;
        if(survived){
            cout<<"survivor "<<P<<" "<<Q<<endl;
            s.final++;
        }
    }
}
int main(){
    for(int i=2;i<=limit;i++)if(!composite[i]){
        primes.push_back(i);
        for(int j=i+i;j<=limit;j+=i)composite[j]=true;
        if(i<=cap && shape(i))for(int j=i;j<=cap;j+=i)admissible[j]=true;
    }
    bool good[cap+1];
    for(int i=1;i<=cap;i++)good[i]=inert(factors(i));
    for(bool units:{true,false}){
        Stats s;
        for(Z m=2;9*Wide(m*m*m)*(m*m*m)<=64*Wide(H)*H;m++)for(Z n=1;n<m;n++){
            if((m+n)%3==0)continue;
            if(units){
                Z u=m+n,v=2*m-n,w=abs(m-2*n);
                if(!w || max(u,v)>cap)continue;
                if(admissible[u]+admissible[v]+admissible[w]<2)continue;
            }else if(!(good[m]&&good[n]&&good[m-n]))continue;
            if(gcd(m,n)>1)continue;
            // Expand (m+n*zeta)^3=A+B*zeta, then multiply by 1-zeta or zeta.
            Z A=m*m*m+n*n*n-3*m*n*n, B=3*m*n*(m-n);
            Z P=units?A+B:-B,Q=units?A-2*B:B-A;
            if(max(abs(P),abs(Q))>H)continue;
            assert(gcd(P,Q)==1 && P && Q && P!=Q && P+Q);
            if(!units){
                Z T=P;int e=0;
                while(T%3==0){T/=3;e++;}
                if(e%3!=2 || ((T-Q)%9 && (T+Q)%9))continue;
            }
            check(units,P,Q,s);
        }
        cout<<(units?"unit":"nonunit")<<" pairs "<<s.count<<" supports";
        for(auto v:s.supports)cout<<" "<<v;
        cout<<" rank test "<<s.rank<<" inert "<<s.unit_inert
            <<" before plus "<<s.beforeplus<<" final "<<s.final<<endl;
        assert(s.final==0);
    }
}
