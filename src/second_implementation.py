# Independent checks: (1) brute force over all subsets A subset [1,X-1], X<=16;
# (2) dict-based overlap DP in Python (separate implementation from the C++ solver).
import math,itertools
def F(A,X,k): return sum(1 for i in range(len(A)-k+1) if math.lcm(*A[i:i+k])<X)
def brute(X,k):
    return max(F(list(A),X,k) for r in range(X) for A in itertools.combinations(range(1,X),r))
def py_dp(X,k):
    W=[]
    def rec(start,cur,l):
        if len(cur)==k: W.append(tuple(cur)); return
        for a in range(start+1,X):
            ll=math.lcm(l,a)
            if ll<X: cur.append(a); rec(a,cur,ll); cur.pop()
    rec(0,[],1)
    W.sort(key=lambda w:w[-1])
    suf={s:{} for s in range(1,k)}; best_by_last={}; ans=0; i=0
    while i<len(W):
        j=i
        while j<len(W) and W[j][-1]==W[i][-1]: j+=1
        group=W[i:j]; dps={}
        pref={}; run=0
        for v in range(X):
            pref[v]=run; run=max(run,best_by_last.get(v,0))
        for w in group:
            best=1
            if pref[w[0]]: best=max(best,pref[w[0]]+1)
            for s in range(1,k):
                v=suf[s].get(w[:s],0)
                if v: best=max(best,v+1)
            dps[w]=best; ans=max(ans,best)
        for w in group:
            best_by_last[w[-1]]=max(best_by_last.get(w[-1],0),dps[w])
            for s in range(1,k):
                key=w[k-s:]; suf[s][key]=max(suf[s].get(key,0),dps[w])
        i=j
    return ans
if __name__=='__main__':
    for X in range(2,17):
        for k in range(2,7):
            b,d=brute(X,k),py_dp(X,k)
            assert b==d,(X,k,b,d)
    print("brute-force subsets X<=16, k=2..6: agree with Python DP",flush=True)
    known300=[28,19,17,16,15,14]
    vals=[py_dp(300,k) for k in range(2,8)]
    print("Python DP X=300 k=2..7:",vals,flush=True)
    assert vals==known300
    vals1000=[py_dp(1000,k) for k in range(2,4)]
    print("Python DP X=1000 k=2..3:",vals1000,flush=True)
    assert vals1000==[54,32]
    print("all second-implementation checks OK")
