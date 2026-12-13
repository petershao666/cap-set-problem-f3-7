// G363. Use G355 ordered grid reconstruction, changing only the simplex control indices.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using I=__int128;
using T=array<int,3>;
using G=array<int,9>;
using Charge=array<I,NPACKETS>;
constexpr int nprof=176, nperm=990;
T profiles[nprof];
struct Direction {
    T line,rank;
    int t,central,slope,R,P;
};
Direction d[nperm];
int root[9],lev[4][9],spot[4][3][3];
vector<int> group[3],sub[3][3];
// Per-line prices at a root. All values use one integer certificate.
Charge joint[9][729],layers[9][3][46][46], offset[9], dir[9][nperm], factor[9][nperm][3];
string decimal(I z){
    if(z<0) return "-"+decimal(-z);
    if(z<10) return string(1,char('0'+z));
    return decimal(z/10)+char('0'+z%10);
}
void populate(){
    int m=0,n=0;
    for(int x=61;x<=89;x++)for(int y=x;y<=104;y++){
        int z=269-x-y;
        if(z<y||z>104)continue;
        T sorted={x,y,z};profiles[m]=sorted;
        if(m<9)root[m]=n;
        T ordered=sorted;
        do{
            auto& e=d[n];e.line=ordered;e.t=m;e.central=-1;
            int pair=0,prod=1;
            for(int j=0;j<3;j++){
                int k=(j+1)%3;
                e.rank[j]=(ordered[j]>x)+(ordered[j]>y)+(ordered[j]>z);
                if(ordered[k]%3==ordered[(k+1)%3]%3)e.central=j;
                pair+=ordered[j]*ordered[k];prod*=ordered[j];
            }
            assert(e.central>=0);
            e.R=24120-pair;
            e.P=39*e.R+5*(prod-720900+90*e.R)+12;
            e.slope=(ordered[1]+2*ordered[2])%3;
            group[e.slope].push_back(n);
            sub[e.slope][ordered[0]%3].push_back(n);
            n++;
        }while(next_permutation(ordered.begin(),ordered.end()));
        m++;
    }
    assert(n==nperm && m==nprof);
    int used[4][3]={};
    for(int w=0;w<9;w++){
        int x=w/3,y=w%3;
        T a={y,(x+y)%3,(3+y-x)%3};
        for(int r=0;r<4;r++){
            int l=lev[r][w]=r?a[r-1]:x;
            spot[r][l][used[r][l]++]=w;
        }
    }
}
I get(){
    string s;cin>>s;assert(cin);
    bool neg=s.front()=='-';I a=0;
    for(unsigned i=neg;i<s.size();i++){
        assert('0'<=s[i]&&s[i]<='9');
        a=a*10+s[i]-'0';
        assert(a<(I(1)<<103));
    }
    return neg?-a:a;
}
void setup(int k){
    for(int r=0;r<9;r++){
        for(auto &a:joint[r])a[k]=get();
        offset[r][k]=get();
        for(int j=0;j<3;j++){
            int h=profiles[r][j];
            for(int x=0;x<=45;x++)for(int y=x;y<=45;y++){
                int z=h-x-y;
                if(z<y||z>45)continue;
                T cut={x,y,z};
                I cost=get();
                do{
                    layers[r][j][cut[0]][cut[1]][k]=cost;
                }while(next_permutation(cut.begin(),cut.end()));
            }
        }
        I before[nprof],coeff[nprof][3];
        for(int j=0;j<nprof;j++){
            before[j]=get();
            for(int l=0;l<3;l++){
                coeff[j][l]=get();
                if(l&&profiles[j][l-1]==profiles[j][l])assert(coeff[j][l]==coeff[j][l-1]);
            }
        }
        for(int i=0;i<nperm;i++){
            auto& e=d[i];
            dir[r][i][k]=before[e.t];
            for(int l=0;l<3;l++)factor[r][i][l][k]=coeff[e.t][e.rank[l]];
        }
    }
}
bool forbidden(int h,int x,int y,int z){
    int a=min({x,y,z}),c=max({x,y,z}),b=h-a-c;
    return h>=100 && (b>=42||(h==104&&c>=43&&b>=41));
}
struct Result {
    long long count=0;
    Charge best;
    Result(){best.fill(-(I(1)<<126));}
    G witness[NPACKETS];
};
void sweep(int r){
    Result out[5];
    long long trials=0;
    int U=root[r],sigma=d[U].slope;
    for(int V=0;V<nperm;V++){
        int tau=d[V].slope;
        for(int B:group[(tau+sigma)%3]){
            int c=(269-d[U].line[0]-d[V].line[0]-d[B].line[0]+90)%3;
            assert(c>=0);
            for(int F:sub[(tau+3-sigma)%3][c]){
                int code[]={U,V,B,F};
                ++trials;
                G g;
                bool ok=true;
                for(int i=0;i<9;i++){
                    int t=d[U].line[i/3]+d[V].line[i%3]+d[B].line[lev[2][i]]+d[F].line[lev[3][i]]-269;
                    assert(t%3==0);
                    if(t<0||t>135){ok=false;break;}
                    g[i]=t/3;
                }
                if(!ok)continue;
                Charge total={0};
                int m=0;
                for(int u=0;u<4;u++){
                    auto& e=d[code[u]];
                    if(e.t>=9)continue;
                    ++m;
                    Charge val=offset[e.t];
                    int thin=-1;
                    int pos[3]={};
                    for(int j=0;j<3;j++){
                        auto s=spot[u][j];
                        int x=g[s[0]],y=g[s[1]];
                        assert(x+y+g[s[2]]==e.line[j]);
                        if(e.rank[j]==0)thin=j;
                        if(e.rank[j]&&forbidden(e.line[j],x,y,g[s[2]])){ok=false;break;}
                        int order=e.rank[j];
                        if(j>0&&e.line[0]==e.line[j])++order;
                        if(j>1&&e.line[1]==e.line[j])++order;
                        pos[order]=3*(x%3)+(y%3);
                        auto a=layers[e.t][e.rank[j]][x][y];
                        for(int k=0;k<NPACKETS;k++)val[k]+=a[k];
                    }
                    if(!ok)break;
                    assert(thin>=0);
                    int addr=81*pos[0]+9*pos[1]+pos[2];
                    for(int k=0;k<NPACKETS;k++)val[k]+=joint[e.t][addr][k];
                    for(int v=0;v<4;v++){
                        int i=code[v];
                        Charge z=dir[e.t][i];
                        for(int w:spot[u][thin]){
                            auto a=factor[e.t][i][lev[v][w]];
                            for(int k=0;k<NPACKETS;k++)z[k]+=a[k]*g[w];
                        }
                        for(int k=0;k<NPACKETS;k++)val[k]+=(u==v?1:364)*z[k];
                    }
                    for(int k=0;k<NPACKETS;k++)total[k]+=val[k];
                }
                if(!ok)continue;
                auto& a=out[m];a.count++;
                for(int k=0;k<NPACKETS;k++){
                    I cost=total[k]*(12/m);
                    if(cost>a.best[k])a.best[k]=cost,a.witness[k]=g;
                }
            }
        }
    }
    cout<<"trials "<<r<<" "<<trials<<endl;
    for(int m=1;m<=4;m++)if(out[m].count){
        for(int k=0;k<NPACKETS;k++){
            cout<<"max "<<r<<" "<<m<<" "<<out[m].count<<" "<<k<<" "<<decimal(out[m].best[k]);
            for(auto x:out[m].witness[k])cout<<" "<<x;
            cout<<endl;
        }
    }
}

// Compare an initial simplex support flag. Used only to reproduce the indexing in the diagnostic.
void probe(int r,int start,int target){
    auto valid=[](int h,int hi,T c){
        sort(c.begin(),c.end());
        return !(h>=100&&(h+hi>=205||(h+hi==204&&h>=103))&&
                 ((c[2]>=43&&c[1]>=42)||(h==104&&c[2]==45&&c[1]>=41)));
    };
    vector<T> choices[3];
    for(int j=0;j<3;j++)for(int x=0;x<=45;x++)for(int y=0;y<=45;y++){
        int n=profiles[r][j],z=n-x-y;
        if(z<0||z>45)continue;
        if(!j&&(x>y||y>z))continue;
        if(j==1&&(x>y||x>z))continue;
        if(valid(n,max(profiles[r][(j+1)%3],profiles[r][(j+2)%3]),{x,y,z}))choices[j].push_back({x,y,z});
    }
    int k=start-1;
    for(auto x:choices[0])for(auto y:choices[1])for(auto z:choices[2]){
        G g={x[0],x[1],x[2],y[0],y[1],y[2],z[0],z[1],z[2]};
        bool ok=true;
        for(int b=1;b<4&&ok;b++){
            T triples[3],sums={};
            for(int q=0;q<9;q++){
                int j=lev[b][q];
                sums[j]+=g[q];
                triples[j][q/3]=g[q];
            }
            if(*min_element(sums.begin(),sums.end())<61||*max_element(sums.begin(),sums.end())>104)ok=false;
            T sorted=sums;sort(sorted.begin(),sorted.end());if(sorted<profiles[r])ok=false;
            for(int j=0;j<3;j++)if(!valid(sums[j],max(sums[(j+1)%3],sums[(j+2)%3]),triples[j]))ok=false;
        }
        if(!ok)continue;
        ++k;
        if(k==target){
            cout<<k;
            for(int n:g)cout<<" "<<n;
            cout<<endl;
        }
        if(k==target)return;
    }
    assert(false);
}
int main(int argc,char**argv){
    populate();if(argc>1){probe(1,1969879,2733767);probe(3,6011645,8029853);return 0;}for(int k=0;k<NPACKETS;k++)setup(k);
    for(int r=0;r<9;r++)sweep(r);
}







