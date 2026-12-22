/* Preselect U for graph equation b=4 by leading and trailing coefficients.
   See inert.md. All calculations fit int32 for p <= 281 after reductions. */
#include <stdio.h>
#include <assert.h>
static int p,iv[300],cr[300],cub[300],ninth[300];
static int mod(int x){x%=p;return x<0?x+p:x;}
static void init(int P){
    p=P;assert(p>3&&p%3==2&&p<=281);
    for(int i=0;i<p;i++){
        cub[i]=mod(i*i*i);
        cr[cub[i]]=i;
        for(int j=1;j<p;j++)if(i*j%p==1)iv[i]=j;
        assert(!i||iv[i]);
    }
    for(int i=0;i<p;i++)ninth[i]=cub[cub[i]];
}
static long long tried,passed;
static void filter(int x,int y,int z,int w,int a,int c,int d){
    ++tried;
    int u=mod(1+y+w),v=mod(x+z);
    int t=mod(a+c+d);
    if(!t||mod(t*t-cr[9%p]*mod(u*u-v*v)))return;
    for(int r=2;r<=4;r++){
        int s=r*r;
        int P=mod((s+y)*s+w),Q=mod(r*(s*x+z));
        int U=mod(P+Q),V=mod(P-Q);
        int C=mod((s*a+c)*s+d);
        if(mod(ninth[C]-(3+6*s)*mod(cub[C]*cub[mod(U*V)])-(1-s)*((1+r)*ninth[U]+(1-r)*ninth[V])))return;
    }
    ++passed;
    printf("%d %d %d %d %d\n",p,w,z,y,x);
}
static void run(int P,int j){
    init(P);tried=passed=0;
    /* δ^3 = -1 if j=1; 2 otherwise. */
    int delta=(j?p-1:cr[2]);
    for(int a=0;a<p;a++){
        int x=mod((3*cub[a]-1)*iv[9%p]);
        int B=mod(ninth[a]-9*cub[a]+18*mod(cub[a]*mod(x*x))+72*x*x+168*cub[x]);
        int D=mod(6+36*x);
        if(!a){
            /* Coefficient two slots below the top forces z. */
            for(int y=0;y<p;y++)for(int w=1;w<p;w++){
                int z=mod(-mod(B+D*y)*iv[18%p]);
                /* C has degree at most two. Pass this small list for exact testing. */
                ++tried;++passed;
                printf("%d %d %d %d %d\n",p,w,z,y,x);
            }
            continue;
        }
        int scale=iv[mod(18*a*a)];
        int c0=mod(B*scale), cy=mod(D*scale), cz=mod(18*scale);
        for(int w=1;w<p;w++){
            int d=mod(delta*w);
            if(j){
                for(int k=0;k<2;k++){
                    int z=mod((k?2:-4)*mod(w*iv[9%p]));
                    for(int y=0;y<p;y++)filter(x,y,z,w,a,mod(c0+cy*y+cz*z),d);
                }
            }else{
                int S=mod(27*mod(delta*delta)*w);
                int L=mod(S*cy-54*w);
                for(int z=0;z<p;z++){
                    int cf=mod(c0+cz*z);
                    int M=mod(10*w*w+54*z*z+18*w*z-S*cf);
                    if(L){
                        int y=mod(M*iv[L]);filter(x,y,z,w,a,mod(cf+cy*y),d);
                    }else if(!M){
                        for(int y=0;y<p;y++)filter(x,y,z,w,a,mod(cf+cy*y),d);
                    }
                }
            }
        }
    }
    fprintf(stderr,"p=%d j=%d tried=%lld passed=%lld\n",p,j,tried,passed);
}
int main(void){
    int j0[]={5,11,47,89,149,281};
    int j1[]={11,83};
    for(int i=0;i<6;i++)run(j0[i],0);
    for(int i=0;i<2;i++)run(j1[i],1);
}
