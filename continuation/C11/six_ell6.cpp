// Horizontal elliptic components of the split degree-three equation at 11.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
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
using prod=array<int,6>;
using Bits=array<uint64_t,3>;
vec section[133];
prod sym[133];
Bits masks[322103];
int index(const int* b){
    int i=5;
    while(i>=0&&!b[i])--i;
    if(i<0)return 0;
    int c=invq[b[i]],k=0;
    for(;i>=0;--i)k=p*k+b[i]*c%p;
    assert(k<322103);return k;
}
void prepare(){
    int n=0;
    for(int i=0,b=1;i<3;++i,b*=p)for(int x=b;x<2*b;++x){
        int a=x%p,u=(x/p)%p,v=x/q;
        section[n]={a,u,v,0};
        sym[n++]={a*a%p,u*u%p,v*v%p,a*u%p,a*v%p,u*v%p};
    }
    assert(n==133);
    for(int i=-1,b=1;i<6;++i){
        int l=i<0?0:b,r=i<0?1:2*b;
        for(int j=l;j<r;++j){
            int a[6]={};
            for(int m=0,c=j;m<6;++m,c/=p)a[m]=c%p;
            assert(index(a)==j);
            for(int h=0;h<133;++h){
                int u=0;for(int m=0;m<6;++m)u+=a[m]*sym[h][m];
                if(u%p==0)masks[j][h/64]|=uint64_t(1)<<(h%64);
            }
        }
        if(i>=0)b*=11;
    }
}
long long admissible[4],matrices[4],rejections[4];
struct Curve{
    int A,B,n,D,point[q][q],X[MAX],Y[MAX],neg[MAX],fr[MAX],op[MAX][MAX];
    int marked[3],H[3];
    vector<int> rat,nonrat,reps,torsion;
    vec base[MAX][MAX],bv[MAX][MAX];
    int masks[MAX][2],N[MAX][133][MAX];
    int lines[MAX][MAX][MAX];
    int vals[12][MAX],den[12][MAX];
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
                base[r][i]=r?vec{1,z,x,y}:vec{1,x,y,sq(x)};
                bv[r][i]=r?vec{1,z,x,0}:vec{1,x,y,0};
                for(int j=0;j<133;++j)N[r][j][i]=sq(eval(section[j],bv[r][i]));
            }
        }
        assert(reps.size()*rat.size()==(size_t)n-rat.size());
    }
    // div line(U,V) = (U)+(V)-(U+V)-(O).
    int line(int U,int V,int x){
        if(!U||!V)return 1;
        if(U==neg[V])return sub(X[x],X[U]);
        int z=U==V?divq(add(mul(3,sq(X[U])),A),mul(2,Y[U])):divq(sub(Y[U],Y[V]),sub(X[U],X[V]));
        return divq(sub(sub(Y[x],Y[U]),mul(z,sub(X[x],X[U]))),sub(X[x],X[op[U][V]]));
    }
    void prep(){
        for(int U:rat)for(int V:rat){
            for(int i=1;i<n;++i)if(fr[i]!=i){
                lines[U][V][i]=line(U,V,i);
                assert(lines[U][V][i]);
            }
        }
    }
    int allowed;
    // Homogeneous evaluation of 1,z_S,x or 1,x,y at a rational point U.
    vec rat_basis(int S,int U){
        if(!U)return vec{0,0,1,0};
        int x=X[U],y=Y[U];
        if(!S)return vec{1,x,y,0};
        if(U==S)return vec{0,1,0,0};
        int z=U==neg[S]?divq(add(mul(3,sq(x)),A),mul(2,y)):divq(add(y,Y[S]),sub(x,X[S]));
        return vec{1,z,x,0};
    }
    int vb[MAX];
    void compute_v(int S){
        vec w{};const auto& u=bv[S][marked[0]];
        if(D==2)w={negq[u[1]],1,0,0};
        else{
            auto& v=bv[S][marked[1]];
            w={sub(mul(u[1],v[2]),mul(u[2],v[1])),sub(u[2],v[2]),sub(v[1],u[1]),0};
        }
        assert(w[0]||w[1]||w[2]);
        for(int i=0;i<D;++i)assert(!eval(w,bv[S][marked[i]]));
        for(int x=1;x<n;++x)if(fr[x]!=x){
            int z=eval(w,bv[S][x]),t=frob[eval(w,bv[S][fr[x]])];
            assert(z||t);
            for(int m=0;m<=p;++m){
                int c=m==p?1:m+p;
                int P=mul(c,z),Q=mul(frob[c],t);
                den[m][x]=divq(sub(Q,P),p);
                vals[m][x]=P==Q?-1:divq(add(Q,P),den[m][x]);
            }
        }
        for(auto r:rat)if(D==3){
            int b=eval(w,rat_basis(S,r));
            assert(b);int c=invq[b];
            vb[r]=c<p?p:quo_mark(c);
            assert(mul(vb[r]==p?1:vb[r]+p,b)<p);
        }
        for(int i=0;i<D;++i)for(int m=0;m<=p;++m)assert(vals[m][marked[i]]==p);
    }
    int quo_mark(int c){return divq(c%p,c/p);}
    int hval(int T,int S,int U,int J,int x){
        int a=lines[T][T][x],b=lines[S][J][x];
        return divq(mul(a,lines[J][U][x]),b);
    }
    void visit(int S,int U,int T,int J,int L,int m,int a,const vec& g){
        ++tested[D];
        int filter=allowed;
        for(int x:nonrat){
            int v=vals[m][x],t1=N[T][a][x];
            if(v<0||!t1)continue;
            int t2=eval(g,base[L][x]);
            if(!t2)continue;
            int t=divq(mul(t1,hval(T,S,U,J,x)),mul(den[m][x],t2));
            if(F[v][t])filter&=masks[x][F[v][t]==1];
            if(!filter)return;
        }
        if(kept[D]++<30){
            printf("E %d %d D %d x",A,B,D);
            for(int l=0;l<D;++l)printf(" %d",marked[l]);
            printf(" c %d S %d U %d T %d a %d g %d %d %d %d mask %d\n",m,S,U,T,a,g[0],g[1],g[2],g[3],filter);
        }
    }
    void test(int S,int U,int T,int m,bool full=false){
        ++matrices[D];
        // J=2T-S, L=J+U. g belongs to the degree-four basis indexed by L.
        int J=op[op[T][T]][neg[S]],L=op[J][U];
        int M[6][10]={};
        for(int i=0;i<D;++i){
            int P=marked[i];
            const auto& z=base[L][P];
            int b=bv[T][P][1],c=bv[T][P][2];
            int u=hval(T,S,U,J,P);
            int r=divq(u,mul(den[m][P],H[i]));
            int rhs[6]={1,sq(b),sq(c),add(b,b),add(c,c),mul(2,mul(b,c))};
            for(int j=0;j<10;++j){
                int x=j<4?z[j]:mul(r,rhs[j-4]);
                M[2*i][j]=x%p;M[2*i+1][j]=x/p;
            }
        }
        int piv[4],rank=0,free=-1;
        for(int j=0;j<(full?3:4);++j){
            int k=rank;while(k<2*D&&!M[k][j])++k;
            if(k==2*D){assert(free<0);free=j;continue;}
            swap(M[rank],M[k]);int f=invq[M[rank][j]];
            for(int l=0;l<10;++l)M[rank][l]=M[rank][l]*f%p;
            for(int i=0;i<2*D;++i)if(i!=rank){
                int u=p-M[i][j];
                for(int l=0;l<10;++l)M[i][l]=(M[i][l]+u*M[rank][l])%p;
            }
            piv[rank++]=j;
        }
        assert(full?rank==3:(rank==4||(D==2&&rank==3)));
        Bits active=::masks[0];
        for(int i=rank;i<2*D;++i){
            auto& a=::masks[index(M[i]+4)];
            for(int j=0;j<3;++j)active[j]&=a[j];
        }
        for(int k=0;k<3;++k)for(uint64_t u=active[k];u;u&=u-1){
            int a=64*k+__builtin_ctzll(u);
            ++systems[D];
            bool valid=true;
            for(int i=0;i<D;++i)if(!N[T][a][marked[i]])valid=false;
            if(!valid){++rejections[D];continue;}
            int R[4]={};
            for(int i=0;i<rank;++i){
                for(int j=0;j<6;++j)R[i]+=M[i][j+4]*sym[a][j];
                R[i]%=p;
            }
            for(int h=0;h<(free<0?1:p);++h){
                vec g{};
                for(int i=0;i<rank;++i)g[piv[i]]=(R[i]+(free<0?0:(p-h)*M[i][free]))%p;
                if(free>=0)g[free]=h;
                for(int i=0;i<D;++i){
                    int P=marked[i];
                    int y=mul(eval(g,base[L][P]),den[m][P]);
                    assert(mul(y,H[i])==mul(N[T][a][P],hval(T,S,U,J,P)));
                }
                visit(S,U,T,J,L,m,a,g);
            }
        }
    }
    bool good(int x,int i){
        if(x==fr[x])return false;
        for(int j=0;j<i;++j)if(x==marked[j]||x==fr[marked[j]])return false;
        return true;
    }
    void run(int d){
        D=d;H[0]=D==2?64:4;H[1]=D==2?75:64;H[2]=75;
        for(int x:reps){
            marked[0]=x;
            for(int j=0;j<(D==2?1:n);++j){
                if(D==3&&!good(j,1))continue;
                if(D==3)marked[1]=j;
                for(int S:rat){
                    int y=op[S][neg[op[x][j]]];
                    if(!good(y,D-1))continue;
                    marked[D-1]=y;++tuples[D];
                    allowed=(1<<torsion.size())-2;

                    if(!allowed)continue;
                    ++admissible[D];
                    compute_v(S);
                    if(D==2){
                        for(int m=0;m<=p;++m)for(int T:rat)test(S,0,T,m);
                    }else{
                        bool hits[12]={};
                        for(int U:rat){
                            hits[vb[U]]=true;
                            for(int T:rat)test(S,U,T,vb[U]);
                        }
                        // An irreducible cubic pole divisor has to be shared in full.
                        for(int m=0;m<=p;++m)if(!hits[m]){
                            for(int T:rat)test(S,0,T,m,true);
                        }
                    }
                }
            }
        }
    }
};
int main(){
    setup();prepare();assert(cube(4)==9&&cube(64)==9&&cube(75)==9&&frob[64]==75);
    static Curve E;int curves=0;
    for(int a=0;a<p;++a)for(int b=0;b<p;++b){
        if((4*a*a*a+27*b*b)%p==0)continue;
        bool ok=true;
        for(int u=1;u<p;++u)if(mul(a,powq(u,4))*p+mul(b,powq(u,6))<a*p+b)ok=false;
        if(!ok)continue;
        ++curves;E.init(a,b);E.prep();E.run(2);E.run(3);
    }
    fprintf(stderr,"curves %d\n",curves);
    for(int d=2;d<=3;++d)fprintf(stderr,"d=%d tuples %lld admissible %lld matrices %lld systems %lld rejected %lld tested %lld kept %lld\n",d,tuples[d],admissible[d],matrices[d],systems[d],rejections[d],tested[d],kept[d]);
}
