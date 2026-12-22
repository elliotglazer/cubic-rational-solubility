// Characteristic-two binary sextic norms and smooth wild ramification.
#define main dyadic_driver
#include "six_dyadic.cpp"
#undef main
#include <fstream>
#ifdef __aarch64__
#include <arm_neon.h>
#endif
using B=__uint128_t;
inline B prod(u x,u y){
#if defined(__aarch64__) && defined(__ARM_FEATURE_CRYPTO)
    return B(vmull_p64(poly64_t(x),poly64_t(y)));
#else
    B z=0;
    for(;x;x&=x-1)z^=B(y)<<__builtin_ctzll(x);
    return z;
#endif
}
inline u small(u x,u y){return u(prod(x,y));}
inline int degree(B x){
    if(x>>64)return 127-__builtin_clzll(u(x>>64));
    return !x?-1:63-__builtin_clzll(u(x));
}
B rem2(B x,B y){
    int d=degree(y);assert(d>=0);
    for(int i=degree(x);i>=d;i=degree(x))x^=y<<(i-d);
    return x;
}
B div2(B x,B y){
    B b=0;int d=degree(y);assert(d>=0);
    for(int i=degree(x);i>=d;i=degree(x)){x^=y<<(i-d);b|=B(1)<<(i-d);}
    assert(!x);return b;
}
B gcd2(B x,B y){
    while(y){B z=rem2(x,y);x=y;y=z;}return x;
}
constexpr u AA=0xAAAAAAAAAAAAAAAAULL;
B der(B x){return (x&(B(AA)<<64|AA))>>1;}
B sqfreeodd(B x){return div2(x,gcd2(x,der(x)));}
struct Sextic{
    uint32_t c[7]={};
    Sextic& operator^=(const Sextic& y){for(int i=0;i<7;++i)c[i]^=y.c[i];return *this;}
    u operator[](int i)const{return c[i];}
    B halfdisc()const{
        // Res(Even,Odd). Sparse terms of the Sylvester determinant.
        static constexpr int f[11][5]={{0,0,5,5,5},{0,2,3,5,5},{0,3,3,4,5},{0,3,3,3,6},{0,1,3,5,6},{1,2,2,5,5},{1,2,3,4,5},{1,2,3,3,6},{1,1,4,4,5},{1,1,3,4,6},{1,1,1,6,6}};
        B z=0;
        for(auto& t:f)z^=prod(small(c[t[0]],c[t[1]]),small(small(c[t[2]],c[t[3]]),c[t[4]]));
        return z;
    }
};
using Block=array<u,28>;
struct Form{
    Block A{},C{};
};
struct Bundle:Trial{
    vector<Form> basis;
    Sextic V[26][26];
    B times(B a,int k){
        if(k==1){
            assert(!(a>>127));return a^(a<<1);
        }
        if(k==2){
            assert(!(a>>127)&&!(a&1));return (a>>1)^(a<<1);
        }
        assert(false);return 0;
    }
    Sextic norm(int t,int r){
        B a[58]={},b[58]={},g[58]={};
        auto& x=basis[t];auto& y=basis[r];
        for(int m=0;m<=deg;++m){
            if(t==r){
                g[2*m]^=prod(x.A[m],x.A[m]);
                b[2*m]^=prod(x.C[m],x.C[m]);
            }
            for(int l=0;l<=deg;++l){
                a[m+l]^=prod(x.A[m],y.C[l]);
                if(t!=r)a[m+l]^=prod(y.A[m],x.C[l]);
            }
        }
        for(int m=0;m<=2*deg;++m){
            // P=(1+u)^6+u^3 z^3. Norm(y)=P^2+u^3 z^9.
            for(int l=0;l<=3;++l){
                g[m]^=a[m]<<(2*l);
                g[m]^=b[m]<<(4*l);
            }
            g[m+3]^=a[m]<<3;g[m+6]^=b[m]<<6;g[m+9]^=b[m]<<3;
        }
        int k=S+6;
        for(int l=k+1;l<58;++l)assert(!g[l]);
        for(int j:{1,2}){
            for(int h=0;h<(j==1?2*abs(c):abs(a_coef()));++h){
                for(int m=k;m>0;--m)g[m-1]^=times(g[m],j);
                assert(!g[0]);
                for(int m=0;m<k;++m)g[m]=g[m+1];
                --k;
            }
            for(int h=0;h<(j==1?abs(d):abs(b_coef()));++h){
                for(int m=k;m>=2;--m){
                    B u=times(g[m],j);
                    g[m-1]^=u;g[m-2]^=times(u,j);
                }
                assert(!g[0]&&!g[1]);
                for(int m=0;m<k-1;++m)g[m]=g[m+2];
                k-=2;
            }
        }
        assert(k==6);
        Sextic ret;int h=72-N0-2*j;
        assert(2*(j+be)<=20);
        for(int m=0;m<=6;++m){
            B q=g[m]>>h;
            assert((q<<h)==g[m]&&degree(q)<=2*(j+be));
            ret.c[m]=uint32_t(q);
        }
        return ret;
    }
    int a_coef()const{return a;}
    int b_coef()const{return b;}
    void read(istream& file,int id){
        int i,x,rows,loss,dim;file>>i>>x>>rows>>loss>>dim;
        assert(i==id&&n==x&&dim<=26);
        basis.clear();
        for(int h=0;h<dim;++h){
            Form f;u z=0;
            for(int k=0;k<n;++k){
                if(k%64==0)file>>z;
                if(z%2){
                    auto [y,t,e,c]=col[k];
                    assert(e>=-36&&e<=27);
                    (y?f.C[t]:f.A[t])|=u(1)<<(e+36);
                }
                z>>=1;
            }
            basis.push_back(f);
        }
        for(int h=0;h<dim;++h)for(int j=0;j<=h;++j)V[h][j]=V[j][h]=norm(h,j);
    }
    void count(int id){
        int ct[120]={};int m=basis.size();Sextic z;
        for(int i=1,h=0;i<(1<<m);++i){
            int j=__builtin_ctz(i);
            z^=V[j][j];
            for(int f=h&~(1<<j);f;f&=f-1)z^=V[j][__builtin_ctz(f)];
            h^=1<<j;
            B D=z.halfdisc();
            if(!D){
                if(ct[0]<3){
                    cout<<id<<" "<<h;
                    for(u e:z.c)cout<<" "<<e;
                    cout<<"\n";
                }
                ++ct[0];continue;
            }
            auto R=sqfreeodd(D);
            ++ct[degree(R)+1];
        }
        if(ct[0]||!ct[0])return;cout<<id<<' '<<m;
        for(int z:ct)cout<<' '<<z;
        cout<<'\n';
    }
};
int main(){
    init();
    ifstream inp("six_dyadic.in"),out("six_dyadic.out");
    int id;Bundle t;
    while(inp>>id>>t.a>>t.b>>t.c>>t.d>>t.be>>t.pp>>t.mm>>t.j>>t.q>>t.w>>t.r>>t.v){
        t.start();t.read(out,id);t.count(id);
    }
}
