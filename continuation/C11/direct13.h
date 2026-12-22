int n,B[10][10],v[10],dmax;
using F5=array<w,6>;
F5 bil[10][10][19],ev[N][10][10];
bool fast[N];
w plusF(w x,w y){return plusq[x][y];}
w prodF(w x,w y){return timesq[x][y];}
w negF(w x){return timesq[x][12];}
w det2(w a,w b,w c,w d){return plusF(prodF(a,d),negF(prodF(b,c)));}
w discriminant(const F5& Q){
    int deg=Q[5]?5:4;
    if(!Q[deg])return 0;
    int sz=2*deg-1;
    w mat[9][9]={};
    for(int i=0;i<deg-1;++i)for(int j=0;j<=deg;++j)mat[i][i+j]=Q[deg-j];
    for(int i=0;i<deg;++i)for(int j=0;j<deg;++j)mat[i+deg-1][i+j]=prodF(Q[deg-j],deg-j);
    w r=deg==5?invq[Q[5]]:Q[4];
    for(int j=0;j<sz;++j){
        int k=j;while(k<sz&&!mat[k][j])++k;
        if(k==sz)return 0;
        if(k!=j){swap(mat[k],mat[j]);r=negF(r);}
        r=prodF(r,mat[j][j]);
        for(int l=j+1;l<sz;++l)if(mat[l][j]){
            w a=negF(prodF(mat[l][j],invq[mat[j][j]]));
            for(int i=j+1;i<sz;++i)mat[l][i]=plusF(mat[l][i],prodF(a,mat[j][i]));
        }
    }
    return r;
}
F5 lin(const F5& a,const F5& b,const F5& c,w u,w v,w z){
    F5 X{};for(int i=0;i<6;++i)X[i]=plusF(plusF(prodF(a[i],u),prodF(b[i],v)),prodF(c[i],z));
    return X;
}
F5 polar(const F5& a,const F5& b,const F5& c,w u,w v,w x,w y){
    return lin(a,b,c,prodF(u,x),plusF(prodF(u,y),prodF(v,x)),prodF(v,y));
}
bool setupForm(int j,w x){
    w a[10]={},b[10]={};
    for(int i=0;i<n;++i){
        for(int k=4;k>=0;--k){a[i]=plusF(B[i][k],prodF(a[i],x));b[i]=plusF(B[i][k+5],prodF(b[i],x));}
        for(int l=0;l<n;++l)for(int k=dmax;k>=0;--k)for(int t=0;t<6;++t)
            ev[j][i][l][t]=plusF(bil[i][l][k][t],prodF(ev[j][i][l][t],x));
    }
    for(int i=0;i<n;++i)for(int l=i+1;l<n;++l){
        w det=det2(a[i],b[i],a[l],b[l]);
        if(!det)continue;
        w r=invq[det];
        w u=prodF(b[l],r),v=negF(prodF(b[i],r)),y=negF(prodF(a[l],r)),z=prodF(a[i],r);
        const F5& C=ev[j][i][i];const F5& D=ev[j][i][l];const F5& E=ev[j][l][l];
        F5 c=polar(C,D,E,u,v,u,v),d=polar(C,D,E,u,v,y,z),e=polar(C,D,E,y,z,y,z);
        for(int h=0;h<n;++h)for(int k=h;k<n;++k)
            if(polar(c,d,e,a[h],b[h],a[k],b[k])!=ev[j][h][k])return false;
        for(int t=0;t<q;++t)form[j][t]=discriminant(polar(c,d,e,1,t,1,t));
        w lead=discriminant(e);
        for(int x0=0;x0<q;++x0)for(int x1=0;x1<q;++x1)
            in[j][x0][x1]=!x0?timesq[lead][p16[x1]]:timesq[p16[x0]][form[j][timesq[x1][invq[x0]]]];
        return true;
    }
    return false;
}
w evalDirect(int j){
    F5 X{};
    for(int h=0;h<n;++h)if(v[h])for(int k=h;k<n;++k)if(v[k]){
        w t=v[h]*v[k]*(k==h?1:2)%13;
        for(int m=0;m<6;++m)X[m]=plusF(X[m],prodF(t,ev[j][h][k][m]));
    }
    return discriminant(X);
}
