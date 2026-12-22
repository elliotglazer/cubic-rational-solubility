/* finite field calculation for quartisections */
extern int printf(const char *,...);
extern int fflush(void*);
extern void exit(int);
#define VV 80
#define MAX 275000
typedef struct{int n,c[VV];} P;
static int inv[]={0,1,7,9,10,8,11,2,5,3,4,6,12};
static void check(int a){if(!a){printf("check failed\n");exit(1);}}
static void normalize(P *f){while(f->n>=0&&!f->c[f->n])f->n--;}
static P decode(int a){P f={-1};while(a){f.c[++f.n]=a%13;a/=13;}return f;}
static int encode(P f){int a=0;for(int i=f.n;i>=0;i--)a=a*13+f.c[i];return a;}
static P mul(P a,P b){
 P f={-1};if(a.n<0||b.n<0)return f; f.n=a.n+b.n;check(f.n<VV);
 for(int i=0;i<=a.n;i++)for(int j=0;j<=b.n;j++)f.c[i+j]+=a.c[i]*b.c[j];
 for(int i=0;i<=f.n;i++)f.c[i]%=13;
 return f;
}
static P add(P a,int c,P b){
 P f={a.n>b.n?a.n:b.n};
 for(int i=0;i<=f.n;i++)f.c[i]=((i<=a.n?a.c[i]:0)+(i<=b.n?c*b.c[i]:0))%13;
 normalize(&f);return f;
}
static P sq(P a){return mul(a,a);}
static P cube(P a){return mul(sq(a),a);}
static P rem(P a,P b){
 check(b.n>=0);
 while(a.n>=b.n){int k=a.n-b.n,s=13-a.c[a.n]*inv[b.c[b.n]]%13;
 for(int j=0;j<=b.n;j++)a.c[j+k]=(a.c[j+k]+s*b.c[j])%13;
 normalize(&a);}
 return a;
}
static P quo(P a,P b){
 check(b.n>=0);P f={a.n-b.n};
 while(a.n>=b.n){int k=a.n-b.n,s=a.c[a.n]*inv[b.c[b.n]]%13;
 f.c[k]=s; for(int j=0;j<=b.n;j++)a.c[j+k]=(a.c[j+k]+(13-s)*b.c[j])%13;
 normalize(&a);}check(a.n<0);return f;
}
static P gcdP(P a,P b){
 while(b.n>=0){P r=rem(a,b);a=b;b=r;}
 return a;
}
static int odd(P f){
 if(f.n<=0)return 0;
 P g={f.n-1};for(int i=1;i<=f.n;i++)g.c[i-1]=i*f.c[i]%13;normalize(&g);
 P H=quo(f,gcdP(f,g));
 int s=1,j=0;
 while(H.n>0){
   j+=s*H.n; s=-s;f=quo(f,H);H=gcdP(H,f);
 }
 if(f.n>0){check(f.n%13==0);P z={f.n/13};for(int i=0;i<=z.n;i++)z.c[i]=f.c[13*i];j+=odd(z);}
 return j;
}
static void run13(P A,P B){
 P R=add(sq(B),3,sq(A)), C=add(mul(decode(6),R),4,sq(B)),R3=mul(decode(4),cube(R));
 for(int i=1;i<2197;i++){
    P p=decode(i),p3=cube(p),U=add(p3,1,mul(B,C));
    P f=mul(p,add(mul(p3,sq(U)),12,mul(R3,cube(B))));
    if(odd(f)>4)continue;
    if(add(p3,12,cube(B)).n<0)continue;
    if(add(p3,12,cube(add(B,6,A))).n<0)continue;
    if(add(p3,12,cube(add(B,7,A))).n<0)continue;
    printf("exception %d/%d %d odd %d\n",encode(A),encode(B),i,odd(f));fflush((void*)0);
 }
}
int main(void){
 for(int c=0;c<13;c++){
   for(int y=1;y<13;y++)run13(decode(169+13*c+y),decode(13));
   for(int y=1;y<=2;y++)run13(decode(y*169+c),decode(1));
   for(int y=1;y<13;y++)for(int z=0;z<13;z++)run13(decode(c*169+y*13+z),decode(180));
   for(int z=0;z<13;z++)if((z+2*c)%13)run13(decode(c*169+z),decode(180));
 }
 return 0;
}