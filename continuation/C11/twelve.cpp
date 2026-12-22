// Compute unique degree-four residual relations by interpolation over finite fields.
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using u=uint32_t;
u p;
inline u add(u a,u b){ u c=a+b; return c>=p?c-p:c; }
inline u sub(u a,u b){ return a<b?a+p-b:a-b; }
inline u mul(u a,u b){ return (uint64_t)a*b%p; }
inline u neg(u a){ return a?p-a:0; }
u power(u a,u n){ u r=1; for(;n;n>>=1,a=mul(a,a)) if(n&1)r=mul(r,a);return r; }
u inv(u a){assert(a);return power(a,p-2);}
u cub(u a){return mul(mul(a,a),a);}
using poly=vector<u>;
int deg(const poly& a){return int(a.size())-1;}
void trim(poly& a){while(!a.empty()&&!a.back())a.pop_back();}
poly minusP(poly a,const poly& b){
    a.resize(max(a.size(),b.size()));
    for(int i=0;i<=deg(b);++i)a[i]=sub(a[i],b[i]);
    trim(a);return a;
}
poly times(const poly& a,const poly& b){
    if(a.empty()||b.empty())return {};
    poly c(deg(a)+deg(b)+1);
    for(int i=0;i<=deg(a);++i) if(a[i]) for(int j=0;j<=deg(b);++j) c[i+j]=add(c[i+j],mul(a[i],b[j]));
    return c;
}
u value(const poly& a,u x){u y=0;for(int i=deg(a);i>=0;--i)y=add(mul(y,x),a[i]);return y;}
pair<poly,poly> divide(poly a,const poly& b){
    assert(!b.empty());
    u t=inv(b.back());poly q(max(deg(a)-deg(b)+1,0));
    while(deg(a)>=deg(b)){
        int n=deg(a)-deg(b);q[n]=mul(a.back(),t);
        for(int i=0;i<=deg(b);++i)a[n+i]=sub(a[n+i],mul(q[n],b[i]));
        trim(a);
    }
    return {q,a};
}
poly exact(const poly& a,const poly& b){
    auto qr=divide(a,b);assert(qr.second.empty());return qr.first;
}
poly monic(poly a){
    if(a.empty())return {};
    u t=inv(a.back());
    for(auto& c:a)c=mul(c,t);return a;
}
poly gcdP(poly a,poly b){
    while(!b.empty()){
        poly r=divide(a,b).second;
        a.swap(b);b.swap(r);
    }
    return monic(a);
}
poly lcmP(const poly& a,const poly& b){return times(exact(a,gcdP(a,b)),b);}
vector<poly> reconstruct(const poly& X,const vector<poly>& Y){
    int L=X.size(), b=(L-1)/2;
    if(L<7)return {};
    vector<poly> num(Y.size()),den(Y.size());
    poly d={1};
    for(int i=0;i<L;++i)d=times(d,{neg(X[i]),1});
    vector<poly> bases;
    for(int i=0;i<L;++i){
        poly a=exact(d,{neg(X[i]),1});
        u w=inv(value(a,X[i]));
        for(auto& c:a)c=mul(c,w);
        bases.push_back(a);
    }
    poly lcm={1};
    for(int j=0;j<(int)Y.size();++j){
        poly a=d,r(L),v={},w={1};
        for(int i=0;i<L;++i)if(Y[j][i])for(int k=0;k<L;++k)r[k]=add(r[k],mul(bases[i][k],Y[j][i]));
        trim(r);
        while(deg(r)>b){
            auto qr=divide(a,r);
            poly h=minusP(v,times(w,qr.first));
            a.swap(r);r.swap(qr.second);v.swap(w);w.swap(h);
        }
        if(deg(w)>b)return {};
        poly g=gcdP(r,w);
        if(deg(g)>0){r=exact(r,g);w=exact(w,g);}
        u unit=inv(w.back());for(auto& c:r)c=mul(c,unit);
        num[j]=r;den[j]=monic(w);lcm=lcmP(lcm,den[j]);
        if(deg(lcm)>b)return {};
    }
    vector<poly> tuple;
    for(int j=0;j<(int)Y.size();++j)tuple.push_back(times(num[j],exact(lcm,den[j])));
    return tuple;
}
u binom[14][14];
struct Sample {
    u x,Z[10],W[10][5],f[10],jet[10][5][10][2];
    void init(u s,u zeta){
        x=s;
        u h=mul(x,x),D=sub(1,h),B=mul(3,mul(add(h,2),x));
        f[0]=cub(mul(D,D));
        f[3]=neg(mul(2,mul(cub(D),B)));f[6]=mul(B,B);f[9]=mul(4,cub(x));
        for(int slot=0;slot<10;++slot){
            u z,w;
            if(slot<3){z=mul(D,inv(x));w=mul(2,mul(cub(z),add(mul(3,h),1)));}
            else if(slot<6){z=neg(add(x,1));w=mul(cub(add(x,1)),add(add(mul(3,h),mul(3,x)),1));}
            else if(slot<9){z=neg(sub(x,1));w=mul(cub(sub(x,1)),add(sub(mul(3,h),mul(3,x)),1));}
            else {z=0;w=cub(D);}
            z=mul(z,power(zeta,slot%3));Z[slot]=z;W[slot][0]=w;
            if(!w)continue;
            u scale=inv(add(w,w));
            for(int i=0;i<5;++i){
                u c=0;
                for(int j=i;j<=9;++j)c=add(c,mul(f[j],mul(binom[j][i],power(z,j-i))));
                if(!i)assert(c==mul(w,w));
                else{
                    for(int j=1;j<i;++j)c=sub(c,mul(W[slot][j],W[slot][i-j]));
                    W[slot][i]=mul(c,scale);
                }
                for(int j=0;j<10;++j){
                    jet[slot][i][j][0]=i>j?0:mul(binom[j][i],power(z,j-i));
                    u a=0;
                    for(int k=0;k<=i;++k)a=add(a,mul(jet[slot][k][j][0],W[slot][i-k]));
                    jet[slot][i][j][1]=a;
                }
            }
        }
    }
};
using Repr=array<int,10>;
bool solve(const Repr& r,int m,const Sample& S,poly& ab,poly& quartic){
    u M[13][14]={};int row=0;
    int a=(m+4)/2, b=(m-5)/2,lead=(m%2)?m:a;
    for(int k=0;k<10;++k)for(int t=0;t<abs(r[k]);++t){
        if(!S.W[k][0])return false;
        for(int j=0;j<=a;++j)M[row][j]=S.jet[k][t][j][0];
        for(int j=0;j<=b;++j)M[row][a+1+j]=r[k]<0?neg(S.jet[k][t][j][1]):S.jet[k][t][j][1];
        swap(M[row][m],M[row][lead]);++row;
    }
    assert(m==row && a+b+1==m);
    for(int i=0;i<m;++i){
        int j=i;while(j<m&&!M[j][i])++j;
        if(j==m)return false;
        if(i!=j)for(int k=i;k<=m;++k)swap(M[i][k],M[j][k]);
        u v=inv(M[i][i]);
        for(int k=i;k<=m;++k)M[i][k]=mul(M[i][k],v);
        for(j=0;j<m;++j)if(j!=i&&M[j][i]){
            u h=M[j][i];for(int k=i;k<=m;++k)M[j][k]=sub(M[j][k],mul(h,M[i][k]));
        }
    }
    ab.resize(m+1);ab[m]=1;
    for(int j=0;j<m;++j)ab[j]=neg(M[j][m]);
    swap(ab[m],ab[lead]);
    poly A(ab.begin(),ab.begin()+a+1),B(ab.begin()+a+1,ab.end()),F(S.f,S.f+10);
    poly H=minusP(times(A,A),times(F,times(B,B)));
    for(int k=0;k<10;++k)for(int t=0;t<abs(r[k]);++t)H=exact(H,{neg(S.Z[k]),1});
    assert(deg(H)==4);quartic=monic(H);return true;
}
void output(const vector<poly>& v){
    cout << v.size() << ' ';
    for(auto& r:v){cout << r.size() << ' ';for(auto c:r)cout << c << ' ';}
}
int main(int argc,char**argv){
    p=strtoul(argv[1],nullptr,10);
    u zeta=1;
    for(u k=2;zeta==1;++k)zeta=power(k,(p-1)/3);
    if(atoi(argv[2]))zeta=mul(zeta,zeta);
    assert(cub(zeta)==1);
    cout<<p<<' '<<zeta<<'\n';
    int N=atoi(argv[3]);
    for(int i=0;i<14;++i)for(int j=0;j<=i;++j)binom[i][j]=(!j||i==j)?1:add(binom[i-1][j],binom[i-1][j-1]);
    vector<Sample> samples(N);
    for(int k=0;k<N;++k)samples[k].init(k+2,zeta);
    Repr r{};
    while(cin>>r[0]){
        for(int k=1;k<10;++k)cin>>r[k];
        int m=0;for(int u:r)m+=abs(u);
        poly X;vector<poly> A(m+1),Q(5);
        for(auto& S:samples){
            poly ab,q;
            if(!solve(r,m,S,ab,q))continue;
            X.push_back(S.x);
            for(int k=0;k<=m;++k)A[k].push_back(ab[k]);
            for(int k=0;k<=4;++k)Q[k].push_back(q[k]);
        }
        output(reconstruct(X,A));output(reconstruct(X,Q));cout<<'\n';
    }
}
