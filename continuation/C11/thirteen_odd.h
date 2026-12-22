// Dense F7 polynomials in ascending order.
using Poly = vector<int>;
void tidy(Poly &x){while(x.size()&&!x.back())x.pop_back();}
Poly divide(Poly a,const Poly &b, bool rem){
    assert(!b.empty());
    Poly c(max(0,(int)a.size()-(int)b.size()+1),0);
    while(a.size()>=b.size()){
        int j=a.size()-b.size();
        c[j]=a.back()*invs[b.back()]%13;
        for(int t=0;t<(int)b.size();++t)a[j+t]=(a[j+t]+(13-c[j])*b[t])%13;
        tidy(a);
    }
    if(rem)return a;
    assert(a.empty());return c;
}
Poly pgcd(Poly a,Poly b){
    while(!b.empty()){Poly c=divide(a,b,true);a=std::move(b);b=std::move(c);}
    return a;
}
Poly oddpart(Poly a){
    tidy(a);
    if(a.size()<=1)return a;
    Poly b(a.size()-1);
    for(int i=1;i<(int)a.size();++i)b[i-1]=(i*a[i])%13;
    tidy(b);
    if(b.empty()){
        for(int i=0;i<(int)a.size();i+=13)b.push_back(a[i]);
        return oddpart(b);
    }
    Poly g=pgcd(a,b);
    if(g.size()==1)return a;
    Poly x=divide(a,g,false),y=oddpart(g),z=pgcd(x,y);
    if(z.size()>1)x=divide(x,z,false),y=divide(y,z,false);
    Poly c(x.size()+y.size()-1);
    for(int i=0;i<(int)x.size();++i)for(int j=0;j<(int)y.size();++j)c[i+j]=(c[i+j]+x[i]*y[j])%13;
    return c;
}
