"""复算元宝 G6 口径补正的一维反例（小丁 2026-12-29）"""
import json
def loo1nn(pts, lab):
    n=len(pts); ok=0
    for i in range(n):
        best=None; bl=None
        for j in range(n):
            if i==j: continue
            d=abs(pts[i]-pts[j])
            if best is None or d<best: best=d; bl=lab[j]
        if bl==lab[i]: ok+=1
    return ok/n
R={}
for D in (0.8,1.0,1.1,1.2,1.5,2.0):
    pts=[0.0,1.0,1.0+D,2.0+D]; lab=[0,0,1,1]
    R[f'D{D}']={'ratio':D,'loo1nn':loo1nn(pts,lab)}
# 平均口径下的 1-dw/db vs 实际
R['bound_ratio_2']=1-1/2.0
R['bound_ratio_9p04']=1-1/9.040237919030782
print(json.dumps(R,indent=2,ensure_ascii=False))
