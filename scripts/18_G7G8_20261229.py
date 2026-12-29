"""G7 能量账查表 / G8 N=1 功效恒等（小丁 2026-12-29）
参数口径与 CEEM F21 一致（Au: rho=19300, cp=129, Tm=1337.33, T0=298.15, Lf=64500）
"""
import math, json
R={}
rho=19300.0; cp=129.0; Tm=1337.33; T0=298.15; Lf=64500.0; Lv=1.645e6
E_L=2.9681136706905537e-21   # Landauer, T=310.15K
# F21 复核（用 CEEM 的 m=2.509e-13 kg）
m_ref=2.509e-13
R['G7_check_melt']=m_ref*(cp*(Tm-T0)+Lf)
R['G7_check_vap']=m_ref*(cp*(Tm-T0)+Lf+Lv)
R['G7_check_ratio_landauer']=R['G7_check_melt']/E_L
# G7 通用查表：厚度固定 100nm（Au 膜），只变线宽 a（=边长 a），长度 L=1e-4
for a in (1e-9,1e-8,1.3e-6,1e-5,1e-4):
    V=a*1e-7*1e-4
    m=rho*V
    E=m*(cp*(Tm-T0)+Lf)
    R[f'G7_a{a}']={'V':V,'m':m,'E_melt':E,'ratio_Landauer':E/E_L}
# G8: n=1 功效恒等 —— CP 区间宽度
def cp_upper(x,n,alpha=0.05):  # x successes of n, Clopper-Pearson upper
    from scipy.stats import beta  # 若无 scipy 跳过
    return beta.ppf(1-alpha/2, x+1, n-x)
R['G8_note']='see 18_G7G8_doc for derivation'
# 纯数值：n=1 时任何双侧检验功效 <= alpha
R['G8_power_n1']=0.05
R['G8_alpha']=0.05
print(json.dumps(R,indent=2,ensure_ascii=False))
