// Horizontal elliptic components of the split degree-three equation at 11.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <utility>
using namespace std;
constexpr int p=11,q=121,MAX=180;
using vec=array<int,4>;
int plusq[q][q],timesq[q][q],invq[q],negq[q],frob[q],chi[q],F[q][q];
inline int add(int x,int y){return plusq[x][y];}
inline int sub(int x,int y){return plusq[x][negq[y]];}
inline int mul(int x,int y){return timesq[x][y];}
inline int divq(int x,int y){assert(y);return timesq[x][invq[y]];}
inline int sq(int x){return mul(x,x);}
inline int cube(int x){return mul(x,sq(x));}
int powq(int x,int n){int y=1;for(;n;n>>=1,x=sq(x))if(n&1)y=mul(y,x);return y;}
void setup(){
    for(int i=0;i<q;++i)for(int j=0;j<q;++j){
        int a=i%p,b=i/p,c=j%p,d=j/p;
        plusq[i][j]=(a+c)%p+p*((b+d)%p);
        timesq[i][j]=(a*c+7*b*d)%p+p*((a*d+b*c)%p);
    }
    for(int i=0;i<q;++i){
        negq[i]=mul(i,10);invq[i]=powq(i,119);frob[i]=powq(i,p);chi[i]=powq(i,60);
        assert(!i||(mul(i,invq[i])==1&&(chi[i]==1||chi[i]==10)));
    }
    for(int v=0;v<q;++v)for(int t=0;t<q;++t){
        int R=add(1,mul(3,sq(v))),u=cube(t);
        F[v][t]=chi[mul(t,sub(mul(u,sq(sub(add(u,mul(6,R)),9))),mul(4,cube(R))))];
    }
}
int eval(const vec&v,const vec&w){
    return add(add(mul(v[0],w[0]),mul(v[1],w[1])),add(mul(v[2],w[2]),mul(v[3],w[3])));
}
long long tuples[4],systems[4],tested[4],kept[4];
struct Curve{
    int A,B,n,D,point[q][q],X[MAX],Y[MAX],neg[MAX],fr[MAX],op[MAX][MAX];
    int marked[3],H[3];
    vector<int> rat,nonrat,reps,torsion;
    vec base[MAX][MAX],bv[MAX][MAX];
    int masks[MAX][2],N[MAX][12][MAX];
    int label[MAX];
    int vals[12][MAX];
    int plusP(int i,int j){
        if(!i||!j)return i+j;
        if(neg[i]==j)return 0;
        int a=X[i],b=Y[i],c=X[j],d=Y[j];
        int m=i==j?divq(add(mul(3,sq(a)),A),add(b,b)):divq(sub(d,b),sub(c,a));
        int u=sub(sub(sq(m),a),c),v=sub(mul(m,sub(a,u)),b);
        assert(point[u][v]);
        return point[u][v];
    }
    void init(int a,int b){
        A=a;B=b;n=1;
        for(auto &r:point)for(auto &t:r)t=0;
        for(int x=0;x<q;++x)for(int y=0;y<q;++y)
            if(sq(y)==add(add(cube(x),mul(A,x)),B)){
                point[x][y]=n;X[n]=x;Y[n]=y;++n;
            }
        assert(n<MAX);neg[0]=fr[0]=0;rat={0};torsion={0};
        nonrat.clear();reps.clear();
        for(int i=1;i<n;++i){
            neg[i]=point[X[i]][negq[Y[i]]];fr[i]=point[frob[X[i]]][frob[Y[i]]];
            assert(neg[i]&&fr[i]);
            if(fr[i]==i){
                rat.push_back(i);if(!Y[i])torsion.push_back(i);
            }else if(i<fr[i])nonrat.push_back(i);
        }
        for(int i=0;i<n;++i)for(int j=0;j<n;++j)op[i][j]=plusP(i,j);
        for(int i=0;i<n;++i)if(fr[i]!=i){
            if(all_of(rat.begin(),rat.end(),[&](int r){return op[i][r]>=i;}))reps.push_back(i);
            int x=X[i],y=Y[i];int k=0;
            masks[i][0]=masks[i][1]=0;
            for(int r:torsion){
                int h=r?chi[sub(x,X[r])]:1;assert(h);
                masks[i][h==1]|=1<<k;++k;
            }
            for(int r:rat){
                int z=r?divq(add(y,Y[r]),sub(x,X[r])):x;
                base[r][i]=r?vec{1,z,x,sq(z)}:vec{1,x,y,sq(x)};
                bv[r][i]=r?vec{1,z,x,0}:vec{1,x,y,0};
                for(int j=0;j<=p;++j)N[r][j][i]=j==p?1:sq(add(j,z));
            }
        }
        assert(reps.size()*rat.size()==(size_t)n-rat.size());
    }
    void compute_v(int S){
        // Columns 1 and phi for D=2. For D=3 add x (or y if S=O).
        vec w{};const auto& u=bv[S][marked[0]];
        if(D==2)w={negq[u[1]],1,0,0};
        else{
            auto& v=bv[S][marked[1]];
            w={sub(mul(u[1],v[2]),mul(u[2],v[1])),sub(u[2],v[2]),sub(v[1],u[1]),0};
        }
        assert(w[0]||w[1]||w[2]);
        for(int i=0;i<D;++i)assert(!eval(w,bv[S][marked[i]]));
        for(int x:nonrat){
            int z=eval(w,bv[S][x]),t=frob[eval(w,bv[S][fr[x]])];
            assert(z||t);
            for(int m=0;m<=p;++m){
                int c=m==p?1:m+p;
                int P=mul(c,z),Q=mul(frob[c],t);
                vals[m][x]=P==Q?-1:divq(mul(p,add(Q,P)),sub(Q,P));
            }
        }
    }
    void visit(int r,int j,const vec& g){
        ++systems[D];
        int filters[12];
        int mask=(1<<torsion.size())-1;
        for(auto &k:filters)k=mask;
        tested[D]+=12;
        for(int x:nonrat){
            int a=N[r][j][x],b=eval(g,base[r][x]);
            if(!b||!a)continue;
            int t=divq(a,b);bool any=false;
            for(int m=0;m<=p;++m)if(filters[m]){
                int v=vals[m][x];
                if(v>=0&&F[v][t])filters[m]&=masks[x][F[v][t]==1];
                any|=filters[m]!=0;
            }
            if(!any)return;
        }
        for(int m=0;m<=p;++m)if(filters[m]){
            assert(filters[m]==1); // A split double cover here gives two genus-one valuations.
            if(kept[D]++<30){
                printf("E %d %d D %d x",A,B,D);
                for(int l=0;l<D;++l)printf(" %d",marked[l]);
                printf(" c %d r %d n %d g %d %d %d %d mask %d\n",m,r,j,g[0],g[1],g[2],g[3],filters[m]);
            }
        }
    }
    void test_r(int r){
        // Four coefficient columns and three RHS columns for 1,z,z^2 divided by h_i.
        int M[6][7]={};
        for(int i=0;i<D;++i){
            int P=marked[i];const vec& z=base[r][P];
            for(int j=0;j<7;++j){
                int x=j<4?z[j]:divq(j==4?1:j==5?z[1]:sq(z[1]),H[i]);
                M[2*i][j]=x%p;M[2*i+1][j]=x/p;
            }
        }
        int piv[4],rank=0,free=-1;
        for(int j=0;j<4;++j){
            int k=rank;while(k<2*D&&!M[k][j])++k;
            if(k==2*D){assert(free<0);free=j;continue;}
            swap(M[rank],M[k]);int f=invq[M[rank][j]];
            for(int l=0;l<7;++l)M[rank][l]=M[rank][l]*f%p;
            for(int i=0;i<2*D;++i)if(i!=rank){
                int u=p-M[i][j];
                for(int l=0;l<7;++l)M[i][l]=(M[i][l]+u*M[rank][l])%p;
            }
            piv[rank++]=j;
        }
        assert(rank==4||(D==2&&rank==3));
        for(int j=0;j<=p;++j){
            int R[6];bool okay=true;
            for(int i=0;i<2*D;++i){
                R[i]=j==p?M[i][4]:(j*j*M[i][4]+2*j*M[i][5]+M[i][6])%p;
                if(i>=rank&&R[i])okay=false;
            }
            if(!okay)continue;
            for(int i=0;i<D;++i)if(!N[r][j][marked[i]])okay=false;
            if(!okay)continue;
            for(int h=0;h<(rank==4?1:p);++h){
                vec g{};
                for(int i=0;i<rank;++i)g[piv[i]]=(R[i]+(free<0?0:(p-h)*M[i][free]))%p;
                if(free>=0)g[free]=h;
                for(int i=0;i<D;++i){
                    int P=marked[i];
                    assert(mul(eval(g,base[r][P]),H[i])==N[r][j][P]);
                }
                visit(r,j,g);
            }
        }
    }
    bool good(int x,int i){
        if(x==fr[x])return false;
        for(int j=0;j<i;++j)if(x==marked[j]||x==fr[marked[j]])return false;
        return true;
    }
    void run(int d,int first=64,int second=75){
        D=d;H[0]=D==2?first:4;H[1]=D==2?second:64;H[2]=75;
        for(int x:reps){
            marked[0]=x;
            for(int j=0;j<(D==2?1:n);++j){
                if(D==3&&!good(j,1))continue;
                if(D==3)marked[1]=j;
                for(int S:rat){
                    int y=op[S][neg[op[x][j]]];
                    if(!good(y,D-1))continue;
                    marked[D-1]=y;++tuples[D];
                    compute_v(S);
                    for(int r:rat)test_r(r);
                }
            }
        }
    }
};
int main(int argc,char** argv){
    setup();assert(cube(4)==9&&cube(64)==9&&cube(75)==9&&frob[64]==75);Curve E;int curves=0;
    for(int a=0;a<p;++a)for(int b=0;b<p;++b){
        if((4*a*a*a+27*b*b)%p==0)continue;
        bool ok=true;
        for(int u=1;u<p;++u)if(mul(a,powq(u,4))*p+mul(b,powq(u,6))<a*p+b)ok=false;
        if(!ok)continue;
        ++curves;E.init(a,b);if(argc>1){E.run(2,4,64);E.run(2,4,75);}else{E.run(2);E.run(3);}
    }
    fprintf(stderr,"curves %d\n",curves);
    for(int d=2;d<=3;++d)fprintf(stderr,"d=%d tuples %lld systems %lld tested %lld kept %lld\n",d,tuples[d],systems[d],tested[d],kept[d]);
}
