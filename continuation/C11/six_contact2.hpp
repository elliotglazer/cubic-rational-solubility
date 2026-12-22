// Additional branch count on the signed double cover of a repeated support.
struct F4poly{
    u a=0,b=0;
    F4poly operator^(const F4poly& y)const{return {a^y.a,b^y.b};}
    F4poly shift(int n)const{return {a<<n,b<<n};}
    F4poly scale(int c)const{
        if(!c)return {};
        if(c==1)return *this;
        if(c==2)return {b,a^b};
        return {a^b,a};
    }
    int deg()const{return degree(a|b);}
    int at(int n)const{return ((a>>n)&1)+2*((b>>n)&1);}
    int leading()const{return at(deg());}
    F4poly derivative()const{return {(a&AA)>>1,(b&AA)>>1};}
    bool divided(int x,F4poly& q)const{
        q={};
        F4poly m=*this;
        for(int i=deg();i>0;--i){
            F4poly t={u(1)<<(i-1),0};
            t=t.scale(m.at(i));
            q=q^t;m=m^t.shift(1)^t.scale(x);
        }
        return !m.a&&!m.b;
    }
    int odd_away()const{
        auto x=*this;
        assert(x.deg()>=0);
        for(int h=0;h<4;++h){
            F4poly q;
            while(x.divided(h,q))x=q;
        }
        int d=x.deg();auto y=x.derivative();
        while(y.deg()>=0){
            int a=y.deg();int c=y.leading();if(c>1)c=5-c;
            auto z=y.scale(c);
            for(int h=x.deg();h>=a;h=x.deg())x=x^z.scale(x.leading()).shift(h-a);
            swap(x,y);
        }
        return d-x.deg();
    }
};
bool remove_factor(Sextic& A,int& d,int r,int k){
    if(d<r)return false;
    // Remove u^k z+(u+1)^(2k), or the conjugate pair for r=2.
    u f=1|(u(1)<<(2*k)),g=small(f,f);
    Sextic q;u rem[7]={};
    for(int i=0;i<=d;++i)rem[i]=A[i];
    for(int i=d;i>=r;--i){
        if(rem[i]&((u(1)<<(k*r))-1))return false;
        u x=rem[i]>>(k*r);q.c[i-r]=x;
        if(r==1)rem[i-1]^=small(f,x);
        else{
            rem[i-1]^=small(f,x)<<k;
            rem[i-2]^=small(g,x);
        }
    }
    if(rem[0]||(r==2&&rem[1]))return false;
    d-=r;A=q;return true;
}
int prime_odd(u a){
    assert(a);a>>=__builtin_ctzll(a);
    return degree(a)-degree(gcd2(a,der(a)));
}
int contact(Sextic A,int d,int k){
    for(int i=1;i<=2;++i)while(remove_factor(A,d,i,k)){}
    if(!d)return 0;
    int Y=4*prime_odd(A[d]);
    if(Y>2*d+2)return 10;
    F4poly P{},Q{};
    u g=1,f=1|(u(1)<<(2*k));
    for(int i=0;i<=d;++i){
        u t=small(g,A[i])<<((d-i)*k);
        P.a^=t;Q=Q^F4poly{t,0}.scale(i%3+1);
        g=small(g,f);
    }
    Y+=2*(P.odd_away()+2*Q.odd_away());
    if(Y>2*d+2)return 10;
    if(!Y||d==1)return 0;
    d=normalize(A,d);
    if(d<2)return 0;
    u U,V;
    B D=resultant(A,d,U,V);
    if(!D)return 0;
    int h=total_conductor(A,d,D);
    if(h==2*d||h+Y>2*d+2)return 11;
    return 0;
}
int supported(Sextic A){
    int d=6;
    while(d>=0&&!A[d])--d;
    if(d<2)return 0;
    int m=0;while(!A.c[m])++m;
    for(int j=0;j<=d-m;++j)A.c[j]=A.c[j+m];
    d-=m;if(d<2)return 0;
    u U,V;
    if(resultant(A,d,U,V))return 0;
    B g=A[0];for(int j=1;j<=d&&g!=1;++j)g=gcd2(g,A[j]);
    if(g!=1)for(int j=0;j<=d;++j)A.c[j]=div2(A[j],g);
    Sextic Q;
    int h=split(A,d,Q);assert(h>0&&h<=3);
    // Q(u,z^2). If not a square, write u=w^2 to remove one Frobenius.
    u a=0;
    for(int j=0;j<=h;++j)a|=Q[j];
    if(a&AA)return contact(Q,h,2);
    for(int j=0;j<=h;++j)Q.c[j]=compact(Q[j]);
    return contact(Q,h,1);
}
