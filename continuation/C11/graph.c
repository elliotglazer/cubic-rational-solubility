/* Residue graphs t on reduced s-line. p = 2 mod 3 odd, p >=5.
   Encode x + lambda*y as x + p*y, lambda^2 = -3. */
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#define MAXP 47
#define QMAX (MAXP*MAXP)
#define N 32
static int p,q;
static unsigned short mult[QMAX][QMAX],plus[QMAX][QMAX],conjtable[QMAX],inv[QMAX];
static int rt[2][QMAX];
static inline int add(int a,int b) {return plus[a][b];}
static inline int mul(int a,int b) {return mult[a][b];}
static inline int neg(int a){return mul(p-1,a);}
static inline int sub(int a,int b){return add(a,neg(b));}
static int cube(int a){return mul(a,mul(a,a));}
typedef struct {int c[N];} poly;
static int deg(poly f){int i=N-1;while(i>=0 && !f.c[i])i--;return i;}
static int same(poly f,poly g){for(int i=0;i<N;i++)if(f.c[i]!=g.c[i])return 0;return 1;}
static poly prod(poly f,poly g){
    poly h={0}; int a=deg(f),b=deg(g); assert(a+b<N);
    for(int i=0;i<=a;i++)if(f.c[i])for(int j=0;j<=b;j++)h.c[i+j]=add(h.c[i+j],mul(f.c[i],g.c[j]));
    return h;
}
static poly join(poly f,poly g,int sign){
    poly h={0};
    for(int i=0;i<N;i++)h.c[i]=add(f.c[i],mul(sign,g.c[i]));
    return h;
}
static poly pow3(poly f){return prod(f,prod(f,f));}
static poly pow9(poly f){return pow3(pow3(f));}
static poly remainder(poly f,poly g){
    int k=deg(g); assert(k>=0);
    for(int j=deg(f);j>=k;j--){
        int a=mul(inv[g.c[k]],f.c[j]);
        for(int i=0;i<=k;i++)f.c[i+j-k]=sub(f.c[i+j-k],mul(a,g.c[i]));
    }
    return f;
}
static int coprime(poly f,poly g){while(deg(g)>=0){poly h=remainder(f,g);f=g;g=h;}return deg(f)==0;}
static void printp(poly f){printf("[");for(int i=0;i<=deg(f);i++)printf("%s%d",i?",":"",f.c[i]);printf("]");}
static void init(int prime){
    p=prime;q=p*p;
    assert(p>=5 && p%3==2 && p<=MAXP);
    for(int i=0;i<q;i++){
        int x=i%p,y=i/p;conjtable[i]=x+p*((p-y)%p);
        inv[i]=0;rt[0][i]=rt[1][i]=-1;
        for(int j=0;j<q;j++){
            int u=j%p,v=j/p;
            plus[i][j]=(x+u)%p+p*((y+v)%p);
            mult[i][j]=(x*u-3*y*v+3*q)%p+p*((x*v+u*y)%p);
            if(mult[i][j]==1)inv[i]=j;
        }
        assert(i==0 || inv[i]);
    }
    for(int i=0;i<p;i++){rt[0][cube(i)]=i;rt[1][cube(i*p)]=i*p;}
}
static poly lhs(poly A,poly D){
    poly a=pow3(A);return join(pow3(a),prod(D,a),p-1);
}
static void run(int b){
    poly R={{1,0,p-1}},L={{1,1}},M={{1,p-1}},C={{3,0,6%p}};
    int count=1;for(int i=0;i<b;i++)count*=q;
    int viable=0,sol=0;
    for(int n=0;n<count;n++){
        poly U={0},V={0},A={0};
        U.c[b]=1; V.c[b]=1;
        int m=n;
        for(int i=0;i<b;i++){
            U.c[i]=m%q;m/=q;
            V.c[i]=conjtable[U.c[i]];
            if((b-i)%2)V.c[i]=neg(V.c[i]);
        }
        if(!coprime(U,V))continue;
        poly Q=prod(U,V);
        if(!coprime(Q,R))continue;
        viable++;
        poly B=prod(R,join(prod(L,pow9(U)),prod(M,pow9(V)),1));
        int h=deg(B),a=(h-2-6*b)/3;
        if(a<0 || a>b || h!=3*a+2+6*b)continue;
        int top=mul(neg(B.c[h]),inv[6%p]);
        int root=rt[(b-a)%2][top];if(root<=0)continue;
        A.c[a]=root;
        poly D=prod(C,pow3(Q));
        int scale=inv[neg(mul(18%p,mul(root,root)))];
        assert(scale);
        for(int j=1;j<=a;j++){
            poly F=lhs(A,D);
            A.c[a-j]=mul(sub(B.c[h-j],F.c[h-j]),scale);
        }
        if(!same(lhs(A,D),B) || !coprime(A,Q))continue;
        for(int i=0;i<=a;i++)assert(A.c[i]==((b-i)%2?neg(conjtable[A.c[i]]):conjtable[A.c[i]]));
        printf(" p=%d b=%d A=",p,b);printp(A);printf(" U=");printp(U);printf(" V=");printp(V);printf("\n");
        sol++;
    }
    printf("p=%d b=%d monic=%d coprime=%d solutions=%d\n",p,b,count,viable,sol);fflush(stdout);
}
int main(void){
    int primes[]={5,11,17,23,29,41,47};
    for(unsigned i=0;i<sizeof(primes)/sizeof(*primes);i++){init(primes[i]);for(int b=0;b<=2;b++)run(b);}
    return 0;
}
