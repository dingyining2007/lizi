import math, json
R={}
for k in (1,3):
    R[f'S_bin_k{k}']=2.0**(1-k); R[f'S_trit_k{k}']=3.0**(1-k)
R['ratio_S_k1_k3_bin']=R['S_bin_k1']/R['S_bin_k3']
R['ratio_S_k1_k3_trit']=R['S_trit_k1']/R['S_trit_k3']
R['S_ratio_of_ratios']=R['ratio_S_k1_k3_trit']/R['ratio_S_k1_k3_bin']
R['A_decay_bin']=R['ratio_S_k1_k3_bin']; R['A_decay_trit']=R['ratio_S_k1_k3_trit']; R['A_ratio']=2.25
R['B_I_bin_k3']=math.log2(1/R['S_bin_k3']); R['B_I_trit_k3']=math.log2(1/R['S_trit_k3'])
R['B_dI_bin']=R['B_I_bin_k3']; R['B_dI_trit']=R['B_I_trit_k3']
R['B_ratio']=R['B_dI_trit']/R['B_dI_bin']
R['B_slope_ratio_per_k']=math.log2(3)
R['C_deltaI_per_dim_bin']=1.0; R['C_deltaI_per_dim_trit']=math.log2(3)
R['D_H_bin_k3']=3.0; R['D_H_trit_k3']=3*math.log2(3)
R['D_H_ratio']=R['D_H_trit_k3']/R['D_H_bin_k3']
print(json.dumps(R,indent=2,ensure_ascii=False))
