// Projective box test, for the seven integral cubic forms from forms_out.py.
// Input coefficients are in descending lexicographic order in (x,y,z,w).
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I=__int128;
using L=long long;
constexpr int p=509,H=(p-1)/2;
int norm(L x){int t=x%p;return t<0?t+p:t;}
int signedrep(int x){return x>H?x-p:x;}
L a[20];
I eval(L x,L y,L z,L w){
    return x*(x*(I(a[0])*x+I(a[1])*y+I(a[2])*z+I(a[3])*w)
             +y*(I(a[4])*y+I(a[5])*z+I(a[6])*w)
             +z*(I(a[7])*z+I(a[8])*w)+I(a[9])*w*w)
          +y*(y*(I(a[10])*y+I(a[11])*z+I(a[12])*w)
             +z*(I(a[13])*z+I(a[14])*w)+I(a[15])*w*w)
          +z*(z*(I(a[16])*z+I(a[17])*w)+I(a[18])*w*w)+I(a[19])*w*w*w;
}
int mod(I x){return norm(L(x%p));}
int plusmod(int x,int y){int z=x+y;return z>=p?z-p:z;}
L tests,points,triples;
void row(int x,int y,int z){
    int t[4];
    for(int i=0;i<4;i++) t[i]=mod(eval(x,y,z,i));
    int v=t[0],d=norm(t[1]-v),e=norm(t[2]-2*t[1]+v),f=norm(t[3]-3*t[2]+3*t[1]-v);
    int r[p],n=0;
    for(int w=0;w<p;w++){
        if(!v)r[n++]=w;
        v=plusmod(v,d);d=plusmod(d,e);e=plusmod(e,f);
    }
    assert(x==1 || (x==0&&y==1) || (x==0&&y==0&&z==1));
    triples+=H;
    for(int i=0;i<n;i++){
        int w=r[i];assert(mod(eval(x,y,z,w))==0);
        for(int k=1;k<=H;k++){
            L X=signedrep(norm(x*k)),Y=signedrep(norm(y*k)),Z=signedrep(norm(z*k)),W=signedrep(norm(w*k));
            tests++;
            if(!eval(X,Y,Z,W)){points++;if(points<=5)cout<<"point "<<X<<" "<<Y<<" "<<Z<<" "<<W<<endl;}
        }
    }
}
int main(){
    int A,B;
    while(cin>>A>>B){
        for(L &c:a){cin>>c;assert(cin && abs(c)<(1LL<<42));}
        cout<<A<<" "<<B<<" H="<<H<<endl;
        tests=points=triples=0;
        assert(a[19]!=0);
        for(int y=0;y<p;y++)for(int z=0;z<p;z++)row(1,y,z);
        for(int z=0;z<p;z++)row(0,1,z);
        row(0,0,1);
        assert(2*triples+1==L(p)*p*p);
        cout<<"nonzero triples up to sign "<<triples<<" exact evaluations "<<tests<<" zeros "<<points<<endl;
    }
}
