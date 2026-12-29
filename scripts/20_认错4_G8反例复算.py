"""小丁认错④ 复算：G8 Power(n=1) 反例 + CP 端点（2026-12-29）"""
import math, json
from math import comb, erf
def Phi(x): return 0.5*(1+erf(x/math.sqrt(2)))
R={}
z=1.6448536269514722
for th in (0,1,2,3,3.289707,5):
    R[f'power_theta_{th}']=Phi(th-z)
# 伯努利离散反例
R['bern_p1_09_power']=0.9
R['bern_size']=0.5
# CP 端点
def cp_lower(k,n,alpha=0.05,oneside=False):
    if k==0: return 0.0
    a=alpha if oneside else alpha/2
    lo,hi=0.0,1.0
    for _ in range(400):
        mid=(lo+hi)/2
        s=sum(comb(n,i)*mid**i*(1-mid)**(n-i) for i in range(k,n+1))
        if s>a: hi=mid
        else: lo=mid
    return (lo+hi)/2
def cp_upper(k,n,alpha=0.05,oneside=False):
    if k==n: return 1.0
    a=alpha if oneside else alpha/2
    lo,hi=0.0,1.0
    for _ in range(400):
        mid=(lo+hi)/2
        s=sum(comb(n,i)*mid**i*(1-mid)**(n-i) for i in range(0,k+1))
        if s>a: lo=mid
        else: hi=mid
    return (lo+hi)/2
R['CP_x1_n1_oneside_lower']=cp_lower(1,1,0.05,True)
R['CP_x1_n1_twoside_lower']=cp_lower(1,1,0.05,False)
R['CP_x0_n1_oneside_upper']=cp_upper(0,1,0.05,True)
R['CP_x0_n1_twoside_upper']=cp_upper(0,1,0.05,False)
print(json.dumps(R,indent=2))
