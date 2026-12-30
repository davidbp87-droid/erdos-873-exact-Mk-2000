#include <bits/stdc++.h>
using namespace std;
int X,K,Wd;
vector<vector<unsigned long long>> cand;
struct HMap{
    struct Entry{ unsigned __int128 key; uint8_t val; uint8_t occ; };
    vector<Entry> t; size_t mask; size_t sz=0;
    HMap(){}
    HMap(size_t cap){init(cap);}
    void init(size_t cap){ t.assign(cap,Entry{0,0,0}); mask=cap-1; }
    static inline uint64_t hash128(unsigned __int128 x){
        uint64_t z=(uint64_t)x ^ (uint64_t)(x>>64)*0x9e3779b97f4a7c15ULL;
        z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return z^(z>>31);
    }
    int get(unsigned __int128 key) const {
        size_t i=hash128(key)&mask;
        while(true){ const Entry& e=t[i]; if(!e.occ) return 0; if(e.key==key) return e.val; i=(i+1)&mask; }
    }
    void putmax(unsigned __int128 key,int v){
        size_t i=hash128(key)&mask;
        while(true){ Entry& e=t[i]; if(!e.occ){e.occ=1;e.key=key;e.val=(uint8_t)v;sz++;return;} if(e.key==key){ if(v>e.val)e.val=(uint8_t)v; return;} i=(i+1)&mask; }
    }
};
vector<HMap> suf;
vector<int> bestByLast, prefv;
int answer=0; vector<int> bestWindow;
long long windows=0;
vector<pair<unsigned __int128,uint8_t>> group; // packed window, dp
inline unsigned __int128 packArr(const int* p,int s){ unsigned __int128 key=0; for(int i=0;i<s;i++) key=(key<<12)|(unsigned)p[i]; return key; }
int curArr[16]; int Mlast;
void genRec(int start,int depth,int l){
    if(depth==K-1){
        windows++;
        int w[16]; for(int i=0;i<K-1;i++) w[i]=curArr[i]; w[K-1]=Mlast;
        int best=1;
        int p0=prefv[w[0]]; if(p0>0) best=max(best,p0+1);
        for(int s=1;s<K;s++){
            int v=suf[s].get(packArr(w,s));
            if(v>0) best=max(best,v+1);
        }
        if(best>answer){answer=best; bestWindow.assign(w,w+K);}
        group.emplace_back(packArr(w,K),(uint8_t)best);
        return;
    }
    int rem=(K-1)-depth;
    int amax=Mlast-rem;
    const auto& bits=cand[l];
    int w0=(start+1)/64;
    for(int wi=w0;wi<Wd;wi++){
        unsigned long long word=bits[wi];
        if(wi==w0) word&=(~0ULL<<((start+1)%64));
        while(word){
            int b=__builtin_ctzll(word); int a=wi*64+b; word&=word-1;
            if(a>amax) return;
            if(a==0) continue;
            curArr[depth]=a;
            genRec(a,depth+1,std::lcm(l,a));
        }
    }
}
int main(int argc,char**argv){
    X=atoi(argv[1]); K=atoi(argv[2]);
    auto t0=chrono::steady_clock::now();
    Wd=(X+63)/64;
    cand.assign(X,vector<unsigned long long>(Wd,0));
    for(int l=1;l<X;l++) for(int a=1;a<X;a++) if(std::lcm(l,a)<X) cand[l][a/64]|=1ULL<<(a%64);
    suf.resize(K);
    // capacities by s (entries approx windows_s)
    size_t caps_big[]={0,1<<12,1<<18,1<<21,1<<23,1<<24,1<<26,1<<27,1<<28};
    size_t caps_small[]={0,1<<11,1<<14,1<<16,1<<19,1<<21,1<<23,1<<24,1<<25};
    size_t* caps=(X<=1100?caps_small:caps_big);
    for(int s=1;s<K;s++) suf[s].init(caps[s]);
    bestByLast.assign(X,0); prefv.assign(X,0);
    if(K==1){ cout<<"X="<<X<<" k=1 M="<<X-1<<"\n"; return 0; }
    for(Mlast=1;Mlast<X;Mlast++){
        int run=0; for(int v=0;v<X;v++){prefv[v]=run; run=max(run,bestByLast[v]);}
        group.clear();
        genRec(0,0,Mlast);
        // insert group
        for(auto& pr: group){
            unsigned __int128 packed=pr.first; int dp=pr.second;
            int w[16]; unsigned __int128 tmp=packed;
            for(int i=K-1;i>=0;i--){ w[i]=(int)(tmp&0xFFF); tmp>>=12; }
            if(dp>bestByLast[Mlast]) bestByLast[Mlast]=dp;
            for(int s=1;s<K;s++) suf[s].putmax(packArr(w+K-s,s),dp);
        }
        if(Mlast%500==0) cerr<<"last="<<Mlast<<" windows="<<windows<<" ans="<<answer<<" s="<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<"\n";
    }
    cout<<"X="<<X<<" k="<<K<<" M="<<answer<<" windows="<<windows;
    for(int s=1;s<K;s++) cout<<" suf"<<s<<"="<<suf[s].sz;
    cout<<" total_s="<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<"\nbestwindow";
    for(int v:bestWindow) cout<<" "<<v;
    cout<<"\n";
    return 0;
}
