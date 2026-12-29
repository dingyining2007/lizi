"""G10：F28 定位窗的被除面积口径 + t=60s 的量级复核（小丁 2026-12-29）"""
import math, json
R={}
a=1.3e-6; h=1e-7; L=1e-4
rho=19300.0; cp=129.0; Tm=1337.33; T0=298.15; Lf=64500.0
k=317.0
E=m = rho*a*h*L
E_melt=m*(cp*(Tm-T0)+Lf)
alpha=k/(rho*cp)
tmax=a*a/alpha
Pmin=E_melt/tmax
R['alpha']=alpha; R['t_max']=tmax; R['E_melt']=E_melt; R['P_min']=Pmin
R['area_top']=a*L
R['area_side']=h*L
R['area_all']=2*(a*L+h*L+a*h)
R['area_vol_equiv']= (a*h*L)**(2/3)
for name,A in [('top',a*L),('side',h*L),('all',2*(a*L+h*L+a*h)),('veq',(a*h*L)**(2/3))]:
    q=Pmin/A
    R[f'q_{name}']={'area':A,'q':q,'over_solar':q/62938592.46828887}
# t=60s 的量级
R['diff_60s']=math.sqrt(alpha*60)
R['diff_60s_over_a']=math.sqrt(alpha*60)/a
# 整膜能量（膜面积按 0.5mm 窗口 2.5e-7 m^2，厚 100nm）
A_film=2.5e-7; h_f=1e-7
V_film=A_film*h_f; m_film=rho*V_film
R['E_film_all']=m_film*(cp*(Tm-T0)+Lf)
R['E_film_over_local']=R['E_film_all']/E_melt
R['m_film']=m_film; R['V_film']=V_film
print(json.dumps(R,indent=2,ensure_ascii=False))
