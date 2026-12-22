// Compute degree-five evaluation matrices by interpolation over finite fields.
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
u binom[28][28];
struct Sample {
    u x,Z[10],W[10][10],f[10],jet[10][10][28][2];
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
            for(int i=0;i<10;++i){
                u c=0;
                for(int j=i;j<=9;++j)c=add(c,mul(f[j],mul(binom[j][i],power(z,j-i))));
                if(!i)assert(c==mul(w,w));
                else{
                    for(int j=1;j<i;++j)c=sub(c,mul(W[slot][j],W[slot][i-j]));
                    W[slot][i]=mul(c,scale);
                }
                for(int j=0;j<28;++j){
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
u powz(u x,int n){return n<0?power(inv(x),-n):power(x,n);}
using Row=vector<u>;
using Mat=vector<Row>;
Mat nullspace(Mat M,int n){
    int nr=M.size(),i=0;
    Mat basis;vector<int> pivot;
    for(int j=0;j<n;++j){
        int k=i;while(k<nr&&!M[k][j])++k;
        if(k==nr){basis.emplace_back(n,0);basis.back()[j]=1; continue;}
        swap(M[k],M[i]);u w=inv(M[i][j]);
        for(k=j;k<n;++k)M[i][k]=mul(M[i][k],w);
        for(k=0;k<nr;++k)if(k!=i && M[k][j]){
            u v=M[k][j];
            for(int a=j;a<n;++a)M[k][a]=sub(M[k][a],mul(v,M[i][a]));
        }
        pivot.push_back(j);++i;
    }
    for(auto &b:basis){
        int f=find(b.begin(),b.end(),1)-b.begin();
        for(int z=0;z<i;++z)b[pivot[z]]=neg(M[z][f]);
    }
    return basis;
}
struct Data {
    u x;
    Row co;
    Mat ev;
    Mat ker;
    Mat signedval;
};
Data analyse(Repr &r,int n,const Sample &S){
    Mat A;
    u den=1;
    int a=(n+5)/2,b=(n-4)/2;
    assert(a+1+b+1==n+2);
    for(int k=0;k<9;++k){
        if(!S.W[k][0])return {};
        for(int l=0;l<abs(r[k]);++l){
            den=mul(den,neg(S.Z[k]));
            Row row;
            for(int j=0;j<=a;++j)row.push_back(S.jet[k][l][j][0]);
            for(int j=0;j<=b;++j)row.push_back(r[k]>0?neg(S.jet[k][l][j][1]):S.jet[k][l][j][1]);
            A.push_back(row);
        }
    }
    auto M=nullspace(A,n+2);
    if(M.size()!=2)return {};
    int lead=((n+5)%2)?n+1:a;
    u factor=powz(mul(4,cub(S.x)),(n+6)/2-n);
    Mat ev;
    for(auto &h:M){
        u O=mul(factor,h[lead]);
        u c=mul(S.W[9][0],h[a+1]);
        ev.push_back({O,mul(inv(den),add(h[0],c)),mul(inv(den),sub(h[0],c))});
    }
    Row co;
    for(int k=0;k<3;++k){
        int h=(k+1)%3,j=(k+2)%3;
        co.push_back(sub(mul(ev[0][h],ev[1][j]),mul(ev[0][j],ev[1][h])));
    }
    Mat signedval;
    u x=S.x;
    for(int j=0;j<9;++j){
        int rr=j/3;
        u C=add(mul(3,mul(x,x)),1);
        if(rr)C=rr==1?add(C,mul(3,x)):sub(C,mul(3,x));
        u normal=rr==0?mul(C,mul(mul(x-1,x+1),inv(x))):mul(C,rr==1?x+1:x-1);
        u den0=1;
        for(int l=0;l<9;++l)if(l!=j){
            assert(S.Z[j]!=S.Z[l]);
            den0=mul(den0,power(sub(S.Z[j],S.Z[l]),abs(r[l])));
        }
        for(int sign:{1,-1}){
            int jet=max(0,-r[j]*sign);
            u fac=mul(inv(den0),mul(power(C,jet),powz(normal,-max(0,r[j]*sign))));
            for(int l=0;l<9;++l)if(l/3!=rr&&l%3!=j%3&&sign*r[l]<0){
                u li=sub(S.Z[j],S.Z[l]);
                if(!rr||l/3==0)li=mul(li,mul(x,inv(rr+l/3==1?x+1:x-1)));
                fac=mul(fac,power(li,abs(r[l])));
            }
            Row evS;
            for(auto &h:M){
                u ha=0,hb=0;
                for(int l=0;l<=a;++l)ha=add(ha,mul(h[l],S.jet[j][jet][l][0]));
                for(int l=0;l<=b;++l)hb=add(hb,mul(h[a+1+l],S.jet[j][jet][l][1]));
                evS.push_back(mul(fac,sign>0?add(ha,hb):sub(ha,hb)));
            }
            signedval.push_back(evS);
        }
    }
    return {S.x,co,ev,M,signedval};
}
int main(int argc,char**argv){
    p=argc>=3?atoi(argv[2]):1000000009;
    u zeta=1;for(int g=2;zeta==1;++g)zeta=power(g,(p-1)/3);
    if(argc>3&&atoi(argv[3]))zeta=mul(zeta,zeta);
    cout<<p<<' '<<zeta<<'\n';
    assert(cub(zeta)==1);
    int N=atoi(argv[1]);
    for(int i=0;i<28;++i)for(int j=0;j<=i;++j)binom[i][j]=(!j||i==j)?1:add(binom[i-1][j],binom[i-1][j-1]);
    vector<Sample> samples(N);
    for(int k=0;k<N;++k){samples[k].init(k+2,zeta);assert(power(k+2,6)!=1);}
    Repr r{};vector<Data> v;
    int m=0;
    int index;
    while(cin>>index){
        if(index<0){
            m=0;
            for(int k=0;k<9;++k){cin>>r[k];m+=abs(r[k]);}
            v.clear();
            for(auto &S:samples){
                auto val=analyse(r,m,S);
                if(val.x)v.push_back(val);
            }
        }else{
            int i,j,h,y,a,b,eh;cin>>i>>j>>h>>y>>a>>b>>eh;
            int deg[18];for(int &t:deg)cin>>t;
            Mat rows;
            int size=i+2*j+3;
            for(auto &d:v){
                u x=d.x;
                u f[3]={powz(x,2*h),
                    mul(powz(x,-y),mul(powz(x-1,-a),powz(x+1,-b))),
                    mul(powz(x,-y),mul(powz(x-1,-b),powz(x+1,-a)))};
                Row row;
                for(int k=0;k<3;++k){
                    u c=mul(d.co[k],f[k]);
                    for(int l=0;l<=(k?j:i);++l){row.push_back(c);c=mul(c,x);}
                }
                rows.push_back(row);
            }
            auto NS=nullspace(rows,size);
            int d=NS.size();
            if(d){
                Mat R0[18];int valid=0;
                for(auto &D:v){
                    int skip=0;while(skip<3&&!D.co[skip])++skip;
                    if(skip==3)continue;
                    ++valid;
                    int first=(skip+1)%3,second=(skip+2)%3;
                    u invdet=inv(D.co[skip]),x=D.x;
                    u f[3]={powz(x,2*h),
                        mul(powz(x,-y),mul(powz(x-1,-a),powz(x+1,-b))),
                        mul(powz(x,-y),mul(powz(x-1,-b),powz(x+1,-a)))};
                    u f0=powz(mul(x-1,x+1),a),f1=powz(mul(x-1,x+1),b);
                    u ym=powz(x,y);
                    u f2=mul(ym,powz(x+1,a)),f3=mul(ym,powz(x+1,b));
                    u f4=mul(ym,powz(x-1,a)),f5=mul(ym,powz(x-1,b));
                    u F[6]={f1,f0,f2,f3,f4,f5};
                    for(int j0=0;j0<18;++j0)R0[j0].emplace_back(d+1,x);
                    for(int t=0;t<d;++t){
                        u eval[3]={};
                        int k=0;
                        for(int which=0;which<3;++which){
                            u a1=f[which];
                            for(int m1=0;m1<=(which?j:i);++m1){
                                eval[which]=add(eval[which],mul(a1,NS[t][k++]));
                                a1=mul(a1,x);
                            }
                        }
                        u l1=mul(invdet,sub(mul(eval[first],D.ev[1][second]),mul(eval[second],D.ev[1][first])));
                        u l2=mul(invdet,sub(mul(eval[second],D.ev[0][first]),mul(eval[first],D.ev[0][second])));
                        assert(eval[skip]==add(mul(l1,D.ev[0][skip]),mul(l2,D.ev[1][skip])));
                        for(int j0=0;j0<18;++j0){
                            u ff=F[j0/6*2+j0%2];
                            auto &ss=D.signedval[j0];
                            R0[j0].back()[t+1]=mul(ff,add(mul(l1,ss[0]),mul(l2,ss[1])));
                        }
                    }
                }
                Mat constr;
                for(int j0=0;j0<18;++j0){
                    auto &q=R0[j0];
                    int e=deg[j0];
                    for(int stage=1;stage<=e+1;++stage){
                        for(int k=valid-1;k>=stage;--k){
                            u h1=inv(sub(q[k][0],q[k-stage][0]));
                            for(int jj=1;jj<=d;++jj)q[k][jj]=mul(h1,sub(q[k][jj],q[k-1][jj]));
                        }
                    }
                    for(int k=e+1;k<valid;++k){
                        Row w(q[k].begin()+1,q[k].end());
                        if(any_of(w.begin(),w.end(),[](u z){return z!=0;}))constr.push_back(w);
                    }
                }
                auto N1=nullspace(constr,d);
                Mat newNS;
                for(auto &b:N1){
                    Row x(size,0);
                    for(int j1=0;j1<d;++j1)if(b[j1]){
                        for(int k=0;k<size;++k)x[k]=add(x[k],mul(NS[j1][k],b[j1]));
                    }
                    newNS.push_back(x);
                }
                NS.swap(newNS);
            }
            cout<<index<<' '<<v.size()<<' '<<NS.size();
            for(auto& w:NS)for(auto c:w)cout<<' '<<c;
            int cnt=0;
            for(auto &D:v){
                int skip=0;while(skip<3&&!D.co[skip])++skip;
                if(skip==3)continue;
                ++cnt;
                int first=(skip+1)%3,second=(skip+2)%3;
                u invdet=inv(D.co[skip]),x=D.x;
                u f[3]={powz(x,2*h),
                    mul(powz(x,-y),mul(powz(x-1,-a),powz(x+1,-b))),
                    mul(powz(x,-y),mul(powz(x-1,-b),powz(x+1,-a)))};
                Mat ab;
                for(auto &w:NS){
                    u eval[3]={};int k=0;
                    for(int which=0;which<3;++which){
                        u a1=f[which];
                        for(int m1=0;m1<=(which?j:i);++m1){
                            eval[which]=add(eval[which],mul(a1,w[k++]));
                            a1=mul(a1,x);
                        }
                    }
                    u l1=mul(invdet,sub(mul(eval[first],D.ev[1][second]),mul(eval[second],D.ev[1][first])));
                    u l2=mul(invdet,sub(mul(eval[second],D.ev[0][first]),mul(eval[first],D.ev[0][second])));
                    Row c;
                    for(int j=0;j<m+2;++j)c.push_back(add(mul(l1,D.ker[0][j]),mul(l2,D.ker[1][j])));
                    ab.push_back(c);
                }
                auto &S=samples[x-2];
                poly F(S.f,S.f+10);
                int a0=(m+5)/2;u scale=mul(powz(4,h),powz(x,eh-h));
                if((m+5)%2)scale=neg(scale);
                cout<<' '<<x;
                for(int i1=0;i1<(int)ab.size();++i1){
                    poly A(ab[i1].begin(),ab[i1].begin()+a0+1),B(ab[i1].begin()+a0+1,ab[i1].end());
                    for(int j1=i1;j1<(int)ab.size();++j1){
                        poly C(ab[j1].begin(),ab[j1].begin()+a0+1),D(ab[j1].begin()+a0+1,ab[j1].end());
                        auto num=minusP(times(A,C),times(F,times(B,D)));
                        for(int k=0;k<9;++k)for(int z=0;z<abs(r[k]);++z)num=exact(num,{neg(S.Z[k]),1});
                        assert(num.size()<=6);num.resize(6,0);
                        for(u c:num)cout<<' '<<mul(c,scale);
                    }
                }
            }
            cout<<'\n';
        }
    }
}
