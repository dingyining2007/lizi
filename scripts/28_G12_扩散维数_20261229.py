"""G12：扩散维数口径 + 倍率解析化简 + t*/t_max 恒等式（小丁 2026-12-29）"""
import math,json
alpha=1.273245772583042e-4; a=1.3e-6; L=1e-4; h=1e-7
rho=19300.; cp=129.; Tm=1337.33; T0=298.15; Lf=64500.
ceff=cp*(Tm-T0)+Lf; Vloc=a*h*L; Emelt=rho*ceff*Vloc
t=60.; ell=math.sqrt(alpha*t); tmax=a*a/alpha
R={'V_local':Vloc,'E_melt':Emelt,'ell_60':ell,'t_max':tmax,
   't_star':a*L/alpha,'t_star_over_tmax':(a*L/alpha)/tmax,'L_over_a':L/a,
   'analytic_ratio':alpha*t/(a*L),'analytic2':(t/tmax)*(a/L)}
for d,V in [('1',ell*a*h),('2',ell**2*h),('3',ell**3)]:
    R[f'd{d}']={'V':V,'E_need':rho*ceff*V,'ratio':V/Vloc}
R['dim_spread']=R['d3']['ratio']/R['d1']['ratio']
R['ratio_05mm']=2.5e-7*h/Vloc
R['ratio_254cm']=(2.54e-2)**2*h/Vloc
print(json.dumps(R,indent=2,ensure_ascii=False))
