"""G9 Wilson vs CP 下界口径对比（小丁 2026-12-29）
CP 精确（clopper-pearson）下界是保守量；Wilson 是近似。
"""
import math, json
from math import comb
def cp_lower(k,n,alpha=0.05):
    if k==0: return 0.0
    lo,hi=0.0,1.0
    for _ in range(400):
        mid=(lo+hi)/2
        s=sum(comb(n,i)*(mid**i)*((1-mid)**(n-i)) for i in range(k,n+1))
        if s>alpha/2: hi=mid
        else: lo=mid
    return (lo+hi)/2
def wilson_lower(k,n,z=1.959963984540054):
    p=k/n; den=1+z*z/n
    return (p+z*z/(2*n)-z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)))/den
R={}
for k,n in [(20,40),(19,40),(21,40),(27,40),(60,100),(26,40),(59,100)]:
    R[f'k{k}n{n}']={'wilson':wilson_lower(k,n),'cp':cp_lower(k,n),
                     'diff_cp_minus_wilson':cp_lower(k,n)-wilson_lower(k,n)}
print(json.dumps(R,indent=2))
