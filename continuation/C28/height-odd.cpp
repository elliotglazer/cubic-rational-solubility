// Search necessary conditions for the odd exponent in odd.md. Standard C++17.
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
constexpr int H=10500, limit=3*H*H;
vector<int> primes, all;
vector<bool> composite(limit+1), shape(limit+1);
int smallroot(int n){
    int r=sqrt(n);
    while(r*r>n)--r;
    while((r+1)*(r+1)<=n)++r;
    return r;
}
using Factors=vector<pair<int,int>>;
Factors factors(int n){
    n=abs(n);
    assert(n>0 && n<=limit);
    Factors f;
    if(!composite[n]&&n>1)return {{n,1}};
    for(int p:primes){
        if(p*p>n)break;
        if(n%p)continue;
        int e=0;
        do{n/=p;e++;}while(n%p==0);
        f.emplace_back(p,e);
    }
    if(n>1)f.emplace_back(n,1);
    return f;
}
Z power(Z x,Z n,Z p){
    Z y=1;
    for(x%=p;n;n/=2,x=x*x%p)if(n%2)y=y*x%p;
    return y;
}
int logarithm(Z q,Z p){
    Z z=power(q,(p-1)/3,p);
    assert(z>0);
    if(z==1)return 0;
    return z<z*z%p?1:2;
}
using Row=vector<int>;
bool orthogonal(const Row&a,const vector<int>&S,const Factors&F,bool powers){
    for(auto [q,e]:F){
        if(q==2 || q==3 || (powers && e%3==0))continue;
        if(find(S.begin(),S.end(),q)!=S.end())continue;
        int x=0;
        for(int i=0;i<int(S.size());i++)x+=a[i]*logarithm(q,S[i]);
        if(x%3)return false;
    }
    return true;
}
struct Stats{
    Z count=0, rank=0, beforeplus=0,afterh=0,final=0;
    array<Z,8> supports{};
}s;
vector<vector<int>> survivors;
void check(int M,int N,int p){
    if(N<=0||N>H||abs(M)<=N||abs(M)>H||(M+N)%3==0||gcd(M,N)>1)return;
    int A=abs(M+N),B=M*M-M*N+N*N;
    assert(A%p==0||B%p==0);
    auto f=factors(A),g=factors(B);
    f.insert(f.end(),g.begin(),g.end());
    vector<int> possible;
    for(auto [q,e]:f)if(e%3&&shape[q])possible.push_back(q);
    if(find(possible.begin(),possible.end(),p)==possible.end())return;
    sort(possible.begin(),possible.end());
    s.count++;
    for(int mask=1;mask<(1<<possible.size());mask++){
        vector<int>S;
        for(int j=0;j<int(possible.size());j++)if(mask>>j&1)S.push_back(possible[j]);
        if(S[0]!=p || (S.size()==1 && p%9!=1))continue;
        s.supports.at(S.size())++;
        bool beforeplus=false,afterh=false,survived=false;
        for(int j=0;j<(1<<(S.size()-1));j++){
            Row a(S.size(),1);
            for(int k=1;k<int(S.size());k++)a[k]+=(j>>(k-1))&1;
            if(!orthogonal(a,S,factors(M-N),true))continue;
            beforeplus=true;
            if(!orthogonal(a,S,factors(M*M+M*N+N*N),true))continue;
            if(!orthogonal(a,S,f,true))continue;
            afterh=true;
            Wide m=Z(M)*M*M,n=Z(N)*N*N,F=m*m-m*n+n*n;
            bool ok=true;
            for(int q:primes)if(q%9==1 && F%q==0 && !orthogonal(a,S,{{q,1}},false)){ok=false;break;}
            if(!ok)continue;
            survived=true;
        }
        s.beforeplus+=beforeplus;s.afterh+=afterh;
        if(survived){
            vector<int> v={abs(M),M,N};
            v.insert(v.end(),S.begin(),S.end());
            survivors.push_back(v);
            s.final++;
        }
    }
}
int main(int argc,char**){
    for(int i=2;i*i<=limit;i++)if(!composite[i]){
        primes.push_back(i);
        for(int j=i*i;j<=limit;j+=i)composite[j]=true;
    }
    for(int w=1;2187*w*w<limit;w++)for(int z=1;z*z+2187*w*w<=limit;z++){
        int p=z*z+2187*w*w;
        if(!composite[p]){all.push_back(p);shape[p]=true;}
    }
    cout<<"allowable primes "<<all.size()<<endl;
    if(argc==1){
    for(int p:all)if(p<=2*H){
        for(int N=1;N<=H;N++)for(int i=-(2*H/p);i<=2*H/p;i++)if(i)check(i*p-N,N,p);
    }
    for(int w=1;2187*w*w<limit;w++)for(int z=1;z*z+2187*w*w<=limit;z++){
        int p=z*z+2187*w*w;
        if(composite[p])continue;
        int b=smallroot(4*(limit/p)/3);
        for(int eps:{-1,1}){
            int x=z+eps*27*w,y=eps*54*w;
            assert(x*x-x*y+y*y==p);
            for(int r=-b;r<=b;r++)for(int u=-b;u<=b;u++){
                if(r*r-r*u+u*u>limit/p)continue;
                int M=x*r-y*u,N=y*r+(x-y)*u;
                check(M,N,p);
            }
        }
    }
    }else{
        // Direct cross-check. Mark integers up to the norm bound divisible by a shape prime.
        vector<bool> hit(limit+1);
        for(int p:all)for(int i=p;i<=limit;i+=p)hit[i]=true;
        for(int m=2;m<=H;m++)for(int N=1;N<m;N++)for(int M:{-m,m}){
            int A=abs(M+N),B=M*M-M*N+N*N;
            if((!hit[A]&&!hit[B]) || A%3==0 || gcd(M,N)!=1)continue;
            for(int u:{A,B})if(hit[u])for(auto [p,e]:factors(u))if(shape[p])check(M,N,p);
        }
    }
    cout<<"pairs "<<s.count<<" supports";
    for(auto v:s.supports)cout<<" "<<v;
    cout<<" beforeplus "<<s.beforeplus<<" afterh "<<s.afterh<<" final "<<s.final<<endl;
    sort(survivors.begin(),survivors.end());
    for(int i=0;i<int(survivors.size());i++){
        for(int q:survivors[i])cout<<q<<" ";
        cout<<endl;
    }
}
