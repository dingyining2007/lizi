#!/usr/bin/env python3
"""复算 CEEM v2.4 (P-CEEM-1) 与 元宝第13轮 (Y1)。复跑即得 39 号文档数字。"""
import json, math
from scipy.special import lambertw
W0=lambda x: float(lambertw(x).real)
out={}

# ---------- CEEM v2.4 P1a: 离散 AR(1) 有效独立样本 ----------
def neff(N, phi):
    s=sum((1-k/N)*phi**k for k in range(1,N))
    return N/(1+2*s)
lam=0.05; dt=1.0; tau_met=120.0; phi=math.exp(-lam*dt)
T3=3/lam
T_single=T3; T_double=max(tau_met,T3)
Ns=int(T_single/dt); Nd=int(T_double/dt)
a={"lambda":lam,"dt":dt,"phi":phi,"tau_met":tau_met,"T_single":T_single,"T_double":T_double,
   "N_single":Ns,"N_double":Nd,
   "Neff_single":neff(Ns,phi),"Neff_double":neff(Nd,phi)}
a["Neff_gain_ratio"]=a["Neff_double"]/a["Neff_single"]
a["Neff_loss_fraction"]=1-1/a["Neff_gain_ratio"]
a["residual_autocorr_single"]=math.exp(-lam*T_single)
a["residual_autocorr_double"]=math.exp(-lam*T_double)
a["residual_autocorr_ratio"]=a["residual_autocorr_single"]/a["residual_autocorr_double"]
a["exp_lam_delta_met"]=math.exp(lam*(tau_met-T_single))
a["inflation_single"]=Ns/a["Neff_single"]
a["inflation_double"]=Nd/a["Neff_double"]
out["P1a"]=a
# 五档扫描单调性
scan={}
for tm in (60,90,120,180,240):
    Nd2=int(max(tm,T3)/dt); n2=neff(Nd2,phi); n1=neff(Ns,phi)
    scan[str(tm)]={"Neff_double":n2,"Neff_loss_fraction":1-n1/n2,
                   "residual_autocorr_ratio":math.exp(-lam*T_single)/math.exp(-lam*max(tm,T3))}
out["P1a_scan"]=scan
out["P1a_monotone"]=all(scan[str(t)]["Neff_loss_fraction"]<=scan[str(u)]["Neff_loss_fraction"]+1e-15
                        for t,u in zip([60,90,120,180,240],[90,120,180,240]))

# ---------- CEEM v2.4 P1b: W0 单调性 ----------
eps=lambda z: -W0(z)/(1+W0(z))
zs=[1.25,2.5,5.0,8.0,10.0]
out["P1b"]={"eps_abs":{str(z):abs(eps(z)) for z in zs},
            "reported":[0.394507,0.489428,0.570211,0.616242,0.635771]}
out["P1b_maxdiff"]=max(abs(abs(eps(z))-r) for z,r in zip(zs,out["P1b"]["reported"]))
out["P1b_monotone"]=all(abs(eps(z))<abs(eps(zz)) for z,zz in zip(zs[:-1],zs[1:]))

# ---------- 元宝 Y1 ----------
e1=math.exp(-1)
Rho,DT,Tmet=0.8,1.0,60.0
lamA=-math.log(Rho)/DT; TA=3/lamA; R=Tmet/TA
y={"lambda_AR1":lamA,"T_AR1":TA,"T_AR1_ln20":math.log(20)/lamA,
   "rel_diff_3_vs_ln20":abs(3-math.log(20))/math.log(20),"R":R,
   "W_true":max(Tmet,TA),"W_naive":TA,
   "window_shrink_fraction":1-TA/max(Tmet,TA),
   "exp_minus_1_over_R":math.exp(-1/R),"bias_over_A_met":math.exp(-1/R)-e1,
   "Fhat_over_F":1+math.exp(-1/R)-e1}
y["d_hat"]=0.40+0.25*y["bias_over_A_met"]
tgt=e1+(0.5-0.40)/0.25
y["R_star"]=-1/math.log(tgt)
out["Y1"]=y
# 6 点表
tbl=[]
for r in (1.0,1.25,1.5,2.0,3.0,4.462871,10.0):
    b=(math.exp(-1/r)-e1) if r>1 else 0.0
    tbl.append({"R":r,"W_naive_over_W_true":(1/r if r>1 else 1.0),
                "exp_minus_1_over_R":(math.exp(-1/r) if r>1 else e1),
                "Bias_over_A_met":b,"Fhat_over_F":1+b})
out["Y1_table"]=tbl
# T95 敏感性
y2={"baseline_1_over_e":e1,"baseline_T95":math.exp(-3),"gap":e1-math.exp(-3),
    "Bias_T95_over_A_met_at_R4_4618":math.exp(-1/4.4618)-math.exp(-3),
    "Bias_1over_e_at_R4_4618":math.exp(-1/4.4618)-e1}
out["Y1_T95"]=y2

# ---------- 与两家自报值对照 ----------
rep={"P1a.Neff_single":2.1944689857818953,"P1a.Neff_double":3.59716795610815,
 "P1a.Neff_loss":0.3899453646428741,"P1a.resid_ratio":20.085536923187668}
mine={"P1a.Neff_single":a["Neff_single"],"P1a.Neff_double":a["Neff_double"],
 "P1a.Neff_loss":a["Neff_loss_fraction"],"P1a.resid_ratio":a["residual_autocorr_ratio"]}
out["diff_vs_CEEM"]={k:abs(mine[k]-v) for k,v in rep.items()}
repY={"lambda":0.223143551,"T_AR1":13.444260,"R":4.462871,"d_hat":0.507845,"R_star":3.786121}
mineY={"lambda":lamA,"T_AR1":TA,"R":R,"d_hat":y["d_hat"],"R_star":y["R_star"]}
out["diff_vs_YB"]={k:abs(mineY[k]-v) for k,v in repY.items()}
out["max_abs_diff_all"]=max(list(out["diff_vs_CEEM"].values())+list(out["diff_vs_YB"].values()))
json.dump(out,open("39_复算_第13轮回函_result.json","w"),ensure_ascii=False,indent=1)
print("P1a Neff single/double:",round(a["Neff_single"],6),round(a["Neff_double"],6),"loss",round(a["Neff_loss_fraction"],6))
print("P1a resid ratio",round(a["residual_autocorr_ratio"],4),"monotone",out["P1a_monotone"])
print("P1b maxdiff",out["P1b_maxdiff"],"monotone",out["P1b_monotone"])
print("Y1 R",round(R,6),"R*",round(y["R_star"],6),"dhat",round(y["d_hat"],6),"shrink",round(y["window_shrink_fraction"],4))
print("max_abs_diff_all =",out["max_abs_diff_all"])
