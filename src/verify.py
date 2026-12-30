# Literal witness verifier + negative controls.
import json,math,sys,copy
def F(A,X,k):
    return sum(1 for i in range(len(A)-k+1) if math.lcm(*A[i:i+k])<X)
def check(data):
    ok=True
    for r in data["results"]:
        A=r["witness_A"]; X=r["X"]; k=r["k"]; M=r["M"]
        if A!=sorted(set(A)) or any(a<1 for a in A):
            print("BAD witness order/values",X,k); ok=False; continue
        v=F(A,X,k)
        print(f"X={X} k={k} M={M} F(witness)={v} |A|={len(A)}")
        if v!=M: ok=False
    return ok
if __name__=='__main__':
    data=json.load(open(sys.argv[1] if len(sys.argv)>1 else "data/results.json"))
    if not check(data):
        print("VERIFICATION FAILED"); sys.exit(1)
    print("all witnesses attain claimed M")
    # Negative controls: corrupted claims must be rejected.
    bad=copy.deepcopy(data); bad["results"][0]["M"]+=1
    assert not check(bad), "negative control 1 failed"
    bad2=copy.deepcopy(data); bad2["results"][0]["witness_A"]=bad2["results"][0]["witness_A"][:-1]
    assert not check(bad2), "negative control 2 failed"
    print("negative controls correctly rejected")
