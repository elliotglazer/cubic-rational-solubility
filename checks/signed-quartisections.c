/* Residual maps for signed quartisections.
 * C11, no dependencies beyond printf and exit. Input pairs A/B, p/q
 * stand for v and t. A polynomial is encoded in base field_size
 * with the constant coefficient as the units digit. Elements of
 * F_(r^2) have encoding a+r*b, with (0,1)^2=-1 at r=7 and 2 at r=13.
 */
#ifdef NO_SYSTEM_HEADERS
extern int printf(const char *,...);
extern void exit(int);
#else
#include <stdio.h>
#include <stdlib.h>
#endif

#define VV 80
#define MAX 275000
typedef struct { int n,c[VV]; } P;
static int r,qsize,limit;
static int times[169][169],plus[169][169],inv[169],chi[169];
static int powers[8];
static int xx[21];
static unsigned has[65536];
static unsigned char signs[21][49][49];

static void check(int a){
    if(!a){printf("check failed\n");exit(1);}
}

static void init_field(int size){
    qsize=size;
    r=(qsize==7||qsize==49)?7:13;
    limit=qsize==r?4:2;
    for(int x=0;x<r*r;x++)for(int y=0;y<r*r;y++){
        int a=x%r,b=x/r,c=y%r,d=y/r;
        times[x][y]=(a*c+(r==7?6:2)*b*d)%r+r*((a*d+b*c)%r);
        plus[x][y]=(a+c)%r+r*((b+d)%r);
        if(times[x][y]==1)inv[x]=y;
    }
    powers[0]=1;
    int cap=qsize==7?7:qsize==49?4:qsize==169?2:3;
    for(int i=1;i<=cap;i++)powers[i]=powers[i-1]*qsize;
}

static void normalize(P *f){while(f->n>=0&&!f->c[f->n])f->n--;}
static P decode(int a){P f={-1};while(a){f.c[++f.n]=a%qsize;a/=qsize;}return f;}
static int encode(P f){int a=0;for(int i=f.n;i>=0;i--)a=a*qsize+f.c[i];return a;}
static P mul(P a,P b){
 P f={-1};if(a.n<0||b.n<0)return f; f.n=a.n+b.n;check(f.n<VV);
 for(int i=0;i<=a.n;i++)for(int j=0;j<=b.n;j++)f.c[i+j]=plus[f.c[i+j]][times[a.c[i]][b.c[j]]];

 return f;
}
static P add(P a,int c,P b){
 P f={a.n>b.n?a.n:b.n};
 for(int i=0;i<=f.n;i++)f.c[i]=plus[i<=a.n?a.c[i]:0][i<=b.n?times[c][b.c[i]]:0];
 normalize(&f);return f;
}
static P sq(P a){return mul(a,a);}
static P cube(P a){return mul(sq(a),a);}
static P rem(P a,P b){
 check(b.n>=0);
 while(a.n>=b.n){int k=a.n-b.n,s=times[r-1][times[a.c[a.n]][inv[b.c[b.n]]]];
 for(int j=0;j<=b.n;j++)a.c[j+k]=plus[a.c[j+k]][times[s][b.c[j]]];
 normalize(&a);}
 return a;
}
static P quo(P a,P b){
 check(b.n>=0);P f={a.n-b.n};
 while(a.n>=b.n){int k=a.n-b.n,s=times[a.c[a.n]][inv[b.c[b.n]]];
 f.c[k]=s; for(int j=0;j<=b.n;j++)a.c[j+k]=plus[a.c[j+k]][times[times[r-1][s]][b.c[j]]];
 normalize(&a);}check(a.n<0);return f;
}
static P gcdP(P a,P b){
 while(b.n>=0){P r=rem(a,b);a=b;b=r;}
 return a;
}
static int odd(P f){
 if(f.n<=0)return 0;
 P g={f.n-1};for(int i=1;i<=f.n;i++)g.c[i-1]=times[i%r][f.c[i]];normalize(&g);
 P H=quo(f,gcdP(f,g));
 int s=1,j=0;
 while(H.n>0){
   j+=s*H.n; s=-s;f=quo(f,H);H=gcdP(H,f);
 }
 if(f.n>0){check(f.n%r==0);P z={f.n/r};for(int i=0;i<=z.n;i++)z.c[i]=f.c[r*i];j+=odd(z);}
 return j;
}
static int eval(P f,int x){
 int a=0;for(int i=f.n;i>=0;i--)a=plus[times[a][x]][f.c[i]];return a;
}
/* Pretest on 21 points of F_49 at the prime 7.
 * A constant from F_7 is a square in F_49. For candidate coefficients
 * in F_49 one must allow both signs. Zeros are wildcards on either side.
 */
static void init_filter(void){
    for(int i=0;i<65536;i++)has[i]=0;
    for(int x=1;x<49;x++)chi[times[x][x]]=1;
    for(int x=1;x<49;x++)if(!chi[x])chi[x]=2;
    for(int i=0;i<21;i++)xx[i]=i+7;
    for(int d=0;d<=limit;d++)for(int x=powers[d];x<2*powers[d];x++)
    for(int a=0;a<=(qsize==49);a++){
        unsigned s=0,w=0;
        for(int i=0;i<21;i++){
            int c=chi[eval(decode(x),xx[i])];
            if(c==2-a)s|=1u<<i;
            if(!c)w|=1u<<i;
        }
        for(unsigned y=w;;y=(y-1)&w){
            unsigned z=s|y;
            has[z>>5]|=1u<<(z&31);
            if(y==0)break;
        }
    }
}
/* Evaluate f(t,v) = t (t^3(t^3+6R-9)^2-4R^3). */
static void tab(P A,P B){
 for(int i=0;i<21;i++){
   int a=eval(A,xx[i]),b=eval(B,xx[i]);int v=times[a][inv[b]];
   int R=plus[1][times[3][times[v][v]]];
   for(int p=0;p<49;p++)for(int q=0;q<49;q++){
      int t=times[p][inv[q]],h=times[t][times[t][t]],g=plus[h][plus[times[6][R]][5]];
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

/* q^10 B^6 F(p/q,A/B). */
static P F(P A,P B,P p,P q){
    P R=add(sq(B),3,sq(A)),z=cube(p);
    P g=add(mul(z,sq(B)),1,mul(add(mul(decode(6),R),(2*r-9)%r,sq(B)),cube(q)));
    /* In the preceding sum 2*r-9 stands for -9, reduced in F_r. */
    return mul(p,add(mul(sq(B),mul(z,sq(g))),r-4,mul(cube(R),cube(cube(q)))));
}

static long long distinct,complete,exceptional,section;
static void count(P A,P B,P p,P q){
    if(gcdP(p,q).n>0)return;
    complete++;
    P f=F(A,B,p,q);
    int n=odd(f);
    if(n>limit)return;
    /* Three section types, up to a cube root of unity. */
    int root=r==7?2:6;
    for(int j=-1;j<=1;j++){
        P D=add(B,(r+j*root)%r,A);
        if(add(cube(mul(p,B)),r-1,cube(mul(q,D))).n<0){
            section++;
            return;
        }
    }
    printf("exception %d  v=%d/%d  t=%d/%d  odd=%d\n",
           qsize,encode(A),encode(B),encode(p),encode(q),n);
    exceptional++;
}

typedef struct { int code; unsigned char ev[21],full; } Entry;
static Entry num[3][MAX],den[3][MAX];
static int np[3],nq[3];

static int homogeneous(P a,int m,P b,int n){
    int j=m-a.n,k=n-b.n;
    return (j<k?j:k)+gcdP(a,b).n;
}
static void push(Entry *e,int code,int full){
    P p=decode(code);
    e->code=code;
    e->full=full;
    for(int k=0;k<21;k++)e->ev[k]=eval(p,xx[k]);
}

static void go7(int Ac,int Bc,int e){
    P A=decode(Ac),B=decode(Bc),l=add(B,2,A),right=add(B,5,A);
    tab(A,B);
    int split=(e==2&&Bc==7);
    for(int m=1;m<=(qsize==7?6:3);m++){
        int cut=(e==2)?(m<=3?0:m==4?1:m==5?3:4):
                (qsize==49?(m==3?2:0):(m<=4?0:m-4));
        int low=cut-e;
        for(int k=0;k<3;k++)np[k]=nq[k]=0;
        for(int j=0;j<=m;j++)for(int i=powers[j];i<2*powers[j];i++){
            P p=decode(i);
            int h=homogeneous(p,m,B,e);
            if(h>=low&&(!split||h!=1||j<m)){
                check(nq[h]<MAX);
                push(&den[h][nq[h]++],i,j==m);
            }
            int u=homogeneous(p,m,l,e),v=homogeneous(p,m,right,e);
            int k=u<v?u:v;
            if(k>=low){
                for(int a=1;a<qsize;a++)if(a<times[2][a]&&a<times[4][a]){
                    check(np[k]<MAX);
                    push(&num[k][np[k]++],encode(mul(p,decode(a))),j==m);
                }
            }
        }
        for(int k=0;k<=2;k++)for(int h=0;h<=2;h++){
            if(k+h<cut)continue;
            for(int i=0;i<np[k];i++)for(int j=0;j<nq[h];j++){
                Entry *p=&num[k][i],*q=&den[h][j];
                if(!p->full&&!q->full)continue;
                distinct++;
                if(pretest(p->ev,q->ev))
                    count(A,B,decode(p->code),decode(q->code));
            }
        }
    }
}

/* Stabilizer of denominator x^2+1, allowing A to change sign. */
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

static void go13(int Ac,int Bc){
    P A=decode(Ac),B=decode(Bc);
    for(int i=1;i<2197;i++){
        P p=decode(i);
        /* It is harmless to allow common factors with B, as
         * clearing both denominators changes by even powers. */
        P f=F(A,B,p,B);
        distinct++;
        if(odd(f)>4)continue;
        if(add(cube(p),12,cube(B)).n<0)continue;
        if(add(cube(p),12,cube(add(B,6,A))).n<0)continue;
        if(add(cube(p),12,cube(add(B,7,A))).n<0)continue;
        printf("exception 13  v=%d/%d  t=%d/%d  odd=%d\n",
            Ac,Bc,i,Bc,odd(f));
        exceptional++;
    }
}
static void report(void){
    printf("field=%d  candidates=%lld  fully tested coprime=%lld  "
        "sections=%lld  exceptions=%lld\n",qsize,distinct,complete,section,exceptional);
    distinct=complete=section=exceptional=0;
}
int main(void){
    init_field(7);
    init_filter();
    for(int c=0;c<4;c++)for(int d=1;d<7;d++)go7(49+7*c+d,7,2);
    for(int c=0;c<7;c++)go7(49+c,1,2);
    for(int A=1;A<343;A++)if(A%50&&minimal(A))go7(A,50,2);
    report();
    go7(7,1,1);
    report();
    init_field(49);
    init_filter();
    go7(49,1,1);
    report();

    init_field(13);
    for(int c=0;c<13;c++){
        for(int y=1;y<13;y++)go13(169+13*c+y,13);
        for(int y=1;y<=2;y++)go13(y*169+c,1);
        for(int y=0;y<13;y++)for(int z=0;z<13;z++)
            if(y||(z+2*c)%13)go13(c*169+y*13+z,180);
    }
    report();
    init_field(169);
    for(int i=1;i<169*169;i++)for(int j=0;j<=169;j++){
        P p=decode(i),q=decode(j==0?1:168+j);
        if(p.n==0&&q.n==0)continue;
        distinct++;
        count(decode(169),decode(1),p,q);
    }
    report();
    return 0;
}
