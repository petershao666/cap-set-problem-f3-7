// G362. Direct pole-adapted rows on the ordered centered profile domain.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
using namespace std;
using Grid=array<int,9>;
using I=__int128;
using T=array<int,3>;
constexpr int P=2;
using Cost=array<I,P>;
int id[105][105],cell[4][4][3][3],lv[4][9];
struct Direction{
    int q,p,idx[3],gate;
    T n;
    Cost centered;
} D[330];
using Coeff=array<long long,797>;
Coeff price[P];
long long tally[3][4]{};
Grid witness[P];
I best[P]={-(I(1)<<124),-(I(1)<<124)};
string show(I x){
    if(x<0)return "-"+show(-x);
    if(x<10)return string(1,char(x+'0'));
    return show(x/10)+char(x%10+'0');
}
void setup(){
    for(auto& p:price)for(auto& s:p){cin>>s;assert(cin);}
    int c=0;
    for(int x=61;x<=89;x++)for(int y=x;y<=104;y++)if(y<=269-x-y&&269-x-y<=104)id[x][y]=c++;
    assert(c==176);c=0;
    for(int x=61;x<=104;x++)for(int y=61;y<=104;y++){
        int z=269-x-y;if(z<61||z>104||(y-z)%3)continue;
        auto &A=D[c++]; T w=A.n={x,y,z};
        sort(w.begin(),w.end()); A.p=id[w[0]][w[1]]; A.gate=w[0]<=65;A.q=(269-x)%3;
        for(int j=0;j<3;j++)A.idx[j]=int(lower_bound(w.begin(),w.end(),A.n[j])-w.begin());
        int a=x-90,b=y-90,f=z-90;
        int R=-a*b-b*f-a*f;
        for(int k=0;k<P;k++){
            auto &p=price[k];
            assert(p[2]==0&&p[7]==0&&p[9]==0&&p[11]==0&&p[12]==0&&p[14]==0);
            A.centered[k]=I(p[8])*(12+39*R+5*a*b*f)+I(p[10])*a*a+I(p[13])*A.gate;
        }
    }
    assert(c==330&&D[0].n[0]==61);
    for(int h=0;h<9;h++){
        int x=h/3,y=h%3;
        lv[0][h]=x;lv[1][h]=y;lv[2][h]=(x+y)%3;lv[3][h]=(3+x-y)%3;
        for(int r=0;r<4;r++)for(int d=0;d<4;d++)if(r!=d)
            cell[r][d][lv[r][h]][lv[d][h]]=h;
    }
}
void check(const Direction* const A[4],const Grid &g){
    int m=0;
    for(int r=0;r<4;r++){
        if(!A[r]->p)++m;
        if(!A[r]->gate)continue;
        int d=r==1?2:1;
        for(int j=0;j<3;j++){
            int n=A[r]->n[j];if(n<100)continue;
            T row{};for(int t=0;t<3;t++)row[t]=g[cell[r][d][j][t]];
            sort(row.begin(),row.end());
            if(row[1]>=42||(n==104&&row[1]==41&&row[2]>=43))return;
        }
    }
    assert(1<=m&&m<=3);
    Cost sum{};
    int Tcolor=-1;
    for(int r=0;r<4;r++)if(!A[r]->p){
        int d=r?0:1,polar=0;
        for(int i=0;i<9;i++)polar+=lv[r][i]*lv[d][i]*g[i];
        int U=-1,code=0,add=1,t=0;
        Cost x{};
        for(int i=0;i<3;i++){
            T row{};
            for(int j=0;j<3;j++)row[j]=g[cell[r][d][i][(j+polar*i)%3]];
            int l=(row[1]+2*row[2])%3;
            if(!i)U=l;else assert(U==l);
            int a=row[0],b=row[1],c=row[2],n=a+b+c;
            assert(n==A[r]->n[i]);
            int ci=(n*l)%3;
            code+=add*((n-row[ci])%3);add*=3;
            t+=a;
            int j=i?5:3;
            for(int k=0;k<P;k++){
                auto& p=price[k];
                x[k]+=I(p[j])*(a*b+b*c+c*a)+I(p[j+1])*a*b*c;
                if(!i)x[k]+=I(p[27])*(l==0);
                int offset=i?21:15;
                for(int z=0;z<3;z++){
                    int y=row[((i?2-z:z)*l)%3];
                    x[k]+=I(p[offset+2*z])*y+I(p[offset+2*z+1])*(y*(y-1)/2);
                }
            }
        }
        code+=27*(U!=0);
        int val=(269-t)%3;
        assert(val==(code%3+code/3%3+code/9%3+3-code/27)%3);
        if(Tcolor<0)Tcolor=val;else assert(Tcolor==val);
        int seen=0;
        for(int s=0;s<4;s++){
            if(s!=r){seen+=A[s]->q==val;assert(A[s]->q==val||A[s]->q==(val+1)%3);}
            T a={61,0,0};
            if(s!=r)for(int i=0;i<3;i++)a[i]=g[cell[r][s][0][i]];
            for(int k=0;k<P;k++){
                auto &p=price[k];
                int j=28+4*A[s]->p;
                I term=p[j];
                for(int i=0;i<3;i++)term+=I(p[j+1+A[s]->idx[i]])*a[i];
                x[k]+=(s==r?1:364)*term;
                if(s!=r)x[k]+=A[s]->centered[k];
            }
        }
        assert(seen==1);
        for(int k=0;k<P;k++)sum[k]+=x[k]+price[k][732+code]+I(price[k][0])+I(price[k][1])*(m-1);
    }
    tally[Tcolor][m]++;
    for(int k=0;k<P;k++){
        I score=sum[k]*(6/m);
        if(score>best[k])best[k]=score,witness[k]=g;
    }
}
int main(){
    setup();
    for(auto& B:D)for(auto& C:D)for(auto& F:D){
        const Direction* A[]={D,&B,&C,&F};
        Grid g;bool ok=true;
        for(int j=0;j<9;j++){
            int v=D[0].n[lv[0][j]]+B.n[lv[1][j]]+C.n[lv[2][j]]+F.n[lv[3][j]]-269;
            if(v<0||v>135||v%3){ok=false;break;}
            g[j]=v/3;
        }
        if(ok)check(A,g);
    }
    for(int t=0;t<3;t++)cout<<"tally "<<t<<" "<<tally[t][1]<<" "<<tally[t][2]<<" "<<tally[t][3]<<endl;
    for(int k=0;k<P;k++){
        cout<<"maximum "<<k<<" "<<show(best[k]);
        for(int c:witness[k])cout<<" "<<c;
        cout<<endl;
    }
}
