/* finite field calculation for quartisections */
extern int printf(const char *,...);
extern int fflush(void*);
extern void exit(int);
#define VV 80
#define MAX 275000
typedef struct{int n,c[VV];} P;
static int pow7[11]={1,7,49,343,2401,16807,117649,823543,5764801,40353607,282475249};
static int inv[7]={0,1,4,5,2,3,6};
static void check(int a){if(!a){printf("check failed\n");exit(1);}}
static void normalize(P *f){while(f->n>=0&&!f->c[f->n])f->n--;}
static P decode(int a){P f={-1};while(a){f.c[++f.n]=a%7;a/=7;}return f;}
static int encode(P f){int a=0;for(int i=f.n;i>=0;i--)a=a*7+f.c[i];return a;}
static P mul(P a,P b){
 P f={-1};if(a.n<0||b.n<0)return f; f.n=a.n+b.n;check(f.n<VV);
 for(int i=0;i<=a.n;i++)for(int j=0;j<=b.n;j++)f.c[i+j]+=a.c[i]*b.c[j];
 for(int i=0;i<=f.n;i++)f.c[i]%=7;
 return f;
}
static P add(P a,int c,P b){
 P f={a.n>b.n?a.n:b.n};
 for(int i=0;i<=f.n;i++)f.c[i]=((i<=a.n?a.c[i]:0)+(i<=b.n?c*b.c[i]:0))%7;
 normalize(&f);return f;
}
static P sq(P a){return mul(a,a);}
static P cube(P a){return mul(sq(a),a);}
static P rem(P a,P b){
 check(b.n>=0);
 while(a.n>=b.n){int k=a.n-b.n,s=7-a.c[a.n]*inv[b.c[b.n]]%7;
 for(int j=0;j<=b.n;j++)a.c[j+k]=(a.c[j+k]+s*b.c[j])%7;
 normalize(&a);}
 return a;
}
static P quo(P a,P b){
 check(b.n>=0);P f={a.n-b.n};
 while(a.n>=b.n){int k=a.n-b.n,s=a.c[a.n]*inv[b.c[b.n]]%7;
 f.c[k]=s; for(int j=0;j<=b.n;j++)a.c[j+k]=(a.c[j+k]+(7-s)*b.c[j])%7;
 normalize(&a);}check(a.n<0);return f;
}
static P gcdP(P a,P b){
 while(b.n>=0){P r=rem(a,b);a=b;b=r;}
 return a;
}
static int odd(P f){
 if(f.n<=0)return 0;
 P g={f.n-1};for(int i=1;i<=f.n;i++)g.c[i-1]=i*f.c[i]%7;normalize(&g);
 P H=quo(f,gcdP(f,g));
 int s=1,j=0;
 while(H.n>0){
   j+=s*H.n; s=-s;f=quo(f,H);H=gcdP(H,f);
 }
 if(f.n>0){check(f.n%7==0);P z={f.n/7};for(int i=0;i<=z.n;i++)z.c[i]=f.c[7*i];j+=odd(z);}
 return j;
}
/* F_49 = F7[i], i^2 = -1. */
static int times[49][49],plus[49][49],inv49[49],chi[49],xx[21];
static unsigned has[65536];
static unsigned char signs[21][49][49];
static int eval(P f,int x){
 int a=0;for(int i=f.n;i>=0;i--)a=plus[times[a][x]][f.c[i]];return a;
}
static void init(void){
 for(int x=0;x<49;x++)for(int y=0;y<49;y++){
   int a=x%7,b=x/7,c=y%7,d=y/7;
   times[x][y]=(a*c+6*b*d)%7+7*((a*d+b*c)%7);
   plus[x][y]=(a+c)%7+7*((b+d)%7);
   if(times[x][y]==1)inv49[x]=y;
 }
 for(int x=1;x<49;x++)chi[times[x][x]]=1;
 for(int x=1;x<49;x++)if(!chi[x])chi[x]=2;
 for(int i=0;i<21;i++)xx[i]=i+7;
 for(int d=0;d<=4;d++)for(int x=pow7[d];x<2*pow7[d];x++){
   unsigned s=0,w=0;
   for(int i=0;i<21;i++){
     int c=chi[eval(decode(x),xx[i])];
     if(c==2)s|=1u<<i;
     if(!c)w|=1u<<i;
   }
   for(unsigned y=w;;y=(y-1)&w){
      unsigned z=s|y;has[z>>5]|=1u<<(z&31);
      if(y==0)break;
   }
 }
}
/* Evaluate f(t,v) = t (t^3(t^3+6R-9)^2-4R^3). */
static void tab(P A,P B){
 for(int i=0;i<21;i++){
   int a=eval(A,xx[i]),b=eval(B,xx[i]);int v=times[a][inv49[b]];
   int R=plus[1][times[3][times[v][v]]];
   for(int p=0;p<49;p++)for(int q=0;q<49;q++){
      int t=times[p][inv49[q]],h=times[t][times[t][t]],g=plus[h][plus[times[6][R]][5]];
      int f=times[t][plus[times[h][times[g][g]]][times[3][times[R][times[R][R]]]]];
      signs[i][p][q]=!b?0:!q?(p?1:0):chi[f];
   }
 }
}
static int pretest(const unsigned char *p,const unsigned char *q){
 unsigned s=0,w=0;
 for(int i=0;i<21;i++){
   unsigned c=signs[i][p[i]][q[i]];
   s|=(c>>1)<<i;w|=(c==0)<<i;
 }
 for(unsigned y=w;;y=(y-1)&w){
    unsigned z=s|y;if(has[z>>5]&(1u<<(z&31)))return 1;
    if(y==0)break;
 }
 return 0;
}
static P F(P A,P B,P p,P q){
 P R=add(sq(B),3,sq(A)),z=cube(p),g=add(mul(z,sq(B)),1,mul(add(mul(decode(6),R),5,sq(B)),cube(q)));
 return mul(p,add(mul(sq(B),mul(z,sq(g))),3,mul(cube(R),cube(cube(q)))));
}
typedef struct{int code;unsigned char ev[21];unsigned char full;} Entry;
static Entry num[3][MAX],den[3][MAX];static int np[3],nq[3];
static long long cand,pre,pairs;
static int homogeneous(P a,int m,P b,int n){int j=m-a.n,k=n-b.n;return (j<k?j:k)+gcdP(a,b).n;}
static void push(Entry *e,int code,int full){
 P p=decode(code);e->code=code;e->full=full;
 for(int k=0;k<21;k++)e->ev[k]=eval(p,xx[k]);
}
static void go(int Ac,int Bc,int e){
 P A=decode(Ac),B=decode(Bc),l=add(B,2,A),r=add(B,5,A);
 tab(A,B);
 int split=e==2&&Bc==7;
 for(int m=1;m<=6;m++){
   for(int k=0;k<3;k++)np[k]=nq[k]=0;
   for(int j=0;j<=m;j++)for(int i=pow7[j];i<2*pow7[j];i++){
      P p=decode(i);
      int h=homogeneous(p,m,B,e);
      if((m<=5||h>=1)&&(!split||h!=1||j<m))push(&den[h][nq[h]++],i,j==m);
      int u=homogeneous(p,m,l,e),v=homogeneous(p,m,r,e);
      int k=u<v?u:v;
      if(m<=5||k>=1){
         push(&num[k][np[k]++],i,j==m);push(&num[k][np[k]++],encode(mul(p,decode(6))),j==m);
      }
   }
   for(int k=0;k<=2;k++)for(int h=0;h<=2;h++){
      if((m==5&&k+h<1)||(m==6&&k+h<2))continue;
      for(int i=0;i<np[k];i++)for(int j=0;j<nq[h];j++){
        Entry *p=&num[k][i],*q=&den[h][j];if(!p->full&&!q->full)continue;
        cand++; if(!pretest(p->ev,q->ev))continue; pre++;
        P a=decode(p->code),b=decode(q->code);if(gcdP(a,b).n>0)continue;
        pairs++;P f=F(A,B,a,b);
        int n=odd(f);if(n<=4){
          int id=0;
          if(homogeneous(a,m,l,e)==e&&homogeneous(b,m,B,e)==e&&m==e){
            P a3=cube(mul(a,B)),b3=cube(mul(b,l));if(add(a3,6,b3).n<0)id=1;
          }
          if(homogeneous(a,m,r,e)==e&&homogeneous(b,m,B,e)==e&&m==e){
            P a3=cube(mul(a,B)),b3=cube(mul(b,r));if(add(a3,6,b3).n<0)id=1;
          }
          if(!id)printf("survivor v=%d/%d t=%d/%d odd=%d%s\n",Ac,Bc,p->code,q->code,n,f.n<0?" zero":"");
        }
      }
   }
 }
 printf("v %d/%d %lld %lld %lld\n",Ac,Bc,cand,pre,pairs);fflush((void*)0);
}
static int minimal(int A){
 int a=A/49,b=(A/7)%7,c=A%7;
 for(int v=0;v<8;v++)for(int s=1;s<=6;s+=5)for(int k=1;k<=6;k+=5){
   int w=(v<7),u=(v==7?1:v),m=inv[(w*w+u*u)%7]*k;
   int x=(a*w*w+b*w*u+c*u*u)%7,y=(c*w*w+6*b*w*u+a*u*u)%7,z=(2*(c+7-a)*w*u+b*(w*w+6*u*u))%7;
   int B=(x*m%7)*49+(z*m*s%7)*7+y*m%7;
   if(B<A)return 0;
 }
 return 1;
}
int main(void){init();go(7,1,1);return 0;}