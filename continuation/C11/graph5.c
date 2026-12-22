/* Verify (G) for b=5, U'(0) = -U(0)/9.  Prime field only. */
#include <stdio.h>
#include <assert.h>
#define S 52
static int p,iv[50],cr[50];
static int mod(int u){u%=p;return u<0?u+p:u;}
typedef struct {int c[S];} poly;
static int deg(poly f){int i=S-1;while(i>=0&&!f.c[i])--i;return i;}
static poly product(poly f,poly g){
    int d=deg(f),e=deg(g);poly h={0};assert(d+e<S);
    for(int i=0;i<=d;i++)if(f.c[i])for(int j=0;j<=e;j++)h.c[i+j]+=f.c[i]*g.c[j];
    for(int i=0;i<=d+e;i++)h.c[i]%=p;
    return h;
}
static poly cube(poly f){return product(f,product(f,f));}
static poly lhs(poly f,poly D){poly x=cube(f),a=cube(x),b=product(D,x);for(int i=0;i<S;i++)a.c[i]=mod(a.c[i]-b.c[i]);return a;}
static int eval(poly f,int r){int t=0;for(int i=deg(f);i>=0;i--)t=mod(t*r+f.c[i]);return t;}
static void run(int P){
 p=P;
 for(int i=1;i<p;i++){cr[mod(i*i*i)]=i;for(int j=1;j<p;j++)if(mod(i*j)==1)iv[i]=j;assert(iv[i]);}
 int survivors=0,total=0;
 for(int n=0;n<p*p*p*p;n++){
    poly U={0},V={0};int z=n;
    U.c[5]=1;
    for(int i=1;i<5;i++){U.c[i]=z%p;z/=p;}
    U.c[0]=mod(-9*U.c[1]);
    if(!U.c[0]||!eval(U,1)||!eval(U,-1))continue;
    ++total;
    for(int i=0;i<=5;i++)V.c[i]=i%2?U.c[i]:mod(-U.c[i]);
    poly U9=cube(cube(U)),B={0};
    for(int i=1;i<=47;i+=2){
      int z=U9.c[i]+U9.c[i-1];
      if(i>=3)z-=U9.c[i-2]+U9.c[i-3];
      B.c[i]=mod(2*z);
    }
    int h=deg(B);
    if(h!=47&&h!=41&&h!=35)continue;
    int a=(h-32)/3;poly C={0};
    C.c[a]=cr[mod(-iv[6]*B.c[h])];
    int k=iv[mod(-18*C.c[a]*C.c[a])];
    poly D=product((poly){{3,0,6%p}},cube(product(U,V)));
    for(int j=2;j<=a;j+=2){
      poly E=lhs(C,D);
      C.c[a-j]=mod((B.c[h-j]-E.c[h-j])*k);
    }
    poly G=lhs(C,D);int ok=1;
    for(int i=0;i<S;i++)if(G.c[i]!=B.c[i]){ok=0;break;}
    if(ok){
      survivors++;
      printf("U =");for(int i=0;i<=5;i++)printf(" %d",U.c[i]);printf("\n");
    }
 }
 printf("p=%d enumerated=%d screened=%d identities=%d\n",p,p*p*p*p,total,survivors);fflush(stdout);
}
int main(void){run(17);run(23);run(29);run(41);}
