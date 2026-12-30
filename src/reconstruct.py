import math,sys,json,itertools
def windows(X,k):
    # generate by recursion with lcm pruning
    out=[]
    def rec(start,cur,l):
        if len(cur)==k:
            out.append(tuple(cur)); return
        for a in range(start+1,X):
            ll=math.lcm(l,a)
            if ll<X:
                cur.append(a); rec(a,cur,ll); cur.pop()
    rec(0,[],1)
    return out
def solve(X,k):
    W=windows(X,k)
    W.sort(key=lambda w:w[-1])
    suf={s:{} for s in range(1,k)}  # tuple -> (dp, window)
    best_by_last={}
    dp={}; parent={}
    answer=0; bestw=None
    i=0
    while i<len(W):
        j=i
        while j<len(W) and W[j][-1]==W[i][-1]: j+=1
        group=W[i:j]
        # prefix best by last
        pref={}
        run=(0,None)
        for v in range(X):
            pref[v]=run
            if v in best_by_last and best_by_last[v][0]>run[0]: run=best_by_last[v]
        for w in group:
            best=1; par=None
            cand=pref[w[0]]
            if cand[0]>0 and cand[0]+1>best: best,par=cand[0]+1,(cand[1],0)
            for s in range(1,k):
                e=suf[s].get(w[:s])
                if e and e[0]+1>best: best,par=e[0]+1,(e[1],s)
            dp[w]=best; parent[w]=par
            if best>answer: answer,bestw=best,w
        for w in group:
            if w[-1] not in best_by_last or dp[w]>best_by_last[w[-1]][0]: best_by_last[w[-1]]=(dp[w],w)
            for s in range(1,k):
                key=w[k-s:]
                if key not in suf[s] or dp[w]>suf[s][key][0]: suf[s][key]=(dp[w],w)
        i=j
    # reconstruct A
    chain=[]
    w=bestw
    while w is not None:
        chain.append(w)
        p=parent[w]
        w=p[0] if p else None
    chain.reverse()
    A=list(chain[0])
    for idx in range(1,len(chain)):
        s=parent[chain[idx]][1]
        A.extend(chain[idx][s:])
    F=sum(1 for t in range(len(A)-k+1) if math.lcm(*A[t:t+k])<X)
    return answer,A,F,len(W)
if __name__=='__main__':
    X,k=int(sys.argv[1]),int(sys.argv[2])
    M,A,F,nw=solve(X,k)
    print(json.dumps({"X":X,"k":k,"M":M,"F_witness":F,"windows":nw,"A":A}))
